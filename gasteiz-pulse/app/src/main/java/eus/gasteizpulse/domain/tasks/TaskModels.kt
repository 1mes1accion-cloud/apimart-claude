package eus.gasteizpulse.domain.tasks

import java.time.Instant
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.LocalTime
import java.time.format.DateTimeFormatter
import java.time.format.TextStyle
import java.util.Locale

/** Prioridad de una tarea. El color lo pone el tema; aquí solo el significado. */
enum class Priority(val level: Int, val label: String) {
    NONE(0, "Sin prioridad"),
    LOW(1, "Baja"),
    MEDIUM(2, "Media"),
    HIGH(3, "Alta"),
    ;

    companion object {
        fun of(level: Int): Priority = entries.firstOrNull { it.level == level } ?: NONE
    }
}

/** Etiquetas con emoji para clasificar tareas (pensadas para el perfil del usuario). */
enum class TaskTag(val emoji: String, val label: String) {
    HOME("🏠", "Casa"),
    WORK("💼", "Trabajo"),
    BIKE("🚴", "Bici"),
    AI("🤖", "IA"),
    MARKETING("📣", "Marketing"),
    CONTENT("🎬", "Contenido"),
    SHOPPING("🛒", "Compras"),
    HEALTH("❤️", "Salud"),
    LEARN("📚", "Aprender"),
    IDEA("💡", "Idea"),
    ;

    companion object {
        fun of(emoji: String?): TaskTag? = entries.firstOrNull { it.emoji == emoji }
    }
}

data class TaskList(
    val id: Long,
    val name: String,
    val emoji: String,
    val position: Int,
) {
    val title: String get() = "$emoji $name".trim()
}

data class Task(
    val id: Long,
    val listId: Long,
    val title: String,
    val priority: Priority = Priority.NONE,
    /** Emoji de la etiqueta, o null. */
    val tag: String? = null,
    val dueDate: LocalDate? = null,
    val reminderAt: Instant? = null,
    val position: Int = 0,
    val done: Boolean = false,
    val completedAt: Instant? = null,
    val archived: Boolean = false,
    val createdAt: Instant,
) {
    /** Título con su emoji delante, como se ve en el widget. */
    val display: String get() = listOfNotNull(tag, title).joinToString(" ")
}

/** Datos de una tarea nueva o editada (sin id ni posición). */
data class TaskDraft(
    val listId: Long,
    val title: String,
    val priority: Priority = Priority.NONE,
    val tag: String? = null,
    val dueDate: LocalDate? = null,
    val reminderAt: Instant? = null,
)

/** Progreso del día: tareas hechas hoy frente a hechas hoy + pendientes. */
data class TaskProgress(val done: Int, val total: Int) {
    val fraction: Float get() = if (total == 0) 0f else done.toFloat() / total

    companion object {
        fun today(tasks: List<Task>, startOfDay: Instant): TaskProgress {
            val done = tasks.count { it.done && !it.archived && (it.completedAt?.let { at -> !at.isBefore(startOfDay) } ?: false) }
            val pending = tasks.count { !it.done && !it.archived }
            return TaskProgress(done, done + pending)
        }
    }
}

/** Etiqueta corta de la fecha límite: "vencida", "hoy", "mañana", "vie", "12 dic". */
data class DueLabel(val text: String, val overdue: Boolean, val today: Boolean) {
    companion object {
        private val ES = Locale.forLanguageTag("es-ES")
        private val DAY_MONTH = DateTimeFormatter.ofPattern("d MMM", ES)

        fun of(due: LocalDate?, today: LocalDate): DueLabel? {
            due ?: return null
            return when {
                due.isBefore(today.minusDays(1)) -> DueLabel("vencida", overdue = true, today = false)
                due == today.minusDays(1) -> DueLabel("ayer", overdue = true, today = false)
                due == today -> DueLabel("hoy", overdue = false, today = true)
                due == today.plusDays(1) -> DueLabel("mañana", overdue = false, today = false)
                due.isBefore(today.plusDays(7)) ->
                    DueLabel(due.dayOfWeek.getDisplayName(TextStyle.SHORT, ES).replace(".", ""), overdue = false, today = false)
                else -> DueLabel(DAY_MONTH.format(due).replace(".", ""), overdue = false, today = false)
            }
        }
    }
}

/**
 * Momento del recordatorio a partir de una fecha opcional y una hora.
 * Sin fecha: hoy a esa hora, o mañana si ya ha pasado.
 */
object ReminderTime {
    fun resolve(due: LocalDate?, time: LocalTime, now: LocalDateTime): LocalDateTime {
        val candidate = (due ?: now.toLocalDate()).atTime(time)
        return if (due == null && !candidate.isAfter(now)) candidate.plusDays(1) else candidate
    }
}
