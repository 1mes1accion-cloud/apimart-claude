package eus.gasteizpulse.widget

import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringSetPreferencesKey

/** Claves del estado propio de cada instancia del widget (Glance guarda uno por widget). */
object WidgetState {
    /** Cuántas veces se ha tocado la cabecera; la vista es este número módulo el total. */
    val VIEW_TAPS = intPreferencesKey("view_taps")

    /**
     * Tareas recién marcadas que aún se muestran tachadas. Glance no anima, así que el
     * tachado va en dos pasos: primero se tacha y, un momento después, desaparece.
     */
    val STRIKING = stringSetPreferencesKey("striking_tasks")
}
