package eus.gasteizpulse.domain.weather

import kotlin.math.roundToInt

/**
 * Color de la temperatura: de azul glaciar a naranja.
 * Interpola entre puntos fijos; fuera del rango se queda en el extremo.
 * Devuelve ARGB como Int (sin dependencias de Android, para poder testearlo en la JVM).
 */
object TemperatureColor {

    private val stops: List<Pair<Double, Int>> = listOf(
        -5.0 to 0xFF7FD3FF.toInt(), // glaciar
        5.0 to 0xFF9EC9F0.toInt(),  // frío
        12.0 to 0xFFE8EEF2.toInt(), // neutro
        20.0 to 0xFFFFD27A.toInt(), // templado
        28.0 to 0xFFFF9A3C.toInt(), // calor
        35.0 to 0xFFFF6A2B.toInt(), // tórrido
    )

    fun argb(celsius: Double): Int {
        if (celsius <= stops.first().first) return stops.first().second
        if (celsius >= stops.last().first) return stops.last().second
        val upper = stops.indexOfFirst { it.first >= celsius }
        val (t1, c1) = stops[upper - 1]
        val (t2, c2) = stops[upper]
        return lerp(c1, c2, ((celsius - t1) / (t2 - t1)).toFloat())
    }

    fun lerp(from: Int, to: Int, fraction: Float): Int {
        val f = fraction.coerceIn(0f, 1f)
        fun channel(shift: Int): Int {
            val a = (from shr shift) and 0xFF
            val b = (to shr shift) and 0xFF
            return (a + (b - a) * f).roundToInt() and 0xFF
        }
        return (channel(24) shl 24) or (channel(16) shl 16) or (channel(8) shl 8) or channel(0)
    }
}

/** Formato de temperaturas: redondeo, signo menos tipográfico y sin "−0°". */
object TemperatureFormat {
    fun degrees(celsius: Double): String {
        val rounded = Math.round(celsius).toInt()
        return if (rounded < 0) "\u2212${-rounded}°" else "$rounded°"
    }
}
