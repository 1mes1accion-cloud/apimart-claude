package eus.gasteizpulse.render

import android.graphics.Bitmap
import kotlin.math.floor
import kotlin.math.max
import kotlin.math.roundToInt

/**
 * Fondo de papel impreso (tema Risograph): el color base con grano fino, manchas suaves de
 * tinta y alguna motita. Es determinista: el mismo tamaño y color dan siempre la misma imagen,
 * así el widget no "parpadea" al redibujarse.
 */
object PaperGrain {

    private const val FINE = 0.05f
    private const val BLOTCH = 0.035f
    private const val CELL = 26f

    fun render(widthPx: Int, heightPx: Int, base: Int, seed: Int = 11): Bitmap {
        val w = max(widthPx, 1)
        val h = max(heightPx, 1)
        val alpha = base ushr 24
        val r = (base shr 16) and 0xFF
        val g = (base shr 8) and 0xFF
        val b = base and 0xFF
        val pixels = IntArray(w * h)
        for (y in 0 until h) {
            for (x in 0 until w) {
                var k = 1f + (unit(hash(x, y, seed)) - 0.5f) * 2f * FINE + (blotch(x, y, seed) - 0.5f) * 2f * BLOTCH
                // Motitas de tinta, muy pocas.
                if (unit(hash(x, y, seed + 1)) > 0.9985f) k -= 0.16f
                pixels[y * w + x] = (alpha shl 24) or (channel(r, k) shl 16) or (channel(g, k) shl 8) or channel(b, k)
            }
        }
        return Bitmap.createBitmap(pixels, w, h, Bitmap.Config.ARGB_8888)
    }

    private fun channel(value: Int, k: Float) = (value * k).roundToInt().coerceIn(0, 255)

    private fun hash(x: Int, y: Int, seed: Int): Int {
        var h = x * 374761393 + y * 668265263 + seed * 1274126177.toInt()
        h = (h xor (h ushr 13)) * 1274126177.toInt()
        return h xor (h ushr 16)
    }

    private fun unit(hash: Int) = (hash and 0xFFFF) / 65535f

    /** Ruido de valor suave: manchas de tinta más o menos densa. */
    private fun blotch(x: Int, y: Int, seed: Int): Float {
        val fx = x / CELL
        val fy = y / CELL
        val x0 = floor(fx).toInt()
        val y0 = floor(fy).toInt()
        val tx = smooth(fx - x0)
        val ty = smooth(fy - y0)
        val top = lerp(unit(hash(x0, y0, seed + 7)), unit(hash(x0 + 1, y0, seed + 7)), tx)
        val bottom = lerp(unit(hash(x0, y0 + 1, seed + 7)), unit(hash(x0 + 1, y0 + 1, seed + 7)), tx)
        return lerp(top, bottom, ty)
    }

    private fun smooth(t: Float) = t * t * (3 - 2 * t)
    private fun lerp(a: Float, b: Float, t: Float) = a + (b - a) * t
}
