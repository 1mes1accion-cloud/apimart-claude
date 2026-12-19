package eus.gasteizpulse.domain.stocks

import java.time.Duration
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.time.format.TextStyle
import java.util.Locale

/**
 * Cuándo pedir cotizaciones nuevas:
 * - Con el mercado abierto, cada 15 minutos (el mínimo de WorkManager).
 * - Una vez después del cierre, para quedarse con el precio de cierre.
 * - Con el mercado cerrado, nada más (no cambia nada y se ahorra cuota).
 */
object StocksRefreshPolicy {

    val OPEN_INTERVAL: Duration = Duration.ofMinutes(15)

    /** WorkManager no es puntual: se acepta una pasada un poco antes de tiempo. */
    private val TOLERANCE: Duration = Duration.ofMinutes(2)

    /** Margen tras el cierre para que el precio de cierre esté asentado. */
    val SETTLE: Duration = Duration.ofMinutes(5)

    fun isDue(now: Instant, lastFetch: Instant?, forced: Boolean): Boolean {
        if (forced || lastFetch == null) return true
        val status = NyseCalendar.status(now)
        if (status.isOpen) return Duration.between(lastFetch, now) >= OPEN_INTERVAL.minus(TOLERANCE)
        val settled = NyseCalendar.lastClosedSession(now).close.plus(SETTLE)
        return !now.isBefore(settled) && lastFetch.isBefore(settled)
    }
}

/** Textos del estado del mercado, en hora de Madrid. */
object MarketLabel {

    private val ES = Locale.forLanguageTag("es-ES")
    private val HOUR = DateTimeFormatter.ofPattern("H:mm")

    /** "Abierto · cierra 22:00", "Cerrado · abre mañana 15:30", "Festivo en EE. UU. · abre lun 15:30". */
    fun of(status: MarketStatus, now: Instant, zone: ZoneId): String {
        val session = status.session
        if (status.isOpen) {
            val close = HOUR.format(session.close.atZone(zone))
            return if (session.earlyClose) "Abierto · cierre temprano $close" else "Abierto · cierra $close"
        }
        val prefix = if (status.holiday != null) "Festivo en EE. UU." else "Cerrado"
        return "$prefix · abre ${whenLabel(session.open, now, zone)}"
    }

    /** Versión corta para el widget: "Abierto" / "Cerrado". */
    fun short(status: MarketStatus): String = if (status.isOpen) "Abierto" else "Cerrado"

    private fun whenLabel(at: Instant, now: Instant, zone: ZoneId): String {
        val local = at.atZone(zone)
        val today = now.atZone(zone).toLocalDate()
        val time = HOUR.format(local)
        return when (local.toLocalDate()) {
            today -> time
            today.plusDays(1) -> "mañana $time"
            else -> "${local.dayOfWeek.getDisplayName(TextStyle.SHORT, ES).replace(".", "")} $time"
        }
    }
}
