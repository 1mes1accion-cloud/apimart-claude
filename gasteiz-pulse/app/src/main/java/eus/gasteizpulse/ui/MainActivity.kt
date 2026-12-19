package eus.gasteizpulse.ui

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.LocalActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.lifecycle.lifecycleScope
import eus.gasteizpulse.appContainer
import eus.gasteizpulse.domain.theme.ThemePreset
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import androidx.core.util.Consumer
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import androidx.navigation.navDeepLink
import androidx.navigation.toRoute
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.ui.appearance.AppearanceScreen
import eus.gasteizpulse.ui.home.HomeScreen
import eus.gasteizpulse.ui.ideas.IdeasScreen
import eus.gasteizpulse.ui.settings.SettingsScreen
import eus.gasteizpulse.ui.stocks.StocksScreen
import eus.gasteizpulse.ui.tasks.TasksScreen
import eus.gasteizpulse.ui.theme.PulseAppTheme
import eus.gasteizpulse.ui.weather.WeatherScreen

/** Actividad única de la app: ajustes del widget y pantallas de detalle. */
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            PulseAppTheme { PulseNavHost() }
        }
    }

    override fun onStart() {
        super.onStart()
        // Material You toma los colores del fondo de pantalla, y Android no avisa al widget cuando
        // cambia: se aprovecha cada vez que se abre la app para redibujarlo con los colores de hoy.
        val container = appContainer
        lifecycleScope.launch {
            if (container.settingsRepository.settings.first().theme.preset == ThemePreset.MATERIAL_YOU) {
                container.widgetUpdater.updateAll()
            }
        }
    }
}

@Composable
private fun PulseNavHost() {
    val navController = rememberNavController()
    val activity = LocalActivity.current as? ComponentActivity

    // El widget abre la app con deep links; si ya estaba abierta, llegan por onNewIntent.
    DisposableEffect(navController, activity) {
        val listener = Consumer<Intent> { navController.handleDeepLink(it) }
        activity?.addOnNewIntentListener(listener)
        onDispose { activity?.removeOnNewIntentListener(listener) }
    }

    val back: () -> Unit = { if (!navController.popBackStack()) activity?.finish() }

    NavHost(navController = navController, startDestination = HomeRoute) {
        composable<HomeRoute> {
            HomeScreen(
                onOpenModule = { module ->
                    navController.navigate(
                        when (module) {
                            PulseModule.WEATHER -> WeatherRoute
                            PulseModule.TASKS -> TasksRoute
                            PulseModule.STOCKS -> StocksRoute()
                            PulseModule.IDEA -> IdeasRoute
                        }
                    )
                },
                onOpenSettings = { navController.navigate(SettingsRoute) },
                onOpenAppearance = { navController.navigate(AppearanceRoute) },
            )
        }
        composable<WeatherRoute>(deepLinks = listOf(navDeepLink<WeatherRoute>("$DEEP_LINK_BASE/weather"))) {
            WeatherScreen(onBack = back)
        }
        composable<TasksRoute>(deepLinks = listOf(navDeepLink<TasksRoute>("$DEEP_LINK_BASE/tasks"))) {
            TasksScreen(onBack = back)
        }
        // Deep link: gasteizpulse://open/stocks y gasteizpulse://open/stocks?symbol=NVDA
        composable<StocksRoute>(deepLinks = listOf(navDeepLink<StocksRoute>("$DEEP_LINK_BASE/stocks"))) { entry ->
            StocksScreen(
                symbol = entry.toRoute<StocksRoute>().symbol,
                onBack = back,
                onOpenSettings = { navController.navigate(SettingsRoute) },
            )
        }
        composable<IdeasRoute>(deepLinks = listOf(navDeepLink<IdeasRoute>("$DEEP_LINK_BASE/idea"))) {
            IdeasScreen(onBack = back, onOpenSettings = { navController.navigate(SettingsRoute) })
        }
        composable<SettingsRoute>(deepLinks = listOf(navDeepLink<SettingsRoute>("$DEEP_LINK_BASE/settings"))) {
            SettingsScreen(onBack = back, onOpenAppearance = { navController.navigate(AppearanceRoute) })
        }
        composable<AppearanceRoute>(deepLinks = listOf(navDeepLink<AppearanceRoute>("$DEEP_LINK_BASE/appearance"))) {
            AppearanceScreen(onBack = back)
        }
    }
}
