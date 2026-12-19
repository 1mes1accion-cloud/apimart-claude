package eus.gasteizpulse.domain.stocks

import kotlinx.serialization.Serializable

/** Los cuatro valores que sigue el widget, en este orden. */
enum class Ticker(val symbol: String, val company: String) {
    BABA("BABA", "Alibaba"),
    GOOGL("GOOGL", "Alphabet"),
    ORCL("ORCL", "Oracle"),
    NVDA("NVDA", "NVIDIA"),
    ;

    companion object {
        fun of(symbol: String?): Ticker? = entries.firstOrNull { it.symbol.equals(symbol, ignoreCase = true) }
    }
}

/** Un precio en un instante (para sparklines y gráficos). */
@Serializable
data class PricePoint(val atMillis: Long, val price: Double)

/** Cotización de un valor: precio actual y datos de la sesión. Precios en dólares. */
@Serializable
data class Quote(
    val symbol: String,
    val price: Double,
    /** Cambio frente al cierre anterior, en dólares. */
    val change: Double,
    /** Cambio frente al cierre anterior, en %. */
    val changePercent: Double,
    val open: Double,
    val high: Double,
    val low: Double,
    val previousClose: Double,
    /** Momento del último precio, según la fuente. */
    val atMillis: Long,
) {
    val isUp: Boolean get() = change >= 0
}

enum class ChartRange(val label: String, val description: String) {
    DAY("1D", "hoy"),
    WEEK("5D", "5 días"),
    MONTH("1M", "1 mes"),
}
