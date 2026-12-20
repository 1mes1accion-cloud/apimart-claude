package eus.gasteizpulse.ui.theme

import androidx.compose.runtime.Composable
import androidx.compose.ui.platform.LocalDensity

/** Desde esta escala de letra del sistema, lo que iba en una fila de varias columnas pasa a apilarse. */
private const val LARGE_TEXT = 1.3f

/**
 * `true` si el usuario ha subido el tamaño de letra del sistema lo bastante como para que las filas con varias
 * cifras o etiquetas cortas dejen de caber en una línea. La app escala sin límite, así que esas filas se reorganizan
 * (apilan, o pasan a menos columnas) en vez de partir las palabras letra a letra.
 */
@Composable
fun largeText(): Boolean = LocalDensity.current.fontScale >= LARGE_TEXT
