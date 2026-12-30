# Historia de un Timo (@HistoriaDeUnTimo)

Canal de timos históricos en pixel art. Voz del narrador: `em_santa` (voz A).

Vídeos horizontales generados solo con código (sin créditos ni marcas de agua). De cada vídeo largo salen 2 o 3 Shorts.

- `TEMAS.md`: listado de episodios y su estado.
- `episodios/`: guiones con sus fuentes.
- `narracion.py`: narra un guion con subtítulos para escucharlo antes de animarlo.
- `marca/`: logo y cabecera (se regeneran con `marca.py`).
- `pixel.py`: motor gráfico, letras y personajes.
- `fondos.py`: decorados animados (París, mar, tren, salón, mapa…).
- `objetos.py`: objetos, carteles, sellos y movimientos.
- `epoca.py`: personajes, barcos, selva, mapas y edificios de principios del siglo XIX.
- `sonido.py`: voz, trece piezas de música propias y efectos.
- `montaje.py`: une guion, voz, escenas, subtítulos y sonido.
- `ep01.py`: escenas del episodio 1.
- `ep01_cortos.py`: los tres Shorts del episodio 1 (`soborno`, `maquina`, `pruebas`); reutilizan su voz y sus escenas en vertical.
- `ep01_miniatura.py`: las miniaturas. Uso: `python3 timos/ep01_miniatura.py carpeta`.
- `ep01_portadas.py`: las portadas verticales de los Shorts.
- `ep02.py`: escenas del episodio 2 (mismas opciones que `ep01.py`).
- `vertical.py`: decorados comunes de los Shorts.
- `ep02_cortos.py`: los tres Shorts del episodio 2 (`pais`, `colchon`, `opera`).
- `ep02_portadas.py`: miniaturas y portadas del episodio 2. Uso: `python3 timos/ep02_portadas.py carpeta`.
- `madrid.py`: personajes, plazas, coches de caballos y objetos del Madrid de 1876 (se apoya en `epoca.py`).
- `ep03.py`: escenas del episodio 3 (mismas opciones que `ep01.py`).
- `ep03_cortos.py`: los tres Shorts del episodio 3 (`cuenta`, `palco`, `permiso`).
- `ep03_portadas.py`: miniaturas y portadas del episodio 3. Uso: `python3 timos/ep03_portadas.py carpeta`.
- `holanda.py`: personajes, cuadros, canales, mapas y objetos de la Holanda de los años 1930 y 1940 (se apoya en `madrid.py`).
- `ep04.py`: escenas del episodio 4 (mismas opciones que `ep01.py`).
- `ep04_cortos.py`: los tres Shorts del episodio 4 (`receta`, `prueba`, `dedicatoria`).
- `ep04_portadas.py`: miniaturas y portadas del episodio 4. Uso: `python3 timos/ep04_portadas.py carpeta`.
- `lisboa.py`: personajes, billetes, decorados y objetos de la Lisboa, el Oporto y el Londres de los años veinte (se apoya en `holanda.py`).
- `ep05.py`: escenas del episodio 5 (mismas opciones que `ep01.py`).
- `ep05_cortos.py`: los tres Shorts del episodio 5 (`carta`, `parejas`, `jueces`).
- `ep05_portadas.py`: miniaturas y portadas del episodio 5. Uso: `python3 timos/ep05_portadas.py carpeta`.
- `paris.py`: personajes, la caja fuerte, decorados y objetos del París, el Madrid y el Nueva York de 1900 (se apoya en `lisboa.py`).
- `ep06.py`: escenas del episodio 6 (mismas opciones que `ep01.py`).
- `ep06_cortos.py`: los tres Shorts del episodio 6 (`caja`, `pleito`, `anonimo`).
- `ep06_portadas.py`: miniaturas y portadas del episodio 6. Uso: `python3 timos/ep06_portadas.py carpeta`.
- `berlin.py`: personajes, uniformes, decorados y objetos del Berlín de 1906 (se apoya en `paris.py`).
- `ep07.py`: escenas del episodio 7 (mismas opciones que `ep01.py`).
- `ep07_cortos.py`: los tres Shorts del episodio 7 (`autorizacion`, `bano`, `pasaporte`).
- `ep07_portadas.py`: miniaturas y portadas del episodio 7. Uso: `python3 timos/ep07_portadas.py carpeta`.
- `cleveland.py`: personajes, documentos, decorados y objetos del Cleveland, el Oberlin y el Nueva York de 1900 (se apoya en `berlin.py`).
- `ep08.py`: escenas del episodio 8 (mismas opciones que `ep01.py`).
- `ep08_cortos.py`: los tres Shorts del episodio 8 (`recibo`, `negacion`, `cheque`).
- `ep08_portadas.py`: miniaturas y portadas del episodio 8. Uso: `python3 timos/ep08_portadas.py carpeta`.
- `colorado.py`: personajes, piedras, decorados y objetos de San Francisco, Londres y el desierto de Colorado hacia 1872 (se apoya en `cleveland.py` y `paris.py`).
- `ep09.py`: escenas del episodio 9 (mismas opciones que `ep01.py`).
- `ep09_cortos.py`: los tres Shorts del episodio 9 (`rubi`, `rio`, `experto`).
- `ep09_portadas.py`: miniaturas y portadas del episodio 9. Uso: `python3 timos/ep09_portadas.py carpeta`.
- `valencia.py`: personajes, cartas, disfraces y decorados de España, Inglaterra y París entre 1797 y 1932 (se apoya en `colorado.py`).
- `ep10.py`: escenas del episodio 10 (mismas opciones que `ep01.py`).
- `ep10_cortos.py`: los tres Shorts del episodio 10 (`nemo`, `sobrina`, `filtro`).
- `ep10_portadas.py`: miniaturas y portadas del episodio 10. Uso: `python3 timos/ep10_portadas.py carpeta`.
- `boston.py`: personajes, objetos y decorados del Boston de 1920, más el barco, Nueva Orleans y Río (se apoya en los módulos anteriores).
- `ep11.py`: escenas del episodio 11 (mismas opciones que `ep01.py`).
- `ep11_cortos.py`: los tres Shorts del episodio 11 (`cuenta`, `quien`, `rapidos`).
- `ep11_portadas.py`: miniaturas y portadas del episodio 11. Uso: `python3 timos/ep11_portadas.py carpeta`.
- `nuevayork.py`: personajes, el puente, decorados y objetos de Nueva York y Brooklyn entre 1878 y 1928 (se apoya en `boston.py`).
- `ep12.py`: escenas del episodio 12 (mismas opciones que `ep01.py`).
- `ep12_cortos.py`: los tres Shorts del episodio 12 (`abrigo`, `alambre`, `barbero`).
- `ep12_portadas.py`: miniaturas y portadas del episodio 12. Uso: `python3 timos/ep12_portadas.py carpeta`.
- `iowa.py`: personajes, el disfraz de Drake, decorados y objetos de Iowa, Minnesota, Londres y Devon (se apoya en `nuevayork.py`).
- `ep13.py`: escenas del episodio 13 (mismas opciones que `ep01.py`).
- `ep13_cortos.py`: los tres Shorts del episodio 13 (`pregunta`, `jurado`, `casa`).
- `ep13_portadas.py`: miniaturas y portadas del episodio 13. Uso: `python3 timos/ep13_portadas.py carpeta`.
- `episodios/01-publicacion.md`: título, descripción, capítulos y orden de publicación.
- `subir.py`: sube el episodio y sus Shorts a YouTube como privados, con los datos de `episodios/NN-publicacion.md`. `--ver` enseña lo que subiría.
- `guion_eiffel.py` y `clip_eiffel.py`: clip de prueba de la Torre Eiffel.

## Instalar

```bash
pip install kokoro-onnx soundfile pillow numpy scipy pyloudnorm
```

```bash
mkdir -p ~/kokoro && B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0 && curl -L -o ~/kokoro/m.onnx $B/kokoro-v1.0.int8.onnx && curl -L -o ~/kokoro/voices.bin $B/voices-v1.0.bin
```

Requiere `ffmpeg`.

## Generar un episodio

El vídeo se codifica por trozos (aquí 4, uno por núcleo) y luego se une con el sonido.

```bash
export KOKORO_DIR=~/kokoro TIMOS_TMP=~/timos-tmp OMP_NUM_THREADS=1
```

```bash
for k in 0 1 2 3; do python3 timos/ep01.py --video ~/timos-tmp/ep01 $k/4 & done; wait
```

```bash
python3 timos/ep01.py --sonido ~/timos-tmp/ep01.wav && python3 timos/ep01.py --une ~/timos-tmp/ep01 ~/timos-tmp/ep01.wav outputs/episodio-1.mp4
```

Los Shorts usan las mismas opciones, con el nombre delante: `python3 timos/ep01_cortos.py soborno --video carpeta 0/1`. Los subtítulos para YouTube: `python3 timos/ep01.py --srt subtitulos.srt`.

Para revisar sin renderizar: `python3 timos/ep01.py --planos hoja.png 0 10` (tres fotogramas por escena) o `--hoja hoja.png 30 40 12` (12 fotogramas entre los segundos 30 y 40). El clip de prueba se genera con `python3 timos/clip_eiffel.py outputs/prueba-torre-eiffel.mp4`.

## Licencias
Voz: Kokoro (Apache 2.0). Tipografías: Press Start 2P y Pixelify Sans (OFL, textos en `fuentes/`). Dibujos, música y efectos: propios.

## Reglas del canal
- Solo casos históricos o con sentencia; cada dato, contrastado con al menos dos fuentes.
- Los diálogos y titulares recreados se avisan en la descripción.
- Cada episodio lleva escenas propias, para no parecer contenido en masa.
- Nada se publica sin el visto bueno del usuario.
