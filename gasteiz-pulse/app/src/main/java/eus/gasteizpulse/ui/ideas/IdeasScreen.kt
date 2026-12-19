package eus.gasteizpulse.ui.ideas

import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.net.Uri
import androidx.compose.animation.animateContentSize
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Bookmark
import androidx.compose.material.icons.filled.BookmarkBorder
import androidx.compose.material.icons.filled.ContentCopy
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Share
import androidx.compose.material3.AssistChip
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FilledTonalButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.PrimaryTabRow
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarDuration
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.SnackbarResult
import androidx.compose.material3.Tab
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.lifecycle.viewmodel.compose.viewModel
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.domain.ideas.BusinessIdea
import eus.gasteizpulse.domain.ideas.DailyIdea
import eus.gasteizpulse.domain.ideas.Difficulty
import eus.gasteizpulse.domain.ideas.IdeaSource
import eus.gasteizpulse.domain.ideas.IdeaText
import eus.gasteizpulse.domain.ideas.SavedIdea
import kotlinx.coroutines.launch
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import java.util.Locale

private val SAVED_DATE = DateTimeFormatter.ofPattern("d MMM yyyy", Locale.forLanguageTag("es-ES"))

@Composable
private fun difficultyColor(level: Difficulty): Color = when (level) {
    Difficulty.LOW -> Color(0xFF2E9D64)
    Difficulty.MEDIUM -> Color(0xFFC98A12)
    Difficulty.HIGH -> MaterialTheme.colorScheme.error
}

/** Ideas: la de hoy completa (pestaña Hoy) y las guardadas. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun IdeasScreen(onBack: () -> Unit, onOpenSettings: () -> Unit, initialTab: Int = 0) {
    val context = LocalContext.current
    val container = context.appContainer
    val vm: IdeasViewModel = viewModel(factory = IdeasViewModel.factory(container))
    val state by vm.state.collectAsStateWithLifecycle()
    val snackbar = remember { SnackbarHostState() }
    val scope = rememberCoroutineScope()
    var tab by rememberSaveable { mutableIntStateOf(initialTab) }

    LaunchedEffect(vm) {
        vm.events.collect { event ->
            when (event) {
                is IdeasEvent.Deleted -> {
                    val result = snackbar.showSnackbar(
                        "Idea borrada", actionLabel = "Deshacer", duration = SnackbarDuration.Short,
                    )
                    if (result == SnackbarResult.ActionPerformed) vm.restore(event.saved)
                }
                IdeasEvent.ProfileSaved -> {
                    val result = snackbar.showSnackbar(
                        "Perfil guardado. Las próximas ideas lo tendrán en cuenta.", actionLabel = "Nueva idea",
                    )
                    if (result == SnackbarResult.ActionPerformed) vm.next()
                }
            }
        }
    }
    val copyPrompt: (BusinessIdea) -> Unit = { idea ->
        copyToClipboard(context, IdeaText.claudePrompt(idea))
        scope.launch { snackbar.showSnackbar("Prompt para Claude Code copiado") }
    }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Ideas") },
                navigationIcon = {
                    IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver") }
                },
            )
        },
        snackbarHost = { SnackbarHost(snackbar) },
    ) { padding ->
        Column(Modifier.padding(padding).fillMaxSize()) {
            PrimaryTabRow(selectedTabIndex = tab) {
                Tab(selected = tab == 0, onClick = { tab = 0 }, text = { Text("Hoy") })
                Tab(selected = tab == 1, onClick = { tab = 1 }, text = { Text("Guardadas · ${state.saved.size}") })
            }
            if (tab == 0) {
                TodayTab(
                    state = state,
                    onNext = { vm.next() },
                    onToggleSave = { vm.toggleSave() },
                    onShare = { share(context, it) },
                    onCopyPrompt = copyPrompt,
                    onSaveProfile = { vm.saveProfile(it) },
                    onOpenSettings = onOpenSettings,
                    onOpenKeyHelp = { context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(ApiSecret.GEMINI.helpUrl))) },
                )
            } else {
                SavedTab(
                    saved = state.saved,
                    zone = container.zone,
                    onDelete = { vm.delete(it.key) },
                    onShare = { share(context, it) },
                    onCopyPrompt = copyPrompt,
                )
            }
        }
    }
}

@Composable
private fun TodayTab(
    state: IdeasUiState,
    onNext: () -> Unit,
    onToggleSave: () -> Unit,
    onShare: (BusinessIdea) -> Unit,
    onCopyPrompt: (BusinessIdea) -> Unit,
    onSaveProfile: (String) -> Unit,
    onOpenSettings: () -> Unit,
    onOpenKeyHelp: () -> Unit,
) {
    LazyColumn(
        contentPadding = PaddingValues(16.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp),
    ) {
        val current = state.current
        if (current != null) {
            item {
                TodayCard(
                    daily = current,
                    saved = state.isCurrentSaved,
                    generating = state.generating,
                    onNext = onNext,
                    onToggleSave = onToggleSave,
                    onShare = { onShare(current.idea) },
                    onCopyPrompt = { onCopyPrompt(current.idea) },
                )
            }
        }
        if (!state.hasGeminiKey) {
            item { GeminiCard(onOpenSettings, onOpenKeyHelp) }
        }
        item { ProfileCard(state.profile, onSaveProfile) }
    }
}

@Composable
private fun TodayCard(
    daily: DailyIdea,
    saved: Boolean,
    generating: Boolean,
    onNext: () -> Unit,
    onToggleSave: () -> Unit,
    onShare: () -> Unit,
    onCopyPrompt: () -> Unit,
) {
    val idea = daily.idea
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(18.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = "Idea del día · ${daily.source.label}",
                    style = MaterialTheme.typography.labelLarge,
                    color = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.weight(1f),
                )
                DifficultyBadge(idea.level)
            }
            Spacer(Modifier.size(6.dp))
            Text(
                idea.name,
                style = MaterialTheme.typography.headlineSmall,
                fontWeight = FontWeight.Bold,
                modifier = Modifier.semantics { heading() },
            )
            daily.note?.let {
                Spacer(Modifier.size(4.dp))
                Text(it, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            Spacer(Modifier.size(12.dp))
            IdeaDetails(idea)
            Spacer(Modifier.size(16.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
                OutlinedButton(onClick = onNext, enabled = !generating) {
                    if (generating) {
                        CircularProgressIndicator(Modifier.size(18.dp), strokeWidth = 2.dp)
                    } else {
                        Icon(Icons.Filled.Refresh, contentDescription = null, modifier = Modifier.size(18.dp))
                    }
                    Spacer(Modifier.width(6.dp))
                    Text(if (generating) "Pensando…" else "Otra idea")
                }
                FilledTonalButton(onClick = onToggleSave) {
                    Icon(
                        if (saved) Icons.Filled.Bookmark else Icons.Filled.BookmarkBorder,
                        contentDescription = null,
                        modifier = Modifier.size(18.dp),
                    )
                    Spacer(Modifier.width(6.dp))
                    Text(if (saved) "Guardada" else "Guardar")
                }
                Spacer(Modifier.weight(1f))
                IconButton(onClick = onShare) { Icon(Icons.Filled.Share, contentDescription = "Compartir idea") }
            }
            TextButton(onClick = onCopyPrompt) {
                Icon(Icons.Filled.ContentCopy, contentDescription = null, modifier = Modifier.size(18.dp))
                Spacer(Modifier.width(6.dp))
                Text("Copiar prompt para Claude Code")
            }
        }
    }
}

@Composable
private fun DifficultyBadge(level: Difficulty) {
    val color = difficultyColor(level)
    Card(colors = CardDefaults.cardColors(containerColor = color.copy(alpha = 0.14f))) {
        Text(
            "Dificultad ${level.label.lowercase()}",
            style = MaterialTheme.typography.labelMedium,
            color = color,
            fontWeight = FontWeight.Bold,
            modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp),
        )
    }
}

/** Todos los campos de la idea. */
@Composable
private fun IdeaDetails(idea: BusinessIdea) {
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Field("Problema", idea.problem)
        Field("Solución", idea.solution)
        Field("Cliente ideal", idea.idealCustomer)
        Column {
            FieldLabel("Pasos con Claude Code")
            idea.steps.forEachIndexed { i, step ->
                Row(Modifier.padding(top = 4.dp)) {
                    Text(
                        "${i + 1}.",
                        style = MaterialTheme.typography.bodyMedium,
                        fontWeight = FontWeight.Bold,
                        color = MaterialTheme.colorScheme.primary,
                        modifier = Modifier.width(22.dp),
                    )
                    Text(step, style = MaterialTheme.typography.bodyMedium)
                }
            }
        }
        FlowRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            AssistChip(onClick = {}, label = { Text("⏱ ${idea.estimatedTime}") })
            AssistChip(onClick = {}, label = { Text("💶 ${idea.initialCost}") })
        }
        Field("Cómo monetizar", idea.monetization)
    }
}

@Composable
private fun FieldLabel(text: String) {
    Text(
        text.uppercase(),
        style = MaterialTheme.typography.labelSmall,
        color = MaterialTheme.colorScheme.onSurfaceVariant,
        fontWeight = FontWeight.Bold,
    )
}

@Composable
private fun Field(label: String, text: String) {
    Column {
        FieldLabel(label)
        Text(text, style = MaterialTheme.typography.bodyMedium)
    }
}

@Composable
private fun GeminiCard(onOpenSettings: () -> Unit, onOpenKeyHelp: () -> Unit) {
    Card(
        Modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.secondaryContainer),
    ) {
        Column(Modifier.padding(16.dp)) {
            Text("Ideas nuevas con IA (opcional)", style = MaterialTheme.typography.titleSmall)
            Spacer(Modifier.size(4.dp))
            Text(
                "Ahora las ideas salen de un catálogo de más de 150, elegidas según tu perfil. Con una clave gratuita de " +
                    "Gemini (Google AI Studio, sin activar la facturación) se inventan ideas nuevas cada día. " +
                    "Si Gemini no responde, se usa el catálogo.",
                style = MaterialTheme.typography.bodySmall,
            )
            Spacer(Modifier.size(8.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = onOpenKeyHelp) { Text("Conseguir clave") }
                Button(onClick = onOpenSettings) { Text("Ir a Ajustes") }
            }
        }
    }
}

/** Perfil editable en línea (sin diálogo). */
@Composable
private fun ProfileCard(profile: String, onSave: (String) -> Unit) {
    var text by rememberSaveable(profile) { mutableStateOf(profile) }
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Text("Tu perfil o sector", style = MaterialTheme.typography.titleSmall)
            Text(
                "Las ideas se eligen (o se piden a Gemini) según esto.",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
            Spacer(Modifier.size(8.dp))
            OutlinedTextField(
                value = text,
                onValueChange = { text = it.take(IdeasViewModel.MAX_PROFILE) },
                modifier = Modifier.fillMaxWidth(),
                minLines = 2,
                label = { Text("Perfil") },
            )
            Row(horizontalArrangement = Arrangement.End, modifier = Modifier.fillMaxWidth()) {
                TextButton(onClick = { onSave(text) }, enabled = text.trim() != profile) { Text("Guardar perfil") }
            }
        }
    }
}

@Composable
private fun SavedTab(
    saved: List<SavedIdea>,
    zone: ZoneId,
    onDelete: (SavedIdea) -> Unit,
    onShare: (BusinessIdea) -> Unit,
    onCopyPrompt: (BusinessIdea) -> Unit,
) {
    if (saved.isEmpty()) {
        Column(Modifier.fillMaxSize().padding(32.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Text("Aún no has guardado ideas", style = MaterialTheme.typography.titleMedium)
            Spacer(Modifier.size(6.dp))
            Text(
                "Toca «Guardar» en la idea del día, aquí o en el widget, para tenerla a mano.",
                style = MaterialTheme.typography.bodyMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
        return
    }
    var expanded by rememberSaveable { mutableStateOf<String?>(null) }
    LazyColumn(contentPadding = PaddingValues(16.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        items(saved, key = { it.key }) { item ->
            val open = expanded == item.key
            Card(
                Modifier
                    .fillMaxWidth()
                    .animateContentSize()
                    .clickable { expanded = if (open) null else item.key },
            ) {
                Column(Modifier.padding(16.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text(item.idea.name, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold)
                            Text(
                                "Guardada el ${SAVED_DATE.format(Instant.ofEpochMilli(item.savedAtMillis).atZone(zone)).replace(".", "")}" +
                                    if (item.source == IdeaSource.GEMINI) " · Gemini" else "",
                                style = MaterialTheme.typography.bodySmall,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                            )
                        }
                        DifficultyBadge(item.idea.level)
                    }
                    Spacer(Modifier.size(8.dp))
                    if (open) {
                        IdeaDetails(item.idea)
                        Row(Modifier.padding(top = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                            TextButton(onClick = { onCopyPrompt(item.idea) }) { Text("Copiar prompt") }
                            Spacer(Modifier.weight(1f))
                            IconButton(onClick = { onShare(item.idea) }) { Icon(Icons.Filled.Share, contentDescription = "Compartir") }
                            IconButton(onClick = { onDelete(item) }) { Icon(Icons.Filled.Delete, contentDescription = "Borrar idea") }
                        }
                    } else {
                        Text(
                            item.idea.problem,
                            style = MaterialTheme.typography.bodyMedium,
                            maxLines = 2,
                            overflow = TextOverflow.Ellipsis,
                        )
                        Text(
                            "⏱ ${item.idea.estimatedTime} · 💶 ${item.idea.initialCost}",
                            style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant,
                            modifier = Modifier.padding(top = 6.dp),
                        )
                    }
                }
            }
        }
    }
}

private fun share(context: Context, idea: BusinessIdea) {
    val send = Intent(Intent.ACTION_SEND)
        .setType("text/plain")
        .putExtra(Intent.EXTRA_SUBJECT, idea.name)
        .putExtra(Intent.EXTRA_TEXT, IdeaText.shareText(idea))
    context.startActivity(Intent.createChooser(send, "Compartir idea"))
}

private fun copyToClipboard(context: Context, text: String) {
    context.getSystemService(ClipboardManager::class.java)?.setPrimaryClip(ClipData.newPlainText("Prompt para Claude Code", text))
}
