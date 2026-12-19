package eus.gasteizpulse.widget

import androidx.datastore.preferences.core.intPreferencesKey

/** Claves del estado propio de cada instancia del widget (Glance guarda uno por widget). */
object WidgetState {
    /** Cuántas veces se ha tocado la cabecera; la vista es este número módulo el total. */
    val VIEW_TAPS = intPreferencesKey("view_taps")
}
