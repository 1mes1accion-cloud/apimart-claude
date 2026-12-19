package eus.gasteizpulse.widget.ideas

import android.content.Context
import androidx.glance.GlanceId
import androidx.glance.action.ActionParameters
import androidx.glance.appwidget.action.ActionCallback
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.work.RefreshScheduler
import kotlinx.coroutines.flow.first

/**
 * Botón "Otra idea".
 * - Sin Gemini: sale otra del catálogo al momento (no hay red de por medio).
 * - Con Gemini: el widget pasa a "Pensando otra idea…" y un worker hace la llamada;
 *   si falla, el worker pone una del catálogo con la nota del error.
 */
class NextIdeaAction : ActionCallback {
    override suspend fun onAction(context: Context, glanceId: GlanceId, parameters: ActionParameters) {
        val container = context.appContainer
        val now = container.clock.instant()
        if (ApiSecret.GEMINI in container.secretStore.configured.first() && container.isOnline()) {
            container.ideaRepository.markPending(now)
            RefreshScheduler.nextIdea(context)
        } else {
            container.ideaRepository.next(now, online = container.isOnline())
        }
    }
}

/** Botón "Guardar": guarda la idea actual (o la quita si ya estaba guardada). */
class SaveIdeaAction : ActionCallback {
    override suspend fun onAction(context: Context, glanceId: GlanceId, parameters: ActionParameters) {
        val container = context.appContainer
        val current = container.ideaRepository.state.first().current ?: return
        container.ideaRepository.toggleSaved(current, container.clock.instant())
    }
}
