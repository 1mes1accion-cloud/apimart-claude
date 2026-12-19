package eus.gasteizpulse.ui.settings

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.selection.selectable
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.KeyboardArrowDown
import androidx.compose.material.icons.filled.KeyboardArrowUp
import androidx.compose.material3.Card
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Slider
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.data.settings.WidgetLayout
import eus.gasteizpulse.domain.tasks.TaskList
import eus.gasteizpulse.render.SceneStyle
import kotlin.math.roundToInt

/** Ajustes del widget: módulos, vista mediana, número de tareas, perfil de ideas y claves. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SettingsScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    val vm: SettingsViewModel = viewModel(factory = SettingsViewModel.factory(context.appContainer))
    val state by vm.state.collectAsStateWithLifecycle()

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Ajustes del widget") },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                },
            )
        },
    ) { padding ->
        if (!state.loaded) return@Scaffold
        val layout = state.settings.layout
        LazyColumn(
            modifier = Modifier.padding(padding),
            contentPadding = androidx.compose.foundation.layout.PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
        ) {
            item { ModulesCard(layout, onMove = vm::move, onToggle = vm::toggle) }
            item { MediumCard(layout, onSelect = vm::setMediumCompanion) }
            item { SceneStyleCard(state.settings.sceneStyle, onSelect = vm::setSceneStyle) }
            item {
                TasksWidgetCard(
                    count = layout.tasksShown,
                    lists = state.taskLists,
                    selectedListId = state.settings.tasksListId,
                    onCountChange = vm::setTasksShown,
                    onListChange = vm::setTasksList,
                )
            }
            item { IdeaProfileCard(state.settings.ideaProfile, onSave = vm::setIdeaProfile) }
            item {
                SecretsCard(
                    configured = state.configuredSecrets,
                    onSave = vm::saveSecret,
                    onOpenHelp = { url -> context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url))) },
                )
            }
        }
    }
}

@Composable
private fun SectionCard(title: String, subtitle: String? = null, content: @Composable () -> Unit) {
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Text(title, style = MaterialTheme.typography.titleMedium)
            if (subtitle != null) {
                Text(subtitle, style = MaterialTheme.typography.bodySmall)
            }
            Spacer(Modifier.size(8.dp))
            content()
        }
    }
}

@Composable
private fun ModulesCard(
    layout: WidgetLayout,
    onMove: (PulseModule, Int) -> Unit,
    onToggle: (PulseModule) -> Unit,
) {
    val ordered = (layout.order + PulseModule.entries).distinct()
    SectionCard("Módulos", "Orden en el widget y cuáles se ven. El primero es el protagonista.") {
        ordered.forEachIndexed { index, module ->
            val visible = module !in layout.hidden
            Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth()) {
                Text(module.title, modifier = Modifier.weight(1f))
                IconButton(onClick = { onMove(module, -1) }, enabled = index > 0) {
                    Icon(Icons.Filled.KeyboardArrowUp, contentDescription = "Subir ${module.title}")
                }
                IconButton(onClick = { onMove(module, 1) }, enabled = index < ordered.lastIndex) {
                    Icon(Icons.Filled.KeyboardArrowDown, contentDescription = "Bajar ${module.title}")
                }
                Switch(
                    checked = visible,
                    onCheckedChange = { onToggle(module) },
                    // No se puede ocultar el último módulo visible.
                    enabled = !visible || layout.visible.size > 1,
                )
            }
            if (index < ordered.lastIndex) HorizontalDivider()
        }
    }
}

@Composable
private fun SceneStyleCard(current: SceneStyle, onSelect: (SceneStyle) -> Unit) {
    SectionCard("Escena del tiempo", "Cómo se dibuja Vitoria-Gasteiz. Puedes verla en grande en la pantalla Tiempo.") {
        SceneStyle.entries.forEach { style ->
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .fillMaxWidth()
                    .selectable(selected = style == current, onClick = { onSelect(style) }, role = Role.RadioButton),
            ) {
                RadioButton(selected = style == current, onClick = null)
                Text(style.label, modifier = Modifier.padding(start = 8.dp))
            }
        }
    }
}

@Composable
private fun MediumCard(layout: WidgetLayout, onSelect: (PulseModule) -> Unit) {
    val primary = layout.visible.first()
    val companions = layout.visible.drop(1)
    SectionCard(
        "Widget mediano (4x2)",
        "${primary.title} + el módulo que elijas. Tocar la cabecera rota entre las combinaciones.",
    ) {
        if (companions.isEmpty()) {
            Text("Activa otro módulo para elegir acompañante.", style = MaterialTheme.typography.bodySmall)
        }
        companions.forEach { module ->
            val selected = module == layout.mediumCompanion ||
                (layout.mediumCompanion !in companions && module == companions.first())
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .fillMaxWidth()
                    .selectable(selected = selected, onClick = { onSelect(module) }, role = Role.RadioButton),
            ) {
                RadioButton(selected = selected, onClick = null)
                Text("${primary.title} + ${module.title}", modifier = Modifier.padding(start = 8.dp))
            }
        }
    }
}

@Composable
private fun TasksWidgetCard(
    count: Int,
    lists: List<TaskList>,
    selectedListId: Long?,
    onCountChange: (Int) -> Unit,
    onListChange: (Long?) -> Unit,
) {
    var value by remember(count) { mutableStateOf(count.toFloat()) }
    // Si la lista elegida ya no existe, el widget enseña todas.
    val effective = selectedListId?.takeIf { id -> lists.any { it.id == id } }
    SectionCard("Tareas en el widget", "Se muestran las ${value.roundToInt()} primeras pendientes.") {
        Slider(
            value = value,
            onValueChange = { value = it },
            onValueChangeFinished = { onCountChange(value.roundToInt()) },
            valueRange = WidgetLayout.MIN_TASKS.toFloat()..WidgetLayout.MAX_TASKS.toFloat(),
            steps = WidgetLayout.MAX_TASKS - WidgetLayout.MIN_TASKS - 1,
        )
        Text("Lista", style = MaterialTheme.typography.labelLarge, modifier = Modifier.padding(top = 8.dp))
        val options: List<Pair<Long?, String>> = listOf<Pair<Long?, String>>(null to "Todas las listas") +
            lists.map { it.id to it.title }
        options.forEach { (id, label) ->
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .fillMaxWidth()
                    .selectable(selected = effective == id, role = Role.RadioButton, onClick = { onListChange(id) }),
            ) {
                RadioButton(selected = effective == id, onClick = null)
                Text(label, modifier = Modifier.padding(start = 8.dp))
            }
        }
    }
}

@Composable
private fun IdeaProfileCard(profile: String, onSave: (String) -> Unit) {
    var text by rememberSaveable(profile) { mutableStateOf(profile) }
    SectionCard("Mi perfil o sector", "Orienta las ideas de negocio que propone el widget.") {
        OutlinedTextField(
            value = text,
            onValueChange = { text = it.take(200) },
            modifier = Modifier.fillMaxWidth(),
            minLines = 2,
        )
        Row(horizontalArrangement = Arrangement.End, modifier = Modifier.fillMaxWidth()) {
            TextButton(onClick = { onSave(text) }, enabled = text != profile) { Text("Guardar") }
        }
    }
}

@Composable
private fun SecretsCard(
    configured: Set<ApiSecret>,
    onSave: (ApiSecret, String) -> Unit,
    onOpenHelp: (String) -> Unit,
) {
    SectionCard(
        "Claves de API (gratuitas)",
        "Se guardan cifradas en el móvil con Android Keystore. Deja el campo vacío y guarda para borrar una clave.",
    ) {
        ApiSecret.entries.forEach { secret ->
            var text by rememberSaveable(secret) { mutableStateOf("") }
            Column(Modifier.padding(vertical = 6.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(secret.label, style = MaterialTheme.typography.labelLarge, modifier = Modifier.weight(1f))
                    if (secret in configured) {
                        Icon(
                            Icons.Filled.CheckCircle,
                            contentDescription = "Clave guardada",
                            tint = MaterialTheme.colorScheme.primary,
                        )
                    }
                }
                OutlinedTextField(
                    value = text,
                    onValueChange = { text = it.trim() },
                    singleLine = true,
                    placeholder = { Text(if (secret in configured) "•••••••• (guardada)" else "Pega aquí tu clave") },
                    visualTransformation = PasswordVisualTransformation(),
                    modifier = Modifier.fillMaxWidth(),
                )
                Row(horizontalArrangement = Arrangement.SpaceBetween, modifier = Modifier.fillMaxWidth()) {
                    TextButton(onClick = { onOpenHelp(secret.helpUrl) }) { Text("Conseguir clave gratis") }
                    TextButton(onClick = { onSave(secret, text); text = "" }) {
                        Text(if (text.isEmpty() && secret in configured) "Borrar" else "Guardar")
                    }
                }
            }
        }
    }
}
