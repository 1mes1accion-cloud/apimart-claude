package eus.gasteizpulse.work

import android.content.Context
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.ExistingWorkPolicy
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.OutOfQuotaPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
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
        }
    }
}
