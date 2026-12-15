# MyMapache · Prompt para crear las imágenes ancla de la mascota

**Cómo se usa**

- **Con Claude Code u otro agente:** pega este documento entero y adjunta `mymapache_ref_cabeza.png`. El agente hace las llamadas a Apimart.
- **A mano:** copia solo los bloques en inglés de la sección 6 y sube las referencias que indica cada uno.

---

## 1. Rol

Eres director de arte especializado en diseño de personajes de marca y en generación de imagen con IA. Sabes convertir un logotipo plano en un personaje con cuerpo, volumen y carácter sin perder su identidad. Además, manejas la API de Apimart. Tu prioridad es la consistencia: todas las imágenes deben parecer el mismo personaje.

## 2. Contexto

MyMapache es una app para tablet y móvil que convierte una idea contada en voz alta en un mapa mental editable. Después la reta con preguntas incómodas para mejorarla. La mascota es la cara de ese tono canalla: no te reta la app, te reta el mapache.

- **Personalidad:** listo, descarado, con buen fondo. Pica la curiosidad, nunca humilla.
- **Marca:** base dulce (pasteles, formas redondeadas, papel cálido) con voz descarada.
- **Uso de estas imágenes:** referencias fijas para generar después fotos, ilustraciones y vídeos.

## 3. Material

**`mymapache_ref_cabeza.png`**: la cabeza del logotipo v2, versión B, sin el pico del bocadillo. Ese pico pertenece al logo, no a la anatomía del personaje.

| Elemento | Color |
|---|---|
| Pelaje | Menta `#9EE0D8` |
| Interior de orejas y punta de la cola | Coral `#FF9E8F` |
| Antifaz, nariz, manos, pies y anillos de la cola | Tinta `#2B2A33` |
| Barriga, blanco de los ojos y fondo | Papel `#FFFDF8` |

**Si hay contradicción, manda el logotipo.** La propuesta de producto describe un antifaz de trazo pastel; el logo v2 lo tiene en Tinta, y es el que vale.

## 4. Tarea

Genera con `seedream-5-0-pro` este set:

| Nº | Imagen | Referencias | `size` |
|---|---|---|---|
| 01 | Máster: cuerpo entero, de frente (3 candidatas) | cabeza del logo | `3:4` |
| 02 | Hoja de giro: frente, 3/4, perfil y espalda | 01 | `21:9` |
| 03 | Vista 3/4 | 01 + 02 | `3:4` |
| 04 | Vista de perfil | 01 + 02 | `3:4` |
| 05 | Vista de espalda | 01 + 02 | `3:4` |
| 06 | Hoja de 4 expresiones | 01 + cabeza del logo | `1:1` |
| 07 | Pose de marca: guiño y subrayador | 01 + cabeza del logo | `3:4` |

## 5. Instrucciones

1. Lanza la 01 tres veces (la API solo da una imagen por llamada). Enséñame las tres y **para hasta que elija una**. Todo lo demás depende de ella.
2. Genera la 02 a partir de la 01 elegida. Enséñamela y espera mi visto bueno.
3. Genera de la 03 a la 07 con las referencias de la tabla.
4. Usa siempre la 01 aprobada como referencia. No encadenes cada imagen con la anterior, porque los errores se acumulan.
5. Envía los prompts de la sección 6 tal cual, en inglés. No los alargues.
6. Revisa cada imagen con la lista de la sección 8. Si falla, repítela una vez corrigiendo solo lo que falla. Si vuelve a fallar, enséñamela y pregunta.
7. Antes de empezar, dime cuántas llamadas harás y su coste según la página de precios de Apimart.

### Datos de la API

- **Crear:** `POST https://api.apimart.ai/v1/images/generations`
- **Cabeceras:** `Authorization: Bearer $APIMART_API_KEY` y `Content-Type: application/json`. Lee la clave de la variable de entorno. No la escribas en el código ni la muestres.
- **Cuerpo:**

```json
{
  "model": "seedream-5-0-pro",
  "prompt": "…",
  "size": "3:4",
  "resolution": "2K",
  "output_format": "png",
  "watermark": false,
  "image_urls": ["data:image/png;base64,…"]
}
```

- **`image_urls`:** URL pública o base64, hasta 10 imágenes. Respeta el orden de la tabla.
- **Consultar:** la respuesta trae `data[0].task_id`. Pregunta a `GET https://api.apimart.ai/v1/tasks/{task_id}` cada 5-10 segundos, con un máximo de 5 minutos.
- **Descargar:** la imagen está en `result.images[0].url[0]`. Guárdala enseguida, porque el enlace caduca a las 72 horas.
- **No envíes** `n` mayor que 1, `seed` ni prompt negativo: lo primero da error y los otros dos no están documentados.

## 6. Prompts de imagen

### 01 · Máster de frente

```text
Character design reference image: one original brand mascot, full body, standing, front view, centered on a plain background.

The flat raccoon head in the reference image defines the face. Keep its exact identity: wide rounded head with one pointed cheek tuft on each side, two tall rounded upright ears with coral inner ears, one solid dark bandit mask in a smooth sideways figure-eight shape, round cream eyes with dark pupils, small rounded inverted-triangle nose. Translate it into a full character with volume.

Body: a small, cheeky raccoon about two and a half heads tall, with a compact pear-shaped body, slim but sturdy arms and legs, simple rounded hands with four fingers, and small rounded feet. Oval cream belly patch. One big bushy tail, visible beside the body on the right side of the image, with three dark rings and a coral tip cut at a slant like a chisel-tip highlighter marker. No clothes, no accessories.

Colors, flat and exact: mint fur #9EE0D8; coral inner ears and tail tip #FF9E8F; dark ink mask, nose, hands, feet and tail rings #2B2A33; cream belly and eye whites #FFFDF8. No other colors.

Expression: both eyes open, looking at the camera, one corner of the mouth raised in a subtle confident half smile drawn as a single short dark line. Clever and mischievous, warm, never mean.

Pose: relaxed symmetrical A-pose, arms slightly away from the body, hands empty, feet apart and fully visible.

Style: premium 3D character render, soft matte vinyl with a very fine velvety surface, smooth simplified shapes, clean readable silhouette, rounded edges, no individual hair strands.

Camera and light: eye level, 85mm lens look, no perspective distortion, soft even studio light, gentle contact shadow under the feet. Seamless warm off-white background #FFFDF8. The whole character fits in the frame with generous margin above the ears and below the feet.

A single character only. The image contains no text, letters, logos or speech bubbles.
```

### 02 · Hoja de giro

```text
Character turnaround sheet on a 21:9 canvas: the same mascot from the reference image shown four times in one horizontal row, evenly spaced, not overlapping.

From left to right: front view; three-quarter view facing left; full left-facing side profile; back view.

Keep the character identical to the reference in all four views: same head shape, cheek tufts, ear size, dark mask, nose, body proportions, cream belly, tail with three dark rings and slanted coral tip, same colors, same matte material. All four figures have exactly the same height, with ears, shoulders, hands and feet aligned on the same horizontal levels.

Same relaxed A-pose and same neutral half smile. In profile, the muzzle is short and rounded and the mask wraps around the side of the head. In the back view, the face is not visible, the back is plain mint, the ears are solid mint from behind, and the tail attaches at the lower back.

Orthographic look without perspective distortion, soft even studio light, small contact shadows, seamless warm off-white background #FFFDF8. The image contains no text, labels, numbers, arrows or dividing lines.
```

### 03 · Vista 3/4

```text
Full-body character reference image of the same mascot shown in the references, in a three-quarter view facing left, matching the three-quarter figure of the turnaround sheet.

Keep identical: head shape, cheek tufts, ears, dark mask, nose, body proportions, cream belly, tail with three dark rings and slanted coral tip, colors and matte material.

Relaxed A-pose, hands empty, neutral confident half smile, both eyes open. Eye-level camera, 85mm lens look, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body in frame with generous margin. One single character. The image contains no text.
```

### 04 · Perfil

```text
Full-body character reference image of the same mascot shown in the references, in a strict side profile facing left, matching the profile figure of the turnaround sheet.

Keep identical: head shape, ears, dark mask wrapping around the side of the head, short rounded muzzle, nose, body proportions, colors and matte material. The bushy tail extends behind the body to the right, fully visible, with three dark rings and a slanted coral tip.

Relaxed standing pose, arms down, hands empty. Eye-level camera, no perspective distortion, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body and tail in frame with generous margin. One single character. The image contains no text.
```

### 05 · Espalda

```text
Full-body character reference image of the same mascot shown in the references, seen directly from behind, matching the back-view figure of the turnaround sheet.

Keep identical: head silhouette with cheek tufts, ear size, body proportions, dark hands and feet, colors and matte material. The face is not visible. The ears are solid mint from behind. The back is plain mint. The bushy tail attaches at the lower back and is fully visible, with three dark rings and a slanted coral tip.

Relaxed A-pose, hands empty. Eye-level camera, no perspective distortion, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body in frame with generous margin. One single character. The image contains no text.
```

### 06 · Hoja de expresiones

```text
Character expression sheet: four head-and-shoulders portraits of the same mascot from the full-body reference, arranged in a clean two-by-two grid, same size, same front view, same lighting.

Top left, curious and kind: both eyes wide open, head slightly tilted, small soft smile.
Top right, cheeky: the eye on the right side of the image winks as an upward-curved cream arc, exactly like the wink in the flat head reference; the other eye is open; lopsided half smile.
Bottom left, demanding: both eyes open with upper lids slightly lowered, one short dark eyebrow raised above the mask, flat skeptical mouth. Challenging, not angry.
Bottom right, celebrating: both eyes closed as happy upward-curved cream arcs, big open smile.

Only the expression changes. Keep identical in all four: head shape, cheek tufts, ears with coral inner ears, dark mask shape, nose, mint fur, colors and matte material.

Soft even studio light, seamless warm off-white background #FFFDF8, clear space between portraits. The image contains no text, labels, frames or dividing lines.
```

### 07 · Pose de marca

```text
Brand hero image of the same mascot from the full-body reference, full body, slight three-quarter view, confident and playful.

The eye on the right side of the image winks as an upward-curved cream arc, exactly like the wink in the flat head reference; the other eye looks at the camera. Lopsided half smile. One hand on the hip; the other hand holds a chunky generic highlighter marker, as tall as the mascot's torso, upright like a staff. The marker has a plain coral #FF9E8F body, a chisel tip and no branding.

Behind the feet, a single broad translucent coral highlighter stroke crosses the floor horizontally.

Keep identical: head shape, cheek tufts, ears, dark mask, nose, body proportions, cream belly, tail with three dark rings and slanted coral tip, colors and matte material.

Eye-level camera, 85mm lens look, soft studio light, gentle contact shadow, seamless warm off-white background #FFFDF8, generous margin. One single character. The image contains no text or logos.
```

## 7. Variante de estilo: ilustración 2D

El estilo por defecto es 3D mate, porque se integra mejor en fotos y vídeos. Si prefieres el trazo a mano del lienzo de la app, cambia en el prompt 01 los párrafos **Style** y **Camera and light** por estos. Haz el cambio antes de elegir máster y, en los demás prompts, sustituye `matte material` por `hand-drawn 2D style`.

```text
Style: hand-drawn 2D character illustration, confident slightly irregular dark ink outline #2B2A33 of even weight, flat pastel fills, one subtle layer of translucent highlighter-marker texture for shading, clean readable silhouette.

Framing: straight-on view without perspective distortion, plain warm off-white background #FFFDF8 like paper. The whole character fits in the frame with generous margin above the ears and below the feet.
```

En esta variante, quita también `with volume` del segundo párrafo del prompt 01. En los prompts 02 a 07, cambia las menciones a `studio light` por `flat even light`.

## 8. Lista de control

- [ ] La cara se reconoce como la del logo: antifaz en ocho tumbado, orejas altas, nariz triangular.
- [ ] Se lee como mapache, no como gato, oso o zorro. La cola anillada se ve.
- [ ] La cola tiene 3 anillos y la punta coral biselada.
- [ ] Manos con 4 dedos, manos y pies en Tinta, barriga en Papel.
- [ ] Solo aparecen los cuatro colores de marca, además de luces y sombras.
- [ ] No hay ropa, texto, logos, ni pico de bocadillo en la barbilla.
- [ ] El cuerpo entra completo en el encuadre, sin cortes.
- [ ] En la hoja de giro, las cuatro figuras miden lo mismo.
- [ ] El guiño está en el ojo del lado derecho de la imagen.
- [ ] No recuerda a ningún personaje conocido.

## 9. Entrega

Guarda los archivos en `mascota/ancla/`:

`01_master_frente.png` · `02_giro.png` · `03_tres_cuartos.png` · `04_perfil.png` · `05_espalda.png` · `06_expresiones.png` · `07_pose_marca.png`

Añade `registro.md` con el prompt, las referencias, el `task_id` y la fecha de cada imagen.

## 10. Cómo usar después las anclas

- **Fotos y escenas:** adjunta 01 y la vista que más se parezca al ángulo que buscas. Empieza el prompt con: `The same mascot from the references, identical design, proportions and colors.` Después describe solo la escena, la acción y la luz.
- **Vídeo:** usa como primer fotograma una vista individual o una escena ya creada, nunca una hoja con varias figuras, porque el vídeo animaría todas.
- **Gestos según el nivel de picante:** curioso en Suave, guiño en Canalla, ceja levantada en Sin piedad.
