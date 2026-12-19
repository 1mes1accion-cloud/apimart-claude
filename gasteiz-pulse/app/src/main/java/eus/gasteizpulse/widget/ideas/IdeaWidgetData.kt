package eus.gasteizpulse.widget.ideas

import eus.gasteizpulse.data.ideas.IdeaState
import eus.gasteizpulse.domain.ideas.DailyIdea
import java.time.Instant

/** Lo que pinta el módulo de ideas. */
data class IdeaWidgetData(
    val daily: DailyIdea?,
    val saved: Boolean,
    /** "Otra idea" pedida a Gemini y aún sin respuesta. */
    val pending: Boolean,
) {
    companion object {
        fun build(state: IdeaState, savedKeys: Set<String>, now: Instant) = IdeaWidgetData(
            daily = state.current,
            saved = state.current?.idea?.key in savedKeys,
            pending = state.isPending(now),
        )
    }
}
