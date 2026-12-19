package eus.gasteizpulse.widget.weather

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.glance.GlanceModifier
import androidx.glance.Image
import androidx.glance.ImageProvider
import androidx.glance.action.clickable
import androidx.glance.appwidget.action.actionStartActivity
import androidx.glance.appwidget.cornerRadius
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
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.weather.WeatherUi
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.widget.ui.CardFrame
import eus.gasteizpulse.widget.ui.OnScene
import eus.gasteizpulse.widget.ui.OnSceneMuted
import eus.gasteizpulse.widget.ui.Text
import eus.gasteizpulse.widget.ui.WidgetTheme
import eus.gasteizpulse.widget.ui.openIntent

/** Sobre la escena el texto siempre es claro: la escena lleva degradados oscuros. */

/** Datos del tiempo que necesitan las vistas del widget. */
data class WeatherWidgetData(
    val ui: WeatherUi,
    val style: SceneStyle,
    /** "hace 3 h" si los datos son viejos (indicador sutil de desactualizado). */
    val staleLabel: String?,
)

/**
 * Tarjeta con la escena de fondo, la temperatura grande, el estado y la frase.
 * Un toque abre la previsión detallada en la app.
 */
@Composable
fun WeatherCard(
    context: Context,
    data: WeatherWidgetData,
    art: WeatherArt,
    theme: WidgetTheme,
    cardSize: DpSize,
    modifier: GlanceModifier = GlanceModifier,
    maxTemperatureDp: Float = 50f,
) {
    val ui = data.ui
    val scene = remember(ui.scene, cardSize, data.style) { art.scene(ui, cardSize, data.style) }
    val tempHeight = WeatherSlots.temperatureHeight(cardSize, maxTemperatureDp)
    val compact = cardSize.height.value < 96f
    CardFrame(theme, modifier) { innerRadius ->
        Box(
            modifier = GlanceModifier
                .fillMaxSize()
                .cornerRadius(innerRadius.dp)
                .clickable(actionStartActivity(openIntent(context, PulseModule.WEATHER)))
                .semantics { contentDescription = ui.description },
        ) {
            Image(
                provider = ImageProvider(scene),
                contentDescription = null,
                contentScale = ContentScale.Crop,
                modifier = GlanceModifier.fillMaxSize(),
            )
            Column(
                modifier = GlanceModifier.fillMaxSize().padding(horizontal = 10.dp, vertical = 8.dp),
                verticalAlignment = Alignment.Bottom,
            ) {
                TemperatureRow(ui, art, tempHeight, data.staleLabel)
                if (!compact || cardSize.width.value > 200f) {
                    PhraseText(ui.phrase, OnScene, maxLines = if (compact) 1 else 2)
                }
            }
        }
    }
}

/** Contenido del pequeño a sangre: la escena la pinta la raíz del widget. */
@Composable
fun WeatherSceneOverlay(
    context: Context,
    data: WeatherWidgetData,
    art: WeatherArt,
    widgetSize: DpSize,
    modifier: GlanceModifier,
) {
    val ui = data.ui
    val tempHeight = (widgetSize.height.value * 0.34f).coerceIn(30f, 60f)
    Column(
        modifier = modifier
            .clickable(actionStartActivity(openIntent(context, PulseModule.WEATHER)))
            .semantics { contentDescription = ui.description }
            .padding(start = 6.dp, end = 6.dp, bottom = 4.dp),
        verticalAlignment = Alignment.Bottom,
    ) {
        TemperatureRow(ui, art, tempHeight, data.staleLabel)
        PhraseText(ui.phrase, OnScene, maxLines = 2)
    }
}

/** Escena a sangre que ocupa todo el widget (vista pequeña principal). */
@Composable
fun FullBleedScene(data: WeatherWidgetData, art: WeatherArt, widgetSize: DpSize) {
    val scene = remember(data.ui.scene, widgetSize, data.style) { art.scene(data.ui, widgetSize, data.style) }
    Image(
        provider = ImageProvider(scene),
        contentDescription = null,
        contentScale = ContentScale.Crop,
        modifier = GlanceModifier.fillMaxSize(),
    )
}

/** Vista "cinta" del pequeño: temperatura, estado, 12 horas y la frase. */
@Composable
fun WeatherRibbonView(
    context: Context,
    data: WeatherWidgetData,
    art: WeatherArt,
    theme: WidgetTheme,
    widgetSize: DpSize,
    modifier: GlanceModifier,
) {
    val ui = data.ui
    val ribbonSize = WeatherSlots.smallRibbon(widgetSize, theme.metrics)
    val ribbon = remember(ui.ribbon, ribbonSize, theme) { art.ribbon(ui, ribbonSize, theme) }
    Column(
        modifier = modifier
            .clickable(actionStartActivity(openIntent(context, PulseModule.WEATHER)))
            .semantics { contentDescription = ui.description }
            .padding(horizontal = 4.dp),
    ) {
        Row(
            modifier = GlanceModifier.fillMaxWidth().height(WeatherSlots.SMALL_TOP_ROW.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            val temp = remember(ui.temperatureText, ui.temperatureArgb, theme.background) {
                art.temperature(ui, 30f, background = theme.background.copy(alpha = 1f))
            }
            Image(
                provider = ImageProvider(temp.bitmap),
                contentDescription = null,
                modifier = GlanceModifier.size(temp.widthDp.dp, temp.heightDp.dp),
            )
            Spacer(GlanceModifier.width(6.dp))
            Column {
                SmallText(ui.conditionLabel, theme.onBackground, bold = true)
                SmallText(ui.feelsLikeText, theme.muted)
            }
        }
        if (ui.ribbon.size >= 2) {
            Image(
                provider = ImageProvider(ribbon),
                contentDescription = ribbonDescription(ui),
                contentScale = ContentScale.Fit,
                modifier = GlanceModifier.fillMaxWidth().defaultWeight(),
            )
        } else {
            Box(GlanceModifier.fillMaxWidth().defaultWeight(), contentAlignment = Alignment.Center) {
                SmallText("Sin previsión todavía", theme.muted)
            }
        }
        PhraseText(ui.phrase, theme.onBackground, maxLines = 1, size = 11f)
    }
}

/** Vista ampliada del grande: tarjeta con escena, fila de datos y cinta de 12 horas. */
@Composable
fun WeatherFocusView(
    context: Context,
    data: WeatherWidgetData,
    art: WeatherArt,
    theme: WidgetTheme,
    widgetSize: DpSize,
    modifier: GlanceModifier,
) {
    val ui = data.ui
    val cardSize = WeatherSlots.focusCard(widgetSize, theme.metrics)
    val ribbonSize = WeatherSlots.focusRibbon(widgetSize, theme.metrics)
    val ribbon = remember(ui.ribbon, ribbonSize, theme) { art.ribbon(ui, ribbonSize, theme) }
    Column(modifier = modifier) {
        WeatherCard(
            context = context,
            data = data,
            art = art,
            theme = theme,
            cardSize = cardSize,
            modifier = GlanceModifier.fillMaxWidth().height((cardSize.height.value + theme.metrics.cardGap * 2).dp),
            maxTemperatureDp = 64f,
        )
        Row(
            modifier = GlanceModifier.fillMaxWidth().height(WeatherSlots.DETAILS_ROW.dp).padding(horizontal = 8.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Stat("Sensación", ui.feelsLikeText.removePrefix("Sensación "), theme, GlanceModifier.defaultWeight())
            Stat("Humedad", ui.humidityText, theme, GlanceModifier.defaultWeight())
            Stat("Viento", ui.windText, theme, GlanceModifier.defaultWeight())
            Stat("Sol", "${ui.sunriseText}–${ui.sunsetText}", theme, GlanceModifier.defaultWeight())
        }
        if (ui.ribbon.size >= 2) {
            Image(
                provider = ImageProvider(ribbon),
                contentDescription = ribbonDescription(ui),
                contentScale = ContentScale.Fit,
                modifier = GlanceModifier
                    .fillMaxWidth()
                    .defaultWeight()
                    .padding(horizontal = 8.dp)
                    .clickable(actionStartActivity(openIntent(context, PulseModule.WEATHER))),
            )
        }
    }
}

@Composable
private fun TemperatureRow(ui: WeatherUi, art: WeatherArt, heightDp: Float, staleLabel: String?) {
    val temp = remember(ui.temperatureText, ui.temperatureArgb, heightDp) { art.temperature(ui, heightDp) }
    Row(verticalAlignment = Alignment.Bottom) {
        Image(
            provider = ImageProvider(temp.bitmap),
            contentDescription = null,
            modifier = GlanceModifier.size(temp.widthDp.dp, temp.heightDp.dp),
        )
        Spacer(GlanceModifier.width(4.dp))
        Column(modifier = GlanceModifier.padding(bottom = (heightDp * 0.12f).dp)) {
            SmallText(ui.conditionLabel, OnScene, bold = true)
            // Si los datos son viejos, el aviso va primero: es lo que no debe cortarse.
            val second = listOfNotNull(staleLabel, ui.minMaxText.ifBlank { null }).joinToString(" · ")
            if (second.isNotEmpty()) SmallText(second, OnSceneMuted)
        }
    }
}

@Composable
private fun Stat(label: String, value: String, theme: WidgetTheme, modifier: GlanceModifier) {
    Column(modifier = modifier) {
        Text(
            text = label,
            maxLines = 1,
            style = TextStyle(color = ColorProvider(theme.muted), fontSize = 10.sp),
        )
        Text(
            text = value,
            maxLines = 1,
            style = TextStyle(color = ColorProvider(theme.onBackground), fontSize = 12.sp, fontWeight = FontWeight.Bold),
        )
    }
}

@Composable
private fun SmallText(text: String, color: Color, bold: Boolean = false) {
    Text(
        text = text,
        maxLines = 1,
        style = TextStyle(
            color = ColorProvider(color),
            fontSize = 11.sp,
            fontWeight = if (bold) FontWeight.Bold else FontWeight.Normal,
        ),
    )
}

@Composable
private fun PhraseText(text: String, color: Color, maxLines: Int, size: Float = 12f) {
    Text(
        text = text,
        maxLines = maxLines,
        style = TextStyle(color = ColorProvider(color), fontSize = size.sp, fontWeight = FontWeight.Medium),
    )
}

/** Resumen de la cinta para lectores de pantalla. */
private fun ribbonDescription(ui: WeatherUi): String {
    val hours = ui.ribbon
    if (hours.isEmpty()) return "Sin previsión"
    val min = hours.minOf { it.temperature }
    val max = hours.maxOf { it.temperature }
    val wettest = hours.maxBy { it.rainChance }
    return "Próximas ${hours.size} horas: entre ${Math.round(min)} y ${Math.round(max)} grados. " +
        "Máxima probabilidad de lluvia ${wettest.rainChance} % a las ${wettest.dateTime.hour}."
}
