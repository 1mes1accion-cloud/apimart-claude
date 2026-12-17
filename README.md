# APIMart para Claude Code

CLI mínimo en Python, sin dependencias externas, para generar texto, imágenes, vídeo y música con [APIMart](https://apimart.ai) desde Claude Code.

## Configurar la clave

- **Claude Code en la nube:** guarda la clave como *Network secret* del entorno para el host `api.apimart.ai`. El proxy la añade a cada petición. Permite también el host `getapib.org`, desde donde se descargan los resultados.
- **En tu ordenador:**

```bash
export APIMART_API_KEY="sk-..."
```

Nunca guardes la clave en este repositorio.

## Uso

```bash
python3 apimart.py models
python3 apimart.py chat "Escribe un eslogan" --model gpt-5-mini
python3 apimart.py image "un gato astronauta, acuarela" --model gpt-image-2 --size 1:1
python3 apimart.py video "olas al atardecer" --model veo3.1-fast-official --no-wait
python3 apimart.py task <task_id> --wait
python3 apimart.py upload foto.jpg
python3 apimart.py raw POST /ruta '{"campo": "valor"}'
```

Los resultados se guardan en `outputs/`, que no se sube al repositorio. `CLAUDE.md` explica a Claude Code cómo usar el script.
