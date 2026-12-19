package eus.gasteizpulse.ui.appearance

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.viewmodel.initializer
import androidx.lifecycle.viewmodel.viewModelFactory
import eus.gasteizpulse.AppContainer
import eus.gasteizpulse.data.settings.SettingsRepository
import eus.gasteizpulse.domain.theme.Density
import eus.gasteizpulse.domain.theme.ThemeBundle
import eus.gasteizpulse.domain.theme.ThemeImportException
import eus.gasteizpulse.domain.theme.ThemeJson
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.domain.theme.WidgetFont
import eus.gasteizpulse.render.SceneStyle
import eus.gasteizpulse.widget.ui.WidgetThemes
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

/** Aviso que se enseña bajo el campo de importar: lo que ha pasado con el último intento. */
data class ThemeNotice(val text: String, val isError: Boolean)

data class AppearanceUiState(
    val theme: ThemeSettings = ThemeSettings(),
    val scene: SceneStyle = SceneStyle.ILLUSTRATED,
    val notice: ThemeNotice? = null,
    val loaded: Boolean = false,
) {
    /** El tema tal y como se exporta: el mismo texto que luego acepta "importar". */
    val json: String get() = ThemeJson.export(ThemeBundle(theme, scene))
}

/**
 * Apariencia del widget. Cada cambio se guarda al momento y redibuja los widgets colocados.
 *
 * @param onChanged redibuja los widgets (inyectado para poder probarlo).
 * @param dynamicSupported si el móvil admite Material You (Android 12 o superior).
 */
class AppearanceViewModel(
    private val settings: SettingsRepository,
    private val onChanged: suspend () -> Unit,
    val dynamicSupported: Boolean = WidgetThemes.dynamicSupported,
) : ViewModel() {

    private val notice = MutableStateFlow<ThemeNotice?>(null)

    val state: StateFlow<AppearanceUiState> =
        combine(settings.settings, notice) { s, n -> AppearanceUiState(s.theme, s.sceneStyle, n, loaded = true) }
            .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), AppearanceUiState())

    /**
     * Elegir un tema lo trae con sus propios valores (esquinas, fuente, transparencia); se conserva
     * la densidad, que es una preferencia de uso y no de estilo. El acento propio se descarta.
     */
    fun setPreset(preset: ThemePreset) = edit {
        if (preset == ThemePreset.MATERIAL_YOU && !dynamicSupported) it else ThemeSettings.forPreset(preset).copy(density = it.density)
    }

    /** Color de acento ARGB, o null para el del tema. */
    fun setAccent(argb: Int?) = edit { it.copy(accent = argb) }

    fun setOpacity(opacity: Float) = edit { it.copy(opacity = opacity) }

    fun setCornerRadius(dp: Int) = edit { it.copy(cornerRadius = dp) }

    fun setFont(font: WidgetFont) = edit { it.copy(font = font) }

    fun setDensity(density: Density) = edit { it.copy(density = density) }

    fun setScene(style: SceneStyle) = viewModelScope.launch {
        settings.update { it.copy(sceneStyle = style) }
        onChanged()
    }

    /** Vuelve a los valores de partida del tema elegido (la escena no se toca). */
    fun resetTheme() = edit { it.reset() }

    /** Lee un tema exportado y lo aplica; si no sirve, deja en [AppearanceUiState.notice] por qué. */
    fun importTheme(text: String) = viewModelScope.launch {
        try {
            val bundle = ThemeJson.import(text)
            settings.update { it.copy(theme = bundle.theme.sanitized(), sceneStyle = bundle.scene) }
            onChanged()
            val fallback = bundle.theme.preset == ThemePreset.MATERIAL_YOU && !dynamicSupported
            notice.value = ThemeNotice(
                text = if (fallback) {
                    "Tema importado. Material You necesita Android 12 o superior: en este móvil se verá como Niebla."
                } else {
                    "Tema \"${bundle.theme.preset.label}\" importado."
                },
                isError = false,
            )
        } catch (e: ThemeImportException) {
            notice.value = ThemeNotice(e.message ?: "No se pudo importar el tema.", isError = true)
        }
    }

    fun dismissNotice() {
        notice.value = null
    }

    /** Un aviso propio de la pantalla (por ejemplo, fallo al leer un archivo). */
    fun showError(text: String) {
        notice.value = ThemeNotice(text, isError = true)
    }

    private fun edit(transform: (ThemeSettings) -> ThemeSettings) = viewModelScope.launch {
        settings.updateTheme(transform)
        onChanged()
    }

    companion object {
        fun factory(container: AppContainer): ViewModelProvider.Factory = viewModelFactory {
            initializer { AppearanceViewModel(container.settingsRepository, container.widgetUpdater::updateAll) }
        }
    }
}
