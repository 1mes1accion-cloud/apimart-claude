package eus.gasteizpulse.reminders

import android.Manifest
import android.app.NotificationManager
import android.content.Intent
import android.os.Looper
import androidx.test.core.app.ApplicationProvider
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.GasteizPulseApp
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.tasks.TaskDraft
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.Shadows.shadowOf

/** El aviso de una tarea: notificación con "Hecho", y "Hecho" la marca como completada. */
@RunWith(RobolectricTestRunner::class)
class ReminderReceiverTest {

    private val app = ApplicationProvider.getApplicationContext<GasteizPulseApp>()
    private val repo = app.appContainer.taskRepository
    private val notifications = app.getSystemService(NotificationManager::class.java)

    /** El receptor trabaja en segundo plano (goAsync): se espera un poco en tiempo real. */
    private fun waitFor(condition: () -> Boolean) {
        val deadline = System.currentTimeMillis() + 5_000
        while (!condition() && System.currentTimeMillis() < deadline) {
            shadowOf(Looper.getMainLooper()).idle()
            Thread.sleep(20)
        }
        assertThat(condition()).isTrue()
    }

    private fun send(action: String, taskId: Long) {
        app.sendBroadcast(Intent(app, ReminderReceiver::class.java).setAction(action).putExtra(ReminderReceiver.EXTRA_TASK_ID, taskId))
        shadowOf(Looper.getMainLooper()).idle()
    }

    @Test
    fun `avisa y el boton Hecho completa la tarea`() {
        shadowOf(app).grantPermissions(Manifest.permission.POST_NOTIFICATIONS)
        val id = runBlocking { repo.add(TaskDraft(repo.firstListId(), "Llamar al taller de bicis", tag = "🚴")) }

        send(ReminderReceiver.ACTION_REMIND, id)
        waitFor { shadowOf(notifications).allNotifications.isNotEmpty() }
        val posted = shadowOf(notifications).allNotifications.single()
        assertThat(posted.extras.getCharSequence("android.title").toString()).isEqualTo("🚴 Llamar al taller de bicis")
        assertThat(posted.actions.map { it.title.toString() }).containsExactly("Hecho")

        send(ReminderReceiver.ACTION_DONE, id)
        waitFor { runBlocking { repo.task(id)!!.done } }
        waitFor { shadowOf(notifications).allNotifications.isEmpty() }
    }

    @Test
    fun `sin permiso de notificaciones no avisa`() {
        shadowOf(app).denyPermissions(Manifest.permission.POST_NOTIFICATIONS)
        val id = runBlocking { repo.add(TaskDraft(repo.lists.first().first().id, "Sin aviso")) }
        send(ReminderReceiver.ACTION_REMIND, id)
        Thread.sleep(300)
        shadowOf(Looper.getMainLooper()).idle()
        assertThat(shadowOf(notifications).allNotifications).isEmpty()
    }
}
