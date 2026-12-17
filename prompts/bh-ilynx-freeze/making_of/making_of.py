#!/usr/bin/env python3
"""Making of vertical (9:16, 1080x1920, 30 fps) para redes: del vídeo real al plano final.

Secciones: gancho, 1 plano real, 2 fotogramas clave IA, 3 vuelos encadenados, 4 montaje,
5 retoques (textos y barrido), resultado final y cierre.

Uso: python3 making_of.py CONFIG.json SALIDA.mp4
CONFIG.json contiene las rutas de los recursos (ver build_config en el README).
"""
import json
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
PW, PH = 1020, 574  # panel de vídeo 16:9
PX, PY = (W - PW) // 2, 690
RED = (225, 6, 0)
FONT_BLACK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FONT_MED = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
FONT_MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
_fonts = {}


def font(path, size):
    k = (path, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(path, size)
    return _fonts[k]


def ease(x):
    x = float(np.clip(x, 0, 1))
    return 1 - (1 - x) ** 3


# ---------------------------------------------------------------- recursos
class Clip:
    """Fotogramas de un vídeo, redimensionados al panel (o a pantalla completa si full=True)."""

    def __init__(self, path, crop=None, size=(PW, PH)):
        cap = cv2.VideoCapture(path)
        self.fps = cap.get(cv2.CAP_PROP_FPS)
        self.frames = []
        while True:
            ok, f = cap.read()
            if not ok:
                break
            if crop:
                x0, y0, x1, y1 = crop
                f = f[y0:y1, x0:x1]
            self.frames.append(cv2.resize(f, size, interpolation=cv2.INTER_AREA))
        cap.release()

    def at(self, t):
        i = int(np.clip(round(t * self.fps), 0, len(self.frames) - 1))
        return self.frames[i]

    def idx(self, i):
        return self.frames[int(np.clip(i, 0, len(self.frames) - 1))]

    @property
    def dur(self):
        return len(self.frames) / self.fps


def still(path, size=(PW, PH)):
    im = cv2.imread(path)
    h, w = im.shape[:2]
    # recorte a 16:9 centrado si hace falta
    tw, th = (w, int(w * 9 / 16)) if w * 9 / 16 <= h else (int(h * 16 / 9), h)
    x0, y0 = (w - tw) // 2, (h - th) // 2
    return cv2.resize(im[y0:y0 + th, x0:x0 + tw], size, interpolation=cv2.INTER_AREA)


def frame_at(path, n, crop=None, size=(PW, PH)):
    cap = cv2.VideoCapture(path)
    cap.set(cv2.CAP_PROP_POS_FRAMES, n)
    ok, f = cap.read()
    cap.release()
    if crop:
        x0, y0, x1, y1 = crop
        f = f[y0:y1, x0:x1]
    return cv2.resize(f, size, interpolation=cv2.INTER_CUBIC)


# ---------------------------------------------------------------- efectos
def zoom(img, s, cx=0.5, cy=0.5):
    if abs(s - 1) < 1e-3:
        return img
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w * cx, h * cy), 0, s)
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def desat(img, k):
    g = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    return cv2.addWeighted(img, 1 - k, g, k, 0)


def scan_reveal(a, b, p):
    """Revela b sobre a con una línea de escaneo que baja (p de 0 a 1)."""
    out = a.copy()
    y = int(PH * ease(p))
    out[:y] = b[:y]
    if 0 < y < PH:
        y0, y1 = max(0, y - 3), min(PH, y + 3)
        out[y0:y1] = (255, 255, 255)
        glow = slice(max(0, y - 40), y)
        out[glow] = cv2.addWeighted(out[glow], 0.75, np.full_like(out[glow], (40, 40, 255)), 0.25, 0)
    return out


def wipe(before, after, p):
    out = before.copy()
    x = int(PW * ease(p))
    out[:, :x] = after[:, :x]
    if 0 < x < PW:
        out[:, max(0, x - 3):x + 3] = (255, 255, 255)
    return out


def background(panel):
    small = cv2.resize(panel, (54, 30), interpolation=cv2.INTER_AREA)
    # cubrir 9:16 a partir del panel 16:9
    cover = cv2.resize(small[:, 12:42], (W // 20, H // 20), interpolation=cv2.INTER_LINEAR)
    bg = cv2.resize(cv2.GaussianBlur(cover, (0, 0), 3), (W, H), interpolation=cv2.INTER_CUBIC)
    bg = (bg.astype(np.float32) * 0.42).astype(np.uint8)
    # viñeta y tinte rojo abajo
    yy = np.linspace(0, 1, H)[:, None, None]
    tint = np.array([0, 0, 90], np.float32) * np.clip((yy - 0.75) / 0.25, 0, 1)
    return np.clip(bg.astype(np.float32) + tint, 0, 255).astype(np.uint8)


def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    return np.array(m, np.float32)[..., None] / 255


PANEL_MASK = rounded_mask(PW, PH, 26)


def put_panel(canvas, panel, scale=1.0, alpha=1.0):
    if scale != 1.0:
        panel = zoom(panel, scale)
    region = canvas[PY:PY + PH, PX:PX + PW].astype(np.float32)
    m = PANEL_MASK * alpha
    canvas[PY:PY + PH, PX:PX + PW] = (region * (1 - m) + panel.astype(np.float32) * m).astype(np.uint8)


# ---------------------------------------------------------------- textos
def draw_texts(canvas, spec, lt):
    """spec: dict con step, title, caption, tag, chip, big; lt = tiempo local de la sección (s)."""
    im = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
    d = ImageDraw.Draw(im, "RGBA")
    a = ease(lt / 0.35)
    dy = int((1 - a) * 40)
    al = int(255 * a)
    y = 330
    if spec.get("step"):
        f = font(FONT_MONO, 38)
        txt = spec["step"]
        tw = d.textlength(txt, font=f)
        d.rounded_rectangle([60, y + dy, 60 + tw + 44, y + 60 + dy], 30, fill=RED + (al,))
        d.text((82, y + 9 + dy), txt, font=f, fill=(255, 255, 255, al))
        y += 84
    if spec.get("title"):
        f = font(FONT_BLACK, spec.get("title_size", 84))
        for line in spec["title"].split("\n"):
            d.text((58, y + dy), line, font=f, fill=(255, 255, 255, al))
            y += int(spec.get("title_size", 84) * 1.05)
    if spec.get("chip"):  # etiqueta sobre el panel
        f = font(FONT_MONO, 32)
        txt = spec["chip"]
        tw = d.textlength(txt, font=f)
        col = spec.get("chip_color", (0, 0, 0))
        d.rounded_rectangle([PX + 22, PY + 22, PX + 22 + tw + 36, PY + 76], 12, fill=col + (215,))
        d.text((PX + 40, PY + 31), txt, font=f, fill=(255, 255, 255, 255))
    if spec.get("big"):  # rótulo grande sobre el panel
        f = font(FONT_BLACK, spec.get("big_size", 120))
        txt = spec["big"]
        tw = d.textlength(txt, font=f)
        s = spec.get("big_scale", 1.0)
        x = (W - tw) / 2
        yb = {"mid": PY + PH // 2 - spec.get("big_size", 120) // 2 - 10,
              "low": PY + PH - spec.get("big_size", 120) - 70,
              "below": PY + PH + 40}[spec.get("big_pos", "mid")]
        d.text((x + 4, yb + 6), txt, font=f, fill=(0, 0, 0, 160))
        d.text((x, yb), txt, font=f, fill=spec.get("big_color", (255, 255, 255)) + (int(255 * s),))
    yc = PY + PH + (200 if spec.get("big_pos") == "below" and spec.get("big") else 60)
    if spec.get("caption"):
        f = font(FONT_MED, 46)
        for line in spec["caption"].split("\n"):
            d.text((60, yc + dy), line, font=f, fill=(235, 235, 235, al))
            yc += 60
    if spec.get("tag"):
        f = font(FONT_MONO, 30)
        d.text((60, 1700 + dy), spec["tag"], font=f, fill=(255, 90, 80, al))
    if spec.get("extra"):
        spec["extra"](d, im, lt)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def progress_bar(canvas, t, total, marks):
    canvas[60:66, 60:W - 60] = (60, 60, 60)
    x = 60 + int((W - 120) * t / total)
    canvas[60:66, 60:x] = RED[::-1]
    for m in marks:
        mx = 60 + int((W - 120) * m / total)
        cv2.circle(canvas, (mx, 63), 7, RED[::-1] if m <= t else (90, 90, 90), -1, cv2.LINE_AA)


# ---------------------------------------------------------------- guion
def build(cfg):
    print("cargando recursos…", flush=True)
    real = Clip(cfg["real_clip"])  # MAIN 23,5–27,5 s a 1080p
    freeze = still(cfg["freeze"])
    keys = [still(p) for p in cfg["keys"]]
    labels = ["01  SPLIT PIVOT", "02  DISPLAY", "03  MOTOR M2S"]
    flights = [Clip(p) for p in cfg["flights"]]
    final = Clip(cfg["final_v2"])
    disp_box = (728, 262, 1208, 532)
    badge_box = (905, 415, 1161, 559)
    disp_before = frame_at(cfg["final_raw"], 146, disp_box)
    disp_after = frame_at(cfg["final_textos"], 146, disp_box)
    badge_before = frame_at(cfg["final_raw"], 204, badge_box)
    badge_after = frame_at(cfg["final_textos"], 204, badge_box)
    bug = [frame_at(cfg["final_textos"], n) for n in range(98, 116)]
    whip = [final.idx(n) for n in range(92, 124)]
    thumbs = [cv2.resize(x, (176, 99), interpolation=cv2.INTER_AREA) for x in [freeze] + keys + [freeze]]

    S = []  # (duración, función(lt) -> (panel, spec, escala_panel))

    # Gancho
    def hook(lt):
        if lt < 1.2:
            p = real.at(0.78 + lt)
            return p, dict(chip="VÍDEO REAL", big="DE ESTO…", big_size=118, big_pos="low"), 1.0
        u = lt - 1.2
        p = final.at(1.5 + u * 1.5)
        return p, dict(chip="RESULTADO", chip_color=RED, big="…A ESTO", big_size=118, big_pos="low"), 1.0 + 0.04 * (1 - ease(u / 0.3))
    S.append((2.8, hook, dict(title="CÓMO CONGELAR\nUN SALTO CON IA", title_size=88)))

    # Paso 1
    def s1(lt):
        if lt < 1.5:
            return real.at(lt), dict(chip="BH-iLYNX+DL-MAIN · 00:23"), 1.0
        u = lt - 1.5
        p = desat(freeze, 0.8 * (1 - ease(u / 0.6)))
        return p, dict(chip="FREEZE · 00:25", chip_color=RED), 1.0 + 0.06 * ease(u / 2.3)
    S.append((3.8, s1, dict(step="PASO 1", title="EL PLANO REAL",
                            caption="Elegimos el instante exacto\ndel salto: segundo 25.")))

    # Paso 2
    def s2(lt):
        if lt < 0.6:
            return freeze, dict(chip="FOTOGRAMA CONGELADO"), 1.0
        u = lt - 0.6
        i = int(u // 1.5)
        if i >= 3:
            # tríptico final
            p = np.zeros((PH, PW, 3), np.uint8)
            cw = (PW - 40) // 3
            for j, k in enumerate(keys):
                c = cv2.resize(k, (cw, int(cw * 9 / 16)))
                y0 = (PH - c.shape[0]) // 2
                p[y0:y0 + c.shape[0], 10 + j * (cw + 10):10 + j * (cw + 10) + cw] = c
            return p, dict(chip="3 DETALLES · EN EL AIRE", chip_color=RED), 1.0
        v = u - i * 1.5
        prev = freeze if i == 0 else keys[i - 1]
        p = scan_reveal(prev, keys[i], v / 0.45) if v < 0.45 else zoom(keys[i], 1 + 0.05 * ease((v - 0.45) / 1.05))
        return p, dict(chip=labels[i], chip_color=RED), 1.0
    S.append((5.6, s2, dict(step="PASO 2", title="3 FOTOGRAMAS\nCLAVE CON IA",
                            caption="La IA recrea cada detalle en el aire,\ncon la luz y el color del plano real.",
                            tag="gemini-3-pro-image · 0,02 $ por imagen")))

    # Paso 3
    seg = 2.2

    def chain(d, im, lt):
        i = min(int(lt // seg), 3)
        y = 1440
        x0 = 40
        gap = (W - 80 - 5 * 176) // 4
        for j, t in enumerate(thumbs):
            x = x0 + j * (176 + gap)
            im.paste(Image.fromarray(cv2.cvtColor(t, cv2.COLOR_BGR2RGB)), (x, y))
            active = j in (i, i + 1)
            d.rounded_rectangle([x - 4, y - 4, x + 180, y + 103], 10, outline=RED + (255,) if active else (90, 90, 90, 255), width=5 if active else 2)
            if j < 4:
                ax = x + 176 + 4
                col = RED + (255,) if j == i else (120, 120, 120, 255)
                d.line([ax + 2, y + 50, ax + gap - 8, y + 50], fill=col, width=5)
                d.polygon([(ax + gap - 6, y + 50), (ax + gap - 18, y + 40), (ax + gap - 18, y + 60)], fill=col)
        f = font(FONT_MONO, 26)
        for j, name in enumerate(["CONGELADO", "SPLIT", "DISPLAY", "MOTOR", "CONGELADO"]):
            x = x0 + j * (176 + gap)
            tw = d.textlength(name, font=f)
            d.text((x + 88 - tw / 2, y + 112), name, font=f, fill=(200, 200, 200, 255))

    def s3(lt):
        i = min(int(lt // seg), 3)
        v = lt - i * seg
        if i == 1:  # el tramo 0,45–2,3 s del vuelo 2 es el del sillín sin rider: se guarda para el paso 5
            src = v * (flights[i].dur - 1.85) / seg
            p = flights[i].at(src if src < 0.45 else src + 1.85)
        else:
            p = flights[i].at(v * flights[i].dur / seg)
        return p, dict(chip=f"VUELO {i + 1}/4", chip_color=RED), 1.0
    S.append((4 * seg, s3, dict(step="PASO 3", title="VUELOS DE CÁMARA\nENCADENADOS",
                                caption="", tag="seedance-2.5 · primer → último fotograma", extra=chain)))

    # Paso 4
    blocks = [("REAL", 1.5), ("IA", 2.25), ("IA", 1.72), ("IA", 2.25), ("IA", 2.25), ("REAL", 2.38)]
    tot = sum(b[1] for b in blocks)

    def timeline(d, im, lt):
        y, x, ww = 1450, 60, W - 120
        f = font(FONT_MONO, 28)
        for name, du in blocks:
            bw = ww * du / tot
            col = (70, 70, 70, 255) if name == "REAL" else RED + (255,)
            d.rounded_rectangle([x + 3, y, x + bw - 3, y + 90], 10, fill=col)
            tw = d.textlength(name, font=f)
            d.text((x + bw / 2 - tw / 2, y + 28), name, font=f, fill=(255, 255, 255, 255))
            x += bw
        px = 60 + ww * min(lt / 3.6, 1)
        d.rectangle([px - 3, y - 18, px + 3, y + 108], fill=(255, 255, 255, 255))

    def s4(lt):
        return final.at(lt * final.dur / 3.6), dict(chip="×3,4", chip_color=(0, 0, 0)), 1.0
    S.append((3.6, s4, dict(step="PASO 4", title="MONTAJE",
                            tag="metraje real + 4 vuelos IA + metraje real", extra=timeline)))

    # Paso 5
    def s5(lt):
        if lt < 2.2:
            w_ = wipe(disp_before, disp_after, (lt - 0.7) / 0.8)
            chip = "ANTES" if lt < 1.1 else "DESPUÉS"
            return w_, dict(chip=chip, chip_color=(0, 0, 0) if lt < 1.1 else RED, big="IB:SS → 18:55", big_size=110, big_pos="below",
                            caption="Seguimiento de movimiento para\ncorregir los textos generados."), 1.0
        if lt < 3.9:
            u = lt - 2.2
            w_ = wipe(badge_before, badge_after, (u - 0.6) / 0.7)
            chip = "ANTES" if u < 0.95 else "DESPUÉS"
            return w_, dict(chip=chip, chip_color=(0, 0, 0) if u < 0.95 else RED, big="N2S → M2S", big_size=110, big_pos="below",
                            caption="Seguimiento de movimiento para\ncorregir los textos generados."), 1.0
        if lt < 5.2:
            u = lt - 3.9
            p = bug[int(u / 1.3 * len(bug)) % len(bug)].copy()
            if int(u * 6) % 2 == 0:
                p = cv2.addWeighted(p, 0.8, np.full_like(p, (0, 0, 180)), 0.2, 0)
            return p, dict(chip="✕  BUG: SILLÍN SIN RIDER", chip_color=(200, 0, 0),
                           caption="Al alejarse, la cámara dejaba ver\nla bici sin rider…"), 1.0
        u = lt - 5.2
        p = whip[int(np.clip(u / 1.6 * len(whip), 0, len(whip) - 1))]
        return p, dict(chip="✓  WHIP PAN", chip_color=(20, 140, 60),
                       caption="…lo tapamos con un barrido rápido\nhacia el rider montado."), 1.0
    S.append((6.8, s5, dict(step="PASO 5", title="RETOQUES FINALES")))

    # Resultado
    def s6(lt):
        return final.at(lt), dict(chip="1080p · 12 s", chip_color=RED), 1.0
    S.append((final.dur, s6, dict(title="RESULTADO FINAL", title_size=96,
                                  caption="Metraje real + IA,\nen un solo plano congelado.")))

    # Cierre
    def s7(lt):
        p = final.idx(len(final.frames) - 1)
        return (p.astype(np.float32) * (1 - 0.7 * ease(lt / 0.5))).astype(np.uint8), dict(), 1.0
    S.append((1.8, s7, dict(title="DEL VÍDEO REAL\nAL PLANO\nIMPOSIBLE", title_size=104,
                            caption="Plano real + 3 fotogramas IA\n+ 4 vuelos IA + retoques.",
                            tag="seedance-2.5 · gemini-3-pro-image · OpenCV")))
    return S


def whoosh(sr=48000, dur=0.45):
    n = int(sr * dur)
    noise = np.random.default_rng(1).standard_normal(n).astype(np.float32)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    # barrido de un filtro paso banda simple (dos polos) de 300 Hz a 4 kHz
    out = np.zeros(n, np.float32)
    y1 = y2 = 0.0
    for i in range(n):
        f = 300 * (4000 / 300) ** (i / n)
        r = 0.97
        th = 2 * np.pi * f / sr
        y = noise[i] * (1 - r) + 2 * r * np.cos(th) * y1 - r * r * y2
        y2, y1 = y1, y
        out[i] = y
    out *= env
    return out / (np.abs(out).max() + 1e-6) * 0.5


def main():
    cfg = json.load(open(sys.argv[1]))
    dst = sys.argv[2]
    S = build(cfg)
    total = sum(s[0] for s in S)
    marks, acc = [], 0.0
    for du, _, _ in S:
        marks.append(acc)
        acc += du
    nframes = int(round(total * FPS))
    tmp_video = dst + ".video.mp4"
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", tmp_video],
        stdin=subprocess.PIPE)
    for n in range(nframes):
        t = n / FPS
        k = max(i for i, m in enumerate(marks) if m <= t + 1e-9)
        du, fn, base = S[k]
        lt = t - marks[k]
        panel, spec, sc = fn(lt)
        spec = {**base, **{k_: v for k_, v in spec.items() if v is not None}}
        canvas = background(panel)
        # entrada de sección: el panel crece y hay un destello
        intro = ease(lt / 0.3)
        put_panel(canvas, panel, scale=sc * (1.08 - 0.08 * intro))
        canvas = draw_texts(canvas, spec, lt)
        progress_bar(canvas, t, total, marks)
        if lt < 0.1 and k > 0:
            canvas = cv2.addWeighted(canvas, 1 - (0.1 - lt) * 6, np.full_like(canvas, 255), (0.1 - lt) * 6, 0)
        enc.stdin.write(canvas.tobytes())
        if n % 150 == 0:
            print(f"{n}/{nframes}", flush=True)
    enc.stdin.close()
    enc.wait()

    # audio: música del MAIN desde el segundo 15 + whooshes en cada cambio de sección
    sr = 48000
    wh = whoosh(sr)
    sfx = np.zeros(int(total * sr) + sr, np.float32)
    for m in marks[1:]:
        i = int((m - 0.22) * sr)
        sfx[i:i + len(wh)] += wh
    sfx_path = dst + ".sfx.wav"
    import wave
    with wave.open(sfx_path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", tmp_video, "-ss", "15", "-i", cfg["music"], "-i", sfx_path,
         "-filter_complex",
         f"[1:a]atrim=0:{total},afade=t=in:d=0.4,afade=t=out:st={total - 1.2}:d=1.2,volume=0.9[m];"
         f"[2:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume=0.55[s];[m][s]amix=inputs=2:normalize=0[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total}",
         "-movflags", "+faststart", dst], check=True)
    import os
    os.remove(tmp_video)
    os.remove(sfx_path)
    print(f"{dst}: {total:.2f} s")


if __name__ == "__main__":
    main()
