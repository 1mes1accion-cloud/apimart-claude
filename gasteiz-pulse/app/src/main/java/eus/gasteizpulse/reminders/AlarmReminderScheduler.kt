package eus.gasteizpulse.reminders

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.Build
import eus.gasteizpulse.data.tasks.ReminderScheduler
import eus.gasteizpulse.domain.tasks.Task

/**
 * Recordatorios con AlarmManager. Usa alarmas exactas si el sistema lo permite
 * (USE_EXACT_ALARM en Android 13+); si no, una alarma inexacta que también suena
 * en reposo, con unos minutos de margen como mucho.
 */
class AlarmReminderScheduler(private val context: Context) : ReminderScheduler {

    private val alarms = context.getSystemService(AlarmManager::class.java)

    override fun schedule(task: Task) {
        val at = task.reminderAt?.toEpochMilli() ?: return
        val intent = pendingIntent(task.id, create = true) ?: return
        val exact = Build.VERSION.SDK_INT < Build.VERSION_CODES.S || alarms.canScheduleExactAlarms()
        runCatching {
            if (exact) {
                alarms.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, intent)
            } else {
                alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, intent)
            }
        }.onFailure {
            // Si el permiso de alarmas exactas se revoca justo ahora, se cae a la inexacta.
            alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, intent)
        }
    }

    override fun cancel(taskId: Long) {
        pendingIntent(taskId, create = false)?.let {
            alarms.cancel(it)
            it.cancel()
        }
    }

    private fun pendingIntent(taskId: Long, create: Boolean): PendingIntent? {
        val intent = Intent(context, ReminderReceiver::class.java)
            .setAction(ReminderReceiver.ACTION_REMIND)
            .setData(android.net.Uri.parse("gasteizpulse://reminder/$taskId"))
            .putExtra(ReminderReceiver.EXTRA_TASK_ID, taskId)
        val flags = PendingIntent.FLAG_IMMUTABLE or
            if (create) PendingIntent.FLAG_UPDATE_CURRENT else PendingIntent.FLAG_NO_CREATE
        return PendingIntent.getBroadcast(context, taskId.toInt(), intent, flags)
    }
}
