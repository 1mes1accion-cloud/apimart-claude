package eus.gasteizpulse.ui.weather

import android.graphics.Bitmap
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material3.Card
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilterChip
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shadow
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import eus.gasteizpulse.R
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.weather.DayPoint
import eus.gasteizpulse.domain.weather.HourPoint
import eus.gasteizpulse.domain.weather.TemperatureColor
import eus.gasteizpulse.domain.weather.TemperatureFormat
import eus.gasteizpulse.domain.weather.WeatherCondition
import eus.gasteizpulse.domain.weather.WeatherUi
import eus.gasteizpulse.render.DisplayText
import eus.gasteizpulse.render.RibbonRenderer
import eus.gasteizpulse.render.RibbonStyle
import eus.gasteizpulse.render.SceneRenderer
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.ui.theme.largeText
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.time.LocalDate
import java.time.LocalDateTime
import java.time.format.DateTimeFormatter
import java.time.format.TextStyle as JavaTextStyle
import java.util.Locale
import kotlin.math.roundToInt

private val Display = FontFamily(Font(R.font.space_grotesk_bold, FontWeight.Bold))
private val Grotesk = FontFamily(Font(R.font.space_grotesk_medium, FontWeight.Medium))
private val ES = Locale.forLanguageTag("es-ES")
private val HOUR = DateTimeFormatter.ofPattern("HH:mm")

/** Previsión detallada: escena grande, datos de ahora, 24 horas y 7 días. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun WeatherScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    val vm: WeatherViewModel = viewModel(factory = WeatherViewModel.factory(context.appContainer))
    val state by vm.state.collectAsStateWithLifecycle()

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Tiempo en Vitoria-Gasteiz") },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                },
                actions = {
                    if (state.refreshing) {
                        CircularProgressIndicator(Modifier.padding(12.dp).width(24.dp), strokeWidth = 2.dp)
                    } else {
                        IconButton(onClick = vm::refresh) {
                            Icon(Icons.Filled.Refresh, contentDescription = "Actualizar")
                        }
                    }
                },
            )
        },
    ) { padding ->
        val ui = state.ui ?: return@Scaffold
        LazyColumn(
            modifier = Modifier.fillMaxSize().padding(padding),
            contentPadding = PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
        ) {
            item { SceneHeader(ui, state.style) }
            item { StylePicker(state.style, vm::setStyle) }
            item { NowCard(ui) }
            if (ui.ribbon.size >= 2) item { RibbonCard(ui.ribbon) }
            state.snapshot?.let { snapshot ->
                val now = state.now ?: LocalDateTime.now()
                val next24 = snapshot.hoursFrom(now, 24)
                if (next24.isNotEmpty()) item { HoursCard(next24) }
                if (snapshot.daily.isNotEmpty()) item { DaysCard(snapshot.daily, now.toLocalDate()) }
            }
            item { Footer(state) }
        }
    }
}

@Composable
private fun SceneHeader(ui: WeatherUi, style: SceneStyle) {
    // Los textos van sobre la escena y miden en sp: con letra grande la escena crece para que quepan sin recortarse.
    val extra = (LocalDensity.current.fontScale - 1f).coerceIn(0f, 1.5f)
    BoxWithConstraints(
        Modifier
            .fillMaxWidth()
            .height((260 + 100 * extra).dp)
            .clip(RoundedCornerShape(28.dp))
            .semantics { contentDescription = ui.description },
    ) {
        val density = LocalDensity.current
        val widthPx = with(density) { maxWidth.toPx() }.roundToInt()
        val heightPx = with(density) { maxHeight.toPx() }.roundToInt()
        val bitmap by produceState<Bitmap?>(null, ui.scene, style, widthPx, heightPx) {
            value = withContext(Dispatchers.Default) { SceneRenderer.render(ui.scene, widthPx, heightPx, style) }
        }
        bitmap?.let {
            Image(it.asImageBitmap(), contentDescription = null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
        }
        Column(Modifier.align(Alignment.BottomStart).padding(20.dp)) {
            Text(
                ui.temperatureText,
                style = TextStyle(
                    fontFamily = Display,
                    fontSize = 84.sp,
                    lineHeight = 84.sp,
                    letterSpacing = (-2).sp,
                    color = Color(ui.temperatureArgb),
                    shadow = Shadow(Color(0x66000000), blurRadius = 12f),
                ),
            )
            Text(
                "${ui.conditionLabel} · ${ui.feelsLikeText}",
                color = Color.White,
                style = MaterialTheme.typography.titleMedium,
            )
            Text(ui.phrase, color = Color(0xE6FFFFFF), style = MaterialTheme.typography.bodyLarge)
        }
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun StylePicker(current: SceneStyle, onSelect: (SceneStyle) -> Unit) {
    // FlowRow: con letra grande los chips pasan a la línea siguiente en vez de apretarse y partir la palabra.
    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
        SceneStyle.entries.forEach { style ->
            FilterChip(selected = style == current, onClick = { onSelect(style) }, label = { Text(style.label) })
        }
    }
}

@Composable
private fun NowCard(ui: WeatherUi) {
    val c = ui.conditions
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            val stats = listOf(
                "Sensación" to ui.feelsLikeText.removePrefix("Sensación "),
                "Humedad" to ui.humidityText,
                "Hoy" to ui.minMaxText.ifBlank { "—" },
                "Viento" to ui.windText,
                "Rachas" to (c?.let { "${it.windGusts.roundToInt()} km/h" } ?: "—"),
                "Sol" to "${ui.sunriseText} – ${ui.sunsetText}",
            )
            // Tres columnas; con letra grande, dos (si no, "Sensación" se parte en dos líneas).
            stats.chunked(if (largeText()) 2 else 3).forEach { rowStats ->
                Row(Modifier.fillMaxWidth()) {
                    rowStats.forEach { (label, value) -> Stat(label, value, Modifier.weight(1f)) }
                }
            }
            if (c?.fromForecast == true) {
                Text(
                    "Sin datos recientes: lo de ahora sale de la previsión por horas.",
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        }
    }
}

@Composable
private fun Stat(label: String, value: String, modifier: Modifier) {
    Column(modifier) {
        Text(label, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
        Text(value, style = MaterialTheme.typography.titleMedium.copy(fontFamily = Grotesk))
    }
}

/** La misma cinta del widget, pintada con el mismo código. */
@Composable
private fun RibbonCard(hours: List<HourPoint>) {
    val context = LocalContext.current
    val density = LocalDensity.current.density
    val fontScale = LocalDensity.current.fontScale
    val text = MaterialTheme.colorScheme.onSurface.toArgb()
    val muted = MaterialTheme.colorScheme.onSurfaceVariant.toArgb()
    val drop = Color(0xFF4FA3F7).toArgb()
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Text("Próximas 12 horas", style = MaterialTheme.typography.titleMedium)
            Spacer(Modifier.height(8.dp))
            Canvas(Modifier.fillMaxWidth().height(130.dp)) {
                drawIntoCanvas {
                    RibbonRenderer.draw(
                        it.nativeCanvas, hours, size.width, size.height,
                        RibbonStyle(text, muted, drop, DisplayText.typeface(context, R.font.space_grotesk_medium), density, fontScale),
                    )
                }
            }
        }
    }
}

@Composable
private fun HoursCard(hours: List<HourPoint>) {
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(vertical = 16.dp)) {
            Text("Próximas 24 horas", style = MaterialTheme.typography.titleMedium, modifier = Modifier.padding(horizontal = 16.dp))
            Spacer(Modifier.height(8.dp))
            LazyRow(contentPadding = PaddingValues(horizontal = 12.dp), horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                items(hours, key = { it.time }) { hour ->
                    Column(
                        Modifier.width(52.dp).semantics {
                            contentDescription = "${hour.dateTime.hour} horas: ${TemperatureFormat.degrees(hour.temperature)}, " +
                                "${hour.condition.label}, lluvia ${hour.rainChance} %"
                        },
                        horizontalAlignment = Alignment.CenterHorizontally,
                    ) {
                        Text("${hour.dateTime.hour}h", style = MaterialTheme.typography.labelMedium)
                        Text(hour.condition.emoji(isDay = hour.dateTime.hour in 8..18), fontSize = 22.sp)
                        Text(
                            TemperatureFormat.degrees(hour.temperature),
                            style = MaterialTheme.typography.titleSmall.copy(fontFamily = Grotesk),
                        )
                        Text(
                            if (hour.rainChance >= 10) "${hour.rainChance}%" else " ",
                            style = MaterialTheme.typography.labelSmall,
                            color = if (hour.rainChance >= 30) Color(0xFF3D8BE0) else MaterialTheme.colorScheme.onSurfaceVariant,
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun DaysCard(days: List<DayPoint>, today: LocalDate) {
    val weekMin = days.minOf { it.temperatureMin }
    val weekMax = days.maxOf { it.temperatureMax }
    val range = (weekMax - weekMin).coerceAtLeast(1.0)
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            Text("Próximos 7 días", style = MaterialTheme.typography.titleMedium)
            days.forEach { day ->
                val date = day.localDate
                val name = when (date) {
                    today -> "Hoy"
                    today.plusDays(1) -> "Mañana"
                    else -> date.dayOfWeek.getDisplayName(JavaTextStyle.SHORT, ES).replace(".", "") + " ${date.dayOfMonth}"
                }
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier.semantics {
                        contentDescription = "$name: ${day.condition.label}, mínima ${TemperatureFormat.degrees(day.temperatureMin)}, " +
                            "máxima ${TemperatureFormat.degrees(day.temperatureMax)}, lluvia ${day.precipitationProbabilityMax} %"
                    },
                ) {
                    Text(name, modifier = Modifier.width(72.dp), style = MaterialTheme.typography.bodyLarge)
                    Text(day.condition.emoji(isDay = true), fontSize = 20.sp, modifier = Modifier.width(32.dp))
                    Text(
                        if (day.precipitationProbabilityMax >= 20) "${day.precipitationProbabilityMax}%" else "",
                        modifier = Modifier.width(40.dp),
                        style = MaterialTheme.typography.labelMedium,
                        color = Color(0xFF3D8BE0),
                    )
                    Text(
                        TemperatureFormat.degrees(day.temperatureMin),
                        modifier = Modifier.width(36.dp),
                        style = MaterialTheme.typography.bodyMedium.copy(fontFamily = Grotesk),
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                    // Barra de rango: dónde cae el día dentro de la semana.
                    Box(Modifier.weight(1f).height(8.dp).clip(RoundedCornerShape(4.dp)).background(MaterialTheme.colorScheme.surfaceVariant)) {
                        val start = ((day.temperatureMin - weekMin) / range).toFloat()
                        val end = ((day.temperatureMax - weekMin) / range).toFloat()
                        Row(Modifier.fillMaxSize()) {
                            if (start > 0f) Spacer(Modifier.weight(start))
                            Box(
                                Modifier
                                    .weight((end - start).coerceAtLeast(0.05f))
                                    .fillMaxSize()
                                    .clip(RoundedCornerShape(4.dp))
                                    .background(
                                        Brush.horizontalGradient(
                                            listOf(Color(TemperatureColor.argb(day.temperatureMin)), Color(TemperatureColor.argb(day.temperatureMax))),
                                        ),
                                    ),
                            )
                            if (end < 1f) Spacer(Modifier.weight(1f - end))
                        }
                    }
                    Text(
                        TemperatureFormat.degrees(day.temperatureMax),
                        modifier = Modifier.width(40.dp).padding(start = 8.dp),
                        style = MaterialTheme.typography.bodyMedium.copy(fontFamily = Grotesk),
                    )
                }
            }
        }
    }
}

@Composable
private fun Footer(state: WeatherScreenState) {
    Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
        state.fetchedAt?.let {
            Text(
                "Actualizado a las ${HOUR.format(it.atZone(java.time.ZoneId.of("Europe/Madrid")))}",
                style = MaterialTheme.typography.bodySmall,
            )
        }
        state.lastError?.let {
            Text(
                "Último intento fallido: $it. Se muestran los últimos datos guardados.",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.error,
            )
        }
        Text(
            "Datos meteorológicos de Open-Meteo.com (CC BY 4.0).",
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
    }
}

/** Emoji del estado, para listas (en el widget manda la escena). */
fun WeatherCondition.emoji(isDay: Boolean): String = when (this) {
    WeatherCondition.CLEAR -> if (isDay) "☀️" else "🌙"
    WeatherCondition.MAINLY_CLEAR -> if (isDay) "🌤️" else "🌙"
    WeatherCondition.PARTLY_CLOUDY -> "⛅"
    WeatherCondition.OVERCAST -> "☁️"
    WeatherCondition.FOG, WeatherCondition.RIME_FOG -> "🌫️"
    WeatherCondition.DRIZZLE_LIGHT, WeatherCondition.DRIZZLE, WeatherCondition.DRIZZLE_DENSE,
    WeatherCondition.SHOWERS_LIGHT -> "🌦️"
    WeatherCondition.RAIN_LIGHT, WeatherCondition.RAIN, WeatherCondition.RAIN_HEAVY,
    WeatherCondition.SHOWERS, WeatherCondition.SHOWERS_VIOLENT -> "🌧️"
    WeatherCondition.FREEZING_DRIZZLE, WeatherCondition.FREEZING_RAIN -> "🧊"
    WeatherCondition.SNOW_LIGHT, WeatherCondition.SNOW, WeatherCondition.SNOW_HEAVY,
    WeatherCondition.SNOW_GRAINS, WeatherCondition.SNOW_SHOWERS -> "❄️"
    WeatherCondition.THUNDERSTORM, WeatherCondition.THUNDERSTORM_HAIL -> "⛈️"
}
