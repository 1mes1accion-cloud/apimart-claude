package eus.gasteizpulse.data

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase
import androidx.sqlite.db.SupportSQLiteDatabase
import eus.gasteizpulse.data.tasks.TaskDao
import eus.gasteizpulse.data.tasks.TaskEntity
import eus.gasteizpulse.data.tasks.TaskListEntity

/** Base de datos local: tareas y (en la fase 5) ideas guardadas. */
@Database(entities = [TaskListEntity::class, TaskEntity::class], version = 1, exportSchema = true)
abstract class PulseDatabase : RoomDatabase() {

    abstract fun taskDao(): TaskDao

    companion object {
        /** Al crear la base de datos se añaden dos listas para empezar. */
        private val seed = object : Callback() {
            override fun onCreate(db: SupportSQLiteDatabase) {
                db.execSQL("INSERT INTO task_lists (name, emoji, position) VALUES ('Personal', '🏠', 0)")
                db.execSQL("INSERT INTO task_lists (name, emoji, position) VALUES ('Proyectos', '🚀', 1)")
            }
        }

        fun create(context: Context): PulseDatabase =
            Room.databaseBuilder(context, PulseDatabase::class.java, "pulse.db")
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
