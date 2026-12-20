package eus.gasteizpulse.ui.a11y

import androidx.activity.ComponentActivity
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.semantics.SemanticsNode
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.semantics.getOrNull
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.unit.Density
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertWithMessage
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.theme.Contrast
import eus.gasteizpulse.testing.PreviewSeed
import eus.gasteizpulse.ui.appearance.AppearanceScreen
import eus.gasteizpulse.ui.home.HomeScreen
import eus.gasteizpulse.ui.ideas.IdeasScreen
import eus.gasteizpulse.ui.settings.SettingsScreen
import eus.gasteizpulse.ui.stocks.StocksScreen
import eus.gasteizpulse.ui.tasks.TasksScreen
import eus.gasteizpulse.ui.theme.PulseAppTheme
import eus.gasteizpulse.ui.weather.WeatherScreen
import kotlinx.coroutines.runBlocking
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Auditoría de accesibilidad de la app (las pantallas a las que lleva el widget).
 *
 * En cada pantalla, con letra normal y con letra al 200 %, y en claro y en oscuro:
 *  - todo lo que se puede tocar (botones, interruptores, deslizadores, campos) tiene un nombre que un lector de
 *    pantalla pueda decir (su texto o su `contentDescription`);
 *  - y un área táctil de, al menos, 48 dp por 48 dp (la recomendación de Android).
 *
 * La pantalla de la prueba es muy alta para que las listas perezosas (LazyColumn) compongan todas sus filas.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h12000dp-xhdpi")
class AppA11yAuditTest {

    @get:Rule
    val compose = createAndroidComposeRule<ComponentActivity>()

    private val container get() = ApplicationProvider.getApplicationContext<GasteizPulseApp>().appContainer

    private class Screen(val name: String, val content: @Composable () -> Unit)

    private val screens = listOf(
        Screen("inicio") { HomeScreen(onOpenModule = {}, onOpenSettings = {}, onOpenAppearance = {}) },
        Screen("tiempo") { WeatherScreen(onBack = {}) },
        Screen("tareas") { TasksScreen(onBack = {}) },
        Screen("ideas") { IdeasScreen(onBack = {}, onOpenSettings = {}) },
        Screen("ideas guardadas") { IdeasScreen(onBack = {}, onOpenSettings = {}, initialTab = 1) },
        Screen("bolsa") { StocksScreen(symbol = null, onBack = {}, onOpenSettings = {}) },
        Screen("ajustes") { SettingsScreen(onBack = {}, onOpenAppearance = {}) },
        Screen("apariencia") { AppearanceScreen(onBack = {}) },
    )

    /** Lo que dice un lector de pantalla del nodo: su descripción o su texto. */
    private fun SemanticsNode.spoken(): String {
        val description = config.getOrNull(SemanticsProperties.ContentDescription)?.joinToString(" ").orEmpty()
        val text = config.getOrNull(SemanticsProperties.Text)?.joinToString(" ") { it.text }.orEmpty()
        val editable = config.getOrNull(SemanticsProperties.EditableText)?.text.orEmpty()
        return listOf(description, text, editable).filter { it.isNotBlank() }.joinToString(" ").trim()
    }

    private fun SemanticsNode.interactive(): Boolean =
        config.contains(SemanticsActions.OnClick) ||
            config.contains(SemanticsActions.SetProgress) ||
            config.contains(SemanticsActions.SetText) ||
            config.contains(SemanticsProperties.ToggleableState)

    private fun settle() = repeat(40) {
        compose.waitForIdle()
        Thread.sleep(25)
    }

    /** Qué se está pintando: `setContent` solo se puede llamar una vez por prueba, así que se cambia este estado. */
    private data class Shown(val screen: Screen, val fontScale: Float, val dark: Boolean)

    private var shown by mutableStateOf<Shown?>(null)

    private fun audit(screen: Screen, fontScale: Float, dark: Boolean): List<String> {
        val density = compose.activity.resources.displayMetrics.density
        shown = Shown(screen, fontScale, dark)
        settle()
        val problems = mutableListOf<String>()
        val nodes = flatten(compose.onRoot().fetchSemanticsNode())
        for (node in nodes.filter { it.interactive() }) {
            val bounds = node.touchBoundsInRoot
            val w = bounds.width / density
            val h = bounds.height / density
            val spoken = node.spoken()
            val kind = node.config.getOrNull(SemanticsProperties.Role)?.toString()
                ?: node.config.map { it.key.name }.filter { it in KINDS }.joinToString("+")
            val id = "«${spoken.ifBlank { "sin nombre" }.take(40)}» [$kind]"
            if (spoken.isBlank()) problems += "$id no tiene nombre para el lector de pantalla (${w.toInt()}×${h.toInt()} dp)"
            // Los deslizadores de Material 3 miden 44 dp de alto, pero se arrastran desde cualquier punto de su ancho.
            val min = if (node.config.contains(SemanticsProperties.ProgressBarRangeInfo)) MIN_SLIDER_DP else MIN_DP
            if (w < min - 0.5f || h < min - 0.5f) problems += "$id mide ${w.toInt()}×${h.toInt()} dp (mínimo ${min.toInt()})"
        }
        assertWithMessage("${screen.name}: no se encontró ningún elemento interactivo").that(nodes.count { it.interactive() })
            .isGreaterThan(0)
        return problems
    }

    private fun flatten(root: SemanticsNode): List<SemanticsNode> =
        listOf(root) + root.children.flatMap { flatten(it) }

    @Test
    fun `todas las pantallas se pueden usar con lector de pantalla y con el dedo, con letra normal y al 200 por cien`() {
        runBlocking { PreviewSeed.seed(container) }
        compose.setContent {
            shown?.let { s ->
                key(s) {
                    CompositionLocalProvider(LocalDensity provides Density(LocalDensity.current.density, s.fontScale)) {
                        PulseAppTheme(dark = s.dark, dynamic = false) { s.screen.content() }
                    }
                }
            }
        }
        val report = StringBuilder()
        for (screen in screens) {
            for ((scale, dark) in listOf(1.0f to false, 2.0f to false, 2.0f to true)) {
                val problems = audit(screen, scale, dark).distinct()
                if (problems.isNotEmpty()) {
                    report.appendLine("• ${screen.name} (letra ${(scale * 100).toInt()} %, ${if (dark) "oscuro" else "claro"}):")
                    problems.forEach { report.appendLine("    - $it") }
                }
            }
        }
        assertWithMessage("Problemas de accesibilidad en la app:\n$report").that(report.toString()).isEmpty()
    }

    // ---------- contraste de los colores de la app ----------

    private fun ratio(a: Color, b: Color) = Contrast.ratio(a.toArgb(), b.toArgb())

    @Test
    fun `los colores de la app tienen contraste suficiente en claro y en oscuro`() {
        val problems = mutableListOf<String>()
        var dark by mutableStateOf(false)
        lateinit var c: androidx.compose.material3.ColorScheme
        compose.setContent { PulseAppTheme(dark = dark, dynamic = false) { c = MaterialTheme.colorScheme } }
        for (isDark in listOf(false, true)) {
            dark = isDark
            compose.waitForIdle()
            val surfaces = mapOf(
                "surface" to c.surface, "surfaceContainerLowest" to c.surfaceContainerLowest,
                "surfaceContainerLow" to c.surfaceContainerLow, "surfaceContainer" to c.surfaceContainer,
                "surfaceContainerHigh" to c.surfaceContainerHigh, "surfaceContainerHighest" to c.surfaceContainerHighest,
            )
            val mode = if (isDark) "oscuro" else "claro"
            // Texto sobre cada superficie: 4,5:1.
            for ((sname, s) in surfaces) {
                for ((tname, t) in mapOf(
                    "onSurface" to c.onSurface, "onSurfaceVariant" to c.onSurfaceVariant, "primary" to c.primary, "error" to c.error,
                )) {
                    val r = ratio(t, s)
                    if (r < Contrast.TEXT) problems += "$mode: $tname sobre $sname = ${"%.2f".format(r)}:1 (mínimo ${Contrast.TEXT})"
                }
                val line = ratio(c.outline, s)
                if (line < Contrast.UI) problems += "$mode: outline sobre $sname = ${"%.2f".format(line)}:1 (mínimo ${Contrast.UI})"
            }
            // Pares de color (relleno, texto encima).
            for ((name, pair) in mapOf(
                "primary/onPrimary" to (c.primary to c.onPrimary),
                "primaryContainer/onPrimaryContainer" to (c.primaryContainer to c.onPrimaryContainer),
                "secondaryContainer/onSecondaryContainer" to (c.secondaryContainer to c.onSecondaryContainer),
                "tertiaryContainer/onTertiaryContainer" to (c.tertiaryContainer to c.onTertiaryContainer),
                "errorContainer/onErrorContainer" to (c.errorContainer to c.onErrorContainer),
            )) {
                val r = ratio(pair.first, pair.second)
                if (r < Contrast.TEXT) problems += "$mode: $name = ${"%.2f".format(r)}:1 (mínimo ${Contrast.TEXT})"
            }
        }
        assertWithMessage("Contraste insuficiente:\n${problems.joinToString("\n")}").that(problems).isEmpty()
    }

    private companion object {
        const val MIN_DP = 48f
        const val MIN_SLIDER_DP = 44f
        val KINDS = setOf("OnClick", "SetProgress", "SetText", "ToggleableState", "ProgressBarRangeInfo", "Selected")
    }
}
