package eus.gasteizpulse.core.security

import android.util.Base64
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.stringPreferencesKey
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map

/** Claves de API que el usuario introduce en los ajustes. Todas gratuitas. */
enum class ApiSecret(val label: String, val helpUrl: String) {
    FINNHUB("Finnhub", "https://finnhub.io/register"),
    ALPHA_VANTAGE("Alpha Vantage", "https://www.alphavantage.co/support/#api-key"),
    GEMINI("Gemini (Google AI Studio)", "https://aistudio.google.com/apikey"),
}

/**
 * Guarda las claves cifradas (AES-GCM con clave del Keystore) en un DataStore propio.
 * En disco solo hay texto cifrado en Base64; nunca se escriben en el código ni en logs.
 */
class SecretStore(
    private val dataStore: DataStore<Preferences>,
    private val cipher: SecretCipher,
    private val encoder: (ByteArray) -> String = { Base64.encodeToString(it, Base64.NO_WRAP) },
    private val decoder: (String) -> ByteArray = { Base64.decode(it, Base64.NO_WRAP) },
) {

    /** Qué claves hay configuradas (sin descifrarlas). */
    val configured: Flow<Set<ApiSecret>> = dataStore.data.map { prefs ->
        ApiSecret.entries.filter { prefs[keyOf(it)] != null }.toSet()
    }

    suspend fun get(secret: ApiSecret): String? {
        val stored = dataStore.data.first()[keyOf(secret)] ?: return null
        return runCatching { cipher.decrypt(decoder(stored)).decodeToString() }.getOrNull()
    }

    suspend fun set(secret: ApiSecret, value: String?) {
        val clean = value?.trim().orEmpty()
        dataStore.edit { prefs ->
            if (clean.isEmpty()) {
                prefs.remove(keyOf(secret))
            } else {
                prefs[keyOf(secret)] = encoder(cipher.encrypt(clean.encodeToByteArray()))
            }
        }
    }

    private fun keyOf(secret: ApiSecret) = stringPreferencesKey("secret_${secret.name.lowercase()}")
}
