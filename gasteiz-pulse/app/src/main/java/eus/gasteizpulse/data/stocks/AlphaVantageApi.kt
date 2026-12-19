package eus.gasteizpulse.data.stocks

import eus.gasteizpulse.domain.stocks.ChartRange
import eus.gasteizpulse.domain.stocks.NyseCalendar
import eus.gasteizpulse.domain.stocks.PricePoint
import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.plugins.ResponseException
import io.ktor.client.request.get
import io.ktor.client.request.parameter
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.LocalTime
import java.time.ZoneId
import java.time.format.DateTimeFormatter

/**
 * Series para los gráficos, de Alpha Vantage (opcional; clave gratuita con 25 consultas al día).
 * - 1D: velas de 5 min de la última sesión.
 * - 5D: velas de 30 min de las 5 últimas sesiones.
 * - 1M: cierres diarios del último mes.
 * La app guarda cada gráfico en caché para gastar pocas consultas.
 */
class AlphaVantageApi(
    private val client: HttpClient,
    private val apiKey: suspend () -> String?,
    private val baseUrl: String = "https://www.alphavantage.co/query",
) : ChartProvider {

    override val name = "Alpha Vantage"

    override suspend fun chart(symbol: String, range: ChartRange): List<PricePoint> {
        val key = apiKey() ?: throw StockApiException("Falta la clave de Alpha Vantage", StockApiException.Kind.MISSING_KEY)
        val body: JsonObject = try {
            client.get(baseUrl) {
                parameter("function", if (range == ChartRange.MONTH) "TIME_SERIES_DAILY" else "TIME_SERIES_INTRADAY")
                parameter("symbol", symbol)
                if (range != ChartRange.MONTH) parameter("interval", if (range == ChartRange.DAY) "5min" else "30min")
                parameter("outputsize", "compact")
                parameter("apikey", key)
            }.body()
        } catch (e: ResponseException) {
            throw StockApiException("Alpha Vantage respondió con error ${e.response.status.value}", cause = e)
        }
        return parse(body, range)
    }

    companion object {
        private val INTRADAY = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss")
        private val CLOSE = LocalTime.of(16, 0)

        /**
         * Convierte la respuesta en puntos ordenados y recorta al rango pedido.
         * Alpha Vantage responde 200 también en los errores: los explica en "Information",
         * "Note" o "Error Message".
         */
        fun parse(body: JsonObject, range: ChartRange): List<PricePoint> {
            body.text("Error Message")?.let {
                throw StockApiException("Alpha Vantage no reconoce el valor o la clave", StockApiException.Kind.NO_DATA)
            }
            (body.text("Information") ?: body.text("Note"))?.let { info ->
                val lower = info.lowercase()
                throw when {
                    "premium" in lower && "rate limit" !in lower && "per day" !in lower ->
                        StockApiException("Ese gráfico es de pago en Alpha Vantage", StockApiException.Kind.PREMIUM)
                    "api key" in lower && "invalid" in lower ->
                        StockApiException("La clave de Alpha Vantage no es válida", StockApiException.Kind.BAD_KEY)
                    else -> StockApiException("Alpha Vantage: cupo gratuito del día agotado", StockApiException.Kind.RATE_LIMIT)
                }
            }
            val meta = body["Meta Data"]?.jsonObject
            val zone = meta?.entries?.firstOrNull { "Time Zone" in it.key }?.value?.jsonPrimitive?.contentOrNull.toZone()
            val series = body.entries.firstOrNull { it.key.startsWith("Time Series") }?.value?.jsonObject
                ?: throw StockApiException("Alpha Vantage no devolvió datos", StockApiException.Kind.NO_DATA)

            val points = series.mapNotNull { (stamp, values) ->
                val close = values.jsonObject["4. close"]?.jsonPrimitive?.contentOrNull?.toDoubleOrNull() ?: return@mapNotNull null
                val time = if (stamp.length > 10) LocalDateTime.parse(stamp, INTRADAY) else LocalDate.parse(stamp).atTime(CLOSE)
                PricePoint(time.atZone(zone).toInstant().toEpochMilli(), close)
            }.sortedBy { it.atMillis }
            if (points.isEmpty()) throw StockApiException("Alpha Vantage no devolvió datos", StockApiException.Kind.NO_DATA)
            return trim(points, range)
        }

        private fun trim(points: List<PricePoint>, range: ChartRange): List<PricePoint> {
            fun dateOf(p: PricePoint) = NyseCalendar.sessionDate(java.time.Instant.ofEpochMilli(p.atMillis))
            return when (range) {
                ChartRange.DAY -> {
                    val last = dateOf(points.last())
                    points.filter { dateOf(it) == last }
                }
                ChartRange.WEEK -> {
                    val days = points.map(::dateOf).distinct().takeLast(5).toSet()
                    points.filter { dateOf(it) in days }
                }
                ChartRange.MONTH -> {
                    val from = dateOf(points.last()).minusMonths(1)
                    points.filter { dateOf(it).isAfter(from) }
                }
            }
        }

        private fun JsonObject.text(key: String): String? = this[key]?.jsonPrimitive?.contentOrNull

        /** Alpha Vantage usa nombres antiguos ("US/Eastern"): todo es hora de Nueva York. */
        private fun String?.toZone(): ZoneId =
            if (this == null || "Eastern" in this) NyseCalendar.NEW_YORK else runCatching { ZoneId.of(this) }.getOrDefault(NyseCalendar.NEW_YORK)
    }
}
