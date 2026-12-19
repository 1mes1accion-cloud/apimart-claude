package eus.gasteizpulse.ui.tasks

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.Task
import org.junit.Test
import java.time.Instant
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.LocalTime
import java.time.ZoneId

class TaskFormTest {

    private val madrid = ZoneId.of("Europe/Madrid")
    private val now = LocalDateTime.of(2026, 12, 19, 18, 30)

    @Test
    fun `solo se puede guardar con titulo y lista`() {
        assertThat(TaskForm(title = "Algo").canSave).isFalse()
        assertThat(TaskForm(title = "  ", listId = 1).canSave).isFalse()
        assertThat(TaskForm(title = "Algo", listId = 1).canSave).isTrue()
    }

    @Test
    fun `el aviso sin fecha que ya paso va a manana`() {
        val draft = TaskForm(title = " Rodar ", listId = 1, reminderTime = LocalTime.of(8, 0)).toDraft(now, madrid)
        assertThat(draft.title).isEqualTo("Rodar")
        assertThat(draft.reminderAt).isEqualTo(Instant.parse("2026-12-20T07:00:00Z"))
    }

    @Test
    fun `editar conserva el estado y vuelve a leer la hora`() {
        val task = Task(
            id = 9,
            listId = 1,
            title = "Vídeo",
            priority = Priority.MEDIUM,
            tag = "🎬",
            dueDate = LocalDate.of(2026, 12, 22),
            reminderAt = Instant.parse("2026-12-22T16:15:00Z"),
            position = 3,
            createdAt = Instant.parse("2026-12-01T10:00:00Z"),
        )
        val form = TaskForm.from(task, madrid)
        assertThat(form.reminderTime).isEqualTo(LocalTime.of(17, 15))

        val edited = form.copy(title = "Vídeo de Gasteiz", priority = Priority.HIGH).applyTo(task, now, madrid)
        assertThat(edited.id).isEqualTo(9)
        assertThat(edited.position).isEqualTo(3)
        assertThat(edited.title).isEqualTo("Vídeo de Gasteiz")
        assertThat(edited.priority).isEqualTo(Priority.HIGH)
        assertThat(edited.reminderAt).isEqualTo(task.reminderAt)
    }
}
