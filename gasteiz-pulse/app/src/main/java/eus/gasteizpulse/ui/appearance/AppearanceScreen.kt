package eus.gasteizpulse.ui.appearance

import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.selection.selectable
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Check
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.RadioButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SegmentedButton
import androidx.compose.material3.SegmentedButtonDefaults
import androidx.compose.material3.SingleChoiceSegmentedButtonRow
import androidx.compose.material3.Slider
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.Font
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.domain.theme.Contrast
import eus.gasteizpulse.domain.theme.Density
import eus.gasteizpulse.domain.theme.ThemeJson
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.domain.theme.WidgetFont
import eus.gasteizpulse.render.DisplayFont
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.widget.ui.WidgetThemes
import kotlin.math.roundToInt
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

/**
 * Apariencia del widget: temas, color, transparencia, esquinas, tipografía, densidad y escena,
 * con la vista previa del widget fija arriba para ver cada cambio al instante, y exportar o
 * importar el tema como JSON.
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun AppearanceScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    val vm: AppearanceViewModel = viewModel(factory = AppearanceViewModel.factory(context.appContainer))
    val state by vm.state.collectAsStateWithLifecycle()

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Apariencia") },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                },
            )
        },
    ) { padding ->
        if (!state.loaded) return@Scaffold
        val theme = state.theme

        // Mientras se arrastra un deslizador el valor vive aquí; se guarda al soltar.
        var opacityDraft by remember { mutableStateOf<Float?>(null) }
        var radiusDraft by remember { mutableStateOf<Int?>(null) }
        LaunchedEffect(theme.opacity) { opacityDraft = null }
        LaunchedEffect(theme.cornerRadius) { radiusDraft = null }
        val shown = theme.copy(
            opacity = opacityDraft ?: theme.opacity,
            cornerRadius = radiusDraft ?: theme.cornerRadius,
        )
        var previewSize by rememberSaveable { mutableStateOf(PreviewSize.MEDIUM) }

        BoxWithConstraints(Modifier.padding(padding)) {
            // La vista previa no ocupa más de un tercio de la pantalla: si el widget es más alto, se reduce.
            val previewMax = maxHeight * 0.34f
            Column {
                Column(
                    Modifier.padding(start = 16.dp, end = 16.dp, top = 4.dp),
                    verticalArrangement = Arrangement.spacedBy(8.dp),
                ) {
                    SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
                        PreviewSize.entries.forEachIndexed { index, size ->
                            SegmentedButton(
                                selected = size == previewSize,
                                onClick = { previewSize = size },
                                shape = SegmentedButtonDefaults.itemShape(index, PreviewSize.entries.size),
                            ) { Text(size.label) }
                        }
                    }
                    WidgetPreview(
                        theme = shown,
                        scene = state.scene,
                        size = previewSize,
                        modifier = Modifier.heightIn(max = previewMax),
                    )
                }
                LazyColumn(
                    modifier = Modifier.weight(1f).testTag(LIST_TAG),
                    contentPadding = PaddingValues(16.dp),
                    verticalArrangement = Arrangement.spacedBy(16.dp),
                ) {
                    item { PresetCard(theme.preset, vm.dynamicSupported, onSelect = vm::setPreset) }
                    item { AccentCard(theme.accent, onSelect = vm::setAccent) }
                    item {
                        ShapeCard(
                            opacity = shown.opacity,
                            radius = shown.cornerRadius,
                            onOpacityChange = { opacityDraft = it },
                            onOpacityCommit = { opacityDraft?.let { v -> vm.setOpacity((v * 20).roundToInt() / 20f) } },
                            onRadiusChange = { radiusDraft = it },
                            onRadiusCommit = { radiusDraft?.let(vm::setCornerRadius) },
                        )
                    }
                    item { FontCard(theme.font, onSelect = vm::setFont) }
                    item { DensityCard(theme.density, onSelect = vm::setDensity) }
                    item { SceneCard(state.scene, onSelect = vm::setScene) }
                    item {
                        OutlinedButton(onClick = vm::resetTheme, modifier = Modifier.fillMaxWidth()) {
                            Text("Restablecer los ajustes de ${theme.preset.label}")
                        }
                    }
                    item { ExportCard(json = state.json) }
                    item {
                        ImportCard(
                            notice = state.notice,
                            onImport = vm::importTheme,
                            onDismissNotice = vm::dismissNotice,
                            onFileError = vm::showError,
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun SectionCard(title: String, subtitle: String? = null, content: @Composable () -> Unit) {
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Text(title, style = MaterialTheme.typography.titleMedium)
            if (subtitle != null) Text(subtitle, style = MaterialTheme.typography.bodySmall)
            Spacer(Modifier.size(8.dp))
            content()
        }
    }
}

// ---------------------------------------------------------------------------------------------
// Tema
// ---------------------------------------------------------------------------------------------

@Composable
private fun PresetCard(current: ThemePreset, dynamicSupported: Boolean, onSelect: (ThemePreset) -> Unit) {
    SectionCard("Tema", "Cada tema trae sus esquinas, tipografía y transparencia; luego los puedes ajustar.") {
        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            ThemePreset.entries.chunked(2).forEach { pair ->
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    pair.forEach { preset ->
                        val enabled = preset != ThemePreset.MATERIAL_YOU || dynamicSupported
                        PresetTile(
                            preset = preset,
                            selected = preset == current,
                            enabled = enabled,
                            onClick = { onSelect(preset) },
                            modifier = Modifier.weight(1f),
                        )
                    }
                    if (pair.size == 1) Spacer(Modifier.weight(1f))
                }
            }
        }
    }
}

/** Muestra del tema: su fondo, sus colores y su tipografía, para elegirlo a ojo. */
@Composable
private fun PresetTile(preset: ThemePreset, selected: Boolean, enabled: Boolean, onClick: () -> Unit, modifier: Modifier) {
    val context = LocalContext.current
    val settings = remember(preset) { ThemeSettings.forPreset(preset) }
    val theme = remember(preset) { WidgetThemes.resolve(settings, context) }
    val family = remember(preset) { settings.font.family() }
    val shape = RoundedCornerShape(settings.cornerRadius.coerceAtMost(22).dp)
    val tagline = if (enabled) preset.tagline else "Necesita Android 12 o superior"
    Column(
        modifier
            .clip(shape)
            .background(theme.background.copy(alpha = 1f))
            .border(
                if (selected) BorderStroke(3.dp, MaterialTheme.colorScheme.primary) else BorderStroke(1.dp, MaterialTheme.colorScheme.outlineVariant),
                shape,
            )
            .selectable(selected = selected, enabled = enabled, onClick = onClick, role = Role.RadioButton)
            .semantics { contentDescription = "${preset.label}. $tagline" }
            .padding(12.dp),
        verticalArrangement = Arrangement.spacedBy(6.dp),
    ) {
        Row(horizontalArrangement = Arrangement.spacedBy(4.dp), verticalAlignment = Alignment.CenterVertically) {
            Swatch(theme.surfaceFor(PulseModule.TASKS), theme.onBackground, 16)
            Swatch(theme.accent, theme.onBackground, 16)
            Swatch(theme.positive, theme.onBackground, 16)
            Spacer(Modifier.weight(1f))
            if (selected) Icon(Icons.Filled.Check, contentDescription = null, tint = theme.onBackground, modifier = Modifier.size(18.dp))
        }
        Text(preset.label, color = theme.onBackground, fontFamily = family, fontWeight = FontWeight.Bold, fontSize = 15.sp)
        Text(tagline, color = theme.muted, fontSize = 11.sp, lineHeight = 14.sp)
    }
}

@Composable
private fun Swatch(color: Color, outline: Color, size: Int) {
    Box(
        Modifier
            .size(size.dp)
            .clip(CircleShape)
            .background(color)
            .border(1.dp, outline.copy(alpha = 0.35f), CircleShape),
    )
}

// ---------------------------------------------------------------------------------------------
// Acento
// ---------------------------------------------------------------------------------------------

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun AccentCard(accent: Int?, onSelect: (Int?) -> Unit) {
    var text by rememberSaveable { mutableStateOf(accent?.let(ThemeJson::hex).orEmpty()) }
    // Si el color cambia desde fuera (muestras, importar, restablecer), el campo lo sigue.
    LaunchedEffect(accent) {
        if (ThemeJson.parseHexOrNull(text) != accent) text = accent?.let(ThemeJson::hex).orEmpty()
    }
    val invalid = text.isNotBlank() && ThemeJson.parseHexOrNull(text) == null

    SectionCard("Color de acento", "Se aclara u oscurece lo justo para que se lea sobre el fondo del tema.") {
        FlowRow(horizontalArrangement = Arrangement.spacedBy(10.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            AccentChoice(label = "Del tema", color = null, selected = accent == null, onClick = { onSelect(null) })
            ThemeSettings.ACCENT_SWATCHES.forEach { (name, argb) ->
                AccentChoice(label = name, color = Color(argb), selected = accent == argb, onClick = { onSelect(argb) })
            }
        }
        Spacer(Modifier.size(12.dp))
        OutlinedTextField(
            value = text,
            onValueChange = { value ->
                text = value.take(7)
                ThemeJson.parseHexOrNull(text)?.let(onSelect)
            },
            label = { Text("Color propio (#RRGGBB)") },
            singleLine = true,
            isError = invalid,
            supportingText = { if (invalid) Text("Escribe seis cifras hexadecimales, por ejemplo #FF8A3D.") },
            modifier = Modifier.fillMaxWidth(),
        )
    }
}

@Composable
private fun AccentChoice(label: String, color: Color?, selected: Boolean, onClick: () -> Unit) {
    val ring = if (selected) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.outlineVariant
    Box(
        Modifier
            .size(44.dp) // zona táctil mínima recomendada
            .selectable(selected = selected, onClick = onClick, role = Role.RadioButton)
            .semantics { contentDescription = if (color == null) "Acento del tema" else "Acento $label" },
        contentAlignment = Alignment.Center,
    ) {
        Box(
            Modifier
                .size(34.dp)
                .clip(CircleShape)
                .background(color ?: MaterialTheme.colorScheme.surfaceVariant)
                .border(if (selected) 3.dp else 1.dp, ring, CircleShape),
            contentAlignment = Alignment.Center,
        ) {
            if (color == null) {
                Text("A", fontSize = 13.sp, fontWeight = FontWeight.Bold, color = MaterialTheme.colorScheme.onSurfaceVariant)
            } else if (selected) {
                Icon(
                    Icons.Filled.Check,
                    contentDescription = null,
                    tint = if (color.luminanceIsHigh()) Color.Black else Color.White,
                    modifier = Modifier.size(18.dp),
                )
            }
        }
    }
}

private fun Color.luminanceIsHigh(): Boolean =
    Contrast.luminance(toArgb()) > 0.4

// ---------------------------------------------------------------------------------------------
// Transparencia y esquinas
// ---------------------------------------------------------------------------------------------

@Composable
private fun ShapeCard(
    opacity: Float,
    radius: Int,
    onOpacityChange: (Float) -> Unit,
    onOpacityCommit: () -> Unit,
    onRadiusChange: (Int) -> Unit,
    onRadiusCommit: () -> Unit,
) {
    SectionCard("Fondo y esquinas") {
        val percent = (opacity * 100).roundToInt()
        Text("Opacidad del fondo: $percent %", style = MaterialTheme.typography.bodyMedium)
        Text("Más baja deja ver más el fondo de pantalla.", style = MaterialTheme.typography.bodySmall)
        Slider(
            value = opacity,
            onValueChange = onOpacityChange,
            onValueChangeFinished = onOpacityCommit,
            valueRange = ThemeSettings.MIN_OPACITY..ThemeSettings.MAX_OPACITY,
            modifier = Modifier.semantics {
                contentDescription = "Opacidad del fondo"
                stateDescription = "$percent por ciento"
            },
        )
        Spacer(Modifier.size(8.dp))
        Text("Radio de las esquinas: $radius dp", style = MaterialTheme.typography.bodyMedium)
        Slider(
            value = radius.toFloat(),
            onValueChange = { onRadiusChange(it.roundToInt()) },
            onValueChangeFinished = onRadiusCommit,
            valueRange = ThemeSettings.MIN_RADIUS.toFloat()..ThemeSettings.MAX_RADIUS.toFloat(),
            modifier = Modifier.semantics {
                contentDescription = "Radio de las esquinas"
                stateDescription = "$radius dp"
            },
        )
    }
}

// ---------------------------------------------------------------------------------------------
// Tipografía, densidad y escena
// ---------------------------------------------------------------------------------------------

/** La fuente incluida que corresponde (las dos listas comparten nombres). */
private fun WidgetFont.family(): FontFamily = FontFamily(Font(DisplayFont.valueOf(name).res))

@Composable
private fun FontCard(current: WidgetFont, onSelect: (WidgetFont) -> Unit) {
    SectionCard(
        "Tipografía",
        "Cuatro fuentes incluidas en la app. La temperatura grande y el gráfico usan la elegida; el resto del texto, " +
            "la familia del sistema más parecida (Android no deja a los widgets cargar fuentes propias).",
    ) {
        WidgetFont.entries.forEach { font ->
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .fillMaxWidth()
                    .heightIn(min = 48.dp)
                    .selectable(selected = font == current, onClick = { onSelect(font) }, role = Role.RadioButton),
            ) {
                RadioButton(selected = font == current, onClick = null)
                Column(Modifier.padding(start = 12.dp)) {
                    Text(font.label, fontFamily = font.family(), fontSize = 18.sp)
                    Text(font.note, style = MaterialTheme.typography.bodySmall)
                }
            }
        }
    }
}

@Composable
private fun DensityCard(current: Density, onSelect: (Density) -> Unit) {
    SectionCard("Densidad", "Compacta cabe más contenido; espaciosa deja respirar a las tarjetas.") {
        SingleChoiceSegmentedButtonRow(Modifier.fillMaxWidth()) {
            Density.entries.forEachIndexed { index, density ->
                SegmentedButton(
                    selected = density == current,
                    onClick = { onSelect(density) },
                    shape = SegmentedButtonDefaults.itemShape(index, Density.entries.size),
                ) { Text(density.label) }
            }
        }
    }
}

@Composable
private fun SceneCard(current: SceneStyle, onSelect: (SceneStyle) -> Unit) {
    SectionCard("Escena del tiempo", "Cómo se dibuja Vitoria-Gasteiz. Puedes verla en grande en la pantalla Tiempo.") {
        SceneStyle.entries.forEach { style ->
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .fillMaxWidth()
                    .heightIn(min = 48.dp)
                    .selectable(selected = style == current, onClick = { onSelect(style) }, role = Role.RadioButton),
            ) {
                RadioButton(selected = style == current, onClick = null)
                Text(style.label, modifier = Modifier.padding(start = 12.dp))
            }
        }
    }
}

// ---------------------------------------------------------------------------------------------
// Exportar e importar
// ---------------------------------------------------------------------------------------------

/** Etiqueta de la lista, para que las pruebas puedan desplazarla hasta un elemento. */
internal const val LIST_TAG = "apariencia_lista"

private const val FILE_NAME = "gasteiz-pulse-tema.json"

@Composable
private fun ExportCard(json: String) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var message by remember { mutableStateOf<String?>(null) }
    val saveFile = rememberLauncherForActivityResult(ActivityResultContracts.CreateDocument("application/json")) { uri ->
        if (uri == null) return@rememberLauncherForActivityResult
        scope.launch {
            message = try {
                withContext(Dispatchers.IO) {
                    context.contentResolver.openOutputStream(uri, "wt")?.bufferedWriter()?.use { it.write(json) }
                        ?: error("sin salida")
                }
                "Archivo guardado."
            } catch (e: Exception) {
                "No se pudo guardar el archivo."
            }
        }
    }

    SectionCard("Exportar tema", "Guarda este aspecto para repetirlo o pasárselo a otra persona.") {
        SelectionContainer {
            Text(
                json,
                fontFamily = FontFamily.Monospace,
                fontSize = 12.sp,
                modifier = Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(12.dp))
                    .background(MaterialTheme.colorScheme.surfaceVariant)
                    .padding(12.dp),
            )
        }
        Spacer(Modifier.size(8.dp))
        FlowRowButtons {
            FilledTonalButton(onClick = {
                val send = Intent(Intent.ACTION_SEND)
                    .setType("text/plain")
                    .putExtra(Intent.EXTRA_SUBJECT, "Tema de Gasteiz Pulse")
                    .putExtra(Intent.EXTRA_TEXT, json)
                context.startActivity(Intent.createChooser(send, "Compartir tema"))
            }) { Text("Compartir") }
            OutlinedButton(onClick = {
                context.clipboard()?.setPrimaryClip(ClipData.newPlainText("Tema de Gasteiz Pulse", json))
                message = "Tema copiado."
            }) { Text("Copiar") }
            OutlinedButton(onClick = { saveFile.launch(FILE_NAME) }) { Text("Guardar archivo") }
        }
        message?.let { Text(it, style = MaterialTheme.typography.bodySmall, modifier = Modifier.padding(top = 4.dp)) }
    }
}

@Composable
private fun ImportCard(
    notice: ThemeNotice?,
    onImport: (String) -> Unit,
    onDismissNotice: () -> Unit,
    onFileError: (String) -> Unit,
) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var text by rememberSaveable { mutableStateOf("") }
    val openFile = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri == null) return@rememberLauncherForActivityResult
        scope.launch {
            val read = try {
                withContext(Dispatchers.IO) { context.readLimited(uri) }
            } catch (e: Exception) {
                null
            }
            if (read == null) {
                onFileError("No se pudo leer el archivo.")
            } else {
                text = read
                onImport(read)
            }
        }
    }

    SectionCard("Importar tema", "Pega el JSON de un tema exportado o abre un archivo. Sustituye al aspecto actual.") {
        // Campo en línea (sin diálogo) para que se pueda pegar y revisar el texto antes de importar.
        OutlinedTextField(
            value = text,
            onValueChange = {
                text = it
                if (notice != null) onDismissNotice()
            },
            label = { Text("JSON del tema") },
            minLines = 3,
            maxLines = 8,
            textStyle = MaterialTheme.typography.bodySmall.copy(fontFamily = FontFamily.Monospace),
            modifier = Modifier.fillMaxWidth(),
        )
        Spacer(Modifier.size(8.dp))
        FlowRowButtons {
            Button(onClick = { onImport(text) }, enabled = text.isNotBlank()) { Text("Importar") }
            OutlinedButton(onClick = {
                context.clipboard()?.primaryClip?.takeIf { it.itemCount > 0 }
                    ?.getItemAt(0)?.coerceToText(context)?.toString()
                    ?.let { text = it; onDismissNotice() }
            }) { Text("Pegar") }
            OutlinedButton(onClick = { openFile.launch(arrayOf("application/json", "text/*")) }) { Text("Abrir archivo") }
        }
        if (notice != null) {
            Text(
                notice.text,
                style = MaterialTheme.typography.bodyMedium,
                color = if (notice.isError) MaterialTheme.colorScheme.error else MaterialTheme.colorScheme.primary,
                modifier = Modifier
                    .padding(top = 8.dp)
                    // Los avisos se anuncian solos en TalkBack.
                    .semantics { contentDescription = (if (notice.isError) "Error: " else "") + notice.text },
            )
        }
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
private fun FlowRowButtons(content: @Composable () -> Unit) {
    FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
        content()
    }
}

private fun Context.clipboard(): ClipboardManager? = getSystemService(ClipboardManager::class.java)

/** Lee un archivo de texto sin pasar del tamaño de un tema (un archivo enorme se rechaza, no se carga entero). */
private fun Context.readLimited(uri: Uri): String? {
    val limit = ThemeJson.MAX_CHARS + 1
    return contentResolver.openInputStream(uri)?.bufferedReader()?.use { reader ->
        val buffer = CharArray(limit)
        var read = 0
        while (read < limit) {
            val n = reader.read(buffer, read, limit - read)
            if (n < 0) break
            read += n
        }
        String(buffer, 0, read)
    }
}
