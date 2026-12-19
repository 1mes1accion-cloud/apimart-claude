package eus.gasteizpulse.data.tasks

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.domain.tasks.TaskList
import java.time.Instant
import java.time.LocalDate

@Entity(tableName = "task_lists")
data class TaskListEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val name: String,
    val emoji: String,
    val position: Int,
)

/** Fechas como números (días o milisegundos) para no necesitar conversores. */
@Entity(
    tableName = "tasks",
    foreignKeys = [
        ForeignKey(
            entity = TaskListEntity::class,
            parentColumns = ["id"],
            childColumns = ["listId"],
            onDelete = ForeignKey.CASCADE,
        ),
    ],
    indices = [Index("listId"), Index("done", "archived")],
)
data class TaskEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val listId: Long,
    val title: String,
    val priority: Int = 0,
    val tag: String? = null,
    val dueEpochDay: Long? = null,
    val reminderAtMillis: Long? = null,
    val position: Int = 0,
    val done: Boolean = false,
    val completedAtMillis: Long? = null,
    val archived: Boolean = false,
    val createdAtMillis: Long,
)

fun TaskListEntity.toDomain() = TaskList(id = id, name = name, emoji = emoji, position = position)

fun TaskEntity.toDomain() = Task(
    id = id,
    listId = listId,
    title = title,
    priority = Priority.of(priority),
    tag = tag,
    dueDate = dueEpochDay?.let(LocalDate::ofEpochDay),
    reminderAt = reminderAtMillis?.let(Instant::ofEpochMilli),
    position = position,
    done = done,
    completedAt = completedAtMillis?.let(Instant::ofEpochMilli),
    archived = archived,
    createdAt = Instant.ofEpochMilli(createdAtMillis),
)

fun Task.toEntity() = TaskEntity(
    id = id,
    listId = listId,
    title = title,
    priority = priority.level,
    tag = tag,
    dueEpochDay = dueDate?.toEpochDay(),
    reminderAtMillis = reminderAt?.toEpochMilli(),
    position = position,
    done = done,
    completedAtMillis = completedAt?.toEpochMilli(),
    archived = archived,
    createdAtMillis = createdAt.toEpochMilli(),
)
