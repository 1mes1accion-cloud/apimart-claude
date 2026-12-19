package eus.gasteizpulse.render

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.DashPathEffect
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.Shader
import androidx.core.graphics.ColorUtils
import eus.gasteizpulse.domain.stocks.PricePoint
import kotlin.math.max

/**
 * Minigráfico de precios para el widget (Glance no dibuja: se pinta en un bitmap).
 * Línea + relleno degradado y, si se da, la línea discontinua del cierre anterior.
 */
object Sparkline {

    /**
     * @param fromMillis/toMillis eje X. Para una sesión, de la apertura al cierre: así la línea
     *   avanza a lo largo del día en vez de estirarse.
     */
    fun render(
        points: List<PricePoint>,
        widthPx: Int,
        heightPx: Int,
        lineColor: Int,
        baseline: Double? = null,
        baselineColor: Int = ColorUtils.setAlphaComponent(lineColor, 110),
        fromMillis: Long? = null,
        toMillis: Long? = null,
        strokePx: Float = 2f,
    ): Bitmap {
        val bitmap = Bitmap.createBitmap(max(widthPx, 1), max(heightPx, 1), Bitmap.Config.ARGB_8888)
        if (points.isEmpty()) return bitmap
        val canvas = Canvas(bitmap)
        val pad = strokePx * 1.5f
        val w = bitmap.width - pad * 2
        val h = bitmap.height - pad * 2

        val start = fromMillis ?: points.first().atMillis
        val end = max(toMillis ?: points.last().atMillis, points.last().atMillis).let { if (it <= start) start + 1 else it }
        val prices = points.map { it.price } + listOfNotNull(baseline)
        var low = prices.min()
        var high = prices.max()
        if (high - low < 1e-9) {
            low -= 1.0
            high += 1.0
        }
        val span = high - low
        fun x(at: Long) = pad + w * ((at - start).toFloat() / (end - start)).coerceIn(0f, 1f)
        fun y(price: Double) = pad + h * (1f - ((price - low) / span).toFloat())

        if (baseline != null) {
            canvas.drawLine(
                pad, y(baseline), pad + w, y(baseline),
                Paint(Paint.ANTI_ALIAS_FLAG).apply {
                    color = baselineColor
                    strokeWidth = max(1f, strokePx * 0.6f)
                    pathEffect = DashPathEffect(floatArrayOf(strokePx * 2, strokePx * 2), 0f)
                },
            )
        }

        val line = Path()
        points.forEachIndexed { i, p -> if (i == 0) line.moveTo(x(p.atMillis), y(p.price)) else line.lineTo(x(p.atMillis), y(p.price)) }
        if (points.size == 1) line.lineTo(x(points[0].atMillis) + 0.5f, y(points[0].price))

        val area = Path(line).apply {
            lineTo(x(points.last().atMillis), pad + h)
            lineTo(x(points.first().atMillis), pad + h)
            close()
        }
        canvas.drawPath(
            area,
            Paint(Paint.ANTI_ALIAS_FLAG).apply {
                shader = LinearGradient(
                    0f, pad, 0f, pad + h,
                    ColorUtils.setAlphaComponent(lineColor, 80), ColorUtils.setAlphaComponent(lineColor, 0),
                    Shader.TileMode.CLAMP,
                )
            },
        )
        canvas.drawPath(
            line,
            Paint(Paint.ANTI_ALIAS_FLAG).apply {
                color = lineColor
                style = Paint.Style.STROKE
                strokeWidth = strokePx
                strokeJoin = Paint.Join.ROUND
                strokeCap = Paint.Cap.ROUND
            },
        )
        // Punto final: el precio actual.
        val last = points.last()
        canvas.drawCircle(x(last.atMillis), y(last.price), strokePx * 1.3f, Paint(Paint.ANTI_ALIAS_FLAG).apply { color = lineColor })
        return bitmap
    }
}
