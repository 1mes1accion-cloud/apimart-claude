package eus.gasteizpulse

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.core.DataStoreFactory
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import androidx.datastore.preferences.core.PreferenceDataStoreFactory
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.preferencesDataStoreFile
import eus.gasteizpulse.core.net.HttpClientFactory
import eus.gasteizpulse.core.security.ApiSecret
import eus.gasteizpulse.core.security.KeystoreCipher
import eus.gasteizpulse.core.security.SecretCipher
import eus.gasteizpulse.core.security.SecretStore
import eus.gasteizpulse.data.PulseDatabase
import eus.gasteizpulse.data.settings.PulseSettings
import eus.gasteizpulse.data.settings.PulseSettingsSerializer
import eus.gasteizpulse.data.settings.SettingsRepository
import eus.gasteizpulse.data.sync.RefreshStatusStore
import eus.gasteizpulse.data.stocks.AlphaVantageApi
import eus.gasteizpulse.data.stocks.ChartCache
import eus.gasteizpulse.data.stocks.FinnhubApi
import eus.gasteizpulse.data.stocks.StocksCache
import eus.gasteizpulse.data.stocks.StocksRepository
import eus.gasteizpulse.data.tasks.TaskRepository
import eus.gasteizpulse.data.weather.OpenMeteoApi
import eus.gasteizpulse.data.weather.WeatherCache
import eus.gasteizpulse.data.weather.WeatherRepository
import eus.gasteizpulse.reminders.AlarmReminderScheduler
import eus.gasteizpulse.widget.WidgetUpdater
import eus.gasteizpulse.work.RefreshScheduler
import kotlinx.coroutines.flow.first
import io.ktor.client.HttpClient
import java.io.File
import java.time.Clock
import java.time.ZoneId

/**
 * Inyección de dependencias manual: un objeto por proceso que crea y comparte
 * los repositorios. Lo usan la app, el widget y el worker.
 */
class AppContainer(context: Context) {

    private val appContext = context.applicationContext

    /** Toda la app razona en hora de Vitoria-Gasteiz. */
    val zone: ZoneId = ZoneId.of("Europe/Madrid")

    /** Reloj de toda la app. Se puede fijar en pruebas y vistas previas. */
    var clock: Clock = Clock.system(zone)

    val httpClient: HttpClient by lazy { HttpClientFactory.create() }

    private val settingsStore: DataStore<PulseSettings> = DataStoreFactory.create(
        serializer = PulseSettingsSerializer,
        corruptionHandler = ReplaceFileCorruptionHandler { PulseSettings() },
        produceFile = { File(appContext.filesDir, "datastore/pulse_settings.json") },
    )

    private val secretsPrefs: DataStore<Preferences> = PreferenceDataStoreFactory.create(
        produceFile = { appContext.preferencesDataStoreFile("secrets") },
    )

    private val refreshPrefs: DataStore<Preferences> = PreferenceDataStoreFactory.create(
        produceFile = { appContext.preferencesDataStoreFile("refresh_status") },
    )

    private val weatherStore: DataStore<WeatherCache> =
        WeatherRepository.createStore({ File(appContext.filesDir, "datastore/weather_cache.json") })

    val settingsRepository = SettingsRepository(settingsStore)
    val weatherRepository: WeatherRepository by lazy { WeatherRepository(OpenMeteoApi(httpClient), weatherStore) }
    /** Cifrado de las claves: Android Keystore. Las pruebas lo cambian por uno en memoria. */
    var secretCipher: SecretCipher = KeystoreCipher()

    val secretStore = SecretStore(
        secretsPrefs,
        object : SecretCipher {
            override fun encrypt(plain: ByteArray) = secretCipher.encrypt(plain)
            override fun decrypt(data: ByteArray) = secretCipher.decrypt(data)
        },
    )
    val refreshStatusStore = RefreshStatusStore(refreshPrefs)
    val widgetUpdater = WidgetUpdater(appContext)

    val database: PulseDatabase by lazy { PulseDatabase.create(appContext) }

    private val stocksStore: DataStore<StocksCache> =
        StocksRepository.createStore({ File(appContext.filesDir, "datastore/stocks_cache.json") })
    private val chartStore: DataStore<ChartCache> =
        StocksRepository.createChartStore({ File(appContext.filesDir, "datastore/stock_charts.json") })

    /** Bolsa: Finnhub para cotizaciones y, si hay clave, Alpha Vantage para los gráficos. */
    val stocksRepository: StocksRepository by lazy {
        StocksRepository(
            quotes = FinnhubApi(httpClient, apiKey = { secretStore.get(ApiSecret.FINNHUB) }),
            charts = AlphaVantageApi(httpClient, apiKey = { secretStore.get(ApiSecret.ALPHA_VANTAGE) }),
            store = stocksStore,
            chartStore = chartStore,
            hasQuoteKey = { ApiSecret.FINNHUB in secretStore.configured.first() },
            hasChartKey = { ApiSecret.ALPHA_VANTAGE in secretStore.configured.first() },
        )
    }

    /** Refresco inmediato de todas las fuentes (botón ⟳, nueva clave guardada…). */
    fun refreshNow() = RefreshScheduler.refreshNow(appContext)

    val taskRepository: TaskRepository by lazy {
        TaskRepository(
            dao = database.taskDao(),
            reminders = AlarmReminderScheduler(appContext),
            now = { clock.instant() },
            onChanged = widgetUpdater::updateAll,
        )
    }
}

/** Acceso cómodo al contenedor desde cualquier [Context]. */
val Context.appContainer: AppContainer
    get() = (applicationContext as GasteizPulseApp).container
