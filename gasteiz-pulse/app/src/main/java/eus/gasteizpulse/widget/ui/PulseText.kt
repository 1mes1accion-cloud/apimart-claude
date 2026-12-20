package eus.gasteizpulse.widget.ui

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.unit.sp
import androidx.glance.GlanceModifier
import androidx.glance.LocalContext
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider

/** Tema con el que se está pintando el widget; lo ponen las raíces de cada vista. */
val LocalWidgetTheme = staticCompositionLocalOf { WidgetThemes.Default }

/**
 * Cuánto crece el texto del widget cuando el usuario sube el tamaño de fuente del sistema.
 *
 * El texto del widget **sí escala** con el sistema (los tamaños están en sp), pero solo hasta el [MAX]: un widget
 * tiene un hueco fijo en la pantalla de inicio y, a partir de ahí, lo que crece no cabe y se recorta o se pisa.
 * La app, en cambio, escala sin límite; tocar el widget la abre.
 */
object TextScale {
    const val MAX = 1.3f
    private const val MIN = 0.85f

    /** Escala con la que se dibuja el texto del widget, dada la del sistema. */
    fun effective(systemScale: Float): Float = systemScale.coerceIn(MIN, MAX)

    /** Escala efectiva en este momento (para repartir el espacio igual que lo hará el dibujo). */
    fun effective(context: Context): Float = effective(context.resources.configuration.fontScale)

    /** Factor que, aplicado a un tamaño en sp, deja el texto en la escala efectiva una vez el sistema aplique la suya. */
    fun correction(systemScale: Float): Float = if (systemScale <= 0f) 1f else effective(systemScale) / systemScale

    /** Con letra grande se omiten las líneas secundarias (por ejemplo, el "2 de 7 hechas hoy"): la principal es la que importa. */
    fun roomy(context: Context): Boolean = effective(context) <= 1.15f
}

/**
 * Sustituto de `androidx.glance.text.Text` que pone la familia tipográfica del tema y limita el escalado
 * del texto del sistema a [TextScale.MAX]. Si el estilo ya trae una fuente propia, se respeta.
 */
@Composable
fun Text(
    text: String,
    modifier: GlanceModifier = GlanceModifier,
    style: TextStyle? = null,
    maxLines: Int = Int.MAX_VALUE,
) {
    val theme = LocalWidgetTheme.current
    val correction = TextScale.correction(LocalContext.current.resources.configuration.fontScale)
    val base = style ?: TextStyle(color = ColorProvider(theme.onBackground))
    val size = base.fontSize?.let { if (it.isSp) (it.value * correction).sp else it }
    androidx.glance.text.Text(
        text = text,
        modifier = modifier,
        style = base.copy(fontSize = size, fontFamily = base.fontFamily ?: theme.fontFamily),
        maxLines = maxLines,
    )
}
