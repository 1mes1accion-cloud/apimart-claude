package eus.gasteizpulse.preview

import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.AesGcmCipher
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.testing.Fixtures
import eus.gasteizpulse.testing.StockFixtures
import eus.gasteizpulse.testing.TaskFixtures
import eus.gasteizpulse.widget.PulseWidget
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.runTest
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import java.time.Clock
import java.time.LocalDateTime
import java.time.ZoneId

/**
 * Genera build/previews/widget_*.png con los tamaños y vistas del widget, usando
 * los datos del fixture de Open-Meteo y una hora fija.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xxhdpi")
class WidgetPreviewTest {

    private val context = ApplicationProvider.getApplicationContext<GasteizPulseApp>()
    private val container = context.appContainer
    private val madrid = ZoneId.of("Europe/Madrid")

    // Tamaños típicos de un móvil (2x2, 4x2 y 4x4 celdas).
    private val small = DpSize(170.dp, 180.dp)
    private val medium = DpSize(350.dp, 180.dp)
    private val large = DpSize(350.dp, 380.dp)

    private fun at(time: LocalDateTime) {
        container.clock = Clock.fixed(time.atZone(madrid).toInstant(), madrid)
    }

    private suspend fun render(name: String, size: DpSize, taps: Int = 0) {
        val file = WidgetSnapshot.render(context, PulseWidget(previewTaps = taps), size, name)
        assertThat(file.length()).isGreaterThan(1000L)
    }

    @Test
    fun `sin datos todavia`() = runTest {
        at(LocalDateTime.of(2026, 12, 19, 12, 20))
        render("widget_small_nodata", small)
    }

    @Test
    fun `lluvia al mediodia (fixture)`() = runTest {
        at(LocalDateTime.of(2026, 12, 19, 12, 20))
        container.weatherRepository.save(Fixtures.weatherSnapshot())
        container.refreshStatusStore.markFinished(container.clock.instant(), success = true)

        render("widget_small_scene", small, taps = 0)
        render("widget_small_ribbon", small, taps = 1)
        render("widget_medium", medium)
        render("widget_large_panel", large, taps = 0)
        render("widget_large_focus", large, taps = 1)
    }

    @Test
    fun `modulo de tareas`() = runTest {
        at(LocalDateTime.of(2026, 12, 19, 12, 20))
        container.weatherRepository.save(Fixtures.weatherSnapshot())
        container.refreshStatusStore.markFinished(container.clock.instant(), success = true)
        TaskFixtures.seed(container.taskRepository)

        container.settingsRepository.updateLayout { it.copy(mediumCompanion = PulseModule.TASKS) }
        render("widget_medium_tasks", medium)
        render("widget_large_panel_tasks", large, taps = 0)
        // Vistas grandes: panel, tiempo, tareas…
        render("widget_large_focus_tasks", large, taps = 2)

        // Sin el tiempo, el pequeño enseña las tareas.
        container.settingsRepository.updateLayout { it.copy(hidden = setOf(PulseModule.WEATHER)) }
        render("widget_small_tasks", small)
    }

    @Test
    fun `tareas vacias`() = runTest {
        at(LocalDateTime.of(2026, 12, 19, 12, 20))
        container.settingsRepository.updateLayout { it.copy(hidden = setOf(PulseModule.WEATHER)) }
        render("widget_small_tasks_empty", small)
    }

    /** Bolsa abierta el jueves 17-12-2026 a las 19:40 con una clave de prueba. */
    private suspend fun seedStocks() {
        container.clock = Clock.fixed(StockFixtures.OPEN_NOW, madrid)
        container.secretCipher = AesGcmCipher { StockFixtures.testKey }
        container.secretStore.set(ApiSecret.FINNHUB, "demo")
        container.stocksRepository.save(StockFixtures.cache())
        container.weatherRepository.save(Fixtures.weatherSnapshot())
        container.refreshStatusStore.markFinished(container.clock.instant(), success = true)
    }

    @Test
    fun `modulo de bolsa`() = runTest {
        seedStocks()
        render("widget_medium_stocks", medium)
        render("widget_large_panel_stocks", large, taps = 0)
        // Panel, tiempo, tareas, idea, bolsa.
        render("widget_large_focus_stocks", large, taps = 4)

        container.settingsRepository.updateLayout { it.copy(hidden = setOf(PulseModule.WEATHER, PulseModule.TASKS, PulseModule.IDEA)) }
        render("widget_small_stocks", small)
    }

    @Test
    fun `bolsa sin clave`() = runTest {
        container.clock = Clock.fixed(StockFixtures.OPEN_NOW, madrid)
        container.weatherRepository.save(Fixtures.weatherSnapshot())
        render("widget_medium_stocks_nokey", medium)
    }

    @Test
    fun `modulo de ideas`() = runTest {
        // Sábado 19-12-2026 a las 8:05: la idea del día acaba de llegar.
        at(LocalDateTime.of(2026, 12, 19, 8, 5))
        container.weatherRepository.save(Fixtures.weatherSnapshot())
        container.refreshStatusStore.markFinished(container.clock.instant(), success = true)
        TaskFixtures.seed(container.taskRepository)
        container.secretCipher = AesGcmCipher { StockFixtures.testKey }
        container.secretStore.set(ApiSecret.FINNHUB, "demo")
        container.stocksRepository.save(StockFixtures.cache(StockFixtures.OPEN_NOW))
        container.ideaRepository.ensureIdea(container.clock.instant())

        container.settingsRepository.updateLayout { it.copy(mediumCompanion = PulseModule.IDEA) }
        render("widget_medium_idea", medium)
        // Los cuatro módulos reales en el panel grande.
        render("widget_large_panel_all", large, taps = 0)
        // Panel, tiempo, tareas, idea…
        render("widget_large_focus_idea", large, taps = 3)

        // Guardada y "pensando otra idea".
        val current = container.ideaRepository.state.first().current!!
        container.ideaRepository.toggleSaved(current, container.clock.instant())
        container.ideaRepository.markPending(container.clock.instant())
        render("widget_medium_idea_pending", medium)

        container.settingsRepository.updateLayout {
            it.copy(hidden = setOf(PulseModule.WEATHER, PulseModule.TASKS, PulseModule.STOCKS))
        }
        render("widget_small_idea", small)
    }

    @Test
    fun `noche y datos viejos`() = runTest {
        // Dos días después sin red: la escena sigue la previsión por horas y avisa de que es vieja.
        at(LocalDateTime.of(2026, 12, 21, 7, 50))
        container.weatherRepository.save(Fixtures.weatherSnapshot())
        render("widget_small_night_stale", small)
        render("widget_medium_night_stale", medium)
    }
}
