package eus.gasteizpulse.widget.ui

import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.glance.GlanceModifier
import androidx.glance.action.clickable
import androidx.glance.appwidget.action.actionRunCallback
import androidx.glance.layout.Alignment
import androidx.glance.layout.Box
import androidx.glance.layout.Row
import androidx.glance.layout.Spacer
import androidx.glance.layout.fillMaxHeight
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.height
import androidx.glance.layout.padding
import androidx.glance.layout.width
import androidx.glance.semantics.contentDescription
import androidx.glance.semantics.semantics
import androidx.glance.text.FontWeight
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider
import eus.gasteizpulse.widget.actions.CycleViewAction
import eus.gasteizpulse.widget.actions.RefreshAction

/**
 * Cabecera común: título (toque = siguiente vista), puntos de vista y botón ⟳.
 *
 * @param title texto de la izquierda.
 * @param viewIndex vista actual (para los puntos ◉○○).
 * @param viewCount total de vistas del tamaño actual.
 * @param refreshLabel texto del estado de actualización ("14:32", "actualizando…", "sin conexión…").
 */
@Composable
fun PulseHeader(
    title: String,
    viewIndex: Int,
    viewCount: Int,
    refreshLabel: String,
    theme: WidgetTheme,
    compact: Boolean = false,
) {
    // Los dos blancos táctiles (cambiar de vista y actualizar) ocupan toda la altura de la franja: un dedo
    // acierta aunque el texto mida solo 15 dp. El relleno va dentro de cada blanco, no fuera.
    Row(
        modifier = GlanceModifier.fillMaxWidth().height(HEIGHT.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Row(
            modifier = GlanceModifier
                .defaultWeight()
                .fillMaxHeight()
                .padding(start = 12.dp)
                .clickable(actionRunCallback<CycleViewAction>())
                .semantics { contentDescription = "$title. Vista ${viewIndex + 1} de $viewCount. Toca para cambiar de vista" },
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Text(
                text = title,
                maxLines = 1,
                style = TextStyle(
                    color = ColorProvider(theme.onBackground),
                    fontSize = if (compact) 11.sp else 12.sp,
                    fontWeight = FontWeight.Bold,
                ),
            )
            if (viewCount > 1 && !compact) {
                Spacer(GlanceModifier.width(8.dp))
                Text(
                    text = (0 until viewCount).joinToString("") { if (it == viewIndex) "●" else "○" },
                    style = TextStyle(color = ColorProvider(theme.muted), fontSize = 9.sp),
                )
            }
        }
        Box(
            modifier = GlanceModifier
                .fillMaxHeight()
                .padding(start = 8.dp, end = 12.dp)
                .clickable(actionRunCallback<RefreshAction>())
                .semantics { contentDescription = "Actualizar ahora. $refreshLabel" },
            contentAlignment = Alignment.CenterEnd,
        ) {
            Text(
                text = "⟳ $refreshLabel",
                maxLines = 1,
                style = TextStyle(color = ColorProvider(theme.muted), fontSize = 11.sp),
            )
        }
    }
}

/** Alto de la cabecera (dp). Los módulos reservan este alto al repartir el espacio. */
const val HEADER_HEIGHT = 34f
private const val HEIGHT = HEADER_HEIGHT
