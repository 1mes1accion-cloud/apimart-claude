package eus.gasteizpulse.preview

import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.testing.PreviewSeed
import eus.gasteizpulse.widget.PulseWidget
import kotlinx.coroutines.test.runTest
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Genera build/previews/escala_*.png: el widget con el texto del sistema al 130 % y al 200 % (los extremos
 * habituales de Ajustes → Pantalla → Tamaño de fuente). Sirve para revisar a ojo que nada se pisa ni se corta mal.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xxhdpi")
class FontScalePreviewTest {

    private val context = ApplicationProvider.getApplicationContext<GasteizPulseApp>()
    private val container = context.appContainer

    private val small = DpSize(170.dp, 180.dp)
    private val medium = DpSize(350.dp, 180.dp)
    private val large = DpSize(350.dp, 380.dp)

    @Test
    fun `texto grande del sistema`() = runTest {
        PreviewSeed.seed(container)
        for (preset in listOf(ThemePreset.FOG, ThemePreset.NEON)) {
            container.settingsRepository.updateTheme { ThemeSettings.forPreset(preset) }
            for (scale in listOf(1.3f, 2.0f)) {
                RuntimeEnvironment.setFontScale(scale)
                val tag = "${preset.name.lowercase()}_${(scale * 100).toInt()}"
                for ((name, size, taps) in listOf(
                    Triple("small", small, 0), Triple("medium", medium, 0), Triple("large", large, 0),
                    Triple("large_tasks", large, 2), Triple("large_stocks", large, 4),
                )) {
                    val file = WidgetSnapshot.render(context, PulseWidget(previewTaps = taps), size, "escala_${tag}_$name")
                    assertThat(file.length()).isGreaterThan(1000L)
                }
            }
        }
    }
}
