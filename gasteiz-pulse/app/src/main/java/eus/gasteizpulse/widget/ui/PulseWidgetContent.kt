package eus.gasteizpulse.widget.ui

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.dp
import androidx.glance.GlanceModifier
import androidx.glance.appwidget.cornerRadius
import androidx.glance.background
import androidx.glance.layout.Column
import androidx.glance.layout.Row
import androidx.glance.layout.fillMaxHeight
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.padding
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.widget.PulseView
import eus.gasteizpulse.widget.SizeClass

/** Todo lo que necesita el widget para pintarse; se calcula fuera de la composición. */
data class WidgetModel(
    val size: SizeClass,
    val view: PulseView,
    val viewIndex: Int,
    val viewCount: Int,
    val refreshLabel: String,
    val dateLabel: String,
    val palette: WidgetPalette,
)

/** Raíz del widget: fondo, cabecera y la vista actual. */
@Composable
fun PulseWidgetContent(context: Context, model: WidgetModel) {
    val palette = model.palette
    Column(
        modifier = GlanceModifier
            .fillMaxSize()
            .cornerRadius(24.dp)
            .background(palette.background),
    ) {
        val title = when (model.size) {
            SizeClass.SMALL -> "GASTEIZ"
            else -> "GASTEIZ PULSE · ${model.dateLabel}"
        }
        PulseHeader(
            title = title,
            viewIndex = model.viewIndex,
            viewCount = model.viewCount,
            refreshLabel = model.refreshLabel,
            palette = palette,
            compact = model.size == SizeClass.SMALL,
        )
        val body = GlanceModifier.fillMaxWidth().defaultWeight().padding(start = 6.dp, end = 6.dp, bottom = 6.dp)
        when (val view = model.view) {
            PulseView.WeatherScene, PulseView.WeatherRibbon ->
                ModulePlaceholder(context, PulseModule.WEATHER, palette, body)

            is PulseView.Single -> ModulePlaceholder(context, view.module, palette, body)
            is PulseView.Focus -> ModulePlaceholder(context, view.module, palette, body)

            is PulseView.Duo -> Row(modifier = body) {
                ModulePlaceholder(context, view.primary, palette, GlanceModifier.defaultWeight().fillMaxHeight())
                ModulePlaceholder(context, view.secondary, palette, GlanceModifier.defaultWeight().fillMaxHeight())
            }

            is PulseView.Panel -> PanelLayout(context, view.modules, palette, body)
        }
    }
}

/**
 * Panel grande: el primer módulo ocupa una franja completa arriba y el resto se
 * reparte debajo (de dos en dos), siguiendo el orden elegido.
 */
@Composable
private fun PanelLayout(context: Context, modules: List<PulseModule>, palette: WidgetPalette, modifier: GlanceModifier) {
    Column(modifier = modifier) {
        val hero = modules.first()
        val rest = modules.drop(1)
        ModulePlaceholder(context, hero, palette, GlanceModifier.fillMaxWidth().defaultWeight())
        rest.chunked(2).forEach { pair ->
            Row(modifier = GlanceModifier.fillMaxWidth().defaultWeight()) {
                pair.forEach { module ->
                    ModulePlaceholder(context, module, palette, GlanceModifier.defaultWeight().fillMaxHeight())
                }
            }
        }
    }
}
