package eus.gasteizpulse.widget.ui

import androidx.compose.runtime.Composable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.glance.GlanceModifier
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider

/** Tema con el que se está pintando el widget; lo ponen las raíces de cada vista. */
val LocalWidgetTheme = staticCompositionLocalOf { WidgetThemes.Default }

/**
 * Sustituto de `androidx.glance.text.Text` que pone la familia tipográfica del tema.
 * Si el estilo ya trae una fuente propia, se respeta.
 */
@Composable
fun Text(
    text: String,
    modifier: GlanceModifier = GlanceModifier,
    style: TextStyle? = null,
    maxLines: Int = Int.MAX_VALUE,
) {
    val theme = LocalWidgetTheme.current
    val base = style ?: TextStyle(color = ColorProvider(theme.onBackground))
    androidx.glance.text.Text(
        text = text,
        modifier = modifier,
        style = base.copy(fontFamily = base.fontFamily ?: theme.fontFamily),
        maxLines = maxLines,
    )
}
