package eus.gasteizpulse.widget.weather

import android.content.Context
import android.graphics.Bitmap
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.unit.DpSize
import eus.gasteizpulse.R
import eus.gasteizpulse.domain.weather.WeatherUi
import eus.gasteizpulse.render.DisplayFont
import eus.gasteizpulse.render.DisplayText
import eus.gasteizpulse.render.RibbonRenderer
import eus.gasteizpulse.render.RibbonStyle
import eus.gasteizpulse.render.SceneRenderer
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.widget.ui.WidgetPalette
import kotlin.math.min
import kotlin.math.roundToInt

/** Bitmap y el tamaño en dp al que debe mostrarse. */
data class SizedBitmap(val bitmap: Bitmap, val widthDp: Float, val heightDp: Float)

/**
 * Fabrica las imágenes del módulo del tiempo para el widget: escena, temperatura
 * grande y cinta de 12 horas.
 *
 * La escala se limita a 2× para no pasarse del presupuesto de memoria de los
 * RemoteViews (el sistema rechaza widgets con demasiados píxeles).
 */
class WeatherArt(private val context: Context) {

    private val density = context.resources.displayMetrics.density
    private val scale = min(density, MAX_SCALE)
    private val fontScale = context.resources.configuration.fontScale.coerceIn(0.85f, 1.6f)

    fun scene(ui: WeatherUi, size: DpSize, style: SceneStyle): Bitmap = runCatching {
        SceneRenderer.render(ui.scene, px(size.width.value), px(size.height.value), style)
    }.getOrElse { fallback(size) }

    /** Temperatura con la tipografía de cartel, coloreada según los grados. */
    fun temperature(ui: WeatherUi, heightDp: Float, font: DisplayFont = DisplayFont.SPACE_GROTESK): SizedBitmap {
        val typeface = DisplayText.typeface(context, font)
        val sizePx = heightDp * scale / 1.15f * min(fontScale, 1.25f)
        val bitmap = DisplayText.render(ui.temperatureText, typeface, sizePx, ui.temperatureArgb)
        return SizedBitmap(bitmap, bitmap.width / scale, bitmap.height / scale)
    }

    fun ribbon(ui: WeatherUi, size: DpSize, palette: WidgetPalette): Bitmap = runCatching {
        RibbonRenderer.render(
            hours = ui.ribbon,
            widthPx = px(size.width.value),
            heightPx = px(size.height.value),
            style = RibbonStyle(
                text = palette.onBackground.toArgb(),
                muted = palette.muted.toArgb(),
                drop = palette.accent.toArgb(),
                typeface = DisplayText.typeface(context, R.font.space_grotesk_medium),
                density = scale,
                fontScale = fontScale,
            ),
        )
    }.getOrElse { fallback(size) }

    private fun px(dp: Float) = (dp * scale).roundToInt().coerceAtLeast(1)

    /** Si algo falla al pintar, mejor un degradado que un widget roto. */
    private fun fallback(size: DpSize): Bitmap =
        Bitmap.createBitmap(px(size.width.value), px(size.height.value), Bitmap.Config.ARGB_8888).apply {
            eraseColor(0xFF2B3442.toInt())
        }

    companion object {
        const val MAX_SCALE = 2f
    }
}
