package eus.gasteizpulse

import android.app.Application

/** Punto de entrada del proceso: crea el contenedor de dependencias. */
class GasteizPulseApp : Application() {

    lateinit var container: AppContainer
        private set

    override fun onCreate() {
        super.onCreate()
        container = AppContainer(this)
    }
}
