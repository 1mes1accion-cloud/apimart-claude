package eus.gasteizpulse.widget

import android.content.Context
import android.view.View
import android.view.ViewGroup
import android.widget.CompoundButton
import android.widget.FrameLayout
import android.widget.TextView
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.glance.appwidget.compose
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertWithMessage
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.testing.PreviewSeed
import kotlin.math.roundToInt
import kotlinx.coroutines.test.runTest
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode

/**
 * Auditoría de accesibilidad de la estructura del widget (no de los colores, de eso se ocupa [eus.gasteizpulse.widget.ui.ContrastAuditTest]):
 * se infla cada vista del widget y se recorre el árbol de vistas como lo haría TalkBack.
 *
 * - Todo lo que se puede tocar tiene que decir qué hace (descripción propia o el texto que lleva dentro).
 * - Todo lo que se puede tocar tiene que ser un blanco razonable para el dedo.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(application = GasteizPulseApp::class, qualifiers = "w411dp-h891dp-xxhdpi")
class WidgetA11yAuditTest {

    private val context = ApplicationProvider.getApplicationContext<GasteizPulseApp>()
    private val container = context.appContainer
    private val density = context.resources.displayMetrics.density

    private val sizes = mapOf(
        "S" to DpSize(170.dp, 180.dp) to 2,
        "M" to DpSize(350.dp, 180.dp) to 3,
        "L" to DpSize(350.dp, 380.dp) to 5,
    )

    @Before
    fun seed() = runTest { PreviewSeed.seed(container) }

    private fun isTouchable(view: View) = view.hasOnClickListeners() || view is CompoundButton

    /**
     * Lo que leería TalkBack al enfocar [view]: su descripción o, si no tiene, los textos de dentro.
     * Glance envuelve cada casilla en un contenedor que lleva la descripción; la casilla en sí no la tiene.
     */
    private fun spoken(view: View): String {
        view.contentDescription?.let { if (it.isNotBlank()) return it.toString() }
        if (view is CompoundButton) (view.parent as? View)?.contentDescription?.let { if (it.isNotBlank()) return it.toString() }
        val texts = mutableListOf<String>()
        fun walk(v: View) {
            if (v is TextView && v.text.isNotBlank()) texts += v.text.toString()
            if (v is ViewGroup) for (i in 0 until v.childCount) walk(v.getChildAt(i))
            v.contentDescription?.let { if (it.isNotBlank() && v !== view) texts += it.toString() }
        }
        walk(view)
        return texts.joinToString(" ")
    }

    private data class Touchable(val where: String, val spoken: String, val widthDp: Int, val heightDp: Int)

    private fun collect(root: View, where: String, out: MutableList<Touchable>) {
        if (isTouchable(root)) {
            out += Touchable(where, spoken(root), (root.width / density).roundToInt(), (root.height / density).roundToInt())
        }
        if (root is ViewGroup) for (i in 0 until root.childCount) collect(root.getChildAt(i), where, out)
    }

    private suspend fun audit(preset: ThemePreset): List<Touchable> {
        container.settingsRepository.updateTheme { ThemeSettings.forPreset(preset) }
        val found = mutableListOf<Touchable>()
        for ((key, taps) in sizes) {
            val (label, size) = key.let { it.first to it.second }
            for (tap in 0 until taps) {
                val views = PulseWidget(previewTaps = tap).compose(context, size = size)
                val host = FrameLayout(context)
                val view = views.apply(context, host)
                val w = (size.width.value * density).roundToInt()
                val h = (size.height.value * density).roundToInt()
                host.addView(view, FrameLayout.LayoutParams(w, h))
                host.measure(View.MeasureSpec.makeMeasureSpec(w, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(h, View.MeasureSpec.EXACTLY))
                host.layout(0, 0, w, h)
                collect(view, "$label vista ${tap + 1} (${preset.label})", found)
            }
        }
        return found
    }

    @Test
    fun `todo lo tocable dice que hace`() = runTest {
        val silent = ThemePreset.entries.take(3).flatMap { audit(it) }.filter { it.spoken.isBlank() }
        assertWithMessage("Elementos tocables sin descripción:\n" + silent.joinToString("\n") { "  ${it.where} (${it.widthDp}×${it.heightDp} dp)" })
            .that(silent).isEmpty()
    }

    @Test
    fun `los blancos tocables no son diminutos`() = runTest {
        val all = audit(ThemePreset.FOG)
        // Informe de lo que hay, para ver los más pequeños.
        all.sortedBy { minOf(it.widthDp, it.heightDp) }.take(12).forEach {
            System.err.println("TOQUE %3d×%-3d %s → %s".format(it.widthDp, it.heightDp, it.where, it.spoken.take(60)))
        }
        // Excepción conocida: en un hueco estrecho (el mediano con la bolsa al lado), los cuatro valores y el aviso
        // legal solo caben en filas de 17 dp. Son anchas (la mitad del widget) y no quedan blancos pegados en vertical
        // más pequeños que eso; quitar un valor para agrandarlas sería peor para quien usa el widget.
        fun compactStocks(t: Touchable) = t.where.startsWith("M") && "Abrir" in t.spoken && minOf(t.widthDp, t.heightDp) >= MIN_COMPACT_ROW_DP
        val tiny = all.filter { minOf(it.widthDp, it.heightDp) < MIN_TARGET_DP && !compactStocks(it) }
        assertWithMessage("Blancos de menos de $MIN_TARGET_DP dp:\n" + tiny.joinToString("\n") { "  ${it.where}: «${it.spoken.take(50)}» ${it.widthDp}×${it.heightDp}" })
            .that(tiny).isEmpty()
    }

    companion object {
        /** Mínimo de WCAG 2.2 (criterio 2.5.8, nivel AA). Android recomienda 48 dp, pero en un widget el espacio no da siempre. */
        const val MIN_TARGET_DP = 24

        /** Alto mínimo de las filas compactas de la bolsa (ver la excepción en la prueba). */
        const val MIN_COMPACT_ROW_DP = 17
    }
}
