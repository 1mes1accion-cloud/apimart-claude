package eus.gasteizpulse.domain.theme

import kotlin.math.pow
import kotlin.math.roundToInt

/** Cuentas de color sobre enteros ARGB (sin depender de Compose) para cuidar el contraste. */
object Contrast {

    /** Mínimo para texto grande y elementos de interfaz (WCAG 1.4.11). */
    const val UI = 3.0

    /** Mínimo para texto normal (WCAG 1.4.3). */
    const val TEXT = 4.5

    private fun channel(value: Int): Double {
        val c = value / 255.0
        return if (c <= 0.03928) c / 12.92 else ((c + 0.055) / 1.055).pow(2.4)
    }

    /** Luminancia relativa (0 negro, 1 blanco) ignorando la transparencia. */
    fun luminance(argb: Int): Double =
        0.2126 * channel((argb shr 16) and 0xFF) + 0.7152 * channel((argb shr 8) and 0xFF) + 0.0722 * channel(argb and 0xFF)

    /** Relación de contraste WCAG entre dos colores (1 a 21). */
    fun ratio(a: Int, b: Int): Double {
        val la = luminance(a)
        val lb = luminance(b)
        return (maxOf(la, lb) + 0.05) / (minOf(la, lb) + 0.05)
    }

    /** Mezcla [from] hacia [to] en la proporción [t] (0 a 1), conservando la opacidad de [from]. */
    fun mix(from: Int, to: Int, t: Float): Int {
        fun lerp(shift: Int): Int {
            val x = (from shr shift) and 0xFF
            val y = (to shr shift) and 0xFF
            return (x + (y - x) * t).roundToInt().coerceIn(0, 255)
        }
        return (from and 0xFF000000.toInt()) or (lerp(16) shl 16) or (lerp(8) shl 8) or lerp(0)
    }

    /**
     * Devuelve [color] si se lee sobre [background] con al menos [minimum] de contraste; si no, lo
     * aclara (fondo oscuro) u oscurece (fondo claro) poco a poco, sin perder su tono, hasta lograrlo.
     */
    fun ensure(color: Int, background: Int, minimum: Double = UI): Int {
        if (ratio(color, background) >= minimum) return color
        val target = if (luminance(background) < 0.4) WHITE else BLACK
        var t = 0.08f
        while (t <= 1f) {
            val candidate = mix(color, target, t)
            if (ratio(candidate, background) >= minimum) return candidate
            t += 0.08f
        }
        return target or (color and 0xFF000000.toInt())
    }

    /** Texto negro o blanco, el que mejor se lee sobre [background]. */
    fun onColor(background: Int): Int =
        if (ratio(WHITE, background) >= ratio(BLACK, background)) WHITE else BLACK

    private const val WHITE = 0xFFFFFFFF.toInt()
    private const val BLACK = 0xFF000000.toInt()
}
