package eus.gasteizpulse.render

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.LinearGradient
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RadialGradient
import android.graphics.RectF
import android.graphics.Shader
import eus.gasteizpulse.domain.weather.Precipitation
import eus.gasteizpulse.domain.weather.SceneInput
import eus.gasteizpulse.render.ColorMath.alpha
import eus.gasteizpulse.render.ColorMath.lerp
import eus.gasteizpulse.render.ColorMath.smoothstep
import kotlinx.serialization.Serializable
import java.util.Random
import kotlin.math.PI
import kotlin.math.abs
import kotlin.math.cos
import kotlin.math.exp
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt
import kotlin.math.sin

/** Estilo de la escena (ajuste de personalización). */
@Serializable
enum class SceneStyle(val label: String) {
    ILLUSTRATED("Ilustrado"),
    GEOMETRIC("Geométrico"),
    MINIMAL("Minimal"),
}

/**
 * Pinta la escena generativa de Vitoria-Gasteiz en un Bitmap: cielo según la hora real,
 * sol o luna, estrellas, nubes movidas por el viento, los Montes de Vitoria, el casco
 * viejo con las torres de la Catedral de Santa María y de San Miguel, y encima la
 * lluvia, la nieve, la niebla o la tormenta.
 *
 * Determinista: la misma entrada da siempre la misma imagen (semilla por día).
 */
object SceneRenderer {

    fun render(
        input: SceneInput,
        widthPx: Int,
        heightPx: Int,
        style: SceneStyle = SceneStyle.ILLUSTRATED,
        scrims: Boolean = true,
    ): Bitmap {
        val bitmap = Bitmap.createBitmap(max(1, widthPx), max(1, heightPx), Bitmap.Config.ARGB_8888)
        draw(Canvas(bitmap), input, bitmap.width.toFloat(), bitmap.height.toFloat(), style, scrims)
        return bitmap
    }

    fun draw(canvas: Canvas, input: SceneInput, width: Float, height: Float, style: SceneStyle, scrims: Boolean) {
        ScenePainter(canvas, input, width, height, style).paint(scrims)
    }
}

private class ScenePainter(
    private val canvas: Canvas,
    private val input: SceneInput,
    private val w: Float,
    private val h: Float,
    private val style: SceneStyle,
) {
    /** Unidad de dibujo: 1 % de la altura. El paisaje escala con la altura. */
    private val hu = h / 100f
    private val colors = SkyPalette.colors(input)
    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val horizonY = h * 0.70f
    private val cloudiness = input.cloudCover / 100f

    /** Hacia dónde empuja el viento en horizontal (+1 derecha, −1 izquierda). */
    private val windSign: Float = (-sin(Math.toRadians(input.windFromDegrees.toDouble()))).toFloat()
        .let { if (abs(it) < 0.15f) 0.15f else it }

    private val illustrated = style == SceneStyle.ILLUSTRATED
    private val geometric = style == SceneStyle.GEOMETRIC
    private val minimal = style == SceneStyle.MINIMAL

    fun paint(scrims: Boolean) {
        drawSky()
        if (input.storm) drawFlash()
        drawHorizonGlow()
        drawStars()
        drawSun()
        drawMoon()
        drawClouds()
        drawMountains()
        drawFogBand(top = 0.50f, peak = 0.66f, bottom = 0.80f, strength = 0.75f)
        drawCity()
        drawFogBand(top = 0.72f, peak = 0.9f, bottom = 1.0f, strength = 0.5f)
        drawPrecipitation()
        if (input.storm) drawLightning()
        if (scrims) drawScrims()
    }

    // ---------------------------------------------------------------- Cielo

    private fun drawSky() {
        val bottom = horizonY + 10 * hu
        if (geometric) {
            // Cielo en franjas planas (posterizado).
            val bands = 5
            for (i in 0 until bands) {
                val t = (i + 0.5f) / bands
                paint.shader = null
                paint.color = skyAt(t)
                canvas.drawRect(0f, bottom * i / bands, w, bottom * (i + 1) / bands + 1, paint)
            }
            paint.color = colors.horizon
            canvas.drawRect(0f, bottom, w, h, paint)
            return
        }
        paint.shader = LinearGradient(
            0f, 0f, 0f, bottom,
            intArrayOf(colors.top, colors.mid, colors.horizon),
            floatArrayOf(0f, if (minimal) 0.6f else 0.55f, 1f),
            Shader.TileMode.CLAMP,
        )
        canvas.drawRect(0f, 0f, w, h, paint)
        paint.shader = null
    }

    private fun skyAt(t: Float): Int =
        if (t < 0.55f) lerp(colors.top, colors.mid, t / 0.55f) else lerp(colors.mid, colors.horizon, (t - 0.55f) / 0.45f)

    private fun drawFlash() {
        paint.shader = null
        paint.color = alpha(0xFFE8ECFF.toInt(), 0.10f)
        canvas.drawRect(0f, 0f, w, horizonY, paint)
    }

    /** Resplandor naranja en el horizonte al amanecer y al atardecer. */
    private fun drawHorizonGlow() {
        val strength = colors.golden * (1f - cloudiness * 0.7f)
        if (strength < 0.03f || minimal) return
        val x = if (input.sky.isMorning) w * 0.18f else w * 0.82f
        val radius = max(w, h) * 0.55f
        paint.shader = RadialGradient(
            x, horizonY, radius,
            intArrayOf(alpha(0xFFFFA36B.toInt(), 0.55f * strength), alpha(0xFFFFA36B.toInt(), 0f)),
            null, Shader.TileMode.CLAMP,
        )
        canvas.drawRect(0f, 0f, w, h, paint)
        paint.shader = null
    }

    private fun drawStars() {
        val visible = input.sky.starVisibility * (1f - smoothstep(0.3f, 0.9f, cloudiness)) * (1f - input.fog)
        if (visible < 0.03f) return
        val random = Random(input.seed * 7 + 1)
        val count = when (style) {
            SceneStyle.ILLUSTRATED -> 70
            SceneStyle.GEOMETRIC -> 45
            SceneStyle.MINIMAL -> 20
        }
        paint.shader = null
        repeat(count) {
            val x = random.nextFloat() * w
            val y = random.nextFloat() * horizonY * 0.85f
            val r = (0.12f + random.nextFloat() * 0.3f) * hu
            val a = (0.35f + random.nextFloat() * 0.65f) * visible
            paint.color = alpha(0xFFFFFFFF.toInt(), a)
            if (geometric && r > 0.34f * hu) {
                drawSparkle(x, y, r * 3f)
            } else {
                canvas.drawCircle(x, y, max(r, 0.6f), paint)
                if (illustrated && r > 0.36f * hu) {
                    paint.color = alpha(0xFFBFD4FF.toInt(), a * 0.25f)
                    canvas.drawCircle(x, y, r * 3f, paint)
                }
            }
        }
    }

    private fun drawSparkle(x: Float, y: Float, r: Float) {
        val path = Path().apply {
            moveTo(x, y - r)
            lineTo(x + r * 0.22f, y - r * 0.22f)
            lineTo(x + r, y)
            lineTo(x + r * 0.22f, y + r * 0.22f)
            lineTo(x, y + r)
            lineTo(x - r * 0.22f, y + r * 0.22f)
            lineTo(x - r, y)
            lineTo(x - r * 0.22f, y - r * 0.22f)
            close()
        }
        canvas.drawPath(path, paint)
    }

    // ---------------------------------------------------------------- Sol y luna

    /** Punto del arco celeste: progreso 0–1 de izquierda a derecha, altura 0–1. */
    private fun arcX(progress: Double) = (w * (0.12 + 0.76 * progress)).toFloat()
    private fun arcY(heightFraction: Double) = (horizonY - (horizonY - h * 0.16f) * heightFraction).toFloat()

    private fun drawSun() {
        val progress = input.sky.sunProgress ?: return
        val sky = input.sky
        val arcScale = (sky.maxSunAltitude / 70.0).coerceIn(0.45, 1.0)
        val x = arcX(progress)
        val y = arcY(sin(PI * progress) * arcScale)
        val r = 4.4f * hu
        val warmth = smoothstep(0f, 14f, sky.sunAltitude.toFloat())
        val sunColor = lerp(0xFFFFB067.toInt(), 0xFFFFF4D6.toInt(), warmth)
        val veil = smoothstep(0.55f, 0.95f, cloudiness) + input.fog * 0.4f
        val discAlpha = (1f - veil).coerceIn(0f, 1f)

        if (!minimal) {
            paint.shader = RadialGradient(
                x, y, r * if (illustrated) 6f else 3.5f,
                intArrayOf(alpha(sunColor, 0.45f * (0.25f + discAlpha * 0.75f)), alpha(sunColor, 0f)),
                null, Shader.TileMode.CLAMP,
            )
            canvas.drawCircle(x, y, r * if (illustrated) 6f else 3.5f, paint)
            paint.shader = null
        }
        if (geometric) {
            paint.color = alpha(sunColor, 0.25f * discAlpha)
            canvas.drawCircle(x, y, r * 1.9f, paint)
            paint.color = alpha(sunColor, 0.4f * discAlpha)
            canvas.drawCircle(x, y, r * 1.4f, paint)
        }
        if (discAlpha > 0.02f) {
            paint.color = alpha(sunColor, discAlpha)
            canvas.drawCircle(x, y, r, paint)
        }
    }

    private fun drawMoon() {
        val progress = input.sky.nightProgress ?: return
        if (input.sky.sunAltitude > -3) return
        val x = arcX(progress)
        val y = arcY(sin(PI * progress) * 0.75)
        val r = 3.4f * hu
        val veil = smoothstep(0.6f, 1f, cloudiness) * 0.8f + input.fog * 0.5f
        val a = (1f - veil).coerceIn(0.08f, 1f) * smoothstep(-3f, -9f, input.sky.sunAltitude.toFloat()).coerceAtLeast(0.5f)
        val moonColor = 0xFFF2EFDF.toInt()

        if (illustrated) {
            paint.shader = RadialGradient(
                x, y, r * 4.5f,
                intArrayOf(alpha(0xFFDDE6FF.toInt(), 0.28f * a * input.sky.moonIllumination.toFloat()), alpha(0xFFDDE6FF.toInt(), 0f)),
                null, Shader.TileMode.CLAMP,
            )
            canvas.drawCircle(x, y, r * 4.5f, paint)
            paint.shader = null
        }
        // Parte en sombra: tapa las estrellas y deja intuir el disco.
        paint.color = alpha(lerp(colors.top, 0xFFFFFFFF.toInt(), 0.08f), 0.9f * a)
        canvas.drawCircle(x, y, r, paint)

        paint.color = alpha(moonColor, a)
        canvas.drawPath(moonLitPath(x, y, r, input.sky.moonPhase), paint)
    }

    /**
     * Parte iluminada de la luna: medio disco (derecho si crece, izquierdo si mengua)
     * más o menos una elipse cuyo ancho depende de la fase.
     */
    private fun moonLitPath(cx: Float, cy: Float, r: Float, phase: Double): Path {
        val k = cos(2 * PI * phase).toFloat()
        val waxing = phase < 0.5
        val oval = RectF(cx - r, cy - r, cx + r, cy + r)
        val half = Path().apply {
            arcTo(oval, if (waxing) -90f else 90f, 180f, true)
            close()
        }
        val terminator = Path().apply { addOval(RectF(cx - abs(k) * r, cy - r, cx + abs(k) * r, cy + r), Path.Direction.CW) }
        half.op(terminator, if (k > 0) Path.Op.DIFFERENCE else Path.Op.UNION)
        return half
    }

    // ---------------------------------------------------------------- Nubes

    private fun drawClouds() {
        val cover = input.cloudCover
        if (cover >= 80) drawCloudDeck()
        val count = when {
            cover < 5 -> 0
            cover < 15 -> 1
            else -> (1 + cloudiness * 6).roundToInt()
        }
        if (count == 0) return
        val random = Random(input.seed * 13 + 5)
        // Desplazamiento por el viento: ~4 % del ancho cada 15 min con 20 km/h.
        val pxPerMinute = w * 0.003f * (input.windSpeed.toFloat() / 20f).coerceIn(0.2f, 3f)
        val tilt = windSign * min(input.windSpeed.toFloat() / 80f, 0.35f)
        val stretch = 1f + min(input.windSpeed.toFloat() / 100f, 0.4f)

        repeat(count) { i ->
            val cw = (13f + random.nextFloat() * 13f) * hu * (1f + cloudiness * 0.5f) * stretch
            val ch = cw * (0.32f + random.nextFloat() * 0.1f) / stretch
            val baseY = h * (0.16f + 0.30f * (i + random.nextFloat()) / count)
            val span = w + cw * 2
            val x0 = random.nextFloat() * span
            val drift = windSign * pxPerMinute * input.minuteOfDay
            val left = (((x0 + drift) % span) + span) % span - cw
            val depth = 0.75f + 0.25f * random.nextFloat()

            canvas.save()
            canvas.translate(left + cw / 2, baseY)
            canvas.skew(-tilt, 0f)
            when (style) {
                SceneStyle.ILLUSTRATED -> puffyCloud(cw, ch, depth, random)
                SceneStyle.GEOMETRIC -> pillCloud(cw, ch, depth, random)
                SceneStyle.MINIMAL -> wispCloud(cw, ch, depth)
            }
            canvas.restore()
        }
    }

    /** Nube ilustrada: varias bolas con degradado de luz arriba y sombra abajo. */
    private fun puffyCloud(cw: Float, ch: Float, depth: Float, random: Random) {
        val body = lerp(colors.cloudBody, colors.top, (1f - depth) * 0.35f)
        val top = ColorMath.lighten(body, 0.12f * colors.light)
        val base = colors.cloudShade
        paint.shader = LinearGradient(0f, -ch, 0f, 0f, top, base, Shader.TileMode.CLAMP)
        paint.alpha = (235 * depth).roundToInt().coerceIn(0, 255)
        val lumps = 3 + random.nextInt(3)
        for (j in 0 until lumps) {
            val t = (j + 0.5f) / lumps
            val cx = -cw / 2 + cw * t
            val r = ch * (0.45f + 0.55f * sin(PI * t).toFloat()) * (0.8f + random.nextFloat() * 0.3f)
            canvas.drawCircle(cx, -r * 0.55f, r, paint)
        }
        canvas.drawRoundRect(-cw / 2, -ch * 0.45f, cw / 2, 0f, ch * 0.25f, ch * 0.25f, paint)
        paint.shader = null
        paint.alpha = 255
    }

    /** Nube geométrica: píldoras planas superpuestas. */
    private fun pillCloud(cw: Float, ch: Float, depth: Float, random: Random) {
        paint.shader = null
        val h1 = ch * 0.5f
        paint.color = alpha(colors.cloudShade, depth)
        canvas.drawRoundRect(-cw / 2, -h1, cw / 2, 0f, h1 / 2, h1 / 2, paint)
        paint.color = alpha(colors.cloudBody, depth)
        val offset = (random.nextFloat() - 0.5f) * cw * 0.2f
        canvas.drawRoundRect(-cw * 0.32f + offset, -h1 * 1.8f, cw * 0.28f + offset, -h1 * 0.55f, h1 / 2, h1 / 2, paint)
    }

    /** Nube minimal: una veladura alargada. */
    private fun wispCloud(cw: Float, ch: Float, depth: Float) {
        paint.shader = null
        paint.color = alpha(colors.cloudBody, 0.55f * depth)
        val hh = ch * 0.22f
        canvas.drawRoundRect(-cw / 2, -hh, cw / 2, hh, hh, hh, paint)
    }

    /** Cielo cubierto: un techo de nubes que se funde hacia abajo. */
    private fun drawCloudDeck() {
        val strength = smoothstep(0.8f, 1f, cloudiness)
        val bottom = h * 0.5f
        paint.shader = LinearGradient(
            0f, 0f, 0f, bottom,
            intArrayOf(alpha(colors.cloudShade, 0.9f * strength), alpha(colors.cloudBody, 0.55f * strength), alpha(colors.cloudBody, 0f)),
            floatArrayOf(0f, 0.55f, 1f),
            Shader.TileMode.CLAMP,
        )
        canvas.drawRect(0f, 0f, w, bottom, paint)
        paint.shader = null
        if (!illustrated) return
        // Panza ondulada del techo de nubes.
        val random = Random(input.seed * 17 + 3)
        paint.color = alpha(colors.cloudShade, 0.55f * strength)
        val shift = (windSign * w * 0.002f * input.minuteOfDay) % (12 * hu)
        var x = -12 * hu + shift
        while (x < w + 12 * hu) {
            val r = (5f + random.nextFloat() * 4f) * hu
            canvas.drawCircle(x, h * 0.2f + random.nextFloat() * 4 * hu, r, paint)
            x += r * 1.3f
        }
    }

    // ---------------------------------------------------------------- Montes de Vitoria

    private fun farRidge(x: Float): Float {
        val t = x / w
        val n = 0.5f + 0.5f * (0.55f * sin(2 * PI * (1.1 * t + 0.15)) + 0.3f * sin(2 * PI * (2.7 * t + 0.6)) +
            0.15f * sin(2 * PI * (6.3 * t + 0.3))).toFloat()
        return h * (0.60f - 0.10f * n)
    }

    private fun nearRidge(x: Float): Float {
        val t = x / w
        val n = 0.5f + 0.5f * (0.5f * sin(2 * PI * (0.8 * t + 0.55)) + 0.35f * sin(2 * PI * (2.2 * t + 0.1)) +
            0.15f * sin(2 * PI * (5.1 * t + 0.8))).toFloat()
        return h * (0.675f - 0.06f * n)
    }

    private fun drawMountains() {
        paint.shader = null
        paint.color = colors.farMountain
        canvas.drawPath(ridgePath(::farRidge, if (geometric) 9 else 60), paint)
        if (minimal) return
        // El monte cercano baja hasta la Llanada, que se ve más clara por la bruma.
        val plain = ColorMath.lerp(colors.nearMountain, colors.horizon, 0.3f)
        if (geometric) {
            paint.color = colors.nearMountain
            canvas.drawPath(ridgePath(::nearRidge, 7), paint)
            paint.color = plain
            canvas.drawRect(0f, h * 0.74f, w, h, paint)
        } else {
            paint.shader = LinearGradient(0f, h * 0.6f, 0f, h * 0.86f, colors.nearMountain, plain, Shader.TileMode.CLAMP)
            canvas.drawPath(ridgePath(::nearRidge, 60), paint)
            paint.shader = null
        }
    }

    private fun ridgePath(profile: (Float) -> Float, samples: Int): Path = Path().apply {
        moveTo(0f, h)
        for (i in 0..samples) {
            val x = w * i / samples
            lineTo(x, profile(x))
        }
        lineTo(w, h)
        close()
    }

    // ---------------------------------------------------------------- Casco viejo

    /** La colina de la "almendra" medieval, centrada bajo las torres. */
    private fun hill(xFraction: Float): Float {
        val d = (xFraction - 0.70f) / 0.22f
        return 9f * hu * exp(-d * d)
    }

    private val lightsOn: Float get() = 1f - smoothstep(0.25f, 0.6f, colors.light)

    private fun drawCity() {
        val random = Random(input.seed * 3 + 11)
        val silhouette = colors.silhouette
        val backColor = if (minimal) silhouette else lerp(silhouette, colors.nearMountain, 0.45f)
        val towerColor = if (minimal) silhouette else lerp(silhouette, colors.nearMountain, 0.2f)

        // Fila trasera de casas sobre la colina.
        houseRow(random, baseOffset = 0f, minHeight = 10f, maxHeight = 17f, color = backColor, windows = !minimal)
        santaMaria(w * 0.635f, h - hill(0.635f) - 3 * hu, towerColor)
        sanMiguel(w * 0.80f, h - hill(0.80f) - 2 * hu, towerColor)
        // Fila delantera, más baja y oscura, con árboles (la capital verde).
        if (!minimal) trees(random, silhouette)
        houseRow(random, baseOffset = 0f, minHeight = 4f, maxHeight = 8f, color = silhouette, windows = illustrated, flat = true)
    }

    /** Arbolado del Anillo Verde a la izquierda: copas redondas o chopos según el estilo. */
    private fun trees(random: Random, color: Int) {
        paint.shader = null
        paint.color = ColorMath.lerp(color, 0xFF1F3A2C.toInt(), 0.25f * colors.light)
        var x = w * (0.02f + random.nextFloat() * 0.04f)
        while (x < w * 0.48f) {
            val size = (3.2f + random.nextFloat() * 2.2f) * hu
            val baseY = h - 6f * hu
            if (geometric) {
                val path = Path().apply {
                    moveTo(x - size * 0.45f, baseY)
                    lineTo(x, baseY - size * 3.2f)
                    lineTo(x + size * 0.45f, baseY)
                    close()
                }
                canvas.drawPath(path, paint)
            } else {
                canvas.drawRect(x - 0.3f * hu, baseY - size, x + 0.3f * hu, baseY + 2 * hu, paint)
                canvas.drawCircle(x, baseY - size * 1.2f, size, paint)
                canvas.drawCircle(x - size * 0.55f, baseY - size * 0.7f, size * 0.7f, paint)
                canvas.drawCircle(x + size * 0.6f, baseY - size * 0.75f, size * 0.65f, paint)
            }
            x += size * (1.8f + random.nextFloat() * 1.6f)
        }
    }

    private fun houseRow(
        random: Random,
        baseOffset: Float,
        minHeight: Float,
        maxHeight: Float,
        color: Int,
        windows: Boolean,
        flat: Boolean = false,
    ) {
        var x = -2 * hu
        val houses = mutableListOf<RectF>()
        val path = Path()
        while (x < w) {
            val hw = (4f + random.nextFloat() * 4.5f) * hu
            val hillHere = if (flat) 0f else hill((x + hw / 2) / w)
            val top = h - baseOffset - hillHere - (minHeight + random.nextFloat() * (maxHeight - minHeight)) * hu
            val rect = RectF(x, top, x + hw + 0.5f, h)
            path.addRect(rect, Path.Direction.CW)
            if (!minimal && random.nextFloat() < 0.65f) {
                // Tejado a dos aguas.
                val peak = (if (geometric) 3.5f else 2.2f + random.nextFloat() * 1.8f) * hu
                path.moveTo(x - 0.3f * hu, top)
                path.lineTo(x + hw / 2, top - peak)
                path.lineTo(x + hw + 0.8f * hu, top)
                path.close()
            }
            houses += rect
            x += hw
        }
        paint.shader = null
        paint.color = color
        canvas.drawPath(path, paint)

        if (!windows || lightsOn < 0.05f) return
        houses.forEach { rect ->
            val count = random.nextInt(4)
            repeat(count) {
                if (random.nextFloat() < 0.45f) {
                    val wx = rect.left + (0.8f + random.nextFloat() * (rect.width() / hu - 2.4f).coerceAtLeast(0f)) * hu
                    val wy = rect.top + (1.2f + random.nextFloat() * (rect.height() / hu - 4f).coerceIn(0f, 6f)) * hu
                    paint.color = alpha(0xFFFFC46B.toInt(), lightsOn * (0.65f + random.nextFloat() * 0.35f))
                    canvas.drawRect(wx, wy, wx + 0.8f * hu, wy + 1.1f * hu, paint)
                }
            }
        }
    }

    /**
     * Catedral de Santa María: nave a dos aguas, torre cuadrada, campanario con
     * vanos apuntados, pináculos en las esquinas y chapitel puntiagudo.
     */
    private fun santaMaria(cx: Float, base: Float, color: Int) {
        val lit = illustrated && lightsOn > 0.05f
        val towerColor = if (lit) lerp(color, 0xFF8A6A45.toInt(), 0.4f * lightsOn) else color
        if (lit) floodlight(cx, base, 30 * hu)
        val path = Path()
        // Nave.
        path.addRect(cx - 15 * hu, base - 16 * hu, cx - 2 * hu, base, Path.Direction.CW)
        path.moveTo(cx - 15.5f * hu, base - 16 * hu)
        path.lineTo(cx - 8.5f * hu, base - 21 * hu)
        path.lineTo(cx - 1.5f * hu, base - 16 * hu)
        path.close()
        paint.shader = null
        paint.color = color
        canvas.drawPath(path, paint)

        val tower = Path()
        tower.addRect(cx - 3 * hu, base - 36 * hu, cx + 3 * hu, base, Path.Direction.CW) // fuste
        tower.addRect(cx - 3.8f * hu, base - 37 * hu, cx + 3.8f * hu, base - 36 * hu, Path.Direction.CW) // cornisa
        tower.addRect(cx - 3.3f * hu, base - 44 * hu, cx + 3.3f * hu, base - 37 * hu, Path.Direction.CW) // campanario
        tower.addRect(cx - 3.8f * hu, base - 45 * hu, cx + 3.8f * hu, base - 44 * hu, Path.Direction.CW) // cornisa
        tower.addRect(cx - 2.3f * hu, base - 47.5f * hu, cx + 2.3f * hu, base - 45 * hu, Path.Direction.CW) // tambor
        // Chapitel.
        tower.moveTo(cx - 2.5f * hu, base - 47.5f * hu)
        tower.lineTo(cx, base - 61 * hu)
        tower.lineTo(cx + 2.5f * hu, base - 47.5f * hu)
        tower.close()
        // Pináculos.
        for (side in listOf(-1f, 1f)) {
            val px = cx + side * 3.3f * hu
            tower.moveTo(px - 0.7f * hu, base - 45 * hu)
            tower.lineTo(px, base - 49 * hu)
            tower.lineTo(px + 0.7f * hu, base - 45 * hu)
            tower.close()
        }
        paint.color = towerColor
        canvas.drawPath(tower, paint)
        // Cruz.
        paint.strokeWidth = max(1f, 0.35f * hu)
        canvas.drawLine(cx, base - 61 * hu, cx, base - 63.5f * hu, paint)
        canvas.drawLine(cx - 0.8f * hu, base - 62.6f * hu, cx + 0.8f * hu, base - 62.6f * hu, paint)

        if (geometric) {
            // Cara iluminada: media torre algo más clara.
            paint.color = alpha(0xFFFFFFFF.toInt(), 0.08f + 0.06f * colors.light)
            canvas.drawRect(cx, base - 44 * hu, cx + 3.3f * hu, base, paint)
        }
        if (!minimal) {
            belfryOpenings(cx, base - 43 * hu, 5.2f * hu, 2, 1.3f * hu, lit)
        }
    }

    /**
     * Iglesia de San Miguel: torre más baja con campanario, cúpula y linterna rematada
     * en aguja, junto al cuerpo de la iglesia.
     */
    private fun sanMiguel(cx: Float, base: Float, color: Int) {
        val lit = illustrated && lightsOn > 0.05f
        val towerColor = if (lit) lerp(color, 0xFF8A6A45.toInt(), 0.35f * lightsOn) else color
        if (lit) floodlight(cx, base, 22 * hu)
        val body = Path()
        body.addRect(cx + 2.4f * hu, base - 13 * hu, cx + 13 * hu, base, Path.Direction.CW)
        body.moveTo(cx + 2.4f * hu, base - 13 * hu)
        body.lineTo(cx + 2.4f * hu, base - 16 * hu)
        body.lineTo(cx + 13.5f * hu, base - 13 * hu)
        body.close()
        paint.shader = null
        paint.color = color
        canvas.drawPath(body, paint)

        val tower = Path()
        tower.addRect(cx - 2.6f * hu, base - 26 * hu, cx + 2.6f * hu, base, Path.Direction.CW)
        tower.addRect(cx - 3.2f * hu, base - 27 * hu, cx + 3.2f * hu, base - 26 * hu, Path.Direction.CW)
        tower.addRect(cx - 2.8f * hu, base - 33 * hu, cx + 2.8f * hu, base - 27 * hu, Path.Direction.CW)
        tower.addRect(cx - 3.2f * hu, base - 34 * hu, cx + 3.2f * hu, base - 33 * hu, Path.Direction.CW)
        // Cúpula.
        if (geometric) {
            tower.moveTo(cx - 2.6f * hu, base - 34 * hu)
            tower.lineTo(cx - 1.4f * hu, base - 37.5f * hu)
            tower.lineTo(cx + 1.4f * hu, base - 37.5f * hu)
            tower.lineTo(cx + 2.6f * hu, base - 34 * hu)
            tower.close()
        } else {
            tower.addArc(RectF(cx - 2.6f * hu, base - 38 * hu, cx + 2.6f * hu, base - 30 * hu), 180f, 180f)
            tower.close()
        }
        // Linterna y aguja.
        tower.addRect(cx - 0.8f * hu, base - 40.5f * hu, cx + 0.8f * hu, base - 37.5f * hu, Path.Direction.CW)
        tower.addOval(RectF(cx - 1f * hu, base - 41.8f * hu, cx + 1f * hu, base - 39.8f * hu), Path.Direction.CW)
        tower.moveTo(cx - 0.35f * hu, base - 41.4f * hu)
        tower.lineTo(cx, base - 45 * hu)
        tower.lineTo(cx + 0.35f * hu, base - 41.4f * hu)
        tower.close()
        paint.color = towerColor
        canvas.drawPath(tower, paint)

        if (geometric) {
            paint.color = alpha(0xFFFFFFFF.toInt(), 0.08f + 0.06f * colors.light)
            canvas.drawRect(cx, base - 33 * hu, cx + 2.8f * hu, base, paint)
        }
        if (!minimal) {
            belfryOpenings(cx, base - 32 * hu, 4.4f * hu, 1, 1.5f * hu, lit)
        }
    }

    /** Halo cálido de los focos que iluminan las torres de noche. */
    private fun floodlight(cx: Float, base: Float, radius: Float) {
        paint.shader = RadialGradient(
            cx, base - radius * 0.6f, radius,
            intArrayOf(alpha(0xFFFFB45C.toInt(), 0.14f * lightsOn), alpha(0xFFFFB45C.toInt(), 0f)),
            null, Shader.TileMode.CLAMP,
        )
        canvas.drawCircle(cx, base - radius * 0.6f, radius, paint)
        paint.shader = null
    }

    /** Vanos del campanario: oscuros de día, cálidos de noche (monumento iluminado). */
    private fun belfryOpenings(cx: Float, top: Float, height: Float, count: Int, width: Float, lit: Boolean) {
        val gap = width * 0.6f
        val total = count * width + (count - 1) * gap
        var x = cx - total / 2
        paint.color = if (lit) {
            alpha(0xFFFFC46B.toInt(), 0.55f + 0.4f * lightsOn)
        } else {
            alpha(ColorMath.darken(colors.silhouette, 0.4f), 0.9f)
        }
        repeat(count) {
            val r = width / 2
            val path = Path().apply {
                addRect(x, top + r, x + width, top + height, Path.Direction.CW)
                if (geometric) {
                    moveTo(x, top + r)
                    lineTo(x + r, top)
                    lineTo(x + width, top + r)
                    close()
                } else {
                    addArc(RectF(x, top, x + width, top + width), 180f, 180f)
                }
            }
            canvas.drawPath(path, paint)
            x += width + gap
        }
    }

    // ---------------------------------------------------------------- Niebla

    private fun drawFogBand(top: Float, peak: Float, bottom: Float, strength: Float) {
        val fog = input.fog
        if (fog < 0.02f) return
        val a = fog * strength
        val t = h * top
        val b = h * bottom
        val p = ((peak - top) / (bottom - top)).coerceIn(0.01f, 0.99f)
        if (geometric) {
            paint.shader = null
            for (i in 0 until 2) {
                paint.color = alpha(colors.fog, a * (0.3f + 0.15f * i))
                val y = t + (b - t) * (0.3f + i * 0.3f)
                canvas.drawRect(0f, y, w, y + (b - t) * (0.22f + 0.1f * i), paint)
            }
            return
        }
        paint.shader = LinearGradient(
            0f, t, 0f, b,
            intArrayOf(alpha(colors.fog, 0f), alpha(colors.fog, a), alpha(colors.fog, a * 0.45f)),
            floatArrayOf(0f, p, 1f),
            Shader.TileMode.CLAMP,
        )
        canvas.drawRect(0f, t, w, b, paint)
        paint.shader = null
        if (!illustrated) return
        // Jirones ondulados que se mueven con el reloj.
        val phase = input.minuteOfDay / 240.0
        for (i in 0 until 2) {
            val y0 = t + (b - t) * (0.35f + 0.3f * i)
            val path = Path()
            path.moveTo(0f, y0)
            var x = 0f
            while (x <= w) {
                val y = y0 + (sin(2 * PI * (x / w * 1.6 + phase + i * 0.3)) * 2.2 * hu).toFloat()
                path.lineTo(x, y)
                x += w / 40
            }
            path.lineTo(w, y0 + 5 * hu)
            path.lineTo(0f, y0 + 5 * hu)
            path.close()
            paint.color = alpha(colors.fog, a * 0.35f)
            canvas.drawPath(path, paint)
        }
    }

    // ---------------------------------------------------------------- Precipitación

    private fun drawPrecipitation() {
        val kind = input.precipitation
        if (kind == Precipitation.NONE || input.intensity <= 0f) return
        // Cambia en cada refresco (cada 15 min) para que la lluvia "se mueva".
        val random = Random(input.seed * 31 + input.minuteOfDay / 15)
        val area = (w / hu) * 100f
        when (kind) {
            Precipitation.SNOW -> drawSnow(random, (input.intensity * area * 0.012f).roundToInt())
            Precipitation.HAIL -> {
                drawRain(random, (input.intensity * area * 0.01f).roundToInt(), colors.rain, 1f)
                drawSnow(random, (input.intensity * area * 0.004f).roundToInt(), hail = true)
            }
            Precipitation.DRIZZLE -> drawRain(random, (input.intensity * area * 0.02f).roundToInt(), colors.rain, 0.45f)
            Precipitation.FREEZING_RAIN -> drawRain(random, (input.intensity * area * 0.014f).roundToInt(), 0xFFBFE6FF.toInt(), 1f)
            Precipitation.RAIN -> drawRain(random, (input.intensity * area * 0.016f).roundToInt(), colors.rain, 1f)
            Precipitation.NONE -> Unit
        }
    }

    private fun drawRain(random: Random, rawCount: Int, color: Int, lengthFactor: Float) {
        val count = when (style) {
            SceneStyle.ILLUSTRATED -> rawCount
            SceneStyle.GEOMETRIC -> (rawCount * 0.6f).roundToInt()
            SceneStyle.MINIMAL -> (rawCount * 0.5f).roundToInt()
        }
        val slant = windSign * min(input.windSpeed.toFloat() / 35f, 0.7f)
        paint.shader = null
        paint.style = Paint.Style.STROKE
        paint.strokeCap = Paint.Cap.ROUND
        paint.strokeWidth = max(1f, hu * when (style) {
            SceneStyle.ILLUSTRATED -> 0.22f
            SceneStyle.GEOMETRIC -> 0.45f
            SceneStyle.MINIMAL -> 0.15f
        })
        val baseAlpha = if (minimal) 0.3f else 0.38f
        repeat(count) {
            val len = (3.5f + random.nextFloat() * 3f) * hu * (0.7f + input.intensity * 0.5f) * lengthFactor
            val x = random.nextFloat() * (w + abs(slant) * len * 2) - abs(slant) * len
            val y = h * 0.06f + random.nextFloat() * h
            paint.color = alpha(color, baseAlpha + random.nextFloat() * 0.2f)
            canvas.drawLine(x, y, x + slant * len, y + len, paint)
        }
        paint.style = Paint.Style.FILL
    }

    private fun drawSnow(random: Random, rawCount: Int, hail: Boolean = false) {
        val count = if (minimal) rawCount / 2 else rawCount
        val drift = windSign * min(input.windSpeed.toFloat() / 30f, 1f) * 2f * hu
        paint.shader = null
        repeat(count) {
            val r = (if (hail) 0.45f else 0.35f + random.nextFloat() * 0.55f) * hu * if (minimal) 0.7f else 1f
            val x = random.nextFloat() * w + drift * random.nextFloat()
            val y = h * 0.05f + random.nextFloat() * h
            paint.color = alpha(0xFFFFFFFF.toInt(), 0.65f + random.nextFloat() * 0.35f)
            if (geometric && !hail) {
                canvas.save()
                canvas.rotate(45f, x, y)
                canvas.drawRect(x - r, y - r, x + r, y + r, paint)
                canvas.restore()
            } else {
                canvas.drawCircle(x, y, r, paint)
            }
        }
    }

    // ---------------------------------------------------------------- Tormenta

    private fun drawLightning() {
        val random = Random(input.seed * 41 + input.minuteOfDay / 15)
        var x = w * (0.2f + random.nextFloat() * 0.3f)
        var y = h * 0.18f
        val path = Path().apply { moveTo(x, y) }
        val steps = 6
        repeat(steps) {
            x += (random.nextFloat() - 0.5f) * 6 * hu
            y += (h * 0.44f) / steps
            path.lineTo(x, y)
        }
        paint.shader = null
        paint.style = Paint.Style.STROKE
        paint.strokeJoin = Paint.Join.MITER
        if (!minimal) {
            paint.strokeWidth = 2.4f * hu
            paint.color = alpha(0xFFB9C7FF.toInt(), 0.3f)
            canvas.drawPath(path, paint)
        }
        paint.strokeWidth = max(1.2f, 0.5f * hu)
        paint.color = 0xFFFFFFFF.toInt()
        canvas.drawPath(path, paint)
        paint.style = Paint.Style.FILL
    }

    // ---------------------------------------------------------------- Legibilidad

    /** Degradados oscuros arriba y abajo para que se lea el texto del widget encima. */
    private fun drawScrims() {
        paint.shader = LinearGradient(
            0f, 0f, 0f, h * 0.32f,
            alpha(0xFF000000.toInt(), 0.36f), alpha(0xFF000000.toInt(), 0f),
            Shader.TileMode.CLAMP,
        )
        canvas.drawRect(0f, 0f, w, h * 0.32f, paint)
        paint.shader = LinearGradient(
            0f, h * 0.5f, 0f, h,
            alpha(0xFF000000.toInt(), 0f), alpha(0xFF000000.toInt(), 0.5f),
            Shader.TileMode.CLAMP,
        )
        canvas.drawRect(0f, h * 0.5f, w, h, paint)
        paint.shader = null
    }
}
