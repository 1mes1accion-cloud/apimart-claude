package eus.gasteizpulse.data.tasks

import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.PulseDatabase
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskDraft
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.runTest
import org.junit.After
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import java.time.Duration
import java.time.Instant

/** Repositorio de tareas contra una base de datos Room en memoria. */
@RunWith(RobolectricTestRunner::class)
class TaskRepositoryTest {

    /** Apunta qué recordatorios se programan y cancelan. */
    private class FakeReminders : ReminderScheduler {
        val scheduled = mutableMapOf<Long, Instant>()
        val cancelled = mutableListOf<Long>()

        override fun schedule(task: Task) {
            scheduled[task.id] = task.reminderAt!!
        }

        override fun cancel(taskId: Long) {
            scheduled.remove(taskId)
            cancelled += taskId
        }
    }

    private val db = PulseDatabase.inMemory(ApplicationProvider.getApplicationContext())
    private val reminders = FakeReminders()
    private var now: Instant = Instant.parse("2026-12-19T11:00:00Z")
    private var changes = 0
    private val repo = TaskRepository(db.taskDao(), reminders, now = { now }, onChanged = { changes++ })

    @After
    fun tearDown() = db.close()

    private suspend fun personal(): Long = repo.lists.first().first { it.name == "Personal" }.id

    @Test
    fun `crea dos listas por defecto`() = runTest {
        val lists = repo.lists.first()
        assertThat(lists.map { it.name }).containsExactly("Personal", "Proyectos").inOrder()
    }

    @Test
    fun `las tareas nuevas van arriba y el titulo se recorta`() = runTest {
        val list = personal()
        repo.add(TaskDraft(list, "  Primera  "))
        repo.add(TaskDraft(list, "Segunda", priority = Priority.HIGH, tag = "🚴"))

        val tasks = repo.tasks(list).first()
        assertThat(tasks.map { it.title }).containsExactly("Segunda", "Primera").inOrder()
        assertThat(tasks.first().display).isEqualTo("🚴 Segunda")
        assertThat(tasks.first().priority).isEqualTo(Priority.HIGH)
        assertThat(changes).isEqualTo(2)
    }

    @Test(expected = IllegalArgumentException::class)
    fun `no acepta titulos vacios`() = runTest {
        repo.add(TaskDraft(personal(), "   "))
    }

    @Test
    fun `reordenar guarda el orden nuevo`() = runTest {
        val list = personal()
        val a = repo.add(TaskDraft(list, "A"))
        val b = repo.add(TaskDraft(list, "B"))
        val c = repo.add(TaskDraft(list, "C"))
        // Ahora: C, B, A. El usuario arrastra A arriba del todo.
        repo.reorder(listOf(a, c, b))
        assertThat(repo.tasks(list).first().map { it.title }).containsExactly("A", "C", "B").inOrder()
    }

    @Test
    fun `hechas de hoy cuentan para el widget y las de ayer no`() = runTest {
        val list = personal()
        val old = repo.add(TaskDraft(list, "Vieja"))
        repo.setDone(old, true)
        now = now.plus(Duration.ofDays(1))
        val today = repo.add(TaskDraft(list, "Hoy"))
        repo.setDone(today, true)
        repo.add(TaskDraft(list, "Pendiente"))

        val startOfDay = now.minus(Duration.ofHours(2))
        val widget = repo.widgetTasks(null, startOfDay).first()
        assertThat(widget.map { it.title }).containsExactly("Pendiente", "Hoy")
        assertThat(widget.first { it.title == "Hoy" }.completedAt).isEqualTo(now)

        // Desmarcar borra la fecha de completado.
        repo.setDone(today, false)
        assertThat(repo.task(today)!!.completedAt).isNull()
    }

    @Test
    fun `el widget puede filtrar por lista`() = runTest {
        val lists = repo.lists.first()
        repo.add(TaskDraft(lists[0].id, "Casa"))
        repo.add(TaskDraft(lists[1].id, "Proyecto"))
        assertThat(repo.widgetTasks(lists[1].id, now).first().map { it.title }).containsExactly("Proyecto")
        // Sin filtro, en el orden de las listas.
        assertThat(repo.widgetTasks(null, now).first().map { it.title }).containsExactly("Casa", "Proyecto").inOrder()
    }

    @Test
    fun `archivar las hechas y recuperarlas`() = runTest {
        val list = personal()
        val done = repo.add(TaskDraft(list, "Hecha"))
        repo.add(TaskDraft(list, "Pendiente"))
        repo.setDone(done, true)

        assertThat(repo.archiveDone(list)).isEqualTo(1)
        assertThat(repo.tasks(list).first().map { it.title }).containsExactly("Pendiente")
        assertThat(repo.archived(list).first().map { it.title }).containsExactly("Hecha")

        repo.restore(done)
        assertThat(repo.archived(list).first()).isEmpty()
    }

    @Test
    fun `borrar una lista borra sus tareas pero nunca la ultima`() = runTest {
        val lists = repo.lists.first()
        val reminder = now.plus(Duration.ofHours(3))
        val id = repo.add(TaskDraft(lists[1].id, "Con aviso", reminderAt = reminder))
        assertThat(reminders.scheduled).containsKey(id)

        assertThat(repo.deleteList(lists[1].id)).isTrue()
        assertThat(repo.task(id)).isNull()
        assertThat(reminders.cancelled).contains(id)
        assertThat(repo.deleteList(lists[0].id)).isFalse()
        assertThat(repo.lists.first()).hasSize(1)
    }

    @Test
    fun `los recordatorios se programan y se cancelan al completar`() = runTest {
        val list = personal()
        val future = now.plus(Duration.ofHours(1))
        val id = repo.add(TaskDraft(list, "Llamar", reminderAt = future))
        assertThat(reminders.scheduled[id]).isEqualTo(future)

        repo.setDone(id, true)
        assertThat(reminders.scheduled).doesNotContainKey(id)

        // Un aviso en el pasado no se programa.
        val past = repo.add(TaskDraft(list, "Tarde", reminderAt = now.minusSeconds(60)))
        assertThat(reminders.scheduled).doesNotContainKey(past)

        // Tras reiniciar el móvil solo vuelven los avisos futuros de tareas pendientes.
        repo.setDone(id, false)
        reminders.scheduled.clear()
        repo.rescheduleAll()
        assertThat(reminders.scheduled.keys).containsExactly(id)
    }

    @Test
    fun `deshacer un borrado devuelve la tarea con su id`() = runTest {
        val list = personal()
        val id = repo.add(TaskDraft(list, "Importante"))
        val task = repo.task(id)!!
        repo.delete(id)
        assertThat(repo.task(id)).isNull()
        repo.reinsert(task)
        assertThat(repo.task(id)).isEqualTo(task)
    }
}
