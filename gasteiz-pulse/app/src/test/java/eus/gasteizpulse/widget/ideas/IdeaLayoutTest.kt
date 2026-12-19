package eus.gasteizpulse.widget.ideas

import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.testing.IdeaFixtures
import org.junit.Test

/** Reparto del alto en la tarjeta de ideas del widget. */
class IdeaLayoutTest {

    private val idea = IdeaFixtures.catalog.byId("comparador-de-hipotecas-explicado")!!.toIdea()

    @Test
    fun `estimacion de lineas segun ancho y tamano de letra`() {
        assertThat(estimatedLines("", 11f, 300f)).isEqualTo(1)
        assertThat(estimatedLines("a".repeat(40), 11f, 300f)).isEqualTo(1)
        assertThat(estimatedLines("a".repeat(120), 11f, 300f)).isEqualTo(3)
        assertThat(estimatedLines("a".repeat(40), 13f, 130f)).isEqualTo(3)
        assertThat(estimatedLines("a".repeat(70), 11f, 300f)).isEqualTo(2)
    }

    @Test
    fun `la tarjeta grande ensena casi todo y la pequena solo lo basico`() {
        val large = planIdea(DpSize(330.dp, 332.dp), wide = true, idea = idea).sections
        assertThat(large.map { it.section }).containsAtLeast(
            IdeaSection.META, IdeaSection.PROBLEM, IdeaSection.SOLUTION, IdeaSection.STEPS, IdeaSection.MONETIZATION,
        ).inOrder()
        assertThat(large.first { it.section == IdeaSection.STEPS }.lines).isEqualTo(4)

        val small = planIdea(DpSize(150.dp, 132.dp), wide = false, idea = idea).sections
        assertThat(small.map { it.section }).containsExactly(IdeaSection.META)

        assertThat(planIdea(DpSize(161.dp, 100.dp), wide = false, idea = idea).sections).isEmpty()
        assertThat(planIdea(DpSize(330.dp, 332.dp), wide = true, idea = null).sections).isEmpty()
    }

    @Test
    fun `no se salta secciones importantes para ensenar otras menores`() {
        for (height in 120..420 step 6) {
            val sections = planIdea(DpSize(330.dp, height.dp), wide = true, idea = idea).sections.map { it.section }
            // Siempre un prefijo del orden de prioridad.
            assertThat(sections).isEqualTo(IdeaSection.entries.take(sections.size))
        }
    }

    @Test
    fun `con letra grande del sistema caben menos secciones`() {
        val size = DpSize(330.dp, 332.dp)
        val normal = planIdea(size, wide = true, idea = idea).sections
        val big = planIdea(size, wide = true, idea = idea, fontScale = 1.5f).sections
        val lines = { plan: List<PlannedSection> -> plan.sumOf { it.lines } }
        assertThat(lines(big)).isLessThan(lines(normal))
        assertThat(big.map { it.section }).contains(IdeaSection.PROBLEM)
    }

    @Test
    fun `si el nombre no cabe se recorta en vez de pisar los botones`() {
        val card = DpSize(165.dp, 100.dp)
        val roomy = planIdea(card, wide = false, idea = idea, insetV = 8f)
        // Con mucho aire interior (densidad espaciosa y aros gruesos) quedan menos líneas para el nombre.
        val tight = planIdea(card, wide = false, idea = idea, insetV = 22f)
        assertThat(tight.titleLines).isAtLeast(1)
        assertThat(tight.titleLines).isAtMost(roomy.titleLines)
        assertThat(tight.sections).isEmpty()
    }

    @Test
    fun `una tipografia monoespaciada ocupa mas lineas`() {
        val card = DpSize(165.dp, 300.dp)
        val sans = planIdea(card, wide = false, idea = idea, charEm = 0.52f)
        val mono = planIdea(card, wide = false, idea = idea, charEm = 0.62f)
        assertThat(mono.titleLines).isAtLeast(sans.titleLines)
        assertThat(estimatedLines("a".repeat(50), 13f, 135f, 0.62f)).isGreaterThan(estimatedLines("a".repeat(50), 13f, 135f, 0.52f))
    }
}
