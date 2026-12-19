package eus.gasteizpulse.data.stocks

import eus.gasteizpulse.domain.stocks.Quote
import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.plugins.ResponseException
import io.ktor.client.request.get
import io.ktor.client.request.header
import io.ktor.client.request.parameter
import kotlinx.serialization.Serializable

/** Respuesta de /quote: c precio, d cambio, dp cambio %, h/l máx./mín., o apertura, pc cierre anterior, t hora (s). */
@Serializable
data class FinnhubQuoteDto(
    val c: Double? = null,
    val d: Double? = null,
    val dp: Double? = null,
    val h: Double? = null,
    val l: Double? = null,
    val o: Double? = null,
    val pc: Double? = null,
    val t: Long? = null,
)

/**
 * Cotizaciones de Finnhub (plan gratuito: /quote, 60 llamadas por minuto, uso personal).
 * La clave va en la cabecera X-Finnhub-Token, no en la URL, para que no acabe en registros.
 */
class FinnhubApi(
    private val client: HttpClient,
    private val apiKey: suspend () -> String?,
    private val baseUrl: String = "https://finnhub.io/api/v1",
) : QuoteProvider {

    override val name = "Finnhub"

    override suspend fun quote(symbol: String): Quote {
        val key = apiKey() ?: throw StockApiException("Falta la clave de Finnhub", StockApiException.Kind.MISSING_KEY)
        val dto: FinnhubQuoteDto = try {
            client.get("$baseUrl/quote") {
                parameter("symbol", symbol)
                header("X-Finnhub-Token", key)
            }.body()
        } catch (e: ResponseException) {
            throw when (e.response.status.value) {
                401 -> StockApiException("La clave de Finnhub no es válida", StockApiException.Kind.BAD_KEY, e)
                403 -> StockApiException("Finnhub no da acceso a ese dato con el plan gratuito", StockApiException.Kind.PREMIUM, e)
                429 -> StockApiException("Finnhub: límite de llamadas por minuto alcanzado", StockApiException.Kind.RATE_LIMIT, e)
                else -> StockApiException("Finnhub respondió con error ${e.response.status.value}", cause = e)
            }
        }
        return dto.toQuote(symbol)
    }

    companion object {
        /** Finnhub responde ceros (no un error) cuando no conoce el símbolo. */
        fun FinnhubQuoteDto.toQuote(symbol: String): Quote {
            val price = c ?: 0.0
            if (price <= 0.0) throw StockApiException("Finnhub no tiene datos de $symbol", StockApiException.Kind.NO_DATA)
            val previous = pc?.takeIf { it > 0.0 } ?: price
            val change = d ?: (price - previous)
            return Quote(
                symbol = symbol,
                price = price,
                change = change,
                changePercent = dp ?: if (previous > 0.0) change / previous * 100.0 else 0.0,
                open = o?.takeIf { it > 0.0 } ?: price,
                high = h?.takeIf { it > 0.0 } ?: price,
                low = l?.takeIf { it > 0.0 } ?: price,
                previousClose = previous,
                atMillis = (t ?: 0L) * 1000L,
            )
        }
    }
}
