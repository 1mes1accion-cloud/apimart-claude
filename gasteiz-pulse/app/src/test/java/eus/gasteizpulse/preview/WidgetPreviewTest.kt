package eus.gasteizpulse.preview

import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.widget.PulseWidget
import kotlinx.coroutines.test.runTest
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/** Genera build/previews/widget_*.png con los tres tamaños del widget. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xxhdpi")
class WidgetPreviewTest {

    private val context = ApplicationProvider.getApplicationContext<GasteizPulseApp>()

    @Test
    fun `renderiza los tres tamanos`() = runTest {
        listOf(
            "widget_small" to PulseWidget.SMALL,
            "widget_medium" to PulseWidget.MEDIUM,
            "widget_large" to PulseWidget.LARGE,
        ).forEach { (name, size) ->
            val file = WidgetSnapshot.render(context, PulseWidget(), size, name)
            assertThat(file.length()).isGreaterThan(1000L)
        }
    }
}
