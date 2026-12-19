package eus.gasteizpulse.work

import android.content.Context
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.ExistingWorkPolicy
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.OutOfQuotaPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.data.ideas.IdeaRepository
import java.time.Duration
import java.time.Instant
import java.time.ZoneId
import java.util.concurrent.TimeUnit

/**
 * Programa el único trabajo periódico del widget.
 *
 * Se respeta el mínimo de WorkManager (15 min) y todas las fuentes se agrupan
 * en una sola ejecución: el worker decide qué toca refrescar en cada pasada.
 */
object RefreshScheduler {

    private const val PERIODIC = "pulse_refresh_periodic"
    private const val NOW = "pulse_refresh_now"
    private const val IDEA_DAILY = "pulse_idea_daily"
    private const val IDEA_NEXT = "pulse_idea_next"

    /**
     * Idempotente: si ya está programado, conserva su calendario y solo actualiza la
     * definición. Sin restricción de red a propósito: aunque no haya conexión, el cielo
     * de la escena (sol, luna, hora) debe redibujarse cada 15 minutos. El worker solo
     * llama a la red si la hay.
     */
    fun schedulePeriodic(context: Context) {
        val request = PeriodicWorkRequestBuilder<PulseRefreshWorker>(15, TimeUnit.MINUTES).build()
        WorkManager.getInstance(context)
            .enqueueUniquePeriodicWork(PERIODIC, ExistingPeriodicWorkPolicy.UPDATE, request)
        val container = context.appContainer
        scheduleDailyIdea(context, container.clock.instant(), container.zone)
    }

    /**
     * Pasada extra a las 8:00 para que la idea del día llegue en punto (el trabajo
     * periódico, cada 15 min, también la crearía, pero hasta 15 min tarde).
     * KEEP: si ya hay una programada, se respeta. La siguiente la programa la
     * pasada periódica posterior.
     */
    fun scheduleDailyIdea(context: Context, now: Instant, zone: ZoneId) {
        val request = OneTimeWorkRequestBuilder<PulseRefreshWorker>()
            .setInitialDelay(delayUntilNextIdea(now, zone).toMillis(), TimeUnit.MILLISECONDS)
            .build()
        WorkManager.getInstance(context).enqueueUniqueWork(IDEA_DAILY, ExistingWorkPolicy.KEEP, request)
    }

    /** Tiempo hasta las próximas 8:00 (más un minuto de margen). */
    fun delayUntilNextIdea(now: Instant, zone: ZoneId): Duration {
        val local = now.atZone(zone)
        var next = local.toLocalDate().atTime(IdeaRepository.DAILY_TIME).atZone(zone)
        if (!next.isAfter(local)) next = next.plusDays(1)
        return Duration.between(local, next).plusMinutes(1)
    }

    /** "Otra idea" con Gemini: la llamada a la red va en un worker, no en el toque del widget. */
    fun nextIdea(context: Context) {
        val request = OneTimeWorkRequestBuilder<PulseRefreshWorker>()
            .setExpedited(OutOfQuotaPolicy.RUN_AS_NON_EXPEDITED_WORK_REQUEST)
            .setInputData(PulseRefreshWorker.nextIdeaInput())
            .build()
        WorkManager.getInstance(context).enqueueUniqueWork(IDEA_NEXT, ExistingWorkPolicy.KEEP, request)
    }

    /**
     * Refresco manual (botón ⟳): fuerza todas las fuentes, sin esperar a su turno.
     * Sin restricción de red: si no hay conexión, el widget lo dice al momento.
     */
    fun refreshNow(context: Context) {
        val request = OneTimeWorkRequestBuilder<PulseRefreshWorker>()
            .setExpedited(OutOfQuotaPolicy.RUN_AS_NON_EXPEDITED_WORK_REQUEST)
            .setInputData(PulseRefreshWorker.forcedInput())
            .build()
        WorkManager.getInstance(context).enqueueUniqueWork(NOW, ExistingWorkPolicy.REPLACE, request)
    }

    /** Sin widgets en pantalla no hay nada que refrescar: se ahorra batería. */
    fun cancelAll(context: Context) {
        WorkManager.getInstance(context).apply {
            cancelUniqueWork(PERIODIC)
            cancelUniqueWork(NOW)
            cancelUniqueWork(IDEA_DAILY)
            cancelUniqueWork(IDEA_NEXT)
        }
    }
}
