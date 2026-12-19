package eus.gasteizpulse.widget.tasks

import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskList
import eus.gasteizpulse.domain.tasks.TaskProgress
import java.time.Instant
import java.time.LocalDate

/**
 * Lo que pinta el módulo de tareas del widget. Función pura para poder probarla:
 * pendientes en su orden, más las recién marcadas (aún tachadas) en su sitio.
 */
data class TasksWidgetData(
    /** Pendientes y tachadas, en orden. El widget enseña las primeras que quepan. */
    val items: List<Task>,
    val striking: Set<Long>,
    val progress: TaskProgress,
    val title: String,
    /** Lista en la que se crean las tareas del botón "+" (null = la primera). */
    val listId: Long?,
    val today: LocalDate,
    /** Ajuste "tareas en el widget". */
    val maxShown: Int,
    /** Hechas hoy (las más recientes primero): rellenan el hueco que sobre en la vista ampliada. */
    val doneToday: List<Task> = emptyList(),
) {
    val pendingCount: Int get() = items.count { it.id !in striking }

    companion object {
        fun build(
            tasks: List<Task>,
            striking: Set<Long>,
            lists: List<TaskList>,
            listId: Long?,
            startOfDay: Instant,
            today: LocalDate,
            maxShown: Int,
        ): TasksWidgetData {
            val list = lists.firstOrNull { it.id == listId }
            return TasksWidgetData(
                items = tasks.filter { !it.done || it.id in striking },
                striking = striking.filterTo(mutableSetOf()) { id -> tasks.any { it.id == id } },
                progress = TaskProgress.today(tasks, startOfDay),
                title = if (list != null) "Tareas · ${list.title}" else "Tareas",
                listId = list?.id,
                today = today,
                maxShown = maxShown,
                doneToday = tasks
                    .filter { it.done && it.id !in striking && it.completedAt?.isBefore(startOfDay) == false }
                    .sortedByDescending { it.completedAt },
            )
        }
    }
}
