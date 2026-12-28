"""Berlín y Köpenick, 1906: soldados de la Guardia, un capitán de segunda mano, el ayuntamiento y el tren (se apoya en paris.py)."""
from paris import *
from paris import _gris

GENTE.update({
    "voigt": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("slate", "coal", "grey"), sombrero=None, bigote=1),
    "voigtb": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("brown", "choco", "tan"), sombrero="bombin", bigote=1, corbata="wine"),
    "voigtj": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("brown", "choco", "tan"), sombrero=None, bigote=1, corbata="slate"),
    "voigtc": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("grey", "slate", "ice"), sombrero="plato", gorra="navy", gorra2="ink", banda="red", bigote=1),
    "voigtu": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("grey", "slate", "ice"), sombrero=None, bigote=1),
    "s0": dict(pelo="tan", pelo2="sand", traje="obrero", saco=("navy", "ink", "blue"), sombrero=None, bigote=1), "s1": dict(pelo="sand", pelo2="gold", traje="obrero", saco=("navy", "ink", "blue"), sombrero=None),
    "s2": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("navy", "ink", "blue"), sombrero=None), "s3": dict(pelo="orange", pelo2="gold", traje="obrero", saco=("navy", "ink", "blue"), sombrero=None, patillas=1),
    "s4": dict(pelo="brown", pelo2="tan", traje="obrero", saco=("navy", "ink", "blue"), sombrero=None, bigote=1), "oficial": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("navy", "ink", "blue"), sombrero="plato", gorra="navy", gorra2="ink", banda="red", bigote=1),
    "pol0": dict(pelo="brown", pelo2="tan", traje="obrero", saco=("blue", "navy", "sky"), sombrero=None, bigote=1), "pol1": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("blue", "navy", "sky"), sombrero=None, bigote=1, patillas=1),
    "jaeckel": dict(tupe=1, pelo="orange", pelo2="gold", traje="obrero", saco=("blue", "navy", "sky"), sombrero=None, bigote=1, patillas=1), "kaiser": dict(pelo="brown", pelo2="tan", traje="obrero", saco=("white", "ice", "white"), sombrero=None),
    "alcalde7": dict(tupe=1, pelo="choco", pelo2="brown", traje="caballero", saco=("coal", "ink", "slate"), sombrero=None, bigote=1, gafas=1, corbata="white"),
    "tesorero": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("pine", "ink", "green"), sombrero="calvo", bigote=1, gafas=1, corbata="wine"),
    "maestro": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("tan", "brown", "sand"), sombrero=None, barba=1, bigote=1),
    "maestroj": dict(tupe=1, pelo="choco", pelo2="brown", traje="caballero", saco=("tan", "brown", "sand"), sombrero=None, barba=1, bigote=1, corbata="green"),
    "callen": dict(pelo="ink", pelo2="slate", traje="obrero", saco=("brown", "choco", "tan"), sombrero="gorra", patillas=1),
    "casero": dict(pelo="tan", pelo2="sand", traje="obrero", saco=("green", "pine", "mint"), sombrero="calvo", bigote=1),
    "fiscal7": dict(tupe=1, pelo="ink", pelo2="slate", traje="toga", saco=("coal", "ink", "slate"), sombrero="birrete", bigote=1, gafas=1),
    "abog7": dict(tupe=1, pelo="tan", pelo2="sand", traje="toga", saco=("coal", "ink", "slate"), sombrero="birrete", perilla=1),
    "com0": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("tan", "brown", "sand"), sombrero="bombin", bigote=1, corbata="navy"), "com1": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("slate", "coal", "grey"), sombrero="fieltro", gorra="slate", bigote=1, corbata="red"),
    "com2": dict(pelo="orange", pelo2="gold", traje="caballero", saco=("pine", "ink", "green"), sombrero="bombin", patillas=1, corbata="gold"), "com3": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("coal", "ink", "slate"), sombrero="fieltro", gorra="brown", gorra2="choco", gorra3="tan", bigote=1, corbata="sky"),
    "sastre": dict(tupe=1, pelo="ink", pelo2="slate", traje="caballero", saco=("dusk", "ink", "mag"), sombrero=None, perilla=1, corbata="gold"),
})
FIGURAS.update({
    "sold": ("navy", "blue", "coal", "brown", None, None), "poli7": ("blue", "sky", "ink", "grey", None, None), "capi": ("grey", "ice", "coal", "grey", "plato", "navy"), "voigt": ("slate", "grey", "brown", "grey", None, None), "voigtb": ("brown", "tan", "choco", "grey", "bombin", "choco"),
    "alcalde7": ("coal", "slate", "ink", "choco", None, None), "alcalde7b": ("coal", "slate", "ink", "choco", "chistera", "ink"), "tesorero": ("pine", "green", "coal", "grey", None, None), "voigtg": ("slate", "grey", "brown", "grey", "gorra", "tan"), "maestro": ("tan", "sand", "choco", "choco", None, None),
    "com0": ("tan", "sand", "brown", "choco", "bombin", "choco"), "com1": ("slate", "grey", "coal", "grey", "fieltro", "slate"), "com2": ("pine", "green", "coal", "orange", "bombin", "ink"), "com3": ("coal", "slate", "ink", "ink", "fieltro", "brown"), "callen": ("brown", "tan", "choco", "ink", "gorra", "tan"),
})
DAMAS.update({
    "frau": dict(pelo=("gold", "cream"), saco=("wine", "choco", "mag"), adorno=None, cuello="encaje"), "casera": dict(pelo=("brown", "tan"), saco=("blue", "navy", "sky"), adorno="panuelo", cuello="chal"),
    "rica": dict(pelo=("grey", "ice"), saco=("dusk", "ink", "mag"), adorno=None, cuello="encaje"), "maestra": dict(pelo=("choco", "brown"), saco=("green", "pine", "mint"), adorno=None, cuello="cruz"),
})


def pisa(im, sp, x, y): pega(im, sp, x - sp.width // 2, y - sp.height)


# ============ UNIFORMES ============
def guerrera(c, a, b, l, cuello="red", filas=1, hombro=None, cinto="ink"):
    """Viste un busto de 120x140 con uniforme de cuello alto; la cabeza queda por delante."""
    o = c.copy(); d = lapiz(c); p = lambda q, k: d.polygon(q, fill=C[k]); p([(5, 139), (10, 112), (21, 104), (44, 95), (76, 95), (99, 104), (110, 112), (115, 139)], a); p([(80, 97), (99, 104), (110, 112), (115, 139), (92, 139)], b); d.line([(10, 113), (21, 105), (42, 97)], fill=C[l])
    p([(44, 86), (76, 86), (79, 103), (41, 103)], cuello); d.line([(41, 103), (79, 103)], fill=C["ink"]); d.line((60, 96, 60, 139), fill=C["ink"]); [d.rectangle((x, 96, x + 5, 100), fill=C["gold"]) for x in (45, 70)]
    for x in ((55,) if filas == 1 else (46, 74)): [d.ellipse((x - 3, y, x + 2, y + 5), fill=C["gold"], outline=C["tan"]) for y in (107, 118, 129)]
    if hombro: [d.polygon(q, fill=C[hombro], outline=C["ink"]) for q in ([(12, 111), (32, 101), (36, 106), (15, 117)], [(108, 111), (88, 101), (84, 106), (105, 117)])]
    if cinto: d.rectangle((6, 132, 114, 139), fill=C[cinto]); d.rectangle((51, 131, 69, 139), fill=C["gold"], outline=C["tan"])
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).polygon([(25, 0), (95, 0), (95, 70), (87, 76), (77, 90), (67, 96), (53, 96), (43, 90), (33, 76), (25, 70)], fill=255); m = Image.fromarray(np.minimum(np.array(m), np.array(o)[..., 3])); c.paste(o, (0, 0), m); return c


def casco(c, correa=0, metal="gold", aguila=True):
    """Pone el casco de cuero con punta. Devuelve 120x158: 18 filas más por arriba. correa: 1 bajo la barbilla."""
    g = capa(120, 158); pega(g, c, 0, 18); d = lapiz(g); p = lambda q, k: d.polygon(q, fill=C[k]); p([(60, 0), (57, 12), (63, 12)], metal); d.rectangle((58, 10, 62, 20), fill=C[metal]); d.ellipse((51, 19, 69, 27), fill=C[metal])
    d.pieslice((31, 22, 89, 92), 180, 360, fill=C["ink"]); d.rectangle((31, 54, 89, 58), fill=C["ink"]); d.arc((37, 27, 78, 80), 190, 262, fill=C["slate"], width=2); p([(27, 63), (33, 55), (87, 55), (93, 63), (76, 62), (60, 65), (44, 62)], "ink"); d.line([(28, 63), (44, 62), (60, 65), (76, 62), (92, 63)], fill=C[metal])
    if aguila: p([(60 + (11 if q % 2 == 0 else 5) * math.sin(q * math.pi / 8), 43 - (11 if q % 2 == 0 else 5) * math.cos(q * math.pi / 8)) for q in range(16)], metal); d.ellipse((56, 39, 64, 47), fill=C["ink"]); d.ellipse((58, 41, 62, 45), fill=C["white"])
    if correa: d.line([(32, 60), (35, 90), (45, 106), (60, 114), (75, 106), (85, 90), (88, 60)], fill=C["ink"], width=4); d.line([(32, 60), (35, 90), (45, 106), (60, 114), (75, 106), (85, 90), (88, 60)], fill=C["tan"], width=2)
    else: d.line([(33, 56), (60, 60), (87, 56)], fill=C["tan"], width=2)
    [d.ellipse((x - 3, 54, x + 3, 60), fill=C[metal], outline=C["ink"]) for x in (32, 88)]; return contorno(g)


@lru_cache(3000)
def soldado(k=0, correa=0, boca=0.0, parpado=False, mira=0, gesto="normal"):
    """Soldado de la Guardia, 120x158."""
    c = guerrera(retrato(f"s{k % 5}", boca, parpado, mira, gesto).copy(), "navy", "ink", "blue", "red", 1, "blue"); return casco(c, correa)


@lru_cache(2000)
def policia(k=0, boca=0.0, parpado=False, mira=0, gesto="normal"): return casco(guerrera(retrato(f"pol{k % 2}", boca, parpado, mira, gesto).copy(), "blue", "navy", "sky", "coal", 2, None, None), 0, "ice")


SOL = lambda k=0, correa=0: (lambda b, p, m, g: soldado(k, correa, b, p, m, g))
POL = lambda k=0: (lambda b, p, m, g: policia(k, b, p, m, g))


@lru_cache(None)
def escarapela(r=9, bien=True):
    """Escarapela prusiana con su coronita, que dice si está del derecho."""
    c = capa(2 * r + 4, 3 * r + 6); d = lapiz(c); o = r + 1; y = 2 * r + 3; [d.ellipse((o - q, y - q, o + q, y + q), fill=C[k]) for q, k in ((r, "ink"), (r * .72, "white"), (r * .4, "ink"))]; d.ellipse((o - r, y - r, o + r, y + r), outline=C["grey"]); h = r * .9
    d.polygon([(o - h, 2), (o - h * .45, h * .7 + 1), (o, 1), (o + h * .45, h * .7 + 1), (o + h, 2), (o + h * .7, r), (o - h * .7, r)], fill=C["gold"], outline=C["tan"]); c = contorno(c, "ink"); return c if bien else c.transpose(Image.FLIP_TOP_BOTTOM)


@lru_cache(3000)
def capitan(boca=0.0, parpado=False, mira=0, gesto="normal", gorra=True, bien=False):
    """Voigt de capitán: abrigo gris, gorra azul con banda roja y la escarapela al revés."""
    c = guerrera(retrato("voigtc" if gorra else "voigtu", boca, parpado, mira, gesto).copy(), "grey", "slate", "ice", "navy", 2, "gold")
    if gorra: d = lapiz(c); d.ellipse((53, 10, 67, 24), fill=C["navy"]); pega(c, escarapela(5, bien), 53, 9)
    return c


CAP = lambda b, p, m, g: capitan(b, p, m, g)


@lru_cache(2000)
def voigt(quien="voigt", boca=0.0, parpado=False, mira=0, gesto="normal"):
    """Voigt sin gorra: pelo gris con entradas, peinado de lado."""
    c = retrato(quien, boca, parpado, mira, gesto).copy(); d = lapiz(c); d.polygon([(40, 44), (43, 32), (54, 27), (72, 28), (79, 36), (80, 44), (70, 40), (52, 40)], fill=C["skin"]); d.polygon([(74, 31), (79, 36), (80, 44), (74, 41)], fill=C["skin2"]); d.polygon([(50, 33), (56, 24), (74, 26), (70, 31), (60, 31)], fill=C["grey"])
    [d.line(q, fill=C["ice"]) for q in ([(42, 26), (52, 18), (66, 16)], [(48, 28), (58, 21), (72, 20)], [(38, 36), (41, 27)])]; [d.line(q, fill=C["slate"]) for q in ([(56, 27), (68, 23), (80, 28)], [(80, 32), (84, 44)], [(36, 44), (37, 54)])]; [d.line((46, y, 74 - (y > 48) * 4, y), fill=C["skin2"]) for y in (45,)]; return c


VOI = lambda b, p, m, g: voigt("voigt", b, p, m, g)
VOJ = lambda b, p, m, g: voigt("voigtj", b, p, m, g)


@lru_cache(None)
def pasaporte7(k=1):
    c = capa(92, 118); d = lapiz(c); d.rounded_rectangle((1, 1, 90, 116), 5, fill=C["navy"], outline=C["ink"]); d.rectangle((1, 4, 6, 113), fill=C["ink"]); d.rounded_rectangle((10, 6, 85, 111), 4, outline=C["gold"]); d.polygon([(33, 52), (28, 28), (39, 38), (47, 22), (55, 38), (66, 28), (61, 52)], fill=C["gold"]); d.rectangle((33, 56, 61, 60), fill=C["gold"]); texto(c, 48, 76, "PASAPORTE", 8, "gold", None, True); d.line((26, 94, 70, 94), fill=C["tan"]); return amplia(contorno(c), k)


@lru_cache(2000)
def kaiser(boca=0.0, parpado=False, mira=0, gesto="normal"):
    """El káiser, con el bigote hacia arriba."""
    c = guerrera(retrato("kaiser", boca, parpado, mira, gesto).copy(), "white", "ice", "white", "red", 1, "gold", None); d = lapiz(c); [d.line(q, fill=C["brown"], width=4) for q in ([(59, 76), (49, 77), (42, 72), (38, 62)], [(61, 76), (71, 77), (78, 72), (82, 62)])]; [d.line(q, fill=C["tan"]) for q in ([(56, 75), (49, 76), (43, 71)], [(64, 75), (71, 76), (77, 71)])]
    [d.ellipse((x, y, x + 9, y + 9), fill=C["gold"], outline=C["tan"]) for x, y in ((74, 110), (86, 114), (80, 122))]; d.line([(26, 104), (80, 139)], fill=C["orange"], width=7); return casco(c)


@lru_cache(2000)
def tesorero(boca=0.0, parpado=False, mira=0, gesto="normal", manguitos=False):
    c = retrato("tesorero", boca, parpado, mira, gesto).copy()
    if manguitos: d = lapiz(c); [(d.polygon(q, fill=C["ink"], outline=C["slate"])) for q in ([(6, 139), (10, 118), (26, 114), (32, 139)], [(114, 139), (110, 118), (94, 114), (88, 139)])]
    return c


@lru_cache(2000)
def jaeckel(boca=0.0, parpado=False, mira=0, gesto="normal"):
    """El inspector, con la toalla al hombro."""
    c = guerrera(retrato("jaeckel", boca, parpado, mira, gesto).copy(), "blue", "navy", "sky", "coal", 2, "gold", None); d = lapiz(c); d.polygon([(14, 108), (34, 100), (44, 104), (42, 139), (12, 139)], fill=C["white"], outline=C["ink"]); [d.line((14, y, 42, y - 2), fill=C["blush"], width=2) for y in (126, 132)]; return c


@lru_cache(None)
def _fig(quien, pose, paso, casco_, metal, arma, bayo, sombrero=True):
    c = capa(70, 104); pega(c, figura(quien, pose, paso, sombrero=sombrero), 7, 30); d = lapiz(c); cx = 33; y = 30 + (1 if pose == "anda" and paso % 2 else 0)
    if quien in ("sold", "poli7"): d.polygon([(cx, 26 + y), (cx + 7, 26 + y), (cx + 8, 42 + y), (cx, 42 + y)], fill=C["navy" if quien == "sold" else "blue"]); d.rectangle((cx - 2, 23 + y, cx + 7, 26 + y), fill=C["red" if quien == "sold" else "coal"]); [d.point((cx + 5, yy + y), fill=C["gold"]) for yy in (30, 34, 38, 42)]; d.rectangle((cx - 9, 45 + y, cx + 9, 47 + y), fill=C["ink"]); d.point((cx + 6, 46 + y), fill=C["gold"])
    if quien == "capi":
        d.polygon([(cx, 26 + y), (cx + 8, 26 + y), (cx + 9, 44 + y), (cx, 44 + y)], fill=C["grey"]); d.polygon([(cx - 9, 44 + y), (cx + 9, 44 + y), (cx + 12, 62 + y), (cx - 13, 62 + y)], fill=C["grey"], outline=C["ink"]); d.line((cx - 8, 45 + y, cx - 11, 60 + y), fill=C["ice"]); d.line((cx + 2, 46 + y, cx + 3, 61 + y), fill=C["slate"]); d.rectangle((cx - 2, 23 + y, cx + 7, 26 + y), fill=C["navy"]); [d.point((cx + q, yy + y), fill=C["gold"]) for yy in (30, 35, 40) for q in (2, 6)]; d.rectangle((cx - 9, 45 + y, cx + 9, 46 + y), fill=C["gold"])
        if sombrero: d.line((cx - 6, 7 + y, cx + 8, 7 + y), fill=C["red"], width=2); d.point((cx + 4, 4 + y), fill=C["white"])
        sx, sy = cx - 2, 31 + y
        if pose == "pie": d.line((sx, sy, sx, sy + 15), fill=C["ice"], width=5); d.rectangle((sx - 2, sy + 15, sx + 2, sy + 19), fill=C["skin"])
        elif pose == "senala": d.line((sx, sy, sx + 20, sy - 4), fill=C["ice"], width=5)
        d.line((cx - 9, 48 + y, cx - 17, 66 + y), fill=C["ink"], width=3); d.line((cx - 10, 50 + y, cx - 16, 65 + y), fill=C["ice"]); d.point((cx - 9, 48 + y), fill=C["gold"])
    if casco_: d.pieslice((cx - 8, 0 + y, cx + 10, 20 + y), 180, 360, fill=C["ink"]); d.rectangle((cx - 8, 9 + y, cx + 10, 10 + y), fill=C["ink"]); d.line((cx + 7, 10 + y, cx + 13, 11 + y), fill=C["ink"], width=2); d.line((cx - 11, 11 + y, cx - 6, 9 + y), fill=C["ink"], width=2); d.line((cx + 1, y - 6, cx + 1, 1 + y), fill=C[metal], width=2); d.rectangle((cx + 4, 4 + y, cx + 8, 7 + y), fill=C[metal]); d.line((cx - 3, 5 + y, cx - 1, 2 + y), fill=C["slate"])
    if arma:
        x0 = cx - 7 if arma == "hombro" else cx + 18; a, b = (40 + y, -8 + y) if arma == "hombro" else (68 + y, 8 + y); q = -5 if arma == "hombro" else 0
        if arma == "presenta": d.line((cx - 2, 32 + y, x0 - 2, 38 + y), fill=C["blue"], width=4); d.rectangle((x0 - 3, 35 + y, x0 + 2, 40 + y), fill=C["skin"])
        d.line((x0, a, x0 + q, b), fill=C["ink"], width=5); d.line((x0, a, x0 + q * .6, b + 18), fill=C["tan"], width=3); d.line((x0 + q * .6, b + 18, x0 + q, b), fill=C["grey"], width=2)
        if bayo: d.line((x0 + q, b, x0 + q * 1.25, b - 15), fill=C["ink"], width=3); d.line((x0 + q, b, x0 + q * 1.25, b - 14), fill=C["white"])
    return contorno(c)


@lru_cache(None)
def soldadito(pose="pie", paso=0, izq=False, arma="hombro", bayo=False): c = _fig("sold", pose, paso % 4, True, "gold", arma, bayo); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c
@lru_cache(None)
def polito(pose="pie", paso=0, izq=False): c = _fig("poli7", pose, paso % 4, True, "ice", None, False); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c
@lru_cache(None)
def capito(pose="pie", paso=0, izq=False, gorra=True): c = _fig("capi", pose, paso % 4, False, "gold", None, False, gorra); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def espaldas(tipo="sold"):
    """Soldado o policía visto desde atrás, 40x84."""
    c = capa(44, 88); d = lapiz(c); a, l = ("navy", "blue") if tipo == "sold" else ("blue", "sky"); [d.rectangle((x, 58, x + 7, 82), fill=C["coal"]) for x in (13, 23)]; [d.rectangle((x, 72, x + 8, 85), fill=C["ink"]) for x in (12, 23)]; d.polygon([(8, 34), (36, 34), (35, 62), (9, 62)], fill=C[a]); d.line((9, 35, 10, 61), fill=C[l]); [d.rectangle((x, 35, x + 5, 56), fill=C[a], outline=C["ink"]) for x in (4, 35)]; [d.rectangle((x, 56, x + 5, 60), fill=C["skin"]) for x in (4, 35)]; d.rectangle((9, 52, 35, 55), fill=C["ink"]); d.line((22, 36, 22, 61), fill=C["ink"])
    d.rectangle((17, 28, 27, 34), fill=C["red" if tipo == "sold" else "coal"]); d.rectangle((14, 18, 30, 29), fill=C["skin2"]); d.pieslice((11, 7, 33, 30), 180, 360, fill=C["ink"]); d.polygon([(10, 18), (34, 18), (31, 25), (13, 25)], fill=C["ink"]); d.rectangle((21, 0, 23, 8), fill=C["gold" if tipo == "sold" else "ice"]); return contorno(c)


@lru_cache(None)
def frente(tipo="poli", k=0, brazos=False):
    """Soldado o policía de frente, 44x88; brazos los abre para contener a la gente."""
    c = capa(64, 88); d = lapiz(c); a, l, m = ("navy", "blue", "gold") if tipo == "sold" else ("blue", "sky", "ice"); x = 10; [d.rectangle((x + q, 58, x + q + 7, 82), fill=C["coal"]) for q in (13, 23)]; [d.rectangle((x + q, 74, x + q + 8, 85), fill=C["ink"]) for q in (12, 23)]; d.polygon([(x + 8, 34), (x + 36, 34), (x + 35, 62), (x + 9, 62)], fill=C[a]); [d.line(((x + 6, 38, 4, 46), (x + 38, 38, 60, 46))[j], fill=C[a], width=6) or d.rectangle(((0, 44, 5, 50), (58, 44, 63, 50))[j], fill=C["white"]) for j in (0, 1)] if brazos else [d.rectangle((x + q, 35, x + q + 5, 56), fill=C[a], outline=C["ink"]) or d.rectangle((x + q, 56, x + q + 5, 60), fill=C["white"]) for q in (4, 35)]
    d.rectangle((x + 9, 52, x + 35, 55), fill=C["ink"]); d.rectangle((x + 20, 51, x + 24, 56), fill=C["gold"]); [d.point((x + q, y), fill=C[m]) for q in (18, 26) for y in (38, 43, 48)]; d.rectangle((x + 16, 29, x + 28, 34), fill=C["red" if tipo == "sold" else "coal"]); d.rectangle((x + 14, 17, x + 30, 29), fill=C["skin"]); d.rectangle((x + 26, 18, x + 30, 29), fill=C["skin2"]); [d.rectangle((q + x, 20, q + x + 1, 22), fill=C["ink"]) for q in (18, 25)]; d.line((x + 18, 26, x + 26, 26), fill=C[("brown", "slate", "orange", "ink")[k % 4]], width=2)
    d.pieslice((x + 11, 6, x + 33, 28), 180, 360, fill=C["ink"]); d.rectangle((x + 11, 16, x + 33, 18), fill=C["ink"]); d.rectangle((x + 21, 0, x + 23, 7), fill=C[m]); d.ellipse((x + 19, 9, x + 25, 15), fill=C[m]); return contorno(c)


@lru_cache(None)
def fusil(bayo=True):
    c = capa(20, 170); d = lapiz(c); d.rectangle((7, 60, 13, 150), fill=C["tan"]); d.polygon([(7, 128), (13, 128), (18, 167), (6, 167)], fill=C["brown"]); d.rectangle((9, 26, 12, 70), fill=C["grey"]); [d.rectangle((6, y, 14, y + 3), fill=C["gold"]) for y in (66, 96)]
    if bayo: d.polygon([(9, 28), (9, 6), (11, 0), (13, 6), (13, 28)], fill=C["white"]); d.line((12, 5, 12, 27), fill=C["ice"]); d.rectangle((6, 26, 15, 29), fill=C["gold"])
    return contorno(c)


@lru_cache(None)
def bota(vieja=False):
    """Bota de montar brillante, o el zapato gastado de Voigt. 70x92."""
    c = capa(72, 94); d = lapiz(c)
    if vieja: d.rectangle((18, 2, 40, 58), fill=C["slate"]); d.line((20, 3, 20, 57), fill=C["grey"], width=2); d.polygon([(14, 54), (44, 54), (46, 68), (64, 74), (68, 86), (12, 86)], fill=C["tan"], outline=C["ink"]); d.rectangle((12, 85, 68, 90), fill=C["brown"]); [d.line((44 + k * 5, 66 + k * 2, 52 + k * 5, 62 + k * 3), fill=C["cream"], width=2) for k in range(3)]; d.rectangle((24, 68, 36, 78), fill=C["sand"], outline=C["brown"]); d.polygon([(54, 78), (68, 80), (68, 86), (56, 86)], fill=C["skin"])
    else: d.polygon([(14, 2), (46, 2), (44, 62), (48, 70), (68, 78), (70, 86), (12, 86), (14, 60)], fill=C["ink"]); d.line([(20, 6), (20, 58)], fill=C["slate"], width=4); d.line([(46, 74), (64, 81)], fill=C["slate"], width=2); d.rectangle((12, 85, 70, 90), fill=C["coal"]); d.rectangle((12, 85, 26, 92), fill=C["coal"])
    return contorno(c)


@lru_cache(None)
def gorraza(bien=False, k=1):
    """La gorra de cerca, 230x130."""
    c = capa(232, 132); d = lapiz(c); p = lambda q, k: d.polygon(q, fill=C[k]); p([(8, 58), (30, 22), (72, 6), (116, 2), (160, 6), (202, 22), (224, 58), (196, 78), (36, 78)], "navy"); p([(150, 5), (160, 6), (202, 22), (224, 58), (196, 78), (164, 78), (176, 40)], "ink"); d.line([(12, 56), (32, 25), (74, 9), (116, 5)], fill=C["blue"], width=3); p([(34, 72), (198, 72), (196, 100), (36, 100)], "red"); p([(166, 72), (198, 72), (196, 100), (166, 100)], "wine"); d.line((36, 74, 164, 74), fill=C["blush"])
    p([(26, 112), (38, 98), (194, 98), (206, 112), (160, 122), (116, 126), (72, 122)], "ink"); d.line([(42, 102), (150, 102)], fill=C["slate"], width=3); c = contorno(c); e = escarapela(17, bien); pega(c, e, 116 - e.width // 2, 12); return c


@lru_cache(None)
def sable(caballeria=True):
    """El sable; el de caballería es larguísimo."""
    L = 150 if caballeria else 96; c = capa(L + 24, 26); d = lapiz(c); d.arc((14, -30, L + 40, 24), 95, 172, fill=C["ink"], width=8); d.arc((15, -29, L + 39, 22), 95, 172, fill=C["grey"], width=5); d.arc((15, -28, L + 39, 20), 100, 168, fill=C["ice"]); d.rectangle((2, 0, 24, 6), fill=C["gold"], outline=C["ink"]); d.rectangle((2, 6, 6, 14), fill=C["gold"], outline=C["ink"]); return c


# ============ KÖPENICK ============
_PAL = dict(dia=("skin3", "brown", "sand", "cream", "blue", "sky", "choco", "slate", "tan", "grey"), tarde=("brown", "choco", "tan", "peach", "gold", "peach", "ink", "coal", "choco", "slate"), noche=("coal", "ink", "slate", "grey", "ink", "coal", "ink", "ink", "ink", "coal"))


@lru_cache(None)
def _ayunt(tipo="dia", luces=True):
    a, b, l, l2, v, v2, te, te2, su, bor = _PAL[tipo]; im = (cielo_dia() if tipo == "dia" else cielo("ocaso" if tipo == "tarde" else "noche")).copy(); pega(im, casas(5, 460, 84, {"tarde": "ocaso"}.get(tipo, tipo), (44, 74)), -30, 104); d = lapiz(im)
    def ladrillo(x0, y0, x1, y1): d.rectangle((x0, y0, x1, y1), fill=C[a], outline=C["ink"]); [d.line((x0 + 1, y, x1 - 1, y), fill=C[b]) for y in range(y0 + 7, y1, 7)]; d.rectangle((x1 - 6, y0 + 1, x1 - 1, y1), fill=C[b])
    def ojiva(x, y, w, h, on=True): d.polygon([(x - 2, y + h + 2), (x - 2, y + 7), (x + w // 2, y - 5), (x + w + 2, y + 7), (x + w + 2, y + h + 2)], fill=C[l], outline=C["ink"]); d.polygon([(x, y + h), (x, y + 8), (x + w // 2, y - 1), (x + w, y + 8), (x + w, y + h)], fill=C[v if on else "ink"]); d.line((x + w // 2, y, x + w // 2, y + h), fill=C[l]); d.line((x, y + h // 2, x + w, y + h // 2), fill=C[l])
    d.polygon([(28, 86), (44, 58), (340, 58), (358, 86)], fill=C[te], outline=C["ink"]); [d.line((x, 62, x - 4, 84), fill=C[te2]) for x in range(50, 350, 12)]; ladrillo(34, 84, 352, 186); d.rectangle((32, 82, 354, 88), fill=C[l], outline=C["ink"]); d.rectangle((34, 134, 352, 138), fill=C[l])
    for x in (46, 72, 196, 222, 304, 328): [ojiva(x, y, 14, 28, (x + y) % 3 or tipo != "tarde") for y in (98, 148)]
    P = [(94, 186), (94, 72), (104, 72), (104, 58), (114, 58), (114, 44), (124, 44), (124, 32), (146, 32), (146, 44), (156, 44), (156, 58), (166, 58), (166, 72), (176, 72), (176, 186)]; d.polygon(P, fill=C[a], outline=C["ink"]); [d.line((95 + max(0, (72 - y) * .7 if y < 72 else 0) + 2, y, 175 - max(0, (72 - y) * .7 if y < 72 else 0) - 2, y), fill=C[b]) for y in range(39, 184, 7)]; [d.rectangle((x, y, x + w, y + 3), fill=C[l], outline=C["ink"]) for x, y, w in ((92, 70, 14), (102, 56, 14), (112, 42, 14), (122, 30, 26), (144, 42, 14), (154, 56, 14), (164, 70, 14))]
    [ojiva(x, 62, 12, 26) for x in (114, 129, 144)]; [ojiva(x, 102, 12, 22) for x in (106, 129, 152)]; d.rectangle((98, 132, 172, 138), fill=C[l], outline=C["ink"])
    d.polygon([(110, 186), (110, 160), (135, 140), (160, 160), (160, 186)], fill=C[l2], outline=C["ink"]); d.polygon([(115, 186), (115, 162), (135, 146), (155, 162), (155, 186)], fill=C["choco"], outline=C["ink"]); d.line((135, 147, 135, 186), fill=C["ink"], width=2); [d.ellipse((x, 170, x + 3, 173), fill=C["gold"]) for x in (130, 138)]
    ladrillo(252, 40, 294, 186); d.polygon([(246, 42), (273, -18), (300, 42)], fill=C[te], outline=C["ink"]); d.line((273, -10, 254, 40), fill=C[te2], width=2); [d.polygon([(x, 42), (x + 5, 24), (x + 10, 42)], fill=C[l], outline=C["ink"]) for x in (246, 290)]; d.rectangle((248, 40, 298, 46), fill=C[l], outline=C["ink"]); [ojiva(266, y, 14, 26) for y in (96, 146)]
    d.ellipse((257, 52, 289, 84), fill=C[l], outline=C["ink"]); d.ellipse((260, 55, 286, 81), fill=C["white" if tipo == "dia" else "gold" if tipo == "tarde" else "cream"], outline=C["ink"]); [d.point((273 + 11 * math.cos(q * math.pi / 6), 68 + 11 * math.sin(q * math.pi / 6)), fill=C["ink"]) for q in range(12)]
    d.rectangle((0, 186, W, H), fill=C[su]); d.rectangle((0, 186, W, 189), fill=C[bor], outline=C["ink"]); r = random.Random(3); [d.arc((x, y, x + 9, y + 6), 180, 360, fill=C["brown" if tipo == "dia" else "ink" if tipo == "tarde" else "coal"]) for x, y in ((r.randrange(W), r.randrange(192, H)) for _ in range(90))]; return im


def ayunt(t, tipo="dia", hora=16.0):
    """Ayuntamiento de Köpenick; el portal está en x=135 y el reloj marca la hora."""
    im = _ayunt(tipo).copy(); pajaros(im, t) if tipo == "dia" else None; d = lapiz(im)
    for a, r, w in ((hora / 12, 7, 2), (hora % 1, 10, 1)): a = a * 2 * math.pi - math.pi / 2; d.line((273, 68, 273 + r * math.cos(a), 68 + r * math.sin(a)), fill=C["ink"], width=w)
    return im


@lru_cache(None)
def anuncios():
    """Columna de anuncios berlinesa."""
    c = capa(42, 104); d = lapiz(c); d.rectangle((5, 18, 36, 100), fill=C["cream"]); d.polygon([(2, 19), (39, 19), (30, 8), (11, 8)], fill=C["pine"]); d.ellipse((17, 1, 24, 9), fill=C["gold"]); d.rectangle((3, 94, 38, 102), fill=C["pine"]); [d.rectangle(q, fill=C[k], outline=C["ink"]) for q, k in (((7, 24, 24, 48), "red"), ((26, 24, 35, 40), "gold"), ((7, 52, 18, 72), "sky"), ((20, 50, 35, 74), "orange"), ((8, 76, 33, 90), "mint"))]; d.rectangle((31, 18, 36, 100), fill=C["sand"]); return contorno(c)


@lru_cache(None)
def _calle7(tipo):
    im = (cielo_dia() if tipo == "dia" else _gris() if tipo == "gris" else cielo(tipo)).copy(); pega(im, casas(41, 420, 150, tipo, (112, 142)), -14, 24); d = lapiz(im); s = {"dia": ("grey", "slate", "ice"), "gris": ("slate", "coal", "grey")}.get(tipo, ("coal", "ink", "slate")); d.rectangle((0, 172, W, H), fill=C[s[0]]); d.rectangle((0, 170, W, 176), fill=C[s[2]], outline=C["ink"]); [d.line((x, 171, x, 175), fill=C[s[1]]) for x in range(10, W, 24)]
    [d.arc((x + (y // 6 % 2) * 7, y, x + 11 + (y // 6 % 2) * 7, y + 8), 180, 360, fill=C[s[1]]) for y in range(180, H, 6) for x in range(-14, W, 14)]; return im


def calle7(t, tipo="dia", columna=True):
    im = _calle7(tipo).copy(); [pega(im, farola(tipo in ("ocaso", "noche")), x, 66) for x in (44, 300)]; pega(im, anuncios(), 330, 74) if columna else None; return im


@lru_cache(None)
def despacho7(abierta=False):
    """El despacho del alcalde: retrato del káiser, ventana a la izquierda y puerta a la derecha (hueco 292-352)."""
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); [d.line((x, 8, x, 126), fill=C["green"]) for x in range(6, W, 12)]; d.rectangle((0, 0, W, 8), fill=C["gold"]); d.rectangle((0, 122, W, 176), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 130, x + 38, 170), outline=C["choco"], width=2) for x in range(6, 280, 46)]; d.rectangle((0, 176, W, H), fill=C["choco"]); d.line((0, 176, W, 176), fill=C["ink"], width=2)
    d.rectangle((18, 22, 92, 112), fill=C["cream"], outline=C["ink"]); im.paste(cielo_dia().crop((0, 20, 64, 100)), (23, 27)); v = tejados(9, 120, 40, 0, "skin3", "choco", "gold", alt=(12, 26)); s = Image.new("RGBA", (64, 40), (0, 0, 0, 0)); pega(s, v, -10, 0); im.alpha_composite(s, (23, 67)); d = lapiz(im); d.line((55, 24, 55, 110), fill=C["cream"], width=3); d.line((20, 62, 90, 62), fill=C["cream"], width=3); d.rectangle((14, 110, 96, 116), fill=C["sand"], outline=C["ink"])
    k = kaiser().crop((14, 0, 106, 118)).resize((46, 59), Image.NEAREST); d.rectangle((160, 20, 222, 96), fill=C["gold"], outline=C["ink"]); d.rectangle((165, 25, 217, 91), fill=C["wine"], outline=C["tan"]); q = capa(50, 64); pega(q, k, 2, 5); im.alpha_composite(q, (167, 27))
    d = lapiz(im); d.rectangle((284, 18, 360, 178), fill=C["choco"], outline=C["ink"]); d.rectangle((292, 26, 352, 178), fill=C["gold" if abierta else "tan"], outline=C["ink"])
    if abierta: d.rectangle((294, 28, 350, 176), fill=C["peach"]); d.polygon([(292, 26), (306, 34), (306, 178), (292, 178)], fill=C["brown"], outline=C["ink"])
    else: [d.rectangle(q, outline=C["brown"], width=2) for q in ((299, 34, 345, 90), (299, 102, 345, 168))]; d.ellipse((340, 92, 347, 99), fill=C["gold"], outline=C["ink"])
    return im


@lru_cache(None)
def pasillo7():
    """Vestíbulo del ayuntamiento, con arcos y tres puertas."""
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); [d.line((x, 0, x, 172), fill=C["tan"]) for x in range(0, W, 16)]; d.rectangle((0, 0, W, 12), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 174, W, H), fill=C["brown"]); [d.polygon([(x, 175), (x + 24, 175), (x + 4 + (x - 192) // 5, H), (x - 26 + (x - 192) // 5, H)], fill=C["tan"]) for x in range(-30, W + 40, 48)]; d.line((0, 174, W, 174), fill=C["ink"], width=2)
    for x in (30, 156, 282): d.polygon([(x, 174), (x, 62), (x + 36, 30), (x + 72, 62), (x + 72, 174)], fill=C["skin3"], outline=C["ink"]); d.polygon([(x + 8, 174), (x + 8, 66), (x + 36, 42), (x + 64, 66), (x + 64, 174)], fill=C["choco"], outline=C["ink"]); d.line((x + 36, 43, x + 36, 174), fill=C["ink"], width=2); [d.ellipse((x + q, 116, x + q + 5, 121), fill=C["gold"]) for q in (27, 41)]
    return im


@lru_cache(None)
def tesoreria():
    """La oficina de la caja: ventanilla a la izquierda y caja fuerte a la derecha."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((x, 0, x, 130), fill=C["coal"]) for x in range(8, W, 16)]; d.rectangle((0, 0, W, 9), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 130, W, H), fill=C["choco"]); d.line((0, 130, W, 130), fill=C["ink"], width=2)
    for y in (40, 76): d.rectangle((10, y, 150, y + 4), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, y - 24, x + 12, y - 1), fill=C[("wine", "green", "blue", "tan")[(x // 16 + y) % 4]], outline=C["ink"]) or d.rectangle((x + 3, y - 18, x + 9, y - 12), fill=C["cream"]) for x in range(14, 142, 16)]
    return im


# ============ TREN ============
@lru_cache(None)
def _tren7(p):
    """Tren cortado por la mitad: tercera (bancos de tabla) a la izquierda y segunda (terciopelo) a la derecha."""
    c = capa(W, 170); d = lapiz(c); d.rectangle((0, 8, 232, 134), fill=C["sand"], outline=C["ink"], width=2); [d.line((x, 10, x, 132), fill=C["tan"]) for x in range(10, 230, 12)]; d.rectangle((246, 8, W + 2, 134), fill=C["wine"], outline=C["ink"], width=2); [d.line((x, 10, x, 132), fill=C["mag"]) for x in range(254, W, 14)]
    for x0, x1, k in ((-4, 236, "choco"), (242, W + 6, "choco")): d.rounded_rectangle((x0, 0, x1, 12), 4, fill=C[k], outline=C["ink"]); d.rectangle((x0, 132, x1, 142), fill=C["ink"]); d.line((x0, 134, x1, 134), fill=C["gold"])
    d.rectangle((232, 118, 246, 126), fill=C["slate"], outline=C["ink"])
    for x in (20, 74, 128, 182): d.rectangle((x, 28, x + 34, 66), fill=(0, 0, 0, 0), outline=C["choco"], width=3)
    d.rectangle((288, 26, 356, 70), fill=(0, 0, 0, 0), outline=C["gold"], width=3); d.polygon([(284, 24), (300, 24), (292, 72), (284, 72)], fill=C["red"], outline=C["ink"]); d.polygon([(360, 24), (344, 24), (352, 72), (360, 72)], fill=C["red"], outline=C["ink"])
    [d.rectangle((x, 104, x + 100, 110), fill=C["tan"], outline=C["ink"]) for x in (8, 122)]; [d.rectangle((x, 110, x + 5, 132), fill=C["tan"], outline=C["ink"]) for x in (14, 96, 128, 210)]; d.rectangle((256, 96, 372, 132), fill=C["red"], outline=C["ink"]); d.rectangle((256, 70, 270, 132), fill=C["red"], outline=C["ink"]); [d.ellipse((x, 100, x + 3, 103), fill=C["gold"]) for x in range(276, 370, 12)]
    for x in (34, 74, 170, 208, 280, 340): y = 152; d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=C["slate"], outline=C["ink"], width=3); [d.line((x, y, x + 11 * math.cos(q * 1.047 + p * .26), y + 11 * math.sin(q * 1.047 + p * .26)), fill=C["grey"]) for q in range(6)]; d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=C["ink"])
    return c


def tren7(t, v=1.0, dentro=None):
    """Compone paisaje, gente (dentro(capa)) y vagones cortados; el suelo de los vagones está en y=148."""
    im = cielo_dia().copy(); [pega(im, montes(5 + k, ("sky", "mint")[k], None, (30, 50)), -((t * v * (20 + 34 * k)) % 200) - 20, -46 + 14 * k) for k in range(2)]; d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["green"]); d.rectangle((0, 180, W, H), fill=C["slate"]); [d.rectangle((((k * 20 - t * v * 170) % (W + 40)) - 20, 184, ((k * 20 - t * v * 170) % (W + 40)) - 10, 189), fill=C["brown"]) for k in range(22)]; d.rectangle((0, 180, W, 183), fill=C["ice"], outline=C["ink"])
    [d.rectangle((((k * 130 - t * v * 170) % (W + 130)) - 60, 10, ((k * 130 - t * v * 170) % (W + 130)) - 56, 150), fill=C["choco"]) for k in range(4)]; y = 14 + (int(t * v * 7) % 2); g = _tren7(int(t * v * 14) % 24).copy(); dentro(g) if dentro else None; pega(im, g, 0, y); return im


@lru_cache(None)
def letrero(s, col="blue"): w = ancho(s) + 18; c = capa(w + 2, 24); d = lapiz(c); d.rectangle((1, 1, w, 21), fill=C["white"], outline=C[col], width=2); texto(c, w // 2 + 1, 7 + tilde(s), s, 8, col, None, True); return contorno(c)


# ============ BERLÍN ============
@lru_cache(None)
def garita():
    c = capa(34, 80); d = lapiz(c); d.rectangle((4, 16, 29, 77), fill=C["white"]); [d.polygon([(4, y), (29, y - 10), (29, y - 2), (4, y + 8)], fill=C["ink"]) for y in range(26, 78, 16)]; d.polygon([(1, 17), (16, 2), (32, 17)], fill=C["ink"]); d.pieslice((9, 26, 24, 42), 180, 360, fill=C["choco"]); d.rectangle((9, 34, 24, 77), fill=C["choco"]); return contorno(c)


@lru_cache(None)
def guardia_nueva():
    """El cuerpo de guardia del centro de Berlín, con seis columnas dóricas."""
    im = _gris().copy(); pega(im, casas(18, 440, 90, "gris", (50, 80)), -20, 92); d = lapiz(im); d.rectangle((46, 62, 338, 180), fill=C["ice"], outline=C["ink"]); [d.line((47, y, 337, y), fill=C["grey"]) for y in range(74, 180, 12)]; [d.rectangle((x, 46, x + 54, 180), fill=C["ice"], outline=C["ink"]) for x in (40, 290)]; [d.line((x, y, x + 53, y), fill=C["grey"]) for x in (41, 291) for y in range(58, 180, 12)]; d.rectangle((96, 78, 288, 172), fill=C["slate"], outline=C["ink"])
    d.polygon([(82, 56), (192, 18), (302, 56)], fill=C["white"], outline=C["ink"]); d.polygon([(110, 52), (192, 24), (274, 52)], fill=C["ice"], outline=C["grey"]); d.rectangle((82, 56, 302, 76), fill=C["white"], outline=C["ink"]); d.line((84, 62, 300, 62), fill=C["grey"]); d.rectangle((168, 104, 216, 172), fill=C["choco"], outline=C["ink"]); d.line((192, 105, 192, 171), fill=C["ink"], width=2)
    for k in range(6): x = 92 + k * 36; d.rectangle((x, 82, x + 18, 172), fill=C["white"], outline=C["ink"]); [d.line((x + q, 84, x + q, 171), fill=C["ice"]) for q in (5, 9, 13)]; d.rectangle((x - 3, 76, x + 21, 82), fill=C["white"], outline=C["ink"])
    d.rectangle((76, 172, 308, 178), fill=C["white"], outline=C["ink"]); d.rectangle((66, 178, 318, 184), fill=C["ice"], outline=C["ink"]); d.rectangle((0, 184, W, H), fill=C["slate"]); d.line((0, 184, W, 184), fill=C["ink"]); r = random.Random(6); [d.line((x, y, x + 14, y), fill=C["grey"]) for x, y in ((r.randrange(W), r.randrange(190, H)) for _ in range(26))]; [pega(im, garita(), x, 106) for x in (8, 340)]; return im


@lru_cache(None)
def telefono06(k=1, cuelga=True):
    """Teléfono de pared, de madera y con manivela. 52x84."""
    c = capa(54, 86); d = lapiz(c); d.rectangle((10, 4, 42, 82), fill=C["tan"], outline=C["ink"]); d.rectangle((13, 7, 39, 79), outline=C["brown"]); [d.ellipse((x, 10, x + 11, 21), fill=C["gold"], outline=C["ink"]) for x in (14, 27)]; d.polygon([(20, 38), (32, 38), (36, 52), (16, 52)], fill=C["ink"]); d.ellipse((14, 48, 38, 58), fill=C["slate"], outline=C["ink"]); d.line((43, 32, 50, 32), fill=C["grey"], width=2); d.line((50, 32, 50, 42), fill=C["grey"], width=2); d.rectangle((13, 66, 39, 72), fill=C["brown"])
    if cuelga: d.rectangle((3, 28, 9, 52), fill=C["ink"]); d.rectangle((1, 26, 11, 31), fill=C["ink"]); d.line((6, 52, 14, 62), fill=C["ink"])
    return amplia(contorno(c), k)


@lru_cache(None)
def tienda7(que):
    """Mostrador de ropavejero; que: abrigo | gorra | espuelas."""
    a, b = {"abrigo": ("brown", "choco"), "gorra": ("green", "pine"), "espuelas": ("mag", "dusk")}[que]; c = capa(122, 176); d = lapiz(c); d.rectangle((0, 0, 121, 175), fill=C[a], outline=C["ink"]); [d.line((x, 1, x, 126), fill=C[b]) for x in range(8, 120, 12)]; [d.polygon([(x, 1), (x + 20, 1), (x + 20, 14), (x + 10, 20), (x, 14)], fill=C["cream" if x // 20 % 2 else "red"], outline=C["ink"]) for x in range(1, 121, 20)]; d.rectangle((0, 128, 121, 175), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 124, 121, 131), fill=C["sand"], outline=C["ink"]); d.rectangle((10, 138, 111, 169), outline=C["brown"], width=2); return c


@lru_cache(None)
def abrigo7():
    c = capa(74, 92); d = lapiz(c); d.polygon([(22, 10), (52, 10), (66, 20), (72, 52), (62, 54), (58, 34), (60, 88), (14, 88), (16, 34), (12, 54), (2, 52), (8, 20)], fill=C["grey"], outline=C["ink"]); d.polygon([(44, 11), (52, 10), (66, 20), (72, 52), (62, 54), (58, 34), (60, 88), (46, 88)], fill=C["slate"]); d.rectangle((24, 4, 50, 12), fill=C["navy"], outline=C["ink"]); d.line((37, 12, 37, 88), fill=C["ink"]); [d.ellipse((x, y, x + 4, y + 4), fill=C["gold"]) for x in (28, 42) for y in (20, 34, 48)]; [d.rectangle((x, 14, x + 12, 18), fill=C["gold"], outline=C["tan"]) for x in (12, 50)]; return contorno(c)


@lru_cache(None)
def espuela():
    c = capa(62, 44); d = lapiz(c); d.arc((22, 4, 56, 38), 90, 270, fill=C["grey"], width=5); d.arc((22, 4, 56, 38), 180, 260, fill=C["white"], width=2); d.rectangle((38, 4, 56, 8), fill=C["grey"]); d.rectangle((38, 34, 56, 38), fill=C["grey"]); d.line((24, 21, 12, 21), fill=C["grey"], width=4); [d.line((11, 21, 11 + 9 * math.cos(q), 21 + 9 * math.sin(q)), fill=C["gold"], width=2) for q in [j * math.pi / 4 for j in range(8)]]; return contorno(c)


def bosque7(t):
    im = selva_pinos().copy(); d = lapiz(im); [d.point(((x * 47 + int(t * 9) * 3) % W, (x * 31 + int(t * 14) * 2) % 150), fill=C["gold"]) for x in range(16)]; return im


@lru_cache(None)
def selva_pinos():
    """Bosque de las afueras de Berlín, en otoño, con un charco."""
    im = degradado([(0, "slate"), (70, "peach"), (130, "cream")]).copy(); r = random.Random(7); d = lapiz(im)
    for capa_, (c1, c2, y0, h) in enumerate((("sky", "blue", 128, 96), ("green", "pine", 156, 140))):
        for k in range(16 - capa_ * 5): x = k * (26 + capa_ * 14) + r.randint(-6, 6); hh = h + r.randint(-18, 14); d.rectangle((x - 2, y0 - 16, x + 2, y0 + 4), fill=C["choco"]); [d.polygon([(x - w, y0 - 8 - q * hh // 4), (x + w, y0 - 8 - q * hh // 4), (x, y0 - 8 - q * hh // 4 - hh // 3)], fill=C[c1 if q % 2 else c2]) for q, w in enumerate((19 + capa_ * 6, 15 + capa_ * 5, 11 + capa_ * 3, 7 + capa_ * 2))]
    d.rectangle((0, 146, W, H), fill=C["brown"]); [d.line((x, y, x + r.randint(2, 6), y), fill=C[r.choice(("orange", "tan", "gold", "choco"))]) for x, y in ((r.randrange(W), r.randrange(148, H)) for _ in range(260))]; return im


@lru_cache(None)
def taller7():
    """El taller del zapatero de Wismar, de noche y con lámpara."""
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["choco"]) for x in range(0, W, 20)]; d.rectangle((0, 150, W, H), fill=C["choco"]); [d.line((192 + (x - 192) * .6, 151, x, H), fill=C["ink"]) for x in range(-100, 500, 36)]; d.rectangle((28, 28, 108, 104), fill=C["tan"], outline=C["ink"]); im.paste(cielo("noche").crop((60, 20, 130, 86)), (33, 33)); d = lapiz(im); d.line((68, 30, 68, 102), fill=C["tan"], width=4); d.line((30, 66, 106, 66), fill=C["tan"], width=4)
    for y in (52, 88): d.rectangle((250, y, 376, y + 5), fill=C["tan"], outline=C["ink"]); [d.polygon([(x, y - 1), (x, y - 14), (x + 6, y - 16), (x + 9, y - 8), (x + 19, y - 5), (x + 20, y - 1)], fill=C[("sand", "cream", "ink", "wine")[(x // 24 + y) % 4]], outline=C["ink"]) for x in range(256, 370, 24)]
    d.line((190, 0, 190, 22), fill=C["ink"], width=2); d.polygon([(170, 36), (178, 22), (202, 22), (210, 36)], fill=C["green"], outline=C["ink"]); d.ellipse((184, 33, 196, 43), fill=C["cream"]); return im


@lru_cache(None)
def sala7():
    """Sala del tribunal de Berlín, con escudo y corona."""
    im = tribunal().copy(); d = lapiz(im); d.polygon([(172, 34), (212, 34), (212, 58), (192, 80), (172, 58)], fill=C["white"], outline=C["gold"], width=3); d.polygon([(175, 37), (192, 37), (192, 56), (175, 56)], fill=C["ink"]); d.polygon([(192, 56), (209, 56), (192, 75)], fill=C["ink"]); d.polygon([(174, 32), (170, 14), (182, 22), (192, 10), (202, 22), (214, 14), (210, 32)], fill=C["gold"], outline=C["ink"]); [d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["red"]) for x, y in ((171, 14), (192, 10), (213, 14))]; return im


def calido(im, x=190, y=70, r=110): return luz(im, x, y, r, "ink", 260)


@lru_cache(None)
def banqueta():
    """Banco de zapatero con horma y herramientas."""
    c = capa(110, 56); d = lapiz(c); d.rectangle((2, 24, 107, 32), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 32, x + 6, 54), fill=C["tan"], outline=C["ink"]) for x in (10, 92)]; d.rectangle((50, 12, 56, 24), fill=C["grey"]); d.polygon([(40, 12), (40, 2), (52, 0), (56, 6), (76, 8), (78, 13)], fill=C["sand"], outline=C["ink"]); d.line((16, 23, 30, 12), fill=C["brown"], width=3); d.rectangle((26, 8, 36, 14), fill=C["grey"], outline=C["ink"]); [d.ellipse((x, 20, x + 3, 23), fill=C["gold"]) for x in (86, 92, 98)]; return contorno(c)


@lru_cache(None)
def carbonera():
    """Patio de carbón, gris."""
    im = _gris().copy(); pega(im, tejados(31, 460, 70, 0, "slate", "coal", "grey", alt=(20, 40)), -20, 96); d = lapiz(im); [d.rectangle((x, 60, x + 12, 150), fill=C["brown"], outline=C["ink"]) for x in (30, 80)]; [d.rectangle((x - 1, 56, x + 13, 60), fill=C["coal"]) for x in (30, 80)]; d.rectangle((0, 150, W, H), fill=C["coal"]); r = random.Random(5); d.polygon([(190, 176), (236, 104), (270, 84), (306, 78), (346, 100), (400, 170), (400, 180)], fill=C["ink"], outline=C["ink"])
    for _ in range(170):
        x = r.randint(196, 384); y = r.randint(84, 172); lim = 176 - max(0, min((x - 190) * 1.35, 96 if x < 320 else 96 - (x - 320) * .9))
        if y > lim: d.polygon([(x, y), (x + 5, y - 3), (x + 8, y + 2), (x + 3, y + 4)], fill=C[r.choice(("coal", "slate", "ink"))], outline=C["ink"])
    [d.line((x, y, x + 6, y), fill=C["ink"]) for x, y in ((r.randrange(W), r.randrange(178, H)) for _ in range(80))]; return im


# ============ COSAS ============
@lru_cache(None)
def taza7():
    c = capa(46, 32); d = lapiz(c); d.ellipse((1, 22, 44, 30), fill=C["ice"]); d.arc((30, 7, 43, 20), 270, 90, fill=C["white"], width=3); d.polygon([(7, 4), (35, 4), (31, 24), (11, 24)], fill=C["white"]); d.ellipse((7, 1, 35, 8), fill=C["white"], outline=C["grey"]); d.ellipse((10, 2, 32, 7), fill=C["choco"]); d.line((9, 13, 32, 13), fill=C["blue"], width=2); return contorno(c)


def vapor(im, x, y, t, k=1.0):
    d = lapiz(im)
    for j in range(3): [d.line((x + j * 8 + 3 * math.sin(t * 4 + j + q * .25), y - q, x + j * 8 + 3 * math.sin(t * 4 + j + q * .25) + 1, y - q), fill=C["white"]) for q in range(int(22 * k)) if (q + int(t * 12)) % 5 < 3]


@lru_cache(None)
def pato():
    c = capa(34, 30); d = lapiz(c); d.ellipse((2, 13, 27, 28), fill=C["gold"]); d.polygon([(2, 14), (8, 18), (4, 22)], fill=C["gold"]); d.ellipse((16, 2, 29, 16), fill=C["gold"]); d.polygon([(28, 8), (33, 10), (28, 13)], fill=C["orange"]); d.rectangle((23, 6, 25, 8), fill=C["ink"]); d.arc((7, 14, 20, 24), 20, 160, fill=C["sand"], width=2); return contorno(c)


@lru_cache(None)
def gesto7(k=0):
    """La mano que da permiso con dos dedos, con puño gris. 92x70."""
    c = capa(94, 72); d = lapiz(c); d.rectangle((1, 30, 34, 58), fill=C["grey"]); d.rectangle((26, 28, 36, 60), fill=C["navy"]); d.line((3, 31, 25, 31), fill=C["ice"]); d.polygon([(36, 32), (56, 28), (70, 34), (70, 54), (50, 60), (36, 56)], fill=C["white"], outline=C["ink"]); a = -18 * k
    for j, (x, y) in enumerate(((66, 34), (66, 42))): L = 24; q = math.radians(a - 8 + j * 4); d.line((x, y, x + L * math.cos(q), y + L * math.sin(q)), fill=C["ink"], width=9); d.line((x, y, x + L * math.cos(q), y + L * math.sin(q)), fill=C["white"], width=7)
    [d.rounded_rectangle((60, y, 72, y + 7), 3, fill=C["white"], outline=C["ink"]) for y in (47, 53)]; d.line((46, 30, 58, 18), fill=C["ink"], width=9); d.line((46, 30, 58, 18), fill=C["white"], width=7); return contorno(c)


@lru_cache(None)
def postal7(k=0, w=74, h=52):
    """Postales del capitán: 0 de capitán, 1 de zapatero, 2 el ayuntamiento, 3 los soldados."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"]); q = Image.new("RGBA", (w - 7, h - 7), C[("peach", "mint", "sky", "gold")[k % 4]])
    if k % 4 < 2: s = (capitan() if k % 4 == 0 else retrato("voigt")).crop((14, 0, 106, 100)); s = s.resize((int((h - 8) * .92), h - 8), Image.NEAREST); pega(q, s, (w - 7) // 2 - s.width // 2, 1)
    elif k % 4 == 2: s = _ayunt("dia").crop((80, 20, 310, 190)).resize((w - 7, h - 7), Image.NEAREST); q.paste(s, (0, 0))
    else: [pega(q, soldadito().crop((16, 20, 52, 102)).resize((18, 41), Image.NEAREST), x, h - 50) for x in (4, 24, 44)]
    c.alpha_composite(q, (4, 4)); d.rectangle((4, 4, w - 3, h - 3), outline=C["tan"]); return contorno(c)


@lru_cache(None)
def etiqueta(s, col="red", largo=0):
    """Etiqueta de precio con cordel; largo le añade papel."""
    w = ancho(s) + 16; c = capa(w + 20, 26 + largo); d = lapiz(c); d.line((1, 2, 14, 10), fill=C["cream"], width=2); d.polygon([(12, 11), (20, 4), (w + 16, 4), (w + 16, 20 + largo), (20, 20 + largo), (12, 14 + largo // 3)], fill=C["cream"], outline=C["ink"]); d.ellipse((16, 9, 20, 13), fill=C["ink"]); texto(c, 25, 9, s, 8, col, None); return contorno(c)


@lru_cache(None)
def puerta7(rot="PASAPORTES", abajo="EN EL OTRO EDIFICIO"):
    c = capa(200, 150); d = lapiz(c); d.rectangle((6, 6, 193, 148), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((18, 40, 181, 112), fill=C["ink"], outline=C["tan"], width=3); d.rectangle((22, 44, 178, 108), fill=C["coal"]); [d.rectangle((x, 44, x + 3, 108), fill=C["gold"]) for x in range(34, 176, 16)]; d.rectangle((10, 112, 190, 122), fill=C["sand"], outline=C["ink"]); d.rectangle((30, 12, 170, 34), fill=C["navy"], outline=C["gold"], width=2); texto(c, 101, 20, rot, 8, "gold", None, True)
    if abajo: d.rectangle((16, 62, 184, 90), fill=C["cream"], outline=C["red"], width=2); texto(c, 101, 73, abajo, 8, "red", None, True)
    return contorno(c)


@lru_cache(None)
def papel7(titulo, lineas=(), w=150, h=110, col="wine", pie=None):
    """Hoja oficial con águila en el membrete."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, h - 3, w, h), fill=C["sand"]); m = w // 2; d.polygon([(m - 9, 20), (m - 12, 8), (m - 6, 13), (m, 5), (m + 6, 13), (m + 12, 8), (m + 9, 20)], fill=C["gold"], outline=C["ink"]); texto(c, m + 1, 27, titulo, 8, col, None, True); d.line((10, 38, w - 9, 38), fill=C["tan"])
    for k, l in enumerate(lineas): texto(c, m + 1, 45 + k * 13, l, 8, "ink", None, True) if l else d.line((14, 49 + k * 13, w - 14 - k % 3 * 18, 49 + k * 13), fill=C["grey"])
    if pie: texto(c, m + 1, h - 15, pie, 8, "red", None, True)
    return contorno(c)


@lru_cache(None)
def gotico(titular, w=170, h=130, cab="BERLÍN 1906", foto=None):
    """Periódico alemán a columnas apretadas."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((6, 5, w - 5, 20), fill=C["ink"]); texto(c, w // 2 + 1, 9 + tilde(cab), cab, 8, "cream", None, True); [texto(c, w // 2 + 1, 27 + k * 12, l, 8, "ink", None, True) for k, l in enumerate(titular)]; y = 29 + 12 * len(titular); r = random.Random(len(titular) + w); n = 3 if w > 120 else 2; a = (w - 14) // n
    for j in range(n):
        x0 = 8 + j * a
        for yy in range(y, h - 6, 4):
            if foto is not None and j == 1 and yy < y + foto.height + 3: continue
            x = x0
            while x < x0 + a - 8: q = r.randint(2, 7); d.rectangle((x, yy, min(x + q, x0 + a - 6), yy + 1), fill=C["slate"]); x += q + 2
        if j: d.line((x0 - 3, y, x0 - 3, h - 6), fill=C["grey"])
    if foto is not None: c.alpha_composite(foto, (8 + a + (a - foto.width) // 2 - 2, y))
    return contorno(c)


@lru_cache(None)
def monton(tipo="oro", n=1.0):
    """Montaña de monedas o de carbón, 110x70."""
    c = capa(112, 74); d = lapiz(c); r = random.Random(4); P = sorted([(r.uniform(-1, 1), r.random()) for _ in range(220)], key=lambda q: -q[1])
    for u, v in P:
        y = 68 - 62 * v * n; w = 50 * (1 - v * .92); x = 56 + u * w
        if tipo == "oro": d.ellipse((x - 5, y - 3, x + 5, y + 3), fill=C["gold"], outline=C["tan"])
        else: d.polygon([(x - 6, y + 2), (x - 3, y - 4), (x + 4, y - 4), (x + 6, y + 1), (x, y + 4)], fill=C[r.choice(("ink", "coal", "slate"))], outline=C["ink"])
    return contorno(c)


@lru_cache(None)
def lapida7(lineas):
    c = capa(112, 116); d = lapiz(c); d.pieslice((6, 2, 105, 90), 180, 360, fill=C["grey"]); d.rectangle((6, 44, 105, 112), fill=C["grey"]); d.arc((10, 6, 100, 86), 185, 268, fill=C["ice"], width=2); [texto(c, 57, 34 + k * 16, l, 8, "ink", None, True) for k, l in enumerate(lineas)]; [d.polygon([(x, 114), (x + 3, 104 + x % 5), (x + 6, 114)], fill=C["green"]) for x in range(2, 108, 6)]; return contorno(c)


@lru_cache(None)
def estatua7(k=2):
    """La estatua de bronce del capitán, con su sable."""
    a = np.array(amplia(capito(), k)); m = {"ink": "ink", "navy": "pine", "coal": "pine", "grey": "green", "slate": "pine", "ice": "mint", "gold": "mint", "red": "pine", "white": "mint", "skin": "green", "skin2": "pine", "cream": "mint"}; o = a.copy()
    for q, z in m.items(): o[(a[..., :3] == np.array(C[q][:3])).all(-1) & (a[..., 3] > 0)] = C[z]
    return contorno(Image.fromarray(o))


@lru_cache(None)
def guardia_ing(paso=0, izq=False):
    """Guardia de Buckingham, con gorro de piel."""
    c = capa(60, 96); pega(c, figura("inglés", "anda" if paso else "pie", paso, sombrero=False), 2, 22); d = lapiz(c); cx, y = 28, 22; d.rounded_rectangle((cx - 9, y - 18, cx + 11, y + 12), 7, fill=C["ink"]); d.line((cx - 5, y - 12, cx - 5, y + 2), fill=C["coal"], width=3); c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def palacio():
    im = cielo_dia().copy(); d = lapiz(im); d.rectangle((10, 50, 374, 160), fill=C["cream"], outline=C["ink"]); d.rectangle((140, 40, 244, 160), fill=C["white"], outline=C["ink"]); d.polygon([(136, 41), (192, 20), (248, 41)], fill=C["white"], outline=C["ink"]); d.line((192, 20, 192, 2), fill=C["ink"]); d.rectangle((193, 1, 218, 15), fill=C["navy"], outline=C["ink"]); [d.line(q, fill=C["white"]) for q in ((194, 2, 217, 14), (194, 14, 217, 2))]; d.rectangle((204, 2, 207, 14), fill=C["white"]); d.rectangle((194, 6, 217, 10), fill=C["white"]); d.line((194, 8, 217, 8), fill=C["red"]); d.line((205, 2, 205, 14), fill=C["red"]); d.line((206, 2, 206, 14), fill=C["red"])
    for x in list(range(22, 132, 22)) + list(range(256, 366, 22)): [(d.rectangle((x, y, x + 12, y + 22), fill=C["blue"], outline=C["ink"]), d.line((x + 6, y, x + 6, y + 22), fill=C["cream"])) for y in (62, 98)]
    for x in range(148, 240, 18): d.rectangle((x, 48, x + 6, 124), fill=C["ice"], outline=C["grey"])
    d.pieslice((174, 124, 210, 164), 180, 360, fill=C["choco"]); d.rectangle((174, 143, 210, 160), fill=C["choco"]); d.rectangle((0, 160, W, H), fill=C["tan"]); verja(im, 118, (150, 234), "ink"); return im
