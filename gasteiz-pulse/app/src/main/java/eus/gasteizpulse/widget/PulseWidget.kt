package eus.gasteizpulse.widget

import android.content.Context
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.datastore.preferences.core.Preferences
import androidx.glance.GlanceId
import androidx.glance.LocalSize
import androidx.glance.appwidget.GlanceAppWidget
import androidx.glance.appwidget.GlanceAppWidgetManager
import androidx.glance.appwidget.SizeMode
import androidx.glance.appwidget.provideContent
import androidx.glance.currentState
import androidx.glance.state.GlanceStateDefinition
import androidx.glance.state.PreferencesGlanceStateDefinition
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.domain.weather.WeatherPresenter
import eus.gasteizpulse.widget.ideas.IdeaWidgetData
import eus.gasteizpulse.widget.stocks.StocksWidgetData
import eus.gasteizpulse.widget.tasks.TasksWidgetData
import eus.gasteizpulse.widget.ui.PulseWidgetContent
import eus.gasteizpulse.widget.ui.WidgetModel
import eus.gasteizpulse.widget.ui.WidgetThemes
import eus.gasteizpulse.widget.weather.WeatherArt
import eus.gasteizpulse.widget.weather.WeatherWidgetData
import java.time.Duration
import java.time.Instant
import java.time.LocalDateTime
import java.time.format.DateTimeFormatter
import java.util.Locale
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.map

/**
 * El widget. Regla de oro: aquí no se llama nunca a la red; solo se pinta lo que
 * hay en caché (DataStore / Room). Los datos los trae [eus.gasteizpulse.work.PulseRefreshWorker].
 */
class PulseWidget(
    /** Solo para vistas previas: fuerza la vista (como si se hubiera tocado la cabecera N veces). */
    private val previewTaps: Int? = null,
    /** Solo para la vista previa de la app: tema sin guardar, para ver los cambios al momento. */
    private val themeOverride: ThemeSettings? = null,
) : GlanceAppWidget() {

    override val sizeMode: SizeMode = SizeMode.Responsive(setOf(SMALL, MEDIUM, LARGE))

    override val stateDefinition: GlanceStateDefinition<*> = PreferencesGlanceStateDefinition

    @OptIn(ExperimentalCoroutinesApi::class)
    override suspend fun provideGlance(context: Context, id: GlanceId) {
        val container = context.appContainer
        // Valores iniciales leídos antes de componer: el primer dibujo ya sale completo.
        val initialSettings = container.settingsRepository.settings.first()
        val initialStatus = container.refreshStatusStore.status.first()
        val initialWeather = container.weatherRepository.snapshot.first()
        // Tamaños reales del widget (vertical y apaisado) para pintar los bitmaps a su medida.
        val actualSizes = runCatching { GlanceAppWidgetManager(context).getAppWidgetSizes(id) }.getOrDefault(emptyList())

        // Tareas: pendientes y hechas hoy de la lista elegida en ajustes (o de todas).
        val startOfDay = LocalDateTime.ofInstant(container.clock.instant(), container.zone)
            .toLocalDate().atStartOfDay(container.zone).toInstant()
        val tasksFlow = container.settingsRepository.settings
            .map { it.tasksListId }
            .distinctUntilChanged()
            .flatMapLatest { container.taskRepository.widgetTasks(it, startOfDay) }
        val initialTasks = tasksFlow.first()
        val initialLists = container.taskRepository.lists.first()
        val initialStocks = container.stocksRepository.cache.first()
        val initialSecrets = container.secretStore.configured.first()
        // Ideas: si aún no hay ninguna, una del catálogo al momento (sin red).
        container.ideaRepository.ensureIdea(container.clock.instant())
        val initialIdea = container.ideaRepository.state.first()
        val initialSavedKeys = container.ideaRepository.savedKeys.first()

        provideContent {
            val settings by container.settingsRepository.settings.collectAsState(initialSettings)
            val status by container.refreshStatusStore.status.collectAsState(initialStatus)
            val weather by container.weatherRepository.snapshot.collectAsState(initialWeather)
            val tasks by tasksFlow.collectAsState(initialTasks)
            val lists by container.taskRepository.lists.collectAsState(initialLists)
            val stocks by container.stocksRepository.cache.collectAsState(initialStocks)
            val secrets by container.secretStore.configured.collectAsState(initialSecrets)
            val idea by container.ideaRepository.state.collectAsState(initialIdea)
            val savedKeys by container.ideaRepository.savedKeys.collectAsState(initialSavedKeys)
            val theme = remember(settings.theme, themeOverride) {
                WidgetThemes.resolve(themeOverride ?: settings.theme, context)
            }
            val art = remember(theme.font) { WeatherArt(context, theme.displayFont) }
            val prefs = currentState<Preferences>()
            val size = LocalSize.current

            val sizeClass = SizeBreakpoints.classify(size.width.value, size.height.value)
            val taps = previewTaps ?: prefs[WidgetState.VIEW_TAPS] ?: 0
            val views = PulseViews.forSize(sizeClass, settings.layout)
            val (view, index) = PulseViews.select(sizeClass, settings.layout, taps)
            val now = container.clock.instant()
            val localNow = LocalDateTime.ofInstant(now, container.zone)

            val weatherUi = WeatherPresenter.present(weather, localNow)
            val staleLabel = weather?.let { staleLabel(Instant.ofEpochMilli(it.fetchedAtMillis), now) }

            PulseWidgetContent(
                context = context,
                model = WidgetModel(
                    size = sizeClass,
                    widgetSize = renderSize(actualSizes, sizeClass, size),
                    view = view,
                    viewIndex = index,
                    viewCount = views.size,
                    refreshLabel = RefreshLabel.format(status, now, container.zone),
                    dateLabel = DATE.format(now.atZone(container.zone)).replace(".", ""),
                    theme = theme,
                    weather = WeatherWidgetData(weatherUi, settings.sceneStyle, staleLabel),
                    tasks = TasksWidgetData.build(
                        tasks = tasks,
                        striking = prefs[WidgetState.STRIKING].orEmpty().mapNotNull { it.toLongOrNull() }.toSet(),
                        lists = lists,
                        listId = settings.tasksListId,
                        startOfDay = startOfDay,
                        today = localNow.toLocalDate(),
                        maxShown = settings.layout.tasksShown,
                    ),
                    stocks = StocksWidgetData.build(stocks, ApiSecret.FINNHUB in secrets, now, container.zone),
                    idea = IdeaWidgetData.build(idea, savedKeys, now),
                ),
                art = art,
            )
        }
    }

    /** El mayor de los tamaños reales que cae en el mismo punto de corte; si no hay, el del punto de corte. */
    private fun renderSize(actual: List<DpSize>, sizeClass: SizeClass, fallback: DpSize): DpSize =
        // El sistema puede dar 0×0 antes de conocer el tamaño: esos se ignoran.
        actual.filter { it.width.value >= 40f && it.height.value >= 40f }
            .filter { SizeBreakpoints.classify(it.width.value, it.height.value) == sizeClass }
            .maxByOrNull { it.width.value * it.height.value }
            ?: fallback

    /** Indicador sutil de desactualizado ("hace 3 h"): solo si los datos tienen más de 90 minutos. */
    private fun staleLabel(fetchedAt: Instant, now: Instant): String? {
        val age = Duration.between(fetchedAt, now)
        return if (age > Duration.ofMinutes(90)) RefreshLabel.age(age) else null
    }

    companion object {
        val SMALL = DpSize(SizeBreakpoints.SMALL_W.dp, SizeBreakpoints.SMALL_H.dp)
        val MEDIUM = DpSize(SizeBreakpoints.WIDE_W.dp, SizeBreakpoints.SMALL_H.dp)
        val LARGE = DpSize(SizeBreakpoints.WIDE_W.dp, SizeBreakpoints.TALL_H.dp)

        private val DATE = DateTimeFormatter.ofPattern("EEE d MMM", Locale.forLanguageTag("es-ES"))
    }
}
