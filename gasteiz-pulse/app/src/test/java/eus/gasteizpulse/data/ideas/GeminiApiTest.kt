package eus.gasteizpulse.data.ideas

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.testing.IdeaFixtures
import io.ktor.client.engine.mock.MockEngine
import io.ktor.client.engine.mock.respond
import io.ktor.client.request.HttpRequestData
import io.ktor.http.HttpHeaders
import io.ktor.http.HttpStatusCode
import io.ktor.http.content.OutgoingContent
import io.ktor.http.headersOf
import kotlinx.coroutines.test.runTest
import org.junit.Test

class GeminiApiTest {

    private val headers = headersOf(HttpHeaders.ContentType, "application/json")
    private val requests = mutableListOf<HttpRequestData>()

    /** Responde por orden con las respuestas dadas (código, cuerpo); la última se repite. */
    private fun api(vararg responses: Pair<HttpStatusCode, String>, key: String? = "clave-de-prueba") = GeminiApi(
        HttpClientFactory.create(MockEngine { request ->
            requests += request
            val (status, body) = responses[minOf(requests.size - 1, responses.lastIndex)]
            respond(body, status, headers)
        }),
        apiKey = { key },
    )

    private fun HttpRequestData.bodyText(): String = (body as OutgoingContent.ByteArrayContent).bytes().decodeToString()

    private suspend fun kindOf(api: GeminiApi) =
        (runCatching { api.generate("ciclismo", emptyList()) }.exceptionOrNull() as? IdeaApiException)?.kind

    @Test
    fun `pide la idea con la clave en cabecera y el perfil en el prompt`() = runTest {
        val idea = api(HttpStatusCode.OK to IdeaFixtures.geminiResponse(IdeaFixtures.IDEA_JSON))
            .generate("contenido y apps con IA, ciclismo", avoid = listOf("Idea vieja"))
        assertThat(idea.name).isEqualTo("Bot de quedadas ciclistas")
        assertThat(idea.steps).hasSize(4)
        assertThat(idea.level.label).isEqualTo("Baja")

        val request = requests.single()
        assertThat(request.url.encodedPath).endsWith("/models/gemini-flash-latest:generateContent")
        assertThat(request.headers["x-goog-api-key"]).isEqualTo("clave-de-prueba")
        assertThat(request.url.toString()).doesNotContain("clave-de-prueba")
        val body = request.bodyText()
        assertThat(body).contains("contenido y apps con IA, ciclismo")
        assertThat(body).contains("Idea vieja")
        assertThat(body).contains("responseSchema")
        assertThat(body).contains("pasos_con_claude_code")
    }

    @Test
    fun `entiende JSON entre comillas triples y pasos en un solo texto`() {
        val text = "```json\n" + IdeaFixtures.IDEA_JSON.replace(
            """["Crea el bot.","Conecta la previsión.","Guarda las rutas.","Añade estadísticas."]""",
            "\"1. Crea el bot.\\n2. Conecta la previsión.\\n3. Guarda las rutas.\"",
        ) + "\n```"
        val idea = GeminiApi.parseIdea(text)
        assertThat(idea.steps).containsExactly("Crea el bot.", "Conecta la previsión.", "Guarda las rutas.").inOrder()
        val broken = runCatching { GeminiApi.parseIdea("""{"nombre":"Solo nombre"}""") }.exceptionOrNull()
        assertThat((broken as IdeaApiException).kind).isEqualTo(IdeaApiException.Kind.INVALID)
    }

    @Test
    fun `si un modelo no existe o no tiene cupo prueba el siguiente`() = runTest {
        val idea = api(
            HttpStatusCode.NotFound to """{"error":{"code":404,"message":"models/gemini-flash-latest is not found","status":"NOT_FOUND"}}""",
            HttpStatusCode.OK to IdeaFixtures.geminiResponse(IdeaFixtures.IDEA_JSON),
        ).generate("ciclismo", emptyList())
        assertThat(idea.name).isEqualTo("Bot de quedadas ciclistas")
        assertThat(requests.map { it.url.encodedPath.substringAfterLast('/') })
            .containsExactly("gemini-flash-latest:generateContent", "gemini-flash-lite-latest:generateContent").inOrder()

        requests.clear()
        val noQuota = """{"error":{"code":429,"message":"Quota exceeded for metric: generate_content_free_tier_requests, limit: 0","status":"RESOURCE_EXHAUSTED"}}"""
        assertThat(kindOf(api(HttpStatusCode.TooManyRequests to noQuota))).isEqualTo(IdeaApiException.Kind.NO_FREE_QUOTA)
        assertThat(requests).hasSize(2)
    }

    @Test
    fun `explica clave mala, region y bloqueo sin reintentar`() = runTest {
        val badKey = """{"error":{"code":400,"message":"API key not valid. Please pass a valid API key.","status":"INVALID_ARGUMENT","details":[{"reason":"API_KEY_INVALID"}]}}"""
        assertThat(kindOf(api(HttpStatusCode.BadRequest to badKey))).isEqualTo(IdeaApiException.Kind.BAD_KEY)
        assertThat(requests).hasSize(1)

        val region = """{"error":{"code":400,"message":"User location is not supported for the API use.","status":"FAILED_PRECONDITION"}}"""
        assertThat(kindOf(api(HttpStatusCode.BadRequest to region))).isEqualTo(IdeaApiException.Kind.REGION)

        val blocked = """{"promptFeedback":{"blockReason":"SAFETY"}}"""
        assertThat(kindOf(api(HttpStatusCode.OK to blocked))).isEqualTo(IdeaApiException.Kind.BLOCKED)

        requests.clear()
        assertThat(kindOf(api(HttpStatusCode.OK to "{}", key = null))).isEqualTo(IdeaApiException.Kind.MISSING_KEY)
        assertThat(requests).isEmpty()
    }

    @Test
    fun `si rechaza el esquema repite sin el`() = runTest {
        val idea = api(
            HttpStatusCode.BadRequest to """{"error":{"code":400,"message":"Invalid JSON payload received. Unknown name \"responseSchema\"","status":"INVALID_ARGUMENT"}}""",
            HttpStatusCode.OK to IdeaFixtures.geminiResponse(IdeaFixtures.IDEA_JSON),
        ).generate("ciclismo", emptyList())
        assertThat(idea.isComplete()).isTrue()
        assertThat(requests).hasSize(2)
        assertThat(requests[0].bodyText()).contains("responseSchema")
        assertThat(requests[1].bodyText()).doesNotContain("responseSchema")
        assertThat(requests[1].url.encodedPath).endsWith("gemini-flash-latest:generateContent")
    }
}
