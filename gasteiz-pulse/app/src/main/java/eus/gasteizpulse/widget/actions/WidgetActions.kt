package eus.gasteizpulse.widget.actions

import android.content.Context
import androidx.glance.GlanceId
import androidx.glance.action.ActionParameters
import androidx.glance.appwidget.action.ActionCallback
import androidx.glance.appwidget.state.updateAppWidgetState
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.widget.PulseWidget
import eus.gasteizpulse.widget.WidgetState
import eus.gasteizpulse.work.RefreshScheduler

/** Toque en la cabecera: pasa a la siguiente vista de este widget. */
class CycleViewAction : ActionCallback {
    override suspend fun onAction(context: Context, glanceId: GlanceId, parameters: ActionParameters) {
        updateAppWidgetState(context, glanceId) { prefs ->
            prefs[WidgetState.VIEW_TAPS] = (prefs[WidgetState.VIEW_TAPS] ?: 0) + 1
        }
        PulseWidget().update(context, glanceId)
    }
}

/**
 * Botón ⟳. Estado optimista: la cabecera pasa a "actualizando…" al instante y
 * el worker trae los datos después.
 */
class RefreshAction : ActionCallback {
    override suspend fun onAction(context: Context, glanceId: GlanceId, parameters: ActionParameters) {
        context.appContainer.refreshStatusStore.markRefreshing()
        PulseWidget().update(context, glanceId)
        RefreshScheduler.refreshNow(context)
    }
}
