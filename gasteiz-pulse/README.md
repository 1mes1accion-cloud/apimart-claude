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

## Módulo de tareas (fase 3)

- **Datos:** base de datos local (Room, fichero `pulse.db`). No sale nada del móvil.
  Empieza con dos listas, *Personal* y *Proyectos*; puedes crear, renombrar y borrar listas
  (siempre queda una).
- **En el widget:**
  - El anillo y "X de Y hechas hoy" cuentan las hechas hoy frente a hechas hoy + pendientes.
  - Toca la casilla (o el texto) para marcar una tarea. Primero se tacha y, un segundo y medio
    después, sale de la lista y sube la siguiente. Si te equivocas, tócala otra vez mientras
    sigue tachada.
  - El **+** abre una ventana flotante para añadir una tarea sin abrir la app.
  - Se ven las N primeras pendientes (N en *Ajustes → Tareas en el widget*, donde también eliges
    qué lista enseña el widget o todas). En la vista ampliada (4x4) el hueco que sobra muestra
    las hechas hoy, para poder desmarcarlas.
  - Barra de color por prioridad (alta, media, baja) y fecha: *hoy*, *mañana*, día de la semana,
    *ayer* o *vencida* en rojo.
- **En la app (Tareas):** pestañas por lista, arrastrar ≡ para ordenar (con TalkBack: acciones
  "Mover arriba/abajo"), tocar una tarea para editarla o borrarla (con *Deshacer*),
  *Archivar hechas* y el archivo (icono de caja) para recuperarlas o borrarlas del todo.
- **Recordatorios:** cada tarea puede tener una hora de aviso. Sin fecha, avisa hoy a esa hora
  (o mañana si ya ha pasado); con fecha, ese día. La notificación trae el botón *Hecho*.
  - En Android 13 o superior la app pide permiso de notificaciones al poner el primer aviso.
  - Usa alarmas exactas si el sistema lo permite; si no, el aviso puede llegar unos minutos tarde.
  - Tras reiniciar el móvil o actualizar la app, los avisos se vuelven a programar solos.

## Módulo de bolsa (fase 4)

- **Valores:** BABA (Alibaba), GOOGL (Alphabet), ORCL (Oracle) y NVDA (NVIDIA).
- **Cotizaciones:** [Finnhub](https://finnhub.io), endpoint `/quote`, con su plan gratuito.
  - Hace falta una clave gratuita: crea la cuenta en <https://finnhub.io/register>, copia la clave y
    pégala en *Ajustes → Claves de API → Finnhub*.
  - La clave se guarda cifrada con Android Keystore y viaja en la cabecera `X-Finnhub-Token`,
    nunca en la URL.
  - Gasto: 4 llamadas cada 15 min con el mercado abierto, muy por debajo del límite gratuito.
- **Gráficos 5D y 1M (opcional):** [Alpha Vantage](https://www.alphavantage.co), también gratis
  (*Ajustes → Claves de API → Alpha Vantage*).
  - Su plan gratuito permite unas 25 consultas al día, así que cada gráfico se guarda: 1 h el de
    5 días y 6 h el de un mes.
  - Si se acaba el cupo, se ve el último gráfico guardado con una nota.
  - Sin esta clave, todo lo demás funciona igual.
- **Gráfico del día (1D) y sparklines:** el plan gratuito de Finnhub no da el histórico del día,
  así que el widget guarda él mismo un precio cada 15 min.
  - Cada sesión empieza en el precio de apertura.
  - El primer día la línea va recta desde la apertura hasta la primera actualización.
- **Horario:** NYSE de 9:30 a 16:00 de Nueva York.
  - En Madrid es de 15:30 a 22:00, o de 14:30 a 21:00 en las semanas en que EE. UU. ya ha
    cambiado de hora y España todavía no.
  - Lleva incluidos los festivos de EE. UU. y los cierres a las 13:00 (19:00 en Madrid), calculados
    para cualquier año.
- **Refresco:**
  - Cada 15 min con el mercado abierto, más una vez justo después del cierre para tener el precio
    final.
  - Fines de semana y festivos no se consulta nada. ⟳ fuerza una actualización.
  - Si los datos llevan más de 30 min sin renovarse cuando deberían, la cabecera lo indica
    ("hace 2 h").
- **En el widget:** el módulo se adapta al hueco.
  - *Mediano o pequeño:* lista compacta (símbolo, precio y % en color).
  - *Panel grande:* rejilla de 2×2.
  - *Vista ampliada:* sparkline del día, empresa y cambio en $.
  - Tocar un valor abre su gráfico en la app.
- **En la app (Bolsa):**
  - Las cuatro tarjetas.
  - El gráfico 1D/5D/1M; arrastra el dedo para leer precio y hora.
  - Apertura, máximo, mínimo y cierre anterior.
- *Datos con posible retraso · no es asesoramiento financiero.*
- Nota: las páginas de Finnhub y Alpha Vantage no se pudieron abrir desde el entorno de compilación.
  - Los límites de arriba salen de fuentes de terceros.
  - Si algún servicio cambia sus condiciones, la app muestra el motivo del error (clave incorrecta,
    límite, función de pago) en lugar de quedarse en blanco.
