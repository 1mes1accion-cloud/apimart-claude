package eus.gasteizpulse.reminders

import android.Manifest
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import eus.gasteizpulse.R
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.ui.MainActivity
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.launch

/** Suena el recordatorio de una tarea: notificación con botón "Hecho". */
class ReminderReceiver : BroadcastReceiver() {

    override fun onReceive(context: Context, intent: Intent) {
        val taskId = intent.getLongExtra(EXTRA_TASK_ID, -1)
        if (taskId < 0) return
        val pending = goAsync()
        scope.launch {
            try {
                when (intent.action) {
                    ACTION_REMIND -> notify(context, taskId)
                    ACTION_DONE -> {
                        context.appContainer.taskRepository.setDone(taskId, true)
                        NotificationManagerCompat.from(context).cancel(notificationId(taskId))
                    }
                }
            } finally {
                pending.finish()
            }
        }
    }

    private suspend fun notify(context: Context, taskId: Long) {
        val task = context.appContainer.taskRepository.task(taskId) ?: return
        if (task.done || task.archived) return
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
            ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED
        ) {
            return
        }
        ensureChannel(context)
        val open = PendingIntent.getActivity(
            context, taskId.toInt(),
            Intent(Intent.ACTION_VIEW, Uri.parse("gasteizpulse://open/tasks"), context, MainActivity::class.java)
                .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP),
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )
        val done = PendingIntent.getBroadcast(
            context, taskId.toInt(),
            Intent(context, ReminderReceiver::class.java)
                .setAction(ACTION_DONE)
                .setData(Uri.parse("gasteizpulse://done/$taskId"))
                .putExtra(EXTRA_TASK_ID, taskId),
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT,
        )
        val notification = NotificationCompat.Builder(context, CHANNEL)
            .setSmallIcon(R.drawable.ic_stat_pulse)
            .setContentTitle(task.display)
            .setContentText("Recordatorio de Gasteiz Pulse")
            .setCategory(NotificationCompat.CATEGORY_REMINDER)
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setAutoCancel(true)
            .setContentIntent(open)
            .addAction(0, "Hecho", done)
            .build()
        runCatching { NotificationManagerCompat.from(context).notify(notificationId(taskId), notification) }
    }

    private fun ensureChannel(context: Context) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.O) return
        context.getSystemService(NotificationManager::class.java).createNotificationChannel(
            NotificationChannel(CHANNEL, "Recordatorios de tareas", NotificationManager.IMPORTANCE_HIGH),
        )
    }

    companion object {
        const val ACTION_REMIND = "eus.gasteizpulse.action.REMIND"
        const val ACTION_DONE = "eus.gasteizpulse.action.TASK_DONE"
        const val EXTRA_TASK_ID = "task_id"
        private const val CHANNEL = "reminders"
        private val scope = CoroutineScope(SupervisorJob() + Dispatchers.Default)

        fun notificationId(taskId: Long): Int = 10_000 + taskId.toInt()
    }
}

/** Tras reiniciar o actualizar la app, vuelve a programar los recordatorios y el widget. */
class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action != Intent.ACTION_BOOT_COMPLETED && intent.action != Intent.ACTION_MY_PACKAGE_REPLACED) return
        val pending = goAsync()
        CoroutineScope(SupervisorJob() + Dispatchers.Default).launch {
            try {
                context.appContainer.taskRepository.rescheduleAll()
            } finally {
                pending.finish()
            }
        }
    }
}
