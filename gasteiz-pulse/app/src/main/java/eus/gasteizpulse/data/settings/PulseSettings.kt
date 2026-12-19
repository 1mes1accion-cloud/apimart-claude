package eus.gasteizpulse.data.settings

import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.render.SceneStyle
import kotlinx.serialization.Serializable

/** Los cuatro módulos del widget. */
@Serializable
enum class PulseModule(val title: String) {
    WEATHER("Tiempo"),
    TASKS("Tareas"),
    IDEA("Idea del día"),
    STOCKS("Bolsa"),
}

/**
 * Qué se ve en el widget y en qué orden.
 *
 * @property order orden de los módulos (el primero es el protagonista en los tamaños S y M).
 * @property hidden módulos ocultos; siempre queda al menos uno visible.
 * @property mediumCompanion módulo que acompaña al protagonista en el tamaño mediano.
 * @property tasksShown número de tareas pendientes que muestra el widget.
 */
@Serializable
data class WidgetLayout(
    val order: List<PulseModule> = PulseModule.entries.toList(),
    val hidden: Set<PulseModule> = emptySet(),
    val mediumCompanion: PulseModule = PulseModule.STOCKS,
    val tasksShown: Int = 4,
) {
    /** Módulos visibles en el orden elegido. Nunca vacío. */
    val visible: List<PulseModule>
        get() {
            // El orden guardado puede venir de una versión antigua: se completa con los que falten.
            val complete = (order + PulseModule.entries).distinct()
            return complete.filterNot { it in hidden }.ifEmpty { listOf(PulseModule.WEATHER) }
        }

    fun moved(module: PulseModule, delta: Int): WidgetLayout {
        val list = (order + PulseModule.entries).distinct().toMutableList()
        val from = list.indexOf(module)
        val to = (from + delta).coerceIn(0, list.lastIndex)
        if (from == to) return this
        list.removeAt(from)
        list.add(to, module)
        return copy(order = list)
    }

    /** Oculta o muestra un módulo; ignora la petición si dejaría el widget vacío. */
    fun toggled(module: PulseModule): WidgetLayout {
        val newHidden = if (module in hidden) hidden - module else hidden + module
        return if (newHidden.size >= PulseModule.entries.size) this else copy(hidden = newHidden)
    }

    companion object {
        const val MIN_TASKS = 1
        const val MAX_TASKS = 8
    }
}

/** Todas las preferencias de la app, guardadas como JSON en DataStore. */
@Serializable
data class PulseSettings(
    val layout: WidgetLayout = WidgetLayout(),
    /** Orienta las ideas de negocio (catálogo local y Gemini). */
    val ideaProfile: String = DEFAULT_IDEA_PROFILE,
    /** Estilo de la escena del tiempo. */
    val sceneStyle: SceneStyle = SceneStyle.ILLUSTRATED,
    /** Tema y ajustes finos de apariencia del widget. */
    val theme: ThemeSettings = ThemeSettings(),
    /** Lista de tareas que muestra el widget; null = todas. */
    val tasksListId: Long? = null,
) {
    companion object {
        const val DEFAULT_IDEA_PROFILE = "contenido y apps con IA, ciclismo, marketing"
    }
}
