package eus.gasteizpulse.domain.theme

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.render.SceneStyle
import org.junit.Assert.assertThrows
import org.junit.Test

class ThemeJsonTest {

    @Test
    fun `cada tema tiene valores de partida validos y distintos`() {
        val all = ThemePreset.entries.map { ThemeSettings.forPreset(it) }
        all.forEach { assertThat(it).isEqualTo(it.sanitized()) }
        assertThat(all.map { it.preset }).containsExactlyElementsIn(ThemePreset.entries)
        // Los radios van de casi cuadrado (Risograph) a muy redondeado (Pastel).
        assertThat(ThemeSettings.forPreset(ThemePreset.RISO).cornerRadius).isLessThan(8)
        assertThat(ThemeSettings.forPreset(ThemePreset.PASTEL).cornerRadius).isAtLeast(24)
    }

    @Test
    fun `sanitized lleva los valores a sus limites`() {
        val extreme = ThemeSettings(opacity = 7f, cornerRadius = -4, accent = 0x00112233)
        val clean = extreme.sanitized()
        assertThat(clean.opacity).isEqualTo(ThemeSettings.MAX_OPACITY)
        assertThat(clean.cornerRadius).isEqualTo(ThemeSettings.MIN_RADIUS)
        // El acento siempre es opaco.
        assertThat(clean.accent).isEqualTo(0xFF112233.toInt())
        assertThat(ThemeSettings(opacity = Float.NaN).sanitized().opacity).isEqualTo(ThemeSettings.DEFAULT_OPACITY)
        assertThat(ThemeSettings(opacity = 0f).sanitized().opacity).isEqualTo(ThemeSettings.MIN_OPACITY)
    }

    @Test
    fun `exportar e importar devuelve lo mismo para todos los temas`() {
        for (preset in ThemePreset.entries) {
            for (accent in listOf(null, 0xFFFF4FA3.toInt())) {
                val theme = ThemeSettings.forPreset(preset).copy(
                    accent = accent,
                    opacity = 0.65f,
                    cornerRadius = 21,
                    font = WidgetFont.FRAUNCES,
                    density = Density.SPACIOUS,
                )
                val bundle = ThemeBundle(theme, SceneStyle.GEOMETRIC)
                assertThat(ThemeJson.import(ThemeJson.export(bundle))).isEqualTo(bundle)
            }
        }
    }

    @Test
    fun `el JSON exportado es legible y usa claves en espanol`() {
        val text = ThemeJson.export(ThemeBundle(ThemeSettings.forPreset(ThemePreset.NEON).copy(accent = 0xFF00D4E6.toInt()), SceneStyle.MINIMAL))
        assertThat(text).contains("\"formato\": \"gasteiz-pulse-tema\"")
        assertThat(text).contains("\"tema\": \"neon\"")
        assertThat(text).contains("\"acento\": \"#00D4E6\"")
        assertThat(text).contains("\"escena\": \"minimal\"")
        assertThat(text).contains("\"tipografia\": \"jetbrains_mono\"")
    }

    @Test
    fun `un archivo minimo toma los valores del tema`() {
        val bundle = ThemeJson.import("""{"formato":"gasteiz-pulse-tema","tema":"pastel"}""")
        assertThat(bundle.theme).isEqualTo(ThemeSettings.forPreset(ThemePreset.PASTEL))
        assertThat(bundle.scene).isEqualTo(SceneStyle.ILLUSTRATED)
    }

    @Test
    fun `importar ignora claves desconocidas y limita los numeros`() {
        val bundle = ThemeJson.import(
            """{"formato":"gasteiz-pulse-tema","version":1,"tema":"niebla","radio_esquinas":999,"opacidad_fondo":0,"extra":true}""",
        )
        assertThat(bundle.theme.cornerRadius).isEqualTo(ThemeSettings.MAX_RADIUS)
        assertThat(bundle.theme.opacity).isEqualTo(ThemeSettings.MIN_OPACITY)
    }

    @Test
    fun `los errores de importacion explican el problema`() {
        fun message(text: String) = assertThrows(ThemeImportException::class.java) { ThemeJson.import(text) }.message.orEmpty()

        assertThat(message("   ")).contains("vacío")
        assertThat(message("esto no es json")).contains("JSON")
        assertThat(message("""{"tema":"neon"}""")).contains("formato")
        assertThat(message("""{"formato":"otra-cosa","tema":"neon"}""")).contains("formato")
        assertThat(message("""{"formato":"gasteiz-pulse-tema","tema":"arcoiris"}""")).contains("arcoiris")
        assertThat(message("""{"formato":"gasteiz-pulse-tema","tipografia":"comic"}""")).contains("tipografia")
        assertThat(message("""{"formato":"gasteiz-pulse-tema","acento":"rojo"}""")).contains("#RRGGBB")
        assertThat(message("""{"formato":"gasteiz-pulse-tema","version":9}""")).contains("versión más nueva")
        assertThat(message("""{"formato":"gasteiz-pulse-tema","radio_esquinas":"mucho"}""")).contains("JSON")
        assertThat(message("x".repeat(ThemeJson.MAX_CHARS + 1))).contains("grande")
    }

    @Test
    fun `los colores hexadecimales se leen con o sin almohadilla`() {
        assertThat(ThemeJson.parseHex("#00d4e6")).isEqualTo(0xFF00D4E6.toInt())
        assertThat(ThemeJson.parseHex("00D4E6")).isEqualTo(0xFF00D4E6.toInt())
        assertThat(ThemeJson.parseHexOrNull("#12345")).isNull()
        assertThat(ThemeJson.parseHexOrNull("#GGGGGG")).isNull()
        assertThat(ThemeJson.hex(0xFF0A0B0C.toInt())).isEqualTo("#0A0B0C")
    }
}
