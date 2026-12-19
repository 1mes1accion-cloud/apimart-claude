package eus.gasteizpulse.data.settings

import androidx.datastore.core.CorruptionException
import androidx.datastore.core.DataStore
import androidx.datastore.core.Serializer
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.domain.theme.ThemeSettings
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.catch
import kotlinx.serialization.SerializationException
import java.io.InputStream
import java.io.OutputStream

/** Serializa [PulseSettings] como JSON legible (así exportar e importar es trivial). */
object PulseSettingsSerializer : Serializer<PulseSettings> {
    override val defaultValue: PulseSettings = PulseSettings()

    override suspend fun readFrom(input: InputStream): PulseSettings = try {
        HttpClientFactory.json.decodeFromString(PulseSettings.serializer(), input.readBytes().decodeToString())
    } catch (e: SerializationException) {
        throw CorruptionException("Ajustes ilegibles", e)
    }

    override suspend fun writeTo(t: PulseSettings, output: OutputStream) {
        output.write(HttpClientFactory.json.encodeToString(PulseSettings.serializer(), t).encodeToByteArray())
    }
}

/** Punto único de lectura y escritura de los ajustes. */
class SettingsRepository(private val dataStore: DataStore<PulseSettings>) {

    val settings: Flow<PulseSettings> = dataStore.data.catch { emit(PulseSettings()) }

    suspend fun update(transform: (PulseSettings) -> PulseSettings) {
        dataStore.updateData(transform)
    }

    suspend fun updateTheme(transform: (ThemeSettings) -> ThemeSettings) {
        update { it.copy(theme = transform(it.theme).sanitized()) }
    }

    suspend fun updateLayout(transform: (WidgetLayout) -> WidgetLayout) {
        update { it.copy(layout = transform(it.layout)) }
    }
}
