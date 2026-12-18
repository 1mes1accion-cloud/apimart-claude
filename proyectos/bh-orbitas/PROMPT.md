# Órbitas 180º de bicis BH con seedance-2.5

Vídeo vertical 9:16 para redes: **7 bicis, 7 localizaciones y una órbita de 180º por bici**, con speed ramping dentro de cada órbita. La transición entre bicis se hace en el punto más rápido de cada órbita. La apertura con foto y speed ramping se descartó el 18‑dic (`"omitir": true` en `bicis.json`); su plantilla se conserva por si se recupera.

**Norma de costes:** antes de lanzar cualquier vídeo se indica el coste y se espera confirmación. Todas las pruebas, a 480p.

| # | id | Bici | Localización |
|---|---|---|---|
| 1 | `ilynx-dl` | iLynx+ DL, roja | Sendero mediterráneo de arena |
| 2 | `ilynx-nx` | iLynx+ NX, negra | Tierra roja y aulagas |
| 3 | `irs1` | iRS1 | Carretera de montaña entre pinos |
| 4 | `ultralight` | Ultralight | Puerto de montaña, cielo azul |
| 5 | `lynx-sls` | Lynx SLS | Cantera de roca gris |
| 6 | `gravel-x-at` | Gravel X AT | Túnel verde de bosque |
| 7 | `atom-nx` | Atom+ NX | Callejón empedrado, hojas de otoño |

**Logos flotantes:** se ponen en el montaje, no en la generación. Así se ven exactos y se pueden animar.

## 1. Cómo está planteado

| Decisión | Por qué |
|---|---|
| **Un clip por bici**, todos con el mismo prompt maestro | Escala a 7 o más bicis, cada clip se repite sin tocar los demás y todos los cortes encajan. |
| **Órbita siempre igual**: de frente → perfil del lado de la transmisión → por detrás, en sentido horario visto desde arriba | Todas las fotos muestran el lado de la transmisión. Con este recorrido el modelo nunca tiene que inventar el lado contrario. El frente y la trasera son siluetas estrechas y centradas, así que el final de un clip encaja con el principio del siguiente. |
| **Cámara a velocidad constante en la generación** y **speed ramping en el montaje** | Los modelos de vídeo hacen mal las rampas. Con material uniforme la curva rápido‑lento‑rápido se aplica con precisión, igual que la "speed curve" del vídeo de referencia. |
| **Varias fotos de la misma bici como referencia** (`image_urls`) y no como primer fotograma | La órbita empieza de frente y no hay foto frontal. Con 5 o 6 fotos el modelo conserva el diseño, los logos y los componentes. |
| **Borrador a 480p → final a 1080p** (`draft` → `draft_task_id`) | Se revisa a 0,096 $/s y solo se paga 1080p (0,53 $/s) por los clips aprobados. El final conserva la misma toma. |

## 2. Prompt maestro de la órbita

Va en inglés porque el modelo entiende mejor la terminología de cámara. Las referencias se escriben `@图片N` / `@视频1`, como pide APIMart, y su número sigue el orden de los arrays. Plantilla: `plantillas/orbita.txt`. Los campos `{...}` salen de `bicis.json`.

| Bloque | Función |
|---|---|
| **ROLE** | Fija el nivel de producción: director de fotografía de anuncio premium. |
| **CONTEXT** | Explica que el clip es un segmento entre muchos, que se encadenan y que las rampas llegan después. Así el modelo no improvisa cortes ni cámara lenta. |
| **MATERIAL** | Declara las fotos como verdad absoluta de la bici y la localización. Opcional: el vídeo solo como referencia de movimiento de cámara. |
| **SUBJECT** | Ficha visual de la bici: color, logos, horquilla, amortiguador, transmisión, ruedas. |
| **LOCATION** | La localización que se ve en las fotos de esa bici. |
| **TASK – CAMERA MOVE** | La órbita fotograma a fotograma: inicio, mitad (plano héroe) y final, con altura, distancia, óptica y parallax. |
| **STYLE** | Luz de esa localización, nitidez y grano. |
| **CONSTRAINTS** | La bici no cambia ni se mueve. Sin personas, textos, cortes, zoom ni cámara lenta. |

### Ejemplo completo: iLynx+ DL (`python3 orbitas.py prompt ilynx-dl`)

```text
[ROLE]
You are a world-class commercial cinematographer and gimbal operator shooting a premium launch film for a high-end electric mountain bike brand.

[CONTEXT]
This clip is ONE segment of a vertical 9:16 social-media film made of many separate clips: one bike and one location per clip. Every clip uses exactly the same camera move, so the edit can chain them with seamless orbital transitions: the end of each clip flows into the start of the next one. Speed ramps are added later in the edit, so the camera must move at a smooth, constant speed, in one single take with no cuts.

[MATERIAL]
@图片1, @图片2, @图片3, @图片4, @图片5, @图片6 are photos of the same real bike, the BH iLynx+ DL. They are the ground truth for the bike's design, proportions, colours, logos and components, and for the location and light.

[SUBJECT]
A full-suspension carbon electric mountain bike: glossy candy-red carbon frame with a large white 'BH' logo on the down tube, motor and battery integrated in the down tube, gold Fox Factory fork with black lowers, gold Fox rear shock, gold dropper seatpost with a black saddle, Shimano 12-speed drivetrain with a large silver cassette, black DT Swiss wheels and black Maxxis tyres with white lettering. The bike stands still and upright on its own in the middle of the trail, alone, with no rider.

[LOCATION]
A dry Mediterranean mountain-bike trail: pale sandy dirt track that rises into a smooth berm behind the bike, low green scrub, holm oaks and pine trees on both sides, a grey stormy sky.

[TASK - CAMERA MOVE]
One single continuous shot of 5 seconds: a 180-degree orbit around the bike at constant speed, clockwise seen from above, with the bike always perfectly centred and filling about 60% of the frame height.
- Start (0 s): camera directly in front of the bike, head-on to the front wheel and handlebar.
- Middle (2.5 s): camera exactly at the drive side (chain side): clean side profile with the front wheel on the right of the frame. This is the hero frame, like @图片1.
- End (5 s): camera directly behind the bike, head-on to the rear wheel.
Camera at wheel-hub height (about 50 cm), slight low angle, constant distance of about 2 metres, ultra-wide 16 mm lens with mild barrel distortion, gimbal-smooth. Strong parallax: the background sweeps continuously across the frame behind the bike.

[STYLE]
Photorealistic premium bike commercial. Soft overcast daylight under a grey stormy sky, no hard shadows. Crisp detail on the carbon frame and components, colour grade matching the photos, light film grain, motion blur only on the background.

[CONSTRAINTS]
The bike stays identical to the photos in every frame and never moves, rotates, floats or deforms; logos and lettering stay exactly as in the photos. No people, no rider, no other bikes, no animals, no text, no subtitles, no watermark, no added logos, no cuts, no zoom, no camera shake, no slow motion, no time-lapse.
```

La **iLynx+ NX** usa el mismo texto. Solo cambian SUBJECT, LOCATION y la luz de STYLE (`bicis.json`):

- **SUBJECT:** cuadro de carbono negro brillante con logo «BH» cobre‑dorado, triángulo trasero gris plata, horquilla Fox Factory con barras doradas, amortiguador Fox Float X, neumáticos Maxxis Minion.
- **LOCATION:** sendero de tierra roja sobre un pequeño montículo, aulagas amarillas en flor y un valle de prados verdes desenfocado al fondo.
- **Luz:** luz cálida de última hora de la tarde.

### Variante con vídeo de referencia de cámara

Con `--ref-video` se añade `video_urls` con una sola órbita continua sacada del vídeo de referencia (segundos 8,33‑9,70, ralentizada ×2 y sin cortes). También se añade esta línea a MATERIAL:

```text
@视频1 is a CAMERA-MOVEMENT reference only: copy its low, wide-angle orbit around the subject and nothing else; ignore its person, clothes, street and buildings.
```

Cómo volver a crear la referencia si se pierde `outputs/`:

```bash
ffmpeg -ss 8.33 -to 9.70 -i snapgram.io_i9hmty2x8a3y.mp4 -an -vf "setpts=2*PTS,minterpolate=fps=30:mi_mode=mci" -c:v libx264 -crf 18 -pix_fmt yuv420p outputs/bh-orbitas/ref/orbita_ref.mp4
```

## 3. Prompt de la apertura (foto → speed ramping)

La foto entra como `first_frame`. La API exige entonces `size: "adaptive"`, y el montaje recorta a 9:16. El clip se queda quieto 0,8 s, hace un push‑in FPV rápido hacia el logo y termina con un barrido rápido a la izquierda, que corta directamente con la primera órbita. Plantilla: `plantillas/apertura.txt`. En el montaje la foto real se congela antes (`congelado: 0.6` s), así el arranque es nítido. La curva de la apertura, `4× → 0,8× (sobre el logo BH) → 2× → 4×`, pasa rápido por la parte quieta, frena en el logo y sale disparada hacia la primera órbita.

## 4. Material por bici (checklist para añadir las 5 restantes)

1. Crea `fotos/<id>/` con 4‑6 fotos **del lado de la transmisión** y en la misma localización:
   - perfil completo vertical (será `@图片1`, el plano héroe);
   - tres cuartos delantero;
   - perfil ancho, con mucha localización;
   - detalle trasero (cassette y amortiguador);
   - detalle delantero (horquilla y rueda).
2. Añade una entrada en `bicis.json` con `id`, `nombre`, `fotos` (la primera es la de perfil), `descripcion`, `localizacion` y `luz`. Describe solo lo que se ve en las fotos.
3. `python3 orbitas.py prompt <id>` para revisar el texto, sin gastar nada.

Límites de la API: hasta 30 imágenes, lado entre 300 y 6000 px y proporción entre 0,4 y 2,5.

## 5. Cuerpo de la petición (lo construye `orbitas.py`)

```json
{
  "model": "seedance-2.5",
  "prompt": "<prompt maestro relleno>",
  "duration": 5,
  "size": "9:16",
  "image_urls": ["<perfil>", "<3/4>", "<perfil ancho>", "<detalle trasero>", "<detalle delantero>"],
  "generate_audio": false,
  "omni_reference_task_type": "reference",
  "draft": true,
  "resolution": "480p"
}
```

El final de un borrador aprobado:

```json
{ "model": "seedance-2.5", "draft_task_id": "<task_id del borrador>", "resolution": "1080p", "watermark": false }
```

## 6. Montaje y speed ramping

`orbitas.py montar` hace lo siguiente con cada clip:

1. Interpola a 60 fps (`minterpolate`) para que la parte lenta no salga a saltos.
2. Aplica la curva de velocidad `curva_orbita` como pares `[fracción del clip, velocidad]`. Por defecto `6× → 2× → 0,8× (perfil) → 2× → 6×`: unos 5 s generados pasan a ~2,4 s.
3. Añade motion blur en los tramos rápidos (`tmix`). Los tramos lentos quedan nítidos.
4. Recorta a 1080×1920 (540×960 en borrador) y une los clips en corte seco, en el punto de máxima velocidad, como en la referencia.

Ajustes por bici en `bicis.json`:
- `centro`: si el plano de perfil cae antes o después de la mitad del clip, por ejemplo `0.45`, la parte lenta se desplaza a ese punto.
- `curva`: una curva propia de esa bici.
- `duracion`: segundos de generación, de 4 a 30.

Orden personalizado: `python3 orbitas.py montar --orden apertura ilynx-nx ilynx-dl`.

### Logos inflados en 3D y cierre de marca (`logos.py` + `render_logo.py`)

Los logos se ponen en el montaje, no en la generación: el prompt prohíbe textos añadidos, así el modelo no los deforma. Los archivos están en `logos/` (fuera de git, como las fotos).

- **Volumen inflado**: la silueta del logo se convierte en una malla 3D cerrada que se abomba como un globo. La altura es `sqrt(2u)`, con `∇²u = -1` dentro de la silueta: un trazo fino queda como un tubo redondo y las zonas anchas como una almohada.
- **Render realista** con Blender (Cycles): plástico lacado con capa de barniz (blanco o negro), tres luces de área y desenfoque de movimiento. Los reflejos salen de un mapa de entorno hecho con el propio fotograma de la escena.
- **Sin giro propio**: el logo es un objeto fijo en la escena, alineado con la bici, y la cámara lo rodea en la misma órbita que a ella. Al principio se ve de canto (vista frontal de la bici), de cara en el perfil y otra vez de canto en la trasera. `orbita` da el ángulo de cámara real del clip en cada fracción (0° = frente, 90° = perfil, 180° = trasera). Pasa por la misma rampa, así que va deprisa en los extremos y despacio en el perfil.
- **Posición** (`logo` de cada bici en `bicis.json`): `lugar` arriba o abajo, `y` = centro vertical como fracción del alto, `ancho` y `alto_max` = tamaño máximo. Se colocan en la franja libre por encima o por debajo de la bici, con aire a los dos lados. La cámara está a la altura del buje, así que ve los logos de arriba un poco desde abajo y los de abajo un poco desde arriba.
- **Color**: con `"color": "auto"` se mide el fondo de la caja del logo en 5 fotogramas. Se elige blanco o negro, el que conserve más contraste (WCAG) en el peor de ellos. `"blanco"` o `"negro"` lo fija a mano.
- **`engordar`**: ensancha los trazos finos con bordes redondos (radio en fracción del ancho del logo, p. ej. `0.005`). Así el volumen inflado se nota también en logos de línea fina (iLynx+ DL, Gravel X AT…); con `0` se respeta el grosor original.
- **Negro lacado**: el logo negro usa poco mapa de entorno. Si no, el barniz refleja el cielo y parece plata.
- **`en_linea`**: pone en una sola línea un logo apilado; el bloque de abajo pasa a la derecha. Se usa con Atom+ NX, porque sobre la bici no hay altura libre para la versión apilada.
- **Aparición**: fundido corto al entrar y al salir de cada órbita, para que los cortes secos queden limpios. Entre medias flota con un vaivén muy suave.
- **Cierre** (`comun.cierre`): tras la última órbita hay un corte a negro de 0,35 s. Después aparece el logo BH blanco inflado, mientras la cámara termina de rodearlo (de 62° a 90°, frenando), y queda flotando hasta los 3,2 s.
- `python3 orbitas.py montar --sin-logos` monta sin logos ni cierre.
- **Requisitos**: un Python 3.13 con `bpy` y `scipy`. Por ejemplo:

```bash
python3 -m venv --system-site-packages ~/blender-venv && ~/blender-venv/bin/pip install bpy scipy
```

```bash
BH_BLENDER_PY=~/blender-venv/bin/python python3 orbitas.py montar
```

  El render tarda unos 0,5 s por fotograma en borrador (48 muestras) y más en final (128 muestras, 1080p).

## 7. Costes (precio de tu cuenta, consultado en `/v1/pricing/model`)

| seedance-2.5 | 480p (borrador) | 720p | 1080p | 4k |
|---|---|---|---|---|
| Por segundo | 0,096 $ | 0,216 $ | 0,535 $ | 0,861 $ |
| Clip de órbita de 5 s | 0,48 $ | 1,08 $ | 2,67 $ | 4,30 $ |
| 7 clips | 3,4 $ | 7,6 $ | 18,7 $ | 30,1 $ |

La referencia de vídeo se cobra aparte, por sus segundos (2,4 s): un 8 % más por clip que la usa.

`muse-video-ext` (consultado el 18‑dic‑2026) solo admite `720p` o `auto` y cuesta 0,012 $/s (0,06 $ por clip de 5 s). No sube de calidad respecto a seedance 1080p/4k. Además no parte de los borradores (`draft_task_id` es de seedance), así que habría que generar las órbitas de nuevo.

## 8. Resultado de la primera prueba (borradores 480p, 17‑dic‑2026)

- **iLynx+ DL**, **iLynx+ NX** y **apertura**: las órbitas cumplen el recorrido frente → perfil → trasera. La bici conserva el color, los logos, la horquilla y el amortiguador, sin personas ni textos. Cada clip tardó ~1,5 min y costó 0,48 $ (0,39 $ la apertura).
- **Con o sin vídeo de referencia**: las dos versiones funcionan. Con la referencia (`ilynx-dl+ref`) la cámara va más baja y con más gran angular, más parecida al vídeo de ejemplo. Sin ella el recorrido es más limpio y uniforme. Para usar la referencia en todas las bicis, pon `"usar_video_ref": true` en `bicis.json`.
- Montajes de prueba: `outputs/bh-orbitas/bh_orbitas_borrador.mp4` y `outputs/bh-orbitas/bh_orbitas_borrador_conref.mp4`.
