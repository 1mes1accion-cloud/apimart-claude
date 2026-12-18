"""Logos inflados en 3D para el montaje de órbitas.

Cada logo es un objeto 3D inflado (como un globo) y brillante, que flota quieto en la escena por
encima o por debajo de la bici. No gira por su cuenta: lo rodea la misma cámara en órbita que a la
bici, así que pasa de verse de canto (vista frontal) a de cara (perfil) y otra vez de canto (vista
trasera). El render lo hace Blender (Cycles) con `render_logo.py`, con los reflejos de la propia
escena; aquí se prepara el trabajo y se superponen los fotogramas sobre la pieza del montaje.

Necesita un Python con `bpy` y `scipy` (pip install bpy scipy; bpy exige Python 3.13). Se indica con
la variable BH_BLENDER_PY; si no está, se usa el Python actual.
"""
import json
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageFilter, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__))
# Ajustes de render por color, comprobados en pruebas: el blanco con menos entorno para no quemarse.
# El negro, con poco entorno: si no, el barniz refleja el cielo y parece plata.
RENDER = {"blanco": {"luces": 1.0, "fuerza_entorno": 0.6}, "negro": {"luces": 0.8, "fuerza_entorno": 0.3}}


def cargar_mascara(path):
    """Silueta del logo (canal alfa) recortada a su contenido, como float 0..1."""
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im)[..., 3].astype(np.float32) / 255.0
    ys, xs = np.where(a > 0.02)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def en_linea(mascara, separacion=0.3):
    """Pasa un logo apilado (dos bloques separados por una franja vacía) a una sola línea.

    Corta por la franja vacía más alta y pone el bloque de abajo a la derecha del de arriba,
    centrados en vertical. Sirve cuando no hay altura libre para la versión apilada."""
    filas = (mascara > 0.02).any(axis=1)
    mejor, ini = (0, 0, 0), None
    for i, lleno in enumerate(list(filas) + [True]):
        if not lleno and ini is None:
            ini = i
        elif lleno and ini is not None:
            mejor = max(mejor, (i - ini, ini, i)); ini = None
    if not mejor[0]:
        return mascara
    bloques = []
    for b in (mascara[:mejor[1]], mascara[mejor[2]:]):
        cols = np.where((b > 0.02).any(axis=0))[0]
        bloques.append(b[:, cols.min():cols.max() + 1])
    alto = max(b.shape[0] for b in bloques)
    hueco = int(alto * separacion)
    out = np.zeros((alto, sum(b.shape[1] for b in bloques) + hueco), np.float32)
    x = 0
    for b in bloques:
        y = (alto - b.shape[0]) // 2
        out[y:y + b.shape[0], x:x + b.shape[1]] = b
        x += b.shape[1] + hueco
    return out


def suave(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def interp(x, nodos):
    return float(np.interp(x, [n[0] for n in nodos], [n[1] for n in nodos]))


def fotograma(video, t, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3)


def luminancia(reg):
    reg = reg.astype(np.float32) / 255.0
    lin = np.where(reg <= 0.04045, reg / 12.92, ((reg + 0.055) / 1.055) ** 2.4)
    return float((lin @ np.array([0.2126, 0.7152, 0.0722])).mean())


def elegir_color(video, w, h, caja, instantes):
    """Blanco o negro: el que mantiene más contraste WCAG con el fondo de la caja en el peor fotograma."""
    x0, y0, x1, y1 = [int(v) for v in caja]
    lums = [luminancia(fotograma(video, t, w, h)[max(0, y0):min(h, y1), max(0, x0):min(w, x1)])
            for t in instantes]
    peor_blanco = min(1.05 / (l + 0.05) for l in lums)
    peor_negro = min((l + 0.05) / 0.05 for l in lums)
    return ("blanco" if peor_blanco >= peor_negro else "negro"), lums


def tamano_logo(mascara, W, H, conf):
    """Ancho en píxeles: el menor entre `ancho` (fracción del ancho) y `alto_max` (fracción del alto)."""
    h, w = mascara.shape
    ancho = conf.get("ancho", 0.5) * W
    if "alto_max" in conf:
        ancho = min(ancho, conf["alto_max"] * H * w / h)
    return ancho


def entorno_desde(frame, ruta):
    """Mapa de entorno aproximado a partir de un fotograma: la escena y su reflejo, desenfocados."""
    f = Image.fromarray(frame)
    e = Image.new("RGB", (f.width * 2, f.height))
    e.paste(f, (0, 0)); e.paste(ImageOps.mirror(f), (f.width, 0))
    e.resize((2048, 1024), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6)).save(ruta)


def renderizar(mascara, color, lugar, angulos, ancho_px, entorno=None, muestras=48, engordar=0.0):
    """Renderiza el logo con Blender y devuelve la lista de fotogramas RGBA (uint8)."""
    tmp = tempfile.mkdtemp(prefix="logo_")
    np.save(os.path.join(tmp, "m.npy"), mascara)
    trabajo = dict(RENDER[color], mascara=os.path.join(tmp, "m.npy"), color=color, lugar=lugar,
                   angulos=[float(a) for a in angulos], ancho_px=float(ancho_px),
                   salida=os.path.join(tmp, "f"), entorno=entorno, muestras=muestras, engordar=engordar)
    ruta = os.path.join(tmp, "trabajo.json")
    with open(ruta, "w") as f:
        json.dump(trabajo, f)
    py = os.environ.get("BH_BLENDER_PY", sys.executable)
    r = subprocess.run([py, os.path.join(AQUI, "render_logo.py"), ruta], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"Falló el render del logo con Blender ({py}):\n{r.stderr[-2000:]}\n"
                 "Instala bpy y scipy (pip install bpy scipy) y apunta BH_BLENDER_PY a ese Python.")
    return [np.asarray(Image.open(os.path.join(tmp, "f", f"f{i + 1:04d}.png")).convert("RGBA"))
            for i in range(len(angulos))]


def pegar(W, H, img, cx, cy, opacidad):
    """Lienzo RGBA del tamaño del vídeo con `img` centrada en (cx, cy)."""
    lienzo = np.zeros((H, W, 4), np.uint8)
    h, w = img.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb > xa and yb > ya:
        trozo = img[ya - y0:yb - y0, xa - x0:xb - x0].copy()
        trozo[..., 3] = (trozo[..., 3].astype(np.float32) * opacidad).astype(np.uint8)
        lienzo[ya:yb, xa:xb] = trozo
    return lienzo


def superponer(entrada, video_out, w, h, fps, n_frames, generador):
    """Pasa por ffmpeg los lienzos RGBA de `generador(i)` encima de `entrada` (ruta o argumentos)."""
    entrada = ["-i", entrada] if isinstance(entrada, str) else entrada
    cmd = ["ffmpeg", "-v", "error", "-y", *entrada,
           "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
           "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p", "-an",
           "-r", str(fps), "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
           video_out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n_frames):
        p.stdin.write(generador(i).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError("ffmpeg falló al superponer el logo")


def duracion_video(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          path], capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def logo_en_pieza(pieza, salida, W, H, fps, archivo, conf, origen, final=False):
    """Superpone el logo inflado de una bici en su pieza de órbita ya montada.

    `origen(t)` da la fracción del clip generado que se ve en el segundo t de la pieza, y
    `conf["orbita"]` el ángulo de cámara en cada fracción: el logo gira exactamente como la bici
    (deprisa en los extremos de la rampa, despacio en el perfil)."""
    dur = duracion_video(pieza)
    n = int(round(dur * fps))
    m = cargar_mascara(archivo)
    if conf.get("en_linea"):
        m = en_linea(m)
    ancho = tamano_logo(m, W, H, conf)
    alto = ancho * m.shape[0] / m.shape[1]
    cx, cy = W * conf.get("x", 0.5), H * conf["y"]
    color = conf.get("color", "auto")
    if color == "auto":
        caja = (cx - ancho / 2, cy - alto / 2, cx + ancho / 2, cy + alto / 2)
        color, lums = elegir_color(pieza, W, H, caja, [dur * f for f in (0.25, 0.4, 0.5, 0.6, 0.75)])
        print(f"  logo {os.path.basename(archivo)}: fondo L={min(lums):.2f}-{max(lums):.2f} -> {color}")
    centro = conf.get("centro", 0.5)
    orbita = conf.get("orbita") or [[0, 0], [centro, 90], [1, 180]]
    angulos = [interp(origen(i / fps), orbita) for i in range(n)]
    env = os.path.join(tempfile.mkdtemp(prefix="entorno_"), "entorno.png")
    entorno_desde(fotograma(pieza, dur * 0.5, W, H), env)
    imgs = renderizar(m, color, conf.get("lugar", "arriba"), angulos, ancho, env, 128 if final else 48,
                      conf.get("engordar", 0.0))
    entra, sale = conf.get("entra", (0.0, 0.1)), conf.get("sale", (0.9, 0.99))

    def lienzo(i):
        u = i / max(1, n - 1)
        op = suave((u - entra[0]) / (entra[1] - entra[0])) * (1 - suave((u - sale[0]) / (sale[1] - sale[0])))
        flota = math.sin(2 * math.pi * i / fps / 2.0) * H * 0.003
        return pegar(W, H, imgs[i], cx, cy + flota, op)

    superponer(pieza, salida, W, H, fps, n, lienzo)
    return color


def cierre(salida, W, H, fps, archivo, dur=3.2, ancho=0.52, negro=0.35, aparicion=0.9, final=False):
    """Pantalla negra y logo de marca blanco inflado: aparece mientras la cámara termina de rodearlo
    (de 62º a 90º, frenando) y queda flotando de cara."""
    m = cargar_mascara(archivo)
    n = int(round(dur * fps))
    angulos, opac = [], []
    for i in range(n):
        t = i / fps
        e = suave((t - negro) / (dur - negro - 0.6))
        angulos.append(62 + 28 * (1 - (1 - e) ** 2))
        opac.append(suave((t - negro) / aparicion))
    imgs = renderizar(m, "blanco", "centro", angulos, ancho * W, None, 128 if final else 48)

    def lienzo(i):
        if opac[i] <= 0.002:
            return np.zeros((H, W, 4), np.uint8)
        flota = math.sin(2 * math.pi * i / fps / 2.4) * H * 0.003
        return pegar(W, H, imgs[i], W / 2, H * 0.5 + flota, opac[i])

    entrada = ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={fps}:d={dur}"]
    superponer(entrada, salida, W, H, fps, n, lienzo)
