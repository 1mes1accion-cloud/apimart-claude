package eus.gasteizpulse.widget.weather

import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import kotlin.math.ceil
import kotlin.math.max
import kotlin.math.min

/**
 * Glance no permite medir; para pintar los bitmaps a su tamaño real se calcula aquí
 * el hueco que ocupará cada pieza, con las mismas medidas que usa el layout.
 * Si el cálculo se desvía un poco, las imágenes se recortan o encajan sin deformarse.
 */
object WeatherSlots {

    const val HEADER = 34f
    const val BODY_PAD = 6f
    const val CARD_GAP = 4f
    const val DETAILS_ROW = 40f

    /** Alto de la cabecera más el margen inferior del cuerpo. */
    private const val CHROME = HEADER + BODY_PAD

    private fun size(w: Float, h: Float) = DpSize(max(w, 40f).dp, max(h, 40f).dp)

    /** Tarjeta del tiempo en el mediano (mitad izquierda o derecha). */
    fun duoCard(widget: DpSize): DpSize =
        size((widget.width.value - BODY_PAD * 2) / 2 - CARD_GAP * 2, widget.height.value - CHROME - CARD_GAP * 2)

    /** Tarjeta a todo el ancho (mediano con un solo módulo). */
    fun wideCard(widget: DpSize): DpSize =
        size(widget.width.value - BODY_PAD * 2 - CARD_GAP * 2, widget.height.value - CHROME - CARD_GAP * 2)

    /** Panel grande: filas = protagonista + módulos restantes de dos en dos. */
    fun panelCard(widget: DpSize, moduleCount: Int, hero: Boolean): DpSize {
        val rows = 1 + ceil((moduleCount - 1) / 2f).toInt()
        val rowHeight = (widget.height.value - CHROME) / rows
        val width = if (hero) widget.width.value - BODY_PAD * 2 else (widget.width.value - BODY_PAD * 2) / 2
        return size(width - CARD_GAP * 2, rowHeight - CARD_GAP * 2)
    }

    /** Vista ampliada: tarjeta arriba (55 %), fila de datos y cinta debajo. */
    fun focusCard(widget: DpSize): DpSize {
        val body = widget.height.value - CHROME
        return size(widget.width.value - BODY_PAD * 2 - CARD_GAP * 2, body * FOCUS_CARD_SHARE - CARD_GAP * 2)
    }

    fun focusRibbon(widget: DpSize): DpSize {
        val body = widget.height.value - CHROME
        val card = body * FOCUS_CARD_SHARE
        return size(widget.width.value - BODY_PAD * 2 - 16f, body - card - DETAILS_ROW - 8f)
    }

    /** Vista "cinta" del pequeño. */
    fun smallRibbon(widget: DpSize): DpSize =
        size(widget.width.value - BODY_PAD * 2 - 8f, widget.height.value - CHROME - SMALL_TOP_ROW - SMALL_PHRASE)

    /** Alto de la temperatura grande según el alto de su tarjeta. */
    fun temperatureHeight(card: DpSize, maxDp: Float): Float = min(maxDp, card.height.value * 0.42f).coerceAtLeast(22f)

    const val FOCUS_CARD_SHARE = 0.55f
    const val SMALL_TOP_ROW = 36f
    const val SMALL_PHRASE = 18f
}
