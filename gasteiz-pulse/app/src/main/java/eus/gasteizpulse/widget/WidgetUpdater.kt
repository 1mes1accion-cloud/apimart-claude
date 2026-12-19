package eus.gasteizpulse.widget

import android.content.Context
import androidx.glance.appwidget.updateAll

/** Redibuja todos los widgets colocados (tras cambiar ajustes o datos). */
class WidgetUpdater(private val context: Context) {
    suspend fun updateAll() {
        PulseWidget().updateAll(context)
    }
}
