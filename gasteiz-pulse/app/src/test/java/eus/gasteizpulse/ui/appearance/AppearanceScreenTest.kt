package eus.gasteizpulse.ui.appearance

import android.graphics.Bitmap
import android.graphics.Canvas
import android.view.View
import android.view.MotionEvent
import android.view.ViewGroup
import android.widget.RemoteViews
import androidx.activity.ComponentActivity
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.SemanticsNodeInteraction
import androidx.compose.ui.test.assertIsSelected
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasContentDescription
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollToNode
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performTextInput
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.preview.WidgetSnapshot
import eus.gasteizpulse.testing.PreviewSeed
import eus.gasteizpulse.ui.theme.PulseAppTheme
import java.io.File
import java.util.concurrent.TimeUnit
import java.time.Clock
import java.time.LocalDateTime
import java.time.ZoneId
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import org.robolectric.shadows.ShadowLooper

/** Pantalla Apariencia con el widget real dentro: elegir un tema cambia lo que se guarda y la vista previa. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xhdpi")
class AppearanceScreenTest {

    @get:Rule
    val compose = createAndroidComposeRule<ComponentActivity>()

    private val container get() = ApplicationProvider.getApplicationContext<GasteizPulseApp>().appContainer

    @Before
    fun setUp() {
        val madrid = ZoneId.of("Europe/Madrid")
        container.clock = Clock.fixed(LocalDateTime.of(2026, 12, 19, 12, 20).atZone(madrid).toInstant(), madrid)
    }

    private fun theme() = runBlocking { container.settingsRepository.settings.first().theme }

    private fun exists(text: String) = compose.onAllNodes(hasText(text, substring = true)).fetchSemanticsNodes().isNotEmpty()

    /** Espera activa que también vacía el looper principal (donde corren las corrutinas del ViewModel). */
    private fun await(timeoutMillis: Long = 15_000, condition: () -> Boolean) {
        val end = System.currentTimeMillis() + timeoutMillis
        while (!condition()) {
            check(System.currentTimeMillis() < end) { "La condición no se cumplió en $timeoutMillis ms" }
            compose.waitForIdle()
            // Los relojes (el de Compose y el del looper) no avanzan solos: sin esto, el `delay` con que la
            // vista previa espera antes de redibujar no vence nunca.
            compose.mainClock.advanceTimeBy(200)
            ShadowLooper.idleMainLooper(100, TimeUnit.MILLISECONDS)
            Thread.sleep(20)
        }
        compose.waitForIdle()
    }

    private fun save(name: String) {
        val bitmap = compose.onRoot().captureToImage().asAndroidBitmap()
        File(WidgetSnapshot.outputDir, "$name.png").outputStream().use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    /** La lista es perezosa: lo que queda fuera de la pantalla no existe hasta que se desplaza hasta ello. */
    private fun scrollTo(text: String) {
        compose.onNodeWithTag(LIST_TAG).performScrollToNode(hasText(text, substring = true))
        compose.waitForIdle()
    }

    private fun node(text: String): SemanticsNodeInteraction {
        scrollTo(text)
        return compose.onNodeWithText(text)
    }

    private fun show() {
        compose.setContent { PulseAppTheme(dark = false, dynamic = false) { AppearanceScreen(onBack = {}) } }
        await { exists("Tema") }
    }

    @Test
    fun `elegir un tema lo guarda y los ajustes finos lo modifican`() {
        show()
        node("Neón nocturno").performClick()
        await { theme().preset == ThemePreset.NEON }
        assertThat(theme().cornerRadius).isEqualTo(12)

        compose.onNodeWithTag(LIST_TAG).performScrollToNode(hasContentDescription("Acento Rosa"))
        compose.onNodeWithContentDescription("Acento Rosa").performClick()
        await { theme().accent == 0xFFFF4FA3.toInt() }

        node("Normal").assertIsSelected()
        node("Espaciosa").performClick()
        await { theme().density.name == "SPACIOUS" }

        node("Fraunces").performClick()
        await { theme().font.name == "FRAUNCES" }
    }

    @Test
    fun `el color propio acepta hexadecimal y avisa si esta mal escrito`() {
        show()
        node("Color propio (#RRGGBB)").performTextInput("#12")
        compose.waitForIdle()
        assertThat(exists("seis cifras")).isTrue()
        assertThat(theme().accent).isNull()
        compose.onNodeWithText("Color propio (#RRGGBB)").performTextInput("3456")
        await { theme().accent == 0xFF123456.toInt() }
        assertThat(exists("seis cifras")).isFalse()
    }

    @Test
    fun `importar un tema pegado lo aplica y un texto roto da un aviso`() {
        show()
        node("JSON del tema")
            .performTextInput("""{"formato":"gasteiz-pulse-tema","version":1,"tema":"pastel","radio_esquinas":30}""")
        node("Importar").performClick()
        await { theme().preset == ThemePreset.PASTEL }
        assertThat(theme().cornerRadius).isEqualTo(30)
        await { exists("importado") }

        compose.onNodeWithText("JSON del tema").performTextInput(" y basura")
        node("Importar").performClick()
        await { exists("JSON de tema válido") }
        assertThat(theme().preset).isEqualTo(ThemePreset.PASTEL)
    }

    /** El contenedor de la vista previa dentro de la jerarquía de vistas de la actividad, si ya existe. */
    private fun previewFrame(): PreviewFrame? {
        fun find(view: View): PreviewFrame? {
            if (view is PreviewFrame) return view
            if (view is ViewGroup) for (i in 0 until view.childCount) find(view.getChildAt(i))?.let { return it }
            return null
        }
        return find(compose.activity.window.decorView)
    }

    @Test
    fun `la vista previa es el widget real y cambia con el tema`() {
        // Con datos de ejemplo, como lo vería quien ya usa el widget.
        runBlocking { PreviewSeed.seed(container) }
        show()
        // El widget se compone con Glance, se convierte en RemoteViews y se infla dentro de la pantalla.
        await { (previewFrame()?.childCount ?: 0) > 0 }
        val before = previewFrame()!!.getChildAt(0)
        node("Risograph").performClick()
        await { theme().preset == ThemePreset.RISO }
        // Cada cambio de tema vuelve a componer el widget: la vista inflada es otra.
        await { previewFrame()?.getChildAt(0)?.let { it !== before } == true }
        val frame = previewFrame()!!
        assertThat(frame.width).isGreaterThan(0)
        // Y se dibuja de verdad: se guardan capturas de la pantalla con la vista previa dentro.
        saveScreen("app_apariencia")
        scrollTo("Radio de las esquinas")
        saveScreen("app_apariencia_ajustes")
        scrollTo("Exportar tema")
        saveScreen("app_apariencia_json")
    }

    /** Pantalla entera, vista previa incluida (la captura de Compose no recoge las vistas clásicas). */
    private fun saveScreen(name: String) {
        compose.waitForIdle()
        val decor = compose.activity.window.decorView
        val bitmap = Bitmap.createBitmap(decor.width, decor.height, Bitmap.Config.ARGB_8888)
        decor.draw(Canvas(bitmap))
        File(WidgetSnapshot.outputDir, "$name.png").outputStream().use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Test
    fun `la vista previa traga los toques y no dispara el widget`() {
        val context = ApplicationProvider.getApplicationContext<GasteizPulseApp>()
        val frame = PreviewFrame(context)
        frame.show(RemoteViews(context.packageName, android.R.layout.simple_list_item_1), context)
        assertThat(frame.childCount).isEqualTo(1)
        val down = MotionEvent.obtain(0, 0, MotionEvent.ACTION_DOWN, 5f, 5f, 0)
        assertThat(frame.onInterceptTouchEvent(down)).isTrue()
        assertThat(frame.onTouchEvent(down)).isFalse()
        assertThat(frame.importantForAccessibility).isEqualTo(View.IMPORTANT_FOR_ACCESSIBILITY_NO_HIDE_DESCENDANTS)
        // El mismo RemoteViews no se vuelve a inflar.
        val inflated = frame.getChildAt(0)
        frame.show(RemoteViews(context.packageName, android.R.layout.simple_list_item_1), context)
        assertThat(frame.getChildAt(0)).isNotSameInstanceAs(inflated)
    }
}
