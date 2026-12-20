package eus.gasteizpulse.widget.weather

import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import eus.gasteizpulse.widget.ui.WidgetMetrics
import kotlin.math.ceil
import kotlin.math.max
import kotlin.math.min

/**
 * Glance no permite medir; para pintar los bitmaps a su tamaño real se calcula aquí
 * el hueco que ocupará cada pieza, con las mismas medidas que usa el layout.
 * Si el cálculo se desvía un poco, las imágenes se recortan o encajan sin deformarse.
 */
object WeatherSlots {

    /** Misma medida que la cabecera que se dibuja. */
    const val HEADER = eus.gasteizpulse.widget.ui.HEADER_HEIGHT
    const val DETAILS_ROW = 40f

    /** Alto de la cabecera más el margen inferior del cuerpo. */
    private fun chrome(m: WidgetMetrics) = HEADER + m.bodyPad

    private fun size(w: Float, h: Float) = DpSize(max(w, 40f).dp, max(h, 40f).dp)

    /** Tarjeta del tiempo en el mediano (mitad izquierda o derecha). */
    fun duoCard(widget: DpSize, m: WidgetMetrics): DpSize =
        size((widget.width.value - m.bodyPad * 2) / 2 - m.cardGap * 2, widget.height.value - chrome(m) - m.cardGap * 2)

    /** Tarjeta a todo el ancho (mediano con un solo módulo). */
    fun wideCard(widget: DpSize, m: WidgetMetrics): DpSize =
        size(widget.width.value - m.bodyPad * 2 - m.cardGap * 2, widget.height.value - chrome(m) - m.cardGap * 2)

    /** Panel grande: filas = protagonista + módulos restantes de dos en dos. */
    fun panelCard(widget: DpSize, moduleCount: Int, hero: Boolean, m: WidgetMetrics): DpSize {
        val rows = 1 + ceil((moduleCount - 1) / 2f).toInt()
        val rowHeight = (widget.height.value - chrome(m)) / rows
        val width = if (hero) widget.width.value - m.bodyPad * 2 else (widget.width.value - m.bodyPad * 2) / 2
        return size(width - m.cardGap * 2, rowHeight - m.cardGap * 2)
    }

    /** Vista ampliada: tarjeta arriba (55 %), fila de datos y cinta debajo. */
    fun focusCard(widget: DpSize, m: WidgetMetrics): DpSize {
        val body = widget.height.value - chrome(m)
        return size(widget.width.value - m.bodyPad * 2 - m.cardGap * 2, body * FOCUS_CARD_SHARE - m.cardGap * 2)
    }

    fun focusRibbon(widget: DpSize, m: WidgetMetrics): DpSize {
        val body = widget.height.value - chrome(m)
        val card = body * FOCUS_CARD_SHARE
        return size(widget.width.value - m.bodyPad * 2 - 16f, body - card - DETAILS_ROW - 8f)
    }

    /** Vista "cinta" del pequeño. */
    fun smallRibbon(widget: DpSize, m: WidgetMetrics): DpSize =
        size(widget.width.value - m.bodyPad * 2 - 8f, widget.height.value - chrome(m) - SMALL_TOP_ROW - SMALL_PHRASE)

    /** Alto de la temperatura grande según el alto de su tarjeta. */
    fun temperatureHeight(card: DpSize, maxDp: Float): Float = min(maxDp, card.height.value * 0.42f).coerceAtLeast(22f)

    const val FOCUS_CARD_SHARE = 0.55f
    const val SMALL_TOP_ROW = 36f
    const val SMALL_PHRASE = 18f
}
