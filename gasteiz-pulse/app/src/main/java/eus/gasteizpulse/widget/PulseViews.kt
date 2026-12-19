package eus.gasteizpulse.widget

import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.data.settings.WidgetLayout

/** Los tres tamaños que distingue el widget (SizeMode.Responsive). */
enum class SizeClass { SMALL, MEDIUM, LARGE }

/** Puntos de corte en dp: 2 celdas ≈ 110 dp, 4 celdas ≈ 250 dp. */
object SizeBreakpoints {
    const val SMALL_W = 110f
    const val SMALL_H = 110f
    const val WIDE_W = 250f
    const val TALL_H = 250f

    fun classify(widthDp: Float, heightDp: Float): SizeClass = when {
        widthDp >= WIDE_W && heightDp >= TALL_H -> SizeClass.LARGE
        widthDp >= WIDE_W -> SizeClass.MEDIUM
        else -> SizeClass.SMALL
    }
}

/**
 * Una "vista" del widget. Tocar la cabecera pasa a la siguiente vista de la lista
 * que corresponde al tamaño actual.
 */
sealed interface PulseView {
    /** Pequeño: escena del tiempo a toda superficie. */
    data object WeatherScene : PulseView

    /** Pequeño: cinta de 12 horas (curva de temperatura + gotas). */
    data object WeatherRibbon : PulseView

    /** Un solo módulo ocupando todo el widget. */
    data class Single(val module: PulseModule) : PulseView

    /** Mediano: el protagonista a la izquierda y un acompañante a la derecha. */
    data class Duo(val primary: PulseModule, val secondary: PulseModule) : PulseView

    /** Grande: todos los módulos visibles en el orden elegido. */
    data class Panel(val modules: List<PulseModule>) : PulseView

    /** Grande: un módulo ampliado. */
    data class Focus(val module: PulseModule) : PulseView
}

/** Calcula las vistas disponibles para un tamaño a partir de los ajustes. Función pura. */
object PulseViews {

    fun forSize(size: SizeClass, layout: WidgetLayout): List<PulseView> {
        val visible = layout.visible
        return when (size) {
            SizeClass.SMALL ->
                if (PulseModule.WEATHER in visible) {
                    listOf(PulseView.WeatherScene, PulseView.WeatherRibbon)
                } else {
                    visible.map { PulseView.Single(it) }
                }

            SizeClass.MEDIUM -> {
                val primary = visible.first()
                val companions = visible.drop(1)
                if (companions.isEmpty()) {
                    listOf(PulseView.Single(primary))
                } else {
                    // Empieza por el acompañante elegido en ajustes y sigue el orden.
                    val start = companions.indexOf(layout.mediumCompanion).coerceAtLeast(0)
                    (companions.drop(start) + companions.take(start)).map { PulseView.Duo(primary, it) }
                }
            }

            SizeClass.LARGE ->
                if (visible.size == 1) {
                    listOf(PulseView.Focus(visible.first()))
                } else {
                    listOf(PulseView.Panel(visible)) + visible.map { PulseView.Focus(it) }
                }
        }
    }

    /** Vista que toca mostrar para un contador de toques (nunca falla por índice). */
    fun select(size: SizeClass, layout: WidgetLayout, tapCount: Int): Pair<PulseView, Int> {
        val views = forSize(size, layout)
        val index = Math.floorMod(tapCount, views.size)
        return views[index] to index
    }
}
