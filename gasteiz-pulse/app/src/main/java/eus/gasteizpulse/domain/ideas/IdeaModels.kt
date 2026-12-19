package eus.gasteizpulse.domain.ideas

import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable
import java.text.Normalizer

/**
 * Una idea de negocio para construir con Claude Code. Los nombres JSON son los del
 * enunciado (los usa el catálogo y se piden a Gemini).
 */
@Serializable
data class BusinessIdea(
    @SerialName("nombre") val name: String,
    @SerialName("problema") val problem: String,
    @SerialName("solucion") val solution: String,
    @SerialName("cliente_ideal") val idealCustomer: String,
    @SerialName("pasos_con_claude_code") val steps: List<String>,
    @SerialName("tiempo_estimado") val estimatedTime: String,
    @SerialName("coste_inicial") val initialCost: String,
    @SerialName("como_monetizar") val monetization: String,
    @SerialName("dificultad") val difficulty: String,
) {
    val level: Difficulty get() = Difficulty.of(difficulty)

    /** Clave estable (nombre normalizado) para no repetir y para saber si está guardada. */
    val key: String get() = IdeaText.slug(name)

    /** Sin espacios sobrantes, sin pasos vacíos y como mucho seis pasos. */
    fun cleaned(): BusinessIdea = copy(
        name = name.trim().trimEnd('.'),
        problem = problem.trim(),
        solution = solution.trim(),
        idealCustomer = idealCustomer.trim(),
        steps = steps.map { it.trim().removePrefix("-").trim() }.filter { it.isNotEmpty() }.take(MAX_STEPS),
        estimatedTime = estimatedTime.trim(),
        initialCost = initialCost.trim(),
        monetization = monetization.trim(),
        difficulty = difficulty.trim(),
    )

    /** Todos los campos rellenos y al menos dos pasos. */
    fun isComplete(): Boolean =
        listOf(name, problem, solution, idealCustomer, estimatedTime, initialCost, monetization, difficulty)
            .all { it.isNotBlank() } && steps.count { it.isNotBlank() } >= 2

    companion object {
        const val MAX_STEPS = 6
    }
}

enum class Difficulty(val label: String) {
    LOW("Baja"),
    MEDIUM("Media"),
    HIGH("Alta");

    companion object {
        /** Admite "baja", "Fácil", "alta", "3/5"…; lo que no entiende es media. */
        fun of(text: String): Difficulty {
            val t = IdeaText.normalize(text)
            return when {
                listOf("baj", "facil", "sencill", "low", "easy").any { it in t } || t.startsWith("1") -> LOW
                listOf("alt", "dific", "complej", "high", "hard").any { it in t } ||
                    t.startsWith("4") || t.startsWith("5") -> HIGH
                else -> MEDIUM
            }
        }
    }
}

/** De dónde sale una idea. */
@Serializable
enum class IdeaSource(val label: String) {
    CATALOG("Catálogo"),
    GEMINI("Gemini"),
}

/** La idea que se enseña ahora mismo. */
@Serializable
data class DailyIdea(
    val idea: BusinessIdea,
    val source: IdeaSource,
    /** Día (ISO) al que pertenece. */
    val day: String,
    val createdAtMillis: Long,
    /** Por qué no salió de Gemini cuando se esperaba (sin red, cupo agotado…). */
    val note: String? = null,
    /** Id en el catálogo, si viene de él. */
    val catalogId: String? = null,
) {
    /** Clave para el historial: el id del catálogo o el nombre normalizado. */
    val historyKey: String get() = catalogId ?: idea.key
}

/** Una idea guardada por el usuario. */
data class SavedIdea(
    val key: String,
    val idea: BusinessIdea,
    val source: IdeaSource,
    val savedAtMillis: Long,
)

/** Entrada del catálogo local (assets/ideas/catalogo.json). */
@Serializable
data class CatalogIdea(
    val id: String,
    @SerialName("etiquetas") val tags: List<String>,
    @SerialName("nombre") val name: String,
    @SerialName("problema") val problem: String,
    @SerialName("solucion") val solution: String,
    @SerialName("cliente_ideal") val idealCustomer: String,
    @SerialName("pasos_con_claude_code") val steps: List<String>,
    @SerialName("tiempo_estimado") val estimatedTime: String,
    @SerialName("coste_inicial") val initialCost: String,
    @SerialName("como_monetizar") val monetization: String,
    @SerialName("dificultad") val difficulty: String,
) {
    fun toIdea() = BusinessIdea(name, problem, solution, idealCustomer, steps, estimatedTime, initialCost, monetization, difficulty)

    /** Texto normalizado para buscar palabras del perfil. */
    val searchText: String by lazy { IdeaText.normalize("$name $problem $solution $idealCustomer") }
}

@Serializable
data class CatalogFile(val version: Int = 1, val ideas: List<CatalogIdea> = emptyList())

/** Utilidades de texto de las ideas. */
object IdeaText {

    /** Minúsculas y sin tildes: "Ciclísmo" → "ciclismo". */
    fun normalize(text: String): String =
        Normalizer.normalize(text.lowercase(), Normalizer.Form.NFD).replace(Regex("\\p{M}+"), "")

    /** "Plan de entrenamiento" → "plan-de-entrenamiento". */
    fun slug(text: String): String = normalize(text).replace(Regex("[^a-z0-9]+"), "-").trim('-')

    /** Texto para compartir la idea. */
    fun shareText(idea: BusinessIdea): String = buildString {
        appendLine("💡 ${idea.name}")
        appendLine()
        appendLine("Problema: ${idea.problem}")
        appendLine("Solución: ${idea.solution}")
        appendLine("Cliente ideal: ${idea.idealCustomer}")
        appendLine()
        appendLine("Pasos con Claude Code:")
        idea.steps.forEachIndexed { i, step -> appendLine("${i + 1}. $step") }
        appendLine()
        appendLine("Tiempo: ${idea.estimatedTime} · Coste: ${idea.initialCost} · Dificultad: ${idea.level.label}")
        append("Cómo monetizar: ${idea.monetization}")
    }

    /** Prompt para arrancar el proyecto en Claude Code. */
    fun claudePrompt(idea: BusinessIdea): String = buildString {
        appendLine("Quiero construir «${idea.name}».")
        appendLine("Problema: ${idea.problem}")
        appendLine("Solución: ${idea.solution}")
        appendLine("Cliente ideal: ${idea.idealCustomer}")
        appendLine("Cómo pienso monetizarlo: ${idea.monetization}")
        appendLine("Plan inicial:")
        idea.steps.forEachIndexed { i, step -> appendLine("${i + 1}. $step") }
        appendLine()
        append(
            "Antes de escribir código, propón la estructura del proyecto, las tecnologías más sencillas " +
                "y baratas para empezar, y el primer paso para tener algo que enseñar a un cliente en pocos días."
        )
    }
}
