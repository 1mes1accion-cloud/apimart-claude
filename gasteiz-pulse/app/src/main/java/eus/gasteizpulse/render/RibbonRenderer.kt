package eus.gasteizpulse.render

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.PointF
import android.graphics.Shader
import android.graphics.Typeface
import eus.gasteizpulse.domain.weather.HourPoint
import eus.gasteizpulse.domain.weather.TemperatureColor
import eus.gasteizpulse.domain.weather.TemperatureFormat
import eus.gasteizpulse.domain.theme.Contrast
import eus.gasteizpulse.render.ColorMath.alpha
import kotlin.math.max

/** Colores y tipografía de la cinta (los pone el tema del widget). */
data class RibbonStyle(
    val text: Int,
    val muted: Int,
    val drop: Int,
    val typeface: Typeface,
    /** Píxeles por dp: los textos se miden en dp para que escalen con la pantalla. */
    val density: Float,
    /** Factor de escala del texto (ajustes de accesibilidad del sistema). */
    val fontScale: Float = 1f,
    /** Color del fondo sobre el que se dibuja; si se indica, los colores de temperatura se ajustan para leerse. */
    val background: Int? = null,
) {
    /** Color de una temperatura, con el contraste justo sobre el fondo (el azul glaciar se pierde en papel claro). */
    fun temperatureColor(celsius: Double): Int {
        val raw = TemperatureColor.argb(celsius)
        return background?.let { Contrast.ensure(raw, it, Contrast.UI) } ?: raw
    }
}

/**
 * Cinta de 12 horas: curva suave de temperatura coloreada (azul glaciar → naranja),
 * gotas cuyo tamaño e intensidad siguen la probabilidad de lluvia y horas debajo.
 */
object RibbonRenderer {

    fun render(hours: List<HourPoint>, widthPx: Int, heightPx: Int, style: RibbonStyle): Bitmap {
        val bitmap = Bitmap.createBitmap(max(1, widthPx), max(1, heightPx), Bitmap.Config.ARGB_8888)
        if (hours.size >= 2) draw(Canvas(bitmap), hours, bitmap.width.toFloat(), bitmap.height.toFloat(), style)
        return bitmap
    }

    fun draw(canvas: Canvas, hours: List<HourPoint>, w: Float, h: Float, style: RibbonStyle) {
        val dp = style.density
        val labelSize = 10f * dp * style.fontScale
        val padX = 4f * dp
        val columns = hours.size
        val columnWidth = (w - padX * 2) / columns
        fun xAt(i: Int) = padX + columnWidth * (i + 0.5f)

        // Franjas verticales: etiquetas de temperatura, curva, gotas, % y horas.
        val labelBottom = labelSize * 1.15f
        val curveTop = labelBottom + 4f * dp
        val hourTop = h - labelSize * 1.2f
        val percentTop = hourTop - labelSize * 1.15f
        val dropBottom = percentTop - 1f * dp
        val dropMax = ((dropBottom - (curveTop + (hourTop - curveTop) * 0.45f)) / 2.2f).coerceIn(2f * dp, 6f * dp)
        val dropCenter = dropBottom - dropMax
        val curveBottom = dropCenter - dropMax * 2.2f - 3f * dp

        val temps = hours.map { it.temperature }
        val min = temps.min()
        val max = max(temps.max(), min + 4.0)
        fun yAt(t: Double) = (curveBottom - (curveBottom - curveTop) * ((t - min) / (max - min))).toFloat()

        val points = hours.mapIndexed { i, hour -> PointF(xAt(i), yAt(hour.temperature)) }
        val curve = smoothPath(points)

        val paint = Paint(Paint.ANTI_ALIAS_FLAG)

        // Relleno bajo la curva.
        val fill = Path(curve).apply {
            lineTo(points.last().x, curveBottom + 2f * dp)
            lineTo(points.first().x, curveBottom + 2f * dp)
            close()
        }
        val avgColor = style.temperatureColor(temps.average())
        paint.shader = LinearGradient(0f, curveTop, 0f, curveBottom + 2f * dp, alpha(avgColor, 0.32f), alpha(avgColor, 0f), Shader.TileMode.CLAMP)
        canvas.drawPath(fill, paint)

        // Trazo coloreado por temperatura, hora a hora.
        val x0 = points.first().x
        val x1 = points.last().x
        paint.shader = LinearGradient(
            x0, 0f, x1, 0f,
            temps.map { style.temperatureColor(it) }.toIntArray(),
            points.map { (it.x - x0) / (x1 - x0) }.toFloatArray(),
            Shader.TileMode.CLAMP,
        )
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = 2.5f * dp
        paint.strokeCap = Paint.Cap.ROUND
        canvas.drawPath(curve, paint)
        paint.shader = null
        paint.style = Paint.Style.FILL

        val text = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            typeface = style.typeface
            textSize = labelSize
            textAlign = Paint.Align.CENTER
        }
        // Centrado bajo su columna, pero sin salirse por los bordes.
        fun label(value: String, x: Float, y: Float) {
            val half = text.measureText(value) / 2
            canvas.drawText(value, x.coerceIn(half + 1f, w - half - 1f), y, text)
        }

        hours.forEachIndexed { i, hour ->
            val x = xAt(i)
            val marked = i % 3 == 0
            // Punto y temperatura cada 3 horas.
            if (marked) {
                paint.color = style.temperatureColor(hour.temperature)
                canvas.drawCircle(x, points[i].y, 3f * dp, paint)
                text.color = style.text
                label(TemperatureFormat.degrees(hour.temperature), x, points[i].y - 6f * dp)
            }

            // Gota de lluvia.
            val p = (hour.precipitationProbability ?: 0) / 100f
            if (p >= 0.1f) {
                val r = dropMax * (0.4f + 0.6f * p)
                paint.color = alpha(style.drop, 0.3f + 0.7f * p)
                canvas.drawPath(dropPath(x, dropCenter + (dropMax - r), r), paint)
            } else {
                paint.color = alpha(style.muted, 0.35f)
                canvas.drawCircle(x, dropCenter + dropMax * 0.6f, 1.2f * dp, paint)
            }
            if (marked && p >= 0.2f) {
                text.color = style.drop
                text.textSize = labelSize * 0.85f
                label("${(p * 100).toInt()}%", x, percentTop + labelSize * 0.85f)
                text.textSize = labelSize
            }

            // Hora.
            if (marked) {
                text.color = style.muted
                label(if (i == 0) "Ahora" else "${hour.dateTime.hour}h", x, h - labelSize * 0.25f)
            }
        }
    }

    /** Curva Catmull-Rom convertida a Bézier cúbicas: pasa por todos los puntos. */
    private fun smoothPath(points: List<PointF>): Path = Path().apply {
        moveTo(points[0].x, points[0].y)
        for (i in 0 until points.lastIndex) {
            val p0 = points[(i - 1).coerceAtLeast(0)]
            val p1 = points[i]
            val p2 = points[i + 1]
            val p3 = points[(i + 2).coerceAtMost(points.lastIndex)]
            cubicTo(
                p1.x + (p2.x - p0.x) / 6f, p1.y + (p2.y - p0.y) / 6f,
                p2.x - (p3.x - p1.x) / 6f, p2.y - (p3.y - p1.y) / 6f,
                p2.x, p2.y,
            )
        }
    }

    /** Gota: círculo abajo y punta arriba. */
    private fun dropPath(x: Float, cy: Float, r: Float): Path {
        val circle = Path().apply { addCircle(x, cy, r, Path.Direction.CW) }
        val tip = Path().apply {
            moveTo(x - r * 0.92f, cy - r * 0.38f)
            lineTo(x, cy - r * 2.1f)
            lineTo(x + r * 0.92f, cy - r * 0.38f)
            close()
        }
        circle.op(tip, Path.Op.UNION)
        return circle
    }
}
