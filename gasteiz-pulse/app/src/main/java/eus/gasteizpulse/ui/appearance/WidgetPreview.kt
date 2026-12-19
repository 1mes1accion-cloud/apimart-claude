package eus.gasteizpulse.ui.appearance

import android.content.Context
import android.view.MotionEvent
import android.view.View
import android.widget.FrameLayout
import android.widget.RemoteViews
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.requiredSize
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.glance.appwidget.compose
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.widget.PulseWidget
import kotlin.math.min
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext

/** Los tres tamaños del widget, a una medida habitual de móvil (dp). */
enum class PreviewSize(val label: String, val description: String, val dp: DpSize) {
    SMALL("S · 2×2", "pequeño", DpSize(170.dp, 180.dp)),
    MEDIUM("M · 4×2", "mediano", DpSize(340.dp, 180.dp)),
    LARGE("L · 4×4", "grande", DpSize(340.dp, 380.dp)),
}

/**
 * Vista previa del widget real, dibujada por el mismo código que el de la pantalla de inicio:
 * se compone con Glance, se convierte en RemoteViews y se infla aquí. Así lo que se ve es
 * exactamente lo que se verá, no una maqueta.
 *
 * El tema se recibe sin guardar ([theme]), de modo que se actualiza mientras se arrastra un
 * deslizador. Cada cambio espera un instante antes de redibujar para no componer en cada píxel.
 */
@Composable
fun WidgetPreview(
    theme: ThemeSettings,
    scene: SceneStyle,
    size: PreviewSize,
    modifier: Modifier = Modifier,
) {
    val context = LocalContext.current
    var views by remember { mutableStateOf<RemoteViews?>(null) }
    var failed by remember { mutableStateOf(false) }

    LaunchedEffect(theme, scene, size) {
        delay(DEBOUNCE_MS)
        try {
            // Fuera del hilo de la interfaz: componer el widget dibuja la escena y las gráficas en bitmaps,
            // y no debe notarse mientras se arrastra un deslizador.
            views = withContext(Dispatchers.Default) {
                PulseWidget(previewTaps = 0, themeOverride = theme).compose(context, size = size.dp)
            }
            failed = false
        } catch (e: CancellationException) {
            throw e
        } catch (e: Exception) {
            failed = true
        }
    }

    val description = "Vista previa del widget, tamaño ${size.description}"
    // El "fondo de pantalla" de detrás deja ver qué pasa al bajar la opacidad.
    Box(
        modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(24.dp))
            .background(Brush.linearGradient(listOf(Color(0xFF2F5F6B), Color(0xFF6B4F8A), Color(0xFFC77D5E))))
            .padding(12.dp),
        contentAlignment = Alignment.Center,
    ) {
        BoxWithConstraints(Modifier.fillMaxWidth(), contentAlignment = Alignment.Center) {
            // Si no cabe en el espacio que deja la pantalla, se reduce entero (ya no hay toques que perder).
            val scale = min(1f, min(maxWidth / size.dp.width, maxHeight / size.dp.height))
            Box(
                Modifier
                    .size(size.dp.width * scale, size.dp.height * scale)
                    .semantics { contentDescription = description },
                contentAlignment = Alignment.Center,
            ) {
                val rv = views
                when {
                    failed && rv == null -> Text(
                        "No se pudo dibujar la vista previa.",
                        style = MaterialTheme.typography.bodySmall,
                        color = Color.White,
                    )
                    rv != null -> AndroidView(
                        factory = { PreviewFrame(it) },
                        update = { frame -> frame.show(rv, context) },
                        modifier = Modifier
                            .requiredSize(size.dp.width, size.dp.height)
                            .graphicsLayer { scaleX = scale; scaleY = scale },
                    )
                }
            }
        }
    }
}

private const val DEBOUNCE_MS = 150L

/**
 * Contenedor de la vista previa. Se traga los toques: el widget lleva PendingIntents (abrir la
 * app, marcar una tarea…) y aquí no deben dispararse. Los gestos de desplazamiento pasan de largo.
 */
internal class PreviewFrame(context: Context) : FrameLayout(context) {

    private var shown: RemoteViews? = null

    init {
        // Para TalkBack la vista previa es una sola imagen con su descripción; no se recorre por dentro.
        importantForAccessibility = IMPORTANT_FOR_ACCESSIBILITY_NO_HIDE_DESCENDANTS
    }

    fun show(views: RemoteViews, context: Context) {
        if (shown === views) return
        shown = views
        removeAllViews()
        val inflated: View? = try {
            views.apply(context, this)
        } catch (e: Exception) {
            null
        }
        if (inflated != null) addView(inflated, LayoutParams(LayoutParams.MATCH_PARENT, LayoutParams.MATCH_PARENT))
    }

    override fun onInterceptTouchEvent(ev: MotionEvent): Boolean = true

    override fun onTouchEvent(event: MotionEvent): Boolean = false
}
