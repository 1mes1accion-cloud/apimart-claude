"""Motor mínimo de pixel art: lienzo de 384x216 que luego se amplía x5 a 1920x1080."""
import math, os
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, ESC = 384, 216, 5
AQUI = os.path.dirname(os.path.abspath(__file__))


def _h(s):
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4)) + (255,)


C = {k: _h(v) for k, v in dict(
    ink="1a1423", navy="1f2447", blue="33498a", sky="5f7cc0", dusk="51356b", mag="9c4670", orange="de7450",
    peach="f6b26b", cream="fbe6bd", white="fff8e8", choco="38212e", brown="65393a", tan="a4654a", sand="d79c63",
    pine="1f3d3f", green="3c7560", mint="8fc28a", red="cf3b43", wine="77213a", gold="f4c44f", grey="8d8ca4",
    slate="4d4a68", coal="2b2740", skin="f2b88f", skin2="cb8064", skin3="9a5550", blush="e8706a", ice="cfe3ee").items()}

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


def capa(w=W, h=H):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def lapiz(im):
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    return d


def degradado(paradas, w=W, h=H):
    """Degradado vertical tramado. paradas = [(y, color), ...]"""
    out = np.zeros((h, w, 4), np.uint8)
    by = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
    for y in range(h):
        a, b, f = paradas[-1][1], paradas[-1][1], 0
        if y <= paradas[0][0]:
            a = b = paradas[0][1]
        else:
            for (y0, c0), (y1, c1) in zip(paradas, paradas[1:]):
                if y0 <= y < y1:
                    a, b, f = c0, c1, (y - y0) / (y1 - y0)
                    break
        out[y] = np.where((by[y] < f)[:, None], np.array(C[b]), np.array(C[a]))
    return Image.fromarray(out)


def contorno(im, col="ink"):
    a = np.array(im)
    m = a[..., 3] > 0
    p = np.pad(m, 1)
    dil = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    a[dil & ~m] = C[col]
    return Image.fromarray(a)


def tinte(im, col, fuerza):
    """Mezcla tramada hacia un color (0-1): oscurece sin salirse del estilo píxel."""
    a = np.array(im)
    h, w = a.shape[:2]
    by = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
    m = (by < fuerza) & (a[..., 3] > 0)
    a[m] = C[col]
    return Image.fromarray(a)


def luz(im, cx, cy, r, col="ink", suave=40):
    """Foco: fuera del círculo todo cae a `col` con trama."""
    a = np.array(im)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[:h, :w]
    f = np.clip((np.hypot(xx - cx, yy - cy) - r) / max(suave, 1), 0, 1)
    by = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
    a[f > by] = C[col]
    return Image.fromarray(a)


@lru_cache(None)
def fuente(t, nombre="PressStart2P"):
    return ImageFont.truetype(f"{AQUI}/fuentes/{nombre}.ttf", t)


def rayos_bg(w, h, cx, cy, a, b, n=12, giro=0.0, alcance=None):
    """Rayos de sol tramados desde (cx, cy)."""
    yy, xx = np.mgrid[:h, :w]
    m = (np.floor((np.arctan2(yy - cy, xx - cx) + giro) / (math.pi / n)) % 2) == 0
    im = np.where(m[..., None], np.array(C[a]), np.array(C[b])).astype(np.uint8)
    by = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]
    im[np.hypot(yy - cy, xx - cx) / (alcance or max(w, h)) > by + .35] = C["ink"]
    return Image.fromarray(im)


def ancho(s, t=8):
    return int(fuente(t).getlength(s))


def tilde(s): return any(ch in "ÁÉÍÓÚÑÖÜÈ" for ch in s)


def letras(d, x, y, s, t, col):
    """Escribe s; la fuente encoge las mayúsculas con tilde, así que la tilde se dibuja aparte (ocupa 3/8 de t por encima)."""
    u = t // 8; d.text((x, y), s.translate(str.maketrans("ÁÉÍÓÚÑÖÜÈ", "AEIOUNOUE")), font=fuente(t), fill=C[col])
    for k, ch in enumerate(s):
        ax = x + k * t
        if ch in "ÁÉÍÓÚ": d.rectangle((ax + 4 * u, y - 3 * u, ax + 6 * u - 1, y - 2 * u - 1), fill=C[col]); d.rectangle((ax + 3 * u, y - 2 * u, ax + 5 * u - 1, y - u - 1), fill=C[col])
        elif ch == "È": d.rectangle((ax + 2 * u, y - 3 * u, ax + 4 * u - 1, y - 2 * u - 1), fill=C[col]); d.rectangle((ax + 3 * u, y - 2 * u, ax + 5 * u - 1, y - u - 1), fill=C[col])
        elif ch in "ÖÜ": [d.rectangle((ax + q * u, y - 2 * u, ax + (q + 2) * u - 1, y - u - 1), fill=C[col]) for q in (1, 4)]
        elif ch == "Ñ": d.rectangle((ax + u, y - 2 * u, ax + 5 * u - 1, y - u - 1), fill=C[col])


def texto(im, x, y, s, t=8, col="white", borde="ink", centro=False, sombra=None):
    m = max(4, 3 * (t // 8) + 2); c = capa(ancho(s, t) + 4, t + 4 + m)
    letras(lapiz(c), 1, m, s, t, col); y -= m - 4
    y -= 2
    if borde:
        c = contorno(c, borde)
        if t >= 16:
            c = contorno(c, borde)
    if centro:
        x -= c.width // 2
    if sombra:
        s2 = np.array(c)
        s2[s2[..., 3] > 0] = C[sombra]
        im.alpha_composite(Image.fromarray(s2), (max(0, int(x) + 2), max(0, int(y) + 2)))
    pega(im, c, x, y)


def pega(im, sp, x, y):
    """alpha_composite que admite posiciones fuera del lienzo."""
    x, y = int(round(x)), int(round(y))
    x0, y0 = max(0, -x), max(0, -y)
    x1, y1 = min(sp.width, im.width - x), min(sp.height, im.height - y)
    if x1 > x0 and y1 > y0:
        im.alpha_composite(sp.crop((x0, y0, x1, y1)), (x + x0, y + y0))


def gira(sp, ang, esc=1.0):
    if esc != 1.0:
        sp = sp.resize((max(1, int(sp.width * esc)), max(1, int(sp.height * esc))), Image.NEAREST)
    return sp.rotate(ang, Image.NEAREST, expand=True)


def sello(s, col="red", t=16, ang=8, esc=1.0):
    w = ancho(s, t) + 16
    m = 2 * (t // 8) if tilde(s) else 0
    c = capa(w, t + 16 + m)
    d = lapiz(c)
    d.rectangle((0, 0, w - 1, t + 15 + m), fill=C["cream"], outline=C[col], width=3)
    letras(d, 9, 9 + m, s, t, col)
    return gira(contorno(c), ang, esc)


# ---------- curvas ----------
def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def sale(t, d=0.4):
    t = cl(t / d)
    return 1 - (1 - t) ** 3


def rebote(t, d=0.7):
    t = cl(t / d)
    n, k = 7.5625, 2.75
    if t < 1 / k: return n * t * t
    if t < 2 / k: t -= 1.5 / k; return n * t * t + .75
    if t < 2.5 / k: t -= 2.25 / k; return n * t * t + .9375
    t -= 2.625 / k
    return n * t * t + .984375


def interp(v, tabla):
    return float(np.interp(v, [a for a, _ in tabla], [b for _, b in tabla]))


# ---------- objetos ----------
@lru_cache(None)
def torre(alto=190, claro="tan", medio="brown", oscuro="choco"):
    """Torre Eiffel a partir de su perfil real (medidas en metros, 312 m)."""
    k = alto / 312
    w = int(150 * k) | 1
    im = capa(w, alto + 1)
    d = lapiz(im)
    cx = w // 2
    fuera = [(0, 62), (28, 46), (57, 34), (62, 32), (115, 18), (122, 16.5), (180, 9), (240, 5.5), (276, 4.2), (300, 1.5), (312, .5)]
    dentro = [(0, 37), (28, 28), (57, 19), (62, 18), (115, 8), (122, 7), (165, 0), (312, 0)]
    Y = lambda m: int(round(alto - m * k))
    for y in range(alto + 1):
        m = (alto - y) / k
        o, i = interp(m, fuera) * k, interp(m, dentro) * k
        xo, xi = int(round(o)), int(round(i))
        paso = 7 if m < 115 else 5
        for lado in (-1, 1):
            for x in range(xi, xo + 1):
                borde = x >= xo - (1 if m < 115 else 0) or (xi > 0 and x == xi)
                u = (x - xi)
                celos = (u + y) % paso == 0 or (u - y) % paso == 0 or y % (paso * 2) == 0
                if m > 276: borde = True
                if borde: col = claro if lado < 0 else medio
                elif celos: col = medio if lado < 0 else oscuro
                elif xi > 0 or m > 165: col = None if m < 200 and xo - xi > 5 else oscuro
                else: col = None
                if col: im.putpixel((min(w - 1, max(0, cx + lado * x)), y), C[col])
                elif (x + y) % 2: im.putpixel((min(w - 1, max(0, cx + lado * x)), y), C["choco"])
    # arcos entre patas
    r = 37 * k
    for a in range(0, 1801):
        an = math.pi * a / 1800
        for q, col in ((0, claro), (1, medio), (2, oscuro)):
            x, y = cx + (r - q) * math.cos(an), Y(13) - (r - q) * math.sin(an)
            im.putpixel((int(round(x)), int(round(y))), C[col])
    # plataformas
    for m, half, g in ((57, 38, 7), (115, 21, 5), (276, 7, 4)):
        y, h2, gg = Y(m), int(half * k), max(2, int(g * k))
        d.rectangle((cx - h2, y - gg, cx + h2, y), fill=C[medio])
        d.line((cx - h2 - 1, y - gg, cx + h2 + 1, y - gg), fill=C[claro])
        for x in range(cx - h2 + 1, cx + h2, 3):
            d.point((x, y - gg // 2), fill=C[oscuro])
    # zócalos
    for lado in (-1, 1):
        a, b = sorted((cx + lado * int(35 * k), cx + lado * int(65 * k)))
        d.rectangle((a, alto - 4, b, alto), fill=C["slate"])
        d.line((a, alto - 4, b, alto - 4), fill=C["grey"])
    return im


def cartel(txt="SE VENDE", t=16):
    if t == 8:
        w = ancho(txt) + 14; c = capa(w + 2, 32); d = lapiz(c)
        for x in (8, w - 8): d.line((x, 0, x, 12), fill=C["sand"])
        d.rectangle((1, 11, w, 30), fill=C["tan"]); d.rectangle((3, 13, w - 2, 28), fill=C["cream"]); letras(d, 9, 17 + tilde(txt), txt, 8, "red")
        return contorno(c)
    w = ancho(txt, t) + 18
    c = capa(w + 2, t + 40)
    d = lapiz(c)
    for x in (14, w - 14):
        d.line((x, 0, x, 20), fill=C["sand"], width=2)
    d.rectangle((1, 18, w, t + 36), fill=C["tan"])
    d.rectangle((4, 21, w - 3, t + 33), fill=C["cream"])
    letras(d, 10, 27, txt, t, "red")
    for x, y in ((3, 20), (w - 2, 20), (3, t + 34), (w - 2, t + 34)):
        d.point((x, y), fill=C["gold"])
    return contorno(c)


def busto(quien="lustig", boca=0.0, parpado=False, mira=0, gesto="normal", rubor=False):
    """Retrato de 120x140. boca 0-1; mira -1/0/1."""
    im = capa(120, 140)
    d = lapiz(im)
    p = lambda pts, c: d.polygon(pts, fill=C[c])
    anf = quien == "anfitrion"          # el presentador del canal
    L = quien == "lustig" or anf
    cap, pol = quien == "capone", quien == "poli"
    saco, saco2, luzs = ("navy", "ink", "blue") if anf or pol else ("slate", "coal", "grey") if cap else ("coal", "ink", "slate") if L else ("green", "pine", "mint")
    # hombros y traje
    p([(4, 140), (9, 112), (20, 103), (44, 94), (76, 94), (100, 103), (111, 112), (116, 140)], saco)
    p([(78, 96), (100, 103), (111, 112), (116, 140), (92, 140)], saco2)
    d.line([(9, 113), (20, 104), (42, 96)], fill=C[luzs])
    p([(45, 93), (75, 93), (68, 140), (52, 140)], "white")
    p([(64, 100), (75, 93), (68, 140), (62, 140)], "ice")
    p([(44, 93), (36, 108), (46, 114), (42, 120), (55, 140), (59, 140)], "green" if quien == "poisson" else luzs)
    p([(76, 93), (84, 108), (74, 114), (78, 120), (65, 140), (61, 140)], saco2)
    d.line([(44, 93), (36, 108), (46, 114), (42, 120), (55, 140)], fill=C["ink"])
    d.line([(76, 93), (84, 108), (74, 114), (78, 120), (65, 140)], fill=C["ink"])
    if anf:
        p([(47, 97), (59, 103), (47, 110)], "gold"); p([(73, 97), (61, 103), (73, 110)], "sand"); d.rectangle((57, 100, 63, 106), fill=C["tan"])
        d.point([(60, 116), (60, 125), (60, 134)], fill=C["slate"]); p([(88, 114), (97, 111), (98, 118), (91, 120)], "red")
    elif L:
        p([(56, 102), (64, 102), (62, 109), (66, 130), (60, 138), (54, 130), (58, 109)], "red")
        p([(61, 102), (64, 102), (62, 109), (66, 130), (60, 138)], "wine")
        p([(88, 114), (97, 111), (98, 118), (91, 120)], "cream")
    elif cap:
        p([(55, 101), (65, 101), (63, 108), (67, 130), (60, 139), (53, 130), (57, 108)], "gold"); p([(61, 101), (65, 101), (63, 108), (67, 130), (60, 139)], "sand")
        p([(88, 114), (97, 111), (98, 118), (91, 120)], "red")
    elif pol:
        p([(42, 94), (78, 94), (76, 140), (46, 140)], "navy"); d.line([(60, 100), (60, 140)], fill=C["ink"])
        for y in (106, 118, 130): d.rectangle((53, y, 55, y + 2), fill=C["gold"]); d.rectangle((65, y, 67, y + 2), fill=C["gold"])
        for x in (12, 96): d.rectangle((x, 102, x + 12, 106), fill=C["gold"])
    else:
        p([(48, 98), (59, 103), (48, 109)], "gold"); p([(72, 98), (61, 103), (72, 109)], "sand")
        d.rectangle((58, 101, 62, 105), fill=C["tan"])
        d.point([(60, 116), (60, 125), (60, 134)], fill=C["slate"])
    # cuello
    d.rectangle((49, 80, 71, 96), fill=C["skin2"]); p([(49, 86), (71, 82), (71, 90), (49, 96)], "skin3")
    p([(45, 92), (52, 90), (60, 101), (51, 104)], "white"); p([(75, 92), (68, 90), (60, 101), (69, 104)], "ice")
    # cabeza
    if L:
        cara = [(40, 38), (80, 38), (82, 60), (79, 76), (70, 88), (60, 92), (50, 88), (41, 76), (38, 60)]
        somb = [(72, 38), (80, 38), (82, 60), (79, 76), (70, 88), (60, 92), (68, 78), (74, 62)]
        orej = ((33, 57, 39, 69), (81, 57, 87, 69))
    else:
        cara = [(36, 38), (84, 38), (88, 58), (87, 74), (78, 88), (66, 94), (54, 94), (42, 88), (33, 74), (32, 58)]
        somb = [(76, 38), (84, 38), (88, 58), (87, 74), (78, 88), (66, 94), (58, 94), (74, 82), (80, 64)]
        orej = ((27, 56, 33, 69), (87, 56, 93, 69))
    d.ellipse(orej[0], fill=C["skin"]); d.ellipse(orej[1], fill=C["skin2"])
    d.point([(36, 62), (36, 64)] if L else [(30, 62), (30, 64)], fill=C["skin3"])
    p(cara, "skin"); p(somb, "skin2")
    # pelo a los lados
    pelo = "ink" if L or cap or pol else "brown"
    x0, x1 = (39, 81) if L else (34, 86)
    p([(x0 - 1, 38), (x0 + 5, 38), (x0 + 3, 54), (x0 - 1, 58)], pelo); p([(x1 + 1, 38), (x1 - 5, 38), (x1 - 3, 54), (x1 + 1, 58)], pelo)
    # sombra del ala
    d.rectangle((x0 + 5, 38, x1 - 5, 44), fill=C["skin3"]); d.line((x0 + 5, 45, x1 - 5, 45), fill=C["skin2"])
    # ojos
    ey = 57
    if anf:
        p([(37, 50), (56, 50), (60, 53), (64, 50), (83, 50), (81, 62), (72, 66), (64, 62), (60, 60), (56, 62), (48, 66), (39, 62)], "ink")
        d.line([(39, 51), (55, 51)], fill=C["slate"])
    for s, ex in ((-1, 50), (1, 70)):
        if parpado is True or (parpado == "guiño" and s == 1):
            d.line((ex - 4, ey + 1, ex + 4, ey + 1), fill=C["ink"]); d.line((ex - 3, ey + 2, ex + 3, ey + 2), fill=C["skin3"])
        else:
            hh = 4 if gesto == "susto" else 3 if anf else 2
            d.rectangle((ex - 4, ey - hh + 1, ex + 4, ey + 2 + (hh > 2)), fill=C["white"])
            d.line((ex - 4, ey - hh, ex + 4, ey - hh), fill=C["ink"])
            px = ex + mira * 2
            d.rectangle((px - 1, ey - 1, px + 1, ey + 2), fill=C["ink"]); d.point((px - 1, ey - 1), fill=C["white"])
        by = ey - 6 - (4 if gesto == "susto" else 0)
        inc = {"normal": 0, "pillo": 2 * s, "susto": -s, "pena": -2 * s}[gesto]
        if parpado == "guiño" and s == -1: by -= 2
        d.line((ex - 5, by - (inc if s > 0 else -inc) * 0 + (inc if s < 0 else 0) * -1 * 0 + (-1 if gesto == "pillo" and s < 0 else 1 if gesto == "pena" and s < 0 else 0), ex + 5,
                by + (1 if gesto == "pillo" and s < 0 else -1 if gesto == "pillo" else -1 if gesto == "pena" and s < 0 else 1 if gesto == "pena" else 0)), fill=C[pelo], width=2 if L else 3)
    # nariz
    p([(59, 56), (62, 56), (66, 69), (60, 72), (56, 69)], "skin2"); p([(59, 56), (61, 56), (61, 69), (57, 69)], "skin")
    d.line((57, 71, 65, 71), fill=C["skin3"])
    if rubor or not L:
        c = "blush"
        for ex in (43, 77):
            d.ellipse((ex - 5, 67, ex + 5, 73), fill=C[c]) if rubor else d.line((ex - 3, 70, ex + 3, 70), fill=C[c])
    # boca y bigote
    ab = int(round(cl(boca) * 5))
    my = 80 if L else 84
    if ab >= 1:
        d.ellipse((60 - 6 + (ab > 3), my - 1, 60 + 6 - (ab > 3), my + ab), fill=C["wine"])
        d.line((56, my, 64, my), fill=C["white"])
    elif gesto == "pillo":
        d.line([(51, my - 1), (55, my + 1), (64, my + 1), (70, my - 3)], fill=C["wine"], width=1); d.point((71, my - 4), fill=C["skin3"])
    elif gesto == "pena":
        d.line([(53, my + 2), (57, my), (63, my), (67, my + 2)], fill=C["wine"])
    else:
        d.line((54, my, 66, my), fill=C["wine"])
    if L:
        p([(60, 74), (50, 77), (47, 75), (54, 73)], "ink"); p([(60, 74), (70, 77), (73, 75), (66, 73)], "ink")
        if not anf: d.line([(74, 66), (77, 74)], fill=C["skin3"])          # cicatriz
    elif cap:
        d.line([(38, 66), (45, 78)], fill=C["skin3"]); d.line([(36, 72), (41, 82)], fill=C["skin3"])
        d.line((64, 85, 80, 90), fill=C["brown"], width=4); d.rectangle((79, 88, 83, 93), fill=C["orange"])
    else:
        p([(60, 73), (48, 74), (40, 82), (37, 79), (41, 85), (52, 83), (60, 79), (68, 83), (79, 85), (83, 79), (80, 82), (72, 74)], "ink" if pol else "brown")
        d.line([(47, 77), (56, 75)], fill=C["slate" if pol else "tan"])
    # sombrero
    if anf:
        p([(39, 36), (41, 14), (48, 8), (58, 12), (72, 7), (79, 14), (81, 36)], "red"); p([(70, 8), (79, 14), (81, 36), (72, 36)], "wine")
        d.line([(42, 15), (49, 9), (57, 13)], fill=C["blush"]); d.line([(56, 12), (59, 22)], fill=C["wine"])
        p([(39, 27), (81, 27), (82, 36), (38, 36)], "gold"); p([(72, 27), (81, 27), (82, 36), (72, 36)], "sand")
        p([(18, 40), (26, 34), (94, 34), (103, 38), (96, 42), (60, 44), (24, 43)], "red"); p([(78, 34), (94, 34), (103, 38), (96, 42), (74, 43)], "wine")
        d.line([(20, 39), (27, 35), (74, 35)], fill=C["blush"])
    elif L:
        p([(39, 36), (41, 14), (48, 8), (58, 12), (72, 7), (79, 14), (81, 36)], "slate"); p([(70, 8), (79, 14), (81, 36), (72, 36)], "coal")
        d.line([(42, 15), (49, 9), (57, 13)], fill=C["grey"]); d.line([(56, 12), (59, 22)], fill=C["coal"])
        p([(39, 28), (81, 28), (82, 36), (38, 36)], "ink"); d.line((40, 29, 68, 29), fill=C["wine"])
        p([(18, 40), (26, 34), (94, 34), (103, 38), (96, 42), (60, 44), (24, 43)], "slate"); p([(78, 34), (94, 34), (103, 38), (96, 42), (74, 43)], "coal")
        d.line([(20, 39), (27, 35), (74, 35)], fill=C["grey"])
    elif cap:
        p([(34, 36), (37, 14), (46, 7), (59, 12), (74, 6), (83, 14), (86, 36)], "cream"); p([(73, 7), (83, 14), (86, 36), (75, 36)], "sand")
        d.line([(59, 12), (62, 23)], fill=C["sand"]); p([(34, 27), (86, 27), (87, 36), (33, 36)], "ink")
        p([(14, 40), (23, 34), (97, 34), (107, 38), (99, 42), (60, 45), (20, 43)], "cream"); p([(80, 34), (97, 34), (107, 38), (99, 42), (76, 44)], "sand")
    elif pol:
        p([(37, 34), (39, 13), (81, 13), (83, 34)], "navy"); p([(70, 13), (81, 13), (83, 34), (73, 34)], "ink"); d.ellipse((38, 8, 82, 18), fill=C["blue"])
        d.rectangle((37, 28, 83, 33), fill=C["gold"]); d.rectangle((56, 17, 64, 25), fill=C["gold"]); p([(32, 38), (38, 33), (82, 33), (88, 38), (60, 45)], "ink"); d.line((38, 35, 70, 35), fill=C["slate"])
    else:
        d.pieslice((36, 4, 84, 68), 180, 360, fill=C["choco"]); d.pieslice((64, 6, 84, 66), 270, 360, fill=C["ink"])
        d.arc((40, 8, 72, 60), 195, 260, fill=C["tan"])
        d.rectangle((36, 30, 84, 36), fill=C["wine"])
        p([(24, 38), (30, 35), (90, 35), (96, 38), (90, 42), (30, 42)], "choco"); d.line((28, 37, 72, 37), fill=C["brown"])
    return contorno(im)


def persona(quien="lustig", pose="pie", paso=0, izq=False, brazo=0):
    """Figura completa de ~48x70. pose: pie | anda | senala | sentado."""
    im = capa(56, 74)
    d = lapiz(im)
    L = quien in ("lustig", "anfitrion")
    TR = dict(lustig=("coal", "slate", "slate", "ink"), poisson=("green", "mint", "choco", "brown"),
              a=("brown", "tan", "slate", "ink"), b=("blue", "sky", "brown", "choco"), c=("wine", "mag", "coal", "brown"), e=("slate", "grey", "tan", "ink"),
              anfitrion=("navy", "blue", "red", "ink"), poli=("navy", "blue", "navy", "ink"), sheriff=("tan", "sand", "brown", "brown"), capone=("slate", "grey", "cream", "ink"),
              agente=("sand", "cream", "brown", "choco"), obrero=("blue", "sky", "brown", "choco"))[quien]
    saco, luzs, sombrero, pelo = TR
    cx = 26
    gordo = 0 if L else 2 if quien in ("poisson", "a", "c") else 1
    bob = 1 if pose == "anda" and paso % 2 else 0
    # piernas
    if pose == "sentado":
        d.rectangle((cx - 6, 50, cx + 12, 56), fill=C["ink" if L else "choco"]); d.rectangle((cx + 8, 54, cx + 12, 69), fill=C["ink" if L else "choco"])
        d.rectangle((cx + 8, 68, cx + 16, 71), fill=C["ink"])
    else:
        a = (0, 5, 0, -5)[paso % 4] if pose == "anda" else 0
        pc = "ink" if L else "choco"
        for s, col in ((-1, pc), (1, "coal" if L else "ink")):
            x = cx + s * 4 + s * a
            d.polygon([(cx + s * 3 - 3, 48), (cx + s * 3 + 3, 48), (x + 3, 68), (x - 2, 68)], fill=C[col])
            d.rectangle((x - 2, 68, x + 6, 71), fill=C["ink"])
            d.line((x - 1, 68, x + 3, 68), fill=C["slate"])
    y = bob
    # tronco
    d.polygon([(cx - 8 - gordo, 27 + y), (cx + 8 + gordo, 27 + y), (cx + 9 + gordo, 52 + y), (cx - 9 - gordo, 52 + y)], fill=C[saco])
    d.line((cx - 8 - gordo, 28 + y, cx - 9 - gordo, 51 + y), fill=C[luzs])
    d.polygon([(cx, 26 + y), (cx + 7, 26 + y), (cx + 4, 38 + y)], fill=C["white"])
    d.line((cx + 4, 28 + y, cx + 4, 37 + y), fill=C["red" if L else "gold"])
    # cabeza
    d.rectangle((cx - 1, 22 + y, cx + 5, 27 + y), fill=C["skin2"])
    d.rectangle((cx - 6, 9 + y, cx + 8, 22 + y), fill=C["skin"]); d.rectangle((cx - 6, 20 + y, cx + 8, 23 + y), fill=C["skin2"])
    d.rectangle((cx + 9, 15 + y, cx + 10, 18 + y), fill=C["skin"])
    d.rectangle((cx - 7, 9 + y, cx - 4, 18 + y), fill=C[pelo])
    d.rectangle((cx + 5, 13 + y, cx + 6, 15 + y), fill=C["ink"]); d.point((cx + 1, 14 + y), fill=C["ink"])
    if L: d.line((cx + 3, 19 + y, cx + 8, 19 + y), fill=C["ink"])
    elif quien not in ("b", "capone", "agente", "obrero"): d.rectangle((cx + 2, 18 + y, cx + 9, 20 + y), fill=C["brown" if pelo != "ink" else "ink"])
    if quien == "anfitrion": d.rectangle((cx - 4, 12 + y, cx + 8, 16 + y), fill=C["ink"]); d.rectangle((cx + 5, 13 + y, cx + 6, 14 + y), fill=C["white"]); d.point((cx + 1, 14 + y), fill=C["white"])
    if quien == "poli":
        for yy in (30, 36, 42, 48): d.point((cx + 3, yy + y), fill=C["gold"])
        d.polygon([(cx, 26 + y), (cx + 7, 26 + y), (cx + 4, 38 + y)], fill=C["navy"])
    if quien == "sheriff": d.polygon([(cx - 4, 33 + y), (cx - 2, 36 + y), (cx + 1, 36 + y), (cx - 1, 38 + y), (cx, 41 + y), (cx - 3, 39 + y), (cx - 6, 41 + y), (cx - 5, 38 + y), (cx - 7, 36 + y), (cx - 5, 36 + y)], fill=C["gold"])
    # sombrero
    if quien == "poli":
        d.rectangle((cx - 6, 2 + y, cx + 7, 8 + y), fill=C["navy"]); d.line((cx - 6, 2 + y, cx + 7, 2 + y), fill=C["blue"]); d.rectangle((cx - 6, 7 + y, cx + 8, 8 + y), fill=C["gold"]); d.line((cx + 2, 9 + y, cx + 13, 10 + y), fill=C["ink"], width=2)
    elif quien == "sheriff":
        d.polygon([(cx - 7, 8 + y), (cx - 6, 0 + y), (cx + 1, 2 + y), (cx + 8, 0 + y), (cx + 9, 8 + y)], fill=C[sombrero]); d.line((cx - 14, 6 + y, cx - 9, 9 + y), fill=C[sombrero], width=2); d.line((cx - 10, 9 + y, cx + 13, 9 + y), fill=C[sombrero], width=2); d.line((cx + 13, 9 + y, cx + 17, 6 + y), fill=C[sombrero], width=2); d.line((cx - 7, 7 + y, cx + 9, 7 + y), fill=C["gold"])
    elif quien in ("lustig", "b", "e", "anfitrion", "capone", "agente"):
        d.polygon([(cx - 6, 9 + y), (cx - 5, 2 + y), (cx + 1, 1 + y), (cx + 3, 3 + y), (cx + 7, 1 + y), (cx + 8, 9 + y)], fill=C[sombrero])
        d.rectangle((cx - 6, 6 + y, cx + 8, 8 + y), fill=C["gold" if quien == "anfitrion" else "ink" if L or quien == "capone" else "wine"]); d.line((cx - 10, 9 + y, cx + 13, 9 + y), fill=C[sombrero], width=2)
    elif quien in ("a", "obrero"):
        d.polygon([(cx - 8, 9 + y), (cx - 6, 3 + y), (cx + 5, 3 + y), (cx + 13, 9 + y)], fill=C[sombrero])
    else:
        d.pieslice((cx - 7, 0 + y, cx + 9, 18 + y), 180, 360, fill=C[sombrero]); d.line((cx - 10, 9 + y, cx + 12, 9 + y), fill=C[sombrero], width=2)
        d.line((cx - 6, 7 + y, cx + 8, 7 + y), fill=C["wine" if quien == "poisson" else "gold"])
    # brazo delantero
    sx, sy = cx - 2, 31 + y
    if pose == "senala":
        ex, ey = sx + 20, sy - 4 - brazo
        d.line((sx, sy, ex, ey), fill=C[luzs], width=5); d.rectangle((ex, ey - 2, ex + 4, ey + 2), fill=C["skin"]); d.line((ex + 4, ey - 1, ex + 7, ey - 2), fill=C["skin"])
    elif pose == "sentado":
        d.line((sx, sy, sx + 6, sy + 12), fill=C[luzs], width=5); d.line((sx + 6, sy + 12, sx + 16, sy + 8), fill=C[luzs], width=4); d.rectangle((sx + 15, sy + 6, sx + 19, sy + 10), fill=C["skin"])
    else:
        k = (0, -4, 0, 4)[paso % 4] if pose == "anda" else 0
        d.line((sx, sy, sx + k, sy + 15), fill=C[luzs], width=5); d.rectangle((sx + k - 2, sy + 15, sx + k + 2, sy + 19), fill=C["skin"])
    im = contorno(im)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if izq else im


def maleta(txt=None):
    c = capa(30, 22); d = lapiz(c)
    d.arc((10, 1, 20, 12), 180, 360, fill=C["choco"], width=2)
    d.rectangle((2, 6, 27, 20), fill=C["tan"]); d.rectangle((2, 15, 27, 20), fill=C["brown"]); d.line((3, 7, 26, 7), fill=C["sand"])
    for x in (7, 21): d.rectangle((x, 6, x + 1, 20), fill=C["choco"]); d.point((x, 12), fill=C["gold"])
    return contorno(c)


def sobre(txt=None, w=26):
    c = capa(w + 2, 20); d = lapiz(c)
    d.rectangle((1, 1, w, 18), fill=C["cream"]); d.line([(1, 1), (w // 2, 10), (w, 1)], fill=C["sand"])
    if txt: d.text((w // 2 - ancho(txt) // 2 + 1, 10), txt, font=fuente(8), fill=C["red"])
    else: d.ellipse((w // 2 - 2, 8, w // 2 + 3, 13), fill=C["red"])
    return contorno(c)


def billete():
    c = capa(20, 12); d = lapiz(c)
    d.rectangle((1, 1, 18, 10), fill=C["mint"]); d.rectangle((3, 3, 16, 8), outline=C["green"]); d.ellipse((8, 3, 12, 8), fill=C["green"])
    return contorno(c)


def periodico(titular, w=92, h=74, foto=None):
    c = capa(w + 2, h + 2); d = lapiz(c)
    d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, h - 2, w, h), fill=C["sand"])
    d.rectangle((6, 5, w - 5, 9), fill=C["choco"]); d.line((6, 12, w - 5, 12), fill=C["tan"])
    y = 17
    for l in titular:
        d.text((w // 2 - ancho(l) // 2 + 1, y), l, font=fuente(8), fill=C["ink"]); y += 11
    y += 2
    fx = None
    if foto is not None:
        fx = (6, y, 6 + foto.width + 1, y + foto.height + 1)
        d.rectangle(fx, fill=C["peach"], outline=C["choco"]); c.alpha_composite(foto, (7, y + 1))
    for yy in range(y, h - 6, 3):
        for x0 in range(6 if not fx else fx[2] + 4, w - 8, 28):
            d.line((x0, yy, min(w - 6, x0 + 24 - (yy * 7 + x0) % 9), yy), fill=C["grey"])
    return contorno(c)
