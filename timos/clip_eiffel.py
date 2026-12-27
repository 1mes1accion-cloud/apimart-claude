"""Clip de prueba: Victor Lustig y la Torre Eiffel.
Uso: KOKORO_DIR=/ruta/modelos [VOZ=em_santa] python clip_eiffel.py salida.mp4
     python clip_eiffel.py --hoja hoja.png [t0 t1 n]   (hoja de fotogramas para revisar)
"""
import hashlib, math, os, random, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
import numpy as np
from PIL import Image
from pixel import *
from guion_eiffel import FRASES
import sonido

FPS = 24
TMP = os.environ.get("TIMOS_TMP", "/tmp/timos"); os.makedirs(TMP, exist_ok=True)

# ---------- voz y tiempos ----------
NARRADOR = os.environ.get("VOZ", "em_alex")
CACHE = f"{TMP}/voces-{hashlib.md5((NARRADOR + repr(FRASES)).encode()).hexdigest()[:8]}.npz"


def carga_voces():
    if not os.path.exists(CACHE):
        np.savez(CACHE, **sonido.voces(FRASES, os.environ["KOKORO_DIR"], NARRADOR))
    return dict(np.load(CACHE))


VOZ = carga_voces()
T, t0 = {}, 0.12
for i, _, _, pausa in FRASES:
    d = len(VOZ[i]) / sonido.SR
    T[i] = (t0, t0 + d); t0 += d + pausa
DUR = t0
TXT = {i: t for i, t, _, _ in FRASES}


def ini(i): return T[i][0]
def fin(i): return T[i][1]
def en(i, f): return T[i][0] + (T[i][1] - T[i][0]) * f


def boca(i, t):
    a, b = T[i]
    if not a <= t < b: return 0
    x = VOZ[i]; p = int((int(t * 12) / 12 - a) * sonido.SR); s = x[max(0, p):p + 2000]
    return cl(float(np.sqrt(np.mean(s ** 2))) * 6) if len(s) else 0


def parpadeo(t, f=0): return (t + f) % 2.7 < .12


# ---------- fondos ----------
@lru_cache(None)
def tejados(seed, w, h, base, cara, techo, luces, alt=(30, 60)):
    r = random.Random(seed); im = capa(w, h); d = lapiz(im); x = -10
    while x < w:
        aw, ah = r.randint(26, 44), r.randint(*alt); y = h - ah
        d.rectangle((x, y, x + aw, h), fill=C[cara])
        d.polygon([(x - 1, y), (x + 4, y - 12), (x + aw - 4, y - 12), (x + aw + 1, y)], fill=C[techo])
        for cx in range(x + 8, x + aw - 5, 13):
            d.rectangle((cx, y - 18, cx + 3, y - 12), fill=C[techo])
        for wy in range(y + 5, h - 4, 11):
            for wx in range(x + 5, x + aw - 5, 9):
                if r.random() < .55: d.rectangle((wx, wy, wx + 3, wy + 5), fill=C[luces if r.random() < .5 else techo])
        x += aw + r.randint(-2, 2)
    return im


@lru_cache(None)
def nube(seed, w, col):
    r = random.Random(seed); im = capa(w, 26); d = lapiz(im)
    for _ in range(9):
        x, rw = r.randint(0, w - 34), r.randint(16, 34); y = r.randint(4, 14)
        d.ellipse((x, y, x + rw, y + 11), fill=C[col])
    d.rectangle((0, 20, w, 26), fill=(0, 0, 0, 0)); a = np.array(im); a[19:] = 0
    return Image.fromarray(a)


@lru_cache(None)
def cielo(tipo):
    P = dict(ocaso=[(0, "navy"), (55, "dusk"), (110, "mag"), (155, "orange"), (195, "peach")], alba=[(0, "blue"), (50, "sky"), (105, "ice"), (150, "cream"), (190, "peach")],
             noche=[(0, "ink"), (60, "navy"), (130, "blue"), (190, "dusk")])[tipo]
    im = degradado(P); d = lapiz(im); r = random.Random(3)
    if tipo == "ocaso": d.ellipse((222, 96, 290, 164), fill=C["peach"]); d.ellipse((227, 101, 285, 159), fill=C["cream"])
    if tipo == "alba": d.ellipse((58, 70, 100, 112), fill=C["white"])
    if tipo != "alba":
        for _ in range(60 if tipo == "noche" else 26):
            d.point((r.randrange(W), r.randrange(80)), fill=C[r.choice(["cream", "sky", "white"])])
    return im


def suelo(im, y, a="choco", b="ink"):
    d = lapiz(im); d.rectangle((0, y, W, H), fill=C[a]); d.line((0, y, W, y), fill=C["brown"])
    for k, yy in enumerate((y + 5, y + 12, y + 21)): d.line((0, yy, W, yy), fill=C[b])
    return im


def pajaros(im, t, col="ink"):
    d = lapiz(im)
    for k in range(4):
        x, y = (t * 22 + k * 23 + 20) % (W + 60) - 30, 40 + k * 9 % 21 + 3 * math.sin(t * 2 + k); u = 2 if int(t * 7 + k) % 2 else -1
        d.line([(x - 4, y - u), (x, y), (x + 4, y - u)], fill=C[col])


@lru_cache(None)
def torre_c(h, claro="tan", medio="brown", osc="choco"): return contorno(ampl(torre(h, claro, medio, osc)))


def ampl(im):
    c = capa(im.width + 4, im.height + 4); c.alpha_composite(im, (2, 2)); return c


def paris(t, tipo="ocaso", h=180, tx=192, cam=0.0, base=188):
    im = cielo(tipo).copy()
    cn = dict(ocaso=("mag", "orange"), alba=("white", "white"), noche=("navy", "dusk"))[tipo]
    for k in range(4): pega(im, nube(k, 90, cn[k % 2]), (k * 120 + t * (4 + 2 * k)) % (W + 110) - 100, 24 + k * 19 + cam * .3)
    pajaros(im, t, "ink" if tipo != "alba" else "slate")
    lej = dict(ocaso=("dusk", "navy", "peach"), alba=("sky", "blue", "cream"), noche=("navy", "ink", "gold"))[tipo]
    cer = dict(ocaso=("choco", "ink", "gold"), alba=("slate", "blue", "gold"), noche=("ink", "coal", "gold"))[tipo]
    pega(im, tejados(5, 420, 96, 0, *lej, alt=(28, 52)), -10, base - 92 + cam * .5)
    tw = torre_c(h) if tipo != "noche" else torre_c(h, "gold", "tan", "brown")
    pega(im, tw, tx - tw.width // 2, base - h + cam)
    a = tejados(11, 140, 90, 0, *cer, alt=(24, 50)); b = tejados(19, 150, 90, 0, *cer, alt=(24, 50))
    pega(im, a, tx - 205 + (0 if tx == 192 else -40), base - 84 + cam); pega(im, b, tx + 78, base - 84 + cam)
    c2 = capa(W, H + 60); suelo(c2, 0); pega(im, c2, 0, base + cam)
    return im


# ---------- escenas ----------
def cae_cartel(im, t, t_caida, tx, y, extra=None):
    if t < t_caida: return 0
    k = rebote(t - t_caida, .6); s = cartel()
    pega(im, s, tx - s.width // 2, -60 + (y + 60) * k)
    return 1


def s_gancho(t):
    cam = 70 * (1 - sale(t, 1.7)); im = paris(t, cam=cam)
    tc = en("gancho1", .52); cae_cartel(im, t, tc, 192, 92)
    if t > ini("gancho2") + .55:
        k = sale(t - ini("gancho2") - .55, .35); g = t > fin("gancho2") - .1
        pega(im, busto("lustig", 0, "guiño" if g else False, -1 if not g else 0, "pillo"), 262, H - 134 * k)
        if g and t < fin("gancho2") + .3: destello(im, 262 + 74, H - 134 + 52, t)
    return tiembla(im, t, tc + .22)


def destello(im, x, y, t):
    d = lapiz(im); r = 3 + int(t * 12) % 3
    d.line((x - r, y, x + r, y), fill=C["white"]); d.line((x, y - r, x, y + r), fill=C["white"]); d.point((x, y), fill=C["gold"])


def tiembla(im, t, t0, a=4):
    if not t0 <= t < t0 + .25: return im
    q = int(a * (1 - (t - t0) / .25)) * (1 if int(t * FPS) % 2 else -1)
    c = Image.new("RGBA", im.size, C["ink"]); pega(c, im, q // 2, q); return c


@lru_cache(None)
def rayos(k, a, b):
    yy, xx = np.mgrid[:H, :W]; an = np.arctan2(yy - 150, xx - 290) + k * math.pi / 12 / 12
    m = (np.floor(an / (math.pi / 12)) % 2) == 0
    r = np.hypot(yy - 150, xx - 290); by = np.tile(BAYER, (H // 4, W // 4))
    im = np.where(m[..., None], np.array(C[a]), np.array(C[b])).astype(np.uint8)
    im[(r / 420) > by + .15] = C["ink"]
    return Image.fromarray(im)


def s_conde(t):
    im = rayos(int(t * 10) % 24, "wine", "mag").copy(); q = t - ini("conde")
    ts = en("noconde", .58); mal = t > ini("noconde")
    pega(im, busto("lustig", 0, parpadeo(t) or ("guiño" if t > ts + .35 else False), -1 if mal and t < ts else 0, "pillo" if mal else "normal"), 232 + 60 * (1 - sale(q + .1, .4)), H - 134)
    x = 24 - 150 * (1 - sale(q, .4))
    texto(im, x, 34, "CONDE", 16, "gold", sombra="ink"); texto(im, x, 58, "VICTOR", 24, "cream", sombra="ink"); texto(im, x, 90, "LUSTIG", 24, "cream", sombra="ink")
    if mal:
        k = cl((t - ini("noconde") - .25) / .2)
        if k > 0: d = lapiz(im); d.line((20, 46, 20 + 88 * k, 40), fill=C["red"], width=4)
    if t > ts:
        e = 1 + 1.4 * (1 - sale(t - ts, .16)); s = sello("ESTAFADOR", ang=8, esc=e); pega(im, s, 108 - s.width // 2, 146 - s.height // 2)
    return tiembla(im, t, ts + .1)


@lru_cache(None)
def cafe():
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im)
    for x in range(0, W, 12): d.line((x, 0, x, H), fill=C["choco"])
    for x0 in (14, 262):
        d.rectangle((x0, 18, x0 + 108, 150), fill=C["choco"]); v = cielo("ocaso").crop((100, 60, 200, 184)); im.paste(v, (x0 + 4, 22))
        im.alpha_composite(tejados(x0, 100, 60, 0, "dusk", "navy", "gold", (20, 40)), (x0 + 4, 86))
        d.line((x0 + 54, 20, x0 + 54, 150), fill=C["choco"], width=3); d.line((x0, 74, x0 + 108, 74), fill=C["choco"], width=3)
    for x in (68, 316):
        d.line((x, 0, x, 16), fill=C["gold"]); d.pieslice((x - 14, 10, x + 14, 34), 180, 360, fill=C["gold"]); d.ellipse((x - 4, 20, x + 4, 27), fill=C["white"])
    return tinte(im, "choco", .35)


@lru_cache(None)
def diario_grande():
    c = capa(214, 134); d = lapiz(c)
    d.rectangle((1, 1, 212, 132), fill=C["cream"]); d.rectangle((106, 1, 107, 132), fill=C["sand"])
    d.rectangle((8, 6, 205, 8), fill=C["choco"])
    texto(c, 107, 12, "LA TORRE EIFFEL", 8, "ink", None, True); texto(c, 107, 25, "SE OXIDA", 16, "ink", None, True); d.line((8, 47, 205, 47), fill=C["tan"])
    d.rectangle((12, 52, 74, 124), fill=C["peach"], outline=C["choco"]); c.alpha_composite(torre(68), (43 - torre(68).width // 2, 55))
    for x, y in ((38, 80), (47, 92), (36, 101), (43, 70), (52, 108)): d.rectangle((x, y, x + 2, y + 1), fill=C["orange"])
    for x0 in (82, 146):
        for y in range(53, 128, 4):
            if not (62 <= y <= 92): d.line((x0, y, x0 + 54 - (y * 5 + x0) % 11, y), fill=C["grey"])
    texto(c, 144, 62, "CUESTA UNA", 8, "wine", None, True); texto(c, 144, 76, "FORTUNA", 16, "wine", None, True)
    return contorno(c)


def mano(flip=False):
    c = capa(20, 34); d = lapiz(c)
    for k in range(4): d.rectangle((3, 3 + k * 7, 15 - k % 2, 8 + k * 7), fill=C["skin"]); d.line((3, 8 + k * 7, 14, 8 + k * 7), fill=C["skin2"])
    c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if flip else c


def s_diario(t):
    im = cafe().copy(); a, b = T["diario"]; q = t - a
    baja = sale(t - (b - .35), .35); g = t > b - .35
    ojos = [-1, 0, 1, 0][int(t * 3) % 4] if not g else 0
    pega(im, busto("lustig", 0, parpadeo(t), ojos, "pillo" if g else "normal"), 132, 22 + 50 * (1 - sale(q + .15, .4)))
    y = 84 + 62 * baja + 140 * (1 - sale(q + .15, .4)) + (1 if int(t * 3) % 5 == 0 else 0)
    pega(im, diario_grande(), 85, y); pega(im, mano(), 76, y + 34); pega(im, mano(True), 288, y + 34)
    k = cl((t - en("diario", .62)) / .35)
    if k > 0 and not g:
        d = lapiz(im); d.arc((85 + 82, y + 54, 85 + 206, y + 98), -90, -90 + 360 * k, fill=C["red"], width=3)
    if g: destello(im, 212, 78, t); destello(im, 172, 78, t + .1)
    return im


@lru_cache(None)
def mesa():
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); r = random.Random(4)
    for y in range(0, H, 27):
        d.line((0, y, W, y), fill=C["choco"], width=2); d.line((0, y + 2, W, y + 2), fill=C["tan"])
        for _ in range(9): x = r.randrange(W); d.line((x, y + r.randint(6, 23), x + r.randint(10, 50), y + r.randint(6, 23)) if 0 else (x, y + 12, x + r.randint(10, 50), y + 12 + 0), fill=C["choco"])
    d.ellipse((318, 22, 366, 70), fill=C["choco"]); d.ellipse((316, 18, 362, 64), fill=C["cream"]); d.ellipse((322, 24, 356, 58), fill=C["ice"]); d.ellipse((327, 29, 351, 53), fill=C["choco"]); d.ellipse((330, 31, 346, 44), fill=C["brown"])
    for x, y, a in ((14, 30, 12), (22, 96, -9)): p = periodico(["TORRE"], 60, 66); pega(im, gira(p, a), x, y)
    d.line((330, 100, 352, 178), fill=C["ink"], width=5); d.line((331, 100, 352, 176), fill=C["blue"], width=3); d.polygon([(349, 176), (355, 175), (355, 186)], fill=C["gold"])
    return luz(im, 192, 96, 120, "choco", 120)


LINEAS = [("REPÚBLICA FRANCESA", 14, "wine"), ("MINISTERIO DE CORREOS", 28, "ink"), ("Y TELÉGRAFOS", 40, "ink"), ("CARGO:", 66, "grey"), ("SUBDIRECTOR", 78, "ink"), ("NOMBRE:", 98, "grey"), ("V. LUSTIG", 110, "ink")]
T_TECLAS = []


def s_papel(t):
    im = mesa().copy(); a, b = T["papel"]; q = t - a + .1
    c = capa(206, 176); d = lapiz(c); d.rectangle((3, 3, 204, 175), fill=C["tan"]); d.rectangle((1, 1, 202, 173), fill=C["white"]); d.rectangle((6, 6, 197, 168), outline=C["sand"])
    n = int(cl(q / ((b - a) * .78)) * sum(len(l[0]) for l in LINEAS))
    for s, y, col in LINEAS:
        v = s[:max(0, n)]; n -= len(s)
        if v: texto(c, 101 - ancho(s) // 2 if y < 60 else 18, y, v, 8, col, None)
        if v and len(v) < len(s): d.rectangle((((101 - ancho(s) // 2) if y < 60 else 18) + ancho(v) + 2, y + 2, ((101 - ancho(s) // 2) if y < 60 else 18) + ancho(v) + 8, y + 9), fill=C["ink"])
    ts = b - .3
    if t > ts:
        d.ellipse((132, 88, 190, 146), outline=C["red"], width=3); d.ellipse((139, 95, 183, 139), outline=C["red"]); c.alpha_composite(torre(34, "red", "red", "red"), (161 - torre(34).width // 2, 100))
    pega(im, contorno(c), 89, 12 + 180 * (1 - sale(q + .1, .35)))
    if ts - .25 < t < ts + .3:
        k = sale(t - ts + .25, .25) if t < ts else 1 - sale(t - ts, .3) * 1.4
        s = capa(44, 70); e = lapiz(s); e.ellipse((14, 1, 30, 18), fill=C["wine"]); e.rectangle((18, 16, 26, 44), fill=C["red"]); e.rectangle((4, 44, 40, 56), fill=C["tan"]); e.rectangle((2, 56, 42, 62), fill=C["choco"])
        pega(im, contorno(s), 228, -70 + 128 * k)
    return tiembla(im, t, ts, 5)


PUNTOS = [(58, 88), (120, 132), (262, 40), (322, 92), (286, 146)]


@lru_cache(None)
def mapa():
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); r = random.Random(12)
    for _ in range(46):
        x, y, a = r.randrange(W), r.randrange(H), r.choice([0, 25, 60, 90, 120, 150]); l = r.randint(40, 130)
        d.line((x, y, x + l * math.cos(math.radians(a)), y + l * math.sin(math.radians(a))), fill=C["sand"], width=r.choice([1, 1, 2]))
    for k in (62, 34): d.ellipse((192 - k * 1.2, 92 - k, 192 + k * 1.2, 92 + k), outline=C["sand"], width=2)
    sena = [(-5, 170), (60, 150), (92, 112), (128, 96), (178, 104), (228, 112), (262, 96), (300, 62), (390, 40)]
    d.line(sena, fill=C["blue"], width=15, joint="curve"); d.line(sena, fill=C["sky"], width=11, joint="curve")
    for x in (108, 152, 204, 246): d.rectangle((x, 90, x + 4, 122), fill=C["tan"])
    for x, y, rr in ((40, 90, 16), (345, 140, 20), (210, 24, 10)): d.ellipse((x - rr, y - rr * .7, x + rr, y + rr * .7), fill=C["mint"], outline=C["green"])
    pega(im, torre_c(46), 128, 112 - 46); texto(im, 12, 14, "PARÍS", 16, "wine", "cream")
    d.rectangle((0, 0, W - 1, H - 1), outline=C["tan"], width=5)
    return im


def s_cita(t):
    im = mapa().copy(); d = lapiz(im); a, b = T["cita"]; o = (196, 78)
    for k, (x, y) in enumerate(PUNTOS):
        q = cl((t - a - .1 - k * .22) / .75); q = q * q * (3 - 2 * q)
        px, py = lambda u: o[0] + (x - o[0]) * u, lambda u: o[1] + (y - o[1]) * u - 26 * math.sin(math.pi * u)
        for u in np.arange(0, q, .05): d.rectangle((px(u), py(u), px(u) + 1, py(u) + 1), fill=C["wine"])
        if q >= 1:
            pega(im, contorno(persona("abcea"[k] if k < 4 else "poisson").crop((8, 0, 44, 28))), x - 18, y - 30 - 4 * abs(math.sin(cl((t - a - .85 - k * .22) / .3) * math.pi)))
            pega(im, sobre(), x - 13, y - 4)
        elif q > 0: pega(im, sobre(), px(q) - 13, py(q) - 9)
    d.ellipse((o[0] - 5, o[1] - 5, o[0] + 5, o[1] + 5), fill=C["red"], outline=C["ink"])
    return im


@lru_cache(None)
def salon(ventana=True):
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im)
    for y in range(0, 130, 14):
        for x in range((y // 14 % 2) * 8, W, 16): d.point([(x, y + 3), (x - 1, y + 4), (x + 1, y + 4), (x, y + 5)], fill=C["mag"])
    d.rectangle((0, 0, W, 7), fill=C["gold"]); d.rectangle((0, 8, W, 10), fill=C["tan"])
    d.rectangle((0, 122, W, 186), fill=C["choco"]); d.line((0, 122, W, 122), fill=C["gold"]); d.line((0, 125, W, 125), fill=C["tan"])
    for x in range(6, W, 54): d.rectangle((x, 131, x + 44, 178), outline=C["brown"]); d.rectangle((x + 3, 134, x + 41, 175), outline=C["ink"])
    if ventana:
        d.rectangle((14, 20, 78, 118), fill=C["gold"]); im.paste(cielo("noche").crop((60, 30, 118, 122)), (17, 23)); pega(im, torre_c(74, "gold", "tan", "brown"), 25, 42)
        d.line((46, 20, 46, 118), fill=C["gold"]); d.line((14, 60, 78, 60), fill=C["gold"])
        for s, x in ((1, 8), (-1, 84)): d.polygon([(x, 14), (x + s * 20, 14), (x + s * 12, 60), (x + s * 3, 122), (x - s * 4, 122)], fill=C["red"]); d.line((x + s * 6, 16, x + s * 3, 120), fill=C["wine"], width=2)
        d.rectangle((2, 12, 92, 16), fill=C["gold"])
    d.rectangle((0, 186, W, H), fill=C["brown"]); d.rectangle((0, 188, W, 190), fill=C["tan"])
    for x in range(0, W, 24): d.polygon([(x, 194), (x + 8, 190), (x + 16, 194), (x + 8, 198)], fill=C["wine"])
    return im


def lampara(im, x, t):
    d = lapiz(im); s = round(math.sin(t * 1.5) * 2); d.line((x, 8, x + s, 24), fill=C["gold"]); x += s
    d.polygon([(x - 34, 30), (x + 34, 30), (x + 18, 38), (x - 18, 38)], fill=C["gold"]); d.line((x - 34, 30, x + 34, 30), fill=C["cream"])
    for k in range(-32, 33, 16): d.rectangle((x + k - 1, 24, x + k + 1, 29), fill=C["white"]); d.point((x + k, 22 - (int(t * 8 + k) % 2)), fill=C["peach"])
    for k in range(-15, 16, 6): d.rectangle((x + k, 38, x + k + 1, 41 + (k % 4)), fill=C["ice"])


def s_oferta(t):
    a, b = T["oferta"]; im = salon().copy(); lampara(im, 292, t); d = lapiz(im)
    # caballete con el plano
    d.line((142, 60, 128, 186), fill=C["tan"], width=3); d.line((196, 60, 210, 186), fill=C["tan"], width=3)
    d.rectangle((126, 48, 212, 142), fill=C["tan"]); d.rectangle((129, 51, 209, 139), fill=C["blue"])
    for x in range(133, 209, 8): d.line((x, 51, x, 139), fill=C["navy"])
    for y in range(55, 139, 8): d.line((129, y, 209, y), fill=C["navy"])
    tw = torre(80, "white", "ice", "sky"); k = cl((t - en("oferta", .12)) / .5)
    # la torre del plano se desmonta en trozos
    for j in range(4):
        y0 = j * 20; tr = tw.crop((0, y0, tw.width, y0 + 20 + (j == 3))); pega(im, tr, 169 - tw.width // 2 + (0, 7, -6, 4)[j] * k, 55 + y0 - (3 - j) * 2 * 0 + 0)
    n = int(7000 * sale(t - en("oferta", .34), .8)) if t > en("oferta", .34) else 0
    if n: texto(im, 170, 36, f"{n:,}".replace(",", ".") + " T", 16, "gold", centro=True, sombra="ink")
    pega(im, persona("lustig", "senala", brazo=3 if int(t * 4) % 3 == 0 else 0), 74, 116)
    for j, w in enumerate(("poisson", "b", "a", "c")):
        x = 222 + j * 38; salto = 0
        q = t - en("oferta", .74) - j * .1
        if 0 < q < .3: salto = 7 * math.sin(q / .3 * math.pi)
        d.rectangle((x + 32, 146, x + 35, 186), fill=C["gold"]); d.rectangle((x + 12, 170, x + 35, 173), fill=C["gold"]); d.rectangle((x + 13, 173, x + 15, 186), fill=C["tan"])
        pega(im, persona(w, "sentado", izq=True), x, 116 - salto)
        if q > 0: texto(im, x + 20, 100 - 4 * sale(q, .2), "!", 8, "gold")
    return im


def s_silencio(t):
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); a, b = T["silencio"]
    im.alpha_composite(luz(Image.new("RGBA", (W, H), C["dusk"]), 192, 100, 62, "ink", 60)); d = lapiz(im)
    for k, (x, y) in enumerate(((30, 60), (72, 118), (48, 160), (326, 52), (300, 110), (340, 150))):
        if parpadeo(t, k * .43) or t < a + k * .07: continue
        m = 1 if x < 192 else -1
        for e in (0, 13): d.rectangle((x + e, y, x + e + 8, y + 5), fill=C["white"]); d.rectangle((x + e + 3 + m * 2, y + 1, x + e + 5 + m * 2, y + 4), fill=C["ink"])
    pega(im, busto("lustig", boca("silencio", t) * .6, parpadeo(t), [-1, 1][int((t - a) * 1.6) % 2], "pillo"), 132, H - 138)
    h = capa(34, 60); e = lapiz(h); e.rectangle((13, 2, 19, 30), fill=C["skin"]); e.line((19, 4, 19, 30), fill=C["skin2"]); e.rectangle((14, 3, 17, 6), fill=C["cream"]); e.rectangle((7, 26, 28, 42), fill=C["skin"])
    for y in (31, 36): e.line((20, y, 28, y), fill=C["skin2"])
    e.rectangle((8, 42, 27, 46), fill=C["white"]); e.rectangle((6, 46, 29, 58), fill=C["slate"])
    pega(im, contorno(h), 176, H - 138 + 74 + 60 * (1 - sale(t - a - .05, .3)))
    if t > a + .2:
        for k in range(3): texto(im, 246 + k * 17 , 66 - k * 11 + 2 * math.sin(t * 6 + k), "SHH"[k], 16, "cream")
    return im


@lru_cache(None)
def mar():
    im = degradado([(0, "sky"), (70, "blue"), (190, "navy")]); return im


def s_pica(t):
    im = mar().copy(); d = lapiz(im); a, b = T["pica"]; q = t - a
    for k in range(5): x = 40 + k * 80 + 10 * math.sin(t + k); d.polygon([(x, 0), (x + 16, 0), (x - 14, 130), (x - 40, 130)], fill=C["sky"] if 0 else C["blue"])
    for k in range(16): y = (H + 10 - (t * (28 + k % 4 * 9) + k * 37) % (H + 20)); x = (k * 53) % W + 3 * math.sin(t * 3 + k); r = 1 + k % 3; d.ellipse((x - r, y - r, x + r, y + r), outline=C["ice"])
    for k in range(3):
        x = (W + 40 - (t * (24 + 8 * k) + k * 150) % (W + 80)); y = 62 + k * 38; d.ellipse((x, y, x + 18, y + 8), fill=C["orange"]); d.polygon([(x + 16, y + 4), (x + 24, y), (x + 24, y + 8)], fill=C["orange"]); d.point((x + 4, y + 3), fill=C["ink"])
    pic = t > en("pica", .30)
    pega(im, busto("poisson", .9 if pic else 0, False, 1, "susto" if pic else "normal"), 92, H - 134 + 60 * (1 - sale(q + .1, .3)))
    yb = 88 * sale(q + .15, .45) + 3 * math.sin(t * 5); xb = 262
    d = lapiz(im); d.line((xb, 0, xb, yb - 6), fill=C["white"]); d.arc((xb - 14, yb - 14, xb, yb + 10), 0, 200, fill=C["grey"], width=3); d.line((xb, yb - 8, xb, yb), fill=C["grey"], width=2)
    pega(im, torre_c(58), xb - 26, yb - 2)
    if pic: texto(im, 214, 62, "!", 24, "gold")
    if t > b - .15:
        k = sale(t - b + .15, .2); texto(im, 12, -20 + 32 * k, "«POISSON» = «PEZ»", 16 if 0 else 8, "cream"); texto(im, 12, -20 + 45 * k, "(EN FRANCÉS)", 8, "ice")
    return im


def s_soborno(t):
    a, b = T["soborno"]; im = salon(False).copy(); lampara(im, 192, t); d = lapiz(im)
    d.rectangle((160, 44, 224, 186), fill=C["gold"]); d.rectangle((164, 48, 220, 186), fill=C["brown"]); d.rectangle((170, 56, 188, 110), outline=C["choco"], width=2); d.rectangle((196, 56, 214, 110), outline=C["choco"], width=2); d.rectangle((170, 120, 188, 176), outline=C["choco"], width=2); d.rectangle((196, 120, 214, 176), outline=C["choco"], width=2); d.line((192, 48, 192, 186), fill=C["choco"]); d.rectangle((194, 116, 196, 120), fill=C["gold"])
    pega(im, persona("lustig", "senala"), 78, 116); pega(im, persona("poisson", "senala", izq=True, brazo=4 if int(t * 6) % 2 else 0), 250, 116)
    for k in range(9):
        q = (t - a - .15 - k * .14) / .55
        if 0 < q < 1: pega(im, gira(billete(), (k * 40 + t * 200) // 30 * 30), 246 - 130 * q, 128 - 48 * math.sin(math.pi * q) + (k % 3) * 5)
    n = sum(t > a + .7 + k * .14 for k in range(9))
    for k in range(n): pega(im, billete(), 52 + (k % 2) * 3, 172 - k * 4)
    ts = en("soborno", .62)
    if t > ts:
        q = sale(t - ts, .6); s = sobre("SOBORNO", 66); pega(im, s, 236 - 110 * q, 118 - 60 * math.sin(math.pi * q * .5))
        if q >= 1: destello(im, 192, 56, t); destello(im, 128, 72, t + .2)
    return im


@lru_cache(None)
def montes(seed, col, nieve, alt):
    r = random.Random(seed); im = capa(800, 140); d = lapiz(im); x = -30
    while x < 800:
        h = r.randint(*alt); w = h; d.polygon([(x, 140), (x + w, 140 - h), (x + 2 * w, 140)], fill=C[col])
        if nieve: d.polygon([(x + w, 140 - h), (x + w - h // 4, 140 - h + h // 4), (x + w - 3, 140 - h + h // 5), (x + w + 4, 140 - h + h // 4 + 3), (x + w + h // 4, 140 - h + h // 4)], fill=C[nieve])
        x += int(w * r.uniform(.7, 1.2))
    return im


@lru_cache(None)
def tren():
    im = capa(330, 64); d = lapiz(im)
    for k in range(3):
        x = 2 + k * 78; d.rectangle((x, 12, x + 72, 48), fill=C["wine"]); d.rectangle((x - 1, 8, x + 73, 13), fill=C["choco"]); d.line((x, 38, x + 72, 38), fill=C["gold"]); d.line((x + 72, 44, x + 78, 44), fill=C["slate"], width=3)
        for w in range(4): d.rectangle((x + 6 + w * 16, 18, x + 17 + w * 16, 32), fill=C["gold"]); d.rectangle((x + 6 + w * 16, 18, x + 17 + w * 16, 20), fill=C["cream"])
        for w in (12, 26, 46, 60): d.ellipse((x + w - 6, 46, x + w + 6, 58), fill=C["slate"]); d.ellipse((x + w - 2, 50, x + w + 2, 54), fill=C["grey"])
    x = 238; d.rectangle((x, 6, x + 28, 48), fill=C["coal"]); d.rectangle((x + 6, 12, x + 20, 26), fill=C["gold"]); d.rectangle((x - 3, 2, x + 32, 7), fill=C["ink"]); d.rectangle((x + 28, 20, x + 80, 46), fill=C["slate"]); d.line((x + 28, 21, x + 80, 21), fill=C["grey"])
    for q in (40, 56): d.rectangle((x + q, 20, x + q + 2, 46), fill=C["gold"])
    d.rectangle((x + 64, 4, x + 73, 20), fill=C["ink"]); d.rectangle((x + 62, 2, x + 75, 6), fill=C["wine"]); d.ellipse((x + 76, 24, x + 86, 36), fill=C["cream"]); d.polygon([(x + 80, 46), (x + 90, 58), (x + 74, 58)], fill=C["wine"])
    for w in (10, 34, 56): d.ellipse((x + w - 9, 40, x + w + 9, 58), fill=C["wine"]); d.ellipse((x + w - 5, 44, x + w + 5, 54), fill=C["coal"])
    # Lustig en la ventanilla
    d.rectangle((174, 24, 181, 32), fill=C["skin"]); d.rectangle((173, 19, 182, 23), fill=C["slate"]); d.line((171, 24, 184, 24), fill=C["ink"]); d.line((176, 30, 181, 30), fill=C["ink"])
    return contorno(im)


def s_tren(t):
    q = t - ini("viena") + .2; im = cielo("noche").copy(); d = lapiz(im); d.ellipse((286, 22, 320, 56), fill=C["cream"]); d.ellipse((300, 30, 306, 36), fill=C["sand"]); d.ellipse((294, 42, 298, 46), fill=C["sand"])
    pega(im, montes(2, "blue", "ice", (60, 105)), -20 - q * 14, 40); pega(im, montes(5, "navy", None, (34, 60)), -60 - q * 40, 48)
    suelo(im, 178, "coal"); d = lapiz(im); d.line((0, 176, W, 176), fill=C["grey"])
    for x in range(-20, W + 20, 12): xx = x - (q * 170) % 12; d.rectangle((xx, 178, xx + 6, 180), fill=C["brown"])
    x = -210 + 150 * q; y = 118 + (int(q * 9) % 2)
    for k in range(12): r = 4 + k; px = x + 306 - k * 13 - (q * 60) % 13; py = 112 - k * 4 + 2 * math.sin(k + q * 5); d.ellipse((px - r, py - r, px + r, py + r), fill=C["grey" if k % 2 else "slate"])
    pega(im, tren(), x, y)
    for k in range(5): xx = (k * 97 - q * 420) % (W + 60) - 30; d.rectangle((xx, 100, xx + 3, 186), fill=C["ink"]); d.rectangle((xx - 9, 104, xx + 12, 106), fill=C["ink"])
    s = capa(70, 24); e = lapiz(s); e.rectangle((1, 1, 68, 22), fill=C["blue"]); e.rectangle((3, 3, 66, 20), outline=C["white"]); e.text((15, 8), "VIENA", font=fuente(8), fill=C["white"]); pega(im, contorno(s), 18, 16)
    return im


TITULARES = [["HOY:", "NADA"], ["ÓPERA:", "GRAN ÉXITO"], ["MAÑANA:", "LLUVIA"], ["SIGUE SIN", "PASAR NADA"]]


def t_diarios(): return [en("viena", .5) + .08 + k * .42 for k in range(4)]


def s_diarios(t):
    im = mesa().copy()
    for k, tt in enumerate(t_diarios()):
        if t < tt: continue
        q = sale(t - tt, .2); p = periodico(TITULARES[k], 124, 118); p = gira(p, (-7, 5, -3, 4)[k], 1)
        pega(im, p, 192 - p.width // 2 + (-46, 40, -12, 8)[k], 92 - p.height // 2 + (0, 4, -4, 2)[k] - 130 * (1 - q))
    return im


@lru_cache(None)
def alcoba():
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im)
    for x in range(0, W, 16): d.rectangle((x, 0, x + 6, H), fill=C["coal"])
    d.rectangle((262, 24, 346, 122), fill=C["choco"]); im.paste(cielo("noche").crop((40, 20, 116, 110)), (266, 28)); pega(im, torre_c(80, "gold", "tan", "brown"), 283, 38); d.line((304, 24, 304, 122), fill=C["choco"], width=2); d.line((262, 74, 346, 74), fill=C["choco"], width=2)
    d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["brown"])
    d.rectangle((44, 92, 48, 152), fill=C["gold"]); d.polygon([(30, 92), (62, 92), (54, 66), (38, 66)], fill=C["cream"]); d.rectangle((26, 152, 66, 156), fill=C["tan"])
    return luz(im, 150, 80, 150, "ink", 200)


def s_nada(t):
    im = alcoba().copy(); a, b = T["nada"]; q = t - a; h = cl((t - en("nada", .55)) / (b - en("nada", .55) + .2))
    y = H - 142 + 14 * h
    pega(im, busto("poisson", 0, parpadeo(t, .6), -1 if int(t * 1.4) % 2 else 1, "pena", t > en("nada", .5)), 118, y)
    for k in range(2):
        z = (t * .9 + k * .5) % 1
        if t > en("nada", .3): d = lapiz(im); xx, yy = 118 + (30, 92)[k], y + 46 + 34 * z; d.line((xx, yy, xx, yy + 3), fill=C["ice"], width=2); d.point((xx, yy - 1), fill=C["white"])
    c = capa(96, 62); d = lapiz(c); d.rectangle((1, 1, 94, 60), fill=C["cream"]); d.rectangle((4, 4, 91, 57), outline=C["sand"]); texto(c, 48, 7, "RECIBO", 8, "wine", None, True); d.line((10, 20, 85, 20), fill=C["tan"]); texto(c, 9, 25, "1 TORRE", 8, "ink", None); texto(c, 9, 40, "(USADA)", 8, "grey", None)
    pega(im, gira(contorno(c), -5), 212, 104 + 90 * (1 - sale(q - .5, .35)))
    pega(im, mano(True), 290, 126 + 90 * (1 - sale(q - .5, .35)))
    return im


def s_vuelta(t):
    a, b = T["vuelta"]; a2, b2 = T["otravez"]; im = paris(t, "alba", h=168, tx=262); q = t - a + .2
    tc = en("otravez", .55); cae_cartel(im, t, tc, 262, 78)
    tope = 96; x = min(tope, -40 + 62 * q); anda = x < tope
    pega(im, maleta(), x + 24, 157 + (int(t * 8) % 2 if anda else 0)); pega(im, persona("lustig", "anda" if anda else "pie", int(t * 8)), x, 116)
    ts = b2 + .02
    if t > ts:
        e = 1 + 1.4 * (1 - sale(t - ts, .16)); s = sello("OTRA VEZ", ang=10, esc=e); pega(im, s, 272 - s.width // 2, 153 - s.height // 2)
    im = tiembla(tiembla(im, t, tc + .22), t, ts + .1)
    t_iris = b2 + .75
    if t > t_iris:
        q = t - t_iris; r = 300 * (1 - sale(q, .45)) + 24 if q < .5 else 24 if q < .72 else max(0, 24 - (q - .72) * 260)
        im = luz(im, x + 27, 133, r, "ink", 1)
    return im


def tramo(*ids): return ini(ids[0]) - .12


ESCENAS = [(0, s_gancho), (tramo("conde"), s_conde), (tramo("diario"), s_diario), (tramo("papel"), s_papel), (tramo("cita"), s_cita), (tramo("oferta"), s_oferta), (tramo("silencio"), s_silencio), (tramo("pica"), s_pica),
           (tramo("soborno"), s_soborno), (tramo("viena"), s_tren), (en("viena", .5), s_diarios), (tramo("nada"), s_nada), (tramo("vuelta"), s_vuelta)]


def subtitulo(im, t):
    for i, (a, b) in T.items():
        if a - .02 <= t < b + .12:
            pal = TXT[i].split(); lineas, l = [], ""
            maxc = 44
            if len(TXT[i]) > maxc: maxc = max(24, min(44, len(TXT[i]) // 2 + 6))
            for w in pal:
                if len(l) + len(w) + 1 > maxc: lineas.append(l); l = w
                else: l = (l + " " + w).strip()
            lineas.append(l); vis = int(cl((t - a + .12) / (b - a) * 1.04) * len(TXT[i])) + 3
            y = 196 - 7 * (len(lineas) - 1); n = 0
            for ln in lineas:
                x = W // 2 - ancho(ln) // 2; s = ""
                for w in ln.split(" "):
                    if n <= vis: s += w + " "
                    n += len(w) + 1
                if s:
                    s = s.rstrip(); c = Image.new("RGBA", (ancho(s) + 8, 13), C["ink"]); lapiz(c).text((4, 3), s, font=fuente(8), fill=C["gold" if TXT[i][0] == "«" else "white"])
                    pega(im, c, x - 4, y - 2)
                y += 13
            return


def cuadro(n):
    t = n / FPS; k = max(j for j, (a, _) in enumerate(ESCENAS) if a <= t); im = ESCENAS[k][1](t)
    q = (t - ESCENAS[k][0]) / .2
    if k and q < 1:
        ant = np.array(ESCENAS[k - 1][1](t)); a = np.array(im); by = np.tile(np.kron(BAYER, np.ones((4, 4))), (H // 16 + 1, W // 16 + 1))[:H, :W]; m = by >= q; a[m] = ant[m]; im = Image.fromarray(a)
    subtitulo(im, t)
    return im.convert("RGB")


def crudo(n): return cuadro(n).resize((W * ESC, H * ESC), Image.NEAREST).tobytes()


def efectos():
    e = [(en("gancho1", .52) + .2, "golpe", 1), (en("gancho1", .52) + .42, "golpe", .4), (ini("gancho2") + .5, "zas", 1), (fin("gancho2") - .05, "brillo", 1), (ini("conde"), "zas", 1), (ini("noconde") + .22, "tacha", 1.2), (en("noconde", .58) + .1, "sello", 1.4),
         (ini("diario") - .1, "papel", 1.2), (en("diario", .62), "tacha", .9), (fin("diario") - .3, "brillo", .9), (fin("papel") - .3, "sello", 1.5), (en("oferta", .34) + .8, "moneda", .8), (en("oferta", .74), "pop", 1), (en("oferta", .74) + .1, "pop", 1), (en("oferta", .74) + .2, "pop", 1),
         (ini("pica"), "burbujas", 1), (en("pica", .3), "pop", 1.3), (fin("pica") - .1, "burbujas", .8), (en("soborno", .62), "zas", 1), (en("soborno", .62) + .6, "moneda", 1), (ini("viena") - .05, "tren", .8), (ini("viena") + .1, "silbato", .8),
         (ini("nada") + .5, "papel", 1), (en("otravez", .55) + .2, "golpe", 1), (en("otravez", .55) + .42, "golpe", .4), (fin("otravez") + .12, "sello", 1.5), (fin("otravez") + 1.52, "pop", 1)]
    n = sum(len(l[0]) for l in LINEAS); d = (fin("papel") - ini("papel")) * .78
    e += [(ini("papel") - .1 + d * k / n, "tecla", .8 + .4 * (k % 3 == 0)) for k in range(0, n, 2)]
    e += [(ini("cita") + .1 + k * .22, "zas", .6) for k in range(5)] + [(ini("cita") + .85 + k * .22, "pop", .8) for k in range(5)]
    e += [(ini("soborno") + .15 + k * .14, "papel", .7) for k in range(9)] + [(x, "papel", 1.4) for x in t_diarios()]
    e += [(ini("vuelta") + k * .25, "paso", 1) for k in range(8)]
    return e


if __name__ == "__main__":
    if sys.argv[1] == "--hoja":
        a, b, n = (float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 3 else (0, DUR - .05, 24)
        esc = 1 if n > 12 else 2; col = 4 if n > 12 else 2 if n > 1 else 1
        hoja = Image.new("RGB", (col * (W * esc + 4), math.ceil(n / col) * (H * esc + 4)))
        for k in range(n):
            t = a + (b - a) * k / max(1, n - 1); hoja.paste(cuadro(int(t * FPS)).resize((W * esc, H * esc), Image.NEAREST), ((k % col) * (W * esc + 4), k // col * (H * esc + 4)))
        hoja.save(sys.argv[2]); print("duración", round(DUR, 2), {k: round(v[0], 2) for k, v in T.items()}); sys.exit()
    import soundfile as sf
    sf.write(f"{TMP}/mezcla.wav", sonido.mezcla([(T[i][0], VOZ[i]) for i in T], efectos(), DUR, [(ini("silencio") - .05, fin("silencio") + .35)], fin("otravez") + 1.1), sonido.SR)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * ESC}x{H * ESC}", "-r", str(FPS), "-i", "-", "-i", f"{TMP}/mezcla.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-movflags", "+faststart", "-shortest", sys.argv[1]], stdin=subprocess.PIPE)
    with Pool() as p:
        for f in p.imap(crudo, range(int(DUR * FPS)), chunksize=8): ff.stdin.write(f)
    ff.stdin.close(); sys.exit(ff.wait())
