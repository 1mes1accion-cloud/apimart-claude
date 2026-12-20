package eus.gasteizpulse.preview

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Path
import android.graphics.RectF
import android.view.View
import android.widget.FrameLayout
import androidx.compose.ui.unit.DpSize
import androidx.glance.appwidget.GlanceAppWidget
import androidx.glance.appwidget.compose
import java.io.File
import kotlin.math.roundToInt

/**
 * Renderiza un GlanceAppWidget a PNG en la JVM (Robolectric con gráficos nativos):
 * Glance → RemoteViews → View → Bitmap. Sirve para revisar el diseño sin móvil.
 */
object WidgetSnapshot {

    val outputDir: File = File("build/previews").apply { mkdirs() }

    suspend fun render(
        context: Context,
        widget: GlanceAppWidget,
        size: DpSize,
        name: String,
        wallpaper: Int? = Color.rgb(54, 72, 92),
        cornerDp: Float = 24f,
    ): File {
        val density = context.resources.displayMetrics.density
        val width = (size.width.value * density).roundToInt()
        val height = (size.height.value * density).roundToInt()

        val remoteViews = widget.compose(context, size = size)
        val host = FrameLayout(context)
        val view = remoteViews.apply(context, host)
        host.addView(view, FrameLayout.LayoutParams(width, height))
        host.measure(
            View.MeasureSpec.makeMeasureSpec(width, View.MeasureSpec.EXACTLY),
            View.MeasureSpec.makeMeasureSpec(height, View.MeasureSpec.EXACTLY),
        )
        host.layout(0, 0, width, height)

        val bitmap = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bitmap)
        // Sin fondo (null) el PNG queda transparente fuera de las esquinas: así se hacen imágenes sueltas del widget.
        if (wallpaper != null) canvas.drawColor(wallpaper)
        // El launcher recorta el widget con esquinas redondeadas; el dibujo por software no,
        // así que se imita aquí para que la vista previa se parezca a la realidad.
        val radius = cornerDp * density
        canvas.clipPath(Path().apply {
            addRoundRect(RectF(0f, 0f, width.toFloat(), height.toFloat()), radius, radius, Path.Direction.CW)
        })
        host.draw(canvas)
        val file = File(outputDir, "$name.png")
        file.outputStream().use { bitmap.compress(Bitmap.CompressFormat.PNG, 100, it) }
        return file
    }
}
