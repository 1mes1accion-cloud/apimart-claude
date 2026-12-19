package eus.gasteizpulse.data

import android.content.Context
import android.database.sqlite.SQLiteDatabase
import androidx.room.Room
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.ideas.SavedIdeaEntity
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.runTest
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import java.io.File

/**
 * Migración 1 → 2: se crea una base de datos como la de la fase 3 (con el esquema
 * exportado en schemas/…/1.json), se abre con la versión actual y las tareas siguen ahí.
 */
@RunWith(RobolectricTestRunner::class)
class PulseDatabaseMigrationTest {

    private val context = ApplicationProvider.getApplicationContext<Context>()

    private fun createVersion1(file: File) {
        val schema = Json.parseToJsonElement(File("schemas/eus.gasteizpulse.data.PulseDatabase/1.json").readText())
            .jsonObject.getValue("database").jsonObject
        SQLiteDatabase.openOrCreateDatabase(file, null).use { db ->
            schema.getValue("entities").jsonArray.forEach { entity ->
                val table = entity.jsonObject.getValue("tableName").jsonPrimitive.content
                db.execSQL(entity.jsonObject.getValue("createSql").jsonPrimitive.content.replace("\${TABLE_NAME}", table))
                entity.jsonObject["indices"]?.jsonArray?.forEach { index ->
                    db.execSQL(index.jsonObject.getValue("createSql").jsonPrimitive.content.replace("\${TABLE_NAME}", table))
                }
            }
            schema.getValue("setupQueries").jsonArray.forEach { db.execSQL(it.jsonPrimitive.content) }
            db.execSQL("INSERT INTO task_lists (id, name, emoji, position) VALUES (1, 'Personal', '🏠', 0)")
            db.execSQL(
                "INSERT INTO tasks (id, listId, title, priority, position, done, archived, createdAtMillis) " +
                    "VALUES (1, 1, 'Tarea de la fase 3', 0, 0, 0, 0, 0)"
            )
            db.version = 1
        }
    }

    @Test
    fun `de la version 1 a la 2 se conservan las tareas y aparecen las ideas guardadas`() = runTest {
        val file = context.getDatabasePath("migracion.db").apply { parentFile?.mkdirs(); delete() }
        createVersion1(file)

        val db = Room.databaseBuilder(context, PulseDatabase::class.java, file.absolutePath).allowMainThreadQueries().build()
        try {
            assertThat(db.taskDao().observeLists().first().map { it.name }).containsExactly("Personal")
            assertThat(db.taskDao().observeTasks(1).first().map { it.title }).containsExactly("Tarea de la fase 3")
            db.savedIdeaDao().insert(SavedIdeaEntity(key = "k", name = "Idea", json = "{}", source = "CATALOG", savedAtMillis = 1))
            assertThat(db.savedIdeaDao().observeAll().first().single().name).isEqualTo("Idea")
            assertThat(db.openHelper.readableDatabase.version).isEqualTo(2)
        } finally {
            db.close()
        }
    }
}
