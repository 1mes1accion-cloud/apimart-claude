package eus.gasteizpulse.ui.tasks

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextInput
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.preview.WidgetSnapshot
import eus.gasteizpulse.testing.TaskFixtures
import eus.gasteizpulse.ui.quickadd.QuickAddActivity
import eus.gasteizpulse.ui.theme.PulseAppTheme
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import java.io.File
import java.time.Clock
import java.time.ZoneId

private val MADRID = ZoneId.of("Europe/Madrid")

/** Fija la hora a las 12:20 del 19-12-2026 y mete las tareas de ejemplo. */
private fun seedApp() {
    val container = ApplicationProvider.getApplicationContext<GasteizPulseApp>().appContainer
    container.clock = Clock.fixed(TaskFixtures.TODAY.atTime(12, 20).atZone(MADRID).toInstant(), MADRID)
    runBlocking { TaskFixtures.seed(container.taskRepository) }
}

private fun save(bitmap: Bitmap, name: String) {
    File(WidgetSnapshot.outputDir, "$name.png").outputStream().use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }
}

/** Prueba de humo de la pantalla de tareas: pinta, marca y crea. Guarda una captura. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xhdpi")
class TasksScreenTest {

    @get:Rule
    val compose = createComposeRule()

    private val container get() = ApplicationProvider.getApplicationContext<GasteizPulseApp>().appContainer

    @Before
    fun setUp() = seedApp()

    private fun show() {
        compose.setContent { PulseAppTheme(dark = false, dynamic = false) { TasksScreen(onBack = {}) } }
        compose.waitUntil(5_000) { compose.onAllNodesWithTextExists("2 de 6 hechas hoy") }
    }

    private fun androidx.compose.ui.test.junit4.ComposeContentTestRule.onAllNodesWithTextExists(text: String) =
        onAllNodes(androidx.compose.ui.test.hasText(text, substring = true)).fetchSemanticsNodes().isNotEmpty()

    @Test
    fun `pinta la lista con progreso, fechas y hechas`() {
        show()
        compose.onNodeWithText("Salida en bici a Olárizu", substring = true).assertExists()
        compose.onNodeWithText("Hechas · 2").assertExists()
        compose.onNodeWithText("Archivar hechas").assertExists()
        save(compose.onRoot().captureToImage().asAndroidBitmap(), "app_tasks")
    }

    @Test
    fun `marcar una tarea la guarda como hecha`() {
        show()
        compose.onNodeWithContentDescription("Comprar cámaras de bici").performClick()
        compose.waitUntil(5_000) {
            runBlocking { container.taskRepository.widgetTasks(null, java.time.Instant.EPOCH).first() }
                .any { it.title == "Comprar cámaras de bici" && it.done }
        }
    }

    // Crear y editar desde la app usa un AlertDialog con campo de texto: bajo Robolectric un campo
    // de texto dentro de una ventana de diálogo nunca queda "en reposo", así que ese flujo se prueba
    // en TasksViewModelTest y el formulario en QuickAddActivityTest (que es una actividad propia).
}

/** El diálogo flotante del "+" del widget: crea la tarea en la primera lista y se cierra. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xhdpi")
class QuickAddActivityTest {

    init {
        // Antes de que la regla abra la actividad.
        seedApp()
    }

    @get:Rule
    val compose = createAndroidComposeRule<QuickAddActivity>()

    @Test
    fun `alta rapida con prioridad, etiqueta y fecha`() {
        compose.onNodeWithText("¿Qué hay que hacer?").performTextInput("Revisar presupuesto de la web")
        compose.onNodeWithText("Media").performClick()
        compose.onNodeWithText("💼 Trabajo").performClick()
        compose.onNodeWithText("Mañana").performClick()
        compose.waitForIdle()
        save(compose.onRoot().captureToImage().asAndroidBitmap(), "app_quick_add")

        compose.onNodeWithText("Añadir").performClick()
        compose.waitUntil(5_000) { compose.activity.isFinishing }

        val repo = compose.activity.appContainer.taskRepository
        val task = runBlocking { repo.widgetTasks(null, java.time.Instant.EPOCH).first() }
            .first { it.title == "Revisar presupuesto de la web" }
        assertThat(task.priority).isEqualTo(Priority.MEDIUM)
        assertThat(task.tag).isEqualTo("💼")
        assertThat(task.dueDate).isEqualTo(TaskFixtures.TODAY.plusDays(1))
        assertThat(task.listId).isEqualTo(runBlocking { repo.firstListId() })
    }
}
