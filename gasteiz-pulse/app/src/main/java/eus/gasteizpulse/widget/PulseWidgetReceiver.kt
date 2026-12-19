package eus.gasteizpulse.widget

import android.content.Context
import androidx.glance.appwidget.GlanceAppWidget
import androidx.glance.appwidget.GlanceAppWidgetReceiver
import eus.gasteizpulse.work.RefreshScheduler

/** Receptor del sistema para el widget. Arranca o para el refresco periódico. */
class PulseWidgetReceiver : GlanceAppWidgetReceiver() {

    override val glanceAppWidget: GlanceAppWidget = PulseWidget()

    /** Se ha colocado el primer widget: programar el refresco y traer datos ya. */
    override fun onEnabled(context: Context) {
        super.onEnabled(context)
        RefreshScheduler.schedulePeriodic(context)
        RefreshScheduler.refreshNow(context)
    }

    /** Se ha quitado el último widget: no gastar batería ni datos. */
    override fun onDisabled(context: Context) {
        super.onDisabled(context)
        RefreshScheduler.cancelAll(context)
    }
}
