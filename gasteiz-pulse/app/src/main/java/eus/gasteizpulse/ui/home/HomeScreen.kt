package eus.gasteizpulse.ui.home

import android.appwidget.AppWidgetManager
import android.content.ComponentName
import android.content.Context
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowRight
import androidx.compose.material.icons.filled.AddToHomeScreen
import androidx.compose.material.icons.filled.Checklist
import androidx.compose.material.icons.filled.Lightbulb
import androidx.compose.material.icons.filled.Palette
import androidx.compose.material.icons.filled.ShowChart
import androidx.compose.material.icons.filled.Tune
import androidx.compose.material.icons.filled.WbCloudy
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.widget.PulseWidgetReceiver

/** Pantalla de inicio de la app: acceso a cada módulo, a los ajustes y a fijar el widget. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun HomeScreen(onOpenModule: (PulseModule) -> Unit, onOpenSettings: () -> Unit, onOpenAppearance: () -> Unit) {
    val context = LocalContext.current
    Scaffold(topBar = { TopAppBar(title = { Text("Gasteiz Pulse") }) }) { padding ->
        LazyColumn(
            modifier = Modifier.padding(padding),
            contentPadding = androidx.compose.foundation.layout.PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item { PinWidgetCard(context) }
            items(PulseModule.entries) { module ->
                EntryCard(
                    icon = module.icon(),
                    title = module.title,
                    subtitle = module.subtitle(),
                    onClick = { onOpenModule(module) },
                )
            }
            item {
                EntryCard(
                    icon = Icons.Filled.Palette,
                    title = "Apariencia",
                    subtitle = "Temas, colores, esquinas, tipografía y vista previa",
                    onClick = onOpenAppearance,
                )
            }
            item {
                EntryCard(
                    icon = Icons.Filled.Tune,
                    title = "Ajustes del widget",
                    subtitle = "Orden y visibilidad de los módulos, claves de API",
                    onClick = onOpenSettings,
                )
            }
        }
    }
}

@Composable
private fun PinWidgetCard(context: Context) {
    val manager = AppWidgetManager.getInstance(context)
    val canPin = manager.isRequestPinAppWidgetSupported
    Card(
        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer),
        modifier = Modifier.fillMaxWidth(),
    ) {
        Column(Modifier.padding(16.dp)) {
            Text("Añade el widget a tu pantalla de inicio", style = MaterialTheme.typography.titleMedium)
            Spacer(Modifier.size(4.dp))
            Text(
                if (canPin) {
                    "Toca el botón, o mantén pulsado un hueco de la pantalla de inicio → Widgets → Gasteiz Pulse."
                } else {
                    "Mantén pulsado un hueco de la pantalla de inicio → Widgets → Gasteiz Pulse."
                },
                style = MaterialTheme.typography.bodyMedium,
            )
            if (canPin) {
                Spacer(Modifier.size(12.dp))
                Button(onClick = {
                    manager.requestPinAppWidget(ComponentName(context, PulseWidgetReceiver::class.java), null, null)
                }) {
                    Icon(Icons.Filled.AddToHomeScreen, contentDescription = null)
                    Spacer(Modifier.size(8.dp))
                    Text("Añadir widget")
                }
            }
        }
    }
}

@Composable
private fun EntryCard(icon: ImageVector, title: String, subtitle: String, onClick: () -> Unit) {
    Card(modifier = Modifier.fillMaxWidth().clickable(onClick = onClick)) {
        Row(Modifier.padding(16.dp), verticalAlignment = Alignment.CenterVertically) {
            Icon(icon, contentDescription = null, tint = MaterialTheme.colorScheme.primary)
            Column(Modifier.weight(1f).padding(horizontal = 16.dp)) {
                Text(title, style = MaterialTheme.typography.titleMedium)
                Text(subtitle, style = MaterialTheme.typography.bodySmall)
            }
            Icon(Icons.AutoMirrored.Filled.KeyboardArrowRight, contentDescription = null)
        }
    }
}

private fun PulseModule.icon(): ImageVector = when (this) {
    PulseModule.WEATHER -> Icons.Filled.WbCloudy
    PulseModule.TASKS -> Icons.Filled.Checklist
    PulseModule.IDEA -> Icons.Filled.Lightbulb
    PulseModule.STOCKS -> Icons.Filled.ShowChart
}

private fun PulseModule.subtitle(): String = when (this) {
    PulseModule.WEATHER -> "Pronóstico detallado de Vitoria-Gasteiz"
    PulseModule.TASKS -> "Listas, prioridades y recordatorios"
    PulseModule.IDEA -> "Ideas de negocio para construir con Claude Code"
    PulseModule.STOCKS -> "BABA · GOOGL · ORCL · NVDA"
}
