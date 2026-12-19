package eus.gasteizpulse.domain.weather

/** Tipo de precipitación, para la escena. */
enum class Precipitation { NONE, DRIZZLE, RAIN, FREEZING_RAIN, SNOW, HAIL }

/**
 * Condición del tiempo a partir de los códigos WMO que usa Open-Meteo.
 *
 * @property intensity 0 (nada) a 1 (máxima): controla la densidad de lluvia o nieve.
 */
enum class WeatherCondition(
    val label: String,
    val precipitation: Precipitation,
    val intensity: Float,
    val isFog: Boolean = false,
    val isStorm: Boolean = false,
) {
    CLEAR("Despejado", Precipitation.NONE, 0f),
    MAINLY_CLEAR("Casi despejado", Precipitation.NONE, 0f),
    PARTLY_CLOUDY("Nubes y claros", Precipitation.NONE, 0f),
    OVERCAST("Cubierto", Precipitation.NONE, 0f),
    FOG("Niebla", Precipitation.NONE, 0f, isFog = true),
    RIME_FOG("Niebla con escarcha", Precipitation.NONE, 0f, isFog = true),
    DRIZZLE_LIGHT("Llovizna débil", Precipitation.DRIZZLE, 0.15f),
    DRIZZLE("Llovizna", Precipitation.DRIZZLE, 0.25f),
    DRIZZLE_DENSE("Llovizna densa", Precipitation.DRIZZLE, 0.35f),
    FREEZING_DRIZZLE("Llovizna helada", Precipitation.FREEZING_RAIN, 0.3f),
    RAIN_LIGHT("Lluvia débil", Precipitation.RAIN, 0.35f),
    RAIN("Lluvia", Precipitation.RAIN, 0.6f),
    RAIN_HEAVY("Lluvia fuerte", Precipitation.RAIN, 0.9f),
    FREEZING_RAIN("Lluvia helada", Precipitation.FREEZING_RAIN, 0.6f),
    SNOW_LIGHT("Nieve débil", Precipitation.SNOW, 0.3f),
    SNOW("Nieve", Precipitation.SNOW, 0.6f),
    SNOW_HEAVY("Nevada fuerte", Precipitation.SNOW, 0.95f),
    SNOW_GRAINS("Cinarra", Precipitation.SNOW, 0.3f),
    SHOWERS_LIGHT("Chubascos débiles", Precipitation.RAIN, 0.4f),
    SHOWERS("Chubascos", Precipitation.RAIN, 0.65f),
    SHOWERS_VIOLENT("Chubascos fuertes", Precipitation.RAIN, 1f),
    SNOW_SHOWERS("Chubascos de nieve", Precipitation.SNOW, 0.6f),
    THUNDERSTORM("Tormenta", Precipitation.RAIN, 0.8f, isStorm = true),
    THUNDERSTORM_HAIL("Tormenta con granizo", Precipitation.HAIL, 0.9f, isStorm = true),
    ;

    val isWet: Boolean get() = precipitation != Precipitation.NONE

    companion object {
        /** Tabla WMO 4677 simplificada (la que documenta Open-Meteo). */
        fun fromWmo(code: Int): WeatherCondition = when (code) {
            0 -> CLEAR
            1 -> MAINLY_CLEAR
            2 -> PARTLY_CLOUDY
            3 -> OVERCAST
            45 -> FOG
            48 -> RIME_FOG
            51 -> DRIZZLE_LIGHT
            53 -> DRIZZLE
            55 -> DRIZZLE_DENSE
            56, 57 -> FREEZING_DRIZZLE
            61 -> RAIN_LIGHT
            63 -> RAIN
            65 -> RAIN_HEAVY
            66, 67 -> FREEZING_RAIN
            71 -> SNOW_LIGHT
            73 -> SNOW
            75 -> SNOW_HEAVY
            77 -> SNOW_GRAINS
            80 -> SHOWERS_LIGHT
            81 -> SHOWERS
            82 -> SHOWERS_VIOLENT
            85, 86 -> SNOW_SHOWERS
            95 -> THUNDERSTORM
            96, 99 -> THUNDERSTORM_HAIL
            else -> OVERCAST
        }
    }
}
