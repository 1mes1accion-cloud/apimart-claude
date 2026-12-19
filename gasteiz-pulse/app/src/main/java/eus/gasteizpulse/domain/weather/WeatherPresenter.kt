package eus.gasteizpulse.domain.weather

import java.time.Duration
import java.time.LocalDateTime
import java.time.format.DateTimeFormatter
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * Condiciones "de ahora". Si la caché es vieja (sin red un buen rato), se toman de la
 * previsión horaria para la hora actual: así la escena sigue al día aunque no haya red.
 */
data class CurrentConditions(
    val temperature: Double,
    val apparentTemperature: Double,
    val humidity: Int,
    val isDay: Boolean,
    val precipitation: Double,
    val condition: WeatherCondition,
    val cloudCover: Int,
    val windSpeed: Double,
    val windDirection: Int,
    val windGusts: Double,
    val visibility: Double?,
    /** true si sale de la previsión horaria y no de la observación actual. */
    val fromForecast: Boolean,
)

/** Todo lo que necesita el pintor de la escena. */
data class SceneInput(
    val sky: SkyState,
    /** 0–100. */
    val cloudCover: Int,
    val precipitation: Precipitation,
    /** 0–1: densidad de la lluvia o la nieve. */
    val intensity: Float,
    /** 0–1: cantidad de niebla. */
    val fog: Float,
    val storm: Boolean,
    /** km/h. */
    val windSpeed: Double,
    /** Grados de donde viene el viento. */
    val windFromDegrees: Int,
    /** Minuto del día: hace que las nubes se desplacen entre refrescos. */
    val minuteOfDay: Int,
    /** Semilla estable por día: mismas nubes y estrellas durante la jornada. */
    val seed: Long,
)

/** Modelo listo para pintar en el widget y en la app. */
data class WeatherUi(
    val hasData: Boolean,
    val conditions: CurrentConditions?,
    val temperatureText: String,
    val temperatureArgb: Int,
    val feelsLikeText: String,
    val conditionLabel: String,
    val phrase: String,
    val humidityText: String,
    val windText: String,
    val sunriseText: String,
    val sunsetText: String,
    val minMaxText: String,
    /** Próximas 12 horas (puede tener menos si la caché es vieja). */
    val ribbon: List<HourPoint>,
    val scene: SceneInput,
    /** Descripción completa para lectores de pantalla. */
    val description: String,
)

object WeatherPresenter {

    private val HOUR = DateTimeFormatter.ofPattern("HH:mm")

    /** Pasado este tiempo, la observación "actual" se sustituye por la previsión horaria. */
    private val CURRENT_MAX_AGE: Duration = Duration.ofMinutes(75)

    fun present(snapshot: WeatherSnapshot?, now: LocalDateTime): WeatherUi {
        val today = now.toLocalDate()
        val sunTimes = snapshot?.day(today)?.let { SunTimes(it.sunriseTime, it.sunsetTime) }
            ?: SkyModel.estimateSunTimes(today)
        val sky = SkyModel.compute(now, sunTimes)
        val seed = today.toEpochDay()
        val minuteOfDay = now.hour * 60 + now.minute

        if (snapshot == null) {
            return WeatherUi(
                hasData = false,
                conditions = null,
                temperatureText = "—",
                temperatureArgb = TemperatureColor.argb(12.0),
                feelsLikeText = "",
                conditionLabel = "Sin datos aún",
                phrase = WeatherPhrase.NO_DATA,
                humidityText = "—",
                windText = "—",
                sunriseText = HOUR.format(sunTimes.sunrise),
                sunsetText = HOUR.format(sunTimes.sunset),
                minMaxText = "",
                ribbon = emptyList(),
                scene = SceneInput(
                    sky = sky, cloudCover = 55, precipitation = Precipitation.NONE, intensity = 0f,
                    fog = 0f, storm = false, windSpeed = 8.0, windFromDegrees = 270,
                    minuteOfDay = minuteOfDay, seed = seed,
                ),
                description = "Tiempo en Vitoria-Gasteiz: sin datos todavía. Toca actualizar.",
            )
        }

        val conditions = conditionsAt(snapshot, now, sky)
        val condition = conditions.condition
        val day = snapshot.day(today)
        val phrase = WeatherPhrase.build(now, snapshot, conditions)
        val temperatureText = TemperatureFormat.degrees(conditions.temperature)
        val feels = TemperatureFormat.degrees(conditions.apparentTemperature)
        val wind = "${conditions.windSpeed.roundToInt()} km/h ${cardinal(conditions.windDirection)}"
        val minMax = day?.let {
            "${TemperatureFormat.degrees(it.temperatureMin)} / ${TemperatureFormat.degrees(it.temperatureMax)}"
        }.orEmpty()

        // Intensidad: la del código WMO, reforzada si la precipitación medida es alta.
        val measured = (conditions.precipitation / 4.0).toFloat().coerceIn(0f, 1f)
        val intensity = if (condition.isWet) max(condition.intensity, measured) else 0f
        val fog = when {
            condition.isFog -> 0.85f
            (conditions.visibility ?: Double.MAX_VALUE) < 1_000 -> 0.7f
            (conditions.visibility ?: Double.MAX_VALUE) < 5_000 -> 0.35f
            else -> 0f
        }

        return WeatherUi(
            hasData = true,
            conditions = conditions,
            temperatureText = temperatureText,
            temperatureArgb = TemperatureColor.argb(conditions.temperature),
            feelsLikeText = "Sensación $feels",
            conditionLabel = condition.label,
            phrase = phrase,
            humidityText = "${conditions.humidity} %",
            windText = wind,
            sunriseText = HOUR.format(sunTimes.sunrise),
            sunsetText = HOUR.format(sunTimes.sunset),
            minMaxText = minMax,
            ribbon = snapshot.hoursFrom(now, 12),
            scene = SceneInput(
                sky = sky,
                cloudCover = conditions.cloudCover,
                precipitation = condition.precipitation,
                intensity = intensity,
                fog = fog,
                storm = condition.isStorm,
                windSpeed = conditions.windSpeed,
                windFromDegrees = conditions.windDirection,
                minuteOfDay = minuteOfDay,
                seed = seed,
            ),
            description = "Tiempo en Vitoria-Gasteiz: $temperatureText, ${condition.label.lowercase()}, " +
                "sensación $feels, viento $wind. $phrase.",
        )
    }

    /** Observación actual si es reciente; si no, la previsión de la hora en curso. */
    fun conditionsAt(snapshot: WeatherSnapshot, now: LocalDateTime, sky: SkyState): CurrentConditions {
        val c = snapshot.current
        val hour = snapshot.hoursFrom(now, 1).firstOrNull()
        val age = Duration.between(c.dateTime, now)
        if (hour == null || age < CURRENT_MAX_AGE) {
            return CurrentConditions(
                temperature = c.temperature,
                apparentTemperature = c.apparentTemperature,
                humidity = c.humidity,
                isDay = c.isDay,
                precipitation = c.precipitation,
                condition = c.condition,
                cloudCover = c.cloudCover,
                windSpeed = c.windSpeed,
                windDirection = c.windDirection,
                windGusts = c.windGusts,
                visibility = hour?.visibility,
                fromForecast = false,
            )
        }
        // La sensación térmica no viene por horas: se desplaza igual que la temperatura.
        val delta = hour.temperature - c.temperature
        return CurrentConditions(
            temperature = hour.temperature,
            apparentTemperature = c.apparentTemperature + delta,
            humidity = c.humidity,
            isDay = sky.sunAltitude > -0.83,
            precipitation = hour.precipitation,
            condition = hour.condition,
            cloudCover = hour.cloudCover,
            windSpeed = hour.windSpeed,
            windDirection = c.windDirection,
            windGusts = max(c.windGusts * min(1.0, hour.windSpeed / max(1.0, c.windSpeed)), hour.windSpeed),
            visibility = hour.visibility,
            fromForecast = true,
        )
    }

    /** Rumbo en castellano (de dónde sopla). */
    fun cardinal(degrees: Int): String {
        val names = listOf("N", "NE", "E", "SE", "S", "SO", "O", "NO")
        return names[Math.floorMod(Math.floor((degrees + 22.5) / 45.0).toInt(), 8)]
    }
}
