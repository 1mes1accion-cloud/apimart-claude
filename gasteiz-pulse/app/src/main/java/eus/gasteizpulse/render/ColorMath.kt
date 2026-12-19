package eus.gasteizpulse.render

import eus.gasteizpulse.domain.weather.TemperatureColor
import kotlin.math.roundToInt

/** Operaciones de color en ARGB empaquetado (Int), sin asignar objetos. */
internal object ColorMath {

    fun lerp(from: Int, to: Int, fraction: Float): Int = TemperatureColor.lerp(from, to, fraction)

    fun alpha(color: Int, alpha: Float): Int {
        val a = (alpha.coerceIn(0f, 1f) * 255).roundToInt()
        return (color and 0x00FFFFFF) or (a shl 24)
    }

    /** Multiplica el alfa actual (útil para colores que ya traen transparencia). */
    fun fade(color: Int, factor: Float): Int {
        val a = ((color ushr 24) * factor.coerceIn(0f, 1f)).roundToInt()
        return (color and 0x00FFFFFF) or (a shl 24)
    }

    fun darken(color: Int, amount: Float): Int = lerp(color, color and 0xFF000000.toInt(), amount)

    fun lighten(color: Int, amount: Float): Int = lerp(color, color or 0x00FFFFFF, amount)

    /** Interpola entre fotogramas clave ordenados por su posición (p. ej. altura del sol). */
    fun keyframes(position: Double, frames: List<Pair<Double, Int>>): Int {
        if (position <= frames.first().first) return frames.first().second
        if (position >= frames.last().first) return frames.last().second
        val i = frames.indexOfFirst { it.first >= position }
        val (p1, c1) = frames[i - 1]
        val (p2, c2) = frames[i]
        return lerp(c1, c2, ((position - p1) / (p2 - p1)).toFloat())
    }

    fun smoothstep(edge0: Float, edge1: Float, x: Float): Float {
        val t = ((x - edge0) / (edge1 - edge0)).coerceIn(0f, 1f)
        return t * t * (3 - 2 * t)
    }
}
