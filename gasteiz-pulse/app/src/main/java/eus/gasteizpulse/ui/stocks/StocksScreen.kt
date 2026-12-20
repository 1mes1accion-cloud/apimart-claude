package eus.gasteizpulse.ui.stocks

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SegmentedButton
import androidx.compose.material3.SegmentedButtonDefaults
import androidx.compose.material3.SingleChoiceSegmentedButtonRow
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.role
import androidx.compose.ui.semantics.selected
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.data.stocks.ChartData
import eus.gasteizpulse.data.stocks.ChartResult
import eus.gasteizpulse.domain.stocks.ChartRange
import eus.gasteizpulse.domain.stocks.NyseCalendar
import eus.gasteizpulse.domain.stocks.StockFormat
import eus.gasteizpulse.ui.theme.largeText
import eus.gasteizpulse.widget.RefreshLabel
import eus.gasteizpulse.widget.stocks.STOCKS_DISCLAIMER
import eus.gasteizpulse.widget.stocks.StockRowData
import eus.gasteizpulse.widget.stocks.StocksWidgetData
import java.time.Duration
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.util.Locale

private val UP = Color(0xFF1E9E5A)
private val DOWN = Color(0xFFD64541)
private val ES = Locale.forLanguageTag("es-ES")

private fun trendColor(change: Double?, neutral: Color) = when {
    change == null || change == 0.0 -> neutral
    change > 0 -> UP
    else -> DOWN
}

/** Bolsa: estado del mercado, los cuatro valores y el gráfico 1D/5D/1M del elegido. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun StocksScreen(symbol: String?, onBack: () -> Unit, onOpenSettings: () -> Unit) {
    val context = LocalContext.current
    val container = context.appContainer
    val vm: StocksViewModel = viewModel(factory = StocksViewModel.factory(container, symbol))
    val state by vm.state.collectAsStateWithLifecycle()
    val market = state.market

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Bolsa") },
                navigationIcon = {
                    IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver") }
                },
                actions = {
                    if (market?.hasKey == true) {
                        if (state.refreshing) {
                            CircularProgressIndicator(Modifier.padding(12.dp).size(24.dp), strokeWidth = 2.dp)
                        } else {
                            IconButton(onClick = { vm.refresh() }) { Icon(Icons.Filled.Refresh, contentDescription = "Actualizar cotizaciones") }
                        }
                    }
                },
            )
        },
    ) { padding ->
        if (market == null) return@Scaffold
        LazyColumn(
            modifier = Modifier.padding(padding),
            contentPadding = PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(14.dp),
        ) {
            item { MarketStatusRow(market) }
            if (!market.hasKey) {
                item {
                    KeyCard(
                        title = "Conecta la bolsa (gratis)",
                        body = "Las cotizaciones vienen de Finnhub. Crea una cuenta gratuita, copia tu clave y pégala " +
                            "en Ajustes → Claves de API. Se guarda cifrada en el móvil.",
                        url = ApiSecret.FINNHUB.helpUrl,
                        onOpenSettings = onOpenSettings,
                    )
                }
            }
            item {
                TickerGrid(market.rows, state.selected.symbol, onSelect = { row -> vm.select(row.ticker) })
            }
            val row = market.rows.first { it.ticker == state.selected }
            item {
                DetailCard(
                    row = row,
                    range = state.range,
                    chart = state.chart,
                    zone = container.zone,
                    onRange = vm::setRange,
                    onOpenSettings = onOpenSettings,
                )
            }
            item { Footer(market, state.fetchedAt, container.clock.instant()) }
        }
    }
}

@Composable
private fun MarketStatusRow(market: StocksWidgetData) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        Box(Modifier.size(10.dp).background(if (market.isOpen) UP else MaterialTheme.colorScheme.outline, CircleShape))
        Spacer(Modifier.width(8.dp))
        Text("NYSE · ${market.statusLabel}", style = MaterialTheme.typography.titleSmall)
    }
}

@Composable
private fun KeyCard(title: String, body: String, url: String, onOpenSettings: () -> Unit) {
    val context = LocalContext.current
    Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.secondaryContainer)) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Text(title, style = MaterialTheme.typography.titleMedium)
            Text(body, style = MaterialTheme.typography.bodyMedium)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = { context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(url))) }) { Text("Conseguir clave") }
                Button(onClick = onOpenSettings) { Text("Ir a Ajustes") }
            }
        }
    }
}

@Composable
private fun TickerGrid(rows: List<StockRowData>, selected: String, onSelect: (StockRowData) -> Unit) {
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        rows.chunked(2).forEach { pair ->
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                pair.forEach { row ->
                    TickerCard(row, row.ticker.symbol == selected, onClick = { onSelect(row) }, modifier = Modifier.weight(1f))
                }
            }
        }
    }
}

@Composable
private fun TickerCard(row: StockRowData, isSelected: Boolean, onClick: () -> Unit, modifier: Modifier) {
    val quote = row.quote
    val color = trendColor(quote?.change, MaterialTheme.colorScheme.outline)
    val shape = RoundedCornerShape(16.dp)
    Column(
        modifier = modifier
            .background(MaterialTheme.colorScheme.surfaceContainer, shape)
            .then(if (isSelected) Modifier.border(2.dp, MaterialTheme.colorScheme.primary, shape) else Modifier)
            .clickable(onClick = onClick)
            .semantics {
                role = Role.Tab
                selected = isSelected
                contentDescription = quote?.let {
                    "${row.ticker.company}, ${StockFormat.price(it.price)}, ${StockFormat.percent(it.changePercent)}"
                } ?: "${row.ticker.company}, sin datos"
            }
            .padding(12.dp),
    ) {
        val symbol: @Composable (Modifier) -> Unit = {
            Text(row.ticker.symbol, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, modifier = it)
        }
        val percent: @Composable () -> Unit = {
            Text(quote?.let { StockFormat.percent(it.changePercent) } ?: "—", color = color, style = MaterialTheme.typography.labelLarge)
        }
        if (largeText()) {
            // Con letra grande no caben el símbolo y el % en la misma línea: el símbolo se partiría (BAB/A).
            symbol(Modifier)
            percent()
        } else {
            Row(verticalAlignment = Alignment.CenterVertically) {
                symbol(Modifier.weight(1f))
                percent()
            }
        }
        Text(row.ticker.company, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        Spacer(Modifier.height(6.dp))
        MiniSparkline(row, color, Modifier.fillMaxWidth().height(32.dp))
        Spacer(Modifier.height(6.dp))
        Text(quote?.let { StockFormat.price(it.price) } ?: "—", style = MaterialTheme.typography.titleMedium)
    }
}

@Composable
private fun MiniSparkline(row: StockRowData, color: Color, modifier: Modifier) {
    val points = row.samples
    Canvas(modifier) {
        if (points.size < 2) return@Canvas
        val start = row.fromMillis ?: points.first().atMillis
        val end = maxOf(row.toMillis ?: points.last().atMillis, points.last().atMillis)
        val prices = points.map { it.price } + listOfNotNull(row.quote?.previousClose)
        val low = prices.min()
        val high = prices.max().let { if (it - low < 1e-9) low + 1 else it }
        fun x(at: Long) = size.width * ((at - start).toFloat() / (end - start).coerceAtLeast(1)).coerceIn(0f, 1f)
        fun y(p: Double) = size.height * (1f - ((p - low) / (high - low)).toFloat())
        val path = Path().apply {
            points.forEachIndexed { i, p -> if (i == 0) moveTo(x(p.atMillis), y(p.price)) else lineTo(x(p.atMillis), y(p.price)) }
        }
        drawPath(path, color, style = Stroke(width = 2.dp.toPx(), cap = StrokeCap.Round))
    }
}

@Composable
private fun DetailCard(
    row: StockRowData,
    range: ChartRange,
    chart: ChartState,
    zone: ZoneId,
    onRange: (ChartRange) -> Unit,
    onOpenSettings: () -> Unit,
) {
    val quote = row.quote
    val color = trendColor(quote?.change, MaterialTheme.colorScheme.outline)
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text("${row.ticker.company} · ${row.ticker.symbol}", style = MaterialTheme.typography.titleMedium)
            Row(verticalAlignment = Alignment.Bottom) {
                Text(quote?.let { StockFormat.price(it.price) } ?: "—", style = MaterialTheme.typography.displaySmall)
                Spacer(Modifier.width(10.dp))
                if (quote != null) {
                    Text(
                        "${StockFormat.change(quote.change)}  ${StockFormat.percent(quote.changePercent)}",
                        color = color,
                        style = MaterialTheme.typography.titleMedium,
                        modifier = Modifier.padding(bottom = 6.dp),
                    )
                }
            }

            SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                ChartRange.entries.forEachIndexed { i, r ->
                    SegmentedButton(
                        selected = r == range,
                        onClick = { onRange(r) },
                        shape = SegmentedButtonDefaults.itemShape(i, ChartRange.entries.size),
                        label = { Text(r.label) },
                    )
                }
            }

            Box(Modifier.fillMaxWidth().height(220.dp), contentAlignment = Alignment.Center) {
                when (chart) {
                    ChartState.Loading -> CircularProgressIndicator()
                    is ChartState.Shown -> when (val result = chart.result) {
                        is ChartResult.Ready -> ChartView(row, range, result.data, color, zone)
                        ChartResult.NeedsKey -> Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            Text(
                                "Para ver 5D y 1M añade una clave gratuita de Alpha Vantage en Ajustes.",
                                style = MaterialTheme.typography.bodyMedium,
                            )
                            Spacer(Modifier.height(8.dp))
                            OutlinedButton(onClick = onOpenSettings) { Text("Ir a Ajustes") }
                        }
                        is ChartResult.Unavailable -> Text(result.message, style = MaterialTheme.typography.bodyMedium)
                    }
                }
            }
            (chart as? ChartState.Shown)?.result?.let { it as? ChartResult.Ready }?.data?.let { data ->
                Text(
                    listOfNotNull(data.source, data.note).joinToString(" · "),
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }

            if (quote != null) {
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                    Stat("Apertura", quote.open)
                    Stat("Máximo", quote.high)
                    Stat("Mínimo", quote.low)
                    Stat("Cierre ant.", quote.previousClose)
                }
            }
        }
    }
}

@Composable
private fun ChartView(row: StockRowData, range: ChartRange, data: ChartData, color: Color, zone: ZoneId) {
    val byTime = range == ChartRange.DAY
    val session = data.points.lastOrNull()?.let { NyseCalendar.session(NyseCalendar.sessionDate(Instant.ofEpochMilli(it.atMillis))) }
    val format = when (range) {
        ChartRange.DAY -> DateTimeFormatter.ofPattern("H:mm", ES)
        ChartRange.WEEK -> DateTimeFormatter.ofPattern("EEE H:mm", ES)
        ChartRange.MONTH -> DateTimeFormatter.ofPattern("d MMM", ES)
    }
    val first = data.points.first().price
    val last = data.points.last().price
    PriceChart(
        points = data.points,
        baseline = data.baseline,
        lineColor = trendColor(if (byTime) row.quote?.change else last - first, color),
        labelColor = MaterialTheme.colorScheme.onSurfaceVariant,
        gridColor = MaterialTheme.colorScheme.outlineVariant,
        byTime = byTime,
        fromMillis = if (byTime) session?.open?.toEpochMilli() else null,
        toMillis = if (byTime) session?.close?.toEpochMilli() else null,
        timeLabel = { millis -> format.format(Instant.ofEpochMilli(millis).atZone(zone)).replace(".", "") },
        description = "Gráfico ${range.label} de ${row.ticker.company}: de ${StockFormat.price(first)} a ${StockFormat.price(last)}, " +
            "mínimo ${StockFormat.price(data.points.minOf { it.price })}, máximo ${StockFormat.price(data.points.maxOf { it.price })}",
        modifier = Modifier.fillMaxWidth().height(220.dp),
    )
}

@Composable
private fun Stat(label: String, value: Double) {
    Column {
        Text(label, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        Text(StockFormat.price(value), style = MaterialTheme.typography.bodyMedium)
    }
}

@Composable
private fun Footer(market: StocksWidgetData, fetchedAt: Instant?, now: Instant) {
    Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
        fetchedAt?.let {
            Text(
                "Actualizado ${RefreshLabel.age(Duration.between(it, now))}",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
        market.error?.let { Text(it, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.error) }
        Text(
            "$STOCKS_DISCLAIMER. Cotizaciones de Finnhub; gráficos 5D/1M de Alpha Vantage. Precios en dólares.",
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
    }
}
