package eus.gasteizpulse.core.net

import io.ktor.client.HttpClient
import io.ktor.client.engine.HttpClientEngine
import io.ktor.client.engine.okhttp.OkHttp
import io.ktor.client.plugins.HttpRequestRetry
import io.ktor.client.plugins.HttpTimeout
import io.ktor.client.plugins.contentnegotiation.ContentNegotiation
import io.ktor.client.plugins.defaultRequest
import io.ktor.http.HttpHeaders
import io.ktor.serialization.kotlinx.json.json
import kotlinx.serialization.json.Json

/**
 * Un único [HttpClient] compartido por todos los repositorios.
 *
 * - Ignora campos desconocidos: las APIs gratuitas añaden campos sin avisar.
 * - Timeouts cortos: un widget no debe quedarse esperando a la red.
 * - Un reintento ante errores de servidor; el resto lo resuelve la caché.
 */
object HttpClientFactory {

    val json: Json = Json {
        ignoreUnknownKeys = true
        explicitNulls = false
        coerceInputValues = true
    }

    fun create(engine: HttpClientEngine? = null): HttpClient {
        val config: io.ktor.client.HttpClientConfig<*>.() -> Unit = {
            expectSuccess = true
            install(ContentNegotiation) { json(json) }
            install(HttpTimeout) {
                connectTimeoutMillis = 10_000
                requestTimeoutMillis = 20_000
                socketTimeoutMillis = 20_000
            }
            install(HttpRequestRetry) {
                retryOnServerErrors(maxRetries = 1)
                exponentialDelay()
            }
            defaultRequest {
                headers.append(HttpHeaders.UserAgent, "GasteizPulse/0.1 (Android widget)")
            }
        }
        return if (engine != null) HttpClient(engine, config) else HttpClient(OkHttp, config)
    }
}
