package eus.gasteizpulse.data.settings

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.core.net.HttpClientFactory
import org.junit.Test

class WidgetLayoutTest {

    @Test
    fun `mover respeta los limites`() {
        val layout = WidgetLayout()
        assertThat(layout.moved(PulseModule.WEATHER, -1)).isEqualTo(layout)
        assertThat(layout.moved(PulseModule.TASKS, -1).order.first()).isEqualTo(PulseModule.TASKS)
        assertThat(layout.moved(PulseModule.WEATHER, 10).order.last()).isEqualTo(PulseModule.WEATHER)
    }

    @Test
    fun `no deja ocultar todos los modulos`() {
        var layout = WidgetLayout()
        PulseModule.entries.forEach { layout = layout.toggled(it) }
        assertThat(layout.visible).hasSize(1)
        assertThat(layout.hidden).hasSize(3)
    }

    @Test
    fun `un orden antiguo incompleto se completa`() {
        val layout = WidgetLayout(order = listOf(PulseModule.STOCKS))
        assertThat(layout.visible.first()).isEqualTo(PulseModule.STOCKS)
        assertThat(layout.visible).containsExactlyElementsIn(PulseModule.entries)
    }

    @Test
    fun `los ajustes se leen con campos desconocidos y faltantes`() {
        val json = """{"layout":{"hidden":["IDEA"],"futuro":42},"otro":"x"}"""
        val settings = HttpClientFactory.json.decodeFromString(PulseSettings.serializer(), json)
        assertThat(settings.layout.hidden).containsExactly(PulseModule.IDEA)
        assertThat(settings.layout.tasksShown).isEqualTo(4)
        assertThat(settings.ideaProfile).isEqualTo(PulseSettings.DEFAULT_IDEA_PROFILE)
    }

    @Test
    fun `ida y vuelta por JSON`() {
        val original = PulseSettings(
            layout = WidgetLayout(order = PulseModule.entries.reversed(), tasksShown = 6, mediumCompanion = PulseModule.TASKS),
            ideaProfile = "ciclismo",
        )
        val json = HttpClientFactory.json.encodeToString(PulseSettings.serializer(), original)
        assertThat(HttpClientFactory.json.decodeFromString(PulseSettings.serializer(), json)).isEqualTo(original)
    }
}
