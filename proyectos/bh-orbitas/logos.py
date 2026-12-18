"""Logos 3D flotantes para el montaje de órbitas.

Cada logo se extruye (capas en profundidad), gira en perspectiva siguiendo la órbita de la cámara,
flota con un vaivén suave y proyecta una sombra difusa. Se superpone fotograma a fotograma con ffmpeg.
"""
import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageFilter

BLANCO = {"cara": (246, 246, 246), "lado_frente": (160, 160, 160), "lado_fondo": (95, 95, 95),
          "sombra": 0.45}
NEGRO = {"cara": (18, 18, 18), "lado_frente": (78, 78, 78), "lado_fondo": (44, 44, 44),
         "sombra": 0.22}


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


def _coefs_perspectiva(dst, src):
    """Coeficientes de PIL PERSPECTIVE que llevan cada punto de salida `dst` a `src`."""
    m, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        m.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(m, float), np.array(b, float))


class Logo3D:
    def __init__(self, mascara, ancho_px, color, capas=22, profundidad=0.11, pitch=12.0):
        h, w = mascara.shape
        alto_px = max(2, int(round(ancho_px * h / w)))
        self.m = Image.fromarray((mascara * 255).astype(np.uint8)).resize((int(ancho_px), alto_px),
                                                                          Image.LANCZOS)
        self.w, self.h = self.m.size
        self.color = BLANCO if color == "blanco" else NEGRO
        self.capas = capas
        self.prof = profundidad * math.sqrt(self.w * self.h)  # grosor según la superficie del logo
        self.pitch = math.radians(pitch)
        self.margen = int(max(self.w, self.h) * 0.35)
        self.D = 2.4 * max(self.w, self.h)  # distancia de cámara: perspectiva moderada

    def _proyecta(self, x, y, z, yaw):
        cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(self.pitch), math.sin(self.pitch)
        x1, z1 = x * cy + z * sy, -x * sy + z * cy           # giro vertical (sigue la órbita)
        y2, z2 = y * cp - z1 * sp, y * sp + z1 * cp           # inclinación: se ve la base del volumen
        k = self.D / (self.D + z2)
        return x1 * k, y2 * k

    def render(self, yaw_grados, escala=1.0):
        """Devuelve (RGBA float32 premultiplicado, ancho, alto) del logo en 3D."""
        yaw = math.radians(yaw_grados)
        W = int((self.w * escala) + 2 * self.margen); H = int((self.h * escala) + 2 * self.margen)
        cx, cy = W / 2, H / 2
        rgb = np.zeros((H, W, 3), np.float32); alfa = np.zeros((H, W), np.float32)
        src = [(0, 0), (self.w, 0), (self.w, self.h), (0, self.h)]
        for k in range(self.capas, -1, -1):  # de atrás hacia delante
            z = self.prof * k / self.capas
            dst = []
            for (u, v) in src:
                px, py = self._proyecta((u - self.w / 2) * escala, (v - self.h / 2) * escala, z, yaw)
                dst.append((cx + px, cy + py))
            capa = self.m.transform((W, H), Image.PERSPECTIVE, tuple(_coefs_perspectiva(dst, src)),
                                    Image.BICUBIC)
            a = np.asarray(capa, np.float32) / 255.0
            if k == 0:
                col = np.array(self.color["cara"], np.float32) / 255.0
                g = np.linspace(1.0, 0.0, H, dtype=np.float32)[:, None, None]  # luz desde arriba
                c = col * (0.88 + 0.12 * g) if self.color is BLANCO else col + 0.10 * g
            else:
                t = k / self.capas
                col = (np.array(self.color["lado_frente"]) * (1 - t) + np.array(self.color["lado_fondo"]) * t)
                c = np.broadcast_to(col.astype(np.float32)[None, None, :] / 255.0, (H, W, 3))
            rgb = rgb * (1 - a[..., None]) + c * a[..., None]
            alfa = alfa * (1 - a) + a
        return rgb, alfa

    def sombra(self, alfa, desplaz, radio):
        im = Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radio))
        s = np.asarray(im, np.float32) / 255.0 * self.color["sombra"]
        return np.roll(s, (int(desplaz[1]), int(desplaz[0])), axis=(0, 1))


def suave(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def componer(frame_w, frame_h, logo, cx, cy, yaw, opacidad, escala, offset_y):
    """Lienzo RGBA (uint8, tamaño del vídeo) con el logo 3D y su sombra.

    Los logos negros llevan además un halo claro muy difuso: sobre fondo claro no se nota y sobre
    zonas oscuras separa el logo del fondo."""
    rgb, alfa = logo.render(yaw, escala)
    sh = logo.sombra(alfa, (0, frame_h * 0.026), max(2, frame_w * 0.016))
    capas = [(sh, np.zeros(3, np.float32))]
    if logo.color is NEGRO:
        dil = Image.fromarray((alfa * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
        halo = np.asarray(dil.filter(ImageFilter.GaussianBlur(max(2, frame_w * 0.012))), np.float32) / 255
        capas.insert(0, (np.clip(halo * 1.6, 0, 1) * 0.55, np.ones(3, np.float32)))
    H, W = alfa.shape
    lienzo = np.zeros((frame_h, frame_w, 4), np.float32)
    x0 = int(round(cx - W / 2)); y0 = int(round(cy + offset_y - H / 2))
    xa, ya = max(0, x0), max(0, y0); xb, yb = min(frame_w, x0 + W), min(frame_h, y0 + H)
    if xb <= xa or yb <= ya:
        return lienzo.astype(np.uint8)
    sl = (slice(ya - y0, yb - y0), slice(xa - x0, xb - x0))
    pre = np.zeros(alfa[sl].shape + (3,), np.float32); a_tot = np.zeros(alfa[sl].shape, np.float32)
    for a, c in capas + [(alfa, rgb)]:  # composición "over" premultiplicada, de abajo arriba
        a = a[sl]
        c = c[sl] if c.ndim == 3 else c
        pre = c * a[..., None] + pre * (1 - a[..., None])
        a_tot = a + a_tot * (1 - a)
    with np.errstate(invalid="ignore", divide="ignore"):
        col = np.where(a_tot[..., None] > 0, pre / a_tot[..., None], 0)
    lienzo[ya:yb, xa:xb, :3] = col * 255
    lienzo[ya:yb, xa:xb, 3] = a_tot * opacidad * 255
    return np.clip(lienzo, 0, 255).astype(np.uint8)


def luminancia_region(video, t, caja, w, h):
    """Luminancia relativa media del fondo en la caja (x0,y0,x1,y1 en píxeles) en el instante t."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(h, w, 3).astype(np.float32) / 255.0
    x0, y0, x1, y1 = [int(v) for v in caja]
    reg = f[max(0, y0):min(h, y1), max(0, x0):min(w, x1)]
    lin = np.where(reg <= 0.04045, reg / 12.92, ((reg + 0.055) / 1.055) ** 2.4)
    return float((lin @ np.array([0.2126, 0.7152, 0.0722])).mean())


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


def elegir_color(video, w, h, caja, instantes):
    """Blanco o negro: el que mantiene más contraste WCAG con el fondo de la caja en el peor fotograma."""
    lums = [luminancia_region(video, t, caja, w, h) for t in instantes]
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


def logo_en_pieza(pieza, salida, W, H, fps, archivo, conf, origen):
    """Superpone el logo 3D de una bici en su pieza de órbita ya montada.

    `origen(t)` devuelve la fracción del clip generado que se ve en el segundo t de la pieza: el
    giro del logo sigue a la cámara (rápido en los extremos, lento en el plano de perfil)."""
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
    # La cámara está a la altura del buje: ve la cara inferior de los logos de arriba y la superior
    # de los de abajo.
    logo = Logo3D(m, ancho, color, pitch=-12.0 if conf.get("lugar") == "arriba" else 12.0)
    giro = conf.get("giro", 26.0)
    entra, sale = conf.get("entra", (0.05, 0.22)), conf.get("sale", (0.82, 0.96))

    def fotograma(i):
        t = i / fps
        u = t / dur
        op = suave((u - entra[0]) / (entra[1] - entra[0])) * (1 - suave((u - sale[0]) / (sale[1] - sale[0])))
        if op <= 0.002:
            return np.zeros((H, W, 4), np.uint8)
        s = origen(t)
        yaw = max(-1.0, min(1.0, (s - conf.get("centro", 0.5)) / 0.5)) * giro
        flota = math.sin(2 * math.pi * t / 1.8) * H * 0.004 + (1 - op) * H * 0.02
        return componer(W, H, logo, cx, cy, yaw, op, 0.9 + 0.1 * op, flota)

    superponer(pieza, salida, W, H, fps, n, fotograma)
    return color


def cierre(salida, W, H, fps, archivo, dur=3.2, ancho=0.52, negro=0.35, aparicion=0.9):
    """Pantalla negra y logo de marca blanco en 3D que aparece girando y queda flotando."""
    m = cargar_mascara(archivo)
    logo = Logo3D(m, ancho * W, "blanco", profundidad=0.045)
    cx, cy = W / 2, H * 0.5

    def fotograma(i):
        t = i / fps
        op = suave((t - negro) / aparicion)
        if op <= 0.002:
            return np.zeros((H, W, 4), np.uint8)
        yaw = 28 * (1 - op) ** 2 + 4 * math.sin(2 * math.pi * (t - negro) / 4.0) * op
        flota = math.sin(2 * math.pi * t / 2.2) * H * 0.004 + (1 - op) * H * 0.025
        return componer(W, H, logo, cx, cy, yaw, op, 0.92 + 0.08 * op, flota)

    entrada = ["-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={fps}:d={dur}"]
    superponer(entrada, salida, W, H, fps, int(round(dur * fps)), fotograma)


def duracion_video(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          path], capture_output=True, text=True, check=True).stdout
    return float(out.strip())
