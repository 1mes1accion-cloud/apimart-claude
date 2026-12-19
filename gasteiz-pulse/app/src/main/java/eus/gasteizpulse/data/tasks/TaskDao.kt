package eus.gasteizpulse.data.tasks

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import androidx.room.Transaction
import androidx.room.Update
import kotlinx.coroutines.flow.Flow

@Dao
interface TaskDao {

    // ------------------------------------------------------------ Listas

    @Query("SELECT * FROM task_lists ORDER BY position, id")
    fun observeLists(): Flow<List<TaskListEntity>>

    @Query("SELECT * FROM task_lists ORDER BY position, id")
    suspend fun lists(): List<TaskListEntity>

    @Insert
    suspend fun insertList(list: TaskListEntity): Long

    @Update
    suspend fun updateList(list: TaskListEntity)

    @Query("DELETE FROM task_lists WHERE id = :id")
    suspend fun deleteList(id: Long)

    @Query("SELECT COALESCE(MAX(position), -1) + 1 FROM task_lists")
    suspend fun nextListPosition(): Int

    // ------------------------------------------------------------ Tareas

    /** Tareas de una lista sin archivar: pendientes primero (en su orden) y luego hechas. */
    @Query("SELECT * FROM tasks WHERE listId = :listId AND archived = 0 ORDER BY done, position, id")
    fun observeTasks(listId: Long): Flow<List<TaskEntity>>

    @Query("SELECT * FROM tasks WHERE listId = :listId AND archived = 1 ORDER BY completedAtMillis DESC, id DESC")
    fun observeArchived(listId: Long): Flow<List<TaskEntity>>

    /**
     * Lo que necesita el widget: pendientes y hechas desde [since] (para el progreso del día
     * y el tachado), de una lista o de todas (listId null), en el orden de las listas.
     */
    @Query(
        """
        SELECT t.* FROM tasks t JOIN task_lists l ON l.id = t.listId
        WHERE t.archived = 0
          AND (:listId IS NULL OR t.listId = :listId)
          AND (t.done = 0 OR t.completedAtMillis >= :since)
        ORDER BY l.position, l.id, t.position, t.id
        """,
    )
    fun observeWidgetTasks(listId: Long?, since: Long): Flow<List<TaskEntity>>

    @Query("SELECT * FROM tasks WHERE id = :id")
    suspend fun task(id: Long): TaskEntity?

    @Insert
    suspend fun insertTask(task: TaskEntity): Long

    @Update
    suspend fun updateTask(task: TaskEntity)

    @Query("DELETE FROM tasks WHERE id = :id")
    suspend fun deleteTask(id: Long)

    @Query("UPDATE tasks SET done = :done, completedAtMillis = :at WHERE id = :id")
    suspend fun setDone(id: Long, done: Boolean, at: Long?)

    @Query("UPDATE tasks SET archived = :archived WHERE id = :id")
    suspend fun setArchived(id: Long, archived: Boolean)

    @Query("SELECT id FROM tasks WHERE listId = :listId AND done = 1 AND archived = 0")
    suspend fun doneIds(listId: Long): List<Long>

    @Query("UPDATE tasks SET archived = 1 WHERE listId = :listId AND done = 1 AND archived = 0")
    suspend fun archiveDone(listId: Long): Int

    /** Las tareas nuevas van arriba del todo: así se ven enseguida en el widget. */
    @Query("SELECT COALESCE(MIN(position), 1) - 1 FROM tasks WHERE listId = :listId")
    suspend fun topPosition(listId: Long): Int

    /** Inserta arriba del todo en una sola transacción: dos altas seguidas no comparten posición. */
    @Transaction
    suspend fun insertOnTop(task: TaskEntity): Long = insertTask(task.copy(position = topPosition(task.listId)))

    @Query("UPDATE tasks SET position = :position WHERE id = :id")
    suspend fun setPosition(id: Long, position: Int)

    @Transaction
    suspend fun reorder(ids: List<Long>) {
        ids.forEachIndexed { index, id -> setPosition(id, index) }
    }

    @Query("SELECT * FROM tasks WHERE reminderAtMillis > :now AND done = 0 AND archived = 0")
    suspend fun upcomingReminders(now: Long): List<TaskEntity>

    @Query("SELECT * FROM tasks WHERE listId = :listId AND reminderAtMillis IS NOT NULL")
    suspend fun withReminders(listId: Long): List<TaskEntity>
}
