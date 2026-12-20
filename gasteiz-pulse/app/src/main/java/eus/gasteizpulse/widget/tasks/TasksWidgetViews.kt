package eus.gasteizpulse.widget.tasks

import android.content.Context
import android.content.Intent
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
import androidx.glance.action.actionParametersOf
import androidx.glance.action.clickable
import androidx.glance.appwidget.CheckBox
import androidx.glance.appwidget.CheckboxDefaults
import androidx.glance.appwidget.action.actionRunCallback
import androidx.glance.appwidget.action.actionStartActivity
import androidx.glance.appwidget.cornerRadius
import androidx.glance.background
import androidx.glance.layout.Alignment
import androidx.glance.layout.Box
import androidx.glance.layout.Column
import androidx.glance.layout.Row
import androidx.glance.layout.Spacer
import androidx.glance.layout.fillMaxHeight
import androidx.glance.layout.fillMaxSize
import androidx.glance.layout.fillMaxWidth
import androidx.glance.layout.height
import androidx.glance.layout.padding
import androidx.glance.layout.size
import androidx.glance.layout.width
import androidx.glance.semantics.contentDescription
import androidx.glance.semantics.semantics
import androidx.glance.text.FontWeight
import androidx.glance.text.TextDecoration
import androidx.glance.text.TextStyle
import androidx.glance.unit.ColorProvider
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.tasks.DueLabel
import eus.gasteizpulse.domain.tasks.Priority
import eus.gasteizpulse.domain.tasks.Task
import eus.gasteizpulse.render.ProgressRing
import eus.gasteizpulse.ui.quickadd.QuickAddActivity
import eus.gasteizpulse.widget.ui.Text
import eus.gasteizpulse.widget.ui.TextScale
import eus.gasteizpulse.widget.ui.ThemedCard
import eus.gasteizpulse.widget.ui.WidgetTheme
import eus.gasteizpulse.widget.ui.openIntent
import kotlin.math.floor
import kotlin.math.min
import kotlin.math.roundToInt

/** Medidas del módulo, compartidas con el cálculo de cuántas filas caben. */
private const val HEADER = 32f
private const val RING = 22f
private const val RING_GAP = 8f
private const val ROW = 30f
private const val MORE_LINE = 14f

/** Cuántas tareas caben en una tarjeta de este alto (al menos una). */
fun tasksThatFit(card: DpSize, theme: WidgetTheme): Int =
    floor((card.height.value - theme.insetV * 2 - HEADER - 4f) / (ROW * theme.metrics.rows)).toInt().coerceAtLeast(1)

fun priorityColor(priority: Priority, theme: WidgetTheme): Color = when (priority) {
    Priority.HIGH -> theme.negative
    Priority.MEDIUM -> theme.warning
    Priority.LOW -> theme.accent
    Priority.NONE -> theme.muted.copy(alpha = 0.35f)
}

/** Ancho que queda para el texto de la cabecera: la tarjeta menos márgenes, aro, hueco y botón "+". */
private fun headerTextRoom(cardSize: DpSize, theme: WidgetTheme): Float =
    cardSize.width.value - theme.insetH * 2 - RING - RING_GAP - HEADER

/**
 * "2 de 7 hechas hoy" si cabe, y si no una versión más corta ("2/7 hechas", "2/7"). El ancho se estima con el de
 * la fuente elegida (las monoespaciadas son más anchas) y se compara con lo que queda en la cabecera.
 */
internal fun progressLabel(done: Int, total: Int, room: Float, charEm: Float = 0.45f): String {
    val options = listOf("$done de $total hechas hoy", "$done/$total hechas", "$done/$total")
    // 10 sp es el tamaño del subtítulo; charEm es el ancho medio de un carácter, en em.
    return options.firstOrNull { it.length * charEm * 10f <= room } ?: options.last()
}

/**
 * Tarjeta de tareas: anillo de progreso del día, título (abre la app), botón "+"
 * (alta rápida) y las primeras tareas pendientes con su casilla.
 */
@Composable
fun TasksCard(
    context: Context,
    data: TasksWidgetData,
    theme: WidgetTheme,
    cardSize: DpSize,
    modifier: GlanceModifier = GlanceModifier,
) {
    val fit = tasksThatFit(cardSize, theme)
    val rowHeight = ROW * theme.metrics.rows
    val room = cardSize.height.value - theme.insetV * 2 - HEADER - 4f
    var count = min(data.maxShown, fit)
    // Si quedan tareas fuera, la línea "+N más" también necesita sitio: se renuncia a una fila antes que cortarla.
    if (data.items.size > count && count > 1 && count * rowHeight + MORE_LINE > room) count -= 1
    val shown = data.items.take(count)
    val hidden = data.pendingCount - shown.count { it.id !in data.striking }
    // Con muy poco alto, ni el aviso "+N más" cabe entero: mejor sin él que cortado.
    val moreFits = shown.size * rowHeight + MORE_LINE <= room
    // Si sobra sitio (vista ampliada), se enseñan las hechas hoy: así se pueden desmarcar.
    val spare = fit - shown.size - (if (hidden > 0) 1 else 0)
    val doneShown = if (spare >= 2) data.doneToday.take(spare - 1) else emptyList()
    val density = context.resources.displayMetrics.density.coerceAtMost(2f)
    val ringPx = (22 * density).roundToInt()
    val ring = remember(data.progress, theme) {
        ProgressRing.render(data.progress.fraction, ringPx, theme.surfaceFor(PulseModule.TASKS).toArgb(), theme.positive.toArgb(), 3f * density)
    }
    val openTasks = actionStartActivity(openIntent(context, PulseModule.TASKS))

    ThemedCard(theme, PulseModule.TASKS, modifier) {
        Row(
            modifier = GlanceModifier.fillMaxWidth().height(HEADER.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Row(
                modifier = GlanceModifier
                    .defaultWeight()
                    .clickable(openTasks)
                    .semantics {
                        contentDescription = "${data.title}. ${data.progress.done} de ${data.progress.total} hechas hoy. Abrir tareas"
                    },
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Image(
                    provider = ImageProvider(ring),
                    contentDescription = null,
                    modifier = GlanceModifier.size(RING.dp),
                )
                Spacer(GlanceModifier.width(RING_GAP.dp))
                Column {
                    Text(
                        text = data.title,
                        maxLines = 1,
                        style = TextStyle(color = ColorProvider(theme.onBackground), fontSize = 12.sp, fontWeight = FontWeight.Bold),
                    )
                    // Con letra grande no caben dos líneas en la cabecera: se queda la principal (el aro y la
                    // descripción para lectores de pantalla siguen diciendo cuántas van).
                    if (TextScale.roomy(context)) {
                        Text(
                            text = progressLabel(data.progress.done, data.progress.total, headerTextRoom(cardSize, theme), theme.charEm * 0.95f),
                            maxLines = 1,
                            style = TextStyle(color = ColorProvider(theme.muted), fontSize = 10.sp),
                        )
                    }
                }
            }
            AddButton(context, data, theme)
        }
        Spacer(GlanceModifier.height(4.dp))

        when {
            shown.isEmpty() && data.progress.total == 0 -> EmptyText("Sin tareas. Toca + para añadir una.", theme)
            shown.isEmpty() -> EmptyText("¡Todo hecho por hoy!", theme)
            else -> shown.forEach { TaskRow(it, checked = it.id in data.striking, data, theme) }
        }
        if (hidden > 0 && moreFits) {
            Text(
                text = "+$hidden más",
                modifier = GlanceModifier.padding(start = 28.dp, top = 2.dp),
                style = TextStyle(color = ColorProvider(theme.muted), fontSize = 10.sp),
            )
        }
        if (doneShown.isNotEmpty()) {
            Text(
                text = "Hechas hoy",
                modifier = GlanceModifier.padding(start = 2.dp, top = 12.dp, bottom = 2.dp),
                style = TextStyle(color = ColorProvider(theme.muted), fontSize = 10.sp, fontWeight = FontWeight.Bold),
            )
            doneShown.forEach { TaskRow(it, checked = true, data, theme) }
        }
    }
}

@Composable
private fun AddButton(context: Context, data: TasksWidgetData, theme: WidgetTheme) {
    val intent = Intent(context, QuickAddActivity::class.java)
        .putExtra(QuickAddActivity.EXTRA_LIST_ID, data.listId ?: -1L)
        .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK)
    // El blanco táctil (32 dp, toda la altura de la cabecera) es algo mayor que el botón que se ve (28 dp).
    Box(
        modifier = GlanceModifier
            .size(HEADER.dp)
            .clickable(actionStartActivity(intent))
            .semantics { contentDescription = "Añadir tarea" },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            modifier = GlanceModifier
                .size(28.dp)
                .cornerRadius(theme.buttonRadius.coerceAtMost(14f).dp)
                .background(theme.accent.copy(alpha = WidgetTheme.TINT)),
            contentAlignment = Alignment.Center,
        ) {
            Text(
                text = "+",
                style = TextStyle(color = ColorProvider(theme.accent), fontSize = 18.sp, fontWeight = FontWeight.Bold),
            )
        }
    }
}

@Composable
private fun TaskRow(task: Task, checked: Boolean, data: TasksWidgetData, theme: WidgetTheme) {
    val due = DueLabel.of(task.dueDate, data.today)
    // Tocar el texto hace lo mismo que la casilla: es un blanco más grande para el dedo.
    val toggle = actionRunCallback<ToggleTaskAction>(actionParametersOf(TaskIdKey to task.id, TargetCheckedKey to !checked))
    // Lo que dice un lector de pantalla de la tarea: título, prioridad, fecha y estado.
    val spoken = buildString {
        append(task.title)
        if (task.priority != Priority.NONE) append(", prioridad ${task.priority.label.lowercase()}")
        due?.let { append(", ${it.text}") }
        append(if (checked) ". Hecha" else ". Pendiente")
    }
    Row(
        modifier = GlanceModifier.fillMaxWidth().height((ROW * theme.metrics.rows).dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        // Barra de prioridad.
        Box(
            modifier = GlanceModifier
                .width(3.dp)
                .height(16.dp)
                .cornerRadius(2.dp)
                .background(priorityColor(task.priority, theme)),
        ) {}
        CheckBox(
            checked = checked,
            onCheckedChange = actionRunCallback<ToggleTaskAction>(actionParametersOf(TaskIdKey to task.id)),
            colors = CheckboxDefaults.colors(
                checkedColor = ColorProvider(theme.positive),
                uncheckedColor = ColorProvider(theme.muted),
            ),
            modifier = GlanceModifier.semantics { contentDescription = spoken },
        )
        // El texto también marca la tarea y ocupa toda la altura de la fila: es el blanco grande para el dedo y
        // lo que lee un lector de pantalla ("… Toca para marcar como hecha"), porque la casilla sola es pequeña.
        Box(
            modifier = GlanceModifier
                .defaultWeight()
                .fillMaxHeight()
                .clickable(toggle)
                .semantics { contentDescription = "$spoken. ${if (checked) "Toca para marcarla como pendiente" else "Toca para marcarla como hecha"}" },
            contentAlignment = Alignment.CenterStart,
        ) {
            Text(
                text = task.display,
                maxLines = 1,
                style = TextStyle(
                    color = ColorProvider(if (checked) theme.muted else theme.onBackground),
                    fontSize = 12.sp,
                    textDecoration = if (checked) TextDecoration.LineThrough else TextDecoration.None,
                ),
            )
        }
        if (due != null && !checked) {
            Text(
                text = due.text,
                maxLines = 1,
                modifier = GlanceModifier.padding(start = 6.dp),
                style = TextStyle(
                    color = ColorProvider(
                        when {
                            due.overdue -> theme.negative
                            due.today -> theme.accent
                            else -> theme.muted
                        },
                    ),
                    fontSize = 10.sp,
                    fontWeight = if (due.overdue || due.today) FontWeight.Bold else FontWeight.Normal,
                ),
            )
        }
    }
}

@Composable
private fun EmptyText(text: String, theme: WidgetTheme) {
    Text(
        text = text,
        modifier = GlanceModifier.padding(top = 6.dp, start = 2.dp),
        style = TextStyle(color = ColorProvider(theme.muted), fontSize = 12.sp),
    )
}
