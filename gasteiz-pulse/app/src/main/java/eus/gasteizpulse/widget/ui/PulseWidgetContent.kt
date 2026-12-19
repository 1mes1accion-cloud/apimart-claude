package eus.gasteizpulse.widget.ui

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.glance.GlanceModifier
import androidx.glance.appwidget.cornerRadius
import androidx.glance.background
import androidx.glance.layout.Box
import androidx.glance.layout.Column
import androidx.glance.layout.Row
import androidx.glance.layout.fillMaxHeight
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.padding
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.widget.PulseView
import eus.gasteizpulse.widget.SizeClass
import eus.gasteizpulse.widget.ideas.IdeaCard
import eus.gasteizpulse.widget.ideas.IdeaWidgetData
import eus.gasteizpulse.widget.tasks.TasksCard
import eus.gasteizpulse.widget.tasks.TasksWidgetData
import eus.gasteizpulse.widget.weather.FullBleedScene
import eus.gasteizpulse.widget.weather.WeatherArt
import eus.gasteizpulse.widget.weather.WeatherCard
import eus.gasteizpulse.widget.stocks.StocksCard
import eus.gasteizpulse.widget.stocks.StocksWidgetData
import eus.gasteizpulse.widget.weather.WeatherFocusView
import eus.gasteizpulse.widget.weather.WeatherRibbonView
import eus.gasteizpulse.widget.weather.WeatherSceneOverlay
import eus.gasteizpulse.widget.weather.WeatherSlots
import eus.gasteizpulse.widget.weather.WeatherWidgetData

/** Todo lo que necesita el widget para pintarse; se calcula fuera de la composición. */
data class WidgetModel(
    val size: SizeClass,
    /** Tamaño real del widget en dp (o el del punto de corte si no se conoce). */
    val widgetSize: DpSize,
    val view: PulseView,
    val viewIndex: Int,
    val viewCount: Int,
    val refreshLabel: String,
    val dateLabel: String,
    val palette: WidgetPalette,
    val weather: WeatherWidgetData,
    val tasks: TasksWidgetData,
    val stocks: StocksWidgetData,
    val idea: IdeaWidgetData,
)

/** Raíz del widget: fondo (o escena a sangre), cabecera y la vista actual. */
@Composable
fun PulseWidgetContent(context: Context, model: WidgetModel, art: WeatherArt) {
    val palette = model.palette
    val fullBleed = model.view == PulseView.WeatherScene
    Box(
        modifier = GlanceModifier
            .fillMaxSize()
            .cornerRadius(24.dp)
            .background(palette.background),
    ) {
        if (fullBleed) FullBleedScene(model.weather, art, model.widgetSize)
        Column(modifier = GlanceModifier.fillMaxSize()) {
            val title = when (model.size) {
                SizeClass.SMALL -> "GASTEIZ"
                else -> "GASTEIZ PULSE · ${model.dateLabel}"
            }
            PulseHeader(
                title = title,
                viewIndex = model.viewIndex,
                viewCount = model.viewCount,
                refreshLabel = model.refreshLabel,
                palette = palette,
                compact = model.size == SizeClass.SMALL,
            )
            val body = GlanceModifier.fillMaxWidth().defaultWeight()
                .padding(start = WeatherSlots.BODY_PAD.dp, end = WeatherSlots.BODY_PAD.dp, bottom = WeatherSlots.BODY_PAD.dp)
            Body(context, model, art, body)
        }
    }
}

@Composable
private fun Body(context: Context, model: WidgetModel, art: WeatherArt, body: GlanceModifier) {
    val palette = model.palette
    val size = model.widgetSize
    when (val view = model.view) {
        PulseView.WeatherScene -> WeatherSceneOverlay(context, model.weather, art, size, body)
        PulseView.WeatherRibbon -> WeatherRibbonView(context, model.weather, art, palette, size, body)

        is PulseView.Single -> ModuleSlot(context, model, art, view.module, WeatherSlots.wideCard(size), body)

        is PulseView.Focus -> when (view.module) {
            PulseModule.WEATHER -> WeatherFocusView(context, model.weather, art, palette, size, body)
            PulseModule.TASKS -> TasksCard(context, model.tasks, palette, WeatherSlots.wideCard(size), body)
            PulseModule.STOCKS -> StocksCard(context, model.stocks, palette, WeatherSlots.wideCard(size), body)
            PulseModule.IDEA -> IdeaCard(context, model.idea, palette, WeatherSlots.wideCard(size), body)
        }

        is PulseView.Duo -> Row(modifier = body) {
            val card = WeatherSlots.duoCard(size)
            ModuleSlot(context, model, art, view.primary, card, GlanceModifier.defaultWeight().fillMaxHeight())
            ModuleSlot(context, model, art, view.secondary, card, GlanceModifier.defaultWeight().fillMaxHeight())
        }

        is PulseView.Panel -> PanelLayout(context, model, art, view.modules, body)
    }
}

/** Un módulo dentro de un hueco, con el tamaño de su tarjeta. */
@Composable
private fun ModuleSlot(
    context: Context,
    model: WidgetModel,
    art: WeatherArt,
    module: PulseModule,
    cardSize: DpSize,
    modifier: GlanceModifier,
) {
    when (module) {
        PulseModule.WEATHER -> WeatherCard(context, model.weather, art, cardSize, modifier)
        PulseModule.TASKS -> TasksCard(context, model.tasks, model.palette, cardSize, modifier)
        PulseModule.STOCKS -> StocksCard(context, model.stocks, model.palette, cardSize, modifier)
        PulseModule.IDEA -> IdeaCard(context, model.idea, model.palette, cardSize, modifier)
    }
}

/**
 * Panel grande: el primer módulo ocupa una franja completa arriba y el resto se
 * reparte debajo (de dos en dos), siguiendo el orden elegido.
 */
@Composable
private fun PanelLayout(
    context: Context,
    model: WidgetModel,
    art: WeatherArt,
    modules: List<PulseModule>,
    modifier: GlanceModifier,
) {
    Column(modifier = modifier) {
        val hero = modules.first()
        val rest = modules.drop(1)
        ModuleSlot(
            context, model, art, hero,
            WeatherSlots.panelCard(model.widgetSize, modules.size, hero = true),
            GlanceModifier.fillMaxWidth().defaultWeight(),
        )
        rest.chunked(2).forEach { pair ->
            Row(modifier = GlanceModifier.fillMaxWidth().defaultWeight()) {
                pair.forEach { module ->
                    ModuleSlot(
                        context, model, art, module,
                        WeatherSlots.panelCard(model.widgetSize, modules.size, hero = pair.size == 1),
                        GlanceModifier.defaultWeight().fillMaxHeight(),
                    )
                }
            }
        }
    }
}
