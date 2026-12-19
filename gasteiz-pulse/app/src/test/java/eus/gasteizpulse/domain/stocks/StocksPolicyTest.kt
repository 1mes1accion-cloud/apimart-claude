package eus.gasteizpulse.domain.stocks

import com.google.common.truth.Truth.assertThat
import org.junit.Test
import java.time.LocalDateTime
import java.time.ZoneId

class StocksPolicyTest {

    private val madrid = ZoneId.of("Europe/Madrid")
    private fun at(d: Int, h: Int, m: Int) = LocalDateTime.of(2026, 12, d, h, m).atZone(madrid).toInstant()

    @Test
    fun `con el mercado abierto, cada 15 minutos`() {
        val now = at(17, 19, 0)
        assertThat(StocksRefreshPolicy.isDue(now, at(17, 18, 50), forced = false)).isFalse()
        assertThat(StocksRefreshPolicy.isDue(now, at(17, 18, 46), forced = false)).isTrue() // 14 min: margen de WorkManager
        assertThat(StocksRefreshPolicy.isDue(now, null, forced = false)).isTrue()
        assertThat(StocksRefreshPolicy.isDue(now, now, forced = true)).isTrue()
    }

    @Test
    fun `una vez tras el cierre y nada mas`() {
        // Cierre a las 22:00; se espera 5 min a que el precio se asiente.
        assertThat(StocksRefreshPolicy.isDue(at(17, 22, 3), at(17, 21, 50), forced = false)).isFalse()
        assertThat(StocksRefreshPolicy.isDue(at(17, 22, 10), at(17, 21, 50), forced = false)).isTrue()
        assertThat(StocksRefreshPolicy.isDue(at(17, 23, 30), at(17, 22, 10), forced = false)).isFalse()
        // Fin de semana: con el cierre del viernes ya guardado no se pide nada.
        assertThat(StocksRefreshPolicy.isDue(at(19, 12, 0), at(18, 22, 20), forced = false)).isFalse()
        // Si el viernes no se pudo, se recupera el sábado.
        assertThat(StocksRefreshPolicy.isDue(at(19, 12, 0), at(18, 21, 40), forced = false)).isTrue()
    }

    @Test
    fun `formatos en castellano`() {
        assertThat(StockFormat.price(142.3)).isEqualTo("142,30\u00A0$")
        assertThat(StockFormat.price(12345.6)).isEqualTo("12.345,60\u00A0$")
        assertThat(StockFormat.change(2.5)).isEqualTo("+2,50\u00A0$")
        assertThat(StockFormat.percent(-0.404)).isEqualTo("\u22120,40\u00A0%")
        assertThat(StockFormat.percent(0.001)).isEqualTo("0,00\u00A0%")
    }
}
