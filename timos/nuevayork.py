"""Nueva York y Brooklyn, 1878-1928: el puente, Parker, Basso, el barbero, Haigh y su alambre (se apoya en boston.py)."""
from boston import *
from boston import _mano, _ventana, _delantal, _FG, _GO, _PL, _puente11
from colorado import _cab, _f

_G = lambda pelo, **k: dict(pelo=pelo[0], pelo2=pelo[1], traje="militar", saco=AZUL, **{**_PL("navy", "ink", "blue"), **k})
_TOGA = lambda pelo, **k: dict(pelo=pelo[0], pelo2=pelo[1], traje="toga", saco=NEGRA, **{"sombrero": None, **k})
GENTE.update({
    "peaj0": _cab(CASTAÑO, VERDE, "gold", bigote=1), "peaj1": _cab(CASTAÑO, VERDE, "gold", bigote=1, **_PL("navy", "ink", "blue")),
    "geo0": _cab(NEGRO, NEGRA, "red", bigote=1, sombrero="chistera"), "geo0s": _cab(NEGRO, NEGRA, "red", bigote=1), "geov": _cab(CANO, GRISA, "wine", bigote=1), "geol": OBR(NEGRO, ("grey", "slate", "ice"), bigote=1), "geoa": _cab(NEGRO, PARDA, "gold", bigote=1, sombrero="chistera"), "geop": OBR(CANO, BLANCO, bigote=1),
    "mccl": _cab(CANO, AZUL, "gold", barba=1, **_PL("white", "ice", "white")), "sher": _cab(RUBIO, PARDA, "gold", bigote=1, sombrero="chistera"), "sher0": OBR(RUBIO, BLANCO, bigote=1), "guar0": _G(CASTAÑO, bigote=1), "guar1": _G(ROJO, patillas=1), "guar2": _G(NEGRO, barba=1), "guar3": _G(RUBIO),
    "juez12": _TOGA(GRIS, barba=1, sombrero="calvo"), "wyat": _TOGA(GRIS, patillas=1), "comis12": _TOGA(CASTAÑO, gafas=1, sombrero="calvo"), "granj": OBR(ROJO, ("blue", "navy", "sky"), barba=1, sombrero="canotier"), "indi": _cab(CASTAÑO, ARENA, "green", bigote=1, sombrero="bombin"),
    "oes0": _cab(GRIS, PARDA, "red", bigote=1, **_f("tan", "brown", "sand")), "oes1": _cab(ROJO, VERDE, "gold", barba=1, **_f("cream", "sand", "white")), "oes2": _cab(NEGRO, GRISA, "blue", bigote=1, **_f("brown", "choco", "tan")), "byrn": _cab(GRIS, AZUL, "gold", bigote=1, patillas=1, sombrero="bombin"),
    "core": _cab(NEGRO, GRANA, "gold", bigote=1, **_f("brown", "choco", "tan")), "intr": _cab(CASTAÑO, VERDE, "sky", gafas=1), "abo12": _cab(CANO, NEGRA, "wine", gafas=1, patillas=1), "otro0": _cab(ROJO, ARENA, "blue", bigote=1, sombrero="canotier"), "otro1": _cab(NEGRO, AZUL, "red", sombrero="bombin"),
    "comp0": OBR(NEGRO, PARDA, visera=("slate", "coal", "grey"), **_GO("slate", "coal", "grey")), "comp1": OBR(CASTAÑO, GRISA, barba=1, **_GO("tan", "brown", "sand")), "testi": OBR(GRIS, PARDA, bigote=1),
    "bas0": _cab(NEGRO, ARENA, "red", bigote=1), "bas1": _cab(NEGRO, ARENA, "red", bigote=1, sombrero="bombin"), "bas2": dict(pelo="ink", pelo2="slate", traje="militar", saco=GRANA, bigote=1, **_PL("wine", "choco", "mag")), "bas3": _cab(NEGRO, NEGRA, "white", bigote=1, gafas=1), "bas4": OBR(NEGRO, ("dusk", "ink", "mag"), bigote=1) | dict(sombrero="bombin"),
    "zapa0": OBR(CASTAÑO, ("green", "pine", "mint"), bigote=1), "defe": _cab(RUBIO, GRISA, "gold", bigote=1), "karl": OBR(RUBIO, BLANCO, bigote=1), "karlb": _cab(RUBIO, ("sky", "blue", "ice"), "wine", bigote=1, sombrero="bombin"), "vend0": _cab(ROJO, GRANA, "gold", bigote=1, sombrero="canotier"),
    "hai0": _cab(NEGRO, ("blue", "navy", "sky"), "white", bigote=1, patillas=1, sombrero="chistera"), "hai1": _cab(NEGRO, ("blue", "navy", "sky"), "white", bigote=1, patillas=1), "haip": OBR(NEGRO, BLANCO, bigote=1, patillas=1), "roeb": _cab(RUBIO, GRISA, "navy", barba=1, bigote=1),
    "ing0": _cab(GRIS, PARDA, "gold", bigote=1, sombrero="bombin"), "ing1": _cab(ROJO, AZUL, "red", bigote=1, patillas=1, sombrero="bombin"), "ing2": _cab(NEGRO, VERDE, "sky", bigote=1, gafas=1, sombrero="bombin"), "ing3": _cab(CASTAÑO, GRISA, "gold", barba=1, sombrero="bombin"),
    "jef0": _cab(CANO, NEGRA, "wine", barba=1, sombrero="chistera"), "jef1": _cab(GRIS, AZUL, "gold", patillas=1, bigote=1, sombrero="chistera"), "jef2": _cab(CASTAÑO, GRANA, "white", bigote=1, gafas=1, sombrero="calvo"), "jef3": _cab(ROJO, VERDE, "gold", barba=1),
    "tuh": OBR(CASTAÑO, ("green", "pine", "mint")), "guiat": OBR(RUBIO, ("red", "wine", "blush"), gafas=1), "invest": OBR(CASTAÑO, ("slate", "coal", "grey"), gafas=1), "drak": _cab(ROJO, ("red", "wine", "blush"), "white", perilla=1, tupe=1), "here0": _cab(GRIS, AZUL, "gold", bigote=1, sombrero="bombin"), "here1": OBR(NEGRO, VERDE), "here2": _cab(RUBIO, GRANA, "sky", sombrero="canotier"),
})
FIGURAS.update({
    "peaj0": _FG("pine", "green", "coal", "choco"), "peaj1": _FG("pine", "green", "coal", "choco", "plato", "navy"), "geo0": _FG("coal", "slate", "ink", "ink", "chistera", "ink"), "geov": _FG("slate", "grey", "coal", "ice"), "geol": _FG("grey", "ice", "slate", "ink"), "sher0": _FG("white", "ice", "coal", "tan"), "sher": _FG("brown", "tan", "coal", "tan", "chistera", "ink"),
    "guar0": _FG("navy", "blue", "ink", "choco", "plato", "navy"), "guar1": _FG("navy", "blue", "ink", "orange", "plato", "navy"), "guar2": _FG("navy", "blue", "ink", "ink", "plato", "navy"), "granj": _FG("blue", "sky", "navy", "orange", "fieltro", "sand"), "indi": _FG("tan", "sand", "brown", "choco", "bombin", "choco"), "oes0": _FG("brown", "tan", "coal", "grey", "fieltro", "tan"),
    "core": _FG("wine", "mag", "coal", "ink", "fieltro", "brown"), "comp0": _FG("brown", "tan", "coal", "ink", "gorra", "slate"), "comp1": _FG("slate", "grey", "brown", "choco", "gorra", "tan"), "bas1": _FG("tan", "sand", "brown", "ink", "bombin", "choco"), "bas2": _FG("wine", "mag", "coal", "ink", "plato", "wine"), "karl": _FG("white", "ice", "sky", "tan"), "karlb": _FG("sky", "ice", "blue", "tan", "bombin", "choco"),
    "otro1": _FG("navy", "blue", "coal", "ink", "bombin", "choco"), "hai0": _FG("blue", "sky", "navy", "ink", "chistera", "ink"), "ing0": _FG("brown", "tan", "coal", "grey", "bombin", "choco"), "ing1": _FG("navy", "blue", "coal", "orange", "bombin", "choco"), "carret": _FG("tan", "sand", "brown", "orange", "gorra", "green"), "preso": _FG("white", "ice", "ice", "ice"), "presoh": _FG("white", "ice", "ice", "ink"), "tuh": _FG("green", "mint", "navy", "choco"),
})
DAMAS.update({"novia12": dict(pelo=("orange", "gold"), saco=("mag", "dusk", "blush"), adorno="sombrero", cuello="encaje"), "estre": dict(pelo=("sand", "cream"), saco=("ink", "ink", "slate"), adorno="sombrero", cuello="encaje"), "regis": dict(pelo=("choco", "brown"), saco=("blue", "navy", "sky"), adorno=None, cuello="encaje"), "emigr": dict(pelo=("choco", "brown"), saco=("pine", "ink", "green"), adorno="panuelo", cuello="chal")})


# ============ PERSONAJES ============
def _rayas(s, col="slate"):
    """Convierte el traje claro de un retrato en uniforme de preso a rayas."""
    a = np.array(s); y0 = s.height - 47; cl_ = np.zeros(a.shape[:2], bool)
    for q in ("white", "ice", "cream", "sand", "red", "wine"): cl_ |= (a == np.array(C[q])).all(-1)
    yy = np.arange(a.shape[0])[:, None]; m = cl_ & (yy >= y0); a[m] = C["ice"]; a[m & (yy % 10 < 5)] = C[col]; return Image.fromarray(a)


@lru_cache(400)
def _preso(q, b, p, m, g): s = _rayas(retrato(q, b, p, m, g)).copy(); d = lapiz(s); d.rectangle((68, 112, 98, 124), fill=C["white"], outline=C["ink"]); texto(s, 83, 114, "102" if q == "haip" else "804", 8, "ink", None, True); return s


HAIP = lambda b=0, p=False, m=0, g="normal": _preso("haip", b, p, m, g)
GEOP = lambda b=0, p=False, m=0, g="normal": _preso("geop", b, p, m, g)


@lru_cache(400)
def geov(b=0, p=False, m=0, g="normal"):
    """Parker en 1928: canoso, con arrugas y el traje gastado."""
    s = retrato("geov", b, p, m, g).copy(); d = lapiz(s); [d.line(q, fill=C["skin3"]) for q in ((48, 46, 72, 46), (50, 42, 70, 42), (40, 66, 44, 70), (78, 66, 74, 70), (46, 76, 43, 84), (74, 76, 77, 84))]; d.polygon([(18, 118), (32, 116), (33, 130), (19, 131)], fill=C["grey"], outline=C["ink"]); [d.line((x, 116, x, 131), fill=C["ink"]) for x in (17, 34)]; [d.line((x, y, x + 3, y + 4), fill=C["ice"]) for x, y in ((40, 106), (81, 107), (90, 118), (44, 130))]; return s


GEO = lambda b=0, p=False, m=0, g="normal": geov(b, p, m, g)


def _pelusa(d, P, seed=1, n=70, w=5):
    """Mechones de piel dentro de los rectángulos P."""
    r = random.Random(seed)
    for x0, y0, x1, y1 in P: [d.line((x, y, x + r.randint(-3, 3), y + w), fill=C[r.choice(("tan", "sand", "choco"))]) for x, y in ((r.randint(x0, x1), r.randint(y0, y1)) for _ in range(n))]


@lru_cache(400)
def _conpiel(q, b, p, m, g):
    """Retrato con un abrigo de pieles enorme encima."""
    c = capa(152, 142); c.alpha_composite(retrato(q, b, p, m, g), (16, 2)); d = lapiz(c); d.polygon([(2, 142), (6, 112), (24, 96), (56, 86), (66, 100), (70, 142)], fill=C["brown"], outline=C["ink"]); d.polygon([(150, 142), (146, 112), (128, 96), (96, 86), (86, 100), (82, 142)], fill=C["brown"], outline=C["ink"]); d.polygon([(52, 84), (62, 84), (76, 112), (72, 142), (58, 142), (44, 104)], fill=C["tan"], outline=C["ink"]); d.polygon([(100, 84), (90, 84), (76, 112), (80, 142), (94, 142), (108, 104)], fill=C["tan"], outline=C["ink"]); _pelusa(d, ((10, 110, 42, 134), (110, 110, 140, 134)), 4, 60); r = random.Random(3)
    [d.line((x, y, x + 2, y + 4), fill=C["sand"]) for x, y in ((r.randint(52, 100), r.randint(96, 136)) for _ in range(40)) if abs(x - 76) > 6]; return c


SHE = lambda b=0, p=False, m=0, g="normal": _conpiel("sher", b, p, m, g)
GEA = lambda b=0, p=False, m=0, g="normal": _conpiel("geoa", b, p, m, g)


@lru_cache(None)
def pielito(paso=0, izq=False, pose="anda"):
    """Un abrigo de pieles con chistera que camina. 70x80."""
    c = capa(70, 80); d = lapiz(c); y = 1 if pose == "anda" and paso % 2 else 0; a = (0, 5, 0, -5)[paso % 4] if pose == "anda" else 0
    for s in (-1, 1): x = 34 + s * 5 + s * a; d.rectangle((x - 3, 66, x + 2, 75), fill=C["ink"]); d.rectangle((x - 3, 73, x + 7, 77), fill=C["ink"])
    d.polygon([(22, 30 + y), (46, 30 + y), (55, 70 + y), (13, 70 + y)], fill=C["brown"], outline=C["ink"]); _pelusa(d, ((21, 36 + y, 47, 62 + y),), 5, 60, 4); d.rectangle((30, 13 + y, 44, 26 + y), fill=C["skin"]); d.rectangle((41, 16 + y, 42, 18 + y), fill=C["ink"]); d.point((37, 17 + y), fill=C["ink"]); d.line((38, 22 + y, 46, 21 + y), fill=C["ink"], width=2)
    d.rounded_rectangle((20, 23 + y, 48, 35 + y), 5, fill=C["tan"], outline=C["ink"]); [d.line((q, 26 + y, q + 1, 31 + y), fill=C["sand"]) for q in range(23, 47, 3)]; d.rectangle((30, 1 + y, 44, 12 + y), fill=C["coal"]); d.line((30, 9 + y, 44, 9 + y), fill=C["gold"]); d.line((25, 13 + y, 49, 13 + y), fill=C["coal"], width=3); d.line((32, 38 + y, 36 + a // 2, 54 + y), fill=C["tan"], width=6); d.rectangle((34 + a // 2, 54 + y, 39 + a // 2, 58 + y), fill=C["skin"])
    c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(None)
def abrigo12(k=1):
    """El abrigo del sheriff, colgado, con su chistera encima. 84x132."""
    c = capa(84, 132); d = lapiz(c); d.polygon([(28, 34), (56, 34), (74, 124), (10, 124)], fill=C["brown"], outline=C["ink"]); d.polygon([(28, 36), (18, 44), (6, 100), (18, 104), (28, 62)], fill=C["brown"], outline=C["ink"]); d.polygon([(56, 36), (66, 44), (78, 100), (66, 104), (56, 62)], fill=C["brown"], outline=C["ink"]); _pelusa(d, ((14, 62, 68, 116), (28, 44, 56, 62)), 8, 130); d.line((42, 46, 42, 122), fill=C["ink"], width=2); d.polygon([(24, 32), (60, 32), (56, 54), (42, 62), (28, 54)], fill=C["tan"], outline=C["ink"]); [d.line((x, 36, x + 1, 50), fill=C["sand"]) for x in range(28, 58, 4)]; [d.ellipse((38, y, 46, y + 7), fill=C["gold"], outline=C["ink"]) for y in (72, 92)]
    d.rectangle((26, 4, 58, 26), fill=C["coal"], outline=C["ink"]); d.rectangle((26, 20, 58, 26), fill=C["gold"]); d.rectangle((16, 26, 68, 31), fill=C["coal"], outline=C["ink"]); d.line((30, 7, 30, 18), fill=C["slate"], width=2); return c if k == 1 else amplia(c, k)


@lru_cache(300)
def zapato12(b=0, p=False, m=0, g="normal"): return _delantal(retrato("zapa0", b, p, m, g), "tan", "brown")


ZAP = lambda b=0, p=False, m=0, g="normal": zapato12(b, p, m, g)
POL = lambda b=0, p=False, m=0, g="normal": policia8(b, p, m, g)


@lru_cache(300)
def _enjabonado(q, b, p, m, g):
    s = retrato(q, b, p, m, g).copy(); d = lapiz(s); [d.ellipse((x - r, y - r, x + r, y + r), fill=C["white"]) for x, y, r in ((38, 72, 6), (42, 82, 8), (52, 90, 9), (62, 92, 9), (74, 86, 8), (81, 76, 6), (48, 78, 5), (72, 78, 5), (60, 76, 4))]; [d.arc((x - 4, y - 4, x + 4, y + 4), 20, 160, fill=C["ice"]) for x, y in ((42, 84), (54, 92), (66, 93), (76, 84))]; d.line((55, 84, 65, 84), fill=C["wine"], width=2); return s


JAB = lambda k: lambda b=0, p=False, m=0, g="normal": _enjabonado(f"guar{k % 4}", b, p, m, g)


@lru_cache(None)
def jabonito(k=0, izq=False):
    """Policía de cuerpo entero con espuma en la cara."""
    s = figura(f"guar{k % 3}").copy(); d = lapiz(s); d.ellipse((24, 16, 36, 25), fill=C["white"], outline=C["ice"]); return s.transpose(Image.FLIP_LEFT_RIGHT) if izq else s


def antifaz(s):
    s = s.copy(); d = lapiz(s); h = s.height - 140; w = (s.width - 120) // 2; P = [(33, 50), (56, 50), (60, 54), (64, 50), (87, 50), (84, 64), (72, 67), (63, 62), (57, 62), (48, 67), (36, 64)]; o = [(x, y) for ex in (50, 70) for x in range(ex - 4, ex + 5) for y in range(56, 61)]; q = {pt: s.getpixel((pt[0] + w, pt[1] + h)) for pt in o}; d.polygon([(x + w, y + h) for x, y in P], fill=C["ink"]); [s.putpixel((x + w, y + h), v) for (x, y), v in q.items()]; return s


ANTI = lambda q: lambda b=0, p=False, m=0, g="normal": antifaz(retrato(q, b, p, m, g))


@lru_cache(300)
def drake12(b=0, p=False, m=0, g="normal"):
    """Francis Drake a nuestra manera: gorguera, perilla y gorra con pluma."""
    c = capa(132, 152); c.alpha_composite(retrato("drak", b, p, m, g), (6, 12)); d = lapiz(c); [d.ellipse((66 + 5.2 * k - 6, 106 + (abs(k) ** 1.5) * -.55 - 5, 66 + 5.2 * k + 6, 106 + (abs(k) ** 1.5) * -.55 + 8), fill=C["white"], outline=C["ice"]) for k in range(-6, 7)]; d.polygon([(38, 34), (34, 20), (52, 12), (88, 12), (100, 24), (94, 36)], fill=C["wine"], outline=C["ink"]); d.rectangle((38, 32, 95, 38), fill=C["gold"], outline=C["ink"]); d.polygon([(86, 30), (96, 6), (116, 2), (124, 14), (110, 14), (102, 24)], fill=C["white"], outline=C["ink"]); return c


DRA = lambda b=0, p=False, m=0, g="normal": drake12(b, p, m, g)


@lru_cache(None)
def oso12(lazo=True, saluda=0):
    """El oso de Central Park, sentado y mirando a cámara. 124x136."""
    c = capa(124, 140); d = lapiz(c); B, S, L = C["brown"], C["choco"], C["tan"]; [d.ellipse(q, fill=B, outline=C["ink"]) for q in ((22, 8, 46, 32), (78, 8, 102, 32))]; [d.ellipse(q, fill=L) for q in ((28, 14, 41, 27), (83, 14, 96, 27))]; d.ellipse((14, 62, 110, 138), fill=B, outline=C["ink"]); d.ellipse((34, 78, 90, 134), fill=L)
    [d.ellipse(q, fill=B, outline=C["ink"]) for q in ((6, 112, 42, 138), (82, 112, 118, 138))]; [d.ellipse(q, fill=L) for q in ((12, 118, 30, 134), (94, 118, 112, 134))]; d.ellipse((24, 12, 100, 80), fill=B, outline=C["ink"]); d.pieslice((62, 14, 98, 78), 270, 90, fill=S); d.ellipse((30, 14, 88, 78), fill=B); d.ellipse((44, 42, 80, 72), fill=L); d.ellipse((54, 42, 70, 53), fill=C["ink"]); d.line((57, 44, 62, 44), fill=C["grey"], width=2); d.line((62, 53, 62, 60), fill=C["ink"], width=2); d.arc((52, 52, 62, 64), 0, 160, fill=C["ink"], width=2); d.arc((62, 52, 72, 64), 20, 180, fill=C["ink"], width=2)
    for x in (44, 74): d.ellipse((x - 5, 30, x + 5, 41), fill=C["white"], outline=C["ink"]); d.rectangle((x - 1, 34, x + 2, 39), fill=C["ink"])
    d.line((36, 26, 48, 25), fill=C["ink"], width=2); d.line((70, 25, 82, 26), fill=C["ink"], width=2)
    if lazo: d.polygon([(62, 84), (40, 74), (40, 96)], fill=C["red"], outline=C["ink"]); d.polygon([(62, 84), (84, 74), (84, 96)], fill=C["red"], outline=C["ink"]); d.ellipse((55, 77, 69, 91), fill=C["wine"], outline=C["ink"])
    if saluda: d.line((22, 86, 8, 56 - saluda), fill=B, width=16); d.ellipse((-2, 44 - saluda, 20, 66 - saluda), fill=B, outline=C["ink"]); d.ellipse((4, 50 - saluda, 14, 60 - saluda), fill=L)
    return c


# ============ EL PUENTE DE PERFIL ============
@lru_cache(None)
def puente_lado(w=430, h=132, col="brown", luz_="tan", osc="choco", luces=0.0, tab=.6):
    """El puente entero visto desde el río: dos torres, cables y péndolas; luces 0-1 enciende bombillas de izquierda a derecha."""
    c = capa(w, h + 2); d = lapiz(c); yt = int(h * tab); top = max(2, h // 22); X = (int(w * .27), int(w * .73)); mid = w / 2; tw = max(5, int(w * .05)); f = max(1, w // 210)
    def cab(x):
        if X[0] <= x <= X[1]: u = abs(x - mid) / (mid - X[0]); return yt - f * 3 - (yt - f * 3 - top - 2) * u * u
        v = (X[0] - x) / X[0] if x < X[0] else (x - X[1]) / (w - X[1]); return yt - (yt - top - 2) * (1 - v) ** 2
    [d.line((x, cab(x), x, yt), fill=C[osc]) for x in range(2, w, max(3, w // 62))]
    for q in X: [d.line((q, top + 2, q + s * w * .022 * k, yt), fill=C[osc]) for s in (-1, 1) for k in range(1, 7)]
    P = [(x, cab(x)) for x in range(0, w)]; d.line(P, fill=C[osc], width=max(2, f + 1)); d.rectangle((0, yt, w, yt + 2 + f), fill=C[luz_], outline=C["ink"] if w > 150 else None); d.line((0, yt + 4 + f, w, yt + 4 + f), fill=C[osc])
    for q in X:
        x0, x1 = q - tw // 2, q + tw - tw // 2; d.rectangle((x0, top, x1, h), fill=C[col], outline=C["ink"]); d.rectangle((x0 - f - 1, top - 1, x1 + f + 1, top + 2 * f + 1), fill=C[luz_], outline=C["ink"]); d.rectangle((x0 + 1, yt + 5 + f, x1 - 1, yt + 6 + 2 * f), fill=C[luz_])
        if tw > 9:
            g = (tw - 3 * max(2, tw // 7)) // 2; m = max(2, tw // 7); a0 = top + (yt - top) * .34
            for k in (0, 1): a = x0 + m + k * (g + m); d.polygon([(a, yt - 1), (a, a0 + g * .8), (a + g / 2, a0), (a + g, a0 + g * .8), (a + g, yt - 1)], fill=(0, 0, 0, 0), outline=C["ink"])
    if luces > 0: [(d.rectangle((x - 1, cab(x) - 1, x + 1, cab(x) + 1), fill=C["gold"]), d.point((x, cab(x)), fill=C["white"])) for x in range(4, int(w * luces), max(6, w // 36))]; [d.rectangle((x, yt - 3, x + 1, yt - 2), fill=C["cream"]) for x in range(8, int(w * luces), max(8, w // 28))]
    return c


@lru_cache(None)
def _rio12(tipo, acera, con):
    P = dict(dia=[(0, "blue"), (60, "sky"), (130, "ice")], alba=[(0, "sky"), (60, "peach"), (130, "cream")], noche=[(0, "ink"), (70, "navy"), (150, "dusk")], ocaso=[(0, "dusk"), (60, "mag"), (110, "orange"), (150, "peach")], gris=[(0, "slate"), (70, "grey"), (140, "ice")])[tipo]
    im = degradado(P).copy(); a, b = dict(dia=("sky", "ice"), alba=("tan", "cream"), noche=("ink", "gold"), ocaso=("wine", "gold"), gris=("slate", "grey"))[tipo]; pega(im, rascacielos(9, W, 60, a, b, (12, 42)), 0, 94); d = lapiz(im); d.rectangle((0, 152, W, H), fill=C["navy" if tipo in ("noche", "gris") else "blue"])
    if tipo == "noche": r = random.Random(8); [d.point((r.randrange(W), r.randrange(70)), fill=C[r.choice(("cream", "sky"))]) for _ in range(60)]
    if con: pega(im, puente_lado() if tipo != "noche" else puente_lado(430, 132, "choco", "brown", "slate"), -23, 34)
    if acera: d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["grey"]); d.line((0, 184, W, 184), fill=C["ink"], width=2); [d.line((x, 186, x - 12, H), fill=C["slate"]) for x in range(0, W + 30, 40)]; [d.rectangle((x, 160, x + 3, 184), fill=C["ink"]) for x in range(8, W, 32)]; d.rectangle((0, 160, W, 163), fill=C["ink"])
    return im


def rio12(t, tipo="dia", acera=False, con=True):
    """El East River con el puente; acera pone un paseo con barandilla delante."""
    im = _rio12(tipo, acera, con).copy(); o = capa(W, 34); olas(o, 6, t, "navy" if tipo in ("noche", "gris") else "blue", "slate" if tipo in ("noche", "gris") else "sky", 9); im.alpha_composite(o.crop((0, 0, W, 34 if not acera else 14)), (0, 164 if not acera else 146)) if False else None
    d = lapiz(im); [d.line((((x * 53 + int(t * (8 + x % 5))) % (W + 30)) - 20, y, ((x * 53 + int(t * (8 + x % 5))) % (W + 30)) - 6, y), fill=C["slate" if tipo in ("noche", "gris") else "sky"]) for x in range(26) for y in (156 + x * 7 % (24 if acera else 56),)]; return im


def fuegos12(im, t, n=5, seed=3):
    d = lapiz(im)
    for k in range(n):
        r = random.Random(seed + k * 7 + int((t * .7 + k * .37)) * 13); q = (t * .7 + k * .37) % 1; x, y = r.randint(30, 354), r.randint(20, 78); c = r.choice(("gold", "red", "mint", "sky", "white"))
        if q < .22: d.line((x, 150 - (150 - y) * q / .22, x, 158 - (150 - y) * q / .22), fill=C["cream"], width=2)
        else: u = (q - .22) / .78; R = 34 * sale(u, .8); [d.rectangle((x + R * math.cos(a) * s, y + R * math.sin(a) * s + 10 * u * u, x + R * math.cos(a) * s + 1, y + R * math.sin(a) * s + 1 + 10 * u * u), fill=C[c]) for a in [j * math.pi / 8 for j in range(16)] for s in (1, .7) if u < .8 or (int(t * 14) + int(a * 5)) % 2]
    return im


# ============ TAQUILLA, JUZGADO Y CÁRCEL ============
@lru_cache(None)
def taquilla12():
    """La caseta del peaje, con hueco para un busto en (246, 60)-(336, 140)."""
    im = _puente11("dia").copy(); im = tinte(im, "ice", .25); d = lapiz(im); d.rectangle((214, 30, 372, H), fill=C["green"], outline=C["ink"], width=2); d.polygon([(202, 34), (384, 34), (364, 10), (222, 10)], fill=C["wine"], outline=C["ink"]); d.rectangle((228, 60, 358, 142), fill=C["navy"], outline=C["gold"], width=3); d.rectangle((222, 142, 364, 152), fill=C["tan"], outline=C["ink"]); texto(im, 293, 42, "PEAJE", 8, "gold", None, True); d = lapiz(im); [d.rectangle((x, 160, x + 38, 210), outline=C["pine"], width=2) for x in (226, 274, 322)]; return im


@lru_cache(None)
def _juzgado12():
    im = tribunal().copy(); _ventana(im, 262, 18, 92, 84, degradado([(0, "slate"), (84, "ice")]), "cream"); return im


def juzgado12(t):
    im = _juzgado12().copy(); v = nieve(im.copy(), t, 90, 22, 5); d = lapiz(im); c = v.crop((266, 22, 350, 98)); a = np.array(im); b = np.array(c); w = (b == np.array(C["white"])).all(-1); a[22:98, 266:350][w] = C["white"]; im = Image.fromarray(a); d = lapiz(im); d.rectangle((306, 20, 309, 100), fill=C["cream"]); d.rectangle((264, 58, 352, 61), fill=C["cream"]); return im


def _piedra(im, y1=156, a="slate", b="coal", l="grey", seed=3):
    d = lapiz(im); r = random.Random(seed); w = im.width
    for f, y in enumerate(range(0, y1, 17)):
        for x in range(-20 + (f % 2) * 20, w, 40): d.rectangle((x, y, x + 38, y + 15), fill=C[r.choice((a, a, b))], outline=C["ink"]); d.line((x + 2, y + 1, x + 36, y + 1), fill=C[l])
    d.rectangle((0, y1, w, im.height), fill=C["coal"]); d.line((0, y1, w, y1), fill=C["ink"], width=2)


@lru_cache(None)
def oficina12(abrigo=True, dia=("ENERO", "1")):
    """La oficina de la cárcel, el día de Año Nuevo: perchero, mesa y puerta de barrotes."""
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["green"]) for x in range(8, W, 16)]; d.rectangle((0, 104, W, 158), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 110, x + 40, 152), outline=C["choco"], width=2) for x in range(4, W, 48)]; d.rectangle((0, 158, W, H), fill=C["choco"]); [d.line((x, 160, x - 20, H), fill=C["ink"]) for x in range(0, W + 40, 34)]
    d.rectangle((290, 30, 372, 172), fill=C["ink"], outline=C["tan"], width=4); reja8(im, 296, 366, 34, 168); pega(im, calendario(*dia, 74), 12, 14); d = lapiz(im); d.rectangle((214, 40, 219, 170), fill=C["tan"], outline=C["ink"]); d.polygon([(196, 176), (238, 176), (219, 160), (214, 160)], fill=C["tan"], outline=C["ink"]); [d.line((216, 48, 216 + s * 16, 40), fill=C["tan"], width=4) for s in (-1, 1)]
    if abrigo: pega(im, abrigo12(), 175, 32)
    return im


@lru_cache(None)
def _galeria12():
    """Pasillo de celdas de 760 de ancho."""
    im = Image.new("RGBA", (760, H)); _piedra(im, 160); d = lapiz(im)
    for x in range(30, 760, 120): d.rectangle((x, 40, x + 62, 160), fill=C["ink"], outline=C["grey"], width=3); [(d.line((q, 42, q, 158), fill=C["grey"], width=3)) for q in range(x + 10, x + 60, 11)]; d.rectangle((x, 92, x + 62, 97), fill=C["grey"], outline=C["ink"]); d.rectangle((x + 82, 26, x + 90, 34), fill=C["ink"]); d.ellipse((x + 78, 32, x + 94, 48), fill=C["gold"], outline=C["ink"])
    [d.line((x, 162, x - 24, H), fill=C["ink"]) for x in range(0, 800, 44)]; return im


def galeria12(cam=0): c = int(cl(cam, 0, 376)); return _galeria12().crop((c, 0, c + W, H)).copy()


@lru_cache(None)
def _salida12():
    """La última puerta de la cárcel, abierta a la calle nevada."""
    im = Image.new("RGBA", (W, H)); _piedra(im, 164); d = lapiz(im); im.paste(degradado([(0, "sky"), (80, "ice"), (150, "white")]).crop((0, 0, 120, 148)), (236, 26)); pega(im, rascacielos(4, 118, 70, "sky", "ice", (20, 54)), 237, 76); d = lapiz(im); d.rectangle((236, 144, 356, 176), fill=C["white"]); d.rectangle((230, 18, 362, 28), fill=C["grey"], outline=C["ink"]); [d.rectangle((x, 24, x + 8, 176), fill=C["grey"], outline=C["ink"]) for x in (228, 356)]; [d.rectangle((q, 28, q + 3, 176), fill=C["ink"]) for q in range(206, 228, 7)]; d.rectangle((202, 60, 230, 64), fill=C["ink"]); d.rectangle((202, 130, 230, 134), fill=C["ink"]); texto(im, 296, 8, "SALIDA", 8, "gold", centro=True); return im


def salida12(t): im = _salida12().copy(); v = nieve(Image.new("RGBA", (W, H), C["ink"]), t, 70, 22, 4); a = np.array(im); b = (np.array(v) == np.array(C["white"])).all(-1); z = np.zeros((H, W), bool); z[30:176, 238:354] = True; a[b & z] = C["white"]; return Image.fromarray(a)


@lru_cache(None)
def patio12():
    """El patio de Sing Sing: muralla, garita y un montón de piedras."""
    im = degradado([(0, "slate"), (60, "grey"), (110, "ice")]).copy(); pega(im, montes(5, "slate", None, (20, 50)), 0, 20) if False else None; w = Image.new("RGBA", (W, 92)); _piedra(w, 92, "grey", "slate", "ice", 6); im.paste(w, (0, 66)); d = lapiz(im); d.rectangle((0, 62, W, 70), fill=C["slate"], outline=C["ink"]); d.rectangle((286, 22, 346, 158), fill=C["slate"], outline=C["ink"], width=2); d.rectangle((280, 16, 352, 58), fill=C["coal"], outline=C["ink"]); d.rectangle((288, 26, 344, 48), fill=C["gold"], outline=C["ink"]); [d.line((x, 26, x, 48), fill=C["ink"], width=2) for x in (306, 326)]; d.polygon([(272, 18), (360, 18), (316, -4)], fill=C["wine"], outline=C["ink"]); d.rectangle((0, 158, W, H), fill=C["tan"]); d.line((0, 158, W, 158), fill=C["ink"], width=2)
    r = random.Random(4); [d.line((x, y, x + 9, y), fill=C["brown"]) for x, y in ((r.randrange(W), r.randrange(164, H)) for _ in range(40))]; return im


def rocas12(im, x, y, n=9, seed=2):
    d = lapiz(im); r = random.Random(seed)
    for k in range(n): a = x + r.randint(-44, 44); b = y - r.randint(0, 6) - 15 * (k % 3) * (1 - abs(a - x) / 60); s = r.randint(9, 15); d.polygon([(a - s, b), (a - s * .7, b - s), (a + s * .3, b - s * 1.2), (a + s, b - s * .4), (a + s * .8, b)], fill=C[r.choice(("grey", "slate"))], outline=C["ink"]); d.line((a - s * .6, b - s + 2, a + s * .2, b - s * 1.1 + 2), fill=C["ice"])


# ============ TABLÓN, TRAGAPERRAS Y PAPELES ============
@lru_cache(None)
def corcho12():
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); r = random.Random(7); [d.rectangle((x, y, x + 1, y + 1), fill=C[r.choice(("tan", "peach", "tan"))]) for x, y in ((r.randrange(W), r.randrange(H)) for _ in range(700))]; [d.rectangle(q, fill=C["brown"], outline=C["ink"]) for q in ((0, 0, W, 7), (0, 0, 7, H), (W - 8, 0, W, H))]; return im


@lru_cache(None)
def foto12(q, w=72, h=84, pie="", fondo="ice", interr=False):
    """Foto clavada con chincheta; q es un personaje o None."""
    c = capa(w + 2, h + 10); d = lapiz(c); d.rectangle((1, 8, w, h + 7), fill=C["white"], outline=C["ink"]); hh = h - 10 - (12 if pie else 0); v = Image.new("RGBA", (w - 8, hh), C[fondo])
    if q: s = q() if callable(q) else retrato(q); k = (w - 2) / 120; s = s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST); s = silueta(s, "ink") if interr else s; pega(v, s, (w - 8 - s.width) // 2, hh - s.height + int(24 * k))
    c.alpha_composite(v, (5, 12)); interr and texto(c, w // 2 + 1, 12 + hh // 2 - 6, "?", 24 if w > 60 else 16, "gold", centro=True); pie and texto(c, w // 2 + 1, h - 5, pie, 8, "ink", None, True); d = lapiz(c); d.ellipse((w // 2 - 4, 1, w // 2 + 5, 10), fill=C["red"], outline=C["ink"]); d.point((w // 2 - 1, 4), fill=C["white"]); return c


@lru_cache(None)
def maquina12(palanca=0):
    """Tragaperras con tres ventanas de 72x64 en (30, 44), (112, 44) y (194, 44). 330x170."""
    c = capa(332, 176); d = lapiz(c); d.rounded_rectangle((8, 10, 292, 174), 14, fill=C["wine"], outline=C["ink"], width=2); d.rounded_rectangle((20, 34, 280, 118), 8, fill=C["gold"], outline=C["ink"], width=2); [d.rectangle((x, 44, x + 72, 108), fill=C["white"], outline=C["ink"], width=2) for x in (30, 112, 194)]; d.rectangle((64, 134, 236, 160), fill=C["ink"], outline=C["gold"], width=2); [d.ellipse((x, 20, x + 7, 27), fill=C["gold" if (x // 14) % 2 else "cream"], outline=C["ink"]) for x in range(28, 272, 14)]
    y = 40 + 70 * palanca; d.rectangle((292, 96, 306, 112), fill=C["grey"], outline=C["ink"]); d.line((304, 104, 316, y), fill=C["ink"], width=7); d.line((304, 104, 316, y), fill=C["ice"], width=4); d.ellipse((307, y - 10, 327, y + 10), fill=C["red"], outline=C["ink"]); d.ellipse((311, y - 6, 316, y - 1), fill=C["white"]); return c


@lru_cache(None)
def escritura12(lazo=True, k=1, valor=""):
    """La escritura del puente, con lazo. 170x126."""
    c = capa(172, 128); d = lapiz(c); d.rectangle((2, 2, 168, 124), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((7, 7, 163, 119), outline=C["tan"]); texto(c, 72, 14, "ESCRITURA", 8, "wine", None, True); texto(c, 72, 26, "DEL PUENTE", 8, "ink", None, True); pega(c, puente_lado(112, 40), 16, 38); d = lapiz(c); valor and texto(c, 72, 88, valor, 8, "red", None, True); d = lapiz(c); valor or [d.line((20, y, 124 - y % 20, y), fill=C["grey"]) for y in (88, 95)]; _mano(d, 18, 112, 60, "navy", 3)
    if lazo: d.rectangle((136, 2, 144, 124), fill=C["red"]); d.polygon([(140, 104), (120, 92), (120, 116)], fill=C["red"], outline=C["ink"]); d.polygon([(140, 104), (162, 92), (162, 116)], fill=C["red"], outline=C["ink"]); d.ellipse((133, 97, 148, 112), fill=C["wine"], outline=C["ink"])
    return c if k == 1 else amplia(c, k)


@lru_cache(None)
def accion12():
    """Una acción del puente, inventada."""
    c = capa(156, 100); d = lapiz(c); d.rectangle((1, 1, 154, 98), fill=C["cream"], outline=C["ink"]); d.rectangle((5, 5, 150, 94), outline=C["green"], width=2); texto(c, 78, 12, "UNA ACCIÓN", 8, "green", None, True); pega(c, puente_lado(100, 38, "green", "mint", "pine"), 28, 24); texto(c, 78, 66, "100 $", 8, "wine", None, True); d = lapiz(c); d.ellipse((120, 68, 142, 90), fill=C["red"], outline=C["wine"]); _mano(d, 16, 86, 50, "navy", 5); return c


@lru_cache(None)
def fpoli12(q, nombre, alias, w=124, h=132):
    """Ficha policial de cartón: retrato con la escala detrás, nombre y alias."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"], outline=C["ink"]); d.rectangle((1, 1, w, 14), fill=C["navy"]); texto(c, w // 2 + 1, 4, "POLICÍA", 8, "gold", None, True); v = Image.new("RGBA", (w - 24, 80), C["grey"]); dv = lapiz(v); [dv.line((0, y, w, y), fill=C["slate"]) for y in range(6, 80, 12)]
    if q: s = q() if callable(q) else retrato(q); s = s.resize((int(s.width * .72), int(s.height * .72)), Image.NEAREST); pega(v, s, (w - 24 - s.width) // 2, 82 - s.height + 18)
    d = lapiz(c); d.rectangle((11, 19, w - 12, 101), outline=C["ink"]); c.alpha_composite(v, (12, 20)); texto(c, w // 2 + 1, 106, nombre, 8, "ink", None, True); texto(c, w // 2 + 1, 118, alias, 8, "wine", None, True); return c


@lru_cache(None)
def tira12(ls, w=126):
    """Tira de papel continuo con una línea por alias."""
    h = 14 * len(ls) + 10; c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"], outline=C["ink"]); [(d.rectangle((4, y, 6, y + 2), fill=C["grey"]), d.rectangle((w - 5, y, w - 3, y + 2), fill=C["grey"])) for y in range(4, h, 8)]
    for k, l in enumerate(ls): texto(c, w // 2 + 1, 7 + 14 * k, l, 8, ("ink", "wine", "navy")[k % 3], None, True)
    return c


@lru_cache(None)
def album12(hueco=False):
    """Álbum abierto con delincuentes; en hueco falta una foto con el rótulo PUENTE."""
    c = capa(330, 172); d = lapiz(c); d.rounded_rectangle((2, 6, 326, 170), 6, fill=C["wine"], outline=C["ink"], width=2); d.rectangle((10, 2, 162, 162), fill=C["cream"], outline=C["ink"]); d.rectangle((166, 2, 318, 162), fill=C["cream"], outline=C["ink"]); d.rectangle((162, 2, 166, 162), fill=C["sand"]); Q = ["ag0", "ag1", "ag2", "bq1", "ag3", "ag4", "bq0", "ag5", "ag6", "bq2", "ing2", "jef1"]
    for k, q in enumerate(Q):
        x, y = 16 + (k % 6 % 3) * 48 + (k // 6) * 156, 10 + (k % 6 // 3) * 76
        if hueco and k == 10: d = lapiz(c); d.rectangle((x, y, x + 42, y + 52), fill=C["white"], outline=C["red"], width=2); texto(c, x + 22, y + 22, "?", 16, "red", None, True); texto(c, x + 21, y + 60, "PUENTE", 8, "red", None, True); continue
        pega(c, foto8(q, 42, 50, "sand"), x, y); d = lapiz(c); d.rectangle((x - 1, y - 1, x + 42, y + 50), outline=C["ink"]); [d.line((x + 4, yy, x + 36, yy), fill=C["grey"]) for yy in (y + 56, y + 62)]
    return c


@lru_cache(None)
def ticket12(ls, col="sand", w=120, h=60, som="tan"):
    """Billete con muescas; ls = (texto, tamaño, color)."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C[col], outline=C["ink"]); d.rectangle((5, 5, w - 4, h - 4), outline=C[som]); [d.ellipse((x - 5, h // 2 - 5, x + 5, h // 2 + 5), fill=(0, 0, 0, 0), outline=C["ink"]) for x in (0, w + 1)]; y = 11
    for s, t, q in ls: texto(c, w // 2 + 1, y + (3 if t > 8 and tilde(s) else 0), s, t, q, None, True); y += t + 6
    return c


# ============ ELLIS ISLAND, BARBERÍA ============
@lru_cache(None)
def _ellis12(tipo="dia"):
    im = degradado([(0, "blue"), (70, "sky"), (130, "ice")]).copy(); pega(im, rascacielos(5, W, 44, "sky", "ice", (10, 30)), 0, 100); d = lapiz(im); d.rectangle((0, 142, W, H), fill=C["blue"]); d.polygon([(70, 160), (90, 146), (330, 146), (350, 160)], fill=C["green"], outline=C["ink"]); d.rectangle((110, 92, 310, 148), fill=C["wine"], outline=C["ink"]); d.rectangle((110, 92, 310, 98), fill=C["cream"]); [d.pieslice((x, 104, x + 24, 140), 180, 360, fill=C["ice"], outline=C["cream"], width=2) or d.rectangle((x, 122, x + 24, 146), fill=C["ice"], outline=C["cream"], width=2) for x in (170, 198, 226)]
    for x in (104, 146, 252, 294): d.rectangle((x, 66, x + 20, 148), fill=C["wine"], outline=C["ink"]); [d.line((x + 1, y, x + 19, y), fill=C["cream"]) for y in range(76, 146, 12)]; d.pieslice((x, 52, x + 20, 80), 180, 360, fill=C["green"], outline=C["ink"]); d.line((x + 10, 40, x + 10, 53), fill=C["gold"], width=2)
    return im


def ellis12(t): im = _ellis12().copy(); d = lapiz(im); [d.line((((x * 53 + int(t * 9)) % (W + 30)) - 20, 164 + x * 7 % 50, ((x * 53 + int(t * 9)) % (W + 30)) - 6, 164 + x * 7 % 50), fill=C["sky"]) for x in range(24)]; return im


@lru_cache(None)
def barberia12():
    im = Image.new("RGBA", (W, H), C["mint"]); d = lapiz(im); [d.rectangle((x, 0, x + 11, 120), fill=C["cream"]) for x in range(0, W, 24)]; d.rectangle((0, 120, W, 164), fill=C["white"], outline=C["ink"]); [d.line((x, 120, x, 164), fill=C["ice"]) for x in range(0, W, 14)]; [d.line((0, y, W, y), fill=C["ice"]) for y in range(130, 164, 12)]; d.rectangle((0, 164, W, H), fill=C["ink"]); [d.polygon([(x, 164), (x + 24, 164), (x + 10, H), (x - 14, H)], fill=C["white"]) for x in range(-10, W + 40, 48)]
    for x in (40, 230): d.rounded_rectangle((x, 16, x + 112, 100), 10, fill=C["gold"], outline=C["ink"]); d.rounded_rectangle((x + 6, 22, x + 106, 94), 8, fill=C["sky"], outline=C["ink"]); [d.line((x + 16 + k * 14, 84, x + 60 + k * 14, 30), fill=C["ice"], width=3) for k in (0, 1)]
    d.rectangle((20, 102, 364, 110), fill=C["tan"], outline=C["ink"]); [(d.rectangle((x, 88, x + 9, 102), fill=C[q], outline=C["ink"]), d.rectangle((x + 3, 83, x + 6, 88), fill=C["ink"])) for x, q in ((164, "red"), (178, "blue"), (192, "gold"), (206, "green"))]; return im


def poste12(im, x, y, t, h=70):
    d = lapiz(im); d.rectangle((x, y, x + 16, y + h), fill=C["white"], outline=C["ink"]); [d.polygon([(x + 1, a), (x + 15, a - 10), (x + 15, a - 4), (x + 1, a + 6)], fill=C[q]) for k in range(-1, h // 14 + 2) for a, q in ((y + k * 14 + int(t * 14) % 28 - 8, "red" if k % 2 else "blue"),) if y + 11 < a < y + h - 7]; [d.rectangle((x - 3, q, x + 19, q + 8), fill=C["gold"], outline=C["ink"]) for q in (y - 6, y + h - 2)]


# ============ EL ALAMBRE ============
@lru_cache(None)
def rollo12(malo=False, cara=None, r=26, cert=False):
    """Rollo de alambre; el malo está oxidado. cara: None | feliz | cansado | malo."""
    c = capa(2 * r + 26, 2 * r + 22); d = lapiz(c); x, y = r + 12, r + 16; a, b, l = ("tan", "brown", "orange") if malo else ("grey", "slate", "ice"); d.ellipse((x - r, y - r, x + r, y + r), fill=C[a], outline=C["ink"], width=2); [d.arc((x - q, y - q, x + q, y + q), s, s + 250, fill=C[w]) for q, s, w in ((r - 3, 20, b), (r - 5, 200, l), (r - 8, 80, b), (r - 10, 300, l))]; q = r - 13; d.ellipse((x - q, y - q, x + q, y + q), fill=C["cream"] if cara else (0, 0, 0, 0), outline=C["ink"], width=2); [d.line((x + (r - 13) * math.cos(g), y + (r - 13) * math.sin(g), x + (r + 1) * math.cos(g), y + (r + 1) * math.sin(g)), fill=C["choco"], width=3) for g in (.6, 2.5, 4.7)]
    if malo: rr = random.Random(2); [d.point((x + (r - 6) * math.cos(g) + rr.randint(-3, 3), y + (r - 6) * math.sin(g) + rr.randint(-3, 3)), fill=C["red"]) for g in np.arange(0, 6.2, .18)]
    if cara:
        [d.rectangle((x + s * 5 - 1, y - 5, x + s * 5 + 1, y - 1), fill=C["ink"]) for s in (-1, 1)]
        if cara == "feliz": d.arc((x - 5, y - 3, x + 5, y + 6), 10, 170, fill=C["ink"], width=2)
        elif cara == "cansado": [d.line((x + s * 5 - 3, y + 1, x + s * 5 + 3, y + 1), fill=C["mag"], width=2) for s in (-1, 1)]; [d.line((x + s * 5 - 2, y - 6, x + s * 5 + 2, y - 6), fill=C["ink"]) for s in (-1, 1)]; d.line((x - 4, y + 6, x + 4, y + 6), fill=C["ink"])
        else: d.line((x - 5, y + 5, x + 5, y + 3), fill=C["ink"], width=2); d.line((x - 8, y - 9, x - 3, y - 7), fill=C["ink"], width=2); d.line((x + 8, y - 9, x + 3, y - 7), fill=C["ink"], width=2)
    if cert: d.rectangle((x + r - 10, y + r - 14, x + r + 12, y + r + 2), fill=C["white"], outline=C["ink"]); d.ellipse((x + r + 2, y + r - 8, x + r + 9, y + r - 1), fill=C["red"]); d.line((x + r - 7, y + r - 10, x + r + 6, y + r - 10), fill=C["grey"])
    return c


def birrete12(im, x, y): d = lapiz(im); d.polygon([(x - 24, y), (x, y - 10), (x + 24, y), (x, y + 10)], fill=C["ink"], outline=C["slate"]); d.polygon([(x - 12, y + 5), (x + 12, y + 5), (x + 12, y + 13), (x - 12, y + 13)], fill=C["coal"], outline=C["ink"]); d.line((x + 18, y, x + 18, y + 14), fill=C["gold"], width=2); d.ellipse((x + 15, y + 12, x + 21, y + 19), fill=C["gold"])


@lru_cache(None)
def carro12(p=0, malos=False, vacio=False):
    """Carro de caballos con tres rollos de alambre, hacia la derecha. 190x86."""
    c = capa(196, 92); [pega(c, rollo12(malos, None, 17), 10 + k * 34, 14) for k in range(0 if vacio else 3)]; d = lapiz(c); d.rectangle((8, 54, 126, 66), fill=C["green"], outline=C["ink"]); d.line((126, 60, 150, 58), fill=C["choco"], width=3); s = figura("carret", "sentado").crop((0, 0, 56, 60)); pega(c, s, 98, 4); d = lapiz(c); d.rectangle((104, 48, 130, 56), fill=C["brown"], outline=C["ink"])
    for x in (30, 104): d.ellipse((x - 16, 58, x + 16, 90), fill=C["ink"]); d.ellipse((x - 12, 62, x + 12, 86), outline=C["gold"], width=2); [d.line((x, 74, x + 12 * math.cos(g + p * .4), 74 + 12 * math.sin(g + p * .4)), fill=C["gold"], width=2) for g in (0, 1.57, 3.14, 4.71)]
    pega(c, caballo(p), 122, 34); return c


@lru_cache(None)
def _fabrica12():
    """El taller donde revisan el alambre: ventanales, cinta y techo de hierro."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.rectangle((x + (y // 9 % 2) * 9, y, x + 16 + (y // 9 % 2) * 9, y + 7), fill=C["brown"]) for y in range(0, 140, 9) for x in range(-18, W, 19)]; [(d.rectangle((x, 24, x + 66, 84), fill=C["sky"], outline=C["ink"], width=3), [d.line((q, 26, q, 82), fill=C["ink"], width=2) for q in (x + 22, x + 44)], d.line((x, 54, x + 66, 54), fill=C["ink"], width=2)) for x in (24, 158, 292)]; d.rectangle((0, 0, W, 8), fill=C["coal"]); d.rectangle((0, 158, W, H), fill=C["choco"]); d.rectangle((0, 138, W, 150), fill=C["slate"], outline=C["ink"]); [d.rectangle((x, 150, x + 8, 190), fill=C["coal"], outline=C["ink"]) for x in range(30, W, 90)]; return im


def fabrica12(t):
    im = _fabrica12().copy(); d = lapiz(im); [d.ellipse((x, 139, x + 10, 149), fill=C["grey"], outline=C["ink"]) for x in range(-20 + int(t * 20) % 20, W, 20)]; return im


@lru_cache(None)
def _nave12():
    """Una calle del puerto con un almacén de dos puertas, abiertas en (96-176) y (236-316)."""
    im = degradado([(0, "sky"), (90, "ice"), (140, "cream")]).copy(); pega(im, rascacielos(11, W, 60, "sky", "ice", (16, 50)), 0, 70); d = lapiz(im); d.polygon([(56, 62), (206, 22), (356, 62)], fill=C["wine"], outline=C["ink"]); d.rectangle((62, 60, 350, 176), fill=C["brown"], outline=C["ink"]); [d.line((62, y, 350, y), fill=C["choco"]) for y in range(68, 176, 9)]; [d.rectangle((x, 90, x + 80, 176), fill=C["ink"], outline=C["tan"], width=3) for x in (96, 236)]; texto(im, 206, 70, "ALMACÉN", 8, "cream", centro=True); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["grey"]); d.line((0, 176, W, 176), fill=C["ink"], width=2); r = random.Random(2); [d.rectangle((x, y, x + 6, y + 2), fill=C["slate"]) for x, y in ((r.randrange(W), r.randrange(182, H)) for _ in range(60))]; return im


def nave12(im0=None): return _nave12().copy()


def valla12(im, y=120, col="tan", som="brown"):
    d = lapiz(im); [(d.polygon([(x, H), (x, y + 8), (x + 13, y), (x + 26, y + 8), (x + 26, H)], fill=C[col], outline=C["ink"]), d.line((x + 24, y + 10, x + 24, H), fill=C[som]), d.point((x + 13, y + 24), fill=C["ink"])) for x in range(-6, W, 28)]; d.rectangle((0, y + 30, W, y + 36), fill=C[som], outline=C["ink"])


@lru_cache(None)
def cable12(malos=0.0, r=78, seed=4, extra=False):
    """Corte del cable: 19 mazos de alambres; malos 0-1 pinta de rojo parte de los hilos."""
    c = capa(2 * r + 8, 2 * r + 8); d = lapiz(c); x0 = y0 = r + 4; d.ellipse((4, 4, 2 * r + 4, 2 * r + 4), fill=C["ink"], outline=C["tan"], width=4); rr = random.Random(seed); M_ = [(0, 0)] + [(k, j) for k, n in ((1, 6), (2, 12)) for j in range(n)]; R = r * .4
    for k, j in M_:
        a = j * math.tau / (6 if k == 1 else 12) if k else 0; mx, my = x0 + R * k * .95 * math.cos(a), y0 + R * k * .95 * math.sin(a); q = r * .2; d.ellipse((mx - q, my - q, mx + q, my + q), fill=C["slate"], outline=C["coal"])
        for yy in range(int(-q), int(q) + 1, 4):
            for xx in range(int(-q), int(q) + 1, 4):
                if xx * xx + yy * yy < (q - 2) ** 2: m = rr.random() < malos; d.rectangle((mx + xx - 1, my + yy - 1, mx + xx + 1, my + yy + 1), fill=C["red" if m else "ice"])
    return c


# ============ HOY ============
@lru_cache(None)
def _salon12():
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"]); d.line((0, 160, W, 160), fill=C["ink"], width=2); [d.line((x, 0, x, 158), fill=C["navy"]) for x in range(20, W, 46)]; d.rectangle((168, 24, 352, 134), fill=C["ink"], outline=C["slate"], width=3); d.rectangle((250, 134, 270, 152), fill=C["ink"]); d.rectangle((190, 150, 330, 172), fill=C["cream"], outline=C["ink"]); return im


def salon12(t, dentro=None):
    """Tu salón, con la tele encendida; dentro(im) pinta en 176x102."""
    im = _salon12().copy(); v = Image.new("RGBA", (176, 102), C["sky"]); dentro and dentro(v); im.paste(v.convert("RGB"), (172, 28)); return im


@lru_cache(None)
def piso12(w=84, h=62):
    """Foto preciosa de un piso: ventanal, sofá y planta."""
    c = Image.new("RGBA", (w, h), C["cream"]); d = lapiz(c); d.rectangle((0, h - 14, w, h), fill=C["tan"]); d.rectangle((30, 6, w - 6, h - 20), fill=C["sky"], outline=C["white"], width=2); pega(c, rascacielos(3, w - 40, 24, "blue", "gold", (8, 20)), 32, h - 44); d = lapiz(c); d.line((56, 6, 56, h - 20), fill=C["white"], width=2); d.rounded_rectangle((8, h - 30, 48, h - 8), 5, fill=C["orange"], outline=C["ink"]); d.rectangle((14, h - 24, 42, h - 14), fill=C["peach"]); d.ellipse((62, 4, 80, 22), fill=C["gold"]); d.rectangle((w - 16, h - 22, w - 8, h - 8), fill=C["wine"], outline=C["ink"]); [d.line((w - 12, h - 22, w - 12 + k * 5, h - 38), fill=C["green"], width=3) for k in (-1, 0, 1)]; return c


@lru_cache(None)
def anuncio12(n=5):
    """Móvil con el anuncio de un piso; n líneas a la vista. 122x176."""
    c = capa(124, 178); d = lapiz(c); d.rounded_rectangle((1, 1, 121, 176), 12, fill=C["ink"], outline=C["slate"], width=2); d.rectangle((8, 12, 114, 164), fill=C["white"]); c.alpha_composite(piso12(106, 64), (8, 12)); L = (("CENTRO", "ink"), ("2 DORMITOR.", "ink"), ("MUCHA LUZ", "ink"), ("350 €/MES", "red"), ("DUEÑO FUERA", "slate"))
    for k, (s, q) in enumerate(L[:n]): texto(c, 62, 84 + k * 14, s, 8, q, None, True)
    d = lapiz(c); d.rounded_rectangle((24, 152, 98, 163), 3, fill=C["green"]); return c


@lru_cache(None)
def web12(k=0):
    """Página con lucecitas que cobra de más. 200x140."""
    c = capa(202, 142); d = lapiz(c); d.rectangle((1, 1, 200, 140), fill=C["white"], outline=C["ink"], width=2); d.rectangle((1, 1, 200, 16), fill=C["slate"], outline=C["ink"]); [d.ellipse((6 + 11 * j, 5, 13 + 11 * j, 12), fill=C[q]) for j, q in enumerate(("red", "gold", "mint"))]; d.rectangle((6, 22, 195, 48), fill=C["red" if k else "wine"]); texto(c, 101, 31, "¡¡NOTA SIMPLE YA!!", 8, "gold", None, True); [d.ellipse((x, y, x + 5, y + 5), fill=C["gold" if (x // 10 + k) % 2 else "red"]) for x in range(8, 192, 10) for y in (52, 130)]; texto(c, 101, 66, "SOLO", 8, "ink", None, True); texto(c, 101, 80, "38 €", 24, "red", "gold", True); d = lapiz(c); d.rounded_rectangle((50, 110, 150, 126), 5, fill=C["green" if k else "mint"], outline=C["ink"]); texto(c, 101, 114, "PAGAR", 8, "white", None, True); return c


@lru_cache(None)
def hucha12():
    """Hucha con forma de puente."""
    c = capa(150, 74); s = puente_lado(144, 60, "blush", "red", "wine"); c.alpha_composite(s, (3, 10)); d = lapiz(c); d.rectangle((62, 34, 88, 46), fill=C["blush"], outline=C["ink"]); d.rectangle((67, 38, 83, 41), fill=C["ink"]); return contorno(c)


@lru_cache(None)
def camion_(k=0): return camion()


@lru_cache(None)
def libertad12(h=150):
    """La Estatua de la Libertad, sencilla, con su antorcha. 90 de ancho."""
    c = capa(96, 170); d = lapiz(c); d.polygon([(26, 168), (30, 132), (66, 132), (70, 168)], fill=C["sand"], outline=C["ink"]); d.rectangle((24, 126, 72, 134), fill=C["tan"], outline=C["ink"]); d.polygon([(30, 128), (36, 62), (60, 62), (68, 128)], fill=C["green"], outline=C["ink"]); [d.line((x, 70, x - 2 + (x - 44) // 4, 126), fill=C["pine"]) for x in (40, 46, 54, 60)]; d.polygon([(37, 68), (28, 24), (36, 22), (46, 62)], fill=C["mint"], outline=C["ink"]); d.rectangle((26, 16, 38, 22), fill=C["gold"], outline=C["ink"]); d.polygon([(27, 16), (32, 2), (38, 16)], fill=C["orange"], outline=C["ink"]); d.polygon([(58, 74), (72, 82), (66, 104), (54, 98)], fill=C["mint"], outline=C["ink"]); d.ellipse((40, 40, 58, 64), fill=C["mint"], outline=C["ink"]); [d.line((49, 44, 49 + 15 * math.cos(a), 44 + 15 * math.sin(a)), fill=C["mint"], width=2) for a in np.linspace(-2.9, -.25, 7)]; d.rectangle((39, 40, 59, 44), fill=C["green"], outline=C["ink"]); d.point([(46, 51), (53, 51)], fill=C["ink"]); d.line((47, 57, 52, 57), fill=C["pine"]); c = contorno(c); return c.resize((int(96 * h / 170), h), Image.NEAREST) if h != 170 else c


@lru_cache(None)
def carpeta12():
    c = capa(180, 128); d = lapiz(c); d.polygon([(2, 14), (60, 14), (70, 26), (178, 26), (178, 126), (2, 126)], fill=C["tan"], outline=C["ink"]); d.rectangle((2, 32, 178, 126), fill=C["sand"], outline=C["ink"]); d.rectangle((22, 56, 158, 102), fill=C["cream"], outline=C["ink"]); texto(c, 90, 62, "COMPRADORES", 8, "wine", None, True); texto(c, 90, 75, "DE COSAS", 8, "wine", None, True); texto(c, 90, 88, "RARAS", 8, "wine", None, True); return c


@lru_cache(None)
def pecera12():
    """Un trozo de acuario. 150x96."""
    c = capa(152, 98); d = lapiz(c); d.rectangle((1, 1, 150, 96), fill=C["sky"], outline=C["ink"], width=3); d.rectangle((4, 78, 147, 93), fill=C["sand"]); [d.line((x, 78, x + 4 * ((y // 8) % 2), y), fill=C["green"], width=3) for x in (22, 124) for y in range(36, 78, 8)]; pega(c, pez("orange", "gold", False, False), 40, 16) if False else None; return c


@lru_cache(None)
def gorra12(k=1):
    """La gorra del señor de la barrera. 60x34."""
    c = capa(62, 36); d = lapiz(c); d.polygon([(4, 14), (12, 4), (50, 4), (58, 14), (52, 22), (10, 22)], fill=C["navy"]); d.polygon([(4, 14), (12, 4), (30, 4), (12, 22), (10, 22)], fill=C["blue"]); d.rectangle((10, 20, 52, 27), fill=C["ink"]); d.polygon([(12, 27), (56, 27), (60, 33), (22, 33)], fill=C["ink"]); d.line((24, 30, 54, 30), fill=C["slate"]); d.ellipse((26, 9, 36, 19), fill=C["gold"]); d.ellipse((29, 12, 33, 16), fill=C["navy"]); c = contorno(c); return c if k == 1 else amplia(c, k)


@lru_cache(None)
def escoba12():
    c = capa(24, 120); d = lapiz(c); d.line((12, 2, 12, 84), fill=C["tan"], width=4); d.polygon([(6, 82), (18, 82), (23, 118), (1, 118)], fill=C["gold"], outline=C["ink"]); [d.line((x, 90, x + (x - 12) // 3, 116), fill=C["brown"]) for x in (6, 10, 14, 18)]; d.rectangle((5, 82, 19, 88), fill=C["red"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def baston12():
    c = capa(26, 90); d = lapiz(c); d.arc((2, 2, 20, 20), 170, 360, fill=C["gold"], width=5); d.line((18, 12, 18, 84), fill=C["choco"], width=4); d.rectangle((16, 80, 20, 87), fill=C["gold"]); return contorno(c)


def saludo12(im, x, y, s=1):
    """Mano en la visera para un busto en (x, y); s=-1 la izquierda."""
    d = lapiz(im); X = lambda v: x + 60 + s * v; d.line([(X(50), y + 134), (X(62), y + 92), (X(32), y + 50)], fill=C["ink"], width=17); d.line([(X(50), y + 134), (X(62), y + 92), (X(32), y + 50)], fill=C["navy"], width=13); d.polygon([(X(40), y + 60), (X(26), y + 40), (X(12), y + 36), (X(12), y + 43), (X(28), y + 58)], fill=C["skin"], outline=C["ink"])


@lru_cache(None)
def trozo12(k):
    """Uno de los tres trozos del puente (0, 1, 2), 110x100."""
    s = puente_lado(330, 100, "tan", "cream", "sand"); return s.crop((k * 110, 0, k * 110 + 110, 102))


def lazada12(d, x, y): d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["wine"])


@lru_cache(None)
def fregadero12(): return None


def puerta12(im, k):
    """Hoja de barrotes que se abre en la oficina; k 0-1."""
    d = lapiz(im); d.rectangle((290, 30, 372, 172), fill=C["ink"], outline=C["tan"], width=4); w = int(74 * (1 - k)) + 4; reja8(im, 296, 294 + w, 34, 168); return im


@lru_cache(None)
def ley12(n=0):
    """La ley nueva: cuatro casillas y la cuarta es perpetua."""
    c = capa(222, 128); d = lapiz(c); d.rectangle((1, 1, 220, 126), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((1, 1, 220, 18), fill=C["navy"], outline=C["ink"]); texto(c, 111, 6, "LEY NUEVA", 8, "gold", None, True); texto(c, 111, 28, "CONDENAS", 8, "slate", None, True)
    for k in range(4):
        x = 16 + 49 * k; d = lapiz(c); d.rectangle((x, 42, x + 40, 82), fill=C["white" if k < 3 else "blush"], outline=C["ink"], width=2); texto(c, x + 21, 46, str(k + 1), 8, "slate", None, True)
        if k < n: d = lapiz(c); [d.line((x + 10, y, x + 30, 128 - y + 8), fill=C["red"], width=4) for y in (60, 76)]
    n > 3 and texto(c, 111, 96, "CADENA PERPETUA", 8, "red", None, True); d = lapiz(c); n > 3 or [d.line((20, y, 200 - y % 40, y), fill=C["grey"]) for y in (96, 104, 112)]; return c


@lru_cache(None)
def mapa12():
    """Del East River a Hong Kong: tres chinchetas en un mapa plano."""
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); [d.line((x, y, x + 10, y), fill=C["sky"]) for x, y in ((37 * k % W, 53 * k % H) for k in range(70))]; G = C["green"]
    for P in ([(16, 34), (70, 26), (112, 40), (104, 62), (90, 84), (76, 96), (84, 110), (70, 108), (50, 84), (30, 66)], [(84, 112), (112, 118), (124, 138), (108, 176), (98, 186), (90, 148)], [(168, 40), (196, 28), (214, 40), (206, 62), (180, 66), (166, 56)], [(166, 76), (204, 74), (222, 96), (206, 146), (192, 158), (180, 118), (162, 98)], [(214, 40), (300, 24), (362, 36), (352, 66), (322, 84), (316, 106), (296, 98), (276, 118), (262, 92), (232, 90), (218, 66)], [(316, 142), (350, 138), (360, 160), (330, 168), (314, 158)]): d.polygon(P, fill=G, outline=C["ink"])
    return im


@lru_cache(None)
def calcu12(txt="2 x 52", k=-1):
    """Calculadora de mesa; k marca la tecla pulsada."""
    c = capa(122, 152); d = lapiz(c); d.rounded_rectangle((1, 1, 119, 149), 8, fill=C["slate"], outline=C["ink"], width=2); d.rectangle((10, 12, 110, 42), fill=C["mint"], outline=C["ink"], width=2); texto(c, 104 - ancho(txt, 16), 20, txt, 16, "ink", None); d = lapiz(c)
    for j in range(12): x, y = 12 + (j % 4) * 25, 54 + (j // 4) * 30; d.rounded_rectangle((x, y + (2 if j == k else 0), x + 21, y + 24), 3, fill=C["orange" if j % 4 == 3 else "cream"], outline=C["ink"])
    return c


@lru_cache(None)
def wiki12(q, nombre, w=150, h=130):
    """Una ficha de enciclopedia digital, sin logotipos."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"], outline=C["ink"], width=2); d.rectangle((1, 1, w, 13), fill=C["slate"], outline=C["ink"]); [d.ellipse((5 + 9 * j, 4, 11 + 9 * j, 10), fill=C[v]) for j, v in enumerate(("red", "gold", "mint"))]; texto(c, w // 2 + 1, 20, nombre, 8, "navy", None, True); d = lapiz(c); d.line((8, 32, w - 8, 32), fill=C["grey"]); f = foto8(q, 58, 70, "ice") if not callable(q) else _foto(q, 58, 70, "ice"); d.rectangle((w - 70, 39, w - 9, 112), outline=C["ink"]); c.alpha_composite(f.convert("RGBA"), (w - 68, 41)); [d.line((8, y, 70 - y % 13, y), fill=C["grey"], width=2) for y in range(42, h - 10, 8)]; return c


def _foto(q, w, h, fondo): v = Image.new("RGBA", (w, h), C[fondo]); s = q(); k = w / 116; s = s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST); pega(v, s, (w - s.width) // 2, h - s.height + int(18 * k)); return v


@lru_cache(None)
def libro12(k=1):
    c = capa(116, 142); d = lapiz(c); d.rectangle((6, 4, 112, 138), fill=C["cream"], outline=C["ink"]); d.rectangle((2, 2, 104, 134), fill=C["wine"], outline=C["ink"], width=2); d.rectangle((9, 9, 97, 127), outline=C["gold"], width=2); texto(c, 53, 22, "+500", 16, "gold", None, True); texto(c, 53, 44, "PILLOS", 8, "cream", None, True); texto(c, 53, 56, "CON FOTO", 8, "cream", None, True); s = silueta(retrato("bas1"), "ink"); s = s.resize((60, 70), Image.NEAREST); c.alpha_composite(s.crop((0, 0, 60, 54)), (23, 72)); texto(c, 53, 118, "1895", 8, "gold", None, True) if False else None; return c


@lru_cache(None)
def hemeroteca12():
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); r = random.Random(9)
    for y in (8, 52, 96):
        d.rectangle((0, y + 36, W, y + 42), fill=C["brown"], outline=C["ink"]); x = 4
        while x < W: w = r.randint(20, 34); n = r.randint(3, 6); [d.rectangle((x, y + 35 - 6 * k, x + w, y + 35 - 6 * k + 5), fill=C[r.choice(("cream", "sand", "white"))], outline=C["ink"]) for k in range(n)]; x += w + 5
    d.rectangle((0, 142, W, H), fill=C["brown"]); d.line((0, 142, W, 142), fill=C["ink"], width=2); return im


@lru_cache(None)
def abogados12():
    im = despacho8("abogados").copy(); d = lapiz(im); d.rectangle((120, 0, 264, 150), fill=C["pine"], outline=C["ink"]); [d.line((x, 2, x, 146), fill=C["green"]) for x in range(130, 262, 12)]; d.rectangle((146, 14, 238, 128), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((154, 22, 230, 70), fill=C["sky"], outline=C["ink"], width=2); texto(im, 192, 42, "ABOGADO", 8, "ink", None, True); d = lapiz(im); d.rectangle((154, 80, 230, 120), outline=C["choco"], width=2); d.ellipse((222, 96, 230, 104), fill=C["gold"], outline=C["ink"]); d.rectangle((0, 146, W, 152), fill=C["tan"], outline=C["ink"]); return im


@lru_cache(None)
def corte12(k=0):
    """El puente partido por la mitad; k 0 entero, 1 solo Nueva York, 2 solo el del alcalde."""
    a = puente_lado(330, 118); b = tinte(puente_lado(330, 118, "slate", "grey", "slate"), "ink", .25); c = capa(330, 120); m = 165; c.paste((a if k in (0, 1) else b).crop((0, 0, m, 120)), (0, 0)); c.paste((a if k in (0, 2) else b).crop((m, 0, 330, 120)), (m, 0)); d = lapiz(c); k and [d.line((m, y, m, y + 5), fill=C["red"], width=3) for y in range(0, 116, 10)]; return c


@lru_cache(None)
def tienda12(col="red"):
    c = capa(70, 62); d = lapiz(c); d.rectangle((4, 14, 66, 60), fill=C["cream"], outline=C["ink"]); d.rectangle((4, 4, 66, 14), fill=C[col], outline=C["ink"]); [d.polygon([(x, 14), (x + 10, 14), (x + 8, 24), (x - 2, 24)], fill=C[col if k % 2 else "white"], outline=C["ink"]) for k, x in enumerate(range(4, 64, 10))]; d.rectangle((10, 30, 38, 48), fill=C["sky"], outline=C["ink"]); d.rectangle((44, 30, 60, 60), fill=C["brown"], outline=C["ink"]); return c


@lru_cache(None)
def etiq12(s, col="red", t=8):
    """Etiqueta de precio con cordel, 40+ de ancho."""
    w = ancho(s, t) + 22; h = t + 12; c = capa(w + 2, h + 2); d = lapiz(c); d.polygon([(1, h // 2), (12, 1), (w, 1), (w, h), (12, h)], fill=C["cream"], outline=C["ink"]); d.ellipse((8, h // 2 - 2, 12, h // 2 + 2), fill=C["ink"]); texto(c, 16, 6, s, t, col, None); return c


@lru_cache(None)
def acuario12():
    c = capa(152, 98); d = lapiz(c); d.rectangle((1, 1, 150, 96), fill=C["sky"], outline=C["ink"], width=3); d.rectangle((4, 78, 147, 93), fill=C["sand"]); [d.line([(x + 4 * (y // 8 % 2), y), (x + 4 * ((y // 8 + 1) % 2), y - 8)], fill=C["green"], width=3) for x in (22, 124) for y in range(44, 80, 8)]; pega(c, pez(bigote=False), 44, 14); d = lapiz(c); [d.ellipse((x, y, x + 4, y + 4), outline=C["white"]) for x, y in ((112, 20), (106, 34), (30, 22))]; return c


@lru_cache(None)
def ayunta12(hotel=False):
    im = calle11(0) if False else _seccion_ay().copy()
    if hotel: d = lapiz(im); d.rectangle((58, 96, 232, 122), fill=C["wine"], outline=C["gold"], width=2); texto(im, 145, 102, "HOTEL", 16, "gold", centro=True)
    return im


@lru_cache(None)
def _seccion_ay():
    from boston import calle11
    return calle11(0)


@lru_cache(None)
def garabato12():
    """El dibujo burlón del periódico: un monigote, no una persona."""
    c = capa(92, 96); d = lapiz(c); d.rectangle((0, 0, 91, 95), fill=C["white"]); d.ellipse((26, 14, 66, 58), outline=C["ink"], width=2); [d.point((x, 32), fill=C["ink"]) for x in (39, 40, 52, 53)]; d.line([(4, 36), (16, 50), (46, 44), (76, 50), (88, 36)], fill=C["ink"], width=6); d.line((46, 58, 46, 84), fill=C["ink"], width=2); d.line((46, 66, 22, 54), fill=C["ink"], width=2); d.line((46, 66, 72, 56), fill=C["ink"], width=2); d.line((46, 84, 34, 95), fill=C["ink"], width=2); d.line((46, 84, 58, 95), fill=C["ink"], width=2); texto(c, 76, 8, "JA", 8, "red", None, True); texto(c, 14, 8, "JA", 8, "red", None, True); return c


@lru_cache(None)
def burla12():
    c = capa(152, 152); d = lapiz(c); d.rectangle((1, 1, 150, 150), fill=C["cream"], outline=C["ink"], width=2); texto(c, 76, 8, "HUMOR", 16, "ink", None, True); d.line((8, 28, 143, 28), fill=C["ink"]); d.rectangle((29, 34, 122, 131), outline=C["ink"]); c.alpha_composite(garabato12(), (30, 35)); [d.line((10, y, 142 - y % 9 * 3, y), fill=C["grey"]) for y in (136, 141, 146)]; return c


@lru_cache(None)
def pinzas12():
    c = capa(60, 116); d = lapiz(c); d.polygon([(22, 2), (38, 2), (34, 60), (31, 112), (26, 112)], fill=C["grey"], outline=C["ink"]); d.polygon([(30, 2), (46, 2), (52, 56), (36, 112), (31, 112), (40, 56)], fill=C["ice"], outline=C["ink"]); d.rectangle((22, 1, 46, 12), fill=C["slate"], outline=C["ink"]); return c


# ============ LOS DOS HOMBRES DE LOS CINCO DÓLARES ============
@lru_cache(None)
def dorso12(k=0, paso=0):
    """Los dos hombres, de espaldas y con gorra; k 0-1. 110x150."""
    sa, so, pe, go = (("brown", "choco", "ink", ("slate", "coal")), ("slate", "coal", "choco", ("tan", "brown")))[k]; s = espalda9(sa, so, pe, 0); c = capa(110, 150); c.alpha_composite(s, (0, 16)); d = lapiz(c); d.polygon([(24, 38), (28, 24), (44, 17), (62, 18), (76, 26), (80, 38)], fill=C[go[0]], outline=C["ink"]); d.polygon([(64, 19), (76, 26), (80, 38), (68, 38)], fill=C[go[1]]); d.line((24, 38, 80, 38), fill=C["ink"], width=2); d.ellipse((49, 14, 56, 20), fill=C[go[1]], outline=C["ink"]); return c


@lru_cache(None)
def panuelo12(n=6):
    """Un pañuelo abierto con los ahorros."""
    c = capa(130, 76); d = lapiz(c); d.polygon([(4, 40), (64, 14), (126, 40), (66, 74)], fill=C["red"], outline=C["ink"]); [d.rectangle((x, y, x + 2, y + 2), fill=C["white"]) for x, y in ((18, 40), (36, 32), (60, 22), (88, 32), (108, 40), (90, 52), (64, 64), (38, 52), (46, 60), (80, 60))]; [pega(c, moneda(7), 40 + (k * 17) % 46, 30 + (k * 11) % 18) for k in range(n)]; return c


@lru_cache(None)
def tribunalc12():
    """Tribunal federal en 1902, más sobrio."""
    im = tribunal().copy(); d = lapiz(im); d.rectangle((146, 14, 238, 104), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((152, 20, 232, 98), fill=C["sky"], outline=C["ink"]); [d.line((x, 20, x, 98), fill=C["ink"], width=2) for x in (178, 205)]; d.line((152, 58, 232, 58), fill=C["ink"], width=2); d.rectangle((0, 150, W, 156), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 156, x + 6, H), fill=C["brown"], outline=C["ink"]) for x in range(6, W, 22)]; return im


# ============ EL PAISANO ============
@lru_cache(None)
def bulto12(k=0):
    c = capa(54, 44); d = lapiz(c)
    if k % 2: d.ellipse((4, 12, 50, 42), fill=C["red"], outline=C["ink"]); d.polygon([(20, 14), (27, 2), (34, 14)], fill=C["red"], outline=C["ink"]); [d.rectangle((x, y, x + 2, y + 2), fill=C["white"]) for x, y in ((14, 24), (26, 20), (38, 26), (22, 32), (34, 36))]
    else: d.rectangle((3, 14, 50, 41), fill=C["tan"], outline=C["ink"]); d.rectangle((18, 6, 35, 14), outline=C["ink"], width=3); [d.rectangle((x, 14, x + 4, 41), fill=C["brown"]) for x in (12, 37)]
    return contorno(c)


@lru_cache(None)
def pase12(valor="PASE"): return ticket12(((valor, 16, "navy"), ("ELLIS ISLAND", 8, "ink")), "ice", 124, 54, "sky")


@lru_cache(None)
def cartel12(s, col="green", w=None):
    """Cartel de pie, con palo. t=16."""
    a = ancho(s, 16) + 20; c = capa(a + 4, 92); d = lapiz(c); d.rectangle((a // 2 - 3, 34, a // 2 + 4, 90), fill=C["brown"], outline=C["ink"]); d.rectangle((1, 1, a, 36), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((5, 5, a - 4, 32), outline=C[col]); texto(c, a // 2 + 1, 12, s, 16, col, None, True); return c


@lru_cache(None)
def crios12():
    """Ocho niños y su madre, de la mano. 230x92."""
    c = capa(236, 92); s = G2_(mujer(), 1.1); pega(c, s, 0, 90 - s.height); [pega(c, s, 46 + 22 * k, 90 - s.height) for k in range(8) for s in (G2_(crio(), .72 + .05 * k),)]; return c


def G2_(s, k): return s.resize((max(1, int(s.width * k)), max(1, int(s.height * k))), Image.NEAREST)


# ============ EL BARBERO Y EL ANUNCIO ============
@lru_cache(None)
def crono12(v):
    """Cronómetro de mano marcando v segundos (sobre 60). 110x130."""
    c = capa(112, 134); d = lapiz(c); d.rectangle((50, 2, 62, 16), fill=C["gold"], outline=C["ink"]); d.ellipse((4, 20, 108, 124), fill=C["gold"], outline=C["ink"], width=2); d.ellipse((12, 28, 100, 116), fill=C["white"], outline=C["ink"]); [d.line((56 + 40 * math.sin(a), 72 - 40 * math.cos(a), 56 + 35 * math.sin(a), 72 - 35 * math.cos(a)), fill=C["ink"], width=2) for a in [k * math.tau / 12 for k in range(12)]]; a = v / 60 * math.tau; d.pieslice((22, 38, 90, 106), -90, -90 + max(1, v * 6), fill=C["blush"]); d.line((56, 72, 56 + 34 * math.sin(a), 72 - 34 * math.cos(a)), fill=C["red"], width=3); d.ellipse((52, 68, 60, 76), fill=C["ink"]); return c


@lru_cache(None)
def dibbarrera12(saluda=0, w=172, h=88):
    """El señor de la barrera, dibujado a tinta dentro del anuncio."""
    v = Image.new("RGBA", (W, H), C["cream"]); pega(v, puente_lado(430, 150, "grey", "ice", "slate"), -23, 6); d = lapiz(v); d.rectangle((0, 158, W, H), fill=C["sand"]); d.line((0, 158, W, 158), fill=C["ink"], width=2); s = figura("peaj1", "viva" if saluda % 2 else "senala"); s = G2_(s, 1.7); pega(v, s, 96, 204 - s.height); d = lapiz(v); d.rectangle((206, 118, 220, 204), fill=C["ink"]); pega(v, barrera11(0, 190), 206, 118); fig_ = G2_(figura("granj", "pie", 0, True), 1.6); pega(v, fig_, 300, 204 - fig_.height); v = v.crop((40, 34, W, 210)).resize((w, h), Image.BOX); g = np.array(v.convert("L")).astype(float) / 255; by = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]; L = np.array([C[q][:3] for q in ("ink", "choco", "tan", "cream")]); q = np.clip((g * 3.4 + by - .55).round(), 0, 3).astype(int); return Image.fromarray(L[q].astype(np.uint8)).convert("RGBA")


@lru_cache(None)
def anuncio24(saluda=0):
    """El anuncio de 1924, recreado. 230x176."""
    c = capa(232, 178); d = lapiz(c); d.rectangle((1, 1, 230, 176), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 6, 225, 171), outline=C["ink"]); texto(c, 116, 13, "¿QUIÉN HA COMPRADO HOY", 8, "ink", None, True); texto(c, 116, 26, "EL PUENTE", 16, "wine", None, True); texto(c, 116, 46, "DE BROOKLYN?", 16, "wine", None, True); im = dibbarrera12(saluda); c.alpha_composite(im, (30, 68)); d = lapiz(c); d.rectangle((29, 67, 202, 156), outline=C["ink"]); [d.line((14, y, 218, y), fill=C["grey"]) for y in (161, 166)]; return c


@lru_cache(None)
def guiatel12():
    c = capa(108, 132); d = lapiz(c); d.rectangle((8, 6, 106, 130), fill=C["white"], outline=C["ink"]); [d.line((100, y, 105, y), fill=C["grey"]) for y in range(10, 130, 3)]; d.rectangle((2, 2, 96, 124), fill=C["gold"], outline=C["ink"], width=2); texto(c, 49, 14, "GUÍA DE", 8, "ink", None, True); texto(c, 49, 28, "TELÉFONOS", 8, "ink", None, True); s = silueta(telefono06(), "ink"); pega(c, s, 49 - s.width // 2, 40); return c


@lru_cache(None)
def hueco12(lleno=False):
    """Pieza central con el hueco de una cara. 96x110."""
    c = capa(98, 112); d = lapiz(c); d.rectangle((1, 1, 96, 110), fill=C["cream"], outline=C["ink"], width=2); v = Image.new("RGBA", (84, 98), C["ice"] if lleno else C["cream"]); s = GEO() if lleno else silueta(retrato("geov"), "coal"); s = s.resize((84, 98), Image.NEAREST); v.alpha_composite(s); c.alpha_composite(v, (7, 7)); return c


@lru_cache(None)
def compania12():
    """Redacción del periódico: mesa, rotativa al fondo y lámparas."""
    im = oficina9().copy(); return im


# ============ OBRA, SING SING Y EL TIMO DE HOY ============
@lru_cache(None)
def _obra12():
    im = degradado([(0, "sky"), (90, "ice"), (150, "cream")]).copy(); pega(im, rascacielos(21, W, 40, "sky", "ice", (8, 24)), 0, 114); d = lapiz(im); d.rectangle((0, 152, W, H), fill=C["blue"])
    for x in (92, 292):
        d.rectangle((x - 13, 34, x + 13, 176), fill=C["brown"], outline=C["ink"]); d.rectangle((x - 16, 30, x + 16, 38), fill=C["tan"], outline=C["ink"]); [d.polygon([(a, 118), (a, 74), (a + 4, 64), (a + 8, 74), (a + 8, 118)], fill=C["sky"], outline=C["ink"]) for a in (x - 10, x + 2)]; [(d.line((x - 20, y, x + 20, y), fill=C["tan"], width=2)) for y in (58, 126, 150)]; [d.line((x + s * 18, 50, x + s * 18, 176), fill=C["tan"], width=2) for s in (-1, 1)]
    return im


def obra12(t, k):
    """Los cables tejiéndose entre las dos torres; k 0-1."""
    im = _obra12().copy(); d = lapiz(im); n = 7
    for j in range(n):
        q = cl(k * n - j)
        if q > 0: P = [(x, 36 + j * 3 + (62 + j) * (1 - ((x - 192) / 100) ** 2)) for x in range(92, 92 + int(200 * q) + 1, 4)]; len(P) > 1 and d.line(P, fill=C["slate"] if j % 2 else C["ink"], width=2); Z = [(x, 36 + j * 3 + 74 * (1 - x / 92)) for x in range(92, int(92 - 92 * q) - 1, -4)]; len(Z) > 1 and d.line(Z, fill=C["ink"], width=2); [d.line([(384 - a, b) for a, b in Z], fill=C["ink"], width=2)] if len(Z) > 1 else None
    q = (t * .6) % 1; x = 92 + 200 * q; y = 40 + 62 * (1 - ((x - 192) / 100) ** 2); d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=C["gold"], outline=C["ink"]); return im


@lru_cache(None)
def cert12():
    c = capa(112, 66); d = lapiz(c); d.rectangle((1, 1, 110, 64), fill=C["white"], outline=C["ink"], width=2); d.rectangle((5, 5, 106, 60), outline=C["green"]); texto(c, 56, 11, "CERTIFICADO", 8, "green", None, True); texto(c, 44, 27, "APTO", 16, "ink", None, True); d.ellipse((86, 38, 102, 54), fill=C["red"], outline=C["wine"]); d.line((12, 54, 70, 54), fill=C["grey"]); return c


@lru_cache(None)
def despachor12():
    """El cuarto de Roebling, con ventana al puente."""
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["navy"]) for x in range(8, W, 18)]; d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["ink"], width=2); _ventana(im, 214, 14, 150, 118, _obra12().crop((40, 10, 384, 200)).resize((142, 110), Image.BOX).convert("RGBA"), "tan"); return im


@lru_cache(None)
def barras12(n, total=6):
    """Barra de resistencia de videojuego con n de 6 bloques."""
    c = capa(212, 40); d = lapiz(c); d.rectangle((1, 1, 210, 38), fill=C["ink"], outline=C["gold"], width=2); [d.rectangle((8 + 33 * k, 8, 36 + 33 * k, 31), fill=C["mint" if k < n else "slate"], outline=C["green" if k < n else "coal"], width=2) for k in range(total)]; return c


@lru_cache(None)
def letra12():
    c = capa(152, 84); d = lapiz(c); d.rectangle((1, 1, 150, 82), fill=C["cream"], outline=C["ink"], width=2); texto(c, 76, 10, "LETRA DE PAGO", 8, "navy", None, True); texto(c, 76, 28, "10.000 $", 16, "ink", None, True) if False else [d.line((12, y, 138 - y % 11, y), fill=C["grey"]) for y in (28, 36, 44)]; d = lapiz(c); d.line([(14, 70), (24, 62), (34, 72), (48, 62), (60, 70)], fill=C["navy"], width=2); d.ellipse((116, 54, 138, 76), fill=C["red"], outline=C["wine"]); return c


@lru_cache(None)
def notas12():
    """La nota simple, inventada."""
    c = capa(122, 146); d = lapiz(c); d.rectangle((1, 1, 120, 144), fill=C["white"], outline=C["ink"], width=2); d.rectangle((1, 1, 120, 16), fill=C["blue"], outline=C["ink"]); texto(c, 61, 5, "NOTA SIMPLE", 8, "white", None, True); pega(c, G2_(casita11(), .62), 32, 24); texto(c, 61, 68, "DUEÑO:", 8, "slate", None, True); texto(c, 61, 82, "ANA RUIZ", 8, "ink", None, True); d = lapiz(c); [d.line((12, y, 108 - y % 13, y), fill=C["grey"]) for y in (102, 110, 118, 126)]; return c


@lru_cache(None)
def registro12():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); [d.line((x, 0, x, 146), fill=C["white"]) for x in range(0, W, 24)]; d.rectangle((120, 30, 300, 146), fill=C["navy"], outline=C["ink"], width=2); d.rectangle((104, 6, 316, 30), fill=C["blue"], outline=C["ink"], width=2); texto(im, 210, 14, "REGISTRO DE LA PROPIEDAD", 8, "white", None, True); return im


@lru_cache(None)
def librohaw12(k=0):
    """Un libro sobre el puente; k 0 abierto, 1 cerrado."""
    if k: c = capa(122, 146); d = lapiz(c); d.rectangle((8, 6, 118, 142), fill=C["cream"], outline=C["ink"]); d.rectangle((2, 2, 110, 136), fill=C["blue"], outline=C["ink"], width=2); d.rectangle((9, 9, 103, 129), outline=C["gold"], width=2); texto(c, 56, 20, "EL PUENTE", 8, "gold", None, True); texto(c, 56, 34, "DE BROOKLYN", 8, "gold", None, True); pega(c, puente_lado(88, 40, "tan", "cream", "sand"), 12, 62); return c
    c = capa(236, 134); d = lapiz(c); d.rectangle((2, 6, 232, 130), fill=C["blue"], outline=C["ink"], width=2); d.rectangle((10, 2, 116, 122), fill=C["cream"], outline=C["ink"]); d.rectangle((118, 2, 224, 122), fill=C["cream"], outline=C["ink"]); pega(c, puente_lado(92, 44), 18, 20); [d.line((18, y, 106 - y % 11, y), fill=C["grey"]) for y in range(74, 116, 7)]; [d.line((126, y, 216 - y % 17, y), fill=C["grey"]) for y in range(14, 116, 7)]; return c


@lru_cache(None)
def testamento12():
    c = capa(172, 124); d = lapiz(c); d.rectangle((8, 2, 162, 120), fill=C["sand"], outline=C["ink"], width=2); [(d.rounded_rectangle((2, y, 168, y + 11), 5, fill=C["tan"], outline=C["ink"])) for y in (1, 111)]; texto(c, 85, 22, "HERENCIA", 16, "wine", None, True); texto(c, 85, 46, "SIR FRANCIS", 8, "ink", None, True); texto(c, 85, 58, "DRAKE", 8, "ink", None, True); d = lapiz(c); [d.line((22, y, 148 - y % 14, y), fill=C["tan"]) for y in (74, 81)]; d.ellipse((72, 86, 98, 108), fill=C["red"], outline=C["wine"]); return c
