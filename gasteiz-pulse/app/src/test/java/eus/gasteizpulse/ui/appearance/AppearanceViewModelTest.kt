package eus.gasteizpulse.ui.appearance

import androidx.datastore.core.DataStoreFactory
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.settings.PulseSettingsSerializer
import eus.gasteizpulse.data.settings.SettingsRepository
import eus.gasteizpulse.domain.theme.Density
import eus.gasteizpulse.domain.theme.ThemeBundle
import eus.gasteizpulse.domain.theme.ThemeJson
import eus.gasteizpulse.domain.theme.ThemePreset
import eus.gasteizpulse.domain.theme.ThemeSettings
import eus.gasteizpulse.domain.theme.WidgetFont
import eus.gasteizpulse.render.SceneStyle
import java.io.File
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import kotlinx.coroutines.test.TestScope
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder

/** Lógica de la pantalla Apariencia: qué se guarda, cuándo se redibuja el widget y cómo se importa. */
@OptIn(ExperimentalCoroutinesApi::class)
class AppearanceViewModelTest {

    @get:Rule
    val tmp = TemporaryFolder()

    private lateinit var settings: SettingsRepository
    private var redraws = 0

    @Before
    fun setUp() {
        Dispatchers.setMain(UnconfinedTestDispatcher())
        settings = SettingsRepository(DataStoreFactory.create(PulseSettingsSerializer, produceFile = { File(tmp.root, "s.json") }))
        redraws = 0
    }

    @After
    fun tearDown() = Dispatchers.resetMain()

    /** El estado solo se calcula mientras alguien lo observa (como en la pantalla): aquí se observa en segundo plano. */
    private suspend fun TestScope.vm(dynamic: Boolean = true): AppearanceViewModel {
        val vm = AppearanceViewModel(settings, onChanged = { redraws++ }, dynamicSupported = dynamic)
        backgroundScope.launch(UnconfinedTestDispatcher(testScheduler)) { vm.state.collect {} }
        vm.loaded()
        return vm
    }

    private suspend fun AppearanceViewModel.loaded() = state.first { it.loaded }

    /**
     * El estado llega de forma asíncrona (DataStore corre en otro hilo): se espera a que refleje lo que se acaba de hacer
     * en vez de leerlo a ciegas. Sin `withTimeout`: en `runTest` el tiempo es virtual y saltaría al instante.
     */
    private suspend fun AppearanceViewModel.stateWhere(condition: (AppearanceUiState) -> Boolean) =
        state.first { it.loaded && condition(it) }

    private suspend fun theme() = settings.settings.first().theme

    @Test
    fun `cada ajuste se guarda y redibuja el widget`() = runTest {
        val vm = vm()
        vm.setAccent(0xFFFF8A3D.toInt()).join()
        vm.setOpacity(0.6f).join()
        vm.setCornerRadius(30).join()
        vm.setFont(WidgetFont.FRAUNCES).join()
        vm.setDensity(Density.SPACIOUS).join()
        vm.setScene(SceneStyle.GEOMETRIC).join()

        assertThat(theme()).isEqualTo(
            ThemeSettings(ThemePreset.FOG, 0xFFFF8A3D.toInt(), 0.6f, 30, WidgetFont.FRAUNCES, Density.SPACIOUS),
        )
        assertThat(settings.settings.first().sceneStyle).isEqualTo(SceneStyle.GEOMETRIC)
        assertThat(redraws).isEqualTo(6)
        assertThat(vm.stateWhere { it.theme.cornerRadius == 30 }.theme.font).isEqualTo(WidgetFont.FRAUNCES)
    }

    @Test
    fun `los valores fuera de rango se corrigen al guardar`() = runTest {
        val vm = vm()
        vm.setOpacity(7f).join()
        vm.setCornerRadius(-5).join()
        assertThat(theme().opacity).isEqualTo(ThemeSettings.MAX_OPACITY)
        assertThat(theme().cornerRadius).isEqualTo(ThemeSettings.MIN_RADIUS)
    }

    @Test
    fun `elegir un tema trae sus valores pero conserva la densidad`() = runTest {
        val vm = vm()
        vm.setDensity(Density.COMPACT).join()
        vm.setAccent(0xFF00D4E6.toInt()).join()
        vm.setPreset(ThemePreset.PASTEL).join()
        assertThat(theme()).isEqualTo(ThemeSettings.forPreset(ThemePreset.PASTEL).copy(density = Density.COMPACT))
        assertThat(theme().accent).isNull()
    }

    @Test
    fun `Material You se rechaza donde no hay color dinamico`() = runTest {
        val vm = vm(dynamic = false)
        vm.setPreset(ThemePreset.NEON).join()
        vm.setPreset(ThemePreset.MATERIAL_YOU).join()
        assertThat(theme().preset).isEqualTo(ThemePreset.NEON)
        vm(dynamic = true).setPreset(ThemePreset.MATERIAL_YOU).join()
        assertThat(theme().preset).isEqualTo(ThemePreset.MATERIAL_YOU)
    }

    @Test
    fun `restablecer vuelve a los valores del tema y no toca la escena`() = runTest {
        val vm = vm()
        vm.setPreset(ThemePreset.RISO).join()
        vm.setCornerRadius(30).join()
        vm.setAccent(0xFFFF4FA3.toInt()).join()
        vm.setScene(SceneStyle.MINIMAL).join()
        vm.resetTheme().join()
        assertThat(theme()).isEqualTo(ThemeSettings.forPreset(ThemePreset.RISO))
        assertThat(settings.settings.first().sceneStyle).isEqualTo(SceneStyle.MINIMAL)
    }

    @Test
    fun `exportar e importar devuelve el mismo tema`() = runTest {
        val vm = vm()
        vm.setPreset(ThemePreset.NEON).join()
        vm.setAccent(0xFFFF4FA3.toInt()).join()
        vm.setCornerRadius(6).join()
        vm.setScene(SceneStyle.GEOMETRIC).join()
        val exported = vm.stateWhere { it.scene == SceneStyle.GEOMETRIC && it.theme.cornerRadius == 6 }.json
        assertThat(exported).contains(ThemeJson.FORMAT)

        // Se cambia todo y se importa lo exportado.
        vm.setPreset(ThemePreset.PASTEL).join()
        vm.setScene(SceneStyle.MINIMAL).join()
        vm.importTheme(exported).join()

        assertThat(theme().preset).isEqualTo(ThemePreset.NEON)
        assertThat(theme().accent).isEqualTo(0xFFFF4FA3.toInt())
        assertThat(theme().cornerRadius).isEqualTo(6)
        assertThat(settings.settings.first().sceneStyle).isEqualTo(SceneStyle.GEOMETRIC)
        val notice = vm.stateWhere { it.notice != null }.notice!!
        assertThat(notice.isError).isFalse()
        assertThat(notice.text).contains("Neón nocturno")
    }

    @Test
    fun `un archivo roto no cambia nada y explica por que`() = runTest {
        val vm = vm()
        vm.setPreset(ThemePreset.RISO).join()
        val before = theme()
        redraws = 0

        vm.importTheme("esto no es un tema").join()
        assertThat(vm.stateWhere { it.notice != null }.notice!!.isError).isTrue()
        vm.importTheme("""{"formato":"otra-cosa"}""").join()
        assertThat(vm.stateWhere { it.notice?.text?.contains("formato") == true }.notice!!.isError).isTrue()
        vm.importTheme(ThemeJson.export(ThemeBundle(before, SceneStyle.ILLUSTRATED)).replace("riso", "inventado")).join()
        assertThat(vm.stateWhere { it.notice?.text?.contains("inventado") == true }.notice!!.isError).isTrue()

        assertThat(theme()).isEqualTo(before)
        assertThat(redraws).isEqualTo(0)

        vm.dismissNotice()
        assertThat(vm.stateWhere { it.notice == null }.notice).isNull()
    }

    @Test
    fun `importar Material You sin color dinamico avisa de que se vera como Niebla`() = runTest {
        val vm = vm(dynamic = false)
        vm.importTheme("""{"formato":"gasteiz-pulse-tema","version":1,"tema":"material_you"}""").join()
        val notice = vm.stateWhere { it.notice != null }.notice!!
        assertThat(notice.text).contains("Niebla")
        assertThat(notice.isError).isFalse()
    }
}
