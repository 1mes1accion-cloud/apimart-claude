"""París, Nueva York y Madrid hacia 1900: los Humbert, la gran caja fuerte, mansiones, andenes y juzgados (se apoya en lisboa.py)."""
from lisboa import *
from lisboa import _gris

GENTE.update({
    "padre": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("pine", "ink", "green"), sombrero="chistera", barba=1, corbata="wine"),
    "suegro": dict(tupe=1, pelo="grey", pelo2="ice", traje="caballero", saco=("coal", "ink", "slate"), sombrero=None, barba=1, bigote=1, gafas=1, corbata="red"),
    "frederic": dict(tupe=1, pelo="brown", pelo2="tan", traje="caballero", saco=("slate", "coal", "grey"), sombrero=None, perilla=1, corbata="green"),
    "fredericb": dict(pelo="brown", pelo2="tan", traje="caballero", saco=("slate", "coal", "grey"), sombrero="bombin", perilla=1, corbata="red"),
    "romain": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("tan", "brown", "sand"), sombrero="bombin", corbata="blue"),
    "emile": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("blue", "navy", "sky"), sombrero="chistera", corbata="gold"),
    "crawford": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("brown", "choco", "tan"), sombrero="chistera", corbata="gold"),
    "morgan": dict(pelo="ice", pelo2="white", traje="caballero", saco=("coal", "ink", "slate"), sombrero="calvo", bigote=1, corbata="wine"),
    "procurador": dict(pelo="sand", pelo2="gold", traje="toga", saco=("coal", "ink", "slate"), sombrero=None, gafas=1, bigote=1),
    "pouillet": dict(pelo="ice", pelo2="white", traje="toga", saco=("coal", "ink", "slate"), sombrero="birrete", barba=1, bigote=1),
    "waldeck": dict(tupe=1, pelo="tan", pelo2="sand", traje="toga", saco=("coal", "ink", "slate"), sombrero=None, bigote=1),
    "prestamista": dict(pelo="orange", pelo2="gold", traje="caballero", saco=("green", "pine", "mint"), sombrero="chistera", patillas=1, corbata="wine"),
    "prestab": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("brown", "choco", "tan"), sombrero="bombin", bigote=1, gafas=1, corbata="gold"),
    "prestac": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("dusk", "ink", "mag"), sombrero="chistera", barba=1, corbata="cream"),
    "duret": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("tan", "brown", "sand"), sombrero="canotier", bigote=1, gafas=1, corbata="red"),
    "hotelero": dict(pelo="orange", pelo2="gold", traje="caballero", saco=("wine", "choco", "mag"), sombrero=None, bigote=1, patillas=1, corbata="gold"),
    "acreedor": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("brown", "choco", "tan"), sombrero=None, bigote=1, corbata="sky"),
    "funcionario": dict(tupe=1, pelo="ink", pelo2="slate", traje="caballero", saco=("coal", "ink", "slate"), sombrero=None, bigote=1, corbata="white"),
    "cotarelo": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("navy", "ink", "blue"), sombrero=None, perilla=1, gafas=1, corbata="wine"),
    "cotarelob": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("navy", "ink", "blue"), sombrero="fieltro", gorra="coal", gorra2="ink", gorra3="slate", perilla=1, gafas=1, corbata="wine"),
    "abuelo": dict(pelo="ice", pelo2="white", traje="obrero", saco=("slate", "coal", "grey"), sombrero="gorra", bigote=1),
    "anticuario": dict(tupe=1, pelo="ice", pelo2="white", traje="caballero", saco=("mag", "dusk", "blush"), sombrero=None, gafas=1, perilla=1, corbata="gold"),
    "jf0": dict(pelo="grey", pelo2="ice", traje="toga", saco=("coal", "ink", "slate"), sombrero="birrete", patillas=1, gafas=1),
    "jf1": dict(pelo="ice", pelo2="white", traje="toga", saco=("coal", "ink", "slate"), sombrero="birrete", barba=1, bigote=1),
    "jf2": dict(pelo="choco", pelo2="brown", traje="toga", saco=("red", "wine", "blush"), sombrero="birrete", bigote=1, gafas=1),
    "gendarme": dict(pelo="brown", pelo2="tan", traje="militar", saco=("navy", "ink", "blue"), sombrero="plato", banda="red", bigote=1),
    "zapatero6": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("brown", "choco", "tan"), sombrero=None, bigote=1),
})
FIGURAS.update({
    "padre": ("pine", "green", "coal", "grey", "chistera", "choco"), "suegro": ("coal", "slate", "ink", "grey", None, None), "frederic": ("slate", "grey", "coal", "brown", None, None), "romain": ("tan", "sand", "brown", "ink", "bombin", "choco"), "emile": ("blue", "sky", "navy", "choco", "chistera", "ink"),
    "prestamista": ("green", "mint", "pine", "orange", "chistera", "ink"), "prestab": ("brown", "tan", "coal", "grey", "bombin", "choco"), "prestac": ("dusk", "mag", "coal", "ink", "chistera", "ink"), "duret": ("tan", "sand", "brown", "choco", "bombin", "sand"), "funcionario": ("coal", "slate", "ink", "ink", None, None),
    "cotarelob": ("navy", "blue", "coal", "grey", "fieltro", "coal"), "gendarme": ("navy", "blue", "ink", "brown", "plato", "navy"), "abuelo": ("slate", "grey", "brown", "ice", "gorra", "tan"), "jf0": ("coal", "slate", "ink", "grey", "birrete", "coal"), "cerrajero": ("blue", "sky", "navy", "orange", "gorra", "slate"),
    "crawford": ("brown", "tan", "choco", "grey", "chistera", "ink"), "novio": ("coal", "slate", "ink", "ink", "chistera", "ink"), "waldeck": ("coal", "slate", "ink", "tan", None, None), "sereno": ("brown", "tan", "choco", "grey", "gorra", "slate"),
})
DAMAS.update({
    "therese": dict(pelo=("choco", "brown"), saco=("mag", "dusk", "blush"), adorno=None, cuello="encaje"),
    "marie": dict(pelo=("orange", "gold"), saco=("green", "pine", "mint"), adorno=None, cuello="encaje"),
    "novia": dict(pelo=("orange", "gold"), saco=("white", "ice", "white"), adorno=None, cuello="encaje"),
    "abuela": dict(pelo=("ice", "white"), saco=("slate", "coal", "grey"), adorno=None, cuello="chal"),
    "tendera": dict(pelo=("brown", "tan"), saco=("blue", "navy", "sky"), adorno="panuelo", cuello="chal"),
})


# ============ PERSONAJES ============
@lru_cache(3000)
def teresa(boca=0.0, parpado=False, mira=0, gesto="normal", sombrero=True):
    """Thérèse con su sombrero de plumas y collar de perlas."""
    c = dama("therese", boca, parpado, mira, gesto).copy(); d = lapiz(c); [d.ellipse((60 + k * 5 - 2, 93 + (4 - abs(k)) - 2, 60 + k * 5 + 2, 93 + (4 - abs(k)) + 2), fill=C["white"], outline=C["grey"]) for k in range(-3, 4)]
    if not sombrero: return c
    p = lambda q, k: d.polygon(q, fill=C[k]); p([(8, 34), (22, 26), (60, 20), (98, 24), (112, 32), (98, 38), (60, 34), (22, 40)], "dusk"); p([(34, 28), (38, 10), (60, 5), (82, 9), (86, 27), (60, 24)], "dusk"); p([(62, 5), (82, 9), (86, 27), (70, 24)], "ink"); p([(35, 24), (60, 18), (85, 23), (86, 28), (60, 24), (34, 29)], "gold")
    for a, b, k in ((0, 0, "cream"), (9, 3, "blush")): d.line([(74 - a, 22), (80 - a, 8 + b), (94 - a, 2 + b), (108 - a, 8 + b), (112 - a, 18 + b)], fill=C[k], width=5); [d.line((84 - a + q * 5, 4 + b + q, 82 - a + q * 5, 12 + b + q), fill=C[k], width=2) for q in range(6)]
    d.ellipse((68, 17, 78, 27), fill=C["red"]); d.ellipse((71, 20, 75, 24), fill=C["gold"]); d.line([(9, 34), (23, 27), (58, 21)], fill=C["mag"]); return contorno(c)


@lru_cache(None)
def teresita(pose="pie", paso=0, izq=False):
    """Thérèse de cuerpo entero, 62x74, con el sombrero puesto."""
    c = damita("therese", pose, paso).copy(); d = lapiz(c); y = paso % 2 if pose == "anda" else 0; d.rectangle((20, 6 + y, 44, 8 + y), fill=C["dusk"], outline=C["ink"]); d.rectangle((26, 1 + y, 38, 6 + y), fill=C["dusk"]); d.line((26, 5 + y, 38, 5 + y), fill=C["gold"]); d.line([(28, 4 + y), (20, 1 + y), (14, 5 + y)], fill=C["cream"], width=2)
    return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def nina(paso=0, izq=False):
    """Thérèse de niña, con trenzas."""
    c = crio("mag", "choco", paso).copy(); d = lapiz(c); y = paso % 2; d.polygon([(10, 28 + y), (24, 28 + y), (28, 39), (7, 39)], fill=C["mag"], outline=C["ink"]); d.line((9, 38, 26, 38), fill=C["blush"]); d.line([(9, 14 + y), (6, 22 + y), (8, 26 + y)], fill=C["choco"], width=3); d.point((8, 26 + y), fill=C["red"]); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def mechon(izq=True, col="orange"):
    """Una patilla postiza."""
    c = capa(20, 42); d = lapiz(c); d.polygon([(2, 1), (8, 1), (9, 14), (16, 26), (17, 34), (11, 39), (4, 32), (1, 18)], fill=C[col]); [d.line(q, fill=C["gold"]) for q in ((4, 5, 5, 20), (7, 14, 11, 30), (4, 22, 9, 34))]; c = contorno(c); return c if izq else c.transpose(Image.FLIP_LEFT_RIGHT)


@lru_cache(2000)
def hermano(k, q=1, boca=0.0, parpado=False, mira=0, gesto="normal"):
    """Romain (0) o Émile (1). q: 0 a cara descubierta, 1 con patillas postizas, 2 con las patillas torcidas."""
    c = retrato(("romain", "emile")[k], boca, parpado, mira, gesto).copy()
    if q: a, dy = ((0, 0), (0, 0)) if q == 1 else ((28, -34), (6, 14)); pega(c, gira(mechon(True), a[0]), 30 - (q > 1) * 12, 46 + dy[0]); pega(c, gira(mechon(False), a[1]), 70, 46 + dy[1])
    return c


HER = lambda k, q=1: (lambda b, p, m, g: hermano(k, q, b, p, m, g))


@lru_cache(2000)
def crawford(k, boca=0.0, parpado=False, mira=0, gesto="normal"):
    """El millonario inventado: cada versión trae su bigote."""
    c = retrato("crawford", boca, parpado, mira, gesto).copy(); d = lapiz(c)
    if k == 0: d.polygon([(60, 74), (50, 74), (38, 68), (33, 72), (44, 80), (56, 80), (60, 77), (64, 80), (76, 80), (87, 72), (82, 68), (70, 74)], fill=C["ice"], outline=C["ink"])
    elif k == 1: d.polygon([(60, 74), (47, 76), (44, 96), (50, 100), (53, 82), (67, 82), (70, 100), (76, 96), (73, 76)], fill=C["orange"], outline=C["ink"])
    else: d.rectangle((52, 74, 68, 79), fill=C["ink"]); d.polygon([(54, 88), (66, 88), (60, 106)], fill=C["ink"]); d.line([(52, 76), (42, 72), (36, 64)], fill=C["ink"], width=2); d.line([(68, 76), (78, 72), (84, 64)], fill=C["ink"], width=2)
    return c


CRA = lambda k: (lambda b, p, m, g: crawford(k, b, p, m, g))


@lru_cache(2000)
def novia(boca=0.0, parpado=False, mira=0, gesto="firme", brazos=True):
    """La hermana, vestida de novia y de brazos cruzados."""
    c = dama("novia", boca, parpado, mira, gesto).copy(); v = capa(120, 140); d = lapiz(v); d.polygon([(28, 44), (32, 16), (60, 4), (88, 16), (92, 44), (112, 140), (90, 140), (88, 60), (78, 26), (60, 20), (42, 26), (32, 60), (30, 140), (8, 140)], fill=C["white"]); d.line([(30, 44), (34, 18), (60, 6)], fill=C["ice"], width=2)
    [d.ellipse((60 + k * 9 - 4, 15 + abs(k) * 3 - 4, 60 + k * 9 + 4, 15 + abs(k) * 3 + 4), fill=C["blush"]) for k in (-2, -1, 0, 1, 2)]; pega(c, contorno(v), 0, 0)
    if brazos: cruzados(c, "ice", "white")
    return c


def cruzados(c, col, luz_, y=112):
    """Brazos cruzados sobre un busto de 120x140."""
    d = lapiz(c); d.polygon([(16, y + 8), (30, y + 2), (92, y + 14), (90, y + 24), (30, y + 20)], fill=C[col], outline=C["ink"]); d.polygon([(104, y + 8), (90, y + 2), (28, y + 14), (30, y + 24), (90, y + 20)], fill=C[luz_], outline=C["ink"]); d.ellipse((22, y + 12, 36, y + 24), fill=C["skin"], outline=C["ink"]); return c


@lru_cache(None)
def traje_novio(flor=True, triste=False):
    """Un novio que no existe: chistera, frac y nadie dentro. 120x140."""
    c = retrato("funcionario").copy(); a = np.array(c); a[:88] = 0; c = Image.fromarray(a); d = lapiz(c); d.ellipse((42, 82, 78, 98), fill=C["ink"], outline=C["white"], width=2); s = np.array(retrato("prestac")); s[44:] = 0; s[41:, :14] = 0; s = Image.fromarray(s); pega(c, s.crop((14, 0, 106, 40)), 14, 40 if triste else 24)
    if flor: d = lapiz(c); d.ellipse((82, 112, 92, 122), fill=C["white"], outline=C["ink"]); d.ellipse((85, 115, 89, 119), fill=C["gold"])
    return contorno(c)


@lru_cache(None)
def ramo(mustio=False):
    c = capa(54, 66); d = lapiz(c); d.polygon([(16, 28), (38, 28), (29, 64), (25, 64)], fill=C["cream"], outline=C["ink"]); r = random.Random(4)
    for k, (x, y) in enumerate(((10, 18), (24, 8), (38, 16), (16, 28), (32, 26), (26, 18), (44, 26))): yy = y + (12 if mustio else 0); d.ellipse((x - 6, yy - 6, x + 6, yy + 6), fill=C[("brown", "tan", "choco") [k % 3] if mustio else ("red", "blush", "gold")[k % 3]], outline=C["ink"]); d.point((x, yy), fill=C["cream"])
    return contorno(c)


@lru_cache(None)
def abanico(k=1.0, r=46):
    """Abanico; k 0-1 lo abre."""
    c = capa(2 * r + 6, r + 16); d = lapiz(c); o = r + 3; n = 9; A = [math.pi * (.5 + (j / n - .5) * .92 * max(.08, k)) for j in range(n + 1)]; p = lambda a, q: (o - q * math.cos(a), r + 6 - q * math.sin(a))
    for j in range(n): d.polygon([p(A[j], r), p(A[j + 1], r), p(A[j + 1], r * .42), p(A[j], r * .42)], fill=C["wine" if j % 2 else "red"]); d.line([p(A[j], r - 5), p(A[j + 1], r - 5)], fill=C["gold"], width=2)
    [d.line([p(a, r * .5), (o, r + 6)], fill=C["cream"], width=2) for a in A]; d.ellipse((o - 3, r + 3, o + 3, r + 9), fill=C["gold"]); return contorno(c)


# ============ LA CAJA ============
@lru_cache(None)
def gran_caja(abre=0, sellos=0, cinta=False, gira_=0, carton=False):
    """La caja fuerte de los Humbert, 170x150. abre: 0 cerrada, 1 un dedo, 2 abierta. Hueco interior: (15, 15)-(107, 125), balda en y=70."""
    a, b, l = ("tan", "brown", "sand") if carton else ("navy", "ink", "blue"); c = capa(172, 152); d = lapiz(c)
    [d.polygon([(x, 134), (x + 20, 134), (x + 16, 147), (x + 4, 147)], fill=C["tan" if not carton else "brown"]) for x in (10, 92)]; d.rectangle((4, 6, 118, 134), fill=C[a]); d.rectangle((108, 6, 118, 134), fill=C[b]); d.rectangle((0, 1, 122, 9), fill=C["gold"]); d.rectangle((0, 7, 122, 9), fill=C["tan"]); d.line((5, 11, 5, 132), fill=C[l], width=2); d.rectangle((0, 130, 122, 136), fill=C["gold"]); d.rectangle((0, 134, 122, 136), fill=C["tan"])
    def puerta(P, w):
        d.rectangle(P, fill=C[a], outline=C["ink"]); x0, y0, x1, y1 = P; d.rectangle((x0 + 5, y0 + 5, x1 - 5, y1 - 5), outline=C["gold"], width=2); d.rectangle((x0 + 9, y0 + 9, x1 - 9, y1 - 9), outline=C[l])
        for x, y in ((x0 + 7, y0 + 7), (x1 - 7, y0 + 7), (x0 + 7, y1 - 7), (x1 - 7, y1 - 7)): d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=C["gold"], outline=C["ink"])
        cx, cy = (x0 + x1) // 2, 76; d.ellipse((cx - 19, cy - 19, cx + 19, cy + 19), fill=C[b], outline=C["gold"], width=3); g = gira_ * math.pi / 12; [d.line((cx, cy, cx + 23 * math.cos(g + q * 2 * math.pi / 5), cy + 23 * math.sin(g + q * 2 * math.pi / 5)), fill=C["gold"], width=4) for q in range(5)]; [d.ellipse((cx + 23 * math.cos(g + q * 2 * math.pi / 5) - 3, cy + 23 * math.sin(g + q * 2 * math.pi / 5) - 3, cx + 23 * math.cos(g + q * 2 * math.pi / 5) + 3, cy + 23 * math.sin(g + q * 2 * math.pi / 5) + 3), fill=C["red"], outline=C["ink"]) for q in range(5)]; d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=C["cream"], outline=C["ink"])
        for x in (cx - 24, cx + 24): d.ellipse((x - 7, 33, x + 7, 47), fill=C["cream"], outline=C["ink"]); d.line((x, 40, x + 4, 35), fill=C["red"]); d.point((x, 40), fill=C["ink"])
        d.rectangle((cx - 14, 108, cx + 14, 117), fill=C["gold"], outline=C["ink"]); [d.line((cx - 9, yy, cx + 9, yy), fill=C["brown"]) for yy in (111, 114)]
    if abre < 2:
        if abre: d.rectangle((13, 13, 26, 127), fill=C["gold"]); d.rectangle((13, 13, 18, 127), fill=C["cream"])
        puerta((13 + 12 * abre, 13, 109 + 3 * abre, 127), 0)
    else: d.rectangle((13, 13, 109, 127), fill=C["ink"], outline=C["gold"], width=2); d.rectangle((15, 70, 107, 73), fill=C["slate"]); d.polygon([(109, 13), (164, 24), (164, 138), (109, 127)], fill=C[a], outline=C["ink"]); d.polygon([(116, 22), (158, 31), (158, 129), (116, 119)], outline=C["gold"]); [d.rectangle((160, y, 169, y + 5), fill=C["grey"], outline=C["ink"]) for y in (44, 78, 112)]
    if cinta: d.line((2, 26, 118, 118), fill=C["ink"], width=11); d.line((2, 118, 118, 26), fill=C["ink"], width=11); d.line((2, 26, 118, 118), fill=C["red"], width=8); d.line((2, 118, 118, 26), fill=C["wine"], width=8)
    c = contorno(c)
    for k in range(sellos): x, y, g = ((36, 34, 12), (86, 38, -10), (61, 112, 6))[k]; s = lacre(14); pega(c, gira(s, g), x - 18, y - 18)
    return c


@lru_cache(None)
def cartela(s, col="red", w=None, t=8):
    """Cartel colgado de un cordón."""
    w = w or ancho(s, t) + 16; c = capa(w + 2, t + 28); d = lapiz(c); d.line([(12, 13), (w // 2, 1), (w - 12, 13)], fill=C["cream"], width=2); d.rectangle((1, 12, w, t + 26), fill=C["cream"], outline=C[col], width=2); texto(c, w // 2 + 1, 18, s, t, col, None, True); return contorno(c)


@lru_cache(None)
def palma6(izq=False):
    """Una mano que pide, 74x44."""
    c = capa(76, 46); d = lapiz(c); d.rectangle((1, 18, 18, 36), fill=C["mag"]); d.rectangle((14, 16, 20, 38), fill=C["white"]); d.polygon([(20, 18), (38, 14), (52, 16), (54, 30), (40, 36), (20, 34)], fill=C["skin"]); [d.rounded_rectangle((46, y, x, y + 6), 3, fill=C["skin"]) for x, y in ((70, 13), (74, 19), (72, 25), (64, 30))]; [d.line((52, y, x, y), fill=C["skin2"]) for x, y in ((68, 19), (70, 25), (62, 31))]
    d.polygon([(28, 18), (36, 4), (44, 3), (42, 12), (38, 20)], fill=C["skin"]); d.arc((26, 16, 50, 34), 20, 120, fill=C["skin2"]); c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def cuna6():
    c = capa(78, 62); d = lapiz(c); d.pieslice((40, 2, 76, 50), 180, 300, fill=C["mag"]); d.polygon([(4, 24), (74, 24), (66, 50), (12, 50)], fill=C["brown"]); [d.line((x, 26, x + 2, 48), fill=C["choco"]) for x in range(12, 68, 9)]; d.rectangle((6, 18, 50, 26), fill=C["white"]); d.ellipse((46, 8, 64, 26), fill=C["skin"]); d.point([(52, 17), (58, 17)], fill=C["ink"]); d.line((53, 21, 57, 21), fill=C["wine"]); d.arc((2, 34, 76, 60), 20, 160, fill=C["tan"], width=4); return contorno(c)


@lru_cache(None)
def cuaderno6(ls, titulo="CUADERNO", w=230, h=120, col="mag"):
    """Cuaderno abierto con renglones (texto, color)."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C[col], outline=C["ink"]); d.rectangle((6, 4, w - 5, h - 5), fill=C["cream"]); texto(c, w // 2 + 1, 12, titulo, 8, col, None, True); d.line((12, 24, w - 12, 24), fill=C[col])
    for k in range((h - 40) // 16): d.line((12, 44 + k * 16, w - 12, 44 + k * 16), fill=C["ice"])
    for k, (l, q) in enumerate(ls): texto(c, 14, 34 + k * 16, l, 8, q, None)
    return contorno(c)


def vuelan(im, sp, t, t0, A, B, n=8, paso=.2, alto=46, d=.7, giro_=160):
    """n copias que saltan de A a B en arco, una cada paso segundos."""
    for k in range(n):
        q = (t - t0 - k * paso) / d
        if 0 <= q < 1: s = gira(sp, giro_ * q + k * 40); pega(im, s, A[0] + (B[0] - A[0]) * q - s.width // 2, A[1] + (B[1] - A[1]) * q - alto * 4 * q * (1 - q) - s.height // 2)


# ============ CASAS Y CALLES ============
@lru_cache(None)
def _mansion(tipo):
    N = tipo == "noche"; im = (cielo("noche") if N else _gris() if tipo == "gris" else cielo_dia()).copy(); a, b, l, v, te = ("slate", "coal", "grey", "gold", "ink") if N else ("grey", "slate", "ice", "navy", "coal") if tipo == "gris" else ("cream", "sand", "white", "blue", "slate"); d = lapiz(im)
    pega(im, tejados(17, 460, 90, 0, "coal" if N else "sky", "ink" if N else "blue", "gold" if N else "ice", alt=(26, 54)), -20, 88); d = lapiz(im); d.rectangle((56, 60, 328, 178), fill=C[a], outline=C["ink"]); d.rectangle((312, 61, 327, 177), fill=C[b]); d.polygon([(48, 60), (70, 20), (314, 20), (336, 60)], fill=C[te], outline=C["ink"]); [d.line((66 - k * 4, 30 + k * 8, 318 + k * 4, 30 + k * 8), fill=C["coal" if te == "slate" else "ink"]) for k in range(3)]; d.rectangle((64, 15, 320, 20), fill=C["gold"], outline=C["ink"])
    d.rectangle((46, 58, 338, 64), fill=C[l], outline=C["ink"]); d.rectangle((52, 114, 332, 118), fill=C[l], outline=C["ink"])
    for x in (84, 130, 242, 288): d.pieslice((x - 3, 26, x + 21, 46), 180, 360, fill=C[l]); d.rectangle((x - 3, 36, x + 21, 56), fill=C[l], outline=C["ink"]); d.rectangle((x + 2, 36, x + 16, 55), fill=C[v]); d.line((x + 9, 36, x + 9, 55), fill=C[l])
    for x in (74, 116, 248, 290):
        for y in (72, 126): d.rectangle((x - 3, y - 3, x + 21, y + 36), fill=C[l], outline=C["ink"]); d.rectangle((x, y, x + 18, y + 34), fill=C[v]); d.line((x + 9, y, x + 9, y + 34), fill=C[l]); d.line((x, y + 12, x + 18, y + 12), fill=C[l]); d.rectangle((x - 5, y + 32, x + 23, y + 35), fill=C["ink"])
    d.rectangle((162, 60, 222, 178), fill=C[l], outline=C["ink"]); d.polygon([(156, 62), (192, 36), (228, 62)], fill=C[l], outline=C["ink"]); d.ellipse((184, 45, 200, 59), fill=C["gold"], outline=C["ink"]); d.rectangle((174, 72, 210, 106), fill=C[v], outline=C["ink"]); d.line((192, 72, 192, 106), fill=C[l], width=2); d.rectangle((168, 104, 216, 109), fill=C["ink"]); [d.line((x, 96, x, 106), fill=C["ink"]) for x in range(170, 216, 5)]
    d.pieslice((172, 122, 212, 160), 180, 360, fill=C["choco"]); d.rectangle((172, 141, 212, 178), fill=C["choco"]); d.line((192, 123, 192, 178), fill=C["ink"], width=2); [d.ellipse((x, 152, x + 4, 156), fill=C["gold"]) for x in (185, 196)]; d.rectangle((0, 178, W, H), fill=C["coal" if N else "slate" if tipo == "gris" else "tan"]); d.line((0, 178, W, 178), fill=C["ink"]); return im


def mansion(t, tipo="dia", reja=True):
    im = _mansion(tipo).copy(); pajaros(im, t) if tipo == "dia" else None
    if reja: verja(im)
    return im


def verja(im, y=138, hueco=(156, 228), col="ink"):
    d = lapiz(im)
    for x in range(2, W, 8):
        if hueco[0] < x < hueco[1]: continue
        d.line((x, y, x, 186), fill=C[col], width=2); d.polygon([(x - 2, y), (x + 3, y), (x, y - 6)], fill=C["gold"])
    for a, b in ((0, hueco[0]), (hueco[1], W)): d.rectangle((a, y + 6, b, y + 8), fill=C[col]); d.rectangle((a, 178, b, 181), fill=C[col])
    for x in hueco: d.rectangle((x - 5, y - 12, x + 5, 188), fill=C["cream"], outline=C["ink"]); d.ellipse((x - 6, y - 24, x + 6, y - 12), fill=C["gold"], outline=C["ink"])
    return im


@lru_cache(None)
def castillo6(k=1):
    """Un castillo francés, pequeño, para nubes de humo y viñetas. 110x84."""
    c = capa(112, 86); d = lapiz(c); d.rectangle((20, 40, 92, 82), fill=C["cream"]); d.rectangle((80, 40, 92, 82), fill=C["sand"])
    for x in (6, 84): d.rectangle((x, 30, x + 22, 82), fill=C["white"], outline=C["ink"]); d.polygon([(x - 4, 31), (x + 11, 4), (x + 26, 31)], fill=C["blue"], outline=C["ink"]); d.rectangle((x + 8, 42, x + 14, 54), fill=C["navy"])
    d.polygon([(26, 40), (36, 22), (76, 22), (86, 40)], fill=C["slate"], outline=C["ink"]); [d.rectangle((x, 48, x + 8, 60), fill=C["navy"]) for x in (36, 52, 68)]; d.pieslice((48, 62, 64, 78), 180, 360, fill=C["choco"]); d.rectangle((48, 70, 64, 82), fill=C["choco"]); d.line((17, 4, 17, 0), fill=C["ink"]); d.rectangle((17, 0, 25, 3), fill=C["red"]); c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def salon_h(luz_="gold"):
    """El salón de los Humbert: terciopelo, molduras doradas y suelo de tarima."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.rectangle((x, 14, x + 82, 140), outline=C["mag"], width=2) for x in range(6, W, 94)]; [d.rectangle((x + 5, 19, x + 77, 135), outline=C["tan"]) for x in range(6, W, 94)]; d.rectangle((0, 0, W, 8), fill=C["gold"]); d.rectangle((0, 9, W, 10), fill=C["tan"]); d.rectangle((0, 150, W, 156), fill=C["gold"]); d.rectangle((0, 156, W, H), fill=C["brown"]); [d.line((192 + (x - 192) * .6, 157, x, H), fill=C["choco"]) for x in range(-60, 460, 26)]
    for x in (47, 330): d.rectangle((x - 2, 44, x + 2, 74), fill=C["gold"]); [d.line((x, 64, x + q, 54), fill=C["gold"], width=2) for q in (-16, 16)]; [d.rectangle((x + q - 2, 42, x + q + 2, 54), fill=C["cream"]) for q in (-16, 0, 16)]
    return im


def velas(im, t, xs=(47, 330)):
    d = lapiz(im)
    for x0 in xs:
        for q in (-16, 0, 16): x = x0 + q; h = 6 + 2 * math.sin(t * 9 + x); d.ellipse((x - 2, 40 - h, x + 2, 42), fill=C["gold"]); d.ellipse((x - 1, 40 - h / 2, x + 1, 41), fill=C["white"])
    return im


@lru_cache(None)
def alcoba_h():
    """El dormitorio, con la cama a la izquierda y sitio para la caja a la derecha."""
    im = pared("pine", "green").copy(); d = lapiz(im); d.rectangle((0, 0, W, 6), fill=C["gold"]); d.rectangle((14, 78, 22, 176), fill=C["brown"], outline=C["ink"]); d.rectangle((14, 116, 150, 158), fill=C["cream"], outline=C["ink"]); d.rectangle((14, 130, 150, 172), fill=C["red"], outline=C["ink"]); d.rectangle((14, 134, 150, 138), fill=C["gold"]); d.rounded_rectangle((24, 104, 62, 126), 6, fill=C["white"], outline=C["ink"]); d.rectangle((146, 100, 154, 180), fill=C["brown"], outline=C["ink"])
    d.polygon([(0, 8), (164, 8), (164, 22), (0, 22)], fill=C["red"], outline=C["ink"]); [d.pieslice((x, 14, x + 20, 32), 0, 180, fill=C["gold"]) for x in range(0, 160, 20)]; d.polygon([(0, 22), (22, 22), (16, 70), (22, 116), (0, 170)], fill=C["wine"], outline=C["ink"]); d.polygon([(146, 22), (164, 22), (166, 60), (156, 96), (150, 60)], fill=C["wine"], outline=C["ink"]); return im


@lru_cache(None)
def granja():
    """La casa del padre, cerca de Toulouse."""
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); r = random.Random(8); [d.line((x, y, x + r.randint(3, 12), y), fill=C["tan"]) for x, y in ((r.randrange(W), r.randrange(20, 150)) for _ in range(90))]
    d.rectangle((246, 34, 340, 112), fill=C["brown"], outline=C["ink"]); v = degradado([(0, "sky"), (40, "ice"), (70, "cream")]).copy(); pega(v, montes(3, "mint", None, (20, 34)), -10, -86); d2 = lapiz(v); d2.rectangle((0, 62, W, H), fill=C["green"]); [d2.line((x, 62, x - 20 + x // 4, 80), fill=C["mint"]) for x in range(0, 110, 12)]; im.paste(v.crop((0, 0, 82, 66)), (252, 40)); d = lapiz(im); d.rectangle((291, 40, 295, 106), fill=C["brown"]); d.rectangle((252, 70, 334, 73), fill=C["brown"]); d.rectangle((240, 112, 346, 119), fill=C["tan"], outline=C["ink"])
    [d.rectangle((0, y, W, y + 11), fill=C["brown"], outline=C["choco"]) for y in (0,)]; [d.polygon([(x, 11), (x + 14, 11), (x + 10, 28), (x + 4, 28)], fill=C["choco"]) for x in range(20, W, 84)]; d.rectangle((0, 156, W, H), fill=C["tan"]); d.line((0, 156, W, 156), fill=C["ink"]); [d.line((x, y, x + 60, y), fill=C["brown"]) for y in (168, 182, 198) for x in range((y % 5) * 16 - 40, W, 84)]
    d.rectangle((14, 62, 92, 158), fill=C["grey"], outline=C["ink"]); d.rectangle((8, 56, 98, 66), fill=C["brown"], outline=C["ink"]); d.rectangle((28, 92, 78, 158), fill=C["ink"]); [d.rectangle((30 + k * 12, 146 + k % 2 * 4, 52 + k * 8, 152 + k % 2 * 4), fill=C["choco"]) for k in range(3)]; [d.line((x, y, x + 12, y), fill=C["slate"]) for x, y in ((16, 76), (30, 84), (74, 76), (82, 100), (16, 110), (80, 130), (16, 140))]; return im


def fuego(im, x, y, t, k=1.0):
    d = lapiz(im)
    for j in range(5): h = k * (16 + 7 * math.sin(t * 9 + j * 1.7)); xx = x + j * 8 * k; d.polygon([(xx - 6 * k, y), (xx, y - h), (xx + 6 * k, y)], fill=C["orange"]); d.polygon([(xx - 3 * k, y), (xx, y - h * .55), (xx + 3 * k, y)], fill=C["gold"])


@lru_cache(None)
def ultramarinos():
    """Tienda con baldas, tarros y quesos; el mostrador se dibuja aparte."""
    im = Image.new("RGBA", (W, H), C["green"]); d = lapiz(im); [d.line((x, 0, x, H), fill=C["pine"]) for x in range(0, W, 16)]; r = random.Random(12)
    for y in (44, 88, 132):
        d.rectangle((0, y, W, y + 6), fill=C["brown"], outline=C["ink"]); x = 8
        while x < W - 20:
            k = r.randrange(4); c = r.choice(("red", "gold", "cream", "sky", "orange", "mint"))
            if k == 0: d.rectangle((x, y - 22, x + 14, y - 1), fill=C["ice"], outline=C["ink"]); d.rectangle((x + 1, y - 14, x + 13, y - 2), fill=C[c]); d.rectangle((x + 2, y - 26, x + 12, y - 22), fill=C["brown"], outline=C["ink"]); x += 21
            elif k == 1: d.pieslice((x, y - 18, x + 30, y + 16), 180, 360, fill=C["gold"], outline=C["ink"]); [d.ellipse((x + q, y - 8 - q % 3, x + q + 4, y - 4 - q % 3), fill=C["sand"]) for q in (6, 14, 21)]; x += 36
            elif k == 2: d.rectangle((x, y - 18, x + 18, y - 1), fill=C[c], outline=C["ink"]); d.rectangle((x + 3, y - 13, x + 15, y - 7), fill=C["cream"]); x += 23
            else: d.polygon([(x + 3, y - 26), (x + 7, y - 26), (x + 7, y - 18), (x + 11, y - 14), (x + 11, y - 1), (x, y - 1), (x, y - 14), (x + 3, y - 18)], fill=C["pine" if c != "sky" else "wine"], outline=C["ink"]); d.rectangle((x + 1, y - 10, x + 10, y - 5), fill=C["cream"]); x += 17
    return im


# ============ TRENES ============
@lru_cache(None)
def coche_t(p=0, gente=0, col="wine", som="choco", luz_="mag"):
    """Coche de viajeros de 162x72; gente es una máscara de ventanillas ocupadas."""
    c = capa(164, 74); d = lapiz(c); d.rectangle((2, 8, 160, 52), fill=C[col]); d.rectangle((0, 2, 162, 9), fill=C["ink"]); d.rectangle((2, 44, 160, 47), fill=C["gold"]); d.line((3, 11, 159, 11), fill=C[luz_]); d.rectangle((2, 52, 160, 57), fill=C[som])
    for k in range(5):
        x = 9 + k * 31; d.rectangle((x, 15, x + 22, 38), fill=C["ice"], outline=C["ink"], width=2); d.line((x + 3, 34, x + 14, 18), fill=C["white"])
        if gente >> k & 1: d.rectangle((x + 7, 20, x + 16, 30), fill=C["skin"]); d.rectangle((x + 6, 17, x + 17, 22), fill=C["ink"]); d.rectangle((x + 4, 31, x + 19, 36), fill=C["navy"])
    for x in (24, 48, 114, 138): y = 62; d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=C["slate"], outline=C["ink"], width=2); [d.line((x, y, x + 6 * math.cos(q * 1.57 + p * .4), y + 6 * math.sin(q * 1.57 + p * .4)), fill=C["grey"]) for q in range(4)]
    return contorno(c)


@lru_cache(None)
def _anden():
    im = cielo_dia().copy(); pega(im, tejados(23, 460, 70, 0, "sky", "blue", "ice", alt=(20, 44)), -20, 70); d = lapiz(im); d.rectangle((0, 136, W, 160), fill=C["slate"]); d.rectangle((0, 150, W, 153), fill=C["grey"]); [d.rectangle((x, 154, x + 12, 158), fill=C["brown"]) for x in range(0, W, 22)]; return im


@lru_cache(None)
def _marquesina():
    """Techo de hierro, columnas y andén, por delante del tren."""
    im = capa(); d = lapiz(im); d.rectangle((0, 0, W, 10), fill=C["ink"]); [d.polygon([(x, 10), (x + 48, 10), (x + 24, 30)], outline=C["ink"], width=2) for x in range(0, W, 48)]; d.rectangle((0, 29, W, 33), fill=C["pine"], outline=C["ink"]); [d.rectangle((x, 34, x + 3, 42), fill=C["pine"]) for x in range(0, W, 8)]
    for x in (56, 320): d.rectangle((x, 30, x + 7, 172), fill=C["pine"], outline=C["ink"]); d.arc((x - 26, 30, x + 4, 66), 270, 360, fill=C["ink"], width=3); d.arc((x + 3, 30, x + 33, 66), 180, 270, fill=C["ink"], width=3); d.rectangle((x - 4, 164, x + 11, 172), fill=C["ink"])
    d.rectangle((0, 168, W, H), fill=C["tan"]); d.rectangle((0, 168, W, 172), fill=C["cream"], outline=C["ink"]); [d.line((x, 173, x - 14, H), fill=C["brown"]) for x in range(0, W + 30, 34)]; d.line((0, 194, W, 194), fill=C["brown"]); return im


def anden(t, x, v=0.0, gente=0, n=3, izq=False, maquina=True):
    """Andén con un tren cuya cola está en x; v mueve las ruedas."""
    im = _anden().copy(); p = int(t * v) % 24; largo = n * 164 + 210; c = capa(largo, 116)
    [pega(c, coche_t(p % 4, gente), k * 164, 40) for k in range(n)]; pega(c, locomotora(p, True), n * 164 - 2, 0) if maquina else None; c = c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c; pega(im, c, x, 46); im.alpha_composite(_marquesina()); return im


# ============ NUEVA YORK ============
@lru_cache(None)
def _broadway():
    """Una manzana de 760 de ancho: hueco del 1302 en x 150-236 y hotel del 1202 en x 500-640."""
    im = Image.new("RGBA", (760, H), C["sky"]); g = degradado([(0, "blue"), (60, "sky"), (150, "ice")]); im.paste(g, (0, 0)); im.paste(g, (376, 0)); pega(im, rascacielos(5, 780, 120, "sky", "ice", (40, 100)), 0, 40); d = lapiz(im); r = random.Random(31)
    P = [("brown", "choco"), ("wine", "choco"), ("tan", "brown"), ("slate", "coal"), ("mag", "dusk")]
    for k, (x, w) in enumerate(((-8, 78), (71, 78), (237, 64), (302, 66), (369, 60), (430, 69), (641, 58), (700, 64))):
        a, b = P[k % 5]; h = r.randint(112, 150); y = 176 - h; d.rectangle((x, y, x + w, 176), fill=C[a], outline=C["ink"]); d.rectangle((x - 2, y - 5, x + w + 2, y + 2), fill=C[b], outline=C["ink"])
        for yy in range(y + 10, 138, 24):
            for xx in range(x + 7, x + w - 10, 16): d.rectangle((xx, yy, xx + 9, yy + 14), fill=C["gold" if r.random() < .3 else "navy"], outline=C["ink"]); d.line((xx, yy + 7, xx + 9, yy + 7), fill=C["cream"])
        if w > 50:
            for yy in range(y + 26, 138, 24): d.rectangle((x + 4, yy, x + w - 14, yy + 2), fill=C["ink"]); d.line((x + 10, yy, x + 26, yy + 24), fill=C["ink"])
        d.rectangle((x + 4, 146, x + w - 4, 174), fill=C[b], outline=C["ink"]); d.rectangle((x + 8, 150, x + w - 22, 170), fill=C["ice"]); d.rectangle((x + w - 18, 150, x + w - 8, 174), fill=C["ink"]); d.polygon([(x + 2, 146), (x + w - 2, 146), (x + w + 2, 154), (x - 2, 154)], fill=C[("red", "green", "gold")[k % 3]], outline=C["ink"])
    d.rectangle((150, 130, 236, 176), fill=C["tan"], outline=C["ink"]); [d.line((q, 131, q, 175), fill=C["brown"]) for q in range(156, 236, 8)]; [d.line([(166 + q, 130), (163 + q, 122), (168 + q, 118)], fill=C["green"], width=2) for q in (0, 12, 40, 56)]
    d.rectangle((500, 34, 640, 176), fill=C["cream"], outline=C["ink"]); d.rectangle((626, 35, 639, 175), fill=C["sand"]); d.rectangle((494, 28, 646, 37), fill=C["white"], outline=C["ink"]); [(d.rectangle((xx, yy, xx + 12, yy + 18), fill=C["blue"], outline=C["ink"]), d.line((xx, yy + 9, xx + 12, yy + 9), fill=C["cream"])) for yy in (46, 74) for xx in range(510, 620, 22)]
    d.rectangle((518, 100, 622, 122), fill=C["wine"], outline=C["gold"], width=2); texto(im, 571, 104, "HOTEL", 16, "gold", None, True); d.rectangle((548, 134, 592, 176), fill=C["choco"], outline=C["ink"]); d.line((570, 134, 570, 176), fill=C["gold"]); d.polygon([(536, 126), (604, 126), (612, 140), (528, 140)], fill=C["red"], outline=C["ink"]); d.rectangle((604, 146, 636, 160), fill=C["ink"], outline=C["gold"]); texto(im, 621, 149, "1202", 8, "gold", None, True)
    d.rectangle((0, 176, 760, H), fill=C["grey"]); d.rectangle((0, 176, 760, 181), fill=C["ice"], outline=C["ink"]); [d.line((q, 182, q - 12, H), fill=C["slate"]) for q in range(0, 790, 38)]; return im


def broadway(cam): c = int(cl(cam, 0, 376)); return _broadway().crop((c, 0, c + W, H)).copy()


# ============ MADRID ============
@lru_cache(None)
def _ferraz(tipo):
    N = tipo == "noche"; im = (cielo("noche") if N else cielo_dia()).copy(); pega(im, casas(14, 300, 150, tipo, (96, 126)), -30, 32); a, b, l, v = ("slate", "coal", "grey", "ink") if N else ("peach", "sand", "cream", "blue"); d = lapiz(im); d.rectangle((206, 10, 380, 182), fill=C[a], outline=C["ink"]); d.rectangle((200, 6, 384, 14), fill=C[l], outline=C["ink"]); d.rectangle((206, 98, 380, 182), fill=C[b], outline=C["ink"]); [d.line((207, y, 379, y), fill=C["ink" if N else "tan"]) for y in (112, 126, 140, 154, 168)]
    for k, x in enumerate((222, 278, 334)):
        for y in (24,): d.rectangle((x - 3, y - 3, x + 27, y + 52), fill=C[l], outline=C["ink"]); d.rectangle((x, y, x + 24, y + 50), fill=C["gold" if N and k == 1 else v]); d.line((x + 12, y, x + 12, y + 50), fill=C[l]); d.rectangle((x - 8, y + 50, x + 32, y + 54), fill=C["ink"]); d.rectangle((x - 8, y + 32, x + 32, y + 33), fill=C["ink"]); [d.line((q, y + 32, q, y + 52), fill=C["ink"]) for q in range(x - 8, x + 34, 5)]
    d.pieslice((262, 104, 322, 150), 180, 360, fill=C[l], outline=C["ink"]); d.rectangle((262, 127, 322, 182), fill=C[l], outline=C["ink"]); d.pieslice((267, 109, 317, 147), 180, 360, fill=C["green" if not N else "pine"]); d.rectangle((267, 128, 317, 182), fill=C["green" if not N else "pine"]); d.line((292, 110, 292, 182), fill=C["ink"], width=2); [d.rectangle((x, 134, x + 16, 174), outline=C["ink"]) for x in (271, 297)]; [d.ellipse((x, 150, x + 4, 154), fill=C["gold"]) for x in (285, 295)]
    d.rectangle((330, 116, 356, 134), fill=C["white"], outline=C["blue"], width=2); texto(im, 344, 121, "33", 8, "blue", None, True); d.rectangle((0, 182, W, H), fill=C["coal" if N else "tan"]); d.rectangle((0, 180, W, 184), fill=C["slate" if N else "cream"], outline=C["ink"]); return im


def ferraz(t, tipo="dia"):
    im = _ferraz(tipo).copy(); pega(im, farola(tipo == "noche"), 170, 74); return im


@lru_cache(None)
def descansillo(abre=0, noche=True):
    """Puerta del piso, cerrada (0) o abierta (1); el hueco es (150, 26)-(234, 176)."""
    a, b, z = ("dusk", "ink", "navy") if noche else ("peach", "sand", "green"); im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im); [d.line((x, 0, x, 116), fill=C[b]) for x in range(8, W, 18)]; d.rectangle((0, 116, W, 178), fill=C[z]); d.rectangle((0, 113, W, 118), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 126, x + 40, 170), outline=C["ink"]) for x in range(4, W, 48)]
    d.rectangle((140, 16, 244, 180), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((150, 26, 234, 180), fill=C["gold" if abre else "choco"], outline=C["ink"])
    if abre: d.rectangle((152, 28, 232, 178), fill=C["peach"]); d.polygon([(150, 26), (166, 34), (166, 180), (150, 180)], fill=C["choco"], outline=C["ink"])
    else: [d.rectangle(q, outline=C["tan"], width=2) for q in ((158, 36, 188, 92), (196, 36, 226, 92), (158, 102, 188, 170), (196, 102, 226, 170))]; d.ellipse((222, 94, 230, 102), fill=C["gold"], outline=C["ink"])
    d.rectangle((0, 180, W, H), fill=C["cream" if not noche else "slate"]); [d.rectangle((x + (y // 12 % 2) * 14, y, x + 13 + (y // 12 % 2) * 14, y + 11), fill=C["ink" if noche else "wine"]) for y in (180, 192, 204) for x in range(-14, W, 28)]; return im


@lru_cache(None)
def escalera6():
    """Hueco de escalera de noche con ventana y luna."""
    im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im); d.rectangle((40, 20, 116, 116), fill=C["ink"]); im.paste(cielo("noche").crop((60, 10, 128, 98)), (44, 24)); d = lapiz(im); d.ellipse((74, 34, 100, 60), fill=C["cream"]); d.ellipse((82, 30, 106, 54), fill=C["ink"]); d.rectangle((78, 24, 81, 112), fill=C["ink"]); d.rectangle((44, 66, 112, 69), fill=C["ink"])
    for k in range(9): x, y = 130 + k * 30, 190 - k * 19; d.rectangle((x, y, W, H), fill=C["coal"]); d.rectangle((x - 3, y, x + 34, y + 4), fill=C["slate"], outline=C["ink"]); d.line((x + 14, y, x + 14, y - 40), fill=C["ink"], width=2)
    d.line((130, 152, 400, -20), fill=C["tan"], width=5); d.rectangle((0, 192, 134, H), fill=C["coal"]); d.line((0, 192, 134, 192), fill=C["slate"], width=2); d.line((144, 190, 144, 140), fill=C["gold"], width=5); d.ellipse((138, 130, 151, 143), fill=C["gold"], outline=C["ink"]); return im


# ============ JUZGADOS Y DESPACHOS ============
@lru_cache(None)
def sala6():
    """Sala de un tribunal francés con el escudo de la República."""
    im = tribunal().copy(); d = lapiz(im); d.ellipse((160, 16, 224, 80), fill=C["gold"], outline=C["ink"]); d.ellipse((166, 22, 218, 74), fill=C["navy"], outline=C["tan"], width=2); texto(im, 193, 40, "RF", 16, "gold", None, True); [d.arc((168 + (k > 0) * 26, 24, 190 + (k > 0) * 26, 72), 100 if k < 0 else 290, 250 if k < 0 else 80, fill=C["mint"], width=2) for k in (-1, 1)]; return im


@lru_cache(None)
def desp_proc():
    """Despacho de un procurador de provincias: legajos, ventana al puerto y mesa."""
    im = estantes().crop((290, 0, 290 + W, H)).copy(); d = lapiz(im); d.rectangle((234, 20, 344, 118), fill=C["brown"], outline=C["ink"]); v = cielo_dia().copy(); dv = lapiz(v); dv.rectangle((0, 58, W, H), fill=C["blue"]); [dv.line((x, y, x + 12, y), fill=C["sky"]) for x, y in ((6, 64), (40, 70), (70, 64), (20, 78), (60, 80))]; pega(v, reduce(velero(), 52, 48), 22, 16); im.paste(v.crop((0, 0, 98, 84)), (240, 26)); d = lapiz(im); d.rectangle((287, 26, 291, 110), fill=C["brown"]); d.rectangle((228, 112, 350, 118), fill=C["tan"], outline=C["ink"]); return im


def mesa6(im, y=164, x0=-1, x1=W):
    d = lapiz(im); d.rectangle((x0, y, x1, H), fill=C["brown"], outline=C["ink"]); d.rectangle((x0 - 4, y - 5, x1 + 4, y + 2), fill=C["tan"], outline=C["ink"]); d.line((x0, y - 4, x1, y - 4), fill=C["sand"]); return im


def mantel(im, t, y=158):
    """Mesa puesta con mantel, platos y candelabro."""
    d = lapiz(im); d.rectangle((-1, y, W, H), fill=C["white"], outline=C["ink"]); [d.polygon([(x, y + 1), (x + 40, y + 1), (x + 20, y + 16)], fill=C["ice"]) for x in range(-20, W, 40)]; d.line((0, y + 1, W, y + 1), fill=C["ice"])
    for x in (60, 146, 238, 324): d.ellipse((x - 20, y - 5, x + 20, y + 5), fill=C["ice"], outline=C["ink"]); d.ellipse((x - 11, y - 3, x + 11, y + 3), fill=C["white"]); d.line((x + 27, y - 14, x + 27, y), fill=C["grey"]); d.polygon([(x + 22, y - 26), (x + 32, y - 26), (x + 29, y - 14), (x + 25, y - 14)], fill=C["wine"], outline=C["ink"])
    return im


@lru_cache(None)
def expediente(n=3, w=84):
    """Montón de papeles atado con cinta, más gordo cuanto mayor es n."""
    h = 8 * n + 6; c = capa(w + 8, h + 6); d = lapiz(c); r = random.Random(n)
    for k in range(n): y = h - 8 * k - 6; x = 3 + r.randint(0, 5); d.rectangle((x, y, x + w - 6, y + 7), fill=C[("cream", "sand", "white")[k % 3]], outline=C["ink"]); d.line((x + 2, y + 4, x + w - 8, y + 4), fill=C["tan"])
    d.rectangle((w // 2 - 2, 1, w // 2 + 3, h + 2), fill=C["red"]); return contorno(c)


@lru_cache(None)
def pagare(k=1, valor="1.000.000"):
    c = capa(96, 50); d = lapiz(c); d.rectangle((1, 1, 94, 48), fill=C["cream"], outline=C["ink"]); d.rectangle((4, 4, 91, 45), outline=C["green"]); texto(c, 48, 8, "PAGARÉ", 8, "green", None, True); texto(c, 48, 21, valor, 8, "ink", None, True); d.line([(24, 40), (32, 33), (40, 41), (50, 34), (60, 40), (72, 36)], fill=C["navy"], width=2); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def franco(n=4, w=40):
    """Fajo de billetes de francos."""
    c = capa(w + 2, 10 + 4 * n); d = lapiz(c); h = 8 + 4 * n; d.rectangle((1, 1, w, h), fill=C["sky"]); d.rectangle((1, 1, w, 9), fill=C["ice"]); d.rectangle((4, 3, w - 3, 7), outline=C["blue"]); [d.line((1, y, w, y), fill=C["blue"]) for y in range(12, h, 2)]; d.rectangle((w // 2 - 4, 1, w // 2 + 4, h), fill=C["blush"]); return contorno(c)


@lru_cache(None)
def tarta6():
    c = capa(86, 62); d = lapiz(c); d.ellipse((2, 50, 83, 60), fill=C["ice"]); [d.rectangle(q, fill=C["white"], outline=C["ink"]) for q in ((10, 34, 75, 54), (22, 18, 63, 35))]; [d.ellipse((x, 32, x + 8, 41), fill=C["blush"]) for x in range(10, 72, 8)]; [d.ellipse((x, 16, x + 7, 24), fill=C["blush"]) for x in range(22, 60, 7)]; [d.ellipse((x, y, x + 5, y + 5), fill=C["red"]) for x, y in ((40, 11), (26, 44), (42, 44), (58, 44))]; return contorno(c)


@lru_cache(None)
def globo6(col="red"):
    c = capa(30, 74); d = lapiz(c); d.ellipse((2, 1, 27, 32), fill=C[col]); d.ellipse((7, 6, 13, 14), fill=C["white"]); d.polygon([(12, 32), (17, 32), (15, 28)], fill=C[col]); c = contorno(c); lapiz(c).line([(14, 34), (17, 48), (12, 60), (15, 73)], fill=C["ink"]); return c


@lru_cache(None)
def casco6(k=1):
    """Casco prusiano con punta."""
    c = capa(66, 60); d = lapiz(c); d.rectangle((30, 1, 34, 16), fill=C["gold"]); d.polygon([(32, 0), (29, 14), (36, 14)], fill=C["gold"]); d.ellipse((24, 13, 40, 21), fill=C["gold"]); d.pieslice((8, 16, 56, 72), 180, 360, fill=C["ink"]); d.arc((13, 21, 40, 60), 195, 265, fill=C["slate"], width=3); d.polygon([(2, 44), (62, 44), (58, 52), (6, 52)], fill=C["ink"]); d.line((4, 51, 60, 51), fill=C["gold"], width=2); d.polygon([(32, 26), (46, 30), (38, 40), (32, 44), (26, 40), (18, 30)], fill=C["gold"], outline=C["tan"]); c = contorno(c, "cream"); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def mundo(tipo):
    """Cosas que cada periódico dijo haber visto en la caja, 60x50 como mucho."""
    c = capa(66, 54); d = lapiz(c)
    if tipo == "moneda": return amplia(moneda(11), 2)
    if tipo == "boton": d.ellipse((12, 6, 54, 48), fill=C["cream"]); d.ellipse((18, 12, 48, 42), outline=C["tan"], width=2); [d.ellipse((x, y, x + 6, y + 6), fill=C["ink"]) for x in (25, 36) for y in (19, 30)]
    elif tipo == "ladrillo": d.polygon([(4, 18), (14, 8), (62, 8), (52, 18)], fill=C["peach"]); d.rectangle((4, 18, 52, 44), fill=C["orange"]); d.polygon([(52, 18), (62, 8), (62, 34), (52, 44)], fill=C["brown"]); [d.point((x, y), fill=C["brown"]) for x, y in ((12, 24), (24, 36), (36, 26), (44, 38), (18, 32), (30, 22))]
    elif tipo == "joya": d.arc((8, -14, 58, 36), 10, 170, fill=C["gold"], width=3); [d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["gold"]) for x, y in ((14, 24), (24, 32), (42, 32), (52, 24))]; d.polygon([(33, 28), (44, 36), (33, 51), (22, 36)], fill=C["mint"]); d.polygon([(33, 28), (38, 36), (33, 51), (28, 36)], fill=C["white"])
    else: [d.polygon([(6 + k * 5, 14 + k * 8), (48 + k * 3, 8 + k * 8), (52 + k * 3, 30 + k * 6), (10 + k * 4, 38 + k * 5)], fill=C[("sand", "cream", "tan")[k]], outline=C["ink"]) for k in range(3)]; [d.line((22, 30 + k * 5, 50, 27 + k * 5), fill=C["brown"]) for k in range(3)]
    return contorno(c)
