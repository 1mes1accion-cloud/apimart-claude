package eus.gasteizpulse.domain.ideas

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.testing.IdeaFixtures
import org.junit.Test

class IdeaDomainTest {

    private val catalog = IdeaFixtures.catalog.ideas

    @Test
    fun `el catalogo tiene al menos 150 ideas completas y sin repetir`() {
        assertThat(catalog.size).isAtLeast(150)
        assertThat(catalog.map { it.id }.toSet()).hasSize(catalog.size)
        assertThat(catalog.map { it.toIdea().key }.toSet()).hasSize(catalog.size)
        catalog.forEach { entry ->
            val idea = entry.toIdea()
            assertThat(idea.isComplete()).isTrue()
            assertThat(idea.steps.size).isIn(3..6)
            assertThat(entry.difficulty).isIn(listOf("baja", "media", "alta"))
            assertThat(entry.tags).isNotEmpty()
            assertThat(idea.steps.joinToString()).contains("Claude Code")
        }
        // El perfil por defecto tiene donde elegir.
        assertThat(catalog.count { "ciclismo" in it.tags }).isAtLeast(30)
    }

    @Test
    fun `el perfil se convierte en etiquetas y palabras`() {
        val q = ProfileMatcher.query("contenido y apps con IA, ciclismo, marketing")
        assertThat(q.tags).containsExactly("contenido", "apps", "ia", "ciclismo", "marketing")
        assertThat(q.words).isEmpty()

        val other = ProfileMatcher.query("Me gustan los viajes y la fotografía de bicis")
        assertThat(other.tags).containsExactly("turismo", "ciclismo")
        assertThat(other.words).contains("fotogr")
    }

    @Test
    fun `la eleccion respeta el perfil, el dia y el historial`() {
        val profile = "ciclismo"
        val first = IdeaPicker.pick(catalog, profile, emptySet(), seed = 42)
        assertThat(IdeaPicker.pick(catalog, profile, emptySet(), seed = 42)).isEqualTo(first)
        repeat(25) { seed ->
            assertThat(IdeaPicker.pick(catalog, profile, emptySet(), seed.toLong()).tags).contains("ciclismo")
        }
        // Todas las de ciclismo vistas menos una: sale esa.
        val cycling = catalog.filter { "ciclismo" in it.tags }
        val left = cycling.last()
        val seen = cycling.dropLast(1).map { it.id }.toSet()
        assertThat(IdeaPicker.pick(catalog, profile, seen, seed = 7)).isEqualTo(left)
        // Un perfil que no encaja con nada también da una idea, y vistas todas se vuelve a empezar.
        assertThat(IdeaPicker.pick(catalog, "xyzzy", emptySet(), seed = 1)).isNotNull()
        assertThat(IdeaPicker.pick(catalog, profile, catalog.map { it.id }.toSet(), seed = 1)).isNotNull()
    }

    @Test
    fun `dificultad, claves y textos`() {
        assertThat(Difficulty.of("Baja")).isEqualTo(Difficulty.LOW)
        assertThat(Difficulty.of("fácil")).isEqualTo(Difficulty.LOW)
        assertThat(Difficulty.of("ALTA")).isEqualTo(Difficulty.HIGH)
        assertThat(Difficulty.of("4/5")).isEqualTo(Difficulty.HIGH)
        assertThat(Difficulty.of("media")).isEqualTo(Difficulty.MEDIUM)
        assertThat(Difficulty.of("¿?")).isEqualTo(Difficulty.MEDIUM)

        assertThat(IdeaText.slug("Diario de entrenamiento que habla")).isEqualTo("diario-de-entrenamiento-que-habla")
        assertThat(IdeaText.slug("Guía de pintxos · Vitoria")).isEqualTo("guia-de-pintxos-vitoria")

        val idea = IdeaFixtures.idea()
        assertThat(IdeaText.shareText(idea)).contains("4. Publica la web.")
        assertThat(IdeaText.claudePrompt(idea)).startsWith("Quiero construir «Rutas con viento a favor».")

        val messy = idea.copy(name = "  Idea. ", steps = listOf(" - Uno ", "", "Dos", "3", "4", "5", "6", "7"))
        assertThat(messy.cleaned().name).isEqualTo("Idea")
        assertThat(messy.cleaned().steps).hasSize(6)
        assertThat(idea.copy(problem = " ").isComplete()).isFalse()
    }
}
