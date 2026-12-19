package eus.gasteizpulse.data.stocks

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.domain.stocks.ChartRange
import eus.gasteizpulse.domain.stocks.NyseCalendar
import io.ktor.client.engine.mock.MockEngine
import io.ktor.client.engine.mock.respond
import io.ktor.client.request.HttpRequestData
import io.ktor.http.HttpHeaders
import io.ktor.http.HttpStatusCode
import io.ktor.http.headersOf
import kotlinx.coroutines.test.runTest
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.buildJsonObject
import kotlinx.serialization.json.put
import kotlinx.serialization.json.putJsonObject
import org.junit.Assert.assertThrows
import org.junit.Test
import java.time.Instant
import java.time.LocalDate

class StockApisTest {

    private val jsonHeaders = headersOf(HttpHeaders.ContentType, "application/json")
    private val requests = mutableListOf<HttpRequestData>()

    private fun client(status: HttpStatusCode = HttpStatusCode.OK, body: String) =
        HttpClientFactory.create(MockEngine { request ->
            requests += request
            respond(body, status, jsonHeaders)
        })

    // ------------------------------------------------------------ Finnhub

    @Test
    fun `Finnhub lee la cotizacion y manda la clave en cabecera`() = runTest {
        val api = FinnhubApi(
            client(body = """{"c":182.31,"d":2.51,"dp":1.3959,"h":183.2,"l":179.5,"o":180.1,"pc":179.8,"t":1797706800}"""),
            apiKey = { "clave-de-prueba" },
        )
        val quote = api.quote("NVDA")
        assertThat(quote.price).isEqualTo(182.31)
        assertThat(quote.changePercent).isEqualTo(1.3959)
        assertThat(quote.previousClose).isEqualTo(179.8)
        assertThat(quote.atMillis).isEqualTo(1797706800_000L)
        val request = requests.single()
        assertThat(request.url.parameters["symbol"]).isEqualTo("NVDA")
        assertThat(request.headers["X-Finnhub-Token"]).isEqualTo("clave-de-prueba")
        assertThat(request.url.toString()).doesNotContain("clave-de-prueba")
    }

    @Test
    fun `Finnhub sin clave no llama y explica cada error`() = runTest {
        val noKey = FinnhubApi(client(body = "{}"), apiKey = { null })
        assertThat(runCatching { noKey.quote("NVDA") }.exceptionOrNull().kind()).isEqualTo(StockApiException.Kind.MISSING_KEY)
        assertThat(requests).isEmpty()

        suspend fun kindFor(status: HttpStatusCode, body: String) =
            runCatching { FinnhubApi(client(status, body), apiKey = { "k" }).quote("NVDA") }.exceptionOrNull().kind()
        assertThat(kindFor(HttpStatusCode.Unauthorized, """{"error":"Invalid API key."}""")).isEqualTo(StockApiException.Kind.BAD_KEY)
        assertThat(kindFor(HttpStatusCode.TooManyRequests, """{"error":"API limit reached."}""")).isEqualTo(StockApiException.Kind.RATE_LIMIT)
        // Símbolo desconocido: Finnhub responde ceros.
        assertThat(kindFor(HttpStatusCode.OK, """{"c":0,"d":null,"dp":null,"h":0,"l":0,"o":0,"pc":0,"t":0}""")).isEqualTo(StockApiException.Kind.NO_DATA)
    }

    // ------------------------------------------------------------ Alpha Vantage

    private val ny = NyseCalendar.NEW_YORK

    private fun intraday(interval: String, stamps: List<String>): JsonObject = buildJsonObject {
        putJsonObject("Meta Data") { put("6. Time Zone", "US/Eastern") }
        putJsonObject("Time Series ($interval)") {
            stamps.forEachIndexed { i, stamp ->
                putJsonObject(stamp) {
                    put("1. open", "${100 + i}")
                    put("4. close", "${100.5 + i}")
                }
            }
        }
    }

    @Test
    fun `Alpha Vantage 1D se queda con la ultima sesion`() {
        val points = AlphaVantageApi.parse(
            intraday("5min", listOf("2026-12-16 15:55:00", "2026-12-17 09:35:00", "2026-12-17 09:40:00", "2026-12-17 13:40:00")),
            ChartRange.DAY,
        )
        assertThat(points).hasSize(3)
        assertThat(Instant.ofEpochMilli(points.first().atMillis)).isEqualTo(LocalDate.of(2026, 12, 17).atTime(9, 35).atZone(ny).toInstant())
        assertThat(points.map { it.price }).isInOrder()
    }

    @Test
    fun `Alpha Vantage 5D y 1M`() {
        val days = (7..17).map { "2026-12-%02d 10:00:00".format(it) }
        val week = AlphaVantageApi.parse(intraday("30min", days), ChartRange.WEEK)
        assertThat(week.map { NyseCalendar.sessionDate(Instant.ofEpochMilli(it.atMillis)).dayOfMonth }).containsExactly(13, 14, 15, 16, 17).inOrder()

        val daily = buildJsonObject {
            putJsonObject("Meta Data") { put("5. Time Zone", "US/Eastern") }
            putJsonObject("Time Series (Daily)") {
                listOf("2026-10-30", "2026-11-18", "2026-12-01", "2026-12-17").forEach { putJsonObject(it) { put("4. close", "150.0") } }
            }
        }
        val month = AlphaVantageApi.parse(daily, ChartRange.MONTH)
        assertThat(month).hasSize(3) // el 30 de octubre queda fuera del mes
        assertThat(Instant.ofEpochMilli(month.last().atMillis)).isEqualTo(LocalDate.of(2026, 12, 17).atTime(16, 0).atZone(ny).toInstant())
    }

    @Test
    fun `Alpha Vantage explica limite, pago y errores aunque responda 200`() {
        fun kindOf(json: JsonObject) = runCatching { AlphaVantageApi.parse(json, ChartRange.MONTH) }.exceptionOrNull().kind()
        assertThat(kindOf(buildJsonObject {
            put("Information", "Thank you for using Alpha Vantage! Our standard API rate limit is 25 requests per day. Please subscribe to any of the premium plans")
        })).isEqualTo(StockApiException.Kind.RATE_LIMIT)
        assertThat(kindOf(buildJsonObject {
            put("Information", "Thank you for using Alpha Vantage! This is a premium endpoint.")
        })).isEqualTo(StockApiException.Kind.PREMIUM)
        assertThat(kindOf(buildJsonObject { put("Error Message", "Invalid API call.") })).isEqualTo(StockApiException.Kind.NO_DATA)
    }

    @Test
    fun `Alpha Vantage pide la funcion e intervalo de cada rango`() = runTest {
        val api = AlphaVantageApi(client(body = intraday("30min", listOf("2026-12-17 10:00:00", "2026-12-17 10:30:00")).toString()), apiKey = { "k" })
        api.chart("ORCL", ChartRange.WEEK)
        val params = requests.single().url.parameters
        assertThat(params["function"]).isEqualTo("TIME_SERIES_INTRADAY")
        assertThat(params["interval"]).isEqualTo("30min")
        assertThat(params["symbol"]).isEqualTo("ORCL")
    }

    private fun Throwable?.kind() = (this as? StockApiException)?.kind
}
