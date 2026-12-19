package eus.gasteizpulse.widget

import android.content.Context
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.datastore.preferences.core.Preferences
import androidx.glance.GlanceId
import androidx.glance.LocalSize
import androidx.glance.appwidget.GlanceAppWidget
import androidx.glance.appwidget.SizeMode
import androidx.glance.appwidget.provideContent
import androidx.glance.currentState
import androidx.glance.state.GlanceStateDefinition
import androidx.glance.state.PreferencesGlanceStateDefinition
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.widget.ui.PulseWidgetContent
import eus.gasteizpulse.widget.ui.WidgetModel
import eus.gasteizpulse.widget.ui.WidgetPalette
import kotlinx.coroutines.flow.first
import java.time.format.DateTimeFormatter
import java.util.Locale

/**
 * El widget. Regla de oro: aquí no se llama nunca a la red; solo se pinta lo que
 * hay en caché (DataStore / Room). Los datos los trae [eus.gasteizpulse.work.PulseRefreshWorker].
 */
class PulseWidget : GlanceAppWidget() {

    override val sizeMode: SizeMode = SizeMode.Responsive(setOf(SMALL, MEDIUM, LARGE))

    override val stateDefinition: GlanceStateDefinition<*> = PreferencesGlanceStateDefinition

    override suspend fun provideGlance(context: Context, id: GlanceId) {
        val container = context.appContainer
        // Valores iniciales leídos antes de componer: el primer dibujo ya sale completo.
        val initialSettings = container.settingsRepository.settings.first()
        val initialStatus = container.refreshStatusStore.status.first()

        provideContent {
            val settings by container.settingsRepository.settings.collectAsState(initialSettings)
            val status by container.refreshStatusStore.status.collectAsState(initialStatus)
            val prefs = currentState<Preferences>()
            val size = LocalSize.current

            val sizeClass = SizeBreakpoints.classify(size.width.value, size.height.value)
            val taps = prefs[WidgetState.VIEW_TAPS] ?: 0
            val views = PulseViews.forSize(sizeClass, settings.layout)
            val (view, index) = PulseViews.select(sizeClass, settings.layout, taps)
            val now = container.clock.instant()

            PulseWidgetContent(
                context = context,
                model = WidgetModel(
                    size = sizeClass,
                    view = view,
                    viewIndex = index,
                    viewCount = views.size,
                    refreshLabel = RefreshLabel.format(status, now, container.zone),
                    dateLabel = DATE.format(now.atZone(container.zone)).replace(".", ""),
                    palette = WidgetPalette.Fog,
                ),
            )
        }
    }

    companion object {
        val SMALL = DpSize(SizeBreakpoints.SMALL_W.dp, SizeBreakpoints.SMALL_H.dp)
        val MEDIUM = DpSize(SizeBreakpoints.WIDE_W.dp, SizeBreakpoints.SMALL_H.dp)
        val LARGE = DpSize(SizeBreakpoints.WIDE_W.dp, SizeBreakpoints.TALL_H.dp)

        private val DATE = DateTimeFormatter.ofPattern("EEE d MMM", Locale.forLanguageTag("es-ES"))
    }
}
