package eus.gasteizpulse.ui.tasks

import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.PulseDatabase
import eus.gasteizpulse.data.tasks.ReminderScheduler
import eus.gasteizpulse.data.tasks.TaskRepository
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.Task
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.async
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import java.time.Clock
import java.time.LocalDateTime
import java.time.LocalTime
import java.time.ZoneId

/** Lógica de la pantalla de tareas (lo que hacen los diálogos de crear y editar). */
@OptIn(ExperimentalCoroutinesApi::class)
@RunWith(RobolectricTestRunner::class)
class TasksViewModelTest {

    private val madrid = ZoneId.of("Europe/Madrid")
    private val clock = Clock.fixed(LocalDateTime.of(2026, 12, 19, 12, 20).atZone(madrid).toInstant(), madrid)
    private val db = PulseDatabase.inMemory(ApplicationProvider.getApplicationContext())
    private val reminders = object : ReminderScheduler {
        val scheduled = mutableSetOf<Long>()
        override fun schedule(task: Task) { scheduled += task.id }
        override fun cancel(taskId: Long) { scheduled -= taskId }
    }
    private val repo = TaskRepository(db.taskDao(), reminders, now = { clock.instant() })
    private lateinit var vm: TasksViewModel

    @Before
    fun setUp() {
        Dispatchers.setMain(UnconfinedTestDispatcher())
        vm = TasksViewModel(repo, { clock }, madrid)
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
        db.close()
    }

    private suspend fun stateWhere(predicate: (TasksUiState) -> Boolean) = vm.state.first { it.loaded && predicate(it) }

    @Test
    fun `crear, editar, borrar y deshacer`() = runTest {
        val list = stateWhere { it.selected != null }.selected!!
        vm.add(TaskForm(title = "Rodar por Salburua", listId = list.id, priority = Priority.HIGH, reminderTime = LocalTime.of(19, 0))).join()
        val created = stateWhere { it.pending.isNotEmpty() }.pending.single()
        assertThat(created.priority).isEqualTo(Priority.HIGH)
        assertThat(created.reminderAt).isEqualTo(LocalDateTime.of(2026, 12, 19, 19, 0).atZone(madrid).toInstant())
        assertThat(reminders.scheduled).contains(created.id)

        vm.save(created, TaskForm.from(created, madrid).copy(title = "Rodar por Salburua y Olárizu", reminderTime = null)).join()
        val edited = stateWhere { s -> s.pending.any { it.title.endsWith("Olárizu") } }.pending.single()
        assertThat(edited.reminderAt).isNull()
        assertThat(reminders.scheduled).doesNotContain(created.id)

        val deleted = async(UnconfinedTestDispatcher(testScheduler)) { vm.events.first { it is TasksEvent.Deleted } }
        vm.delete(edited)
        assertThat(deleted.await()).isEqualTo(TasksEvent.Deleted(edited))
        stateWhere { it.pending.isEmpty() }

        vm.undoDelete(edited).join()
        assertThat(stateWhere { it.pending.isNotEmpty() }.pending.single()).isEqualTo(edited)
    }

    @Test
    fun `marcar cuenta en el progreso y archivar avisa`() = runTest {
        val list = stateWhere { it.selected != null }.selected!!
        vm.add(TaskForm(title = "Una", listId = list.id)).join()
        vm.add(TaskForm(title = "Dos", listId = list.id)).join()
        val pending = stateWhere { it.pending.size == 2 }.pending
        vm.toggle(pending.first { it.title == "Dos" }, true).join()
        val after = stateWhere { it.done.size == 1 }
        assertThat(after.progress.done).isEqualTo(1)
        assertThat(after.progress.total).isEqualTo(2)

        val archivedEvent = async(UnconfinedTestDispatcher(testScheduler)) { vm.events.first { it is TasksEvent.Archived } }
        vm.archiveDone()
        assertThat(archivedEvent.await()).isEqualTo(TasksEvent.Archived(1))
        val archived = stateWhere { it.archived.size == 1 && it.done.isEmpty() }
        assertThat(archived.pending.map { it.title }).containsExactly("Una")
    }

    @Test
    fun `listas nuevas se seleccionan y la ultima no se borra`() = runTest {
        vm.createList("Canal", "🎬").join()
        assertThat(stateWhere { it.selected?.name == "Canal" }.lists).hasSize(3)

        vm.deleteList().join()
        stateWhere { it.lists.size == 2 }
        vm.deleteList().join()
        stateWhere { it.lists.size == 1 }
        val kept = async(UnconfinedTestDispatcher(testScheduler)) { vm.events.first { it == TasksEvent.LastListKept } }
        vm.deleteList()
        kept.await()
        assertThat(vm.state.value.lists).hasSize(1)
    }
}
