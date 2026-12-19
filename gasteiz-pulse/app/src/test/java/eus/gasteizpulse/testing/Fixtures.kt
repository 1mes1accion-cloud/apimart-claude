package eus.gasteizpulse.testing

import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.data.weather.OpenMeteoResponse
import eus.gasteizpulse.data.weather.WeatherMapper
import eus.gasteizpulse.domain.weather.WeatherSnapshot
import java.time.LocalDateTime
import java.time.ZoneId

/** Lectura de los ficheros de test/resources/fixtures. */
object Fixtures {

    fun text(name: String): String =
        requireNotNull(javaClass.classLoader?.getResource("fixtures/$name")) { "Falta fixtures/$name" }.readText()

    fun openMeteo(): OpenMeteoResponse =
        HttpClientFactory.json.decodeFromString(OpenMeteoResponse.serializer(), text("open_meteo_vitoria.json"))

    /** Instantánea del fixture, descargada a las 12:00 del 19-12-2026. */
    fun weatherSnapshot(fetchedAt: LocalDateTime = LocalDateTime.of(2026, 12, 19, 12, 0)): WeatherSnapshot =
        WeatherMapper.toSnapshot(openMeteo(), fetchedAt.atZone(ZoneId.of("Europe/Madrid")).toInstant().toEpochMilli())
}
