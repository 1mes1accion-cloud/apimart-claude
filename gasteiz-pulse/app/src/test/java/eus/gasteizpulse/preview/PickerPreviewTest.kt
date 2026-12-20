package eus.gasteizpulse.preview

import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.testing.PreviewSeed
import eus.gasteizpulse.widget.PulseWidget
import kotlinx.coroutines.test.runTest
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Genera build/previews/picker_preview.png: el widget mediano (4×2) con datos de ejemplo y fondo transparente.
 * De ahí sale la imagen que se ve en el selector de widgets del móvil (res/drawable-nodpi/widget_preview.webp):
 * así la vista previa es el widget de verdad y no un dibujo aparte que se quede desfasado.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xxhdpi")
class PickerPreviewTest {

    private val context = ApplicationProvider.getApplicationContext<GasteizPulseApp>()

    @Test
    fun `vista previa del selector de widgets`() = runTest {
        PreviewSeed.seed(context.appContainer)
        val file = WidgetSnapshot.render(
            context, PulseWidget(previewTaps = 0), DpSize(300.dp, 140.dp), "picker_preview", wallpaper = null,
        )
        assertThat(file.length()).isGreaterThan(1000L)
    }
}
