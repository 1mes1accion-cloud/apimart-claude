package eus.gasteizpulse.data.weather

import eus.gasteizpulse.core.net.HttpClientFactory
import io.ktor.client.HttpClient
import io.ktor.client.call.body
import io.ktor.client.plugins.ResponseException
import io.ktor.client.request.get
import io.ktor.client.request.parameter
import io.ktor.client.statement.bodyAsText
import kotlinx.serialization.json.Json

/** Error con el motivo que da Open-Meteo (p. ej. límite diario superado). */
class WeatherApiException(message: String, cause: Throwable? = null) : Exception(message, cause)

/**
 * Cliente mínimo de Open-Meteo. Gratuito y sin clave para uso no comercial.
 * Pide en una sola llamada el estado actual, 7 días por horas y el resumen diario.
 */
class OpenMeteoApi(
    private val client: HttpClient,
    private val json: Json = HttpClientFactory.json,
    private val baseUrl: String = "https://api.open-meteo.com/v1/forecast",
) {

    suspend fun forecast(location: WeatherLocation = WeatherLocation.VITORIA): OpenMeteoResponse = try {
        client.get(baseUrl) {
            parameter("latitude", location.latitude)
            parameter("longitude", location.longitude)
            parameter("timezone", location.timezone)
            parameter("current", CURRENT_FIELDS)
            parameter("hourly", HOURLY_FIELDS)
            parameter("daily", DAILY_FIELDS)
            parameter("forecast_days", 7)
            parameter("wind_speed_unit", "kmh")
        }.body()
    } catch (e: ResponseException) {
        // Open-Meteo explica el error en el cuerpo: {"error":true,"reason":"..."}
        val reason = runCatching {
            json.decodeFromString(OpenMeteoError.serializer(), e.response.bodyAsText()).reason
        }.getOrNull()
        throw WeatherApiException(reason?.takeIf { it.isNotBlank() } ?: "HTTP ${e.response.status.value}", e)
    }

    companion object {
        const val CURRENT_FIELDS = "temperature_2m,apparent_temperature,relative_humidity_2m,is_day," +
            "precipitation,weather_code,cloud_cover,wind_speed_10m,wind_direction_10m,wind_gusts_10m"
        const val HOURLY_FIELDS = "temperature_2m,precipitation_probability,precipitation,weather_code," +
            "cloud_cover,visibility,wind_speed_10m"
        const val DAILY_FIELDS = "weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset," +
            "precipitation_probability_max,precipitation_sum,wind_speed_10m_max"
    }
}

/** Ubicación de la previsión. Fija en Vitoria-Gasteiz, como pide el diseño. */
data class WeatherLocation(val latitude: Double, val longitude: Double, val timezone: String) {
    companion object {
        val VITORIA = WeatherLocation(latitude = 42.8467, longitude = -2.6716, timezone = "Europe/Madrid")
    }
}
