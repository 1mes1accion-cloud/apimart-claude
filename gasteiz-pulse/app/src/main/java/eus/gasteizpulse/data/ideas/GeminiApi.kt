package eus.gasteizpulse.data.ideas

import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.domain.ideas.BusinessIdea
import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.plugins.ResponseException
import io.ktor.client.request.header
import io.ktor.client.request.post
import io.ktor.client.request.setBody
import io.ktor.client.statement.bodyAsText
import io.ktor.http.ContentType
import io.ktor.http.contentType
import kotlinx.coroutines.CancellationException
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonArray
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.JsonPrimitive
import kotlinx.serialization.json.addJsonObject
import kotlinx.serialization.json.buildJsonObject
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.put
import kotlinx.serialization.json.putJsonArray
import kotlinx.serialization.json.putJsonObject
import java.io.IOException

/** Algo que inventa ideas nuevas (Gemini; en tests, uno falso). */
interface IdeaGenerator {
    val name: String
    suspend fun generate(profile: String, avoid: List<String>): BusinessIdea
}

/** Error explicado para el usuario; el repositorio lo enseña como nota y tira del catálogo. */
class IdeaApiException(message: String, val kind: Kind, cause: Throwable? = null) : Exception(message, cause) {
    enum class Kind { MISSING_KEY, BAD_KEY, REGION, NO_FREE_QUOTA, RATE_LIMIT, MODEL_NOT_FOUND, BAD_REQUEST, BLOCKED, INVALID, OFFLINE, OTHER }
}

@Serializable
data class GeminiResponse(
    val candidates: List<GeminiCandidate> = emptyList(),
    val promptFeedback: GeminiPromptFeedback? = null,
)

@Serializable
data class GeminiCandidate(val content: GeminiContent? = null, val finishReason: String? = null)

@Serializable
data class GeminiContent(val parts: List<GeminiPart> = emptyList())

@Serializable
data class GeminiPart(val text: String? = null, val thought: Boolean? = null)

@Serializable
data class GeminiPromptFeedback(val blockReason: String? = null)

/**
 * Ideas nuevas con la API de Gemini (Google AI Studio), con la clave gratuita del usuario.
 *
 * - La clave va en la cabecera `x-goog-api-key`, nunca en la URL.
 * - Se usan los alias "-latest" de Flash y Flash-Lite: si uno no existe o no tiene cupo
 *   gratuito, se prueba el siguiente.
 * - Se pide JSON con un esquema; si la API rechaza el esquema, se repite sin él.
 * - Nunca se activa ni se necesita facturación: si Google no da cupo gratuito, falla
 *   con un mensaje claro y el widget sigue con el catálogo.
 */
class GeminiApi(
    private val client: HttpClient,
    private val apiKey: suspend () -> String?,
    private val baseUrl: String = "https://generativelanguage.googleapis.com/v1beta",
    private val models: List<String> = DEFAULT_MODELS,
) : IdeaGenerator {

    override val name = "Gemini"

    override suspend fun generate(profile: String, avoid: List<String>): BusinessIdea {
        val key = apiKey() ?: throw IdeaApiException("Falta la clave de Gemini", IdeaApiException.Kind.MISSING_KEY)
        var last: IdeaApiException? = null
        for (model in models) {
            try {
                return try {
                    request(model, key, profile, avoid, structured = true)
                } catch (e: IdeaApiException) {
                    if (e.kind != IdeaApiException.Kind.BAD_REQUEST) throw e
                    request(model, key, profile, avoid, structured = false)
                }
            } catch (e: IdeaApiException) {
                last = e
                // Con estos errores puede que otro modelo sí funcione; con el resto, no.
                if (e.kind !in RETRY_WITH_NEXT_MODEL) throw e
            }
        }
        throw last ?: IdeaApiException("Gemini no respondió", IdeaApiException.Kind.OTHER)
    }

    private suspend fun request(model: String, key: String, profile: String, avoid: List<String>, structured: Boolean): BusinessIdea {
        val response: GeminiResponse = try {
            client.post("$baseUrl/models/$model:generateContent") {
                header("x-goog-api-key", key)
                contentType(ContentType.Application.Json)
                setBody(requestBody(profile, avoid, structured))
            }.body()
        } catch (e: ResponseException) {
            throw mapError(e.response.status.value, runCatching { e.response.bodyAsText() }.getOrDefault(""), model, e)
        } catch (e: CancellationException) {
            throw e
        } catch (e: IOException) {
            throw IdeaApiException("Sin conexión con Gemini", IdeaApiException.Kind.OFFLINE, e)
        }
        return parse(response)
    }

    companion object {
        val DEFAULT_MODELS = listOf("gemini-flash-latest", "gemini-flash-lite-latest")

        private val RETRY_WITH_NEXT_MODEL = setOf(
            IdeaApiException.Kind.MODEL_NOT_FOUND,
            IdeaApiException.Kind.NO_FREE_QUOTA,
            IdeaApiException.Kind.RATE_LIMIT,
            IdeaApiException.Kind.INVALID,
            IdeaApiException.Kind.BAD_REQUEST,
        )

        private val FIELDS = listOf(
            "nombre", "problema", "solucion", "cliente_ideal", "pasos_con_claude_code",
            "tiempo_estimado", "coste_inicial", "como_monetizar", "dificultad",
        )

        fun prompt(profile: String, avoid: List<String>): String = buildString {
            appendLine("Eres un consultor de negocio para una persona que programa sola con Claude Code, el asistente de programación de Anthropic.")
            appendLine("Propón UNA idea de negocio pequeña y concreta que pueda construir en pocas semanas, gastando poco dinero.")
            appendLine("Perfil e intereses: ${profile.ifBlank { "sin especificar" }}.")
            if (avoid.isNotEmpty()) appendLine("No repitas ni hagas variantes de estas ideas: ${avoid.joinToString("; ")}.")
            appendLine("Responde solo con un objeto JSON en castellano con estos campos:")
            appendLine("- nombre: nombre corto y con gancho, de 6 palabras como mucho")
            appendLine("- problema: el problema concreto que resuelve, en 1 o 2 frases")
            appendLine("- solucion: qué se construye, en 1 o 2 frases")
            appendLine("- cliente_ideal: quién paga")
            appendLine("- pasos_con_claude_code: lista de 4 pasos; cada uno empieza por un verbo y dice qué pedirle a Claude Code")
            appendLine("- tiempo_estimado: por ejemplo \"3 fines de semana\"")
            appendLine("- coste_inicial: en euros, por ejemplo \"0–30 €\"")
            appendLine("- como_monetizar: modelo de ingresos con un precio orientativo")
            append("- dificultad: \"baja\", \"media\" o \"alta\"")
        }

        fun requestBody(profile: String, avoid: List<String>, structured: Boolean): JsonObject = buildJsonObject {
            putJsonArray("contents") {
                addJsonObject {
                    put("role", "user")
                    putJsonArray("parts") { addJsonObject { put("text", prompt(profile, avoid)) } }
                }
            }
            putJsonObject("generationConfig") {
                put("temperature", 1.0)
                put("responseMimeType", "application/json")
                if (structured) {
                    putJsonObject("responseSchema") {
                        put("type", "OBJECT")
                        putJsonObject("properties") {
                            FIELDS.forEach { field ->
                                putJsonObject(field) {
                                    if (field == "pasos_con_claude_code") {
                                        put("type", "ARRAY")
                                        putJsonObject("items") { put("type", "STRING") }
                                    } else {
                                        put("type", "STRING")
                                    }
                                }
                            }
                        }
                        putJsonArray("required") { FIELDS.forEach { add(JsonPrimitive(it)) } }
                        putJsonArray("propertyOrdering") { FIELDS.forEach { add(JsonPrimitive(it)) } }
                    }
                }
            }
        }

        fun parse(response: GeminiResponse): BusinessIdea {
            response.promptFeedback?.blockReason?.let {
                throw IdeaApiException("Gemini bloqueó la petición ($it)", IdeaApiException.Kind.BLOCKED)
            }
            val text = response.candidates.firstOrNull()?.content?.parts
                ?.filter { it.thought != true }
                ?.mapNotNull { it.text }
                ?.joinToString("")
                .orEmpty()
            if (text.isBlank()) throw IdeaApiException("Gemini no devolvió ninguna idea", IdeaApiException.Kind.INVALID)
            return parseIdea(text)
        }

        /** Lee la idea del texto de Gemini, aunque venga entre ``` o con los pasos en un solo texto. */
        fun parseIdea(text: String): BusinessIdea {
            val body = text.trim().removePrefix("```json").removePrefix("```").removeSuffix("```").trim()
                .let { raw -> raw.substring(raw.indexOf('{').coerceAtLeast(0), raw.lastIndexOf('}') + 1) }
            val obj = runCatching { HttpClientFactory.json.parseToJsonElement(body).jsonObject }.getOrNull()
                ?: throw IdeaApiException("Gemini devolvió un JSON ilegible", IdeaApiException.Kind.INVALID)

            fun field(name: String) = (obj[name] as? JsonPrimitive)?.contentOrNull.orEmpty()
            val steps = when (val raw = obj["pasos_con_claude_code"]) {
                is JsonArray -> raw.mapNotNull { (it as? JsonPrimitive)?.contentOrNull }
                is JsonPrimitive -> raw.contentOrNull.orEmpty().split('\n').map { it.trim().replace(Regex("^\\d+[.)]\\s*"), "") }
                else -> emptyList()
            }
            val idea = BusinessIdea(
                name = field("nombre"),
                problem = field("problema"),
                solution = field("solucion"),
                idealCustomer = field("cliente_ideal"),
                steps = steps,
                estimatedTime = field("tiempo_estimado"),
                initialCost = field("coste_inicial"),
                monetization = field("como_monetizar"),
                difficulty = field("dificultad"),
            ).cleaned()
            if (!idea.isComplete()) throw IdeaApiException("Gemini devolvió una idea incompleta", IdeaApiException.Kind.INVALID)
            return idea
        }

        /** Traduce los errores de la API a mensajes en castellano. */
        fun mapError(status: Int, body: String, model: String, cause: Throwable? = null): IdeaApiException {
            val text = body.lowercase()
            fun error(message: String, kind: IdeaApiException.Kind) = IdeaApiException(message, kind, cause)
            return when {
                "api_key_invalid" in text || "api key not valid" in text || "api key expired" in text ->
                    error("La clave de Gemini no es válida", IdeaApiException.Kind.BAD_KEY)
                "location is not supported" in text || "not available in your country" in text ||
                    ("free tier" in text && "region" in text) ->
                    error("Gemini no ofrece su API gratuita en tu región", IdeaApiException.Kind.REGION)
                status == 429 && "limit: 0" in text ->
                    error("Tu clave de Gemini no tiene cupo gratuito para $model", IdeaApiException.Kind.NO_FREE_QUOTA)
                status == 429 -> error("Gemini: cupo gratuito agotado por ahora", IdeaApiException.Kind.RATE_LIMIT)
                status == 404 -> error("Gemini: el modelo $model no está disponible", IdeaApiException.Kind.MODEL_NOT_FOUND)
                status == 403 -> error("La clave de Gemini no tiene permiso para usar la API", IdeaApiException.Kind.BAD_KEY)
                status == 400 -> error("Gemini rechazó la petición", IdeaApiException.Kind.BAD_REQUEST)
                else -> error("Gemini no responde ahora (error $status)", IdeaApiException.Kind.OTHER)
            }
        }
    }
}
