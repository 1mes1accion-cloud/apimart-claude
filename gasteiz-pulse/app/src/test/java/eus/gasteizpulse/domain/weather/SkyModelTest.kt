package eus.gasteizpulse.domain.weather

import com.google.common.truth.Truth.assertThat
import org.junit.Test
import java.time.Instant
import java.time.LocalDate
import java.time.LocalDateTime
import kotlin.math.abs

class SkyModelTest {

    private val sun = SunTimes(LocalDateTime.of(2026, 12, 19, 8, 41), LocalDateTime.of(2026, 12, 19, 17, 46))

    @Test
    fun `al mediodia solar el sol esta en lo mas alto (bajo en diciembre)`() {
        val sky = SkyModel.compute(LocalDateTime.of(2026, 12, 19, 13, 13), sun)
        assertThat(sky.phase).isEqualTo(SkyPhase.DAY)
        // En el solsticio de invierno, en Vitoria, el sol no pasa de ~24°.
        assertThat(sky.sunAltitude).isWithin(1.0).of(sky.maxSunAltitude)
        assertThat(sky.maxSunAltitude).isWithin(1.5).of(23.8)
        assertThat(sky.sunProgress!!).isWithin(0.01).of(0.5)
        assertThat(sky.starVisibility).isEqualTo(0f)
    }

    @Test
    fun `fases del atardecer a la noche`() {
        assertThat(SkyModel.compute(LocalDateTime.of(2026, 12, 19, 17, 30), sun).phase).isEqualTo(SkyPhase.GOLDEN)
        val dusk = SkyModel.compute(LocalDateTime.of(2026, 12, 19, 18, 20), sun)
        assertThat(dusk.phase).isEqualTo(SkyPhase.TWILIGHT)
        assertThat(dusk.isMorning).isFalse()
        val night = SkyModel.compute(LocalDateTime.of(2026, 12, 19, 23, 0), sun)
        assertThat(night.phase).isEqualTo(SkyPhase.NIGHT)
        assertThat(night.starVisibility).isEqualTo(1f)
        assertThat(night.nightProgress!!).isGreaterThan(0.3)
    }

    @Test
    fun `la madrugada se acerca al amanecer`() {
        val dawn = SkyModel.compute(LocalDateTime.of(2026, 12, 19, 8, 10), sun)
        assertThat(dawn.isMorning).isTrue()
        assertThat(dawn.phase).isAnyOf(SkyPhase.TWILIGHT, SkyPhase.GOLDEN)
        val early = SkyModel.compute(LocalDateTime.of(2026, 12, 19, 3, 0), sun)
        assertThat(early.phase).isEqualTo(SkyPhase.NIGHT)
        assertThat(early.nightProgress!!).isIn(com.google.common.collect.Range.open(0.5, 1.0))
    }

    @Test
    fun `fase lunar de referencia y luna llena`() {
        val (newPhase, newLight) = SkyModel.moon(Instant.parse("2000-01-06T18:14:00Z"))
        assertThat(newPhase).isWithin(0.001).of(0.0)
        assertThat(newLight).isWithin(0.001).of(0.0)
        // Media lunación después: luna llena.
        val (fullPhase, fullLight) = SkyModel.moon(Instant.parse("2000-01-21T06:57:00Z"))
        assertThat(fullPhase).isWithin(0.01).of(0.5)
        assertThat(fullLight).isGreaterThan(0.99)
    }

    @Test
    fun `la estimacion de salida y puesta se parece a la de Open-Meteo`() {
        val estimated = SkyModel.estimateSunTimes(LocalDate.of(2026, 12, 19))
        val minutesOff = abs(java.time.Duration.between(sun.sunrise, estimated.sunrise).toMinutes())
        assertThat(minutesOff).isAtMost(8L)
        val summer = SkyModel.estimateSunTimes(LocalDate.of(2026, 6, 21))
        // Verano en Vitoria: sale antes de las 7 y se pone después de las 21:30.
        assertThat(summer.sunrise.hour).isEqualTo(6)
        assertThat(summer.sunset.hour).isEqualTo(21)
    }
}
