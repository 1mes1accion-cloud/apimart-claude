package eus.gasteizpulse.data.stocks

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.domain.stocks.ChartRange
import eus.gasteizpulse.domain.stocks.NyseCalendar
import eus.gasteizpulse.domain.stocks.PricePoint
import eus.gasteizpulse.domain.stocks.Quote
import eus.gasteizpulse.testing.StockFixtures
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.TestScope
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.runTest
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.LocalDateTime

class StocksRepositoryTest {

    @get:Rule
    val folder = TemporaryFolder()

    private val madrid = StockFixtures.MADRID
    private fun at(d: Int, h: Int, m: Int): Instant = LocalDateTime.of(2026, 12, d, h, m).atZone(madrid).toInstant()

    /** Precios que va a devolver la "API"; null = error. */
    private class FakeQuotes : QuoteProvider {
        override val name = "fake"
        val prices = mutableMapOf<String, Double?>()
        var at: Instant = Instant.EPOCH
        var calls = 0
        override suspend fun quote(symbol: String): Quote {
            calls++
            val price = prices[symbol] ?: throw StockApiException("sin datos de $symbol", StockApiException.Kind.NO_DATA)
            return StockFixtures.quote(symbol, price, at)
        }
    }

    private class FakeCharts : ChartProvider {
        override val name = "fake"
        var calls = 0
        var result: Result<List<PricePoint>> = Result.success(emptyList())
        override suspend fun chart(symbol: String, range: ChartRange): List<PricePoint> {
            calls++
            return result.getOrThrow()
        }
    }

    private val quotes = FakeQuotes()
    private val charts = FakeCharts()
    private var quoteKey = true
    private var chartKey = false

    private fun TestScope.repo() = StocksRepository(
        quotes = quotes,
        charts = charts,
        store = StocksRepository.createStore({ folder.root.resolve("stocks.json") }, backgroundScope),
        chartStore = StocksRepository.createChartStore({ folder.root.resolve("charts.json") }, backgroundScope),
        hasQuoteKey = { quoteKey },
        hasChartKey = { chartKey },
    )

    private fun allAt(price: Double) = listOf("BABA", "GOOGL", "ORCL", "NVDA").forEach { quotes.prices[it] = price }

    @Test
    fun `sin clave no se llama a la API`() = runTest(UnconfinedTestDispatcher()) {
        quoteKey = false
        assertThat(repo().refreshIfDue(at(17, 19, 0), forced = true)).isEqualTo(SourceOutcome.Skipped)
        assertThat(quotes.calls).isEqualTo(0)
    }

    @Test
    fun `las muestras empiezan en la apertura y se reinician con cada sesion`() = runTest(UnconfinedTestDispatcher()) {
        val repo = repo()
        allAt(101.0)
        quotes.at = at(17, 16, 0)
        assertThat(repo.refresh(quotes.at)).isEqualTo(SourceOutcome.Updated)
        quotes.prices["NVDA"] = 102.0
        quotes.at = at(17, 16, 15)
        repo.refresh(quotes.at)

        val nvda = repo.cache.first().entries.getValue("NVDA")
        assertThat(nvda.sessionDate).isEqualTo("2026-12-17")
        // Apertura (99 a las 15:30) + dos muestras.
        assertThat(nvda.intraday.map { it.price }).containsExactly(99.0, 101.0, 102.0).inOrder()
        assertThat(nvda.intraday.first().atMillis).isEqualTo(at(17, 15, 30).toEpochMilli())

        quotes.at = at(18, 15, 45)
        repo.refresh(quotes.at)
        val next = repo.cache.first().entries.getValue("NVDA")
        assertThat(next.sessionDate).isEqualTo("2026-12-18")
        assertThat(next.intraday).hasSize(2)
    }

    @Test
    fun `si fallan algunos valores se guardan los demas`() = runTest(UnconfinedTestDispatcher()) {
        val repo = repo()
        allAt(100.0)
        quotes.at = at(17, 16, 0)
        repo.refresh(quotes.at)

        quotes.prices["ORCL"] = null
        quotes.prices["NVDA"] = 110.0
        quotes.at = at(17, 16, 15)
        assertThat(repo.refresh(quotes.at)).isEqualTo(SourceOutcome.Updated)
        val cache = repo.cache.first()
        assertThat(cache.entries.getValue("NVDA").quote.price).isEqualTo(110.0)
        assertThat(cache.entries.getValue("ORCL").quote.price).isEqualTo(100.0) // el último bueno
        assertThat(cache.lastError).contains("ORCL")

        allAt(0.0)
        listOf("BABA", "GOOGL", "ORCL", "NVDA").forEach { quotes.prices[it] = null }
        assertThat(repo.refresh(at(17, 16, 30))).isInstanceOf(SourceOutcome.Failed::class.java)
        assertThat(repo.cache.first().entries).hasSize(4) // el widget nunca se queda vacío
    }

    @Test
    fun `grafico 1D con las muestras del widget si no hay Alpha Vantage`() = runTest(UnconfinedTestDispatcher()) {
        val repo = repo()
        repo.save(StockFixtures.cache())
        val result = repo.chart("NVDA", ChartRange.DAY, StockFixtures.OPEN_NOW)
        assertThat(result).isInstanceOf(ChartResult.Ready::class.java)
        val data = (result as ChartResult.Ready).data
        assertThat(data.points.size).isGreaterThan(10)
        assertThat(data.baseline).isEqualTo(182.35)
        assertThat(charts.calls).isEqualTo(0)

        assertThat(repo.chart("XYZ", ChartRange.DAY, StockFixtures.OPEN_NOW)).isInstanceOf(ChartResult.Unavailable::class.java)
        assertThat(repo.chart("NVDA", ChartRange.WEEK, StockFixtures.OPEN_NOW)).isEqualTo(ChartResult.NeedsKey)
    }

    @Test
    fun `5D y 1M se guardan en cache y si falla se ensena el ultimo`() = runTest(UnconfinedTestDispatcher()) {
        chartKey = true
        val repo = repo()
        val now = StockFixtures.OPEN_NOW
        charts.result = Result.success(listOf(PricePoint(1, 10.0), PricePoint(2, 11.0)))
        repo.chart("NVDA", ChartRange.MONTH, now)
        repo.chart("NVDA", ChartRange.MONTH, now.plus(Duration.ofHours(1)))
        assertThat(charts.calls).isEqualTo(1)

        charts.result = Result.failure(StockApiException("Alpha Vantage: cupo gratuito del día agotado", StockApiException.Kind.RATE_LIMIT))
        val later = repo.chart("NVDA", ChartRange.MONTH, now.plus(Duration.ofHours(7)))
        assertThat(charts.calls).isEqualTo(2)
        val data = (later as ChartResult.Ready).data
        assertThat(data.points).hasSize(2)
        assertThat(data.note).contains("cupo gratuito")

        assertThat(repo.chart("GOOGL", ChartRange.WEEK, now)).isInstanceOf(ChartResult.Unavailable::class.java)
    }

    @Test
    fun `1D prefiere las muestras si Alpha Vantage trae una sesion vieja`() = runTest(UnconfinedTestDispatcher()) {
        chartKey = true
        val repo = repo()
        repo.save(StockFixtures.cache())
        val yesterday = NyseCalendar.session(LocalDate.of(2026, 12, 16))!!
        charts.result = Result.success(listOf(PricePoint(yesterday.open.toEpochMilli(), 1.0), PricePoint(yesterday.close.toEpochMilli(), 2.0)))
        val data = (repo.chart("NVDA", ChartRange.DAY, StockFixtures.OPEN_NOW) as ChartResult.Ready).data
        assertThat(data.source).contains("widget")

        val today = NyseCalendar.session(LocalDate.of(2026, 12, 17))!!
        charts.result = Result.success(listOf(PricePoint(today.open.toEpochMilli(), 1.0), PricePoint(StockFixtures.OPEN_NOW.toEpochMilli(), 2.0)))
        val fresh = (repo.chart("GOOGL", ChartRange.DAY, StockFixtures.OPEN_NOW) as ChartResult.Ready).data
        assertThat(fresh.source).contains("Alpha Vantage")
    }
}
