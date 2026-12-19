package eus.gasteizpulse.domain.weather

import com.google.common.truth.Truth.assertThat
import org.junit.Test

class TemperatureColorTest {

    private fun red(argb: Int) = (argb shr 16) and 0xFF
    private fun blue(argb: Int) = argb and 0xFF

    @Test
    fun `los extremos son azul glaciar y naranja`() {
        assertThat(TemperatureColor.argb(-20.0)).isEqualTo(0xFF7FD3FF.toInt())
        assertThat(TemperatureColor.argb(-5.0)).isEqualTo(0xFF7FD3FF.toInt())
        assertThat(TemperatureColor.argb(35.0)).isEqualTo(0xFFFF6A2B.toInt())
        assertThat(TemperatureColor.argb(45.0)).isEqualTo(0xFFFF6A2B.toInt())
    }

    @Test
    fun `cuanto mas calor, mas rojo y menos azul`() {
        val temps = (-5..35 step 5).map { TemperatureColor.argb(it.toDouble()) }
        val reds = temps.map(::red)
        assertThat(reds).isInOrder()
        assertThat(blue(TemperatureColor.argb(30.0))).isLessThan(blue(TemperatureColor.argb(0.0)))
    }

    @Test
    fun `siempre opaco`() {
        (-10..40).forEach { assertThat(TemperatureColor.argb(it.toDouble()) ushr 24).isEqualTo(0xFF) }
    }
}
