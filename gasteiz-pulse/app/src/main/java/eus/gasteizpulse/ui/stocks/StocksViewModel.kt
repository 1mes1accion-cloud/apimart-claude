package eus.gasteizpulse.ui.stocks

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import eus.gasteizpulse.AppContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.data.stocks.ChartResult
import eus.gasteizpulse.data.stocks.StocksRepository
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.domain.stocks.ChartRange
import eus.gasteizpulse.domain.stocks.Ticker
import eus.gasteizpulse.widget.stocks.StocksWidgetData
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.time.Clock
import java.time.Instant
import java.time.ZoneId

/** Estado del gráfico del valor elegido. */
sealed interface ChartState {
    data object Loading : ChartState
    data class Shown(val result: ChartResult) : ChartState
}

data class StocksUiState(
    val market: StocksWidgetData? = null,
    val hasChartKey: Boolean = false,
    val selected: Ticker = Ticker.NVDA,
    val range: ChartRange = ChartRange.DAY,
    val chart: ChartState = ChartState.Loading,
    val fetchedAt: Instant? = null,
    val refreshing: Boolean = false,
)

/** Bolsa en la app: los cuatro valores y el gráfico 1D/5D/1M del elegido. */
@OptIn(ExperimentalCoroutinesApi::class)
class StocksViewModel(
    private val repository: StocksRepository,
    configuredSecrets: Flow<Set<ApiSecret>>,
    private val clock: () -> Clock,
    private val zone: ZoneId,
    initialSymbol: String?,
    private val onRefreshed: suspend () -> Unit = {},
) : ViewModel() {

    private val selected = MutableStateFlow(Ticker.of(initialSymbol) ?: Ticker.NVDA)
    private val range = MutableStateFlow(ChartRange.DAY)
    private val refreshing = MutableStateFlow(false)

    /** Late cada minuto: el estado del mercado ("cierra 22:00") cambia con la hora. */
    private val minute = flow {
        while (true) {
            emit(clock().instant())
            delay(60_000)
        }
    }

    private val secrets = configuredSecrets.distinctUntilChanged()

    private val chart: Flow<ChartState> = combine(
        selected,
        range,
        repository.cache.map { it.fetchedAtMillis }.distinctUntilChanged(),
        secrets,
    ) { ticker, r, _, _ -> ticker to r }
        .flatMapLatest { (ticker, r) ->
            flow {
                emit(ChartState.Loading)
                emit(ChartState.Shown(repository.chart(ticker.symbol, r, clock().instant())))
            }
        }

    val state: StateFlow<StocksUiState> = combine(
        combine(repository.cache, secrets, minute) { cache, keys, now ->
            Triple(StocksWidgetData.build(cache, ApiSecret.FINNHUB in keys, now, zone), ApiSecret.ALPHA_VANTAGE in keys, cache.fetchedAtMillis)
        },
        selected,
        range,
        chart,
        refreshing,
    ) { (market, chartKey, fetched), ticker, r, chartState, busy ->
        StocksUiState(
            market = market,
            hasChartKey = chartKey,
            selected = ticker,
            range = r,
            chart = chartState,
            fetchedAt = fetched?.let(Instant::ofEpochMilli),
            refreshing = busy,
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), StocksUiState(selected = selected.value))

    fun select(ticker: Ticker) {
        selected.value = ticker
    }

    fun setRange(value: ChartRange) {
        range.value = value
    }

    fun refresh(): Job = viewModelScope.launch {
        if (refreshing.value) return@launch
        refreshing.value = true
        val outcome = repository.refreshIfDue(clock().instant(), forced = true)
        refreshing.value = false
        if (outcome == SourceOutcome.Updated) onRefreshed()
    }

    companion object {
        fun factory(container: AppContainer, symbol: String?): ViewModelProvider.Factory = viewModelFactory {
            initializer {
                StocksViewModel(
                    repository = container.stocksRepository,
                    configuredSecrets = container.secretStore.configured,
                    clock = { container.clock },
                    zone = container.zone,
                    initialSymbol = symbol,
                    onRefreshed = container.widgetUpdater::updateAll,
                )
            }
        }
    }
}
