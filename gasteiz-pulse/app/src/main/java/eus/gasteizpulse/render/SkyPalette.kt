package eus.gasteizpulse.render

import eus.gasteizpulse.domain.weather.Precipitation
import eus.gasteizpulse.domain.weather.SceneInput
import eus.gasteizpulse.render.ColorMath.keyframes
import eus.gasteizpulse.render.ColorMath.lerp
import eus.gasteizpulse.render.ColorMath.smoothstep

/**
 * Colores del cielo y del paisaje según la altura del sol, las nubes y la niebla.
 *
 * @property light 0 = noche cerrada, 1 = pleno día. Gobierna casi todos los demás colores.
 * @property golden 0–1: cuánto "atardecer/amanecer" hay (para teñir nubes y horizonte).
 */
internal data class SkyColors(
    val top: Int,
    val mid: Int,
    val horizon: Int,
    val light: Float,
    val golden: Float,
    val cloudBody: Int,
    val cloudShade: Int,
    val farMountain: Int,
    val nearMountain: Int,
    val silhouette: Int,
    val fog: Int,
    val rain: Int,
)

internal object SkyPalette {

    // Fotogramas clave por altura del sol (grados). Atardecer: tonos rosas y naranjas.
    private val EVENING_TOP = frames(-18.0 to 0xFF070B1C, -10.0 to 0xFF121A3D, -5.0 to 0xFF22306A, -1.0 to 0xFF33508F, 4.0 to 0xFF4A78C0, 12.0 to 0xFF3C82D6, 40.0 to 0xFF2A73CF)
    private val EVENING_MID = frames(-18.0 to 0xFF0E1530, -10.0 to 0xFF2A2F5E, -5.0 to 0xFF5A4F8A, -1.0 to 0xFF9A7FA8, 4.0 to 0xFFC8A8A0, 12.0 to 0xFF7FB4E8, 40.0 to 0xFF6AAAE8)
    private val EVENING_HORIZON = frames(-18.0 to 0xFF18213F, -10.0 to 0xFF4A4170, -5.0 to 0xFFD0708A, -1.0 to 0xFFFF9A6A, 4.0 to 0xFFFFC27A, 12.0 to 0xFFCFE6F7, 40.0 to 0xFFBFE0F8)

    // Amanecer: algo más frío y limpio.
    private val MORNING_MID = frames(-18.0 to 0xFF0E1530, -10.0 to 0xFF262F5C, -5.0 to 0xFF4F5A92, -1.0 to 0xFF8E8FB8, 4.0 to 0xFFB9C0CF, 12.0 to 0xFF7FB4E8, 40.0 to 0xFF6AAAE8)
    private val MORNING_HORIZON = frames(-18.0 to 0xFF18213F, -10.0 to 0xFF3F4775, -5.0 to 0xFFB77FA6, -1.0 to 0xFFFFB08A, 4.0 to 0xFFFFD9A0, 12.0 to 0xFFCFE6F7, 40.0 to 0xFFBFE0F8)

    fun colors(input: SceneInput): SkyColors {
        val sky = input.sky
        val alt = sky.sunAltitude
        val light = smoothstep(-12f, 10f, alt.toFloat())
        val golden = (1f - smoothstep(2f, 9f, alt.toFloat())) * smoothstep(-9f, -1f, alt.toFloat())

        var top = keyframes(alt, EVENING_TOP)
        var mid = keyframes(alt, if (sky.isMorning) MORNING_MID else EVENING_MID)
        var horizon = keyframes(alt, if (sky.isMorning) MORNING_HORIZON else EVENING_HORIZON)

        // Nubes: el cielo se agrisa. Lluvia y tormenta, además, lo oscurecen.
        val wet = input.precipitation != Precipitation.NONE
        val overcast = smoothstep(35f, 100f, input.cloudCover.toFloat()) * 0.8f + if (wet) 0.12f else 0f
        val greyTop = lerp(0xFF161B24.toInt(), 0xFF97A3B1.toInt(), light)
        val greyHorizon = lerp(0xFF232934.toInt(), 0xFFC3CBD3.toInt(), light)
        top = lerp(top, greyTop, overcast)
        mid = lerp(mid, lerp(greyTop, greyHorizon, 0.5f), overcast)
        horizon = lerp(horizon, greyHorizon, overcast * 0.85f)
        if (wet) {
            val dim = 0.1f + input.intensity * 0.22f
            top = ColorMath.darken(top, dim)
            mid = ColorMath.darken(mid, dim * 0.8f)
        }
        if (input.storm) {
            top = lerp(top, 0xFF2B2740.toInt(), 0.55f)
            mid = lerp(mid, 0xFF3D3953.toInt(), 0.45f)
        }

        // Niebla: todo tiende a un gris lechoso.
        val fogColor = lerp(0xFF2E343E.toInt(), 0xFFD5DBE1.toInt(), light)
        if (input.fog > 0f) {
            top = lerp(top, fogColor, input.fog * 0.45f)
            mid = lerp(mid, fogColor, input.fog * 0.6f)
            horizon = lerp(horizon, fogColor, input.fog * 0.75f)
        }

        val cloudBase = lerp(0xFF2A3242.toInt(), 0xFFF3F6FA.toInt(), light)
        val cloudWet = lerp(0xFF1E232C.toInt(), 0xFF8B95A3.toInt(), light)
        var cloudBody = lerp(cloudBase, cloudWet, if (wet) 0.55f + input.intensity * 0.35f else overcast * 0.4f)
        cloudBody = lerp(cloudBody, 0xFFFFB38A.toInt(), golden * 0.45f * (1f - overcast))
        val cloudShade = ColorMath.darken(cloudBody, 0.08f + 0.12f * overcast.coerceAtMost(1f))

        val farDark = lerp(0xFF1A2238.toInt(), 0xFF5F7391.toInt(), light)
        val nearDark = lerp(0xFF0F1526.toInt(), 0xFF3A4A60.toInt(), light)
        val farMountain = lerp(lerp(horizon, farDark, 0.55f), fogColor, input.fog * 0.5f)
        val nearMountain = lerp(lerp(horizon, nearDark, 0.78f), fogColor, input.fog * 0.35f)
        val silhouette = lerp(lerp(0xFF0B0F1A.toInt(), 0xFF26303D.toInt(), light), top, 0.1f)

        val rain = lerp(0xFF9FB2C8.toInt(), 0xFFE3EBF3.toInt(), light)

        return SkyColors(
            top = top, mid = mid, horizon = horizon, light = light, golden = golden,
            cloudBody = cloudBody, cloudShade = cloudShade,
            farMountain = farMountain, nearMountain = nearMountain, silhouette = silhouette,
            fog = fogColor, rain = rain,
        )
    }

    private fun frames(vararg pairs: Pair<Double, Long>): List<Pair<Double, Int>> =
        pairs.map { it.first to it.second.toInt() }
}
