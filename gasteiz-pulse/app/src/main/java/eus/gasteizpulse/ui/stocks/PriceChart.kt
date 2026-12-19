package eus.gasteizpulse.ui.stocks

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.drawText
import androidx.compose.ui.text.rememberTextMeasurer
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import eus.gasteizpulse.domain.stocks.PricePoint
import eus.gasteizpulse.domain.stocks.StockFormat
import kotlin.math.roundToInt

/**
 * Gráfico de precios con relleno, línea del cierre anterior (si se da) y lectura al
 * deslizar el dedo. [byTime]: eje X por hora real (1D); si no, puntos equiespaciados
 * (5D y 1M, para que no queden huecos en noches y fines de semana).
 */
@Composable
fun PriceChart(
    points: List<PricePoint>,
    baseline: Double?,
    lineColor: Color,
    labelColor: Color,
    gridColor: Color,
    byTime: Boolean,
    fromMillis: Long?,
    toMillis: Long?,
    timeLabel: (Long) -> String,
    description: String,
    modifier: Modifier = Modifier,
) {
    val measurer = rememberTextMeasurer()
    var touch by remember(points) { mutableStateOf<Int?>(null) }
    val labelStyle = TextStyle(color = labelColor, fontSize = 11.sp)

    Canvas(
        modifier = modifier
            .semantics { contentDescription = description }
            .pointerInput(points) {
                detectTapGestures(onPress = { offset ->
                    touch = nearest(offset.x, size.width.toFloat(), points, byTime, fromMillis, toMillis)
                    tryAwaitRelease()
                    touch = null
                })
            }
            .pointerInput(points) {
                detectDragGestures(
                    onDragStart = { touch = nearest(it.x, size.width.toFloat(), points, byTime, fromMillis, toMillis) },
                    onDragEnd = { touch = null },
                    onDragCancel = { touch = null },
                ) { change, _ -> touch = nearest(change.position.x, size.width.toFloat(), points, byTime, fromMillis, toMillis) }
            },
    ) {
        if (points.size < 2) return@Canvas
        val top = 22.dp.toPx()
        val bottom = size.height - 20.dp.toPx()
        val chartH = bottom - top
        val prices = points.map { it.price } + listOfNotNull(baseline)
        var low = prices.min()
        var high = prices.max()
        if (high - low < 1e-9) { low -= 1; high += 1 }
        val pad = (high - low) * 0.08
        low -= pad
        high += pad

        val start = fromMillis ?: points.first().atMillis
        val end = maxOf(toMillis ?: points.last().atMillis, points.last().atMillis)
        fun x(i: Int): Float = if (byTime) {
            size.width * ((points[i].atMillis - start).toFloat() / (end - start).coerceAtLeast(1)).coerceIn(0f, 1f)
        } else {
            size.width * i / (points.size - 1).toFloat()
        }
        fun y(price: Double): Float = top + chartH * (1f - ((price - low) / (high - low)).toFloat())

        // Líneas guía: máximo y mínimo del periodo.
        val maxPrice = points.maxOf { it.price }
        val minPrice = points.minOf { it.price }
        listOf(maxPrice, minPrice).forEach { p ->
            drawLine(gridColor, Offset(0f, y(p)), Offset(size.width, y(p)), strokeWidth = 1f)
        }
        drawText(measurer, StockFormat.price(maxPrice), Offset(0f, y(maxPrice) - 16.dp.toPx()), labelStyle)
        drawText(measurer, StockFormat.price(minPrice), Offset(0f, y(minPrice) + 2.dp.toPx()), labelStyle)

        baseline?.let { b ->
            drawLine(
                labelColor.copy(alpha = 0.6f), Offset(0f, y(b)), Offset(size.width, y(b)),
                strokeWidth = 1.5f, pathEffect = PathEffect.dashPathEffect(floatArrayOf(8f, 8f)),
            )
        }

        val line = Path().apply {
            points.indices.forEach { i -> if (i == 0) moveTo(x(i), y(points[i].price)) else lineTo(x(i), y(points[i].price)) }
        }
        val area = Path().apply {
            addPath(line)
            lineTo(x(points.lastIndex), bottom)
            lineTo(x(0), bottom)
            close()
        }
        drawPath(area, Brush.verticalGradient(listOf(lineColor.copy(alpha = 0.28f), lineColor.copy(alpha = 0f)), startY = top, endY = bottom))
        drawPath(line, lineColor, style = Stroke(width = 2.5.dp.toPx(), cap = StrokeCap.Round, join = StrokeJoin.Round))

        // Etiquetas de tiempo: inicio y fin.
        val first = measurer.measure(timeLabel(if (byTime) start else points.first().atMillis), labelStyle)
        val last = measurer.measure(timeLabel(if (byTime) end else points.last().atMillis), labelStyle)
        drawText(first, topLeft = Offset(0f, size.height - first.size.height))
        drawText(last, topLeft = Offset(size.width - last.size.width, size.height - last.size.height))

        // Lectura al tocar.
        touch?.let { i ->
            val px = x(i)
            val py = y(points[i].price)
            drawLine(labelColor, Offset(px, top), Offset(px, bottom), strokeWidth = 1.dp.toPx())
            drawCircle(lineColor, radius = 5.dp.toPx(), center = Offset(px, py))
            val text = measurer.measure("${StockFormat.price(points[i].price)} · ${timeLabel(points[i].atMillis)}", labelStyle.copy(color = lineColor))
            val tx = (px - text.size.width / 2f).coerceIn(0f, size.width - text.size.width)
            drawText(text, topLeft = Offset(tx, 0f))
        }
    }
}

private fun nearest(
    x: Float,
    width: Float,
    points: List<PricePoint>,
    byTime: Boolean,
    fromMillis: Long?,
    toMillis: Long?,
): Int? {
    if (points.size < 2 || width <= 0f) return null
    val fraction = (x / width).coerceIn(0f, 1f)
    if (!byTime) return (fraction * (points.size - 1)).roundToInt()
    val start = fromMillis ?: points.first().atMillis
    val end = maxOf(toMillis ?: points.last().atMillis, points.last().atMillis)
    val target = start + ((end - start) * fraction).toLong()
    return points.indices.minByOrNull { kotlin.math.abs(points[it].atMillis - target) }
}
