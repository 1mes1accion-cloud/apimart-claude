"""El Oeste de 1872: el desierto de Colorado, San Francisco, la tienda de Londres, hormigueros y piedras preciosas (se apoya en cleveland.py)."""
from cleveland import *
from cleveland import _cab
from paris import *

_f = lambda c1, c2, c3: dict(sombrero="fieltro", gorra=c1, gorra2=c2, gorra3=c3)
GENTE.update({
    "arnold": GENTE["busca0"], "slack": GENTE["busca1"], "arnoldc": _cab(CASTAÑO, PARDA, "gold", barba=1, sombrero="chistera"), "slackc": _cab(ROJO, AZUL, "green", barba=1, bigote=1, sombrero="bombin"),
    "roberts": _cab(NEGRO, GRANA, "gold", bigote=1), "ralston": _cab(GRIS, AZUL, "gold", patillas=1, sombrero="calvo"), "harp": _cab(NEGRO, VERDE, "red", bigote=1, perilla=1), "harpc": _cab(NEGRO, VERDE, "red", bigote=1, perilla=1, **_f("green", "pine", "mint")),
    "harpv": _cab(CANO, VERDE, "red", bigote=1, perilla=1), "cooper": _cab(RUBIO, GRISA, "wine", gafas=1, sombrero="calvo"), "keller": _cab(CASTAÑO, VERDE, "cream", bigote=1, gafas=1), "tiffany": _cab(GRIS, NEGRA, "sky", patillas=1),
    "general9": dict(pelo="choco", pelo2="brown", traje="militar", saco=AZUL, sombrero=None, bigote=1, perilla=1), "janin": _cab(NEGRO, GRISA, "gold", bigote=1), "janinc": _cab(NEGRO, GRISA, "gold", bigote=1, **_f("slate", "coal", "grey")),
    "rubery": _cab(RUBIO, ("mag", "dusk", "blush"), "sky", sombrero="bombin"), "king": _cab(RUBIO, ("blue", "navy", "sky"), "red", barba=1, bigote=1), "kingc": _cab(RUBIO, ("blue", "navy", "sky"), "red", barba=1, bigote=1, **_f("sand", "tan", "cream")),
    "kingt": _cab(RUBIO, NEGRA, "grey", barba=1, bigote=1, sombrero="bombin"), "geo0": _cab(CASTAÑO, PARDA, "green", bigote=1, **_f("grey", "slate", "ice")), "geo1": _cab(NEGRO, GRANA, "sky", barba=1, **_f("tan", "brown", "sand")),
    "berry": _cab(NEGRO, ("grey", "slate", "ice"), "red", bigote=1, sombrero="bombin"), "colton": _cab(ROJO, NEGRA, "gold", barba=1, sombrero="chistera"), "slackv": dict(pelo="ice", pelo2="white", traje="obrero", saco=("slate", "coal", "grey"), sombrero=None, barba=1, bigote=1),
    "dir0": _cab(GRIS, NEGRA, "wine", patillas=1, sombrero="chistera"), "dir1": _cab(NEGRO, VERDE, "gold", bigote=1, sombrero="chistera"), "dir2": _cab(ROJO, GRANA, "sky", barba=1, sombrero="chistera"), "dir3": _cab(CANO, AZUL, "red", barba=1, bigote=1, sombrero="chistera"), "dir4": _cab(RUBIO, PARDA, "green", gafas=1, sombrero="chistera"),
    "carnicero": GENTE["bq2"],
})
FIGURAS.update({
    "arnold": FIGURAS["busca0"], "slack": FIGURAS["busca1"], "arnoldc": ("brown", "tan", "choco", "choco", "chistera", "ink"), "slackc": ("navy", "blue", "coal", "orange", "bombin", "choco"), "harpc": ("green", "mint", "choco", "ink", "fieltro", "pine"), "janinc": ("slate", "grey", "coal", "ink", "fieltro", "coal"),
    "rubery": ("mag", "blush", "cream", "tan", "bombin", "choco"), "roberts": ("wine", "mag", "coal", "ink", None, None), "ralston": ("navy", "blue", "coal", "grey", None, None), "kingc": ("blue", "sky", "choco", "tan", "fieltro", "sand"), "king": ("blue", "sky", "choco", "tan", None, None), "kingt": ("coal", "slate", "ink", "tan", "bombin", "ink"),
    "geo0": ("brown", "tan", "choco", "choco", "fieltro", "grey"), "geo1": ("wine", "mag", "coal", "ink", "fieltro", "tan"), "berry": ("grey", "ice", "slate", "ink", "bombin", "choco"), "colton": ("coal", "slate", "ink", "orange", "chistera", "ink"), "slackv": ("slate", "grey", "coal", "ice", None, None),
    "dir0": ("coal", "slate", "ink", "grey", "chistera", "ink"), "dir1": ("pine", "green", "coal", "ink", "chistera", "ink"), "dir2": ("wine", "mag", "coal", "orange", "chistera", "choco"), "dir3": ("navy", "blue", "ink", "ice", "chistera", "ink"), "dir4": ("brown", "tan", "coal", "tan", "chistera", "choco"),
})
DAMAS.update({"ada_": dict(pelo=("ink", "choco"), saco=("dusk", "coal", "mag"), adorno=None, cuello="encaje")})
OSCURA = {"skin": "tan", "skin2": "brown", "skin3": "choco", "blush": "orange"}


def cambia(im, m):
    """Cambia colores exactos de la paleta."""
    a = np.array(im); o = a.copy()
    for k, v in m.items(): o[(a == np.array(C[k])).all(-1)] = C[v]
    return Image.fromarray(o)


@lru_cache(500)
def ada(boca=0.0, parpado=False, mira=0, gesto="normal"): return cambia(dama("ada_", boca, parpado, mira, gesto), OSCURA)


@lru_cache(None)
def adita(pose="pie", paso=0, izq=False): return cambia(damita("ada_", pose, paso, izq), OSCURA)


# ============ PIEDRAS ============
GEMAS = dict(diamante=("ice", "sky", "white"), rubi=("red", "wine", "blush"), zafiro=("blue", "navy", "sky"), esmeralda=("green", "pine", "mint"), amatista=("mag", "dusk", "blush"))


@lru_cache(None)
def gema(q="diamante", w=20):
    a, b, l = GEMAS[q]; c = capa(w + 2, int(w * .8) + 2); d = lapiz(c); h = int(w * .8); k = h * .35; d.polygon([(w * .22, 1), (w * .78, 1), (w, k), (w * .5, h), (1, k)], fill=C[a]); d.polygon([(w * .78, 1), (w, k), (w * .5, h), (w * .64, k)], fill=C[b])
    if w > 9: d.line((1, k, w, k), fill=C[l]); d.line((w * .36, k, w * .5, h), fill=C[l]); d.line((w * .36, k, w * .5, 1), fill=C[l])
    return contorno(c)


@lru_cache(None)
def bruta(q="diamante", w=20, s=0):
    """Piedra en bruto: un canto irregular con dos caras."""
    a, b, l = GEMAS[q]; r = random.Random(s + w); c = capa(w + 2, w + 2); d = lapiz(c); o = w / 2 + .5; P = [(o + math.cos(k * math.pi / 3.5) * w * r.uniform(.36, .5), o + math.sin(k * math.pi / 3.5) * w * r.uniform(.3, .44)) for k in range(7)]
    d.polygon(P, fill=C[a]); d.polygon([P[0], P[1], P[2], (o + 1, o)], fill=C[b]); d.line([P[4], (o, o), P[5]], fill=C[l]); return contorno(c)


def puno(im, x, y, n=9, t=0, r=16, tam=(8, 11, 14), sem=1, tipos=("diamante", "rubi", "diamante", "diamante", "zafiro", "esmeralda")):
    """Montoncito de piedras alrededor de (x, y), apoyado en y."""
    g = random.Random(sem)
    for k in range(n): w = g.choice(tam); a = g.uniform(-1, 1); pega(im, bruta(g.choice(tipos), w, k % 5), x + a * r - w / 2, y - w * .8 - (1 - abs(a)) * r * .5 * g.random())


@lru_cache(None)
def bolsa(k=1, abierta=False):
    """La bolsita de cuero, 40x44 por k."""
    c = capa(40, 44); d = lapiz(c); d.polygon([(12, 14), (28, 14), (36, 28), (34, 40), (6, 40), (4, 28)], fill=C["tan"]); d.polygon([(26, 14), (28, 14), (36, 28), (34, 40), (26, 40), (30, 28)], fill=C["brown"]); d.line([(8, 27), (12, 19)], fill=C["sand"], width=2)
    if abierta: d.ellipse((9, 6, 31, 16), fill=C["choco"], outline=C["sand"])
    else: d.polygon([(8, 3), (14, 7), (20, 2), (26, 7), (32, 3), (27, 13), (13, 13)], fill=C["tan"]); d.line((11, 13, 29, 13), fill=C["gold"], width=2)
    d.polygon([(16, 24), (24, 24), (26, 28), (20, 34), (14, 28)], fill=C["sand"]); return contorno(amplia(c, k) if k > 1 else c)


# ============ DESIERTO ============
def _mata(d, x, y, k, a, b):
    for q in range(-3, 4): d.line((x, y, x + q * k * .9, y - k * (2.4 - abs(q) * .35)), fill=C[a if q % 2 else b])


@lru_cache(None)
def _desierto(tipo):
    P = dict(nieve=[(0, "slate"), (60, "grey"), (112, "ice")], verano=[(0, "sky"), (64, "ice"), (112, "cream")], noche=[(0, "ink"), (60, "navy"), (112, "blue")], ocaso=[(0, "navy"), (40, "dusk"), (80, "mag"), (112, "orange")], alba=[(0, "navy"), (50, "blue"), (90, "mag"), (112, "peach")])[tipo]
    im = degradado(P); d = lapiz(im); r = random.Random(7)
    lejos, cerca, tierra, tierra2, m1, m2 = dict(nieve=("grey", "slate", "white", "ice", "pine", "green"), verano=("sky", "mag", "sand", "tan", "green", "mint"), noche=("navy", "coal", "navy", "coal", "ink", "slate"), ocaso=("mag", "dusk", "tan", "brown", "pine", "green"), alba=("blue", "dusk", "slate", "coal", "ink", "pine"))[tipo]
    if tipo in ("noche", "alba"): [d.point((r.randrange(W), r.randrange(90 if tipo == "noche" else 36)), fill=C[r.choice(("white", "cream", "sky"))]) for _ in range(80 if tipo == "noche" else 20)]
    d.polygon([(-10, 114), (30, 78), (62, 92), (104, 58), (138, 86), (170, 74), (214, 100), (262, 66), (300, 88), (346, 70), (400, 114)], fill=C[lejos])
    if tipo == "nieve": [d.polygon(q, fill=C["white"]) for q in ([(104, 58), (90, 69), (99, 67), (106, 73), (113, 67), (122, 73)], [(262, 66), (248, 76), (258, 74), (266, 80), (276, 76)], [(30, 78), (20, 88), (32, 85), (42, 86)], [(346, 70), (334, 78), (346, 77), (360, 80)])]
    for x, w, h in ((-20, 96, 26), (286, 120, 34), (150, 70, 16)):          # mesetas de pared recta
        d.polygon([(x, 118), (x + 8, 118 - h), (x + w - 8, 118 - h), (x + w, 118)], fill=C[cerca]); d.line((x + 9, 118 - h, x + w - 9, 118 - h), fill=C["white" if tipo == "nieve" else tierra], width=2); [d.line((q, 121 - h, q, 117), fill=C[lejos]) for q in range(x + 16, x + w - 8, 11)]
    d.rectangle((0, 116, W, H), fill=C[tierra])
    by = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]; a = np.array(im); yy = np.arange(H)[:, None]; a[(yy > 116) & (((yy - 116) / 150) > by)] = C[tierra2]; im = Image.fromarray(a); d = lapiz(im)
    for _ in range(46): y = r.randrange(122, 214); k = 1.5 + (y - 116) / 20; _mata(d, r.randrange(W), y, k, m1, m2)
    for _ in range(40): x, y = r.randrange(W), r.randrange(122, 214); d.line((x, y, x + r.randrange(2, 9), y), fill=C["tan" if tipo in ("nieve", "ocaso") else "brown" if tipo == "verano" else "slate"])
    return im


def desierto(t, tipo="nieve", nieva=True):
    im = _desierto(tipo).copy(); return nieve(im, t, 60, 30, 5) if tipo == "nieve" and nieva else im


@lru_cache(None)
def hormiguero(k2=True, rubi=False, nev=True, esc=1):
    """Un hormiguero por fuera, 200x96: la puerta de las hormigas arriba (92, 26); con k2, el otro agujero a la derecha (142, 52)."""
    c = capa(200, 96); d = lapiz(c); r = random.Random(4); d.polygon([(4, 92), (36, 62), (66, 34), (84, 22), (104, 21), (124, 34), (160, 62), (196, 92)], fill=C["tan"]); d.polygon([(104, 21), (124, 34), (160, 62), (196, 92), (120, 92), (112, 50)], fill=C["brown"])
    for _ in range(300):
        x, y = r.randrange(12, 188), r.randrange(26, 91)
        if c.getpixel((x, y))[3]: w = r.randrange(1, 4); d.ellipse((x, y, x + w, y + w - 1), fill=C[r.choice(("sand", "sand", "cream", "tan", "choco", "grey") if x < 112 else ("tan", "tan", "choco", "sand", "slate"))])
    if nev: d.polygon([(4, 92), (30, 68), (44, 74), (58, 86), (80, 92)], fill=C["white"]); d.polygon([(196, 92), (176, 76), (160, 84), (140, 92)], fill=C["ice"])
    d.ellipse((82, 20, 104, 32), fill=C["choco"], outline=C["sand"]); d.ellipse((86, 23, 100, 31), fill=C["ink"])
    if k2: d.polygon([(128, 48), (136, 41), (152, 42), (160, 52), (153, 62), (137, 62)], fill=C["choco"]); d.polygon([(132, 50), (138, 45), (150, 46), (156, 53), (150, 59), (139, 59)], fill=C["ink"]); [d.line(q, fill=C["sand"]) for q in ([(128, 48), (121, 44)], [(136, 41), (133, 34)], [(152, 42), (158, 36)], [(160, 52), (168, 53)])]
    if rubi: pega(c, bruta("rubi", 13, 1), 88 if not k2 else 139, 16 if not k2 else 46)
    c = contorno(c); return amplia(c, esc) if esc > 1 else c


@lru_cache(None)
def hormiga(e=1.0, p=0, izq=False, ojo=0, brazo=0):
    """Hormiga simpática mirando a la derecha; e=1 mide 60x40. brazo: 1 se rasca la cabeza."""
    c = capa(int(64 * e) + 2, int(46 * e) + 2); d = lapiz(c); E = lambda x0, y0, x1, y1, f, o=None: d.ellipse((x0 * e, y0 * e, x1 * e, y1 * e), fill=C[f], outline=C[o] if o else None); L = lambda P, f, w=1: d.line([(x * e, y * e) for x, y in P], fill=C[f], width=max(1, int(w * e + .5)))
    a = (0, 3, 0, -3)[p % 4]
    for x, s in ((24, 1), (30, -1), (36, 1)): L([(x, 28), (x - 6 + s * a, 34), (x - 8 + s * a, 43)], "ink", 2)
    E(2, 14, 23, 34, "wine"); E(5, 16, 15, 24, "red"); E(20, 20, 35, 31, "wine"); E(32, 8, 55, 30, "wine"); E(35, 10, 47, 18, "red")
    L([(44, 10), (48, 2), (54, 1)], "ink", 2); L([(39, 9), (39, 2), (44, -1)], "ink", 2)
    if e >= .7: E(43, 13, 53, 24, "white"); E(47 + ojo, 16, 51 + ojo, 21, "ink"); L([(44, 26), (50, 27)], "ink", 1)
    else: E(46, 14, 51, 20, "white")
    if brazo: L([(31, 24), (27, 12), (35, 5 + (p % 2) * 2)], "ink", 2)
    c = contorno(c) if e >= .7 else c; return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


TUNEL = [(120, 58), (112, 84), (128, 108), (108, 134), (132, 160), (118, 190)]; TUNEL2 = [(128, 108), (166, 116), (196, 138), (226, 150)]; TUNEL3 = [(108, 134), (74, 142), (48, 166)]


@lru_cache(None)
def _corte(hoyo2, nev):
    im = degradado([(0, "slate"), (50, "ice")] if nev else [(0, "sky"), (50, "cream")]); d = lapiz(im); r = random.Random(9); d.polygon([(0, 74), (54, 72), (92, 58), (118, 48), (140, 54), (176, 70), (250, 74), (W, 72), (W, H), (0, H)], fill=C["brown"])
    for _ in range(420): x, y = r.randrange(W), r.randrange(78, H); w = r.randrange(1, 5); d.ellipse((x, y, x + w, y + w * .7), fill=C[r.choice(("tan", "choco", "tan", "slate"))])
    d.rectangle((0, 196, W, H), fill=C["choco"]); [d.line((x, 197 + (x * 7) % 9, x + 16, 197 + (x * 7) % 9), fill=C["brown"]) for x in range(0, W, 22)]
    d.line([(0, 74), (54, 72), (92, 58), (118, 48), (140, 54), (176, 70), (250, 74), (W, 72)], fill=C["white" if nev else "sand"], width=4)
    for T, w in ((TUNEL, 13), (TUNEL2, 11), (TUNEL3, 11)): d.line(T, fill=C["ink"], width=w); [d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=C["ink"]) for x, y in T]
    for x, y, a, b in ((228, 152, 26, 13), (46, 168, 24, 12), (118, 186, 26, 11)): d.ellipse((x - a, y - b, x + a, y + b), fill=C["ink"], outline=C["choco"])
    [d.ellipse((x, y, x + 6, y + 8), fill=C["cream"]) for x, y in ((216, 152), (224, 154), (232, 151), (240, 153))]; [d.rectangle((x, y, x + 3, y + 3), fill=C["gold"]) for x, y in ((34, 170), (40, 172), (47, 171), (54, 170))]
    d.ellipse((108, 44, 132, 56), fill=C["ink"], outline=C["sand"])
    if hoyo2: d.polygon([(296, 70), (322, 70), (315, 88), (314, 132), (304, 136), (303, 88)], fill=C["ink"], outline=C["choco"]); d.line((290, 70, 298, 66), fill=C["sand"], width=3); d.line((320, 66, 330, 70), fill=C["sand"], width=3)
    return im


def _por(T, k):
    """Punto a la fracción k de una línea quebrada, y si va hacia la izquierda."""
    L = [math.dist(a, b) for a, b in zip(T, T[1:])]; s = cl(k) * sum(L)
    for (a, b), l in zip(zip(T, T[1:]), L):
        if s <= l: f = s / l; return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, b[0] < a[0]
        s -= l
    return *T[-1], False


def corte(t, hoyo2=True, rubi=True, palo=None, nev=True):
    """El hormiguero por dentro. palo: 0 fuera, 1 hasta el fondo del segundo agujero (en x=309)."""
    im = _corte(hoyo2 if palo is None else palo >= .98 or hoyo2, nev).copy()
    for k in range(9):
        T = (TUNEL, TUNEL[:3] + TUNEL2[1:], TUNEL[:4] + TUNEL3[1:])[k % 3]; q = (t * .12 + k * .23) % 2; b = q > 1; x, y, iz = _por(T, 2 - q if b else q); pega(im, hormiga(.26, int(t * 10 + k), iz != b), x - 8, y - 6)
    if rubi: pega(im, bruta("rubi", 13, 1), 302, 122)
    if palo is not None: d = lapiz(im); y = 6 + 126 * cl(palo); d.line((310 + 10 * (1 - palo), y - 150, 309, y), fill=C["ink"], width=7); d.line((310 + 10 * (1 - palo), y - 150, 309, y - 1), fill=C["sand"], width=4)
    return im


@lru_cache(None)
def pisada(k=0, col="grey", esc=1):
    c = capa(16, 34); d = lapiz(c); d.ellipse((2, 1, 13, 18), fill=C[col]); d.rectangle((4, 14, 10, 20), fill=C[col]); d.ellipse((3, 22, 11, 32), fill=C[col]); c = c.transpose(Image.FLIP_LEFT_RIGHT) if k else c; return amplia(c, esc) if esc > 1 else c


@lru_cache(None)
def jinete(quien="arnold", p=0, izq=False, nev=False):
    """Hombre a caballo, 78x94."""
    c = capa(78, 96); f = figura(quien, "sentado"); g = f.crop((0, 0, 56, 56)); pega(c, g, 6, 0); pega(c, caballo(p), 2, 38); d = lapiz(c); d.polygon([(28, 48), (40, 48), (42, 66), (36, 72), (30, 66)], fill=C[FIGURAS[quien][2]], outline=C["ink"]); d.rectangle((36, 70, 44, 74), fill=C["ink"]); d.line((44, 44, 60, 50), fill=C["ink"])
    return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


# ============ SAN FRANCISCO ============
@lru_cache(None)
def _sanfran(tipo):
    N = tipo == "noche"; im = (cielo("noche") if N else cielo("ocaso") if tipo == "ocaso" else degradado([(0, "sky"), (90, "ice"), (128, "cream")])).copy(); d = lapiz(im); d.rectangle((0, 128, W, H), fill=C["navy" if N else "blue"]); [d.line((x, y, x + 16, y), fill=C["slate" if N else "peach" if tipo == "ocaso" else "ice"]) for y in range(132, 160, 6) for x in range(-(y * 5 % 30), W, 44)]
    [(d.line((x, 84, x, 130), fill=C["ink"], width=2), d.line((x - 12, 96, x + 12, 96), fill=C["ink"]), d.line((x - 9, 108, x + 9, 108), fill=C["ink"])) for x in (36, 62, 98)]; d.polygon([(16, 128), (118, 128), (106, 140), (26, 140)], fill=C["ink"])
    d.polygon([(110, H), (150, 176), (W, 96), (W, H)], fill=C["choco" if N else "tan"], outline=C["ink"]); cs = ("slate", "dusk", "coal", "blue", "slate") if N else ("cream", "mint", "peach", "ice", "sand")
    for k in range(6):
        x = 158 + k * 40; y = 178 - int((x - 150) * .34); d.rectangle((x, y - 46, x + 34, y + 14), fill=C[cs[k % 5]], outline=C["ink"]); d.polygon([(x - 3, y - 45), (x + 17, y - 66), (x + 37, y - 45)], fill=C["coal" if N else "wine"], outline=C["ink"])
        [d.rectangle((x + q, y - 36, x + q + 8, y - 20), fill=C["gold" if not N or (k * 3 + q) % 4 < 2 else "ink"], outline=C["ink"]) for q in (5, 21)]; d.rectangle((x + 13, y - 12, x + 22, y + 10), fill=C["choco"], outline=C["ink"])
    s = "coal" if N else "brown"; d.polygon([(100, H), (150, 192), (W, 112), (W, H)], fill=C[s], outline=C["ink"]); d.polygon([(0, 184), (166, 184), (200, H), (0, H)], fill=C[s], outline=C["ink"]); [d.line((x, 185, x + 4, H), fill=C["ink" if N else "choco"]) for x in range(12, 170, 18)]; d.rectangle((120, 186, 200, H), fill=C[s]); return im


def sanfran(tipo="ocaso"): return _sanfran(tipo).copy()


@lru_cache(None)
def farol9(on=True):
    """Farola de gas, 24x96."""
    c = capa(26, 98); d = lapiz(c); d.rectangle((11, 24, 14, 94), fill=C["coal"]); d.rectangle((7, 90, 18, 96), fill=C["coal"]); d.polygon([(6, 8), (19, 8), (16, 26), (9, 26)], fill=C["gold" if on else "slate"]); d.polygon([(4, 8), (12, 1), (21, 8)], fill=C["coal"])
    if on: d.rectangle((11, 12, 14, 22), fill=C["white"])
    return contorno(c)


@lru_cache(None)
def portal_banco(k=0):
    """Puerta del banco; k 0-6 la cierra y 7 cuelga el cartel."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.rectangle((x - (y // 16 % 2) * 20, y, x + 38 - (y // 16 % 2) * 20, y + 15), outline=C["coal"]) for y in range(0, 184, 16) for x in range(0, W + 40, 40)]; d.rectangle((0, 184, W, H), fill=C["coal"]); d.line((0, 184, W, 184), fill=C["grey"], width=2)
    d.rectangle((94, 34, 290, 184), fill=C["sand"], outline=C["ink"], width=2); d.polygon([(82, 36), (192, 2), (302, 36)], fill=C["cream"], outline=C["ink"]); d.rectangle((94, 36, 290, 54), fill=C["cream"], outline=C["ink"]); texto(im, 192, 41, "BANCO DE CALIFORNIA", 8, "wine", None, True)
    for x in (100, 264): d.rectangle((x, 56, x + 20, 184), fill=C["cream"], outline=C["ink"]); [d.line((x + q, 58, x + q, 182), fill=C["sand"]) for q in (5, 10, 15)]
    d.rectangle((128, 62, 256, 184), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((150, 78, 234, 128), fill=C["peach"], outline=C["sand"]); [d.line((x, 80, x, 127), fill=C["sand"], width=2) for x in range(160, 234, 12)]; d.rectangle((140, 128, 244, 184), fill=C["tan"], outline=C["brown"]); d.rectangle((136, 124, 248, 131), fill=C["cream"], outline=C["brown"]); a = min(k, 6) / 6 * 63
    for x0, x1 in ((129, 129 + max(5, a)), (255 - max(5, a), 255)): d.rectangle((x0, 63, x1, 184), fill=C["brown"], outline=C["ink"], width=2); a > 40 and [d.rectangle((x0 + 9, y, x1 - 9, y + 40), outline=C["choco"], width=2) for y in (74, 130)]
    if k >= 6: d.ellipse((182, 118, 188, 124), fill=C["gold"]); d.ellipse((196, 118, 202, 124), fill=C["gold"])
    return im


@lru_cache(None)
def oficina9(a="pine", b="green", vista="noche", cuadro=True):
    """Despacho con ventana a la bahía a la izquierda y una lámpara; sin mesa."""
    im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im); [d.line((x, 0, x, 130), fill=C[b]) for x in range(6, W, 12)]; d.rectangle((0, 0, W, 5), fill=C["sand"]); d.rectangle((0, 130, W, 160), fill=C["brown"]); d.line((0, 130, W, 130), fill=C["tan"], width=3); [d.rectangle((x, 137, x + 50, 156), outline=C["choco"], width=2) for x in range(6, W, 62)]; d.rectangle((0, 160, W, H), fill=C["choco"]); [d.line((192 + (x - 192) * .8, 160, x, H), fill=C["ink"]) for x in range(-100, 500, 40)]
    v = _sanfran(vista).crop((150, 40, 250, 118)); d.rectangle((26, 22, 134, 108), fill=C["tan"], outline=C["ink"], width=2); im.paste(v, (30, 26)); d = lapiz(im); d.line((80, 26, 80, 104), fill=C["tan"], width=4); d.line((30, 62, 130, 62), fill=C["tan"], width=3)
    if cuadro: d.rectangle((292, 24, 352, 72), fill=C["gold"], outline=C["ink"]); d.rectangle((297, 29, 347, 67), fill=C["cream"]); d.polygon([(300, 64), (314, 44), (322, 52), (332, 38), (344, 64)], fill=C["tan"])
    return im


@lru_cache(None)
def billar():
    """Sala con mesa de billar cubierta por una sábana; el tablero va de y=120 a 178."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.line((x, 0, x, 112), fill=C["choco"]) for x in range(0, W, 16)]; d.rectangle((0, 108, W, H), fill=C["choco"]); d.line((0, 108, W, 108), fill=C["tan"], width=3)
    for x in (30, 38, 46, 338, 346, 354): d.line((x, 30, x, 100), fill=C["sand"], width=2); d.rectangle((x - 1, 28, x + 1, 32), fill=C["blue"])
    d.polygon([(70, 116), (314, 116), (350, 176), (34, 176)], fill=C["brown"], outline=C["ink"]); d.polygon([(78, 121), (306, 121), (336, 170), (48, 170)], fill=C["green"], outline=C["ink"]); d.rectangle((34, 176, 350, 192), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 192, x + 16, 214), fill=C["brown"], outline=C["ink"]) for x in (46, 322)]
    d.polygon([(150, 0), (234, 0), (262, 26), (122, 26)], fill=C["green"], outline=C["ink"]); d.rectangle((122, 26, 262, 30), fill=C["gold"]); return im


@lru_cache(None)
def sabana():
    c = capa(W, H); d = lapiz(c); d.polygon([(88, 122), (296, 122), (322, 168), (330, 184), (306, 178), (280, 186), (250, 178), (214, 186), (180, 179), (146, 187), (112, 178), (80, 186), (60, 178), (66, 164)], fill=C["white"]); [d.line(q, fill=C["ice"], width=2) for q in ([(110, 130), (96, 172)], [(284, 130), (300, 170)], [(180, 170), (178, 178)], [(250, 170), (252, 178)])]; return contorno(c)


# ============ TRUCOS DE MINA ============
@lru_cache(None)
def mina9(tipo="dia"):
    """Boca de mina con vigas; el hueco es (150, 84)-(234, 176)."""
    im = (degradado([(0, "sky"), (90, "ice"), (150, "cream")]) if tipo == "dia" else cielo("noche")).copy(); d = lapiz(im); d.polygon([(0, 150), (60, 84), (120, 48), (200, 26), (276, 50), (330, 96), (W, 130), (W, H), (0, H)], fill=C["tan"], outline=C["ink"]); r = random.Random(3)
    for _ in range(150):
        x, y = r.randrange(W), r.randrange(40, 180)
        if im.getpixel((x, y)) == C["tan"]: w = r.randrange(3, 12); d.line([(x, y), (x + w, y), (x + w + 2, y + 3)], fill=C["brown"])
    d.rectangle((0, 176, W, H), fill=C["sand"]); d.line((0, 176, W, 176), fill=C["ink"]); d.rectangle((150, 84, 234, 176), fill=C["ink"]); [d.rectangle(q, fill=C["brown"], outline=C["ink"]) for q in ((140, 78, 152, 178), (232, 78, 244, 178), (132, 68, 252, 82))]; d.line((136, 71, 248, 71), fill=C["tan"])
    d.polygon([(168, 176), (178, 130), (184, 130), (178, 176)], fill=C["slate"]); d.polygon([(206, 176), (200, 130), (206, 130), (216, 176)], fill=C["slate"]); d.line((178, 176, 150, H), fill=C["slate"], width=4); d.line((210, 176, 240, H), fill=C["slate"], width=4); return im


@lru_cache(None)
def salero(ang=0, k=1):
    """Un salero enorme, 60x96; con ang=180 queda boca abajo."""
    c = capa(60, 96); d = lapiz(c); d.polygon([(12, 30), (48, 30), (54, 92), (6, 92)], fill=C["ice"]); d.polygon([(38, 30), (48, 30), (54, 92), (42, 92)], fill=C["sky"]); d.line([(16, 36), (12, 86)], fill=C["white"], width=3); d.polygon([(10, 58), (50, 58), (54, 92), (6, 92)], fill=C["white"]); d.pieslice((8, 6, 52, 50), 180, 360, fill=C["grey"]); d.rectangle((8, 26, 52, 32), fill=C["slate"]); [d.point((x, y), fill=C["ink"]) for x, y in ((24, 12), (30, 10), (36, 12), (27, 15), (33, 15))]
    d.rectangle((15, 64, 45, 78), fill=C["wine"]); texto(c, 30, 67, "SAL", 8, "white", None, True); c = contorno(c); c = amplia(c, k) if k > 1 else c; return gira(c, ang) if ang else c


@lru_cache(None)
def taladro(p=0):
    """Broca con corona de diamantes, 64x130; p 0-3 la gira."""
    c = capa(66, 132); d = lapiz(c); d.rectangle((24, 2, 42, 84), fill=C["slate"]); d.line((27, 3, 27, 83), fill=C["grey"], width=2); [d.line((24, y + p * 5, 42, y - 8 + p * 5), fill=C["coal"], width=3) for y in range(0, 84, 20)]; d.rectangle((14, 84, 52, 108), fill=C["grey"]); d.rectangle((40, 84, 52, 108), fill=C["slate"]); d.line((14, 87, 51, 87), fill=C["ice"]); d.polygon([(14, 108), (52, 108), (46, 116), (20, 116)], fill=C["coal"])
    c = contorno(c); [pega(c, gema("diamante", 13), 9 + ((k * 13 + p * 3) % 39), 108) for k in range(3)]; return c


# ============ LONDRES ============
@lru_cache(None)
def _tienda9():
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); [d.line((x, 0, x, 136), fill=C["brown"]) for x in range(0, W, 14)]; d.rectangle((18, 18, 138, 120), fill=C["brown"], outline=C["ink"], width=2)
    v = londres(1.0).crop((120, 20, 232, 114)); im.paste(v, (22, 22)); d = lapiz(im); d.line((78, 22, 78, 116), fill=C["brown"], width=4); d.line((22, 68, 134, 68), fill=C["brown"], width=3)
    for i in range(5):
        for j in range(7): x, y = 164 + j * 30, 24 + i * 21; d.rectangle((x, y, x + 27, y + 18), fill=C["tan"], outline=C["ink"]); d.ellipse((x + 11, y + 7, x + 16, y + 12), fill=C["gold"]); d.line((x + 2, y + 2, x + 25, y + 2), fill=C["sand"])
    d.rectangle((160, 4, 376, 20), fill=C["pine"], outline=C["ink"]); texto(im, 268, 8, "PIEDRAS PRECIOSAS", 8, "gold", None, True); d.rectangle((0, 136, W, H), fill=C["ink"]); return im


def tienda9(t):
    im = _tienda9().copy(); v = capa(112, 94); lluvia(v, t, 26); d = lapiz(im); im.alpha_composite(v, (22, 22)); d.line((78, 22, 78, 116), fill=C["brown"], width=4); d.line((22, 68, 134, 68), fill=C["brown"], width=3); return im


def mostrador9(im, y=150, cubos=True):
    """Mostrador con cajones de piedras a granel, como en una confitería."""
    d = lapiz(im); d.rectangle((0, y + 16, W, H), fill=C["brown"], outline=C["ink"]); [d.line((x, y + 20, x, H), fill=C["choco"]) for x in range(20, W, 32)]; d.rectangle((0, y + 8, W, y + 18), fill=C["tan"], outline=C["ink"])
    if cubos:
        for k, (q, s) in enumerate((("diamante", "DIAMANTES"), ("rubi", "RUBÍES"), ("esmeralda", "VARIOS"))):
            x = 24 + k * 118; puno(im, x + 49, y + 9, 26, 0, 42, (7, 9, 11), k + 2, (q,) if k < 2 else ("esmeralda", "zafiro", "amatista")); d.rectangle((x, y + 4, x + 98, y + 26), fill=C["sand"], outline=C["ink"]); d.rectangle((x + 8, y + 8, x + 90, y + 22), fill=C["cream"]); texto(im, x + 49, y + 12, s, 8, "ink", None, True)


@lru_cache(None)
def pala9():
    """Pala de confitería llena de piedras, 74x40."""
    c = capa(78, 44); d = lapiz(c); puno(c, 26, 22, 12, 0, 18, (8, 10), 3); d.polygon([(2, 18), (50, 18), (46, 36), (10, 36)], fill=C["grey"], outline=C["ink"]); d.line((6, 22, 46, 22), fill=C["ice"]); d.rectangle((48, 24, 74, 30), fill=C["brown"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def bolsapapel(n=0):
    c = capa(54, 66); d = lapiz(c); n and puno(c, 26, 16, n, 0, 16, (8, 10), 5); d.polygon([(6, 12), (12, 16), (18, 11), (24, 16), (30, 11), (36, 16), (42, 11), (47, 14), (49, 63), (4, 63)], fill=C["sand"], outline=C["ink"]); d.polygon([(36, 16), (42, 11), (47, 14), (49, 63), (38, 63)], fill=C["tan"]); return contorno(c)


@lru_cache(None)
def regadera():
    c = capa(82, 58); d = lapiz(c); d.arc((22, 2, 60, 44), 180, 360, fill=C["pine"], width=4); d.rectangle((22, 22, 60, 54), fill=C["green"]); d.rectangle((50, 22, 60, 54), fill=C["pine"]); d.line((26, 26, 26, 50), fill=C["mint"], width=2); d.line((60, 46, 74, 22), fill=C["green"], width=6); d.polygon([(66, 16), (80, 22), (78, 28), (64, 22)], fill=C["mint"]); return contorno(c)


# ============ TEATRILLO ============
def teatro9(t, bal=0.0, bolsa_=0.0, dos=True):
    """Teatrillo de cartón con olas de tela. bal inclina la balsa; bolsa_ 0-1 hunde una bolsa que cuelga de un hilo."""
    im = degradado([(0, "sky"), (150, "ice")]).copy(); d = lapiz(im); pega(im, contorno(_sol9()), 52, 26 + 2 * math.sin(t)); [(d.line((x + 24, 0, x + 24, y), fill=C["grey"]), pega(im, nube(s, 54, "white"), x, y - 4)) for x, y, s in ((116, 40, 2), (196, 30, 5))]
    d.polygon([(30, 150), (76, 96), (110, 116), (150, 84), (200, 124), (250, 92), (300, 120), (352, 100), (352, 150)], fill=C["mint"], outline=C["ink"])
    def ola(y, col, bo, f, a):
        P = [(x, y + 5 * math.sin(x / 13 + t * f) + a * math.sin(t * 2)) for x in range(20, 366, 4)]; d = lapiz(im); d.polygon(P + [(366, H), (20, H)], fill=C[col]); d.line(P, fill=C[bo], width=2)
    ola(138, "blue", "sky", 3, 2); b = capa(150, 120); e = lapiz(b)
    for k, w in enumerate(("arnold", "slack")): e.line((50 + 44 * k, 90, 50 + 44 * k, 119), fill=C["sand"], width=2); pega(b, figura(w, "viva" if bal and k == 0 else "pie"), 24 + 44 * k, 20)
    [e.rectangle((18 + k * 19, 90, 35 + k * 19, 100), fill=C["tan" if k % 2 else "sand"], outline=C["ink"]) for k in range(6)]; dos and pega(b, bolsa(), 4, 52); b = b.rotate(bal * 16 * math.sin(t * 4), Image.NEAREST, center=(75, 96)); pega(im, b, 116 + 6 * math.sin(t), 48 + 3 * math.sin(t * 2.2))
    if bolsa_ > 0:
        y = 60 + 110 * cl(bolsa_); x = 268; d = lapiz(im); d.line((x + 20, 0, x + 20, y), fill=C["ink"]); pega(im, bolsa(), x, y)
    ola(160, "navy", "blue", -2.4, 3); ola(180, "blue", "sky", 3.4, 2); pega(im, _marco9(), 0, 0); return im


@lru_cache(None)
def _sol9():
    c = capa(50, 50); d = lapiz(c); [d.polygon([(25 + 24 * math.cos(a), 25 + 24 * math.sin(a)), (25 + 15 * math.cos(a - .3), 25 + 15 * math.sin(a - .3)), (25 + 15 * math.cos(a + .3), 25 + 15 * math.sin(a + .3))], fill=C["orange"]) for a in [k * math.pi / 4 for k in range(8)]]; d.ellipse((10, 10, 40, 40), fill=C["gold"]); return c


@lru_cache(None)
def _marco9():
    c = capa(W, H); d = lapiz(c); d.rectangle((0, 0, 24, H), fill=C["wine"]); d.rectangle((360, 0, W, H), fill=C["wine"]); [d.polygon([(x0, 14), (x0 + s * 34, 14), (x0 + s * 22, 70), (x0 + s * 10, 110), (x0 + s * 16, H), (x0, H)], fill=C["red"], outline=C["ink"]) for x0, s in ((20, 1), (364, -1))]; [d.line((x, 16, x, H), fill=C["wine"], width=2) for x in (26, 34, 358, 350)]
    d.rectangle((0, 0, W, 16), fill=C["gold"], outline=C["ink"]); [d.pieslice((x, 6, x + 32, 30), 0, 180, fill=C["red"], outline=C["ink"]) for x in range(0, W, 32)]; d.rectangle((0, 0, W, 16), fill=C["gold"], outline=C["ink"]); return c


# ============ MAPAS ============
CIUDAD = dict(sf=(44, 112), campo=(120, 104), wyo=(128, 84), arizona=(92, 146), ny=(250, 88), boston=(262, 78), kentucky=(206, 116), londres=(348, 60), nm=(118, 142))


@lru_cache(None)
def mapa_usa(rot=("sf", "ny", "londres")):
    """Estados Unidos, el Atlántico y un pedazo de Inglaterra sobre pergamino."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(2); [d.arc((x, y, x + 12, y + 6), 180, 360, fill=C["sky"]) for x, y in ((r.randrange(W), r.randrange(H)) for _ in range(70))]
    U = [(34, 62), (40, 56), (90, 58), (170, 60), (186, 66), (204, 72), (222, 78), (244, 68), (262, 62), (272, 66), (264, 80), (252, 92), (244, 108), (232, 122), (226, 140), (232, 164), (222, 158), (214, 144), (190, 146), (174, 150), (160, 168), (146, 156), (128, 152), (112, 156), (92, 154), (72, 148), (58, 134), (44, 118), (36, 96), (30, 78)]
    d.polygon(U, fill=C["cream"], outline=C["brown"]); d.line(U + U[:1], fill=C["brown"], width=2); d.polygon([(34, 62), (40, 56), (90, 58), (170, 60), (186, 66), (204, 72), (222, 78), (244, 68), (262, 62), (272, 66), (300, 40), (290, 14), (200, 6), (60, 10), (20, 30)], fill=C["sand"], outline=C["brown"]); d.polygon([(72, 148), (92, 154), (128, 152), (146, 156), (160, 168), (150, H), (90, H)], fill=C["sand"], outline=C["brown"])
    [d.polygon([(x, y), (x + 5, y - 9), (x + 10, y)], fill=C["tan"], outline=C["brown"]) for x, y in ((100, 82), (112, 90), (104, 116), (112, 128), (94, 96), (132, 116), (52, 92), (56, 104))]; d.line([(176, 66), (170, 90), (180, 112), (184, 146)], fill=C["sky"], width=2)
    d.polygon([(336, 74), (342, 58), (336, 44), (346, 34), (352, 46), (360, 62), (358, 74)], fill=C["cream"], outline=C["brown"]); d.polygon([(318, 66), (322, 52), (330, 54), (328, 68)], fill=C["cream"], outline=C["brown"]); d.polygon([(352, 92), (W, 80), (W, H), (346, 150), (358, 120)], fill=C["sand"], outline=C["brown"])
    N = dict(sf="SAN FRANCISCO", ny="NUEVA YORK", londres="LONDRES", kentucky="KENTUCKY", arizona="ARIZONA", wyo="WYOMING", campo="COLORADO", boston="BOSTON", nm="NUEVO MÉXICO")
    for k in rot: x, y = CIUDAD[k]; d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=C["red"], outline=C["ink"]); w = ancho(N[k]); texto(im, max(4, min(W - w - 6, x - w // 2 if k != "sf" else 8)), y + (7 if k not in ("londres", "boston", "campo", "wyo") else -14), N[k], 8, "wine", "cream")
    d = lapiz(im); d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=5); return im


@lru_cache(None)
def mapa_cia(k=3):
    """El mapa de la compañía, 250x150, con los tres nombres que cita Harpending."""
    c = capa(254, 154); d = lapiz(c); d.rectangle((2, 6, 251, 147), fill=C["cream"]); d.rectangle((0, 0, 253, 8), fill=C["brown"]); d.rectangle((0, 145, 253, 153), fill=C["brown"]); r = random.Random(8)
    for n in range(7): d.line([(6 + q * 12, 30 + n * 17 + 7 * math.sin(q * .5 + n) + 3 * math.sin(q * 1.3)) for q in range(21)], fill=C["sand"])
    for i, (x, y, q, a, b) in enumerate(((66, 46, "rubi", "BARRANCO", "DEL RUBÍ"), (176, 72, "diamante", "LLANO DEL", "DIAMANTE"), (84, 106, "zafiro", "HONDONADA", "DEL ZAFIRO"))):
        if i < k: pega(c, gema(q, 22), x - 12, y - 24); texto(c, x, y, a, 8, "wine", None, True); texto(c, x, y + 11, b, 8, "wine", None, True)
    return contorno(c)


@lru_cache(None)
def ovillo(k=100):
    """El recorrido de cuatro días, dibujado hasta el k por ciento. 180x120."""
    c = capa(184, 124); d = lapiz(c); P = []
    for q in range(int(k * 2.2)): a = q * .19; P.append((92 + (20 + q * .23) * math.cos(a) * (1 + .3 * math.sin(a * .37)), 62 + (12 + q * .13) * math.sin(a * 1.13) * (1 + .3 * math.cos(a * .5))))
    if len(P) > 1: d.line(P, fill=C["red"], width=2)
    return c


# ============ LA COMPAÑÍA ============
@lru_cache(None)
def sede9(n=4):
    """La sede de la compañía con n pisos (1-5); 150 de ancho y 26 por piso más el portal."""
    h = 40 + 28 * n; c = capa(156, h + 26); d = lapiz(c); d.rectangle((6, 22, 149, h + 22), fill=C["sand"], outline=C["ink"]); d.rectangle((0, 14, 155, 24), fill=C["cream"], outline=C["ink"])
    for i in range(n): y = 30 + i * 28; [(d.rectangle((x, y, x + 16, y + 19), fill=C["navy" if (i + x) % 3 else "gold"], outline=C["ink"]), d.line((x - 2, y + 21, x + 18, y + 21), fill=C["cream"], width=2)) for x in (16, 42, 68, 94, 120)]
    y = h - 14; d.rectangle((6, y, 149, y + 12), fill=C["wine"], outline=C["ink"]); texto(c, 78, y + 3, "COMPAÑÍA MINERA", 8, "gold", None, True); d.rectangle((64, y + 14, 92, h + 22), fill=C["choco"], outline=C["ink"]); [d.rectangle((x, y + 16, x + 26, h + 16), fill=C["ice"], outline=C["ink"]) for x in (16, 112)]
    d.line((78, 14, 78, 0), fill=C["ink"], width=2); d.polygon([(79, 0), (96, 4), (79, 9)], fill=C["red"]); return contorno(c)


@lru_cache(None)
def accion9(w=96, h=60):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((4, 4, w - 3, h - 3), outline=C["green"], width=2); texto(c, w // 2, 11, "ACCIÓN", 8, "pine", None, True); pega(c, gema("diamante", 16), w // 2 - 8, 21); texto(c, w // 2, 40, "100 $", 8, "wine", None, True); return contorno(c)


@lru_cache(None)
def mesa_consejo():
    """Sala de juntas: mesa larguísima en perspectiva, con sitio para King al fondo."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); d.rectangle((0, 0, W, 6), fill=C["gold"]); [d.rectangle((x, 14, x + 54, 74), outline=C["mag"], width=2) for x in range(8, W, 64)]; d.rectangle((0, 84, W, H), fill=C["choco"]); d.line((0, 84, W, 84), fill=C["gold"], width=2); d.polygon([(150, 96), (234, 96), (330, H), (54, H)], fill=C["brown"], outline=C["ink"]); d.polygon([(154, 98), (230, 98), (312, H), (72, H)], fill=C["tan"]); [d.line((192 + k * 9, 98, 192 + k * 30, H), fill=C["sand" if k % 2 else "brown"]) for k in range(-3, 4)]; return im


# ============ LAS PRUEBAS ============
@lru_cache(None)
def lamina(n, titulo, ancho_=360):
    """Hoja de cuaderno de campo a toda pantalla con su número."""
    im = Image.new("RGBA", (W, H), C["tan"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["brown"]) for y in range(8, H, 12)]; d.rectangle((14, 8, 372, H + 4), fill=C["ink"]); d.rectangle((12, 6, 370, H + 4), fill=C["cream"]); [d.line((14, y, 368, y), fill=C["ice"]) for y in range(46, H, 13)]; d.line((52, 8, 52, H), fill=C["blush"]); [d.ellipse((17, y, 23, y + 6), fill=C["brown"]) for y in range(24, H, 36)]
    d.ellipse((28, 10, 58, 40), fill=C["wine"], outline=C["ink"], width=2); texto(im, 44, 18, str(n), 16, "white", None, True); texto(im, 70, 20, titulo, 8, "ink", None); d.line((70, 33, 72 + ancho(titulo), 33), fill=C["wine"], width=2); return im


@lru_cache(None)
def escaparate9(k=5):
    """Joyería de lujo de 200x130, con k piedras expuestas."""
    c = capa(204, 134); d = lapiz(c); d.rectangle((2, 20, 201, 132), fill=C["wine"]); d.rectangle((14, 40, 189, 112), fill=C["ice"], outline=C["ink"], width=2); d.polygon([(20, 42), (60, 42), (30, 110), (20, 110)], fill=C["white"]); [d.polygon([(x, 20), (x + 20, 20), (x + 18, 38), (x - 2, 38)], fill=C["red" if x // 20 % 2 else "white"], outline=C["ink"]) for x in range(2, 200, 20)]; d.rectangle((30, 2, 173, 22), fill=C["ink"], outline=C["gold"], width=2); texto(c, 102, 8, "JOYERÍA", 8, "gold", None, True)
    for i, q in enumerate(("diamante", "rubi", "esmeralda", "zafiro", "amatista")):
        x = 34 + i * 34; d.rectangle((x - 11, 92, x + 11, 111), fill=C["dusk"], outline=C["ink"])
        if i < k: pega(c, gema(q, 22), x - 12, 72); d.rectangle((x - 8, 98, x + 8, 106), fill=C["cream"]); d.line((x - 5, 102, x + 5, 102), fill=C["red"], width=2)
    return contorno(c)


@lru_cache(None)
def letrero9(ls, ang=0):
    """Cartel de madera clavado en una estaca, 170x130."""
    c = capa(176, 60); d = lapiz(c); d.polygon([(4, 6), (170, 2), (174, 50), (8, 56)], fill=C["tan"]); [d.line((8, y, 170, y - 3), fill=C["brown"]) for y in (18, 32, 46)]; [d.ellipse((x, y, x + 4, y + 4), fill=C["ink"]) for x, y in ((12, 10), (162, 7), (14, 46), (164, 42))]; m = len(ls)
    for k, (s, q) in enumerate(ls): texto(c, 88, 29 - m * 6 + k * 13 + (1 if m > 1 else 0), s, 8, q, None, True)
    return gira(contorno(c), ang)


@lru_cache(None)
def botella9(hielo=False):
    c = capa(64, 116); d = lapiz(c); d.rectangle((25, 4, 39, 14), fill=C["brown"]); d.rectangle((26, 14, 38, 40), fill=C["peach"]); d.polygon([(26, 38), (38, 38), (52, 54), (52, 112), (12, 112), (12, 54)], fill=C["peach"]); d.polygon([(38, 38), (52, 54), (52, 112), (42, 112), (42, 56)], fill=C["orange"]); d.rectangle((14, 66, 50, 94), fill=C["cream"], outline=C["brown"]); texto(c, 32, 72, "WHI", 8, "wine", None, True); texto(c, 32, 83, "SKY", 8, "wine", None, True); d.line((17, 58, 17, 108), fill=C["cream"], width=2)
    if hielo: c = cambia(c, {"peach": "ice", "orange": "sky"}); d = lapiz(c); [d.polygon([(x, 113), (x + 6, 113), (x + 3, 122 - 14)], fill=C["white"]) for x in (12, 24, 38)]; [d.line(q, fill=C["white"], width=2) for q in ([(16, 100), (26, 60), (30, 24)], [(26, 60), (44, 50)], [(20, 84), (12, 74)])]
    return contorno(c)


@lru_cache(None)
def boston9():
    """El obelisco de Bunker Hill sobre su colina."""
    im = degradado([(0, "blue"), (80, "sky"), (150, "ice")]).copy(); d = lapiz(im); [d.rectangle((x, 176 - h, x + 24, 190), fill=C[q], outline=C["ink"]) or d.polygon([(x - 2, 176 - h), (x + 12, 164 - h), (x + 26, 176 - h)], fill=C["choco"], outline=C["ink"]) for x, h, q in ((6, 34, "wine"), (34, 24, "tan"), (62, 38, "mag"), (296, 30, "wine"), (324, 40, "tan"), (352, 26, "mag"))]; d.pieslice((60, 150, 324, 270), 180, 360, fill=C["green"], outline=C["ink"]); d.polygon([(176, 154), (182, 40), (192, 22), (202, 40), (208, 154)], fill=C["grey"], outline=C["ink"]); d.polygon([(192, 22), (202, 40), (208, 154), (194, 154)], fill=C["slate"]); [d.line((178, y, 207, y), fill=C["coal"]) for y in range(54, 152, 14)]; d.rectangle((166, 152, 218, 162), fill=C["ice"], outline=C["ink"]); return im


@lru_cache(None)
def marco_recibo(k=0, w=52, h=42):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["gold"]); d.rectangle((3, 3, w - 2, h - 2), outline=C["sand"]); d.rectangle((6, 6, w - 5, h - 5), fill=C["cream"]); d.line((10, 11, w - 9, 11), fill=C["wine"], width=2); [d.line((10, y, w - 12 - (y * 3 + k * 5) % 12, y), fill=C["grey"]) for y in range(17, h - 14, 4)]; d.line([(12, h - 12), (18, h - 16), (22, h - 10), (30, h - 14)], fill=C["blue"]); return contorno(c)


# ============ KENTUCKY Y NUEVO MÉXICO ============
@lru_cache(None)
def rifle9(corbata=False):
    """Rifle de palanca, de pie, 40x150; con corbata si hace de abogado."""
    c = capa(44, 152); d = lapiz(c); d.rectangle((18, 2, 23, 90), fill=C["slate"]); d.line((19, 3, 19, 88), fill=C["grey"]); d.rectangle((24, 14, 27, 84), fill=C["brown"]); d.rectangle((15, 84, 28, 106), fill=C["gold"]); d.arc((24, 92, 40, 112), 270, 90, fill=C["gold"], width=3); d.polygon([(15, 104), (28, 104), (32, 148), (10, 148)], fill=C["brown"]); d.polygon([(24, 104), (28, 104), (32, 148), (25, 148)], fill=C["choco"])
    if corbata: d.polygon([(10, 32), (32, 32), (28, 40), (14, 40)], fill=C["white"]); d.polygon([(17, 36), (25, 36), (24, 44), (28, 66), (21, 74), (14, 66), (18, 44)], fill=C["red"]); d.polygon([(21, 44), (24, 44), (28, 66), (21, 74)], fill=C["wine"])
    return contorno(c)


@lru_cache(None)
def mecedora(b=0):
    """Mecedora de 90x100; b la balancea en grados."""
    c = capa(100, 104); d = lapiz(c); [d.line((x, 6, x - 4, 62), fill=C["tan"], width=3) for x in (24, 34, 44)]; d.line((18, 6, 50, 6), fill=C["tan"], width=6); d.rectangle((16, 58, 78, 66), fill=C["tan"]); d.line((20, 66, 20, 92), fill=C["brown"], width=5); d.line((72, 66, 74, 92), fill=C["brown"], width=5); d.line((46, 38, 80, 38), fill=C["tan"], width=5); d.line((76, 38, 74, 60), fill=C["tan"], width=4); d.arc((-10, 10, 106, 100), 38, 142, fill=C["brown"], width=5); return gira(contorno(c), b) if b else contorno(c)


@lru_cache(None)
def porche9():
    """El porche de la casa nueva de Kentucky."""
    im = degradado([(0, "sky"), (80, "ice"), (130, "cream")]).copy(); d = lapiz(im); [d.ellipse((x, y, x + 90, y + 70), fill=C[q]) for x, y, q in ((-40, 70, "green"), (20, 88, "pine"), (-30, 104, "mint"))]; d.rectangle((0, 150, W, H), fill=C["mint"]); d.rectangle((96, 0, W, 176), fill=C["white"], outline=C["ink"]); [d.line((97, y, W, y), fill=C["ice"]) for y in range(28, 172, 8)]; d.rectangle((78, 0, W, 20), fill=C["wine"], outline=C["ink"])
    d.rectangle((136, 52, 190, 132), fill=C["navy"], outline=C["green"], width=4); d.line((163, 52, 163, 132), fill=C["white"], width=3); d.line((136, 92, 190, 92), fill=C["white"], width=3); d.rectangle((300, 46, 352, 172), fill=C["green"], outline=C["ink"], width=2); d.ellipse((306, 108, 312, 114), fill=C["gold"])
    [d.rectangle((x, 20, x + 9, 174), fill=C["cream"], outline=C["ink"]) for x in (84, 238, 372)]; d.rectangle((72, 172, W, 188), fill=C["tan"], outline=C["ink"]); [d.line((x, 173, x, 187), fill=C["brown"]) for x in range(84, W, 20)]; d.rectangle((72, 188, W, H), fill=C["brown"]); return im


@lru_cache(None)
def calle9(tipo="dia", banco=True, cierra=0):
    """Calle mayor de un pueblo de Kentucky. cierra 0-3 baja las persianas."""
    P = dict(dia=[(0, "sky"), (80, "ice"), (140, "cream")], gris=[(0, "slate"), (80, "grey"), (140, "ice")])[tipo]; im = degradado(P).copy(); d = lapiz(im)
    for k, (x, w, h, a, r) in enumerate(((-6, 92, 92, "wine", "ALMACÉN"), (90, 84, 78, "sand", "BARBERÍA"), (178, 110, 106, "cream", "BANCO" if banco else "HOTEL"), (292, 100, 86, "tan", "SOMBREROS"))):
        y = 170 - h; d.rectangle((x, y, x + w, 172), fill=C[a], outline=C["ink"]); d.rectangle((x - 2, y - 8, x + w + 2, y + 2), fill=C["brown" if a != "brown" else "tan"], outline=C["ink"]); d.rectangle((x + 6, y + 8, x + w - 6, y + 22), fill=C["ink"]); texto(im, x + w // 2, y + 11, r, 8, "gold", None, True)
        for q in (x + 10, x + w - 34): d.rectangle((q, 122, q + 24, 154), fill=C["navy" if tipo == "gris" else "ice"], outline=C["ink"]); cierra and d.rectangle((q, 122, q + 24, 122 + int(32 * min(3, cierra) / 3)), fill=C["slate"], outline=C["ink"])
        d.rectangle((x + w // 2 - 9, 124, x + w // 2 + 9, 172), fill=C["choco"], outline=C["ink"])
    d.rectangle((0, 170, W, 180), fill=C["tan"], outline=C["ink"]); [d.line((x, 171, x, 179), fill=C["brown"]) for x in range(8, W, 16)]; d.rectangle((0, 180, W, H), fill=C["sand" if tipo == "dia" else "slate"]); r = random.Random(1); [d.line((x, y, x + 9, y), fill=C["tan" if tipo == "dia" else "coal"]) for x, y in ((r.randrange(W), r.randrange(184, H)) for _ in range(50))]; return im


@lru_cache(None)
def carpinteria():
    """El taller de Slack: tablas, lámpara y ataúdes apoyados en la pared. Sin chistes."""
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["choco"]) for x in range(0, W, 22)]; d.rectangle((0, 150, W, H), fill=C["choco"]); [d.line((192 + (x - 192) * .7, 150, x, H), fill=C["ink"]) for x in range(-120, 520, 46)]; d.rectangle((26, 26, 98, 88), fill=C["tan"], outline=C["ink"]); im.paste(_desierto("ocaso").crop((40, 60, 104, 114)), (30, 30)); d = lapiz(im); d.line((62, 30, 62, 84), fill=C["tan"], width=3)
    for x, q, w in ((270, "sand", 1), (322, "tan", 0)): d.polygon([(x + 12, 40), (x + 32, 40), (x + 44, 72), (x + 34, 160), (x + 10, 160), (x, 72)], fill=C[q], outline=C["ink"]); d.line([(x + 14, 46), (x + 30, 46), (x + 39, 72), (x + 31, 154), (x + 13, 154), (x + 5, 72), (x + 14, 46)], fill=C["brown"])
    [d.line((x, 20, x + 60, 20), fill=C["ink"], width=2) for x in (130,)]; [d.line((x, 20, x, 48), fill=C["slate"], width=2) for x in (138, 158, 178)]; [d.rectangle((x - 6, 46, x + 6, 56), fill=C["slate"], outline=C["ink"]) for x in (138, 178)]; d.polygon([(150, 48), (166, 48), (172, 66), (150, 60)], fill=C["grey"], outline=C["ink"]); r = random.Random(6); [d.arc((x, y, x + 9, y + 7), 0, 250, fill=C["sand"]) for x, y in ((r.randrange(90, 300), r.randrange(168, 210)) for _ in range(40))]; return im


@lru_cache(None)
def espalda9(saco="slate", som="coal", pelo="ice", k=0):
    """Hombre de espaldas, 100x130, trabajando; k 0-3 mueve el brazo."""
    c = capa(110, 134); d = lapiz(c); d.polygon([(10, 134), (14, 74), (30, 60), (74, 60), (90, 74), (94, 134)], fill=C[saco]); d.polygon([(64, 60), (74, 60), (90, 74), (94, 134), (72, 134)], fill=C[som]); d.line((52, 62, 52, 134), fill=C[som]); d.rectangle((42, 46, 62, 64), fill=C["skin2"]); d.ellipse((32, 10, 72, 54), fill=C[pelo]); d.ellipse((52, 14, 72, 52), fill=C[{"ice": "grey", "tan": "brown"}.get(pelo, som)]); d.ellipse((27, 28, 34, 40), fill=C["skin"]); d.ellipse((70, 28, 77, 40), fill=C["skin2"])
    a = (0, 8, 14, 8)[k % 4]; d.line([(86, 80), (98, 104), (84 + a, 122)], fill=C[som], width=12); d.line([(18, 80), (8, 104), (26 + a, 122)], fill=C[saco], width=12); return contorno(c)


# ============ NUEVA YORK, 1888 ============
@lru_cache(None)
def brooklyn(luz_=True):
    """Hilera de casas de piedra al anochecer; una ventana encendida en (166, 82)-(196, 118)."""
    im = degradado([(0, "ink"), (70, "navy"), (150, "dusk")]).copy(); d = lapiz(im); r = random.Random(4); [d.point((r.randrange(W), r.randrange(50)), fill=C["cream"]) for _ in range(40)]
    for k in range(4):
        x = -10 + k * 104; a, b = ("brown", "choco") if k % 2 else ("tan", "brown"); a, b = ("choco", "ink") if k != 1 else ("brown", "choco"); d.rectangle((x, 40, x + 102, 184), fill=C[a], outline=C["ink"]); d.rectangle((x - 2, 34, x + 104, 44), fill=C[b], outline=C["ink"])
        for j, y in enumerate((52, 82)):
            for i in range(2): X = x + 14 + i * 44 + (18 if i else 0); on = luz_ and k == 1 and j == 1 and i == 1; d.rectangle((X, y, X + 26, y + (22 if j == 0 else 36)), fill=C["gold" if on else "navy"], outline=C["ink"], width=2); d.line((X + 13, y, X + 13, y + (22 if j == 0 else 36)), fill=C[b], width=2); d.rectangle((X - 3, y + (24 if j == 0 else 38), X + 29, y + (26 if j == 0 else 41)), fill=C[b])
        d.rectangle((x + 14, 134, x + 42, 184), fill=C["ink"], outline=C[b], width=2); [d.rectangle((x + 8 - q * 3, 164 + q * 7, x + 48 + q * 3, 171 + q * 7), fill=C["slate" if q % 2 else "grey"], outline=C["ink"]) for q in range(3)]
    d.rectangle((0, 184, W, H), fill=C["coal"]); d.line((0, 184, W, 184), fill=C["slate"], width=2); return im


@lru_cache(None)
def comedor9():
    """Comedor cálido con ventana y mesa puesta."""
    im = Image.new("RGBA", (W, H), C["orange"]); d = lapiz(im); [d.line((x, 0, x, 140), fill=C["tan"]) for x in range(4, W, 18)]; d.rectangle((0, 118, W, 150), fill=C["brown"]); d.line((0, 118, W, 118), fill=C["sand"], width=3); d.rectangle((0, 150, W, H), fill=C["choco"]); d.rectangle((22, 20, 82, 96), fill=C["navy"], outline=C["cream"], width=4); d.line((52, 20, 52, 96), fill=C["cream"], width=3); d.line((22, 58, 82, 58), fill=C["cream"], width=3); [d.polygon(q, fill=C["wine"], outline=C["ink"]) for q in ([(12, 12), (34, 12), (24, 60), (12, 104)], [(92, 12), (70, 12), (80, 60), (92, 104)])]; d.rectangle((300, 30, 352, 70), fill=C["gold"], outline=C["ink"]); d.rectangle((305, 35, 347, 65), fill=C["mint"]); d.polygon([(305, 65), (320, 48), (330, 56), (347, 65)], fill=C["green"])
    d.polygon([(192, 0), (194, 0), (194, 16), (192, 16)], fill=C["ink"]); d.polygon([(176, 28), (210, 28), (203, 14), (183, 14)], fill=C["cream"], outline=C["ink"]); return im


@lru_cache(None)
def nino9(k=0):
    """Niño o niña de espaldas, 34x56."""
    a, b = (("blue", "sky"), ("wine", "mag"), ("green", "mint"), ("dusk", "mag"), ("sand", "cream"))[k % 5]; c = capa(36, 58); d = lapiz(c); d.polygon([(6, 56), (8, 32), (14, 27), (22, 27), (28, 32), (30, 56)], fill=C[a]); d.line((9, 33, 8, 55), fill=C[b]); d.rectangle((14, 22, 21, 29), fill=C["brown"]); d.ellipse((8, 4, 27, 25), fill=C["ink"]); d.arc((10, 6, 24, 20), 190, 270, fill=C["choco"])
    if k % 2: d.ellipse((4, 6, 12, 14), fill=C["ink"]); d.ellipse((23, 6, 31, 14), fill=C["ink"]); d.rectangle((9, 11, 11, 13), fill=C["red"]); d.rectangle((24, 11, 26, 13), fill=C["red"])
    return contorno(c)


@lru_cache(None)
def carta9(k=1.0, w=150, h=130):
    """La carta de despedida: renglones que no se leen y la firma verdadera."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.line((1, h // 2, w, h // 2), fill=C["sand"]); n = 9; r = random.Random(3)
    for j in range(n):
        y = 14 + j * 9; q = cl(k * (n + 2) - j)
        if q > 0: x = 14; f = 14 + (w - 30 - (40 if j == n - 1 else r.randrange(16))) * q; [d.line((x0, y + (x0 // 5) % 2, min(f, x0 + 11), y + (x0 // 7) % 2), fill=C["navy"]) for x0 in range(x, int(f), 15)]
    if k > .85: texto(c, w - 60, h - 20, "Clarence King", 8, "blue", None, True)
    return contorno(c)


# ============ AVANCE ============
@lru_cache(None)
def fax9(): c = capa(110, 70); d = lapiz(c); d.rectangle((30, 2, 84, 26), fill=C["white"]); [d.line((36, y, 76, y), fill=C["grey"]) for y in range(7, 25, 4)]; d.polygon([(8, 24), (100, 24), (107, 60), (3, 60)], fill=C["cream"]); d.rectangle((3, 56, 107, 66), fill=C["sand"]); d.rectangle((12, 30, 34, 54), fill=C["slate"]); [d.rectangle((62 + i * 11, 32 + j * 7, 69 + i * 11, 36 + j * 7), fill=C["grey"]) for i in range(3) for j in range(3)]; d.rectangle((40, 32, 56, 38), fill=C["mint"]); return contorno(c)


@lru_cache(None)
def correo9(): c = capa(154, 96); d = lapiz(c); d.rectangle((1, 1, 152, 94), fill=C["white"]); d.rectangle((1, 1, 152, 13), fill=C["blue"]); [d.ellipse((x, 4, x + 6, 10), fill=C[q]) for x, q in ((6, "red"), (15, "gold"), (24, "mint"))]; texto(c, 8, 20, "PARA: TI", 8, "ink", None); d.line((8, 32, 144, 32), fill=C["grey"]); texto(c, 8, 38, "TENGO UN TESORO", 8, "red", None); [d.line((8, y, 144 - (y * 7) % 40, y), fill=C["grey"]) for y in range(54, 76, 5)]; d.rectangle((92, 78, 144, 90), fill=C["green"]); texto(c, 118, 81, "ABRIR", 8, "white", None, True); return contorno(c)


@lru_cache(None)
def cofre9(abierto=True):
    c = capa(84, 66); d = lapiz(c)
    if abierto: d.polygon([(6, 26), (12, 4), (70, 4), (78, 26)], fill=C["brown"]); d.polygon([(12, 24), (16, 9), (66, 9), (72, 24)], fill=C["choco"]); [d.ellipse((x, 18 + (x * 7) % 6, x + 11, 29 + (x * 7) % 6), fill=C["gold"], outline=C["sand"]) for x in range(9, 68, 7)]
    else: d.pieslice((6, 4, 78, 50), 180, 360, fill=C["brown"])
    d.rectangle((6, 28, 78, 62), fill=C["tan"]); d.rectangle((6, 28, 78, 34), fill=C["gold"]); [d.rectangle((x, 28, x + 5, 62), fill=C["gold"]) for x in (14, 65)]; d.rectangle((36, 30, 48, 46), fill=C["gold"]); d.rectangle((40, 36, 44, 42), fill=C["ink"]); return contorno(c)
