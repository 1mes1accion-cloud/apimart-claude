# Historia de un Timo (@HistoriaDeUnTimo)

Canal de timos históricos en pixel art. Voz del narrador: `em_santa` (voz A).

Vídeos horizontales generados solo con código (sin créditos ni marcas de agua). De cada vídeo largo salen 2 o 3 Shorts.

- `TEMAS.md`: listado de episodios y su estado.
- `episodios/`: guiones con sus fuentes.
- `narracion.py`: narra un guion con subtítulos para escucharlo antes de animarlo.
- `marca/`: logo y cabecera (se regeneran con `marca.py`).
- `pixel.py`: motor gráfico, personajes y objetos reutilizables.
- `sonido.py`: voz, música y efectos.
- `guion_eiffel.py` y `clip_eiffel.py`: clip de prueba de la Torre Eiffel.

## Generar el clip

```bash
pip install kokoro-onnx soundfile pillow numpy scipy
```

```bash
mkdir -p ~/kokoro && B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0 && curl -L -o ~/kokoro/m.onnx $B/kokoro-v1.0.int8.onnx && curl -L -o ~/kokoro/voices.bin $B/voices-v1.0.bin
```

```bash
KOKORO_DIR=~/kokoro python3 timos/clip_eiffel.py outputs/prueba-torre-eiffel.mp4
```

Requiere `ffmpeg`. Para revisar fotogramas sin renderizar: `python3 timos/clip_eiffel.py --hoja hoja.png`.

## Licencias
Voz: Kokoro (Apache 2.0). Tipografías: Press Start 2P y Pixelify Sans (OFL, textos en `fuentes/`). Dibujos, música y efectos: propios.

## Reglas del canal
- Solo casos históricos o con sentencia; cada dato, contrastado con al menos dos fuentes.
- Los diálogos y titulares recreados se avisan en la descripción.
- Cada episodio lleva escenas propias, para no parecer contenido en masa.
- Nada se publica sin el visto bueno del usuario.
