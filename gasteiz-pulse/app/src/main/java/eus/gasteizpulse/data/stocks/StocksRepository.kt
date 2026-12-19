package eus.gasteizpulse.data.stocks

import androidx.datastore.core.CorruptionException
import androidx.datastore.core.DataStore
import androidx.datastore.core.DataStoreFactory
import androidx.datastore.core.Serializer
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.domain.stocks.ChartRange
import eus.gasteizpulse.domain.stocks.NyseCalendar
import eus.gasteizpulse.domain.stocks.PricePoint
import eus.gasteizpulse.domain.stocks.Quote
import eus.gasteizpulse.domain.stocks.StocksRefreshPolicy
import eus.gasteizpulse.domain.stocks.Ticker
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.async
import kotlinx.coroutines.awaitAll
import kotlinx.coroutines.coroutineScope
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.catch
import kotlinx.coroutines.flow.first
import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import java.io.File
import java.io.InputStream
import java.io.OutputStream
import java.time.Duration
import java.time.Instant
import java.time.LocalDate

/** Último dato de un valor y los precios que el widget ha ido guardando en su sesión. */
@Serializable
data class StockEntry(
    val quote: Quote,
    /** Muestras de la sesión [sessionDate] (una por refresco): dan la sparkline sin otra API. */
    val intraday: List<PricePoint> = emptyList(),
    /** Fecha de la sesión en Nueva York, ISO (2026-12-18). */
    val sessionDate: String,
)

@Serializable
data class StocksCache(
    val entries: Map<String, StockEntry> = emptyMap(),
    val fetchedAtMillis: Long? = null,
    val lastError: String? = null,
)

@Serializable
data class ChartEntry(val points: List<PricePoint>, val fetchedAtMillis: Long)

@Serializable
data class ChartCache(val entries: Map<String, ChartEntry> = emptyMap())

/** Serie lista para pintar. [baseline]: cierre anterior (solo en 1D). */
data class ChartData(
    val points: List<PricePoint>,
    val baseline: Double?,
    val source: String,
    val note: String? = null,
)

sealed interface ChartResult {
    data class Ready(val data: ChartData) : ChartResult

    /** 5D y 1M necesitan la clave gratuita de Alpha Vantage. */
    data object NeedsKey : ChartResult

    data class Unavailable(val message: String) : ChartResult
}

/**
 * Fuente única de la bolsa. El widget solo lee [cache]; el worker llama a [refreshIfDue];
 * la pantalla de detalle pide [chart].
 */
class StocksRepository(
    private val quotes: QuoteProvider,
    private val charts: ChartProvider,
    private val store: DataStore<StocksCache>,
    private val chartStore: DataStore<ChartCache>,
    private val hasQuoteKey: suspend () -> Boolean,
    private val hasChartKey: suspend () -> Boolean,
) {

    /** Nunca falla: si el fichero está corrupto, emite una caché vacía. */
    val cache: Flow<StocksCache> = store.data.catch { emit(StocksCache()) }

    suspend fun isDue(now: Instant, forced: Boolean): Boolean =
        StocksRefreshPolicy.isDue(now, cache.first().fetchedAtMillis?.let(Instant::ofEpochMilli), forced)

    /** Sin clave no se hace nada (el widget explica cómo conseguirla). */
    suspend fun refreshIfDue(now: Instant, forced: Boolean): SourceOutcome = when {
        !hasQuoteKey() -> SourceOutcome.Skipped
        !isDue(now, forced) -> SourceOutcome.Skipped
        else -> refresh(now)
    }

    /** Pide los cuatro valores en paralelo. Si fallan algunos, se guardan los que llegaron. */
    suspend fun refresh(now: Instant): SourceOutcome {
        val results = coroutineScope {
            Ticker.entries.map { ticker ->
                async {
                    try {
                        ticker to Result.success(quotes.quote(ticker.symbol))
                    } catch (e: CancellationException) {
                        throw e
                    } catch (e: Exception) {
                        ticker to Result.failure<Quote>(e)
                    }
                }
            }.awaitAll()
        }
        val received = results.mapNotNull { (_, result) -> result.getOrNull() }
        val failures = results.filter { it.second.isFailure }
        val reason = failures.firstOrNull()?.second?.exceptionOrNull()?.let { it.message ?: it::class.java.simpleName }

        if (received.isEmpty()) {
            runCatching { store.updateData { it.copy(lastError = reason) } }
            return SourceOutcome.Failed(reason ?: "sin datos")
        }
        store.updateData { old ->
            val entries = old.entries.toMutableMap()
            received.forEach { quote -> entries[quote.symbol] = merge(entries[quote.symbol], quote, now) }
            StocksCache(
                entries = entries,
                fetchedAtMillis = now.toEpochMilli(),
                lastError = if (failures.isEmpty()) null else "No se pudo actualizar ${failures.joinToString { it.first.symbol }}: $reason",
            )
        }
        return SourceOutcome.Updated
    }

    /**
     * Gráfico de un valor.
     * - 1D: velas de Alpha Vantage si hay clave y traen la última sesión; si no, las muestras
     *   que el widget guarda cada 15 minutos.
     * - 5D y 1M: solo con Alpha Vantage. Si falla, se enseña el último gráfico guardado.
     */
    suspend fun chart(symbol: String, range: ChartRange, now: Instant): ChartResult {
        val entry = cache.first().entries[symbol]
        if (range == ChartRange.DAY) {
            val samples = entry?.intraday.orEmpty()
            val baseline = entry?.quote?.previousClose
            if (hasChartKey()) {
                val remote = cachedOrFetch(symbol, range, now).getOrNull()
                val remoteDate = remote?.points?.lastOrNull()?.let { NyseCalendar.sessionDate(Instant.ofEpochMilli(it.atMillis)) }
                val localDate = entry?.sessionDate?.let(LocalDate::parse)
                if (remote != null && remote.points.size >= 2 && (localDate == null || remoteDate?.isBefore(localDate) == false)) {
                    return ChartResult.Ready(ChartData(remote.points, baseline, "Alpha Vantage · velas de 5 min"))
                }
            }
            return if (samples.size >= 2) {
                ChartResult.Ready(ChartData(samples, baseline, "Precios guardados por el widget cada 15 min"))
            } else {
                ChartResult.Unavailable("Aún no hay precios de esta sesión. El widget guarda uno cada 15 minutos con el mercado abierto.")
            }
        }
        if (!hasChartKey()) return ChartResult.NeedsKey
        val result = cachedOrFetch(symbol, range, now)
        val source = "Alpha Vantage · ${if (range == ChartRange.WEEK) "velas de 30 min" else "cierres diarios"}"
        result.getOrNull()?.let { return ChartResult.Ready(ChartData(it.points, null, source)) }
        val error = result.exceptionOrNull()?.message ?: "error desconocido"
        val stale = chartStore.data.catch { emit(ChartCache()) }.first().entries[key(symbol, range)]
        return if (stale != null) {
            ChartResult.Ready(ChartData(stale.points, null, source, note = "Gráfico guardado. No se pudo actualizar: $error"))
        } else {
            ChartResult.Unavailable(error)
        }
    }

    private suspend fun cachedOrFetch(symbol: String, range: ChartRange, now: Instant): Result<ChartEntry> {
        val cached = chartStore.data.catch { emit(ChartCache()) }.first().entries[key(symbol, range)]
        if (cached != null && Duration.between(Instant.ofEpochMilli(cached.fetchedAtMillis), now) < ttl(range, now)) {
            return Result.success(cached)
        }
        return try {
            val entry = ChartEntry(charts.chart(symbol, range), now.toEpochMilli())
            chartStore.updateData { it.copy(entries = it.entries + (key(symbol, range) to entry)) }
            Result.success(entry)
        } catch (e: CancellationException) {
            throw e
        } catch (e: Exception) {
            Result.failure(e)
        }
    }

    /** Cuánto vale un gráfico guardado. Con el mercado cerrado, el intradía no cambia. */
    private fun ttl(range: ChartRange, now: Instant): Duration {
        val open = NyseCalendar.status(now).isOpen
        return when (range) {
            ChartRange.DAY -> if (open) Duration.ofMinutes(15) else Duration.ofHours(6)
            ChartRange.WEEK -> if (open) Duration.ofHours(1) else Duration.ofHours(6)
            ChartRange.MONTH -> Duration.ofHours(6)
        }
    }

    private fun key(symbol: String, range: ChartRange) = "$symbol:${range.name}"

    /** Solo para pruebas y vistas previas. */
    suspend fun save(cache: StocksCache) {
        store.updateData { cache }
    }

    companion object {
        private const val MAX_SAMPLES = 120

        /**
         * Añade la cotización a las muestras de su sesión. Una sesión nueva empieza con el
         * precio de apertura a las 9:30 de Nueva York.
         */
        fun merge(previous: StockEntry?, quote: Quote, now: Instant): StockEntry {
            val at = if (quote.atMillis > 0) quote.atMillis else now.toEpochMilli()
            val session = NyseCalendar.sessionDate(Instant.ofEpochMilli(at))
            val sameSession = previous?.sessionDate == session.toString()
            val base = if (sameSession) previous!!.intraday else seed(quote, session)
            val samples = (base.filter { it.atMillis != at } + PricePoint(at, quote.price))
                .sortedBy { it.atMillis }
                .takeLast(MAX_SAMPLES)
            return StockEntry(quote, samples, session.toString())
        }

        private fun seed(quote: Quote, session: LocalDate): List<PricePoint> {
            val open = NyseCalendar.session(session)?.open ?: return emptyList()
            return listOf(PricePoint(open.toEpochMilli(), quote.open))
        }

        fun createStore(
            file: () -> File,
            scope: CoroutineScope = CoroutineScope(Dispatchers.IO + SupervisorJob()),
        ): DataStore<StocksCache> = DataStoreFactory.create(
            serializer = JsonSerializer(StocksCache.serializer(), StocksCache()),
            corruptionHandler = ReplaceFileCorruptionHandler { StocksCache() },
            scope = scope,
            produceFile = file,
        )

        fun createChartStore(
            file: () -> File,
            scope: CoroutineScope = CoroutineScope(Dispatchers.IO + SupervisorJob()),
        ): DataStore<ChartCache> = DataStoreFactory.create(
            serializer = JsonSerializer(ChartCache.serializer(), ChartCache()),
            corruptionHandler = ReplaceFileCorruptionHandler { ChartCache() },
            scope = scope,
            produceFile = file,
        )
    }
}

/** Serializador JSON genérico para DataStore. */
class JsonSerializer<T>(private val serializer: KSerializer<T>, override val defaultValue: T) : Serializer<T> {
    override suspend fun readFrom(input: InputStream): T = try {
        HttpClientFactory.json.decodeFromString(serializer, input.readBytes().decodeToString())
    } catch (e: SerializationException) {
        throw CorruptionException("Caché ilegible", e)
    } catch (e: IllegalArgumentException) {
        throw CorruptionException("Caché ilegible", e)
    }

    override suspend fun writeTo(t: T, output: OutputStream) {
        output.write(HttpClientFactory.json.encodeToString(serializer, t).encodeToByteArray())
    }
}
