package eus.gasteizpulse.domain.stocks

import java.text.DecimalFormat
import java.text.DecimalFormatSymbols
import java.util.Locale
import kotlin.math.abs

/** Formatos en castellano: coma decimal, signo menos tipográfico y espacio fino antes de $ y %. */
object StockFormat {

    private const val MINUS = '\u2212'
    private const val NBSP = '\u00A0'
    private val symbols = DecimalFormatSymbols(Locale.forLanguageTag("es-ES"))

    private fun twoDecimals() = DecimalFormat("#,##0.00", symbols).apply { isGroupingUsed = true }

    /** "1.234,56 $" (con punto de miles a partir de 10.000, como en castellano). */
    fun price(value: Double): String = "${amount(value)}$NBSP$"

    /** El precio sin la moneda, para huecos estrechos: "1.234,56". */
    fun amount(value: Double): String =
        twoDecimals().apply { isGroupingUsed = abs(value) >= 10_000 }.format(value)

    /** "+2,51 $" / "−0,40 $". */
    fun change(value: Double): String = signed(value) + "$NBSP$"

    /** "+1,82 %" / "−0,40 %". */
    fun percent(value: Double): String = signed(value) + "$NBSP%"

    private fun signed(value: Double): String {
        val rounded = Math.round(value * 100) / 100.0
        val body = twoDecimals().format(abs(rounded))
        return when {
            rounded > 0 -> "+$body"
            rounded < 0 -> "$MINUS$body"
            else -> body
        }
    }
}
