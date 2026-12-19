package eus.gasteizpulse.data.weather

import eus.gasteizpulse.domain.weather.CurrentWeather
import eus.gasteizpulse.domain.weather.DayPoint
import eus.gasteizpulse.domain.weather.HourPoint
import eus.gasteizpulse.domain.weather.WeatherSnapshot

/**
 * Convierte la respuesta de Open-Meteo en el modelo de la app.
 * Tolera huecos: una hora sin temperatura se descarta; sin probabilidad de lluvia, queda null.
 */
object WeatherMapper {

    fun toSnapshot(dto: OpenMeteoResponse, fetchedAtMillis: Long): WeatherSnapshot {
        val c = dto.current
        val current = CurrentWeather(
            time = c.time,
            temperature = c.temperature,
            apparentTemperature = c.apparentTemperature,
            humidity = c.humidity,
            isDay = c.isDay == 1,
            precipitation = c.precipitation,
            weatherCode = c.weatherCode,
            cloudCover = c.cloudCover,
            windSpeed = c.windSpeed,
            windDirection = c.windDirection,
            windGusts = c.windGusts,
        )

        val h = dto.hourly
        val hourly = h.time.indices.mapNotNull { i ->
            val temperature = h.temperature.getOrNull(i) ?: return@mapNotNull null
            HourPoint(
                time = h.time[i],
                temperature = temperature,
                precipitationProbability = h.precipitationProbability.getOrNull(i),
                precipitation = h.precipitation.getOrNull(i) ?: 0.0,
                weatherCode = h.weatherCode.getOrNull(i) ?: c.weatherCode,
                cloudCover = h.cloudCover.getOrNull(i) ?: 0,
                visibility = h.visibility.getOrNull(i),
                windSpeed = h.windSpeed.getOrNull(i) ?: 0.0,
            )
        }

        val d = dto.daily
        val daily = d.time.indices.mapNotNull { i ->
            val max = d.temperatureMax.getOrNull(i) ?: return@mapNotNull null
            val min = d.temperatureMin.getOrNull(i) ?: return@mapNotNull null
            val sunrise = d.sunrise.getOrNull(i) ?: return@mapNotNull null
            val sunset = d.sunset.getOrNull(i) ?: return@mapNotNull null
            DayPoint(
                date = d.time[i],
                weatherCode = d.weatherCode.getOrNull(i) ?: 3,
                temperatureMax = max,
                temperatureMin = min,
                sunrise = sunrise,
                sunset = sunset,
                precipitationProbabilityMax = d.precipitationProbabilityMax.getOrNull(i) ?: 0,
                precipitationSum = d.precipitationSum.getOrNull(i) ?: 0.0,
                windSpeedMax = d.windSpeedMax.getOrNull(i) ?: 0.0,
            )
        }

        return WeatherSnapshot(fetchedAtMillis = fetchedAtMillis, current = current, hourly = hourly, daily = daily)
    }
}
