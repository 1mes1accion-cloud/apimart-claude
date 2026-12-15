# Registro de generación · anclas de MyMapache

Modelo: `seedream-5-0-pro` · `resolution: 2K` · `output_format: png` · `watermark: false`.
`01_master_frente.png` es la candidata 2 (`candidatas/01_master_c2.png`), elegida por el usuario. Los prompts `04b`, `05b` y `07b` son los originales con un único cambio en la frase de la cola. `07_retoque` es una edición del intento 2 de la 07 para dejar la cola con 2 anillos, a petición del usuario.
Las rutas de referencia son relativas a la raíz del repositorio y van en el orden en que se enviaron.

| Archivo | Prompt | Referencias | size | task_id | Fecha (UTC) | Coste ($) | Nota |
|---|---|---|---|---|---|---|---|
| `mascota/ancla/candidatas/01_master_c2.png` | 01 | `mascota/ref/mymapache_ref_cabeza.png` | 3:4 | `task_01M9W7T7JKAY1GHDREQM5E5NK8` | 2026-12-15T06:57:40+00:00 | 0.072 | candidata 2 |
| `mascota/ancla/candidatas/01_master_c3.png` | 01 | `mascota/ref/mymapache_ref_cabeza.png` | 3:4 | `task_01M9W7T7PV9W7KA6GJE6XD2BGJ` | 2026-12-15T06:57:47+00:00 | 0.072 | candidata 3 |
| `mascota/ancla/candidatas/01_master_c1.png` | 01 | `mascota/ref/mymapache_ref_cabeza.png` | 3:4 | `task_01M9W7T7DYQYG4CF8C9A8FW6R1` | 2026-12-15T06:57:59+00:00 | 0.072 | candidata 1 |
| `mascota/ancla/02_giro.png` | 02 | `mascota/ancla/01_master_frente.png` | 21:9 | `task_01M9W879NGBPJKF0R7JHB5XDE7` | 2026-12-15T07:04:49+00:00 | 0.072 | intento 1 |
| `mascota/ancla/03_tres_cuartos.png` | 03 | `mascota/ancla/01_master_frente.png`<br>`mascota/ancla/02_giro.png` | 3:4 | `task_01M9W8FENQ5ST8WXW1WD7VYR4Y` | 2026-12-15T07:09:28+00:00 | 0.0744 | intento 1 |
| `mascota/ancla/descartes/04_perfil_intento1.png` | 04 | `mascota/ancla/01_master_frente.png`<br>`mascota/ancla/02_giro.png` | 3:4 | `task_01M9W8FEC2YZBH9GHH9S22Q3J6` | 2026-12-15T07:09:28+00:00 | 0.0744 | intento 1 |
| `mascota/ancla/04_perfil.png` | 04b | `mascota/ancla/01_master_frente.png`<br>`mascota/ancla/02_giro.png` | 3:4 | `task_01M9W8KD0E7YZETHJQ8SFPTSBG` | 2026-12-15T07:11:44+00:00 | 0.0744 | intento 2: cola con 2 anillos en el 1 |
| `mascota/ancla/descartes/05_espalda_intento1.png` | 05 | `mascota/ancla/01_master_frente.png`<br>`mascota/ancla/02_giro.png` | 3:4 | `task_01M9W8FEJR6ANSA50CHHFRCJKB` | 2026-12-15T07:09:15+00:00 | 0.0744 | intento 1 |
| `mascota/ancla/05_espalda.png` | 05b | `mascota/ancla/01_master_frente.png`<br>`mascota/ancla/02_giro.png` | 3:4 | `task_01M9W8KDVK10ARTAEVC1JHXF8X` | 2026-12-15T07:11:38+00:00 | 0.0744 | intento 2: cola con 2 anillos en el 1 |
| `mascota/ancla/06_expresiones.png` | 06 | `mascota/ancla/01_master_frente.png`<br>`mascota/ref/mymapache_ref_cabeza.png` | 1:1 | `task_01M9W8FDTS54KKM2197YPMRQ9J` | 2026-12-15T07:09:40+00:00 | 0.0744 | intento 1 |
| `mascota/ancla/descartes/07_pose_marca_intento1.png` | 07 | `mascota/ancla/01_master_frente.png`<br>`mascota/ref/mymapache_ref_cabeza.png` | 3:4 | `task_01M9W8FDSDR8VS9JFZ6NKREJXC` | 2026-12-15T07:09:21+00:00 | 0.0744 | intento 1 |
| `mascota/ancla/descartes/07_pose_marca_intento2.png` | 07b | `mascota/ancla/01_master_frente.png`<br>`mascota/ref/mymapache_ref_cabeza.png` | 3:4 | `task_01M9W8KCCC725A51784QQJEYCG` | 2026-12-15T07:11:37+00:00 | 0.0744 | intento 2: cola con 2 anillos y punta redonda en el 1 |
| `mascota/ancla/07_pose_marca.png` | 07_retoque | `mascota/ancla/descartes/07_pose_marca_intento2.png` | 3:4 | `task_01M9W8ZMSDG6RKVE6CH4DVDPGC` | 2026-12-15T07:18:13+00:00 | 0.072 | retoque del intento 2: cola con 2 anillos (petición del usuario) |

**Total: 13 llamadas, 0.9552 $.**

## Prompts enviados

### 01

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

### 02

```text
Character turnaround sheet on a 21:9 canvas: the same mascot from the reference image shown four times in one horizontal row, evenly spaced, not overlapping.

From left to right: front view; three-quarter view facing left; full left-facing side profile; back view.

Keep the character identical to the reference in all four views: same head shape, cheek tufts, ear size, dark mask, nose, body proportions, cream belly, tail with three dark rings and slanted coral tip, same colors, same matte material. All four figures have exactly the same height, with ears, shoulders, hands and feet aligned on the same horizontal levels.

Same relaxed A-pose and same neutral half smile. In profile, the muzzle is short and rounded and the mask wraps around the side of the head. In the back view, the face is not visible, the back is plain mint, the ears are solid mint from behind, and the tail attaches at the lower back.

Orthographic look without perspective distortion, soft even studio light, small contact shadows, seamless warm off-white background #FFFDF8. The image contains no text, labels, numbers, arrows or dividing lines.
```

### 03

```text
Full-body character reference image of the same mascot shown in the references, in a three-quarter view facing left, matching the three-quarter figure of the turnaround sheet.

Keep identical: head shape, cheek tufts, ears, dark mask, nose, body proportions, cream belly, tail with three dark rings and slanted coral tip, colors and matte material.

Relaxed A-pose, hands empty, neutral confident half smile, both eyes open. Eye-level camera, 85mm lens look, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body in frame with generous margin. One single character. The image contains no text.
```

### 04

```text
Full-body character reference image of the same mascot shown in the references, in a strict side profile facing left, matching the profile figure of the turnaround sheet.

Keep identical: head shape, ears, dark mask wrapping around the side of the head, short rounded muzzle, nose, body proportions, colors and matte material. The bushy tail extends behind the body to the right, fully visible, with three dark rings and a slanted coral tip.

Relaxed standing pose, arms down, hands empty. Eye-level camera, no perspective distortion, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body and tail in frame with generous margin. One single character. The image contains no text.
```

### 04b

```text
Full-body character reference image of the same mascot shown in the references, in a strict side profile facing left, matching the profile figure of the turnaround sheet.

Keep identical: head shape, ears, dark mask wrapping around the side of the head, short rounded muzzle, nose, body proportions, colors and matte material. The bushy tail extends behind the body to the right, fully visible, with exactly three dark rings and a slanted chisel-cut coral tip.

Relaxed standing pose, arms down, hands empty. Eye-level camera, no perspective distortion, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body and tail in frame with generous margin. One single character. The image contains no text.
```

### 05

```text
Full-body character reference image of the same mascot shown in the references, seen directly from behind, matching the back-view figure of the turnaround sheet.

Keep identical: head silhouette with cheek tufts, ear size, body proportions, dark hands and feet, colors and matte material. The face is not visible. The ears are solid mint from behind. The back is plain mint. The bushy tail attaches at the lower back and is fully visible, with three dark rings and a slanted coral tip.

Relaxed A-pose, hands empty. Eye-level camera, no perspective distortion, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body in frame with generous margin. One single character. The image contains no text.
```

### 05b

```text
Full-body character reference image of the same mascot shown in the references, seen directly from behind, matching the back-view figure of the turnaround sheet.

Keep identical: head silhouette with cheek tufts, ear size, body proportions, dark hands and feet, colors and matte material. The face is not visible. The ears are solid mint from behind. The back is plain mint. The bushy tail attaches at the lower back and is fully visible, with exactly three dark rings and a slanted chisel-cut coral tip.

Relaxed A-pose, hands empty. Eye-level camera, no perspective distortion, soft even studio light, gentle contact shadow, seamless warm off-white background #FFFDF8. Whole body in frame with generous margin. One single character. The image contains no text.
```

### 06

```text
Character expression sheet: four head-and-shoulders portraits of the same mascot from the full-body reference, arranged in a clean two-by-two grid, same size, same front view, same lighting.

Top left, curious and kind: both eyes wide open, head slightly tilted, small soft smile.
Top right, cheeky: the eye on the right side of the image winks as an upward-curved cream arc, exactly like the wink in the flat head reference; the other eye is open; lopsided half smile.
Bottom left, demanding: both eyes open with upper lids slightly lowered, one short dark eyebrow raised above the mask, flat skeptical mouth. Challenging, not angry.
Bottom right, celebrating: both eyes closed as happy upward-curved cream arcs, big open smile.

Only the expression changes. Keep identical in all four: head shape, cheek tufts, ears with coral inner ears, dark mask shape, nose, mint fur, colors and matte material.

Soft even studio light, seamless warm off-white background #FFFDF8, clear space between portraits. The image contains no text, labels, frames or dividing lines.
```

### 07

```text
Brand hero image of the same mascot from the full-body reference, full body, slight three-quarter view, confident and playful.

The eye on the right side of the image winks as an upward-curved cream arc, exactly like the wink in the flat head reference; the other eye looks at the camera. Lopsided half smile. One hand on the hip; the other hand holds a chunky generic highlighter marker, as tall as the mascot's torso, upright like a staff. The marker has a plain coral #FF9E8F body, a chisel tip and no branding.

Behind the feet, a single broad translucent coral highlighter stroke crosses the floor horizontally.

Keep identical: head shape, cheek tufts, ears, dark mask, nose, body proportions, cream belly, tail with three dark rings and slanted coral tip, colors and matte material.

Eye-level camera, 85mm lens look, soft studio light, gentle contact shadow, seamless warm off-white background #FFFDF8, generous margin. One single character. The image contains no text or logos.
```

### 07_retoque

```text
Edit the reference image: change only the tail so it has exactly two dark #2B2A33 rings instead of three, with mint fur between them, and the same slanted chisel-cut coral tip. Keep everything else identical: character, pose, wink, highlighter marker, floor stroke, colors, material, lighting, framing and background.
```

### 07b

```text
Brand hero image of the same mascot from the full-body reference, full body, slight three-quarter view, confident and playful.

The eye on the right side of the image winks as an upward-curved cream arc, exactly like the wink in the flat head reference; the other eye looks at the camera. Lopsided half smile. One hand on the hip; the other hand holds a chunky generic highlighter marker, as tall as the mascot's torso, upright like a staff. The marker has a plain coral #FF9E8F body, a chisel tip and no branding.

Behind the feet, a single broad translucent coral highlighter stroke crosses the floor horizontally.

Keep identical: head shape, cheek tufts, ears, dark mask, nose, body proportions, cream belly, tail with exactly three dark rings and slanted chisel-cut coral tip, colors and matte material.

Eye-level camera, 85mm lens look, soft studio light, gentle contact shadow, seamless warm off-white background #FFFDF8, generous margin. One single character. The image contains no text or logos.
```
