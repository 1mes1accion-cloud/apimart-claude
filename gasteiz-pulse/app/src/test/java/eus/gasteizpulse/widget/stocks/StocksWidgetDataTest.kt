package eus.gasteizpulse.widget.stocks

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.stocks.StocksCache
import eus.gasteizpulse.testing.StockFixtures
import org.junit.Test
import java.time.Duration

class StocksWidgetDataTest {

    @Test
    fun `cuatro filas en orden con su sesion`() {
        val data = StocksWidgetData.build(StockFixtures.cache(), hasKey = true, StockFixtures.OPEN_NOW, StockFixtures.MADRID)
        assertThat(data.rows.map { it.ticker.symbol }).containsExactly("BABA", "GOOGL", "ORCL", "NVDA").inOrder()
        assertThat(data.hasData).isTrue()
        assertThat(data.isOpen).isTrue()
        assertThat(data.statusLabel).isEqualTo("Abierto · cierra 22:00")
        assertThat(data.staleLabel).isNull()
        val nvda = data.rows.last()
        assertThat(nvda.samples.first().atMillis).isEqualTo(nvda.fromMillis)
        assertThat(nvda.toMillis!! - nvda.fromMillis!!).isEqualTo(Duration.ofMinutes(390).toMillis())
    }

    @Test
    fun `sin datos o con datos viejos`() {
        val empty = StocksWidgetData.build(StocksCache(), hasKey = false, StockFixtures.OPEN_NOW, StockFixtures.MADRID)
        assertThat(empty.hasData).isFalse()
        assertThat(empty.rows).hasSize(4)
        assertThat(empty.staleLabel).isNull()

        // Con el mercado abierto, una hora sin datos nuevos ya se avisa.
        val later = StockFixtures.OPEN_NOW.plus(Duration.ofHours(1))
        val stale = StocksWidgetData.build(StockFixtures.cache(), hasKey = true, later, StockFixtures.MADRID)
        assertThat(stale.staleLabel).isEqualTo("hace 1 h")
    }
}
