"""El prisionero español: la tienda, la posada de Pepeta, la cárcel de Bicêtre, el Saladero, la oficina de las cartas, Valladolid... (se apoya en colorado.py)."""
from colorado import *
from colorado import _cab, _f, _sanfran
from lisboa import celda, _lisboa
from madrid import casas, cielo_dia

GENTE.update({
    "blanco": dict(pelo="grey", pelo2="ice", traje="general", cuello="red", saco=AZUL, sombrero="plato", gorra="navy", gorra2="ink", gorra3="blue", bigote=1, perilla=1),
    "blancos": dict(pelo="grey", pelo2="ice", traje="general", cuello="red", saco=AZUL, sombrero=None, bigote=1, perilla=1), "preso10": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("grey", "slate", "ice"), sombrero=None, bigote=1, perilla=1),
    "cura0": dict(pelo="grey", pelo2="ice", traje="obrero", saco=("coal", "ink", "slate"), sombrero=None, patillas=1, gafas=1), "tendero0": _cab(ROJO, ("sky", "blue", "ice"), "wine", bigote=1), "tenderoc": _cab(ROJO, ("sky", "blue", "ice"), "wine", bigote=1, sombrero="gorra", gorra="tan", gorra2="brown", gorra3="sand"),
    "nemo": dict(pelo="ink", pelo2="slate", traje="general", cuello="red", saco=AZUL, sombrero="plato", gorra="navy", gorra2="ink", gorra3="blue", bigote=1), "nemot": _cab(NEGRO, PARDA, "green", bigote=1, **_f("coal", "ink", "slate")), "nemos": _cab(NEGRO, PARDA, "green", bigote=1),
    "nemoc": dict(pelo="ink", pelo2="slate", traje="obrero", saco=("coal", "ink", "slate"), sombrero=None, bigote=1), "nemon": dict(pelo="ink", pelo2="slate", traje="obrero", saco=("white", "ice", "white"), sombrero=None, bigote=1),
    "vidocq": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("brown", "choco", "tan"), sombrero=None, patillas=1, tupe=1), "vidocqp": dict(pelo="choco", pelo2="brown", traje="militar", saco=AZUL, hombro="gold", sombrero="plato", gorra="navy", gorra2="ink", gorra3="blue", patillas=1),
    "telas": _cab(GRIS, VERDE, "cream", patillas=1, sombrero="chistera"), "carcelero": dict(pelo="brown", pelo2="tan", traje="militar", saco=("slate", "coal", "grey"), sombrero="gorra", gorra="slate", gorra2="coal", gorra3="grey", barba=1, bigote=1),
    "pre0": dict(pelo="ink", pelo2="slate", traje="obrero", saco=("tan", "brown", "sand"), sombrero="gorra", gorra="wine", gorra2="ink", gorra3="red", barba=1), "pre1": dict(pelo="orange", pelo2="tan", traje="obrero", saco=("slate", "coal", "grey"), sombrero=None, bigote=1), "pre2": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("green", "pine", "mint"), sombrero=None, patillas=1),
    "maestrop": dict(pelo="ice", pelo2="white", traje="obrero", saco=("wine", "choco", "mag"), sombrero=None, barba=1, bigote=1, gafas=1), "milcanal": dict(pelo="choco", pelo2="brown", traje="militar", saco=("slate", "coal", "grey"), hombro="gold", sombrero=None, barba=1, bigote=1),
    "reiss": _cab(NEGRO, GRISA, "wine", bigote=1, perilla=1, gafas=1), "elegante": _cab(NEGRO, ("dusk", "coal", "mag"), "gold", bigote=1, sombrero="chistera"), "medico10": _cab(GRIS, NEGRA, "wine", barba=1, bigote=1, gafas=1, sombrero="chistera"),
    "cartero10": dict(pelo="brown", pelo2="tan", traje="militar", saco=("blue", "navy", "sky"), sombrero="plato", gorra="blue", gorra2="navy", gorra3="sky", bigote=1), "cartero1": dict(pelo="sand", pelo2="cream", traje="militar", saco=("navy", "ink", "blue"), sombrero="plato", gorra="navy", gorra2="ink", gorra3="blue"),
    "suizo": _cab(RUBIO, VERDE, "red", bigote=1, **_f("green", "pine", "mint")), "poliE": dict(pelo="ink", pelo2="slate", traje="militar", saco=("slate", "coal", "grey"), sombrero="plato", gorra="slate", gorra2="coal", gorra3="grey", bigote=1),
    "touls": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("brown", "choco", "tan"), sombrero="boina", gorra="navy", gorra2="ink", gorra3="blue", bigote=1), "consulf": _cab(GRIS, AZUL, "red", bigote=1, sombrero="bombin"),
    "ingles10": _cab(RUBIO, ARENA, "green", bigote=1, sombrero="gorra", gorra="sand", gorra2="tan", gorra3="cream"), "fondista0": _cab(NEGRO, ("cream", "sand", "white"), "wine", bigote=1, sombrero="calvo"), "banq10": _cab(CANO, NEGRA, "gold", patillas=1, sombrero="calvo"),
    "tranchard": _cab(CASTAÑO, AZUL, "red", barba=1, bigote=1, sombrero="bombin"), "gallo": _cab(NEGRO, GRANA, "gold", bigote=1, tupe=1), "elliot": _cab(GRIS, NEGRA, "sky", bigote=1), "am0": _cab(ROJO, PARDA, "green", bigote=1), "am1": _cab(CANO, AZUL, "wine", gafas=1),
    "santac": dict(pelo="ice", pelo2="white", traje="general", cuello="green", saco=VERDE, sombrero=None, barba=1, bigote=1), "lector0": _cab(NEGRO, GRISA, "red", sombrero="bombin"), "lector1": _cab(CASTAÑO, VERDE, "gold", barba=1),
})
_FG = lambda s, l, p, h, t=None, c=None: (s, l, p, h, t, c)
FIGURAS.update({
    "blanco": _FG("navy", "blue", "cream", "grey", "plato", "navy"), "preso10": _FG("grey", "ice", "slate", "grey"), "cura10": _FG("coal", "slate", "ink", "grey"), "tendero": _FG("sky", "ice", "brown", "orange"), "tenderoc": _FG("sky", "ice", "brown", "orange", "gorra", "tan"),
    "nemo": _FG("brown", "tan", "coal", "ink", "fieltro", "coal"), "vidocq": _FG("brown", "tan", "coal", "choco"), "telas": _FG("pine", "green", "coal", "grey", "chistera", "ink"), "carcelero": _FG("slate", "grey", "ink", "brown", "gorra", "slate"),
    "pre0": _FG("tan", "sand", "brown", "ink", "gorra", "wine"), "pre1": _FG("slate", "grey", "coal", "orange"), "pre2": _FG("green", "mint", "brown", "choco"), "milcanal": _FG("slate", "grey", "coal", "choco"), "elegante": _FG("dusk", "mag", "ink", "ink", "chistera", "ink"),
    "medico10": _FG("coal", "slate", "ink", "grey", "chistera", "ink"), "cartero10": _FG("blue", "sky", "navy", "brown", "plato", "blue"), "cartero1": _FG("navy", "blue", "ink", "sand", "plato", "navy"), "suizo": _FG("pine", "green", "brown", "tan", "fieltro", "green"),
    "poliE": _FG("slate", "grey", "coal", "ink", "plato", "slate"), "touls": _FG("brown", "tan", "choco", "choco", "boina", "navy"), "consulf": _FG("navy", "blue", "ink", "grey", "bombin", "coal"), "ingles10": _FG("tan", "sand", "brown", "tan", "gorra", "sand"),
    "fondista": _FG("cream", "white", "brown", "ink"), "tranchard": _FG("navy", "blue", "coal", "choco", "bombin", "coal"), "gallo": _FG("wine", "mag", "coal", "ink"), "santac": _FG("pine", "green", "cream", "ice"), "banq10": _FG("coal", "slate", "ink", "ice"),
})
DAMAS.update({
    "anita0": dict(pelo=("ink", "slate"), saco=("coal", "ink", "slate"), adorno=None, cuello="cruz"), "anitab": dict(pelo=("ink", "slate"), saco=("white", "ice", "white"), adorno=None, cuello="cruz"),
    "directora": dict(pelo=("grey", "ice"), saco=("coal", "ink", "slate"), adorno=None, cuello="encaje"), "moza": dict(pelo=("choco", "brown"), saco=("green", "pine", "mint"), adorno=None, cuello="chal"), "copista": dict(pelo=("tan", "sand"), saco=("blue", "navy", "sky"), adorno=None, cuello="encaje"),
    "copista2": dict(pelo=("ink", "slate"), saco=("wine", "choco", "mag"), adorno=None, cuello="encaje"), "copista3": dict(pelo=("orange", "peach"), saco=("green", "pine", "mint"), adorno=None, cuello="encaje"), "mary": dict(pelo=("orange", "peach"), saco=("dusk", "coal", "mag"), adorno=None, cuello="encaje"),
})


# ============ PERSONAJES ============
def _delantal(s, col="white", som="ice"):
    s = s.copy(); d = lapiz(s); d.polygon([(38, 112), (82, 112), (90, 140), (30, 140)], fill=C[col], outline=C["ink"]); d.line((82, 114, 88, 139), fill=C[som], width=3); [d.line(q, fill=C[col], width=4) for q in ((40, 114, 36, 98), (80, 114, 84, 98))]; return s


@lru_cache(500)
def tendero(boca=0.0, parpado=False, mira=0, gesto="normal"): return _delantal(retrato("tendero0", boca, parpado, mira, gesto))


@lru_cache(500)
def fondista(boca=0.0, parpado=False, mira=0, gesto="normal"): return _delantal(retrato("fondista0", boca, parpado, mira, gesto))


def _sotana(s, bonete=True):
    """Pone sotana, alzacuello y bonete a un retrato."""
    c = capa(120, 146); c.alpha_composite(s, (0, 6)); d = lapiz(c); d.polygon([(42, 100), (60, 108), (78, 100), (88, 110), (92, 146), (28, 146), (32, 110)], fill=C["coal"]); d.polygon([(62, 108), (78, 100), (88, 110), (92, 146), (62, 146)], fill=C["ink"]); [d.ellipse((58, y, 62, y + 4), fill=C["slate"]) for y in range(114, 146, 8)]
    d.polygon([(46, 94), (74, 94), (74, 103), (60, 108), (46, 103)], fill=C["ink"]); d.rectangle((54, 97, 66, 104), fill=C["white"])
    if bonete: d.polygon([(36, 40), (33, 18), (60, 12), (87, 18), (84, 40), (60, 44)], fill=C["coal"], outline=C["ink"]); d.polygon([(60, 12), (87, 18), (84, 40), (60, 44)], fill=C["ink"]); [d.line(q, fill=C["slate"]) for q in ((34, 19, 60, 25), (60, 25, 86, 19), (60, 25, 60, 42))]; d.ellipse((54, 4, 66, 15), fill=C["slate"], outline=C["ink"])
    return contorno(c)


@lru_cache(500)
def capellan(boca=0.0, parpado=False, mira=0, gesto="normal"): return _sotana(retrato("cura0", boca, parpado, mira, gesto))


def _velo(s, flores=True):
    """Velo de primera comunión con corona de flores."""
    c = capa(132, 146); d = lapiz(c); d.polygon([(66, 6), (100, 22), (110, 60), (120, 146), (12, 146), (22, 60), (32, 22)], fill=C["white"]); d.polygon([(100, 22), (110, 60), (120, 146), (104, 146), (98, 60)], fill=C["ice"]); c.alpha_composite(s, (6, 6)); d = lapiz(c)
    d.polygon([(66, 8), (92, 18), (104, 44), (106, 84), (98, 60), (92, 38), (66, 26), (40, 38), (34, 60), (26, 84), (28, 44), (40, 18)], fill=C["white"]); d.line([(98, 60), (92, 38), (66, 26), (40, 38), (34, 60)], fill=C["ice"])
    if flores: [(d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["cream"], outline=C["sand"]), d.point((x, y), fill=C["gold"])) for x, y in ((40, 34), (50, 28), (61, 25), (72, 25), (83, 29), (92, 35))]
    return contorno(c)


def _chiquilla(s, lazo="white"):
    """Quita moño, pendientes y carmín a un retrato de dama y le pone trenzas con lazo."""
    a = np.array(s); a[:18] = 0; r = np.array(C["red"]); m = (a[74:90] == r).all(-1); a[74:90][m] = C["skin3"]; c = Image.fromarray(a); d = lapiz(c); d.pieslice((30, 14, 90, 76), 200, 340, fill=C["ink"]) if False else None
    for x in (30, 82): d.rectangle((x - 3, 62, x + 11, 96), fill=(0, 0, 0, 0)); [d.ellipse((x + k % 2, y, x + 8 + k % 2, y + 11), fill=C["ink"], outline=C["slate"]) for k, y in enumerate(range(62, 104, 9))]; d.polygon([(x - 2, 102), (x + 4, 107), (x - 2, 112)], fill=C[lazo], outline=C["ink"]); d.polygon([(x + 10, 102), (x + 4, 107), (x + 10, 112)], fill=C[lazo], outline=C["ink"])
    return c


@lru_cache(500)
def comunion(boca=0.0, parpado=False, mira=0, gesto="normal"): return _velo(_chiquilla(dama("anitab", boca, parpado, mira, gesto), "ice"))


@lru_cache(500)
def anita(boca=0.0, parpado=False, mira=0, gesto="normal"): return contorno(_chiquilla(dama("anita0", boca, parpado, mira, gesto)))


@lru_cache(500)
def nemo(k, boca=0.0, parpado=False, mira=0, gesto="pillo"):
    """El mismo timador: 0 de coronel, 1 de capellán, 2 de niña, 3 de paisano."""
    s = retrato(("nemo", "nemoc", "nemon", "nemot")[k], boca, parpado, mira, gesto); return _sotana(s) if k == 1 else _velo(s) if k == 2 else s


NEM = lambda k: lambda b, p, m, g: nemo(k, b, p, m, g)


@lru_cache(None)
def curita(pose="pie", paso=0, izq=False):
    """El capellán de cuerpo entero, con sotana hasta los pies y teja."""
    s = figura("cura10", pose, paso, False); c = capa(60, 80); c.alpha_composite(s, (2, 4)); d = lapiz(c); y = 4 + (pose == "anda" and paso % 2)
    d.polygon([(20, 32 + y), (36, 32 + y), (42, 70), (14, 70)], fill=C["coal"], outline=C["ink"]); d.line((21, 34 + y, 16, 68), fill=C["slate"]); d.rectangle((28, 24 + y, 35, 26 + y), fill=C["white"]); d.line((28, 36 + y, 28, 66), fill=C["ink"]); d.line((26, 34 + y, 28, 48 + y), fill=C["slate"], width=4); d.rectangle((27, 48 + y, 31, 52 + y), fill=C["skin"])
    d.ellipse((14, 6 + y, 48, 12 + y), fill=C["ink"]); d.pieslice((22, y - 1, 38, 15 + y), 180, 360, fill=C["ink"]); c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def nina10(luto=True, paso=0, izq=False):
    """Anita de cuerpo entero, con lazo."""
    c = capa(40, 70); d = lapiz(c); a, b = ("coal", "slate") if luto else ("white", "ice"); y = paso % 2; [d.rectangle((x + (2 if paso % 4 == q else 0), 56, x + 4 + (2 if paso % 4 == q else 0), 67), fill=C["ink"]) for x, q in ((14, 1), (21, 3))]
    d.polygon([(14, 26 + y), (25, 26 + y), (32, 58), (7, 58)], fill=C[a]); d.line((14, 28 + y, 9, 57), fill=C[b], width=2); d.line((20, 32 + y, 23, 44 + y), fill=C[b], width=4); d.rectangle((21, 43 + y, 25, 46 + y), fill=C["skin"]); d.rectangle((16, 22 + y, 22, 26 + y), fill=C["skin2"]); d.rectangle((13, 8 + y, 26, 22 + y), fill=C["skin"])
    d.rectangle((11, 5 + y, 26, 11 + y), fill=C["ink"]); d.rectangle((10, 8 + y, 14, 32 + y), fill=C["ink"]); d.rectangle((22, 14 + y, 23, 16 + y), fill=C["ink"]); d.polygon([(8, 4 + y), (14, 7 + y), (8, 11 + y)], fill=C["white" if luto else "sky"]); d.polygon([(20, 4 + y), (14, 7 + y), (20, 11 + y)], fill=C["white" if luto else "sky"])
    c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def moza(pose="pie", paso=0, izq=False):
    """La muchacha de la fonda, con delantal."""
    s = damita("moza", pose, paso, False).copy(); d = lapiz(s); y = paso % 2 if pose == "anda" else 0; d.polygon([(32, 40 + y), (40, 40 + y), (46, 68), (32, 68)], fill=C["white"], outline=C["ice"]); return s.transpose(Image.FLIP_LEFT_RIGHT) if izq else s


@lru_cache(None)
def fondistita(izq=False):
    s = figura("fondista", "pie", 0).copy(); d = lapiz(s); d.rectangle((22, 38, 36, 60), fill=C["white"], outline=C["ink"]); return s.transpose(Image.FLIP_LEFT_RIGHT) if izq else s


@lru_cache(None)
def tenderito(pose="pie", paso=0, izq=False):
    s = figura("tendero", pose, paso).copy(); d = lapiz(s); y = 1 if pose == "anda" and paso % 2 else 0; d.rectangle((24, 36 + y, 35, 58 + y), fill=C["white"], outline=C["ink"]); return s.transpose(Image.FLIP_LEFT_RIGHT) if izq else s


@lru_cache(None)
def carton(q, pie=True):
    """Recorta en cartón, con borde blanco y peana, un retrato (nombre) o lo que devuelva una función."""
    sp = q() if callable(q) else (dama if q in DAMAS else retrato)(q); w, h = sp.size; c = capa(w + 12, h + 16); m = sp.getchannel("A").point(lambda v: 255 if v else 0); b = Image.new("RGBA", sp.size, C["white"]); b.putalpha(m)
    for dx in range(-4, 5, 2):
        for dy in range(-4, 5, 2): c.alpha_composite(b, (6 + dx, 6 + dy))
    c.alpha_composite(sp, (6, 6)); d = lapiz(c)
    if pie: d.rectangle((w // 2 - 32, h + 6, w // 2 + 44, h + 13), fill=C["tan"], outline=C["ink"])
    return contorno(c)


def cae_carton(im, sp, t, t0, x, base):
    """Figura de cartón de pie en (x centro, base) que se vence hacia atrás en t0."""
    q = cl((t - t0) / .35) if t > t0 else 0
    if q >= 1: d = lapiz(im); d.rectangle((x - sp.width // 2, base - 6, x + sp.width // 2, base), fill=C["white"], outline=C["ink"]); return
    h = max(6, int(sp.height * math.cos(q * 1.5))); s = sp if q == 0 else sp.resize((sp.width, h), Image.NEAREST); pega(im, s, x - s.width // 2, base - s.height)


# ============ LUGARES ============
def _ventana(im, x, y, w, h, v, marco_="cream"):
    """Ventana de cuatro cristales con la vista v ya recortada (o un color)."""
    d = lapiz(im); d.rectangle((x - 4, y - 4, x + w + 3, y + h + 3), fill=C[marco_], outline=C["ink"], width=1)
    if isinstance(v, str): d.rectangle((x, y, x + w - 1, y + h - 1), fill=C[v])
    else: im.paste(v.resize((w, h), Image.NEAREST).convert("RGB"), (x, y))
    d = lapiz(im); d.line((x + w // 2, y, x + w // 2, y + h - 1), fill=C[marco_], width=3); d.line((x, y + h // 2, x + w - 1, y + h // 2), fill=C[marco_], width=3); d.rectangle((x - 7, y + h + 3, x + w + 6, y + h + 8), fill=C[marco_], outline=C["ink"])


@lru_cache(None)
def pueblo_ing(w=200, h=100):
    """Casitas inglesas con tejado de paja y un seto."""
    c = degradado([(0, "sky"), (60, "ice"), (90, "cream")], w, h); d = lapiz(c); d.rectangle((0, h - 22, w, h), fill=C["green"])
    for x, a, b in ((8, "cream", "sand"), (76, "peach", "tan"), (140, "white", "sand")): d.rectangle((x, h - 52, x + 48, h - 14), fill=C[a], outline=C["ink"]); d.polygon([(x - 6, h - 50), (x + 8, h - 74), (x + 42, h - 74), (x + 54, h - 50)], fill=C[b], outline=C["ink"]); d.rectangle((x + 8, h - 42, x + 18, h - 32), fill=C["blue"], outline=C["ink"]); d.rectangle((x + 28, h - 38, x + 40, h - 14), fill=C["wine"], outline=C["ink"]); d.rectangle((x + 34, h - 84, x + 40, h - 72), fill=C["brown"], outline=C["ink"])
    d.rectangle((0, h - 14, w, h), fill=C["mint"]); return c


@lru_cache(None)
def _tiendita():
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.line((x, 0, x, H), fill=C["choco"]) for x in range(0, W, 14)]; d.rectangle((0, 0, W, 6), fill=C["sand"], outline=C["ink"]); r = random.Random(8)
    for y in (48, 92, 136):
        x = 6
        while x < 206:
            k = r.randrange(3); q = r.choice(("gold", "sky", "mint", "cream", "orange", "red"))
            if k == 0: d.rectangle((x, y - 24, x + 14, y - 1), fill=C[q], outline=C["ink"]); d.rectangle((x + 2, y - 17, x + 12, y - 10), fill=C["cream"]); x += 19
            elif k == 1: d.rectangle((x, y - 20, x + 15, y - 1), fill=C["ice"], outline=C["ink"]); d.rectangle((x + 1, y - 13, x + 14, y - 2), fill=C[q]); d.rectangle((x + 2, y - 25, x + 13, y - 20), fill=C["brown"], outline=C["ink"]); x += 20
            else: d.rectangle((x, y - 15, x + 22, y - 1), fill=C[q], outline=C["ink"]); d.rectangle((x + 4, y - 11, x + 18, y - 5), fill=C["cream"]); x += 27
        d.rectangle((0, y, 228, y + 6), fill=C["tan"], outline=C["ink"])
    _ventana(im, 296, 30, 74, 76, pueblo_ing().crop((0, 0, 110, 100)), "tan"); d = lapiz(im); d.rectangle((236, 16, 284, 170), fill=C["green"], outline=C["ink"], width=2); im.paste(pueblo_ing().crop((130, 20, 166, 80)).convert("RGB"), (242, 26)); d = lapiz(im); d.rectangle((242, 26, 277, 85), outline=C["ink"]); d.rectangle((242, 98, 278, 158), outline=C["pine"], width=2); d.ellipse((239, 90, 245, 96), fill=C["gold"], outline=C["ink"])
    d.rectangle((0, 170, W, H), fill=C["brown"]); [d.line((0, y, W, y), fill=C["choco"]) for y in (178, 190, 204)]; return im


def tiendita(t, campana=0.0):
    """La tiendecita inglesa; campana > 0 hace bailar la campanilla de la puerta. El mostrador va aparte."""
    im = _tiendita().copy(); d = lapiz(im); a = math.sin(t * 26) * 5 * campana; d.line((260, 6, 260, 12), fill=C["ink"], width=2); d.polygon([(260 + a, 11), (267 + a * 1.6, 23), (253 + a * 1.6, 23)], fill=C["gold"], outline=C["ink"]); return im


def mostrador10(im, y=150, col="tan", som="brown"):
    d = lapiz(im); d.rectangle((-1, y, W, H), fill=C[som], outline=C["ink"]); d.rectangle((-1, y, W, y + 9), fill=C[col], outline=C["ink"]); [d.rectangle((x, y + 16, x + 58, H + 4), outline=C["choco"], width=2) for x in range(8, W, 74)]


@lru_cache(None)
def balanza10():
    c = capa(64, 50); d = lapiz(c); d.rectangle((12, 40, 52, 48), fill=C["red"], outline=C["ink"]); d.rectangle((29, 14, 35, 41), fill=C["gold"], outline=C["ink"]); d.line((8, 16, 56, 16), fill=C["gold"], width=3); [d.pieslice((x, 14, x + 24, 34), 0, 180, fill=C["ice"], outline=C["ink"]) for x in (0, 38)]; return contorno(c)


@lru_cache(None)
def _posada(tipo="dia"):
    im = cielo_dia().copy() if tipo == "dia" else cielo("noche").copy(); s = casas(21, W, 150, "dia" if tipo == "dia" else "noche", (70, 100)); pega(im, s, 0, 180 - s.height); d = lapiz(im); d.rectangle((86, 26, 298, 180), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((86, 140, 298, 180), fill=C["sand"]); d.line((86, 140, 298, 140), fill=C["tan"])
    d.polygon([(76, 27), (92, 10), (292, 10), (308, 27)], fill=C["orange"], outline=C["ink"]); [d.line((x, 12, x - 4, 26), fill=C["tan"]) for x in range(96, 304, 8)]
    for x in (102, 172, 242):
        d.rectangle((x, 60, x + 40, 100), fill=C["blue"] if tipo == "dia" else C["gold"], outline=C["ink"]); [d.rectangle((q, 60, q + 9, 100), fill=C["green"], outline=C["ink"]) for q in (x, x + 31)]; d.rectangle((x - 5, 98, x + 45, 102), fill=C["ink"]); [d.line((q, 88, q, 98), fill=C["ink"]) for q in range(x - 5, x + 46, 5)]; d.line((x - 5, 88, x + 45, 88), fill=C["ink"]); r = random.Random(x); [d.ellipse((q, 83, q + 5, 88), fill=C[r.choice(("red", "mag", "gold"))]) for q in range(x - 4, x + 42, 9)]
    d.rectangle((112, 32, 272, 52), fill=C["blue"], outline=C["ink"]); d.rectangle((115, 35, 269, 49), outline=C["ice"]); texto(im, 193, 39, "POSADA DE PEPETA", 8, "white", None, True); d = lapiz(im)
    d.pieslice((168, 108, 216, 156), 180, 360, fill=C["choco"], outline=C["ink"]); d.rectangle((168, 132, 216, 180), fill=C["choco"], outline=C["ink"]); d.rectangle((169, 131, 215, 179), fill=C["choco"]); [d.rectangle(q, fill=C["ice"], outline=C["blue"]) for q in ((98, 142, 160, 178), (224, 142, 288, 178))]; [d.polygon([(x + 8, y), (x + 15, y + 6), (x + 8, y + 12), (x + 1, y + 6)], fill=C[k]) for a in (100, 226) for i, x in enumerate(range(a, a + 58, 15)) for j, y in enumerate((145, 161)) for k in (("blue", "gold")[(i + j) % 2],)]
    d.rectangle((0, 180, W, H), fill=C["sand"]); r = random.Random(3); [d.line((x, y, x + 7, y), fill=C["tan"]) for x, y in ((r.randrange(W), r.randrange(184, H)) for _ in range(70))]
    for x in (34, 344): d.rectangle((x - 13, 158, x + 13, 180), fill=C["tan"], outline=C["ink"]); d.rectangle((x - 2, 130, x + 2, 158), fill=C["brown"]); d.ellipse((x - 24, 92, x + 24, 138), fill=C["green"], outline=C["ink"]); [d.ellipse((x + a, b, x + a + 7, b + 7), fill=C["orange"], outline=C["ink"]) for a, b in ((-18, 106), (-4, 98), (9, 110), (-9, 120), (3, 124), (12, 98))]
    return im


def posada(t, tipo="dia"): return _posada(tipo).copy()


@lru_cache(None)
def sacristia():
    """El despacho del capellán: pared encalada, crucifijo, estante y vela."""
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); r = random.Random(5); [d.line((x, y, x + 5, y), fill=C["tan"]) for x, y in ((r.randrange(W), r.randrange(8, 126)) for _ in range(50))]; d.rectangle((0, 126, W, H), fill=C["brown"]); d.line((0, 126, W, 126), fill=C["choco"], width=3)
    d.rectangle((186, 20, 194, 74), fill=C["choco"], outline=C["ink"]); d.rectangle((170, 34, 210, 42), fill=C["choco"], outline=C["ink"]); d.rectangle((187, 35, 193, 41), fill=C["choco"]); d.pieslice((22, 18, 82, 78), 180, 360, fill=C["ink"]); d.rectangle((22, 48, 82, 96), fill=C["ink"]); im.paste(cielo("noche").crop((26, 24, 79, 67)), (26, 48)); d = lapiz(im); d.pieslice((26, 22, 78, 74), 180, 360, fill=C["navy"]); [d.rectangle((x, 22, x + 3, 96), fill=C["slate"], outline=C["ink"]) for x in (38, 51, 64)]
    d.rectangle((290, 66, 376, 72), fill=C["choco"], outline=C["ink"]); [d.rectangle((292 + k * 12, 38 + k % 3 * 4, 302 + k * 12, 65), fill=C[q], outline=C["ink"]) for k, q in enumerate(("wine", "green", "blue", "wine", "tan", "pine", "wine"))]; return im


@lru_cache(None)
def colegio10():
    """Vestíbulo del internado: escalera, orla de alumnas y suelo de damero."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); d.rectangle((0, 92, W, 156), fill=C["blue"]); d.line((0, 92, W, 92), fill=C["navy"], width=4); [d.rectangle((x, 100, x + 40, 148), outline=C["sky"], width=2) for x in range(6, W, 50)]; [d.rectangle((x + (y // 12 % 2) * 24, y, x + 23 + (y // 12 % 2) * 24, y + 11), fill=C[("cream", "slate")[0]]) for y in range(156, H, 12) for x in range(-24, W, 48)]
    a = np.array(im); im = Image.fromarray(a); d = lapiz(im); [d.rectangle((x + ((y // 12 + 1) % 2) * 24, y, x + 23 + ((y // 12 + 1) % 2) * 24, y + 11), fill=C["slate"]) for y in range(156, H, 12) for x in range(-24, W, 48)]; d.line((0, 156, W, 156), fill=C["ink"], width=2)
    d.rectangle((116, 12, 268, 34), fill=C["wine"], outline=C["ink"]); d.rectangle((119, 15, 265, 31), outline=C["gold"]); texto(im, 192, 20, "COLEGIO INTERNO", 8, "cream", None, True); d = lapiz(im); d.rectangle((22, 20, 88, 74), fill=C["gold"], outline=C["ink"]); d.rectangle((26, 24, 84, 70), fill=C["cream"]); [(d.ellipse((30 + i * 11, 28 + j * 14, 37 + i * 11, 35 + j * 14), fill=C["skin"], outline=C["ink"]), d.pieslice((28 + i * 11, 34 + j * 14, 39 + i * 11, 44 + j * 14), 180, 360, fill=C["navy"])) for i in range(5) for j in range(3)]
    for k in range(6): x, y = 262 + k * 21, 156 - k * 17; d.rectangle((x, y, W, y + 18), fill=C["sand"], outline=C["ink"]); d.rectangle((x - 2, y - 2, x + 21, y + 3), fill=C["tan"], outline=C["ink"]); d.line((x + 8, y - 2, x + 8, y - 34), fill=C["brown"], width=2)
    d.line((262, 122, 392, 16), fill=C["brown"], width=4); return im


@lru_cache(None)
def bicetre():
    """Patio de la cárcel de Bicêtre: muros grises, arcos y ventanas con reja."""
    im = _cielo_gris().copy(); d = lapiz(im); d.rectangle((0, 30, W, 156), fill=C["grey"], outline=C["ink"]); d.polygon([(-4, 31), (14, 14), (370, 14), (388, 31)], fill=C["slate"], outline=C["ink"]); r = random.Random(6); [d.line((x, y, x + 9, y), fill=C["slate"]) for x, y in ((r.randrange(W), r.randrange(34, 150)) for _ in range(90))]
    for x in range(12, W, 53): d.rectangle((x, 42, x + 26, 74), fill=C["ink"], outline=C["coal"], width=2); [d.line((q, 42, q, 74), fill=C["ice"]) for q in range(x + 5, x + 25, 6)]; d.line((x, 58, x + 26, 58), fill=C["ice"])
    for x in range(4, W, 76): d.pieslice((x, 88, x + 60, 148), 180, 360, fill=C["coal"], outline=C["ink"]); d.rectangle((x, 118, x + 60, 156), fill=C["coal"]); d.line((x, 118, x, 156), fill=C["ink"]); d.line((x + 60, 118, x + 60, 156), fill=C["ink"])
    d.rectangle((0, 156, W, H), fill=C["tan"]); [d.line((x, y, x + 12, y), fill=C["brown"]) for x, y in ((r.randrange(W), r.randrange(160, H)) for _ in range(60))]; return im


@lru_cache(None)
def _cielo_gris(): return degradado([(0, "slate"), (40, "grey"), (110, "ice")])


@lru_cache(None)
def pupitre():
    c = capa(60, 44); d = lapiz(c); d.polygon([(4, 10), (52, 10), (58, 20), (2, 20)], fill=C["tan"], outline=C["ink"]); d.rectangle((2, 20, 58, 27), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 27, x + 5, 43), fill=C["brown"], outline=C["ink"]) for x in (6, 49)]; d.polygon([(18, 11), (36, 11), (39, 18), (19, 18)], fill=C["white"], outline=C["ink"]); d.rectangle((44, 7, 50, 13), fill=C["navy"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def _charca():
    im = cielo_dia().copy(); d = lapiz(im); [d.ellipse((x, 84, x + 90, 160), fill=C["pine"]) for x in range(-30, W, 60)]; d.rectangle((0, 118, W, H), fill=C["mint"]); d.rectangle((262, 62, 356, 132), fill=C["cream"], outline=C["ink"]); d.polygon([(252, 64), (276, 34), (342, 34), (366, 64)], fill=C["wine"], outline=C["ink"]); d.rectangle((326, 22, 336, 42), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 74, x + 18, 94), fill=C["blue"], outline=C["ink"]) for x in (272, 328)]; d.rectangle((299, 90, 319, 132), fill=C["green"], outline=C["ink"])
    d.ellipse((34, 138, 250, 196), fill=C["blue"], outline=C["pine"], width=4); d.ellipse((50, 144, 234, 186), fill=C["sky"]); r = random.Random(4); [d.line((x, y, x, y - r.randint(8, 18)), fill=C["green"], width=2) for x, y in ((44, 162), (49, 170), (54, 176), (236, 160), (242, 168), (232, 178), (60, 182))]; [(d.line((x, y, x + 2, y - 4), fill=C["green"]), d.point((x + 2, y - 5), fill=C["gold"])) for x, y in ((r.randrange(W), r.randrange(136, 214)) for _ in range(60)) if not 34 < x < 252]
    return im


def charca(t):
    im = _charca().copy(); d = lapiz(im); [d.line((70 + (k * 37 + t * 6) % 140, 152 + k * 6, 84 + (k * 37 + t * 6) % 140, 152 + k * 6), fill=C["ice"]) for k in range(5)]; return im


@lru_cache(None)
def _puente():
    """Por debajo de un puente de París, con el Sena al fondo."""
    im = degradado([(0, "dusk"), (60, "mag"), (110, "peach")]).copy(); s = tejados(9, W, 60, 0, "coal", "navy", "gold", (16, 34)); pega(im, s, 0, 60); d = lapiz(im); d.rectangle((0, 118, W, 152), fill=C["blue"]); [d.line((x, 122 + x % 5 * 6, x + 20, 122 + x % 5 * 6), fill=C["sky"]) for x in range(0, W, 23)]; d.rectangle((0, 150, W, H), fill=C["brown"]); r = random.Random(2); [d.ellipse((x, y, x + 6, y + 3), fill=C["tan"]) for x, y in ((r.randrange(W), r.randrange(154, H)) for _ in range(60))]
    m = Image.new("L", (W, H), 0); q = lapiz(m); q.rectangle((0, 0, W, 170), fill=255); q.pieslice((40, 26, 344, 300), 180, 360, fill=0); q.rectangle((40, 163, 344, H), fill=0); p = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(p)
    for f, y in enumerate(range(0, 180, 16)): d.line((0, y, W, y), fill=C["tan"]); [d.line((x, y, x, y + 16), fill=C["tan"]) for x in range(-12 + f % 2 * 18, W, 36)]
    im.paste(p, (0, 0), m); d = lapiz(im); d.arc((40, 26, 344, 300), 180, 360, fill=C["ink"], width=3); d.arc((30, 16, 354, 310), 180, 360, fill=C["brown"], width=3); [d.line((192 + 152 * math.cos(a), 163 - 137 * math.sin(a), 192 + 164 * math.cos(a), 163 - 148 * math.sin(a)), fill=C["brown"], width=2) for a in [math.pi * k / 14 for k in range(1, 14)]]
    d.line((40, 163, 40, 176), fill=C["ink"], width=3); d.line((344, 163, 344, 176), fill=C["ink"], width=3); d.rectangle((0, 164, 40, 178), fill=C["sand"], outline=C["ink"]); d.rectangle((344, 164, W, 178), fill=C["sand"], outline=C["ink"]); return im


def puente10(t): return _puente().copy()


@lru_cache(None)
def canal10():
    """Las obras del Canal: sierra, zanja y acueducto."""
    im = cielo_dia().copy(); s = montes(5, "sky", "white", (40, 74)); pega(im, s, -30, -26); d = lapiz(im); d.rectangle((0, 112, W, H), fill=C["sand"]); [(d.pieslice((x, 74, x + 40, 134), 180, 360, fill=C["ice"], outline=C["ink"])) for x in range(0, 0)]
    d.rectangle((0, 66, 214, 78), fill=C["cream"], outline=C["ink"]); [d.rectangle((x, 78, x + 9, 122), fill=C["cream"], outline=C["ink"]) for x in range(0, 214, 34)]; [d.arc((x + 9, 77, x + 34, 105), 180, 360, fill=C["ink"]) for x in range(0, 204, 34)]; d.line((0, 69, 212, 69), fill=C["sky"], width=2)
    d.polygon([(0, 150), (W, 128), (W, 196), (0, H)], fill=C["brown"], outline=C["ink"]); d.polygon([(0, 164), (W, 140), (W, 186), (0, 206)], fill=C["choco"]); r = random.Random(9); [d.ellipse((x, y, x + 5, y + 3), fill=C["tan"]) for x, y in ((r.randrange(W), r.randrange(116, 214)) for _ in range(80)) if not 150 - x * .06 < y < 200]; return im


@lru_cache(None)
def pico():
    c = capa(44, 60); d = lapiz(c); d.line((22, 8, 22, 58), fill=C["tan"], width=4); d.polygon([(2, 16), (12, 6), (32, 6), (42, 16), (32, 12), (12, 12)], fill=C["ice"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def pala10():
    c = capa(24, 66); d = lapiz(c); d.line((12, 6, 12, 44), fill=C["tan"], width=4); d.rectangle((6, 2, 18, 6), fill=C["tan"], outline=C["ink"]); d.polygon([(4, 42), (20, 42), (20, 54), (12, 64), (4, 54)], fill=C["ice"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def _saladero():
    im = degradado([(0, "blue"), (70, "sky"), (120, "cream")]).copy(); s = casas(33, W, 150, "dia", (60, 90)); pega(im, s, 0, 178 - s.height); d = lapiz(im); d.rectangle((56, 34, 328, 178), fill=C["peach"], outline=C["ink"], width=2); d.rectangle((50, 26, 334, 36), fill=C["tan"], outline=C["ink"]); d.rectangle((56, 100, 328, 104), fill=C["sand"], outline=C["ink"])
    for y in (46, 112):
        for x in range(70, 320, 44):
            if y == 112 and 150 < x < 220: continue
            d.rectangle((x, y, x + 26, y + 38), fill=C["ink"], outline=C["choco"], width=2); [d.line((q, y, q, y + 38), fill=C["grey"], width=2) for q in range(x + 5, x + 26, 7)]
    d.pieslice((162, 108, 222, 168), 180, 360, fill=C["choco"], outline=C["ink"]); d.rectangle((162, 138, 222, 178), fill=C["choco"], outline=C["ink"]); d.rectangle((163, 137, 221, 177), fill=C["choco"]); d.rectangle((108, 85, 276, 101), fill=C["wine"], outline=C["ink"]); texto(im, 192, 89, "CÁRCEL DEL SALADERO", 8, "cream", None, True); d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["grey"]); [d.line((x, y, x + 10, y), fill=C["slate"]) for x, y in ((k * 37 % W, 182 + k * 7 % 32) for k in range(60))]; return im


def saladero(t): return _saladero().copy()


@lru_cache(None)
def aula10():
    """Clase de timos en la cárcel: pizarra, reja y pared de piedra."""
    im = celda().copy(); d = lapiz(im); d.rectangle((0, 108, 142, 170), fill=C["coal"]); im.paste(celda().crop((150, 104, 296, 156)), (0, 104)); d = lapiz(im); d.rectangle((0, 156, W, H), fill=C["coal"]); d.line((0, 156, W, 156), fill=C["ink"], width=2); d.rectangle((24, 14, 246, 120), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((30, 20, 240, 112), fill=C["pine"], outline=C["ink"]); d.rectangle((30, 112, 240, 118), fill=C["sand"], outline=C["ink"]); [d.rectangle((x, 109, x + 9, 112), fill=C[q]) for x, q in ((44, "white"), (60, "gold"), (190, "blush"))]; return im


@lru_cache(None)
def _oficina10():
    """La oficina de las cartas: persianas, archivadores y un reloj."""
    im = Image.new("RGBA", (W, H), C["green"]); d = lapiz(im); [d.line((x, 0, x, 128), fill=C["pine"]) for x in range(0, W, 10)]; d.rectangle((0, 0, W, 6), fill=C["sand"], outline=C["ink"]); d.rectangle((0, 128, W, 160), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 134, x + 44, 156), outline=C["choco"], width=2) for x in range(6, W, 54)]; d.rectangle((0, 160, W, H), fill=C["choco"]); [d.line((192 + (x - 192) * .8, 160, x, H), fill=C["ink"]) for x in range(-90, 480, 44)]
    d.rectangle((26, 20, 108, 96), fill=C["tan"], outline=C["ink"], width=2); [d.rectangle((30, y, 104, y + 4), fill=C["peach"], outline=C["sand"]) for y in range(24, 92, 7)]; return im


def oficina10(t, reloj_=None):
    im = _oficina10().copy(); pega(im, reloj(13, reloj_ if reloj_ is not None else 9 + t * .05), 178, 18); return im


@lru_cache(None)
def perchero(cosas=("coronel", "sotana", "vestido")):
    """Perchero con los tres disfraces. 130x140."""
    c = capa(136, 142); d = lapiz(c); d.rectangle((4, 10, 132, 15), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 12, x + 4, 140), fill=C["brown"], outline=C["ink"]) for x in (4, 128)]; [d.rectangle((x, 134, x + 16, 140), fill=C["brown"], outline=C["ink"]) for x in (0, 119)]
    for k, q in enumerate(cosas):
        x = 28 + k * 40; d.line((x, 15, x, 24), fill=C["ice"], width=2); d.line([(x - 14, 32), (x, 24), (x + 14, 32)], fill=C["ice"], width=2)
        if q == "coronel": d.polygon([(x - 15, 32), (x + 15, 32), (x + 17, 92), (x - 17, 92)], fill=C["navy"], outline=C["ink"]); d.polygon([(x - 5, 32), (x + 5, 32), (x + 6, 91), (x - 6, 91)], fill=C["cream"]); [d.rectangle((x - 3, y, x - 1, y + 2), fill=C["gold"]) for y in range(38, 90, 9)]; [d.ellipse((q2, 30, q2 + 12, 38), fill=C["gold"], outline=C["ink"]) for q2 in (x - 19, x + 8)]; d.rectangle((x - 5, 30, x + 5, 34), fill=C["red"])
        elif q == "sotana": d.polygon([(x - 13, 32), (x + 13, 32), (x + 18, 124), (x - 18, 124)], fill=C["coal"], outline=C["ink"]); [d.point((x, y), fill=C["grey"]) for y in range(40, 120, 6)]; d.rectangle((x - 5, 30, x + 5, 34), fill=C["white"], outline=C["ink"])
        else: d.polygon([(x - 11, 32), (x + 11, 32), (x + 8, 58), (x + 18, 114), (x - 18, 114), (x - 8, 58)], fill=C["white"], outline=C["ink"]); d.line((x - 8, 58, x + 8, 58), fill=C["sky"], width=3); [d.line((x + a, 62, x + a * 1.8, 112), fill=C["ice"]) for a in (-5, 0, 5)]
    return contorno(c)


@lru_cache(None)
def _pueblo10():
    im = cielo_dia().copy(); s = montes(8, "sky", None, (30, 56)); pega(im, s, -30, -26); d = lapiz(im); d.rectangle((0, 110, W, 170), fill=C["green"])
    for x, n, a, b in ((6, "HOTEL", "wine", "mag"), (138, "CAFÉ", "green", "mint"), (268, "ESTANCO", "brown", "tan")): s = fachada(n, 110, 132, a, b); pega(im, s, x, 174 - s.height)
    d = lapiz(im); d.rectangle((0, 172, W, H), fill=C["sand"]); [d.line((x, y, x + 9, y), fill=C["tan"]) for x, y in ((k * 41 % W, 178 + k * 11 % 36) for k in range(50))]; return im


def pueblo10(t): return _pueblo10().copy()


@lru_cache(None)
def comisaria10():
    """Comisaría de Barcelona: mostrador alto, llaves y retrato de nadie."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((x, 0, x, 120), fill=C["coal"]) for x in range(0, W, 12)]; d.rectangle((0, 0, W, 6), fill=C["grey"], outline=C["ink"]); d.rectangle((0, 120, W, H), fill=C["coal"]); d.line((0, 120, W, 120), fill=C["grey"], width=3); d.rectangle((112, 12, 272, 30), fill=C["navy"], outline=C["ink"]); texto(im, 192, 17, "POLICÍA · BARCELONA", 8, "white", None, True); d = lapiz(im)
    d.rectangle((292, 40, 366, 104), fill=C["brown"], outline=C["ink"], width=2); [(d.ellipse((x, y, x + 5, y + 5), outline=C["gold"]), d.line((x + 2, y + 5, x + 2, y + 13), fill=C["gold"]), d.line((x + 2, y + 11, x + 5, y + 11), fill=C["gold"])) for x in range(302, 362, 14) for y in (48, 68, 88)]; d.rectangle((18, 40, 92, 104), fill=C["cream"], outline=C["ink"]); texto(im, 55, 46, "SE BUSCA", 8, "wine", None, True); d = lapiz(im); [(d.rectangle((26 + k * 32, 60, 50 + k * 32, 92), fill=C["sand"], outline=C["ink"]), d.ellipse((31 + k * 32, 64, 45 + k * 32, 80), fill=C["tan"]), d.pieslice((28 + k * 32, 78, 48 + k * 32, 104), 180, 360, fill=C["brown"])) for k in range(2)]; return im


@lru_cache(None)
def _frontera():
    im = cielo_dia().copy(); s = montes(14, "slate", "white", (60, 104)); pega(im, s, -40, -6); d = lapiz(im); d.rectangle((0, 130, W, H), fill=C["green"]); [d.polygon([(x, 134), (x + 10, 104), (x + 20, 134)], fill=C["pine"], outline=C["ink"]) for x in (4, 30, 58, 316, 340, 364)]; d.polygon([(130, H), (176, 130), (208, 130), (254, H)], fill=C["sand"]); r = random.Random(1); [d.line((x, y, x + 2, y - 4), fill=C["mint"]) for x, y in ((r.randrange(W), r.randrange(140, 214)) for _ in range(50)) if not 130 < x < 254]; return im


def frontera10(t, barrera_=0.0):
    """Paso de los Pirineos; barrera_ 0 bajada, 1 levantada."""
    im = _frontera().copy(); d = lapiz(im); a = barrera_ * 70
    for x, s, q in ((58, "FRANCIA", "blue"), (270, "ESPAÑA", "red")): d.rectangle((x + 34, 100, x + 38, 160), fill=C["brown"], outline=C["ink"]); p = placa(s, "white", q); pega(im, p, x + 36 - p.width // 2, 86)
    d = lapiz(im); d.rectangle((250, 126, 262, 176), fill=C["white"], outline=C["ink"]); [d.rectangle((250, y, 262, y + 7), fill=C["red"]) for y in range(130, 176, 16)]; b = capa(150, 12); q = lapiz(b); q.rectangle((0, 2, 149, 9), fill=C["white"], outline=C["ink"]); [q.polygon([(x, 3), (x + 10, 3), (x + 6, 8), (x - 4, 8)], fill=C["red"]) for x in range(8, 146, 22)]
    s = capa(300, 300); s.alpha_composite(b, (0, 144)); s = s.rotate(-a, Image.NEAREST); pega(im, s, 256 - 150, 138 - 150); return im


@lru_cache(None)
def _soportales():
    """Esquina de Valladolid: soportales, reloj y una callejuela a la derecha."""
    im = cielo_dia().copy(); d = lapiz(im); d.rectangle((0, 24, 262, 178), fill=C["peach"], outline=C["ink"], width=2); d.rectangle((0, 18, 268, 27), fill=C["tan"], outline=C["ink"])
    for x in (14, 78, 142, 206): d.rectangle((x, 38, x + 34, 78), fill=C["blue"], outline=C["ink"]); d.line((x + 17, 38, x + 17, 78), fill=C["cream"], width=2); d.rectangle((x - 4, 76, x + 38, 80), fill=C["ink"]); [d.line((q, 66, q, 76), fill=C["ink"]) for q in range(x - 4, x + 39, 5)]; d.line((x - 4, 66, x + 38, 66), fill=C["ink"])
    d.rectangle((0, 94, 262, 178), fill=C["choco"]); d.rectangle((0, 90, 262, 98), fill=C["sand"], outline=C["ink"]); [(d.rectangle((x, 98, x + 11, 178), fill=C["cream"], outline=C["ink"]), d.rectangle((x - 3, 98, x + 14, 104), fill=C["sand"], outline=C["ink"]), d.rectangle((x - 2, 172, x + 13, 179), fill=C["sand"], outline=C["ink"])) for x in range(4, 262, 61)]
    d.rectangle((262, 40, 318, 178), fill=C["dusk"]); d.polygon([(262, 178), (282, 120), (300, 120), (318, 178)], fill=C["tan"]); d.rectangle((282, 60, 300, 120), fill=C["mag"]); d.rectangle((318, 34, W, 178), fill=C["orange"], outline=C["ink"], width=2); d.rectangle((336, 52, 366, 92), fill=C["blue"], outline=C["ink"]); d.rectangle((332, 116, 372, 178), fill=C["green"], outline=C["ink"]); d.rectangle((0, 178, W, H), fill=C["grey"]); [d.line((x, y, x + 10, y), fill=C["slate"]) for x, y in ((k * 43 % W, 182 + k * 9 % 32) for k in range(60))]; return im


def soportales(t, hora=5.0):
    im = _soportales().copy(); pega(im, reloj(12, hora), 114, 44); return im


@lru_cache(None)
def _cocina10():
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); r = random.Random(4); [d.line((x, y, x + 5, y), fill=C["sand"]) for x, y in ((r.randrange(W), r.randrange(10, 130)) for _ in range(60))]; [(d.rectangle((x, y, x + 13, y + 13), fill=C["ice"], outline=C["sky"]), d.ellipse((x + 4, y + 4, x + 9, y + 9), fill=C["blue"])) for y in (102, 116) for x in range(0, W, 14)]; d.rectangle((0, 130, W, H), fill=C["tan"]); [d.line((0, y, W, y), fill=C["brown"]) for y in (142, 156, 174, 196)]
    d.polygon([(256, 0), (384, 0), (384, 44), (244, 44)], fill=C["sand"], outline=C["ink"]); d.rectangle((258, 44, 384, 132), fill=C["choco"], outline=C["ink"]); d.rectangle((0, 14, 230, 18), fill=C["brown"], outline=C["ink"])
    for x in range(18, 230, 30): d.line((x, 18, x, 56), fill=C["tan"]); [d.ellipse((x - 6 + (k % 2) * 5, 22 + k * 7, x + 2 + (k % 2) * 5, 31 + k * 7), fill=C["white"], outline=C["mag"]) for k in range(5)]
    return im


def cocina10(t):
    """La cocina de la fonda, con ristras de ajos y lumbre."""
    im = _cocina10().copy(); fuego(im, 320, 130, t); d = lapiz(im); d.arc((300, 62, 340, 96), 180, 360, fill=C["ink"], width=2); d.pieslice((296, 66, 344, 116), 0, 180, fill=C["ink"]); d.rectangle((294, 88, 346, 93), fill=C["slate"], outline=C["ink"]); vapor(im, 320, 80, t); return im


@lru_cache(None)
def jardin10():
    """El jardín de noche, con una ventana encendida. En serio."""
    im = cielo("noche").copy(); d = lapiz(im); d.rectangle((210, 44, 352, 150), fill=C["coal"], outline=C["ink"], width=2); d.polygon([(200, 46), (228, 14), (334, 14), (362, 46)], fill=C["ink"]); d.rectangle((232, 66, 264, 98), fill=C["gold"], outline=C["ink"], width=2); d.line((248, 66, 248, 98), fill=C["ink"], width=2); d.line((232, 82, 264, 82), fill=C["ink"], width=2); d.rectangle((298, 66, 330, 98), fill=C["navy"], outline=C["ink"], width=2); d.rectangle((282, 108, 306, 150), fill=C["ink"])
    d.rectangle((0, 148, W, H), fill=C["pine"]); r = random.Random(11); [d.ellipse((x - 20, 124, x + 24, 166), fill=C["pine"]) for x in range(-10, 210, 30)]; [d.line((x, y, x + r.choice((-2, 2)), y - 5), fill=C["green"]) for x, y in ((r.randrange(W), r.randrange(154, 215)) for _ in range(110))]; d.polygon([(280, 150), (308, 150), (350, H), (250, H)], fill=C["slate"]); a = np.array(im); yy, xx = np.mgrid[:H, :W]; m = (np.abs(xx - 236) < (yy - 146) * .7) & (yy > 150) & ((xx + yy) % 3 == 0); a[m] = C["gold"]; return Image.fromarray(a)


@lru_cache(None)
def cartera(abierta=True):
    c = capa(70, 46); d = lapiz(c); d.polygon([(3, 12), (35, 7), (67, 12), (67, 42), (35, 38), (3, 42)], fill=C["brown"], outline=C["ink"]); d.line((35, 8, 35, 38), fill=C["ink"], width=2); d.polygon([(7, 15), (31, 12), (31, 34), (7, 38)], fill=C["choco"]); d.polygon([(39, 12), (63, 15), (63, 38), (39, 34)], fill=C["choco"]); d.polygon([(41, 6), (59, 9), (59, 20), (41, 17)], fill=C["ice"], outline=C["blue"]); return contorno(c)


@lru_cache(None)
def _cafe10():
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.rectangle((x, 24, x + 84, 104), fill=C["gold"], outline=C["ink"]) for x in (14, 150, 286)]; [d.rectangle((x + 5, 29, x + 79, 99), fill=C["ice"]) for x in (14, 150, 286)]; [d.polygon([(x + 12, 99), (x + 40, 29), (x + 54, 29), (x + 26, 99)], fill=C["white"]) for x in (14, 150, 286)]; d.rectangle((0, 0, W, 10), fill=C["gold"], outline=C["ink"]); d.rectangle((0, 118, W, 160), fill=C["red"], outline=C["ink"]); [d.line((x, 118, x, 160), fill=C["wine"], width=2) for x in range(10, W, 26)]; d.rectangle((0, 160, W, H), fill=C["choco"]); s = placa("CAFÉ DE PARÍS", "gold", "ink", "gold"); pega(im, s, 192 - s.width // 2, 12); return im


def mesa_cafe(im, t, y=160):
    """Mesa con mantel, dos velas, copas y platos."""
    d = lapiz(im); d.rectangle((40, y, 344, H), fill=C["white"], outline=C["ink"]); [d.polygon([(x, y + 14), (x + 12, H), (x, H)], fill=C["ice"]) for x in range(56, 344, 44)]; [(d.rectangle((x - 3, y - 26, x + 3, y), fill=C["cream"], outline=C["ink"]), d.ellipse((x - 9, y - 4, x + 9, y + 2), fill=C["gold"], outline=C["ink"]), llama(im, x, y - 26, t)) for x in (168, 216)]; d = lapiz(im); [d.ellipse((x - 26, y - 5, x + 26, y + 7), fill=C["ice"], outline=C["ink"]) for x in (96, 288)]; [(d.line((x, y - 10, x, y), fill=C["ice"], width=2), d.pieslice((x - 7, y - 26, x + 7, y - 6), 0, 180, fill=C["wine"], outline=C["ink"])) for x in (134, 250)]


@lru_cache(None)
def _obra10():
    """El despacho del constructor: planos, y por la ventana, grúas de Londres."""
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.rectangle((x, 8, x + 56, 124), outline=C["choco"], width=2) for x in range(4, W, 64)]; v = londres(3.0).crop((150, 40, 290, 130)); _ventana(im, 236, 22, 118, 76, v, "sand"); d = lapiz(im); d.line((276, 24, 276, 90), fill=C["ink"], width=2); d.line((250, 30, 330, 30), fill=C["ink"], width=2); d.line((318, 30, 318, 52), fill=C["ink"]); d.rectangle((312, 52, 324, 60), fill=C["orange"], outline=C["ink"]); d.rectangle((0, 124, W, H), fill=C["choco"]); d.line((0, 124, W, 124), fill=C["sand"], width=3); return im


@lru_cache(None)
def _boston10():
    """Una calle de Boston en 1920 con la puerta de la oficina de Ponzi en el centro."""
    im = cielo_dia().copy(); s = rascacielos(3, W, 90, "sky", "ice", (24, 70)); pega(im, s, 0, 50); d = lapiz(im)
    for x, w, c1, c2, h in ((0, 92, "brown", "tan", 116), (92, 60, "wine", "mag", 96), (152, 96, "tan", "sand", 136), (248, 62, "slate", "grey", 104), (310, 78, "brown", "tan", 122)):
        d.rectangle((x, 176 - h, x + w, 176), fill=C[c1], outline=C["ink"]); d.rectangle((x - 2, 172 - h, x + w + 2, 178 - h), fill=C[c2], outline=C["ink"]); [d.rectangle((q, y, q + 9, y + 14), fill=C["ice"], outline=C["ink"]) for q in range(x + 8, x + w - 10, 18) for y in range(186 - h, 132, 24)]
    d.rectangle((164, 134, 236, 176), fill=C["cream"], outline=C["ink"]); d.rectangle((186, 142, 214, 176), fill=C["ink"]); d.rectangle((0, 176, W, H), fill=C["grey"]); d.line((0, 176, W, 176), fill=C["ink"], width=2); [d.line((x, 196, x + 16, 196), fill=C["ice"], width=2) for x in range(0, W, 32)]; return im


def boston10(t): return _boston10().copy()


# ============ PAPELES Y OBJETOS ============
def _mano(d, x, y, w, col="navy", seed=0, tiembla_=0):
    """Un renglón manuscrito que no se lee."""
    r = random.Random(seed); P = [(x, y)]
    while P[-1][0] < x + w: P.append((P[-1][0] + r.randint(2, 4), y + r.choice((-2, -1, 1, 2)) * (2 if tiembla_ else 1)))
    d.line(P, fill=C[col])


@lru_cache(None)
def carta10(titulo=(), n=7, w=150, h=128, col="navy", luto=False, firma="", tiembla_=0, t=8):
    """Carta manuscrita: unas palabras que se leen arriba, n renglones y la firma."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white" if luto else "cream"]); d.rectangle((1, h - 2, w, h), fill=C["sand"]); y = 12
    if luto: d.rectangle((1, 1, w, h), outline=C["ink"], width=6); y = 16
    for l in titulo: texto(c, 12, y, l, t, col, None); y += t + 5
    y += 4
    for k in range(n):
        if y + 6 > h - (20 if firma else 8): break
        _mano(d, 12, y, w - 26 - (k % 3) * 9, col, k + w, tiembla_); y += 10
    if firma: texto(c, w - 12 - ancho(firma), h - 17, firma, 8, "wine" if not luto else "ink", None)
    return contorno(c)


@lru_cache(None)
def resguardo(k=1):
    """El resguardo del banco de Londres."""
    c = capa(122, 72); d = lapiz(c); d.rectangle((1, 1, 120, 70), fill=C["ice"]); d.rectangle((5, 5, 116, 66), outline=C["blue"], width=2); texto(c, 61, 12, "BANCO DE", 8, "blue", None, True); texto(c, 61, 22, "LONDRES", 8, "blue", None, True); texto(c, 61, 38, "39.000 £", 8, "wine", None, True); _mano(d, 30, 58, 60, "navy", 4); c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def escudo(k=1):
    """Escudo inventado, a la española: castillo, león, barras y corona."""
    c = capa(36, 46); d = lapiz(c); d.polygon([(3, 12), (33, 12), (33, 32), (18, 44), (3, 32)], fill=C["white"], outline=C["ink"]); d.rectangle((4, 13, 17, 27), fill=C["red"]); d.rectangle((8, 18, 14, 26), fill=C["gold"]); d.rectangle((18, 13, 32, 27), fill=C["cream"]); d.ellipse((21, 16, 29, 25), fill=C["mag"]); d.polygon([(4, 28), (17, 28), (17, 42), (4, 32)], fill=C["gold"]); [d.line((x, 28, x, 38), fill=C["red"], width=2) for x in (7, 12)]; d.polygon([(19, 28), (32, 28), (32, 32), (19, 42)], fill=C["blue"]); d.line((18, 12, 18, 43), fill=C["ink"]); d.line((3, 28, 33, 28), fill=C["ink"])
    d.polygon([(6, 11), (4, 3), (11, 7), (18, 1), (25, 7), (32, 3), (30, 11)], fill=C["gold"], outline=C["ink"]); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def certificado(titulo="DEFUNCIÓN", ls=("CAUSA:", "HEPATITIS", "CRÓNICA"), w=150, h=150, sello_=True, col="ink"):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((5, 5, w - 4, h - 4), outline=C["tan"]); c.alpha_composite(escudo(), (w // 2 - 18, 9)); texto(c, w // 2 + 1, 60, titulo, 8, col, None, True); y = 76
    for l in ls: texto(c, w // 2 + 1, y, l, 8, "wine", None, True); y += 12
    [_mano(d, 16, yy, w - 40 - (yy * 3) % 30, "slate", yy) for yy in range(y + 4, h - 26, 9)]
    if sello_: s = sello("SELLADO", "red", 8, 12); pega(c, s, w - s.width - 6, h - s.height - 6)
    return contorno(c)


@lru_cache(None)
def arpa(k=1):
    c = capa(42, 54); d = lapiz(c); d.line([(6, 50), (12, 8)], fill=C["gold"], width=5); d.line([(12, 8), (22, 12), (30, 6), (36, 14)], fill=C["gold"], width=4); d.line([(36, 14), (30, 40), (8, 50)], fill=C["sand"], width=5); [d.line((13 + k2 * 4, 12, 11 + k2 * 4, 46 - k2 * 3), fill=C["ink"]) for k2 in range(1, 6)]; d.ellipse((7, 3, 17, 13), fill=C["gold"]); c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def globot(g=0, k=1):
    """Globo terráqueo con su pie; g lo gira."""
    c = capa(44, 56); d = lapiz(c); d.rectangle((16, 48, 30, 53), fill=C["brown"], outline=C["ink"]); d.rectangle((21, 40, 25, 49), fill=C["brown"]); d.arc((2, 2, 42, 46), 60, 250, fill=C["gold"], width=3); m = capa(44, 56); q = lapiz(m); q.ellipse((6, 6, 38, 38), fill=C["blue"]); [q.polygon([(x + a * 1.0, y) for a, y in P], fill=C["mint"]) for x in ((6 + g * 4) % 44 - 14, (6 + g * 4) % 44 + 20) for P in (((0, 10), (10, 9), (13, 16), (6, 22), (9, 30), (4, 34), (1, 24)),)]
    a = np.array(m); yy, xx = np.mgrid[:56, :44]; a[((xx - 22) ** 2 + (yy - 22) ** 2) > 16.5 ** 2] = 0; c.alpha_composite(Image.fromarray(a)); d = lapiz(c); d.ellipse((6, 6, 38, 38), outline=C["ink"]); d.arc((10, 9, 24, 23), 190, 260, fill=C["white"], width=2); c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def factura10(n=3, w=170, h=156):
    """La factura del internado, con membrete de arpas y globos. n líneas de 0 a 4."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"]); d.rectangle((1, 1, w, 58), fill=C["ice"]); pega(c, arpa(), 6, 2); pega(c, arpa().transpose(Image.FLIP_LEFT_RIGHT), w - 46, 2); pega(c, globot().resize((33, 42), Image.NEAREST), w // 2 - 16, 2); texto(c, w // 2 + 1, 47, "COLEGIO", 8, "blue", None, True); d.line((1, 59, w, 59), fill=C["blue"], width=2)
    for k, (a, b) in enumerate((("PENSIÓN", "785"), ("MÚSICA", "90"), ("INGLÉS", "70"))[:n]): texto(c, 12, 70 + k * 17, a, 8, "ink" if k == 0 else "wine", None); texto(c, w - 12 - ancho(b), 70 + k * 17, b, 8, "ink" if k == 0 else "wine", None); d.line((14 + ancho(a), 77 + k * 17, w - 16 - ancho(b), 77 + k * 17), fill=C["grey"])
    if n > 3: d.line((10, 122, w - 10, 122), fill=C["ink"], width=2); texto(c, 12, 134, "TOTAL", 8, "ink", None); texto(c, w - 12 - ancho("945 PTAS"), 134, "945 PTAS", 8, "red", None)
    return contorno(c)


@lru_cache(None)
def hucha(ojo=0, rota=0):
    """Hucha de cerdito, 84x66. ojo: 0 abierto, 1 cerrado, 2 susto. rota: en dos mitades."""
    c = capa(100, 72); d = lapiz(c)
    if rota:
        for s, x in ((-1, 0), (1, 52)): d.pieslice((x + 2, 26, x + 46, 70), 0 if s < 0 else 0, 180, fill=C["blush"], outline=C["ink"]); d.polygon([(x + 2, 48), (x + 12, 40), (x + 20, 48), (x + 30, 38), (x + 38, 47), (x + 46, 44), (x + 46, 50), (x + 2, 50)], fill=C["blush"])
        [d.ellipse((x, y, x + 10, y + 10), fill=C["gold"], outline=C["ink"]) for x, y in ((40, 58), (48, 50), (54, 60), (30, 52), (62, 52))]; return contorno(c)
    [d.rectangle((x, 54, x + 10, 68), fill=C["mag"], outline=C["ink"]) for x in (24, 58)]; d.ellipse((12, 14, 80, 62), fill=C["blush"]); d.ellipse((68, 26, 92, 50), fill=C["blush"], outline=C["mag"]); d.pieslice((12, 14, 80, 62), 20, 160, fill=C["mag"]); d.ellipse((14, 14, 78, 54), fill=C["blush"]); [d.ellipse((x, 34, x + 4, 41), fill=C["wine"]) for x in (76, 84)]; d.polygon([(54, 18), (64, 4), (70, 22)], fill=C["mag"], outline=C["ink"]); d.rectangle((36, 15, 52, 18), fill=C["ink"]); d.arc((2, 28, 16, 42), 90, 300, fill=C["mag"], width=3)
    if ojo == 1: d.arc((62, 26, 72, 34), 0, 180, fill=C["ink"], width=2)
    elif ojo == 2: d.ellipse((60, 22, 72, 34), fill=C["white"], outline=C["ink"]); d.rectangle((65, 27, 67, 29), fill=C["ink"])
    else: d.ellipse((63, 25, 70, 33), fill=C["ink"]); d.point((65, 27), fill=C["white"])
    d.arc((22, 20, 46, 40), 190, 270, fill=C["white"], width=2); return contorno(c)


@lru_cache(None)
def martillo():
    c = capa(60, 60); d = lapiz(c); d.line((14, 54, 40, 18), fill=C["tan"], width=6); d.polygon([(26, 10), (36, 2), (56, 18), (48, 28)], fill=C["grey"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def anillo10(k=1):
    c = capa(34, 44); d = lapiz(c); d.ellipse((4, 16, 30, 42), outline=C["gold"], width=5); d.arc((7, 19, 27, 39), 200, 260, fill=C["cream"], width=2); c.alpha_composite(gema("diamante", 18), (7, 1)); c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def foto10(q, w=74, h=92, marco_="white", sepia=True):
    """Fotografía de estudio de un retrato (nombre o función)."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C[marco_], outline=C["sand"]); s = q() if callable(q) else (dama if q in DAMAS else retrato)(q); f = foto8(q, w - 12, h - 20) if sepia else reduce(s.crop((max(0, s.width // 2 - 52), 0, s.width // 2 + 52, 116)), w - 12, h - 20); d.rectangle((6, 6, w - 6, h - 14), fill=C["sand"]); c.alpha_composite(f.convert("RGBA"), (7, 7)); lapiz(c).rectangle((6, 6, w - 6, h - 14), outline=C["ink"]); return contorno(c)


@lru_cache(None)
def baul10(k=1, abierto=False, etq="N.º 113"):
    """El baúl del coronel, con cadena y número de subasta."""
    c = capa(120, 92); d = lapiz(c); d.rectangle((6, 36, 114, 88), fill=C["brown"], outline=C["ink"]); d.pieslice((6, 10, 114, 64), 180, 360, fill=C["tan"], outline=C["ink"]); d.rectangle((6, 36, 114, 42), fill=C["gold"], outline=C["ink"]); [d.rectangle((x, 14 if 30 < x < 90 else 20, x + 7, 88), fill=C["gold"], outline=C["ink"]) for x in (22, 91)]; d.rectangle((50, 34, 70, 54), fill=C["gold"], outline=C["ink"]); d.ellipse((56, 38, 64, 46), fill=C["ink"]); d.rectangle((59, 44, 61, 50), fill=C["ink"])
    if etq: e = etiqueta(etq, "red"); pega(c, e, 34, 60)
    c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def cadena(w=140):
    c = capa(w, 14); d = lapiz(c); [d.ellipse((x, 2, x + 13, 11), outline=C["ice"], width=3) if (x // 10) % 2 == 0 else d.rectangle((x, 5, x + 11, 8), fill=C["grey"]) for x in range(0, w - 10, 10)]; return contorno(c)


@lru_cache(None)
def arbolg(mary=True):
    """Árbol genealógico con una Mary pegada con celo. 210x150."""
    c = capa(214, 154); d = lapiz(c); d.rectangle((1, 1, 212, 152), fill=C["cream"], outline=C["tan"], width=3); [d.line(q, fill=C["brown"], width=2) for q in ((106, 34, 106, 50), (44, 50, 168, 50), (44, 50, 44, 62), (106, 50, 106, 62), (168, 50, 168, 62), (44, 94, 44, 108), (106, 94, 106, 108))]
    for x, y, q in ((106, 6, "dir3"), (44, 60, "am0"), (106, 60, "abuela"), (44, 106, "s3"), (106, 106, tendero)):
        f = foto8(q, 30, 32); d.rectangle((x - 17, y, x + 16, y + 34), fill=C["sand"], outline=C["ink"]); c.alpha_composite(f.convert("RGBA"), (x - 15, y + 1))
    if mary: m = capa(52, 58); q = lapiz(m); q.rectangle((3, 6, 46, 54), fill=C["white"], outline=C["ink"]); m.alpha_composite(foto8("mary", 34, 32).convert("RGBA"), (8, 9)); texto(m, 25, 44, "MARY", 8, "wine", None, True); q = lapiz(m); q.polygon([(16, 1), (36, 4), (34, 12), (14, 9)], fill=C["ice"], outline=C["sky"]); pega(c, gira(m, -9), 140, 56)
    return contorno(c)


@lru_cache(None)
def guia10(k=0, n="ANUARIO"):
    """El anuario de direcciones: 0 cerrado, 1 abierto (con luz)."""
    if not k: return libro((n,) if False else n, "navy", 70, 92)
    c = capa(170, 104); d = lapiz(c); d.polygon([(4, 16), (84, 8), (166, 16), (166, 98), (84, 92), (4, 98)], fill=C["wine"], outline=C["ink"]); d.polygon([(9, 12), (84, 4), (84, 86), (9, 92)], fill=C["white"], outline=C["ink"]); d.polygon([(84, 4), (161, 12), (161, 92), (84, 86)], fill=C["cream"], outline=C["ink"]); r = random.Random(3); [d.line((x, y, x + r.randint(24, 56), y), fill=C["slate"]) for x in (16, 92) for y in range(22, 84, 6)]; [d.rectangle((x, y, x + 3, y + 2), fill=C["red"]) for x in (70, 148) for y in range(22, 84, 12)]; return contorno(c)


@lru_cache(None)
def bandada(k=0):
    """Una carta con alas; k 0-3."""
    c = capa(46, 36); d = lapiz(c); u = (-10, -3, 6, -3)[k % 4]; d.polygon([(14, 16), (2, 14 + u), (8, 22)], fill=C["white"], outline=C["ink"]); d.polygon([(31, 16), (43, 14 + u), (37, 22)], fill=C["white"], outline=C["ink"]); d.rectangle((12, 13, 33, 27), fill=C["cream"], outline=C["ink"]); d.line([(12, 13), (22, 21), (33, 13)], fill=C["tan"]); d.rectangle((28, 22, 31, 25), fill=C["red"]); return c


def vuela10(im, t, x0, y0, n=9, vx=46, vy=-22, paso=.35, t0=0, seed=1, onda=9):
    """Cartas con alas que salen de (x0, y0) una tras otra."""
    r = random.Random(seed)
    for k in range(n):
        a = t - t0 - k * paso; dx, dy = r.uniform(.7, 1.3), r.uniform(.5, 1.5)
        if a > 0: x, y = x0 + vx * dx * a, y0 + vy * dy * a + onda * math.sin(a * 4 + k); -50 < x < W and y > -40 and pega(im, bandada(int(t * 9 + k)), x, y)


@lru_cache(None)
def embudo10(lleno=0):
    """El filtro: un embudo enorme. 190x140."""
    c = capa(194, 144); d = lapiz(c); d.ellipse((4, 4, 188, 42), fill=C["slate"], outline=C["ink"], width=2); d.polygon([(4, 24), (188, 24), (114, 104), (110, 140), (82, 140), (78, 104)], fill=C["grey"], outline=C["ink"]); d.polygon([(130, 40), (188, 24), (114, 104), (110, 140), (98, 140), (100, 104)], fill=C["slate"]); d.ellipse((4, 4, 188, 42), fill=C["ice"], outline=C["ink"], width=2); d.ellipse((14, 9, 178, 37), fill=C["coal"]); d.line([(20, 42), (84, 104)], fill=C["white"], width=3); return contorno(c)


@lru_cache(None)
def silla10(cosas=True):
    """La silla vacía: gorra en el respaldo y bigote en el asiento. 70x110."""
    c = capa(80, 116); d = lapiz(c); d.rectangle((14, 24, 20, 112), fill=C["brown"], outline=C["ink"]); d.rectangle((56, 24, 62, 112), fill=C["brown"], outline=C["ink"]); d.rectangle((14, 34, 62, 58), fill=C["tan"], outline=C["ink"]); d.rectangle((8, 72, 68, 80), fill=C["wine"], outline=C["ink"]); [d.rectangle((x, 80, x + 6, 114), fill=C["brown"], outline=C["ink"]) for x in (8, 62)]
    if cosas: s = retrato("blanco").crop((20, 0, 100, 42)); pega(c, s.resize((60, 32), Image.NEAREST), 6, 0); d = lapiz(c); d.polygon([(38, 66), (22, 70), (17, 64), (30, 62)], fill=C["grey"], outline=C["ink"]); d.polygon([(38, 66), (54, 70), (59, 64), (46, 62)], fill=C["grey"], outline=C["ink"])
    return contorno(c)


@lru_cache(None)
def bigote(col="ink", k=2):
    c = capa(34, 12); d = lapiz(c); d.polygon([(17, 5), (6, 9), (1, 3), (10, 2)], fill=C[col]); d.polygon([(17, 5), (28, 9), (33, 3), (24, 2)], fill=C[col]); return amplia(c, k)


@lru_cache(None)
def aviso3():
    """El cartel de las estaciones, en tres idiomas. 150x136."""
    c = capa(152, 138); d = lapiz(c); d.rectangle((1, 1, 150, 136), fill=C["cream"], outline=C["red"], width=4); texto(c, 76, 12, "¡CUIDADO!", 16, "red", None, True)
    for k, (a, b) in enumerate((("NO HAY TESORO", "gold"), ("NO TREASURE", "blue"), ("PAS DE TRÉSOR", "wine"))): d.rectangle((14, 40 + k * 31, 137, 62 + k * 31), fill=C["white"], outline=C["ink"]); texto(c, 76, 48 + k * 31, a, 8, b if b != "gold" else "orange", None, True)
    return contorno(c)


@lru_cache(None)
def movil10(ls=("HOLA,", "PRÍNCIPE"), col="mint", w=104, h=156):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rounded_rectangle((1, 1, w, h), 10, fill=C["ink"], outline=C["slate"], width=2); d.rectangle((7, 14, w - 6, h - 16), fill=C["ice"]); d.rectangle((7, 14, w - 6, 28), fill=C["blue"]); d.ellipse((w // 2 - 4, h - 12, w // 2 + 4, h - 4), outline=C["grey"]); d.rounded_rectangle((12, 36, w - 14, 44 + len(ls) * 13), 5, fill=C[col], outline=C["ink"]); [texto(c, 17, 42 + k * 13, l, 8, "ink", None) for k, l in enumerate(ls)]; return contorno(c)


def marcador(im, v, t=0, tx=0, x=300, y=8):
    """LLEVAS PAGADO: v libras; tx, instante en que acaba de subir."""
    b = 1 if 0 < t - tx < .5 and int((t - tx) * 14) % 2 else 0; d = lapiz(im); d.rectangle((x - 74, y, x + 74, y + 40), fill=C["wine" if b else "ink"], outline=C["gold"], width=2); texto(im, x + 1, y + 7, "LLEVAS PAGADO", 8, "white", None, True); texto(im, x + 1, y + 19, f"{v} £", 16, "gold", None, True)


@lru_cache(None)
def libra(k=1):
    """Billete de cinco libras de la época: papel blanco con letra negra."""
    c = capa(58, 34); d = lapiz(c); d.rectangle((1, 1, 56, 32), fill=C["white"], outline=C["ink"]); texto(c, 8, 6, "£5", 8, "ink", None); [_mano(d, 10, y, 34, "slate", y) for y in (20, 26)]; c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def maquinita(p=0):
    """Máquina de escribir con su copista por detrás; p mueve el carro."""
    c = capa(66, 44); d = lapiz(c); d.rectangle((14 + p * 3, 2, 46 + p * 3, 16), fill=C["white"], outline=C["ink"]); [d.line((18 + p * 3, y, 40 + p * 3, y), fill=C["grey"]) for y in (6, 10)]; d.rectangle((4 + p * 3, 14, 56 + p * 3, 20), fill=C["slate"], outline=C["ink"]); d.polygon([(10, 20), (54, 20), (62, 42), (2, 42)], fill=C["ink"]); [d.ellipse((x + y % 2 * 2, 24 + y * 5, x + 4 + y % 2 * 2, 28 + y * 5), fill=C["cream"]) for y in range(3) for x in range(10, 52, 7)]; return contorno(c)


@lru_cache(None)
def vino10():
    """Botella de vino, para la cantina de Bicêtre."""
    c = capa(64, 116); d = lapiz(c); d.rectangle((25, 4, 39, 16), fill=C["wine"]); d.rectangle((26, 14, 38, 44), fill=C["green"]); d.polygon([(26, 42), (38, 42), (50, 58), (50, 112), (14, 112), (14, 58)], fill=C["green"]); d.polygon([(38, 42), (50, 58), (50, 112), (41, 112), (41, 58)], fill=C["pine"]); d.rectangle((15, 72, 49, 94), fill=C["cream"], outline=C["ink"]); texto(c, 32, 79, "VINO", 8, "wine", None, True); d.line((18, 62, 18, 108), fill=C["mint"], width=2); return contorno(c)
