package eus.gasteizpulse.ui.ideas

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollTo
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.preview.WidgetSnapshot
import eus.gasteizpulse.ui.theme.PulseAppTheme
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import org.robolectric.RobolectricTestRunner
import org.robolectric.shadows.ShadowLooper
import java.io.File
import java.time.Clock
import java.time.LocalDateTime
import java.time.ZoneId

/** Pantalla de ideas: pinta la idea completa, guarda y enseña las guardadas. Guarda capturas. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xhdpi")
class IdeasScreenTest {

    @get:Rule
    val compose = createComposeRule()

    private val container get() = ApplicationProvider.getApplicationContext<GasteizPulseApp>().appContainer

    @Before
    fun setUp() {
        val madrid = ZoneId.of("Europe/Madrid")
        container.clock = Clock.fixed(LocalDateTime.of(2026, 12, 19, 8, 5).atZone(madrid).toInstant(), madrid)
        runBlocking { container.ideaRepository.ensureIdea(container.clock.instant()) }
    }

    private fun exists(text: String) = compose.onAllNodes(hasText(text, substring = true)).fetchSemanticsNodes().isNotEmpty()

    /** Espera activa que también vacía el looper principal (donde corren las corrutinas del ViewModel). */
    private fun await(timeoutMillis: Long = 15_000, condition: () -> Boolean) {
        val end = System.currentTimeMillis() + timeoutMillis
        while (!condition()) {
            check(System.currentTimeMillis() < end) { "La condición no se cumplió en $timeoutMillis ms" }
            compose.waitForIdle()
            ShadowLooper.idleMainLooper()
            Thread.sleep(20)
        }
        compose.waitForIdle()
    }

    private fun save(name: String) {
        val bitmap = compose.onRoot().captureToImage().asAndroidBitmap()
        File(WidgetSnapshot.outputDir, "$name.png").outputStream().use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Test
    fun `idea completa, guardar y lista de guardadas`() {
        val idea = runBlocking { container.ideaRepository.state.first().current!!.idea }
        compose.setContent { PulseAppTheme(dark = false, dynamic = false) { IdeasScreen(onBack = {}, onOpenSettings = {}) } }
        compose.waitUntil(5_000) { exists(idea.name) }
        compose.onNodeWithText("PASOS CON CLAUDE CODE").assertExists()
        compose.onNodeWithText("Ideas nuevas con IA (opcional)").assertExists()
        save("app_ideas")

        compose.onNodeWithText("Guardar").performScrollTo().performClick()
        await { runBlocking { container.ideaRepository.savedKeys.first() }.isNotEmpty() }
        assertThat(runBlocking { container.ideaRepository.savedKeys.first() }).containsExactly(idea.key)
        compose.waitUntil(5_000) { compose.onAllNodes(hasText("Guardada")).fetchSemanticsNodes().isNotEmpty() }

        compose.onNodeWithText("Guardadas · 1").performClick()
        compose.waitUntil(5_000) { exists("Guardada el 19 dic 2026") }
        save("app_ideas_saved")
    }

    @Test
    fun `otra idea cambia la idea`() {
        val before = currentName()
        compose.setContent { PulseAppTheme(dark = false, dynamic = false) { IdeasScreen(onBack = {}, onOpenSettings = {}) } }
        compose.waitUntil(5_000) { exists(before) }
        compose.onNodeWithText("Otra idea").performScrollTo().performClick()
        await { currentName() != before }
        val after = currentName()
        compose.waitUntil(5_000) { exists(after) }
    }

    private fun currentName(): String = runBlocking { container.ideaRepository.state.first().current!!.idea.name }
}
