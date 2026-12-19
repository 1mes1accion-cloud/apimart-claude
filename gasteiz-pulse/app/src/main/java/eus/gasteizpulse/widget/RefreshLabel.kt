package eus.gasteizpulse.widget

import eus.gasteizpulse.data.sync.RefreshStatus
import java.time.Duration
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter

/**
 * Texto del indicador de actualización de la cabecera.
 *
 * Un widget solo se redibuja cuando hay datos nuevos, así que un "hace 2 min" fijo
 * se quedaría desfasado. Por eso, con datos al día se muestra la hora exacta de la
 * actualización; solo cuando la red falla (y el worker redibuja en cada intento)
 * se muestra la antigüedad de los datos.
 */
object RefreshLabel {

    private val HOUR = DateTimeFormatter.ofPattern("HH:mm")

    fun format(status: RefreshStatus, now: Instant, zone: ZoneId): String {
        if (status.refreshing) return "actualizando…"
        val success = status.lastSuccess ?: return if (status.lastAttempt != null) "sin datos aún" else "—"
        if (status.isStale) return "sin conexión · ${age(Duration.between(success, now))}"
        return HOUR.format(success.atZone(zone))
    }

    /** "hace 5 min", "hace 2 h", "hace 3 d". */
    fun age(duration: Duration): String {
        val minutes = duration.toMinutes().coerceAtLeast(0)
        return when {
            minutes < 1 -> "ahora"
            minutes < 60 -> "hace $minutes min"
            minutes < 48 * 60 -> "hace ${minutes / 60} h"
            else -> "hace ${minutes / (24 * 60)} d"
        }
    }
}
