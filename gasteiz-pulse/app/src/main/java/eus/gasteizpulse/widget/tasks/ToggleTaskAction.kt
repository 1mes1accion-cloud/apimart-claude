package eus.gasteizpulse.widget.tasks

import android.content.Context
import androidx.glance.GlanceId
import androidx.glance.action.ActionParameters
import androidx.glance.appwidget.action.ActionCallback
import androidx.glance.appwidget.action.ToggleableStateKey
import androidx.glance.appwidget.state.updateAppWidgetState
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.widget.PulseWidget
import eus.gasteizpulse.widget.WidgetState
import kotlinx.coroutines.delay

/** Id de la tarea en los parámetros de la acción. */
val TaskIdKey = ActionParameters.Key<Long>("task_id")

/** Estado al que pasa la tarea cuando se toca su texto (la casilla ya lo trae en [ToggleableStateKey]). */
val TargetCheckedKey = ActionParameters.Key<Boolean>("target_checked")

/**
 * Casilla de una tarea en el widget. Estado optimista en dos pasos:
 * 1. Se tacha al momento (la casilla ya aparece marcada).
 * 2. Un instante después, la tarea sale de la lista y sube la siguiente.
 * Tocar una tarea tachada antes de que desaparezca la desmarca.
 */
class ToggleTaskAction : ActionCallback {

    override suspend fun onAction(context: Context, glanceId: GlanceId, parameters: ActionParameters) {
        val id = parameters[TaskIdKey] ?: return
        val checked = parameters[ToggleableStateKey] ?: parameters[TargetCheckedKey] ?: true
        val repository = context.appContainer.taskRepository

        if (checked) {
            updateAppWidgetState(context, glanceId) { it[WidgetState.STRIKING] = it[WidgetState.STRIKING].orEmpty() + id.toString() }
            repository.setDone(id, true) // redibuja todos los widgets
            delay(STRIKE_MILLIS)
            updateAppWidgetState(context, glanceId) { it[WidgetState.STRIKING] = it[WidgetState.STRIKING].orEmpty() - id.toString() }
            PulseWidget().update(context, glanceId)
        } else {
            updateAppWidgetState(context, glanceId) { it[WidgetState.STRIKING] = it[WidgetState.STRIKING].orEmpty() - id.toString() }
            repository.setDone(id, false)
        }
    }

    companion object {
        const val STRIKE_MILLIS = 1_400L
    }
}
