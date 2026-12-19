package eus.gasteizpulse.data

import androidx.datastore.core.CorruptionException
import androidx.datastore.core.DataStore
import androidx.datastore.core.DataStoreFactory
import androidx.datastore.core.Serializer
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import eus.gasteizpulse.core.net.HttpClientFactory
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.serialization.KSerializer
import kotlinx.serialization.SerializationException
import java.io.File
import java.io.InputStream
import java.io.OutputStream

/** Serializador JSON genérico para DataStore. */
class JsonSerializer<T>(private val serializer: KSerializer<T>, override val defaultValue: T) : Serializer<T> {
    override suspend fun readFrom(input: InputStream): T = try {
        HttpClientFactory.json.decodeFromString(serializer, input.readBytes().decodeToString())
    } catch (e: SerializationException) {
        throw CorruptionException("Caché ilegible", e)
    } catch (e: IllegalArgumentException) {
        throw CorruptionException("Caché ilegible", e)
    }

    override suspend fun writeTo(t: T, output: OutputStream) {
        output.write(HttpClientFactory.json.encodeToString(serializer, t).encodeToByteArray())
    }
}

/** DataStore de un objeto JSON en [file]; si el fichero se corrompe, vuelve al valor por defecto. */
fun <T> jsonDataStore(
    serializer: KSerializer<T>,
    defaultValue: T,
    file: () -> File,
    scope: CoroutineScope = CoroutineScope(Dispatchers.IO + SupervisorJob()),
): DataStore<T> = DataStoreFactory.create(
    serializer = JsonSerializer(serializer, defaultValue),
    corruptionHandler = ReplaceFileCorruptionHandler { defaultValue },
    scope = scope,
    produceFile = file,
)
