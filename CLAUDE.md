# APIMart desde Claude Code

Cuando el usuario pida generar contenido con APIMart (imágenes, vídeo o texto), usa `apimart.py`, que está en esta carpeta.

- Clave: en la nube el proxy inyecta la clave guardada para `api.apimart.ai`. En local se lee de `APIMART_API_KEY`. Nunca escribas la clave en archivos ni en comandos.
- Los resultados se descargan de `getapib.org` a `outputs/`. Las URL caducan en unos días.
- Ver los modelos (hay más de 250): `python3 apimart.py models`

## Comandos
- Texto: `python3 apimart.py chat "prompt" --model gpt-5-mini`
- Imagen: `python3 apimart.py image "prompt" --model gpt-image-2 --size 1:1`
- Vídeo: `python3 apimart.py video "prompt" --model veo3.1-fast-official --aspect-ratio 16:9 --no-wait`
- Tareas asíncronas: `python3 apimart.py task <task_id> --wait` (consulta el estado y descarga el resultado)
- Subir archivos locales (para usarlos como referencia): `python3 apimart.py upload foto.jpg clip.mp4` → URL pública
- Cualquier otro endpoint: `python3 apimart.py raw POST /ruta '{"campo": "valor"}'`
- Los parámetros propios de cada modelo van con `--extra '{"...": ...}'`.
- Los vídeos tardan minutos: lanza el comando con `--no-wait` y después ejecuta `task <id> --wait` en segundo plano.

## Modelos útiles (comprobados en la lista de la API)
- Imagen: gpt-image-2, gemini-3-pro-image-preview, seedream-5-0-pro, flux-2-pro, flux-kontext-pro, qwen-image-3.0, midjourney, kling-v4-image
- Vídeo: veo3.1-fast-official, veo3.1-quality-official, kling-v4, seedance-2.5, wan3.0-video, MiniMax-Hailuo-2.3
- Música: suno, flowmusic
- Texto: gpt-5.5, gpt-5-mini, claude-sonnet-5-5, gemini-3.1-pro-preview, deepseek-v4-pro

## Verificado
- Texto e imágenes (gpt-image-2): funcionan. La API devuelve el texto en streaming; el script lo reconstruye.
- Vídeo (veo3.1-fast-official, 16:9): funciona. Tardó unos 90 s y costó 0,32 $. El resultado viene en `result.videos[].url`.
- seedance-2.5 (referencias de imagen y vídeo, primer fotograma, borrador 480p): funciona. ~90 s por clip de 5 s; 0,096 $/s a 480p y 0,53 $/s a 1080p. Proyecto de ejemplo: `proyectos/bh-orbitas/` (órbitas 180º de bicis + montaje con speed ramping).
- Música y otros modelos de vídeo: sin probar. Si un modelo rechaza algún campo, lee el mensaje de error y ajusta con `--extra`.
