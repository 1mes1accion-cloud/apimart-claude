package eus.gasteizpulse.ui.tasks

import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.ReminderTime
import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskDraft
import java.io.Serializable
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.LocalTime
import java.time.ZoneId

/**
 * Estado del formulario de una tarea (nueva o editada).
 *
 * Es [Serializable] para que `rememberSaveable` lo conserve al girar la pantalla.
 * El recordatorio se guarda como hora del día: el instante exacto se calcula al guardar.
 */
data class TaskForm(
    val title: String = "",
    val listId: Long = NO_LIST,
    val priority: Priority = Priority.NONE,
    val tag: String? = null,
    val dueDate: LocalDate? = null,
    val reminderTime: LocalTime? = null,
) : Serializable {

    val canSave: Boolean get() = title.isNotBlank() && listId != NO_LIST

    fun toDraft(now: LocalDateTime, zone: ZoneId): TaskDraft = TaskDraft(
        listId = listId,
        title = title.trim(),
        priority = priority,
        tag = tag,
        dueDate = dueDate,
        reminderAt = reminderTime?.let { ReminderTime.resolve(dueDate, it, now).atZone(zone).toInstant() },
    )

    /** Aplica el formulario a una tarea existente sin tocar su estado ni su posición. */
    fun applyTo(task: Task, now: LocalDateTime, zone: ZoneId): Task {
        val draft = toDraft(now, zone)
        return task.copy(
            listId = draft.listId,
            title = draft.title,
            priority = draft.priority,
            tag = draft.tag,
            dueDate = draft.dueDate,
            reminderAt = draft.reminderAt,
        )
    }

    companion object {
        const val NO_LIST = -1L

        fun from(task: Task, zone: ZoneId) = TaskForm(
            title = task.title,
            listId = task.listId,
            priority = task.priority,
            tag = task.tag,
            dueDate = task.dueDate,
            reminderTime = task.reminderAt?.atZone(zone)?.toLocalTime()?.withSecond(0)?.withNano(0),
        )
    }
}
