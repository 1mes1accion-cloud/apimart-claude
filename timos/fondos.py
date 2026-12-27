"""Piezas de fondo compartidas entre episodios."""
import math, random
from functools import lru_cache
from pixel import *

FPS = 24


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
def torre_c(h, claro="tan", medio="brown", osc="choco"): return contorno(ampl(torre(h, claro, medio, osc)))


def ampl(im):
    c = capa(im.width + 4, im.height + 4); c.alpha_composite(im, (2, 2)); return c


def parpadeo(t, f=0): return (t + f) % 2.7 < .12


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


def paris(t, tipo="ocaso", h=180, tx=192, cam=0.0, base=188):
    im = cielo(tipo).copy()
    cn = dict(ocaso=("mag", "orange"), alba=("white", "white"), noche=("navy", "dusk"))[tipo]
    for k in range(4): pega(im, nube(k, 90, cn[k % 2]), (k * 120 + t * (4 + 2 * k)) % (W + 110) - 100, 24 + k * 19 + cam * .3)
    pajaros(im, t, "ink" if tipo != "alba" else "slate")
    lej = dict(ocaso=("dusk", "navy", "peach"), alba=("sky", "blue", "cream"), noche=("navy", "ink", "gold"))[tipo]
    cer = dict(ocaso=("choco", "ink", "gold"), alba=("slate", "blue", "gold"), noche=("ink", "coal", "gold"))[tipo]
    pega(im, tejados(5, 420, 96, 0, *lej, alt=(28, 52)), -10, base - 92 + cam * .5)
    if h: tw = torre_c(h) if tipo != "noche" else torre_c(h, "gold", "tan", "brown"); pega(im, tw, tx - tw.width // 2, base - h + cam)
    a = tejados(11, 140, 90, 0, *cer, alt=(24, 50)); b = tejados(19, 150, 90, 0, *cer, alt=(24, 50))
    pega(im, a, tx - 205 + (0 if tx == 192 else -40), base - 84 + cam); pega(im, b, tx + 78, base - 84 + cam)
    c2 = capa(W, H + 60); suelo(c2, 0); pega(im, c2, 0, base + cam)
    return im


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


@lru_cache(None)
def mar():
    im = degradado([(0, "sky"), (70, "blue"), (190, "navy")]); return im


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


@lru_cache(None)
def alcoba():
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im)
    for x in range(0, W, 16): d.rectangle((x, 0, x + 6, H), fill=C["coal"])
    d.rectangle((262, 24, 346, 122), fill=C["choco"]); im.paste(cielo("noche").crop((40, 20, 116, 110)), (266, 28)); pega(im, torre_c(80, "gold", "tan", "brown"), 283, 38); d.line((304, 24, 304, 122), fill=C["choco"], width=2); d.line((262, 74, 346, 74), fill=C["choco"], width=2)
    d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["brown"])
    d.rectangle((44, 92, 48, 152), fill=C["gold"]); d.polygon([(30, 92), (62, 92), (54, 66), (38, 66)], fill=C["cream"]); d.rectangle((26, 152, 66, 156), fill=C["tan"])
    return luz(im, 150, 80, 150, "ink", 200)
