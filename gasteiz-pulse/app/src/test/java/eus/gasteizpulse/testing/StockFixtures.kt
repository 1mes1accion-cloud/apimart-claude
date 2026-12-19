package eus.gasteizpulse.testing

import eus.gasteizpulse.data.stocks.StockEntry
import eus.gasteizpulse.data.stocks.StocksCache
import eus.gasteizpulse.domain.stocks.NyseCalendar
import eus.gasteizpulse.domain.stocks.PricePoint
import eus.gasteizpulse.domain.stocks.Quote
import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.ZoneId
import javax.crypto.KeyGenerator
import kotlin.random.Random

/** Datos de bolsa de ejemplo (inventados, para tests y vistas previas). */
object StockFixtures {

    val MADRID: ZoneId = ZoneId.of("Europe/Madrid")

    /** Jueves 17-12-2026 a las 19:40 en Madrid (13:40 en Nueva York): mercado abierto. */
    val OPEN_NOW: Instant = LocalDate.of(2026, 12, 17).atTime(19, 40).atZone(MADRID).toInstant()

    /** Clave AES en memoria para sustituir al Keystore en Robolectric. */
    val testKey = KeyGenerator.getInstance("AES").apply { init(256) }.generateKey()

    private data class Spec(val symbol: String, val previousClose: Double, val open: Double, val drift: Double)

    private val specs = listOf(
        Spec("BABA", 128.40, 129.10, -0.012),
        Spec("GOOGL", 241.75, 242.30, 0.009),
        Spec("ORCL", 196.20, 195.10, -0.004),
        Spec("NVDA", 182.35, 183.00, 0.021),
    )

    /** Precios cada 15 min desde la apertura hasta [now] con un paseo aleatorio fijo. */
    fun cache(now: Instant = OPEN_NOW): StocksCache {
        val sessionDate = NyseCalendar.sessionDate(now)
        val session = NyseCalendar.session(sessionDate)!!
        val end = minOf(now, session.close)
        val entries = specs.mapIndexed { i, spec ->
            val random = Random(42 + i)
            val samples = mutableListOf(PricePoint(session.open.toEpochMilli(), spec.open))
            var t = session.open.plus(Duration.ofMinutes(15))
            var price = spec.open
            val steps = Duration.between(session.open, end).toMinutes() / 15
            var step = 1
            while (!t.isAfter(end)) {
                val trend = spec.previousClose * spec.drift / steps.coerceAtLeast(1)
                price += trend + spec.previousClose * 0.0035 * (random.nextDouble() - 0.5) * 2
                samples += PricePoint(t.toEpochMilli(), price)
                t = t.plus(Duration.ofMinutes(15))
                step++
            }
            val last = samples.last().price
            val quote = Quote(
                symbol = spec.symbol,
                price = last,
                change = last - spec.previousClose,
                changePercent = (last - spec.previousClose) / spec.previousClose * 100,
                open = spec.open,
                high = samples.maxOf { it.price },
                low = samples.minOf { it.price },
                previousClose = spec.previousClose,
                atMillis = samples.last().atMillis,
            )
            spec.symbol to StockEntry(quote, samples, sessionDate.toString())
        }.toMap()
        return StocksCache(entries = entries, fetchedAtMillis = end.toEpochMilli())
    }

    fun quote(symbol: String, price: Double, at: Instant, previousClose: Double = 100.0, open: Double = 99.0) = Quote(
        symbol = symbol,
        price = price,
        change = price - previousClose,
        changePercent = (price - previousClose) / previousClose * 100,
        open = open,
        high = maxOf(price, open),
        low = minOf(price, open),
        previousClose = previousClose,
        atMillis = at.toEpochMilli(),
    )
}
