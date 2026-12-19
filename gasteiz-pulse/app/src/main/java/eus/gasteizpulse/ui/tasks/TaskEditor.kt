package eus.gasteizpulse.ui.tasks

import android.Manifest
import android.content.pm.PackageManager
import android.os.Build
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Event
import androidx.compose.material.icons.filled.NotificationsActive
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.DatePicker
import androidx.compose.material3.DatePickerDialog
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.InputChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TimePicker
import androidx.compose.material3.rememberDatePickerState
import androidx.compose.material3.rememberTimePickerState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.unit.dp
import androidx.core.content.ContextCompat
import eus.gasteizpulse.data.tasks.TaskRepository
import eus.gasteizpulse.domain.tasks.DueLabel
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.TaskList
import eus.gasteizpulse.domain.tasks.TaskTag
import java.time.Instant
import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneOffset
import java.time.format.DateTimeFormatter

/** Colores de prioridad en la app (en el widget los pone su paleta). */
fun priorityTint(priority: Priority, neutral: Color): Color = when (priority) {
    Priority.HIGH -> Color(0xFFE5484D)
    Priority.MEDIUM -> Color(0xFFF5A524)
    Priority.LOW -> Color(0xFF3E8ED0)
    Priority.NONE -> neutral
}

val HOUR_MINUTE: DateTimeFormatter = DateTimeFormatter.ofPattern("HH:mm")

/**
 * Formulario de tarea reutilizable: lo usan el diálogo flotante del widget y la app.
 * No guarda nada; avisa de cada cambio con [onChange] y del "Intro" con [onSubmit].
 */
@Composable
fun TaskEditorContent(
    form: TaskForm,
    lists: List<TaskList>,
    today: LocalDate,
    onChange: (TaskForm) -> Unit,
    onSubmit: () -> Unit,
    modifier: Modifier = Modifier,
    autoFocus: Boolean = true,
) {
    val focus = remember { FocusRequester() }
    if (autoFocus) {
        LaunchedEffect(Unit) { runCatching { focus.requestFocus() } }
    }

    Column(modifier, verticalArrangement = Arrangement.spacedBy(12.dp)) {
        OutlinedTextField(
            value = form.title,
            onValueChange = { onChange(form.copy(title = it.take(TaskRepository.MAX_TITLE))) },
            label = { Text("¿Qué hay que hacer?") },
            singleLine = true,
            keyboardOptions = KeyboardOptions(
                capitalization = KeyboardCapitalization.Sentences,
                imeAction = ImeAction.Done,
            ),
            keyboardActions = KeyboardActions(onDone = { if (form.canSave) onSubmit() }),
            modifier = Modifier.fillMaxWidth().focusRequester(focus),
        )

        if (lists.size > 1) {
            ChipRow("Lista") {
                lists.forEach { list ->
                    FilterChip(
                        selected = form.listId == list.id,
                        onClick = { onChange(form.copy(listId = list.id)) },
                        label = { Text(list.title) },
                    )
                }
            }
        }

        ChipRow("Prioridad") {
            Priority.entries.forEach { priority ->
                val neutral = MaterialTheme.colorScheme.outline
                FilterChip(
                    selected = form.priority == priority,
                    onClick = { onChange(form.copy(priority = priority)) },
                    label = { Text(if (priority == Priority.NONE) "Ninguna" else priority.label) },
                    leadingIcon = {
                        Box(Modifier.size(10.dp).background(priorityTint(priority, neutral), CircleShape))
                    },
                )
            }
        }

        ChipRow("Etiqueta") {
            TaskTag.entries.forEach { tag ->
                FilterChip(
                    selected = form.tag == tag.emoji,
                    // Tocar la etiqueta elegida la quita.
                    onClick = { onChange(form.copy(tag = if (form.tag == tag.emoji) null else tag.emoji)) },
                    label = { Text("${tag.emoji} ${tag.label}") },
                )
            }
        }

        DateRow(form, today, onChange)
        ReminderRow(form, onChange)
    }
}

/** Fila con título pequeño y chips que se desplazan en horizontal. */
@Composable
private fun ChipRow(title: String, content: @Composable () -> Unit) {
    Column(verticalArrangement = Arrangement.spacedBy(2.dp)) {
        Text(title, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
        Row(
            Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()),
            horizontalArrangement = Arrangement.spacedBy(8.dp),
        ) { content() }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun DateRow(form: TaskForm, today: LocalDate, onChange: (TaskForm) -> Unit) {
    var picking by rememberSaveable { mutableStateOf(false) }
    val tomorrow = today.plusDays(1)
    val custom = form.dueDate?.takeIf { it != today && it != tomorrow }

    ChipRow("Fecha") {
        FilterChip(selected = form.dueDate == null, onClick = { onChange(form.copy(dueDate = null)) }, label = { Text("Sin fecha") })
        FilterChip(selected = form.dueDate == today, onClick = { onChange(form.copy(dueDate = today)) }, label = { Text("Hoy") })
        FilterChip(selected = form.dueDate == tomorrow, onClick = { onChange(form.copy(dueDate = tomorrow)) }, label = { Text("Mañana") })
        FilterChip(
            selected = custom != null,
            onClick = { picking = true },
            label = { Text(custom?.let { DueLabel.of(it, today)?.text?.replaceFirstChar(Char::titlecase) } ?: "Elegir…") },
            leadingIcon = { Icon(Icons.Filled.Event, contentDescription = null, Modifier.size(18.dp)) },
        )
    }

    if (picking) {
        val state = rememberDatePickerState(
            initialSelectedDateMillis = (form.dueDate ?: today).atStartOfDay().toInstant(ZoneOffset.UTC).toEpochMilli(),
        )
        DatePickerDialog(
            onDismissRequest = { picking = false },
            confirmButton = {
                TextButton(onClick = {
                    // El selector trabaja en medianoche UTC: se convierte a fecha sin zona.
                    state.selectedDateMillis?.let { millis ->
                        onChange(form.copy(dueDate = Instant.ofEpochMilli(millis).atOffset(ZoneOffset.UTC).toLocalDate()))
                    }
                    picking = false
                }) { Text("Aceptar") }
            },
            dismissButton = { TextButton(onClick = { picking = false }) { Text("Cancelar") } },
        ) { DatePicker(state = state) }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun ReminderRow(form: TaskForm, onChange: (TaskForm) -> Unit) {
    val context = LocalContext.current
    var picking by rememberSaveable { mutableStateOf(false) }
    // En Android 13+ los avisos necesitan permiso; se pide al poner el primer recordatorio.
    val permission = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { }

    ChipRow("Recordatorio") {
        val time = form.reminderTime
        if (time == null) {
            FilterChip(
                selected = false,
                onClick = { picking = true },
                label = { Text("Añadir aviso") },
                leadingIcon = { Icon(Icons.Filled.NotificationsActive, contentDescription = null, Modifier.size(18.dp)) },
            )
        } else {
            InputChip(
                selected = true,
                onClick = { picking = true },
                label = { Text("Aviso a las ${HOUR_MINUTE.format(time)}") },
                leadingIcon = { Icon(Icons.Filled.NotificationsActive, contentDescription = null, Modifier.size(18.dp)) },
                modifier = Modifier.semantics { contentDescription = "Aviso a las ${HOUR_MINUTE.format(time)}. Toca para cambiar la hora" },
            )
            TextButton(onClick = { onChange(form.copy(reminderTime = null)) }) { Text("Quitar") }
        }
    }

    if (picking) {
        val initial = form.reminderTime ?: LocalTime.of(9, 0)
        val state = rememberTimePickerState(initialHour = initial.hour, initialMinute = initial.minute, is24Hour = true)
        AlertDialog(
            onDismissRequest = { picking = false },
            title = { Text("Hora del aviso") },
            text = { TimePicker(state = state) },
            confirmButton = {
                TextButton(onClick = {
                    onChange(form.copy(reminderTime = LocalTime.of(state.hour, state.minute)))
                    picking = false
                    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
                        ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) !=
                        PackageManager.PERMISSION_GRANTED
                    ) {
                        permission.launch(Manifest.permission.POST_NOTIFICATIONS)
                    }
                }) { Text("Aceptar") }
            },
            dismissButton = { TextButton(onClick = { picking = false }) { Text("Cancelar") } },
        )
    }
}
