package eus.gasteizpulse.testing

import eus.gasteizpulse.data.ideas.IdeaCatalog
import eus.gasteizpulse.domain.ideas.BusinessIdea
import java.io.File

/** Catálogo real (el mismo JSON que va en el APK) e ideas de ejemplo. */
object IdeaFixtures {

    /** Los tests de unidad se ejecutan desde la carpeta del módulo app/. */
    val catalogFile = File("src/main/assets/${IdeaCatalog.ASSET}")

    val catalog: IdeaCatalog by lazy { IdeaCatalog { catalogFile.readText() } }

    fun idea(name: String = "Rutas con viento a favor") = BusinessIdea(
        name = name,
        problem = "Los ciclistas vuelven con el viento de cara.",
        solution = "Una web que elige la hora y el sentido de la ruta.",
        idealCustomer = "Ciclistas de fin de semana.",
        steps = listOf("Lee los GPX.", "Conecta la previsión.", "Puntúa las opciones.", "Publica la web."),
        estimatedTime = "3 fines de semana",
        initialCost = "0–20 €",
        monetization = "3 €/mes.",
        difficulty = "media",
    )

    /** Respuesta de Gemini con la idea en JSON dentro del texto. */
    fun geminiResponse(ideaJson: String): String {
        val escaped = ideaJson.replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", "\\n")
        return """{"candidates":[{"content":{"parts":[{"text":"$escaped"}],"role":"model"},"finishReason":"STOP"}]}"""
    }

    const val IDEA_JSON = """{"nombre":"Bot de quedadas ciclistas","problema":"Organizar la salida del domingo es un caos.","solucion":"Un bot de Telegram que propone ruta y recoge quién viene.","cliente_ideal":"Grupetas y clubes.","pasos_con_claude_code":["Crea el bot.","Conecta la previsión.","Guarda las rutas.","Añade estadísticas."],"tiempo_estimado":"2 fines de semana","coste_inicial":"0 €","como_monetizar":"5 €/mes por club.","dificultad":"baja"}"""
}
