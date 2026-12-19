package eus.gasteizpulse.testing

import eus.gasteizpulse.AppContainer
import eus.gasteizpulse.core.security.AesGcmCipher
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.data.settings.PulseModule
import java.time.Clock
import java.time.ZoneId

/**
 * Datos de ejemplo para las vistas previas: un día de mercado abierto con tiempo, tareas, bolsa e idea,
 * como lo vería alguien con el widget ya en marcha. Solo para pruebas y capturas.
 */
object PreviewSeed {

    suspend fun seed(container: AppContainer, mediumCompanion: PulseModule = PulseModule.TASKS) {
        container.clock = Clock.fixed(StockFixtures.OPEN_NOW, ZoneId.of("Europe/Madrid"))
        container.secretCipher = AesGcmCipher { StockFixtures.testKey }
        container.secretStore.set(ApiSecret.FINNHUB, "demo")
        container.stocksRepository.save(StockFixtures.cache())
        container.weatherRepository.save(Fixtures.weatherSnapshot())
        container.refreshStatusStore.markFinished(container.clock.instant(), success = true)
        TaskFixtures.seed(container.taskRepository)
        container.ideaRepository.ensureIdea(container.clock.instant())
        container.settingsRepository.updateLayout { it.copy(mediumCompanion = mediumCompanion) }
    }
}
