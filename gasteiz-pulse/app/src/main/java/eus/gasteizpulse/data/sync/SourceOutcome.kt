package eus.gasteizpulse.data.sync

/** Resultado de intentar refrescar una fuente de datos (tiempo, bolsa, idea…). */
sealed interface SourceOutcome {
    /** Datos nuevos guardados en caché. */
    data object Updated : SourceOutcome

    /** No tocaba (la caché aún es fresca o el mercado está cerrado). */
    data object Skipped : SourceOutcome

    /** Falló; el widget sigue con la caché anterior. */
    data class Failed(val reason: String) : SourceOutcome

    val isFailure: Boolean get() = this is Failed
}
