package eus.gasteizpulse.widget

import com.google.common.truth.Truth.assertThat
import eus.gasteizpulse.data.sync.RefreshStatus
import org.junit.Test
import java.time.Duration
import java.time.Instant
import java.time.ZoneId

class RefreshLabelTest {

    private val zone = ZoneId.of("Europe/Madrid")
    private val now = Instant.parse("2026-12-18T21:14:00Z") // 22:14 en Madrid

    @Test
    fun `con datos al dia muestra la hora local`() {
        val status = RefreshStatus(lastSuccess = now.minusSeconds(600), lastAttempt = now.minusSeconds(600))
        assertThat(RefreshLabel.format(status, now, zone)).isEqualTo("22:04")
    }

    @Test
    fun `sin conexion muestra la antiguedad`() {
        val status = RefreshStatus(lastSuccess = now.minusSeconds(3 * 3600), lastAttempt = now.minusSeconds(60))
        assertThat(RefreshLabel.format(status, now, zone)).isEqualTo("sin conexión · hace 3 h")
    }

    @Test
    fun `refrescando tiene prioridad`() {
        assertThat(RefreshLabel.format(RefreshStatus(refreshing = true), now, zone)).isEqualTo("actualizando…")
    }

    @Test
    fun `formatea edades`() {
        assertThat(RefreshLabel.age(Duration.ofSeconds(20))).isEqualTo("ahora")
        assertThat(RefreshLabel.age(Duration.ofMinutes(45))).isEqualTo("hace 45 min")
        assertThat(RefreshLabel.age(Duration.ofDays(3))).isEqualTo("hace 3 d")
    }
}
