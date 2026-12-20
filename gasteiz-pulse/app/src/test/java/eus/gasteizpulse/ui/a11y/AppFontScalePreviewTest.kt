package eus.gasteizpulse.ui.a11y

import android.graphics.Bitmap
import androidx.activity.ComponentActivity
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.unit.Density
import androidx.test.core.app.ApplicationProvider
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.preview.WidgetSnapshot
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
import java.io.File

/**
 * Genera build/previews/app_escala200_*.png: las pantallas de la app con el texto del sistema al 200 %,
 * para revisar a ojo que se lee y que nada queda tapado. (La app escala sin límite; el widget, hasta el 130 %.)
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xhdpi")
class AppFontScalePreviewTest {

    @get:Rule
    val compose = createAndroidComposeRule<ComponentActivity>()

    private fun shot(name: String, content: @Composable () -> Unit) {
        runBlocking { PreviewSeed.seed(ApplicationProvider.getApplicationContext<GasteizPulseApp>().appContainer) }
        compose.setContent {
            CompositionLocalProvider(LocalDensity provides Density(LocalDensity.current.density, 2.0f)) {
                PulseAppTheme(dark = false, dynamic = false) { content() }
            }
        }
        repeat(40) { compose.waitForIdle(); Thread.sleep(25) }
        val bitmap = compose.onRoot().captureToImage().asAndroidBitmap()
        File(WidgetSnapshot.outputDir, "app_escala200_$name.png").outputStream().use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Test fun inicio() = shot("inicio") { HomeScreen({}, {}, {}) }
    @Test fun tiempo() = shot("tiempo") { WeatherScreen(onBack = {}) }
    @Test fun tareas() = shot("tareas") { TasksScreen(onBack = {}) }
    @Test fun ideas() = shot("ideas") { IdeasScreen(onBack = {}, onOpenSettings = {}) }
    @Test fun bolsa() = shot("bolsa") { StocksScreen(symbol = null, onBack = {}, onOpenSettings = {}) }
    @Test fun ajustes() = shot("ajustes") { SettingsScreen(onBack = {}, onOpenAppearance = {}) }
    @Test fun apariencia() = shot("apariencia") { AppearanceScreen(onBack = {}) }
}
