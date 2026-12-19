package eus.gasteizpulse.data.ideas

import androidx.room.ColumnInfo
import androidx.room.Dao
import androidx.room.Entity
import androidx.room.Index
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.PrimaryKey
import androidx.room.Query
import kotlinx.coroutines.flow.Flow

/** Idea guardada. La idea completa va en JSON con los campos del enunciado. */
@Entity(tableName = "saved_ideas", indices = [Index(value = ["key"], unique = true)])
data class SavedIdeaEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    /** Nombre normalizado: evita guardar dos veces la misma idea. */
    val key: String,
    val name: String,
    val json: String,
    val source: String,
    @ColumnInfo(name = "saved_at") val savedAtMillis: Long,
)

@Dao
interface SavedIdeaDao {

    @Query("SELECT * FROM saved_ideas ORDER BY saved_at DESC")
    fun observeAll(): Flow<List<SavedIdeaEntity>>

    @Query("SELECT key FROM saved_ideas")
    fun observeKeys(): Flow<List<String>>

    @Query("SELECT * FROM saved_ideas WHERE key = :key")
    suspend fun find(key: String): SavedIdeaEntity?

    /** Devuelve -1 si ya estaba guardada. */
    @Insert(onConflict = OnConflictStrategy.IGNORE)
    suspend fun insert(entity: SavedIdeaEntity): Long

    @Query("DELETE FROM saved_ideas WHERE key = :key")
    suspend fun delete(key: String): Int
}
