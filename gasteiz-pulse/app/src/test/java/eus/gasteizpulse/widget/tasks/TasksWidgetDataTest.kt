package eus.gasteizpulse.widget.tasks

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskList
import org.junit.Test
import java.time.Instant
import java.time.LocalDate

class TasksWidgetDataTest {

    private val start = Instant.parse("2026-12-18T23:00:00Z")
    private val lists = listOf(TaskList(1, "Personal", "🏠", 0), TaskList(2, "Proyectos", "🚀", 1))

    private fun task(id: Long, done: Boolean = false) = Task(
        id = id,
        listId = 1,
        title = "T$id",
        done = done,
        completedAt = if (done) start.plusSeconds(600) else null,
        createdAt = start,
    )

    private fun build(tasks: List<Task>, striking: Set<Long> = emptySet(), listId: Long? = null) =
        TasksWidgetData.build(tasks, striking, lists, listId, start, LocalDate.of(2026, 12, 19), maxShown = 4)

    @Test
    fun `las hechas desaparecen salvo las que se estan tachando`() {
        val data = build(listOf(task(1), task(2, done = true), task(3, done = true)), striking = setOf(3, 99))
        assertThat(data.items.map { it.id }).containsExactly(1L, 3L).inOrder()
        // Un id que ya no existe no se queda "tachándose" para siempre.
        assertThat(data.striking).containsExactly(3L)
        assertThat(data.pendingCount).isEqualTo(1)
        assertThat(data.progress.done).isEqualTo(2)
        assertThat(data.progress.total).isEqualTo(3)
        // Las hechas hoy que ya no se tachan quedan aparte para la vista ampliada.
        assertThat(data.doneToday.map { it.id }).containsExactly(2L)
    }

    @Test
    fun `titulo segun la lista elegida`() {
        assertThat(build(emptyList()).title).isEqualTo("Tareas")
        assertThat(build(emptyList(), listId = 2).title).isEqualTo("Tareas · 🚀 Proyectos")
        // Una lista borrada vuelve a "todas".
        val gone = build(emptyList(), listId = 7)
        assertThat(gone.title).isEqualTo("Tareas")
        assertThat(gone.listId).isNull()
    }
}
