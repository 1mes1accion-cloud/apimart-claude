"""Holanda, 1920-1947: gente, cuadros, canales y salas (se apoya en madrid.py y epoca.py)."""
from madrid import *
from madrid import _gris

GENTE.update({
    "han": dict(tupe=1, pelo="grey", pelo2="white", traje="caballero", saco=("coal", "ink", "slate"), sombrero=None, bigote=1, corbata="wine"),
    "hanjoven": dict(tupe=1, pelo="brown", pelo2="tan", traje="obrero", saco=("slate", "coal", "grey"), sombrero=None, bigote=1),
    "hanpinta": dict(tupe=1, pelo="grey", pelo2="white", traje="obrero", saco=("sky", "blue", "ice"), sombrero=None, bigote=1),
    "bredius": dict(pelo="ice", pelo2="white", traje="caballero", saco=("coal", "ink", "slate"), sombrero=None, barba=1, bigote=1, gafas=1, corbata="navy"),
    "goring": dict(pelo="brown", pelo2="tan", traje="militar", saco=("ice", "grey", "white"), sombrero="plato", gorra="white", gorra2="ice", banda="sky", hombro="gold"),
    "miedl": dict(pelo="sand", pelo2="gold", traje="caballero", saco=("pine", "ink", "green"), sombrero="fieltro", gorra="green", gorra2="pine", gorra3="mint", bigote=1, corbata="red"),
    "piller": dict(pelo="ink", pelo2="slate", traje="militar", saco=("tan", "brown", "sand"), sombrero="plato", banda="choco"),
    "capitan": dict(pelo="sand", pelo2="gold", traje="militar", saco=("green", "pine", "mint"), sombrero="plato", banda="pine"),
    "boon": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("dusk", "ink", "mag"), sombrero="fieltro", gorra="dusk", gorra2="ink", gorra3="mag", bigote=1, corbata="gold"),
    "march1": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("slate", "coal", "grey"), sombrero="bombin", bigote=1, corbata="wine"),
    "march2": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("navy", "ink", "blue"), sombrero="fieltro", gorra="slate", corbata="gold", gafas=1),
    "director": dict(pelo="tan", pelo2="sand", traje="caballero", saco=("navy", "ink", "blue"), sombrero="calvo", gafas=1, corbata="red"),
    "restaurador": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("cream", "sand", "white"), sombrero=None, gafas=1, barba=1),
    "comprador": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("brown", "choco", "tan"), sombrero="chistera", bigote=1, corbata="cream"),
    "experto": dict(pelo="brown", pelo2="tan", traje="caballero", saco=("tan", "brown", "sand"), sombrero=None, gafas=1, bigote=1, corbata="green"),
    "periodista": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("sand", "tan", "cream"), sombrero="fieltro", gorra="tan", gorra2="brown", gorra3="sand", corbata="blue"),
    "poli45": dict(pelo="brown", pelo2="tan", traje="militar", saco=("navy", "ink", "blue"), sombrero="plato", banda="sky"),
    "critico": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("wine", "choco", "mag"), sombrero=None, perilla=1, gafas=1, corbata="cream"),
    "primermin": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("slate", "coal", "grey"), sombrero=None, gafas=1, corbata="blue"),
})
FIGURAS.update({
    "han": ("coal", "slate", "coal", "grey", None, None), "hanjoven": ("slate", "grey", "brown", "brown", None, None), "hanpinta": ("sky", "ice", "slate", "grey", None, None), "bredius": ("coal", "slate", "coal", "ice", None, None),
    "goring": ("ice", "white", "ice", "brown", "plato", "white"), "miedl": ("pine", "green", "coal", "sand", "fieltro", "green"), "piller": ("tan", "sand", "brown", "ink", "plato", "tan"), "capitan": ("green", "mint", "pine", "sand", "plato", "green"),
    "march1": ("slate", "grey", "coal", "grey", "bombin", "choco"), "march2": ("navy", "blue", "coal", "ink", "fieltro", "slate"), "boon": ("dusk", "mag", "coal", "choco", "fieltro", "dusk"), "periodista": ("sand", "cream", "brown", "choco", "fieltro", "tan"), "poli45": ("navy", "blue", "navy", "brown", "plato", "navy"),
    "t1": ("brown", "tan", "coal", "grey", None, None), "t2": ("wine", "mag", "slate", "ink", None, None), "t3": ("pine", "green", "brown", "sand", None, None), "t4": ("slate", "grey", "coal", "brown", None, None), "t5": ("blue", "sky", "navy", "choco", None, None), "t6": ("tan", "sand", "brown", "ink", None, None),
    "comprador": ("brown", "tan", "choco", "grey", "chistera", "ink"), "director": ("navy", "blue", "coal", "tan", None, None), "experto": ("tan", "sand", "brown", "brown", None, None),
})
DAMAS["enfermera"] = dict(pelo=("brown", "tan"), saco=("sky", "blue", "ice"), adorno=None, cuello="encaje")


@lru_cache(3000)
def mariscal(boca=0.0, parpado=False, mira=0, gesto="normal"):
    """El comprador del uniforme blanco: un retrato ensanchado, con medallas."""
    c = retrato("goring", boca, parpado, mira, gesto).copy(); d = lapiz(c)
    d.ellipse((52, 90, 72, 98), fill=C["skin2"]); d.arc((50, 84, 74, 98), 20, 160, fill=C["skin3"])
    for x, k in ((21, "red"), (27, "gold"), (33, "mint")): d.rectangle((x, 112, x + 4, 115), fill=C[k]); d.ellipse((x, 115, x + 4, 119), fill=C["gold"])
    return c.resize((150, 140), Image.NEAREST)


@lru_cache(3000)
def enfermera(boca=0.0, parpado=False, mira=0, gesto="normal"):
    c = dama("enfermera", boca, parpado, mira, gesto).copy(); d = lapiz(c); d.polygon([(30, 34), (36, 14), (60, 6), (84, 14), (90, 34), (60, 24)], fill=C["white"], outline=C["ink"]); d.polygon([(74, 11), (84, 14), (90, 34), (76, 29)], fill=C["ice"]); d.rectangle((57, 11, 63, 21), fill=C["red"]); d.rectangle((55, 14, 65, 18), fill=C["red"]); return c


@lru_cache(3000)
def gordo(pose="pie", paso=0, izq=False, brazo=0):
    c = figura("goring", pose, paso, False, brazo); c = c.resize((76, 74), Image.NEAREST); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(3000)
def pinta(k=0, izq=False, quien="hanpinta"):
    """El pintor de pie con paleta y pincel; k 0-3 mueve el brazo."""
    c = figura(quien, "senala", 0, False, (0, 5, 9, 4)[k % 4]).copy(); r = capa(78, 74); pega(r, c, 0, 0); d = lapiz(r); y = 26 - (0, 5, 9, 4)[k % 4]
    d.line((48, y + 1, 66, y - 5), fill=C["ink"], width=3); d.line((48, y + 1, 62, y - 4), fill=C["sand"]); d.rectangle((63, y - 7, 68, y - 4), fill=C["blue"], outline=C["ink"])
    d.ellipse((14, 38, 34, 50), fill=C["tan"], outline=C["ink"]); [d.point([(x, yy), (x + 1, yy)], fill=C[q]) for x, yy, q in ((18, 42, "red"), (22, 41, "gold"), (27, 42, "blue"), (29, 45, "white"))]
    return r.transpose(Image.FLIP_LEFT_RIGHT) if izq else r


# ============ CUADROS ============
def _cabeza(d, x, y, r, piel="skin", som="skin2", pelo="brown", mira=1, ojos=True):
    d.ellipse((x - r, y - r * 1.2, x + r, y + r * 1.2), fill=C[pelo]); d.ellipse((x - r * .8, y - r, x + r * .8, y + r * 1.15), fill=C[piel]); d.chord((x - r * .8, y - r, x + r * .8, y + r * 1.15), *((270, 90) if mira < 0 else (90, 270)), fill=C[som]); d.pieslice((x - r, y - r * 1.3, x + r, y + r * .6), 180, 360, fill=C[pelo])
    if ojos: d.line((x - r * .5, y + 1, x - r * .1, y + 1), fill=C["choco"]); d.line((x + r * .2, y + 1, x + r * .6, y + 1), fill=C["choco"])


@lru_cache(None)
def emaus(marco_=True):
    """La cena de Emaús que pintó Van Meegeren: Cristo de azul, dos discípulos, una criada con la jarra y la ventana a la izquierda. 126x116 con marco."""
    c = capa(112, 102); d = lapiz(c); d.rectangle((0, 0, 111, 101), fill=C["brown"]); d.rectangle((0, 0, 111, 40), fill=C["tan"]); d.polygon([(0, 0), (20, 0), (12, 44), (0, 50)], fill=C["sand"]); d.rectangle((2, 4, 13, 34), fill=C["cream"]); d.line((7, 4, 7, 34), fill=C["tan"]); d.line((2, 18, 13, 18), fill=C["tan"])
    d.polygon([(70, 50), (74, 28), (92, 26), (100, 50), (102, 72), (68, 72)], fill=C["slate"]); _cabeza(d, 82, 20, 9, "skin", "skin2", "choco", 1); d.polygon([(72, 16), (76, 7), (90, 7), (93, 18), (82, 11)], fill=C["cream"])      # criada
    d.polygon([(36, 76), (40, 46), (50, 40), (64, 40), (74, 48), (78, 76)], fill=C["blue"]); d.polygon([(62, 40), (74, 48), (78, 76), (64, 76)], fill=C["navy"]); d.line([(41, 47), (39, 70)], fill=C["sky"]); _cabeza(d, 57, 28, 11, "skin", "skin2", "brown", -1); d.polygon([(47, 32), (46, 46), (50, 44)], fill=C["brown"]); d.polygon([(67, 32), (68, 46), (64, 44)], fill=C["brown"])      # Cristo
    d.polygon([(0, 102), (0, 62), (10, 50), (24, 50), (32, 64), (30, 102)], fill=C["sand"]); d.polygon([(18, 50), (24, 50), (32, 64), (30, 102), (22, 102)], fill=C["tan"]); d.ellipse((8, 28, 27, 53), fill=C["choco"]); d.polygon([(24, 36), (28, 42), (24, 46)], fill=C["skin2"])      # discípulo de espaldas
    d.polygon([(82, 102), (84, 68), (92, 56), (111, 54), (111, 102)], fill=C["gold"]); d.polygon([(100, 56), (111, 54), (111, 102), (102, 102)], fill=C["sand"]); d.ellipse((86, 34, 106, 60), fill=C["brown"]); d.polygon([(86, 40), (94, 38), (95, 56), (88, 54), (84, 49)], fill=C["skin"]); d.point([(88, 45), (89, 45)], fill=C["ink"])
    d.polygon([(26, 74), (90, 72), (96, 102), (20, 102)], fill=C["white"]); d.polygon([(72, 73), (90, 72), (96, 102), (78, 102)], fill=C["ice"]); [d.line((x, 78, x - 3, 101), fill=C["ice"]) for x in (34, 48, 62)]
    d.ellipse((48, 78, 66, 85), fill=C["slate"]); d.ellipse((51, 75, 63, 82), fill=C["sand"]); d.line((54, 77, 60, 79), fill=C["tan"]); d.polygon([(34, 80), (33, 70), (36, 62), (41, 62), (43, 70), (42, 80)], fill=C["cream"]); d.arc((40, 65, 47, 75), 270, 90, fill=C["cream"]); d.ellipse((72, 80, 82, 84), fill=C["grey"])
    d.line((46, 62, 50, 74), fill=C["skin"], width=4); d.line((66, 60, 61, 70), fill=C["skin"], width=3); return marcodo(c) if marco_ else c


def marcodo(c, g=7, col="gold", som="sand"):
    """Marco dorado con filo; admite cualquier lienzo."""
    m = capa(c.width + 2 * g, c.height + 2 * g); d = lapiz(m); d.rectangle((1, 1, m.width - 2, m.height - 2), fill=C[col]); d.rectangle((3, 3, m.width - 4, m.height - 4), outline=C[som]); d.rectangle((g - 2, g - 2, m.width - g + 1, m.height - g + 1), fill=C["brown"]); [d.point((x, y), fill=C["cream"]) for x in range(4, m.width - 4, 7) for y in (2, m.height - 4)]; m.paste(c, (g, g)); return contorno(m)


@lru_cache(None)
def adultera(marco_=True):
    c = capa(104, 94); d = lapiz(c); d.rectangle((0, 0, 103, 93), fill=C["choco"]); d.rectangle((0, 0, 103, 24), fill=C["brown"])
    d.polygon([(56, 94), (58, 40), (72, 30), (90, 34), (103, 50), (103, 94)], fill=C["wine"]); _cabeza(d, 88, 22, 9, "skin2", "skin3", "ink", -1); d.polygon([(76, 20), (80, 8), (98, 8), (101, 22), (88, 14)], fill=C["tan"]); _cabeza(d, 18, 16, 9, "skin2", "skin3", "choco", 1); d.polygon([(2, 60), (6, 30), (20, 26), (34, 40), (34, 60)], fill=C["slate"])
    d.polygon([(4, 94), (10, 52), (26, 42), (44, 46), (52, 62), (50, 94)], fill=C["blue"]); d.polygon([(38, 44), (44, 46), (52, 62), (50, 94), (40, 94)], fill=C["navy"]); d.line([(12, 53), (7, 90)], fill=C["sky"], width=2); _cabeza(d, 32, 32, 12, "skin", "skin2", "brown", 1)
    d.polygon([(50, 94), (54, 58), (64, 50), (78, 52), (86, 66), (84, 94)], fill=C["sand"]); d.polygon([(74, 51), (78, 52), (86, 66), (84, 94), (76, 94)], fill=C["tan"]); _cabeza(d, 64, 42, 10, "skin", "skin2", "tan", -1); d.polygon([(52, 44), (54, 28), (70, 26), (77, 40), (75, 54), (71, 36), (58, 34)], fill=C["cream"]); d.line((42, 64, 56, 70), fill=C["skin"], width=4); return marcodo(c) if marco_ else c


@lru_cache(None)
def doctores(k=1.0, marco_=True):
    """El cuadro de la prueba: el Niño con el libro y los doctores alrededor; k 0-1 es lo que lleva pintado."""
    c = capa(116, 94); d = lapiz(c); d.rectangle((0, 0, 115, 93), fill=C["brown"]); d.rectangle((0, 0, 115, 30), fill=C["tan"]); d.rectangle((4, 4, 22, 40), fill=C["cream"]); d.line((13, 4, 13, 40), fill=C["tan"]); d.line((4, 20, 22, 20), fill=C["tan"])
    for x, y, r, s, p in ((20, 46, "slate", "coal", "grey"), (96, 44, "wine", "choco", "ink"), (36, 34, "green", "pine", "brown"), (82, 32, "gold", "sand", "grey")): d.polygon([(x - 17, 94), (x - 13, y + 14), (x, y + 6), (x + 13, y + 14), (x + 17, 94)], fill=C[r]); d.polygon([(x + 4, y + 8), (x + 13, y + 14), (x + 17, 94), (x + 6, 94)], fill=C[s]); _cabeza(d, x, y, 9, "skin2", "skin3", p, 1 if x < 58 else -1)
    d.polygon([(42, 94), (46, 50), (58, 42), (70, 50), (74, 94)], fill=C["blue"]); d.polygon([(62, 44), (70, 50), (74, 94), (64, 94)], fill=C["navy"]); _cabeza(d, 58, 32, 10, "skin", "skin2", "tan", 1); d.polygon([(34, 82), (57, 76), (80, 82), (80, 90), (57, 86), (34, 90)], fill=C["white"]); d.line((57, 76, 57, 86), fill=C["grey"]); [d.line((x, 82 - abs(57 - x) // 9, x + 8, 82 - abs(57 - x) // 9 + (1 if x < 57 else -1)), fill=C["grey"]) for x in (40, 62)]
    if k < 1: a = np.array(c); yy, xx = np.mgrid[:94, :116]; m = (xx * .4 + yy * .8 + 9 * np.sin(xx / 7)) / 125 > k; b = np.array(C["cream"]); a[m] = b; g = np.array(c.convert("L")); e = (np.abs(np.diff(g.astype(int), axis=1, prepend=g[:, :1])) > 22) & m; a[e] = C["sand"]; c = Image.fromarray(a)
    return marcodo(c) if marco_ else c


@lru_cache(None)
def perla(w=60, h=70):
    """La joven de la perla."""
    c = capa(60, 70); d = lapiz(c); d.rectangle((0, 0, 59, 69), fill=C["ink"]); d.polygon([(10, 70), (18, 52), (34, 48), (48, 58), (52, 70)], fill=C["sand"]); d.polygon([(34, 48), (48, 58), (52, 70), (38, 70)], fill=C["brown"]); d.polygon([(22, 53), (34, 48), (40, 53), (26, 57)], fill=C["white"]); d.ellipse((18, 18, 40, 50), fill=C["skin"]); d.chord((18, 18, 40, 50), 290, 80, fill=C["skin2"])
    d.polygon([(16, 26), (20, 12), (34, 8), (44, 18), (42, 32), (36, 24), (20, 24)], fill=C["blue"]); d.line([(18, 22), (24, 13), (34, 10)], fill=C["sky"], width=2); d.polygon([(38, 12), (46, 12), (50, 50), (43, 54), (42, 30)], fill=C["gold"]); d.line((47, 16, 49, 48), fill=C["sand"], width=2); d.rectangle((21, 31, 24, 33), fill=C["white"]); d.rectangle((29, 31, 33, 33), fill=C["white"]); d.rectangle((21, 31, 22, 33), fill=C["ink"]); d.rectangle((29, 31, 30, 33), fill=C["ink"]); d.line((24, 43, 29, 43), fill=C["red"], width=2); d.line((25, 34, 24, 39), fill=C["skin2"]); d.ellipse((37, 42, 41, 47), fill=C["white"]); return c


@lru_cache(None)
def lechera():
    """La lechera."""
    c = capa(60, 70); d = lapiz(c); d.rectangle((0, 0, 59, 69), fill=C["cream"]); d.rectangle((44, 0, 59, 69), fill=C["sand"]); d.rectangle((2, 6, 12, 30), fill=C["white"]); d.rectangle((2, 6, 12, 30), outline=C["tan"]); d.line((7, 6, 7, 30), fill=C["tan"]); d.polygon([(24, 70), (24, 48), (46, 48), (50, 70)], fill=C["blue"]); d.polygon([(24, 30), (42, 30), (46, 50), (24, 50)], fill=C["gold"]); d.polygon([(38, 30), (42, 30), (46, 50), (40, 50)], fill=C["sand"]); d.ellipse((25, 14, 38, 31), fill=C["skin"]); d.polygon([(23, 22), (26, 10), (38, 10), (43, 24), (40, 30), (36, 18)], fill=C["white"])
    d.line((28, 36, 18, 46), fill=C["skin"], width=4); d.ellipse((12, 42, 24, 52), fill=C["tan"]); d.line((13, 48, 11, 58), fill=C["white"]); d.rectangle((0, 62, 26, 69), fill=C["green"]); d.ellipse((4, 56, 18, 64), fill=C["brown"]); d.ellipse((18, 58, 28, 64), fill=C["sand"]); return c


@lru_cache(None)
def mini(k, w=34, h=40):
    """Vermeers de mentira para llenar paredes: interiores con ventana, figura y mesa."""
    r = random.Random(k); c = capa(w, h); d = lapiz(c); a, b = r.choice((("sand", "tan"), ("cream", "sand"), ("grey", "slate"), ("tan", "brown"))); d.rectangle((0, 0, w, h), fill=C[a]); d.rectangle((0, h - 9, w, h), fill=C[b]); [d.point((x, y), fill=C["choco"]) for x in range(0, w, 6) for y in (h - 7, h - 3)]; d.rectangle((2, 3, 9, 19), fill=C["white"]); d.line((5, 3, 5, 19), fill=C["tan"]); col, som = r.choice((("blue", "navy"), ("gold", "sand"), ("red", "wine"), ("green", "pine"), ("sky", "blue"))); x = r.randint(min(16, w // 2), max(w // 2, w - 10))
    d.polygon([(x - 7, h - 4), (x - 5, 18), (x + 5, 18), (x + 8, h - 4)], fill=C[col]); d.polygon([(x + 2, 18), (x + 5, 18), (x + 8, h - 4), (x + 3, h - 4)], fill=C[som]); d.ellipse((x - 4, 9, x + 4, 19), fill=C["skin"]); d.pieslice((x - 5, 7, x + 5, 17), 170, 370, fill=C[r.choice(("brown", "white", "ink"))])
    if r.random() < .6 and x > 14: d.rectangle((9, h - 15, x - 4, h - 11), fill=C["wine"]); d.rectangle((11, h - 11, 13, h - 4), fill=C["choco"]); d.ellipse((12, h - 19, 16, h - 15), fill=C["white"])
    else: d.rectangle((w - 11, 4, w - 3, 13), fill=C["mint"], outline=C["brown"])
    return c


FALSOS = ("EMAÚS", "CABEZA", "CENA", "JACOB", "ADÚLTERA", "LAVATORIO", "HOOCH 1", "HOOCH 2")


@lru_cache(None)
def falso(k, malo=0, w=60, h=54):
    """Los ocho falsos en pequeño. malo 0-3 estropea las caras."""
    c = capa(w, h); d = lapiz(c); d.rectangle((0, 0, w, h), fill=C[("brown", "ink", "choco", "tan", "brown", "choco", "sand", "tan")[k]])
    def cabeza(x, y, r, pelo="brown"):
        d.ellipse((x - r - 1, y - r - 2, x + r + 1, y + r + 2), fill=C[pelo]); d.ellipse((x - r + 1, y - r + 1, x + r - 1, y + r + 2), fill=C["skin"]); e = (0, 1, 2, 3)[malo]; d.line((x - r // 2 - 1, y + e // 2, x - 1, y), fill=C["ink"]); d.line((x + 1, y, x + r // 2 + 1, y - e // 2 + (malo > 2) * 2), fill=C["ink"]); d.line((x - 2, y + r - 1 - (malo > 1), x + 2, y + r - 1 + (malo > 1)), fill=C["wine"])
    if k == 0: return emaus(False).resize((w, h), Image.NEAREST)
    if k == 1: d.polygon([(8, h), (14, 40), (30, 34), (46, 40), (52, h)], fill=C["blue"]); cabeza(30, 20, 13)
    elif k == 2:
        d.rectangle((0, 30, w, h), fill=C["white"]); d.line((0, 31, w, 31), fill=C["ice"], width=2); [cabeza(5 + i * 10, 22 + (i % 2) * 4, 5, ("brown", "ink", "tan")[i % 3]) for i in range(6)]; [d.rectangle((1 + i * 10, 29, 9 + i * 10, 33), fill=C[("red", "gold", "blue", "green")[i % 4]]) for i in range(6)]; [d.ellipse((6 + i * 13, 38, 14 + i * 13, 42), fill=C["sand"]) for i in range(4)]
    elif k == 3: d.rectangle((2, 34, w - 4, h), fill=C["cream"]); cabeza(16, 24, 8, "white"); d.polygon([(4, 40), (10, 32), (24, 33), (30, 42)], fill=C["red"]); cabeza(44, 18, 7, "tan"); d.polygon([(34, h), (38, 28), (50, 27), (56, h)], fill=C["gold"]); d.line((38, 34, 24, 26), fill=C["skin"], width=3)
    elif k == 4: return adultera(False).resize((w, h), Image.NEAREST)
    elif k == 5: d.polygon([(4, h), (6, 26), (18, 22), (26, 34), (28, h)], fill=C["blue"]); cabeza(16, 14, 8); d.polygon([(30, h), (36, 34), (50, 32), (57, h)], fill=C["sand"]); cabeza(42, 26, 8, "tan"); d.ellipse((22, 42, 42, 52), fill=C["gold"]); d.ellipse((25, 43, 39, 48), fill=C["sky"])
    else:
        d.rectangle((0, 36, w, h), fill=C["brown"]); [d.line((x, 36, x - 8, h), fill=C["choco"]) for x in range(4, w + 10, 9)]; d.rectangle((4, 4, 16, 26), fill=C["white"]); d.line((10, 4, 10, 26), fill=C["tan"]); d.rectangle((24, 28, 44, 40), fill=C["wine" if k == 6 else "green"]); cabeza(22, 20, 5, "ink"); d.rectangle((17, 26, 27, 40), fill=C["gold" if k == 6 else "red"]); cabeza(46, 18, 5, "tan"); d.rectangle((41, 24, 52, 40), fill=C["blue" if k == 6 else "slate"])
    return c


@lru_cache(None)
def cervatillo(k=1, marco_=True):
    """El cervatillo, de pie y con la cabeza vuelta."""
    c = capa(40, 48); d = lapiz(c); d.rectangle((0, 0, 39, 47), fill=C["cream"]); d.rectangle((0, 40, 39, 47), fill=C["sand"]); p = lambda q, k_: d.polygon(q, fill=C[k_])
    p([(8, 24), (14, 20), (26, 21), (29, 26), (26, 32), (12, 32), (7, 29)], "tan"); p([(24, 22), (24, 12), (29, 12), (30, 26)], "tan"); p([(20, 6), (27, 5), (31, 9), (29, 15), (23, 15), (17, 12)], "tan"); p([(26, 6), (30, 0), (32, 5), (29, 9)], "tan"); p([(23, 6), (19, 1), (18, 5)], "tan"); d.rectangle((17, 10, 19, 12), fill=C["ink"]); d.rectangle((23, 8, 24, 9), fill=C["ink"])
    for x in (11, 14, 24, 27): d.line((x, 30, x - (x < 13), 42), fill=C["brown"], width=2)
    [d.point((x, y), fill=C["white"]) for x, y in ((12, 23), (16, 22), (20, 24), (14, 26), (18, 27), (23, 26))]; d.line((7, 26, 5, 23), fill=C["white"], width=2); d.line((13, 32, 25, 32), fill=C["cream"]); c = marcodo(c, 5, "brown", "tan") if marco_ else c; return amplia(c, k) if k > 1 else c


@lru_cache(None)
def moderno(k, w=62, h=56):
    """Arte de los años treinta, para que el nuestro desentone."""
    c = capa(w, h); d = lapiz(c)
    if k == 0: d.rectangle((0, 0, w, h), fill=C["white"]); d.rectangle((0, 0, 24, 30), fill=C["red"]); d.rectangle((44, 40, w, h), fill=C["blue"]); d.rectangle((0, 46, 16, h), fill=C["gold"]); [d.line(q, fill=C["ink"], width=3) for q in ((25, 0, 25, h), (0, 31, w, 31), (44, 31, 44, h), (0, 46, 25, 46), (44, 14, w, 14))]
    elif k == 1: d.rectangle((0, 0, w, h), fill=C["sand"]); [d.polygon(q, fill=C[s], outline=C["ink"]) for q, s in (([(10, 50), (20, 8), (36, 30)], "grey"), ([(20, 8), (44, 14), (36, 30)], "sky"), ([(36, 30), (44, 14), (54, 44)], "tan"), ([(10, 50), (36, 30), (54, 44), (40, 55)], "brown"))]; d.ellipse((24, 14, 31, 21), fill=C["white"], outline=C["ink"]); d.ellipse((37, 28, 45, 36), fill=C["white"], outline=C["ink"]); d.point([(27, 17), (41, 32)], fill=C["ink"])
    else: d.rectangle((0, 0, w, h), fill=C["navy"]); [d.ellipse((x - r, y - r, x + r, y + r), fill=C[s]) for x, y, r, s in ((18, 20, 12, "orange"), (18, 20, 7, "gold"), (42, 34, 14, "mag"), (42, 34, 8, "mint"), (42, 34, 3, "ink"))]; d.line((0, 50, w, 6), fill=C["white"], width=2)
    return marcodo(c, 4, "white", "ice")


# ============ ÁMSTERDAM ============
_CANAL = dict(dia=((("wine", "choco"), ("brown", "choco"), ("tan", "brown"), ("slate", "coal"), ("red", "wine")), "white", "navy", "sky", "blue", "sky"), noche=((("coal", "ink"), ("navy", "ink"), ("dusk", "ink"), ("slate", "coal")), "slate", "gold", "peach", "ink", "navy"),
              oscuro=((("coal", "ink"), ("navy", "ink"), ("coal", "ink")), "slate", "ink", "ink", "ink", "navy"), gris=((("slate", "coal"), ("grey", "slate"), ("brown", "choco")), "ice", "navy", "slate", "slate", "grey"), ocaso=((("wine", "choco"), ("mag", "dusk"), ("brown", "ink"), ("choco", "ink")), "sand", "gold", "peach", "dusk", "orange"))


@lru_cache(None)
def casas_canal(seed, w, h, tipo="dia", alt=(84, 116), prende=None, cuadros=False):
    """Casas estrechas de Ámsterdam con hastiales escalonados, de campana y de cuello. prende: número de la única casa encendida. cuadros: el cervatillo en cada ventana."""
    r = random.Random(seed); im = capa(w, h); d = lapiz(im); P, piedra, vid, vid2, *_ = _CANAL[tipo]; x = -6; n = 0; ant = None
    while x < w:
        aw = r.choice((34, 38, 42)); ah = r.randint(*alt); y = h - ah; par = r.choice([q for q in P if q != ant]); ant = par; ca, so = par; m = x + aw // 2; g = r.randrange(3); on = prende == n
        d.rectangle((x, y, x + aw, h), fill=C[ca]); d.rectangle((x + aw - 4, y, x + aw, h), fill=C[so])
        if g == 0: [(d.rectangle((m - q, y - 6 * (j + 1), m + q, y - 6 * j), fill=C[ca]), d.line((m - q, y - 6 * (j + 1), m + q, y - 6 * (j + 1)), fill=C[piedra])) for j, q in enumerate(range(aw // 2 - 2, 2, -5))]
        elif g == 1: d.pieslice((x + 4, y - 26, x + aw - 4, y + 24), 180, 360, fill=C[ca]); d.arc((x + 4, y - 26, x + aw - 4, y + 24), 180, 360, fill=C[piedra], width=2); d.polygon([(x, y), (x + 7, y - 6), (x + 7, y)], fill=C[piedra]); d.polygon([(x + aw, y), (x + aw - 7, y - 6), (x + aw - 7, y)], fill=C[piedra])
        else: d.rectangle((m - 8, y - 22, m + 8, y), fill=C[ca]); d.polygon([(m - 10, y - 22), (m, y - 30), (m + 10, y - 22)], fill=C[piedra]); d.polygon([(x + 2, y), (m - 8, y - 16), (m - 8, y)], fill=C[piedra]); d.polygon([(x + aw - 2, y), (m + 8, y - 16), (m + 8, y)], fill=C[piedra])
        d.rectangle((m - 3, y - 14, m + 3, y - 6), fill=C[(vid if (on or prende is None) and tipo != "oscuro" or on else "ink")] if not on else C["gold"]); d.line((m, y - 18, m, y - 16), fill=C["ink"])
        for wy in range(y + 6, h - 26, 22):
            for wx in ((x + 5, x + aw // 2 + 2) if aw < 42 else (x + 4, x + 16, x + 28)):
                lit = on or (prende is None and (tipo in ("dia", "gris") or (tipo != "oscuro" and r.random() < .5))); a, b = ("gold", "cream") if on else (vid, vid2) if lit else ("ink", "coal"); ww = aw // 2 - 9 if aw < 42 else 8; d.rectangle((wx - 1, wy - 1, wx + ww + 1, wy + 15), fill=C[piedra]); d.rectangle((wx, wy, wx + ww, wy + 14), fill=C[a]); d.line((wx + ww // 2, wy, wx + ww // 2, wy + 14), fill=C[piedra]); d.line((wx, wy + 6, wx + ww, wy + 6), fill=C[piedra]); d.line((wx + 1, wy + 1, wx + 2, wy + 1), fill=C[b])
        d.rectangle((m - 6, h - 22, m + 5, h), fill=C[piedra]); d.rectangle((m - 4, h - 20, m + 3, h), fill=C["pine" if tipo == "dia" else "ink" if not on else "wine"]); d.line((x + aw, y, x + aw, h), fill=C["ink"]); x += aw + 1; n += 1
    return im


@lru_cache(None)
def _arbol(col="green", som="pine"):
    c = capa(44, 66); d = lapiz(c); d.rectangle((20, 36, 23, 65), fill=C["choco"]); r = random.Random(2); [d.ellipse((x, y, x + 16, y + 14), fill=C[k]) for k, n in ((som, 9), (col, 9)) for x, y in ((r.randint(1, 26), r.randint(1, 28)) for _ in range(n))]; return c


@lru_cache(None)
def barcaza(col="green", som="pine"):
    c = capa(92, 30); d = lapiz(c); d.polygon([(2, 12), (90, 10), (82, 27), (10, 27)], fill=C[col]); d.polygon([(6, 20), (86, 19), (82, 27), (10, 27)], fill=C[som]); d.line((2, 12, 90, 10), fill=C["cream"], width=2); d.rectangle((14, 3, 44, 11), fill=C["cream"]); [d.rectangle((x, 5, x + 5, 9), fill=C["navy"]) for x in (18, 27, 36)]; d.rectangle((56, 5, 72, 10), fill=C["brown"]); return contorno(c)


def canal(t, tipo="dia", seed=8, cam=0, prende=None, barco_=True, y=136, arboles=True):
    """Canal con su reflejo; (cam) desplaza las casas."""
    cie = {"dia": cielo_dia, "gris": _gris}.get(tipo, lambda: cielo("noche" if tipo in ("noche", "oscuro") else "ocaso"))().copy(); cn = dict(dia="white", gris="grey", ocaso="orange").get(tipo, "navy"); [pega(cie, nube(k + 5, 100, cn), (k * 150 + t * 5) % (W + 120) - 110, 6 + k * 13) for k in range(3)]
    im = cie; cc = casas_canal(seed, 560, 150, tipo, prende=prende); pega(im, cc, -cam, y - 150); d = lapiz(im); a, b = _CANAL[tipo][4:]; O = tipo in ("noche", "oscuro"); d.rectangle((0, y, W, y + 9), fill=C["coal" if O else "tan"]); d.line((0, y, W, y), fill=C["slate" if O else "sand"]); d.rectangle((0, y + 9, W, y + 17), fill=C["ink" if O else "brown"]); [d.line((x, y + 10, x, y + 16), fill=C["coal" if O else "choco"]) for x in range(5, W, 13)]
    if arboles: [pega(im, _arbol(*(("coal", "ink") if O else ("mint", "green") if tipo == "dia" else ("tan", "brown"))), x - cam % 130, y - 62) for x in (-20, 110, 240, 370)]
    h = H - y - 17; ref = np.array(cc.crop((cam, 150 - h * 2, cam + W, 150)).resize((W, h), Image.NEAREST).transpose(Image.FLIP_TOP_BOTTOM)); d = lapiz(im); d.rectangle((0, y + 18, W, H), fill=C[a]); X = np.array(im); f = np.arange(h)
    for k in f: s = int(round(1.6 * math.sin(k // 3 * .9 + t * 2.5))); q = np.roll(ref[k], s, 0); m = q[:, 3] > 0; m &= k % 3 < 2 - (k > h * .6); X[y + 17 + k][m] = q[m]
    im = Image.fromarray(X); d = lapiz(im)
    for k in range(26): xx = (k * 53 + t * (6 + k % 4 * 3)) % (W + 30) - 20; yy = y + 21 + (k * 17) % (h - 6); d.line((xx, yy, xx + 6 + k % 5 * 2, yy), fill=C[b])
    if barco_: pega(im, barcaza(*(("coal", "ink") if O else ("green", "pine"))), W + 20 - (t * 14) % (W + 150), y + 26 + 1.5 * math.sin(t * 2))
    return im


@lru_cache(None)
def estudio(noche=False):
    """Estudio de pintor: ventanal a la izquierda, tarima y lienzos apoyados."""
    im = Image.new("RGBA", (W, H), C["sand" if not noche else "slate"]); d = lapiz(im); r = random.Random(3); [d.point((r.randrange(W), r.randrange(150)), fill=C["tan" if not noche else "coal"]) for _ in range(160)]
    d.rectangle((14, 12, 96, 112), fill=C["choco"]); im.paste((cielo("noche") if noche else cielo_dia()).crop((60, 10, 138, 106)), (16, 14)); pega(im, casas_canal(4, 78, 44, "noche" if noche else "dia", alt=(18, 26)), 16, 66); d = lapiz(im); [d.line((x, 12, x, 112), fill=C["choco"], width=2) for x in (42, 68)]; [d.line((14, y, 96, y), fill=C["choco"], width=2) for y in (44, 78)]
    d.rectangle((0, 156, W, H), fill=C["brown" if not noche else "choco"]); d.line((0, 156, W, 156), fill=C["tan"]); [d.line((192 + (x - 192) * .7, 157, x, H), fill=C["choco" if not noche else "ink"]) for x in range(-80, 480, 32)]
    for x, w, h, c in ((110, 36, 48, "tan"), (122, 40, 36, "brown"), (346, 34, 54, "tan")): d.rectangle((x, 156 - h, x + w, 158), fill=C[c], outline=C["ink"]); d.rectangle((x + 4, 160 - h, x + w - 4, 154), outline=C["choco"])
    return im


@lru_cache(None)
def caballete(w=70, h=130):
    c = capa(w + 2, h + 2); d = lapiz(c); m = w // 2; [d.line(q, fill=C["ink"], width=7) for q in ((m, 2, 6, h - 2), (m, 2, w - 6, h - 2))]; [d.line(q, fill=C["brown"], width=4) for q in ((m, 2, 6, h - 2), (m, 2, w - 6, h - 2))]; d.rectangle((2, h * 3 // 5, w - 1, h * 3 // 5 + 6), fill=C["tan"], outline=C["ink"]); return c


def en_caballete(im, sp, x, y, h=130):
    """Cuadro sobre el caballete; (x, y) es el centro del borde inferior del cuadro."""
    c = caballete(max(60, sp.width * 3 // 4), h); pega(im, c, x - c.width // 2, y - h * 3 // 5); pega(im, sp, x - sp.width // 2, y - sp.height + 2)


@lru_cache(None)
def museo(col="pine", col2="green"):
    """Sala de museo con zócalo y tarima."""
    im = Image.new("RGBA", (W, H), C[col]); d = lapiz(im); [d.line((x, 0, x, 152), fill=C[col2]) for x in range(6, W, 22)]; d.rectangle((0, 0, W, 9), fill=C["cream"]); d.rectangle((0, 9, W, 12), fill=C["sand"]); d.rectangle((0, 146, W, 160), fill=C["cream"]); d.line((0, 147, W, 147), fill=C["white"]); d.rectangle((0, 157, W, 160), fill=C["sand"]); d.rectangle((0, 161, W, H), fill=C["tan"])
    for f, y in enumerate((161, 172, 186, 203)): [d.polygon([(192 + (x - 192) * (1 + f * .16), y), (192 + (x + 16 - 192) * (1 + f * .16), y), (192 + (x + 16 - 192) * (1 + (f + 1) * .16), y + 11 + f * 3), (192 + (x - 192) * (1 + (f + 1) * .16), y + 11 + f * 3)], fill=C["brown"]) for x in range(-96 + (f % 2) * 16, W + 96, 32)]
    return im


def cordon(im, xs, y=166, col="red"):
    d = lapiz(im)
    for a, b in zip(xs, xs[1:]): [d.ellipse((x - 1, y + 5 + 11 * (1 - ((x - (a + b) / 2) / ((b - a) / 2)) ** 2), x + 1, y + 8 + 11 * (1 - ((x - (a + b) / 2) / ((b - a) / 2)) ** 2)), fill=C[col]) for x in range(a, b, 2)]
    for x in xs: d.rectangle((x - 2, y, x + 2, y + 34), fill=C["gold"], outline=C["ink"]); d.ellipse((x - 4, y - 5, x + 4, y + 3), fill=C["gold"], outline=C["ink"]); d.rectangle((x - 7, y + 33, x + 7, y + 37), fill=C["sand"], outline=C["ink"])


@lru_cache(None)
def galeria(llena=1.0, rotulo=None):
    """Galería de arte: paredes granates con cuadros; llena 0-1 es lo que queda colgado (el resto deja su hueco claro)."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); d.rectangle((0, 0, W, 8), fill=C["sand"]); d.line((0, 9, W, 9), fill=C["tan"]); d.rectangle((0, 150, W, 162), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["tan"]); d.rectangle((0, 163, W, H), fill=C["brown"]); [d.line((192 + (x - 192) * .7, 163, x, H), fill=C["choco"]) for x in range(-80, 480, 30)]
    r = random.Random(6); S = [(16, 20, 44, 50), (70, 18, 60, 44), (140, 24, 40, 48), (190, 18, 64, 50), (264, 22, 42, 46), (316, 18, 54, 52), (20, 84, 56, 50), (88, 76, 40, 60), (140, 86, 60, 48), (212, 80, 44, 54), (268, 82, 50, 50), (328, 84, 42, 52)]; o = list(range(12)); r.shuffle(o)
    for q, k in enumerate(o):
        x, y, w, h = S[k]
        if q < 12 * llena: pega(im, marcodo(mini(k + 20, w - 10, h - 10), 5), x, y)
        else: d = lapiz(im); d.rectangle((x, y, x + w, y + h), fill=C["mag"]); d.rectangle((x, y, x + w, y + h), outline=C["dusk"]); d.point((x + w // 2, y - 4), fill=C["grey"])
    if rotulo: d = lapiz(im); a = ancho(rotulo, 16) + 20; d.rectangle((192 - a // 2, 60, 192 + a // 2, 92), fill=C["ink"], outline=C["gold"], width=2); texto(im, 193, 69, rotulo, 16, "gold", None, True)
    return im


@lru_cache(None)
def camara():
    """Cámara acorazada: puerta redonda abierta y cajas."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im)
    for y in range(6, 160, 22):
        for x in range(4, W, 30): d.rectangle((x, y, x + 27, y + 19), fill=C["grey" if (x + y) % 4 else "slate"], outline=C["coal"]); d.line((x + 1, y + 1, x + 26, y + 1), fill=C["ice"]); d.ellipse((x + 12, y + 7, x + 16, y + 11), fill=C["coal"])
    d.rectangle((0, 164, W, H), fill=C["coal"]); d.line((0, 164, W, 164), fill=C["ink"], width=2); [d.line((x, 166, x - 20, H), fill=C["ink"]) for x in range(0, W + 40, 40)]; d.ellipse((276, 4, 420, 172), fill=C["ink"]); d.ellipse((284, 10, 416, 166), fill=C["slate"], outline=C["ice"], width=3); d.ellipse((318, 50, 382, 124), fill=C["coal"], outline=C["gold"], width=3)
    [d.line((350, 87, 350 + 26 * math.cos(a), 87 + 30 * math.sin(a)), fill=C["gold"], width=4) for a in [k * math.pi / 3 for k in range(6)]]; [d.rectangle((346 + 66 * math.cos(a) - 4, 87 + 74 * math.sin(a) - 4, 346 + 66 * math.cos(a) + 4, 87 + 74 * math.sin(a) + 4), fill=C["ice"], outline=C["ink"]) for a in (2.2, 2.7, 3.14, 3.6, 4.1)]; return im


@lru_cache(None)
def plato_cocina():
    """Plató de programa de cocina."""
    im = Image.new("RGBA", (W, H), C["mint"]); d = lapiz(im); [d.rectangle((x, y, x + 14, y + 14), fill=C["green" if (x // 16 + y // 16) % 5 == 0 else "mint"], outline=C["green"]) for x in range(0, W, 16) for y in range(0, 128, 16)]
    d.rectangle((8, 34, 120, 40), fill=C["tan"], outline=C["ink"]); [(d.rectangle((x, 20, x + 13, 33), fill=C[c], outline=C["ink"]), d.rectangle((x + 2, 16, x + 11, 20), fill=C["brown"])) for x, c in ((16, "red"), (34, "gold"), (52, "blue"), (70, "cream"), (88, "ink"))]
    d.rectangle((0, 128, W, H), fill=C["cream"]); d.rectangle((0, 124, W, 134), fill=C["tan"], outline=C["ink"]); d.line((0, 126, W, 126), fill=C["sand"]); [d.rectangle((x, 142, x + 56, 210), outline=C["sand"], width=2) for x in range(8, W, 64)]
    for x in (40, 344): d.polygon([(x - 9, 0), (x + 9, 0), (x + 14, 10), (x - 14, 10)], fill=C["ink"]); d.ellipse((x - 11, 7, x + 11, 13), fill=C["white"])
    return im


@lru_cache(None)
def horno(abierto=False, dentro="cuadro"):
    """Horno de 120x96 con visor."""
    c = capa(122, 100); d = lapiz(c); d.rectangle((1, 1, 120, 98), fill=C["slate"]); d.rectangle((1, 1, 120, 20), fill=C["coal"]); [d.ellipse((x, 5, x + 11, 16), fill=C["cream"], outline=C["ink"]) for x in (8, 24)]; d.rectangle((46, 4, 112, 17), fill=C["ink"], outline=C["grey"]); d.rectangle((9, 28, 112, 88), fill=C["orange"], outline=C["ink"], width=3); d.rectangle((14, 33, 107, 83), fill=C["red"]); [d.line((16, y, 105, y), fill=C["wine"], width=2) for y in (50, 72)]; d.rectangle((24, 22, 97, 25), fill=C["ice"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def pizza(r=13):
    c = capa(2 * r + 6, r + 8); d = lapiz(c); d.ellipse((1, 1, 2 * r + 4, r + 5), fill=C["tan"]); d.ellipse((3, 2, 2 * r + 2, r + 3), fill=C["gold"]); [d.ellipse((x, y, x + 5, y + 3), fill=C["red"]) for x, y in ((6, 4), (r + 4, 3), (r, r - 2), (2 * r - 5, r - 4), (5, r - 3))]; [d.point((x, y), fill=C["green"]) for x, y in ((r - 2, 5), (r + 6, r - 1), (9, r - 1))]; return contorno(c)


@lru_cache(None)
def telefono40(k=1, cuelga=False):
    """Teléfono negro de baquelita con disco. 66x52."""
    c = capa(68, 54); d = lapiz(c); d.polygon([(10, 50), (14, 30), (24, 20), (42, 20), (52, 30), (56, 50)], fill=C["ink"]); d.line([(15, 31), (25, 21), (40, 21)], fill=C["slate"], width=2); d.ellipse((22, 26, 44, 47), fill=C["coal"], outline=C["grey"]); [d.ellipse((33 + 8 * math.cos(a) - 1, 36 + 8 * math.sin(a) - 1, 33 + 8 * math.cos(a) + 1, 36 + 8 * math.sin(a) + 1), fill=C["cream"]) for a in [q * .6 for q in range(10)]]; d.ellipse((30, 33, 36, 39), fill=C["cream"])
    y = 2 if cuelga else 8; d.rounded_rectangle((12, y, 54, y + 7), 4, fill=C["ink"]); d.rounded_rectangle((5, y, 19, y + 14), 5, fill=C["ink"]); d.rounded_rectangle((47, y, 61, y + 14), 5, fill=C["ink"]); d.line((14, y + 2, 50, y + 2), fill=C["slate"]); c = contorno(c, "slate"); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def telegrama(lineas=("FALSIFICACIÓN", "PODRIDA"), w=232, h=104, t=8, grande=16):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["sand"]); d.rectangle((4, 4, w - 3, h - 3), outline=C["tan"]); d.rectangle((1, 1, w, 20), fill=C["blue"]); texto(c, w // 2 + 1, 7, "TELEGRAMA", 8, "white", None, True); texto(c, 10, 26, "PARÍS, 4 OCT 1937" if w > 150 else "PARÍS, 1937", 8, "slate", None); d.line((8, 38, w - 8, 38), fill=C["tan"])
    for k, l in enumerate(lineas): m = ancho(l, grande) + 6; y = 48 + k * (grande + 9); d.rectangle((w // 2 - m // 2, y - 4, w // 2 + m // 2, y + grande + 2), fill=C["cream"]); texto(c, w // 2 + 2, y, l, grande, "ink", None, True)
    return contorno(c)


@lru_cache(None)
def tubo(k=1, vacio=False):
    """Tubo de estufa con un lienzo enrollado alrededor. 34x104."""
    c = capa(36, 106); d = lapiz(c); d.rectangle((9, 4, 26, 103), fill=C["slate"]); d.rectangle((9, 4, 13, 103), fill=C["grey"]); d.ellipse((9, 1, 26, 9), fill=C["ink"], outline=C["grey"])
    if not vacio: d.rectangle((4, 16, 31, 92), fill=C["sand"]); d.rectangle((4, 16, 9, 92), fill=C["cream"]); d.rectangle((25, 16, 31, 92), fill=C["tan"]); d.line((20, 16, 20, 92), fill=C["brown"]); [d.rectangle((3, y, 32, y + 3), fill=C["wine"]) for y in (28, 78)]; d.rectangle((21, 17, 24, 91), fill=C["blue"])
    c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def castillo():
    """Castillo de los Alpes con montañas."""
    im = cielo_dia().copy(); pega(im, montes(5, "sky", "white", (70, 110)), -40, 24); pega(im, montes(11, "blue", "ice", (50, 80)), -120, 40); d = lapiz(im); d.polygon([(180, 170), (214, 120), (330, 112), (384, 150), (384, 180), (170, 180)], fill=C["pine"])
    for x, y, w, h in ((230, 74, 74, 60), (214, 60, 18, 72), (300, 52, 20, 80)): d.rectangle((x, y, x + w, y + h), fill=C["cream"], outline=C["ink"]); d.rectangle((x + w - 5, y, x + w, y + h), fill=C["sand"])
    d.polygon([(224, 76), (238, 56), (296, 56), (310, 76)], fill=C["wine"], outline=C["ink"]); [d.polygon([(x - 3, y), (x + w // 2, y - 28), (x + w + 3, y)], fill=C["wine"], outline=C["ink"]) for x, y, w in ((214, 60, 18), (300, 52, 20))]; [d.rectangle((x, y, x + 6, y + 10), fill=C["navy"]) for x in (242, 258, 274, 288) for y in (84, 104)]; [d.rectangle((x, 72, x + 5, 80), fill=C["navy"]) for x in (220, 308)]
    d.rectangle((0, 168, W, H), fill=C["green"]); d.line((0, 168, W, 168), fill=C["mint"]); d.polygon([(150, H), (240, 168), (262, 168), (250, H)], fill=C["sand"]); r = random.Random(3); [(d.polygon([(x - 9, 176), (x, 146), (x + 9, 176)], fill=C["pine"]), d.rectangle((x - 1, 176, x + 1, 181), fill=C["choco"])) for x in (12, 34, 60, 92, 340, 366)]; return im


@lru_cache(None)
def jeep(p=0):
    c = capa(104, 62); d = lapiz(c); d.polygon([(4, 34), (8, 24), (52, 24), (60, 26), (98, 28), (100, 46), (4, 48)], fill=C["green"]); d.polygon([(4, 40), (100, 40), (100, 46), (4, 48)], fill=C["pine"]); d.line((56, 26, 62, 6), fill=C["ink"], width=3); d.line((58, 8, 62, 6), fill=C["ice"], width=2); d.polygon([(72, 32), (74, 36), (78, 36), (75, 39), (76, 43), (72, 41), (68, 43), (69, 39), (66, 36), (70, 36)], fill=C["white"]); d.rectangle((94, 30, 100, 37), fill=C["cream"]); d.rectangle((8, 12, 14, 26), fill=C["pine"])
    for x in (22, 82): d.ellipse((x - 12, 36, x + 12, 60), fill=C["ink"]); d.ellipse((x - 6, 42, x + 6, 54), fill=C["grey"]); a = p * .8; d.line((x - 5 * math.cos(a), 48 - 5 * math.sin(a), x + 5 * math.cos(a), 48 + 5 * math.sin(a)), fill=C["ink"], width=2)
    return contorno(c)


@lru_cache(None)
def camion(p=0, col="slate", som="coal", carga=None):
    """Camión de carga de 150x80; en la caja se ven marcos."""
    c = capa(152, 82); d = lapiz(c)
    if carga: [pega(c, marcodo(mini(k * 3 + 1, 22, 26 + k % 3 * 5), 4), 6 + k * 19, 6 + (k * 7) % 12) for k in range(4)]; d = lapiz(c)
    d.rectangle((2, 40, 98, 60), fill=C[col]); d.rectangle((2, 54, 98, 60), fill=C[som]); [d.line((x, 41, x, 58), fill=C[som]) for x in range(12, 98, 12)]; d.polygon([(102, 60), (102, 26), (122, 26), (130, 40), (148, 44), (148, 60)], fill=C[col]); d.polygon([(106, 30), (119, 30), (125, 41), (106, 41)], fill=C["sky"]); d.rectangle((102, 54, 148, 60), fill=C[som]); d.rectangle((143, 45, 148, 51), fill=C["gold"])
    for x in (24, 46, 128): d.ellipse((x - 11, 56, x + 11, 78), fill=C["ink"]); d.ellipse((x - 5, 62, x + 5, 72), fill=C["grey"]); a = p * .8; d.line((x - 4 * math.cos(a), 67 - 4 * math.sin(a), x + 4 * math.cos(a), 67 + 4 * math.sin(a)), fill=C["ink"], width=2)
    return contorno(c)


EUROPA = dict(amsterdam=(196, 52), roterdam=(190, 58), paris=(168, 88), monaco=(214, 134), berlin=(256, 52), alpes=(250, 100), irun=(128, 138), bilbao=(114, 138), linz=(272, 92))


@lru_cache(None)
def mapa_europa(rotulos=()):
    """Europa occidental sobre pergamino; EUROPA da las ciudades."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(11); tierra = lambda P: (d.line(P + P[:1], fill=C["sky"], width=7, joint="curve"), d.polygon(P, fill=C["cream"]), d.line(P + P[:1], fill=C["brown"], width=2))
    for _ in range(80): x, y = r.randrange(W), r.randrange(H); d.arc((x, y, x + 14, y + 6), 190, 350, fill=C["sky"])
    tierra([(400, 16), (330, 20), (296, 28), (262, 34), (236, 36), (232, 20), (238, 4), (228, 2), (220, 16), (222, 36), (208, 40), (198, 44), (190, 56), (176, 68), (164, 72), (150, 78), (140, 84), (118, 88), (108, 94), (126, 102), (136, 112), (136, 130), (128, 138), (100, 138), (74, 136), (62, 142), (68, 156), (62, 178), (60, 196), (74, 204), (86, 206), (92, 216), (124, 204), (142, 190), (146, 176), (156, 164), (176, 154), (180, 142), (196, 136), (214, 134), (226, 126), (238, 134), (252, 152), (272, 172), (284, 192), (292, 188), (288, 172), (300, 174), (292, 162), (270, 146), (258, 128), (262, 118), (272, 120), (284, 138), (306, 158), (322, 186), (334, 204), (346, 200), (340, 180), (356, 172), (400, 170)])
    tierra([(150, 70), (140, 72), (120, 74), (104, 80), (118, 70), (112, 62), (122, 54), (118, 44), (108, 34), (112, 18), (126, 14), (124, 24), (134, 28), (140, 44), (152, 54), (156, 62)]); tierra([(92, 40), (104, 42), (104, 56), (94, 64), (80, 62), (82, 48)]); tierra([(240, 158), (248, 156), (248, 172), (240, 172)]); tierra([(268, 196), (286, 194), (284, 204), (270, 202)]); tierra([(240, 142), (246, 140), (247, 152), (241, 153)])
    for q in ([(136, 130), (150, 138), (180, 142)], [(176, 68), (196, 78), (206, 92), (204, 110), (214, 134)], [(208, 40), (212, 56), (206, 72), (206, 92)], [(206, 92), (232, 102), (262, 104), (284, 92), (296, 72), (286, 44), (262, 34)], [(68, 156), (84, 156), (84, 180), (86, 206)]): [d.line([(a + (e - a) * f, b + (g - b) * f), (a + (e - a) * (f + .06), b + (g - b) * (f + .06))], fill=C["tan"]) for (a, b), (e, g) in zip(q, q[1:]) for f in np.arange(0, 1, .14)]
    for x, y in ((226, 108), (240, 104), (252, 108), (140, 140), (154, 144)): d.polygon([(x - 7, y + 6), (x, y - 7), (x + 7, y + 6)], fill=C["sand"], outline=C["tan"])
    for s in rotulos: x, y = EUROPA[s]; d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=C["red"], outline=C["ink"])
    d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=6); d.rectangle((7, 7, W - 8, H - 8), outline=C["tan"]); return im


@lru_cache(None)
def bilbao():
    """La ría con el Puente Colgante, montes y muelle."""
    im = _gris().copy(); pega(im, montes(9, "slate", None, (40, 70)), -60, 0); pega(im, montes(17, "pine", None, (30, 52)), -100, 14); pega(im, casas(5, 420, 60, "gris", (30, 48)), -10, 84); d = lapiz(im); d.rectangle((0, 142, W, 176), fill=C["slate"]); [d.line((x, y, x + 12, y), fill=C["grey"]) for x, y in ((k * 47 % W, 146 + k * 7 % 28) for k in range(26))]
    for x in (52, 250): [d.line((x + a, 30, x + a * 2.4, 144), fill=C["ink"], width=3) for a in (-5, 5)]; [d.line((x - 5 - (y - 30) * .06, y, x + 5 + (y - 30) * .06, y + 12), fill=C["ink"]) for y in range(34, 140, 13)]; [d.line((x + 5 + (y - 30) * .06, y, x - 5 - (y - 30) * .06, y + 12), fill=C["ink"]) for y in range(34, 140, 13)]
    d.rectangle((20, 52, 284, 57), fill=C["wine"], outline=C["ink"]); [d.line((x, 52, x + 6, 57), fill=C["ink"]) for x in range(22, 282, 8)]; [d.line([(52, 28), (x, 52)], fill=C["ink"]) for x in (20, 84, 116, 148)]; [d.line([(250, 28), (x, 52)], fill=C["ink"]) for x in (284, 218, 186, 154)]
    [d.line((x, 57, x + 4 * (1 if x < 132 else -1), 126), fill=C["ink"]) for x in (120, 144)]; d.rectangle((114, 126, 150, 138), fill=C["red"], outline=C["ink"]); d.rectangle((118, 129, 146, 133), fill=C["cream"]); d.rectangle((0, 176, W, H), fill=C["coal"]); d.line((0, 176, W, 176), fill=C["grey"], width=2); [d.line((x, 178, x - 14, H), fill=C["ink"]) for x in range(0, W + 30, 34)]; return im


@lru_cache(None)
def ruinas():
    """Edificio en ruinas al anochecer, sin símbolos."""
    im = degradado([(0, "ink"), (70, "coal"), (150, "slate"), (200, "grey")]).copy(); r = random.Random(8); d = lapiz(im)
    for x0, w, h, c in ((-10, 90, 120, "ink"), (100, 70, 84, "ink"), (190, 110, 132, "ink"), (310, 90, 96, "ink")):
        P = [(x0, 172)] + [(x0 + k * w / 7, 172 - h * (.6 + .4 * r.random()) * (1 if k not in (0, 7) else .5)) for k in range(8)] + [(x0 + w, 172)]; d.polygon(P, fill=C[c]); [d.rectangle((x, y, x + 9, y + 15), fill=C["slate"]) for x in range(x0 + 12, x0 + w - 14, 20) for y in range(172 - int(h * .5), 158, 26)]
    d.rectangle((0, 170, W, H), fill=C["coal"]); [d.polygon([(x, y), (x + r.randint(6, 20), y - r.randint(3, 12)), (x + r.randint(18, 34), y)], fill=C[r.choice(("slate", "ink", "grey", "slate"))], outline=C["ink"]) for x, y in ((r.randint(-10, W), r.randint(172, 214)) for _ in range(46))]; return im


@lru_cache(None)
def dibujos(k=0.0, w=230, h=150):
    """El libro de dibujos abierto por la portadilla; k 0-1 escribe la dedicatoria."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 4, w, h), fill=C["ink"]); d.rectangle((5, 2, w // 2, h - 5), fill=C["cream"]); d.rectangle((w // 2 + 1, 2, w - 4, h - 5), fill=C["cream"]); d.rectangle((w // 2 - 3, 2, w // 2 + 3, h - 5), fill=C["sand"]); pega(c, amplia(cervatillo(1, False), 2), 18, 24); d = lapiz(c); d.rectangle((18, 24, 98, 120), outline=C["tan"]); x0 = w // 2 + 62
    L = ("A MI", "QUERIDO", "FÜHRER, EN", "AGRADECIDO", "HOMENAJE"); n = int(sum(map(len, L)) * cl(k / .8))
    for j, l in enumerate(L):
        s = l[:max(0, n)]; n -= len(l); texto(c, x0 - ancho(l) // 2 - 4, 18 + j * 15, s, 8, "slate", None) if s else None
    d = lapiz(c); q = cl((k - .8) / .2); firma4(d, x0 - 42, 112, q) if q else None; return contorno(c)


def firma4(d, x, y, k, col="navy", e=1.0, w=2):
    """Firma inventada: una H, una v y una M con rúbrica."""
    P = [(0, 12), (4, -4), (3, 13), (3, 4), (12, 3), (13, -5), (11, 13), (18, 4), (22, 12), (27, 3), (31, 13), (35, -6), (41, 8), (48, -7), (50, 13), (56, 6), (60, 12), (65, 6), (69, 12), (76, 5), (84, 10), (30, 18), (8, 17)]; n = max(2, int(len(P) * k)); d.line([(x + a * e, y + b * e) for a, b in P[:n]], fill=C[col], width=w, joint="curve")


def flexo(im, x, y):
    d = lapiz(im); d.line([(x, y), (x - 16, y - 34), (x + 8, y - 58)], fill=C["ink"], width=5); d.line([(x, y), (x - 16, y - 34), (x + 8, y - 58)], fill=C["grey"], width=2); d.polygon([(x + 2, y - 66), (x + 16, y - 62), (x + 26, y - 40), (x + 2, y - 46)], fill=C["green"], outline=C["ink"]); d.ellipse((x + 8, y - 50, x + 22, y - 42), fill=C["cream"]); d.rectangle((x - 12, y, x + 12, y + 5), fill=C["green"], outline=C["ink"])


def telaranas(im, x, y, r, sx=1, sy=1, col="ice"):
    d = lapiz(im); A = [k * math.pi / 8 for k in range(5)]; [d.line((x, y, x + sx * r * math.cos(a), y + sy * r * math.sin(a)), fill=C[col]) for a in A]
    for q in (.35, .65, .95): d.line([(x + sx * r * q * math.cos(a) * (1 if k % 2 == 0 else .92), y + sy * r * q * math.sin(a) * (1 if k % 2 == 0 else .92)) for k, a in enumerate(A)], fill=C[col])


@lru_cache(None)
def florines(k=1):
    """Billete de 100 florines (inventado). 44x24."""
    c = capa(46, 26); d = lapiz(c); d.rectangle((1, 1, 44, 24), fill=C["ice"]); d.rectangle((3, 3, 42, 22), outline=C["blue"]); d.ellipse((6, 6, 18, 19), fill=C["sky"]); d.ellipse((10, 8, 14, 13), fill=C["blue"]); d.pieslice((8, 12, 16, 22), 180, 360, fill=C["blue"]); texto(c, 31, 9, "100", 8, "navy", None, True); return amplia(contorno(c), k)


@lru_cache(None)
def fajo_fl(n=3):
    c = capa(48, 16 + 4 * n); d = lapiz(c); h = 14 + 4 * n; d.rectangle((1, 1, 46, h), fill=C["sky"]); d.rectangle((1, 1, 46, 13), fill=C["ice"]); d.rectangle((4, 3, 43, 11), outline=C["blue"]); [d.line((1, y, 46, y), fill=C["blue"]) for y in range(16, h, 2)]; d.rectangle((19, 1, 27, h), fill=C["cream"]); d.rectangle((19, 14, 27, h), fill=C["sand"]); return contorno(c)


@lru_cache(None)
def silla4(col="wine"):
    c = capa(34, 58); d = lapiz(c); d.rectangle((3, 2, 9, 56), fill=C["brown"]); d.rectangle((3, 4, 11, 26), fill=C[col]); d.rectangle((3, 34, 30, 40), fill=C[col]); d.rectangle((25, 40, 29, 56), fill=C["brown"]); d.line((4, 3, 4, 55), fill=C["tan"]); return contorno(c)


def hilo(im, P, k=1.0, col="red"):
    """Hilo que cuelga un poco entre cada par de puntos."""
    d = lapiz(im); n = len(P) - 1; Q = []
    for j, (a, b) in enumerate(zip(P, P[1:])):
        for q in np.linspace(0, 1, 13): Q.append((a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q + 7 * math.sin(math.pi * q))) if (j + q) / n <= k else None
    if len(Q) > 1: d.line(Q, fill=C["ink"], width=4); d.line(Q, fill=C[col], width=2)
    return Q[-1] if Q else P[0]
