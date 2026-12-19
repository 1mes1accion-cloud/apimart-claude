package eus.gasteizpulse.data.weather

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.domain.weather.WeatherCondition
import eus.gasteizpulse.testing.Fixtures
import org.junit.Test

class OpenMeteoParsingTest {

    @Test
    fun `parsea la respuesta completa de Open-Meteo`() {
        val dto = Fixtures.openMeteo()

        assertThat(dto.timezone).isEqualTo("Europe/Madrid")
        assertThat(dto.current.temperature).isEqualTo(7.4)
        assertThat(dto.current.weatherCode).isEqualTo(61)
        assertThat(dto.hourly.time).hasSize(168)
        assertThat(dto.daily.time).hasSize(7)
        // La última probabilidad viene a null en el fixture (fin del horizonte).
        assertThat(dto.hourly.precipitationProbability.last()).isNull()
    }

    @Test
    fun `el mapper conserva horas sin probabilidad y descarta las que no tienen temperatura`() {
        val dto = Fixtures.openMeteo()
        val broken = dto.copy(hourly = dto.hourly.copy(temperature = dto.hourly.temperature.toMutableList().also { it[5] = null }))

        val snapshot = WeatherMapper.toSnapshot(broken, fetchedAtMillis = 0L)

        assertThat(snapshot.hourly).hasSize(167)
        assertThat(snapshot.hourly.last().precipitationProbability).isNull()
        assertThat(snapshot.hourly.last().rainChance).isEqualTo(0)
        assertThat(snapshot.current.condition).isEqualTo(WeatherCondition.RAIN_LIGHT)
        assertThat(snapshot.daily.first().sunrise).isEqualTo("2026-12-19T08:41")
    }

    @Test
    fun `parsea el error de limite diario`() {
        val error = HttpClientFactory.json.decodeFromString(
            OpenMeteoError.serializer(),
            Fixtures.text("open_meteo_error_limit.json"),
        )
        assertThat(error.error).isTrue()
        assertThat(error.reason).contains("Daily API request limit exceeded")
    }

    @Test
    fun `la instantanea sobrevive a un viaje de ida y vuelta en JSON`() {
        val cache = WeatherCache(snapshot = Fixtures.weatherSnapshot(), lastError = "x")
        val json = HttpClientFactory.json.encodeToString(WeatherCache.serializer(), cache)
        assertThat(HttpClientFactory.json.decodeFromString(WeatherCache.serializer(), json)).isEqualTo(cache)
    }
}
