package eus.gasteizpulse.render

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.Typeface
import androidx.annotation.FontRes
import androidx.core.content.res.ResourcesCompat
import eus.gasteizpulse.R
import java.util.concurrent.ConcurrentHashMap
import kotlin.math.ceil
import kotlin.math.max

/** Tipografías incluidas en la app (licencia OFL, ver assets/licenses). */
enum class DisplayFont(@param:FontRes val res: Int, val label: String) {
    SPACE_GROTESK(R.font.space_grotesk_bold, "Space Grotesk"),
    FRAUNCES(R.font.fraunces_black, "Fraunces"),
    BRICOLAGE(R.font.bricolage_grotesque_extrabold, "Bricolage Grotesque"),
    JETBRAINS_MONO(R.font.jetbrains_mono_bold, "JetBrains Mono"),
}

/**
 * Texto "de cartel" convertido en Bitmap. Glance solo admite las familias del sistema,
 * así que la temperatura grande y otros titulares se pintan con nuestra tipografía.
 */
object DisplayText {

    private val cache = ConcurrentHashMap<Int, Typeface>()

    fun typeface(context: Context, font: DisplayFont): Typeface = typeface(context, font.res)

    fun typeface(context: Context, @FontRes res: Int): Typeface = cache.getOrPut(res) {
        runCatching { ResourcesCompat.getFont(context, res) }.getOrNull() ?: Typeface.DEFAULT_BOLD
    }

    /**
     * @param sizePx tamaño de la fuente en píxeles.
     * @param shadow sombra suave para leerse sobre la escena.
     * @return bitmap ajustado al texto (con margen para la sombra).
     */
    fun render(
        text: String,
        typeface: Typeface,
        sizePx: Float,
        color: Int,
        shadow: Boolean = true,
        letterSpacing: Float = -0.03f,
    ): Bitmap {
        val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            this.typeface = typeface
            textSize = sizePx
            this.color = color
            this.letterSpacing = letterSpacing
            if (shadow) setShadowLayer(sizePx * 0.06f, 0f, sizePx * 0.03f, 0x66000000)
        }
        val metrics = paint.fontMetrics
        val pad = if (shadow) sizePx * 0.1f else sizePx * 0.02f
        val width = max(1, ceil(paint.measureText(text) + pad * 2).toInt())
        // Altura de mayúsculas y cifras: sin el hueco de los descendentes para que encaje mejor.
        val ascent = -metrics.ascent * 0.92f
        val height = max(1, ceil(ascent + metrics.descent * 0.35f + pad * 2).toInt())
        val bitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        Canvas(bitmap).drawText(text, pad, pad + ascent, paint)
        return bitmap
    }
}
