package eus.gasteizpulse.ui.quickadd

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.paneTitle
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.dp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.ui.tasks.TaskEditorContent
import eus.gasteizpulse.ui.tasks.TaskForm
import eus.gasteizpulse.ui.theme.PulseAppTheme
import kotlinx.coroutines.NonCancellable
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.time.LocalDateTime

/**
 * Ventana flotante para añadir una tarea desde el "+" del widget, sin abrir la app entera.
 * El tema translúcido deja ver la pantalla de inicio detrás; tocar fuera la cierra.
 */
class QuickAddActivity : ComponentActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        val requestedList = intent.getLongExtra(EXTRA_LIST_ID, TaskForm.NO_LIST)
        setContent {
            PulseAppTheme {
                QuickAddDialog(requestedList = requestedList, onClose = ::finish)
            }
        }
    }

    companion object {
        /** Lista en la que se añade (la del widget). -1: la primera. */
        const val EXTRA_LIST_ID = "list_id"
    }
}

@Composable
private fun QuickAddDialog(requestedList: Long, onClose: () -> Unit) {
    val container = androidx.compose.ui.platform.LocalContext.current.appContainer
    val repository = container.taskRepository
    val lists by repository.lists.collectAsState(initial = null)
    val now = remember { LocalDateTime.now(container.clock) }
    var form by rememberSaveable { mutableStateOf(TaskForm()) }
    var saving by remember { mutableStateOf(false) }
    val scope = rememberCoroutineScope()

    // Lista inicial: la del widget si sigue existiendo; si no, la primera.
    LaunchedEffect(lists) {
        val available = lists ?: return@LaunchedEffect
        if (available.isNotEmpty() && available.none { it.id == form.listId }) {
            form = form.copy(listId = available.firstOrNull { it.id == requestedList }?.id ?: available.first().id)
        }
    }

    val save: () -> Unit = save@{
        if (!form.canSave || saving) return@save
        saving = true
        scope.launch {
            // Se termina de guardar aunque la ventana se cierre a la vez.
            withContext(NonCancellable) { repository.add(form.toDraft(LocalDateTime.now(container.clock), container.zone)) }
            onClose()
        }
    }

    Box(
        Modifier
            .fillMaxSize()
            .background(Color.Black.copy(alpha = 0.45f))
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null, onClick = onClose)
            .safeDrawingPadding()
            .imePadding()
            .padding(16.dp),
        contentAlignment = Alignment.Center,
    ) {
        Surface(
            shape = MaterialTheme.shapes.extraLarge,
            tonalElevation = 6.dp,
            modifier = Modifier
                .widthIn(max = 520.dp)
                .fillMaxWidth()
                // Absorbe los toques para que no cierren la ventana.
                .clickable(interactionSource = remember { MutableInteractionSource() }, indication = null) {}
                .semantics { paneTitle = "Nueva tarea" },
        ) {
            Column(Modifier.padding(20.dp).verticalScroll(rememberScrollState())) {
                Text("Nueva tarea", style = MaterialTheme.typography.titleLarge)
                TaskEditorContent(
                    form = form,
                    lists = lists.orEmpty(),
                    today = now.toLocalDate(),
                    onChange = { form = it },
                    onSubmit = save,
                    modifier = Modifier.padding(top = 12.dp),
                )
                Row(
                    Modifier.fillMaxWidth().padding(top = 16.dp),
                    horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.End),
                ) {
                    TextButton(onClick = onClose) { Text("Cancelar") }
                    Button(onClick = save, enabled = form.canSave && !saving) { Text("Añadir") }
                }
            }
        }
    }
}
