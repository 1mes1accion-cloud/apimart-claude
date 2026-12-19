package eus.gasteizpulse.ui.theme

import android.os.Build
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext

/** Colores base "Niebla de Gasteiz" para cuando no hay color dinámico (Android < 12). */
private val FogLight = lightColorScheme(
    primary = Color(0xFF2F5F8A),
    onPrimary = Color.White,
    secondary = Color(0xFF5B7086),
    tertiary = Color(0xFFC9733A),
    background = Color(0xFFF4F7FA),
    surface = Color(0xFFF4F7FA),
    surfaceVariant = Color(0xFFDDE4EC),
)

private val FogDark = darkColorScheme(
    primary = Color(0xFF8EC9FF),
    onPrimary = Color(0xFF0B2236),
    secondary = Color(0xFFB4C5D6),
    tertiary = Color(0xFFFFB37A),
    background = Color(0xFF111821),
    surface = Color(0xFF111821),
    surfaceVariant = Color(0xFF26313D),
)

/** Tema de la app de configuración (Material 3, con color dinámico en Android 12+). */
@Composable
fun PulseAppTheme(
    dark: Boolean = isSystemInDarkTheme(),
    dynamic: Boolean = true,
    content: @Composable () -> Unit,
) {
    val context = LocalContext.current
    val scheme = when {
        dynamic && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S ->
            if (dark) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        dark -> FogDark
        else -> FogLight
    }
    MaterialTheme(colorScheme = scheme, content = content)
}
