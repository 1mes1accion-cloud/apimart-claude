package eus.gasteizpulse.domain.weather

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.testing.Fixtures
import org.junit.Test
import java.time.LocalDateTime

class WeatherPresenterTest {

    private val snapshot = Fixtures.weatherSnapshot()

    @Test
    fun `datos de ahora y cinta de 12 horas`() {
        val ui = WeatherPresenter.present(snapshot, LocalDateTime.of(2026, 12, 19, 12, 20))

        assertThat(ui.temperatureText).isEqualTo("7°")
        assertThat(ui.feelsLikeText).isEqualTo("Sensación 4°")
        assertThat(ui.conditionLabel).isEqualTo("Lluvia débil")
        assertThat(ui.windText).isEqualTo("17 km/h NO")
        assertThat(ui.sunriseText).isEqualTo("08:41")
        assertThat(ui.minMaxText).isEqualTo("3° / 9°")
        assertThat(ui.ribbon).hasSize(12)
        assertThat(ui.ribbon.first().time).isEqualTo("2026-12-19T12:00")
        assertThat(ui.scene.precipitation).isEqualTo(Precipitation.RAIN)
        assertThat(ui.scene.intensity).isGreaterThan(0.3f)
        assertThat(ui.conditions!!.fromForecast).isFalse()
        assertThat(ui.description).contains("Paraguas")
    }

    @Test
    fun `con la cache vieja, lo de ahora sale de la prevision horaria`() {
        // Tres días después de la descarga, sin red: el cielo y la temperatura siguen la previsión.
        val now = LocalDateTime.of(2026, 12, 21, 9, 30)
        val ui = WeatherPresenter.present(snapshot, now)
        val hour = snapshot.hoursFrom(now, 1).single()

        assertThat(ui.conditions!!.fromForecast).isTrue()
        assertThat(ui.conditions!!.temperature).isEqualTo(hour.temperature)
        assertThat(ui.conditions!!.condition).isEqualTo(hour.condition)
        assertThat(ui.scene.fog).isGreaterThan(0.5f) // día 3 con niebla por la mañana en el fixture
        assertThat(ui.sunriseText).isEqualTo("08:42")
    }

    @Test
    fun `formato de temperaturas`() {
        assertThat(TemperatureFormat.degrees(-0.4)).isEqualTo("0°")
        assertThat(TemperatureFormat.degrees(-3.6)).isEqualTo("\u22124°")
        assertThat(TemperatureFormat.degrees(21.5)).isEqualTo("22°")
    }

    @Test
    fun `rumbos del viento`() {
        assertThat(WeatherPresenter.cardinal(0)).isEqualTo("N")
        assertThat(WeatherPresenter.cardinal(350)).isEqualTo("N")
        assertThat(WeatherPresenter.cardinal(225)).isEqualTo("SO")
        assertThat(WeatherPresenter.cardinal(-30)).isEqualTo("NO")
    }
}
