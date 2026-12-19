package eus.gasteizpulse.data

import android.content.Context
import androidx.room.AutoMigration
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase
import androidx.sqlite.db.SupportSQLiteDatabase
import eus.gasteizpulse.data.ideas.SavedIdeaDao
import eus.gasteizpulse.data.ideas.SavedIdeaEntity
import eus.gasteizpulse.data.tasks.TaskDao
import eus.gasteizpulse.data.tasks.TaskEntity
import eus.gasteizpulse.data.tasks.TaskListEntity

/**
 * Base de datos local: tareas e ideas guardadas.
 * Versión 2 (fase 5): añade la tabla saved_ideas con una migración automática.
 */
@Database(
    entities = [TaskListEntity::class, TaskEntity::class, SavedIdeaEntity::class],
    version = 2,
    exportSchema = true,
    autoMigrations = [AutoMigration(from = 1, to = 2)],
)
abstract class PulseDatabase : RoomDatabase() {

    abstract fun taskDao(): TaskDao

    abstract fun savedIdeaDao(): SavedIdeaDao

    companion object {
        /** Al crear la base de datos se añaden dos listas para empezar. */
        private val seed = object : Callback() {
            override fun onCreate(db: SupportSQLiteDatabase) {
                db.execSQL("INSERT INTO task_lists (name, emoji, position) VALUES ('Personal', '🏠', 0)")
                db.execSQL("INSERT INTO task_lists (name, emoji, position) VALUES ('Proyectos', '🚀', 1)")
            }
        }

        const val NAME = "pulse.db"

        fun create(context: Context): PulseDatabase =
            Room.databaseBuilder(context, PulseDatabase::class.java, NAME)
                .addCallback(seed)
                .build()

        /** Para tests: en memoria y con las mismas listas iniciales. */
        fun inMemory(context: Context): PulseDatabase =
            Room.inMemoryDatabaseBuilder(context, PulseDatabase::class.java)
                .addCallback(seed)
                .allowMainThreadQueries()
                .build()
    }
}
