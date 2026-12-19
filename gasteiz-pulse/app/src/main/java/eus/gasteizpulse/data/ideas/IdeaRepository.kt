package eus.gasteizpulse.data.ideas

import androidx.datastore.core.DataStore
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.data.jsonDataStore
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.domain.ideas.BusinessIdea
import eus.gasteizpulse.domain.ideas.DailyIdea
import eus.gasteizpulse.domain.ideas.IdeaPicker
import eus.gasteizpulse.domain.ideas.IdeaSource
import eus.gasteizpulse.domain.ideas.SavedIdea
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.serialization.Serializable
import java.io.File
import java.time.Duration
import java.time.Instant
import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneId

/** Estado del módulo de ideas, guardado en DataStore. */
@Serializable
data class IdeaState(
    val current: DailyIdea? = null,
    /** Claves de las últimas ideas enseñadas (la más reciente al final): no se repiten. */
    val history: List<String> = emptyList(),
    /** Nombres de las últimas ideas, para pedirle a Gemini que no las repita. */
    val recentNames: List<String> = emptyList(),
    /** Momento en que se pidió "Otra idea" a Gemini y aún no ha llegado. */
    val pendingSinceMillis: Long? = null,
) {
    /** "Otra idea" en curso. Si lleva más de dos minutos, se da por perdida. */
    fun isPending(now: Instant): Boolean =
        pendingSinceMillis != null && now.toEpochMilli() - pendingSinceMillis < PENDING_TIMEOUT.toMillis()

    companion object {
        val PENDING_TIMEOUT: Duration = Duration.ofMinutes(2)
    }
}

/**
 * Idea de negocio del día.
 *
 * - A las 8:00 (hora de Madrid) toca una nueva; antes de esa hora sigue la de ayer.
 * - Con clave de Gemini y red, la idea se pide a Gemini; si falla, sale del catálogo
 *   local con una nota que explica por qué.
 * - Sin clave, siempre del catálogo (gratis y sin red).
 * - "Otra idea" crea una nueva al momento; "Guardar" la copia a Room.
 */
class IdeaRepository(
    private val catalog: IdeaCatalog,
    private val generator: IdeaGenerator,
    private val store: DataStore<IdeaState>,
    private val dao: SavedIdeaDao,
    private val profile: suspend () -> String,
    private val hasGeminiKey: suspend () -> Boolean,
    private val zone: ZoneId,
    private val onChanged: suspend () -> Unit = {},
) {
    private val mutex = Mutex()

    val state: Flow<IdeaState> = store.data

    val saved: Flow<List<SavedIdea>> = dao.observeAll().map { list -> list.mapNotNull { it.toDomain() } }

    val savedKeys: Flow<Set<String>> = dao.observeKeys().map { it.toSet() }

    fun isDue(state: IdeaState, now: Instant): Boolean {
        val current = state.current ?: return true
        val local = now.atZone(zone)
        val day = runCatching { LocalDate.parse(current.day) }.getOrNull() ?: return true
        return day < local.toLocalDate() && !local.toLocalTime().isBefore(DAILY_TIME)
    }

    suspend fun isDue(now: Instant): Boolean = isDue(store.data.first(), now)

    /** Llamado por el worker en cada pasada: crea la idea de las 8:00 si toca. */
    suspend fun refreshIfDue(now: Instant, online: Boolean): SourceOutcome {
        if (!isDue(now)) return SourceOutcome.Skipped
        produce(now, online, onlyIfDue = true)
        return SourceOutcome.Updated
    }

    /** Si aún no hay ninguna idea, pone una del catálogo al momento (el widget nunca está vacío). */
    suspend fun ensureIdea(now: Instant) {
        // Sin avisar a los widgets: se llama mientras el propio widget se está pintando.
        if (store.data.first().current == null) {
            produce(now, online = false, allowGemini = false, onlyIfEmpty = true, notify = false)
        }
    }

    /** Botón "Otra idea". */
    suspend fun next(now: Instant, online: Boolean): DailyIdea = produce(now, online)

    /** Marca que se está pidiendo otra idea a Gemini (el widget lo enseña al momento). */
    suspend fun markPending(now: Instant) {
        store.updateData { it.copy(pendingSinceMillis = now.toEpochMilli()) }
        onChanged()
    }

    private suspend fun produce(
        now: Instant,
        online: Boolean,
        allowGemini: Boolean = true,
        onlyIfDue: Boolean = false,
        onlyIfEmpty: Boolean = false,
        notify: Boolean = true,
    ): DailyIdea = mutex.withLock {
        val state = store.data.first()
        // Otra pasada pudo crearla mientras esperábamos el turno.
        if (onlyIfDue && !isDue(state, now)) return@withLock state.current!!
        if (onlyIfEmpty && state.current != null) return@withLock state.current

        val today = now.atZone(zone).toLocalDate()
        val profileText = profile()
        var note: String? = null
        val fromGemini = if (allowGemini && hasGeminiKey()) {
            if (!online) {
                note = "Sin conexión: idea del catálogo"
                null
            } else {
                try {
                    val idea = generator.generate(profileText, state.recentNames.takeLast(AVOID_IN_PROMPT))
                    DailyIdea(idea.cleaned(), IdeaSource.GEMINI, today.toString(), now.toEpochMilli())
                } catch (e: CancellationException) {
                    throw e
                } catch (e: IdeaApiException) {
                    note = "${e.message}. Idea del catálogo."
                    null
                } catch (e: Exception) {
                    note = "Gemini falló. Idea del catálogo."
                    null
                }
            }
        } else {
            null
        }
        val daily = fromGemini ?: run {
            val pick = IdeaPicker.pick(
                catalog = catalog.ideas,
                profile = profileText,
                exclude = state.history.toSet(),
                seed = today.toEpochDay() * 7_919 + state.history.size,
            )
            DailyIdea(pick.toIdea(), IdeaSource.CATALOG, today.toString(), now.toEpochMilli(), note, pick.id)
        }
        store.updateData {
            it.copy(
                current = daily,
                history = (it.history - daily.historyKey + daily.historyKey).takeLast(HISTORY),
                recentNames = (it.recentNames - daily.idea.name + daily.idea.name).takeLast(AVOID_IN_PROMPT),
                pendingSinceMillis = null,
            )
        }
        daily
    }.also { if (notify) onChanged() }

    // ---------------------------------------------------------------- guardadas

    /** Guarda la idea actual o la quita si ya estaba. Devuelve si queda guardada. */
    suspend fun toggleSaved(daily: DailyIdea, now: Instant): Boolean {
        val key = daily.idea.key
        val saved = if (dao.find(key) != null) {
            dao.delete(key)
            false
        } else {
            dao.insert(entity(daily.idea, daily.source, now.toEpochMilli()))
            true
        }
        onChanged()
        return saved
    }

    /** Borra una guardada y la devuelve para poder deshacer. */
    suspend fun delete(key: String): SavedIdea? {
        val entity = dao.find(key) ?: return null
        dao.delete(key)
        onChanged()
        return entity.toDomain()
    }

    suspend fun restore(saved: SavedIdea) {
        dao.insert(entity(saved.idea, saved.source, saved.savedAtMillis))
        onChanged()
    }

    private fun entity(idea: BusinessIdea, source: IdeaSource, savedAt: Long) = SavedIdeaEntity(
        key = idea.key,
        name = idea.name,
        json = HttpClientFactory.json.encodeToString(BusinessIdea.serializer(), idea),
        source = source.name,
        savedAtMillis = savedAt,
    )

    private fun SavedIdeaEntity.toDomain(): SavedIdea? = runCatching {
        SavedIdea(
            key = key,
            idea = HttpClientFactory.json.decodeFromString(BusinessIdea.serializer(), json),
            source = runCatching { IdeaSource.valueOf(source) }.getOrDefault(IdeaSource.CATALOG),
            savedAtMillis = savedAtMillis,
        )
    }.getOrNull()

    companion object {
        /** Hora de la idea diaria. */
        val DAILY_TIME: LocalTime = LocalTime.of(8, 0)

        /** Ideas recientes que no se repiten (el catálogo tiene unas 150). */
        const val HISTORY = 60

        /** Nombres recientes que se le pasan a Gemini para que no repita. */
        const val AVOID_IN_PROMPT = 15

        fun createStore(file: () -> File) = jsonDataStore(IdeaState.serializer(), IdeaState(), file)
    }
}
