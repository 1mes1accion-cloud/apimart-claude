"""Londres, Lisboa y Oporto en los años veinte: gente, billetes, imprenta, baúles y tribunales (se apoya en holanda.py)."""
from holanda import *
from holanda import _gris

GENTE.update({
    "reis": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("sand", "tan", "cream"), sombrero=None, corbata="wine"),
    "reisviaje": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("sand", "tan", "cream"), sombrero="fieltro", gorra="cream", gorra2="sand", gorra3="white", corbata="wine"),
    "reismono": dict(pelo="ink", pelo2="slate", traje="obrero", saco=("blue", "navy", "sky"), sombrero=None),
    "marang": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("coal", "ink", "slate"), sombrero="chistera", bigote=1, perilla=1, corbata="gold"),
    "waterlow": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("brown", "choco", "tan"), sombrero="calvo", bigote=1, patillas=1, gafas=1, corbata="green"),
    "bandeira": dict(tupe=1, pelo="ink", pelo2="slate", traje="caballero", saco=("green", "pine", "mint"), sombrero=None, bigote=1, corbata="gold"),
    "hennies": dict(pelo="sand", pelo2="gold", traje="caballero", saco=("slate", "coal", "grey"), sombrero="bombin", gafas=1, corbata="red"),
    "romer": dict(pelo="orange", pelo2="gold", traje="caballero", saco=("sky", "blue", "ice"), sombrero="canotier", corbata="red"),
    "goberna": dict(tupe=1, pelo="ice", pelo2="white", traje="caballero", saco=("wine", "choco", "mag"), sombrero=None, barba=1, bigote=1, gafas=1, corbata="cream"),
    "inspector": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("tan", "brown", "sand"), sombrero="fieltro", gorra="brown", gorra2="choco", gorra3="tan", bigote=1, corbata="navy"),
    "notario": dict(tupe=1, pelo="choco", pelo2="brown", traje="caballero", saco=("coal", "ink", "slate"), sombrero=None, gafas=1, barba=1, corbata="white"),
    "consula": dict(pelo="orange", pelo2="gold", traje="caballero", saco=("blue", "navy", "sky"), sombrero="bombin", bigote=1, corbata="red"),
    "consulb": dict(pelo="sand", pelo2="gold", traje="caballero", saco=("slate", "coal", "grey"), sombrero=None, gafas=1, perilla=1, corbata="gold"),
    "consulc": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("mag", "dusk", "blush"), sombrero="chistera", barba=1, corbata="wine"),
    "empleado": dict(pelo="brown", pelo2="tan", traje="caballero", saco=("navy", "ink", "blue"), sombrero=None, gafas=1, corbata="mint"),
    "revisor": dict(pelo="brown", pelo2="tan", traje="militar", saco=("navy", "ink", "blue"), sombrero="plato", banda="red", bigote=1),
    "policia5": dict(pelo="ink", pelo2="slate", traje="militar", saco=("slate", "coal", "grey"), sombrero="plato", banda="gold", bigote=1),
    "vasco": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("wine", "choco", "mag"), sombrero="boina", gorra="wine", barba=1, bigote=1, corbata="gold"),
})
for _k in range(9):       # los nueve jueces, con peluca
    GENTE[f"jz{_k}"] = dict(pelo="white", pelo2="ice", traje="toga", saco=("coal", "ink", "slate"), sombrero=None, **[{}, dict(gafas=1), dict(bigote=1), dict(patillas=1), dict(gafas=1, bigote=1), dict(perilla=1), {}, dict(gafas=1), dict(bigote=1)][_k])
    GENTE[f"lor{_k}"] = {**GENTE[f"jz{_k}"], "saco": ("red", "wine", "blush")}
FIGURAS.update({
    "reis": ("sand", "cream", "tan", "ink", None, None), "reisviaje": ("sand", "cream", "tan", "ink", "fieltro", "cream"), "reismono": ("blue", "sky", "navy", "ink", None, None), "marang": ("coal", "slate", "slate", "grey", "chistera", "slate"),
    "waterlow": ("brown", "tan", "choco", "grey", None, None), "waterviaje": ("brown", "tan", "choco", "grey", "bombin", "choco"), "bandeira": ("green", "mint", "pine", "ink", None, None), "hennies": ("slate", "grey", "coal", "sand", "bombin", "choco"),
    "goberna": ("wine", "mag", "coal", "ice", None, None), "inspector": ("tan", "sand", "brown", "choco", "fieltro", "brown"), "empleado": ("navy", "blue", "coal", "brown", None, None), "policia5": ("slate", "grey", "coal", "ink", "plato", "slate"),
    "revisor": ("navy", "blue", "ink", "brown", "plato", "navy"), "ing1": ("brown", "tan", "coal", "sand", "bombin", "choco"), "ing2": ("slate", "grey", "coal", "orange", "bombin", "ink"),
})
EUROPA.update(londres=(148, 66), lisboa=(65, 184), oporto=(68, 162))


# ============ BILLETES ============
@lru_cache(None)
def vasco(w=42, h=48):
    """Retrato en dos tintas para el billete."""
    s = retrato("vasco", 0, False, 1).resize((60, 70), Image.NEAREST).crop((6, 0, 54, 56)); s = s.resize((w, h), Image.NEAREST); a = np.array(s); g = np.array(s.convert("L")).astype(int); m = a[..., 3] > 0; o = np.zeros_like(a)
    for lo, k in ((-1, "wine"), (70, "brown"), (120, "orange"), (175, "peach"), (215, "cream")): o[m & (g > lo)] = C[k]
    return Image.fromarray(o)


@lru_cache(300)
def nota(num="1-B 04512", firma=None, k=1, tono="peach", mal=False):
    """Billete inventado de 500 escudos, 150x78. firma: nombre legible en vez de garabato; mal: copia de otro falsificador."""
    c = capa(152, 80); d = lapiz(c); luz_ = {"peach": "cream", "blush": "peach", "mint": "cream"}.get(tono, "cream"); d.rectangle((1, 1, 150, 78), fill=C[tono]); d.rectangle((4, 4, 147, 75), outline=C["wine"]); d.rectangle((6, 6, 145, 73), outline=C["orange"])
    for q in range(4): d.line([(x, 40 + 14 * math.sin(x * .12 + q * 1.57)) for x in range(8, 145, 2)], fill=C["orange" if tono != "blush" else "wine"] if q % 2 else C[luz_])
    d.ellipse((8, 9, 54, 71), fill=C[luz_], outline=C["wine"], width=2)
    if mal: d.ellipse((18, 18, 44, 54), fill=C["skin"], outline=C["ink"]); d.ellipse((22, 28, 29, 36), fill=C["white"], outline=C["ink"]); d.ellipse((33, 26, 42, 36), fill=C["white"], outline=C["ink"]); d.point([(26, 33), (27, 33), (36, 30), (37, 30)], fill=C["ink"]); d.line([(24, 46), (30, 43), (39, 48)], fill=C["wine"], width=2); d.polygon([(16, 22), (24, 11), (42, 13), (47, 23)], fill=C["blue"], outline=C["ink"])
    else: pega(c, vasco(), 10, 18)
    d = lapiz(c); d.rectangle((58, 9, 143, 18), fill=C["wine"]); texto(c, 101, 10, "PORTUGAL", 8, "cream", None, True); texto(c, 101, 22 + mal, "500" if not mal else "50O", 24, "wine", "cream", True); texto(c, 101, 47, "ESCUDOS" if not mal else "ESCUDO", 8, "wine", None, True)
    if firma: d.rectangle((56, 57, 145, 72), fill=C[luz_]); texto(c, 101, 61, firma, 8, "navy", None, True) if ancho(firma) < 92 else None
    else: d.line([(108, 66), (114, 58), (117, 68), (122, 60), (126, 67), (133, 59), (136, 66), (142, 63)], fill=C["navy"]); texto(c, 58, 61, num[:6], 8, "red", None) if len(num) <= 6 else None
    if not firma and len(num) > 6: d.rectangle((57, 58, 145, 71), fill=C[luz_]); texto(c, 101, 61, num, 8, "red", None, True)
    c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def notita(tono="peach", w=34, h=19):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C[tono]); d.rectangle((3, 3, w - 2, h - 2), outline=C["wine"]); d.ellipse((5, 4, 14, h - 3), fill=C["wine"]); d.ellipse((7, 6, 12, 11), fill=C["cream"]); d.line((18, 7, w - 5, 7), fill=C["wine"]); d.line((18, 11, w - 8, 11), fill=C["orange"]); return contorno(c)


@lru_cache(None)
def fajoe(n=3, w=36):
    """Fajo de billetes portugueses."""
    c = capa(w + 2, 10 + 4 * n); d = lapiz(c); h = 8 + 4 * n; d.rectangle((1, 1, w, h), fill=C["peach"]); d.rectangle((1, 1, w, 8), fill=C["cream"]); d.rectangle((4, 3, w - 3, 6), outline=C["wine"]); [d.line((1, y, w, y), fill=C["orange"]) for y in range(11, h, 2)]; m = w // 2; d.rectangle((m - 3, 1, m + 3, h), fill=C["blue"]); d.rectangle((m - 3, 9, m + 3, h), fill=C["navy"]); return contorno(c)


def montana(im, x, y, filas, paso=33):
    """Pirámide de fajos con la base centrada en (x, y)."""
    s = fajoe(2)
    for f in range(filas): m = filas - f; [pega(im, s, x - m * paso // 2 + k * paso, y - 18 - f * 15) for k in range(m)]


@lru_cache(None)
def hoja_letras(ls, w=140, h=150, titulo="CONTRATO", col="wine", t=16):
    """Folio mecanografiado: ls son renglones (texto, color) o None para una raya."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.line((w, 1, w, h), fill=C["sand"]); d.line((1, h, w, h), fill=C["sand"]); texto(c, w // 2 + 1, 10, titulo, t, col, None, True); d.line((10, 14 + t, w - 9, 14 + t), fill=C["tan"]); r = random.Random(len(ls) + w)
    for k, l in enumerate(ls):
        y = 24 + t + k * 12
        if l is None: d.line((12, y + 3, w - 14 - r.randint(0, 26), y + 3), fill=C["grey"]); d.line((12, y + 7, w - 14 - r.randint(0, 26), y + 7), fill=C["grey"])
        else: l, q = l if isinstance(l, tuple) else (l, "ink"); texto(c, 12, y, l, 8, q, None)
    return contorno(c)


@lru_cache(None)
def sellito(k):
    """Sellos de consulado inventados, 34x34."""
    c = capa(36, 36); d = lapiz(c); col = ("red", "blue", "green", "mag")[k % 4]
    if k % 2: d.rectangle((2, 5, 33, 30), outline=C[col], width=2); d.line((7, 17, 28, 17), fill=C[col], width=2); d.line((9, 12, 26, 12), fill=C[col]); d.line((9, 23, 26, 23), fill=C[col])
    else: d.ellipse((2, 2, 33, 33), outline=C[col], width=2); d.ellipse((8, 8, 27, 27), outline=C[col]); d.polygon([(17, 10), (20, 16), (26, 16), (21, 20), (23, 26), (17, 22), (12, 26), (14, 20), (9, 16), (15, 16)], fill=C[col])
    return gira(c, (12, -8, 5, -14)[k % 4])


@lru_cache(None)
def lacre(r=16):
    c = capa(2 * r + 6, 2 * r + 6); d = lapiz(c); o = r + 2; [d.ellipse((o + r * .75 * math.cos(a) - r * .4, o + r * .75 * math.sin(a) - r * .4, o + r * .75 * math.cos(a) + r * .4, o + r * .75 * math.sin(a) + r * .4), fill=C["red"]) for a in np.arange(0, 6.28, .7)]; d.ellipse((o - r * .8, o - r * .8, o + r * .8, o + r * .8), fill=C["red"]); d.ellipse((o - r * .55, o - r * .55, o + r * .55, o + r * .55), outline=C["wine"], width=2); d.line((o - r * .2, o - r * .25, o - r * .2, o + r * .3), fill=C["wine"], width=2); d.line((o + r * .2, o - r * .25, o + r * .2, o + r * .3), fill=C["wine"], width=2); d.arc((o - r * .8, o - r * .8, o + r * .8, o + r * .8), 190, 270, fill=C["blush"], width=2); return contorno(c)


# ============ LONDRES Y LA IMPRENTA ============
def niebla(im, t, col="grey", f=.42, y0=60):
    """Bancos de niebla tramados que se mueven."""
    a = np.array(im); hh, ww = a.shape[:2]; yy, xx = np.mgrid[:hh, :ww]; n = .5 + .25 * np.sin(xx * .021 + t * .5 + yy * .05) + .25 * np.sin(xx * .043 - t * .33 - yy * .09); n = n * f * np.clip((yy - y0) / 60, 0, 1); b = BAYER[yy % 4, xx % 4]; a[n > b] = C[col]; return Image.fromarray(a)


@lru_cache(None)
def _calle_w():
    im = degradado([(0, "ink"), (60, "navy"), (140, "dusk"), (190, "slate")]).copy(); pega(im, sanpablo("navy", "dusk", 130), 8, 40); pega(im, tejados(31, 460, 100, 0, "navy", "ink", "gold", alt=(24, 52)), -30, 82); d = lapiz(im)
    d.rectangle((132, 0, 372, 184), fill=C["wine"], outline=C["ink"], width=2)
    for f, y in enumerate(range(4, 184, 8)): d.line((134, y, 370, y), fill=C["choco"]); [d.line((x, y, x, y + 8), fill=C["choco"]) for x in range(134 + (f % 2) * 9, 370, 18)]
    d.rectangle((126, 34, 378, 58), fill=C["ink"], outline=C["gold"], width=2); texto(im, 253, 42, "WATERLOW E HIJOS", 16 if ancho("WATERLOW E HIJOS", 16) < 244 else 8, "gold", None, True)
    for x in (146, 210): d.rectangle((x, 4, x + 40, 28), fill=C["ink"]); d.rectangle((x + 3, 6, x + 37, 28), fill=C["gold" if x == 210 else "navy"]); d.line((x + 20, 6, x + 20, 28), fill=C["ink"], width=2)
    d.rectangle((144, 72, 276, 160), fill=C["choco"], outline=C["ink"], width=2); d.rectangle((150, 78, 270, 154), fill=C["gold"]); d.rectangle((150, 120, 270, 154), fill=C["orange"]); d.rectangle((292, 66, 356, 184), fill=C["choco"], outline=C["ink"], width=2); d.rectangle((298, 72, 350, 184), fill=C["pine"]); d.rectangle((306, 80, 342, 122), fill=C["gold"]); d.line((324, 80, 324, 122), fill=C["pine"], width=2); d.rectangle((306, 132, 342, 172), outline=C["ink"], width=2); d.ellipse((300, 126, 306, 132), fill=C["gold"]); d.rectangle((288, 184, 360, 190), fill=C["grey"], outline=C["ink"])
    d.rectangle((0, 186, W, H), fill=C["coal"]); d.line((0, 186, W, 186), fill=C["slate"]); [d.line((x, 188, x - 16, H), fill=C["ink"]) for x in range(0, W + 30, 30)]; return im


def calle_w(t, abierta=False):
    """La imprenta de noche, con niebla; en el escaparate se ve trabajar la prensa."""
    im = _calle_w().copy(); p = prensa(int(t * 8) % 8); im.paste(luz(im, 0, 0, 999).crop((150, 78, 271, 155)), (150, 78)); v = Image.new("RGBA", (121, 77), C["gold"]); dv = lapiz(v); dv.rectangle((0, 44, 121, 77), fill=C["orange"]); pega(v, silueta(p, "choco"), 4, 4); im.paste(v, (150, 78)); d = lapiz(im); [d.line((x, 78, x, 154), fill=C["choco"], width=2) for x in (190, 230)]
    if abierta: d.rectangle((298, 72, 350, 184), fill=C["gold"]); d.polygon([(298, 72), (310, 80), (310, 190), (298, 184)], fill=C["pine"], outline=C["ink"])
    pega(im, farola(True), 92, 76); im = luz(im, 200, 116, 210, "ink", 90); return niebla(im, t, "slate", .5, 90)


@lru_cache(None)
def prensa(p=0):
    """Prensa rotativa de 112x72; p 0-7 gira los rodillos."""
    c = capa(114, 74); d = lapiz(c); d.rectangle((8, 48, 104, 72), fill=C["slate"]); d.rectangle((8, 48, 104, 51), fill=C["grey"]); d.rectangle((14, 14, 22, 50), fill=C["coal"]); d.rectangle((90, 14, 98, 50), fill=C["coal"])
    for x, y, r in ((40, 30, 17), (72, 30, 17), (56, 10, 8)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=C["grey"], outline=C["ink"]); d.ellipse((x - r + 4, y - r + 4, x + r - 4, y + r - 4), outline=C["slate"], width=2); s = 1 if x == 40 else -1
        for q in range(4): a = q * math.pi / 2 + s * p * math.pi / 16; d.line((x + 4 * math.cos(a), y + 4 * math.sin(a), x + (r - 2) * math.cos(a), y + (r - 2) * math.sin(a)), fill=C["coal"], width=2)
    d.rectangle((0, 44, 113, 48), fill=C["tan"], outline=C["ink"]); [d.rectangle((k * 38 - 30 + p * 38 // 8, 38, k * 38 - 6 + p * 38 // 8, 44), fill=C["peach"], outline=C["wine"]) for k in range(4)]; d.ellipse((20, 56, 34, 70), fill=C["gold"], outline=C["ink"]); [d.line((27, 63, 27 + 6 * math.cos(p * .4 + a), 63 + 6 * math.sin(p * .4 + a)), fill=C["ink"]) for a in (0, 2.1, 4.2)]; [d.ellipse((x, 56, x + 6, 62), fill=C[k]) for x, k in ((60, "red"), (72, "mint"), (84, "gold"))]; return contorno(c)


@lru_cache(None)
def _taller():
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im)
    for f, y in enumerate(range(0, 150, 9)): d.line((0, y, W, y), fill=C["choco"]); [d.line((x, y, x, y + 9), fill=C["choco"]) for x in range((f % 2) * 11, W, 22)]
    for x in (18, 116, 214, 312): d.pieslice((x, 10, x + 54, 50), 180, 360, fill=C["sky"], outline=C["ink"]); d.rectangle((x, 30, x + 54, 84), fill=C["sky"], outline=C["ink"]); d.line((x + 27, 12, x + 27, 84), fill=C["ink"], width=2); d.line((x, 48, x + 54, 48), fill=C["ink"], width=2); d.rectangle((x + 2, 60, x + 25, 83), fill=C["ice"])
    d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["tan"]); [d.line((192 + (x - 192) * .7, 151, x, H), fill=C["ink"]) for x in range(-80, 480, 32)]; return im


def taller5(t, n=3, k=None):
    """El taller de Waterlow, con n prensas en marcha."""
    im = _taller().copy(); d = lapiz(im); d.rectangle((0, 90, W, 94), fill=C["coal"]); [d.line((x + (t * 40) % 24, 90, x + 10 + (t * 40) % 24, 90), fill=C["grey"]) for x in range(-24, W, 24)]
    for j in range(n): x = (192 - 57) if n == 1 else 8 + j * 124; pega(im, prensa(int(t * 9 + j * 3) % 8), x, 88 + (int(t * 9 + j) % 2)); [d.line((x + 40, 94, x + 40, 108), fill=C["coal"], width=2)]
    return im


@lru_cache(None)
def despacho_w():
    """El despacho de sir William: papel verde, billetes enmarcados y una mesa larga delante."""
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); [d.line((x, 0, x, 170), fill=C["green"]) for x in range(6, W, 14)]; d.rectangle((0, 0, W, 6), fill=C["gold"]); d.rectangle((0, 7, W, 9), fill=C["tan"])
    for x, y, k in ((18, 24, "mint"), (152, 18, "blush"), (292, 24, "sky"), (152, 66, "gold")): s = notita(k, 60, 32); pega(im, marcodo(s, 5), x, y)
    d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["brown"]); d.rectangle((0, 172, W, 178), fill=C["tan"], outline=C["ink"]); return im


def mesa_w(im):
    """Vuelve a dibujar la mesa por delante de la gente."""
    d = lapiz(im); d.rectangle((-1, 178, W, H), fill=C["brown"]); d.rectangle((-1, 172, W, 179), fill=C["tan"], outline=C["ink"]); d.line((0, 174, W, 174), fill=C["sand"]); return im


def buzon():
    c = capa(66, 122); d = lapiz(c); d.pieslice((4, 1, 61, 34), 180, 360, fill=C["red"]); d.rectangle((2, 16, 63, 24), fill=C["red"]); d.rectangle((2, 22, 63, 24), fill=C["wine"]); d.rectangle((7, 24, 58, 112), fill=C["red"]); d.rectangle((48, 24, 58, 112), fill=C["wine"]); d.line((11, 26, 11, 110), fill=C["blush"], width=2); d.rectangle((3, 112, 62, 120), fill=C["ink"]); d.rectangle((16, 34, 49, 40), fill=C["ink"]); d.rectangle((19, 50, 46, 72), fill=C["cream"]); [d.line((22, y, 43, y), fill=C["grey"]) for y in (55, 60, 65)]; d.rectangle((18, 80, 47, 106), outline=C["wine"], width=2); d.ellipse((40, 90, 44, 94), fill=C["gold"]); return contorno(c)


@lru_cache(None)
def carta5(a="AL GOBERNADOR", w=132, h=74, abierta=False):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.line([(1, 1), (w // 2, h // 2 + 2), (w, 1)], fill=C["sand"]) if abierta else None; d.rectangle((w - 26, 7, w - 8, 29), fill=C["wine"], outline=C["ink"]); d.ellipse((w - 21, 11, w - 13, 20), fill=C["peach"]); [d.arc((w - 48, 8 + k * 5, w - 18, 20 + k * 5), 200, 320, fill=C["slate"]) for k in range(3)]; texto(c, 10, h // 2 + 2, a, 8, "navy", None); d.line((10, h // 2 + 16, 74, h // 2 + 16), fill=C["grey"]); d.line((10, h // 2 + 22, 58, h // 2 + 22), fill=C["grey"]); return contorno(c)


@lru_cache(None)
def telegrama5(ls, de="LISBOA", w=230, h=112, t=8):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["sand"]); d.rectangle((4, 4, w - 3, h - 3), outline=C["tan"]); d.rectangle((1, 1, w, 18), fill=C["blue"]); texto(c, w // 2 + 1, 6, "TELEGRAMA", 8, "white", None, True); texto(c, 10, 24, "DE: " + de, 8, "slate", None); d.line((8, 35, w - 8, 35), fill=C["tan"])
    for k, l in enumerate(ls): d.rectangle((10, 41 + k * 16, w - 10, 53 + k * 16), fill=C["cream"]); texto(c, 14, 44 + k * 16, l, t, "ink", None)
    return contorno(c)


# ============ PORTUGAL ============
@lru_cache(None)
def _lisboa(tipo):
    N = tipo == "noche"; im = capa(760, H); al = {"dia": ("sand", "tan"), "ocaso": ("wine", "choco"), "noche": ("navy", "ink"), "gris": ("grey", "slate")}[tipo]; d = lapiz(im); d.polygon([(60, 180), (130, 70), (190, 52), (330, 50), (400, 84), (520, 180)], fill=C[al[0]])
    d.rectangle((186, 34, 320, 58), fill=C[al[1]]); [d.rectangle((x, 28, x + 5, 36), fill=C[al[1]]) for x in range(186, 320, 11)]; [(d.rectangle((x, 18, x + 20, 58), fill=C[al[1]]), [d.rectangle((x + q, 12, x + q + 4, 20), fill=C[al[1]]) for q in (0, 8, 16)]) for x in (178, 246, 310)]
    pega(im, casas(23, 420, 80, tipo, (34, 50)), 90, 66); pega(im, casas(31, 760, 100, tipo, (56, 78)), 0, 84); d = lapiz(im); a, b, e = dict(dia=("grey", "slate", "white"), ocaso=("brown", "choco", "tan"), noche=("coal", "ink", "slate"), gris=("slate", "coal", "grey"))[tipo]; d.rectangle((0, 182, 760, H), fill=C[a]); d.line((0, 182, 760, 182), fill=C[e])
    for f, y in enumerate((186, 191, 197, 205)): d.line([(x, y + 3 * math.sin(x * .09 + f)) for x in range(0, 760, 3)], fill=C[b], width=2)
    return im


def lisboa(t, tipo="dia", cam=0, tranv=True):
    im = {"dia": cielo_dia, "gris": _gris}.get(tipo, lambda: cielo(tipo))().copy(); [pega(im, nube(k + 5, 100, dict(dia="white", ocaso="orange", noche="navy", gris="grey")[tipo]), (k * 150 + t * 5) % (W + 120) - 110, 8 + k * 13) for k in range(3)]; pega(im, _lisboa(tipo), -cam, 0)
    if tranv: pega(im, tranvia(int(t * 8) % 2), W + 30 - (t * 46) % (W + 190), 136)
    return im


@lru_cache(None)
def tranvia(p=0):
    c = capa(116, 60); d = lapiz(c); d.rectangle((52, 1, 54, 8), fill=C["ink"]); d.line((46, 1, 60, 1), fill=C["ink"]); d.rounded_rectangle((8, 7, 106, 14), 3, fill=C["cream"]); d.rectangle((5, 14, 110, 48 ), fill=C["gold"]); d.rectangle((5, 34, 110, 37), fill=C["white"]); d.rectangle((5, 38, 110, 48), fill=C["orange"])
    for x in range(12, 100, 16): d.rectangle((x, 17, x + 11, 31), fill=C["ice"], outline=C["brown"])
    d.rectangle((3, 48, 112, 51), fill=C["ink"]); [d.ellipse((x - 6, 47, x + 6, 58), fill=C["slate"], outline=C["ink"]) for x in (28, 88)]; [d.line((x - 4 + p * 4, 48 + p * 5, x + 4 - p * 4, 57 - p * 5), fill=C["grey"]) for x in (28, 88)]; d.ellipse((104, 38, 111, 45), fill=C["cream"]); return contorno(c)


@lru_cache(None)
def _oporto(tipo):
    im = capa(W, H); pega(im, casas(12, 200, 120, tipo, (44, 96)), -30, 32); pega(im, casas(17, 170, 120, tipo, (50, 100)), 256, 32); d = lapiz(im); o = "ink" if tipo != "dia" else "slate"; m = 192
    d.rectangle((0, 48, W, 54), fill=C[o]); d.line((0, 48, W, 48), fill=C["grey"]); P = [(x, 58 + 92 * ((x - m) / 128) ** 2) for x in range(64, 321, 4)]; d.line(P, fill=C[o], width=6); P2 = [(x, 70 + 80 * ((x - m) / 128) ** 2) for x in range(64, 321, 4)]; d.line(P2, fill=C[o], width=3)
    for (x, y), (_, y2) in list(zip(P, P2))[::3]: d.line((x, 54, x, y), fill=C[o]); d.line((x, y, x + 10, y2), fill=C[o])
    d.rectangle((60, 128, 324, 133), fill=C[o]); [d.line((x, y, x, 128), fill=C[o]) for x, y in P[10:-10:4]]; return im


def oporto(t, tipo="gris"):
    """El Duero, con el puente de hierro y las casas en las dos orillas."""
    im = {"dia": cielo_dia, "gris": _gris}.get(tipo, lambda: cielo(tipo))().copy(); [pega(im, nube(k + 5, 100, dict(dia="white", ocaso="orange", noche="navy", gris="grey")[tipo]), (k * 150 + t * 5) % (W + 120) - 110, 4 + k * 10) for k in range(3)]; pega(im, _oporto(tipo), 0, 0); olas(im, 150, t, *(("blue", "sky") if tipo == "dia" else ("slate", "grey") if tipo == "gris" else ("navy", "blue"))); s = barcorabelo(); pega(im, s, (t * 9) % (W + 100) - 90, 142 + 2 * math.sin(t * 1.7)); return im


@lru_cache(None)
def barcorabelo():
    c = capa(82, 58); d = lapiz(c); d.line((38, 2, 38, 44), fill=C["choco"], width=3); d.polygon([(20, 6), (58, 6), (62, 34), (18, 34)], fill=C["cream"], outline=C["ink"]); d.polygon([(50, 6), (58, 6), (62, 34), (52, 34)], fill=C["sand"]); d.polygon([(2, 38), (12, 46), (66, 46), (80, 34), (72, 56), (14, 56)], fill=C["brown"]); d.line([(2, 38), (12, 46), (66, 46), (80, 34)], fill=C["tan"], width=2); [d.ellipse((x, 38, x + 10, 47), fill=C["tan"], outline=C["choco"]) for x in (16, 27, 46, 57)]; return contorno(c)


@lru_cache(None)
def banco_pt(tipo="dia", rotulo="BANCO DE PORTUGAL"):
    """Fachada neoclásica inventada, a toda pantalla."""
    N = tipo == "noche"; im = (cielo("noche") if N else cielo_dia() if tipo == "dia" else _gris()).copy(); a, b, c_, v = ("slate", "coal", "grey", "gold") if N else ("cream", "sand", "white", "navy"); d = lapiz(im); d.rectangle((52, 62, 332, 176), fill=C[a], outline=C["ink"]); d.polygon([(44, 62), (192, 12), (340, 62)], fill=C[a], outline=C["ink"]); d.polygon([(74, 57), (192, 20), (310, 57)], fill=C[b]); d.ellipse((178, 30, 206, 56), fill=C["gold"], outline=C["ink"]); texto(im, 193, 39, "$", 8, "wine", None, True)
    d.rectangle((44, 62, 340, 80), fill=C[c_], outline=C["ink"]); texto(im, 193, 64, rotulo, 8 if ancho(rotulo, 16) > 280 else 16, "wine" if not N else "ink", None, True)
    for x in range(62, 330, 44):
        d.rectangle((x - 3, 82, x + 19, 87), fill=C[c_], outline=C["ink"]); d.rectangle((x, 87, x + 16, 168), fill=C[c_], outline=C["ink"]); [d.line((x + q, 88, x + q, 167), fill=C[b]) for q in (5, 10, 14)]; d.rectangle((x - 3, 168, x + 19, 174), fill=C[c_], outline=C["ink"])
    for x in (84, 128, 216, 260): d.rectangle((x, 98, x + 18, 140), fill=C[v], outline=C["ink"]); d.line((x + 9, 98, x + 9, 140), fill=C[c_])
    d.rectangle((171, 104, 213, 176), fill=C["choco"], outline=C["ink"], width=2); d.line((192, 106, 192, 176), fill=C["ink"], width=2); [d.ellipse((x, 140, x + 4, 144), fill=C["gold"]) for x in (184, 196)]
    for k in range(3): d.rectangle((40 - k * 10, 176 + k * 5, 344 + k * 10, 181 + k * 5), fill=C[c_ if k % 2 else a], outline=C["ink"])
    d.rectangle((0, 191, W, H), fill=C["coal" if N else "tan"]); return im


@lru_cache(None)
def celda():
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); r = random.Random(3)
    for f, y in enumerate(range(0, 156, 17)):
        for x in range(-20 + (f % 2) * 20, W, 40): d.rectangle((x, y, x + 38, y + 15), fill=C[r.choice(("slate", "slate", "coal"))], outline=C["ink"]); d.line((x + 2, y + 1, x + 36, y + 1), fill=C["grey"])
    d.rectangle((272, 14, 336, 66), fill=C["ink"], outline=C["coal"], width=3); im.paste(cielo("noche").crop((280, 10, 336, 54)), (276, 18)); d = lapiz(im); [d.rectangle((x, 16, x + 3, 64), fill=C["grey"], outline=C["ink"]) for x in range(284, 334, 13)]; d.rectangle((0, 156, W, H), fill=C["coal"]); d.line((0, 156, W, 156), fill=C["ink"], width=2); [d.line((192 + (x - 192) * .7, 157, x, H), fill=C["ink"]) for x in range(-80, 480, 48)]
    d.rectangle((14, 132, 138, 140), fill=C["brown"], outline=C["ink"]); d.rectangle((16, 122, 136, 133), fill=C["sand"], outline=C["ink"]); d.ellipse((18, 114, 48, 128), fill=C["cream"], outline=C["ink"]); [d.rectangle((x, 140, x + 5, 166), fill=C["choco"], outline=C["ink"]) for x in (20, 126)]; return im


@lru_cache(None)
def maquina_escribir(k=1, hoja=True):
    c = capa(96, 84); d = lapiz(c); d.rectangle((24, 2, 72, 40), fill=C["cream"], outline=C["sand"]) if hoja else None; [d.line((30, y, 58 + y % 9, y), fill=C["grey"]) for y in (10, 16, 22, 28)] if hoja else None; d.rounded_rectangle((8, 32, 88, 42), 4, fill=C["slate"]); d.ellipse((2, 32, 12, 42), fill=C["coal"]); d.ellipse((84, 32, 94, 42), fill=C["coal"]); d.polygon([(16, 42), (80, 42), (90, 80), (6, 80)], fill=C["ink"]); d.line((18, 44, 78, 44), fill=C["slate"], width=2); [d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=C["cream"], outline=C["grey"]) for j, y in enumerate((56, 64, 72)) for x in range(20 - j * 3, 82 + j * 3, 9)]; c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def despacho_r(noche=True):
    """El despacho de Reis: ventana a Lisboa y estantería."""
    im = Image.new("RGBA", (W, H), C["dusk" if noche else "blush"]); d = lapiz(im); [d.line((x, 0, x, 168), fill=C["navy" if noche else "peach"]) for x in range(4, W, 12)]; v = {True: lambda: cielo("noche"), False: cielo_dia}[noche]().copy(); pega(v, _lisboa("noche" if noche else "dia"), -150, -30); im.paste(v.crop((60, 20, 172, 110)), (256, 18)); d = lapiz(im); d.rectangle((252, 14, 370, 110), outline=C["choco"], width=5); d.line((312, 16, 312, 108), fill=C["choco"], width=3); d.line((254, 62, 368, 62), fill=C["choco"], width=3); d.rectangle((246, 108, 376, 115), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 168, W, H), fill=C["choco"]); d.line((0, 168, W, 168), fill=C["brown"], width=2); return im


@lru_cache(None)
def taquilla(rotulo="BANCO", a="sand", b="tan", marco_="choco", rot="blue"):
    """Mostrador con ventanilla; el busto va en (132, 34)."""
    im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im); [d.line((x, 0, x, 160), fill=C[b]) for x in range(0, W, 24)]; d.rectangle((112, 28, 272, 160), fill=C[marco_], outline=C["ink"], width=2); d.rectangle((120, 36, 264, 158), fill=C["navy"], outline=C["ink"]); w = ancho(rotulo) + 24; d.rectangle((192 - w // 2, 8, 192 + w // 2, 28), fill=C[rot], outline=C["ink"], width=2); texto(im, 193, 15, rotulo, 8, "white", centro=True); return im


def mostrador(im, y=160):
    d = lapiz(im); d.rectangle((-1, y, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((-1, y - 4, W, y + 3), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, y + 10, x + 50, 214), outline=C["choco"], width=2) for x in range(4, W, 62)]; return im


@lru_cache(None)
def palacete():
    im = cielo_dia().copy(); d = lapiz(im); d.rectangle((50, 60, 334, 178), fill=C["blush"], outline=C["ink"]); d.rectangle((140, 44, 244, 178), fill=C["white"], outline=C["ink"]); d.polygon([(132, 46), (192, 14), (252, 46)], fill=C["wine"], outline=C["ink"]); d.rectangle((44, 56, 140, 63), fill=C["white"], outline=C["ink"]); d.rectangle((244, 56, 340, 63), fill=C["white"], outline=C["ink"])
    for x in (62, 98, 262, 298): [(d.pieslice((x, y - 8, x + 20, y + 10), 180, 360, fill=C["white"]), d.rectangle((x, y, x + 20, y + 30), fill=C["white"]), d.rectangle((x + 3, y + 2, x + 17, y + 28), fill=C["blue"]), d.line((x + 10, y + 2, x + 10, y + 28), fill=C["white"])) for y in (80, 132)]
    for x in (150, 214): d.rectangle((x, 60, x + 18, 92), fill=C["blue"], outline=C["ink"]); d.rectangle((x - 3, 92, x + 21, 97), fill=C["cream"], outline=C["ink"])
    d.pieslice((174, 112, 212, 148), 180, 360, fill=C["choco"]); d.rectangle((174, 130, 212, 178), fill=C["choco"]); d.line((193, 114, 193, 178), fill=C["ink"], width=2); d.rectangle((160, 178, 226, 184), fill=C["cream"], outline=C["ink"]); d.rectangle((0, 184, W, H), fill=C["green"]); [d.ellipse((x, 160, x + 24, 188), fill=C["pine"], outline=C["ink"]) for x in (4, 22, 338, 356)]; d.polygon([(160, 185), (226, 185), (270, H), (116, H)], fill=C["sand"]); return im


@lru_cache(None)
def baul(col="brown", abierto=False):
    c = capa(72, 62); d = lapiz(c)
    if abierto: d.polygon([(4, 24), (10, 2), (62, 2), (67, 24)], fill=C["choco"]); [pega(c, fajoe(2, 28), x, y) for x, y in ((5, 12), (34, 10), (20, 8))]; d = lapiz(c)
    y = 24 if abierto else 12; d.rectangle((3, y, 68, 59), fill=C[col]); d.rectangle((3, y, 68, y + 4), fill=C["tan"]); [d.rectangle((x, y, x + 5, 59), fill=C["choco"]) for x in (13, 53)]; d.rectangle((3, 30, 68, 33), fill=C["choco"]); d.rectangle((30, 27, 41, 40), fill=C["gold"], outline=C["ink"]); d.rectangle((34, 32, 37, 37), fill=C["ink"]); [d.rectangle((x, q, x + 4, q + 4), fill=C["gold"]) for x in (3, 64) for q in (y, 55)]; return contorno(c)


@lru_cache(None)
def consigna():
    im = Image.new("RGBA", (W, H), C["green"]); d = lapiz(im); d.rectangle((0, 0, W, 8), fill=C["ink"]); [d.line((x, 8, x, 150), fill=C["pine"]) for x in range(0, W, 16)]
    for y in (92, 150): d.rectangle((0, y, W, y + 5), fill=C["brown"], outline=C["ink"])
    r = random.Random(4); s = maleta(); [pega(im, amplia(s, 1 + (k % 3 == 0)), x, 92 - s.height * (1 + (k % 3 == 0)) + 2) for k, x in enumerate((6, 70, 104, 300, 334))]; d = lapiz(im); d.rectangle((120, 14, 268, 36), fill=C["navy"], outline=C["cream"], width=2); texto(im, 194, 18, "CONSIGNA", 16 if ancho("CONSIGNA", 16) < 140 else 8, "white", None, True); d.rectangle((0, 176, W, H), fill=C["choco"]); return im


@lru_cache(None)
def limon(k=1, medio=False):
    c = capa(26, 22); d = lapiz(c)
    if medio: d.ellipse((3, 3, 21, 19), fill=C["gold"]); d.ellipse((5, 5, 19, 17), fill=C["cream"]); [d.line((12, 11, 12 + 6 * math.cos(a), 11 + 5 * math.sin(a)), fill=C["gold"]) for a in np.arange(0, 6.2, .8)]
    else: d.ellipse((4, 4, 20, 18), fill=C["gold"]); d.polygon([(1, 11), (6, 8), (6, 14)], fill=C["gold"]); d.polygon([(24, 11), (18, 8), (18, 14)], fill=C["gold"]); d.arc((6, 6, 16, 15), 180, 270, fill=C["cream"], width=2)
    c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def cocina5():
    im = Image.new("RGBA", (W, H), C["white"]); d = lapiz(im)
    for x in range(0, W, 24):
        for y in range(0, 144, 24): d.rectangle((x, y, x + 23, y + 23), outline=C["ice"]); d.polygon([(x + 12, y + 4), (x + 19, y + 12), (x + 12, y + 19), (x + 4, y + 12)], outline=C["sky"]); d.point((x + 12, y + 12), fill=C["blue"])
    d.rectangle((0, 144, W, H), fill=C["brown"]); d.rectangle((0, 140, W, 148), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 156, x + 72, 212), outline=C["choco"], width=2) for x in range(6, W, 82)]; return im


@lru_cache(None)
def barreno(col="slate"):
    """Barreño de zinc."""
    c = capa(114, 48); d = lapiz(c); d.polygon([(2, 8), (110, 8), (98, 45), (14, 45)], fill=C["grey"]); d.polygon([(84, 8), (110, 8), (98, 45), (82, 45)], fill=C["slate"]); d.ellipse((2, 2, 110, 16), fill=C["slate"]); d.ellipse((7, 4, 105, 14), fill=C["gold"]); d.line((8, 26, 104, 26), fill=C["slate"]); return contorno(c)


@lru_cache(None)
def medalla(k=1):
    c = capa(34, 54); d = lapiz(c); d.polygon([(6, 1), (27, 1), (22, 24), (11, 24)], fill=C["red"]); d.polygon([(14, 1), (19, 1), (18, 24), (15, 24)], fill=C["white"]); d.ellipse((4, 21, 29, 46), fill=C["gold"]); d.ellipse((8, 25, 25, 42), outline=C["tan"], width=2); d.polygon([(16, 27), (18, 32), (23, 32), (19, 35), (21, 40), (16, 37), (12, 40), (14, 35), (10, 32), (15, 32)], fill=C["cream"]); c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def locomotora(p=0, viva=True):
    """Máquina de vapor de 210x112."""
    c = capa(212, 114); d = lapiz(c); a, b, l = ("pine", "ink", "green") if viva else ("slate", "coal", "grey"); d.rectangle((6, 20, 62, 84), fill=C[a]); d.rectangle((0, 14, 68, 21), fill=C["ink"]); d.rectangle((16, 30, 48, 54), fill=C["gold" if viva else "ink"], outline=C["ink"]); d.rectangle((62, 38, 178, 80), fill=C[a]); d.rectangle((62, 40, 178, 44), fill=C[l]); [d.rectangle((x, 38, x + 3, 80), fill=C["gold" if viva else "tan"]) for x in (92, 126, 160)]; d.rectangle((144, 10, 160, 38), fill=C[b]); d.rectangle((140, 6, 164, 13), fill=C["wine" if viva else "brown"]); d.pieslice((98, 22, 122, 54), 180, 360, fill=C["gold" if viva else "tan"]); d.ellipse((172, 38, 192, 80), fill=C[b]); d.ellipse((184, 46, 198, 60), fill=C["cream" if viva else "slate"], outline=C["ink"]); d.polygon([(186, 82), (208, 108), (174, 108)], fill=C["wine" if viva else "brown"]); d.rectangle((4, 80, 190, 87), fill=C["wine" if viva else "brown"])
    for x, r in ((28, 17), (76, 17), (120, 17), (162, 12)): y = 108 - r; d.ellipse((x - r, y - r, x + r, y + r), fill=C["wine" if viva else "brown"], outline=C["ink"], width=2); d.ellipse((x - r + 5, y - r + 5, x + r - 5, y + r - 5), fill=C["ink"]); [d.line((x, y, x + (r - 3) * math.cos(q * 1.047 + p * .26), y + (r - 3) * math.sin(q * 1.047 + p * .26)), fill=C["wine" if viva else "brown"], width=2) for q in range(6)]
    k = p * .26 * 1.0; ox, oy = 8 * math.cos(k * 4), 8 * math.sin(k * 4); d.line((28 + ox, 91 + oy, 120 + ox, 91 + oy), fill=C["grey"], width=4); return contorno(c)


def humareda(im, x, y, t, n=8, col=("white", "ice"), v=.6, dx=-60):
    d = lapiz(im)
    for j in range(n): q = (t * v + j / n) % 1; r = 3 + 13 * q; px, py = x + dx * q + 3 * math.sin(q * 9 + j), y - 60 * q; d.ellipse((px - r, py - r * .8, px + r, py + r * .8), fill=C[col[j % 2]])


@lru_cache(None)
def mapa_africa(angola=True):
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(13); q = lambda P: [(120 + (a + 20) * 3.2, 14 + (45 - b) * 2.45) for a, b in P]; tierra = lambda P: (d.line(P + P[:1], fill=C["sky"], width=7, joint="curve"), d.polygon(P, fill=C["cream"]), d.line(P + P[:1], fill=C["brown"], width=2))
    for _ in range(80): x, y = r.randrange(W), r.randrange(H); d.arc((x, y, x + 14, y + 6), 190, 350, fill=C["sky"])
    tierra(q([(-6, 35), (10, 37), (11, 33), (20, 31), (22, 33), (32, 31), (34, 28), (39, 18), (43, 11), (51, 12), (42, -2), (40, -15), (35, -20), (35, -25), (30, -33), (20, -35), (17, -30), (12, -17), (14, -10), (9, -1), (9, 4), (3, 6), (-8, 4), (-15, 11), (-17, 15), (-16, 21), (-10, 30)])); tierra(q([(-9, 43.5), (3, 43), (0, 39), (-2, 37), (-6, 36.2), (-9, 37)])); tierra(q([(44, -16), (49, -14), (47, -25), (44, -23)]))
    if angola: d.polygon(q([(12.5, -6), (17, -8), (22, -8), (24, -12), (22, -17.5), (12, -17), (13.6, -10)]), fill=C["mint"], outline=C["green"])
    d.polygon(q([(-9, 42), (-6.5, 42), (-7, 37.2), (-9, 37)]), fill=C["mint"], outline=C["green"]); d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=6); d.rectangle((7, 7, W - 8, H - 8), outline=C["tan"]); return im


AF = lambda a, b: (120 + (a + 20) * 3.2, 14 + (45 - b) * 2.45)


@lru_cache(None)
def auto(col="slate", luz_="grey", izq=False):
    """Coche de los años veinte, 118x58."""
    c = capa(120, 60); d = lapiz(c); d.polygon([(28, 6), (72, 6), (78, 26), (24, 26)], fill=C[col]); d.rectangle((24, 3, 76, 8), fill=C["ink"]); [d.rectangle((x, 11, x + 17, 24), fill=C["ice"], outline=C["ink"]) for x in (31, 53)]; d.polygon([(6, 26), (108, 26), (112, 32), (112, 44), (4, 44)], fill=C[col]); d.line((8, 27, 108, 27), fill=C[luz_], width=2); [d.line((x, 30, x, 42), fill=C["ink"]) for x in (82, 88, 94)]; d.ellipse((106, 26, 116, 36), fill=C["gold"], outline=C["ink"]); d.rectangle((112, 40, 117, 44), fill=C["grey"])
    for x in (26, 96): d.pieslice((x - 17, 28, x + 17, 62), 180, 360, fill=C["ink"]); d.ellipse((x - 13, 33, x + 13, 58), fill=C["ink"]); d.ellipse((x - 9, 37, x + 9, 54), fill=C["cream"]); d.ellipse((x - 3, 43, x + 3, 49), fill=C["ink"])
    d.line((40, 47, 82, 47), fill=C["ink"], width=3); c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


# ============ TRENES, BARCOS Y TRIBUNALES ============
def vagon(t):
    """Compartimento de tren con el paisaje pasando por la ventana."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); d.rectangle((0, 0, W, 10), fill=C["choco"]); v = cielo_dia().copy(); [pega(v, montes(5 + k, ("sky", "mint")[k], None, (30, 50)), -((t * (20 + 30 * k)) % 200) - 20, -34 + 8 * k) for k in range(2)]; dv = lapiz(v); dv.rectangle((0, 108, W, H), fill=C["green"]); [dv.rectangle(((k * 90 - t * 150) % (W + 90) - 40, 40, (k * 90 - t * 150) % (W + 90) - 36, 120), fill=C["choco"]) for k in range(5)]; im.paste(v.crop((60, 20, 324, 116)), (60, 18)); d = lapiz(im); d.rectangle((56, 14, 328, 118), outline=C["tan"], width=5); d.rectangle((189, 16, 195, 116), fill=C["tan"])
    for x in (0, 336): d.rectangle((x, 10, x + 48, 150), fill=C["choco"]); d.rectangle((x + 6, 18, x + 42, 60), outline=C["brown"], width=2)
    d.rectangle((0, 124, W, 166), fill=C["green"], outline=C["ink"]); [d.line((x, 126, x, 164), fill=C["pine"], width=2) for x in range(12, W, 24)]; d.rectangle((0, 166, W, H), fill=C["choco"]); return im


def cubierta(t, tipo="dia"):
    im = alta_mar(t, tipo, 120, 20); d = lapiz(im); y = 150 + 2 * math.sin(t * 1.3); d.rectangle((0, y + 28, W, H), fill=C["tan" if tipo != "noche" else "brown"]); [d.line((192 + (x - 192) * .7, y + 29, x, H), fill=C["brown" if tipo != "noche" else "choco"]) for x in range(-80, 480, 26)]; [d.rectangle((x, y - 24, x + 4, y + 30), fill=C["white"], outline=C["ink"]) for x in range(8, W, 46)]; [d.rectangle((0, y + q, W, y + q + 3), fill=C["white"], outline=C["ink"]) for q in (-26, -8, 10)]; return im


@lru_cache(None)
def salvavidas():
    c = capa(48, 48); d = lapiz(c); d.ellipse((1, 1, 46, 46), fill=C["white"]); [d.pieslice((1, 1, 46, 46), a, a + 40, fill=C["red"]) for a in (25, 115, 205, 295)]; d.ellipse((13, 13, 34, 34), fill=(0, 0, 0, 0)); a = np.array(c); yy, xx = np.mgrid[:48, :48]; a[np.hypot(xx - 23.5, yy - 23.5) < 10] = 0; return contorno(Image.fromarray(a))


@lru_cache(None)
def lores():
    """La Cámara de los Lores: madera, dorado y bancos rojos."""
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im)
    for x in range(0, W, 32): d.rectangle((x + 3, 10, x + 28, 96), fill=C["choco"]); d.pieslice((x + 3, 2, x + 28, 26), 180, 360, fill=C["gold"]); d.rectangle((x + 6, 16, x + 25, 92), outline=C["tan"])
    d.rectangle((150, 0, 234, 110), fill=C["gold"], outline=C["ink"]); d.rectangle((158, 8, 226, 110), fill=C["wine"]); d.polygon([(158, 20), (192, -4), (226, 20)], fill=C["gold"]); [d.rectangle((0, y, W, y + 22), fill=C["red"], outline=C["ink"]) for y in (104, 134)]; [d.line((x, y + 2, x, y + 20), fill=C["wine"]) for y in (104, 134) for x in range(6, W, 14)]; d.rectangle((0, 164, W, H), fill=C["wine"]); return im


@lru_cache(2000)
def juezp(k, parpado=False, lor=False, gesto="firme", boca=0, mira=0):
    return con_peluca(retrato(("lor" if lor else "jz") + str(k % 9), boca, parpado, mira, gesto))


def reduce(sp, w, h): return sp.resize((w, h), Image.NEAREST)


@lru_cache(None)
def acorazada(giro_=0, r=60):
    """Puerta redonda de caja fuerte vista de frente; giro_ 0-23 mueve la rueda."""
    n = 2 * r + 30; c = capa(n, n); d = lapiz(c); o = n // 2; d.ellipse((2, 2, n - 3, n - 3), fill=C["coal"]); d.ellipse((8, 8, n - 9, n - 9), fill=C["slate"]); d.ellipse((14, 14, n - 15, n - 15), fill=C["grey"]); d.ellipse((22, 22, n - 23, n - 23), fill=C["slate"], outline=C["ink"]); [d.ellipse((o + (r + 7) * math.cos(a) - 4, o + (r + 7) * math.sin(a) - 4, o + (r + 7) * math.cos(a) + 4, o + (r + 7) * math.sin(a) + 4), fill=C["gold"], outline=C["ink"]) for a in np.arange(0, 6.28, math.pi / 6)]
    d.ellipse((o - 34, o - 34, o + 34, o + 34), outline=C["gold"], width=6); a0 = giro_ * math.pi / 12; [d.line((o, o, o + 42 * math.cos(a0 + a), o + 42 * math.sin(a0 + a)), fill=C["gold"], width=6) for a in np.arange(0, 6.28, math.pi * 2 / 5)]; [d.ellipse((o + 42 * math.cos(a0 + a) - 5, o + 42 * math.sin(a0 + a) - 5, o + 42 * math.cos(a0 + a) + 5, o + 42 * math.sin(a0 + a) + 5), fill=C["wine"], outline=C["ink"]) for a in np.arange(0, 6.28, math.pi * 2 / 5)]; d.ellipse((o - 10, o - 10, o + 10, o + 10), fill=C["cream"], outline=C["ink"]); d.arc((14, 14, n - 15, n - 15), 200, 260, fill=C["white"], width=3); return contorno(c)


@lru_cache(None)
def sellador(k=1):
    """Tampón de goma con mango."""
    c = capa(46, 62); d = lapiz(c); d.ellipse((13, 1, 32, 20), fill=C["wine"]); d.ellipse((16, 4, 23, 11), fill=C["blush"]); d.polygon([(18, 18), (27, 18), (31, 42), (14, 42)], fill=C["wine"]); d.rectangle((4, 42, 41, 54), fill=C["brown"]); d.line((4, 43, 41, 43), fill=C["tan"]); d.rectangle((6, 54, 39, 59), fill=C["ink"]); c = contorno(c); return amplia(c, k) if k > 1 else c
