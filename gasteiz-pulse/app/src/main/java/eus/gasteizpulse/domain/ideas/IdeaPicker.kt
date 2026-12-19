package eus.gasteizpulse.domain.ideas

import kotlin.random.Random

/** Lo que se busca en el catálogo a partir del perfil escrito por el usuario. */
data class ProfileQuery(
    /** Etiquetas del catálogo que encajan ("ciclismo", "ia"…). */
    val tags: Set<String>,
    /** Palabras sueltas sin etiqueta, que se buscan en el texto de la idea. */
    val words: Set<String>,
)

/** Convierte el perfil libre ("contenido y apps con IA, ciclismo, marketing") en una búsqueda. */
object ProfileMatcher {

    /** Palabra (normalizada) → etiqueta del catálogo. */
    private val synonyms: Map<String, String> = buildMap {
        fun tag(tag: String, vararg words: String) = words.forEach { put(it, tag) }
        tag("ia", "ia", "ai", "inteligencia", "artificial", "gpt", "llm", "llms", "claude", "gemini", "chatgpt", "agentes")
        tag("contenido", "contenido", "contenidos", "creador", "creadores", "creadora", "youtube", "youtuber", "instagram", "tiktok", "blog", "divulgacion", "redes")
        tag("apps", "app", "apps", "aplicacion", "aplicaciones", "movil", "moviles", "web", "webs", "saas", "software", "programacion", "desarrollo")
        tag("ciclismo", "ciclismo", "bici", "bicis", "bicicleta", "bicicletas", "ciclista", "ciclistas", "mtb", "gravel", "cicloturismo", "carretera")
        tag("marketing", "marketing", "publicidad", "seo", "anuncios", "ventas", "growth", "branding", "marca")
        tag("deporte", "deporte", "deportes", "running", "correr", "fitness", "entrenamiento", "triatlon", "futbol", "padel", "montana")
        tag("local", "local", "barrio", "vitoria", "gasteiz", "alava", "euskadi", "comercio", "comercios", "hosteleria")
        tag("b2b", "b2b", "empresas", "pymes", "pyme", "negocios", "consultoria", "servicios")
        tag("educacion", "educacion", "formacion", "cursos", "curso", "ensenanza", "profesores", "oposiciones", "idiomas", "euskera")
        tag("productividad", "productividad", "organizacion", "tareas", "habitos")
        tag("ecommerce", "ecommerce", "tienda", "tiendas", "comercio-electronico", "amazon", "shopify")
        tag("automatizacion", "automatizacion", "automatizaciones", "bots", "bot", "no-code")
        tag("comunidad", "comunidad", "comunidades", "clubes", "club", "asociaciones")
        tag("datos", "datos", "data", "analitica", "estadisticas")
        tag("turismo", "turismo", "viajes", "viajar", "turistas", "rutas")
        tag("salud", "salud", "nutricion", "bienestar", "sueno", "alimentacion")
        tag("finanzas", "finanzas", "dinero", "ahorro", "inversion", "bolsa", "fintech")
        tag("video", "video", "videos", "reels", "shorts")
        tag("audio", "audio", "podcast", "podcasts", "voz")
        tag("newsletter", "newsletter", "newsletters", "boletin", "email")
    }

    private val stopwords = setOf(
        "y", "e", "o", "u", "de", "del", "la", "las", "el", "los", "con", "para", "por", "en", "a", "al",
        "un", "una", "unos", "unas", "mi", "mis", "tu", "tus", "su", "sus", "que", "sobre", "como", "me",
        "gusta", "gustan", "temas", "tema", "sector", "sectores", "todo", "cosas", "and", "the",
    )

    fun query(profile: String): ProfileQuery {
        val words = IdeaText.normalize(profile)
            .split(Regex("[^a-z0-9-]+"))
            .filter { it.isNotBlank() && it !in stopwords }
        val tags = words.mapNotNull { synonyms[it] }.toSet()
        // Las palabras sin etiqueta se buscan por su raíz (para "ciclistas" vale "ciclist").
        val loose = words.filter { it !in synonyms && it.length >= 4 }.map { it.take(6) }.toSet()
        return ProfileQuery(tags, loose)
    }

    /** Tres puntos por etiqueta que encaja y uno por palabra encontrada en el texto. */
    fun score(idea: CatalogIdea, query: ProfileQuery): Int =
        3 * idea.tags.count { it in query.tags } + query.words.count { it in idea.searchText }
}

/** Elige una idea del catálogo para el perfil, sin repetir las recientes. */
object IdeaPicker {

    /**
     * Elige al azar (con [seed], así el mismo día da la misma idea), con más peso
     * para las que más encajan con el perfil. Si no encaja ninguna, vale cualquiera.
     * Si ya se han enseñado todas, se vuelve a empezar.
     */
    fun pick(catalog: List<CatalogIdea>, profile: String, exclude: Set<String>, seed: Long): CatalogIdea {
        require(catalog.isNotEmpty()) { "Catálogo vacío" }
        val query = ProfileMatcher.query(profile)
        val scored = catalog.map { it to ProfileMatcher.score(it, query) }
        val fresh = scored.filter { it.first.id !in exclude }.ifEmpty { scored }
        val matching = fresh.filter { it.second > 0 }
        val pool = matching.ifEmpty { fresh.map { it.first to 1 } }
        // Peso = puntuación al cuadrado: las que encajan en varias cosas salen mucho más.
        val weights = pool.map { (_, score) -> score.toLong() * score }
        var ticket = Random(seed).nextLong(weights.sum())
        pool.forEachIndexed { i, (idea, _) ->
            ticket -= weights[i]
            if (ticket < 0) return idea
        }
        return pool.last().first
    }
}
