package eus.gasteizpulse.data.ideas

import android.content.Context
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.domain.ideas.CatalogFile
import eus.gasteizpulse.domain.ideas.CatalogIdea

/**
 * Catálogo local de ideas (assets/ideas/catalogo.json, unas 150). Funciona sin red
 * y sin claves: es la fuente por defecto y el respaldo cuando Gemini falla.
 */
class IdeaCatalog(private val read: () -> String) {

    val ideas: List<CatalogIdea> by lazy {
        HttpClientFactory.json.decodeFromString(CatalogFile.serializer(), read()).ideas
    }

    fun byId(id: String): CatalogIdea? = ideas.firstOrNull { it.id == id }

    companion object {
        const val ASSET = "ideas/catalogo.json"

        fun fromAssets(context: Context) = IdeaCatalog {
            context.assets.open(ASSET).bufferedReader().use { it.readText() }
        }
    }
}
