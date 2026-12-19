package eus.gasteizpulse.ui.settings

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import eus.gasteizpulse.AppContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.core.security.SecretStore
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.data.settings.PulseSettings
import eus.gasteizpulse.data.settings.SettingsRepository
import eus.gasteizpulse.data.settings.WidgetLayout
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.domain.tasks.TaskList
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

data class SettingsUiState(
    val settings: PulseSettings = PulseSettings(),
    val configuredSecrets: Set<ApiSecret> = emptySet(),
    /** Listas de tareas, para elegir cuál enseña el widget. */
    val taskLists: List<TaskList> = emptyList(),
    val loaded: Boolean = false,
)

/**
 * Ajustes del widget. Cada cambio se guarda al momento y redibuja los widgets.
 *
 * @param onChanged redibuja los widgets colocados (inyectado para poder probarlo).
 */
class SettingsViewModel(
    private val settings: SettingsRepository,
    private val secrets: SecretStore,
    private val onChanged: suspend () -> Unit,
    taskLists: Flow<List<TaskList>> = flowOf(emptyList()),
    /** Tras guardar una clave se refresca todo para que el widget la estrene. */
    private val onSecretSaved: (ApiSecret) -> Unit = {},
) : ViewModel() {

    val state: StateFlow<SettingsUiState> =
        combine(settings.settings, secrets.configured, taskLists) { s, configured, lists ->
            SettingsUiState(s, configured, lists, loaded = true)
        }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), SettingsUiState())

    /** Lista que enseña el widget; null = todas. */
    fun setTasksList(listId: Long?) = viewModelScope.launch {
        settings.update { it.copy(tasksListId = listId) }
        onChanged()
    }

    fun move(module: PulseModule, delta: Int) = editLayout { it.moved(module, delta) }

    fun toggle(module: PulseModule) = editLayout { it.toggled(module) }

    fun setMediumCompanion(module: PulseModule) = editLayout { it.copy(mediumCompanion = module) }

    fun setTasksShown(count: Int) = editLayout {
        it.copy(tasksShown = count.coerceIn(WidgetLayout.MIN_TASKS, WidgetLayout.MAX_TASKS))
    }

    fun setIdeaProfile(profile: String) = viewModelScope.launch {
        settings.update { it.copy(ideaProfile = profile.take(200)) }
        onChanged()
    }

    fun setSceneStyle(style: SceneStyle) = viewModelScope.launch {
        settings.update { it.copy(sceneStyle = style) }
        onChanged()
    }

    fun saveSecret(secret: ApiSecret, value: String) = viewModelScope.launch {
        secrets.set(secret, value)
        onSecretSaved(secret)
        onChanged()
    }

    private fun editLayout(transform: (WidgetLayout) -> WidgetLayout) = viewModelScope.launch {
        settings.updateLayout(transform)
        onChanged()
    }

    companion object {
        fun factory(container: AppContainer): ViewModelProvider.Factory = viewModelFactory {
            initializer {
                SettingsViewModel(
                    container.settingsRepository,
                    container.secretStore,
                    container.widgetUpdater::updateAll,
                    container.taskRepository.lists,
                    onSecretSaved = { container.refreshNow() },
                )
            }
        }
    }
}
