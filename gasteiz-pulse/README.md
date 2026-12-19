# Gasteiz Pulse

Widget de pantalla de inicio para Android con cuatro módulos: el tiempo en Vitoria-Gasteiz,
una idea de negocio para construir con Claude Code, tus tareas y la bolsa (BABA, GOOGL, ORCL, NVDA).
Todo gratis: APIs con plan gratuito y sin Play Store.

> Proyecto en construcción por fases. Este README se completa en la fase final.

## Requisitos

- Android Studio (cualquier versión reciente con soporte para AGP 9.5) o JDK 17+ y el SDK de Android.
- SDK: plataforma **Android 37.2** (`platforms;android-37.2`) y build-tools 37.
- Un móvil con Android 8.0 (API 26) o superior.

## Compilar e instalar

### Con Android Studio

1. *File → Open* y elige la carpeta `gasteiz-pulse`.
2. Espera a que termine la sincronización de Gradle.
3. Conecta el móvil con la depuración USB activada y pulsa ▶ *Run*.

### Por línea de comandos

```bash
cd gasteiz-pulse
./gradlew assembleDebug          # genera app/build/outputs/apk/debug/app-debug.apk
./gradlew testDebugUnitTest      # tests (incluye vistas previas PNG en app/build/previews)
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

Si no usas `adb`, copia el APK al móvil y ábrelo; Android te pedirá permiso para instalar apps de origen desconocido.

## Añadir el widget

- Desde la app: botón **Añadir widget** en la pantalla de inicio de la app.
- Desde el launcher: mantén pulsado un hueco de la pantalla de inicio → **Widgets** → **Gasteiz Pulse**.
- Se coloca en 4x2. Redimensiónalo a 2x2 (solo tiempo) o a 4x4 (los cuatro módulos).
- Toca la cabecera para cambiar de vista y ⟳ para actualizar.

## Módulo del tiempo (fase 2)

- **Datos:** [Open-Meteo](https://open-meteo.com), gratis y sin clave para uso no comercial
  (licencia CC BY 4.0; la app lo indica en la pantalla Tiempo). Coordenadas fijas de
  Vitoria-Gasteiz (42.8467, −2.6716), zona Europe/Madrid.
- **Refresco:** el trabajo periódico corre cada 15 min (mínimo de Android). Open-Meteo solo se
  consulta si los datos tienen 30 min o más, o al pulsar ⟳. Sin red, la escena se sigue
  redibujando con la hora real y la previsión guardada.
- **Escena:** se dibuja en el móvil (no son imágenes descargadas): cielo según la altura real
  del sol, luna con su fase, estrellas, nubes movidas por el viento, los Montes de Vitoria y el
  casco viejo con las torres de Santa María y San Miguel. Encima, lluvia, nieve, niebla o tormenta.
  Tres estilos (Ilustrado, Geométrico, Minimal) en *Ajustes* o en la pantalla Tiempo.
- **Tipografías:** Space Grotesk, Fraunces, Bricolage Grotesque y JetBrains Mono, todas con
  licencia SIL OFL (textos en `app/src/main/assets/licenses`).
