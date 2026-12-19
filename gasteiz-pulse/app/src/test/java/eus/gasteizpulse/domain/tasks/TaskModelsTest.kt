package eus.gasteizpulse.domain.tasks

import com.google.common.truth.Truth.assertThat
import org.junit.Test
import java.time.Instant
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.LocalTime

class TaskModelsTest {

    private val today = LocalDate.of(2026, 12, 19) // sábado
    private val start = Instant.parse("2026-12-18T23:00:00Z") // medianoche en Madrid
    private val created = Instant.parse("2026-12-01T10:00:00Z")

    private fun task(id: Long, done: Boolean = false, completedAt: Instant? = null, archived: Boolean = false) =
        Task(id = id, listId = 1, title = "T$id", done = done, completedAt = completedAt, archived = archived, createdAt = created)

    @Test
    fun `progreso del dia ignora lo hecho ayer y lo archivado`() {
        val tasks = listOf(
            task(1),
            task(2),
            task(3, done = true, completedAt = start.plusSeconds(3600)),
            task(4, done = true, completedAt = start.minusSeconds(60)),
            task(5, done = true, completedAt = start.plusSeconds(60), archived = true),
        )
        val progress = TaskProgress.today(tasks, start)
        assertThat(progress).isEqualTo(TaskProgress(done = 1, total = 3))
        assertThat(progress.fraction).isWithin(0.001f).of(1f / 3)
        assertThat(TaskProgress(0, 0).fraction).isEqualTo(0f)
    }

    @Test
    fun `etiquetas de fecha`() {
        assertThat(DueLabel.of(null, today)).isNull()
        assertThat(DueLabel.of(today.minusDays(3), today)).isEqualTo(DueLabel("vencida", overdue = true, today = false))
        assertThat(DueLabel.of(today.minusDays(1), today)!!.text).isEqualTo("ayer")
        assertThat(DueLabel.of(today, today)).isEqualTo(DueLabel("hoy", overdue = false, today = true))
        assertThat(DueLabel.of(today.plusDays(1), today)!!.text).isEqualTo("mañana")
        assertThat(DueLabel.of(today.plusDays(3), today)!!.text).isEqualTo("mar")
        assertThat(DueLabel.of(LocalDate.of(2027, 1, 12), today)!!.text).isEqualTo("12 ene")
    }

    @Test
    fun `hora del recordatorio`() {
        val now = LocalDateTime.of(2026, 12, 19, 18, 30)
        // Sin fecha: hoy si aún no ha pasado, si no mañana.
        assertThat(ReminderTime.resolve(null, LocalTime.of(20, 0), now)).isEqualTo(LocalDateTime.of(2026, 12, 19, 20, 0))
        assertThat(ReminderTime.resolve(null, LocalTime.of(9, 0), now)).isEqualTo(LocalDateTime.of(2026, 12, 20, 9, 0))
        // Con fecha: ese día, aunque sea pasado (entonces no se programa).
        val due = LocalDate.of(2026, 12, 24)
        assertThat(ReminderTime.resolve(due, LocalTime.of(9, 0), now)).isEqualTo(LocalDateTime.of(2026, 12, 24, 9, 0))
    }

    @Test
    fun `prioridad y etiqueta desde la base de datos`() {
        assertThat(Priority.of(3)).isEqualTo(Priority.HIGH)
        assertThat(Priority.of(42)).isEqualTo(Priority.NONE)
        assertThat(TaskTag.of("🚴")).isEqualTo(TaskTag.BIKE)
        assertThat(TaskTag.of(null)).isNull()
    }
}
