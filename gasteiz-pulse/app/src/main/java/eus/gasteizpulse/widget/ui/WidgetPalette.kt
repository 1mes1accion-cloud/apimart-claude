package eus.gasteizpulse.widget.ui

import androidx.compose.ui.graphics.Color

/**
 * Paleta provisional del widget ("Niebla de Gasteiz").
 * En la fase de personalización se sustituye por el tema elegido por el usuario.
 */
data class WidgetPalette(
    val background: Color,
    val surface: Color,
    val onBackground: Color,
    val muted: Color,
    val accent: Color,
    val positive: Color,
    val negative: Color,
) {
    companion object {
        val Fog = WidgetPalette(
            background = Color(0xF21B2430),
            surface = Color(0x33FFFFFF),
            onBackground = Color(0xFFEFF3F7),
            muted = Color(0xFF9FB0C2),
            accent = Color(0xFF8EC9FF),
            positive = Color(0xFF7FD6A4),
            negative = Color(0xFFFF8F87),
        )
    }
}
