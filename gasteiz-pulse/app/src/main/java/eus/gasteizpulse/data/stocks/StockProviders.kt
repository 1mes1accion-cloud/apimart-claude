package eus.gasteizpulse.data.stocks

import eus.gasteizpulse.domain.stocks.ChartRange
import eus.gasteizpulse.domain.stocks.PricePoint
import eus.gasteizpulse.domain.stocks.Quote

/** Fuente de cotizaciones (hoy Finnhub). Se puede cambiar sin tocar el resto de la app. */
interface QuoteProvider {
    val name: String
    suspend fun quote(symbol: String): Quote
}

/** Fuente de series para los gráficos 1D/5D/1M (hoy Alpha Vantage, opcional). */
interface ChartProvider {
    val name: String
    suspend fun chart(symbol: String, range: ChartRange): List<PricePoint>
}

/** Error de una API de bolsa, con un mensaje listo para enseñar. */
class StockApiException(message: String, val kind: Kind = Kind.OTHER, cause: Throwable? = null) : Exception(message, cause) {
    enum class Kind { MISSING_KEY, BAD_KEY, RATE_LIMIT, PREMIUM, NO_DATA, OTHER }
}
