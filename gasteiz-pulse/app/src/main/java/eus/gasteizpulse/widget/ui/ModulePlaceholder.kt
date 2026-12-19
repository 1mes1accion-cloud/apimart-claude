package eus.gasteizpulse.widget.ui

import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.glance.GlanceModifier
import androidx.glance.action.clickable
import androidx.glance.appwidget.action.actionStartActivity
import androidx.glance.appwidget.cornerRadius
import androidx.glance.background
import androidx.glance.layout.Alignment
import androidx.glance.layout.Box
import androidx.glance.layout.Column
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.padding
import androidx.glance.semantics.contentDescription
import androidx.glance.semantics.semantics
import androidx.glance.text.FontWeight
import androidx.glance.text.Text
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.ui.MainActivity

/** Fase en la que llega cada módulo (los marcadores desaparecen al implementarlos). */
private fun PulseModule.phase(): Int = when (this) {
    PulseModule.WEATHER -> 2
    PulseModule.TASKS -> 3
    PulseModule.STOCKS -> 4
    PulseModule.IDEA -> 5
}

/** Marcador de un módulo aún no implementado. Un toque abre su pantalla en la app. */
@Composable
fun ModulePlaceholder(
    context: Context,
    module: PulseModule,
    palette: WidgetPalette,
    modifier: GlanceModifier = GlanceModifier,
) {
    // El tamaño lo decide quien llama (peso en fila/columna). La caja exterior deja
    // el hueco entre tarjetas; en Glance el fondo ocupa toda la vista, padding incluido.
    Box(modifier = modifier.padding(4.dp)) {
        Column(
            modifier = GlanceModifier
                .fillMaxSize()
                .cornerRadius(16.dp)
                .background(palette.surface)
                .padding(10.dp)
                .clickable(actionStartActivity(openIntent(context, module)))
                .semantics { contentDescription = "${module.title}. Abrir en la app" },
            verticalAlignment = Alignment.CenterVertically,
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Text(
                text = module.title,
                maxLines = 1,
                style = TextStyle(
                    color = ColorProvider(palette.onBackground),
                    fontSize = 14.sp,
                    fontWeight = FontWeight.Bold,
                ),
            )
            Text(
                text = "Llega en la fase ${module.phase()}",
                maxLines = 2,
                style = TextStyle(color = ColorProvider(palette.muted), fontSize = 11.sp),
            )
        }
    }
}

/** Intent explícito con URI propia: cada módulo abre su pantalla (deep link). */
fun openIntent(context: Context, module: PulseModule): Intent =
    Intent(Intent.ACTION_VIEW, Uri.parse("gasteizpulse://open/${module.name.lowercase()}"))
        .setClass(context, MainActivity::class.java)
        .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
