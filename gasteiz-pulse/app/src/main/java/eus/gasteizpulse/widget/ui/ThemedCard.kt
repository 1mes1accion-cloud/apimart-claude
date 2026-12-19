package eus.gasteizpulse.widget.ui

import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.dp
import androidx.glance.GlanceModifier
import androidx.glance.appwidget.cornerRadius
import androidx.glance.background
import androidx.glance.layout.Box
import androidx.glance.layout.Column
import androidx.glance.layout.ColumnScope
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.padding
import eus.gasteizpulse.data.settings.PulseModule
import kotlin.math.max

/**
 * Marco del tema alrededor de una tarjeta: el margen exterior, la sombra dura (Risograph) y
 * los aros (el brillo de Neón, el canto de Pastel…). Glance no sabe dibujar bordes, así que
 * cada aro es una capa redondeada un poco más pequeña que la anterior.
 *
 * @param content recibe el radio de esquina que le toca al interior, ya descontados los aros.
 */
@Composable
fun CardFrame(
    theme: WidgetTheme,
    modifier: GlanceModifier = GlanceModifier,
    content: @Composable (innerRadius: Float) -> Unit,
) {
    val shadow = theme.hardShadow
    val offset = theme.shadowOffset
    Box(modifier = modifier.padding(theme.metrics.cardGap.dp)) {
        if (shadow != null) {
            // La sombra es la misma tarjeta desplazada hacia abajo y a la derecha.
            Box(modifier = GlanceModifier.fillMaxSize().padding(start = offset.dp, top = offset.dp)) {
                Box(modifier = GlanceModifier.fillMaxSize().cornerRadius(theme.cornerRadius.dp).background(shadow)) {}
            }
        }
        Box(modifier = GlanceModifier.fillMaxSize().padding(end = offset.dp, bottom = offset.dp)) {
            Rings(theme.borders, theme.cornerRadius, content)
        }
    }
}

@Composable
private fun Rings(rings: List<CardBorder>, radius: Float, content: @Composable (Float) -> Unit) {
    if (rings.isEmpty()) {
        content(radius)
        return
    }
    val ring = rings.first()
    Box(
        modifier = GlanceModifier
            .fillMaxSize()
            .cornerRadius(radius.dp)
            .background(ring.color)
            .padding(ring.width.dp),
    ) {
        Rings(rings.drop(1), max(radius - ring.width, 0f), content)
    }
}

/**
 * Tarjeta de un módulo: marco del tema, relleno propio del módulo y el aire interior que
 * marca la densidad. El contenido se coloca en una columna.
 */
@Composable
fun ThemedCard(
    theme: WidgetTheme,
    module: PulseModule,
    modifier: GlanceModifier = GlanceModifier,
    content: @Composable ColumnScope.() -> Unit,
) {
    CardFrame(theme, modifier) { innerRadius ->
        Column(
            modifier = GlanceModifier
                .fillMaxSize()
                .cornerRadius(innerRadius.dp)
                .background(theme.surfaceFor(module))
                .padding(horizontal = theme.innerPadH.dp, vertical = theme.innerPadV.dp),
            content = content,
        )
    }
}
