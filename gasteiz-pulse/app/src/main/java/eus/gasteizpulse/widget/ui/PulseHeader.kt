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
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.padding
import androidx.glance.layout.width
import androidx.glance.semantics.contentDescription
import androidx.glance.semantics.semantics
import androidx.glance.text.FontWeight
import androidx.glance.text.Text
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
    palette: WidgetPalette,
    compact: Boolean = false,
) {
    Row(
        modifier = GlanceModifier.fillMaxWidth().padding(horizontal = 12.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Row(
            modifier = GlanceModifier
                .defaultWeight()
                .clickable(actionRunCallback<CycleViewAction>())
                .semantics { contentDescription = "$title. Vista ${viewIndex + 1} de $viewCount. Toca para cambiar de vista" },
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Text(
                text = title,
                maxLines = 1,
                style = TextStyle(
                    color = ColorProvider(palette.onBackground),
                    fontSize = if (compact) 11.sp else 12.sp,
                    fontWeight = FontWeight.Bold,
                ),
            )
            if (viewCount > 1 && !compact) {
                Spacer(GlanceModifier.width(8.dp))
                Text(
                    text = (0 until viewCount).joinToString("") { if (it == viewIndex) "●" else "○" },
                    style = TextStyle(color = ColorProvider(palette.muted), fontSize = 9.sp),
                )
            }
        }
        Box(
            modifier = GlanceModifier
                .clickable(actionRunCallback<RefreshAction>())
                .padding(start = 8.dp)
                .semantics { contentDescription = "Actualizar ahora. $refreshLabel" },
        ) {
            Text(
                text = "⟳ $refreshLabel",
                maxLines = 1,
                style = TextStyle(color = ColorProvider(palette.muted), fontSize = 11.sp),
            )
        }
    }
}
