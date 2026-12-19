package eus.gasteizpulse.preview

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.domain.weather.Precipitation
import eus.gasteizpulse.domain.weather.SceneInput
import eus.gasteizpulse.domain.weather.SkyModel
import eus.gasteizpulse.render.SceneRenderer
import eus.gasteizpulse.render.SceneStyle
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config
import org.robolectric.annotation.GraphicsMode
import java.io.File
import java.time.LocalDate
import java.time.LocalDateTime

/**
 * Hojas de contacto de la escena (build/previews/scenes_<estilo>.png): ocho situaciones
 * de cielo y tiempo para revisar el dibujo sin móvil.
 */
@RunWith(RobolectricTestRunner::class)
@GraphicsMode(GraphicsMode.Mode.NATIVE)
@Config(qualifiers = "xxhdpi")
class ScenePreviewTest {

    private data class Case(val label: String, val input: SceneInput)

    private fun case(
        label: String,
        time: LocalDateTime,
        cloud: Int = 10,
        precipitation: Precipitation = Precipitation.NONE,
        intensity: Float = 0f,
        fog: Float = 0f,
        storm: Boolean = false,
        wind: Double = 12.0,
        windFrom: Int = 300,
    ): Case {
        val sun = SkyModel.estimateSunTimes(time.toLocalDate())
        val sky = SkyModel.compute(time, sun)
        return Case(
            label,
            SceneInput(
                sky = sky, cloudCover = cloud, precipitation = precipitation, intensity = intensity,
                fog = fog, storm = storm, windSpeed = wind, windFromDegrees = windFrom,
                minuteOfDay = time.hour * 60 + time.minute, seed = time.toLocalDate().toEpochDay(),
            ),
        )
    }

    private val cases = listOf(
        case("Mediodía de junio", LocalDateTime.of(2026, 6, 20, 14, 0), cloud = 25),
        case("Atardecer", LocalDateTime.of(2026, 12, 19, 17, 40), cloud = 30),
        case("Hora azul", LocalDateTime.of(2026, 12, 19, 18, 25), cloud = 15),
        case("Noche con luna", LocalDateTime.of(2026, 12, 24, 23, 30), cloud = 5),
        case("Lluvia (fixture)", LocalDateTime.of(2026, 12, 19, 12, 0), cloud = 100, precipitation = Precipitation.RAIN, intensity = 0.45f, wind = 17.3, windFrom = 315),
        case("Niebla matinal", LocalDateTime.of(2026, 12, 21, 9, 15), cloud = 90, fog = 0.85f, wind = 3.0),
        case("Nieve", LocalDateTime.of(2027, 1, 15, 11, 0), cloud = 100, precipitation = Precipitation.SNOW, intensity = 0.6f, wind = 8.0),
        case("Tormenta de verano", LocalDateTime.of(2026, 7, 10, 19, 30), cloud = 95, precipitation = Precipitation.RAIN, intensity = 0.85f, storm = true, wind = 35.0, windFrom = 230),
    )

    @Test
    fun `hojas de contacto de la escena`() {
        SceneStyle.entries.forEach { style ->
            val tileW = 440
            val tileH = 300
            val columns = 4
            val rows = (cases.size + columns - 1) / columns
            val sheet = Bitmap.createBitmap(tileW * columns, (tileH + 44) * rows, Bitmap.Config.ARGB_8888)
            val canvas = Canvas(sheet)
            canvas.drawColor(Color.rgb(24, 28, 34))
            val label = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.WHITE; textSize = 26f }
            cases.forEachIndexed { i, case ->
                val x = (i % columns) * tileW.toFloat()
                val y = (i / columns) * (tileH + 44).toFloat()
                val tile = SceneRenderer.render(case.input, tileW - 8, tileH, style)
                canvas.drawBitmap(tile, x + 4, y, null)
                canvas.drawText(case.label, x + 10, y + tileH + 32, label)
            }
            val file = File(WidgetSnapshot.outputDir, "scenes_${style.name.lowercase()}.png")
            file.outputStream().use { sheet.compress(Bitmap.CompressFormat.PNG, 100, it) }
            assertThat(file.length()).isGreaterThan(10_000L)
        }
    }

    @Test
    fun `fases lunares`() {
        // Una lunación cada ~3,7 días para comprobar el creciente, el lleno y el menguante.
        val start = LocalDate.of(2026, 12, 9)
        val sheet = Bitmap.createBitmap(8 * 200, 220, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(sheet)
        repeat(8) { i ->
            val day = start.plusDays((i * 3.7).toLong())
            val c = case(day.toString(), day.atTime(23, 30), cloud = 0)
            canvas.drawBitmap(SceneRenderer.render(c.input, 196, 220, SceneStyle.ILLUSTRATED, scrims = false), i * 200f, 0f, null)
        }
        val file = File(WidgetSnapshot.outputDir, "moon_phases.png")
        file.outputStream().use { sheet.compress(Bitmap.CompressFormat.PNG, 100, it) }
        assertThat(file.length()).isGreaterThan(5_000L)
    }
}
