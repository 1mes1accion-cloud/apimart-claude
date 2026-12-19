package eus.gasteizpulse.domain.stocks

import com.google.common.truth.Truth.assertThat
import org.junit.Test
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.LocalTime
import java.time.ZoneId

class NyseCalendarTest {

    private val madrid = ZoneId.of("Europe/Madrid")
    private fun madrid(date: LocalDateTime) = date.atZone(madrid).toInstant()
    private fun day(y: Int, m: Int, d: Int) = LocalDate.of(y, m, d)

    @Test
    fun `festivos de 2026`() {
        val expected = mapOf(
            day(2026, 1, 1) to "Año Nuevo",
            day(2026, 1, 19) to "Martin Luther King",
            day(2026, 2, 16) to "Día de los Presidentes",
            day(2026, 4, 3) to "Viernes Santo",
            day(2026, 5, 25) to "Memorial Day",
            day(2026, 6, 19) to "Juneteenth",
            // El 4 de julio cae en sábado: se cierra el viernes 3.
            day(2026, 7, 3) to "Día de la Independencia",
            day(2026, 9, 7) to "Labor Day",
            day(2026, 11, 26) to "Acción de Gracias",
            day(2026, 12, 25) to "Navidad",
        )
        expected.forEach { (date, name) -> assertThat(NyseCalendar.holiday(date)).isEqualTo(name) }
        assertThat(NyseCalendar.isTradingDay(day(2026, 12, 17))).isTrue()
        assertThat(NyseCalendar.isTradingDay(day(2026, 12, 19))).isFalse() // sábado
    }

    @Test
    fun `Año Nuevo en sabado no se recupera el viernes`() {
        assertThat(NyseCalendar.holiday(day(2028, 1, 1))).isNull()
        assertThat(NyseCalendar.isTradingDay(day(2027, 12, 31))).isTrue()
    }

    @Test
    fun `domingo de Pascua`() {
        assertThat(NyseCalendar.easter(2025)).isEqualTo(day(2025, 4, 20))
        assertThat(NyseCalendar.easter(2026)).isEqualTo(day(2026, 4, 5))
        assertThat(NyseCalendar.easter(2027)).isEqualTo(day(2027, 3, 28))
    }

    @Test
    fun `horario en Madrid, tambien con los cambios de hora desfasados`() {
        val normal = NyseCalendar.session(day(2026, 12, 17))!!
        assertThat(normal.open.atZone(madrid).toLocalTime()).isEqualTo(LocalTime.of(15, 30))
        assertThat(normal.close.atZone(madrid).toLocalTime()).isEqualTo(LocalTime.of(22, 0))
        // EE. UU. adelanta la hora el 8 de marzo y Europa el 29: esas semanas abre a las 14:30.
        assertThat(NyseCalendar.session(day(2026, 3, 10))!!.open.atZone(madrid).toLocalTime()).isEqualTo(LocalTime.of(14, 30))
        // Europa atrasa el 25 de octubre y EE. UU. el 1 de noviembre.
        assertThat(NyseCalendar.session(day(2026, 10, 27))!!.open.atZone(madrid).toLocalTime()).isEqualTo(LocalTime.of(14, 30))
    }

    @Test
    fun `cierres a las 13 de Nueva York`() {
        assertThat(NyseCalendar.isEarlyClose(day(2026, 11, 27))).isTrue()
        assertThat(NyseCalendar.isEarlyClose(day(2026, 12, 24))).isTrue()
        assertThat(NyseCalendar.isEarlyClose(day(2026, 7, 3))).isFalse() // es festivo
        assertThat(NyseCalendar.session(day(2026, 12, 24))!!.close.atZone(madrid).toLocalTime()).isEqualTo(LocalTime.of(19, 0))
    }

    @Test
    fun `etiquetas del estado del mercado`() {
        fun label(at: LocalDateTime): String {
            val now = madrid(at)
            return MarketLabel.of(NyseCalendar.status(now), now, madrid)
        }
        assertThat(label(LocalDateTime.of(2026, 12, 17, 19, 0))).isEqualTo("Abierto · cierra 22:00")
        assertThat(label(LocalDateTime.of(2026, 12, 17, 10, 0))).isEqualTo("Cerrado · abre 15:30")
        assertThat(label(LocalDateTime.of(2026, 12, 17, 23, 0))).isEqualTo("Cerrado · abre mañana 15:30")
        assertThat(label(LocalDateTime.of(2026, 12, 19, 12, 20))).isEqualTo("Cerrado · abre lun 15:30")
        assertThat(label(LocalDateTime.of(2026, 12, 24, 18, 30))).isEqualTo("Abierto · cierre temprano 19:00")
        assertThat(label(LocalDateTime.of(2026, 12, 24, 19, 0))).isEqualTo("Cerrado · abre lun 15:30")
        assertThat(label(LocalDateTime.of(2026, 12, 25, 16, 0))).isEqualTo("Festivo en EE. UU. · abre lun 15:30")
    }
}
