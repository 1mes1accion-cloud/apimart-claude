"""Boston, 1920: Ponzi, su cola, el banco Hanover, el Supremo, Florida, el barco y el puente de Brooklyn (se apoya en valencia.py)."""
from valencia import *
from valencia import _mano, _ventana, _sotana, _delantal
from colorado import _cab, _f

OBR = lambda pelo, saco, **k: dict(pelo=pelo[0], pelo2=pelo[1], traje="obrero", saco=saco, **{"sombrero": None, **k})
_GO = lambda a, b, c: dict(sombrero="gorra", gorra=a, gorra2=b, gorra3=c)
_PL = lambda a, b, c: dict(sombrero="plato", gorra=a, gorra2=b, gorra3=c)
BLANCO = ("white", "ice", "white")
GENTE.update({
    "ponzis": _cab(NEGRO, ARENA, "navy"), "ponzij": OBR(NEGRO, PARDA, **_GO("tan", "brown", "sand")), "ponzim": OBR(NEGRO, GRISA, bigote=1), "ponzip": OBR(NEGRO, ("grey", "slate", "ice")), "ponziw": OBR(NEGRO, BLANCO), "ponzic0": OBR(NEGRO, BLANCO) | dict(sombrero="calvo"), "ponzic": OBR(NEGRO, BLANCO, bigote=1) | dict(sombrero="calvo"),
    "ponziv": _cab(GRIS, GRISA, "navy", sombrero="calvo"), "ponzia": _cab(NEGRO, NEGRA, "gold", sombrero="chistera"), "ponzib": OBR(NEGRO, ("cream", "sand", "white")),
    "tu11": OBR(CASTAÑO, ("blue", "navy", "sky"), **_GO("tan", "brown", "sand")), "tu11s": OBR(CASTAÑO, ("blue", "navy", "sky")), "cunado": _cab(ROJO, ("green", "pine", "mint"), "gold", bigote=1), "cunadoc": _cab(ROJO, ("green", "pine", "mint"), "gold", bigote=1, sombrero="canotier"),
    "agente11": _cab(CASTAÑO, GRANA, "gold", bigote=1, sombrero="bombin"), "hanov": _cab(GRIS, NEGRA, "wine", bigote=1, gafas=1, sombrero="calvo"), "benja0": _cab(RUBIO, GRISA, "sky"), "gross": _cab(ROJO, PARDA, "green"),
    "flor11": OBR(RUBIO, VERDE, bigote=1), "meca11": OBR(CASTAÑO, ("slate", "coal", "grey"), **_GO("blue", "navy", "sky")), "cura11": OBR(CANO, NEGRA, gafas=1), "insp11": _cab(NEGRO, PARDA, "red", bigote=1, **_f("brown", "choco", "tan")), "insp12": _cab(CASTAÑO, GRISA, "gold", **_f("slate", "coal", "grey")),
    "chofer": dict(pelo="choco", pelo2="brown", traje="militar", saco=("slate", "coal", "grey"), **_PL("slate", "coal", "grey")), "horan": OBR(ROJO, ("green", "pine", "mint"), **_GO("slate", "coal", "grey")), "fiscal11": _cab(CASTAÑO, NEGRA, "red", gafas=1),
    "correo11": _cab(CANO, AZUL, "gold", bigote=1, gafas=1, sombrero="calvo"), "miller0": OBR(GRIS, ("tan", "brown", "sand"), bigote=1), "mcm": _cab(CASTAÑO, ("sky", "blue", "ice"), "red", **_f("tan", "brown", "sand")), "mcms": _cab(CASTAÑO, ("sky", "blue", "ice"), "red"),
    "adivi": _cab(NEGRO, NEGRA, "white", tupe=1, perilla=1), "reg11": _cab(GRIS, ("ice", "grey", "white"), "navy", bigote=1, gafas=1), "cont0": _cab(CASTAÑO, ("ice", "grey", "white"), "wine", gafas=1), "cont1": _cab(GRIS, ("ice", "grey", "white"), "green", bigote=1, sombrero="calvo"),
    "abog11": _cab(CANO, PARDA, "gold", patillas=1), "fisc11": _cab(NEGRO, AZUL, "red", bigote=1), "juez0": dict(pelo="ice", pelo2="white", traje="toga", saco=NEGRA, sombrero=None, bigote=1), "juez1": dict(pelo="grey", pelo2="ice", traje="toga", saco=NEGRA, sombrero="calvo", gafas=1), "juez2": dict(pelo="choco", pelo2="brown", traje="toga", saco=NEGRA, sombrero=None, patillas=1),
    "gacet0": _cab(CASTAÑO, PARDA, "green", **_f("brown", "choco", "tan")), "gacet1": _cab(RUBIO, AZUL, "gold", **_f("navy", "ink", "blue")), "gacet2": _cab(NEGRO, VERDE, "red", gafas=1, **_f("green", "pine", "mint")), "radio0": OBR(NEGRO, BLANCO), "sheriff11": _cab(RUBIO, ARENA, "red", bigote=1, **_f("tan", "brown", "sand")),
    "emp0": _cab(GRIS, NEGRA, "gold", bigote=1), "emp1": _cab(CASTAÑO, AZUL, "red", patillas=1), "emp2": _cab(CANO, GRANA, "cream", gafas=1), "poli11": dict(pelo="orange", pelo2="gold", traje="militar", saco=AZUL, bigote=1, **_PL("navy", "ink", "blue")), "direc11": _cab(CANO, NEGRA, "wine", barba=1),
    "camar0": OBR(CASTAÑO, BLANCO, bigote=1), "hela11": OBR(ROJO, BLANCO, **_GO("white", "ice", "white")), "cuhoy": OBR(ROJO, ("mag", "dusk", "blush"), bigote=1), "parker": _cab(CASTAÑO, VERDE, "gold", bigote=1, sombrero="bombin"), "vecm0": OBR(NEGRO, GRISA, **_GO("slate", "coal", "grey")), "vecm1": _cab(CASTAÑO, PARDA, "red", sombrero="canotier"),
})
_FG = lambda s, l, p, h, t=None, c=None: (s, l, p, h, t, c)
FIGURAS.update({
    "ponzi": _FG("tan", "sand", "tan", "ink"), "ponzij": _FG("brown", "tan", "slate", "ink", "gorra", "tan"), "ponzic": _FG("white", "ice", "coal", "skin2"), "ponziv": _FG("slate", "grey", "coal", "grey", "fieltro", "slate"), "tu11": _FG("blue", "sky", "brown", "choco", "gorra", "tan"), "cunado": _FG("green", "mint", "pine", "orange", "bombin", "choco"),
    "v0": _FG("slate", "grey", "coal", "ink", "gorra", "brown"), "v1": _FG("navy", "blue", "coal", "choco", "bombin", "choco"), "v2": _FG("brown", "tan", "choco", "orange", "fieltro", "tan"), "v3": _FG("pine", "green", "brown", "ink", "gorra", "slate"), "v4": _FG("wine", "mag", "coal", "brown", "fieltro", "coal"), "v5": _FG("tan", "sand", "brown", "choco", "gorra", "green"),
    "horan": _FG("green", "mint", "brown", "orange", "gorra", "slate"), "meca11": _FG("slate", "grey", "slate", "choco", "gorra", "blue"), "benja": _FG("slate", "grey", "coal", "tan"), "gross": _FG("brown", "tan", "coal", "orange"), "insp11": _FG("brown", "tan", "coal", "ink", "fieltro", "brown"), "insp12": _FG("slate", "grey", "coal", "choco", "fieltro", "slate"),
    "poli11": _FG("navy", "blue", "ink", "orange", "plato", "navy"), "chofer": _FG("slate", "grey", "coal", "choco", "plato", "slate"), "camar0": _FG("white", "ice", "ink", "choco"), "juez0": _FG("coal", "slate", "ink", "ice"), "sheriff11": _FG("tan", "sand", "brown", "tan", "fieltro", "tan"), "radio0": _FG("white", "ice", "navy", "ink"), "parker": _FG("pine", "green", "coal", "choco", "bombin", "choco"),
    "hela11": _FG("white", "ice", "sky", "orange", "gorra", "white"), "fiscal11": _FG("coal", "slate", "ink", "choco"), "hanov": _FG("coal", "slate", "ink", "grey"), "flor11": _FG("pine", "green", "brown", "tan"), "mcm": _FG("sky", "ice", "blue", "choco", "fieltro", "tan"), "cont0": _FG("ice", "white", "coal", "choco"),
})
DAMAS.update({
    "rose0": dict(pelo=("choco", "brown"), saco=("sky", "blue", "ice"), adorno=None, cuello="encaje"), "meli0": dict(pelo=("ink", "slate"), saco=("green", "pine", "mint"), adorno=None, cuello="encaje"), "madrep": dict(pelo=("grey", "ice"), saco=("coal", "ink", "slate"), adorno="panuelo", cuello="chal"),
    "madreg": dict(pelo=("brown", "tan"), saco=("mag", "dusk", "blush"), adorno=None, cuello="encaje"), "vecina0": dict(pelo=("ink", "slate"), saco=("green", "pine", "mint"), adorno="panuelo", cuello="chal"), "vecina1": dict(pelo=("grey", "ice"), saco=("wine", "choco", "mag"), adorno=None, cuello="chal"),
})


# ============ PERSONAJES ============
def _flor(s, x=84, y=112):
    d = lapiz(s); d.line((x, y + 3, x + 2, y + 13), fill=C["green"], width=2); [d.ellipse((x + 4 * math.cos(a) - 3, y + 4 * math.sin(a) - 3, x + 4 * math.cos(a) + 3, y + 4 * math.sin(a) + 3), fill=C["red"]) for a in (0, 1.57, 3.14, 4.71)]; d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["gold"]); return s


@lru_cache(900)
def ponzi(boca=0.0, parpado=False, mira=0, gesto="normal", sombrero=True): return _flor(retrato("ponzi" if sombrero else "ponzis", boca, parpado, mira, gesto).copy())


PZ = lambda b=0, p=False, m=0, g="normal": ponzi(b, p, m, g)
PZS = lambda b=0, p=False, m=0, g="normal": ponzi(b, p, m, g, False)


def _visera(s, col="green", som="pine"):
    """Visera de oficinista."""
    s = s.copy(); d = lapiz(s); d.polygon([(33, 36), (87, 36), (96, 47), (60, 51), (24, 47)], fill=C[col], outline=C["ink"]); d.polygon([(66, 37), (87, 36), (96, 47), (70, 50)], fill=C[som]); d.rectangle((33, 31, 87, 36), fill=C["ink"]); return s


@lru_cache(400)
def benjamin(b=0, p=False, m=0, g="normal"): return _visera(retrato("benja0", b, p, m, g))


@lru_cache(300)
def contable(k, b=0, p=False, m=0, g="normal"): return _visera(retrato(f"cont{k}", b, p, m, g), *(("green", "pine"), ("blue", "navy"))[k])


CON = lambda k: lambda b, p, m, g: contable(k, b, p, m, g)


@lru_cache(300)
def cura(b=0, p=False, m=0, g="normal"): return _sotana(retrato("cura11", b, p, m, g), False)


@lru_cache(300)
def miller(b=0, p=False, m=0, g="normal"): return _delantal(retrato("miller0", b, p, m, g))


@lru_cache(300)
def radista(b=0, p=False, m=0, g="normal", cascos=False):
    s = retrato("radio0", b, p, m, g).copy(); d = lapiz(s); d.polygon([(34, 32), (30, 14), (90, 14), (86, 32)], fill=C["white"], outline=C["ink"]); d.ellipse((28, 6, 92, 22), fill=C["white"], outline=C["ink"]); d.rectangle((34, 27, 86, 33), fill=C["navy"])
    if cascos: d.arc((24, 4, 96, 100), 180, 360, fill=C["ink"], width=4); [d.rounded_rectangle((x, 50, x + 12, 72), 4, fill=C["ink"], outline=C["slate"]) for x in (22, 86)]
    return contorno(s)


RAD = lambda b=0, p=False, m=0, g="normal": radista(b, p, m, g)
RADC = lambda b=0, p=False, m=0, g="normal": radista(b, p, m, g, True)


def _campana(s, col, som, cinta):
    """Sombrero de campana, a la moda de 1920."""
    c = capa(132, 146); c.alpha_composite(s, (6, 6)); d = lapiz(c); d.pieslice((30, 6, 102, 92), 180, 360, fill=C[col], outline=C["ink"]); d.polygon([(28, 44), (104, 44), (112, 58), (90, 52), (66, 50), (42, 52), (20, 58)], fill=C[col], outline=C["ink"]); d.pieslice((66, 8, 100, 90), 270, 360, fill=C[som]); d.rectangle((31, 40, 101, 47), fill=C[cinta]); d.ellipse((34, 32, 48, 48), fill=C[cinta], outline=C["ink"]); return c


@lru_cache(300)
def rosa(b=0, p=False, m=0, g="normal"): return _campana(dama("rose0", b, p, m, g), "blue", "navy", "cream")


@lru_cache(300)
def meli(b=0, p=False, m=0, g="normal"): return contorno(dama("meli0", b, p, m, g))


@lru_cache(None)
def pzito(pose="pie", paso=0, izq=False, baston=True, sombrero=True):
    """Ponzi de cuerpo entero, más bajito que los demás, con canotier y bastón. 66x74."""
    s = figura("ponzi", pose, paso); c = capa(66, 74); s = s.resize((52, 66), Image.NEAREST); c.alpha_composite(s, (6, 8)); d = lapiz(c); y = 1 if pose == "anda" and paso % 2 else 0
    if sombrero: d.rectangle((25, 5 + y, 37, 15 + y), fill=C["sand"], outline=C["ink"]); d.rectangle((26, 11 + y, 36, 14 + y), fill=C["wine"]); d.line((20, 16 + y, 43, 16 + y), fill=C["ink"], width=3); d.line((21, 16 + y, 42, 16 + y), fill=C["sand"])
    d.rectangle((35, 38 + y, 37, 40 + y), fill=C["red"])
    if baston: a = (0, 3, 0, -3)[paso % 4] if pose == "anda" else 0; d.line((46, 48 + y, 50 + a, 72), fill=C["ink"], width=3); d.line((46, 48 + y, 50 + a, 71), fill=C["brown"]); d.ellipse((43, 44 + y, 49, 50 + y), fill=C["gold"], outline=C["ink"])
    return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def chica(col="wine", luz_="mag", capo="navy", pose="pie", paso=0, izq=False):
    """Mujer de 1920, con abrigo a media pierna y sombrero de campana. 56x74."""
    c = capa(56, 74); d = lapiz(c); y = 1 if pose == "anda" and paso % 2 else 0; a = (0, 4, 0, -4)[paso % 4] if pose == "anda" else 0
    for s in (-1, 1): x = 26 + s * 4 + s * a; d.line((26 + s * 3, 54, x, 68), fill=C["skin2"], width=4); d.rectangle((x - 2, 67, x + 5, 70), fill=C["ink"])
    d.polygon([(18, 27 + y), (34, 27 + y), (37, 60 + y), (14, 60 + y)], fill=C[col], outline=C["ink"]); d.line((19, 29 + y, 16, 58 + y), fill=C[luz_], width=2); d.line((27, 30 + y, 28, 58 + y), fill=C["ink"]); d.rectangle((17, 44 + y, 36, 46 + y), fill=C[luz_]); d.rectangle((21, 24 + y, 32, 29 + y), fill=C["cream"])
    d.rectangle((21, 10 + y, 34, 23 + y), fill=C["skin"]); d.rectangle((21, 21 + y, 34, 23 + y), fill=C["skin2"]); d.rectangle((20, 11 + y, 24, 22 + y), fill=C["choco"]); d.rectangle((31, 14 + y, 32, 16 + y), fill=C["ink"]); d.point((27, 15 + y), fill=C["ink"]); d.line((31, 19 + y, 33, 19 + y), fill=C["red"])
    d.pieslice((18, 2 + y, 37, 22 + y), 180, 360, fill=C[capo]); d.rectangle((16, 11 + y, 38, 13 + y), fill=C[capo]); d.rectangle((19, 9 + y, 36, 10 + y), fill=C[luz_])
    d.line((24, 32 + y, 28 + a // 2, 44 + y), fill=C[luz_], width=4); d.rectangle((27 + a // 2, 43 + y, 31 + a // 2, 47 + y), fill=C["skin"]); c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


_CHI = (("wine", "mag", "navy"), ("blue", "sky", "wine"), ("pine", "green", "brown"))


def vec(k, pose="pie", paso=0, izq=False):
    """Bostonianos de 1920, siempre los mismos para cada k."""
    k %= 9; return chica(*_CHI[k // 3], pose if pose == "anda" else "pie", paso, izq) if k % 3 == 1 else figura(f"v{k - (k + 1) // 3 if k < 9 else 0}", pose, paso, izq)


def fila(im, t, x, y, n, paso=22, dir_=-1, k0=0, izq=False, anda=False, bote=1.5):
    """Cola de n personas desde x hacia dir_."""
    for k in range(n - 1, -1, -1):
        xx = x + dir_ * paso * k
        if -60 < xx < im.width: s = vec(k + k0, "anda" if anda else "pie", int(t * 7) + k if anda else 0, izq); pega(im, s, xx, y - s.height + 4 - (0 if anda else bote * abs(math.sin(t * 5 + k * 1.7))))


def agente(k=0): return ("agente11", "gacet0", "gacet1", "gacet2")[k]


# ============ CALLES Y CASAS ============
def _bloque(d, x, y, w, h, a, b, v="ice", paso=18, y0=14):
    d.rectangle((x, y - h, x + w, y), fill=C[a], outline=C["ink"]); d.rectangle((x - 3, y - h - 5, x + w + 3, y - h + 1), fill=C[b], outline=C["ink"]); [d.rectangle((q, r, q + 9, r + 14), fill=C[v], outline=C["ink"]) for q in range(x + 8, x + w - 10, paso) for r in range(y - h + y0, y - 46, 24)]


@lru_cache(None)
def _calle11():
    """760 de ancho: el Ayuntamiento (x 20-240), el callejón (250-320), la calle School y el edificio Niles, con su puerta en x=600."""
    im = Image.new("RGBA", (760, H)); im.paste(cielo_dia().resize((760, H)), (0, 0)); pega(im, rascacielos(7, 760, 90, "sky", "ice", (24, 74)), 0, 52); d = lapiz(im)
    _bloque(d, 20, 176, 220, 140, "cream", "sand", "sky", 26, 34); d.polygon([(70, 36), (130, 10), (190, 36)], fill=C["cream"], outline=C["ink"]); d.pieslice((104, -14, 156, 34), 180, 360, fill=C["gold"], outline=C["ink"]) ; [(d.rectangle((x, 118, x + 9, 176), fill=C["white"], outline=C["ink"]), d.rectangle((x - 2, 112, x + 11, 118), fill=C["sand"], outline=C["ink"])) for x in range(60, 200, 26)]; texto(im, 130, 98, "AYUNTAMIENTO", 8, "ink", None, True)
    d = lapiz(im); _bloque(d, 258, 176, 70, 104, "wine", "mag", "peach"); _bloque(d, 334, 176, 108, 128, "brown", "tan", "ice"); _bloque(d, 448, 176, 74, 96, "slate", "grey", "ice"); _bloque(d, 530, 176, 150, 150, "tan", "sand", "ice", 21); _bloque(d, 688, 176, 90, 110, "brown", "tan", "ice")
    d.rectangle((566, 132, 646, 176), fill=C["cream"], outline=C["ink"]); d.rectangle((588, 140, 624, 176), fill=C["ink"]); texto(im, 606, 124, "NILES", 8, "ink", "cream", True); d = lapiz(im); [(d.rectangle((x, 140, x + 34, 170), fill=C["ice"], outline=C["ink"]), d.polygon([(x - 4, 140), (x + 38, 140), (x + 34, 130), (x, 130)], fill=C[c], outline=C["ink"])) for x, c in ((346, "red"), (396, "green"), (466, "gold"), (700, "blue"))]
    d.rectangle((0, 176, 760, H), fill=C["grey"]); d.rectangle((0, 176, 760, 186), fill=C["ice"]); d.line((0, 176, 760, 176), fill=C["ink"], width=2); d.line((0, 186, 760, 186), fill=C["slate"], width=2); [d.line((x, 204, x + 16, 204), fill=C["ice"], width=2) for x in range(0, 760, 34)]; return im


def calle11(cam=0): c = int(cl(cam, 0, 376)); return _calle11().crop((c, 0, c + W, H)).copy()


@lru_cache(None)
def _seccion11():
    """El edificio cortado por la mitad: acera, escalera, pasillo y la puerta 227."""
    im = cielo_dia().copy(); d = lapiz(im); d.rectangle((92, 14, 384, 194), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((92, 10, 384, 18), fill=C["sand"], outline=C["ink"]); d.rectangle((98, 22, 384, 104), fill=C["cream"]); d.rectangle((98, 108, 384, 190), fill=C["sand"]); d.rectangle((98, 102, 384, 109), fill=C["brown"], outline=C["ink"])
    d.polygon([(190, 102), (246, 102), (190, 109)], fill=C["cream"]); d.rectangle((92, 128, 100, 190), fill=C["ink"]); n = 9
    for k in range(n): x = 122 + k * 11; y = 190 - k * 9.6; d.rectangle((x, y - 9.6, 246, 190), fill=C["brown"]); d.line((x, y - 9.6, x + 11, y - 9.6), fill=C["gold"], width=2); d.line((x, y - 9.6, x, y), fill=C["ink"])
    d.line((118, 156, 218, 66), fill=C["choco"], width=3); d.rectangle((336, 42, 372, 102), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((341, 48, 367, 72), fill=C["ice"], outline=C["ink"]); texto(im, 354, 58, "227", 8, "ink", None, True); d = lapiz(im); d.ellipse((341, 78, 345, 82), fill=C["gold"]); [(d.line((x, 22, x, 30), fill=C["ink"]), d.polygon([(x - 7, 36), (x + 7, 36), (x + 3, 29), (x - 3, 29)], fill=C["green"], outline=C["ink"])) for x in (270, 318)]
    d.rectangle((262, 122, 372, 186), fill=C["tan"], outline=C["brown"], width=2); texto(im, 317, 150, "NILES", 8, "brown", None, True); d = lapiz(im); d.rectangle((0, 190, W, H), fill=C["grey"]); d.line((0, 190, W, 190), fill=C["ink"], width=2); return im


_CAMINO = [(-60, 190), (112, 190), (212, 104), (336, 104)]


def por_seccion(k):
    """Punto a k píxeles del principio de la cola: acera, escalera y pasillo."""
    for a, b in zip(_CAMINO, _CAMINO[1:]):
        L = math.dist(a, b)
        if k <= L: return a[0] + (b[0] - a[0]) * k / L, a[1] + (b[1] - a[1]) * k / L
        k -= L
    return _CAMINO[-1]


def seccion11(t, v=6, n=24, paso=18, anda=True):
    im = _seccion11().copy(); T = sum(math.dist(a, b) for a, b in zip(_CAMINO, _CAMINO[1:]))
    for k in range(n):
        q = T - ((k * paso - t * v) % (n * paso))
        if q < 0: continue
        x, y = por_seccion(q); s = vec(k * 4 + k // 3, "anda" if anda else "pie", int(t * 5) + k); s = s.resize((int(s.width * .78), int(s.height * .78)), Image.NEAREST); pega(im, s, x - s.width // 2, y - s.height + 4)
    d = lapiz(im); return im


@lru_cache(None)
def _oficina11(a="pine", b="green"):
    """La oficina de Ponzi: papel verde, ventana a la calle y archivadores."""
    im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im); [d.line((x, 0, x, 146), fill=C[b]) for x in range(6, W, 14)]; _ventana(im, 20, 18, 84, 66, _calle11().crop((330, 20, 470, 130)), "cream"); d = lapiz(im); d.rectangle((0, 146, W, H), fill=C["choco"]); d.rectangle((0, 140, W, 148), fill=C["brown"], outline=C["ink"])
    for x in (290, 334): d.rectangle((x, 64, x + 40, 146), fill=C["tan"], outline=C["ink"]); [(d.rectangle((x + 4, y, x + 36, y + 22), fill=C["sand"], outline=C["ink"]), d.rectangle((x + 15, y + 9, x + 25, y + 13), fill=C["gold"])) for y in (68, 94, 120)]
    return im


def oficina11(t, billetes=True):
    im = _oficina11().copy()
    if billetes: r = random.Random(3); [pega(im, gira(billete(), r.randrange(-40, 40)), x + r.randrange(-6, 24), y - 6 + r.randrange(-3, 3)) for x in (290, 334) for y in (70, 96, 122) for _ in range(5)]
    return im


@lru_cache(None)
def papelera11(n=3):
    """Papelera de alambre; n 0-3 la llena de billetes. 66x84."""
    c = capa(66, 90); r = random.Random(5); [pega(c, gira(billete(), r.randrange(-70, 70)), 33 + (r.random() - .5) * 44 * (1 - k / 40) - 12, 36 - k * n * .32 + r.randrange(-3, 5)) for k in range(26 * min(1, n))]; d = lapiz(c); d.polygon([(6, 40), (59, 40), (51, 87), (14, 87)], fill=C["coal"], outline=C["ink"]); [d.line((6 + k * 9, 42, 14 + k * 6.2, 86), fill=C["slate"]) for k in range(7)]; [d.line((6 + q, y, 59 - q, y), fill=C["slate"]) for q, y in ((2, 54), (4, 66), (6, 77))]; d.rectangle((3, 36, 62, 42), fill=C["grey"], outline=C["ink"]); return c


def mesa11(im, n=0, y=158, x0=-2, x1=W, col="brown", luz_="tan"):
    """Mesa de despacho; n montones de billetes encima."""
    d = lapiz(im); d.rectangle((x0, y, x1, H), fill=C[col], outline=C["ink"]); d.rectangle((x0 - 4, y - 5, x1 + 4, y + 2), fill=C[luz_], outline=C["ink"]); r = random.Random(8); [pega(im, fajo(r.choice((2, 3, 4, 5))), x0 + 8 + (x1 - x0 - 46) * k / max(1, n - 1), y - 26 + r.randrange(0, 6)) for k in range(n)]


@lru_cache(None)
def cocina11():
    """Fregadero de restaurante."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); [d.rectangle((x, y, x + 15, y + 15), outline=C["grey"]) for x in range(0, W, 16) for y in range(0, 140, 16)]; d.rectangle((0, 140, W, H), fill=C["slate"]); d.rectangle((150, 118, 384, 200), fill=C["white"], outline=C["ink"], width=2); d.rectangle((162, 126, 374, 146), fill=C["sky"], outline=C["ink"]); [d.ellipse((x, 118 + x % 7, x + 18, 136 + x % 7), fill=C["white"], outline=C["ice"]) for x in range(164, 356, 13)]; d.rectangle((260, 74, 268, 118), fill=C["grey"], outline=C["ink"]); d.rectangle((238, 70, 268, 78), fill=C["grey"], outline=C["ink"]); d.rectangle((238, 78, 244, 90), fill=C["grey"], outline=C["ink"]); return im


@lru_cache(None)
def plato11(k=1):
    c = capa(40, 14); d = lapiz(c); d.ellipse((1, 1, 38, 12), fill=C["white"], outline=C["ink"]); d.ellipse((9, 4, 30, 9), outline=C["sky"]); return c if k == 1 else amplia(c, k)


@lru_cache(None)
def _fruteria():
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["tan"]) for x in range(0, W, 18)]; [d.polygon([(x, 0), (x + 32, 0), (x + 32, 26), (x + 16, 34), (x, 26)], fill=C["red" if x // 32 % 2 else "white"], outline=C["ink"]) for x in range(0, W, 32)]; d.rectangle((0, 160, W, H), fill=C["brown"]); d.line((0, 160, W, 160), fill=C["ink"], width=2); return im


@lru_cache(None)
def cajafruta(k=0, llena=True):
    c = capa(86, 52); d = lapiz(c); r = random.Random(k); col = ("red", "orange", "green")[k % 3]
    if llena: [(d.ellipse((x, y, x + 12, y + 12), fill=C[col], outline=C["ink"]), d.point((x + 4, y + 3), fill=C["white"])) for y in (12, 6, 1) for x in range(4 + (12 - y), 70 - (12 - y), 11)]
    d.polygon([(2, 20), (83, 20), (77, 50), (8, 50)], fill=C["tan"], outline=C["ink"]); [d.line((4 + q, y, 81 - q, y), fill=C["brown"], width=2) for q, y in ((1, 30), (3, 40))]; return c


@lru_cache(None)
def banco11():
    """El patio del banco Hanover, con cuatro ventanillas de reja dorada."""
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); [d.rectangle((x, 20, x + 16, 160), fill=C["white"], outline=C["sand"]) for x in (0, 122, 244, 366)]; d.rectangle((0, 0, W, 20), fill=C["sand"], outline=C["ink"]); texto(im, 192, 8, "HANOVER TRUST", 8, "ink", None, True); d = lapiz(im); d.rectangle((0, 96, W, 172), fill=C["wine"], outline=C["ink"]); d.rectangle((0, 92, W, 100), fill=C["gold"], outline=C["ink"])
    for x in (30, 152, 274): d.rectangle((x, 34, x + 80, 94), fill=C["navy"], outline=C["gold"], width=3); [d.line((q, 36, q, 74), fill=C["gold"]) for q in range(x + 8, x + 80, 8)]; d.rectangle((x, 72, x + 80, 76), fill=C["gold"])
    d.rectangle((0, 172, W, H), fill=C["grey"]); [d.polygon([(x, 172), (x + 20, 172), (x + 6, H), (x - 18, H)], fill=C["ice"]) for x in range(-10, W + 30, 44)]; return im


@lru_cache(None)
def cuartito11():
    """La primera oficina: una mesa, una ventana y un perchero vacío."""
    im = Image.new("RGBA", (W, H), C["tan"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["sand"]) for x in range(8, W, 22)]; r = random.Random(2); [d.polygon([(x, y), (x + 10, y + 3), (x + 6, y + 12), (x - 4, y + 8)], fill=C["sand"]) for x, y in ((40, 100), (230, 30), (340, 90))]; _ventana(im, 270, 24, 80, 70, tejados(9, 90, 74, 0, "slate", "coal", "gold", alt=(20, 44)) if False else cielo("ocaso").crop((0, 60, 90, 140)), "cream"); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["brown"]); d.line((0, 150, W, 150), fill=C["ink"], width=2); d.line((40, 40, 40, 150), fill=C["choco"], width=4); [d.line((40, 48, 40 + q, 40), fill=C["choco"], width=3) for q in (-12, 12)]; return im


@lru_cache(None)
def casa_tu():
    """Tu cocina, de noche: mesa con hule y bombilla."""
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); [d.rectangle((x, 100, x + 15, 115), fill=C["mag" if (x // 16) % 2 else "dusk"]) for x in range(0, W, 16)]; _ventana(im, 28, 20, 66, 56, "navy", "sand"); d = lapiz(im); d.ellipse((66, 26, 82, 42), fill=C["cream"]); d.rectangle((290, 60, 372, 160), fill=C["coal"], outline=C["ink"], width=2); d.rectangle((300, 104, 362, 146), fill=C["ink"], outline=C["slate"]); [d.ellipse((x, 72, x + 10, 82), fill=C["grey"]) for x in (302, 322, 342)]; d.rectangle((318, 34, 344, 58), fill=C["red"], outline=C["ink"]); d.rectangle((0, 116, 288, H), fill=C["brown"]); d.rectangle((290, 160, W, H), fill=C["brown"]); d.line((192, 0, 192, 18), fill=C["ink"], width=2); im2 = im; pega(im2, bombilla(True).transpose(Image.FLIP_TOP_BOTTOM), 180, 16); return im2


def hule(im, y=160):
    d = lapiz(im); d.rectangle((0, y, W, H), fill=C["cream"], outline=C["ink"]); [d.rectangle((x, q, x + 11, q + 11), fill=C["red"]) for q in range(y + 2, H, 24) for x in range(0, W, 24)]; [d.rectangle((x + 12, q + 12, x + 23, q + 23), fill=C["red"]) for q in range(y + 2, H, 24) for x in range(0, W, 24)]; d.line((0, y, W, y), fill=C["ink"], width=2)


@lru_cache(None)
def lexington11():
    """La casa de doce habitaciones, con césped."""
    im = cielo_dia().copy(); d = lapiz(im); [d.ellipse((x, 90, x + 90, 180), fill=C["green"]) for x in range(-30, W, 60)]; d.rectangle((0, 164, W, H), fill=C["mint"]); [d.line((x, 168 + x % 40, x + 4, 164 + x % 40), fill=C["green"]) for x in range(0, W, 9)]
    d.rectangle((66, 66, 318, 170), fill=C["cream"], outline=C["ink"]); [d.line((67, y, 317, y), fill=C["sand"]) for y in range(74, 170, 7)]; d.polygon([(54, 66), (96, 24), (288, 24), (330, 66)], fill=C["slate"], outline=C["ink"]); [d.rectangle((x, 12, x + 16, 40), fill=C["wine"], outline=C["ink"]) for x in (108, 262)]
    [(d.rectangle((x, y, x + 20, y + 24), fill=C["sky"], outline=C["ink"]), d.line((x + 10, y, x + 10, y + 24), fill=C["white"]), d.line((x, y + 12, x + 20, y + 12), fill=C["white"]), d.rectangle((x - 6, y, x - 1, y + 24), fill=C["green"], outline=C["ink"]), d.rectangle((x + 21, y, x + 26, y + 24), fill=C["green"], outline=C["ink"])) for x in (80, 124, 242, 286) for y in (78, 124)]
    d.polygon([(150, 90), (192, 66), (234, 90)], fill=C["white"], outline=C["ink"]); [d.rectangle((x, 90, x + 8, 170), fill=C["white"], outline=C["ink"]) for x in (154, 222)]; d.rectangle((178, 122, 206, 170), fill=C["red"], outline=C["ink"]); d.ellipse((199, 146, 203, 150), fill=C["gold"]); d.rectangle((146, 168, 238, 176), fill=C["grey"], outline=C["ink"]); return im


@lru_cache(None)
def coche11(p=0, izq=False):
    """El cochazo a medida, 168x78; p gira las ruedas."""
    c = capa(168, 80); d = lapiz(c); d.polygon([(6, 40), (12, 12), (92, 12), (100, 38), (150, 40), (158, 48), (158, 62), (6, 62)], fill=C["navy"], outline=C["ink"]); d.rectangle((10, 8, 96, 13), fill=C["ink"]); [d.rectangle(q, fill=C["ice"], outline=C["ink"]) for q in ((18, 17, 46, 36), (52, 17, 88, 36))]; d.line((49, 14, 49, 60), fill=C["ink"]); d.line((8, 41, 156, 43), fill=C["gold"], width=2); [d.line((x, 47, x, 58), fill=C["blue"]) for x in range(108, 146, 6)]; d.ellipse((152, 36, 166, 50), fill=C["gold"], outline=C["ink"]); d.rectangle((2, 60, 164, 65), fill=C["ink"])
    for x in (32, 132): d.pieslice((x - 22, 40, x + 22, 84), 180, 360, fill=C["ink"]); d.ellipse((x - 16, 46, x + 16, 78), fill=C["coal"], outline=C["ink"]); d.ellipse((x - 11, 51, x + 11, 73), fill=C["cream"]); [d.line((x, 62, x + 11 * math.cos(a + p * .4), 62 + 11 * math.sin(a + p * .4)), fill=C["brown"], width=2) for a in (0, 1.05, 2.1, 3.14, 4.19, 5.24)]; d.ellipse((x - 3, 59, x + 3, 65), fill=C["gold"])
    return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def _correos11():
    """Correos de Nueva York: paredes de casilleros, bandera y un armario enorme."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [(d.rectangle((x, y, x + 13, y + 11), fill=C["coal"], outline=C["ink"]), (x * 7 + y) % 5 < 2 and d.rectangle((x + 3, y + 4, x + 10, y + 9), fill=C["cream"])) for x in range(4, 190, 15) for y in range(28, 130, 13)]; d.rectangle((0, 0, W, 22), fill=C["navy"], outline=C["ink"]); texto(im, 100, 8, "CORREOS DE NUEVA YORK", 8, "gold", centro=True); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["ink"], width=2); return im


@lru_cache(None)
def armario11(abre=0):
    """Armario de roble, 130x140; abierto, casi vacío."""
    c = capa(190, 142); d = lapiz(c); d.rectangle((32, 4, 158, 138), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((28, 1, 162, 9), fill=C["tan"], outline=C["ink"])
    if abre: d.rectangle((38, 12, 152, 132), fill=C["ink"]); [d.line((38, y, 152, y), fill=C["brown"], width=4) for y in (52, 92)]; d.polygon([(38, 12), (6, 22), (6, 140), (38, 132)], fill=C["tan"], outline=C["ink"]); d.polygon([(152, 12), (184, 22), (184, 140), (152, 132)], fill=C["tan"], outline=C["ink"]); [d.line(q, fill=C["grey"]) for q in ((40, 14, 62, 30), (40, 30, 56, 14), (40, 22, 60, 22), (46, 14, 40, 36))]
    else: [(d.rectangle((x, 14, x + 54, 130), fill=C["tan"], outline=C["ink"]), d.rectangle((x + 8, 24, x + 46, 70), outline=C["brown"], width=2), d.rectangle((x + 8, 78, x + 46, 122), outline=C["brown"], width=2)) for x in (39, 97)]; [d.ellipse((x, 70, x + 5, 76), fill=C["gold"], outline=C["ink"]) for x in (86, 99)]
    return c


@lru_cache(None)
def cajita27():
    c = capa(72, 40); d = lapiz(c); d.rectangle((2, 8, 69, 38), fill=C["sand"], outline=C["ink"]); d.rectangle((0, 3, 71, 11), fill=C["tan"], outline=C["ink"]); texto(c, 36, 20, "27.000", 8, "wine", None, True); return c


@lru_cache(None)
def callejon11():
    """El callejón Pi, con la vieja taberna donde pagaban."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [(d.line((0, y, W, y), fill=C["choco"]), [d.line((x + (y // 8 % 2) * 10, y, x + (y // 8 % 2) * 10, y + 8), fill=C["choco"]) for x in range(0, W, 20)]) for y in range(0, 170, 8)]; d.rectangle((0, 0, W, 14), fill=C["sky"]); d.rectangle((226, 56, 370, 170), fill=C["green"], outline=C["ink"], width=2); d.rectangle((236, 78, 296, 132), fill=C["gold"], outline=C["ink"], width=2); [d.line(q, fill=C["ink"]) for q in ((266, 78, 266, 132), (236, 104, 296, 104))]; d.rectangle((308, 84, 356, 170), fill=C["ink"], outline=C["pine"], width=3); d.rectangle((222, 48, 374, 72), fill=C["pine"], outline=C["gold"]); texto(im, 298, 57, "LA CAMPANA", 8, "gold", centro=True)
    d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["slate"]); [d.ellipse((x + (y % 3) * 8, y, x + 18 + (y % 3) * 8, y + 7), fill=C["grey"], outline=C["coal"]) for y in range(172, H, 8) for x in range(-20, W, 24)]; d.line((40, 20, 40, 60), fill=C["ink"], width=2); d.rectangle((32, 60, 48, 82), fill=C["gold"], outline=C["ink"], width=2); return im


@lru_cache(None)
def _cine11():
    """Sala de cine a oscuras; la pantalla va de (92, 16) a (292, 132)."""
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); [d.rectangle((x, 0, x + 40, 160), fill=C["wine" if x % 80 else "choco"]) for x in (0, 40, 304, 344)]; d.rectangle((84, 8, 300, 140), fill=C["gold"], outline=C["ink"]); d.rectangle((92, 16, 292, 132), fill=C["grey"]); return im


def cine11(t, dentro=None, filas=True):
    im = _cine11().copy(); v = Image.new("RGBA", (200, 116), C["ice"]); dentro and dentro(v); g = v.convert("L"); a = np.array(g).astype(float) / 255; by = np.tile(BAYER, (29, 50)); L = [C[q] for q in ("ink", "coal", "slate", "grey", "ice", "white")]; q = np.clip((a * 5 + by - .5).round(), 0, 5).astype(int); im.paste(Image.fromarray(np.array(L, dtype=np.uint8)[q][..., :3], "RGB"), (92, 16)); d = lapiz(im)
    [d.line((92 + (int(t * 11) * 37 + k * 71) % 200, 16, 92 + (int(t * 11) * 37 + k * 71) % 200, 131), fill=C["white"]) for k in range(1 + int(t * 7) % 2)]
    if filas: [(d.ellipse((x, y, x + 24, y + 28), fill=C["ink"]), d.ellipse((x - 12, y + 24, x + 36, y + 70), fill=C["ink"])) for y, x0 in ((146, 10), (166, -14)) for x in range(x0, W, 50) if not (y == 166 and 150 < x < 200)]; [d.line((0, y, W, y), fill=C["wine"]) for y in (H - 3,)]
    return im


@lru_cache(None)
def comedor11():
    """El salón del almuerzo de empresarios, con banderines."""
    im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im); [d.rectangle((x, 30, x + 44, 128), outline=C["blue"], width=2) for x in range(6, W, 54)]; [d.pieslice((x, -18, x + 64, 30), 0, 180, fill=C[c], outline=C["ink"]) for x, c in zip(range(0, W, 64), ("red", "white", "sky", "red", "white", "sky"))]; [(d.line((x, 0, x, 34), fill=C["gold"]), d.ellipse((x - 10, 34, x + 10, 50), fill=C["cream"], outline=C["gold"])) for x in (96, 288)]; return im


@lru_cache(None)
def hospital11(noche=True):
    """Habitación con una cama tapada por la cortina: no se ve a nadie."""
    im = Image.new("RGBA", (W, H), C["slate" if noche else "ice"]); d = lapiz(im); d.rectangle((0, 96, W, 160), fill=C["coal" if noche else "sky"]); d.line((0, 96, W, 96), fill=C["grey"], width=2); _ventana(im, 40, 20, 60, 60, "navy" if noche else "sky", "ice"); d = lapiz(im); noche and d.ellipse((72, 28, 86, 42), fill=C["cream"]); d.rectangle((0, 160, W, H), fill=C["navy" if noche else "grey"]); d.line((0, 160, W, 160), fill=C["ink"], width=2)
    d.line((226, 12, 384, 12), fill=C["grey"], width=3); [d.polygon([(x, 12), (x + 20, 12), (x + 22, 172 + k % 2 * 3), (x - 2, 172 + (k + 1) % 2 * 3)], fill=C["ice" if k % 2 else "white"]) for k, x in enumerate(range(230, 384, 19))]; return im


def catre11(im, x=130, y=150):
    d = lapiz(im); [d.line((q, y - 30, q, y + 36), fill=C["grey"], width=4) for q in (x, x + 120)]; d.line((x, y - 30, x, y), fill=C["white"], width=2); d.rectangle((x, y, x + 120, y + 14), fill=C["white"], outline=C["ink"]); d.rectangle((x, y + 14, x + 120, y + 20), fill=C["grey"], outline=C["ink"]); d.ellipse((x + 4, y - 12, x + 40, y + 6), fill=C["white"], outline=C["ink"])


@lru_cache(None)
def supremo11():
    """El Tribunal Supremo: cortinas rojas, columnas y estrado."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.polygon([(x, 0), (x + 14, 0), (x + 10, 150), (x + 2, 150)], fill=C["red"]) for x in range(60, 324, 22)]; d.rectangle((0, 0, W, 16), fill=C["cream"], outline=C["ink"]); [(d.rectangle((x, 16, x + 30, 160), fill=C["white"], outline=C["ink"]), [d.line((x + q, 18, x + q, 158), fill=C["ice"]) for q in (8, 15, 22)], d.rectangle((x - 5, 14, x + 35, 24), fill=C["sand"], outline=C["ink"])) for x in (8, 346)]; return im


def estrado11(im, y=126):
    d = lapiz(im); d.rectangle((44, y, 340, H), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((38, y - 6, 346, y + 3), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, y + 12, x + 62, y + 66), outline=C["choco"], width=2) for x in (56, 126, 196, 266)]


@lru_cache(None)
def _florida():
    im = degradado([(0, "sky"), (60, "ice"), (120, "cream")]).copy(); d = lapiz(im); [d.ellipse((x, 96, x + 70, 150), fill=C["green"]) for x in range(-20, W, 46)]; d.rectangle((0, 132, W, H), fill=C["pine"]); [d.line((x * 53 % W, 140 + x * 17 % 70, x * 53 % W + 26, 140 + x * 17 % 70), fill=C["green"], width=2) for x in range(40)]; [d.line((x * 61 % W, 138 + x * 11 % 74, x * 61 % W + 10, 138 + x * 11 % 74), fill=C["mint"]) for x in range(20)]
    [pega(im, palmera(h, "green", "mint", "brown", s), x, y) for x, y, h, s in ((-30, 20, 100, 1), (300, 6, 116, 2))]; d = lapiz(im); [(d.line((x, 150, x - 2, 120 - k % 3 * 6), fill=C["tan"], width=2), d.ellipse((x - 5, 108 - k % 3 * 6, x + 1, 124 - k % 3 * 6), fill=C["choco"])) for k, x in enumerate((70, 80, 92, 262, 274))]; return im


@lru_cache(None)
def cocodrilo(boca=0, izq=False):
    """Asoma ojos, lomo y morro; 120x44."""
    c = capa(122, 50); d = lapiz(c); a = 10 if boca else 0; d.polygon([(4, 34), (40, 22), (64, 18), (118, 32 - a), (118, 38 - a), (66, 36)], fill=C["green"], outline=C["ink"]); d.polygon([(4, 34), (66, 36), (116, 40), (112, 48), (8, 48)], fill=C["pine"], outline=C["ink"]); [d.polygon([(x, 40 - a * (x - 66) / 60), (x + 3, 44 - a * (x - 66) / 60), (x + 6, 40 - a * (x - 66) / 60)], fill=C["white"]) for x in range(72, 114, 9)]
    d.ellipse((50, 8, 68, 26), fill=C["green"], outline=C["ink"]); d.ellipse((55, 11, 65, 21), fill=C["gold"]); d.rectangle((59, 12, 61, 20), fill=C["ink"]); [d.polygon([(x, 26 - x // 10), (x + 4, 18 - x // 10), (x + 8, 25 - x // 10)], fill=C["pine"]) for x in (10, 20, 30, 40)]; d.ellipse((110, 28 - a, 115, 32 - a), fill=C["ink"]); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def _radio11():
    """La cabina de radio del barco: aparatos, diales y un ojo de buey."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["coal"]) for y in range(24, 150, 24)]; [d.ellipse((x, y, x + 3, y + 3), fill=C["ink"]) for x in range(10, W, 24) for y in range(4, 150, 24)]; d.rectangle((196, 46, 372, 150), fill=C["choco"], outline=C["ink"], width=2); [(d.ellipse((x, 58, x + 34, 92), fill=C["cream"], outline=C["gold"], width=2), d.arc((x + 6, 66, x + 28, 88), 200, 340, fill=C["ink"])) for x in (206, 250, 294)]; [(d.ellipse((x, 106, x + 20, 126), fill=C["ink"], outline=C["gold"])) for x in (208, 238, 268)]; [d.rectangle((x, 100, x + 10, 132), fill=C["gold"], outline=C["ink"]) for x in (306, 322, 338, 354)]; d.rectangle((0, 156, W, H), fill=C["brown"]); d.rectangle((0, 150, W, 158), fill=C["tan"], outline=C["ink"]); return im


def radio11(t):
    im = _radio11().copy(); d = lapiz(im); [(d.line((x + 17, 82, x + 17 + 13 * math.cos(-2.4 + .9 * math.sin(t * (3 + k)) + .8), 82 + 13 * math.sin(-2.4 + .9 * math.sin(t * (3 + k)) + .8)), fill=C["red"], width=2)) for k, x in enumerate((206, 250, 294))]; [d.ellipse((x + 2, 90, x + 7, 95), fill=C["red" if int(t * 5 + k) % 3 == 0 else "wine"]) for k, x in enumerate((310, 326, 342))]; return im


@lru_cache(None)
def _nola():
    """Los muelles de Nueva Orleans, con balcones de hierro."""
    im = degradado([(0, "sky"), (70, "ice"), (130, "peach")]).copy(); d = lapiz(im)
    for k, (x, c1, c2) in enumerate(((0, "peach", "orange"), (92, "mint", "green"), (184, "cream", "sand"), (276, "blush", "mag"))):
        d.rectangle((x, 44, x + 92, 170), fill=C[c1], outline=C["ink"]); d.rectangle((x - 2, 38, x + 94, 46), fill=C[c2], outline=C["ink"]); [d.rectangle((q, y, q + 14, y + 32), fill=C["pine"], outline=C["ink"]) for q in (x + 10, x + 39, x + 68) for y in (56, 116)]; d.rectangle((x, 100, x + 92, 104), fill=C["ink"]); d.line((x, 84, x + 92, 84), fill=C["ink"], width=2); [(d.line((q, 84, q, 100), fill=C["ink"]), d.arc((q, 86, q + 8, 98), 0, 360, fill=C["ink"])) for q in range(x, x + 90, 9)]
    d.rectangle((0, 168, W, H), fill=C["tan"]); [d.line((x, 168, x - 14, H), fill=C["brown"]) for x in range(0, W + 30, 26)]; d.line((0, 168, W, 168), fill=C["ink"], width=2); return im


@lru_cache(None)
def _puente11(tipo="alba"):
    """El paseo del puente de Brooklyn al amanecer, en perspectiva."""
    im = (degradado([(0, "blue"), (50, "sky"), (100, "peach"), (140, "cream")]) if tipo == "alba" else degradado([(0, "sky"), (90, "ice"), (140, "cream")])).copy(); pega(im, rascacielos(12, W, 70, "sky", "peach", (14, 54)), 0, 76); d = lapiz(im); d.rectangle((0, 142, W, 160), fill=C["blue"]); [d.line((x * 29 % W, 144 + x % 14, x * 29 % W + 14, 144 + x % 14), fill=C["sky"]) for x in range(40)]
    d.polygon([(168, 132), (216, 132), (420, H), (-36, H)], fill=C["tan"], outline=C["ink"]); [d.line((192 + (q - 192) * .12, 132, q, H), fill=C["brown"]) for q in range(-20, 420, 30)]
    d.polygon([(128, 146), (128, 26), (256, 26), (256, 146), (230, 146), (230, 84), (214, 58), (198, 84), (198, 146), (186, 146), (186, 84), (170, 58), (154, 84), (154, 146)], fill=C["brown"], outline=C["ink"]); d.rectangle((120, 18, 264, 30), fill=C["tan"], outline=C["ink"]); [d.line((x, y, x + 8, y), fill=C["choco"]) for x, y in ((k * 37 % 120 + 130, k * 23 % 26 + 34) for k in range(14))]; [d.line((132, y, 150, y), fill=C["choco"]) for y in range(64, 146, 12)]; [d.line((234, y, 252, y), fill=C["choco"]) for y in range(64, 146, 12)]
    for s in (-1, 1):
        P = [(192 + s * (60 + 150 * (k / 12)), 24 + 150 * (k / 12) ** .55 * .95 if False else 22 + 120 * (1 - (1 - k / 12) ** 2)) for k in range(13)]; d.line(P, fill=C["choco"], width=4); [d.line((x, y, x + s * 10, 150 + (abs(x - 192) - 60) * .34), fill=C["slate"]) for x, y in P[1:]]; [d.line((192 + s * 54, 24, 192 + s * q, 156 + (q - 60) * .3), fill=C["slate"]) for q in range(80, 230, 24)]
        d.line((192 + s * 26, 128, 192 + s * 232, 176), fill=C["choco"], width=4); [d.line((192 + s * q, 128 + (q - 26) * .233, 192 + s * q * 1.02, 140 + (q - 26) * .36), fill=C["choco"], width=2) for q in range(40, 230, 18)]
    return im


def puente11(t, tipo="alba"): im = _puente11(tipo).copy(); pajaros(im, t, "white"); return im


@lru_cache(None)
def barrera11(ang=0, largo=190):
    """Barrera a rayas; ang la levanta."""
    c = capa(largo + 20, 24); d = lapiz(c); d.rectangle((1, 7, largo, 17), fill=C["white"], outline=C["ink"]); [d.polygon([(x, 8), (x + 12, 8), (x + 6, 16), (x - 6, 16)], fill=C["red"]) for x in range(8, largo - 10, 24)]; return gira(c, ang) if ang else c


# ============ PAPELES ============
@lru_cache(None)
def cupon11(k=1, w=124, h=76):
    """Cupón de respuesta inventado: globo, cifra y matasellos."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["mint"]); d.rectangle((4, 4, w - 3, h - 3), outline=C["green"], width=2); texto(c, w // 2, 10, "CUPÓN", 8, "pine", None, True); texto(c, w // 2, 21, "DE RESPUESTA", 8, "pine", None, True); d.ellipse((12, 34, 44, 66), fill=C["sky"], outline=C["pine"], width=2); [d.arc((q, 34, 56 - q, 66), 0, 360, fill=C["pine"]) for q in (18, 24)]; d.line((12, 50, 44, 50), fill=C["pine"]); d.rectangle((54, 36, w - 10, 54), fill=C["cream"], outline=C["pine"]); texto(c, (44 + w) // 2 + 1, 41, "30 CTS", 8, "wine", None, True); d.arc((84, 57, 116, 89), 180, 350, fill=C["red"], width=2); d.arc((88, 61, 112, 85), 180, 350, fill=C["red"]); d.line((56, 62, 78, 62), fill=C["green"]); c = contorno(c); return c if k == 1 else amplia(c, k)


@lru_cache(None)
def cuponcito(w=26, h=16): c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["mint"], outline=C["pine"]); d.ellipse((4, 4, 12, h - 3), fill=C["sky"], outline=C["pine"]); d.line((15, 6, w - 3, 6), fill=C["pine"]); d.line((15, 10, w - 5, 10), fill=C["pine"]); return c


@lru_cache(None)
def sello5(k=1):
    """Sello de cinco centavos."""
    c = capa(38, 46); d = lapiz(c); d.rectangle((2, 2, 35, 43), fill=C["white"]); [d.ellipse((x, y, x + 2, y + 2), fill=(0, 0, 0, 0)) for x in range(2, 36, 5) for y in (1, 42)]; d.rectangle((6, 6, 31, 39), fill=C["blue"]); d.ellipse((11, 9, 26, 27), fill=C["ice"]); d.rectangle((16, 13, 21, 19), fill=C["blue"]); d.pieslice((12, 19, 25, 32), 180, 360, fill=C["blue"]); d.rectangle((6, 28, 31, 39), fill=C["navy"]); texto(c, 19, 30, "5c", 8, "white", None, True); return c if k == 1 else amplia(c, k)


@lru_cache(None)
def pagare11(w=186, h=104, pone="100 $", cobra="150 $"):
    """El pagaré de Ponzi."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((4, 4, w - 3, h - 3), outline=C["orange"], width=3); texto(c, w // 2, 13, "SECURITIES", 8, "ink", None, True); texto(c, w // 2, 24, "EXCHANGE CO.", 8, "ink", None, True); texto(c, 14, 44, "RECIBÍ", 8, "slate", None); texto(c, w - 12 - ancho(pone), 44, pone, 8, "ink", None); texto(c, 14, 58, "PAGARÉ", 8, "slate", None); texto(c, w - 12 - ancho(cobra), 58, cobra, 8, "wine", None); texto(c, 14, 72, "EN 90 DÍAS", 8, "slate", None); _mano(d, w - 84, 88, 66, "navy", 9); d.line((w - 86, 94, w - 14, 94), fill=C["grey"]); return contorno(c)


@lru_cache(None)
def pagarito(w=34, h=22): c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"], outline=C["ink"]); d.rectangle((3, 3, w - 2, h - 2), outline=C["orange"]); [d.line((7, y, w - 8, y), fill=C["slate"]) for y in (8, 12)]; d.line((w - 16, 17, w - 7, 16), fill=C["navy"]); return c


@lru_cache(None)
def dolar11(k=1, v="100"):
    c = capa(66, 34); d = lapiz(c); d.rectangle((1, 1, 64, 32), fill=C["mint"], outline=C["ink"]); d.rectangle((4, 4, 61, 29), outline=C["green"]); d.ellipse((22, 6, 43, 27), fill=C["cream"], outline=C["green"]); texto(c, 33, 13, "$", 8, "pine", None, True); d = lapiz(c); d.rectangle((7, 7, 17, 12), fill=C["green"]); d.rectangle((48, 21, 58, 26), fill=C["green"]); return c if k == 1 else amplia(c, k)


def post11(ls, w=210, h=152, foto=None, fecha="24 DE JULIO", col="ink"):
    """Portada de periódico dibujada por nosotros, con titulares ls = (texto, tamaño, color)."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); texto(c, w // 2, 7, "BOSTON POST", 8, col, None, True); d.line((8, 18, w - 7, 18), fill=C["ink"]); texto(c, w // 2, 21, fecha, 8, "slate", None, True); d.rectangle((8, 32, w - 7, 33), fill=C["ink"]); y = 40
    for s, t, q in ls: y += 3 if t > 8 and tilde(s) else 0; texto(c, w // 2, y, s, t, q, None, True); y += t + 4
    x = 10
    if foto is not None: f = foto; d.rectangle((9, y + 2, 12 + f.width, y + 5 + f.height), outline=C["ink"]); c.alpha_composite(f.convert("RGBA").crop((0, 0, f.width, max(1, min(f.height, h - y - 6)))), (11, y + 4)); x = 20 + f.width
    [d.line((x, yy, w - 10 - (yy * 7) % 24, yy), fill=C["grey"]) for yy in range(y + 6, h - 6, 5)]; return contorno(c)


def reduce11(sp, w, h, fondo="ice"): v = Image.new("RGBA", (w, h), C[fondo]); s = sp.resize((int(sp.width * h / 124), int(sp.height * h / 124)), Image.NEAREST); v.alpha_composite(s.crop((max(0, (s.width - w) // 2), 0, max(0, (s.width - w) // 2) + w, h)), (0, 2) if False else (0, 0)); return v


@lru_cache(None)
def fichado(bigote_=True, w=132, h=104):
    """La ficha de Montreal: de frente y girado, con la escala detrás. Dibujada, no es la foto real."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"], outline=C["ink"])
    for x, m in ((6, 0), (70, -1)): v = Image.new("RGBA", (58, 72), C["grey"]); dd = lapiz(v); [dd.line((0, y, 58, y), fill=C["slate"]) for y in range(8, 72, 10)]; s = retrato("ponzim" if bigote_ else "ponzip", 0, False, m, "firme"); s = s.resize((74, 86), Image.NEAREST); v.alpha_composite(s.crop((8 - m * 6, 4, 66 - m * 6, 76)), (0, 0)); g = np.array(v.convert("L")).astype(float) / 255; by = np.tile(BAYER, (18, 15))[:72, :58]; L = np.array([C[q][:3] for q in ("ink", "choco", "brown", "tan", "sand", "cream")], np.uint8); c.paste(Image.fromarray(L[np.clip((g * 5.6 + by - .6).round(), 0, 5).astype(int)], "RGB"), (x, 6)); d.rectangle((x - 1, 5, x + 58, 78), outline=C["ink"])
    texto(c, w // 2, 84, "MONTREAL 1908", 8, "ink", None, True); texto(c, w // 2, 94, "N.º 5247" if False else "FALSIFICADOR", 8, "wine", None, True); return contorno(c)


# ============ OBJETOS ============
@lru_cache(None)
def carro11(cosas=0):
    """Carrito enorme de alambre, 180x120. La compra se dibuja antes."""
    c = capa(190, 120); d = lapiz(c); d.polygon([(30, 14), (184, 14), (168, 82), (46, 82)], outline=C["ink"], width=4); [d.line((30 + k * 14, 14, 46 + k * 11.2, 82), fill=C["grey"], width=2) for k in range(1, 11)]; [d.line((30 + q, y, 184 - q, y), fill=C["grey"], width=2) for q, y in ((5, 32), (9, 50), (13, 68))]; d.line([(30, 14), (12, 4), (2, 6)], fill=C["ink"], width=5); d.line((46, 82, 40, 100), fill=C["ink"], width=4); d.line((40, 100, 172, 100), fill=C["ink"], width=4); [(d.ellipse((x - 8, 100, x + 8, 116), fill=C["ink"]), d.ellipse((x - 3, 105, x + 3, 111), fill=C["grey"])) for x in (52, 160)]; return c


@lru_cache(None)
def casita11(k=1): s = lexington11().crop((50, 10, 334, 178)).resize((90, 54), Image.NEAREST); c = capa(94, 58); c.paste(s.convert("RGB"), (2, 2)); d = lapiz(c); d.rectangle((1, 1, 92, 56), outline=C["ink"]); return c


@lru_cache(None)
def casam(w=86):
    """La casa recortada, para meterla en el carrito. 86x70."""
    c = capa(88, 72); d = lapiz(c); d.rectangle((8, 30, 79, 70), fill=C["cream"], outline=C["ink"]); d.polygon([(2, 30), (18, 8), (70, 8), (86, 30)], fill=C["slate"], outline=C["ink"]); [d.rectangle((x, y, x + 9, y + 10), fill=C["sky"], outline=C["ink"]) for x in (14, 28, 52, 66) for y in (35, 52)]; d.rectangle((39, 48, 49, 70), fill=C["red"], outline=C["ink"]); d.rectangle((20, 1, 27, 14), fill=C["wine"], outline=C["ink"]); return c


@lru_cache(None)
def baston11(k=1): c = capa(16, 96); d = lapiz(c); d.rectangle((6, 14, 9, 94), fill=C["brown"], outline=C["ink"]); d.ellipse((1, 1, 14, 16), fill=C["gold"], outline=C["ink"]); d.rectangle((5, 14, 10, 20), fill=C["gold"], outline=C["ink"]); return c


@lru_cache(None)
def maca11():
    """La máquina de macarrones, 150x110."""
    c = capa(152, 112); d = lapiz(c); d.polygon([(44, 2), (106, 2), (92, 26), (58, 26)], fill=C["grey"], outline=C["ink"]); d.rectangle((24, 26, 126, 76), fill=C["red"], outline=C["ink"], width=2); d.rectangle((34, 36, 116, 52), fill=C["cream"], outline=C["ink"]); texto(c, 75, 41, "PASTA", 8, "ink", None, True); d = lapiz(c); d.rectangle((40, 76, 110, 86), fill=C["slate"], outline=C["ink"]); [d.rectangle((x, 86, x + 5, 91), fill=C["ink"]) for x in range(46, 104, 11)]; d.ellipse((116, 40, 148, 72), fill=C["gold"], outline=C["ink"]); d.ellipse((128, 52, 136, 60), fill=C["ink"]); [d.rectangle((x, 76, x + 8, 110), fill=C["coal"], outline=C["ink"]) for x in (28, 114)]; return c


@lru_cache(None)
def grifo11():
    """Grifo gigante, 120x90; la boca queda en (24, 70)."""
    c = capa(130, 96); d = lapiz(c); d.rectangle((28, 30, 128, 52), fill=C["gold"], outline=C["ink"], width=2); d.polygon([(28, 30), (12, 44), (12, 70), (36, 70), (36, 52)], fill=C["gold"], outline=C["ink"]); d.line((34, 35, 124, 35), fill=C["cream"], width=2); d.rectangle((62, 14, 74, 30), fill=C["sand"], outline=C["ink"]); d.rectangle((8, 70, 40, 76), fill=C["sand"], outline=C["ink"]); return c


@lru_cache(None)
def volante11(a=0): c = capa(64, 26); d = lapiz(c); k = abs(math.cos(math.radians(a))); w = 8 + 22 * k; d.rounded_rectangle((32 - w, 6, 32 + w, 18), 5, fill=C["red"], outline=C["ink"], width=2); d.rectangle((28, 16, 36, 24), fill=C["sand"], outline=C["ink"]); return c


@lru_cache(None)
def agujero11(w=70, s="-60 $"):
    """Un agujero con sombrero."""
    c = capa(w + 20, w + 26); d = lapiz(c); y = 34; d.ellipse((10, y, w + 8, y + w * .72), fill=C["ink"], outline=C["mag"], width=2); d.arc((16, y + 5, w + 2, y + w * .72 - 4), 0, 180, fill=C["dusk"], width=3); m = w // 2 + 9; d.pieslice((m - 22, 6, m + 22, 58), 180, 360, fill=C["choco"], outline=C["ink"]); d.rectangle((m - 22, 27, m + 22, 32), fill=C["wine"]); d.ellipse((m - 34, 28, m + 34, 40), fill=C["choco"], outline=C["ink"]); s and texto(c, m, y + 18, s, 8, "red", None, True); return c


@lru_cache(None)
def cremallera(k=1.0, w=36):
    c = capa(w + 6, 14); d = lapiz(c); q = int(w * k); d.line((2, 7, w, 7), fill=C["wine"], width=2); [d.line((x, 4 if (x // 3) % 2 else 6, x, 8 if (x // 3) % 2 else 10), fill=C["grey"]) for x in range(2, q, 3)]; d.rectangle((q, 3, q + 5, 11), fill=C["gold"], outline=C["ink"]); return c


@lru_cache(None)
def bocata11():
    c = capa(54, 34); d = lapiz(c); d.polygon([(3, 14), (27, 3), (50, 14), (27, 20)], fill=C["cream"], outline=C["ink"]); d.polygon([(3, 14), (27, 20), (27, 32), (3, 25)], fill=C["sand"], outline=C["ink"]); d.polygon([(27, 20), (50, 14), (50, 25), (27, 32)], fill=C["tan"], outline=C["ink"]); d.line([(4, 19), (27, 25), (49, 19)], fill=C["green"], width=3); d.line([(4, 21), (27, 28), (49, 21)], fill=C["red"], width=2); return c


@lru_cache(None)
def bandeja11(n=3):
    c = capa(96, 50); [pega(c, bocata11().resize((40, 25), Image.NEAREST), 6 + k * 26, 12 - (k % 2) * 6) for k in range(n)]; d = lapiz(c); d.ellipse((2, 32, 93, 44), fill=C["grey"], outline=C["ink"]); d.line((16, 37, 76, 37), fill=C["white"]); return c


@lru_cache(None)
def fichero11(n=5):
    """Cajón de fichas, 96x60."""
    c = capa(98, 72); d = lapiz(c); [(d.polygon([(8 + k * 3, 30 - k * 5), (78 + k * 3, 30 - k * 5), (78 + k * 3, 50), (8 + k * 3, 50)], fill=C["cream" if k % 2 else "white"], outline=C["ink"])) for k in range(n - 1, -1, -1)]; d.rectangle((2, 34, 86, 70), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((30, 44, 58, 56), fill=C["cream"], outline=C["ink"]); d.ellipse((40, 60, 48, 66), fill=C["gold"]); return c


@lru_cache(None)
def polilla(a=0): c = capa(30, 24); d = lapiz(c); q = 9 if a else 5; [d.polygon([(15, 10), (15 + s * 13, 11 - q), (15 + s * 11, 14 + q // 2)], fill=C["sand"], outline=C["brown"]) for s in (-1, 1)]; d.ellipse((13, 7, 17, 19), fill=C["brown"]); return c


@lru_cache(None)
def peine11(): c = capa(50, 22); d = lapiz(c); d.rectangle((1, 1, 48, 9), fill=C["choco"], outline=C["ink"]); [d.line((x, 9, x, 20), fill=C["choco"], width=2) for x in range(4, 47, 4)]; return c


@lru_cache(None)
def catalejo11(k=1): c = capa(110, 40); d = lapiz(c); [d.rectangle(q, fill=C[z], outline=C["ink"]) for q, z in (((2, 6, 44, 34), "gold"), ((44, 10, 76, 30), "brown"), ((76, 13, 106, 27), "tan"))]; return c


@lru_cache(None)
def tierra(k=0, r=40, llena=0.0):
    """Planeta visto desde el espacio; llena 0-1 lo cubre de gente (puntitos con sombrero)."""
    c = capa(2 * r + 24, 2 * r + 24); d = lapiz(c); o = r + 12; g = globot(k % 11, 1).resize((2 * r, 2 * r), Image.NEAREST); pega(c, g, 12, 12); rr = random.Random(4); n = int(220 * llena)
    for _ in range(n): a = rr.random() * 6.283; q = r * math.sqrt(rr.random()); x, y = o + q * math.cos(a), o + q * math.sin(a); d.rectangle((x - 1, y - 1, x + 1, y + 2), fill=C[rr.choice(("wine", "navy", "brown", "pine"))]); d.line((x - 2, y - 2, x + 2, y - 2), fill=C["ink"])
    return c


@lru_cache(None)
def mudanza11():
    c = capa(74, 74); d = lapiz(c); d.rounded_rectangle((6, 8, 67, 46), 8, fill=C["mag"], outline=C["ink"]); d.rectangle((2, 34, 71, 58), fill=C["mag"], outline=C["ink"]); [d.rectangle((x, 58, x + 7, 70), fill=C["brown"], outline=C["ink"]) for x in (8, 58)]; return c


@lru_cache(None)
def studebaker(p=0, izq=False): return cambia(coche11(p, izq), {"navy": "green", "blue": "mint"})


@lru_cache(None)
def medalla11(): c = capa(48, 66); d = lapiz(c); d.polygon([(10, 1), (38, 1), (30, 26), (18, 26)], fill=C["blue"], outline=C["ink"]); d.polygon([(20, 1), (28, 1), (26, 26), (22, 26)], fill=C["white"]); d.ellipse((6, 22, 42, 60), fill=C["gold"], outline=C["ink"], width=2); d.ellipse((12, 28, 36, 54), outline=C["sand"], width=2); texto(c, 24, 37, "1.º", 8, "wine", None, True); return c


@lru_cache(None)
def cama_rio(noche=False):
    """La sala de caridad, con la ventana al Pan de Azúcar."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); d.rectangle((0, 110, W, 164), fill=C["mint"]); v = playa(2.0, "ocaso").crop((70, 20, 330, 170)); _ventana(im, 128, 14, 170, 88, v, "white"); d = lapiz(im); d.rectangle((0, 164, W, H), fill=C["sand"]); d.line((0, 164, W, 164), fill=C["ink"], width=2); return im


@lru_cache(None)
def planeta(k=0, r=60, llena=0.0):
    """La Tierra desde el espacio; k la gira y llena 0-1 la cubre de gente con sombrero."""
    c = capa(2 * r + 16, 2 * r + 16); d = lapiz(c); o = r + 8; d.ellipse((o - r, o - r, o + r, o + r), fill=C["blue"]); M_ = Image.new("L", c.size, 0); lapiz(M_).ellipse((o - r, o - r, o + r, o + r), fill=255); t = capa(*c.size); dt = lapiz(t); rr = random.Random(2)
    for j in range(12): x = (rr.randrange(0, 6 * r) + k * 6) % (6 * r) - 2 * r; y = rr.randrange(-r, r); [dt.ellipse((o + x + rr.randrange(-14, 14) - w, o + y + rr.randrange(-10, 10) - w * .6, o + x + w, o + y + w * .6), fill=C["green"]) for w in (r // 4, r // 5, r // 6)]
    a = np.array(t); a[np.array(M_) == 0] = 0; c.alpha_composite(Image.fromarray(a)); d = lapiz(c); d.arc((o - r + 5, o - r + 5, o + r - 5, o + r - 5), 190, 260, fill=C["ice"], width=2); d.ellipse((o - r, o - r, o + r, o + r), outline=C["sky"], width=2); rr = random.Random(4); G = [(rr.random(), rr.random(), rr.choice(("wine", "navy", "brown", "pine", "mag"))) for _ in range(1500)]
    for a_, q_, col in sorted(G[:int(1500 * llena)], key=lambda g: math.sin(g[0] * 6.283) * math.sqrt(g[1])): x, y = o + (r - 2) * math.sqrt(q_) * math.cos(a_ * 6.283), o + (r - 2) * math.sqrt(q_) * math.sin(a_ * 6.283); d.rectangle((x - 1, y, x + 1, y + 3), fill=C[col]); d.rectangle((x - 1, y - 2, x + 1, y - 1), fill=C["skin"]); d.line((x - 2, y - 3, x + 2, y - 3), fill=C["ink"])
    return c


@lru_cache(None)
def espacio(): im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); r = random.Random(6); [d.point((r.randrange(W), r.randrange(H)), fill=C[r.choice(("white", "ice", "slate"))]) for _ in range(170)]; return im


@lru_cache(None)
def puerta_banco(abre=0.0, rot="227"):
    """Marco de puerta de despacho con hueco, 84x130."""
    c = capa(128, 134); d = lapiz(c); d.rectangle((30, 2, 100, 132), fill=C["choco"], outline=C["ink"], width=2); d.rectangle((36, 8, 94, 132), fill=C["ink"]); w = int(58 * (1 - abre)); d.polygon([(36, 8), (36 + w, 8 + (4 if abre else 0)), (36 + w, 132), (36, 132)], fill=C["brown"], outline=C["ink"]); w > 40 and (d.rectangle((44, 18, 86, 56), fill=C["ice"], outline=C["ink"]), texto(c, 65, 34, rot, 8, "ink", None, True)); return c


@lru_cache(None)
def alcoba11():
    """El cuarto del chico: cama con patas altas y puerta al pasillo."""
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); [d.line((x, 0, x, 156), fill=C["navy"]) for x in range(6, W, 16)]; d.rectangle((0, 156, W, H), fill=C["brown"]); d.line((0, 156, W, 156), fill=C["ink"], width=2); d.rectangle((24, 22, 84, 62), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((29, 27, 79, 57), fill=C["red"]); texto(im, 55, 38, "SOX", 8, "white", None, True); d = lapiz(im); d.rectangle((296, 26, 372, 156), fill=C["gold"], outline=C["ink"], width=3); d.rectangle((302, 32, 366, 156), fill=C["cream"])
    [d.rectangle(q, fill=C["choco"], outline=C["ink"]) for q in ((40, 92, 50, 176), (214, 74, 224, 176))]; d.rectangle((44, 116, 222, 142), fill=C["red"], outline=C["ink"]); d.rectangle((44, 116, 222, 124), fill=C["white"], outline=C["ink"]); d.rounded_rectangle((168, 100, 212, 120), 6, fill=C["white"], outline=C["ink"]); return im


@lru_cache(None)
def tuberia11():
    """La única entrada de dinero: una tubería con su grifo, y la caja debajo."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [(d.line((0, y, W, y), fill=C["coal"]), [d.line((x + (y // 16 % 2) * 16, y, x + (y // 16 % 2) * 16, y + 16), fill=C["coal"]) for x in range(0, W, 32)]) for y in range(0, 190, 16)]; d.rectangle((0, 186, W, H), fill=C["choco"]); d.rectangle((236, 40, W, 66), fill=C["grey"], outline=C["ink"], width=2); d.line((238, 45, W, 45), fill=C["white"], width=2); [d.rectangle((x, 34, x + 10, 72), fill=C["ice"], outline=C["ink"]) for x in (290, 350)]; return im


@lru_cache(None)
def gafas11(refl=None):
    """Gafas de conductor enormes; el reflejo se pega dentro de los cristales."""
    c = capa(300, 110); d = lapiz(c); d.rectangle((0, 44, 300, 58), fill=C["ink"]); [d.ellipse((x, 2, x + 126, 106), fill=C["ink"], outline=C["brown"], width=6) for x in (14, 160)]; return c


@lru_cache(None)
def _fabrica11():
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); [d.rectangle((x, 12, x + 50, 60), fill=C["sky"], outline=C["brown"], width=3) for x in range(12, W, 62)]; [d.line((x + 25, 12, x + 25, 60), fill=C["brown"], width=2) for x in range(12, W, 62)]; d.rectangle((0, 150, W, H), fill=C["tan"]); d.line((0, 150, W, 150), fill=C["ink"], width=2); return im


@lru_cache(None)
def macarron(ang=0): c = capa(26, 14); d = lapiz(c); d.arc((2, -8, 24, 12), 20, 160, fill=C["ink"], width=8); d.arc((3, -7, 23, 11), 22, 158, fill=C["gold"], width=5); return gira(c, ang) if ang else c


@lru_cache(None)
def torre_cupones(h=900):
    """Torre altísima de cupones apilados, 120 de ancho."""
    c = capa(130, h); d = lapiz(c); r = random.Random(3)
    for y in range(h - 9, -1, -8): x = 8 + r.randrange(-5, 6); d.rectangle((x, y, x + 110, y + 8), fill=C["mint" if (y // 8) % 3 else "green"], outline=C["pine"]); (y // 8) % 4 == 0 and d.rectangle((x + 8, y + 2, x + 24, y + 6), fill=C["sky"])
    return c


@lru_cache(None)
def avion11():
    """Biplano de 1920, 80x44."""
    c = capa(84, 46); d = lapiz(c); d.polygon([(8, 20), (62, 16), (74, 22), (62, 30), (12, 26)], fill=C["red"], outline=C["ink"]); d.polygon([(4, 8), (16, 8), (20, 22), (8, 22)], fill=C["red"], outline=C["ink"]); d.rectangle((28, 4, 66, 8), fill=C["cream"], outline=C["ink"]); d.rectangle((26, 30, 64, 34), fill=C["cream"], outline=C["ink"]); [d.line((x, 8, x - 2, 30), fill=C["ink"]) for x in (34, 60)]; d.ellipse((40, 9, 49, 18), fill=C["skin"], outline=C["ink"]); d.ellipse((46, 34, 56, 44), fill=C["ink"]); d.line((76, 12, 76, 32), fill=C["brown"], width=3); return c


def camarero11(paso=0, izq=True, cosa="bocata"):
    """Camarero con bandeja en alto, 100x100."""
    s = figura("camar0", "anda", paso, izq); c = capa(110, 100); c.alpha_composite(s, (27, 26)); b = bandeja11() if cosa == "bocata" else cafes11(); x = 0 if izq else 40; d = lapiz(c); d.line((52, 58, x + 36, 34), fill=C["white"], width=5); c.alpha_composite(b.resize((66, 34), Image.NEAREST), (x, 4)); return c


@lru_cache(None)
def cafes11():
    c = capa(96, 50); d = lapiz(c)
    for x in (10, 38, 64): d.rectangle((x, 14, x + 18, 34), fill=C["white"], outline=C["ink"]); d.ellipse((x, 10, x + 18, 18), fill=C["choco"], outline=C["ink"]); d.arc((x + 14, 18, x + 25, 30), 270, 90, fill=C["white"], width=3)
    d.ellipse((2, 32, 93, 44), fill=C["grey"], outline=C["ink"]); return c


@lru_cache(None)
def letrero_fresco(gotas=0):
    """Rótulo recién pintado de la competencia; gotas 0-10 lo hace chorrear."""
    c = capa(150, 90); d = lapiz(c); d.rectangle((1, 1, 148, 58), fill=C["white"], outline=C["ink"], width=2); texto(c, 75, 8, "50 %", 24, "red", None, True); texto(c, 75, 38, "ESTE SÍ", 16, "red", None, True); d = lapiz(c); r = random.Random(4)
    for x in (24, 36, 52, 71, 88, 104, 122): L = r.randint(8, 30) * gotas / 10; L > 2 and (d.line((x, 52, x, 52 + L), fill=C["red"], width=2), d.ellipse((x - 1, 50 + L, x + 2, 54 + L), fill=C["red"]))
    return c


@lru_cache(None)
def cabeza_abierta():
    """La cabeza de Ponzi vista por dentro: un hueco donde solo gira una moneda. 200x180."""
    s = retrato("ponzis", 0, True, 0, "normal"); s = s.resize((216, 252), Image.NEAREST).crop((0, 20, 216, 200)); d = lapiz(s); d.pieslice((58, 0, 158, 96), 180, 360, fill=C["ink"]); d.rectangle((58, 44, 158, 62), fill=C["ink"]); d.arc((56, -2, 160, 98), 180, 360, fill=C["skin2"], width=5); return s


@lru_cache(None)
def lingote11(): c = capa(20, 12); d = lapiz(c); d.polygon([(2, 11), (5, 2), (15, 2), (18, 11)], fill=C["gold"], outline=C["ink"]); return c


@lru_cache(None)
def dedo11():
    """Un dedo que tapa algo: 26x70, con puño."""
    c = capa(110, 60); d = lapiz(c); d.rounded_rectangle((2, 8, 58, 24), 7, fill=C["skin"], outline=C["ink"]); d.rounded_rectangle((6, 11, 16, 20), 3, fill=C["cream"]); d.rounded_rectangle((46, 4, 88, 52), 10, fill=C["skin"], outline=C["ink"]); [d.line((52, y, 66, y), fill=C["skin3"]) for y in (26, 36, 45)]; d.rectangle((84, 2, 108, 54), fill=C["white"], outline=C["ink"]); return c


@lru_cache(None)
def frontera11():
    """Nieve, pinos y un poste."""
    im = degradado([(0, "ink"), (70, "navy"), (130, "blue")]).copy(); d = lapiz(im); d.ellipse((300, 16, 328, 44), fill=C["cream"]); [d.point((x * 53 % W, x * 31 % 90), fill=C["white"]) for x in range(40)]; [d.polygon([(x, 150), (x + 17, 78 - x % 22), (x + 34, 150)], fill=C["pine"], outline=C["ink"]) for x in range(-14, W, 26)]; d.rectangle((0, 146, W, H), fill=C["ice"]); d.line((0, 146, W, 146), fill=C["white"], width=3); [d.line((x * 37 % W, 152 + x * 13 % 34, x * 37 % W + 18, 152 + x * 13 % 34), fill=C["sky"]) for x in range(24)]; d.rectangle((262, 60, 270, 186), fill=C["brown"], outline=C["ink"]); d.rectangle((222, 66, 312, 92), fill=C["tan"], outline=C["ink"], width=2); texto(im, 267, 76, "FRONTERA", 8, "ink", None, True); return im


@lru_cache(None)
def minas11():
    """Pueblo minero: montaña, castillete y casitas."""
    im = degradado([(0, "slate"), (80, "grey"), (150, "sand")]).copy(); d = lapiz(im); d.polygon([(-20, 150), (70, 40), (130, 96), (220, 20), (330, 110), (420, 60), (420, 190), (-20, 190)], fill=C["slate"]); d.rectangle((0, 142, W, H), fill=C["brown"]); [d.line(q, fill=C["ink"], width=4) for q in ((60, 142, 84, 62), (108, 142, 84, 62), (68, 116, 100, 116))]; d.ellipse((72, 50, 96, 74), outline=C["ink"], width=4)
    for k, x in enumerate((146, 206, 266, 326)): d.rectangle((x, 112, x + 46, 156), fill=C[("tan", "wine", "sand", "tan")[k]], outline=C["ink"]); d.polygon([(x - 6, 112), (x + 23, 92), (x + 52, 112)], fill=C["choco"], outline=C["ink"]); d.rectangle((x + 17, 130, x + 29, 156), fill=C["ink"])
    return im


def persiana11(im, k):
    """Persiana metálica que baja; k 0-1."""
    y = int(H * k); d = lapiz(im)
    for q in range(y - 12, -12, -12): d.rectangle((0, q, W, q + 11), fill=C["grey"]); d.line((0, q, W, q), fill=C["ice"]); d.line((0, q + 11, W, q + 11), fill=C["slate"], width=2)
    y > 2 and d.rectangle((0, y - 8, W, y), fill=C["slate"], outline=C["ink"])


@lru_cache(None)
def cajon11(cosas=True):
    """Cajón abierto visto desde arriba, 200x120, con un montoncito."""
    c = capa(204, 124); d = lapiz(c); d.rectangle((2, 2, 200, 120), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((12, 10, 190, 98), fill=C["choco"], outline=C["ink"]); d.rectangle((14, 12, 188, 22), fill=C["ink"]); d.rectangle((82, 104, 120, 114), fill=C["gold"], outline=C["ink"])
    if cosas: [pega(c, gira(cuponcito(34, 22), a), 74 + x, 50 + y) for x, y, a in ((0, 8, 12), (18, 0, -9), (8, -8, 4))]
    return c


@lru_cache(None)
def pasaporte11(): c = capa(64, 84); d = lapiz(c); d.rounded_rectangle((1, 1, 61, 81), 4, fill=C["green"], outline=C["ink"]); d.rectangle((6, 6, 56, 76), outline=C["gold"]); texto(c, 31, 14, "PASA", 8, "gold", None, True); texto(c, 31, 24, "PORTE", 8, "gold", None, True); d = lapiz(c); d.polygon([(31, 38), (35, 48), (45, 48), (37, 54), (40, 64), (31, 58), (22, 64), (25, 54), (17, 48), (27, 48)], fill=C["gold"]); return c


@lru_cache(None)
def _muelle11(tipo="dia"):
    im = (degradado([(0, "blue"), (70, "sky"), (120, "ice")]) if tipo == "dia" else degradado([(0, "ink"), (60, "navy"), (120, "dusk")])).copy(); d = lapiz(im); [d.rectangle((x, 84 + x % 17, x + 26, 124), fill=C["sky" if tipo == "dia" else "coal"]) for x in range(0, W, 30)]; return im


def muelle11(t, tipo="dia", x=150, y=62, w=280):
    """Muelle con un transatlántico amarrado."""
    im = _muelle11(tipo).copy(); olas(im, 122, t, "blue" if tipo == "dia" else "navy", "sky" if tipo == "dia" else "blue", 8); pega(im, barco(w), x, y + int(2 * math.sin(t * 1.4))); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"], outline=C["ink"]); [d.line((q, 162, q - 10, H), fill=C["choco"]) for q in range(0, W + 20, 26)]; d.rectangle((0, 158, W, 163), fill=C["tan"], outline=C["ink"]); [(d.rectangle((q, 146, q + 12, 164), fill=C["ink"]), d.rectangle((q - 3, 143, q + 15, 149), fill=C["slate"], outline=C["ink"])) for q in (26, 338)]; return im


@lru_cache(None)
def popa11(n=3):
    """Popa de un carguero con el nombre en latín; n = palabras a la vista."""
    im = degradado([(0, "blue"), (80, "sky"), (150, "ice")]).copy(); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["blue"]); [d.line((x * 47 % W, 174 + x * 7 % 40, x * 47 % W + 20, 174 + x * 7 % 40), fill=C["sky"]) for x in range(24)]; d.polygon([(40, 56), (344, 56), (318, 150), (252, 190), (132, 190), (66, 150)], fill=C["coal"], outline=C["ink"], width=3); d.polygon([(74, 156), (310, 156), (252, 190), (132, 190)], fill=C["wine"], outline=C["ink"]); d.rectangle((34, 46, 350, 58), fill=C["cream"], outline=C["ink"], width=2); [d.line((x, 26, x, 46), fill=C["white"], width=2) for x in range(48, 344, 24)]; d.line((46, 26, 340, 26), fill=C["white"], width=3)
    for k, s in enumerate(("SIC VOS", "NON VOBIS", "TRIESTE" if False else "")[:n]): s and texto(im, 192, 78 + k * 26, s, 16, "cream", None, True)
    return im


@lru_cache(None)
def salita11():
    """La sala de los Ponzi, para ir vaciándola."""
    im = pared("dusk", "mag").copy(); d = lapiz(im); [(d.rectangle((x, 26, x + 60, 74), fill=C["mag"]),) for x in (40, 284)]; _ventana(im, 150, 18, 84, 78, "navy", "cream"); return im


@lru_cache(None)
def lampara11(): c = capa(46, 100); d = lapiz(c); d.polygon([(10, 2), (34, 2), (44, 28), (1, 28)], fill=C["gold"], outline=C["ink"]); d.rectangle((20, 28, 24, 92), fill=C["choco"], outline=C["ink"]); d.rectangle((10, 90, 34, 97), fill=C["choco"], outline=C["ink"]); return c


@lru_cache(None)
def cuadrito11(): c = capa(64, 52); d = lapiz(c); d.rectangle((1, 1, 62, 50), fill=C["gold"], outline=C["ink"]); d.rectangle((6, 6, 57, 45), fill=C["sky"]); d.polygon([(8, 44), (24, 20), (34, 32), (44, 16), (56, 44)], fill=C["green"]); return c


@lru_cache(None)
def venta11(s="SE VENDE"): c = capa(110, 112); d = lapiz(c); d.rectangle((50, 40, 58, 110), fill=C["brown"], outline=C["ink"]); d.rectangle((2, 4, 106, 48), fill=C["white"], outline=C["ink"], width=2); texto(c, 54, 12, "SE VENDE", 8, "red", None, True); texto(c, 54, 28, "PARAÍSO", 16 if False else 8, "pine", None, True); return c


@lru_cache(None)
def calle_hoy():
    """Una calle de ahora, con un portal sin rótulo a la derecha."""
    im = degradado([(0, "navy"), (70, "dusk"), (130, "mag")]).copy(); pega(im, rascacielos(5, W, 110, "ink", "gold", (40, 100)), 0, 40); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["slate"]); d.line((0, 150, W, 150), fill=C["grey"], width=2); d.rectangle((268, 26, 372, 152), fill=C["coal"], outline=C["ink"], width=2); d.rectangle((280, 36, 360, 56), fill=C["ink"], outline=C["slate"]); d.rectangle((294, 74, 346, 152), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((299, 79, 341, 152), fill=C["cream"]); return im


def hoy(k, paso=0, izq=False, pose="pie"):
    """Gente de ahora, sin sombrero y con el móvil encendido."""
    s = figura(f"hoy{k % 6}", pose, paso, izq); c = capa(66, 78); c.alpha_composite(s, (4, 2)); d = lapiz(c); x = 6 if izq else 50; d.rectangle((x, 30, x + 7, 42), fill=C["ice"], outline=C["ink"]); return c


FIGURAS.update({f"hoy{_k}": _FG(*q) for _k, q in enumerate((("red", "blush", "navy", "ink"), ("sky", "ice", "coal", "brown"), ("green", "mint", "navy", "orange"), ("gold", "cream", "slate", "choco"), ("mag", "blush", "ink", "tan"), ("grey", "ice", "navy", "ink")))})
