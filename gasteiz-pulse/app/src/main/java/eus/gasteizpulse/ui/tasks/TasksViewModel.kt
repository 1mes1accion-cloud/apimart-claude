package eus.gasteizpulse.ui.tasks

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import eus.gasteizpulse.AppContainer
import eus.gasteizpulse.data.tasks.TaskRepository
import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskList
import eus.gasteizpulse.domain.tasks.TaskProgress
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.Job
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.shareIn
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.time.Clock
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.ZoneId

data class TasksUiState(
    val lists: List<TaskList> = emptyList(),
    val selected: TaskList? = null,
    val pending: List<Task> = emptyList(),
    val done: List<Task> = emptyList(),
    val archived: List<Task> = emptyList(),
    val progress: TaskProgress = TaskProgress(0, 0),
    val today: LocalDate = LocalDate.MIN,
    val loaded: Boolean = false,
)

/** Avisos de un solo uso para la barra inferior (snackbar). */
sealed interface TasksEvent {
    data class Deleted(val task: Task) : TasksEvent
    data class Archived(val count: Int) : TasksEvent
    data object LastListKept : TasksEvent
}

/** Pantalla de tareas: listas, orden por arrastre, edición, archivo. */
@OptIn(ExperimentalCoroutinesApi::class)
class TasksViewModel(
    private val repository: TaskRepository,
    private val clock: () -> Clock,
    private val zone: ZoneId,
) : ViewModel() {

    private val selectedId = MutableStateFlow<Long?>(null)
    private val _events = MutableSharedFlow<TasksEvent>(extraBufferCapacity = 4)
    val events: SharedFlow<TasksEvent> = _events

    /** Una sola lectura de las listas para que pestañas y selección nunca se desfasen. */
    private val lists: Flow<List<TaskList>> =
        repository.lists.shareIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), replay = 1)

    private fun resolve(lists: List<TaskList>, id: Long?): TaskList? = lists.firstOrNull { it.id == id } ?: lists.firstOrNull()

    private val selectedKey: Flow<Long?> = combine(lists, selectedId) { l, id -> resolve(l, id)?.id }.distinctUntilChanged()

    val state: StateFlow<TasksUiState> = combine(
        lists,
        selectedId,
        selectedKey.flatMapLatest { id -> if (id == null) flowOf(emptyList()) else repository.tasks(id) },
        selectedKey.flatMapLatest { id -> if (id == null) flowOf(emptyList()) else repository.archived(id) },
    ) { lists, id, tasks, archived ->
        val selected = resolve(lists, id)
        // Al cambiar de lista, las tareas pueden llegar un instante después: no se mezclan.
        val own = tasks.filter { it.listId == selected?.id }
        val now = LocalDateTime.now(clock())
        val today = now.toLocalDate()
        TasksUiState(
            lists = lists,
            selected = selected,
            pending = own.filter { !it.done },
            done = own.filter { it.done },
            archived = archived.filter { it.listId == selected?.id },
            progress = TaskProgress.today(own, today.atStartOfDay(zone).toInstant()),
            today = today,
            loaded = true,
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), TasksUiState())

    fun now(): LocalDateTime = LocalDateTime.now(clock())

    fun select(listId: Long) {
        selectedId.value = listId
    }

    fun add(form: TaskForm) = launch { repository.add(form.toDraft(now(), zone)) }

    fun save(task: Task, form: TaskForm) = launch { repository.update(form.applyTo(task, now(), zone)) }

    fun toggle(task: Task, done: Boolean) = launch { repository.setDone(task.id, done) }

    fun delete(task: Task) = launch {
        repository.delete(task.id)
        _events.emit(TasksEvent.Deleted(task))
    }

    fun undoDelete(task: Task) = launch { repository.reinsert(task) }

    fun reorder(ids: List<Long>) = launch { repository.reorder(ids) }

    fun archiveDone() = launch {
        val listId = state.value.selected?.id ?: return@launch
        _events.emit(TasksEvent.Archived(repository.archiveDone(listId)))
    }

    fun restore(task: Task) = launch { repository.restore(task.id) }

    fun deleteForever(task: Task) = launch { repository.delete(task.id) }

    fun createList(name: String, emoji: String) = launch {
        selectedId.value = repository.createList(name, emoji)
    }

    fun renameList(name: String, emoji: String) = launch {
        val list = state.value.selected ?: return@launch
        repository.renameList(list, name, emoji)
    }

    fun deleteList() = launch {
        val list = state.value.selected ?: return@launch
        if (repository.deleteList(list.id)) selectedId.value = null else _events.emit(TasksEvent.LastListKept)
    }

    /** Cada acción devuelve su [Job]: la pantalla no lo usa, los tests esperan a que acabe. */
    private fun launch(block: suspend () -> Unit): Job = viewModelScope.launch { block() }

    companion object {
        fun factory(container: AppContainer): ViewModelProvider.Factory = viewModelFactory {
            initializer { TasksViewModel(container.taskRepository, { container.clock }, container.zone) }
        }
    }
}
