package eus.gasteizpulse.domain.theme

import eus.gasteizpulse.render.SceneStyle
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.json.Json

/** Tema completo tal y como se exporta e importa: apariencia más estilo de la escena. */
data class ThemeBundle(val theme: ThemeSettings, val scene: SceneStyle)

/** Un archivo de tema que no se puede leer. El mensaje está pensado para enseñarlo tal cual. */
class ThemeImportException(message: String) : Exception(message)

/** Formato del archivo (claves en español, valores con nombres cortos). */
@Serializable
private data class ThemeFile(
    @SerialName("formato") val format: String? = null,
    @SerialName("version") val version: Int? = null,
    @SerialName("tema") val preset: String? = null,
    @SerialName("acento") val accent: String? = null,
    @SerialName("opacidad_fondo") val opacity: Float? = null,
    @SerialName("radio_esquinas") val cornerRadius: Int? = null,
    @SerialName("tipografia") val font: String? = null,
    @SerialName("densidad") val density: String? = null,
    @SerialName("escena") val scene: String? = null,
)

/**
 * Exporta e importa el tema como JSON.
 *
 * Importar es estricto con la forma (formato, versión, valores conocidos) y tolerante con lo
 * que falta: un campo ausente toma el valor del tema elegido. Los números se llevan a sus
 * límites, así que un archivo manipulado no puede dejar el widget inservible.
 */
object ThemeJson {

    const val FORMAT = "gasteiz-pulse-tema"
    const val VERSION = 1

    /** Tamaño máximo aceptado (un tema real ocupa unos 200 bytes). */
    const val MAX_CHARS = 4_000

    private val reader = Json { ignoreUnknownKeys = true; isLenient = true }
    private val writer = Json { prettyPrint = true; encodeDefaults = true }

    private val presetIds = mapOf(
        "niebla" to ThemePreset.FOG,
        "neon" to ThemePreset.NEON,
        "riso" to ThemePreset.RISO,
        "pastel" to ThemePreset.PASTEL,
        "material_you" to ThemePreset.MATERIAL_YOU,
    )
    private val fontIds = mapOf(
        "space_grotesk" to WidgetFont.SPACE_GROTESK,
        "fraunces" to WidgetFont.FRAUNCES,
        "bricolage" to WidgetFont.BRICOLAGE,
        "jetbrains_mono" to WidgetFont.JETBRAINS_MONO,
    )
    private val densityIds = mapOf(
        "compacta" to Density.COMPACT,
        "normal" to Density.COMFORTABLE,
        "espaciosa" to Density.SPACIOUS,
    )
    private val sceneIds = mapOf(
        "ilustrado" to SceneStyle.ILLUSTRATED,
        "geometrico" to SceneStyle.GEOMETRIC,
        "minimal" to SceneStyle.MINIMAL,
    )

    fun export(bundle: ThemeBundle): String {
        val theme = bundle.theme.sanitized()
        val file = ThemeFile(
            format = FORMAT,
            version = VERSION,
            preset = presetIds.idOf(theme.preset),
            accent = theme.accent?.let(::hex),
            opacity = (theme.opacity * 100).toInt() / 100f,
            cornerRadius = theme.cornerRadius,
            font = fontIds.idOf(theme.font),
            density = densityIds.idOf(theme.density),
            scene = sceneIds.idOf(bundle.scene),
        )
        return writer.encodeToString(ThemeFile.serializer(), file)
    }

    /** @throws ThemeImportException si el texto no es un tema válido. */
    fun import(text: String): ThemeBundle {
        val trimmed = text.trim()
        if (trimmed.isEmpty()) throw ThemeImportException("No hay nada que importar: el texto está vacío.")
        if (trimmed.length > MAX_CHARS) throw ThemeImportException("El archivo es demasiado grande para ser un tema.")
        val file = try {
            reader.decodeFromString(ThemeFile.serializer(), trimmed)
        } catch (e: SerializationException) {
            throw ThemeImportException("No es un JSON de tema válido. Revisa que esté completo y sin cortes.")
        } catch (e: IllegalArgumentException) {
            throw ThemeImportException("No es un JSON de tema válido. Revisa que esté completo y sin cortes.")
        }
        if (file.format != FORMAT) throw ThemeImportException("No parece un tema de Gasteiz Pulse (falta \"formato\": \"$FORMAT\").")
        val version = file.version ?: VERSION
        if (version > VERSION) {
            throw ThemeImportException("Este tema es de una versión más nueva ($version). Actualiza la app para usarlo.")
        }

        val preset = file.preset?.let { presetIds.pick("tema", it) } ?: ThemePreset.FOG
        val base = ThemeSettings.forPreset(preset)
        val theme = base.copy(
            accent = file.accent?.let { parseHex(it) },
            opacity = file.opacity ?: base.opacity,
            cornerRadius = file.cornerRadius ?: base.cornerRadius,
            font = file.font?.let { fontIds.pick("tipografia", it) } ?: base.font,
            density = file.density?.let { densityIds.pick("densidad", it) } ?: base.density,
        ).sanitized()
        val scene = file.scene?.let { sceneIds.pick("escena", it) } ?: SceneStyle.ILLUSTRATED
        return ThemeBundle(theme, scene)
    }

    /** "#RRGGBB" en mayúsculas. */
    fun hex(argb: Int): String = "#%06X".format(argb and 0xFFFFFF)

    /** Lee "#RRGGBB" o "RRGGBB" y devuelve el ARGB opaco, o falla con un mensaje claro. */
    fun parseHex(text: String): Int {
        val digits = text.trim().removePrefix("#")
        if (digits.length != 6 || digits.any { it !in "0123456789abcdefABCDEF" }) {
            throw ThemeImportException("El color \"$text\" no es válido: usa el formato #RRGGBB.")
        }
        return 0xFF000000.toInt() or digits.toInt(16)
    }

    /** Lo mismo que [parseHex], pero devuelve null si no es válido (para el campo de la pantalla). */
    fun parseHexOrNull(text: String): Int? = try {
        parseHex(text)
    } catch (e: ThemeImportException) {
        null
    }

    private fun <T> Map<String, T>.idOf(value: T): String = entries.first { it.value == value }.key

    private fun <T> Map<String, T>.pick(field: String, id: String): T =
        this[id.trim().lowercase()]
            ?: throw ThemeImportException("Valor desconocido en \"$field\": \"$id\". Admitidos: ${keys.joinToString(", ")}.")
}
