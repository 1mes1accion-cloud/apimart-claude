package eus.gasteizpulse.data.tasks

import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskDraft
import eus.gasteizpulse.domain.tasks.TaskList
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import java.time.Instant

/** Programa y cancela los avisos de las tareas (alarmas del sistema en la app real). */
interface ReminderScheduler {
    fun schedule(task: Task)
    fun cancel(taskId: Long)
}

/**
 * Fuente única de las tareas. Cada cambio reprograma su recordatorio y avisa al
 * widget ([onChanged]) para que se redibuje aunque no esté en pantalla ahora mismo.
 */
class TaskRepository(
    private val dao: TaskDao,
    private val reminders: ReminderScheduler,
    private val now: () -> Instant,
    private val onChanged: suspend () -> Unit = {},
) {

    val lists: Flow<List<TaskList>> = dao.observeLists().map { rows -> rows.map { it.toDomain() } }

    fun tasks(listId: Long): Flow<List<Task>> = dao.observeTasks(listId).map { rows -> rows.map { it.toDomain() } }

    fun archived(listId: Long): Flow<List<Task>> = dao.observeArchived(listId).map { rows -> rows.map { it.toDomain() } }

    /** Pendientes y hechas desde [since] de una lista (o de todas si es null). */
    fun widgetTasks(listId: Long?, since: Instant): Flow<List<Task>> =
        dao.observeWidgetTasks(listId, since.toEpochMilli()).map { rows -> rows.map { it.toDomain() } }

    suspend fun task(id: Long): Task? = dao.task(id)?.toDomain()

    suspend fun firstListId(): Long = dao.lists().first().id

    suspend fun add(draft: TaskDraft): Long {
        val title = draft.title.trim()
        require(title.isNotEmpty()) { "La tarea necesita un título" }
        val entity = TaskEntity(
            listId = draft.listId,
            title = title.take(MAX_TITLE),
            priority = draft.priority.level,
            tag = draft.tag,
            dueEpochDay = draft.dueDate?.toEpochDay(),
            reminderAtMillis = draft.reminderAt?.toEpochMilli(),
            createdAtMillis = now().toEpochMilli(),
        )
        val id = dao.insertOnTop(entity)
        syncReminder(entity.copy(id = id).toDomain())
        onChanged()
        return id
    }

    suspend fun update(task: Task) {
        dao.updateTask(task.copy(title = task.title.trim().take(MAX_TITLE)).toEntity())
        syncReminder(task)
        onChanged()
    }

    suspend fun delete(id: Long) {
        reminders.cancel(id)
        dao.deleteTask(id)
        onChanged()
    }

    /** Vuelve a meter una tarea recién borrada, con su id y su posición (para "Deshacer"). */
    suspend fun reinsert(task: Task) {
        dao.insertTask(task.toEntity())
        syncReminder(task)
        onChanged()
    }

    suspend fun setDone(id: Long, done: Boolean) {
        dao.setDone(id, done, if (done) now().toEpochMilli() else null)
        dao.task(id)?.toDomain()?.let(::syncReminder)
        onChanged()
    }

    /** Guarda el nuevo orden de las pendientes de una lista (tras arrastrar). */
    suspend fun reorder(orderedIds: List<Long>) {
        dao.reorder(orderedIds)
        onChanged()
    }

    /** Archiva las hechas de una lista. Devuelve cuántas. */
    suspend fun archiveDone(listId: Long): Int {
        dao.doneIds(listId).forEach(reminders::cancel)
        val count = dao.archiveDone(listId)
        onChanged()
        return count
    }

    suspend fun restore(id: Long) {
        dao.setArchived(id, false)
        onChanged()
    }

    suspend fun createList(name: String, emoji: String): Long {
        val id = dao.insertList(TaskListEntity(name = name.trim().take(40), emoji = emoji, position = dao.nextListPosition()))
        onChanged()
        return id
    }

    suspend fun renameList(list: TaskList, name: String, emoji: String) {
        dao.updateList(TaskListEntity(id = list.id, name = name.trim().take(40), emoji = emoji, position = list.position))
        onChanged()
    }

    /** Borra una lista con sus tareas. Siempre queda al menos una lista. */
    suspend fun deleteList(id: Long): Boolean {
        if (dao.lists().size <= 1) return false
        dao.withReminders(id).forEach { reminders.cancel(it.id) }
        dao.deleteList(id)
        onChanged()
        return true
    }

    /** Tras reiniciar el móvil o actualizar la app, el sistema olvida las alarmas. */
    suspend fun rescheduleAll() {
        dao.upcomingReminders(now().toEpochMilli()).forEach { reminders.schedule(it.toDomain()) }
    }

    private fun syncReminder(task: Task) {
        val at = task.reminderAt
        if (at != null && at.isAfter(now()) && !task.done && !task.archived) {
            reminders.schedule(task)
        } else {
            reminders.cancel(task.id)
        }
    }

    companion object {
        const val MAX_TITLE = 140
    }
}
