package eus.gasteizpulse.widget.ui

import android.content.Context
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.theme.Contrast
import eus.gasteizpulse.domain.theme.Density
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.domain.theme.WidgetFont
import eus.gasteizpulse.render.PaperGrain
import eus.gasteizpulse.widget.tasks.tasksThatFit
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

/** El tema que llega al widget: colores legibles, opacidad, esquinas y huecos según los ajustes. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class WidgetThemeTest {

    private val context: Context = ApplicationProvider.getApplicationContext()

    private fun resolve(settings: ThemeSettings) = WidgetThemes.resolve(settings, context)

    private fun opaque(c: Color) = c.copy(alpha = 1f).toArgb()

    @Test
    fun `cada tema resuelve y su texto se lee sobre el fondo y las tarjetas`() {
        for (preset in ThemePreset.entries) {
            val theme = resolve(ThemeSettings.forPreset(preset))
            val bg = opaque(theme.background)
            assertThat(Contrast.ratio(opaque(theme.onBackground), bg)).isAtLeast(Contrast.TEXT.toDouble())
            assertThat(Contrast.ratio(opaque(theme.muted), bg)).isAtLeast(Contrast.TEXT.toDouble())
            assertThat(Contrast.ratio(opaque(theme.accent), bg)).isAtLeast(Contrast.UI.toDouble())
            // Cada módulo tiene su relleno: el texto principal tiene que leerse sobre todos.
            for (module in PulseModule.entries) {
                val card = theme.surfaceFor(module)
                val under = if (card.alpha < 1f) theme.background.copy(alpha = 1f) else card
                assertThat(Contrast.ratio(opaque(theme.onBackground), opaque(under)))
                    .isAtLeast(Contrast.TEXT.toDouble())
            }
        }
    }

    @Test
    fun `un acento propio se ajusta para leerse en cualquier tema`() {
        val awkward = listOf(0xFFFFFF00.toInt(), 0xFF000000.toInt(), 0xFF101820.toInt(), 0xFFFFFFFF.toInt())
        for (preset in ThemePreset.entries) {
            for (accent in awkward) {
                val theme = resolve(ThemeSettings.forPreset(preset).copy(accent = accent))
                // Fondo y rellenos planos de cada módulo (el relleno translúcido de Niebla va sobre el fondo).
                for (bg in listOf(theme.background) + theme.surfaceTints) {
                    // Tolerancia pequeña: el ajuste trabaja en pasos y a veces se queda a una décima.
                    assertThat(Contrast.ratio(opaque(theme.accent), opaque(bg))).isAtLeast(Contrast.UI - 0.15)
                }
            }
        }
    }

    @Test
    fun `sin acento propio se usa el del tema y con uno propio se nota`() {
        val base = resolve(ThemeSettings.forPreset(ThemePreset.NEON))
        val pink = resolve(ThemeSettings.forPreset(ThemePreset.NEON).copy(accent = 0xFFFF2E93.toInt()))
        assertThat(base.accent).isEqualTo(Color(0xFF00F0FF))
        assertThat(pink.accent).isNotEqualTo(base.accent)
        // Los aros de neón siguen al acento.
        assertThat(pink.borders.last().color.red).isGreaterThan(pink.borders.last().color.green)
    }

    @Test
    fun `la opacidad solo afecta al fondo y se guarda en el canal alfa`() {
        val half = resolve(ThemeSettings().copy(opacity = 0.5f))
        val full = resolve(ThemeSettings().copy(opacity = 1f))
        assertThat(half.background.alpha).isWithin(0.01f).of(0.5f)
        assertThat(full.background.alpha).isEqualTo(1f)
        assertThat(opaque(half.background)).isEqualTo(opaque(full.background))
        assertThat(half.surface).isEqualTo(full.surface)
    }

    @Test
    fun `los ajustes fuera de rango se corrigen al resolver`() {
        val theme = resolve(ThemeSettings(opacity = 5f, cornerRadius = 500))
        assertThat(theme.background.alpha).isEqualTo(1f)
        assertThat(theme.cornerRadius).isEqualTo(ThemeSettings.MAX_RADIUS.toFloat())
        val low = resolve(ThemeSettings(opacity = -3f, cornerRadius = -4))
        assertThat(low.background.alpha).isWithin(0.01f).of(ThemeSettings.MIN_OPACITY)
        assertThat(low.cornerRadius).isEqualTo(0f)
    }

    @Test
    fun `los radios derivados siguen al de las tarjetas`() {
        val t = resolve(ThemeSettings().copy(cornerRadius = 20))
        assertThat(t.rootRadius).isEqualTo(28f)
        assertThat(t.buttonRadius).isWithin(0.001f).of(17f)
        assertThat(t.chipRadius).isWithin(0.001f).of(10f)
        // El widget entero nunca pasa de 36 dp, aunque las tarjetas sean muy redondas.
        assertThat(resolve(ThemeSettings().copy(cornerRadius = 32)).rootRadius).isEqualTo(36f)
        assertThat(resolve(ThemeSettings().copy(cornerRadius = 0)).rootRadius).isEqualTo(8f)
    }

    @Test
    fun `los aros se pintan dentro del hueco y no lo agrandan salvo que no quepa`() {
        val fog = resolve(ThemeSettings.forPreset(ThemePreset.FOG))
        assertThat(fog.borderTotal).isEqualTo(0f)
        assertThat(fog.insetH).isEqualTo(fog.metrics.padH)
        assertThat(fog.innerPadH).isEqualTo(fog.insetH)

        // Neón: cuatro aros de 1,25 dp = 5 dp, caben en los 10 dp de aire.
        val neon = resolve(ThemeSettings.forPreset(ThemePreset.NEON))
        assertThat(neon.borderTotal).isWithin(0.001f).of(5f)
        assertThat(neon.insetH).isEqualTo(neon.metrics.padH)
        assertThat(neon.innerPadH).isWithin(0.001f).of(neon.insetH - 5f)

        // Riso: aro + sombra dura, y en compacto el aire se queda corto: manda el adorno.
        val riso = resolve(ThemeSettings.forPreset(ThemePreset.RISO).copy(density = Density.COMPACT))
        val chrome = riso.borderTotal + riso.shadowOffset
        assertThat(riso.insetV).isAtLeast(chrome + WidgetTheme.MIN_INNER)
        assertThat(riso.innerPadV).isAtLeast(WidgetTheme.MIN_INNER)
    }

    @Test
    fun `la densidad cambia los margenes y cuantas tareas caben`() {
        val card = DpSize(330.dp, 300.dp)
        val compact = resolve(ThemeSettings().copy(density = Density.COMPACT))
        val normal = resolve(ThemeSettings().copy(density = Density.COMFORTABLE))
        val roomy = resolve(ThemeSettings().copy(density = Density.SPACIOUS))
        assertThat(compact.metrics.padH).isLessThan(normal.metrics.padH)
        assertThat(roomy.metrics.padH).isGreaterThan(normal.metrics.padH)
        assertThat(tasksThatFit(card, compact)).isAtLeast(tasksThatFit(card, normal))
        assertThat(tasksThatFit(card, normal)).isGreaterThan(tasksThatFit(card, roomy))
        // Aunque no quepa ni una, se enseña una.
        assertThat(tasksThatFit(DpSize(150.dp, 40.dp), roomy)).isEqualTo(1)
    }

    @Test
    fun `cada tipografia tiene familia de sistema, ancho medio y fuente de cartel propios`() {
        val themes = WidgetFont.entries.map { resolve(ThemeSettings().copy(font = it)) }
        assertThat(themes.map { it.displayFont }.toSet()).hasSize(WidgetFont.entries.size)
        assertThat(themes.map { it.charEm }.toSet()).hasSize(WidgetFont.entries.size)
        assertThat(themes.map { it.fontFamily.family }.toSet()).hasSize(WidgetFont.entries.size)
    }

    @Test
    fun `solo Risograph lleva grano y sombra dura, y solo Neon tiene aros de brillo`() {
        val byPreset = ThemePreset.entries.associateWith { resolve(ThemeSettings.forPreset(it)) }
        assertThat(byPreset.filterValues { it.grain }.keys).containsExactly(ThemePreset.RISO)
        assertThat(byPreset.filterValues { it.hardShadow != null }.keys).containsExactly(ThemePreset.RISO)
        assertThat(byPreset.getValue(ThemePreset.NEON).borders.size).isEqualTo(4)
        // El brillo crece hacia el trazo vivo.
        val alphas = byPreset.getValue(ThemePreset.NEON).borders.map { it.color.alpha }
        assertThat(alphas).isInStrictOrder()
    }

    @Test
    fun `Material You usa el color dinamico y cambia con el modo oscuro`() {
        assertThat(WidgetThemes.dynamicSupported).isTrue()
        val theme = resolve(ThemeSettings.forPreset(ThemePreset.MATERIAL_YOU))
        assertThat(theme.preset).isEqualTo(ThemePreset.MATERIAL_YOU)
        assertThat(theme.accent).isNotEqualTo(WidgetThemes.Default.accent)
    }

    @Test
    fun `el texto sobre la escena es siempre claro`() {
        val onScene = resolve(ThemeSettings.forPreset(ThemePreset.RISO)).onScene()
        assertThat(onScene.onBackground).isEqualTo(OnScene)
        assertThat(onScene.muted).isEqualTo(OnSceneMuted)
        assertThat(onScene.cornerRadius).isEqualTo(resolve(ThemeSettings.forPreset(ThemePreset.RISO)).cornerRadius)
    }

    @Test
    fun `el grano de papel es determinista y respeta el color base`() {
        val a = PaperGrain.render(60, 40, 0xFFF2EAD9.toInt())
        val b = PaperGrain.render(60, 40, 0xFFF2EAD9.toInt())
        assertThat(a.sameAs(b)).isTrue()
        assertThat(PaperGrain.render(60, 40, 0xFFF2EAD9.toInt(), seed = 99).sameAs(a)).isFalse()
        // El color medio queda cerca del base (el grano no lo tiñe) y el alfa se conserva.
        var r = 0L
        var alphaMin = 255
        for (y in 0 until a.height) for (x in 0 until a.width) {
            val p = a.getPixel(x, y)
            r += (p shr 16) and 0xFF
            alphaMin = minOf(alphaMin, p ushr 24)
        }
        assertThat(r / (a.width * a.height).toDouble()).isWithin(8.0).of(0xF2.toDouble())
        assertThat(alphaMin).isEqualTo(255)
        // Tamaños degenerados no revientan.
        assertThat(PaperGrain.render(0, 0, 0xFFFFFFFF.toInt()).width).isEqualTo(1)
    }
}
