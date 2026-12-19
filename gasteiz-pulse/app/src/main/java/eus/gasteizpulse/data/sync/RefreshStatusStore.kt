package eus.gasteizpulse.data.sync

import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.longPreferencesKey
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import java.time.Instant

/**
 * Estado del último refresco, para la cabecera del widget.
 *
 * @property lastSuccess última vez que todos los datos que tocaban se actualizaron bien.
 * @property lastAttempt última vez que se intentó (con o sin éxito).
 * @property refreshing hay un refresco en curso (estado optimista tras pulsar ⟳).
 */
data class RefreshStatus(
    val lastSuccess: Instant? = null,
    val lastAttempt: Instant? = null,
    val refreshing: Boolean = false,
) {
    /** Hubo un intento posterior al último éxito: los datos que se ven son de la caché. */
    val isStale: Boolean
        get() = lastAttempt != null && (lastSuccess == null || lastAttempt.isAfter(lastSuccess))
}

class RefreshStatusStore(private val dataStore: DataStore<Preferences>) {

    val status: Flow<RefreshStatus> = dataStore.data.map { prefs ->
        RefreshStatus(
            lastSuccess = prefs[LAST_SUCCESS]?.let(Instant::ofEpochMilli),
            lastAttempt = prefs[LAST_ATTEMPT]?.let(Instant::ofEpochMilli),
            refreshing = prefs[REFRESHING] ?: false,
        )
    }

    suspend fun markRefreshing() {
        dataStore.edit { it[REFRESHING] = true }
    }

    suspend fun markFinished(now: Instant, success: Boolean) {
        dataStore.edit {
            it[REFRESHING] = false
            it[LAST_ATTEMPT] = now.toEpochMilli()
            if (success) it[LAST_SUCCESS] = now.toEpochMilli()
        }
    }

    private companion object {
        val LAST_SUCCESS = longPreferencesKey("last_success")
        val LAST_ATTEMPT = longPreferencesKey("last_attempt")
        val REFRESHING = booleanPreferencesKey("refreshing")
    }
}
