package eus.gasteizpulse.domain.stocks

import java.time.DayOfWeek
import java.time.Instant
import java.time.LocalDate
import java.time.LocalTime
import java.time.Month
import java.time.ZoneId
import java.time.ZonedDateTime
import java.time.temporal.TemporalAdjusters

/** Una sesión de la bolsa de Nueva York: apertura y cierre. */
data class Session(val date: LocalDate, val open: Instant, val close: Instant, val earlyClose: Boolean)

/** Estado del mercado en un instante. */
data class MarketStatus(
    val isOpen: Boolean,
    /** Sesión en curso (si está abierto) o la próxima. */
    val session: Session,
    /** Nombre del festivo de hoy en EE. UU., si lo es. */
    val holiday: String?,
)

/**
 * Calendario de la NYSE: horario normal 9:30–16:00 en Nueva York (15:30–22:00 en Madrid casi
 * todo el año; una hora antes las semanas en que EE. UU. y Europa cambian de hora en fechas
 * distintas), festivos y cierres a las 13:00. Las horas se calculan en la zona de Nueva York,
 * así los cambios de hora salen solos.
 *
 * No incluye cierres extraordinarios (lutos nacionales, etc.), que no se pueden prever.
 */
object NyseCalendar {

    val NEW_YORK: ZoneId = ZoneId.of("America/New_York")
    private val OPEN = LocalTime.of(9, 30)
    private val CLOSE = LocalTime.of(16, 0)
    private val EARLY_CLOSE = LocalTime.of(13, 0)

    /** Nombre del festivo de la NYSE en esa fecha, o null. */
    fun holiday(date: LocalDate): String? {
        val year = date.year
        val fixed = listOfNotNull(
            observedNewYear(year)?.let { it to "Año Nuevo" },
            nth(year, Month.JANUARY, DayOfWeek.MONDAY, 3) to "Martin Luther King",
            nth(year, Month.FEBRUARY, DayOfWeek.MONDAY, 3) to "Día de los Presidentes",
            easter(year).minusDays(2) to "Viernes Santo",
            LocalDate.of(year, Month.MAY, 1).with(TemporalAdjusters.lastInMonth(DayOfWeek.MONDAY)) to "Memorial Day",
            observed(LocalDate.of(year, Month.JUNE, 19)) to "Juneteenth",
            observed(LocalDate.of(year, Month.JULY, 4)) to "Día de la Independencia",
            nth(year, Month.SEPTEMBER, DayOfWeek.MONDAY, 1) to "Labor Day",
            thanksgiving(year) to "Acción de Gracias",
            observed(LocalDate.of(year, Month.DECEMBER, 25)) to "Navidad",
        )
        return fixed.firstOrNull { it.first == date }?.second
    }

    fun isTradingDay(date: LocalDate): Boolean =
        date.dayOfWeek != DayOfWeek.SATURDAY && date.dayOfWeek != DayOfWeek.SUNDAY && holiday(date) == null

    /** Cierre a las 13:00: víspera de la Independencia, viernes tras Acción de Gracias y Nochebuena. */
    fun isEarlyClose(date: LocalDate): Boolean {
        if (!isTradingDay(date)) return false
        return date == LocalDate.of(date.year, Month.JULY, 3) ||
            date == thanksgiving(date.year).plusDays(1) ||
            date == LocalDate.of(date.year, Month.DECEMBER, 24)
    }

    fun session(date: LocalDate): Session? {
        if (!isTradingDay(date)) return null
        val early = isEarlyClose(date)
        return Session(
            date = date,
            open = ZonedDateTime.of(date, OPEN, NEW_YORK).toInstant(),
            close = ZonedDateTime.of(date, if (early) EARLY_CLOSE else CLOSE, NEW_YORK).toInstant(),
            earlyClose = early,
        )
    }

    fun status(now: Instant): MarketStatus {
        val today = now.atZone(NEW_YORK).toLocalDate()
        val todays = session(today)
        if (todays != null && !now.isBefore(todays.open) && now.isBefore(todays.close)) {
            return MarketStatus(isOpen = true, session = todays, holiday = null)
        }
        return MarketStatus(isOpen = false, session = nextSession(now), holiday = holiday(today))
    }

    /** La próxima sesión que aún no ha empezado. */
    fun nextSession(now: Instant): Session {
        var date = now.atZone(NEW_YORK).toLocalDate()
        while (true) {
            val candidate = session(date)
            if (candidate != null && candidate.open.isAfter(now)) return candidate
            date = date.plusDays(1)
        }
    }

    /** La última sesión que ya ha cerrado. */
    fun lastClosedSession(now: Instant): Session {
        var date = now.atZone(NEW_YORK).toLocalDate()
        while (true) {
            val candidate = session(date)
            if (candidate != null && !candidate.close.isAfter(now)) return candidate
            date = date.minusDays(1)
        }
    }

    /** Fecha (en Nueva York) de la sesión a la que pertenece un precio. */
    fun sessionDate(at: Instant): LocalDate = at.atZone(NEW_YORK).toLocalDate()

    // ------------------------------------------------------------ Reglas de fechas

    private fun nth(year: Int, month: Month, day: DayOfWeek, n: Int): LocalDate =
        LocalDate.of(year, month, 1).with(TemporalAdjusters.dayOfWeekInMonth(n, day))

    private fun thanksgiving(year: Int) = nth(year, Month.NOVEMBER, DayOfWeek.THURSDAY, 4)

    /** Sábado → viernes anterior; domingo → lunes siguiente. */
    private fun observed(date: LocalDate): LocalDate = when (date.dayOfWeek) {
        DayOfWeek.SATURDAY -> date.minusDays(1)
        DayOfWeek.SUNDAY -> date.plusDays(1)
        else -> date
    }

    /** Año Nuevo en sábado no se recupera el viernes 31 (regla de la NYSE). */
    private fun observedNewYear(year: Int): LocalDate? {
        val date = LocalDate.of(year, Month.JANUARY, 1)
        return when (date.dayOfWeek) {
            DayOfWeek.SATURDAY -> null
            DayOfWeek.SUNDAY -> date.plusDays(1)
            else -> date
        }
    }

    /** Domingo de Pascua (algoritmo anónimo gregoriano). */
    fun easter(year: Int): LocalDate {
        val a = year % 19
        val b = year / 100
        val c = year % 100
        val d = b / 4
        val e = b % 4
        val f = (b + 8) / 25
        val g = (b - f + 1) / 3
        val h = (19 * a + b - d - g + 15) % 30
        val i = c / 4
        val k = c % 4
        val l = (32 + 2 * e + 2 * i - h - k) % 7
        val m = (a + 11 * h + 22 * l) / 451
        val month = (h + l - 7 * m + 114) / 31
        val day = (h + l - 7 * m + 114) % 31 + 1
        return LocalDate.of(year, month, day)
    }
}
