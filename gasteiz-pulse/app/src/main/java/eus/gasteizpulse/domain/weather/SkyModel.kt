package eus.gasteizpulse.domain.weather

import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.ZoneId
import kotlin.math.PI
import kotlin.math.acos
import kotlin.math.cos
import kotlin.math.min
import kotlin.math.sin
import kotlin.math.tan

/** Momento del cielo, de noche cerrada a pleno día. */
enum class SkyPhase { NIGHT, TWILIGHT, GOLDEN, DAY }

/**
 * Estado astronómico simplificado para pintar la escena.
 *
 * @property sunAltitude altura del sol en grados (negativa de noche).
 * @property isMorning true entre la medianoche solar y el mediodía (amanecer vs. atardecer).
 * @property sunProgress 0 = salida, 1 = puesta; null si el sol está bajo el horizonte.
 * @property nightProgress 0 = puesta, 1 = salida siguiente; null de día. Lo usa la luna.
 * @property moonPhase 0 = luna nueva, 0.5 = llena.
 * @property moonIllumination fracción iluminada (0–1).
 * @property starVisibility 0 (ninguna) a 1 (todas), antes de tener en cuenta las nubes.
 */
data class SkyState(
    val sunAltitude: Double,
    val maxSunAltitude: Double,
    val phase: SkyPhase,
    val isMorning: Boolean,
    val sunProgress: Double?,
    val nightProgress: Double?,
    val moonPhase: Double,
    val moonIllumination: Double,
    val starVisibility: Float,
)

/** Horas de salida y puesta del sol (hora local). */
data class SunTimes(val sunrise: LocalDateTime, val sunset: LocalDateTime)

/**
 * Cálculos del cielo. Todo es aproximado (precisión de minutos), más que suficiente
 * para una ilustración; no pretende ser una efeméride.
 */
object SkyModel {

    /** Grados que baja el sol por minuto cerca del horizonte en Vitoria (≈ 9,3°/h). */
    private const val DESCENT_PER_MINUTE = 0.155

    fun compute(now: LocalDateTime, sun: SunTimes, latitude: Double = VITORIA_LAT): SkyState {
        val maxAltitude = 90.0 - latitude + declinationDegrees(now.toLocalDate())
        val sunrise = sun.sunrise
        val sunset = sun.sunset
        val dayMinutes = minutes(sunrise, sunset).coerceAtLeast(1.0)
        val solarNoon = sunrise.plusSeconds((dayMinutes * 30).toLong())

        val altitude: Double
        val sunProgress: Double?
        val nightProgress: Double?
        val isMorning: Boolean

        when {
            !now.isBefore(sunrise) && !now.isAfter(sunset) -> {
                val t = minutes(sunrise, now) / dayMinutes
                altitude = maxAltitude * sin(PI * t)
                sunProgress = t
                nightProgress = null
                isMorning = now.isBefore(solarNoon)
            }

            now.isAfter(sunset) -> {
                // Noche que empieza hoy: hasta la salida de mañana (≈ la de hoy + 1 día).
                val nextSunrise = sunrise.plusDays(1)
                val after = minutes(sunset, now)
                val before = minutes(now, nextSunrise)
                altitude = -min(18.0, DESCENT_PER_MINUTE * min(after, before))
                sunProgress = null
                nightProgress = after / (after + before)
                isMorning = before < after
            }

            else -> {
                // Madrugada: la noche empezó con la puesta de ayer.
                val previousSunset = sunset.minusDays(1)
                val after = minutes(previousSunset, now)
                val before = minutes(now, sunrise)
                altitude = -min(18.0, DESCENT_PER_MINUTE * min(after, before))
                sunProgress = null
                nightProgress = after / (after + before)
                isMorning = before < after
            }
        }

        val (moonPhase, illumination) = moon(now.atZone(MADRID).toInstant())
        return SkyState(
            sunAltitude = altitude,
            maxSunAltitude = maxAltitude,
            phase = phaseFor(altitude),
            isMorning = isMorning,
            sunProgress = sunProgress,
            nightProgress = nightProgress,
            moonPhase = moonPhase,
            moonIllumination = illumination,
            starVisibility = ((-altitude - 4.0) / 10.0).coerceIn(0.0, 1.0).toFloat(),
        )
    }

    fun phaseFor(altitude: Double): SkyPhase = when {
        altitude >= 8.0 -> SkyPhase.DAY
        altitude >= -2.0 -> SkyPhase.GOLDEN
        altitude >= -10.0 -> SkyPhase.TWILIGHT
        else -> SkyPhase.NIGHT
    }

    /**
     * Fase lunar a partir de una luna nueva de referencia (6-1-2000 18:14 UTC)
     * y el mes sinódico medio. Devuelve (fase 0–1, fracción iluminada 0–1).
     */
    fun moon(instant: Instant): Pair<Double, Double> {
        val days = Duration.between(NEW_MOON_REFERENCE, instant).seconds / 86_400.0
        val phase = ((days % SYNODIC_MONTH) + SYNODIC_MONTH) % SYNODIC_MONTH / SYNODIC_MONTH
        val illumination = (1 - cos(2 * PI * phase)) / 2
        return phase to illumination
    }

    /** Declinación solar (fórmula de la NOAA), en grados. */
    fun declinationDegrees(date: LocalDate): Double {
        val g = gamma(date)
        val rad = 0.006918 - 0.399912 * cos(g) + 0.070257 * sin(g) - 0.006758 * cos(2 * g) +
            0.000907 * sin(2 * g) - 0.002697 * cos(3 * g) + 0.00148 * sin(3 * g)
        return Math.toDegrees(rad)
    }

    /**
     * Salida y puesta estimadas (NOAA), para cuando aún no hay datos de Open-Meteo.
     * Error típico: 2–4 minutos.
     */
    fun estimateSunTimes(
        date: LocalDate,
        latitude: Double = VITORIA_LAT,
        longitude: Double = VITORIA_LON,
        zone: ZoneId = MADRID,
    ): SunTimes {
        val g = gamma(date)
        val eqTime = 229.18 * (0.000075 + 0.001868 * cos(g) - 0.032077 * sin(g) -
            0.014615 * cos(2 * g) - 0.040849 * sin(2 * g))
        val decl = Math.toRadians(declinationDegrees(date))
        val lat = Math.toRadians(latitude)
        val cosHa = cos(Math.toRadians(90.833)) / (cos(lat) * cos(decl)) - tan(lat) * tan(decl)
        val ha = Math.toDegrees(acos(cosHa.coerceIn(-1.0, 1.0)))
        val sunriseUtc = 720 - 4 * (longitude + ha) - eqTime
        val sunsetUtc = 720 - 4 * (longitude - ha) - eqTime
        val midnightUtc = date.atStartOfDay(ZoneId.of("UTC"))
        fun local(minutes: Double) = midnightUtc.plusSeconds((minutes * 60).toLong())
            .withZoneSameInstant(zone).toLocalDateTime()
        return SunTimes(local(sunriseUtc), local(sunsetUtc))
    }

    private fun gamma(date: LocalDate): Double = 2 * PI / 365.0 * (date.dayOfYear - 1)

    private fun minutes(from: LocalDateTime, to: LocalDateTime): Double =
        Duration.between(from, to).seconds / 60.0

    const val VITORIA_LAT = 42.8467
    const val VITORIA_LON = -2.6716
    private val MADRID: ZoneId = ZoneId.of("Europe/Madrid")
    private val NEW_MOON_REFERENCE: Instant = Instant.parse("2000-01-06T18:14:00Z")
    private const val SYNODIC_MONTH = 29.530588853
}
