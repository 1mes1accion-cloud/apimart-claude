package eus.gasteizpulse.ui

import kotlinx.serialization.Serializable

/** Destinos de navegación (rutas con tipos). Los del widget tienen deep link propio. */
@Serializable object HomeRoute
@Serializable object WeatherRoute
@Serializable object TasksRoute
/** [symbol]: valor que se abre (desde una fila del widget), o null para el primero. */
@Serializable data class StocksRoute(val symbol: String? = null)
@Serializable object IdeasRoute
@Serializable object SettingsRoute
@Serializable object AppearanceRoute

/** Prefijo de los deep links que abre el widget: gasteizpulse://open/<módulo>. */
const val DEEP_LINK_BASE = "gasteizpulse://open"
