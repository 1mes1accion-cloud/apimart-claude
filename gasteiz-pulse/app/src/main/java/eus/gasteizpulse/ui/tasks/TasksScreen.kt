package eus.gasteizpulse.ui.tasks

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.Archive
import androidx.compose.material.icons.filled.DeleteOutline
import androidx.compose.material.icons.filled.DragHandle
import androidx.compose.material.icons.filled.MoreVert
import androidx.compose.material.icons.filled.Unarchive
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Checkbox
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.ExtendedFloatingActionButton
import androidx.compose.material3.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.PrimaryScrollableTabRow
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarDuration
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.SnackbarResult
import androidx.compose.material3.Surface
import androidx.compose.material3.Tab
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.CustomAccessibilityAction
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.customActions
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.tasks.DueLabel
import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskList
import sh.calvin.reorderable.ReorderableItem
import sh.calvin.reorderable.rememberReorderableLazyListState
import java.time.LocalDate

private val LIST_EMOJIS = listOf("🏠", "🚀", "💼", "🚴", "🤖", "🎬", "🛒", "📚", "❤️", "⭐")

/** Gestión completa de tareas. El widget abre esta pantalla con gasteizpulse://open/tasks. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TasksScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    val vm: TasksViewModel = viewModel(factory = TasksViewModel.factory(context.appContainer))
    val state by vm.state.collectAsStateWithLifecycle()
    val snackbar = remember { SnackbarHostState() }

    var showArchive by rememberSaveable { mutableStateOf(false) }
    var creating by rememberSaveable { mutableStateOf(false) }
    var editing by remember { mutableStateOf<Task?>(null) }
    var listDialog by rememberSaveable { mutableStateOf<ListDialogMode?>(null) }
    var confirmDeleteList by rememberSaveable { mutableStateOf(false) }
    var menuOpen by remember { mutableStateOf(false) }

    LaunchedEffect(vm) {
        vm.events.collect { event ->
            when (event) {
                is TasksEvent.Deleted -> {
                    val result = snackbar.showSnackbar(
                        "Tarea borrada",
                        actionLabel = "Deshacer",
                        duration = SnackbarDuration.Short,
                    )
                    if (result == SnackbarResult.ActionPerformed) vm.undoDelete(event.task)
                }
                is TasksEvent.Archived -> snackbar.showSnackbar(
                    when (event.count) {
                        0 -> "No había tareas hechas que archivar"
                        1 -> "1 tarea archivada"
                        else -> "${event.count} tareas archivadas"
                    },
                )
                TasksEvent.LastListKept -> snackbar.showSnackbar("Tiene que quedar al menos una lista")
            }
        }
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(if (showArchive) "Archivo" else "Tareas") },
                navigationIcon = {
                    IconButton(onClick = { if (showArchive) showArchive = false else onBack() }) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                },
                actions = {
                    if (!showArchive) {
                        IconButton(onClick = { showArchive = true }) {
                            Icon(Icons.Filled.Archive, contentDescription = "Ver tareas archivadas")
                        }
                    }
                    Box {
                        IconButton(onClick = { menuOpen = true }) {
                            Icon(Icons.Filled.MoreVert, contentDescription = "Opciones de lista")
                        }
                        DropdownMenu(expanded = menuOpen, onDismissRequest = { menuOpen = false }) {
                            DropdownMenuItem(text = { Text("Nueva lista") }, onClick = {
                                menuOpen = false
                                listDialog = ListDialogMode.CREATE
                            })
                            DropdownMenuItem(text = { Text("Renombrar lista") }, enabled = state.selected != null, onClick = {
                                menuOpen = false
                                listDialog = ListDialogMode.RENAME
                            })
                            DropdownMenuItem(text = { Text("Borrar lista") }, enabled = state.lists.size > 1, onClick = {
                                menuOpen = false
                                confirmDeleteList = true
                            })
                        }
                    }
                },
            )
        },
        floatingActionButton = {
            if (!showArchive && state.selected != null) {
                ExtendedFloatingActionButton(
                    onClick = { creating = true },
                    // El botón extendido de Material borra la semántica de su texto: sin esto un lector de pantalla no lo nombra.
                    modifier = Modifier.semantics { contentDescription = "Nueva tarea" },
                    icon = { Icon(Icons.Filled.Add, contentDescription = null) },
                    text = { Text("Nueva tarea") },
                )
            }
        },
        snackbarHost = { SnackbarHost(snackbar) },
    ) { padding ->
        if (!state.loaded) return@Scaffold
        Column(Modifier.padding(padding).fillMaxSize()) {
            ListTabs(state.lists, state.selected, onSelect = vm::select)
            if (showArchive) {
                ArchiveList(state.archived, state.today, onRestore = vm::restore, onDelete = vm::deleteForever)
            } else {
                TaskListContent(
                    state = state,
                    onToggle = vm::toggle,
                    onOpen = { editing = it },
                    onReorder = vm::reorder,
                    onArchiveDone = vm::archiveDone,
                )
            }
        }
    }

    if (creating) {
        TaskEditorDialog(
            title = "Nueva tarea",
            initial = TaskForm(listId = state.selected?.id ?: TaskForm.NO_LIST),
            lists = state.lists,
            today = state.today,
            autoFocus = true,
            onDismiss = { creating = false },
            onSave = { form ->
                vm.add(form)
                creating = false
            },
        )
    }

    editing?.let { task ->
        TaskEditorDialog(
            title = "Editar tarea",
            initial = TaskForm.from(task, context.appContainer.zone),
            lists = state.lists,
            today = state.today,
            autoFocus = false,
            onDismiss = { editing = null },
            onSave = { form ->
                vm.save(task, form)
                editing = null
            },
            onDelete = {
                vm.delete(task)
                editing = null
            },
        )
    }

    listDialog?.let { mode ->
        val current = state.selected
        ListDialog(
            title = if (mode == ListDialogMode.CREATE) "Nueva lista" else "Renombrar lista",
            initialName = if (mode == ListDialogMode.RENAME) current?.name.orEmpty() else "",
            initialEmoji = if (mode == ListDialogMode.RENAME) current?.emoji ?: LIST_EMOJIS.first() else LIST_EMOJIS[1],
            onDismiss = { listDialog = null },
            onSave = { name, emoji ->
                if (mode == ListDialogMode.CREATE) vm.createList(name, emoji) else vm.renameList(name, emoji)
                listDialog = null
            },
        )
    }

    if (confirmDeleteList) {
        val list = state.selected
        AlertDialog(
            onDismissRequest = { confirmDeleteList = false },
            title = { Text("¿Borrar la lista?") },
            text = { Text("Se borrarán «${list?.title}» y todas sus tareas, también las archivadas.") },
            confirmButton = {
                TextButton(onClick = {
                    vm.deleteList()
                    confirmDeleteList = false
                }) { Text("Borrar") }
            },
            dismissButton = { TextButton(onClick = { confirmDeleteList = false }) { Text("Cancelar") } },
        )
    }
}

private enum class ListDialogMode { CREATE, RENAME }

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun ListTabs(lists: List<TaskList>, selected: TaskList?, onSelect: (Long) -> Unit) {
    if (lists.size < 2) return
    val index = lists.indexOfFirst { it.id == selected?.id }.coerceAtLeast(0)
    PrimaryScrollableTabRow(selectedTabIndex = index, edgePadding = 12.dp) {
        lists.forEachIndexed { i, list ->
            Tab(selected = i == index, onClick = { onSelect(list.id) }, text = { Text(list.title) })
        }
    }
}

@Composable
private fun TaskListContent(
    state: TasksUiState,
    onToggle: (Task, Boolean) -> Unit,
    onOpen: (Task) -> Unit,
    onReorder: (List<Long>) -> Unit,
    onArchiveDone: () -> Unit,
) {
    // Copia local para que el arrastre sea fluido; al soltar se guarda el orden en Room.
    var pending by remember(state.selected?.id) { mutableStateOf(state.pending) }
    var dragging by remember { mutableStateOf(false) }
    LaunchedEffect(state.pending) { if (!dragging) pending = state.pending }

    val lazyState = rememberLazyListState()
    val reorderState = rememberReorderableLazyListState(lazyState) { from, to ->
        val fromIndex = pending.indexOfFirst { it.id == from.key }
        val toIndex = pending.indexOfFirst { it.id == to.key }
        if (fromIndex >= 0 && toIndex >= 0) {
            pending = pending.toMutableList().apply { add(toIndex, removeAt(fromIndex)) }
        }
    }

    fun move(task: Task, delta: Int) {
        val from = pending.indexOf(task)
        val to = (from + delta).coerceIn(0, pending.lastIndex)
        if (from < 0 || from == to) return
        pending = pending.toMutableList().apply { add(to, removeAt(from)) }
        onReorder(pending.map { it.id })
    }

    LazyColumn(
        state = lazyState,
        contentPadding = PaddingValues(start = 12.dp, end = 12.dp, top = 12.dp, bottom = 96.dp),
        modifier = Modifier.fillMaxSize(),
    ) {
        item(key = "progress") { ProgressHeader(state) }

        if (pending.isEmpty()) {
            item(key = "empty") {
                Text(
                    if (state.done.isEmpty()) "Nada pendiente. Pulsa «Nueva tarea» para empezar." else "¡Todo hecho! 🎉",
                    style = MaterialTheme.typography.bodyLarge,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(vertical = 24.dp, horizontal = 8.dp),
                )
            }
        }

        items(pending, key = { it.id }) { task ->
            ReorderableItem(reorderState, key = task.id) { isDragging ->
                val index = pending.indexOf(task)
                Surface(
                    shape = RoundedCornerShape(12.dp),
                    tonalElevation = if (isDragging) 6.dp else 0.dp,
                    modifier = Modifier
                        .padding(vertical = 2.dp)
                        .then(if (isDragging) Modifier.shadow(6.dp, RoundedCornerShape(12.dp)) else Modifier)
                        .semantics {
                            // Alternativa accesible al arrastre: acciones "mover arriba/abajo".
                            customActions = buildList {
                                if (index > 0) add(CustomAccessibilityAction("Mover arriba") { move(task, -1); true })
                                if (index < pending.lastIndex) add(CustomAccessibilityAction("Mover abajo") { move(task, 1); true })
                            }
                        },
                ) {
                    TaskRow(
                        task = task,
                        today = state.today,
                        onToggle = { onToggle(task, it) },
                        onOpen = { onOpen(task) },
                        handle = {
                            IconButton(
                                onClick = {},
                                modifier = Modifier.draggableHandle(
                                    onDragStarted = { dragging = true },
                                    onDragStopped = {
                                        dragging = false
                                        onReorder(pending.map { it.id })
                                    },
                                ),
                            ) {
                                Icon(Icons.Filled.DragHandle, contentDescription = "Arrastrar para reordenar")
                            }
                        },
                    )
                }
            }
        }

        if (state.done.isNotEmpty()) {
            item(key = "done-header") {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier.fillMaxWidth().padding(top = 16.dp, start = 8.dp),
                ) {
                    Text(
                        "Hechas · ${state.done.size}",
                        style = MaterialTheme.typography.titleSmall,
                        modifier = Modifier.weight(1f),
                    )
                    TextButton(onClick = onArchiveDone) {
                        Icon(Icons.Filled.Archive, contentDescription = null, Modifier.size(18.dp))
                        Spacer(Modifier.width(6.dp))
                        Text("Archivar hechas")
                    }
                }
                HorizontalDivider()
            }
            items(state.done, key = { "done-${it.id}" }) { task ->
                TaskRow(task = task, today = state.today, onToggle = { onToggle(task, it) }, onOpen = { onOpen(task) })
            }
        }
    }
}

@Composable
private fun ProgressHeader(state: TasksUiState) {
    val progress = state.progress
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier
            .fillMaxWidth()
            .padding(bottom = 8.dp, start = 8.dp)
            .semantics(mergeDescendants = true) {},
    ) {
        Box(contentAlignment = Alignment.Center) {
            CircularProgressIndicator(
                progress = { progress.fraction },
                modifier = Modifier.size(44.dp),
                strokeWidth = 5.dp,
                trackColor = MaterialTheme.colorScheme.surfaceVariant,
            )
            Text("${(progress.fraction * 100).toInt()}%", style = MaterialTheme.typography.labelSmall)
        }
        Spacer(Modifier.width(12.dp))
        Column {
            Text("${progress.done} de ${progress.total} hechas hoy", style = MaterialTheme.typography.titleMedium)
            Text(
                "Arrastra ≡ para ordenar · toca una tarea para editarla",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
    }
}

@Composable
private fun TaskRow(
    task: Task,
    today: LocalDate,
    onToggle: (Boolean) -> Unit,
    onOpen: () -> Unit,
    handle: (@Composable () -> Unit)? = null,
) {
    val neutral = MaterialTheme.colorScheme.outlineVariant
    val due = DueLabel.of(task.dueDate, today)
    val reminder = task.reminderAt?.atZone(LocalContext.current.appContainer.zone)?.toLocalTime()
    Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier.fillMaxWidth().heightIn(min = 56.dp),
    ) {
        Box(
            Modifier
                .padding(start = 6.dp)
                .width(4.dp)
                .height(32.dp)
                .background(priorityTint(task.priority, neutral), RoundedCornerShape(2.dp)),
        )
        Checkbox(
            checked = task.done,
            onCheckedChange = onToggle,
            modifier = Modifier.semantics {
                contentDescription = task.title
                stateDescription = if (task.done) "hecha" else "pendiente"
            },
        )
        Column(
            Modifier
                .weight(1f)
                .clickable(onClickLabel = "Editar tarea", onClick = onOpen)
                .padding(vertical = 8.dp),
        ) {
            Text(
                task.display,
                style = MaterialTheme.typography.bodyLarge,
                maxLines = 2,
                overflow = TextOverflow.Ellipsis,
                textDecoration = if (task.done) TextDecoration.LineThrough else null,
                color = if (task.done) MaterialTheme.colorScheme.onSurfaceVariant else MaterialTheme.colorScheme.onSurface,
            )
            val meta = listOfNotNull(
                due?.let { it.text.replaceFirstChar(Char::titlecase) },
                reminder?.let { "🔔 ${HOUR_MINUTE.format(it)}" },
                if (task.priority != eus.gasteizpulse.domain.tasks.Priority.NONE) "Prioridad ${task.priority.label.lowercase()}" else null,
            )
            if (meta.isNotEmpty() && !task.done) {
                Text(
                    meta.joinToString(" · "),
                    style = MaterialTheme.typography.bodySmall,
                    color = if (due?.overdue == true) MaterialTheme.colorScheme.error else MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        }
        handle?.invoke()
    }
}

@Composable
private fun ArchiveList(
    archived: List<Task>,
    today: LocalDate,
    onRestore: (Task) -> Unit,
    onDelete: (Task) -> Unit,
) {
    if (archived.isEmpty()) {
        Text(
            "No hay tareas archivadas en esta lista.",
            style = MaterialTheme.typography.bodyLarge,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(24.dp),
        )
        return
    }
    LazyColumn(contentPadding = PaddingValues(12.dp)) {
        items(archived, key = { it.id }) { task ->
            Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.fillMaxWidth().heightIn(min = 56.dp)) {
                Column(Modifier.weight(1f).padding(start = 8.dp)) {
                    Text(task.display, style = MaterialTheme.typography.bodyLarge, maxLines = 2, overflow = TextOverflow.Ellipsis)
                    DueLabel.of(task.dueDate, today)?.let {
                        Text(it.text, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
                IconButton(onClick = { onRestore(task) }) {
                    Icon(Icons.Filled.Unarchive, contentDescription = "Recuperar ${task.title}")
                }
                IconButton(onClick = { onDelete(task) }) {
                    Icon(Icons.Filled.DeleteOutline, contentDescription = "Borrar ${task.title} para siempre")
                }
            }
            HorizontalDivider()
        }
    }
}

@Composable
private fun TaskEditorDialog(
    title: String,
    initial: TaskForm,
    lists: List<TaskList>,
    today: LocalDate,
    autoFocus: Boolean,
    onDismiss: () -> Unit,
    onSave: (TaskForm) -> Unit,
    onDelete: (() -> Unit)? = null,
) {
    var form by rememberSaveable { mutableStateOf(initial) }
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(title) },
        text = {
            TaskEditorContent(
                form = form,
                lists = lists,
                today = today,
                onChange = { form = it },
                onSubmit = { onSave(form) },
                autoFocus = autoFocus,
                modifier = Modifier.verticalScroll(rememberScrollState()),
            )
        },
        confirmButton = {
            TextButton(onClick = { onSave(form) }, enabled = form.canSave) { Text("Guardar") }
        },
        dismissButton = {
            Row {
                if (onDelete != null) {
                    TextButton(onClick = onDelete) { Text("Borrar", color = MaterialTheme.colorScheme.error) }
                }
                TextButton(onClick = onDismiss) { Text("Cancelar") }
            }
        },
    )
}

@Composable
private fun ListDialog(
    title: String,
    initialName: String,
    initialEmoji: String,
    onDismiss: () -> Unit,
    onSave: (String, String) -> Unit,
) {
    var name by rememberSaveable { mutableStateOf(initialName) }
    var emoji by rememberSaveable { mutableStateOf(initialEmoji) }
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(title) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                OutlinedTextField(
                    value = name,
                    onValueChange = { name = it.take(40) },
                    label = { Text("Nombre") },
                    singleLine = true,
                    modifier = Modifier.fillMaxWidth(),
                )
                Row(
                    Modifier.horizontalScroll(rememberScrollState()),
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                ) {
                    LIST_EMOJIS.forEach { option ->
                        FilterChip(selected = emoji == option, onClick = { emoji = option }, label = { Text(option) })
                    }
                }
            }
        },
        confirmButton = {
            TextButton(onClick = { onSave(name, emoji) }, enabled = name.isNotBlank()) { Text("Guardar") }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text("Cancelar") } },
    )
}
