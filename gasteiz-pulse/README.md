# Gasteiz Pulse

Widget de pantalla de inicio para Android que junta en un solo sitio el tiempo de Vitoria-Gasteiz, una
idea de negocio diaria para construir con Claude Code, tus tareas y la bolsa (BABA, GOOGL, ORCL, NVDA).
Está escrito en Kotlin con Jetpack Glance y la app de ajustes con Compose y Material 3.

**Todo gratis:** solo usa servicios con plan gratuito, no lleva publicidad ni seguimiento y no necesita
Play Store. Tus tareas no salen del móvil.

| Tamaño | Qué enseña |
|---|---|
| **S · 2×2** | El tiempo (escena de Vitoria dibujada en el móvil). Tocar la cabecera cambia a la cinta de las próximas horas. |
| **M · 4×2** | El tiempo más un módulo acompañante a tu elección (tareas, idea del día o bolsa). Tocar la cabecera rota entre las combinaciones. |
| **L · 4×4** | Panel con los cuatro módulos. Tocar la cabecera pasa a una vista ampliada de cada módulo. |

Puedes cambiar el orden de los módulos y ocultar los que no quieras (*Ajustes → Módulos*), y cambiar el aspecto
entero (*Apariencia*: cinco temas, acento, transparencia, esquinas, tipografía y densidad).

## Requisitos

- Un móvil con Android 8.0 (API 26) o superior. Material You necesita Android 12 o superior.
- Para compilar: Android Studio (cualquier versión reciente con soporte para AGP 9.5) o JDK 17+ y el SDK de Android.
- SDK: plataforma **Android 37.2** (`platforms;android-37.2`) y build-tools 37.

## Cómo obtener las claves de API

La app funciona sin ninguna clave (el tiempo no la necesita y las ideas salen del catálogo incluido), pero la
bolsa necesita una y los extras opcionales, otra cada uno. **Las tres son gratuitas y no hay que dar tarjeta.**

| Clave | Para qué | Obligatoria | Dónde se consigue |
|---|---|---|---|
| **Finnhub** | Cotizaciones de BABA, GOOGL, ORCL y NVDA | Sí, para la bolsa | <https://finnhub.io/register> (el plan gratuito basta) |
| **Alpha Vantage** | Gráficos de 5 días y 1 mes | No | <https://www.alphavantage.co/support/#api-key> |
| **Gemini** (Google AI Studio) | Ideas inventadas a medida en vez de las del catálogo | No | <https://aistudio.google.com/apikey> |

1. Abre la app → **Ajustes del widget** → **Claves de API (gratuitas)**.
2. El botón **Conseguir clave gratis** de cada servicio abre su página de registro. Pega la clave en su campo y pulsa **Guardar**
   (con el campo vacío, el botón pasa a **Borrar**).
3. Vuelve al widget y pulsa ⟳ para actualizarlo.

> **Por qué Gemini y no Anthropic.** El encargo original hablaba de la API de Anthropic para las ideas. Como pediste
> que todo fuera gratis, se cambió por el nivel gratuito de Gemini, y además las ideas funcionan sin ninguna clave
> gracias al catálogo de más de 150 ideas. **No actives la facturación en Google Cloud**: así solo se usa el nivel
> gratuito y nunca hay cargos.

**Cómo se guardan.** Nunca están en el código ni en el repositorio. Cada clave se cifra con AES-GCM usando una
clave del **Android Keystore**, que no sale del móvil. Se excluyen de las copias de seguridad (una clave del
Keystore no viaja y, restaurada, no serviría). Finnhub y Gemini reciben la clave en una cabecera HTTP, no en la
URL; Alpha Vantage solo la admite en la URL, así lo exige su API. La app no escribe claves en el registro del
sistema. Si una clave se filtra, revócala en la página del servicio y pega otra.

## Compilar e instalar

### Con Android Studio

1. *File → Open* y elige la carpeta `gasteiz-pulse`.
2. Espera a que termine la sincronización de Gradle.
3. Conecta el móvil con la depuración USB activada y pulsa ▶ *Run*.

### Por línea de comandos

```bash
cd gasteiz-pulse
./gradlew assembleDebug          # genera app/build/outputs/apk/debug/app-debug.apk
./gradlew testDebugUnitTest      # los tests (también generan vistas previas PNG en app/build/previews)
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

Si no usas `adb`, copia el APK al móvil y ábrelo; Android te pedirá permiso para instalar apps de origen desconocido.

**Instalar una versión nueva encima de otra** conserva tus tareas, claves y ajustes, siempre que las dos estén firmadas
con la misma clave (los APK compilados en el mismo ordenador lo están). Si Android dice «App no instalada»,
es que la firma es distinta: desinstala la anterior (se pierden los datos) e instala la nueva.

> La variante `release` (con R8) está configurada y firmada con la clave de depuración, pero no se ha podido
> compilar ni probar en el entorno donde se desarrolló: allí no se pudieron descargar sus dependencias. El APK que
> se ha probado es el de depuración. Si compilas `./gradlew assembleRelease` y algo falla, las reglas están en `app/proguard-rules.pro`.

## Añadir el widget

- Desde la app: botón **Añadir widget** en la pantalla de inicio de la app.
- Desde el launcher: mantén pulsado un hueco de la pantalla de inicio → **Widgets** → **Gasteiz Pulse**.
- Se coloca en 4×2. Redimensiónalo a 2×2 (solo tiempo) o a 4×4 (los cuatro módulos).
- Toca la cabecera para cambiar de vista y ⟳ para actualizar.
- Toca un módulo (tiempo, tareas, idea, bolsa) para abrirlo en la app. En las tareas, la casilla marca como hecha sin abrir nada,
  y **+** añade una tarea al momento.

## Módulo del tiempo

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

## Módulo de tareas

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

## Módulo de bolsa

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

## Módulo de ideas

Cada día a las 8:00 (hora de Madrid) aparece una idea de negocio para construir con Claude Code.
Cada idea trae nombre, problema, solución, cliente ideal, pasos con Claude Code, tiempo estimado,
coste inicial, cómo monetizar y dificultad.

- **Catálogo incluido (sin red, sin claves):** más de 150 ideas en
  `app/src/main/assets/ideas/catalogo.json`.
  - Se eligen según tu perfil: por defecto *contenido y apps con IA, ciclismo, marketing*. Se edita en
    *Ideas → Tu perfil o sector* o en *Ajustes → Mi perfil o sector*.
  - El perfil se traduce a etiquetas (`ia`, `ciclismo`, `marketing`…) y palabras. Las ideas que
    más encajan salen más a menudo, pero no siempre las mismas.
  - No se repite ninguna de las últimas 60 ideas mostradas.
- **Gemini (opcional y gratis):** con una clave de Google AI Studio, las ideas se inventan cada vez
  a partir de tu perfil.
  - Consigue la clave en <https://aistudio.google.com/apikey> y pégala en
    *Ajustes → Claves de API → Gemini*. Se guarda cifrada con Android Keystore.
  - **No actives la facturación** en Google Cloud: así solo se usa el nivel gratuito y nunca hay
    cargos.
  - Usa los alias `gemini-flash-latest` y, si falla, `gemini-flash-lite-latest`. Pide la respuesta
    en JSON con un esquema fijo, que la app valida.
  - En el nivel gratuito, Google puede usar lo que envías para mejorar sus productos. Aquí solo se
    envía tu perfil y los nombres de las últimas ideas, para no repetirlas.
  - Si Gemini falla (clave incorrecta, cupo gastado, región no disponible, sin conexión), sale una
    idea del catálogo con una nota que explica el motivo. El widget nunca se queda vacío.
  - Hay foros que dicen que el nivel gratuito no está disponible en la UE, mientras que la lista
    oficial de regiones incluye España. Si en tu cuenta no funciona, verás la nota "región no
    disponible" y seguirás teniendo el catálogo.
- **En el widget:**
  - En el mediano se elige como módulo acompañante (*Ajustes → Widget mediano (4x2)*). En el grande aparece en el
    panel y en su vista ampliada.
  - Enseña tantas secciones como quepan, teniendo en cuenta el tamaño de letra del sistema.
  - **↻ Otra idea:** con Gemini se pide en segundo plano y se ve "Pensando otra idea…". Sin Gemini,
    la siguiente del catálogo sale al momento.
  - **☆ Guardar / ★ Guardada:** guarda la idea o la quita de guardadas.
  - Tocar la idea abre la pantalla completa en la app.
- **En la app (Ideas):**
  - Pestaña *Hoy*: la idea completa con Otra idea, Guardar, Compartir y **Copiar prompt para
    Claude Code**. Este último copia un encargo listo para pegar en Claude Code.
  - Pestaña *Guardadas*: lista con fecha, que se despliega para ver la idea entera. Se puede
    copiar, compartir o borrar (con opción de deshacer).
- **Datos:** las ideas guardadas van en Room (tabla `saved_ideas`). La base de datos pasa a la
  versión 2 con una migración automática que conserva tus tareas. La idea del día y el historial
  van en DataStore.
- Nota: la documentación de Gemini no se pudo abrir desde el entorno de compilación. Los límites
  del nivel gratuito (consultas por minuto y por día) cambian a menudo y aquí no se dan por
  seguros. La app solo pide una idea al día más las que pidas con "Otra idea".

## Personalización

*Inicio → Apariencia.* Arriba hay **una vista previa del widget real** (S, M o L) que se redibuja
mientras cambias los ajustes, sobre un fondo de colores para que se note la transparencia.
No es una maqueta: usa el mismo código que dibuja el widget de la pantalla de inicio, así que lo que ves es
lo que sale. Los toques sobre la vista previa no hacen nada. Cada cambio se guarda al momento y
redibuja también los widgets colocados.

- **Cinco temas**, cada uno con sus esquinas, tipografía y transparencia de partida:
  - *Niebla de Gasteiz*: grises azulados y tarjetas de vidrio esmerilado. Es el tema por defecto.
  - *Neón nocturno*: fondo negro, acentos eléctricos y brillo hecho con cuatro aros concéntricos
    cada vez más intensos.
  - *Risograph*: tintas planas (amarillo, rosa, verde azulado), papel con grano, trazo azul marino y sombra dura
    desplazada, como una impresión a dos tintas.
  - *Pastel suave*: tonos tiza, aro blanco y esquinas muy redondeadas.
  - *Material You*: colores del fondo de pantalla. Necesita Android 12 o superior; en un móvil más antiguo la
    opción aparece desactivada y, si se importa un tema que lo pide, se ve como Niebla.
- **Ajustes finos**, sobre cualquier tema:
  - *Color de acento*: diez muestras o un color propio en `#RRGGBB`. Se aclara u oscurece lo justo para
    que se lea (contraste mínimo 3:1) sobre el fondo y sobre cada tarjeta del tema. El texto principal de
    cada tema ya supera 4,5:1.
  - *Opacidad del fondo*: del 20 % al 100 %. Solo afecta al fondo; las tarjetas y el texto no se vuelven
    transparentes.
  - *Radio de las esquinas*: de 0 a 32 dp. Botones, etiquetas y el borde del widget se derivan de él.
  - *Tipografía*: Space Grotesk, Fraunces, Bricolage Grotesque o JetBrains Mono (licencia OFL, incluidas en la app).
  - *Densidad*: compacta, normal o espaciosa. Cambia los márgenes y la altura de las filas, y con ello
    cuántas tareas o secciones caben.
  - *Escena del tiempo*: ilustrado, geométrico o minimal. Antes estaba en *Ajustes*; ahora vive aquí.
- Elegir un tema pone sus valores y **conserva la densidad**; el acento propio se descarta. *Restablecer*
  vuelve a los valores del tema elegido y no toca la escena.

### Exportar e importar el tema

Al final de la pantalla Apariencia hay un cuadro con el JSON del tema y tres botones: **Compartir**,
**Copiar** y **Guardar archivo**. Para importar, pega el texto (o **Abrir archivo**) y pulsa
*Importar*; sustituye al aspecto actual, escena incluida.

```json
{
    "formato": "gasteiz-pulse-tema",
    "version": 1,
    "tema": "neon",
    "acento": "#FF4FA3",
    "opacidad_fondo": 0.92,
    "radio_esquinas": 12,
    "tipografia": "jetbrains_mono",
    "densidad": "normal",
    "escena": "geometrico"
}
```

| Campo | Valores |
|---|---|
| `tema` | `niebla`, `neon`, `riso`, `pastel`, `material_you` |
| `acento` | `"#RRGGBB"` o `null` (el del tema) |
| `opacidad_fondo` | 0,2 a 1 |
| `radio_esquinas` | 0 a 32 |
| `tipografia` | `space_grotesk`, `fraunces`, `bricolage`, `jetbrains_mono` |
| `densidad` | `compacta`, `normal`, `espaciosa` |
| `escena` | `ilustrado`, `geometrico`, `minimal` |

- Es **estricto con la forma**: exige `"formato"`, rechaza una `"version"` más nueva que la que entiende, un
  valor desconocido o un JSON roto, y dice por qué (en español). Si el archivo falla, no se cambia nada.
- Es **tolerante con lo que falta**: un campo ausente toma el valor del tema elegido. Los números se llevan
  a sus límites, así que un archivo manipulado no puede dejar el widget inservible.
- Se rechaza lo que pase de 4.000 caracteres (un tema real ocupa unos 250).


## Accesibilidad

Un widget tiene un hueco fijo y apenas margen, así que aquí está lo que se ha cuidado y lo que no se puede (y por qué).
Casi todo lo de esta lista **lo vigila un test**: si un cambio lo estropea, la suite falla.

- **Contraste** (WCAG 2.2: 4,5:1 para texto, 3:1 para gráficos y texto grande). `ContrastAuditTest` comprueba cada tema
  (Niebla, Neón, Risograph, Pastel y Material You en claro y en oscuro) y acentos propios difíciles (amarillo, negro,
  blanco…) sobre el fondo y sobre **cada** tarjeta: texto principal y secundario, subidas y bajadas de la bolsa, fecha
  de hoy y tareas vencidas, botones y etiquetas de dificultad. Si un acento no llega, se aclara u oscurece solo.
  Los colores de la app, en claro y en oscuro, tienen su propia prueba.
- **Lectores de pantalla (TalkBack).** Todo lo que se toca tiene un nombre que se puede decir: cada tarea dice su
  título, prioridad, fecha y estado y qué pasa al tocarla; cada valor de bolsa dice empresa, precio y cambio; la cabecera, el
  ⟳ y el **+** dicen para qué sirven; lo decorativo (escena, aros, sparklines) no estorba. El aviso «no es asesoramiento
  financiero» se lee siempre entero, aunque con letra grande se dibuje abreviado. En la app, los interruptores, los
  deslizadores y el botón «Nueva tarea» tienen nombre y estado, y las tareas se pueden mover con las acciones «Mover arriba/abajo»
  sin arrastrar.
- **Zonas táctiles.** Android recomienda 48 dp, pero un widget no tiene sitio para eso. Medido con el widget montado
  (`WidgetA11yAuditTest`): todo lo que se toca mide **al menos 24 × 24 dp** (el mínimo de WCAG 2.2, criterio 2.5.8), con una excepción
  documentada: las filas compactas de bolsa del tamaño M, de 17 dp de alto. La cabecera, los botones y las filas de
  tareas tienen toda su altura como zona táctil, no solo el texto. En la app todo mide **al menos 48 × 48 dp**, salvo
  los deslizadores (44 dp de alto, los de Material 3, que se arrastran desde cualquier punto de su ancho).
- **Texto escalable.** El texto del widget **sí sigue el tamaño de letra del sistema**, pero **solo hasta el 130 %**
  (`TextScale`). Es una decisión consciente: con el 200 % el widget no cabe en su hueco y se recortaba la mitad del
  contenido. A cambio, con letra grande se reorganiza (las cifras de la bolsa ensanchan sus columnas, la línea
  «2 de 7 hechas hoy» se acorta o se omite, el aviso legal se abrevia) para que no se corte nada importante.
  **La app no tiene tope**: escala al 200 % y las filas se apilan (la bolsa, las estadísticas del tiempo) o pasan a
  la línea siguiente (los chips) en lugar de partir las palabras. Revisado con capturas al 130 % y al 200 %.
- **Sin depender solo del color.** Subida y bajada llevan signo (+/−); la prioridad de una tarea, además de la barra de color,
  se dice en voz; el estado de una tarea hecha se tacha.

**Lo que no está cubierto:** los diálogos de la app (crear o editar una tarea) tienen campos de texto que no se pueden auditar
con las pruebas de Robolectric (se quedan bloqueadas), así que se revisaron a mano. No se ha probado con TalkBack
en un móvil real, solo con las descripciones que verían los lectores de pantalla.

## Arquitectura

MVVM con repositorios y una capa de dominio sin dependencias de Android (para poder probarla en la JVM).

```
app/src/main/java/eus/gasteizpulse/
├── core/        net (cliente Ktor), security (AES-GCM + Android Keystore, almacén de claves)
├── data/        repositorios y fuentes por módulo: weather, tasks (Room), stocks, ideas, settings (DataStore), sync
├── domain/      modelos y reglas puras: modelo del cielo, frases, calendario NYSE, política de refresco,
│                ideas, tareas y tema (Contrast, ThemeJson)
├── render/      dibujo con Canvas: escena, cinta de horas, sparklines, anillo de progreso, grano de papel
├── widget/      Jetpack Glance: PulseWidget (SizeMode.Responsive), una carpeta por módulo, ui/ (tema, cabecera, texto)
├── ui/          pantallas de la app (Compose) y sus ViewModels: home, tiempo, tareas, ideas, bolsa, ajustes, apariencia
├── work/        WorkManager: refresco periódico de los datos
└── reminders/   avisos de tareas (alarmas, receptores, notificación con botón Hecho)
```

**Flujo de datos.** WorkManager (cada 15 min, el mínimo de Android) pide los datos y los **guarda** (Room para tareas e ideas
guardadas; DataStore para ajustes, claves cifradas, caché del tiempo y de la bolsa) y pide a Glance que redibuje. El widget **solo lee
lo guardado**: al dibujar nunca toca la red, así que siempre pinta algo, y sin conexión sigue mostrando lo último con la hora real.
Cada fuente informa de su resultado (`SourceOutcome`); si una falla, las demás siguen y la cabecera avisa de que los datos son viejos.

**Decisiones que conviene saber**
- *Tamaños:* Glance `SizeMode.Responsive` compone S, M y L, y cada módulo decide cuánto enseña según el hueco real (`metrics`, `tasksThatFit`, `planIdea`).
- *Inyección de dependencias:* a mano (`AppContainer`), sin Hilt: es poca app y los tests sustituyen reloj, red y cifrado.
- *Imágenes:* todo lo que Glance no sabe dibujar (escena, gráficos, aros, grano, titulares con fuente propia) se pinta con Canvas en un `Bitmap`.
  Como el tamaño máximo de bitmaps de un `RemoteViews` es limitado, y los tres tamaños se componen a la vez, los bitmaps se reparten con cuidado.
- *Red:* Ktor con reintentos y tiempos límite; las respuestas se validan (JSON con esquema, límites de tamaño).
- *Privacidad:* sin analítica, sin anuncios, sin cuentas. Los permisos son red, notificaciones, alarmas exactas, arranque (para reprogramar avisos) y servicio de sincronización en primer plano.

## Pruebas

Son 192 pruebas que se ejecutan en la JVM (Robolectric), sin móvil ni emulador: `./gradlew testDebugUnitTest` (uno o dos minutos).

- **Repositorios** (con red y reloj simulados): `WeatherRepositoryTest`, `TaskRepositoryTest`, `StocksRepositoryTest`, `IdeaRepositoryTest`,
  `WidgetLayoutTest` (ajustes), `SecretStoreTest` (cifrado), `PulseDatabaseMigrationTest` (migración de Room con datos).
- **Parseo de JSON:** `OpenMeteoParsingTest`, `StockApisTest` (Finnhub y Alpha Vantage), `GeminiApiTest`, `ThemeJsonTest`,
  `IdeaDomainTest` (catálogo): respuestas correctas, truncadas, con campos que faltan o de más, y errores de la API.
- **Reglas de dominio:** calendario NYSE y política de refresco, modelo del cielo, frases del tiempo, colores de temperatura, fechas de tareas.
- **Widget:** `PulseViewsTest` (cada vista de S, M y L), `IdeaLayoutTest`, `TasksWidgetDataTest`, `StocksWidgetDataTest`,
  `WidgetThemeTest`, `TextScaleTest`.
- **Accesibilidad:** `ContrastAuditTest`, `WidgetA11yAuditTest`, `AppA11yAuditTest` (todas las pantallas, con letra normal y al 200 %, en claro y en oscuro).
- **Pantallas y ViewModels:** `TasksScreenTest`, `StocksScreenTest`, `IdeasScreenTest`, `AppearanceScreenTest`, y los `*ViewModelTest`.
- **Vistas previas** (no fallan por el aspecto; generan PNG en `app/build/previews` para revisarlos a ojo): `WidgetPreviewTest`,
  `ThemePreviewTest` (cada tema en S, M y L), `FontScalePreviewTest` (130 % y 200 %), `AppFontScalePreviewTest`,
  `ScenePreviewTest` y `PickerPreviewTest` (la imagen del selector de widgets).

Los resultados HTML quedan en `app/build/reports/tests/testDebugUnitTest/index.html`.

## Solución de problemas

- **El widget dice «cargando» o no muestra datos.** Abre la app una vez y pulsa ⟳ en el widget. Sin clave de Finnhub la bolsa
  enseña «Conecta la bolsa»; el resto funciona.
- **No se actualiza solo.** Algunos fabricantes (Xiaomi, Huawei, Oppo, a veces Samsung) paran las apps en segundo plano. En
  *Ajustes → Aplicaciones → Gasteiz Pulse → Batería* ponla en **Sin restricciones**.
- **Los avisos de tareas llegan tarde o no llegan.** En Android 13 o superior acepta el permiso de notificaciones. Si el sistema no concede
  alarmas exactas, el aviso puede retrasarse unos minutos.
- **La bolsa dice «clave no válida» o «límite alcanzado».** Revisa la clave de Finnhub (sin espacios). El plan gratuito tiene límite por minuto;
  la app pide muy pocas consultas. Con el mercado cerrado se ve el último precio guardado.
- **Los gráficos 5D y 1M piden una clave.** Necesitan la de Alpha Vantage (opcional). Su plan gratuito da pocas consultas al día; cada gráfico se guarda
  1 h (5D) o 6 h (1M).
- **Las ideas salen siempre del catálogo.** Sin clave de Gemini es lo normal. Con clave, la nota bajo la idea explica por qué no se usó
  (cupo, región no disponible, clave incorrecta, sin conexión).
- **«App no instalada».** La firma no coincide con la de la versión instalada: desinstálala primero (ver *Compilar e instalar*).
- **Material You aparece desactivado.** Necesita Android 12 o superior.
- **Letra enorme y el widget se ve apretado.** Es el tope del 130 % (ver *Accesibilidad*). La app sí se adapta a cualquier tamaño.
- **Tras cambiar el fondo de pantalla, el tema Material You no cambia.** Se actualiza en el siguiente refresco o al abrir la app.

## Limitaciones conocidas

- **Fuentes:** Android no deja a un widget cargar fuentes propias. La temperatura grande, el gráfico del tiempo
  y los titulares de cartel se dibujan como imagen con la fuente elegida; el resto del texto usa la
  familia del sistema más parecida (sans-serif, serif, sans-serif-condensed o monospace). Con JetBrains Mono
  (más ancha) se recorta antes con puntos suspensivos en los tamaños pequeños.
- **Material You** toma los colores del fondo de pantalla al dibujar el widget, y Android no avisa al widget
  cuando cambias de fondo. Se actualiza en el siguiente refresco periódico y cada vez que abres la app.
- **Esquinas:** el radio de las tarjetas lo recorta el sistema (Android 12 o superior); en versiones
  anteriores se ven rectas. Las capturas de las pruebas (Robolectric) tampoco las muestran, así que
  allí solo se ve bien el redondeo del conjunto. La imagen del selector de widgets lleva las esquinas retocadas a mano.
- **Aros y sombras:** Glance no admite bordes, así que se hacen con rectángulos redondeados anidados. Por eso
  los aros de Neón, Risograph y Pastel necesitan una tarjeta opaca debajo.
- **Sin animaciones** en el widget colocado: Glance no las admite.
- **Valores de bolsa fijos** (BABA, GOOGL, ORCL, NVDA) y **ciudad fija** (Vitoria-Gasteiz).
- **Histórico del día:** el plan gratuito de Finnhub no da velas, así que la línea del día se construye con lo que el widget guarda cada 15 min.
- **Datos con posible retraso.** No es asesoramiento financiero.
- **Servicios de terceros:** los límites y condiciones de Finnhub, Alpha Vantage y Gemini son los de sus planes gratuitos y pueden cambiar. Sus páginas
  no se pudieron abrir desde el entorno de desarrollo, así que los límites citados salen de fuentes de terceros.
- **No probado en un móvil real.** Todo se ha verificado con Robolectric (la lógica, las vistas del widget y las pantallas) y
  revisando capturas. El comportamiento del launcher, las alarmas, el Keystore y el rendimiento de verdad conviene comprobarlos
  en tu móvil antes de fiarte.
- **Lint de Android** no se pudo ejecutar en el entorno de desarrollo (no resolvía sus dependencias sin red). Ejecuta `./gradlew lintDebug` en tu máquina.

## Mejoras futuras

**Widget**
- Que la ciudad (y las coordenadas) y los valores de bolsa se puedan elegir; geolocalización opcional y alertas de precio.
- Refrescar Material You al cambiar de fondo de pantalla.
- Más ancho de letra aprovechable: listas desplazables (`LazyColumn` de Glance) en las vistas ampliadas para soportar letra más grande sin recortes.
- Un tema distinto por cada widget colocado y cambio automático claro/oscuro por hora.
- Vistas previas generadas por Glance para el selector de widgets (Android 15 o superior) y widget para la pantalla de bloqueo.
- Histórico del día real desde la primera actualización, con otro proveedor gratuito de velas intradía.

**Tareas e ideas**
- Tareas repetidas, subtareas, etiquetas, posponer desde la notificación y exportar/importar (JSON o ICS).
- Sincronizar con Google Tareas o CalDAV de forma opcional.
- Más ideas en el catálogo, filtro por categoría y compartir en Markdown.
- Otros proveedores gratuitos de IA además de Gemini y, cuando exista en tu móvil, un modelo local.

**Aspecto y accesibilidad**
- Galería de temas de la comunidad (el formato JSON ya existe) y un tema de alto contraste.
- Auditar con TalkBack en un móvil real y cubrir los diálogos de la app con pruebas.
- Traducir al euskera y al inglés (ahora solo hay español).

**Calidad y publicación**
- Pruebas de capturas automáticas (Roborazzi o Paparazzi) en lugar de revisar PNG a ojo, y pruebas instrumentadas en un dispositivo.
- Integración continua (GitHub Actions) con tests y lint, y ktlint o detekt.
- Firma de `release` con clave propia, comprobar R8 y publicar en GitHub Releases o F-Droid.

## Licencias y créditos

- **Tiempo:** [Open-Meteo](https://open-meteo.com), licencia CC BY 4.0 (se cita en la pantalla Tiempo).
- **Bolsa:** [Finnhub](https://finnhub.io) y [Alpha Vantage](https://www.alphavantage.co), con sus planes gratuitos.
- **Ideas:** catálogo propio incluido; Gemini de Google AI Studio, opcional.
- **Tipografías:** Space Grotesk, Fraunces, Bricolage Grotesque y JetBrains Mono, todas con licencia SIL OFL
  (los textos están en `app/src/main/assets/licenses`).
- **Librerías:** Jetpack (Glance, Compose, Room, WorkManager, DataStore), Ktor, kotlinx.serialization y
  [Reorderable](https://github.com/Calvin-LL/Reorderable) para ordenar tareas arrastrando.
