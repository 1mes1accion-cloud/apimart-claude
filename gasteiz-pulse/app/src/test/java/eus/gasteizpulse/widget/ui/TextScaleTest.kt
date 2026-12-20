package eus.gasteizpulse.widget.ui

import android.content.Context
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

/** El texto del widget escala con el sistema, pero con tope: a partir de ahí no cabe en el hueco fijo del widget. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class TextScaleTest {

    @Test
    fun `la escala efectiva respeta la del sistema dentro del rango`() {
        assertThat(TextScale.effective(1.0f)).isEqualTo(1.0f)
        assertThat(TextScale.effective(1.15f)).isEqualTo(1.15f)
        assertThat(TextScale.effective(TextScale.MAX)).isEqualTo(TextScale.MAX)
    }

    @Test
    fun `la escala efectiva no pasa del tope ni baja del minimo`() {
        assertThat(TextScale.effective(2.0f)).isEqualTo(TextScale.MAX)
        assertThat(TextScale.effective(3.5f)).isEqualTo(TextScale.MAX)
        assertThat(TextScale.effective(0.5f)).isEqualTo(0.85f)
    }

    @Test
    fun `la correccion deja el texto en la escala efectiva una vez el sistema aplica la suya`() {
        for (system in listOf(0.85f, 1.0f, 1.15f, 1.3f, 1.5f, 2.0f)) {
            assertThat(system * TextScale.correction(system)).isWithin(1e-5f).of(TextScale.effective(system))
        }
        assertThat(TextScale.correction(0f)).isEqualTo(1f)
        // Sin letra grande no se toca nada.
        assertThat(TextScale.correction(1.0f)).isEqualTo(1f)
    }

    @Test
    fun `solo hay holgura para lineas secundarias con letra normal`() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        RuntimeEnvironment.setFontScale(1.0f)
        assertThat(TextScale.roomy(context)).isTrue()
        RuntimeEnvironment.setFontScale(1.15f)
        assertThat(TextScale.roomy(context)).isTrue()
        RuntimeEnvironment.setFontScale(1.3f)
        assertThat(TextScale.roomy(context)).isFalse()
        RuntimeEnvironment.setFontScale(2.0f)
        assertThat(TextScale.roomy(context)).isFalse()
    }
}
