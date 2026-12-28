"""Madrid, década de 1870: gente, casas, teatros y coches de caballos."""
from epoca import *

GENTE.update({
    "larra": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("navy", "ink", "blue"), sombrero=None, perilla=1, corbata="wine"),
    "amadeo": dict(pelo="choco", pelo2="brown", traje="general", saco=("navy", "ink", "blue"), cuello="red", sombrero="corona", barba=1),
    "medico": dict(pelo="brown", pelo2="tan", traje="caballero", saco=("pine", "ink", "green"), sombrero="chistera", bigote=1, corbata="gold"),
    "saturnino": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("tan", "brown", "sand"), sombrero=None, bigote=1, gafas=1, corbata="green"),
    "abogado": dict(pelo="choco", pelo2="brown", traje="toga", saco=("coal", "ink", "slate"), sombrero="birrete", bigote=1),
    "juez": dict(pelo="grey", pelo2="ice", traje="toga", saco=("coal", "ink", "slate"), sombrero="birrete", patillas=1, gafas=1),
    "ministro": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("coal", "ink", "slate"), sombrero=None, bigote=1, patillas=1, corbata="red"),
    "cochero": dict(pelo="tan", pelo2="sand", traje="caballero", saco=("wine", "choco", "mag"), sombrero="chistera", patillas=1, corbata="white"),
    "bombin": dict(pelo="brown", pelo2="tan", traje="caballero", saco=("slate", "coal", "grey"), sombrero="bombin", bigote=1, corbata="red"),
    "obrero": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("blue", "navy", "sky"), sombrero="gorra", barba=1),
    "portero": dict(pelo="grey", pelo2="ice", traje="general", saco=("blue", "navy", "sky"), cuello="red", sombrero="gorra", bigote=1),
    "ponzi": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("tan", "brown", "sand"), sombrero="canotier", corbata="navy"),
    "pintor": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("pine", "ink", "green"), sombrero=None, bigote=1),
})
FIGURAS.update({
    "m1": ("brown", "tan", "slate", "brown", "bombin", "choco"), "m2": ("navy", "blue", "coal", "ink", "chistera", "ink"), "m3": ("pine", "green", "brown", "choco", "gorra", "tan"), "m4": ("wine", "mag", "choco", "ink", "bombin", "coal"),
    "m5": ("tan", "sand", "brown", "sand", "gorra", "slate"), "amadeo": ("navy", "blue", "cream", "choco", "corona", "gold"), "medico": ("pine", "green", "coal", "brown", "chistera", "ink"), "saturnino": ("tan", "sand", "brown", "ink", None, None),
    "abogado": ("coal", "slate", "ink", "choco", "birrete", "coal"), "juez": ("coal", "slate", "ink", "grey", "birrete", "coal"), "cochero": ("wine", "mag", "choco", "tan", "chistera", "ink"), "portero": ("blue", "sky", "navy", "grey", "gorra", "navy"), "larra": ("navy", "blue", "coal", "ink", "chistera", "ink"),
    "guardia": ("navy", "blue", "ink", "ink", "bicornio", "ink"),
})
DAMAS = {      # pelo, brillo, vestido (base, sombra, luz), adorno, cuello
    "baldomera": dict(pelo=("ink", "slate"), saco=("dusk", "ink", "mag"), adorno="peineta", cuello="encaje"),
    "varela": dict(pelo=("ink", "slate"), saco=("blue", "navy", "sky"), adorno="sombrero", cuello="encaje"),
    "vecina": dict(pelo=("brown", "tan"), saco=("green", "pine", "mint"), adorno="panuelo", cuello="chal"),
    "clienta": dict(pelo=("grey", "ice"), saco=("coal", "ink", "slate"), adorno="mantilla", cuello="encaje"),
    "adele": dict(pelo=("brown", "tan"), saco=("slate", "coal", "grey"), adorno=None, cuello="cruz"),
}


@lru_cache(3000)
def dama(quien, boca=0.0, parpado=False, mira=0, gesto="normal"):
    """Retrato de mujer de 120x140, con las mismas medidas que retrato()."""
    G = DAMAS[quien]; pe, pe2 = G["pelo"]; sa, s2, sl = G["saco"]; ad = G["adorno"]; cu = G["cuello"]; im = capa(120, 140); d = lapiz(im); p = lambda q, c: d.polygon(q, fill=C[c])
    if ad == "peineta":
        p([(46, 18), (36, 8), (42, 2), (60, 0), (78, 2), (84, 8), (74, 18)], "gold"); [d.line((60 + k * 3, 16, 60 + k * 6, 3), fill=C["tan"]) for k in (-3, -2, -1, 0, 1, 2, 3)]; d.line([(37, 8), (43, 3), (60, 1), (77, 3), (83, 8)], fill=C["cream"])
    if ad != "panuelo": d.ellipse((43, 8, 77, 32), fill=C[pe]); d.arc((47, 11, 72, 28), 190, 290, fill=C[pe2], width=2)
    d.ellipse((30, 18, 90, 76), fill=C[pe])
    for x in (29, 81):
        for k, y in enumerate((58, 69, 80)): d.ellipse((x + (k % 2), y, x + 10 + (k % 2), y + 13), fill=C[pe]); d.line((x + 3 + (k % 2), y + 3, x + 5 + (k % 2), y + 9), fill=C[pe2])
    # vestido
    p([(12, 140), (17, 118), (29, 107), (50, 98), (70, 98), (91, 107), (103, 118), (108, 140)], sa); p([(76, 100), (91, 107), (103, 118), (108, 140), (86, 140), (82, 116)], s2); d.line([(17, 119), (29, 108), (46, 100)], fill=C[sl])
    d.line([(38, 108), (44, 140)], fill=C[s2]); d.line([(82, 108), (76, 140)], fill=C["ink"]); [d.rectangle((59, y, 61, y + 2), fill=C["gold"]) for y in (117, 125, 133)]
    d.rectangle((52, 82, 68, 100), fill=C["skin2"]); p([(52, 88), (68, 84), (68, 91), (52, 97)], "skin3")
    if cu == "encaje":
        p([(49, 92), (71, 92), (73, 102), (47, 102)], "white"); [d.ellipse((60 + k * 6 - 4, 98 + (3 - abs(k)) * 2 - 2, 60 + k * 6 + 4, 106 + (3 - abs(k)) * 2 - 2), fill=C["white"]) for k in range(-3, 4)]; [d.point((60 + k * 6, 104 + (3 - abs(k)) * 2 - 3), fill=C["grey"]) for k in range(-3, 4)]; d.line((50, 94, 70, 94), fill=C["ice"])
        d.ellipse((54, 98, 66, 112), fill=C["gold"]); d.ellipse((56, 100, 64, 110), fill=C["wine"]); d.ellipse((58, 102, 62, 106), fill=C["cream"]); d.rectangle((58, 106, 62, 108), fill=C["cream"])
    elif cu == "chal":
        p([(12, 140), (17, 116), (32, 104), (48, 96), (60, 118), (72, 96), (88, 104), (103, 116), (108, 140), (76, 140), (60, 126), (44, 140)], "red"); p([(72, 96), (88, 104), (103, 116), (108, 140), (76, 140), (60, 126), (60, 118)], "wine"); [d.point([(x, y), (x + 1, y)], fill=C["cream"]) for x, y in ((24, 122), (34, 114), (30, 132), (44, 124), (84, 114), (92, 124), (98, 134), (78, 126))]
    else:
        p([(50, 94), (60, 104), (70, 94), (74, 100), (60, 112), (46, 100)], "white"); d.line([(48, 100), (60, 116), (72, 100)], fill=C["gold"]); d.rectangle((57, 114, 63, 134), fill=C["gold"]); d.rectangle((51, 119, 69, 125), fill=C["gold"]); d.line((58, 115, 58, 133), fill=C["cream"]); d.ellipse((57, 119, 63, 125), fill=C["red"])
    # cara
    p([(38, 38), (82, 38), (85, 58), (83, 72), (75, 85), (66, 92), (54, 92), (45, 85), (37, 72), (35, 58)], "skin"); p([(76, 38), (82, 38), (85, 58), (83, 72), (75, 85), (66, 92), (59, 92), (70, 83), (77, 68)], "skin2")
    if ad != "panuelo": p([(60, 26), (44, 28), (34, 40), (33, 62), (38, 58), (43, 47), (60, 38)], pe); p([(60, 26), (76, 28), (86, 40), (87, 62), (82, 58), (77, 47), (60, 38)], pe); d.line([(57, 32), (44, 37), (38, 48)], fill=C[pe2]); d.line([(63, 32), (76, 37), (82, 48)], fill=C[pe2]); d.line((60, 26, 60, 37), fill=C["skin3"])
    ey = 60; ce = {"grey": "slate"}.get(pe, pe)
    for s, ex in ((-1, 50), (1, 70)):
        if parpado is True or (parpado == "guiño" and s == 1): d.line([(ex - 5, ey), (ex - 3, ey + 2), (ex + 3, ey + 2), (ex + 5, ey)], fill=C["ink"])
        else:
            hh = 4 if gesto == "susto" else 3; d.rectangle((ex - 4, ey - hh + 1, ex + 4, ey + 3), fill=C["white"]); d.line((ex - 5, ey - hh, ex + 5, ey - hh), fill=C["ink"], width=2); d.line((ex + s * 5, ey - hh, ex + s * 7, ey - hh - 2), fill=C["ink"]); px = ex + mira * 2; d.rectangle((px - 1, ey - 1, px + 2, ey + 3), fill=C["choco"]); d.rectangle((px, ey, px + 1, ey + 2), fill=C["ink"]); d.point((px - 1, ey - 1), fill=C["white"])
        by = ey - 9 - (3 if gesto == "susto" else 0) - (2 if parpado == "guiño" and s < 0 else 0); a, b = {"normal": (0, 0), "pillo": (-1, 2), "susto": (1, -1), "pena": (2, -2), "firme": (-1, 2)}[gesto]; a, b = (a, b) if s < 0 else (b, a); d.line([(ex - 5, by + a + 1), (ex, by + (a + b) // 2 - 1), (ex + 5, by + b + 1)], fill=C[ce], width=2)
    p([(59, 61), (62, 61), (65, 71), (60, 74), (56, 71)], "skin2"); p([(59, 61), (61, 61), (60, 71), (57, 71)], "skin"); d.line((57, 73, 64, 73), fill=C["skin3"]); [d.ellipse((x - 4, 72, x + 4, 76), fill=C["blush"]) for x in (43, 77)]
    ab = int(round(cl(boca) * 5)); my = 81
    if ab >= 1: d.ellipse((54 + (ab > 3), my - 1, 66 - (ab > 3), my + ab), fill=C["red"]); d.line((57, my, 63, my), fill=C["white"])
    elif gesto == "pillo": d.line([(53, my), (56, my + 1), (64, my + 1), (68, my - 2)], fill=C["red"], width=2)
    elif gesto == "pena": d.line([(55, my + 2), (58, my), (62, my), (65, my + 2)], fill=C["red"], width=2)
    else: d.line((55, my + 1, 65, my + 1), fill=C["red"], width=2); d.point([(58, my - 1), (62, my - 1)], fill=C["red"])
    if quien not in ("vecina", "adele"): [d.ellipse((x - 2, 82, x + 2, 88), fill=C["gold"]) for x in (38, 82)]
    if ad == "sombrero":
        p([(28, 34), (36, 22), (60, 16), (86, 20), (96, 30), (70, 30), (44, 36)], "navy"); p([(42, 24), (46, 8), (74, 6), (80, 21)], "navy"); d.line([(29, 33), (37, 23), (60, 17), (85, 21)], fill=C["sky"]); p([(43, 18), (78, 15), (80, 21), (42, 25)], "sky"); p([(74, 18), (82, 2), (98, 0), (106, 10), (96, 8), (88, 14), (82, 22)], "white"); d.line([(78, 18), (86, 6), (98, 3)], fill=C["grey"])
        [d.point((x, y), fill=C["ink"]) for y in range(42, 78, 4) for x in range(36 + (y // 4 % 2) * 2, 86, 4)]
    elif ad == "panuelo":
        p([(30, 70), (29, 40), (38, 22), (60, 14), (82, 22), (91, 40), (90, 70), (82, 60), (79, 44), (60, 36), (41, 44), (38, 60)], "gold"); p([(82, 22), (91, 40), (90, 70), (82, 60), (79, 44), (72, 40)], "sand"); [d.rectangle((x, y, x + 1, y + 1), fill=C["wine"]) for x, y in ((36, 36), (46, 26), (58, 22), (70, 26), (82, 36), (33, 50), (86, 52), (52, 31), (66, 31))]; p([(30, 68), (38, 60), (44, 82), (60, 97), (76, 82), (82, 60), (90, 68), (80, 90), (60, 104), (40, 90)], "gold"); d.ellipse((54, 94, 66, 104), fill=C["sand"]); p([(56, 102), (48, 114), (58, 108)], "gold"); p([(64, 102), (72, 114), (62, 108)], "sand")
        p([(40, 46), (60, 37), (80, 46), (72, 44), (60, 41), (48, 44)], pe)
    elif ad == "mantilla":
        p([(20, 124), (22, 60), (34, 24), (60, 6), (86, 24), (98, 60), (100, 124), (88, 108), (89, 56), (78, 36), (60, 28), (42, 36), (31, 56), (32, 108)], "ink"); [d.point((x, y), fill=C["slate"]) for x, y in ((26, 70), (28, 84), (25, 98), (36, 30), (48, 20), (60, 14), (72, 20), (84, 30), (93, 70), (92, 84), (95, 98), (30, 50), (90, 50))]
    return contorno(im)


@lru_cache(3000)
def damita(quien="baldomera", pose="pie", paso=0, izq=False):
    """Cuerpo entero con polisón, 62x74. pose: pie | anda | senala | sentada | llora."""
    G = DAMAS[quien]; pe, pe2 = G["pelo"]; sa, s2, sl = G["saco"]; ad = G["adorno"]; im = capa(62, 74); d = lapiz(im); p = lambda q, c: d.polygon(q, fill=C[c]); cx = 30; y = paso % 2 if pose == "anda" else 0
    if pose == "sentada": p([(cx - 12, 44), (cx + 8, 44), (cx + 18, 52), (cx + 18, 71), (cx - 10, 71)], sa); d.line([(cx + 8, 45), (cx + 17, 53), (cx + 17, 70)], fill=C[sl]); [d.line((cx - 8, yy, cx + 17, yy), fill=C[s2]) for yy in (58, 65)]
    else:
        w = (0, 2, 0, -2)[paso % 4] if pose == "anda" else 0; p([(cx - 6, 38 + y), (cx + 6, 38 + y), (cx + 12 + w, 71), (cx - 20 - w, 71), (cx - 18, 52 + y), (cx - 13, 41 + y)], sa); p([(cx - 13, 41 + y), (cx - 5, 40 + y), (cx - 10, 71), (cx - 20 - w, 71), (cx - 18, 52 + y)], s2); d.ellipse((cx - 17, 39 + y, cx - 6, 51 + y), fill=C[sl]); d.ellipse((cx - 13, 42 + y, cx - 7, 48 + y), fill=C[sa]); d.line((cx + 5, 40 + y, cx + 11 + w, 70), fill=C[sl]); d.line((cx - 9, 62, cx + 10, 62), fill=C[sl]); d.line((cx - 9, 67, cx + 11, 67), fill=C[sl])
    p([(cx - 6, 27 + y), (cx + 7, 27 + y), (cx + 8, 33 + y), (cx + 5, 40 + y), (cx - 5, 40 + y), (cx - 7, 33 + y)], sa); d.line((cx - 6, 28 + y, cx - 5, 39 + y), fill=C[sl]); d.rectangle((cx - 1, 21 + y, cx + 4, 26 + y), fill=C["skin2"]); d.rectangle((cx - 3, 25 + y, cx + 6, 28 + y), fill=C["white" if G["cuello"] != "chal" else "red"])
    if ad == "peineta": p([(cx - 10, 8 + y), (cx - 13, 1 + y), (cx - 6, y), (cx - 3, 6 + y)], "gold")
    d.ellipse((cx - 12, 5 + y, cx - 3, 15 + y), fill=C[pe]); d.rectangle((cx - 4, 9 + y, cx + 8, 21 + y), fill=C["skin"]); d.rectangle((cx - 4, 20 + y, cx + 8, 22 + y), fill=C["skin2"]); d.pieslice((cx - 7, 3 + y, cx + 9, 17 + y), 180, 360, fill=C[pe]); d.rectangle((cx - 7, 9 + y, cx - 3, 21 + y), fill=C[pe]); d.point([(cx - 2, 5 + y), (cx, 5 + y)], fill=C[pe2])
    d.rectangle((cx + 5, 13 + y, cx + 6, 15 + y), fill=C["ink"]); d.point((cx + 1, 14 + y), fill=C["ink"]); d.line((cx + 5, 18 + y, cx + 7, 18 + y), fill=C["red"]); d.point((cx - 2, 20 + y), fill=C["gold"])
    if ad == "sombrero": d.rectangle((cx - 4, 1 + y, cx + 7, 6 + y), fill=C["navy"]); d.line((cx - 7, 7 + y, cx + 12, 7 + y), fill=C["navy"], width=2); p([(cx - 3, 4 + y), (cx - 12, y), (cx - 14, 6 + y), (cx - 6, 7 + y)], "white")
    elif ad == "panuelo": p([(cx - 8, 20 + y), (cx - 8, 7 + y), (cx - 2, 2 + y), (cx + 6, 3 + y), (cx + 9, 9 + y), (cx - 2, 9 + y), (cx - 2, 22 + y)], "gold")
    elif ad == "mantilla": p([(cx - 10, 36 + y), (cx - 9, 8 + y), (cx, 1 + y), (cx + 7, 3 + y), (cx + 9, 9 + y), (cx - 1, 9 + y), (cx - 3, 36 + y)], "ink")
    sx, sy = cx - 1, 30 + y
    if pose == "senala": d.line((sx, sy, sx + 17, sy - 3), fill=C[sl], width=4); d.rectangle((sx + 16, sy - 5, sx + 21, sy - 1), fill=C["skin"])
    elif pose == "sentada": d.line((sx, sy, sx + 4, sy + 10), fill=C[sl], width=4); d.line((sx + 4, sy + 10, sx + 13, sy + 8), fill=C[sl], width=4); d.rectangle((sx + 12, sy + 6, sx + 16, sy + 10), fill=C["skin"])
    elif pose == "llora": d.line((sx, sy, sx + 10, sy - 10), fill=C[sl], width=4); d.rectangle((sx + 5, sy - 18, sx + 12, sy - 11), fill=C["white"])
    else: d.line((sx, sy, sx + 5, sy + 11), fill=C[sl], width=4); d.rectangle((sx + 4, sy + 10, sx + 8, sy + 14), fill=C["skin"])
    im = contorno(im); return im.transpose(Image.FLIP_LEFT_RIGHT) if izq else im


_MUJ = (("wine", "mag", "ink"), ("green", "mint", "cream"), ("blue", "sky", "red"))


def cliente(k, pose="pie", paso=0, izq=False, **kw):
    """Vecinos de Madrid, siempre los mismos para cada k."""
    k %= 9
    if k in (1, 4, 7): return mujer(*_MUJ[k // 3], paso if pose == "anda" else 0, izq, pose == "viva")
    return figura(("m1", "", "m3", "m2", "", "m5", "m4", "", "obrero")[k] if k != 8 else "c1", pose, paso, izq, **kw)


def cola(im, t, x, y, n, paso=24, dir=-1, k0=0, bote=True, izq=False):
    """Fila de n personas que crece desde x hacia dir (-1 izquierda)."""
    for k in range(n - 1, -1, -1):
        xx = x + dir * paso * k
        if -60 < xx < im.width: pega(im, cliente(k + k0, izq=izq), xx, y - (1.5 * abs(math.sin(t * 5 + k * 1.7)) if bote else 0))


# ============ CASAS ============
_CASAS = dict(dia=((("peach", "sand"), ("cream", "sand"), ("sand", "tan"), ("blush", "wine"), ("orange", "tan")), "wine", "blue", "sky", "green", "ink"), ocaso=((("mag", "dusk"), ("orange", "wine"), ("tan", "brown"), ("wine", "choco")), "ink", "gold", "peach", "choco", "ink"),
              noche=((("navy", "ink"), ("dusk", "ink"), ("coal", "ink"), ("slate", "coal")), "ink", "gold", "peach", "ink", "ink"), gris=((("grey", "slate"), ("slate", "coal"), ("ice", "grey")), "coal", "navy", "slate", "coal", "ink"))


@lru_cache(None)
def casas(seed, w, h, tipo="dia", alt=(72, 108)):
    """Hilera de casas madrileñas con balcones de hierro."""
    r = random.Random(seed); im = capa(w, h); d = lapiz(im); x = -8; P, tej, vid, vid2, per, hie = _CASAS[tipo]; ant = None
    while x < w:
        aw = r.choice((47, 47, 64)); ah = r.randint(*alt); y = h - ah; par = r.choice([q for q in P if q != ant]); ant = par; ca, so = par
        d.rectangle((x, y, x + aw, h), fill=C[ca]); d.rectangle((x + aw - 5, y, x + aw, h), fill=C[so]); d.polygon([(x - 2, y), (x + 4, y - 9), (x + aw - 4, y - 9), (x + aw + 2, y)], fill=C[tej]); d.line((x - 2, y, x + aw + 2, y), fill=C["ink"]); [d.line((xx, y - 8, xx - 1, y - 2), fill=C["ink" if tipo != "dia" else "choco"]) for xx in range(x + 7, x + aw - 3, 6)]
        if r.random() < .6: q = x + r.randint(8, aw - 16); d.rectangle((q, y - 17, q + 6, y - 6), fill=C[so]); d.rectangle((q - 1, y - 18, q + 7, y - 16), fill=C["ink"])
        for wy in range(y + 7, h - 34, 27):
            for wx in range(x + 7, x + aw - 14, 17):
                on = tipo in ("dia", "gris") or r.random() < .45; d.rectangle((wx, wy, wx + 9, wy + 17), fill=C[vid if on else "ink"]); d.line((wx + 5, wy, wx + 5, wy + 17), fill=C[vid2 if on else "coal"]); d.rectangle((wx - 2, wy, wx - 1, wy + 17), fill=C[per]); d.rectangle((wx + 10, wy, wx + 11, wy + 17), fill=C[per]); d.line((wx - 3, wy + 10, wx + 12, wy + 10), fill=C[hie]); [d.line((q, wy + 10, q, wy + 18), fill=C[hie]) for q in range(wx - 3, wx + 13, 3)]; d.line((wx - 4, wy + 18, wx + 13, wy + 18), fill=C[hie], width=2)
        q = x + aw // 2 - 6; d.pieslice((q, h - 28, q + 12, h - 16), 180, 360, fill=C["ink"]); d.rectangle((q, h - 22, q + 12, h), fill=C["ink"]); d.rectangle((q + 2, h - 21, q + 10, h), fill=C[so if tipo != "dia" else "brown"])
        d.line((x + aw, y, x + aw, h), fill=C["ink"]); x += aw + 1
    return im


@lru_cache(None)
def cielo_dia(): return degradado([(0, "sky"), (70, "ice"), (150, "cream")])


@lru_cache(None)
def capilla(tipo="dia"):
    """La Capilla del Obispo, al fondo de la plaza de la Paja."""
    ca, so, te = dict(dia=("sand", "tan", "brown"), ocaso=("brown", "choco", "ink"), noche=("coal", "ink", "ink"), gris=("slate", "coal", "ink"))[tipo]; c = capa(100, 132); d = lapiz(c); d.rectangle((26, 46, 96, 130), fill=C[ca]); d.rectangle((84, 46, 96, 130), fill=C[so]); d.polygon([(22, 46), (34, 32), (88, 32), (100, 46)], fill=C[te]); d.rectangle((4, 24, 30, 130), fill=C[ca]); d.rectangle((23, 24, 30, 130), fill=C[so]); d.polygon([(2, 24), (17, 6), (32, 24)], fill=C[te]); d.line((17, 0, 17, 7), fill=C["gold"]); d.line((15, 2, 19, 2), fill=C["gold"])
    d.pieslice((10, 32, 22, 44), 180, 360, fill=C["ink"]); d.rectangle((10, 38, 22, 54), fill=C["ink"]); d.ellipse((13, 41, 19, 49), fill=C["gold"]); [d.rectangle((x, 40, x + 5, 52), fill=C[so]) for x in range(34, 84, 12)]
    for x in (40, 70): d.pieslice((x, 60, x + 12, 74), 180, 360, fill=C["ink"]); d.rectangle((x, 67, x + 12, 90), fill=C["ink"]); d.line((x + 6, 62, x + 6, 90), fill=C["wine"])
    d.pieslice((44, 96, 70, 122), 180, 360, fill=C[so]); d.rectangle((44, 109, 70, 130), fill=C[so]); d.pieslice((47, 99, 67, 119), 180, 360, fill=C["ink"]); d.rectangle((47, 109, 67, 130), fill=C["ink"]); [d.line((x, 24 + k * 14, x + 4, 24 + k * 14), fill=C[so]) for k in range(1, 8) for x in (6, 14)]; return contorno(c)


@lru_cache(None)
def teatrillo(tipo="dia", puerta="abierta", rotulo="CAJA DE IMPOSICIONES"):
    """El teatro de la plaza de la Paja con el letrero de la Caja. 176x140."""
    ca, so, te = dict(dia=("cream", "sand", "wine"), ocaso=("orange", "wine", "ink"), noche=("dusk", "navy", "ink"), gris=("ice", "grey", "coal"))[tipo]; c = capa(180, 142); d = lapiz(c); d.rectangle((6, 34, 173, 140), fill=C[ca]); d.rectangle((160, 34, 173, 140), fill=C[so]); d.polygon([(2, 35), (90, 4), (177, 35)], fill=C[te]); d.polygon([(26, 31), (90, 9), (153, 31)], fill=C[so]); d.rectangle((2, 34, 177, 39), fill=C[te])
    d.ellipse((74, 14, 88, 30), fill=C["white"]); d.point([(78, 20), (84, 20)], fill=C["ink"]); d.arc((77, 19, 85, 27), 20, 160, fill=C["ink"]); d.ellipse((92, 14, 106, 30), fill=C["gold"]); d.point([(96, 20), (102, 20)], fill=C["ink"]); d.arc((95, 23, 103, 30), 200, 340, fill=C["ink"])
    d.rectangle((5, 44, 174, 59), fill=C["ink"], outline=C["gold"]); texto(c, 90, 48, rotulo, 8, "gold", None, True)
    for x in (12, 42, 130, 160): d.rectangle((x - 2, 64, x + 7, 67), fill=C[so]); d.rectangle((x, 67, x + 5, 134), fill=C["white" if tipo == "dia" else ca]); d.line((x + 5, 67, x + 5, 134), fill=C[so]); d.rectangle((x - 2, 134, x + 7, 140), fill=C[so])
    for x in (22, 140): d.rectangle((x, 72, x + 16, 104), fill=C["brown"], outline=C["ink"]); d.rectangle((x + 2, 74, x + 14, 102), fill=C["peach"]); d.ellipse((x + 5, 78, x + 11, 84), fill=C["wine"]); d.polygon([(x + 4, 98), (x + 8, 84), (x + 12, 98)], fill=C["wine"])
    d.pieslice((58, 66, 120, 108), 180, 360, fill=C["ink"]); d.rectangle((58, 87, 120, 140), fill=C["ink"])
    if puerta == "abierta": d.rectangle((62, 92, 116, 140), fill=C["gold"]); d.pieslice((62, 70, 116, 108), 180, 360, fill=C["gold"]); d.polygon([(62, 82), (74, 88), (74, 140), (62, 140)], fill=C["wine"]); d.polygon([(116, 82), (104, 88), (104, 140), (116, 140)], fill=C["wine"])
    else: d.pieslice((61, 69, 117, 108), 180, 360, fill=C["wine"]); d.rectangle((61, 88, 117, 140), fill=C["wine"]); d.line((89, 70, 89, 140), fill=C["ink"], width=2); [d.rectangle((x, y, x + 18, y + 16), outline=C["choco"], width=2) for x in (66, 94) for y in (92, 114)]; d.rectangle((84, 112, 86, 116), fill=C["gold"]); d.rectangle((92, 112, 94, 116), fill=C["gold"])
    return contorno(c)


@lru_cache(None)
def _plaza(tipo, teatro, puerta):
    im = capa(680, H); base = 178; pega(im, casas(7, 680, 130, tipo), 0, base - 130); pega(im, capilla(tipo), 34, base - 130)
    if teatro: pega(im, teatrillo(tipo, puerta), 176, base - 140)
    a, b, e = dict(dia=("tan", "brown", "sand"), ocaso=("brown", "choco", "tan"), noche=("coal", "ink", "slate"), gris=("slate", "coal", "grey"))[tipo]; d = lapiz(im); d.rectangle((0, base, 680, H), fill=C[a]); d.line((0, base, 680, base), fill=C[e]); r = random.Random(4); [d.line((x, y, x + r.randint(3, 8), y), fill=C[b]) for x, y in ((r.randrange(680), r.randrange(base + 3, H)) for _ in range(200))]
    return im


def plaza(t, tipo="dia", cam=0, teatro=True, puerta="abierta"):
    """La plaza de la Paja: 680 px de ancho; cam es la columna de la izquierda."""
    im = {"dia": cielo_dia, "gris": lambda: _gris()}.get(tipo, lambda: cielo(tipo))().copy(); [pega(im, nube(k + 5, 100, dict(dia="white", ocaso="orange", noche="navy", gris="grey")[tipo]), (k * 150 + t * 5) % (W + 120) - 110 - cam * .1, 8 + k * 15) for k in range(3)]
    pega(im, _plaza(tipo, teatro, puerta), -cam, 0); return im


@lru_cache(None)
def _gris(): return degradado([(0, "slate"), (80, "grey"), (170, "ice")])


# ============ COCHES ============
@lru_cache(None)
def farola(on=True):
    c = capa(26, 112); d = lapiz(c); d.rectangle((11, 28, 14, 104), fill=C["ink"]); d.rectangle((8, 100, 17, 110), fill=C["ink"]); d.line((11, 30, 11, 100), fill=C["slate"]); d.polygon([(5, 10), (20, 10), (17, 28), (8, 28)], fill=C["gold" if on else "slate"], outline=C["ink"]); d.polygon([(4, 10), (12, 2), (21, 10)], fill=C["ink"]); d.rectangle((11, 14, 14, 26), fill=C["cream" if on else "coal"]); return c


@lru_cache(None)
def berlina(p=0, col="wine", luz_="mag", hueco="gold"):
    """Coche cerrado con farol; p gira las ruedas. 92x66."""
    c = capa(94, 68); d = lapiz(c); d.polygon([(10, 8), (66, 8), (72, 16), (70, 44), (58, 52), (22, 52), (8, 42)], fill=C[col]); d.rectangle((8, 4, 68, 10), fill=C["ink"]); d.line((10, 12, 66, 12), fill=C[luz_]); d.rectangle((28, 14, 50, 32), fill=C[hueco], outline=C["ink"], width=2); d.rectangle((28, 34, 50, 50), outline=C["ink"]); d.rectangle((46, 40, 48, 42), fill=C["gold"]); d.polygon([(70, 34), (90, 34), (90, 40), (72, 46)], fill=C["choco"]); d.rectangle((72, 20, 78, 34), fill=C["choco"]); d.rectangle((68, 12, 73, 20), fill=C["gold"])
    for x, r in ((20, 14), (76, 11)):
        y = 65 - r; d.ellipse((x - r, y - r, x + r, y + r), outline=C["ink"], width=4); d.ellipse((x - r + 1, y - r + 1, x + r - 1, y + r - 1), outline=C["tan"], width=2); [d.line((x, y, x + (r - 2) * math.cos(a + p * .26), y + (r - 2) * math.sin(a + p * .26)), fill=C["tan"]) for a in [k * math.pi / 3 for k in range(6)]]; d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["gold"])
    return contorno(c)


def coche(im, x, y, p=0, col="wine", luz_="mag", conduce="cochero", hueco="gold", izq=False):
    """Coche, cochero y caballo; (x, y) es la esquina superior izquierda de un conjunto de 170x88."""
    c = capa(172, 90); pega(c, caballo(p), 96, 32)
    if conduce: pega(c, figura(conduce, "sentado"), 54, -4)
    pega(c, berlina(p % 4, col, luz_, hueco), 0, 20); d = lapiz(c); d.line([(74, 30), (110, 44), (150, 42)], fill=C["ink"]) if conduce else None; pega(im, c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c, x, y)


# ============ INTERIORES ============
@lru_cache(None)
def rellano(tipo="noche"):
    """Dos puertas en un descansillo."""
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); d.rectangle((0, 0, W, 6), fill=C["brown"]); [d.line((x, 6, x, 108), fill=C["tan"]) for x in range(8, W, 16)]; d.rectangle((0, 108, W, 176), fill=C["green"]); d.line((0, 108, W, 108), fill=C["cream"]); d.line((0, 111, W, 111), fill=C["pine"]); [d.rectangle((x, 118, x + 40, 168), outline=C["pine"]) for x in range(4, W, 48)]
    for x, n in ((46, "1"), (270, "2")): d.rectangle((x - 6, 24, x + 74, 178), fill=C["choco"], outline=C["ink"]); d.rectangle((x, 30, x + 68, 178), fill=C["ink"]); d.rectangle((x + 8, 60, x + 60, 178), fill=C["dusk"]); d.polygon([(x, 30), (x + 14, 38), (x + 14, 178), (x, 178)], fill=C["brown"]); texto(im, x + 34, 11, n, 8, "gold", "ink", True)
    d.rectangle((0, 178, W, H), fill=C["cream"]); [d.polygon([(x + (y - 178) // 13 * 13, y), (x + 13 + (y - 178) // 13 * 13, y), (x + 13 + (y - 178) // 13 * 13, y + 13), (x + (y - 178) // 13 * 13, y + 13)], fill=C["wine"]) for y in (178, 191, 204) for x in range(-52, W, 26)]; d.line((0, 178, W, 178), fill=C["ink"]); return im


@lru_cache(None)
def despacho_juez():
    im = tribunal().copy(); d = lapiz(im); d.rectangle((160, 14, 224, 84), fill=C["gold"], outline=C["ink"]); d.rectangle((165, 19, 219, 79), fill=C["wine"]); d.polygon([(178, 34), (206, 34), (206, 52), (192, 66), (178, 52)], fill=C["cream"], outline=C["gold"]); d.rectangle((179, 35, 191, 48), fill=C["red"]); d.rectangle((193, 49, 205, 52), fill=C["red"]); d.polygon([(180, 32), (182, 24), (187, 29), (192, 22), (197, 29), (202, 24), (204, 32)], fill=C["gold"]); return im


@lru_cache(None)
def saca(s=None, col="sand", som="tan", k=1):
    c = capa(40, 44); d = lapiz(c); d.polygon([(12, 12), (28, 12), (38, 30), (34, 42), (6, 42), (2, 30)], fill=C[col]); d.polygon([(24, 12), (28, 12), (38, 30), (34, 42), (24, 42), (30, 30)], fill=C[som]); d.polygon([(9, 2), (16, 6), (20, 1), (24, 6), (31, 2), (28, 12), (12, 12)], fill=C[col]); d.rectangle((11, 11, 29, 14), fill=C["wine"])
    if s: texto(c, 20, 24, s, 8, "wine", None, True)
    return amplia(contorno(c), k)


@lru_cache(None)
def onza(r=26):
    """Onza de oro con busto."""
    c = capa(2 * r + 4, 2 * r + 4); d = lapiz(c); o = r + 1; d.ellipse((1, 1, 2 * r + 1, 2 * r + 1), fill=C["gold"]); d.arc((1, 1, 2 * r + 1, 2 * r + 1), 20, 200, fill=C["sand"], width=3); d.ellipse((6, 6, 2 * r - 4, 2 * r - 4), outline=C["tan"]); k = r / 26; p = [(o + a * k, o + b * k) for a, b in ((-8, 14), (-9, 4), (-6, -10), (2, -14), (8, -9), (9, -4), (12, 1), (8, 3), (8, 8), (3, 9), (4, 14))]; d.polygon(p, fill=C["sand"]); d.line(p[2:8], fill=C["tan"]); d.arc((5, 4, 2 * r - 5, 2 * r - 6), 200, 270, fill=C["cream"], width=2); return contorno(c)


@lru_cache(None)
def recibo(k=1, borra=0.0):
    """El recibo de la Caja, con la casa y el globo que cuentan que llevaba. 132x84."""
    c = capa(134, 86); d = lapiz(c); d.rectangle((1, 1, 132, 84), fill=C["cream"]); d.rectangle((4, 4, 129, 81), outline=C["wine"]); q = capa(134, 86); e = lapiz(q); texto(q, 67, 9, "CAJA DE", 8, "wine", None, True); texto(q, 67, 19, "IMPOSICIONES", 8, "wine", None, True)
    e.rectangle((14, 62, 38, 77), fill=C["peach"], outline=C["choco"]); e.polygon([(11, 62), (26, 54), (41, 62)], fill=C["wine"]); e.rectangle((23, 68, 29, 77), fill=C["choco"]); e.ellipse((20, 34, 32, 47), fill=C["sky"], outline=C["choco"]); e.line((26, 47, 26, 55), fill=C["choco"]); [e.line((50, y, 122, y), fill=C["grey"]) for y in (36, 42)]; texto(q, 84, 49, "100 REALES", 8, "ink", None, True); e.line([(70, 74), (76, 66), (82, 75), (90, 64), (96, 74), (108, 68), (118, 72)], fill=C["navy"], width=2)
    se_borra(c, q, 0, 0, 1 - borra); return amplia(contorno(c), k)


@lru_cache(None)
def caja_fuerte(abre=0):
    """abre: 0 cerrada, 1 abierta."""
    c = capa(150, 122); d = lapiz(c); d.rectangle((4, 4, 108, 110), fill=C["slate"]); d.rectangle((4, 4, 108, 8), fill=C["grey"]); d.rectangle((12, 14, 100, 102), fill=C["coal"], outline=C["ink"], width=2); [d.rectangle((x, 110, x + 14, 118), fill=C["ink"]) for x in (10, 88)]
    if abre: d.rectangle((16, 18, 96, 98), fill=C["ink"]); d.line((16, 60, 96, 60), fill=C["slate"], width=2); d.polygon([(100, 14), (142, 22), (142, 112), (100, 102)], fill=C["slate"], outline=C["ink"]); d.ellipse((112, 52, 130, 74), outline=C["gold"], width=3)
    else: d.rectangle((16, 18, 96, 98), fill=C["slate"]); d.ellipse((40, 40, 72, 72), fill=C["ink"], outline=C["gold"], width=3); [d.line((56, 56, 56 + 13 * math.cos(a), 56 + 13 * math.sin(a)), fill=C["gold"], width=2) for a in (0, 2.09, 4.19)]; d.rectangle((80, 50, 86, 64), fill=C["gold"])
    return contorno(c)


@lru_cache(None)
def palcos():
    """Sala del Teatro de la Zarzuela vista de frente: dos pisos de palcos. El de Baldomera es el hueco (148, 14)-(236, 92)."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im)
    for j, y in enumerate((8, 104)):
        for k in range(4 if j else 3):
            x = (24 if not j else -28) + k * 124 if not j else -30 + k * 118; w = 88
            d.rectangle((x, y + 26, x + w, y + 84), fill=C["ink"]); d.pieslice((x, y, x + w, y + 54), 180, 360, fill=C["ink"]); d.arc((x - 3, y - 3, x + w + 3, y + 57), 180, 360, fill=C["gold"], width=3); d.rectangle((x - 3, y + 26, x - 1, y + 84), fill=C["gold"]); d.rectangle((x + w + 1, y + 26, x + w + 3, y + 84), fill=C["gold"]); d.polygon([(x, y + 26), (x + 4, y + 8), (x + 22, y + 2), (x + 12, y + 34), (x, y + 60)], fill=C["red"]); d.polygon([(x + w, y + 26), (x + w - 4, y + 8), (x + w - 22, y + 2), (x + w - 12, y + 34), (x + w, y + 60)], fill=C["red"])
    return im


def baranda(im, j=0):
    d = lapiz(im); y = 78 if not j else 174; d.rectangle((0, y, W, y + 16), fill=C["cream"]); d.rectangle((0, y, W, y + 3), fill=C["gold"]); d.rectangle((0, y + 14, W, y + 17), fill=C["gold"]); [(d.ellipse((x, y + 5, x + 8, y + 12), outline=C["sand"], width=2), d.line((x + 12, y + 9, x + 20, y + 9), fill=C["sand"])) for x in range(4, W, 26)]


@lru_cache(None)
def plano_madrid():
    """Plano del centro con las tres sedes: Greda (286, 62), Cebada (112, 152), Paja (66, 92)."""
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); r = random.Random(21)
    P = [(30, 40), (150, 14), (300, 20), (356, 70), (340, 150), (250, 196), (120, 194), (40, 160)]; d.polygon(P, fill=C["cream"]); d.line(P + P[:1], fill=C["tan"], width=3); im2 = capa(); e = lapiz(im2); e.polygon(P, fill=C["ink"]); m = np.array(im2)[..., 3] > 0; cal = capa(); e = lapiz(cal)
    [e.line(q, fill=C["sand"], width=w) for q, w in (([(192, 100), (20, 80)], 5), ([(192, 100), (384, 92)], 6), ([(192, 100), (150, 0)], 4), ([(192, 100), (210, 0)], 4), ([(192, 100), (110, 216)], 5), ([(192, 100), (236, 216)], 5), ([(192, 100), (330, 180)], 4), ([(192, 100), (40, 20)], 4), ([(60, 90), (120, 160), (240, 170)], 3), ([(250, 98), (300, 60), (300, 0)], 3), ([(100, 40), (220, 50), (340, 40)], 3), ([(80, 130), (190, 140), (330, 130)], 3))]
    a, b = np.array(im), np.array(cal); a[(b[..., 3] > 0) & m] = b[(b[..., 3] > 0) & m]; im = Image.fromarray(a); d = lapiz(im); d.ellipse((184, 92, 200, 108), fill=C["peach"], outline=C["tan"]); d.rectangle((334, 60, 384, 150), fill=C["mint"]); [d.ellipse((x, y, x + 12, y + 10), fill=C["green"]) for x, y in ((338, 66), (354, 80), (366, 64), (344, 100), (362, 112), (340, 130), (368, 134))]; d.line([(6, 30), (14, 90), (8, 150), (30, 216)], fill=C["blue"], width=7); d.line([(6, 30), (14, 90), (8, 150), (30, 216)], fill=C["sky"], width=3); d.rectangle((26, 62, 44, 80), fill=C["ice"], outline=C["slate"])
    texto(im, 192, 80, "PUERTA DEL SOL", 8, "tan", None, True); texto(im, 240, 158, "MADRID", 16, "wine", "cream"); d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=5); return im


@lru_cache(None)
def auteuil():
    """Una casita con jardín a las afueras de París (en 1878 aún no hay torre)."""
    im = cielo_dia().copy(); [pega(im, nube(k, 100, "white"), 20 + k * 130, 10 + k * 12) for k in range(3)]; pega(im, tejados(33, 420, 60, 0, "sky", "blue", "ice", alt=(12, 26)), -10, 66); d = lapiz(im); d.pieslice((60, 74, 90, 108), 180, 360, fill=C["blue"]); d.rectangle((72, 62, 77, 76), fill=C["blue"]); pega(im, follaje(6, 420, 60, "green", "mint", 26), -10, 96); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["mint"]); d.line((0, 150, W, 150), fill=C["green"]); r = random.Random(3); [d.line((x, y, x + 2, y - 2), fill=C["green"]) for x, y in ((r.randrange(W), r.randrange(156, H)) for _ in range(90))]
    d.rectangle((228, 66, 348, 166), fill=C["cream"], outline=C["ink"]); d.rectangle((334, 67, 347, 165), fill=C["sand"]); d.polygon([(220, 66), (232, 28), (344, 28), (356, 66)], fill=C["slate"], outline=C["ink"]); [d.line((228 - k, 40 + k * 8, 349 + k, 40 + k * 8), fill=C["coal"]) for k in range(3)]; d.rectangle((306, 14, 318, 30), fill=C["wine"], outline=C["ink"])
    for x in (246, 288, 318): d.rectangle((x, 38, x + 14, 60), fill=C["cream"], outline=C["ink"]); d.rectangle((x + 3, 42, x + 11, 58), fill=C["blue"])
    for x in (238, 306): d.rectangle((x, 82, x + 22, 116), fill=C["blue"], outline=C["ink"]); d.line((x + 11, 82, x + 11, 116), fill=C["cream"]); d.rectangle((x - 8, 82, x - 1, 116), fill=C["sky"], outline=C["ink"]); d.rectangle((x + 23, 82, x + 30, 116), fill=C["sky"], outline=C["ink"]); d.rectangle((x - 2, 117, x + 24, 122), fill=C["brown"]); [d.ellipse((q, 113, q + 5, 118), fill=C["red"]) for q in range(x, x + 20, 6)]
    d.rectangle((274, 108, 298, 166), fill=C["wine"], outline=C["ink"]); d.ellipse((292, 136, 295, 139), fill=C["gold"]); return im
