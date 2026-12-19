package eus.gasteizpulse.data.ideas

import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.PulseDatabase
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.domain.ideas.BusinessIdea
import eus.gasteizpulse.domain.ideas.IdeaSource
import eus.gasteizpulse.testing.IdeaFixtures
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.TestScope
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.runTest
import org.junit.After
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import java.time.Instant
import java.time.LocalDateTime
import java.time.ZoneId

@RunWith(RobolectricTestRunner::class)
class IdeaRepositoryTest {

    @get:Rule
    val folder = TemporaryFolder()

    private val madrid = ZoneId.of("Europe/Madrid")
    private fun at(day: Int, hour: Int, minute: Int = 0): Instant =
        LocalDateTime.of(2026, 12, day, hour, minute).atZone(madrid).toInstant()

    /** Gemini de mentira: devuelve ideas numeradas o lanza el error que se le diga. */
    private class FakeGemini : IdeaGenerator {
        override val name = "fake"
        var error: IdeaApiException? = null
        val calls = mutableListOf<Pair<String, List<String>>>()
        override suspend fun generate(profile: String, avoid: List<String>): BusinessIdea {
            calls += profile to avoid
            error?.let { throw it }
            return IdeaFixtures.idea("Idea de Gemini ${calls.size}")
        }
    }

    private val db = PulseDatabase.inMemory(ApplicationProvider.getApplicationContext())
    private val gemini = FakeGemini()
    private var hasKey = false
    private var changes = 0

    @After
    fun tearDown() = db.close()

    private fun TestScope.repo() = IdeaRepository(
        catalog = IdeaFixtures.catalog,
        generator = gemini,
        store = eus.gasteizpulse.data.jsonDataStore(IdeaState.serializer(), IdeaState(), { folder.root.resolve("ideas.json") }, backgroundScope),
        dao = db.savedIdeaDao(),
        profile = { "contenido y apps con IA, ciclismo, marketing" },
        hasGeminiKey = { hasKey },
        zone = madrid,
        onChanged = { changes++ },
    )

    @Test
    fun `la primera idea sale del catalogo al momento y sin avisar`() = runTest(UnconfinedTestDispatcher()) {
        val repo = repo()
        hasKey = true
        repo.ensureIdea(at(18, 6))
        val current = repo.state.first().current!!
        assertThat(current.source).isEqualTo(IdeaSource.CATALOG)
        assertThat(current.day).isEqualTo("2026-12-18")
        assertThat(gemini.calls).isEmpty()
        assertThat(changes).isEqualTo(0)
        // ensureIdea no la cambia si ya hay una.
        repo.ensureIdea(at(18, 7))
        assertThat(repo.state.first().current).isEqualTo(current)
    }

    @Test
    fun `una idea nueva cada dia a las 8`() = runTest(UnconfinedTestDispatcher()) {
        val repo = repo()
        repo.ensureIdea(at(18, 9))
        val yesterday = repo.state.first().current!!
        assertThat(repo.refreshIfDue(at(18, 23), online = true)).isEqualTo(SourceOutcome.Skipped)
        assertThat(repo.refreshIfDue(at(19, 7, 59), online = true)).isEqualTo(SourceOutcome.Skipped)
        assertThat(repo.refreshIfDue(at(19, 8, 0), online = true)).isEqualTo(SourceOutcome.Updated)
        val today = repo.state.first().current!!
        assertThat(today.day).isEqualTo("2026-12-19")
        assertThat(today.idea.name).isNotEqualTo(yesterday.idea.name)
        assertThat(repo.refreshIfDue(at(19, 8, 15), online = true)).isEqualTo(SourceOutcome.Skipped)
        assertThat(changes).isEqualTo(1)
    }

    @Test
    fun `con clave usa Gemini y si falla tira del catalogo con una nota`() = runTest(UnconfinedTestDispatcher()) {
        hasKey = true
        val repo = repo()
        val first = repo.next(at(19, 9), online = true)
        assertThat(first.source).isEqualTo(IdeaSource.GEMINI)
        assertThat(gemini.calls.single().first).isEqualTo("contenido y apps con IA, ciclismo, marketing")

        repo.next(at(19, 10), online = true)
        // Se le pide que no repita las anteriores.
        assertThat(gemini.calls.last().second).contains(first.idea.name)

        gemini.error = IdeaApiException("Gemini: cupo gratuito agotado por ahora", IdeaApiException.Kind.RATE_LIMIT)
        val fallback = repo.next(at(19, 11), online = true)
        assertThat(fallback.source).isEqualTo(IdeaSource.CATALOG)
        assertThat(fallback.note).isEqualTo("Gemini: cupo gratuito agotado por ahora. Idea del catálogo.")

        val offline = repo.next(at(19, 12), online = false)
        assertThat(offline.note).isEqualTo("Sin conexión: idea del catálogo")
        assertThat(gemini.calls).hasSize(3)
    }

    @Test
    fun `otra idea no repite y quita el aviso de pendiente`() = runTest(UnconfinedTestDispatcher()) {
        val repo = repo()
        val now = at(19, 9)
        repo.markPending(now)
        assertThat(repo.state.first().isPending(now)).isTrue()
        assertThat(repo.state.first().isPending(at(19, 9, 3))).isFalse() // caducado

        val names = (0 until 40).map { repo.next(now.plusSeconds(it.toLong()), online = true).idea.name }
        assertThat(names.toSet()).hasSize(40)
        assertThat(repo.state.first().pendingSinceMillis).isNull()
        assertThat(repo.state.first().history).hasSize(40)
    }

    @Test
    fun `guardar, quitar, borrar y deshacer`() = runTest(UnconfinedTestDispatcher()) {
        val repo = repo()
        val daily = repo.next(at(19, 9), online = false)
        assertThat(repo.toggleSaved(daily, at(19, 9, 1))).isTrue()
        assertThat(repo.savedKeys.first()).containsExactly(daily.idea.key)
        val saved = repo.saved.first().single()
        assertThat(saved.idea).isEqualTo(daily.idea)

        assertThat(repo.toggleSaved(daily, at(19, 9, 2))).isFalse()
        assertThat(repo.saved.first()).isEmpty()

        repo.toggleSaved(daily, at(19, 9, 3))
        val deleted = repo.delete(daily.idea.key)!!
        assertThat(repo.saved.first()).isEmpty()
        repo.restore(deleted)
        assertThat(repo.saved.first().single().savedAtMillis).isEqualTo(at(19, 9, 3).toEpochMilli())
    }
}
