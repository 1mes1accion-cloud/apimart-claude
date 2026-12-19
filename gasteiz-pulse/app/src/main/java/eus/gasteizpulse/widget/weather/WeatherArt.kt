package eus.gasteizpulse.widget.weather

import android.content.Context
import android.graphics.Bitmap
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.unit.DpSize
import eus.gasteizpulse.R
import eus.gasteizpulse.domain.theme.Contrast
import eus.gasteizpulse.domain.weather.WeatherUi
import eus.gasteizpulse.render.DisplayFont
import eus.gasteizpulse.render.DisplayText
import eus.gasteizpulse.render.PaperGrain
import eus.gasteizpulse.render.RibbonRenderer
import eus.gasteizpulse.render.RibbonStyle
import eus.gasteizpulse.render.SceneRenderer
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.widget.ui.WidgetTheme
import kotlin.math.max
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
class WeatherArt(private val context: Context, private val font: DisplayFont = DisplayFont.SPACE_GROTESK) {

    private val density = context.resources.displayMetrics.density
    private val scale = min(density, MAX_SCALE)
    private val fontScale = context.resources.configuration.fontScale.coerceIn(0.85f, 1.6f)

    fun scene(ui: WeatherUi, size: DpSize, style: SceneStyle): Bitmap = runCatching {
        SceneRenderer.render(ui.scene, px(size.width.value), px(size.height.value), style)
    }.getOrElse { fallback(size) }

    /** Temperatura con la tipografía de cartel, coloreada según los grados. */
    fun temperature(
        ui: WeatherUi,
        heightDp: Float,
        font: DisplayFont = this.font,
        /** Fondo sobre el que va; si se indica, el color de la cifra se ajusta para leerse bien. */
        background: Color? = null,
    ): SizedBitmap {
        val typeface = DisplayText.typeface(context, font)
        val sizePx = heightDp * scale / 1.15f * min(fontScale, 1.25f)
        val color = background?.let { Contrast.ensure(ui.temperatureArgb, it.toArgb(), Contrast.UI) } ?: ui.temperatureArgb
        val bitmap = DisplayText.render(ui.temperatureText, typeface, sizePx, color)
        return SizedBitmap(bitmap, bitmap.width / scale, bitmap.height / scale)
    }

    /** Papel con grano del fondo Risograph: un píxel por dp, así el grano se ve grueso como en la imprenta. */
    fun paper(background: Color, size: DpSize): Bitmap = runCatching {
        PaperGrain.render(
            max(1, size.width.value.roundToInt()),
            max(1, size.height.value.roundToInt()),
            background.toArgb(),
        )
    }.getOrElse { fallback(size) }

    fun ribbon(ui: WeatherUi, size: DpSize, theme: WidgetTheme): Bitmap = runCatching {
        RibbonRenderer.render(
            hours = ui.ribbon,
            widthPx = px(size.width.value),
            heightPx = px(size.height.value),
            style = RibbonStyle(
                text = theme.onBackground.toArgb(),
                muted = theme.muted.toArgb(),
                drop = theme.accent.toArgb(),
                typeface = ribbonTypeface(),
                density = scale,
                fontScale = fontScale,
                background = theme.background.copy(alpha = 1f).toArgb(),
            ),
        )
    }.getOrElse { fallback(size) }

    /** Cifras de la cinta: la fuente elegida (Space Grotesk, en su peso medio, que se lee mejor en pequeño). */
    private fun ribbonTypeface() =
        if (font == DisplayFont.SPACE_GROTESK) DisplayText.typeface(context, R.font.space_grotesk_medium)
        else DisplayText.typeface(context, font)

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
