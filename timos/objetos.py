"""Atrezo reutilizable entre episodios."""
from fondos import *


def placa(s, col="white", fondo="ink", borde=None, t=8):
    w = ancho(s, t) + 8; m = t // 4 if t > 8 and tilde(s) else 0; c = capa(w + 2, t + 10 + m); d = lapiz(c)
    d.rectangle((1, 1, w, t + 8 + m), fill=C[fondo], outline=C[borde or fondo]); texto(c, 4, 3 + m, s, t, col, None)
    return contorno(c)


def bocadillo(w, h, cola=14, abajo=True, pensar=False, col="white"):
    """Globo de w x h; el contenido va desde (6, 6) si la cola está abajo o (6, 17) si está arriba."""
    c = capa(w + 2, h + 14); d = lapiz(c); y = 1 if abajo else 12
    d.rounded_rectangle((1, y, w, y + h), 6, fill=C[col])
    if pensar:
        for r, k in ((3, 5), (1, 10)): yy = y + h + k - 1 if abajo else y - k + 1; d.ellipse((cola - r + k // 3, yy - r, cola + r + k // 3, yy + r), fill=C[col])
    elif abajo: d.polygon([(cola, y + h - 1), (cola + 9, y + h - 1), (cola - 1, y + h + 10)], fill=C[col])
    else: d.polygon([(cola, y + 1), (cola + 9, y + 1), (cola - 1, y - 10)], fill=C[col])
    return contorno(c)


def dice(im, x, y, lineas, cola=14, abajo=True, pensar=False, col="ink", fondo="white", t=8):
    w = max(ancho(l, t) for l in lineas) + 12; m = 3 if t > 8 and tilde(lineas[0]) else 0; b = bocadillo(w, (t + 4) * len(lineas) + 8 + m, cola, abajo, pensar, fondo)
    for k, l in enumerate(lineas): texto(b, 1 + (w - ancho(l, t)) // 2, (6 if abajo else 17) + m + k * (t + 4), l, t, col, None)
    pega(im, b, x, y); return b.width


def reloj(r, h, col="cream"):
    """Reloj de radio r marcando h horas."""
    c = capa(2 * r + 4, 2 * r + 4); d = lapiz(c); o = r + 2
    d.ellipse((1, 1, 2 * r + 2, 2 * r + 2), fill=C["gold"]); d.ellipse((4, 4, 2 * r - 1, 2 * r - 1), fill=C[col])
    for k in range(12): a = k * math.pi / 6; d.point((o + (r - 5) * math.sin(a), o - (r - 5) * math.cos(a)), fill=C["ink"])
    for a, l, w in ((h / 12, .45, 3), (h % 1, .68, 2)): d.line((o, o, o + r * l * math.sin(a * 2 * math.pi), o - r * l * math.cos(a * 2 * math.pi)), fill=C["ink"], width=w)
    d.ellipse((o - 1, o - 1, o + 1, o + 1), fill=C["red"]); return contorno(c)


def calendario(arriba, grande, w=74, t=16):
    c = capa(w + 2, 58); d = lapiz(c); d.rectangle((1, 5, w, 55), fill=C["cream"]); d.rectangle((1, 5, w, 19), fill=C["red"]); d.rectangle((1, 52, w, 55), fill=C["sand"])
    for x in (14, w - 14): d.rectangle((x - 1, 1, x + 1, 9), fill=C["slate"])
    texto(c, w // 2 + 1, 8, arriba, 8, "white", None, True); texto(c, w // 2 + 1, 27, grande, t, "ink", None, True); return contorno(c)


def fajo(n=3):
    c = capa(34, 10 + 4 * n); d = lapiz(c); h = 8 + 4 * n
    d.rectangle((1, 1, 32, h), fill=C["green"]); d.rectangle((1, 1, 32, 8), fill=C["mint"]); d.rectangle((4, 3, 29, 6), outline=C["green"])
    for y in range(11, h, 2): d.line((1, y, 32, y), fill=C["pine"])
    d.rectangle((13, 1, 19, h), fill=C["cream"]); d.rectangle((13, 9, 19, h), fill=C["sand"]); return contorno(c)


def moneda(r=7, giro=1.0):
    c = capa(2 * r + 3, 2 * r + 3); d = lapiz(c); k = max(1, r * abs(giro)); o = r + 1
    d.ellipse((o - k, 1, o + k, 2 * r + 1), fill=C["gold"]); d.ellipse((o - k * .6, 4, o + k * .6, 2 * r - 2), outline=C["sand"]); return contorno(c)


def libro(titulo, col="wine", w=62, h=82, pie=None):
    c = capa(w + 6, h + 4); d = lapiz(c); d.rectangle((4, 4, w + 4, h + 2), fill=C["cream"]); d.rectangle((1, 1, w, h), fill=C[col]); d.rectangle((1, 1, 6, h), fill=C["ink"]); d.rectangle((9, 4, w - 3, h - 3), outline=C["gold"])
    for k, l in enumerate(titulo): texto(c, (w + 8) // 2, 9 + 11 * k, l, 8, "cream", None, True)
    if pie: texto(c, (w + 8) // 2, h - 15, pie, 8, "gold", None, True)
    return contorno(c)


def carpeta(txt="PISTAS", w=118, h=80, sello_=None):
    c = capa(w + 2, h + 2); d = lapiz(c); d.polygon([(1, 12), (1, 1), (44, 1), (52, 12)], fill=C["sand"]); d.rectangle((1, 11, w, h), fill=C["sand"]); d.rectangle((1, 18, w, h), fill=C["tan"]); d.line((1, 18, w, 18), fill=C["cream"])
    d.rectangle((w // 2 - ancho(txt) // 2 - 6, 34, w // 2 + ancho(txt) // 2 + 5, 50), fill=C["cream"]); texto(c, w // 2 + 1, 37, txt, 8, "ink", None, True); return contorno(c)


def lupa(r=16):
    c = capa(3 * r + 4, 3 * r + 4); d = lapiz(c); d.line((2 * r - 2, 2 * r - 2, 3 * r, 3 * r), fill=C["brown"], width=6); d.ellipse((1, 1, 2 * r + 1, 2 * r + 1), outline=C["gold"], width=3)
    d.arc((6, 6, 2 * r - 4, 2 * r - 4), 180, 260, fill=C["white"]); return contorno(c)


def candado(col="gold"):
    c = capa(22, 26); d = lapiz(c); d.arc((4, 1, 17, 20), 180, 360, fill=C["grey"], width=3); d.rectangle((1, 11, 20, 24), fill=C[col]); d.rectangle((1, 21, 20, 24), fill=C["sand"]); d.ellipse((8, 14, 13, 18), fill=C["ink"]); d.rectangle((10, 17, 11, 21), fill=C["ink"]); return contorno(c)


def llave(k=1):
    c = capa(46, 22); d = lapiz(c); d.ellipse((1, 3, 17, 19), fill=C["gold"]); d.ellipse((6, 8, 12, 14), fill=(0, 0, 0, 0)); d.rectangle((16, 9, 43, 12), fill=C["gold"]); d.line((16, 12, 43, 12), fill=C["sand"])
    for x in (32, 39): d.rectangle((x, 12, x + 3, 18), fill=C["gold"])
    c = contorno(c); return c if k == 1 else c.resize((46 * k, 22 * k), Image.NEAREST)


def bombilla(on=True):
    c = capa(24, 32); d = lapiz(c); d.ellipse((2, 1, 21, 20), fill=C["gold" if on else "grey"]); d.polygon([(6, 17), (17, 17), (15, 23), (8, 23)], fill=C["gold" if on else "grey"]); d.ellipse((6, 4, 11, 9), fill=C["white"]); d.rectangle((8, 23, 15, 29), fill=C["slate"]); d.line((8, 26, 15, 26), fill=C["grey"]); return contorno(c)


def maletin(abierto=False):
    c = capa(74, 58); d = lapiz(c)
    if abierto:
        d.rectangle((3, 1, 70, 26), fill=C["choco"]); d.rectangle((7, 4, 66, 26), fill=C["wine"]); d.rectangle((3, 30, 70, 55), fill=C["brown"])
        for k in range(3): c.alpha_composite(fajo(3), (5 + k * 20 if k < 2 else 38, 18))
        d.rectangle((3, 36, 70, 55), fill=C["brown"]); d.line((3, 36, 70, 36), fill=C["tan"])
    else:
        d.arc((26, 14, 47, 32), 180, 360, fill=C["choco"], width=3); d.rectangle((3, 22, 70, 55), fill=C["brown"]); d.line((3, 23, 70, 23), fill=C["tan"]); d.line((3, 36, 70, 36), fill=C["choco"])
    for x in (18, 52): d.rectangle((x, 34, x + 4, 39), fill=C["gold"])
    return contorno(c)


def caja(giro=0.0, corte=0.0, sube=0.0, luz_=False):
    """La máquina de billetes, 150x96. corte 0-1 abre la tapa y enseña el truco; giro mueve las manivelas."""
    c = capa(160, 104); d = lapiz(c); x0, x1, y0, y1 = 12, 146, 22, 98
    d.rectangle((x0, y0, x1, y1), fill=C["brown"]); d.rectangle((x0, y0, x1, y0 + 5), fill=C["tan"]); d.rectangle((x0, y1 - 6, x1, y1), fill=C["choco"])
    for x in (x0 + 4, x1 - 8): d.rectangle((x, y0, x + 4, y1), fill=C["choco"]); d.rectangle((x, y0 + 2, x + 4, y0 + 4), fill=C["gold"]); d.rectangle((x, y1 - 4, x + 4, y1 - 2), fill=C["gold"])
    for y in range(y0 + 14, y1 - 6, 11): d.line((x0 + 10, y, x1 - 10, y), fill=C["choco"])
    for x in (38, 98): d.rectangle((x, y0 - 5, x + 26, y0), fill=C["gold"]); d.line((x + 2, y0 - 4, x + 24, y0 - 4), fill=C["ink"], width=2)
    for x, a in ((x0 - 2, 1), (x1 + 2, -1)):
        an = giro * a; hx, hy = x + 8 * math.sin(an) * (1 if a > 0 else 1), 60 - 9 * math.cos(an); d.line((x, 60, hx, hy), fill=C["grey"], width=3); d.ellipse((hx - 3, hy - 3, hx + 3, hy + 3), fill=C["red"]); d.ellipse((x - 3, 57, x + 3, 63), fill=C["gold"])
    for k in range(3): cx = 56 + k * 23; d.ellipse((cx - 8, 44, cx + 8, 60), fill=C["cream"]); a = giro * (1 + k * .5) + k; d.line((cx, 52, cx + 6 * math.sin(a), 52 - 6 * math.cos(a)), fill=C["red"]); d.point((cx, 52), fill=C["ink"])
    for k in range(4): d.ellipse((47 + k * 18, 72, 54 + k * 18, 79), fill=C[("red", "gold", "mint", "sky")[k] if not luz_ or int(giro * 2 + k) % 4 else "white"])
    if corte > 0:
        h = int((y1 - y0 - 14) * corte); d.rectangle((x0 + 12, y0 + 8, x1 - 12, y0 + 8 + h), fill=C["ink"]); d.rectangle((x0 + 12, y0 + 8, x1 - 12, y0 + 8 + h), outline=C["gold"])
        if corte > .9:
            for cx in (52, 112): d.ellipse((cx - 9, 40, cx + 9, 58), fill=C["slate"]); d.ellipse((cx - 3, 46, cx + 3, 52), fill=C["grey"]); d.line((cx, 49, cx + 8 * math.sin(giro), 49 - 8 * math.cos(giro)), fill=C["ice"])
            d.line((52, 40, 112, 40), fill=C["grey"]); d.line((52, 58, 112, 58), fill=C["grey"])
    return contorno(c)


def pin(col="red"):
    c = capa(16, 24); d = lapiz(c); d.ellipse((1, 1, 14, 14), fill=C[col]); d.polygon([(3, 11), (12, 11), (8, 22), (7, 22)], fill=C[col]); d.ellipse((5, 5, 10, 10), fill=C["white"]); return contorno(c)


def ficha(lineas, w=150, h=80, foto=None, cab="wine", titulo=None):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, 1, w, 13), fill=C[cab]); d.rectangle((1, h - 2, w, h), fill=C["sand"])
    if titulo: texto(c, w // 2 + 1, 4, titulo, 8, "white", None, True)
    x = 7
    if foto: d.rectangle((6, 18, 6 + foto.width + 1, 19 + foto.height), fill=C["ice"], outline=C["choco"]); pega(c, foto, 7, 19); x = foto.width + 14
    for k, l in enumerate(lineas):
        l, col = l if isinstance(l, tuple) else (l, "ink"); texto(c, x, 19 + k * 12, l, 8, col, None)
    return contorno(c)


def silueta(im, col, borde=None):
    a = np.array(im); m = a[..., 3] > 0; a[m] = C[col]; r = Image.fromarray(a)
    return contorno(r, borde) if borde else r


def telon(im, k, t=0):
    """Telón de teatro: k=1 cerrado, k=0 abierto (deja los laterales y el bambalinón)."""
    d = lapiz(im); w = int(34 + (W // 2 - 32) * k)
    for lado in (0, 1):
        for x in range(0, w, 8):
            xx = x if lado == 0 else W - 1 - x; q = int(2 * math.sin(t * 1.3 + x * .3)); a, b = sorted((xx, xx + (7 if lado == 0 else -7)))
            d.rectangle((a, 0, b, 186 + q), fill=C["red"]); d.line((a + 1, 0, a + 1, 186 + q), fill=C["blush"]); d.line((b, 0, b, 186 + q), fill=C["wine"]); d.line((b - 1, 0, b - 1, 186 + q), fill=C["wine"])
        a, b = sorted((0 if lado == 0 else W - 1, w if lado == 0 else W - 1 - w)); d.rectangle((a, 182, b, 187), fill=C["gold"])
    for x in range(0, W, 32): d.pieslice((x - 2, -18, x + 34, 26), 0, 180, fill=C["red"]); d.arc((x - 2, -18, x + 34, 26), 0, 180, fill=C["gold"], width=2)
    d.rectangle((0, 0, W, 5), fill=C["gold"]); d.rectangle((0, 188, W, H), fill=C["brown"]); d.line((0, 188, W, 188), fill=C["tan"])
    for y in (195, 204): d.line((0, y, W, y), fill=C["choco"])
    return im


def anzuelo(im, x, y, cebo=None):
    d = lapiz(im); d.line((x, -2, x, y - 6), fill=C["white"]); d.arc((x - 14, y - 14, x, y + 10), 0, 200, fill=C["grey"], width=3); d.line((x, y - 8, x, y), fill=C["grey"], width=2)
    if cebo is not None: pega(im, cebo, x - 7 - cebo.width // 2, y - 2)


def pez(col="green", col2="mint", izq=False, bigote=True, ojo=0):
    c = capa(60, 38); d = lapiz(c); d.polygon([(1, 6), (16, 18), (1, 31)], fill=C[col]); d.ellipse((9, 4, 54, 33), fill=C[col]); d.chord((9, 4, 54, 33), 20, 160, fill=C[col2]); d.polygon([(24, 6), (34, 1), (40, 7)], fill=C[col])
    d.ellipse((39, 10, 49, 20), fill=C["white"]); d.rectangle((44 + ojo, 13, 46 + ojo, 17), fill=C["ink"]); d.arc((22, 12, 32, 26), 280, 80, fill=C["pine"])
    if bigote: d.line((44, 24, 57, 23), fill=C["brown"], width=2); d.line((55, 22, 58, 20), fill=C["brown"], width=2)
    c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


def aguja(im, x, y, v, a, b, r=34, titulo=None):
    """Medidor semicircular; v 0-1."""
    d = lapiz(im); d.pieslice((x - r - 3, y - r - 3, x + r + 3, y + r + 3), 180, 360, fill=C["ink"])
    for k, col in enumerate(("mint", "gold", "orange", "red")): d.pieslice((x - r, y - r, x + r, y + r), 180 + 45 * k, 225 + 45 * k, fill=C[col])
    d.pieslice((x - r + 11, y - r + 11, x + r - 11, y + r - 11), 180, 360, fill=C["cream"]); an = math.pi * (1 - v); d.line((x, y, x + (r - 5) * math.cos(an), y - (r - 5) * math.sin(an)), fill=C["ink"], width=3); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["ink"]); d.rectangle((x - r - 3, y + 1, x + r + 3, y + 3), fill=C["ink"])
    texto(im, x - r, y + 7, a, 8, "white", centro=True); texto(im, x + r, y + 7, b, 8, "white", centro=True)
    if titulo: texto(im, x, y - r - 16, titulo, 8, "white", centro=True)


def barco(w=200):
    c = capa(w, 84); d = lapiz(c); d.polygon([(2, 46), (w - 4, 40), (w - 22, 78), (20, 78)], fill=C["coal"]); d.polygon([(14, 68), (w - 16, 68), (w - 22, 78), (20, 78)], fill=C["wine"]); d.line((2, 46, w - 4, 40), fill=C["cream"], width=2)
    d.rectangle((34, 32, w - 44, 43), fill=C["cream"]); d.rectangle((48, 24, w - 60, 32), fill=C["white"])
    for x in range(40, w - 48, 9): d.rectangle((x, 36, x + 3, 39), fill=C["blue"])
    for x in range(26, w - 30, 11): d.point([(x, 54), (x + 1, 54), (x, 55), (x + 1, 55)], fill=C["gold"])
    for x in range(58, w - 70, 30): d.polygon([(x, 24), (x + 3, 4), (x + 15, 4), (x + 14, 24)], fill=C["red"]); d.rectangle((x + 3, 4, x + 15, 9), fill=C["ink"])
    return contorno(c)


def olas(im, y, t, a="blue", b="sky", vel=18):
    d = lapiz(im); d.rectangle((0, y, W, H), fill=C[a])
    for k in range(7):
        yy = y + 2 + k * k * 1.6
        for x in range(-40, W + 40, 34 + k * 6): xx = (x + t * vel * (1 + k * .3) + k * 17) % (W + 80) - 40; d.line((xx, yy, xx + 8 + k * 2, yy), fill=C[b])


@lru_cache(None)
def rascacielos(seed=1, w=420, h=130, col="navy", luz_="gold", alt=(40, 118)):
    r = random.Random(seed); im = capa(w, h); d = lapiz(im); x = -6
    while x < w:
        aw, ah = r.randint(16, 32), r.randint(*alt); y = h - ah; d.rectangle((x, y, x + aw, h), fill=C[col])
        if r.random() < .5: d.rectangle((x + 4, y - 7, x + aw - 4, y), fill=C[col]); d.rectangle((x + aw // 2 - 1, y - 18, x + aw // 2, y - 7), fill=C[col])
        for wy in range(y + 4, h, 7):
            for wx in range(x + 3, x + aw - 3, 5):
                if r.random() < .4: d.rectangle((wx, wy, wx + 1, wy + 2), fill=C[luz_])
        x += aw + 1
    return im


def rejas(im, k=1.0, paso=26):
    d = lapiz(im); y = int(H * k)
    for x in range(8, W, paso): d.rectangle((x, 0, x + 5, y), fill=C["slate"]); d.line((x + 1, 0, x + 1, y), fill=C["grey"]); d.line((x + 5, 0, x + 5, y), fill=C["ink"])
    for yy in (14, 176):
        if yy < y: d.rectangle((0, yy, W, yy + 6), fill=C["slate"]); d.line((0, yy + 1, W, yy + 1), fill=C["grey"]); d.line((0, yy + 6, W, yy + 6), fill=C["ink"])


def archivador(abre=0.0, etiqueta="1925", n=3):
    c = capa(110, 160); d = lapiz(c); d.rectangle((14, 1, 95, 158), fill=C["slate"]); d.line((15, 2, 15, 157), fill=C["grey"])
    for k in range(n): y = 6 + k * 51; d.rectangle((19, y, 90, y + 45), fill=C["slate"], outline=C["coal"]); d.rectangle((38, y + 9, 71, y + 20), fill=C["cream"]); d.rectangle((48, y + 28, 61, y + 32), fill=C["gold"])
    if abre > 0: q = int(18 * abre); y = 57; d.rectangle((19, y, 90, y + 16), fill=C["ink"]); d.rectangle((19 - q // 3, y + 14, 90 + q // 3, y + 45 + q), fill=C["slate"], outline=C["ink"]); w = max(37, ancho(etiqueta) + 5); d.rectangle((55 - w // 2, y + 20 + q // 2, 55 + w // 2, y + 32 + q // 2), fill=C["cream"]); d.rectangle((46, y + 37 + q // 2, 63, y + 41 + q // 2), fill=C["gold"]); texto(c, 55, y + 22 + q // 2, etiqueta, 8, "ink", None, True)
    else: texto(c, 55, 68, etiqueta, 8, "ink", None, True)
    return contorno(c)


def esposas():
    c = capa(56, 26); d = lapiz(c)
    for x in (2, 32): d.ellipse((x, 3, x + 20, 23), outline=C["grey"], width=3); d.arc((x, 3, x + 20, 23), 200, 290, fill=C["ice"])
    for x in (22, 27): d.ellipse((x, 11, x + 6, 16), outline=C["grey"])
    return contorno(c)


# ---------- movimiento ----------
def cae(im, sp, t, t0, x, y, d=.6):
    if t < t0: return False
    pega(im, sp, x - sp.width // 2, -sp.height + (y + sp.height) * rebote(t - t0, d)); return True


def entra(im, sp, t, t0, x, y, dx=0, dy=0, d=.35):
    if t < t0: return False
    k = 1 - sale(t - t0, d); pega(im, sp, x + dx * k, y + dy * k); return True


def sella(im, s, t, t0, x, y, col="red", ang=8, tam=16):
    if t < t0: return False
    sp = sello(s, col, tam, ang, 1 + 1.4 * (1 - sale(t - t0, .16))); pega(im, sp, x - sp.width // 2, y - sp.height // 2); return True


def humo(im, x, y, q, d=.6):
    if not 0 <= q < d: return
    e = lapiz(im); k = q / d
    for j in range(9): a = j * 2.4; r = 15 * (1 - k) * (.6 + .4 * (j % 3) / 2) + 1; px, py = x + math.cos(a) * 26 * sale(k, 1), y + math.sin(a) * 26 * sale(k, 1) - 12 * k; e.ellipse((px - r, py - r, px + r, py + r), fill=C["white" if j % 2 else "grey"])


def barra(im, x, y, nombre, v, col="mint", n=10, w=76):
    """Atributo de personaje estilo videojuego."""
    d = lapiz(im); texto(im, x, y, nombre, 8, "white"); x += w
    for k in range(n): d.rectangle((x + k * 7, y, x + k * 7 + 5, y + 8), fill=C["ink"]); d.rectangle((x + k * 7 + 1, y + 1, x + k * 7 + 4, y + 7), fill=C[col] if k < v else C["slate"])


def cruz(im, x, y, r=12, w=5, col="red"):
    d = lapiz(im); d.line((x - r, y - r, x + r, y + r), fill=C["ink"], width=w + 2); d.line((x - r, y + r, x + r, y - r), fill=C["ink"], width=w + 2); d.line((x - r, y - r, x + r, y + r), fill=C[col], width=w); d.line((x - r, y + r, x + r, y - r), fill=C[col], width=w)


def visto(im, x, y, r=12, w=5):
    d = lapiz(im); P = [(x - r, y), (x - r // 3, y + r * .7), (x + r, y - r * .8)]; d.line(P, fill=C["ink"], width=w + 2, joint="curve"); d.line(P, fill=C["mint"], width=w, joint="curve")


def flecha(im, x0, y0, x1, y1, col="gold", w=4):
    d = lapiz(im); a = math.atan2(y1 - y0, x1 - x0)
    for ww, c in ((w + 2, "ink"), (w, col)):
        d.line((x0, y0, x1 - 6 * math.cos(a), y1 - 6 * math.sin(a)), fill=C[c], width=ww); e = 1 if c == "ink" else 0
        d.polygon([(x1 + e * math.cos(a), y1 + e * math.sin(a)), (x1 - 11 * math.cos(a - .5), y1 - 11 * math.sin(a - .5)), (x1 - 11 * math.cos(a + .5), y1 - 11 * math.sin(a + .5))], fill=C[c])


@lru_cache(None)
def pizarra():
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); r = random.Random(2)
    for _ in range(260): x, y = r.randrange(W), r.randrange(H); d.line((x, y, x + r.randint(2, 9), y - 1), fill=C["green"])
    im = luz(im, 192, 90, 190, "ink", 200); d = lapiz(im)
    d.rectangle((0, 0, W - 1, 5), fill=C["tan"]); d.rectangle((0, 0, 5, H), fill=C["tan"]); d.rectangle((W - 6, 0, W, H), fill=C["tan"]); d.rectangle((0, 188, W, H), fill=C["brown"]); d.line((0, 188, W, 188), fill=C["sand"])
    return im


def amplia(sp, k): return sp.resize((sp.width * k, sp.height * k), Image.NEAREST)
