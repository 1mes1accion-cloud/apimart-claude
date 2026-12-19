package eus.gasteizpulse.domain.weather

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.testing.Fixtures
import org.junit.Test
import java.time.LocalDateTime

class WeatherPhraseTest {

    private val snapshot = Fixtures.weatherSnapshot()
    private val noon = LocalDateTime.of(2026, 12, 19, 12, 0)

    private fun phrase(now: LocalDateTime, snap: WeatherSnapshot = snapshot): String {
        val ui = WeatherPresenter.present(snap, now)
        return ui.phrase
    }

    /** Copia del fixture con las horas modificadas a partir de [from]. */
    private fun withHours(transform: (HourPoint) -> HourPoint): WeatherSnapshot =
        snapshot.copy(hourly = snapshot.hourly.map(transform))

    private fun dryNow(code: Int = 3, temperature: Double = 12.0, apparent: Double = 11.0, gusts: Double = 15.0) =
        snapshot.copy(current = snapshot.current.copy(weatherCode = code, temperature = temperature, apparentTemperature = apparent, windGusts = gusts, precipitation = 0.0))

    @Test
    fun `lluvia ahora hasta las 18 (fixture)`() {
        assertThat(phrase(noon)).isEqualTo("Paraguas sí o sí hasta las 18:00")
    }

    @Test
    fun `lluvia todo el dia`() {
        val wet = withHours { it.copy(precipitationProbability = 90, weatherCode = 63) }
        assertThat(phrase(noon, wet)).isEqualTo("Paraguas todo el día: hoy no hay tregua")
    }

    @Test
    fun `seco ahora y lluvia mas tarde`() {
        val later = dryNow().copy(
            hourly = snapshot.hourly.map {
                if (it.dateTime.hour in 12..15 && it.dateTime.dayOfMonth == 19) it.copy(precipitationProbability = 5, weatherCode = 3) else it
            },
        )
        assertThat(phrase(noon, later)).isEqualTo("Seco hasta las 16:00; luego, paraguas")
    }

    @Test
    fun `niebla, frio y buen tiempo`() {
        val dry = withHours { it.copy(precipitationProbability = 0, weatherCode = 0) }
        assertThat(phrase(noon, dry.copy(current = dryNow(code = 45).current))).isEqualTo("Niebla gasteiztarra: luces cortas y calma")
        assertThat(phrase(noon, dry.copy(current = dryNow(code = 3, temperature = -2.0, apparent = -5.0).current)))
            .isEqualTo("Bajo cero: guantes, gorro y paciencia")
        assertThat(phrase(noon, dry.copy(current = dryNow(code = 0, temperature = 21.0, apparent = 21.0).current)))
            .isEqualTo("Día redondo para rodar por el Anillo Verde")
        assertThat(phrase(noon, dry.copy(current = dryNow(code = 3, gusts = 64.0).current)))
            .isEqualTo("Rachas de 64 km/h: hoy el viento manda")
    }

    @Test
    fun `tormenta tiene prioridad`() {
        val storm = snapshot.copy(current = snapshot.current.copy(weatherCode = 95))
        assertThat(phrase(noon, storm)).isEqualTo("Tormenta encima: mejor a cubierto")
    }

    @Test
    fun `sin datos`() {
        val ui = WeatherPresenter.present(null, noon)
        assertThat(ui.hasData).isFalse()
        assertThat(ui.phrase).isEqualTo(WeatherPhrase.NO_DATA)
        assertThat(ui.temperatureText).isEqualTo("—")
    }
}
