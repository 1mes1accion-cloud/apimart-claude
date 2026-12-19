package eus.gasteizpulse.data.weather

import androidx.datastore.core.CorruptionException
import androidx.datastore.core.DataStore
import androidx.datastore.core.DataStoreFactory
import androidx.datastore.core.Serializer
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.domain.weather.WeatherSnapshot
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.catch
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import java.io.File
import java.io.InputStream
import java.io.OutputStream
import java.time.Duration
import java.time.Instant

/** Lo que se guarda en disco: la última respuesta buena y el último error, si lo hubo. */
@Serializable
data class WeatherCache(
    val snapshot: WeatherSnapshot? = null,
    val lastError: String? = null,
)

object WeatherCacheSerializer : Serializer<WeatherCache> {
    override val defaultValue = WeatherCache()

    override suspend fun readFrom(input: InputStream): WeatherCache = try {
        HttpClientFactory.json.decodeFromString(WeatherCache.serializer(), input.readBytes().decodeToString())
    } catch (e: SerializationException) {
        throw CorruptionException("Caché del tiempo ilegible", e)
    } catch (e: IllegalArgumentException) {
        throw CorruptionException("Caché del tiempo ilegible", e)
    }

    override suspend fun writeTo(t: WeatherCache, output: OutputStream) {
        output.write(HttpClientFactory.json.encodeToString(WeatherCache.serializer(), t).encodeToByteArray())
    }
}

/**
 * Fuente única del tiempo: caché en DataStore + Open-Meteo.
 * El widget solo lee [cache]; el worker llama a [refreshIfDue].
 */
class WeatherRepository(
    private val api: OpenMeteoApi,
    private val store: DataStore<WeatherCache>,
) {

    /** Nunca falla: si el fichero está corrupto, emite una caché vacía. */
    val cache: Flow<WeatherCache> = store.data.catch { emit(WeatherCache()) }

    val snapshot: Flow<WeatherSnapshot?> = cache.map { it.snapshot }

    /**
     * Pide datos nuevos si la caché tiene 30 min o más (con 2 min de margen, porque
     * WorkManager no es puntual) o si el refresco es forzado (botón ⟳).
     */
    suspend fun refreshIfDue(now: Instant, forced: Boolean): SourceOutcome =
        if (isDue(now, forced)) refresh(now) else SourceOutcome.Skipped

    suspend fun isDue(now: Instant, forced: Boolean): Boolean {
        if (forced) return true
        val current = cache.first().snapshot ?: return true
        val age = Duration.between(Instant.ofEpochMilli(current.fetchedAtMillis), now)
        return age >= MAX_AGE.minus(TOLERANCE)
    }

    suspend fun refresh(now: Instant): SourceOutcome = try {
        val snapshot = WeatherMapper.toSnapshot(api.forecast(), now.toEpochMilli())
        store.updateData { WeatherCache(snapshot = snapshot, lastError = null) }
        SourceOutcome.Updated
    } catch (e: CancellationException) {
        throw e
    } catch (e: Exception) {
        val reason = e.message ?: e::class.java.simpleName
        // Se conserva la última respuesta buena: el widget nunca se queda vacío.
        runCatching { store.updateData { it.copy(lastError = reason) } }
        SourceOutcome.Failed(reason)
    }

    /** Solo para pruebas y vistas previas. */
    suspend fun save(snapshot: WeatherSnapshot) {
        store.updateData { WeatherCache(snapshot = snapshot) }
    }

    companion object {
        val MAX_AGE: Duration = Duration.ofMinutes(30)
        private val TOLERANCE: Duration = Duration.ofMinutes(2)

        /** Caché en disco; si el fichero se corrompe, se descarta y se empieza de cero. */
        fun createStore(
            file: () -> File,
            scope: CoroutineScope = CoroutineScope(Dispatchers.IO + SupervisorJob()),
        ): DataStore<WeatherCache> = DataStoreFactory.create(
            serializer = WeatherCacheSerializer,
            corruptionHandler = ReplaceFileCorruptionHandler { WeatherCache() },
            scope = scope,
            produceFile = file,
        )
    }
}
