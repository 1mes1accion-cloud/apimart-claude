package eus.gasteizpulse.widget.stocks

import eus.gasteizpulse.data.stocks.StocksCache
import eus.gasteizpulse.domain.stocks.MarketLabel
import eus.gasteizpulse.domain.stocks.NyseCalendar
import eus.gasteizpulse.domain.stocks.PricePoint
import eus.gasteizpulse.domain.stocks.Quote
import eus.gasteizpulse.domain.stocks.StocksRefreshPolicy
import eus.gasteizpulse.domain.stocks.Ticker
import eus.gasteizpulse.widget.RefreshLabel
import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.ZoneId

/** Una fila del módulo: el valor, su último precio (si lo hay) y la sesión para la sparkline. */
data class StockRowData(
    val ticker: Ticker,
    val quote: Quote?,
    val samples: List<PricePoint>,
    /** Eje X de la sparkline: de la apertura al cierre de su sesión. */
    val fromMillis: Long?,
    val toMillis: Long?,
)

/** Lo que pinta el módulo de bolsa. Función pura para poder probarla. */
data class StocksWidgetData(
    val hasKey: Boolean,
    val rows: List<StockRowData>,
    val isOpen: Boolean,
    /** "Abierto · cierra 22:00". */
    val statusLabel: String,
    /** "Abierto" / "Cerrado". */
    val statusShort: String,
    /** "hace 2 h" si los datos deberían haberse renovado hace rato. */
    val staleLabel: String?,
    val error: String?,
) {
    val hasData: Boolean get() = rows.any { it.quote != null }

    companion object {
        /** Margen antes de avisar de que los datos están viejos. */
        private val STALE_GRACE: Duration = Duration.ofMinutes(30)

        fun build(cache: StocksCache, hasKey: Boolean, now: Instant, zone: ZoneId): StocksWidgetData {
            val status = NyseCalendar.status(now)
            val fetchedAt = cache.fetchedAtMillis?.let(Instant::ofEpochMilli)
            val stale = fetchedAt != null && StocksRefreshPolicy.isDue(now.minus(STALE_GRACE), fetchedAt, forced = false)
            return StocksWidgetData(
                hasKey = hasKey,
                rows = Ticker.entries.map { ticker ->
                    val entry = cache.entries[ticker.symbol]
                    val session = entry?.sessionDate?.let { runCatching { LocalDate.parse(it) }.getOrNull() }?.let(NyseCalendar::session)
                    StockRowData(
                        ticker = ticker,
                        quote = entry?.quote,
                        samples = entry?.intraday.orEmpty(),
                        fromMillis = session?.open?.toEpochMilli(),
                        toMillis = session?.close?.toEpochMilli(),
                    )
                },
                isOpen = status.isOpen,
                statusLabel = MarketLabel.of(status, now, zone),
                statusShort = MarketLabel.short(status),
                staleLabel = if (stale) RefreshLabel.age(Duration.between(fetchedAt, now)) else null,
                error = cache.lastError,
            )
        }
    }
}
