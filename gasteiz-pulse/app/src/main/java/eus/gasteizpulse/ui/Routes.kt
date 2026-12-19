package eus.gasteizpulse.ui

import kotlinx.serialization.Serializable

/** Destinos de navegación (rutas con tipos). Los del widget tienen deep link propio. */
@Serializable object HomeRoute
@Serializable object WeatherRoute
@Serializable object TasksRoute
@Serializable object StocksRoute
@Serializable object IdeasRoute
@Serializable object SettingsRoute

/** Prefijo de los deep links que abre el widget: gasteizpulse://open/<módulo>. */
const val DEEP_LINK_BASE = "gasteizpulse://open"
