package eus.gasteizpulse.widget.ui

import android.content.Context
import android.content.res.Configuration
import android.os.Build
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.glance.text.FontFamily
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.theme.Contrast
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.domain.theme.WidgetFont
import eus.gasteizpulse.render.DisplayFont
import kotlin.math.max
import kotlin.math.min

/** Texto sobre la escena del tiempo: siempre claro, sea cual sea el tema. */
val OnScene = Color(0xFFF5F7FA)
val OnSceneMuted = Color(0xD9E3E9F0)

/** Un aro de color alrededor de la tarjeta (de fuera adentro). */
data class CardBorder(val width: Float, val color: Color)

/**
 * Márgenes del diseño según la densidad elegida (dp).
 * Todos los módulos calculan lo que les cabe a partir de estos valores.
 */
data class WidgetMetrics(val spacing: Float, val rows: Float) {
    /** Margen interior del cuerpo del widget, bajo la cabecera. */
    val bodyPad = 6f * spacing

    /** Margen que lleva cada tarjeta por fuera; entre dos tarjetas vecinas suman el doble. */
    val cardGap = 4f * spacing

    /** Aire entre el borde de la tarjeta y su contenido. */
    val padH = 10f * spacing
    val padV = 8f * spacing

    companion object {
        val Default = WidgetMetrics(1f, 1f)
    }
}

/**
 * Todo lo que el widget necesita para pintarse con el tema elegido: colores, esquinas,
 * tipografía, densidad y los adornos propios de cada tema (aros, sombra dura, grano).
 *
 * @property background fondo del widget, con la opacidad elegida ya aplicada.
 * @property grain si el fondo lleva textura de papel (Risograph).
 * @property surface relleno de las tarjetas (translúcido en Niebla).
 * @property surfaceTints relleno propio de cada módulo, por orden de [PulseModule]; vacío = todos [surface].
 * @property borders aros de la tarjeta, de fuera adentro.
 * @property hardShadow color de la sombra dura desplazada (Risograph), o null.
 * @property cornerRadius radio de las tarjetas en dp.
 */
data class WidgetTheme(
    val preset: ThemePreset,
    val isLight: Boolean,
    val background: Color,
    val grain: Boolean,
    val surface: Color,
    val surfaceTints: List<Color>,
    val onBackground: Color,
    val muted: Color,
    val accent: Color,
    val positive: Color,
    val negative: Color,
    /** Aviso o prioridad media: ámbar sobre fondos oscuros, ocre sobre claros. */
    val warning: Color,
    val borders: List<CardBorder>,
    val hardShadow: Color?,
    val cornerRadius: Float,
    val font: WidgetFont,
    val metrics: WidgetMetrics,
) {
    fun surfaceFor(module: PulseModule): Color =
        if (surfaceTints.isEmpty()) surface else surfaceTints[module.ordinal % surfaceTints.size]

    /** Radio del widget entero: un poco mayor que el de las tarjetas, como en el sistema. */
    val rootRadius: Float get() = min(cornerRadius + 8f, 36f)

    /** Radio de botones y píldoras grandes. */
    val buttonRadius: Float get() = cornerRadius * 0.85f

    /** Radio de etiquetas pequeñas (dificultad, porcentaje…). */
    val chipRadius: Float get() = cornerRadius * 0.5f

    val borderTotal: Float get() = borders.sumOf { it.width.toDouble() }.toFloat()

    /** Desplazamiento de la sombra dura (cuesta ese espacio por abajo y por la derecha). */
    val shadowOffset: Float get() = if (hardShadow != null) SHADOW_OFFSET else 0f

    /** Espacio que se come el adorno de la tarjeta antes del contenido. */
    private val chrome: Float get() = borderTotal + shadowOffset

    /**
     * Hueco entre el borde de la tarjeta y su contenido, a cada lado. Los aros se pintan dentro de ese
     * hueco (no se suman a él), salvo que sean tan anchos que no quepa nada: entonces mandan ellos.
     */
    val insetH: Float get() = max(metrics.padH, chrome + MIN_INNER)
    val insetV: Float get() = max(metrics.padV, chrome + MIN_INNER)

    /** Padding que se pone dentro de los aros (el hueco total menos lo que ya ocupan ellos). */
    val innerPadH: Float get() = insetH - borderTotal
    val innerPadV: Float get() = insetV - borderTotal

    /** Familia de sistema con la que se escribe el texto (Glance no admite fuentes propias). */
    val fontFamily: FontFamily
        get() = when (font) {
            WidgetFont.SPACE_GROTESK -> FontFamily.SansSerif
            WidgetFont.FRAUNCES -> FontFamily.Serif
            WidgetFont.BRICOLAGE -> FontFamily("sans-serif-condensed")
            WidgetFont.JETBRAINS_MONO -> FontFamily.Monospace
        }

    /** Ancho medio de un carácter, en em, de la familia elegida: sirve para estimar cuántas líneas ocupa un texto. */
    val charEm: Float
        get() = when (font) {
            WidgetFont.SPACE_GROTESK -> 0.52f
            WidgetFont.FRAUNCES -> 0.56f
            WidgetFont.BRICOLAGE -> 0.46f
            WidgetFont.JETBRAINS_MONO -> 0.62f
        }

    /** Cuánto más (o menos) ancha es la familia elegida que la sans de sistema, con la que se dimensionaron las columnas. */
    val glyphWidth: Float get() = charEm / 0.52f

    /** Tipografía de cartel (imágenes): la fuente incluida que corresponde. */
    val displayFont: DisplayFont
        get() = when (font) {
            WidgetFont.SPACE_GROTESK -> DisplayFont.SPACE_GROTESK
            WidgetFont.FRAUNCES -> DisplayFont.FRAUNCES
            WidgetFont.BRICOLAGE -> DisplayFont.BRICOLAGE
            WidgetFont.JETBRAINS_MONO -> DisplayFont.JETBRAINS_MONO
        }

    /** Colores para texto que va sobre la escena del tiempo (cabecera a sangre). */
    fun onScene(): WidgetTheme = copy(onBackground = OnScene, muted = OnSceneMuted)

    companion object {
        const val SHADOW_OFFSET = 3f

        /** Aire mínimo entre el último aro y el contenido. */
        const val MIN_INNER = 3f

        /**
         * Opacidad del tinte de botones y etiquetas (el color del texto a poca opacidad sobre la tarjeta).
         * Es baja a propósito: un tinte fuerte le quita contraste al texto que lleva encima.
         */
        const val TINT = 0.14f

        /** Lo mismo para un botón desactivado. */
        const val TINT_OFF = 0.06f
    }
}

/** Convierte los ajustes del usuario en el tema que dibuja el widget. */
object WidgetThemes {

    /** Colores y adornos propios de cada tema, antes de aplicar los ajustes finos. */
    private data class Base(
        val isLight: Boolean,
        val background: Color,
        val grain: Boolean = false,
        val surface: Color,
        val tints: List<Color> = emptyList(),
        val onBackground: Color,
        val muted: Color,
        val accent: Color,
        val positive: Color,
        val negative: Color,
        val warning: Color = Color(0xFFFFC46B),
        val borders: List<Ring> = emptyList(),
        val hardShadow: Color? = null,
    )

    /** Aro de una tarjeta; sin color propio, usa el acento (con la opacidad indicada). */
    private data class Ring(val width: Float, val color: Color? = null, val alpha: Float = 1f)

    private val Fog = Base(
        isLight = false,
        background = Color(0xFF1B2430),
        surface = Color(0x1FFFFFFF),
        onBackground = Color(0xFFEFF3F7),
        muted = Color(0xFF9FB0C2),
        accent = Color(0xFF8EC9FF),
        positive = Color(0xFF7FD6A4),
        negative = Color(0xFFFF8F87),
    )

    private val Neon = Base(
        isLight = false,
        background = Color(0xFF05060B),
        surface = Color(0xFF0B101C),
        onBackground = Color(0xFFE9F7FF),
        muted = Color(0xFF8CA0B8),
        accent = Color(0xFF00F0FF),
        positive = Color(0xFF39FF88),
        negative = Color(0xFFFF4D8D),
    )

    private val Riso = Base(
        isLight = true,
        background = Color(0xFFF2EAD9),
        grain = true,
        surface = Color(0xFFFBF5E6),
        // Tintas planas por módulo: amarillo, rosa y verde azulado (el tiempo lleva su escena).
        tints = listOf(Color(0xFFFBF5E6), Color(0xFFFFE27A), Color(0xFFFFB6D9), Color(0xFFB7E4DE)),
        onBackground = Color(0xFF1B2660),
        muted = Color(0xFF454F85),
        accent = Color(0xFF0B58B8),
        positive = Color(0xFF00704A),
        negative = Color(0xFFC81E4A),
        warning = Color(0xFF9A5B00),
        borders = listOf(Ring(1.5f, Color(0xFF1B2660))),
        hardShadow = Color(0x551B2660),
    )

    private val Pastel = Base(
        isLight = true,
        background = Color(0xFFF7F1EA),
        surface = Color(0xFFEFE8F5),
        tints = listOf(Color(0xFFD8E8F6), Color(0xFFFBE2D3), Color(0xFFE6DCF6), Color(0xFFDAF0E0)),
        onBackground = Color(0xFF38374A),
        muted = Color(0xFF6E6C84),
        accent = Color(0xFF5B4BD8),
        positive = Color(0xFF247A4D),
        negative = Color(0xFFC8465F),
        warning = Color(0xFF9A5B00),
        borders = listOf(Ring(1.5f, Color(0xB3FFFFFF))),
    )

    /** Material You: los colores salen del fondo de pantalla (Android 12 o superior). */
    private fun dynamic(context: Context): Base? {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S) return null
        val night = (context.resources.configuration.uiMode and Configuration.UI_MODE_NIGHT_MASK) ==
            Configuration.UI_MODE_NIGHT_YES
        val scheme: ColorScheme = if (night) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        return Base(
            isLight = !night,
            background = scheme.surface,
            surface = scheme.surfaceContainerHigh,
            onBackground = scheme.onSurface,
            muted = scheme.onSurfaceVariant,
            accent = scheme.primary,
            positive = if (night) Color(0xFF7FD6A4) else Color(0xFF1F7A4C),
            negative = scheme.error,
            warning = if (night) Color(0xFFFFC46B) else Color(0xFF9A5B00),
        )
    }

    /** ¿Funciona Material You en este móvil? */
    val dynamicSupported: Boolean get() = Build.VERSION.SDK_INT >= Build.VERSION_CODES.S

    fun resolve(settings: ThemeSettings, context: Context): WidgetTheme {
        val s = settings.sanitized()
        val base = when (s.preset) {
            ThemePreset.FOG -> Fog
            ThemePreset.NEON -> Neon
            ThemePreset.RISO -> Riso
            ThemePreset.PASTEL -> Pastel
            // En un móvil sin color dinámico se cae a Niebla, que es el tema por defecto.
            ThemePreset.MATERIAL_YOU -> dynamic(context) ?: Fog
        }
        return build(base, s)
    }

    private fun build(base: Base, s: ThemeSettings): WidgetTheme {
        val root = opaque(base.background)
        // Superficie real de la tarjeta de cada módulo: su relleno (a veces translúcido) sobre el fondo.
        val cards = PulseModule.entries.map { module ->
            val fill = if (base.tints.isEmpty()) base.surface else base.tints[module.ordinal % base.tints.size]
            opaque(composite(fill, root))
        }
        val flat = listOf(root) + cards

        // Legibilidad garantizada: cada color de texto se aclara u oscurece lo justo (sin perder el tono) para
        // alcanzar 4,5:1 sobre el fondo, sobre todas las tarjetas y sobre su propio tinte de botón o etiqueta.
        // Los temas están afinados para que esto casi nunca haga falta; es la red de seguridad para un acento
        // propio o para los colores dinámicos de Material You, que no se conocen de antemano.
        fun legible(color: Color): Color {
            var current = color.copy(alpha = 1f)
            repeat(6) {
                val tinted = cards.map { composite(current.copy(alpha = WidgetTheme.TINT), it) }
                val next = (flat + tinted).fold(current) { acc, bg -> Color(Contrast.ensure(acc.toArgb(), bg.toArgb(), Contrast.TEXT)) }
                if (next == current) return current.copy(alpha = color.alpha)
                current = next
            }
            return current.copy(alpha = color.alpha)
        }

        val accent = legible(s.accent?.let { Color(it) } ?: base.accent)
        return WidgetTheme(
            preset = s.preset,
            isLight = base.isLight,
            background = base.background.copy(alpha = s.opacity),
            grain = base.grain,
            surface = base.surface,
            surfaceTints = base.tints,
            onBackground = legible(base.onBackground),
            muted = legible(base.muted),
            accent = accent,
            positive = legible(base.positive),
            negative = legible(base.negative),
            warning = legible(base.warning),
            borders = rings(base, s).map { CardBorder(it.width, (it.color ?: accent).copy(alpha = it.alpha * (it.color?.alpha ?: 1f))) },
            hardShadow = base.hardShadow,
            cornerRadius = s.cornerRadius.toFloat(),
            font = s.font,
            metrics = WidgetMetrics(s.density.spacing, s.density.rows),
        )
    }

    /** Neón: aros concéntricos que van del brillo suave al trazo vivo (un "glow" por capas). */
    private fun rings(base: Base, s: ThemeSettings): List<Ring> =
        if (s.preset == ThemePreset.NEON) {
            listOf(Ring(1.25f, alpha = 0.14f), Ring(1.25f, alpha = 0.32f), Ring(1.25f, alpha = 0.62f), Ring(1.25f))
        } else {
            base.borders
        }

    private fun opaque(color: Color) = color.copy(alpha = 1f)

    /** [top] pintado sobre [under], como lo vería el ojo. */
    private fun composite(top: Color, under: Color): Color {
        val a = top.alpha
        return Color(
            red = top.red * a + under.red * (1 - a),
            green = top.green * a + under.green * (1 - a),
            blue = top.blue * a + under.blue * (1 - a),
        )
    }

    /** Para pruebas y vistas previas: el tema por defecto sin necesidad de contexto. */
    val Default: WidgetTheme = build(Fog, ThemeSettings())
}
