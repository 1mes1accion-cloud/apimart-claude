package eus.gasteizpulse.data.weather

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.testing.Fixtures
import io.ktor.client.engine.mock.MockEngine
import io.ktor.client.engine.mock.respond
import io.ktor.http.HttpHeaders
import io.ktor.http.HttpStatusCode
import io.ktor.http.headersOf
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Job
import kotlinx.coroutines.cancel
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.runTest
import org.junit.After
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import java.io.File
import java.time.Duration
import java.time.Instant

class WeatherRepositoryTest {

    @get:Rule
    val tmp = TemporaryFolder()

    private val requests = mutableListOf<String>()
    private var status = HttpStatusCode.OK
    private var body = Fixtures.text("open_meteo_vitoria.json")
    private val storeScope = CoroutineScope(UnconfinedTestDispatcher() + Job())

    private fun repository(file: File = tmp.newFile("weather.json").also { it.delete() }): WeatherRepository {
        val engine = MockEngine { request ->
            requests += request.url.toString()
            respond(body, status, headersOf(HttpHeaders.ContentType, "application/json"))
        }
        val api = OpenMeteoApi(HttpClientFactory.create(engine))
        val store = WeatherRepository.createStore({ file }, storeScope)
        return WeatherRepository(api, store)
    }

    @After
    fun tearDown() = storeScope.cancel()

    private val noon = Instant.parse("2026-12-19T11:00:00Z")

    @Test
    fun `sin cache descarga y guarda`() = runTest {
        val repo = repository()

        val outcome = repo.refreshIfDue(noon, forced = false)

        assertThat(outcome).isEqualTo(SourceOutcome.Updated)
        val snapshot = repo.snapshot.first()!!
        assertThat(snapshot.current.temperature).isEqualTo(7.4)
        assertThat(snapshot.fetchedAtMillis).isEqualTo(noon.toEpochMilli())
        // Coordenadas y zona de Vitoria-Gasteiz en la petición.
        assertThat(requests.single()).contains("latitude=42.8467")
        assertThat(requests.single()).contains("longitude=-2.6716")
        assertThat(requests.single()).contains("timezone=Europe%2FMadrid")
    }

    @Test
    fun `con cache fresca no llama a la red salvo refresco forzado`() = runTest {
        val repo = repository()
        repo.refreshIfDue(noon, forced = false)

        assertThat(repo.refreshIfDue(noon.plus(Duration.ofMinutes(20)), forced = false)).isEqualTo(SourceOutcome.Skipped)
        assertThat(requests).hasSize(1)

        assertThat(repo.refreshIfDue(noon.plus(Duration.ofMinutes(20)), forced = true)).isEqualTo(SourceOutcome.Updated)
        assertThat(requests).hasSize(2)
    }

    @Test
    fun `a los 30 minutes toca refrescar (con margen para WorkManager)`() = runTest {
        val repo = repository()
        repo.refreshIfDue(noon, forced = false)

        assertThat(repo.isDue(noon.plus(Duration.ofMinutes(27)), forced = false)).isFalse()
        assertThat(repo.isDue(noon.plus(Duration.ofMinutes(29)), forced = false)).isTrue()
    }

    @Test
    fun `si la API falla se conserva la ultima respuesta buena`() = runTest {
        val repo = repository()
        repo.refreshIfDue(noon, forced = false)

        status = HttpStatusCode.TooManyRequests
        body = Fixtures.text("open_meteo_error_limit.json")
        val outcome = repo.refreshIfDue(noon.plus(Duration.ofHours(1)), forced = false)

        assertThat(outcome).isInstanceOf(SourceOutcome.Failed::class.java)
        assertThat((outcome as SourceOutcome.Failed).reason).contains("Daily API request limit exceeded")
        val cache = repo.cache.first()
        assertThat(cache.snapshot?.fetchedAtMillis).isEqualTo(noon.toEpochMilli())
        assertThat(cache.lastError).contains("limit")
    }

    @Test
    fun `una cache corrupta no rompe nada`() = runTest {
        val file = tmp.newFile("corrupt.json").apply { writeText("{esto no es json") }
        val repo = repository(file)

        assertThat(repo.snapshot.first()).isNull()
        assertThat(repo.refreshIfDue(noon, forced = false)).isEqualTo(SourceOutcome.Updated)
    }
}
