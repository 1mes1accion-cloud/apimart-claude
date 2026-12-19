package eus.gasteizpulse.widget.stocks

import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.glance.GlanceModifier
import androidx.glance.Image
import androidx.glance.ImageProvider
import androidx.glance.action.clickable
import androidx.glance.appwidget.action.actionStartActivity
import androidx.glance.appwidget.cornerRadius
import androidx.glance.background
import androidx.glance.layout.Alignment
import androidx.glance.layout.Box
import androidx.glance.layout.Column
import androidx.glance.layout.ContentScale
import androidx.glance.layout.Row
import androidx.glance.layout.Spacer
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.height
import androidx.glance.layout.padding
import androidx.glance.layout.size
import androidx.glance.layout.width
import androidx.glance.semantics.contentDescription
import androidx.glance.semantics.semantics
import androidx.glance.text.FontWeight
import androidx.glance.text.Text
import androidx.glance.text.TextAlign
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.stocks.StockFormat
import eus.gasteizpulse.render.Sparkline
import eus.gasteizpulse.ui.MainActivity
import eus.gasteizpulse.widget.ui.WidgetPalette
import eus.gasteizpulse.widget.ui.openIntent
import kotlin.math.floor
import kotlin.math.roundToInt

/** Texto legal obligatorio del módulo. */
const val STOCKS_DISCLAIMER = "Datos con posible retraso · no es asesoramiento financiero"

/** Medidas del módulo (dp), compartidas con el cálculo de cuántas filas caben. */
private object StockSlots {
    /** Margen exterior de la tarjeta (el [Box] que la envuelve; cardSize ya lo descuenta). */
    const val OUTER = 4f
    const val PAD_H = 10f
    const val PAD_V = 8f
    const val HEADER = 22f
    const val HEADER_NARROW = 18f
    const val ROW_COMPACT = 17f
    const val ROW = 26f
    const val ROW_ROOMY = 36f
    const val ROW_MAX = 80f
    /** Desde esta altura de fila se usa letra más grande. */
    const val ROW_BIG = 48f
    const val FOOTER = 14f
    const val FOOTER_NARROW = 24f
    const val SYMBOL = 50f
    const val PRICE = 70f
    const val PERCENT = 62f
    const val PERCENT_COMPACT = 46f
    const val GAP = 6f

    /** A partir de este ancho de tarjeta cabe la sparkline. */
    const val WIDE = 220f

    /** Ancho de celda desde el que cabe " $" en las filas compactas. */
    const val CURRENCY = 145f
}

/**
 * Cómo se reparten los valores según el hueco:
 * - [ROOMY]: una fila alta por valor con sparkline, empresa y cambio en $.
 * - [LIST]: una fila por valor con sparkline.
 * - [GRID]: rejilla 2×2 de filas compactas (ancho pero bajo, p. ej. el panel grande).
 * - [COMPACT]: filas compactas en una columna (huecos estrechos).
 */
private enum class StockLayout { ROOMY, LIST, GRID, COMPACT }

private data class StockMetrics(
    val layout: StockLayout,
    val rowHeight: Float,
    /** Filas que se pintan (en [StockLayout.GRID], valores). */
    val visible: Int,
    val innerWidth: Float,
)

private fun metrics(cardSize: DpSize, rows: Int, wide: Boolean): StockMetrics {
    val header = if (wide) StockSlots.HEADER else StockSlots.HEADER_NARROW
    val footer = if (wide) StockSlots.FOOTER else StockSlots.FOOTER_NARROW
    val width = cardSize.width.value - StockSlots.PAD_H * 2
    val height = cardSize.height.value - StockSlots.PAD_V * 2 - header - footer
    val gridRows = (rows + 1) / 2
    return when {
        wide && height >= StockSlots.ROW_ROOMY * rows ->
            StockMetrics(StockLayout.ROOMY, (height / rows).coerceAtMost(StockSlots.ROW_MAX), rows, width)
        wide && height >= StockSlots.ROW * rows -> StockMetrics(StockLayout.LIST, StockSlots.ROW, rows, width)
        wide && height >= StockSlots.ROW_COMPACT * gridRows ->
            StockMetrics(StockLayout.GRID, (height / gridRows).coerceAtMost(StockSlots.ROW), rows, width)
        else -> StockMetrics(
            StockLayout.COMPACT,
            StockSlots.ROW_COMPACT,
            floor(height / StockSlots.ROW_COMPACT).toInt().coerceIn(1, rows),
            width,
        )
    }
}

/** Abre la pantalla de bolsa con un valor elegido. */
fun stockIntent(context: Context, symbol: String): Intent =
    Intent(Intent.ACTION_VIEW, Uri.parse("gasteizpulse://open/stocks?symbol=$symbol"))
        .setClass(context, MainActivity::class.java)
        .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)

private fun changeColor(change: Double?, palette: WidgetPalette): Color = when {
    change == null || change == 0.0 -> palette.muted
    change > 0 -> palette.positive
    else -> palette.negative
}

/**
 * Tarjeta de bolsa: estado del mercado, una fila por valor (precio, % y, si cabe,
 * sparkline del día y cambio en $) y el aviso legal. Cada fila abre su gráfico.
 */
@Composable
fun StocksCard(
    context: Context,
    data: StocksWidgetData,
    palette: WidgetPalette,
    cardSize: DpSize,
    modifier: GlanceModifier = GlanceModifier,
) {
    val wide = cardSize.width.value >= StockSlots.WIDE
    val m = metrics(cardSize, data.rows.size, wide)
    val openStocks = actionStartActivity(openIntent(context, PulseModule.STOCKS))

    Box(modifier = modifier.padding(StockSlots.OUTER.dp)) {
        Column(
            modifier = GlanceModifier
                .fillMaxSize()
                .cornerRadius(16.dp)
                .background(palette.surface)
                .padding(horizontal = StockSlots.PAD_H.dp, vertical = StockSlots.PAD_V.dp),
        ) {
            Header(data, palette, wide, GlanceModifier.clickable(openStocks))
            Column(modifier = GlanceModifier.fillMaxWidth().defaultWeight()) {
                when {
                    !data.hasKey -> Message(
                        title = "Conecta la bolsa",
                        body = "Añade tu clave gratuita de Finnhub en Ajustes.",
                        palette = palette,
                        modifier = GlanceModifier.clickable(actionStartActivity(openIntent(context, PulseModule.STOCKS))),
                    )
                    !data.hasData -> Message(
                        title = if (data.error != null) "No se pudo cargar" else "Sin datos aún",
                        body = data.error ?: "Toca ⟳ para cargar las cotizaciones.",
                        palette = palette,
                    )
                    m.layout == StockLayout.GRID -> data.rows.chunked(2).forEach { pair ->
                        Row(modifier = GlanceModifier.fillMaxWidth()) {
                            pair.forEachIndexed { i, row ->
                                if (i > 0) Spacer(GlanceModifier.width((StockSlots.GAP * 2).dp))
                                val cell = (m.innerWidth - StockSlots.GAP * 2) / 2
                                CompactRow(context, row, palette, m.rowHeight, cell, GlanceModifier.defaultWeight())
                            }
                        }
                    }
                    m.layout == StockLayout.COMPACT -> data.rows.take(m.visible).forEach { row ->
                        CompactRow(context, row, palette, m.rowHeight, m.innerWidth, GlanceModifier.fillMaxWidth())
                    }
                    else -> data.rows.forEach { row ->
                        StockRow(context, row, palette, m)
                    }
                }
            }
            Text(
                text = STOCKS_DISCLAIMER,
                maxLines = 2,
                modifier = GlanceModifier.fillMaxWidth(),
                style = TextStyle(color = ColorProvider(palette.muted.copy(alpha = 0.85f)), fontSize = 8.sp),
            )
        }
    }
}

@Composable
private fun Header(data: StocksWidgetData, palette: WidgetPalette, wide: Boolean, modifier: GlanceModifier) {
    Row(
        modifier = modifier.fillMaxWidth().height((if (wide) StockSlots.HEADER else StockSlots.HEADER_NARROW).dp)
            .semantics { contentDescription = "Bolsa. ${data.statusLabel}. Abrir bolsa" },
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(
            text = "Bolsa",
            style = TextStyle(color = ColorProvider(palette.onBackground), fontSize = 12.sp, fontWeight = FontWeight.Bold),
        )
        Spacer(GlanceModifier.width(8.dp))
        // Punto verde (abierto) o gris (cerrado).
        Box(
            modifier = GlanceModifier
                .size(6.dp)
                .cornerRadius(3.dp)
                .background(if (data.isOpen) palette.positive else palette.muted),
        ) {}
        Spacer(GlanceModifier.width(4.dp))
        Text(
            text = if (wide) data.statusLabel else data.statusShort,
            maxLines = 1,
            modifier = GlanceModifier.defaultWeight(),
            style = TextStyle(color = ColorProvider(palette.muted), fontSize = 10.sp),
        )
        data.staleLabel?.let {
            Text(
                text = it,
                maxLines = 1,
                style = TextStyle(color = ColorProvider(palette.muted), fontSize = 10.sp, fontWeight = FontWeight.Bold),
            )
        }
    }
}

@Composable
private fun StockRow(context: Context, row: StockRowData, palette: WidgetPalette, m: StockMetrics) {
    val quote = row.quote
    val color = changeColor(quote?.change, palette)
    val roomy = m.layout == StockLayout.ROOMY
    val big = m.rowHeight >= StockSlots.ROW_BIG
    val rowHeight = m.rowHeight
    Row(
        modifier = GlanceModifier
            .fillMaxWidth()
            .height(rowHeight.dp)
            .clickable(actionStartActivity(stockIntent(context, row.ticker.symbol)))
            .semantics { contentDescription = describe(row) },
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(modifier = GlanceModifier.width(StockSlots.SYMBOL.dp)) {
            Text(
                text = row.ticker.symbol,
                maxLines = 1,
                style = TextStyle(
                    color = ColorProvider(palette.onBackground),
                    fontSize = (if (big) 13 else 12).sp,
                    fontWeight = FontWeight.Bold,
                ),
            )
            if (roomy) {
                Text(
                    text = row.ticker.company,
                    maxLines = 1,
                    style = TextStyle(color = ColorProvider(palette.muted), fontSize = (if (big) 10 else 9).sp),
                )
            }
        }
        // La sparkline se queda con lo que sobra: símbolo, precio, hueco y píldora tienen ancho fijo.
        val sparkWidth = m.innerWidth - StockSlots.SYMBOL - StockSlots.PRICE - StockSlots.PERCENT - StockSlots.GAP * 2
        val sparkHeight = rowHeight - if (big) 14f else 8f
        SparklineImage(context, row, color, palette, sparkWidth, sparkHeight, GlanceModifier.defaultWeight())
        Column(modifier = GlanceModifier.width(StockSlots.PRICE.dp).padding(start = StockSlots.GAP.dp), horizontalAlignment = Alignment.End) {
            Text(
                text = quote?.let { StockFormat.price(it.price) } ?: "—",
                maxLines = 1,
                style = TextStyle(
                    color = ColorProvider(palette.onBackground),
                    fontSize = (if (big) 14 else 12).sp,
                    fontWeight = FontWeight.Medium,
                    textAlign = TextAlign.End,
                ),
            )
            if (roomy && quote != null) {
                Text(
                    text = StockFormat.change(quote.change),
                    maxLines = 1,
                    style = TextStyle(color = ColorProvider(color), fontSize = (if (big) 10 else 9).sp, textAlign = TextAlign.End),
                )
            }
        }
        Spacer(GlanceModifier.width(StockSlots.GAP.dp))
        Box(
            modifier = GlanceModifier
                .width((StockSlots.PERCENT - StockSlots.GAP).dp)
                .height((if (big) 22 else 18).dp)
                .cornerRadius(6.dp)
                .background(color.copy(alpha = 0.18f)),
            contentAlignment = Alignment.Center,
        ) {
            Text(
                text = quote?.let { StockFormat.percent(it.changePercent) } ?: "—",
                maxLines = 1,
                style = TextStyle(color = ColorProvider(color), fontSize = (if (big) 11 else 10).sp, fontWeight = FontWeight.Bold),
            )
        }
    }
}

/** Texto para lectores de pantalla de una fila. */
private fun describe(row: StockRowData): String {
    val quote = row.quote ?: return "${row.ticker.company}, sin datos"
    return "${row.ticker.company}, ${StockFormat.price(quote.price)}, ${StockFormat.percent(quote.changePercent)}. Abrir gráfico"
}

/** Fila de una línea para huecos pequeños: símbolo, precio y % en color. */
@Composable
private fun CompactRow(
    context: Context,
    row: StockRowData,
    palette: WidgetPalette,
    height: Float,
    width: Float,
    modifier: GlanceModifier,
) {
    val quote = row.quote
    val color = changeColor(quote?.change, palette)
    val price = quote?.let { if (width >= StockSlots.CURRENCY) StockFormat.price(it.price) else StockFormat.amount(it.price) }
    Row(
        modifier = modifier
            .height(height.dp)
            .clickable(actionStartActivity(stockIntent(context, row.ticker.symbol)))
            .semantics { contentDescription = describe(row) },
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(
            text = row.ticker.symbol,
            maxLines = 1,
            modifier = GlanceModifier.defaultWeight(),
            style = TextStyle(color = ColorProvider(palette.onBackground), fontSize = 11.sp, fontWeight = FontWeight.Bold),
        )
        Text(
            text = price ?: "—",
            maxLines = 1,
            style = TextStyle(color = ColorProvider(palette.onBackground), fontSize = 11.sp, fontWeight = FontWeight.Medium),
        )
        Text(
            text = quote?.let { StockFormat.percent(it.changePercent) } ?: "",
            maxLines = 1,
            modifier = GlanceModifier.width(StockSlots.PERCENT_COMPACT.dp),
            style = TextStyle(
                color = ColorProvider(color),
                fontSize = 10.sp,
                fontWeight = FontWeight.Bold,
                textAlign = TextAlign.End,
            ),
        )
    }
}

@Composable
private fun SparklineImage(
    context: Context,
    row: StockRowData,
    color: Color,
    palette: WidgetPalette,
    widthDp: Float,
    heightDp: Float,
    modifier: GlanceModifier,
) {
    if (widthDp < 24f) {
        Spacer(modifier)
        return
    }
    val density = context.resources.displayMetrics.density.coerceAtMost(2f)
    val bitmap = remember(row.samples, color, widthDp, heightDp) {
        Sparkline.render(
            points = row.samples,
            widthPx = (widthDp * density).roundToInt(),
            heightPx = (heightDp * density).roundToInt(),
            lineColor = color.toArgb(),
            baseline = row.quote?.previousClose,
            baselineColor = palette.muted.copy(alpha = 0.55f).toArgb(),
            fromMillis = row.fromMillis,
            toMillis = row.toMillis,
            strokePx = 1.6f * density,
        )
    }
    Image(
        provider = ImageProvider(bitmap),
        contentDescription = null,
        contentScale = ContentScale.FillBounds,
        modifier = modifier.padding(start = StockSlots.GAP.dp).height(heightDp.dp),
    )
}

@Composable
private fun Message(title: String, body: String, palette: WidgetPalette, modifier: GlanceModifier = GlanceModifier) {
    Column(modifier = modifier.fillMaxWidth().padding(top = 6.dp)) {
        Text(
            text = title,
            style = TextStyle(color = ColorProvider(palette.onBackground), fontSize = 12.sp, fontWeight = FontWeight.Bold),
        )
        Text(
            text = body,
            maxLines = 3,
            style = TextStyle(color = ColorProvider(palette.muted), fontSize = 11.sp),
        )
    }
}
