package eus.gasteizpulse.widget.ideas

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.glance.GlanceModifier
import androidx.glance.action.clickable
import androidx.glance.appwidget.action.actionRunCallback
import androidx.glance.appwidget.action.actionStartActivity
import androidx.glance.appwidget.cornerRadius
import androidx.glance.background
import androidx.glance.layout.Alignment
import androidx.glance.layout.Box
import androidx.glance.layout.Column
import androidx.glance.layout.Row
import androidx.glance.layout.Spacer
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.height
import androidx.glance.layout.padding
import androidx.glance.layout.width
import androidx.glance.semantics.contentDescription
import androidx.glance.semantics.semantics
import androidx.glance.text.FontWeight
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.ideas.BusinessIdea
import eus.gasteizpulse.domain.ideas.Difficulty
import eus.gasteizpulse.widget.ui.Text
import eus.gasteizpulse.widget.ui.TextScale
import eus.gasteizpulse.widget.ui.ThemedCard
import eus.gasteizpulse.widget.ui.WidgetTheme
import eus.gasteizpulse.widget.ui.openIntent
import kotlin.math.ceil
import kotlin.math.max
import kotlin.math.min

/** Medidas del módulo (dp) para decidir qué secciones caben. */
private object IdeaSlots {
    const val HEADER = 24f
    const val ACTIONS = 28f
    const val GAP = 4f
    const val WIDE = 220f

    /** Alto de una línea respecto al tamaño de letra. */
    const val LINE_FACTOR = 1.35f

    /** Etiqueta de sección ("Problema"…) con su margen superior. */
    const val LABEL = 16f
    const val META = 16f
    const val BODY_SP = 11f
    const val BODY_LINE = 15f
    const val STEP_LINE = 14f

    /** Ancho medio de un carácter en em; algo holgado para contar con los cortes de palabra. */
    const val CHAR_EM = 0.52f
}

/** Secciones opcionales, en orden de prioridad (y de dibujo). */
internal enum class IdeaSection { META, PROBLEM, SOLUTION, STEPS, MONETIZATION, CUSTOMER }

/** Una sección que cabe y cuántas líneas (o pasos) se le dan. */
internal data class PlannedSection(val section: IdeaSection, val lines: Int)

/** Líneas que ocupará [text] con letra de [fontSp] en [widthDp] (estimación: Glance no mide texto). */
internal fun estimatedLines(text: String, fontSp: Float, widthDp: Float, charEm: Float = IdeaSlots.CHAR_EM): Int {
    val perLine = max(8, (widthDp / (fontSp * charEm)).toInt())
    return max(1, ceil(text.length / perLine.toFloat()).toInt())
}

private fun difficultyColor(level: Difficulty, theme: WidgetTheme): Color = when (level) {
    Difficulty.LOW -> theme.positive
    Difficulty.MEDIUM -> theme.warning
    Difficulty.HIGH -> theme.negative
}

private fun titleSp(wide: Boolean) = if (wide) 16f else 13f
private fun titleMaxLines(wide: Boolean) = if (wide) 2 else 3
private fun textWidth(cardSize: DpSize, insetH: Float) = cardSize.width.value - insetH * 2

/** Qué se enseña de la idea: líneas del título y secciones que caben, en orden de prioridad. */
internal data class IdeaPlan(val titleLines: Int, val sections: List<PlannedSection>)

/**
 * Reparte el alto de la tarjeta: tras la cabecera y los botones, el nombre se queda con las
 * líneas que necesita (o las que caben) y luego se van metiendo secciones en orden de prioridad
 * con las líneas que pida su texto. Un párrafo largo puede quedarse en una línea y los pasos en
 * dos; en cuanto algo no cabe, se para, para no saltarse secciones importantes y enseñar otras
 * menos útiles.
 */
internal fun planIdea(
    cardSize: DpSize,
    wide: Boolean,
    idea: BusinessIdea?,
    fontScale: Float = 1f,
    /** Hueco entre el borde de la tarjeta y el contenido (lo marcan la densidad y el tema). */
    insetH: Float = 10f,
    insetV: Float = 8f,
    /** Ancho medio de un carácter en la tipografía elegida (la monoespaciada ocupa más). */
    charEm: Float = IdeaSlots.CHAR_EM,
): IdeaPlan {
    if (idea == null) return IdeaPlan(1, emptyList())
    val width = textWidth(cardSize, insetH)
    // Con la letra del sistema más grande, cada línea ocupa más y caben menos caracteres.
    val scale = fontScale.coerceIn(0.8f, 2f)
    val titleLine = titleSp(wide) * scale * IdeaSlots.LINE_FACTOR
    var left = cardSize.height.value - insetV * 2 - IdeaSlots.HEADER - IdeaSlots.ACTIONS - IdeaSlots.GAP * 2
    val wanted = min(titleMaxLines(wide), estimatedLines(idea.name, titleSp(wide) * scale, width, charEm))
    // Si no caben todas las líneas del nombre, se corta con puntos suspensivos en vez de pisar los botones.
    val titleLines = (left / titleLine).toInt().coerceIn(1, wanted)
    left -= titleLines * titleLine

    val planned = mutableListOf<PlannedSection>()
    for (section in IdeaSection.entries) {
        fun paragraph(text: String) = min(2, estimatedLines(text, IdeaSlots.BODY_SP * scale, width, charEm))
        val (lines, minimum) = when (section) {
            IdeaSection.META -> 1 to 1
            IdeaSection.PROBLEM -> paragraph(idea.problem) to 1
            IdeaSection.SOLUTION -> paragraph(idea.solution) to 1
            IdeaSection.MONETIZATION -> paragraph(idea.monetization) to 1
            IdeaSection.CUSTOMER -> paragraph(idea.idealCustomer) to 1
            IdeaSection.STEPS -> min(4, idea.steps.size) to min(2, idea.steps.size)
        }
        if (lines == 0) continue
        val label = if (section == IdeaSection.META) 0f else IdeaSlots.LABEL * scale
        val line = when (section) {
            IdeaSection.META -> IdeaSlots.META
            IdeaSection.STEPS -> IdeaSlots.STEP_LINE
            else -> IdeaSlots.BODY_LINE
        } * scale
        val fits = ((left - label) / line).toInt().coerceAtMost(lines)
        if (fits < minimum) break
        planned += PlannedSection(section, fits)
        left -= label + fits * line
    }
    return IdeaPlan(titleLines, planned)
}

/**
 * Tarjeta de la idea del día: nombre, las secciones que quepan (tiempo y coste,
 * problema, solución, pasos con Claude Code, cómo monetizar, cliente) y los
 * botones "Otra idea" y "Guardar". El cuerpo abre la idea completa en la app.
 */
@Composable
fun IdeaCard(
    context: Context,
    data: IdeaWidgetData,
    theme: WidgetTheme,
    cardSize: DpSize,
    modifier: GlanceModifier = GlanceModifier,
) {
    val wide = cardSize.width.value >= IdeaSlots.WIDE
    val openIdeas = actionStartActivity(openIntent(context, PulseModule.IDEA))
    val idea = data.daily?.idea
    val plan = planIdea(cardSize, wide, idea, TextScale.effective(context), theme.insetH, theme.insetV, theme.charEm)

    ThemedCard(theme, PulseModule.IDEA, modifier) {
        Header(data, theme, wide, GlanceModifier.clickable(openIdeas))
        Spacer(GlanceModifier.height(IdeaSlots.GAP.dp))
        Column(
            modifier = GlanceModifier
                .fillMaxWidth()
                .defaultWeight()
                .clickable(openIdeas)
                .semantics { contentDescription = idea?.let { "Idea: ${it.name}. ${it.problem} Abrir la idea completa" } ?: "Idea del día" },
        ) {
            if (idea == null) {
                Text(
                    text = "Preparando la primera idea…",
                    style = TextStyle(color = ColorProvider(theme.muted), fontSize = 12.sp),
                )
            } else {
                Text(
                    text = idea.name,
                    maxLines = plan.titleLines,
                    style = TextStyle(
                        color = ColorProvider(theme.onBackground),
                        fontSize = titleSp(wide).sp,
                        fontWeight = FontWeight.Bold,
                    ),
                )
                // Cada sección va en su propia columna: Glance solo admite diez hijos por columna.
                plan.sections.forEach { Section(it, idea, theme) }
            }
        }
        Spacer(GlanceModifier.height(IdeaSlots.GAP.dp))
        Actions(data, theme, wide)
    }
}

@Composable
private fun Header(data: IdeaWidgetData, theme: WidgetTheme, wide: Boolean, modifier: GlanceModifier) {
    Row(
        modifier = modifier.fillMaxWidth().height(IdeaSlots.HEADER.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(
            text = when {
                data.pending && wide -> "Pensando otra idea…"
                data.pending -> "Pensando…"
                else -> "💡 Idea del día"
            },
            maxLines = 1,
            modifier = GlanceModifier.defaultWeight(),
            style = TextStyle(
                color = ColorProvider(if (data.pending) theme.muted else theme.accent),
                fontSize = 11.sp,
                fontWeight = FontWeight.Bold,
            ),
        )
        data.daily?.idea?.level?.let { level ->
            val color = difficultyColor(level, theme)
            Box(
                modifier = GlanceModifier
                    .cornerRadius(theme.chipRadius.coerceAtMost(9f).dp)
                    .background(color.copy(alpha = WidgetTheme.TINT))
                    .padding(horizontal = 6.dp, vertical = 1.dp)
                    .semantics { contentDescription = "Dificultad ${level.label.lowercase()}" },
            ) {
                Text(
                    text = level.label,
                    maxLines = 1,
                    style = TextStyle(color = ColorProvider(color), fontSize = 9.sp, fontWeight = FontWeight.Bold),
                )
            }
        }
    }
}

@Composable
private fun Section(planned: PlannedSection, idea: BusinessIdea, theme: WidgetTheme) {
    val body = TextStyle(color = ColorProvider(theme.onBackground.copy(alpha = 0.9f)), fontSize = IdeaSlots.BODY_SP.sp)
    val lines = planned.lines
    Column(modifier = GlanceModifier.fillMaxWidth()) {
        when (planned.section) {
            IdeaSection.META -> Text(
                text = "⏱ ${idea.estimatedTime} · ${idea.initialCost}",
                maxLines = 1,
                modifier = GlanceModifier.padding(top = 2.dp),
                style = TextStyle(color = ColorProvider(theme.muted), fontSize = 10.sp),
            )
            IdeaSection.PROBLEM -> Labeled("Problema", idea.problem, theme, body, lines)
            IdeaSection.SOLUTION -> Labeled("Solución", idea.solution, theme, body, lines)
            IdeaSection.MONETIZATION -> Labeled("Cómo monetizar", idea.monetization, theme, body, lines)
            IdeaSection.CUSTOMER -> Labeled("Cliente ideal", idea.idealCustomer, theme, body, lines)
            IdeaSection.STEPS -> {
                Label("Pasos con Claude Code", theme)
                idea.steps.take(lines).forEachIndexed { i, step ->
                    Text(text = "${i + 1}. $step", maxLines = 1, style = body.copy(fontSize = 10.sp))
                }
            }
        }
    }
}

@Composable
private fun Label(text: String, theme: WidgetTheme) {
    Text(
        text = text,
        maxLines = 1,
        modifier = GlanceModifier.padding(top = 4.dp),
        style = TextStyle(color = ColorProvider(theme.muted), fontSize = 9.sp, fontWeight = FontWeight.Bold),
    )
}

@Composable
private fun Labeled(label: String, text: String, theme: WidgetTheme, style: TextStyle, maxLines: Int) {
    Label(label, theme)
    Text(text = text, maxLines = maxLines, style = style)
}

@Composable
private fun Actions(data: IdeaWidgetData, theme: WidgetTheme, wide: Boolean) {
    Row(modifier = GlanceModifier.fillMaxWidth().height(IdeaSlots.ACTIONS.dp)) {
        ActionButton(
            text = if (wide) "↻ Otra idea" else "↻ Otra",
            description = "Otra idea",
            enabled = !data.pending,
            theme = theme,
            highlighted = false,
            modifier = GlanceModifier.defaultWeight(),
            onClick = actionRunCallback<NextIdeaAction>(),
        )
        Spacer(GlanceModifier.width(6.dp))
        ActionButton(
            text = if (data.saved) "★ Guardada" else "☆ Guardar",
            description = if (data.saved) "Idea guardada. Tocar para quitarla" else "Guardar idea",
            enabled = data.daily != null,
            theme = theme,
            highlighted = data.saved,
            modifier = GlanceModifier.defaultWeight(),
            onClick = actionRunCallback<SaveIdeaAction>(),
        )
    }
}

@Composable
private fun ActionButton(
    text: String,
    description: String,
    enabled: Boolean,
    theme: WidgetTheme,
    highlighted: Boolean,
    modifier: GlanceModifier,
    onClick: androidx.glance.action.Action,
) {
    val color = if (highlighted) theme.warning else theme.accent
    var box = modifier
        .height(IdeaSlots.ACTIONS.dp)
        .cornerRadius(min(theme.buttonRadius, 14f).dp)
        .background(color.copy(alpha = if (enabled) WidgetTheme.TINT else WidgetTheme.TINT_OFF))
        .semantics { contentDescription = description }
    if (enabled) box = box.clickable(onClick)
    Box(modifier = box, contentAlignment = Alignment.Center) {
        Text(
            text = text,
            maxLines = 1,
            style = TextStyle(
                color = ColorProvider(if (enabled) color else theme.muted),
                fontSize = 11.sp,
                fontWeight = FontWeight.Bold,
            ),
        )
    }
}
