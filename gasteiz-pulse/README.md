# Gasteiz Pulse

Widget de pantalla de inicio para Android con cuatro módulos: el tiempo en Vitoria-Gasteiz,
una idea de negocio para construir con Claude Code, tus tareas y la bolsa (BABA, GOOGL, ORCL, NVDA).
Todo gratis: APIs con plan gratuito y sin Play Store.

> Proyecto en construcción por fases (hecha hasta la 6: personalización). El pulido visual y la
> accesibilidad llegan en la fase 7, y con ella la versión final de este README.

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

## Módulo de ideas (fase 5)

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

## Personalización (fase 6)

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

### Limitaciones conocidas

- **Fuentes:** Android no deja a un widget cargar fuentes propias. La temperatura grande, el gráfico del tiempo
  y los titulares de cartel se dibujan como imagen con la fuente elegida; el resto del texto usa la
  familia del sistema más parecida (sans-serif, serif, sans-serif-condensed o monospace).
- **Material You** toma los colores del fondo de pantalla al dibujar el widget, y Android no avisa al widget
  cuando cambias de fondo. Se actualiza en el siguiente refresco periódico y cada vez que abres la app.
- **Esquinas:** el radio de las tarjetas lo recorta el sistema (Android 12 o superior); en versiones
  anteriores se ven rectas. Las capturas de las pruebas (Robolectric) tampoco las muestran, así que
  allí solo se ve bien el redondeo del conjunto.
- **Aros y sombras:** Glance no admite bordes, así que se hacen con rectángulos redondeados anidados. Por eso
  los aros de Neón, Risograph y Pastel necesitan una tarjeta opaca debajo.
- La vista previa se compone fuera del hilo de la interfaz y espera 150 ms tras el último cambio, para que
  arrastrar un deslizador vaya fluido.
- Los widgets ya colocados no se animan: Glance no admite animaciones.

### Pruebas de esta fase

- `ThemeJsonTest`, `ContrastTest` y `WidgetThemeTest`: formato JSON, contraste de todos los temas y de acentos
  difíciles (amarillo sobre papel, negro sobre negro…), opacidad, radios, huecos de los aros, densidad,
  grano determinista.
- `AppearanceViewModelTest`: qué se guarda con cada ajuste, importación correcta y fallida, Material You sin color dinámico.
- `AppearanceScreenTest`: la pantalla con el widget real dentro; elegir tema, acento, color propio, importar,
  y que la vista previa se vuelve a componer al cambiar de tema y no deja pasar los toques.
- `ThemePreviewTest`: genera `app/build/previews/theme_*.png` con cada tema en S, M y L y las variantes finas.
