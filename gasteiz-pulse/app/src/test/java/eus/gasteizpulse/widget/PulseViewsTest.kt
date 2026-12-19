package eus.gasteizpulse.widget

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.settings.PulseModule.IDEA
import eus.gasteizpulse.data.settings.PulseModule.STOCKS
import eus.gasteizpulse.data.settings.PulseModule.TASKS
import eus.gasteizpulse.data.settings.PulseModule.WEATHER
import eus.gasteizpulse.data.settings.WidgetLayout
import org.junit.Test

class PulseViewsTest {

    private val default = WidgetLayout()

    @Test
    fun `clasifica los tamanos por celdas`() {
        assertThat(SizeBreakpoints.classify(110f, 110f)).isEqualTo(SizeClass.SMALL)
        assertThat(SizeBreakpoints.classify(180f, 300f)).isEqualTo(SizeClass.SMALL)
        assertThat(SizeBreakpoints.classify(250f, 110f)).isEqualTo(SizeClass.MEDIUM)
        assertThat(SizeBreakpoints.classify(320f, 180f)).isEqualTo(SizeClass.MEDIUM)
        assertThat(SizeBreakpoints.classify(250f, 250f)).isEqualTo(SizeClass.LARGE)
    }

    @Test
    fun `pequeno alterna escena y cinta`() {
        assertThat(PulseViews.forSize(SizeClass.SMALL, default))
            .containsExactly(PulseView.WeatherScene, PulseView.WeatherRibbon).inOrder()
    }

    @Test
    fun `pequeno sin tiempo muestra los modulos visibles`() {
        val layout = default.copy(hidden = setOf(WEATHER, STOCKS))
        assertThat(PulseViews.forSize(SizeClass.SMALL, layout))
            .containsExactly(PulseView.Single(TASKS), PulseView.Single(IDEA)).inOrder()
    }

    @Test
    fun `mediano empieza por el acompanante elegido y rota en orden`() {
        val views = PulseViews.forSize(SizeClass.MEDIUM, default.copy(mediumCompanion = STOCKS))
        assertThat(views).containsExactly(
            PulseView.Duo(WEATHER, STOCKS),
            PulseView.Duo(WEATHER, TASKS),
            PulseView.Duo(WEATHER, IDEA),
        ).inOrder()
    }

    @Test
    fun `mediano con acompanante oculto empieza por el primero visible`() {
        val layout = default.copy(mediumCompanion = STOCKS, hidden = setOf(STOCKS))
        assertThat(PulseViews.forSize(SizeClass.MEDIUM, layout).first()).isEqualTo(PulseView.Duo(WEATHER, TASKS))
    }

    @Test
    fun `grande muestra panel y luego cada modulo ampliado`() {
        val layout = default.copy(order = listOf(TASKS, WEATHER, STOCKS, IDEA), hidden = setOf(IDEA))
        assertThat(PulseViews.forSize(SizeClass.LARGE, layout)).containsExactly(
            PulseView.Panel(listOf(TASKS, WEATHER, STOCKS)),
            PulseView.Focus(TASKS),
            PulseView.Focus(WEATHER),
            PulseView.Focus(STOCKS),
        ).inOrder()
    }

    @Test
    fun `el contador de toques nunca se sale de la lista`() {
        val (view, index) = PulseViews.select(SizeClass.SMALL, default, tapCount = 5)
        assertThat(index).isEqualTo(1)
        assertThat(view).isEqualTo(PulseView.WeatherRibbon)
        assertThat(PulseViews.select(SizeClass.SMALL, default, tapCount = -1).second).isEqualTo(1)
    }
}
