package eus.gasteizpulse.domain.theme

import com.google.common.truth.Truth.assertThat
import org.junit.Test

class ContrastTest {
    private val black = 0xFF000000.toInt()
    private val white = 0xFFFFFFFF.toInt()

    @Test
    fun `negro sobre blanco es el maximo contraste`() {
        assertThat(Contrast.ratio(black, white)).isWithin(0.01).of(21.0)
        assertThat(Contrast.ratio(white, white)).isWithin(0.001).of(1.0)
    }

    @Test
    fun `un color que ya se lee no se toca`() {
        val blue = 0xFF8EC9FF.toInt()
        assertThat(Contrast.ensure(blue, 0xFF1B2430.toInt())).isEqualTo(blue)
    }

    @Test
    fun `el amarillo sobre papel claro se oscurece hasta leerse`() {
        val yellow = 0xFFFFC531.toInt()
        val paper = 0xFFF1E9D8.toInt()
        assertThat(Contrast.ratio(yellow, paper)).isLessThan(Contrast.UI)
        val fixed = Contrast.ensure(yellow, paper)
        assertThat(Contrast.ratio(fixed, paper)).isAtLeast(Contrast.UI)
        // Sigue siendo un amarillo anaranjado: el canal rojo domina sobre el azul.
        assertThat((fixed shr 16) and 0xFF).isGreaterThan(fixed and 0xFF)
    }

    @Test
    fun `un gris oscuro sobre negro se aclara`() {
        val fixed = Contrast.ensure(0xFF222222.toInt(), 0xFF000000.toInt(), Contrast.TEXT)
        assertThat(Contrast.ratio(fixed, 0xFF000000.toInt())).isAtLeast(Contrast.TEXT)
    }

    @Test
    fun `el texto sobre un color es negro o blanco segun lo que mejor se lea`() {
        assertThat(Contrast.onColor(0xFF101820.toInt())).isEqualTo(white)
        assertThat(Contrast.onColor(0xFFFFE800.toInt())).isEqualTo(black)
    }
}
