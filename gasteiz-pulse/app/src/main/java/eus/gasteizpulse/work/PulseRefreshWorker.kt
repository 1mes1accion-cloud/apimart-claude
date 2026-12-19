package eus.gasteizpulse.work

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.content.pm.ServiceInfo
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.work.CoroutineWorker
import androidx.work.Data
import androidx.work.ForegroundInfo
import androidx.work.WorkerParameters
import androidx.work.workDataOf
import eus.gasteizpulse.R
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.ApiSecret
import kotlinx.coroutines.flow.first
import eus.gasteizpulse.data.sync.SourceOutcome
import eus.gasteizpulse.widget.PulseWidget
import androidx.glance.appwidget.updateAll

/**
 * El único worker del widget. En cada pasada:
 * 1. Decide qué fuentes tocan (tiempo, bolsa, idea del día) según su política.
 * 2. Las pide en paralelo.
 * 3. Guarda en caché y redibuja todos los widgets una sola vez.
 *
 * Si algo falla, el widget sigue mostrando la caché: el worker nunca deja el widget vacío.
 * Las fuentes se irán conectando fase a fase.
 */
class PulseRefreshWorker(
    context: Context,
    params: WorkerParameters,
) : CoroutineWorker(context, params) {

    override suspend fun doWork(): Result {
        val container = applicationContext.appContainer
        val status = container.refreshStatusStore
        val forced = inputData.getBoolean(KEY_FORCED, false)
        val now = container.clock.instant()
        val online = container.isOnline()

        // "Otra idea" pedida desde el widget con Gemini: solo eso.
        if (inputData.getBoolean(KEY_NEXT_IDEA, false)) {
            container.ideaRepository.next(now, online)
            return Result.success()
        }

        // Tiempo: cada 30 min (o al pulsar ⟳). Sin red, cuenta como fallo solo si tocaba.
        val weather = when {
            online -> container.weatherRepository.refreshIfDue(now, forced)
            container.weatherRepository.isDue(now, forced) -> SourceOutcome.Failed("sin conexión")
            else -> SourceOutcome.Skipped
        }
        // Bolsa: cada 15 min con el mercado abierto y una vez tras el cierre. Sin clave, nada.
        val stocks = when {
            online -> container.stocksRepository.refreshIfDue(now, forced)
            container.stocksRepository.isDue(now, forced) && container.secretStore.configured.first()
                .contains(ApiSecret.FINNHUB) -> SourceOutcome.Failed("sin conexión")
            else -> SourceOutcome.Skipped
        }
        // Idea: a las 8:00 toca una nueva. Nunca falla: sin Gemini, sale del catálogo.
        val idea = container.ideaRepository.refreshIfDue(now, online)
        val outcomes = listOf(weather, stocks, idea)
        RefreshScheduler.scheduleDailyIdea(applicationContext, now, container.zone)

        status.markFinished(container.clock.instant(), success = outcomes.none { it.isFailure })
        // Se redibuja siempre, aunque no haya datos nuevos: el cielo cambia con la hora.
        PulseWidget().updateAll(applicationContext)
        return Result.success()
    }

    /** Necesario para el trabajo "expedited" en Android 11 o anterior. */
    override suspend fun getForegroundInfo(): ForegroundInfo {
        val manager = applicationContext.getSystemService(NotificationManager::class.java)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            manager.createNotificationChannel(
                NotificationChannel(CHANNEL, "Actualización del widget", NotificationManager.IMPORTANCE_MIN)
            )
        }
        val notification: Notification = NotificationCompat.Builder(applicationContext, CHANNEL)
            .setSmallIcon(R.drawable.ic_stat_pulse)
            .setContentTitle("Actualizando Gasteiz Pulse")
            .setPriority(NotificationCompat.PRIORITY_MIN)
            .build()
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
            ForegroundInfo(NOTIFICATION_ID, notification, ServiceInfo.FOREGROUND_SERVICE_TYPE_DATA_SYNC)
        } else {
            ForegroundInfo(NOTIFICATION_ID, notification)
        }
    }

    companion object {
        private const val KEY_FORCED = "forced"
        private const val KEY_NEXT_IDEA = "next_idea"
        private const val CHANNEL = "refresh"
        private const val NOTIFICATION_ID = 4201

        fun forcedInput(): Data = workDataOf(KEY_FORCED to true)

        fun nextIdeaInput(): Data = workDataOf(KEY_NEXT_IDEA to true)
    }
}
