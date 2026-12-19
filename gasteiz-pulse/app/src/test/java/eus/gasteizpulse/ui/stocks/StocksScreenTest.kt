package eus.gasteizpulse.ui.stocks

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.performClick
import androidx.test.core.app.ApplicationProvider
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.AesGcmCipher
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.preview.WidgetSnapshot
import eus.gasteizpulse.testing.StockFixtures
import eus.gasteizpulse.ui.theme.PulseAppTheme
import kotlinx.coroutines.runBlocking
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import java.io.File
import java.time.Clock

/** Prueba de humo de la pantalla de bolsa con datos de ejemplo. Guarda capturas. */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xhdpi")
class StocksScreenTest {

    @get:Rule
    val compose = createComposeRule()

    private val container get() = ApplicationProvider.getApplicationContext<GasteizPulseApp>().appContainer

    private fun seed(withKey: Boolean) = runBlocking {
        container.clock = Clock.fixed(StockFixtures.OPEN_NOW, StockFixtures.MADRID)
        container.secretCipher = AesGcmCipher { StockFixtures.testKey }
        if (withKey) container.secretStore.set(ApiSecret.FINNHUB, "demo")
        container.stocksRepository.save(StockFixtures.cache())
    }

    private fun exists(text: String) = compose.onAllNodes(hasText(text, substring = true)).fetchSemanticsNodes().isNotEmpty()

    private fun save(name: String) {
        val bitmap = compose.onRoot().captureToImage().asAndroidBitmap()
        File(WidgetSnapshot.outputDir, "$name.png").outputStream().use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    @Test
    fun `pinta los cuatro valores y el grafico del dia`() {
        seed(withKey = true)
        compose.setContent { PulseAppTheme(dark = false, dynamic = false) { StocksScreen(symbol = "NVDA", onBack = {}, onOpenSettings = {}) } }
        compose.waitUntil(5_000) { exists("Precios guardados por el widget") }
        compose.onNodeWithText("NYSE · Abierto · cierra 22:00").assertExists()
        compose.onNodeWithText("Alibaba", substring = true).assertExists()
        compose.onNodeWithText("no es asesoramiento financiero", substring = true).assertExists()
        save("app_stocks")

        // 5D necesita la clave opcional de Alpha Vantage.
        compose.onNodeWithText("5D").performClick()
        compose.waitUntil(5_000) { exists("Alpha Vantage") }
        save("app_stocks_5d")
    }

    @Test
    fun `sin clave invita a conseguirla`() {
        seed(withKey = false)
        compose.setContent { PulseAppTheme(dark = false, dynamic = false) { StocksScreen(symbol = null, onBack = {}, onOpenSettings = {}) } }
        compose.waitUntil(5_000) { exists("Conseguir clave") }
        save("app_stocks_nokey")
    }
}
