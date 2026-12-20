package eus.gasteizpulse.widget.ui

import android.content.Context
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertWithMessage
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.theme.Contrast
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

/**
 * Auditoría de contraste (WCAG 2.1): cada color de texto o de adorno que el widget pinta, sobre la
 * superficie real que tiene debajo, en los cinco temas, claro y oscuro (Material You) y con acentos propios.
 *
 * Mínimos: 4,5:1 para texto normal y 3:1 para texto grande en negrita (18 sp o más) y para elementos gráficos
 * (casillas, barras de prioridad, medidores). El fondo se evalúa opaco, que es el caso más favorable: con
 * transparencia, lo que se lea dependerá además del fondo de pantalla del usuario.
 */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class ContrastAuditTest {

    private val context: Context = ApplicationProvider.getApplicationContext()

    private fun over(top: Color, under: Color): Color {
        val a = top.alpha
        return Color(
            red = top.red * a + under.red * (1 - a),
            green = top.green * a + under.green * (1 - a),
            blue = top.blue * a + under.blue * (1 - a),
        )
    }

    private fun ratio(fg: Color, bg: Color) = Contrast.ratio(fg.copy(alpha = 1f).toArgb(), bg.copy(alpha = 1f).toArgb())

    /** Superficie real de una tarjeta: su relleno (a veces translúcido) sobre el fondo opaco. */
    private fun card(theme: WidgetTheme, module: PulseModule): Color =
        over(theme.surfaceFor(module), theme.background.copy(alpha = 1f))

    private fun audit(label: String, theme: WidgetTheme): List<String> {
        val failures = mutableListOf<String>()
        fun check(what: String, fg: Color, bg: Color, minimum: Double) {
            val r = ratio(fg, bg)
            if (r < minimum - 0.005) failures += "$label · $what: %.2f:1 (mínimo %.1f)".format(r, minimum)
        }
        val root = theme.background.copy(alpha = 1f)

        // Cabecera y texto suelto sobre el fondo del widget.
        check("texto principal sobre el fondo", theme.onBackground, root, 4.5)
        check("texto secundario sobre el fondo", theme.muted, root, 4.5)

        for (module in PulseModule.entries) {
            val surface = card(theme, module)
            check("texto principal sobre ${module.title}", theme.onBackground, surface, 4.5)
            check("texto secundario sobre ${module.title}", theme.muted, surface, 4.5)
            // Elementos gráficos de color que se ven sobre cualquier tarjeta (casillas, aros, barras, medidores).
            for ((name, c) in listOf("positivo" to theme.positive, "negativo" to theme.negative, "aviso" to theme.warning, "acento" to theme.accent)) {
                check("$name (gráfico) sobre ${module.title}", c, surface, 3.0)
            }
        }

        // Bolsa: la variación del día es texto pequeño en verde, rojo o gris, también sobre su etiqueta con tinte.
        val stocks = card(theme, PulseModule.STOCKS)
        for ((name, c) in listOf("positiva" to theme.positive, "negativa" to theme.negative, "sin cambio" to theme.muted)) {
            check("variación $name (texto) sobre Bolsa", c, stocks, 4.5)
            check("variación $name sobre su etiqueta", c, over(c.copy(alpha = WidgetTheme.TINT), stocks), 4.5)
        }

        // Tareas: fecha de hoy (acento) o vencida (rojo) como texto; «+» de 18 sp en negrita sobre su botón.
        val tasks = card(theme, PulseModule.TASKS)
        check("fecha de hoy (acento) sobre Tareas", theme.accent, tasks, 4.5)
        check("fecha vencida (negativo) sobre Tareas", theme.negative, tasks, 4.5)
        check("«+» sobre su botón de Tareas", theme.accent, over(theme.accent.copy(alpha = WidgetTheme.TINT), tasks), 3.0)

        // Idea: botones con texto de 11 sp en negrita (acento, o aviso si la idea está guardada) y etiqueta de
        // dificultad de 9 sp, todo sobre su tinte. El cuerpo del texto va al 90 % de opacidad.
        val idea = card(theme, PulseModule.IDEA)
        check("botón (acento) de Idea", theme.accent, over(theme.accent.copy(alpha = WidgetTheme.TINT), idea), 4.5)
        check("botón guardada (aviso) de Idea", theme.warning, over(theme.warning.copy(alpha = WidgetTheme.TINT), idea), 4.5)
        for ((name, c) in listOf("fácil" to theme.positive, "media" to theme.warning, "difícil" to theme.negative)) {
            check("etiqueta de dificultad $name", c, over(c.copy(alpha = WidgetTheme.TINT), idea), 4.5)
        }
        check("cuerpo de la idea (90 %)", over(theme.onBackground.copy(alpha = 0.9f), idea), idea, 4.5)
        // (El texto de un botón desactivado queda fuera: WCAG exime a los controles inactivos.)
        return failures
    }

    @Test
    fun `los cinco temas cumplen los contrastes minimos`() {
        val failures = ThemePreset.entries.flatMap { preset ->
            audit(preset.label, WidgetThemes.resolve(ThemeSettings.forPreset(preset), context))
        }
        assertWithMessage(failures.joinToString("\n", prefix = "\n")).that(failures).isEmpty()
    }

    @Test
    fun `Material You oscuro tambien`() {
        RuntimeEnvironment.setQualifiers("+night")
        val theme = WidgetThemes.resolve(ThemeSettings.forPreset(ThemePreset.MATERIAL_YOU), context)
        val failures = audit("Material You (oscuro)", theme)
        assertWithMessage(failures.joinToString("\n", prefix = "\n")).that(failures).isEmpty()
    }

    @Test
    fun `un acento propio tampoco rompe el contraste`() {
        val accents = listOf(0xFFFFFF00.toInt(), 0xFF000000.toInt(), 0xFFFFFFFF.toInt(), 0xFF00D4E6.toInt(), 0xFFFF4FA3.toInt(), 0xFF94A3B8.toInt())
        val failures = ThemePreset.entries.flatMap { preset ->
            accents.flatMap { accent ->
                audit("${preset.label} + #%06X".format(accent and 0xFFFFFF), WidgetThemes.resolve(ThemeSettings.forPreset(preset).copy(accent = accent), context))
            }
        }
        assertWithMessage(failures.joinToString("\n", prefix = "\n")).that(failures).isEmpty()
    }
}
