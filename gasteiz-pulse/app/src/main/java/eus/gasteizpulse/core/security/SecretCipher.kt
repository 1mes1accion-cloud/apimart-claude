package eus.gasteizpulse.core.security

import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import java.security.KeyStore
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec

/** Cifra y descifra bytes. Separado del almacén para poder probarlo sin Android Keystore. */
interface SecretCipher {
    fun encrypt(plain: ByteArray): ByteArray
    fun decrypt(data: ByteArray): ByteArray
}

/**
 * AES-GCM con una clave que vive en el Android Keystore y nunca sale de él.
 * Formato de salida: [IV de 12 bytes][texto cifrado + etiqueta GCM].
 */
open class AesGcmCipher(private val keyProvider: () -> SecretKey) : SecretCipher {

    override fun encrypt(plain: ByteArray): ByteArray {
        val cipher = Cipher.getInstance(TRANSFORMATION)
        cipher.init(Cipher.ENCRYPT_MODE, keyProvider())
        return cipher.iv + cipher.doFinal(plain)
    }

    override fun decrypt(data: ByteArray): ByteArray {
        require(data.size > IV_SIZE) { "Datos cifrados demasiado cortos" }
        val cipher = Cipher.getInstance(TRANSFORMATION)
        val spec = GCMParameterSpec(TAG_BITS, data, 0, IV_SIZE)
        cipher.init(Cipher.DECRYPT_MODE, keyProvider(), spec)
        return cipher.doFinal(data, IV_SIZE, data.size - IV_SIZE)
    }

    companion object {
        private const val TRANSFORMATION = "AES/GCM/NoPadding"
        private const val IV_SIZE = 12
        private const val TAG_BITS = 128
    }
}

/** Implementación real: la clave AES la genera y guarda el Android Keystore. */
class KeystoreCipher(alias: String = "gasteiz_pulse_secrets") : AesGcmCipher({ loadOrCreateKey(alias) }) {

    private companion object {
        const val PROVIDER = "AndroidKeyStore"

        fun loadOrCreateKey(alias: String): SecretKey {
            val keyStore = KeyStore.getInstance(PROVIDER).apply { load(null) }
            (keyStore.getEntry(alias, null) as? KeyStore.SecretKeyEntry)?.let { return it.secretKey }
            val generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, PROVIDER)
            generator.init(
                KeyGenParameterSpec.Builder(alias, KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                    .setKeySize(256)
                    .build()
            )
            return generator.generateKey()
        }
    }
}
