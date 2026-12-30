"""Iowa, Minnesota, Londres y Devon, 1915-1939 (y 1581-1596): Hartzell y su disfraz, los que esperan, Drake y la casa de Buckland (se apoya en nuevayork.py)."""
from nuevayork import *
from nuevayork import _TOGA
from boston import _mano, _ventana, _delantal, _FG, _GO, _PL, _visera
from colorado import _cab, _f

GENTE.update({
    "osc": _cab(CASTAÑO, ("tan", "brown", "sand"), "red"), "oscp": _cab(CASTAÑO, ("tan", "brown", "sand"), "red", perilla=1), "oscg": OBR(CASTAÑO, ("blue", "navy", "sky")), "oscv": _cab(GRIS, GRISA, "navy", perilla=1),
    "milo": _cab(NEGRO, GRANA, "gold", bigote=1, sombrero="bombin"), "keyn": _cab(CASTAÑO, NEGRA, "navy", bigote=1), "linc": _cab(CASTAÑO, NEGRA, "navy", barba=1), "wili": _cab(CASTAÑO, GRISA, "navy", **_f("slate", "coal", "grey")), "barn": _cab(RUBIO, VERDE, "gold", bigote=1), "alca": _cab(GRIS, AZUL, "red", bigote=1),
    "char": OBR(CASTAÑO, VERDE, **_GO("tan", "brown", "sand")), "jurx": OBR(ROJO, PARDA, bigote=1), "juz13": _TOGA(CANO, gafas=1), "aboh": _cab(RUBIO, AZUL, "gold", gafas=1), "thom": _cab(ROJO, VERDE, "white", perilla=1, tupe=1), "nota": _cab(GRIS, NEGRA, "navy", gafas=1), "expe": _cab(CANO, PARDA, "green", barba=1, gafas=1), "psi0": _cab(GRIS, BLANCO, "navy", gafas=1), "psi1": _cab(CASTAÑO, BLANCO, "wine", bigote=1),
    "fal0": _cab(NEGRO, NEGRA, "red", sombrero="bombin"), "fal1": _cab(ROJO, GRISA, "gold", sombrero="bombin"), "gr0": OBR(CASTAÑO, ("blue", "navy", "sky"), **_f("sand", "tan", "cream")), "gr1": OBR(ROJO, PARDA, barba=1, **_GO("slate", "coal", "grey")), "gr2": OBR(RUBIO, VERDE, bigote=1, **_f("tan", "brown", "sand")), "gr3": OBR(CANO, ("red", "wine", "blush"), bigote=1), "cartu": dict(pelo="choco", pelo2="brown", traje="militar", saco=("blue", "navy", "sky"), bigote=1, **_PL("blue", "navy", "sky")),
    "adu13": dict(pelo="orange", pelo2="tan", traje="militar", saco=AZUL, bigote=1, **_PL("navy", "ink", "blue")), "sast": _cab(NEGRO, ("grey", "slate", "ice"), "gold", bigote=1, gafas=1), "rey8": _cab(RUBIO, AZUL, "red"),
})
DAMAS.update({
    "viuda13": dict(pelo=("grey", "ice"), saco=("coal", "ink", "slate"), adorno=None, cuello="encaje"), "sudie": dict(pelo=("orange", "gold"), saco=("green", "pine", "mint"), adorno="sombrero", cuello="encaje"), "isab": dict(pelo=("orange", "gold"), saco=("wine", "choco", "red"), adorno=None, cuello="encaje"),
    "lady13": dict(pelo=("ice", "white"), saco=("blue", "navy", "sky"), adorno=None, cuello="encaje"), "eliz": dict(pelo=("choco", "brown"), saco=("ink", "ink", "slate"), adorno=None, cuello="encaje"), "gra0": dict(pelo=("choco", "brown"), saco=("pine", "ink", "green"), adorno="panuelo", cuello="chal"), "gra1": dict(pelo=("orange", "gold"), saco=("blue", "navy", "sky"), adorno=None, cuello="encaje"), "gra2": dict(pelo=("grey", "ice"), saco=("wine", "choco", "mag"), adorno=None, cuello="encaje"),
})
FIGURAS.update({
    "osc": _FG("tan", "sand", "brown", "choco"), "oscg": _FG("blue", "sky", "navy", "choco"), "milo": _FG("wine", "mag", "coal", "ink", "bombin", "choco"), "wili": _FG("slate", "grey", "coal", "choco", "fieltro", "slate"), "alca": _FG("navy", "blue", "coal", "grey"), "char": _FG("green", "mint", "brown", "choco", "gorra", "tan"), "cartu": _FG("blue", "sky", "navy", "choco", "plato", "blue"),
    "iow0": _FG("blue", "sky", "navy", "choco", "fieltro", "sand"), "iow1": _FG("brown", "tan", "navy", "orange", "gorra", "slate"), "iow2": _FG("green", "mint", "brown", "tan", "fieltro", "tan"), "iow3": _FG("red", "blush", "navy", "ink", "gorra", "brown"), "iow4": _FG("slate", "grey", "brown", "grey", "fieltro", "brown"), "bom13": _FG("coal", "slate", "ink", "ink", "bombin", "ink"), "adu13": _FG("navy", "blue", "ink", "orange", "plato", "navy"),
    "drak": _FG("red", "blush", "wine", "orange", "boina", "wine"), "nota": _FG("coal", "slate", "ink", "grey"), "abuelo13": _FG("brown", "tan", "slate", "ice"),
})
_LCH = (("wine", "mag", "cream"), ("pine", "green", "sand"), ("blue", "sky", "wine"))


def iow(k, pose="pie", paso=0, izq=False):
    """Vecinos de Iowa y Minnesota, siempre los mismos para cada k."""
    k %= 8; return chica(*_LCH[(k - 1) // 3], pose if pose == "anda" else "pie", paso, izq) if k in (1, 4, 7) else figura(f"iow{(0, 0, 1, 2, 0, 3, 4)[k]}", pose, paso, izq)


# ============ HARTZELL ============
def _stetson(d, x, y, c="cream", c2="sand", c3="white", cinta="wine"):
    """Sombrero de vaquero; (x, y) es el centro del borde inferior de la copa."""
    d.polygon([(x - 25, y), (x - 29, y - 34), (x - 20, y - 42), (x - 6, y - 38), (x, y - 33), (x + 7, y - 39), (x + 20, y - 42), (x + 29, y - 34), (x + 26, y)], fill=C[c], outline=C["ink"]); d.polygon([(x + 8, y - 38), (x + 20, y - 41), (x + 28, y - 34), (x + 25, y), (x + 14, y)], fill=C[c2]); d.line([(x - 26, y - 32), (x - 19, y - 39), (x - 7, y - 35)], fill=C[c3], width=2); d.line([(x, y - 33), (x + 3, y - 18)], fill=C[c2], width=2); d.rectangle((x - 26, y - 9, x + 26, y), fill=C[cinta], outline=C["ink"])
    d.polygon([(x - 66, y - 12), (x - 52, y - 4), (x - 26, y), (x + 26, y), (x + 52, y - 4), (x + 66, y - 12), (x + 60, y + 4), (x + 32, y + 11), (x, y + 13), (x - 32, y + 11), (x - 60, y + 4)], fill=C[c], outline=C["ink"]); d.polygon([(x + 26, y), (x + 52, y - 4), (x + 64, y - 10), (x + 59, y + 3), (x + 32, y + 10), (x + 12, y + 12)], fill=C[c2]); d.line([(x - 62, y - 8), (x - 50, y - 1), (x - 26, y + 3)], fill=C[c3])


def gola(d, x, y, r=1.0):
    """Gorguera: rizos blancos alrededor del cuello, centrados en (x, y)."""
    [d.ellipse((x + 5.4 * k * r - 6 * r, y - (abs(k) ** 1.5) * .55 * r - 5 * r, x + 5.4 * k * r + 6 * r, y - (abs(k) ** 1.5) * .55 * r + 8 * r), fill=C["white"], outline=C["ice"]) for k in range(-6, 7)]


@lru_cache(1500)
def hartzell(e=0, som=True, traje="osc", b=0, p=False, m=0, g="normal"):
    """Hartzell, 168x166. e = prendas de Drake que ya lleva: 1 pendiente, 2 gorguera, 3 capa, 4 perilla, 5 gorra con pluma. som: sombrero vaquero."""
    q = "oscp" if traje == "osc" and e >= 4 else traje; s = retrato(q, b, p, m, g).copy(); d = lapiz(s); d.arc((47, 84, 73, 99), 25, 155, fill=C["skin3"]); s = s.resize((138, 140), Image.NEAREST); c = capa(168, 166); c.alpha_composite(s, (15, 26)); d = lapiz(c)
    if e >= 3: d.polygon([(4, 166), (10, 134), (30, 122), (54, 118), (42, 140), (36, 166)], fill=C["red"], outline=C["ink"]); d.polygon([(164, 166), (158, 134), (138, 122), (114, 118), (126, 140), (132, 166)], fill=C["wine"], outline=C["ink"]); d.line([(54, 119), (43, 140), (37, 165)], fill=C["gold"], width=2); d.line([(114, 119), (125, 140), (131, 165)], fill=C["gold"], width=2); d.line([(52, 122), (84, 134), (116, 122)], fill=C["gold"], width=2)
    if e >= 2: gola(d, 84, 122, 1.12)
    if e >= 1: d.ellipse((113, 94, 121, 103), outline=C["gold"], width=2)
    if e >= 5: d.polygon([(52, 60), (46, 42), (66, 32), (108, 32), (122, 46), (114, 62)], fill=C["wine"], outline=C["ink"]); d.rectangle((52, 57, 115, 64), fill=C["gold"], outline=C["ink"]); d.polygon([(104, 54), (116, 26), (138, 20), (148, 34), (132, 34), (122, 48)], fill=C["white"], outline=C["ink"])
    elif som: _stetson(d, 84, 60)
    return c


HA = lambda e=0, som=True, traje="osc": lambda b=0, p=False, m=0, g="normal": hartzell(e, som, traje, b, p, m, g)


@lru_cache(900)
def oscarito(e=0, pose="pie", paso=0, izq=False, som=True, traje="osc", brazo=0):
    """Hartzell de cuerpo entero, 76x84, con las mismas prendas."""
    y = 9 + (1 if pose == "anda" and paso % 2 else 0); s = figura(traje, pose, paso, False, brazo).resize((64, 74), Image.NEAREST); c = capa(80, 84); d = lapiz(c)
    if e >= 3: d.polygon([(24, 32 + y), (38, 28 + y), (44, 34 + y), (30, 66 + y), (12, 64 + y)], fill=C["red"], outline=C["ink"]); d.line([(14, 63 + y), (29, 65 + y)], fill=C["gold"], width=2)
    c.alpha_composite(s, (6, 9)); d = lapiz(c)
    if e >= 3: d.polygon([(26, 30 + y - 9 + 6), (36, 26 + y - 1), (34, 40 + y), (24, 58 + y), (18, 56 + y)], fill=C["red"], outline=C["ink"])
    if e >= 5: d.line((22, 54 + y, 8, 64 + y), fill=C["grey"], width=3); d.line((26, 50 + y, 20, 57 + y), fill=C["gold"], width=3)
    if e >= 2: [d.ellipse((x - 3, 22 + y, x + 3, 28 + y), fill=C["white"], outline=C["ice"]) for x in (30, 34, 38, 42, 46)]
    if e >= 4: d.rectangle((40, 20 + y, 45, 24 + y), fill=C["choco"])
    if e >= 5: d.polygon([(27, 9 + y), (26, 2 + y), (34, -2 + y), (46, y), (50, 7 + y), (48, 10 + y)], fill=C["wine"], outline=C["ink"]); d.polygon([(44, 5 + y), (50, -5 + y), (60, -7 + y), (56, 2 + y)], fill=C["white"], outline=C["ink"])
    elif som: d.polygon([(29, 8 + y), (27, -3 + y), (33, -6 + y), (38, -3 + y), (44, -6 + y), (49, -3 + y), (47, 8 + y)], fill=C["cream"], outline=C["ink"]); d.rectangle((28, 5 + y, 48, 8 + y), fill=C["wine"]); d.polygon([(14, 4 + y), (24, 8 + y), (52, 8 + y), (62, 4 + y), (58, 11 + y), (38, 13 + y), (18, 11 + y)], fill=C["cream"], outline=C["ink"])
    return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


# ============ OTRAS CARAS ============
@lru_cache(300)
def reina13(b=0, p=False, m=0, g="normal", visera=False):
    """Isabel I a nuestra manera: gorguera enorme, perlas y corona; con visera, lleva las cuentas."""
    s = dama("isab", b, p, m, g); s = _visera(s) if visera else s; c = capa(150, 166); d = lapiz(c); [d.ellipse((75 + 58 * math.cos(a) - 9, 98 + 36 * math.sin(a) - 9, 75 + 58 * math.cos(a) + 9, 98 + 36 * math.sin(a) + 9), fill=C["white"], outline=C["ice"]) for a in [math.pi * k / 11 + math.pi for k in range(12)]]; d.ellipse((24, 66, 126, 134), fill=C["ice"]); c.alpha_composite(s, (15, 26)); d = lapiz(c)
    K = corona_(48); c.alpha_composite(K, (75 - K.width // 2, 34 - K.height + 8)); [d.ellipse((75 + 9 * k - 3, 138 + (4 - abs(k)) * 3, 75 + 9 * k + 3, 144 + (4 - abs(k)) * 3), fill=C["white"], outline=C["grey"]) for k in range(-3, 4)]; return c


REI = lambda v=False: lambda b=0, p=False, m=0, g="normal": reina13(b, p, m, g, v)


@lru_cache(300)
def lincoln13(b=0, p=False, m=0, g="normal"):
    """El hijo de Lincoln, con la chistera de su padre, que le queda grande."""
    c = capa(140, 190); c.alpha_composite(retrato("linc", b, p, m, g), (10, 50)); d = lapiz(c); d.polygon([(34, 100), (30, 6), (110, 6), (106, 100)], fill=C["coal"], outline=C["ink"]); d.polygon([(88, 8), (108, 8), (105, 98), (88, 98)], fill=C["ink"]); d.ellipse((30, 1, 110, 13), fill=C["slate"], outline=C["ink"]); d.line((38, 18, 41, 80), fill=C["slate"], width=3); d.rectangle((34, 82, 106, 96), fill=C["wine"]); d.polygon([(12, 104), (28, 96), (112, 96), (128, 104), (108, 111), (32, 111)], fill=C["coal"], outline=C["ink"]); return c


LIN = lambda b=0, p=False, m=0, g="normal": lincoln13(b, p, m, g)


@lru_cache(300)
def _congola(q, b, p, m, g, gorra=None):
    s = (dama if q in DAMAS else retrato)(q, b, p, m, g); c = capa(132, 152); c.alpha_composite(s, (6, 12)); d = lapiz(c); gola(d, 66, 106, 1.0)
    if gorra: d.polygon([(38, 34), (34, 20), (52, 12), (88, 12), (100, 24), (94, 36)], fill=C[gorra], outline=C["ink"]); d.rectangle((38, 32, 95, 38), fill=C["gold"], outline=C["ink"])
    return c


ELI = lambda b=0, p=False, m=0, g="normal": _congola("eliz", b, p, m, g)
THO = lambda b=0, p=False, m=0, g="normal": _congola("thom", b, p, m, g, "pine")


@lru_cache(300)
def letrado13(b=0, p=False, m=0, g="normal"):
    """El abogado del correo: peluca de juez y, encima, el sombrero de siempre."""
    c = capa(150, 164); c.alpha_composite(retrato("jz0", b, p, m, g), (15, 24)); _stetson(lapiz(c), 75, 58); return c


LET = lambda b=0, p=False, m=0, g="normal": letrado13(b, p, m, g)


@lru_cache(300)
def _debigote(q, b, p, m, g):
    """Inglés de pega: bigote postizo un poco torcido, con su celo."""
    s = retrato(q, b, p, m, g).copy(); d = lapiz(s); d.polygon([(60, 74), (46, 80), (40, 75), (52, 71)], fill=C["ink"]); d.polygon([(60, 74), (74, 75), (80, 68), (68, 69)], fill=C["ink"]); d.rectangle((74, 63, 84, 70), fill=C["cream"], outline=C["sand"]); return s


FAL = lambda k: lambda b=0, p=False, m=0, g="normal": _debigote(f"fal{k}", b, p, m, g)


@lru_cache(None)
def cabeza_alf(k=0, som=True):
    """Un alfiler con cara de persona nerviosa, 34x96."""
    c = capa(40, 100); d = lapiz(c); d.polygon([(18, 36), (22, 36), (20, 98)], fill=C["ice"], outline=C["ink"]); q = ("red", "gold", "mint", "sky", "mag")[k % 5]; d.ellipse((4, 6, 36, 38), fill=C["skin"], outline=C["ink"]); d.pieslice((4, 6, 36, 38), 280, 80, fill=C["skin2"]); d.ellipse((6, 8, 32, 36), fill=C["skin"]); [d.ellipse((x - 3, 16, x + 3, 23), fill=C["white"], outline=C["ink"]) for x in (14, 26)]; [d.rectangle((x, 19, x + 1, 21), fill=C["ink"]) for x in (14, 26)]; d.ellipse((17, 27, 23, 33), fill=C["wine"])
    if som: d.rectangle((9, 1, 31, 9), fill=C[q], outline=C["ink"]); d.rectangle((2, 9, 38, 12), fill=C[q], outline=C["ink"])
    return c


# ============ EL CAMPO ============
_CIELO13 = dict(dia=[(0, "blue"), (50, "sky"), (120, "ice"), (150, "cream")], tarde=[(0, "dusk"), (50, "mag"), (100, "orange"), (146, "peach")], noche=[(0, "ink"), (80, "navy"), (150, "dusk")], alba=[(0, "sky"), (60, "peach"), (140, "cream")], gris=[(0, "slate"), (70, "grey"), (150, "ice")])
_TIERRA13 = dict(dia=("mint", "green", "pine", "gold", "sand"), tarde=("green", "pine", "ink", "peach", "tan"), noche=("pine", "ink", "ink", "slate", "coal"), alba=("mint", "green", "pine", "gold", "sand"), gris=("green", "pine", "ink", "sand", "slate"))


@lru_cache(None)
def mata13(tipo="dia", v=0, k=1.0):
    """Una planta de maíz con su mazorca, 34x64 por k; v la mece."""
    a, b, _, m, _ = _TIERRA13[tipo]; c = capa(38, 66); d = lapiz(c); x = 18 + v; d.line([(18, 65), (18, 34), (x, 6)], fill=C[b], width=3); d.line([(17, 65), (17, 34), (x - 1, 8)], fill=C[a])
    [d.line(q, fill=C[u], width=3) for q, u in (([(18, 50), (8, 38), (2, 46)], a), ([(18, 42), (29, 28), (35, 37)], b), ([(18, 32), (8, 18), (2, 26)], a), ([(18 + v, 24), (28 + v, 12), (34 + v, 19)], b), ([(18, 56), (28, 46), (34, 54)], b))]; [d.line((x, 8, x + q, 0), fill=C["sand" if tipo != "noche" else "slate"]) for q in (-4, -1, 2, 5)]; d.ellipse((19, 36, 26, 50), fill=C[m]); d.line([(26, 36), (27, 50), (22, 54)], fill=C[a], width=2); return c if k == 1 else c.resize((max(1, int(38 * k)), max(1, int(66 * k))), Image.NEAREST)


@lru_cache(None)
def granero13(tipo="dia"):
    """Granero rojo con su silo, 110x84."""
    r, s, w = dict(dia=("red", "wine", "white"), tarde=("wine", "choco", "peach"), noche=("choco", "ink", "slate"), alba=("red", "wine", "white"), gris=("wine", "choco", "ice"))[tipo]; c = capa(114, 88); d = lapiz(c); d.rectangle((84, 22, 106, 86), fill=C["grey" if tipo != "noche" else "coal"], outline=C["ink"]); d.pieslice((84, 10, 106, 34), 180, 360, fill=C["ice" if tipo != "noche" else "slate"], outline=C["ink"]); [d.line((85, y, 105, y), fill=C["slate"]) for y in range(30, 86, 9)]
    d.polygon([(4, 86), (4, 44), (16, 22), (40, 10), (64, 22), (76, 44), (76, 86)], fill=C[r], outline=C["ink"]); d.polygon([(58, 18), (64, 22), (76, 44), (76, 86), (62, 86)], fill=C[s]); d.line([(2, 45), (15, 22), (40, 9), (65, 22), (78, 45)], fill=C[w], width=2); d.rectangle((26, 54, 54, 86), fill=C[s], outline=C[w], width=2); d.line((26, 54, 54, 86), fill=C[w], width=2); d.line((54, 54, 26, 86), fill=C[w], width=2); d.rectangle((34, 28, 46, 40), fill=C["ink"], outline=C[w]); return c


@lru_cache(None)
def molino13(a=0, tipo="dia"):
    """Molino de viento de granja, 50x110; a 0-7 gira las aspas."""
    c = capa(54, 112); d = lapiz(c); q = C["ink" if tipo != "dia" else "slate"]; [d.line(l, fill=q, width=2) for l in ((26, 24, 14, 110), (26, 24, 38, 110), (18, 82, 34, 82), (21, 58, 31, 58), (15, 108, 34, 82), (37, 108, 18, 82))]; d.ellipse((8, 4, 44, 40), outline=q); [d.line((26, 22, 26 + 17 * math.cos(math.pi * (k + a / 8) / 4), 22 + 17 * math.sin(math.pi * (k + a / 8) / 4)), fill=C["white" if tipo == "dia" else "ice" if tipo == "tarde" else "grey"], width=3) for k in range(8)]; d.ellipse((23, 19, 29, 25), fill=C["red"]); return c


@lru_cache(None)
def _maiz(tipo, granero, hueco):
    a, b, o, m, s = _TIERRA13[tipo]; im = degradado(_CIELO13[tipo]).copy(); d = lapiz(im)
    if tipo == "noche": r = random.Random(4); [d.point((r.randrange(W), r.randrange(110)), fill=C[r.choice(("cream", "sky"))]) for _ in range(80)]; d.ellipse((300, 18, 324, 42), fill=C["cream"])
    if tipo == "tarde": d.ellipse((256, 92, 312, 148), fill=C["gold"])
    d.ellipse((-120, 118, 260, 220), fill=C[b]); d.ellipse((140, 124, 520, 230), fill=C[b]); d.rectangle((0, 146, W, H), fill=C[a]); [d.line((192 + (x - 192) * .35, 146, x, H), fill=C[b], width=2) for x in range(-300, 700, 34)]
    if granero: pega(im, granero13(tipo), 28, 66)
    r = random.Random(9); [pega(im, mata13(tipo, 0, .42), x + r.randint(-3, 3), 134 + r.randint(0, 2)) for x in range(-6, W, 13) if not granero or x > 128 or x < 14]
    if hueco: d = lapiz(im); d.rectangle((0, 172, W, H), fill=C[s]); d.line((0, 172, W, 172), fill=C[o]); [d.line((x, y, x + 8, y), fill=C[o if tipo != "dia" else "tan"]) for x, y in ((r.randrange(W), r.randrange(178, H)) for _ in range(40))]
    return im


def maiz(t, tipo="dia", granero=True, delante=True, camino=False):
    """El maizal; delante pone plantas grandes en primer plano, camino deja una franja de tierra para la gente."""
    im = _maiz(tipo, granero, camino).copy()
    if granero: pega(im, molino13(int(t * 9) % 8, tipo), 146, 44)
    if delante: [pega(im, mata13(tipo, int(1.6 * math.sin(t * 1.7 + x * .05)), 1.25), x, 150 + (x * 7) % 9) for x in range(-14, W, 27)]
    return im


@lru_cache(None)
def vaca13(p=0, izq=False, triste=False, k=1):
    """Vaca de perfil mirando a la derecha, 64x44; p 0-3 mueve las patas."""
    c = capa(68, 48); d = lapiz(c); a = (0, 2, 0, -2)[p % 4]; [d.rectangle((x + s * a, 30, x + 4 + s * a, 44), fill=C["white"], outline=C["ink"]) for x, s in ((10, 1), (18, -1), (36, 1), (44, -1))]; [d.rectangle((x + s * a, 42, x + 4 + s * a, 45), fill=C["ink"]) for x, s in ((10, 1), (18, -1), (36, 1), (44, -1))]; d.rounded_rectangle((6, 12, 50, 34), 5, fill=C["white"], outline=C["ink"]); d.ellipse((12, 13, 26, 25), fill=C["choco"]); d.ellipse((32, 19, 44, 32), fill=C["choco"]); d.rectangle((22, 34, 32, 37), fill=C["blush"], outline=C["ink"]); d.line([(6, 14), (2, 20), (3, 32)], fill=C["ink"], width=2)
    d.rounded_rectangle((44, 5, 60, 20), 3, fill=C["white"], outline=C["ink"]); d.rounded_rectangle((52, 11, 66, 21), 3, fill=C["blush"], outline=C["ink"]); [d.point((x, 15), fill=C["ink"]) for x in (60, 63)]; d.polygon([(44, 6), (37, 4), (42, 11)], fill=C["choco"], outline=C["ink"]); d.line([(47, 5), (45, 1)], fill=C["sand"], width=2); d.line([(56, 5), (58, 1)], fill=C["sand"], width=2); d.rectangle((51, 8, 54, 11), fill=C["ink"]); d.point((51, 8), fill=C["white"])
    if triste: d.line((49, 6, 55, 8), fill=C["ink"])
    c = c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c; return c if k == 1 else c.resize((int(68 * k), int(48 * k)), Image.NEAREST)


@lru_cache(None)
def valla13(w=200, h=30, col="white", som="ice"):
    """Valla de estacas, w de ancho."""
    c = capa(w + 2, h + 2); d = lapiz(c); [d.rectangle((0, y, w, y + 3), fill=C[som], outline=C["ink"]) for y in (int(h * .32), int(h * .7))]; [d.polygon([(x, h), (x, 5), (x + 3, 1), (x + 6, 5), (x + 6, h)], fill=C[col], outline=C["ink"]) for x in range(1, w - 4, 11)]; return c


# ============ LA MAQUETA DE IOWA ============
_IOW = [(18, 8), (110, 6), (202, 8), (214, 27), (233, 46), (226, 64), (208, 82), (199, 102), (190, 121), (180, 111), (110, 113), (48, 112), (42, 94), (31, 72), (20, 50), (11, 28)]


def _peri(k):
    """Punto a la fracción k del borde de Iowa."""
    P = _IOW + _IOW[:1]; L = [math.dist(a, b) for a, b in zip(P, P[1:])]; q = cl(k) * sum(L)
    for a, b, l in zip(P, P[1:], L):
        if q <= l: return a[0] + (b[0] - a[0]) * q / l, a[1] + (b[1] - a[1]) * q / l
        q -= l
    return P[0]


@lru_cache(400)
def iowa13(n=9, valla=0.0, rot=True):
    """Iowa en maqueta, 250x146. n = cosas a la vista (1 tierras, 2-3 vacas, 4 bancos, 5 trenes, 6 ciudades...); valla 0-1 la rodea."""
    c = capa(256, 152); d = lapiz(c); P = [(x + 4, y + 8) for x, y in _IOW]; [d.polygon([(x, y + q) for x, y in P], fill=C["brown" if q > 4 else "tan"], outline=C["ink"] if q == 14 else None) for q in range(14, 0, -1)]; d.polygon(P, fill=C["green"], outline=C["ink"])
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).polygon(P, fill=255); t = capa(256, 152); e = lapiz(t); r = random.Random(3)
    if n > 0: [e.rectangle((x, y, x + 25, y + 19), fill=C[r.choice(("mint", "green", "gold", "mint", "sand"))], outline=C["pine"]) for x in range(6, 240, 26) for y in range(10, 128, 20)]; [e.line((x + q, y + 4, x + q, y + 15), fill=C["green"]) for x in range(6, 240, 52) for y in range(10, 128, 40) for q in (6, 12, 18)]
    t.putalpha(Image.fromarray(np.minimum(np.array(t)[..., 3], np.array(m)))); c.alpha_composite(t); d = lapiz(c); d.line(P + P[:1], fill=C["pine"], width=2); O = []
    if n > 1: O += [(vaca13(0, k % 2 == 1, k=.5), x, y) for k, (x, y) in enumerate(((44, 34), (76, 92), (150, 26), (190, 60)))]
    if n > 2: O += [(vaca13(1, k % 2 == 0, k=.5), x, y) for k, (x, y) in enumerate(((110, 104), (56, 64), (206, 40)))]
    if n > 0: O += [(granero13().resize((40, 31), Image.NEAREST), 28, 58), (granero13().resize((40, 31), Image.NEAREST), 168, 90)]
    if n > 3: O += [(banquito8().resize((34, 32), Image.NEAREST), 88, 62), (banquito8().resize((34, 32), Image.NEAREST), 186, 82)]
    if n > 5: O += [(rascacielos(3, 60, 44, "navy", "gold", (16, 42)), 108, 82), (rascacielos(7, 40, 34, "wine", "gold", (12, 32)), 196, 30)]
    if n > 4: d.line([(14, 50), (90, 78), (170, 62), (228, 58)], fill=C["choco"], width=4); d.line([(14, 50), (90, 78), (170, 62), (228, 58)], fill=C["sand"]); O += [(coche_t(0, 5).resize((56, 25), Image.NEAREST), 126, 72)]
    [pega(c, s, x, y - s.height + 6) for s, x, y in sorted(O, key=lambda o: o[2])]; d = lapiz(c)
    if valla > 0:
        q = [_peri(k / 74) for k in range(int(74 * valla) + 1)]; q = [(x + 4, y + 8) for x, y in q]; len(q) > 1 and (d.line([(x, y - 5) for x, y in q], fill=C["ink"], width=4), d.line([(x, y - 5) for x, y in q], fill=C["white"], width=2)); [(d.rectangle((x - 2, y - 11, x + 1, y + 2), fill=C["white"], outline=C["ink"])) for x, y in q]
    return c


# ============ ADRIAN, MINNESOTA ============
@lru_cache(None)
def iglesia_(tipo="dia"):
    """Iglesia blanca de madera, con torre, 90x140."""
    w, s, t = dict(dia=("white", "ice", "slate"), tarde=("peach", "orange", "dusk"), noche=("slate", "coal", "ink"))[tipo]; c = capa(94, 144); d = lapiz(c); d.rectangle((10, 70, 82, 142), fill=C[w], outline=C["ink"]); d.polygon([(4, 72), (46, 44), (88, 72)], fill=C[t], outline=C["ink"]); [d.line((11, y, 81, y), fill=C[s]) for y in range(78, 142, 7)]; d.rectangle((32, 32, 60, 142), fill=C[w], outline=C["ink"]); [d.line((33, y, 59, y), fill=C[s]) for y in range(40, 142, 7)]; d.polygon([(29, 33), (46, 6), (63, 33)], fill=C[t], outline=C["ink"]); d.line((46, 0, 46, 8), fill=C["gold"], width=2); d.line((43, 3, 49, 3), fill=C["gold"], width=2)
    d.pieslice((38, 38, 54, 54), 180, 360, fill=C["ink"]); d.rectangle((38, 46, 54, 58), fill=C["ink"]); d.ellipse((42, 46, 50, 56), fill=C["gold"]); d.pieslice((36, 98, 56, 118), 180, 360, fill=C["wine"]); d.rectangle((36, 108, 56, 142), fill=C["wine"], outline=C["ink"]); [(d.pieslice((x, 88, x + 12, 100), 180, 360, fill=C["gold" if tipo != "dia" else "sky"]), d.rectangle((x, 94, x + 12, 116), fill=C["gold" if tipo != "dia" else "sky"], outline=C["ink"])) for x in (15, 65)]; return c


@lru_cache(None)
def _adrian(tipo):
    im = degradado(_CIELO13[tipo]).copy(); d = lapiz(im); e = tipo != "dia"; [d.rectangle((x, y, x + w, 170), fill=C[q], outline=C["ink"]) for x, y, w, q in ((300, 50, 30, "slate" if e else "grey"), (322, 34, 40, "coal" if e else "slate"), (356, 60, 40, "slate" if e else "grey"))]; d.polygon([(318, 36), (342, 18), (366, 36)], fill=C["wine"], outline=C["ink"]); pega(im, iglesia_(tipo), 6, 28)
    for x, w, h, q, z, s in ((110, 62, 62, "brown", "tan", "CAFÉ"), (174, 58, 74, "wine", "mag", "TIENDA"), (234, 60, 58, "pine", "green", "BARBERO")):
        d = lapiz(im); d.rectangle((x, 170 - h, x + w, 170), fill=C[q], outline=C["ink"]); d.rectangle((x - 2, 164 - h, x + w + 2, 172 - h), fill=C[z], outline=C["ink"]); d.rectangle((x + 4, 178 - h, x + w - 4, 190 - h), fill=C["ink"]); texto(im, x + w // 2 + 1, 180 - h, s, 8, "gold", None, True); d = lapiz(im); [d.rectangle((q_, 170 - 30, q_ + 15, 170 - 10), fill=C["gold" if e else "ice"], outline=C["ink"]) for q_ in (x + 5, x + w - 20)]; d.rectangle((x + w // 2 - 6, 170 - 32, x + w // 2 + 6, 170), fill=C["choco"], outline=C["ink"])
    d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["tan" if e else "sand"]); d.line((0, 170, W, 170), fill=C["ink"], width=2); r = random.Random(3); [d.line((x, y, x + 9, y), fill=C["brown" if e else "tan"]) for x, y in ((r.randrange(W), r.randrange(176, H)) for _ in range(44))]; return im


def adrian13(t, tipo="tarde"):
    """La calle mayor del pueblo: iglesia, tiendas y silos."""
    return _adrian(tipo).copy()


@lru_cache(None)
def nave13(n=0):
    """La iglesia por dentro, vista desde el altar: bancos vacíos; n vecinos sentados."""
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["sand"]) for y in range(8, 100, 10)]; d.polygon([(0, 0), (W, 0), (W, 10), (192, 0), (0, 10)], fill=C["tan"]); [(d.pieslice((x, 14, x + 34, 48), 180, 360, fill=C["sky"], outline=C["ink"]), d.rectangle((x, 31, x + 34, 84), fill=C["sky"], outline=C["ink"]), d.polygon([(x + 17, 30), (x + 30, 52), (x + 17, 76), (x + 4, 52)], fill=C["gold"], outline=C["ink"]), d.ellipse((x + 11, 46, x + 23, 58), fill=C["red"], outline=C["ink"])) for x in (28, 96, 254, 322)]; d.rectangle((164, 26, 220, 104), fill=C["brown"], outline=C["ink"], width=2); d.line((192, 28, 192, 104), fill=C["ink"], width=2)
    d.rectangle((0, 104, W, H), fill=C["tan"]); d.line((0, 104, W, 104), fill=C["ink"], width=2); d.polygon([(176, 104), (208, 104), (250, H), (134, H)], fill=C["wine"], outline=C["ink"])
    for k in range(4):
        y = 118 + 26 * k; h = 13 + 3 * k; a = 172 - 14 * k - 4; [(d.rectangle((x0, y, x1, y + h), fill=C["brown"], outline=C["ink"]), d.rectangle((x0, y, x1, y + 4), fill=C["sand"], outline=C["ink"])) for x0, x1 in ((-4, a - 6), (W - a + 6, W + 4))]
    return im


@lru_cache(None)
def _porche():
    im = degradado(_CIELO13["tarde"]).copy(); d = lapiz(im); d.ellipse((300, 104, 344, 148), fill=C["gold"]); d.rectangle((0, 142, W, H), fill=C["pine"]); [pega(im, mata13("tarde", 0, .5), x, 122 + x * 3 % 4) for x in range(238, W, 14)]; r = random.Random(6); d = lapiz(im); [d.point((r.randrange(130, W), r.randrange(60)), fill=C["cream"]) for _ in range(26)]
    d.rectangle((0, 0, 104, 178), fill=C["dusk"], outline=C["ink"]); [d.line((0, y, 104, y), fill=C["ink"]) for y in range(26, 178, 9)]; d.rectangle((14, 60, 56, 116), fill=C["gold"], outline=C["cream"], width=3); d.line((35, 60, 35, 116), fill=C["cream"], width=2); d.line((14, 88, 56, 88), fill=C["cream"], width=2); d.rectangle((68, 54, 98, 178), fill=C["wine"], outline=C["ink"], width=2); d.ellipse((72, 118, 77, 123), fill=C["gold"])
    d.polygon([(0, 0), (262, 0), (270, 14), (0, 22)], fill=C["choco"], outline=C["ink"]); [d.rectangle((x, 14, x + 7, 182), fill=C["peach"], outline=C["ink"]) for x in (112, 248)]; d.rectangle((0, 178, 268, 190), fill=C["tan"], outline=C["ink"]); [d.line((x, 179, x, 189), fill=C["brown"]) for x in range(6, 268, 16)]; d.rectangle((0, 190, 262, H), fill=C["brown"]); [d.line((x, 191, x, H), fill=C["choco"]) for x in range(6, 262, 12)]; return im


def porche13(t): return _porche().copy()


# ============ COCINA DE LA GRANJA ============
@lru_cache(None)
def cocina13(tipo="dia", cal=None):
    """La cocina de la granja: ventana al maizal, fogón y calendario de pared (cal = (mes, día marcado))."""
    n = tipo == "noche"; im = Image.new("RGBA", (W, H), C["dusk" if n else "peach"]); d = lapiz(im); [d.line((x, 0, x, 140), fill=C["ink" if n else "sand"]) for x in range(8, W, 18)]; d.rectangle((0, 104, W, 160), fill=C["navy" if n else "mint"]); [d.line((x, 105, x, 160), fill=C["ink" if n else "green"]) for x in range(8, W, 18)]; d.rectangle((0, 100, W, 106), fill=C["slate" if n else "white"], outline=C["ink"]); d.rectangle((0, 160, W, H), fill=C["choco" if n else "tan"]); d.line((0, 160, W, 160), fill=C["ink"], width=2)
    v = _maiz(tipo, False, False).crop((40, 82, 128, 150)); d.rectangle((38, 18, 132, 92), fill=C["slate" if n else "white"], outline=C["ink"], width=2); im.alpha_composite(v, (41, 21)); d = lapiz(im); d.line((85, 20, 85, 90), fill=C["slate" if n else "white"], width=3); d.line((40, 55, 130, 55), fill=C["slate" if n else "white"], width=3); [d.polygon(q, fill=C["wine" if n else "red"], outline=C["ink"]) for q in ([(34, 14), (62, 14), (46, 56), (34, 60)], [(136, 14), (108, 14), (124, 56), (136, 60)])]
    d.rectangle((310, 70, 376, 160), fill=C["coal"], outline=C["ink"], width=2); d.rectangle((318, 98, 368, 140), fill=C["ink"], outline=C["slate"]); [d.ellipse((x, 78, x + 9, 87), fill=C["grey"], outline=C["ink"]) for x in (320, 338, 356)]; d.rectangle((334, 0, 348, 70), fill=C["coal"], outline=C["ink"])
    if cal: im.alpha_composite(hojacal13(cal[0], cal[1], 78, 72, cal[2] if len(cal) > 2 else 1.0), (206, 18))
    return im


@lru_cache(300)
def hojacal13(mes, dia=None, w=78, h=72, k=1.0, anio="", d0=1):
    """Una hoja de calendario; dia marcado con un círculo rojo trazado hasta k."""
    c = capa(w + 4, h + 4); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"], outline=C["ink"]); hc = 13 if w < 120 else 24; d.rectangle((1, 1, w, hc), fill=C["red"], outline=C["ink"]); texto(c, w // 2 + 1, 4 if w < 120 else 5, mes, 8 if w < 120 else 16, "white", None, True); d = lapiz(c); cw = (w - 6) / 7; ch = (h - hc - 4) / 5
    for n in range(1, 31 if mes[:3] in ("JUN", "ABR", "NOV", "SEP") else 32):
        q = n - 1 + d0
        if q >= 35: break
        x = 4 + cw * (q % 7); y = hc + 3 + ch * (q // 7)
        if w < 120: d.rectangle((x + cw / 2 - 2, y + ch / 2 - 1, x + cw / 2 + 1, y + ch / 2 + 1), fill=C["slate"])
        else: d.rectangle((x, y, x + cw, y + ch), outline=C["sand"]); texto(c, int(x + cw / 2) + 1, int(y + ch / 2) - 3, str(n), 8, "ink", None, True); d = lapiz(c)
    if dia: q = dia - 1 + d0; x = 4 + cw * (q % 7) + cw / 2; y = hc + 3 + ch * (q // 7) + ch / 2; r = max(6, ch * .62); d.arc((x - r - 1, y - r, x + r + 1, y + r), -90, -90 + 360 * k, fill=C["red"], width=2 if w < 120 else 3)
    return c


# ============ LA CASA DE DRAKE ============
VENT13 = (232, 96, 262, 132)      # la ventana donde vive alguien


@lru_cache(None)
def _buckland(tipo, luz_):
    a, b, l, v, h, te = dict(dia=("sand", "tan", "cream", "navy", "mint", "slate"), tarde=("tan", "brown", "peach", "ink", "green", "coal"), noche=("slate", "coal", "grey", "ink", "pine", "ink"), viejo=("sand", "tan", "cream", "ink", "green", "choco"))[tipo]
    im = degradado(_CIELO13[{"viejo": "alba"}.get(tipo, tipo)]).copy(); d = lapiz(im); r = random.Random(5)
    if tipo == "noche": [d.point((r.randrange(W), r.randrange(90)), fill=C["cream"]) for _ in range(60)]; d.ellipse((40, 16, 60, 36), fill=C["cream"])
    [d.ellipse((x, y, x + w, y + 70), fill=C[{"mint": "green"}.get(h, "pine" if h == "green" else "ink")]) for x, y, w in ((-40, 104, 120), (300, 98, 130), (60, 118, 90))]; d.rectangle((0, 158, W, H), fill=C[h])
    def muro(x0, y0, x1, y1, seed): d.rectangle((x0, y0, x1, y1), fill=C[a], outline=C["ink"]); q = random.Random(seed); [d.line((x, y, x + 6, y), fill=C[q.choice((b, l))]) for x, y in ((q.randrange(x0 + 3, x1 - 8), q.randrange(y0 + 4, y1 - 2)) for _ in range((x1 - x0) * (y1 - y0) // 150))]
    muro(60, 84, 330, 164, 1); d.polygon([(54, 86), (72, 62), (318, 62), (336, 86)], fill=C[te], outline=C["ink"]); [d.line((x, 64, x - 6, 84), fill=C["ink"]) for x in range(84, 330, 14)]
    for x in (74, 268): muro(x, 74, x + 46, 164, x); d.polygon([(x - 4, 76), (x + 23, 46), (x + 50, 76)], fill=C[a], outline=C["ink"]); d.line([(x - 5, 76), (x + 23, 45), (x + 51, 76)], fill=C[b], width=3); d.ellipse((x + 19, 60, x + 27, 68), fill=C[v])
    muro(150, 26, 214, 164, 7); [d.rectangle((x, 18, x + 9, 28), fill=C[a], outline=C["ink"]) for x in range(150, 210, 14)]; d.rectangle((146, 26, 218, 32), fill=C[b], outline=C["ink"])
    def vent(x, y, w, hh, on=False): d.rectangle((x - 2, y - 2, x + w + 2, y + hh + 2), fill=C[l], outline=C["ink"]); d.rectangle((x, y, x + w, y + hh), fill=C["gold" if on else v]); [d.line((x + w * k // 3, y, x + w * k // 3, y + hh), fill=C[l]) for k in (1, 2)]; d.line((x, y + hh // 2, x + w, y + hh // 2), fill=C[l])
    [vent(*q) for q in ((86, 88, 22, 26), (86, 126, 22, 24), (124, 98, 18, 24), (280, 88, 22, 26), (280, 126, 22, 24), (171, 48, 22, 26), (124, 134, 18, 20))]; vent(VENT13[0], VENT13[1], VENT13[2] - VENT13[0], VENT13[3] - VENT13[1], luz_)
    d.pieslice((166, 104, 198, 136), 180, 360, fill=C["ink"]); d.rectangle((166, 120, 198, 164), fill=C["brown"], outline=C["ink"], width=2); d.line((182, 108, 182, 164), fill=C["ink"]); d.ellipse((186, 140, 190, 144), fill=C["gold"]); d.polygon([(166, 164), (198, 164), (244, H), (120, H)], fill=C["cream" if tipo in ("dia", "viejo") else b])
    [d.ellipse((x, 150, x + 22, 172), fill=C["pine" if tipo != "noche" else "ink"], outline=C["ink"]) for x in (52, 98, 128, 214, 244, 306, 328)]
    if tipo in ("dia", "tarde"): [d.ellipse((x, y, x + 3, y + 3), fill=C[r.choice(("red", "gold", "white", "mag"))]) for x, y in ((r.choice((r.randrange(0, 112), r.randrange(252, W))), r.randrange(178, 212)) for _ in range(70))]
    return im


def buckland13(t, tipo="dia", luz_=False):
    """La casa de Drake en Devon; luz_ enciende la ventana de VENT13."""
    return _buckland(tipo, luz_).copy()


# ============ LONDRES ============
@lru_cache(None)
def _picc():
    im = degradado([(0, "slate"), (60, "grey"), (130, "ice")]).copy(); pega(im, sanpablo("slate", "grey", 110), 250, 34); d = lapiz(im)
    for x, w, h, q, z in ((-6, 92, 126, "cream", "sand"), (88, 84, 112, "ice", "grey"), (174, 74, 134, "sand", "tan"), (330, 64, 120, "cream", "sand")):
        d.rectangle((x, 168 - h, x + w, 168), fill=C[q], outline=C["ink"]); d.rectangle((x - 2, 162 - h, x + w + 2, 170 - h), fill=C[z], outline=C["ink"]); [d.rectangle((a, y, a + 9, y + 15), fill=C["navy"], outline=C[z]) for a in range(x + 8, x + w - 10, 17) for y in range(178 - h, 118, 23)]; [(d.pieslice((a, 126, a + 24, 150), 180, 360, fill=C["ink"]), d.rectangle((a, 138, a + 24, 168), fill=C["ink"]), d.rectangle((a + 3, 142, a + 21, 160), fill=C["gold"])) for a in range(x + 6, x + w - 22, 29)]
    d.rectangle((0, 168, W, H), fill=C["grey"]); d.line((0, 168, W, 168), fill=C["ink"], width=2); [d.line((x, 170, x - 14, H), fill=C["slate"]) for x in range(0, W + 30, 36)]; [(d.rectangle((x, 104, x + 3, 170), fill=C["ink"]), d.polygon([(x - 5, 92), (x + 8, 92), (x + 5, 106), (x - 2, 106)], fill=C["gold"], outline=C["ink"]), d.line((x - 6, 91, x + 9, 91), fill=C["ink"], width=2)) for x in (82, 322)]; return im


def picc13(t): return _picc().copy()


@lru_cache(None)
def bus13(p=0):
    """Autobús rojo de dos pisos, 118x84."""
    c = capa(122, 88); d = lapiz(c); d.rectangle((4, 4, 108, 72), fill=C["red"], outline=C["ink"], width=2); d.rectangle((108, 38, 119, 72), fill=C["red"], outline=C["ink"], width=2); [d.rectangle((x, 11, x + 13, 27), fill=C["ice"], outline=C["ink"]) for x in range(10, 104, 16)]; [d.rectangle((x, 44, x + 13, 59), fill=C["ice"], outline=C["ink"]) for x in range(26, 104, 16)]; d.rectangle((5, 31, 107, 39), fill=C["cream"]); texto(c, 56, 32, "LONDRES", 8, "ink", None, True); d = lapiz(c); d.rectangle((8, 44, 20, 72), fill=C["wine"], outline=C["ink"])
    for x in (18, 84): d.ellipse((x, 62, x + 22, 84), fill=C["ink"]); d.ellipse((x + 6, 68, x + 16, 78), fill=C["grey"]); a = p * math.pi / 4; d.line((x + 11 - 4 * math.cos(a), 73 - 4 * math.sin(a), x + 11 + 4 * math.cos(a), 73 + 4 * math.sin(a)), fill=C["ink"], width=2)
    return c


@lru_cache(None)
def sastre13():
    """La sastrería: rollos de tela, espejo de tres hojas y maniquí."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"]); d.line((0, 160, W, 160), fill=C["gold"], width=2)
    for y in (18, 58, 98): d.rectangle((8, y, 128, y + 34), fill=C["choco"], outline=C["ink"]); [d.rounded_rectangle((x, y + 8, x + 11, y + 33), 3, fill=C[q], outline=C["ink"]) for x, q in zip(range(11, 124, 13), ("navy", "tan", "green", "grey", "red", "sand", "blue", "mag", "cream"))]
    for x, w, s in ((236, 36, 8), (276, 52, 0), (332, 36, 8)): d.rectangle((x, 18 + s, x + w, 158), fill=C["gold"], outline=C["ink"]); d.rectangle((x + 4, 23 + s, x + w - 4, 153), fill=C["ice"], outline=C["ink"]); d.line((x + 9, 60, x + w - 12, 34 + s), fill=C["white"], width=2)
    d.polygon([(158, 70), (200, 70), (206, 122), (152, 122)], fill=C["navy"], outline=C["ink"]); d.ellipse((172, 54, 186, 72), fill=C["sand"], outline=C["ink"]); d.line((179, 122, 179, 158), fill=C["ink"], width=3); d.line((164, 158, 194, 158), fill=C["ink"], width=3); d.line([(158, 70), (179, 96), (200, 70)], fill=C["cream"], width=2); [d.line((168 + k * 7, 80, 166 + k * 7, 118), fill=C["blue"]) for k in range(5)]; return im


# ============ CÁDIZ, 1587 ============
@lru_cache(None)
def _cadiz():
    im = degradado([(0, "ink"), (60, "wine"), (110, "orange"), (140, "peach")]).copy(); d = lapiz(im); r = random.Random(7); x = 180
    while x < W: w = r.randint(14, 26); h = r.randint(16, 40); d.rectangle((x, 138 - h, x + w, 140), fill=C["choco"], outline=C["ink"]); [d.rectangle((a, b, a + 2, b + 3), fill=C["gold"]) for a in range(x + 4, x + w - 3, 7) for b in range(144 - h, 134, 9)]; x += w
    for x, h in ((214, 72), (296, 86), (352, 64)): d.rectangle((x, 138 - h, x + 14, 140), fill=C["choco"], outline=C["ink"]); d.polygon([(x - 2, 138 - h), (x + 7, 122 - h), (x + 16, 138 - h)], fill=C["ink"])
    d.rectangle((0, 140, W, H), fill=C["navy"]); r = random.Random(2); [d.line((x, y, x + r.randint(8, 22), y), fill=C[r.choice(("orange", "wine", "dusk"))]) for x, y in ((r.randrange(W), r.randrange(142, H)) for _ in range(90))]; return im


def cadiz13(t, arde=1.0):
    im = _cadiz().copy()
    for k, (x, y, z) in enumerate(((30, 74, .62), (128, 84, .5), (226, 92, .42), (300, 88, .46))):
        s = velero("choco", "sand", "tan", False); s = s.resize((int(s.width * z), int(s.height * z)), Image.NEAREST); pega(im, s, x, y + int(1.5 * math.sin(t * 1.5 + k)))
        if arde > k / 4: [fuego(im, x + int(s.width * q), y + int(s.height * .62), t + k + q, .75 * z / .5) for q in (.3, .55, .8)]
    return im


# ============ SALAS Y OFICINAS ============
@lru_cache(None)
def _sala13():
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["choco"]) for x in range(12, W, 22)]; d.rectangle((0, 0, W, 8), fill=C["choco"]); [(_ventana(im, x, 26, 46, 60, "navy", "sand")) for x in (20, 318)]; d = lapiz(im); d.rectangle((92, 118, 292, 160), fill=C["tan"], outline=C["ink"], width=2); [d.line((x, 119, x, 159), fill=C["brown"]) for x in range(108, 290, 18)]; d.rectangle((0, 150, W, H), fill=C["choco"]); d.rectangle((92, 118, 292, 160), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((86, 112, 298, 122), fill=C["sand"], outline=C["ink"]); [(d.line((x, 0, x, 16), fill=C["ink"], width=2), d.polygon([(x - 14, 24), (x - 6, 14), (x + 6, 14), (x + 14, 24)], fill=C["green"], outline=C["ink"]), d.ellipse((x - 5, 22, x + 5, 30), fill=C["gold"])) for x in (110, 274)]; return im


def sala13(t): return _sala13().copy()


@lru_cache(None)
def nuca13(k=0, alza=0):
    """Cabeza y hombros vistos por detrás, 60x70; el sombrero, en las rodillas o en alto."""
    c = capa(66, 92); d = lapiz(c); q = ("blue", "wine", "green", "brown", "slate", "mag", "navy")[k % 7]; pe = ("choco", "grey", "tan", "ink", "orange", "ice")[k % 6]; mu = k % 3 == 1; d.polygon([(4, 92), (8, 66), (22, 58), (42, 58), (56, 66), (60, 92)], fill=C[q], outline=C["ink"]); d.rectangle((26, 50, 38, 60), fill=C["skin2"]); d.ellipse((18, 24, 46, 56), fill=C[pe], outline=C["ink"]); [d.ellipse((x, 38, x + 6, 48), fill=C["skin2"], outline=C["ink"]) for x in (14, 44)]
    if mu: d.ellipse((24, 16, 40, 32), fill=C[pe], outline=C["ink"])
    d.rectangle((26, 53, 38, 61), fill=C["skin2"]); d.line((26, 53, 38, 53), fill=C["skin3"])
    if alza and not mu: d.line((52, 70, 56, 30 - alza), fill=C[q], width=9); d.polygon([(40, 26 - alza), (66, 26 - alza), (60, 16 - alza), (58, 8 - alza), (48, 8 - alza), (46, 16 - alza)], fill=C["sand" if k % 2 else "slate"], outline=C["ink"])
    return c


def publico13(im, t, y=140, n=7, k0=0, alza=False, bote=0):
    """Fila de espectadores de espaldas en primer plano."""
    p = W / n; [pega(im, nuca13(k + k0, 6 + 6 * (int(t * 5 + k) % 2) if alza else 0), int(p * k + p / 2 - 33), y + (bote * abs(math.sin(t * 6 + k * 1.3)))) for k in range(n)]


@lru_cache(None)
def banquillo13(n=6, w=340, h=54, col="brown", luz_="tan"):
    """Barandilla del jurado: tapa los bustos por abajo."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((0, 6, w, h), fill=C[col], outline=C["ink"], width=2); d.rectangle((0, 0, w, 9), fill=C[luz_], outline=C["ink"]); [d.rectangle((int(w * k / n) + 6, 16, int(w * (k + 1) / n) - 6, h - 7), outline=C["choco"], width=2) for k in range(n)]; return c


@lru_cache(None)
def despach13(pila=0):
    """La oficina de Chicago: mesas con teléfonos, mapa y dinero."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((x, 0, x, 130), fill=C["coal"]) for x in range(10, W, 16)]; d.rectangle((0, 130, W, H), fill=C["coal"]); v = capa(100, 70); v.paste(degradado([(0, "ink"), (70, "dusk")], 100, 70), (0, 0)); pega(v, rascacielos(5, 100, 56, "navy", "gold", (18, 52)), 0, 14); d.rectangle((240, 18, 346, 94), fill=C["grey"], outline=C["ink"], width=2); im.alpha_composite(v, (243, 21)); d = lapiz(im); d.line((293, 20, 293, 92), fill=C["grey"], width=3); d.rectangle((26, 20, 116, 86), fill=C["cream"], outline=C["ink"], width=2); m = iowa13(0).resize((78, 47), Image.NEAREST); im.alpha_composite(m, (32, 28)); texto(im, 71, 74, "IOWA", 8, "wine", None, True)
    d = lapiz(im); d.rectangle((-2, 148, W, 158), fill=C["tan"], outline=C["ink"]); d.rectangle((-2, 158, W, H), fill=C["brown"], outline=C["ink"]); return im


@lru_cache(None)
def hotel13():
    """El hotel Drake, de noche y con marquesina."""
    im = degradado(_CIELO13["noche"]).copy(); pega(im, rascacielos(11, W, 130, "navy", "gold", (30, 110)), 0, 50); d = lapiz(im); d.rectangle((92, 14, 292, 176), fill=C["sand"], outline=C["ink"], width=2); [d.rectangle((x, y, x + 11, y + 15), fill=C["gold" if (x * 7 + y) % 5 < 3 else "navy"], outline=C["tan"]) for x in range(102, 276, 20) for y in range(56, 118, 23)]; d.rectangle((98, 22, 286, 48), fill=C["ink"], outline=C["gold"], width=2); texto(im, 193, 27, "HOTEL DRAKE", 16, "red", None, True); d = lapiz(im); d.polygon([(142, 128), (242, 128), (256, 144), (128, 144)], fill=C["wine"], outline=C["ink"]); [d.ellipse((x, 140, x + 4, 144), fill=C["gold"]) for x in range(132, 254, 9)]; d.rectangle((164, 144, 220, 176), fill=C["gold"], outline=C["ink"]); d.line((192, 144, 192, 176), fill=C["ink"], width=2); d.rectangle((0, 176, W, H), fill=C["slate"]); d.line((0, 176, W, 176), fill=C["ink"], width=2); d.polygon([(166, 177), (218, 177), (236, H), (148, H)], fill=C["red"]); return im


@lru_cache(None)
def notaria13():
    """Una notaría de verdad: sillas, planta, turno y ninguna emoción."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); d.rectangle((0, 120, W, 160), fill=C["grey"]); d.line((0, 120, W, 120), fill=C["slate"], width=2); d.rectangle((0, 160, W, H), fill=C["slate"]); d.line((0, 160, W, 160), fill=C["ink"], width=2); d.rectangle((18, 16, 118, 44), fill=C["white"], outline=C["ink"], width=2); texto(im, 68, 26, "NOTARÍA", 8, "ink", None, True); d = lapiz(im); d.rectangle((150, 20, 214, 60), fill=C["ink"], outline=C["slate"], width=2); texto(im, 183, 26, "TURNO", 8, "white", None, True); texto(im, 183, 38, "A 047", 8, "red", None, True); d = lapiz(im); pega(im, reloj(17, 11.3), 246, 18); d.rectangle((354, 128, 376, 162), fill=C["tan"], outline=C["ink"]); [d.polygon([(365, 130), (365 + a, 130 - b), (365 + a + 8, 124 - b)], fill=C["green"], outline=C["pine"]) for a, b in ((-22, 22), (-10, 40), (4, 46), (14, 30), (20, 14))]
    d.rectangle((262, 118, 346, 176), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((256, 110, 350, 120), fill=C["sand"], outline=C["ink"]); [d.rectangle((x, 138, x + 26, 142), fill=C["navy"], outline=C["ink"]) for x in range(14, 230, 34)]; [d.rectangle((x, 114, x + 26, 132), fill=C["navy"], outline=C["ink"]) for x in range(14, 230, 34)]; [d.line((x + q, 142, x + q, 166), fill=C["ink"], width=2) for x in range(14, 230, 34) for q in (3, 23)]; return im


@lru_cache(None)
def hospit13():
    """Un pasillo blanco y una cama. Sin chistes."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); d.rectangle((0, 0, W, 70), fill=C["white"]); d.rectangle((0, 156, W, H), fill=C["grey"]); d.line((0, 156, W, 156), fill=C["slate"], width=2); d.line((0, 100, W, 100), fill=C["sky"], width=2); _ventana(im, 34, 26, 62, 60, "sky", "white"); d = lapiz(im); [d.line((x, 26, x, 86), fill=C["slate"]) for x in (46, 58, 70, 82)]
    [d.line((x, 84, x, 178), fill=C["slate"], width=4) for x in (150, 346)]; d.line((150, 92, 150, 120), fill=C["slate"], width=4); d.rectangle((150, 126, 346, 150), fill=C["white"], outline=C["slate"], width=2); d.rectangle((150, 146, 346, 160), fill=C["sky"], outline=C["slate"]); return im


@lru_cache(None)
def correos13():
    """Oficina de Correos, con mostrador y casillas."""
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); [d.rectangle((x, y, x + 20, y + 14), fill=C["navy"], outline=C["sky"]) for x in range(12, W - 20, 24) for y in range(30, 108, 18)]; r = random.Random(4); [d.rectangle((x + 4, y + 5, x + 16, y + 11), fill=C["cream"], outline=C["ink"]) for x in range(12, W - 20, 24) for y in range(30, 108, 18) if r.random() < .5]; d.rectangle((110, 4, 274, 24), fill=C["ink"], outline=C["gold"], width=2); texto(im, 193, 11, "CORREOS", 8, "gold", None, True); d = lapiz(im); d.rectangle((0, 150, W, 162), fill=C["sand"], outline=C["ink"]); d.rectangle((0, 162, W, H), fill=C["tan"], outline=C["ink"]); [d.line((x, 163, x, H), fill=C["brown"]) for x in range(20, W, 32)]; return im


# ============ OBJETOS ============
@lru_cache(None)
def lata13(llena=True):
    """Lata de galletas con los ahorros, 70x64."""
    c = capa(74, 68); d = lapiz(c); llena and [c.alpha_composite(gira(billete8(40, 20), a), (x, y)) for a, x, y in ((-24, 4, 6), (18, 26, 4), (4, 16, 0))]; d = lapiz(c); d.rectangle((8, 26, 64, 62), fill=C["red"], outline=C["ink"], width=2); d.ellipse((8, 18, 64, 34), fill=C["wine"], outline=C["ink"], width=2); d.rectangle((12, 40, 60, 52), fill=C["cream"]); [d.ellipse((x, 41, x + 9, 50), fill=C["sand"], outline=C["brown"]) for x in (16, 32, 47)]; return c


@lru_cache(None)
def mapates13():
    """Mapa del tesoro, 120x84."""
    c = capa(124, 88); d = lapiz(c); d.polygon([(4, 8), (40, 3), (82, 8), (120, 3), (117, 82), (80, 78), (42, 84), (6, 79)], fill=C["cream"], outline=C["ink"]); d.polygon([(82, 8), (120, 3), (117, 82), (80, 78)], fill=C["sand"]); d.line((40, 4, 42, 83), fill=C["sand"]); d.polygon([(14, 26), (36, 18), (60, 30), (54, 56), (28, 66), (12, 48)], fill=C["mint"], outline=C["green"]); [d.line((x, y, x + 5, y - 2), fill=C["red"], width=2) for x, y in ((30, 44), (42, 48), (56, 44), (68, 36), (80, 34))]; d.line((92, 26, 106, 42), fill=C["red"], width=4); d.line((106, 26, 92, 42), fill=C["red"], width=4); d.ellipse((90, 54, 108, 72), outline=C["brown"]); d.line((99, 50, 99, 76), fill=C["brown"]); d.line((86, 63, 112, 63), fill=C["brown"]); return c


@lru_cache(None)
def recibo13(k=1):
    """El recibo del donativo, 200x116."""
    c = capa(204, 120); d = lapiz(c); d.rectangle((2, 2, 201, 117), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((7, 7, 196, 112), outline=C["green"], width=2); texto(c, 102, 16, "HERENCIA DRAKE", 8, "ink", None, True); texto(c, 102, 34, "DONATIVO", 16, "red", None, True); texto(c, 18, 64, "RECIBIDO:", 8, "slate", None); texto(c, 112, 64, "25 $", 8, "ink", None); d = lapiz(c); d.line((18, 78, 186, 78), fill=C["sand"]); _mano(d, 110, 98, 70, "navy", 4); d.line((106, 104, 186, 104), fill=C["slate"]); d.ellipse((22, 84, 46, 106), fill=C["wine"], outline=C["ink"]); return c


@lru_cache(None)
def aguila13(maleta_=False):
    """El águila del escudo, 100x92; con maleta cuando la despiden."""
    c = capa(108, 100); d = lapiz(c); [d.polygon([(54 + s * 8, 40), (54 + s * 22, 12), (54 + s * 50, 6), (54 + s * 46, 22), (54 + s * 50, 30), (54 + s * 42, 42), (54 + s * 44, 52), (54 + s * 32, 58), (54 + s * 30, 66), (54 + s * 12, 62)], fill=C["brown"], outline=C["ink"]) for s in (-1, 1)]; [d.line((54 + s * 20, 26 + 9 * k, 54 + s * (44 - 5 * k), 18 + 12 * k), fill=C["choco"], width=2) for s in (-1, 1) for k in range(4)]; d.polygon([(44, 66), (64, 66), (70, 92), (38, 92)], fill=C["white"], outline=C["ink"]); d.ellipse((38, 30, 70, 74), fill=C["choco"], outline=C["ink"])
    d.polygon([(42, 42), (66, 42), (66, 60), (54, 72), (42, 60)], fill=C["white"], outline=C["ink"]); d.rectangle((43, 43, 65, 49), fill=C["blue"]); [d.line((x, 50, x, 66 - abs(x - 54)), fill=C["red"], width=2) for x in (46, 54, 61)]; d.ellipse((42, 10, 68, 36), fill=C["white"], outline=C["ink"]); d.polygon([(64, 20), (78, 24), (74, 32), (64, 29)], fill=C["gold"], outline=C["ink"]); d.rectangle((58, 19, 61, 22), fill=C["ink"]); d.line((55, 16, 63, 18), fill=C["ink"], width=2)
    if maleta_: pega(c, maletin(), 4, 62)
    return c


@lru_cache(None)
def ganso13(medalla=True):
    """El ganso, muy orgulloso, 84x96."""
    c = capa(92, 100); d = lapiz(c); [d.line((x, 82, x, 96), fill=C["orange"], width=3) for x in (36, 48)]; [d.polygon([(x - 3, 97), (x + 9, 97), (x, 91)], fill=C["orange"], outline=C["ink"]) for x in (36, 48)]; d.ellipse((8, 46, 68, 88), fill=C["white"], outline=C["ink"], width=2); d.polygon([(10, 58), (0, 48), (14, 50)], fill=C["white"], outline=C["ink"]); d.ellipse((16, 54, 48, 78), fill=C["ice"], outline=C["grey"]); d.polygon([(48, 60), (54, 20), (70, 20), (66, 66)], fill=C["white"], outline=C["ink"]); d.line((56, 22, 51, 60), fill=C["white"], width=5); d.ellipse((50, 6, 76, 30), fill=C["white"], outline=C["ink"]); d.rectangle((53, 22, 67, 40), fill=C["white"]); d.polygon([(74, 13), (90, 18), (74, 25)], fill=C["orange"], outline=C["ink"]); d.rectangle((66, 13, 69, 17), fill=C["ink"]); d.line((62, 10, 70, 9), fill=C["ink"], width=2)
    if medalla: d.line((56, 44, 60, 54), fill=C["red"], width=4); d.ellipse((54, 52, 68, 66), fill=C["gold"], outline=C["ink"]); d.ellipse((58, 56, 64, 62), fill=C["red"])
    return c


@lru_cache(None)
def sello13():
    """El óvalo del escudo nacional, vacío, 150x150."""
    c = capa(154, 154); d = lapiz(c); d.ellipse((2, 2, 151, 151), fill=C["gold"], outline=C["ink"], width=2); d.ellipse((10, 10, 143, 143), fill=C["blue"], outline=C["ink"], width=2); [texto(c, int(77 + 60 * math.cos(a)), int(73 + 60 * math.sin(a)), "*", 8, "gold", None, True) for a in [math.pi * k / 8 for k in range(16)]]; d.ellipse((26, 26, 127, 127), fill=C["sky"], outline=C["gold"], width=2); return c


@lru_cache(None)
def sueno13(q):
    """Lo que cada uno se imagina: tejado, tractor, zapatos, vestido, médico. Va en una nubecilla de 74x56."""
    c = capa(78, 66); d = lapiz(c); [d.ellipse(b, fill=C["white"], outline=C["ink"]) for b in ((2, 14, 30, 44), (18, 2, 50, 34), (42, 6, 74, 40), (14, 20, 60, 50))]; d.rectangle((14, 14, 62, 40), fill=C["white"]); [d.ellipse(b, fill=C["white"], outline=C["ink"]) for b in ((30, 50, 38, 57), (26, 58, 31, 63))]
    if q == "tejado": d.rectangle((24, 26, 52, 42), fill=C["cream"], outline=C["ink"]); d.polygon([(18, 27), (38, 10), (58, 27)], fill=C["red"], outline=C["ink"]); d.rectangle((34, 31, 42, 42), fill=C["blue"], outline=C["ink"])
    elif q == "tractor": d.rectangle((32, 20, 56, 32), fill=C["green"], outline=C["ink"]); d.rectangle((22, 11, 36, 32), outline=C["ink"], width=2); d.line((50, 20, 50, 11), fill=C["ink"], width=2); [(d.ellipse((x - r, 40 - 2 * r, x + r, 40), fill=C["ink"]), d.ellipse((x - r // 2, 40 - r - r // 2, x + r // 2, 40 - r + r // 2), fill=C["gold"])) for x, r in ((26, 9), (52, 6))]
    elif q == "zapatos": [d.polygon([(x, 20), (x + 9, 20), (x + 9, 28), (x + 18, 32), (x + 18, 37), (x, 37)], fill=C["red"], outline=C["ink"]) for x in (18, 40)]; [d.line((x + 9, 25, x + 13, 29), fill=C["white"], width=2) for x in (18, 40)]
    elif q == "vestido": d.polygon([(32, 10), (44, 10), (42, 22), (54, 42), (22, 42), (34, 22)], fill=C["mag"], outline=C["ink"]); [d.ellipse((x, 32, x + 3, 35), fill=C["white"]) for x in (30, 38, 45)]
    elif q == "radio": d.rounded_rectangle((22, 10, 54, 42), 8, fill=C["tan"], outline=C["ink"], width=2); d.ellipse((30, 14, 46, 30), fill=C["sand"], outline=C["ink"]); [d.rectangle((x, 34, x + 3, 38), fill=C["gold"]) for x in (28, 36, 44)]
    return c


@lru_cache(None)
def arbol13(k=0):
    """El árbol del dinero de Keynes: 0 brote, 1-4 cada vez más grande. Con cartel en el tronco a partir de 4."""
    w = (40, 70, 110, 170, 260)[k]; h = (44, 70, 104, 150, 214)[k]; c = capa(w + 4, h + 4); d = lapiz(c); x = w // 2; tr = (3, 5, 9, 16, 28)[k]; d.rectangle((x - tr // 2, h * .45, x + tr // 2, h - 16), fill=C["brown"], outline=C["ink"]); r = random.Random(k)
    R = w * .26; [d.ellipse((x + a * w - R, h * b - R * .8, x + a * w + R, h * b + R * .8), fill=C[q], outline=C["ink"]) for a, b, q in ((-.24, .36, "pine"), (.24, .36, "pine"), (0, .24, "green"), (-.12, .42, "green"), (.14, .44, "green"))]; [d.ellipse((a, b, a + 6 + k, b + 6 + k), fill=C["gold"], outline=C["tan"]) for a, b in ((x + r.uniform(-.36, .36) * w, h * r.uniform(.12, .52)) for _ in range((3, 8, 18, 34, 60)[k]))]
    if k < 3: d.polygon([(x - 14, h - 18), (x + 14, h - 18), (x + 10, h), (x - 10, h)], fill=C["orange"], outline=C["ink"]); d.rectangle((x - 16, h - 21, x + 16, h - 15), fill=C["orange"], outline=C["ink"])
    return c


@lru_cache(None)
def balon13(ls, w=110, col="cream"): return pergamino(ls, w)


@lru_cache(None)
def cubo13(n=0):
    """Cubo de latón para la colecta; n 0-4 lo llena."""
    c = capa(64, 72); d = lapiz(c); n and [c.alpha_composite(gira(billete8(30, 15), a), (x, y)) for a, x, y in ((-20, 6, 12), (16, 24, 8), (40, 18, 2), (-44, 12, 0))[:n]]; d = lapiz(c); d.polygon([(8, 28), (56, 28), (50, 68), (14, 68)], fill=C["grey"], outline=C["ink"], width=2); d.polygon([(44, 29), (55, 29), (49, 67), (40, 67)], fill=C["slate"]); d.ellipse((8, 22, 56, 34), outline=C["ink"], width=2); d.line((12, 46, 52, 46), fill=C["ice"]); return c


@lru_cache(None)
def arena13(k=.5):
    """Reloj de arena con telarañas, 64x110."""
    c = capa(68, 114); d = lapiz(c); [d.rectangle((6, y, 60, y + 9), fill=C["brown"], outline=C["ink"]) for y in (2, 100)]; [d.line((x, 10, x, 101), fill=C["tan"], width=3) for x in (10, 56)]; d.polygon([(16, 12), (50, 12), (50, 30), (36, 56), (50, 82), (50, 100), (16, 100), (16, 82), (30, 56), (16, 30)], fill=C["ice"], outline=C["ink"]); d.polygon([(18, 99), (48, 99), (48, 84), (33, 72), (18, 84)], fill=C["sand"]); telaranas(c, 17, 12, 26, 1, 1, "grey"); return c


@lru_cache(None)
def micro13(): c = capa(30, 110); d = lapiz(c); d.rounded_rectangle((6, 2, 24, 32), 6, fill=C["grey"], outline=C["ink"], width=2); [d.line((8, y, 22, y), fill=C["slate"]) for y in range(8, 30, 4)]; d.rectangle((12, 32, 18, 104), fill=C["ink"]); d.rectangle((2, 102, 28, 108), fill=C["ink"]); return c


@lru_cache(None)
def felpudo13(s="QUÉDESE"): c = capa(132, 36); d = lapiz(c); d.polygon([(14, 4), (118, 4), (130, 32), (2, 32)], fill=C["tan"], outline=C["ink"], width=2); texto(c, 67, 14, s, 8, "ink", None, True); return c


@lru_cache(None)
def movil13(ls, w=132, h=190, de="DE: ABOGADO", asunto="HERENCIA"):
    """Un correo en el móvil; ls = renglones (texto, color)."""
    c = capa(w + 4, h + 4); d = lapiz(c); d.rounded_rectangle((1, 1, w, h), 12, fill=C["ink"], outline=C["slate"], width=2); d.rectangle((8, 14, w - 7, h - 16), fill=C["white"]); d.rectangle((8, 14, w - 7, 34), fill=C["blue"]); texto(c, w // 2 + 1, 20, asunto, 8, "gold", None, True); texto(c, 13, 41, de, 8, "slate", None); d = lapiz(c); d.line((12, 53, w - 11, 53), fill=C["grey"]); E = escudo(1); c.alpha_composite(E, (w // 2 - E.width // 2, 58)); [texto(c, w // 2 + 1, 116 + k * 14, l, 8, q, None, True) for k, (l, q) in enumerate(ls)]; d.ellipse((w // 2 - 5, h - 13, w // 2 + 5, h - 3), outline=C["grey"]); return c


@lru_cache(None)
def escudo13():
    """El escudo que Hartzell ya se había mandado hacer: castillo, valla, vaca... y sombrero. 96x130."""
    c = capa(134, 142); d = lapiz(c); x0 = 23; P = [(x0, 48), (x0 + 88, 48), (x0 + 88, 96), (x0 + 74, 122), (x0 + 44, 138), (x0 + 14, 122), (x0, 96)]; d.polygon(P, fill=C["blue"], outline=C["ink"]); d.polygon([(x0 + 44, 48), (x0 + 88, 48), (x0 + 88, 90), (x0 + 44, 90)], fill=C["red"]); d.polygon([(x0, 90), (x0 + 44, 90), (x0 + 44, 138), (x0 + 14, 122), (x0, 96)], fill=C["gold"]); d.polygon([(x0 + 44, 90), (x0 + 88, 90), (x0 + 88, 96), (x0 + 74, 122), (x0 + 44, 138)], fill=C["green"]); d.line(P + P[:1], fill=C["gold"], width=3)
    c.alpha_composite(velero().resize((38, 28), Image.NEAREST), (x0 + 3, 56)); c.alpha_composite(vaca13(k=.55), (x0 + 48, 58)); d = lapiz(c); texto(c, x0 + 26, 99, "$", 16, "wine", None, True); c.alpha_composite(valla13(30, 18), (x0 + 48, 98)); _stetson(lapiz(c), 67, 44); return c


@lru_cache(None)
def corona13(): return corona_(56)


@lru_cache(None)
def cartelhoy13(dia="LA SEMANA QUE VIENE"):
    c = capa(172, 84); d = lapiz(c); [d.line((x, 0, x, 14), fill=C["ink"], width=2) for x in (26, 144)]; d.rectangle((2, 14, 169, 81), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 18, 165, 77), outline=C["red"], width=2); texto(c, 86, 28, "ABIERTO", 16, "red", None, True); texto(c, 86, 55, dia, 8, "ink", None, True); return c


@lru_cache(None)
def mundo13():
    """Planisferio de pergamino, con continentes a ojo."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(3); [d.arc((x, y, x + 12, y + 6), 180, 360, fill=C["sky"]) for x, y in ((r.randrange(W), r.randrange(H)) for _ in range(80))]
    for P in ([(20, 40), (70, 26), (122, 34), (134, 52), (112, 72), (98, 92), (86, 86), (92, 104), (104, 112), (96, 112), (74, 92), (56, 66), (30, 58)], [(104, 112), (128, 112), (150, 134), (138, 158), (124, 188), (114, 204), (108, 176), (100, 138)], [(182, 44), (196, 30), (226, 24), (230, 44), (222, 62), (206, 66), (200, 76), (184, 78), (180, 70), (190, 62), (180, 54)], [(182, 84), (212, 80), (236, 88), (252, 112), (242, 128), (232, 160), (218, 178), (206, 150), (202, 124), (180, 118), (172, 100)], [(230, 24), (300, 14), (366, 26), (372, 44), (346, 56), (338, 78), (322, 92), (314, 116), (302, 94), (288, 90), (278, 116), (266, 90), (250, 92), (240, 74), (222, 62), (230, 44)], [(316, 146), (344, 138), (362, 152), (358, 176), (330, 178), (312, 166)]): d.polygon(P, fill=C["cream"], outline=C["brown"]); d.line(P + P[:1], fill=C["brown"], width=2)
    d.polygon([(176, 34), (183, 28), (186, 40), (180, 46)], fill=C["red"], outline=C["brown"]); [d.ellipse((x, y, x + 9, y + 5), fill=C["cream"], outline=C["brown"]) for x, y in ((318, 118), (332, 122), (346, 116), (322, 130))]; return im


RUTA13 = [(178, 44), (166, 70), (158, 104), (158, 146), (134, 202), (102, 200), (86, 150), (58, 110), (30, 96), (4, 104)], [(380, 106), (350, 126), (322, 136), (286, 142), (252, 170), (222, 190), (190, 160), (164, 110), (170, 64), (178, 46)]


@lru_cache(None)
def barra13(w=120): c = capa(w, 14); d = lapiz(c); d.rectangle((0, 0, w - 1, 12), fill=C["ink"], outline=C["gold"]); return c


@lru_cache(None)
def moneda_1000(): return dolar11(1, "1")


@lru_cache(None)
def bolsillo13():
    """Un bolsillo de tela para guardar frases, 150x110."""
    c = capa(154, 114); d = lapiz(c); d.polygon([(4, 8), (150, 8), (150, 84), (78, 111), (4, 84)], fill=C["blue"], outline=C["ink"], width=2); d.rectangle((4, 8, 150, 26), fill=C["navy"], outline=C["ink"], width=2); [d.line((x, 31, x + 5, 31), fill=C["gold"]) for x in range(12, 144, 10)]; [d.line((a, b, a + (3 if a < 78 else -3) * 0, b + 5), fill=C["gold"]) for a in (12, 143) for b in range(36, 80, 10)]; d.ellipse((72, 14, 82, 24), fill=C["gold"], outline=C["ink"]); return c


@lru_cache(None)
def alfiletero13():
    """Alfiletero en forma de tomate, 130x70."""
    c = capa(134, 74); d = lapiz(c); d.ellipse((2, 6, 131, 72), fill=C["red"], outline=C["ink"], width=2); d.pieslice((66, 6, 131, 72), 280, 80, fill=C["wine"]); d.ellipse((4, 8, 112, 70), fill=C["red"]); [d.line((66, 8, x, 70), fill=C["wine"], width=2) for x in (26, 66, 104)]; d.polygon([(66, 4), (52, 18), (62, 14), (66, 24), (71, 14), (82, 18)], fill=C["green"], outline=C["ink"]); return c


@lru_cache(None)
def soga13():
    """Solo la sombra de una soga en el suelo."""
    c = capa(60, 120); d = lapiz(c); d.line((30, 0, 30, 60), fill=C["ink"], width=4); d.ellipse((14, 58, 46, 104), outline=C["ink"], width=5); return c


@lru_cache(None)
def casa13(col="cream", som="sand", tej="red"):
    """Casita de madera, 120x96."""
    c = capa(126, 100); d = lapiz(c); d.rectangle((84, 10, 96, 40), fill=C["brown"], outline=C["ink"]); d.rectangle((14, 44, 110, 96), fill=C[col], outline=C["ink"], width=2); [d.line((16, y, 108, y), fill=C[som]) for y in range(50, 96, 6)]; d.polygon([(4, 46), (30, 14), (94, 14), (120, 46)], fill=C[tej], outline=C["ink"]); d.line((8, 45, 116, 45), fill=C["ink"], width=2); d.rectangle((52, 62, 72, 96), fill=C["blue"], outline=C["ink"], width=2); d.ellipse((66, 78, 69, 81), fill=C["gold"]); [(d.rectangle((x, 60, x + 20, 80), fill=C["ice"], outline=C["ink"], width=2), d.line((x + 10, 60, x + 10, 80), fill=C["ink"])) for x in (24, 82)]; return c


@lru_cache(None)
def multi13(p=0, on=True):
    """La máquina de multiplicar dólares, 150x120: ranura a la izquierda, salida a la derecha y manivela."""
    c = capa(160, 124); d = lapiz(c); q = 0 if not on else (0, 1, 0, -1)[p % 4]; d.rectangle((20, 40 + q, 130, 112), fill=C["wine"], outline=C["ink"], width=2); d.rectangle((26, 46 + q, 124, 72 + q), fill=C["ink"], outline=C["gold"], width=2); texto(c, 76, 52 + q, "DRAKE", 16, "gold", None, True); d = lapiz(c); d.rectangle((8, 78, 24, 90), fill=C["slate"], outline=C["ink"], width=2); d.rectangle((126, 82, 146, 108), fill=C["slate"], outline=C["ink"], width=2); [d.ellipse((36 + 18 * k, 82, 46 + 18 * k, 92), fill=C[("red", "gold", "mint", "sky")[(k + p * on) % 4]], outline=C["ink"]) for k in range(5)]; [d.ellipse((x, 108, x + 14, 120), fill=C["ink"]) for x in (28, 108)]
    a = p * math.pi / 2 if on else 0; d.ellipse((66, 94, 86, 110), fill=C["gold"], outline=C["ink"]); d.line((76, 102, 76 + 15 * math.cos(a), 102 + 9 * math.sin(a)), fill=C["ink"], width=3); d.rectangle((60, 14, 92, 40 + q), fill=C["slate"], outline=C["ink"], width=2); on and [d.ellipse((76 + 9 * math.sin(k + p) - 6, 8 - 5 * k - 4 + p % 2, 76 + 9 * math.sin(k + p) + 6, 8 - 5 * k + 6 + p % 2), fill=C["ice"]) for k in range(2)]; return c


@lru_cache(None)
def cesion13():
    """La cesión de derechos del último heredero, 150x108."""
    c = capa(154, 112); d = lapiz(c); d.rectangle((2, 2, 151, 109), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 6, 147, 105), outline=C["tan"]); texto(c, 77, 13, "LE CEDO", 16, "wine", None, True); texto(c, 77, 36, "TODOS MIS", 8, "ink", None, True); texto(c, 77, 48, "DERECHOS", 8, "ink", None, True); d = lapiz(c); [d.line((16, y, 138 - y % 17, y), fill=C["grey"]) for y in (64, 71, 78)]; _mano(d, 80, 94, 54, "navy", 2); d.ellipse((16, 82, 38, 102), fill=C["red"], outline=C["ink"]); d.ellipse((21, 87, 33, 97), outline=C["wine"]); return c


def atril13(im): im.paste(_sala13().crop((80, 112, 305, 162)).convert("RGB"), (80, 112))


GENTE.update({"in13": _cab(NEGRO, GRISA, "wine", bigote=1, sombrero="bombin"), "tab13": _cab(ROJO, BLANCO, "ink", bigote=1), "cono": _cab(RUBIO, AZUL, "red", **_f("tan", "brown", "sand")), "agen": _cab(NEGRO, AZUL, "red", bigote=1, **_f("coal", "ink", "slate")), "corr": dict(pelo="choco", pelo2="brown", traje="militar", saco=("slate", "coal", "grey"), bigote=1, **_PL("slate", "coal", "grey"))})
FIGURAS.update({"in13": _FG("slate", "grey", "coal", "ink", "bombin", "ink"), "agen": _FG("navy", "blue", "coal", "ink", "fieltro", "coal")})


def brazo13(im, P, col="tan", som="brown", mano_=True):
    """Brazo de primer plano por los puntos P; acaba en una mano abierta."""
    d = lapiz(im); d.line(P, fill=C["ink"], width=26, joint="curve"); d.line(P, fill=C[col], width=22, joint="curve"); d.line([(x + 4, y + 5) for x, y in P], fill=C[som], width=6, joint="curve"); x, y = P[-1]; x0, y0 = P[-2]; a = math.atan2(y - y0, x - x0)
    if mano_: cx, cy = x + 14 * math.cos(a), y + 14 * math.sin(a); [d.line((cx, cy, cx + 17 * math.cos(a + q), cy + 17 * math.sin(a + q)), fill=C[c], width=w) for w, c in ((9, "ink"), (5, "skin")) for q in (-.8, -.3, .1, .5)]; d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=C["skin"], outline=C["ink"], width=2); d.ellipse((cx - 6, cy - 6, cx + 8, cy + 8), fill=C["skin"]); d.line((x - 11 * math.sin(a), y + 11 * math.cos(a), x + 11 * math.sin(a), y - 11 * math.cos(a)), fill=C["cream"], width=6)


@lru_cache(None)
def gato13(b=0, izq=False):
    """Un gato sentado, 56x64; b mueve la cola."""
    c = capa(66, 68); d = lapiz(c); d.line([(44, 58), (56, 54), (58 + b, 40), (52 + b, 32)], fill=C["ink"], width=7); d.line([(44, 58), (56, 54), (58 + b, 40), (52 + b, 32)], fill=C["orange"], width=4); d.ellipse((12, 28, 48, 66), fill=C["orange"], outline=C["ink"], width=2); d.ellipse((20, 38, 38, 64), fill=C["peach"]); [d.polygon(q, fill=C["orange"], outline=C["ink"]) for q in ([(11, 20), (12, 2), (24, 10)], [(33, 10), (44, 2), (45, 20)])]; d.ellipse((9, 8, 47, 38), fill=C["orange"], outline=C["ink"], width=2); [d.line((x, 10, x, 16), fill=C["tan"], width=2) for x in (24, 28, 32)]; [d.ellipse((x, 18, x + 7, 27), fill=C["mint"], outline=C["ink"]) for x in (16, 33)]; [d.line((x + 3, 20, x + 3, 25), fill=C["ink"], width=2) for x in (16, 33)]; d.polygon([(26, 27), (31, 27), (28, 30)], fill=C["blush"]); d.line([(24, 33), (28, 31), (32, 33)], fill=C["ink"]); [d.line((x, y, x + s * 10, y + q), fill=C["white"]) for x, s in ((18, -1), (38, 1)) for y, q in ((28, -2), (31, 1))]; [d.ellipse((x, 58, x + 11, 66), fill=C["peach"], outline=C["ink"]) for x in (17, 32)]; return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def interrog13():
    """Sala de interrogatorios: lámpara, perchero y mesa."""
    im = Image.new("RGBA", (W, H), C["coal"]); d = lapiz(im); [d.rectangle((x, y, x + 31, y + 15), outline=C["ink"]) for y in range(0, 150, 16) for x in range(-16 * (y // 16 % 2), W, 32)]; d.rectangle((0, 150, W, H), fill=C["ink"]); d.line((192, 0, 192, 18), fill=C["ink"], width=3); d.polygon([(170, 32), (182, 16), (202, 16), (214, 32)], fill=C["green"], outline=C["ink"]); d.ellipse((184, 27, 200, 39), fill=C["gold"]); a = np.array(im); yy, xx = np.mgrid[:H, :W]; m = (abs(xx - 192) < 24 + (yy - 32) * .95) & (yy > 34) & ((xx + yy) % 2 == 0); a[m] = C["slate"]; im = Image.fromarray(a); d = lapiz(im); d.rectangle((352, 40, 356, 178), fill=C["brown"], outline=C["ink"]); [d.line((354, 46, 354 + s * 14, 38), fill=C["brown"], width=3) for s in (-1, 1)]; d.polygon([(340, 40), (368, 40), (374, 104), (334, 104)], fill=C["navy"], outline=C["ink"]); return im


@lru_cache(None)
def pub13():
    """Un pub inglés: botellas, grifos y barra."""
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["ink"]) for x in range(10, W, 26)]; d.rectangle((118, 14, 270, 116), fill=C["brown"], outline=C["ink"], width=2)
    for y in (46, 80, 112): d.rectangle((118, y, 270, y + 4), fill=C["tan"], outline=C["ink"]); r = random.Random(y); [(d.rectangle((x, y - 20, x + 8, y - 1), fill=C[q], outline=C["ink"]), d.rectangle((x + 3, y - 27, x + 5, y - 20), fill=C[q], outline=C["ink"])) for x in range(124, 264, 12) for q in (r.choice(("green", "wine", "gold", "pine", "mint", "red")),)]
    [(_ventana(im, x, 26, 56, 54, "dusk", "tan")) for x in (26, 304)]; d = lapiz(im); [(d.line((x, 0, x, 12), fill=C["ink"], width=2), d.ellipse((x - 9, 10, x + 9, 26), fill=C["gold"], outline=C["ink"])) for x in (100, 288)]; return im


def barrapub13(im, y=166): d = lapiz(im); d.rectangle((-2, y, W, y + 9), fill=C["tan"], outline=C["ink"]); d.rectangle((-2, y + 9, W, H), fill=C["wine"], outline=C["ink"]); [d.rectangle((x, y + 16, x + 52, H + 4), outline=C["choco"], width=2) for x in range(6, W, 62)]


@lru_cache(None)
def pinta13(n=1.0): c = capa(30, 40); d = lapiz(c); d.polygon([(3, 3), (25, 3), (22, 37), (6, 37)], fill=C["ice"], outline=C["ink"]); h = int(30 * n); h and d.polygon([(5, 36 - h), (23, 36 - h), (21, 35), (7, 35)], fill=C["tan"]); h and d.rectangle((4, 34 - h, 24, 38 - h), fill=C["cream"]); return c


@lru_cache(None)
def cajaver13(k=0.0):
    """Una caja que pone MENTIRA; k 0-1 levanta la tapa y dentro brilla algo."""
    c = capa(190, 170); d = lapiz(c); u = int(56 * k)
    if k: d.polygon([(40, 92), (150, 92), (176, 10), (14, 10)], fill=C["gold"]); a = np.array(c); yy, xx = np.mgrid[:170, :190]; a[((xx + yy) % 2 == 0) & (yy < 92)] = 0; c = Image.fromarray(a); d = lapiz(c)
    d.rectangle((24, 90, 166, 164), fill=C["wine"], outline=C["ink"], width=3); texto(c, 96, 118, "MENTIRA", 16, "white", None, True); d = lapiz(c); d.rectangle((16, 74 - u, 174, 94 - u), fill=C["red"], outline=C["ink"], width=3); d.rectangle((86, 74 - u, 104, 94 - u), fill=C["gold"], outline=C["ink"]); return c


@lru_cache(None)
def escaparate13(tel=1.0):
    """La tienda de Hartzell: HERENCIAS, abierta la semana que viene."""
    im = degradado(_CIELO13["dia"]).copy(); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["grey"]); d.line((0, 176, W, 176), fill=C["ink"], width=2); d.rectangle((54, 22, 330, 176), fill=C["green"], outline=C["ink"], width=3); d.rectangle((62, 30, 322, 56), fill=C["ink"], outline=C["gold"], width=2); texto(im, 192, 36, "HERENCIAS", 16, "gold", None, True); d = lapiz(im); [d.polygon([(54 + 23 * k, 58), (77 + 23 * k, 58), (77 + 23 * k + (k - 5) * 1, 74), (54 + 23 * k + (k - 6) * 1, 74)], fill=C["red" if k % 2 else "cream"], outline=C["ink"]) for k in range(12)]; d.rectangle((72, 78, 248, 164), fill=C["ink"], outline=C["cream"], width=3); d.rectangle((262, 78, 318, 176), fill=C["choco"], outline=C["cream"], width=3); d.rectangle((270, 86, 310, 130), fill=C["ink"]); d.ellipse((266, 134, 274, 142), fill=C["gold"]); telaranas(im, 75, 81, 40, 1, 1, "grey"); telaranas(im, 246, 81, 34, -1, 1, "grey"); return im


@lru_cache(None)
def mesa13():
    """Mesa de madera vista desde arriba, con la luz en el centro."""
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); r = random.Random(3); [d.line((0, y, W, y), fill=C["choco"], width=2) for y in range(0, H, 36)]; [d.line((x, y, x + r.randint(12, 40), y), fill=C["choco"]) for x, y in ((r.randrange(-20, W), r.randrange(H)) for _ in range(90))]; return luz(im, 192, 100, 170, "choco", 130)


@lru_cache(None)
def comodin13(ls, w=150, h=96, col="wine", sello_=None):
    """Aviso oficial clavado con una chincheta; ls = (texto, tamaño, color)."""
    c = capa(w + 4, h + 8); d = lapiz(c); d.rectangle((2, 6, w, h + 4), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 10, w - 4, h), outline=C[col], width=2); y = 18
    for s, t, q in ls: texto(c, w // 2 + 1, y, s, t, q, None, True); y += t + 5
    d = lapiz(c); [d.line((14, yy, w - 14 - yy % 19, yy), fill=C["grey"]) for yy in range(y + 3, h - 5, 7)]; d.ellipse((w // 2 - 4, 1, w // 2 + 5, 10), fill=C["red"], outline=C["ink"]); return c


@lru_cache(None)
def muelle13(h=30):
    """Muelle de colchón que lanza a los descartados."""
    c = capa(50, h + 6); d = lapiz(c); n = 5; [d.line((8 if k % 2 else 40, 4 + h * k / n, 40 if k % 2 else 8, 4 + h * (k + 1) / n), fill=C["ink"], width=5) for k in range(n)]; [d.line((8 if k % 2 else 40, 4 + h * k / n, 40 if k % 2 else 8, 4 + h * (k + 1) / n), fill=C["ice"], width=2) for k in range(n)]; d.rectangle((4, 0, 44, 6), fill=C["red"], outline=C["ink"]); return c


@lru_cache(None)
def ranura13():
    """Un buzón de dinero que pone DRAKE, 130x130."""
    c = capa(134, 134); d = lapiz(c); d.rounded_rectangle((2, 2, 130, 131), 8, fill=C["wine"], outline=C["ink"], width=3); texto(c, 67, 16, "DRAKE", 16, "gold", None, True); d = lapiz(c); d.rectangle((22, 50, 110, 62), fill=C["ink"], outline=C["gold"], width=2); d.rectangle((14, 76, 118, 122), outline=C["choco"], width=3); return c


@lru_cache(None)
def soloson13(e=5):
    """La sombra del pirata: la silueta de Hartzell vestido de Drake, para proyectar en la pared."""
    return silueta(hartzell(e), "ink")


@lru_cache(None)
def jardin13():
    """El jardín de Buckland: seto, rosales y la fachada detrás."""
    im = _buckland("dia", False).crop((96, 54, 288, 162)).resize((W, H), Image.NEAREST); d = lapiz(im); d.rectangle((0, 142, W, H), fill=C["mint"]); d.rectangle((0, 136, W, 150), fill=C["pine"], outline=C["ink"]); r = random.Random(4)
    for x in range(10, W, 46): d.ellipse((x - 22, 138, x + 26, 178), fill=C["green"], outline=C["ink"]); [d.ellipse((a, b, a + 6, b + 6), fill=C[r.choice(("red", "blush", "white", "gold"))], outline=C["wine"]) for a, b in ((x + r.randint(-16, 16), 144 + r.randrange(26)) for _ in range(8))]
    return im


@lru_cache(None)
def direccion13(ls=("CASA DE DRAKE", "BUCKLAND, DEVON")): c = capa(152, 74); d = lapiz(c); d.rectangle((70, 40, 80, 72), fill=C["brown"], outline=C["ink"]); d.rectangle((2, 2, 149, 46), fill=C["blue"], outline=C["ink"], width=2); d.rectangle((6, 6, 145, 42), outline=C["white"]); [texto(c, 76, 12 + 14 * k, l, 8, "white", None, True) for k, l in enumerate(ls)]; return c


@lru_cache(None)
def tierno13(ls, col="wine", w=112):
    """Cartel de pista: número grande arriba y dos renglones."""
    c = capa(w + 4, 112); d = lapiz(c); d.rectangle((2, 2, w, 108), fill=C["cream"], outline=C["ink"], width=3); d.rectangle((2, 2, w, 40), fill=C[col], outline=C["ink"], width=3); texto(c, w // 2 + 1, 10, ls[0], 24, "white", None, True); [texto(c, w // 2 + 1, 54 + 15 * k, l, 8, "ink", None, True) for k, l in enumerate(ls[1:])]; return c


@lru_cache(None)
def alfiler_tel(b=0):
    """El cabeza de alfiler, por fin tranquilo y al teléfono."""
    c = G2_(cabeza_alf(0, True), 1.6).copy(); d = lapiz(c); d.ellipse((24, 42, 42, 54), fill=C["skin"]); d.arc((22, 34, 44, 52), 20, 160, fill=C["wine"], width=3); d.rounded_rectangle((48, 18, 60, 56), 5, fill=C["white"], outline=C["ink"], width=2); d.line([(54, 56), (58, 70), (50, 82), (60, 96), (52, 110)], fill=C["ice"], width=2); return c


@lru_cache(None)
def percha13():
    """El sombrero colgado en su percha."""
    c = capa(150, 96); d = lapiz(c); d.rectangle((66, 2, 84, 10), fill=C["brown"], outline=C["ink"]); _stetson(d, 75, 58); return c


GENTE["esp16"] = _cab(NEGRO, NEGRA, "white", bigote=1, perilla=1)
ESP = lambda b=0, p=False, m=0, g="normal": _congola("esp16", b, p, m, g)
