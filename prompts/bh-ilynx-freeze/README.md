# BH iLYNX+ DL: salto congelado con órbita por 3 detalles (seedance-2.5)

El texto del prompt está en `prompt.txt`, en inglés porque el modelo lo sigue mejor. Los rótulos `@视频1` y `@图片N` son los que documenta APIMart: el número es la posición en `video_urls` y en `image_urls`, empezando en 1.

## Orden de las referencias (importa)

| Token | Foto que va en esa posición | Contenido |
|---|---|---|
| `@视频1` | el vídeo de referencia del rider | rider, ropa, entorno, look |
| `@图片1` | BH-iLYNX+DL-85 | chainstay izquierdo "SPLIT PIVOT" |
| `@图片2` | BH-iLYNX+DL-38 | display Avinox |
| `@图片3` | BH-iLYNX+DL-68 | motor Avinox M2S |
| `@图片4` | perfil lateral completo | bici entera |
| `@图片5` | vista 3/4 delantera | bici entera |
| `@图片6` | mitad delantera (horquilla Fox, rueda) | |
| `@图片7` | mitad trasera (XTR, tija) | |
| `@图片8` | cockpit visto desde arriba | manillar Race Face, display |
| `@图片9` | pipa de dirección con logo BH | |
| `@图片10` | amortiguador Fox, plano lateral | |
| `@图片11` | bieleta y amortiguador, plano cercano | |
| `@图片12` | plato y biela e*thirteen Helix R | |
| `@图片13` | transmisión trasera XTR, "e/nduro geometry" | |

La foto repetida del motor y las de sillín y tija se quedan fuera: no aportan nada a los tres detalles y diluyen el ancla.

## Petición

Las referencias tienen que ser URL públicas o ID `asset://` de APIMart. Las rutas locales no sirven.

```json
{
  "model": "seedance-2.5",
  "prompt": "<contenido de prompt.txt>",
  "size": "16:9",
  "resolution": "1080p",
  "duration": 12,
  "generate_audio": true,
  "video_urls": ["URL_VIDEO_RIDER"],
  "image_urls": ["URL_85", "URL_38", "URL_68", "URL_PERFIL", "URL_3_4", "URL_DELANTERA", "URL_TRASERA", "URL_COCKPIT", "URL_PIPA", "URL_AMORT", "URL_BIELETA", "URL_PLATO", "URL_XTR"]
}
```

Con el script:

```bash
python3 apimart.py video "$(cat prompts/bh-ilynx-freeze/prompt.txt)" --model seedance-2.5 --aspect-ratio 16:9 --duration 12 --no-wait --extra '{"resolution":"1080p","generate_audio":true,"video_urls":["URL_VIDEO_RIDER"],"image_urls":["URL_85","URL_38","URL_68","URL_PERFIL","URL_3_4","URL_DELANTERA","URL_TRASERA","URL_COCKPIT","URL_PIPA","URL_AMORT","URL_BIELETA","URL_PLATO","URL_XTR"]}'
```

Y después `python3 apimart.py task <task_id> --wait`.

## Notas

- Prueba barata primero: añade `"draft": true` y `"resolution": "480p"`. Si el borrador convence, se pasa a 1080p con `{"model": "seedance-2.5", "draft_task_id": "<id>"}`, sin reenviar el prompt ni las referencias.
- En el modo con referencias, APIMart pide evitar en el prompt las palabras edit, extend, continue, delete y replace. El prompt no las usa.
- Los tiempos (3 s, 5 s…) son una guía: el modelo no los cumple al fotograma. Con 12 s quedan unos 2 s por detalle. Si salen precipitados, sube `duration` a 15.
- El display está en la parte superior del cuadro, justo detrás de la pipa (fotos 38 y cockpit), no en el tubo diagonal. El prompt lo sitúa ahí para que la cámara lo encuentre.
- Si el texto "SPLIT PIVOT" sale deformado, prueba otras semillas (`"seed"`). Si no se arregla, se puede corregir en postproducción.
