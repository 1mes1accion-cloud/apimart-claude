package eus.gasteizpulse.render

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.RectF

/** Anillo de progreso (contador circular del día) como Bitmap para el widget. */
object ProgressRing {

    fun render(fraction: Float, sizePx: Int, track: Int, progress: Int, strokePx: Float): Bitmap {
        val bitmap = Bitmap.createBitmap(sizePx.coerceAtLeast(1), sizePx.coerceAtLeast(1), Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bitmap)
        val paint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            style = Paint.Style.STROKE
            strokeWidth = strokePx
            strokeCap = Paint.Cap.ROUND
        }
        val inset = strokePx / 2 + 1
        val oval = RectF(inset, inset, sizePx - inset, sizePx - inset)
        paint.color = track
        canvas.drawOval(oval, paint)
        val sweep = 360f * fraction.coerceIn(0f, 1f)
        if (sweep > 0f) {
            paint.color = progress
            canvas.drawArc(oval, -90f, sweep, false, paint)
        }
        return bitmap
    }
}
