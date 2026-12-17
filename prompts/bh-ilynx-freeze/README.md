# BH iLYNX+ DL: salto congelado con órbita por 3 detalles (seedance-2.5)

El texto del prompt está en `prompt.txt`, en inglés porque el modelo lo sigue mejor. Los rótulos `@视频N` y `@图片N` son los que documenta APIMart: el número es la posición en `video_urls` y en `image_urls`, empezando en 1.

`request_draft.json` es la petición del borrador v2 (12 s) y `request_draft_v3.json` la del v3 (15 s). Ambas llevan las URL de las referencias subidas a APIMart, que caducan a los 3 días.

## Versiones

- **v2** (task_01MA1ETW2FZYKF9948P1QPRHTV, 1,27 $): el arranque, el congelado y los detalles salen fieles, pero llega a los detalles con cortes secos, con la bici sobre el fondo soleado de las fotos, y el final vuelve al despegue.
- **v3** (task_01MA1FCD8R6VVR03999WZSN5K2, 1,44 $). Resultado: detalles aún más nítidos y el final ya avanza hasta el aterrizaje, pero el modelo sigue montándolo con cortes y fondos de tierra en los primeros planos. Planteamiento: las fotos de detalle van recortadas (`c01`–`c03`) para quitar el fondo de tierra y sol. El prompt pide un solo vuelo de cámara sin cortes, con los primeros planos en el aire, sobre cielo gris y pinos, y con el aterrizaje al final. Dura 15 s. Se han quitado de las referencias las fotos de 3/4, amortiguador, plato y XTR para reducir el peso de los fondos soleados. En v3, `@图片1`–`@图片3` son los recortes, y `@图片10` y `@图片11` son el cockpit y la pipa.

- **v4, por planos** (`planos/`, unos 1,67 $): 3 fotogramas clave hechos con gemini-3-pro-image-preview (`k1`–`k3`, 0,02 $ cada uno) y 4 vuelos de seedance-2.5 en modo primer/último fotograma (4 s cada uno, unos 0,39 $). Se montan con `montar.sh` entre el despegue real (MAIN, de 23,5 s a 25 s) y el descongelado real (de 25 s a 27,4 s), con los vuelos acelerados ×1,8 y el audio del MAIN. Total: 12,9 s.
  - Encadenado: B (salto congelado → SPLIT PIVOT), C (SPLIT PIVOT → display), D (display → motor) y E (motor → salto congelado). El fotograma congelado es el del segundo 25 del MAIN (`i06`).
  - Limitación: el modo primer/último fotograma no admite imágenes de referencia, así que la fidelidad de los detalles depende de los fotogramas clave.
  - Para el final a 1080p, cada vuelo se pasa a 1080p con su `draft_task_id` y se vuelve a montar con `bash montar.sh MAIN.mp4 B.mp4 C.mp4 D.mp4 E.mp4 final.mp4 1920 1080`.

- **Final 1080p** (`outputs/BH-iLYNX+DL_congelado_final_1080p.mp4`, 12,9 s): los 4 vuelos pasados a 1080p con `draft_task_id` (task_01MA1GS13VA4E87WA5GKBZ7BMR, …GS1DVSH37MNEHQCHQTDV7, …GS1QZ8VSQMRCRK2BVRXRN, …GS22A43X5BEBEZFTM5YW0) a 2,16 $ cada uno (8,64 $). Textos pequeños imperfectos: el logo del display sale como "GL" en lugar de "dL", la letra pequeña de la pantalla no se lee y la placa del motor se lee casi como "N2S". "SPLIT PIVOT", "AVINOX" del display y el "0" están bien.

- **Final con textos corregidos** (`outputs/BH-iLYNX+DL_congelado_final_1080p_textos.mp4`): se hace con `planos/post_textos.py`, que sigue con flujo óptico el display (fotogramas 127–162) y la tapa del motor (186–214). Sobre ellos pega la pantalla real de la foto 38, el logo "iLYNX+ dL" del render Display_Pantalla.mp4 (borrando antes el "GL" falso) y la placa "M2S" de la foto 68, con color igualado y fundidos de 3 fotogramas. Necesita `opencv-python-headless`. Sin corregir: el "AVINOX" en relieve de la tapa del motor, que se ve poco.
  `python3 planos/post_textos.py final_1080p.mp4 salida.mp4 i02_display.jpg i03_motor_m2s.jpg disp4k.png`, donde `disp4k.png` es el fotograma del segundo 9,5 de Display_Pantalla.mp4.

- **v2 del final** (`outputs/BH-iLYNX+DL_congelado_final_1080p_v2.mp4`, 12,36 s): al alejarse del Split Pivot, la cámara dejaba ver el sillín sin rider (fotogramas 101–113). `planos/transicion_whip.py` los quita y oculta el salto con un barrido vertical de 4+4 fotogramas, con desenfoque direccional y un leve zoom, del 100 al 114. Desde el 114 el rider ya aparece montado. La música sigue sin cortes.
  `python3 planos/transicion_whip.py final_textos.mp4 final_v2.mp4 100 114 4 90`

## Referencias

### Vídeos (sin audio; en total, 10 s de los 30 s permitidos)

| Token | Archivo | Origen | Para qué |
|---|---|---|---|
| `@视频1` | `v1_main_salto.mp4` | BH-iLYNX+DL-MAIN, de 23,5 s a 27,5 s, a 1080p | rider, entorno, gradación y plano inicial |
| `@视频2` | `v2_ejemplo_congelado.mp4` | snapgram, de 6,5 s a 12,5 s, a 24 fps | solo el congelado y el movimiento de cámara |

### Imágenes

| Token | Archivo | Origen |
|---|---|---|
| `@图片1` | `i01_split_pivot` | foto BH-iLYNX+DL-85, "SPLIT PIVOT" |
| `@图片2` | `i02_display` | foto BH-iLYNX+DL-38, display |
| `@图片3` | `i03_motor_m2s` | foto BH-iLYNX+DL-68, motor M2S |
| `@图片4` | `i04_render_motor` | render 3D del motor en el cuadro |
| `@图片5` | `i05_render_display` | fotograma de Display_Pantalla.mp4 (segundo 6) |
| `@图片6` | `i06_main_congelado_25s` | fotograma del MAIN en el segundo 25, la pose congelada |
| `@图片7` | `i07_perfil` | foto del perfil completo |
| `@图片8` | `i08_render_bici_aire` | render 3D de la bici en el aire |
| `@图片9` | `i09_render_perfil` | fotograma de Animation_Hero2.mp4 |
| `@图片10`–`@图片15` | `i10`–`i15` | 3/4 delantera, cockpit, pipa BH, amortiguador, plato Helix R, transmisión XTR |

De las animaciones 3D he sacado fotogramas en lugar de usarlas como vídeo. Así el modelo copia la forma de las piezas sin arrastrar su fondo rojo de estudio ni sus movimientos de cámara. Además, la animación del motor lo muestra despiezado.

## Flujo

1. Borrador a 480p (`request_draft.json`, con `"draft": true`). Se consulta con `python3 apimart.py task <task_id> --wait`.
2. Si convence, pasarlo a 1080p sin reenviar nada más:

```bash
python3 apimart.py raw POST /videos/generations '{"model":"seedance-2.5","draft_task_id":"<task_id_del_borrador>","resolution":"1080p"}'
```

## Notas

- En el modo con referencias, APIMart pide evitar en el prompt las palabras edit, extend, continue, delete y replace. El prompt no las usa.
- Los tiempos (2,5 s, 4,5 s…) son una guía: el modelo no los cumple al fotograma. Si sale precipitado, sube `duration` a 15.
- El display está en la parte superior del cuadro, justo detrás de la pipa, no en el tubo diagonal. El prompt lo sitúa ahí.
- Si el texto "SPLIT PIVOT" sale deformado, prueba otras semillas (`"seed"`). Si no se arregla, se puede corregir en postproducción.
- Las URL de subida a APIMart (`/v1/uploads/images` y `/v1/uploads/videos`, con `retention_days=3`) son gratuitas en el tramo de 3 días.

## Making of para redes (vertical 9:16)

`making_of/making_of.py` monta un vídeo de 45 s a 1080x1920 y 30 fps que va del vídeo real al resultado final:

1. Gancho
2. Plano real y congelado en el segundo 25
3. Tres fotogramas clave hechos con gemini-3-pro-image
4. Cuatro vuelos encadenados con seedance-2.5. El tramo del sillín vacío del vuelo 2 se salta y se enseña después.
5. Montaje
6. Retoques: textos del display y del motor (antes/después) y el barrido que tapa el sillín vacío
7. Resultado final y cierre

Los borradores iniciales con fotos estáticas no aparecen. La música es la del MAIN desde el segundo 15, con whooshes sintetizados en los cambios de sección.

```bash
python3 making_of/making_of.py making_of/config.ejemplo.json outputs/making_of_BH-iLYNX_vertical.mp4
```

`config.ejemplo.json` lleva las rutas que se usaron en la sesión. Cámbialas por las tuyas.
