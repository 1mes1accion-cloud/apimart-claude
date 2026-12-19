package eus.gasteizpulse.domain.weather

import java.time.LocalDateTime
import java.time.format.DateTimeFormatter
import kotlin.math.roundToInt

/**
 * La frase con personalidad del widget. Reglas por prioridad: lo primero que se
 * cumple gana (tormenta > nieve > lluvia ahora > lluvia luego > niebla > viento >
 * frío > calor > día bueno > lo que haya).
 */
object WeatherPhrase {

    private val HOUR = DateTimeFormatter.ofPattern("HH:mm")

    /** Probabilidad a partir de la cual una hora cuenta como "de paraguas". */
    private const val WET = 50

    /** Por debajo de esto, una hora cuenta como seca. */
    private const val DRY = 30

    fun build(now: LocalDateTime, snapshot: WeatherSnapshot, current: CurrentConditions): String {
        val next = snapshot.hoursFrom(now, 13)
        val nowHour = next.firstOrNull()
        val coming = next.drop(1)

        // 1. Tormenta encima o en las próximas 3 horas.
        if (current.condition.isStorm) return "Tormenta encima: mejor a cubierto"
        coming.take(3).firstOrNull { it.condition.isStorm && it.rainChance >= 40 }?.let {
            return "Tormenta a las ${HOUR.format(it.dateTime)}: ojo con salir"
        }

        // 2. Nieve ahora o en las próximas 6 horas.
        if (current.condition.precipitation == Precipitation.SNOW) return "Nieva: abrígate y pisa con cuidado"
        coming.take(6).firstOrNull { it.condition.precipitation == Precipitation.SNOW && it.rainChance >= 40 }?.let {
            return "Puede nevar a partir de las ${HOUR.format(it.dateTime)}"
        }

        // 3. Lluvia ahora: ¿hasta cuándo?
        val rainingNow = current.condition.isWet || (nowHour?.rainChance ?: 0) >= WET
        if (rainingNow) {
            val end = coming.firstOrNull { it.rainChance < DRY }
            return if (end != null) {
                "Paraguas sí o sí hasta las ${HOUR.format(end.dateTime)}"
            } else {
                "Paraguas todo el día: hoy no hay tregua"
            }
        }

        // 4. Lluvia en las próximas 12 horas.
        coming.firstOrNull { it.rainChance >= WET }?.let { wet ->
            val inMinutes = java.time.Duration.between(now, wet.dateTime).toMinutes()
            return if (inMinutes <= 60) {
                "Lluvia en camino: paraguas a mano"
            } else {
                "Seco hasta las ${HOUR.format(wet.dateTime)}; luego, paraguas"
            }
        }

        // 5. Niebla.
        if (current.condition.isFog) return "Niebla gasteiztarra: luces cortas y calma"

        // 6. Viento fuerte.
        if (current.windGusts >= 50) {
            return "Rachas de ${current.windGusts.roundToInt()} km/h: hoy el viento manda"
        }

        // 7. Frío.
        if (current.temperature <= 0.0) return "Bajo cero: guantes, gorro y paciencia"
        if (current.apparentTemperature <= 3.0) {
            return "Frío de Gasteiz: sensación de ${TemperatureFormat.degrees(current.apparentTemperature)}"
        }

        // 8. Calor.
        if (current.temperature >= 30.0) return "Calor de verdad: sombra en la Florida y agua"

        // 9. Buen tiempo.
        val clear = current.condition == WeatherCondition.CLEAR || current.condition == WeatherCondition.MAINLY_CLEAR
        if (clear && !current.isDay) return "Noche despejada: estrellas sobre la Catedral"
        if (clear && current.temperature in 14.0..26.0 && current.windSpeed < 25) {
            return "Día redondo para rodar por el Anillo Verde"
        }
        if (clear && current.temperature < 10.0) return "Sol frío: gafas de sol y bufanda"
        if (clear) return "Sol y cielo limpio: aprovecha"

        // 10. Lo demás.
        return when (current.condition) {
            WeatherCondition.PARTLY_CLOUDY -> "Nubes y claros, sin sobresaltos"
            else -> "Cielo gris, pero sin agua a la vista"
        }
    }

    /** Texto cuando aún no hay ningún dato guardado. */
    const val NO_DATA = "Toca ⟳ para cargar el tiempo"
}
