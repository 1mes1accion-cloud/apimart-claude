package eus.gasteizpulse.ui.ideas

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import eus.gasteizpulse.AppContainer
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.data.ideas.IdeaRepository
import eus.gasteizpulse.data.settings.PulseSettings
import eus.gasteizpulse.data.settings.SettingsRepository
import eus.gasteizpulse.domain.ideas.DailyIdea
import eus.gasteizpulse.domain.ideas.SavedIdea
import kotlinx.coroutines.Job
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.time.Clock

data class IdeasUiState(
    val current: DailyIdea? = null,
    val saved: List<SavedIdea> = emptyList(),
    val savedKeys: Set<String> = emptySet(),
    val profile: String = PulseSettings.DEFAULT_IDEA_PROFILE,
    val hasGeminiKey: Boolean = false,
    /** Buscando otra idea (desde la app o desde el widget). */
    val generating: Boolean = false,
) {
    val isCurrentSaved: Boolean get() = current?.idea?.key in savedKeys
}

sealed interface IdeasEvent {
    /** Se borró una guardada: la pantalla ofrece deshacer. */
    data class Deleted(val saved: SavedIdea) : IdeasEvent
    data object ProfileSaved : IdeasEvent
}

/** Ideas en la app: la de hoy con todo el detalle, las guardadas y el perfil. */
class IdeasViewModel(
    private val repository: IdeaRepository,
    private val settings: SettingsRepository,
    configuredSecrets: Flow<Set<ApiSecret>>,
    private val clock: () -> Clock,
    private val online: () -> Boolean,
) : ViewModel() {

    private val generating = MutableStateFlow(false)
    private val _events = MutableSharedFlow<IdeasEvent>(extraBufferCapacity = 4)
    val events: SharedFlow<IdeasEvent> = _events.asSharedFlow()

    init {
        viewModelScope.launch { repository.ensureIdea(clock().instant()) }
    }

    val state: StateFlow<IdeasUiState> = combine(
        repository.state,
        repository.saved,
        settings.settings.map { it.ideaProfile },
        configuredSecrets,
        generating,
    ) { ideaState, saved, profile, secrets, busy ->
        IdeasUiState(
            current = ideaState.current,
            saved = saved,
            savedKeys = saved.map { it.key }.toSet(),
            profile = profile,
            hasGeminiKey = ApiSecret.GEMINI in secrets,
            generating = busy || ideaState.isPending(clock().instant()),
        )
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), IdeasUiState())

    /** "Otra idea": Gemini si hay clave y red; si no, el catálogo. */
    fun next(): Job = viewModelScope.launch {
        if (generating.value) return@launch
        generating.value = true
        try {
            repository.next(clock().instant(), online())
        } finally {
            generating.value = false
        }
    }

    fun toggleSave(): Job = viewModelScope.launch {
        val current = repository.state.first().current ?: return@launch
        repository.toggleSaved(current, clock().instant())
    }

    fun delete(key: String): Job = viewModelScope.launch {
        repository.delete(key)?.let { _events.emit(IdeasEvent.Deleted(it)) }
    }

    fun restore(saved: SavedIdea): Job = viewModelScope.launch { repository.restore(saved) }

    fun saveProfile(text: String): Job = viewModelScope.launch {
        val profile = text.trim().take(MAX_PROFILE).ifBlank { PulseSettings.DEFAULT_IDEA_PROFILE }
        settings.update { it.copy(ideaProfile = profile) }
        _events.emit(IdeasEvent.ProfileSaved)
    }

    companion object {
        const val MAX_PROFILE = 200

        fun factory(container: AppContainer): ViewModelProvider.Factory = viewModelFactory {
            initializer {
                IdeasViewModel(
                    repository = container.ideaRepository,
                    settings = container.settingsRepository,
                    configuredSecrets = container.secretStore.configured,
                    clock = { container.clock },
                    online = container::isOnline,
                )
            }
        }
    }
}
