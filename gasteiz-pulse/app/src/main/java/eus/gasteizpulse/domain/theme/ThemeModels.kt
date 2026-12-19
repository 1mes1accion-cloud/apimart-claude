package eus.gasteizpulse.domain.theme

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** Los cinco temas predefinidos. Cada uno trae sus propios valores de partida. */
@Serializable
enum class ThemePreset(val label: String, val tagline: String) {
    @SerialName("niebla")
    FOG("Niebla de Gasteiz", "Grises azulados y vidrio esmerilado"),

    @SerialName("neon")
    NEON("Neón nocturno", "Negro profundo, acentos eléctricos y brillo"),

    @SerialName("riso")
    RISO("Risograph", "Tintas planas sobre papel con grano"),

    @SerialName("pastel")
    PASTEL("Pastel suave", "Tonos tiza y bordes muy redondeados"),

    @SerialName("material_you")
    MATERIAL_YOU("Material You", "Colores del fondo de pantalla"),
}

/**
 * Las cuatro tipografías incluidas en la app.
 *
 * Los widgets de Android no pueden cargar fuentes propias: la temperatura grande y los
 * gráficos del tiempo se dibujan con la fuente elegida; el resto del texto usa la
 * familia del sistema más parecida.
 */
@Serializable
enum class WidgetFont(val label: String, val note: String) {
    @SerialName("space_grotesk")
    SPACE_GROTESK("Space Grotesk", "Geométrica y moderna"),

    @SerialName("fraunces")
    FRAUNCES("Fraunces", "Con serifa, cálida y de revista"),

    @SerialName("bricolage")
    BRICOLAGE("Bricolage Grotesque", "Compacta y con carácter"),

    @SerialName("jetbrains_mono")
    JETBRAINS_MONO("JetBrains Mono", "Monoespaciada, de terminal"),
}

/** Densidad del diseño: cuánto aire hay entre tarjetas y dentro de ellas. */
@Serializable
enum class Density(val label: String, val spacing: Float, val rows: Float) {
    @SerialName("compacta")
    COMPACT("Compacta", spacing = 0.6f, rows = 0.9f),

    @SerialName("normal")
    COMFORTABLE("Normal", spacing = 1f, rows = 1f),

    @SerialName("espaciosa")
    SPACIOUS("Espaciosa", spacing = 1.5f, rows = 1.1f),
}

/**
 * Apariencia del widget. Todos los valores son concretos (elegir un tema los rellena con los
 * suyos); `accent` vale null mientras se use el color de acento del tema.
 *
 * @property accent color de acento ARGB opaco, o null para el del tema.
 * @property opacity opacidad del fondo del widget (0,2 a 1).
 * @property cornerRadius radio de las esquinas de las tarjetas, en dp.
 */
@Serializable
data class ThemeSettings(
    val preset: ThemePreset = ThemePreset.FOG,
    val accent: Int? = null,
    val opacity: Float = 0.95f,
    val cornerRadius: Int = 16,
    val font: WidgetFont = WidgetFont.SPACE_GROTESK,
    val density: Density = Density.COMFORTABLE,
) {
    /** Mismos valores pero dentro de los límites admitidos (por si vienen de un archivo importado). */
    fun sanitized(): ThemeSettings = copy(
        accent = accent?.let { it or OPAQUE },
        opacity = if (opacity.isNaN()) DEFAULT_OPACITY else opacity.coerceIn(MIN_OPACITY, MAX_OPACITY),
        cornerRadius = cornerRadius.coerceIn(MIN_RADIUS, MAX_RADIUS),
    )

    /** Vuelve a los valores de partida del tema actual. */
    fun reset(): ThemeSettings = forPreset(preset)

    companion object {
        const val MIN_OPACITY = 0.2f
        const val MAX_OPACITY = 1f
        const val DEFAULT_OPACITY = 0.95f
        const val MIN_RADIUS = 0
        const val MAX_RADIUS = 32
        private const val OPAQUE = 0xFF000000.toInt()

        /** Valores de partida de cada tema. */
        fun forPreset(preset: ThemePreset): ThemeSettings = when (preset) {
            ThemePreset.FOG -> ThemeSettings(preset, null, 0.95f, 16, WidgetFont.SPACE_GROTESK, Density.COMFORTABLE)
            ThemePreset.NEON -> ThemeSettings(preset, null, 0.92f, 12, WidgetFont.JETBRAINS_MONO, Density.COMFORTABLE)
            ThemePreset.RISO -> ThemeSettings(preset, null, 1f, 4, WidgetFont.BRICOLAGE, Density.COMFORTABLE)
            ThemePreset.PASTEL -> ThemeSettings(preset, null, 0.96f, 28, WidgetFont.FRAUNCES, Density.COMFORTABLE)
            ThemePreset.MATERIAL_YOU -> ThemeSettings(preset, null, 0.95f, 24, WidgetFont.SPACE_GROTESK, Density.COMFORTABLE)
        }

        /** Colores de acento que ofrece la pantalla de apariencia (ARGB opacos). */
        val ACCENT_SWATCHES: List<Pair<String, Int>> = listOf(
            "Azul" to 0xFF4F9DFF.toInt(),
            "Cian" to 0xFF00D4E6.toInt(),
            "Verde" to 0xFF2ECC8F.toInt(),
            "Lima" to 0xFFA3D930.toInt(),
            "Amarillo" to 0xFFFFC531.toInt(),
            "Naranja" to 0xFFFF8A3D.toInt(),
            "Rojo" to 0xFFFF5A5F.toInt(),
            "Rosa" to 0xFFFF4FA3.toInt(),
            "Violeta" to 0xFF9B6BFF.toInt(),
            "Gris" to 0xFF94A3B8.toInt(),
        )
    }
}
