package eus.gasteizpulse.testing

import eus.gasteizpulse.data.tasks.TaskRepository
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.TaskDraft
import kotlinx.coroutines.flow.first
import java.time.LocalDate

/** Tareas de ejemplo: varias prioridades, etiquetas y fechas, y dos hechas hoy. */
object TaskFixtures {

    val TODAY: LocalDate = LocalDate.of(2026, 12, 19)

    suspend fun seed(repo: TaskRepository) {
        val lists = repo.lists.first()
        val personal = lists[0].id
        val projects = lists[1].id
        // Se añaden al revés porque las nuevas van arriba.
        repo.add(TaskDraft(projects, "Montar landing del curso", Priority.LOW, "🤖", TODAY.plusDays(4)))
        repo.add(TaskDraft(personal, "Comprar cámaras de bici", Priority.NONE, "🛒"))
        val done1 = repo.add(TaskDraft(personal, "Responder correos", Priority.MEDIUM, "💼"))
        repo.add(TaskDraft(personal, "Editar vídeo de la ruta por Armentia", Priority.MEDIUM, "🎬", TODAY))
        val done2 = repo.add(TaskDraft(personal, "Estiramientos", Priority.NONE, "❤️"))
        repo.add(TaskDraft(personal, "Publicar post de marketing", Priority.HIGH, "📣", TODAY.minusDays(1)))
        repo.add(TaskDraft(personal, "Salida en bici a Olárizu", Priority.HIGH, "🚴", TODAY))
        repo.setDone(done1, true)
        repo.setDone(done2, true)
    }
}
