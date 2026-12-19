package eus.gasteizpulse.ui.weather

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import eus.gasteizpulse.AppContainer
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.data.weather.WeatherCache
import eus.gasteizpulse.domain.weather.WeatherPresenter
import eus.gasteizpulse.domain.weather.WeatherSnapshot
import eus.gasteizpulse.domain.weather.WeatherUi
import eus.gasteizpulse.render.SceneStyle
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.time.Clock
import java.time.Instant
import java.time.LocalDateTime
import java.time.ZoneId

data class WeatherScreenState(
    val ui: WeatherUi? = null,
    val snapshot: WeatherSnapshot? = null,
    val style: SceneStyle = SceneStyle.ILLUSTRATED,
    val now: LocalDateTime? = null,
    val fetchedAt: Instant? = null,
    val lastError: String? = null,
    val refreshing: Boolean = false,
)

/** Previsión detallada. Lee la misma caché que el widget y permite refrescar a mano. */
class WeatherViewModel(private val container: AppContainer) : ViewModel() {

    private val clock: Clock get() = container.clock
    private val zone: ZoneId = container.zone
    private val refreshing = MutableStateFlow(false)

    /** Late cada minuto para que el cielo de la escena siga la hora real. */
    private val minuteTicker = flow {
        while (true) {
            emit(clock.instant())
            delay(60_000)
        }
    }

    val state: StateFlow<WeatherScreenState> = combine(
        container.weatherRepository.cache,
        container.settingsRepository.settings.map { it.sceneStyle },
        minuteTicker,
        refreshing,
    ) { cache: WeatherCache, style: SceneStyle, now: Instant, busy: Boolean ->
        val local = LocalDateTime.ofInstant(now, zone)
        WeatherScreenState(
            ui = WeatherPresenter.present(cache.snapshot, local),
            snapshot = cache.snapshot,
            style = style,
            now = local,
            fetchedAt = cache.snapshot?.let { Instant.ofEpochMilli(it.fetchedAtMillis) },
            lastError = cache.lastError,
            refreshing = busy,
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), WeatherScreenState())

    fun refresh() {
        if (refreshing.value) return
        viewModelScope.launch {
            refreshing.value = true
            val outcome = container.weatherRepository.refresh(clock.instant())
            if (outcome !is SourceOutcome.Failed) container.refreshStatusStore.markFinished(clock.instant(), success = true)
            refreshing.value = false
            container.widgetUpdater.updateAll()
        }
    }

    fun setStyle(style: SceneStyle) {
        viewModelScope.launch {
            container.settingsRepository.update { it.copy(sceneStyle = style) }
            container.widgetUpdater.updateAll()
        }
    }

    companion object {
        fun factory(container: AppContainer): ViewModelProvider.Factory = viewModelFactory {
            initializer { WeatherViewModel(container) }
        }
    }
}
