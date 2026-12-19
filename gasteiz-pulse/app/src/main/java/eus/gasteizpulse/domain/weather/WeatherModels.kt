package eus.gasteizpulse.domain.weather

import kotlinx.serialization.Serializable
import java.time.LocalDate
import java.time.LocalDateTime

/**
 * Foto completa del tiempo, ya limpia y lista para pintar. Es lo que se guarda en caché
 * (por eso es serializable) y lo que consumen el widget y la app.
 * Las horas son locales de Vitoria-Gasteiz en formato ISO ("2026-12-19T12:00").
 */
@Serializable
data class WeatherSnapshot(
    /** Momento de la descarga (epoch ms). */
    val fetchedAtMillis: Long,
    val current: CurrentWeather,
    val hourly: List<HourPoint>,
    val daily: List<DayPoint>,
) {
    /** Horas desde la hora actual (incluida) en adelante. */
    fun hoursFrom(now: LocalDateTime, count: Int): List<HourPoint> {
        val start = now.withMinute(0).withSecond(0).withNano(0)
        return hourly.asSequence().filter { !it.dateTime.isBefore(start) }.take(count).toList()
    }

    fun day(date: LocalDate): DayPoint? = daily.firstOrNull { it.localDate == date }
}

@Serializable
data class CurrentWeather(
    val time: String,
    val temperature: Double,
    val apparentTemperature: Double,
    val humidity: Int,
    val isDay: Boolean,
    /** mm en el último intervalo. */
    val precipitation: Double,
    val weatherCode: Int,
    val cloudCover: Int,
    /** km/h. */
    val windSpeed: Double,
    /** Grados de donde viene el viento (0 = norte). */
    val windDirection: Int,
    val windGusts: Double,
) {
    val condition: WeatherCondition get() = WeatherCondition.fromWmo(weatherCode)
    val dateTime: LocalDateTime get() = LocalDateTime.parse(time)
}

@Serializable
data class HourPoint(
    val time: String,
    val temperature: Double,
    /** 0–100, o null si la API no lo da para esa hora. */
    val precipitationProbability: Int?,
    val precipitation: Double,
    val weatherCode: Int,
    val cloudCover: Int,
    /** Metros. */
    val visibility: Double?,
    val windSpeed: Double,
) {
    val dateTime: LocalDateTime get() = LocalDateTime.parse(time)
    val condition: WeatherCondition get() = WeatherCondition.fromWmo(weatherCode)
    val rainChance: Int get() = precipitationProbability ?: 0
}

@Serializable
data class DayPoint(
    val date: String,
    val weatherCode: Int,
    val temperatureMax: Double,
    val temperatureMin: Double,
    val sunrise: String,
    val sunset: String,
    val precipitationProbabilityMax: Int,
    val precipitationSum: Double,
    val windSpeedMax: Double,
) {
    val localDate: LocalDate get() = LocalDate.parse(date)
    val sunriseTime: LocalDateTime get() = LocalDateTime.parse(sunrise)
    val sunsetTime: LocalDateTime get() = LocalDateTime.parse(sunset)
    val condition: WeatherCondition get() = WeatherCondition.fromWmo(weatherCode)
}
