package eus.gasteizpulse.core.security

import androidx.datastore.preferences.core.PreferenceDataStoreFactory
import androidx.datastore.preferences.core.stringPreferencesKey
import com.google.common.truth.Truth.assertThat
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.TestScope
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.runTest
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import java.util.Base64
import javax.crypto.KeyGenerator

class SecretStoreTest {

    @get:Rule val tmp = TemporaryFolder()

    /** Misma criptografía que en el móvil (AES-GCM), con una clave en memoria en lugar del Keystore. */
    private val key = KeyGenerator.getInstance("AES").apply { init(256) }.generateKey()
    private val cipher = AesGcmCipher { key }

    private fun TestScope.newStore() = run {
        val prefs = PreferenceDataStoreFactory.create(scope = backgroundScope) {
            tmp.root.resolve("secrets.preferences_pb")
        }
        prefs to SecretStore(
            dataStore = prefs,
            cipher = cipher,
            encoder = { Base64.getEncoder().encodeToString(it) },
            decoder = { Base64.getDecoder().decode(it) },
        )
    }

    @Test
    fun `guarda cifrado y recupera la clave`() = runTest(UnconfinedTestDispatcher()) {
        val (prefs, store) = newStore()
        store.set(ApiSecret.FINNHUB, "  clave-secreta-123  ")

        assertThat(store.get(ApiSecret.FINNHUB)).isEqualTo("clave-secreta-123")
        assertThat(store.configured.first()).containsExactly(ApiSecret.FINNHUB)
        val raw = prefs.data.first()[stringPreferencesKey("secret_finnhub")]
        assertThat(raw).isNotNull()
        assertThat(raw).doesNotContain("clave-secreta")
    }

    @Test
    fun `vaciar la clave la borra`() = runTest(UnconfinedTestDispatcher()) {
        val (_, store) = newStore()
        store.set(ApiSecret.GEMINI, "abc")
        store.set(ApiSecret.GEMINI, "")
        assertThat(store.get(ApiSecret.GEMINI)).isNull()
        assertThat(store.configured.first()).isEmpty()
    }

    @Test
    fun `cada cifrado usa un IV distinto`() {
        val a = cipher.encrypt("hola".encodeToByteArray())
        val b = cipher.encrypt("hola".encodeToByteArray())
        assertThat(a).isNotEqualTo(b)
        assertThat(cipher.decrypt(a).decodeToString()).isEqualTo("hola")
    }
}
