package eus.gasteizpulse.preview

import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.theme.Density
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.domain.theme.WidgetFont
import eus.gasteizpulse.testing.PreviewSeed
import eus.gasteizpulse.widget.PulseWidget
import kotlinx.coroutines.test.runTest
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/** Genera build/previews/theme_*.png: cada tema en los tres tamaños, y las variantes de densidad y fuente. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xxhdpi")
class ThemePreviewTest {

    private val context = ApplicationProvider.getApplicationContext<GasteizPulseApp>()
    private val container = context.appContainer

    private val small = DpSize(170.dp, 180.dp)
    private val medium = DpSize(350.dp, 180.dp)
    private val large = DpSize(350.dp, 380.dp)

    @Before
    fun seed() = runTest { PreviewSeed.seed(container) }

    private suspend fun render(name: String, size: DpSize, taps: Int = 0) {
        val file = WidgetSnapshot.render(context, PulseWidget(previewTaps = taps), size, name)
        assertThat(file.length()).isGreaterThan(1000L)
    }

    private val ids = mapOf(
        ThemePreset.FOG to "fog", ThemePreset.NEON to "neon", ThemePreset.RISO to "riso",
        ThemePreset.PASTEL to "pastel", ThemePreset.MATERIAL_YOU to "you",
    )

    @Test
    fun `los cinco temas en los tres tamanos`() = runTest {
        for (preset in ThemePreset.entries) {
            container.settingsRepository.updateTheme { ThemeSettings.forPreset(preset) }
            val id = ids.getValue(preset)
            render("theme_${id}_large", large, taps = 0)
            render("theme_${id}_medium", medium)
            render("theme_${id}_small", small)
            render("theme_${id}_small_ribbon", small, taps = 1)
        }
    }

    @Test
    fun `ajustes finos`() = runTest {
        // Acento propio en Neón y Risograph (el amarillo se oscurece para leerse sobre papel).
        container.settingsRepository.updateTheme { ThemeSettings.forPreset(ThemePreset.NEON).copy(accent = 0xFFFF4FA3.toInt()) }
        render("theme_neon_pink_large", large)
        container.settingsRepository.updateTheme { ThemeSettings.forPreset(ThemePreset.RISO).copy(accent = 0xFFFFC531.toInt()) }
        render("theme_riso_yellow_medium", medium)

        // Densidad: compacta y espaciosa, con el mismo tema.
        for (density in listOf(Density.COMPACT, Density.SPACIOUS)) {
            container.settingsRepository.updateTheme { ThemeSettings.forPreset(ThemePreset.FOG).copy(density = density) }
            render("theme_fog_${density.name.lowercase()}_large", large)
            render("theme_fog_${density.name.lowercase()}_medium", medium)
        }

        // Transparencia baja sobre el fondo de pantalla de prueba.
        container.settingsRepository.updateTheme { ThemeSettings.forPreset(ThemePreset.FOG).copy(opacity = 0.35f) }
        render("theme_fog_transparent_medium", medium)

        // Tipografías: la temperatura grande y el texto cambian.
        for (font in WidgetFont.entries) {
            container.settingsRepository.updateTheme { ThemeSettings.forPreset(ThemePreset.FOG).copy(font = font) }
            render("theme_font_${font.name.lowercase()}_medium", medium)
        }
    }
}
