# Registro de vídeo · MyMapache

| Archivo | Modelo | Primer fotograma | Parámetros | task_id | Fecha (UTC) | Coste ($) |
|---|---|---|---|---|---|---|
| `07_pose_marca_veo.mp4` | `veo3.1-fast-official` | `07_primer_fotograma_9x16.png` (la 07 con el fondo alargado a 9:16 en local) | 8 s · 9:16 · 1080p · `generate_audio: true` | `task_01M9WA2EB160RQAM3TD4WF1CJ9` | 2026-12-15T07:36 | 0.768 |

Prompt: `07_video_prompt.txt`.

Revisión: el movimiento funciona (guiño, trazo en el suelo, vuelta a la pose), pero el personaje se sale de marca. Le salen ojos azules con iris y cejas, y el subrayador se convierte en un bolígrafo con capuchón negro, clip y una etiqueta con código de barras y pseudotexto.

| Archivo | Modelo | Fotogramas | Parámetros | task_id | Fecha (UTC) | Coste ($) |
|---|---|---|---|---|---|---|
| `07_seedance_borrador_480p.mp4` | `seedance-2.5` (`draft: true`) | `07_primer_fotograma_9x16.png` como primer y último fotograma | 8 s · `size: adaptive` (sale en 9:16) · 480p · con audio | `task_01M9WB6TJ3NJX8ZX27QQ9JA1A2` | 2026-12-15T07:45 | 0.7726 (77 260 tokens, 10 $ por millón) |

Prompt: `07_seedance_prompt.txt`.

Revisión: se mantiene en marca. Los ojos siguen cremas con pupila oscura, el subrayador sigue coral y liso, y la cola mantiene los 2 anillos. Hace un bucle: empieza y termina en la pose de la 07, con el guiño.
| `07_seedance_1080p.mp4` | `seedance-2.5` (`draft_task_id` del borrador) | los del borrador | 1080p · H.265 de 10 bits | `task_01M9WBEV0305YPM20QF2MTR02P` | 2026-12-15T08:00 | 4.2991 (390 825 tokens, 11 $ por millón) |
| `07_seedance_1080p_h264.mp4` | conversión local con ffmpeg | — | H.264 · 8 bits · CRF 16, para que se reproduzca en cualquier sitio | — | 2026-12-15 | 0 |

Revisión del render en 1080p: idéntico al borrador y en marca.
