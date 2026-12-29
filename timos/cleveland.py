"""Cleveland, Oberlin y Nueva York hacia 1904: Cassie Chadwick, Carnegie, sus banqueros, mansiones nevadas y papeles (se apoya en berlin.py)."""
from berlin import *
from berlin import _gris

_cab = lambda pelo, saco, corbata="wine", **k: dict(pelo=pelo[0], pelo2=pelo[1], traje="caballero", saco=saco, corbata=corbata, **{"sombrero": None, **k})
GRIS, CANO, NEGRO, CASTAÑO, RUBIO, ROJO = ("grey", "ice"), ("ice", "white"), ("ink", "slate"), ("choco", "brown"), ("tan", "sand"), ("orange", "gold")
NEGRA, AZUL, PARDA, VERDE, GRANA, GRISA, ARENA = ("coal", "ink", "slate"), ("navy", "ink", "blue"), ("brown", "choco", "tan"), ("pine", "ink", "green"), ("wine", "choco", "mag"), ("slate", "coal", "grey"), ("tan", "brown", "sand")
GENTE.update({
    "carnegie": _cab(CANO, GRISA, "wine", barba=1, bigote=1, tupe=1), "carnegieb": _cab(CANO, GRISA, "wine", barba=1, bigote=1, sombrero="chistera"),
    "reynolds": _cab(GRIS, AZUL, "gold", bigote=1, gafas=1, sombrero="calvo"), "beckwith": _cab(CANO, PARDA, "navy", patillas=1, bigote=1, tupe=1), "beckwithb": _cab(CANO, PARDA, "navy", patillas=1, bigote=1, sombrero="bombin"),
    "abog8": _cab(RUBIO, VERDE, "gold", sombrero="calvo", gafas=1), "abog8b": _cab(RUBIO, VERDE, "gold", sombrero="bombin", gafas=1), "socio8": _cab(ROJO, NEGRA, "sky", barba=1, bigote=1),
    "doctor8": _cab(CASTAÑO, ("blue", "navy", "sky"), "cream", bigote=1, perilla=1), "doctor8b": _cab(CASTAÑO, ("blue", "navy", "sky"), "cream", bigote=1, perilla=1, sombrero="chistera"),
    "newton8": _cab(ROJO, GRANA, "gold", patillas=1, gafas=1, sombrero="bombin"), "cajero8": _cab(CASTAÑO, VERDE, "cream", bigote=1), "inspe8": _cab(NEGRO, ARENA, "green", gafas=1, bigote=1, sombrero="fieltro", gorra="brown", gorra2="choco", gorra3="tan"),
    "enviado8": _cab(NEGRO, NEGRA, "red", perilla=1, sombrero="chistera"), "hierro8": _cab(NEGRO, PARDA, "gold", barba=1, sombrero="chistera"), "medico8": _cab(RUBIO, GRISA, "green", bigote=1),
    "padre8": dict(pelo="brown", pelo2="tan", traje="obrero", saco=GRISA, sombrero="gorra", barba=1), "juez8": dict(pelo="grey", pelo2="ice", traje="toga", saco=NEGRA, sombrero=None, bigote=1),
    "m80": _cab(GRIS, ("ice", "grey", "white"), "wine", bigote=1, gafas=1), "m81": _cab(CASTAÑO, ("ice", "grey", "white"), "navy", barba=1), "m82": _cab(ROJO, ("ice", "grey", "white"), "green", patillas=1, gafas=1),
    "poli8": dict(pelo="brown", pelo2="tan", traje="militar", saco=AZUL, sombrero=None, bigote=1), "bq0": _cab(GRIS, NEGRA, "white", patillas=1, gafas=1), "bq1": _cab(NEGRO, GRANA, "gold", bigote=1), "bq2": _cab(RUBIO, AZUL, "red", sombrero="calvo", bigote=1), "bq3": _cab(CANO, VERDE, "wine", barba=1),
    "actor0": _cab(NEGRO, ("mag", "dusk", "blush"), "gold"), "actor1": _cab(ROJO, ("green", "pine", "mint"), "red"), "actor2": _cab(RUBIO, ("sky", "blue", "ice"), "wine"), "agente8t": _cab(RUBIO, GRANA, "gold", bigote=1, gafas=1),
    "busca0": dict(pelo="choco", pelo2="brown", traje="obrero", saco=ARENA, sombrero="fieltro", gorra="brown", gorra2="choco", gorra3="tan", barba=1), "busca1": dict(pelo="orange", pelo2="gold", traje="obrero", saco=("blue", "navy", "sky"), sombrero="fieltro", gorra="tan", gorra2="brown", gorra3="sand", barba=1, bigote=1),
    "defensa8": _cab(CASTAÑO, GRISA, "red", bigote=1, gafas=1), "gacet9": _cab(ROJO, PARDA, "green", bigote=1, sombrero="bombin"), "estud8": _cab(RUBIO, AZUL, "gold"), "gacet8": _cab(CASTAÑO, ("sand", "tan", "cream"), "blue", sombrero="fieltro", gorra="tan", gorra2="brown", gorra3="sand"),
})
for k, (p, s, h) in enumerate(((NEGRO, NEGRA, "bombin"), (GRIS, GRISA, "bombin"), (CASTAÑO, PARDA, "fieltro"), (ROJO, AZUL, "bombin"), (RUBIO, ARENA, "fieltro"), (NEGRO, VERDE, "bombin"), (CASTAÑO, GRANA, "bombin"))): GENTE[f"ag{k}"] = _cab(p, s, ("red", "gold", "sky")[k % 3], sombrero=h, bigote=int(k % 3 != 1))
FIGURAS.update({
    "carnegie": ("slate", "grey", "coal", "ice", None, None), "reynolds": ("navy", "blue", "coal", "grey", None, None), "beckwith": ("brown", "tan", "coal", "ice", None, None), "beckwithb": ("brown", "tan", "coal", "ice", "bombin", "choco"),
    "abog8": ("green", "mint", "pine", "tan", None, None), "abog8b": ("green", "mint", "pine", "tan", "bombin", "choco"), "doctor8b": ("blue", "sky", "navy", "choco", "chistera", "ink"), "enviado8": ("coal", "slate", "ink", "ink", "chistera", "ink"),
    "padre8": ("slate", "grey", "brown", "brown", "gorra", "tan"), "gacet8": ("sand", "cream", "brown", "choco", "fieltro", "tan"), "busca0": ("tan", "sand", "blue", "choco", "fieltro", "brown"), "busca1": ("blue", "sky", "brown", "orange", "fieltro", "tan"), "inspe8": ("tan", "sand", "brown", "ink", "fieltro", "brown"),
    "ag0": ("coal", "slate", "ink", "ink", "bombin", "choco"), "ag1": ("slate", "grey", "coal", "grey", "bombin", "ink"), "ag2": ("brown", "tan", "choco", "choco", "fieltro", "brown"), "mozo8": ("wine", "mag", "coal", "brown", "gorra", "slate"),
})
DAMAS.update({
    "cassie": dict(pelo=("choco", "brown"), saco=("dusk", "ink", "mag"), adorno=None, cuello="encaje"), "betsy": dict(pelo=("choco", "brown"), saco=("green", "pine", "mint"), adorno=None, cuello="chal"),
    "madre8": dict(pelo=("grey", "ice"), saco=("slate", "coal", "grey"), adorno="panuelo", cuello="chal"), "hermana8": dict(pelo=("brown", "tan"), saco=("blue", "navy", "sky"), adorno=None, cuello="encaje"), "devere": dict(pelo=("choco", "brown"), saco=("mag", "dusk", "blush"), adorno=None, cuello="chal"),
    "novia8": dict(pelo=("choco", "brown"), saco=("cream", "sand", "white"), adorno=None, cuello="encaje"), "ama8": dict(pelo=("grey", "ice"), saco=("coal", "ink", "slate"), adorno=None, cuello="encaje"), "vieja8": dict(pelo=("ice", "white"), saco=("slate", "coal", "grey"), adorno=None, cuello="chal"),
    "estuda8": dict(pelo=("tan", "sand"), saco=("pine", "ink", "green"), adorno=None, cuello="encaje"), "esposa8": dict(pelo=("grey", "ice"), saco=("navy", "ink", "blue"), adorno=None, cuello="encaje"),
})
P_ = lambda d: (lambda q, k, o=None: d.polygon(q, fill=C[k], outline=C[o] if o else None))


# ============ PERSONAJES ============
@lru_cache(3000)
def cassie(boca=0.0, parpado=False, mira=0, gesto="normal", sombrero=True, plumas=4):
    """La señora Chadwick: sombrero negro con plumas blancas, cuello de encaje y perlas. plumas 0-4: las que le quedan."""
    c = dama("cassie", boca, parpado, mira, gesto).copy(); d = lapiz(c)
    for k in range(-4, 5): x, y = 60 + k * 5, 97 + (4 - abs(k)) * 1.4; d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["white"], outline=C["grey"])
    d.polygon([(60, 104), (66, 110), (60, 118), (54, 110)], fill=C["sky"], outline=C["gold"])
    if not sombrero: return contorno(c)
    v = capa(140, 150); e = lapiz(v); p = P_(e); X, Y = 10, 10
    for k, (x, a, l) in enumerate(((80, -.25, 34), (72, -.62, 36), (88, .12, 34), (64, -1.0, 32))[:plumas]):       # plumas de avestruz
        Q = [(X + x + math.sin(a) * l * q + 7 * q * q, Y + 24 - math.cos(a) * l * q * (1.12 - .32 * q)) for q in (0, .25, .5, .75, 1)]
        for j, (xx, yy) in enumerate(Q): r = (3, 5, 6, 6, 5)[j]; e.ellipse((xx - r, yy - r, xx + r, yy + r), fill=C["cream" if k % 2 else "white"])
        e.line(Q, fill=C["sand"], width=1)
    p([(X + 2, Y + 36), (X + 14, Y + 28), (X + 60, Y + 24), (X + 106, Y + 28), (X + 118, Y + 36), (X + 104, Y + 42), (X + 60, Y + 37), (X + 16, Y + 42)], "coal"); p([(X + 34, Y + 30), (X + 37, Y + 12), (X + 60, Y + 7), (X + 83, Y + 12), (X + 86, Y + 30), (X + 60, Y + 27)], "coal")
    p([(X + 34, Y + 30), (X + 35, Y + 22), (X + 60, Y + 19), (X + 85, Y + 22), (X + 86, Y + 30), (X + 60, Y + 27)], "mag"); e.line([(X + 5, Y + 35), (X + 16, Y + 29), (X + 58, Y + 25)], fill=C["slate"]); e.ellipse((X + 68, Y + 18, X + 78, Y + 28), fill=C["gold"]); e.ellipse((X + 71, Y + 21, X + 75, Y + 25), fill=C["red"])
    o = capa(140, 150); pega(o, c, 10, 10); pega(o, contorno(v), 0, 0); return o


def CAS(b=0, p=False, m=0, g="normal"): return cassie(b, p, m, g)          # se pega con cara(): 140x150, el doble de margen por arriba y a los lados
def CASD(b=0, p=False, m=0, g="normal"): return cassie(b, p, m, g, False)


@lru_cache(None)
def cassita(pose="pie", paso=0, izq=False):
    """Cassie de cuerpo entero, 62x82, con sombrero y plumas."""
    c = capa(62, 82); y = 8 + (paso % 2 if pose == "anda" else 0); pega(c, damita("cassie", pose, paso), 0, 8); d = lapiz(c)
    for x, a in ((26, 0), (22, 2), (30, 1)): d.ellipse((x - 3, y - 7 + a, x + 5, y + 3 + a), fill=C["white" if a != 1 else "cream"], outline=C["ink"])
    d.rectangle((25, y + 1, 38, y + 6), fill=C["coal"], outline=C["ink"]); d.rectangle((25, y + 4, 38, y + 5), fill=C["mag"]); d.rectangle((18, y + 6, 45, y + 8), fill=C["coal"], outline=C["ink"])
    return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


@lru_cache(2000)
def devere(boca=0.0, parpado=False, mira=0, gesto="pillo"):
    """Madame De Vere: turbante con pluma y aros."""
    c = dama("devere", boca, parpado, mira, gesto).copy(); v = capa(120, 140); d = lapiz(v); p = P_(d); p([(34, 40), (31, 24), (44, 10), (62, 6), (80, 12), (90, 26), (86, 40), (60, 33)], "gold"); [d.line(q, fill=C["sand"], width=2) for q in ([(36, 34), (58, 18), (86, 22)], [(40, 18), (62, 26), (86, 34)], [(50, 10), (70, 20), (86, 28)])]
    d.ellipse((54, 18, 68, 32), fill=C["red"]); d.ellipse((58, 21, 62, 26), fill=C["white"]); p([(60, 18), (56, 2), (66, -2), (70, 6), (64, 18)], "sky"); pega(c, contorno(v), 0, 0); d = lapiz(c)
    for x in (31, 81): d.ellipse((x, 70, x + 9, 82), outline=C["gold"], width=2)
    return c


@lru_cache(2000)
def policia8(boca=0.0, parpado=False, mira=0, gesto="normal", casco_=True):
    """Policía de Toledo, con casco de fieltro."""
    c = retrato("poli8", boca, parpado, mira, gesto).copy()
    if not casco_: return c
    v = capa(120, 140); d = lapiz(v); p = P_(d); p([(36, 36), (38, 18), (48, 6), (60, 2), (72, 6), (82, 18), (84, 36)], "navy"); p([(70, 5), (82, 18), (84, 36), (73, 36)], "ink"); p([(27, 40), (36, 33), (84, 33), (93, 40), (60, 44)], "navy"); d.rectangle((57, -1, 63, 4), fill=C["gold"]); d.line([(42, 18), (50, 9)], fill=C["blue"], width=2)
    p([(60, 14), (67, 18), (66, 27), (60, 31), (54, 27), (53, 18)], "gold"); d.point((60, 22), fill=C["ink"]); pega(c, contorno(v), 0, 0); return c


@lru_cache(None)
def casco8(): c = policia8().crop((24, 0, 96, 46)).copy(); a = np.array(c); a[40:] = 0; return Image.fromarray(a)


@lru_cache(None)
def barba8():
    """Barba blanca postiza, con sus gomas: se pega encima de un retrato."""
    c = capa(120, 140); d = lapiz(c); p = P_(d); p([(32, 54), (40, 58), (44, 72), (52, 76), (68, 76), (76, 72), (80, 58), (88, 54), (90, 82), (80, 100), (66, 114), (60, 118), (54, 114), (40, 100), (30, 82)], "ice"); p([(68, 76), (76, 72), (80, 58), (88, 54), (90, 82), (80, 100), (66, 114), (60, 118), (62, 92)], "grey")
    p([(60, 73), (46, 78), (42, 74), (54, 69)], "white"); p([(60, 73), (74, 78), (78, 74), (66, 69)], "white"); d.ellipse((53, 79, 67, 87), fill=C["wine"]); [d.line(q, fill=C["white"], width=2) for q in ([(40, 84), (46, 98)], [(50, 92), (54, 106)], [(66, 92), (63, 106)])]; c = contorno(c); d = lapiz(c); d.line((32, 54, 28, 44), fill=C["ink"]); d.line((88, 54, 92, 44), fill=C["ink"]); return c


# ============ PAPELES ============
_FIR = [[(0, 16), (3, 9), (7, 0), (9, 7), (10, 16)], [(-2, 10), (6, 8), (13, 9)], [(30, 3), (25, 0), (20, 4), (18, 10), (21, 16), (28, 15), (32, 11), (35, 9), (32, 14), (35, 16), (38, 10), (39, 15), (43, 14), (45, 9), (48, 11), (48, 15), (53, 13), (55, 9), (56, 15), (60, 9), (63, 10), (64, 15), (68, 14), (72, 10), (69, 9), (69, 14), (73, 15), (79, 10), (75, 10), (75, 15), (80, 13), (79, 20), (74, 23), (75, 19), (84, 13), (86, 9), (87, 15), (91, 13), (95, 10), (92, 9), (92, 14), (97, 15), (106, 10)], [(12, 24), (60, 21), (108, 19), (70, 26), (40, 25)]]


def firma8(im, x, y, k=1.0, e=1.0, col="navy", tiembla_=0, w=2):
    """La firma de Carnegie, falsificada con más ganas que pulso. k la escribe de 0 a 1; devuelve la punta."""
    d = lapiz(im); r = random.Random(3); tot = sum(len(q) - 1 for q in _FIR); n = k * tot; fin_ = None
    for q in _FIR:
        Q = [(x + a * e + (r.uniform(-tiembla_, tiembla_)), y + b * e + (r.uniform(-tiembla_, tiembla_))) for a, b in q]; m = len(Q) - 1
        if n <= 0: break
        j = min(m, int(n)); R = Q[:j + 1]
        if j < m: f = n - j; R.append((Q[j][0] + (Q[j + 1][0] - Q[j][0]) * f, Q[j][1] + (Q[j + 1][1] - Q[j][1]) * f))
        if len(R) > 1: d.line(R, fill=C[col], width=w, joint="curve")
        fin_ = R[-1]; n -= m
    return fin_


@lru_cache(None)
def pagare8(valor="5.000.000 $", firma=1.0, w=210, h=112, faltas=False):
    """El pagaré falso, con su orla verde."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, h - 2, w, h), fill=C["sand"]); d.rectangle((5, 5, w - 4, h - 5), outline=C["green"], width=2); d.rectangle((9, 9, w - 8, h - 9), outline=C["mint"])
    for x, y in ((5, 5), (w - 11, 5), (5, h - 11), (w - 11, h - 11)): d.rectangle((x, y, x + 6, y + 6), fill=C["green"])
    texto(c, w // 2 + 1, 15, "PAGARÉ", 8, "green", None, True); texto(c, w // 2 + 1, 31, valor, 16, "ink", None, True); [d.line((18, y, w - 18 - 24 * (y > 58), y), fill=C["grey"]) for y in (55, 61)]
    if firma: firma8(c, w - 128, h - 42, firma, 1.0, "navy", 1.2)
    if faltas:
        for a, b, e, f in ((20, 50, 62, 58), (96, 57, 134, 65), (w - 132, h - 45, w - 14, h - 13)): d.ellipse((a, b, e, f), outline=C["red"], width=2)
        texto(c, 26, h - 34, "¿¿??", 8, "red", None)
    return contorno(c)


@lru_cache(None)
def recibo8(tinta=0.0, firma=0.0, w=196, h=128, sello_=False):
    """El recibo del banquero: renglones a lápiz que se pasan a tinta."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"]); d.rectangle((1, h - 2, w, h), fill=C["ice"]); d.rectangle((1, 1, w, 15), fill=C["navy"]); texto(c, w // 2 + 1, 5, "RECIBO", 8, "gold", None, True); L = ("TENGO GUARDADO EN", "MI BANCO, A NOMBRE DE", "LA SRA. CHADWICK:", "5.000.000 $"); tot = sum(map(len, L)); n = int(tinta * tot)
    for k, l in enumerate(L): x, y = 12, 24 + k * 14; texto(c, x, y, l, 8, "grey", None); texto(c, x, y, l[:max(0, n)], 8, "navy" if k < 3 else "wine", None) if n > 0 else None; n -= len(l)
    d.line((w - 104, h - 14, w - 10, h - 14), fill=C["grey"])
    if firma:
        F = [(0, 12), (4, 0), (12, 2), (10, 8), (3, 8), (12, 15), (18, 9), (20, 14), (25, 7), (28, 18), (34, 6), (36, 13), (41, 7), (45, 13), (50, 2), (52, 13), (58, 8), (62, 14), (72, 6), (78, 14), (92, 4)]; j = max(2, int(firma * len(F))); d.line([(w - 102 + a, h - 32 + b) for a, b in F[:j]], fill=C["navy"], width=2)
    if sello_: pega(c, lacre(12), 14, h - 34)
    return contorno(c)


@lru_cache(None)
def sobre8(w=150, h=92, cerrado=True, txt="SRA. CHADWICK", roto=False):
    """El sobre que nadie abrió, con lacre."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.polygon([(1, h), (w // 2, h // 2 - 4), (w, h)], fill=C["sand"]); d.line([(1, h), (w // 2, h // 2 - 4), (w, h)], fill=C["tan"])
    if cerrado: d.polygon([(1, 1), (w // 2, h // 2 + 6), (w, 1)], fill=C["cream"], outline=C["tan"]); pega(c, lacre(14), w // 2 - 17, h // 2 - 12)
    else: d.polygon([(1, 1), (w // 2, h // 2 + 2), (w, 1)], fill=C["tan"])
    texto(c, w // 2 + 1, h - 15, txt, 8, "wine", None, True) if txt else None
    return contorno(c)


@lru_cache(None)
def cheque8(valor="64,40 $", w=180, h=76, nombre="A. CARNEGIE", col="blue"):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["ice"]); d.rectangle((1, 1, 14, h), fill=C[col]); d.rectangle((18, 5, w - 4, h - 4), outline=C[col]); texto(c, 26, 12, "CHEQUE", 8, col, None); texto(c, 26, 28, nombre, 8, "ink", None); d.line((24, 40, w - 12, 40), fill=C["grey"])
    texto(c, w - 12 - ancho(valor, 16), 46, valor, 16, "wine", None); return contorno(c)


@lru_cache(None)
def hoja8(titulo, lineas=(), w=150, h=110, col="wine", fondo="cream", t=8):
    """Hoja con cabecera de color; lineas = textos o (texto, color)."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C[fondo]); d.rectangle((1, h - 2, w, h), fill=C["sand"])
    if titulo: d.rectangle((1, 1, w, 15), fill=C[col]); texto(c, w // 2 + 1, 5, titulo, 8, "white", None, True)
    y = 24 if titulo else 10
    for l in lineas:
        l, q = l if isinstance(l, tuple) else (l, "ink")
        if l: texto(c, w // 2 + 1, y, l, t, q, None, True)
        else: d.line((12, y + 4, w - 12, y + 4), fill=C["grey"])
        y += t + 6
    return contorno(c)


@lru_cache(None)
def garabato8(w=150, h=118, leida=False):
    """La carta de Inglaterra, vista por el lado que nadie más podía leer."""
    c = capa(w + 2, h + 2); d = lapiz(c); r = random.Random(5); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, 1, w, h), outline=C["ink"], width=3)
    for k in range(4):
        y = 18 + k * 13; Q = [(x, y + r.randint(-4, 4)) for x in range(14, w - 14 - 30 * (k == 3), 5)]; d.line(Q, fill=C["blue"], width=2)
    x, y = 84, 76; d.ellipse((x, y, x + 34, y + 20), outline=C["blue"], width=2); d.ellipse((x + 26, y - 12, x + 42, y + 4), outline=C["blue"], width=2); d.polygon([(x + 42, y - 6), (x + 50, y - 3), (x + 42, y)], outline=C["blue"]); d.point((x + 35, y - 5), fill=C["blue"]); d.line([(x + 12, y + 20), (x + 12, y + 28), (x + 17, y + 28)], fill=C["blue"], width=2); d.line([(x + 22, y + 20), (x + 22, y + 28), (x + 27, y + 28)], fill=C["blue"], width=2)
    return contorno(c)


@lru_cache(None)
def prensa8(titular, w=150, h=112, cab="CLEVELAND NEWS", foto=None, col="ink"):
    """Periódico norteamericano de 1904."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, h - 2, w, h), fill=C["sand"]); texto(c, w // 2 + 1, 6, cab[:w // 8 - 1], 8, "slate", None, True); d.line((6, 17, w - 5, 17), fill=C["ink"]); d.line((6, 19, w - 5, 19), fill=C["ink"]); y = 25
    for l in titular: t = 16 if ancho(l, 16) <= w - 10 else 8; texto(c, w // 2 + 1, y, l, t, col, None, True); y += t + 4
    y += 2; x0 = 8; foto = foto8(cassie if foto == "cassie" else foto) if foto else None
    if foto: d.rectangle((7, y, 8 + foto.width, y + foto.height + 1), fill=C["peach"], outline=C["ink"]); c.alpha_composite(foto, (8, y + 1)); x0 = foto.width + 14
    r = random.Random(len(titular[0])); [d.line((x, yy, min(w - 7, x + 26 - r.randint(0, 6)), yy), fill=C["grey"]) for yy in range(y, h - 5, 3) for x in range(x0, w - 16, 31)]
    return contorno(c)


@lru_cache(None)
def foto8(quien, w=42, h=42, fondo="sand"):
    """Retrato en sepia para periódicos y carnés."""
    s = quien() if callable(quien) else (dama if quien in DAMAS else retrato)(quien); s = s.crop((14, 0, s.width - 14, 106)); s = reduce(s, w, h); a = np.array(s); g = (a[..., 0] * .4 + a[..., 1] * .45 + a[..., 2] * .15); T = [C["ink"], C["brown"], C["tan"], C["sand"], C["white"]]; o = np.zeros_like(a)
    for k, lim in enumerate((0, 60, 120, 175, 225)): o[(g >= lim)] = T[k]
    o[a[..., 3] == 0] = C[fondo]; return Image.fromarray(o)


@lru_cache(None)
def bono8(tipo="pez", w=148, h=88):
    """Papeles del segundo paquete: telefonos | pez | acero."""
    tit, a, b = {"pez": ("BUCKEYE FISH CO.", "sky", "blue"), "telefonos": ("TELEGRAPH CO.", "peach", "orange"), "acero": ("STEEL", "gold", "tan")}[tipo]; c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((4, 4, w - 3, h - 3), outline=C[b], width=2); d.rectangle((8, 8, w - 7, 21), fill=C[b]); texto(c, w // 2 + 1, 11, tit, 8, "white", None, True)
    if tipo == "pez": pega(c, pez("sky", "ice", bigote=False), w // 2 - 29, 30)
    elif tipo == "telefonos": s = reduce(telefono06(), 34, 54); pega(c, s, w // 2 - 17, 25)
    else: [d.rectangle((28 + k * 5, 60 - k * 12, w - 28 - k * 5, 70 - k * 12), fill=C["grey"], outline=C["ink"]) for k in range(3)]
    [d.line((x, y, x + 18, y), fill=C["grey"]) for x in (12, w - 32) for y in (34, 40, 46, 52)]; return contorno(c)


# ============ OBJETOS ============
@lru_cache(None)
def piano8(lazo=False, col="ink"):
    """Piano de cola visto de lado, 92x72."""
    c = capa(94, 74); d = lapiz(c); p = P_(d); a, b = ("coal", "slate") if col == "ink" else (col, "white"); p([(20, 36), (28, 4), (84, 8), (90, 34)], a, "ink"); d.line([(30, 6), (82, 10)], fill=C[b]); p([(8, 38), (90, 36), (90, 50), (8, 52)], a, "ink"); d.line((10, 40, 88, 38), fill=C[b]); p([(2, 44), (22, 43), (22, 50), (2, 51)], "white", "ink"); [d.line((x, 44, x, 48), fill=C["ink"], width=2) for x in (6, 11, 16)]
    [d.polygon([(x, 51), (x + 6, 51), (x + 4, 70), (x + 2, 70)], fill=C[a], outline=C["ink"]) for x in (14, 52, 82)]
    if lazo: d.line((56, 7, 58, 50), fill=C["red"], width=5); d.line((22, 26, 88, 24), fill=C["red"], width=4); [d.ellipse(q, fill=C["red"], outline=C["wine"], width=2) for q in ((42, 0, 57, 12), (57, 0, 72, 12))]; d.ellipse((53, 3, 61, 11), fill=C["blush"], outline=C["ink"])
    return contorno(c)


@lru_cache(None)
def organo8():
    """Órgano de iglesia, demasiado grande para casi todo. 110x120."""
    c = capa(112, 122); d = lapiz(c); d.rectangle((8, 60, 104, 118), fill=C["brown"], outline=C["ink"]); d.rectangle((2, 54, 110, 62), fill=C["tan"], outline=C["ink"])
    for k in range(9): h = (20, 30, 38, 46, 52, 46, 38, 30, 20)[k]; x = 8 + k * 11; d.rectangle((x, 56 - h, x + 8, 54), fill=C["gold"], outline=C["ink"]); d.line((x + 2, 58 - h, x + 2, 52), fill=C["cream"]); d.rectangle((x + 2, 46, x + 6, 48), fill=C["ink"])
    d.rectangle((20, 72, 92, 84), fill=C["white"], outline=C["ink"]); [d.line((x, 73, x, 79), fill=C["ink"], width=2) for x in range(25, 92, 6)]; d.rectangle((16, 84, 96, 90), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 100, x + 14, 112), fill=C["choco"], outline=C["ink"]) for x in (34, 62)]; return contorno(c)


@lru_cache(None)
def sofa8(col="green", luz_="mint", pata="brown", w=98):
    c = capa(w + 2, 54); d = lapiz(c); d.rounded_rectangle((8, 2, w - 7, 34), 9, fill=C[col], outline=C["ink"]); d.arc((14, 6, w - 14, 30), 190, 350, fill=C[luz_], width=2); [d.ellipse((x, 14, x + 3, 17), fill=C["gold"]) for x in range(20, w - 18, 14)]; d.rounded_rectangle((3, 24, w - 2, 44), 6, fill=C[col], outline=C["ink"]); d.line((8, 27, w - 8, 27), fill=C[luz_]); [d.rectangle((x, 44, x + 5, 52), fill=C[pata]) for x in (9, w - 14)]; return contorno(c)


@lru_cache(None)
def comoda8(col="brown", luz_="tan", tir="gold"):
    c = capa(58, 60); d = lapiz(c); d.rectangle((3, 6, 54, 52), fill=C[col], outline=C["ink"]); d.rectangle((0, 2, 57, 7), fill=C[luz_], outline=C["ink"]); [(d.rectangle((7, y, 50, y + 11), outline=C["ink"], fill=C[col]), d.line((8, y + 1, 49, y + 1), fill=C[luz_]), d.rectangle((26, y + 5, 31, y + 7), fill=C[tir])) for y in (10, 24, 38)]; [d.rectangle((x, 52, x + 4, 58), fill=C[col]) for x in (6, 47)]; return contorno(c)


@lru_cache(None)
def lampara8(col="gold"):
    c = capa(40, 96); d = lapiz(c); d.polygon([(8, 4), (30, 4), (38, 30), (1, 30)], fill=C[col], outline=C["ink"]); [d.line((19, 5, 19 + q, 29), fill=C["cream"]) for q in (-10, 0, 10)]; d.rectangle((18, 30, 21, 86), fill=C["tan"]); d.ellipse((8, 84, 31, 93), fill=C["tan"], outline=C["ink"]); return contorno(c)


@lru_cache(None)
def etiqueta8(s="HIPOTECADO", col="red"):
    c = capa(ancho(s) + 20, 26); d = lapiz(c); w = c.width - 2; d.line((6, 0, 10, 10), fill=C["cream"]); d.polygon([(2, 15), (9, 8), (w, 8), (w, 23), (9, 23)], fill=C["cream"], outline=C[col]); d.ellipse((7, 13, 11, 17), fill=C[col]); texto(c, 15, 12, s, 8, col, None); return contorno(c)


@lru_cache(None)
def bandeja8(quedan=3):
    """Bandeja de joyero: tres filas de anillos."""
    c = capa(212, 116); d = lapiz(c); d.rectangle((1, 1, 210, 114), fill=C["brown"], outline=C["ink"]); d.rectangle((7, 7, 204, 108), fill=C["navy"], outline=C["ink"])
    for f in range(3):
        y = 24 + f * 32; d.rectangle((14, y + 11, 198, y + 15), fill=C["ink"])
        if f >= 3 - quedan:
            for k in range(7): x = 28 + k * 26; d.ellipse((x - 7, y - 2, x + 7, y + 13), outline=C["gold"], width=2); d.polygon([(x - 6, y - 4), (x - 3, y - 9), (x + 3, y - 9), (x + 6, y - 4), (x, y + 2)], fill=C["ice"], outline=C["ink"]); d.line((x - 2, y - 7, x, y - 4), fill=C["white"])
    return c


@lru_cache(None)
def guante8():
    """Mano enguantada que señala, 84x40."""
    c = capa(86, 42); d = lapiz(c); p = P_(d); p([(40, 10), (84, 4), (84, 38), (40, 32)], "dusk"); p([(66, 4), (74, 3), (74, 39), (66, 37)], "white"); d.rounded_rectangle((22, 8, 56, 32), 8, fill=C["ink"]); d.rounded_rectangle((1, 11, 34, 18), 3, fill=C["ink"]); [d.rounded_rectangle((18, y, 36, y + 6), 3, fill=C["ink"], outline=C["slate"]) for y in (18, 24)]; d.line((30, 11, 50, 11), fill=C["slate"]); return contorno(c, "slate")


@lru_cache(None)
def bola8(on=True):
    """Bola de cristal en su pie, 78x86."""
    c = capa(80, 88); d = lapiz(c); d.polygon([(18, 84), (62, 84), (52, 66), (28, 66)], fill=C["gold"], outline=C["ink"]); d.ellipse((6, 2, 74, 70), fill=C["sky" if on else "slate"], outline=C["ink"]); d.ellipse((11, 7, 69, 65), fill=C["ice" if on else "grey"]); d.arc((14, 10, 62, 58), 180, 250, fill=C["white"], width=4); return contorno(c)


@lru_cache(None)
def frasco8():
    c = capa(44, 92); d = lapiz(c); d.rectangle((16, 1, 27, 14), fill=C["tan"]); d.rectangle((14, 12, 29, 26), fill=C["brown"]); d.rounded_rectangle((3, 24, 40, 90), 5, fill=C["brown"]); d.line((7, 30, 7, 84), fill=C["tan"], width=2); d.rectangle((3, 42, 40, 78), fill=C["cream"], outline=C["red"]); [texto(c, 22, 48 + k * 11, l, 8, ("red", "ink")[k], None, True) for k, l in enumerate(("TÓN", "ICO"))]; return contorno(c)


@lru_cache(None)
def billete8(w=76, h=38):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["mint"]); d.rectangle((4, 4, w - 3, h - 3), outline=C["green"], width=2); f = foto8(cassie, 24, 26, "mint"); c.alpha_composite(f, (w // 2 - 12, 7)); [texto(c, x, 14, "$", 8, "pine", None) for x in (11, w - 19)]; return contorno(c)


@lru_cache(None)
def lapiz8(ang=40): c = capa(84, 16); d = lapiz(c); d.rectangle((14, 3, 70, 12), fill=C["gold"]); d.line((14, 8, 70, 8), fill=C["sand"]); d.polygon([(14, 3), (14, 12), (2, 8)], fill=C["skin"]); d.polygon([(6, 6), (6, 9), (1, 8)], fill=C["ink"]); d.rectangle((70, 3, 74, 12), fill=C["grey"]); d.rectangle((74, 3, 81, 12), fill=C["blush"]); return gira(contorno(c), ang)


@lru_cache(None)
def saco8(s="$", k=1, col="sand", som="tan"):
    c = saca(s, col, som); return c if k == 1 else amplia(c, k)


@lru_cache(None)
def banquito8(col="cream", som="sand", rot="BANCO"):
    """Banco pequeño, 84x78."""
    c = capa(86, 80); d = lapiz(c); d.rectangle((6, 28, 78, 72), fill=C[col], outline=C["ink"]); d.polygon([(1, 29), (42, 6), (83, 29)], fill=C[som], outline=C["ink"]); d.ellipse((36, 14, 48, 26), fill=C["gold"], outline=C["ink"]); [d.rectangle((x, 32, x + 6, 72), fill=C["white"], outline=C["ink"]) for x in (10, 26, 52, 68)]; d.rectangle((35, 46, 49, 72), fill=C["choco"], outline=C["ink"]); d.rectangle((0, 72, 84, 78), fill=C["grey"], outline=C["ink"]); (d.rectangle((42 - ancho(rot) // 2 - 3, 31, 42 + ancho(rot) // 2 + 2, 42), fill=C["cream"], outline=C["ink"]), texto(c, 43, 33, rot, 8, "wine", None, True)) if rot else None; return contorno(c)


@lru_cache(None)
def libreta8(n="AHORROS", col="green"):
    c = capa(82, 58); d = lapiz(c); d.rectangle((3, 4, 80, 56), fill=C["cream"]); d.rectangle((1, 1, 77, 53), fill=C[col], outline=C["ink"]); d.rectangle((6, 6, 72, 48), outline=C["gold"]); texto(c, 40, 24, n, 8, "gold", None, True); return contorno(c)


def nieve(im, t, n=70, vel=26, seed=1):
    d = lapiz(im); r = random.Random(seed)
    for k in range(n): x, y, v = r.randrange(W), r.randrange(H), r.uniform(.6, 1.3); xx, yy = (x + 9 * math.sin(t * 1.1 + k) - t * 6 * v) % W, (y + t * vel * v) % H; d.rectangle((xx, yy, xx + (v > 1), yy + (v > 1)), fill=C["white"])
    return im


# ============ CASAS Y CALLES ============
def _casa8(d, x, y, w, h, a, b, l, te, v, torre_=1, porche=False):
    """Mansión victoriana de ladrillo con tejado nevado; (x, y) es la esquina inferior izquierda."""
    t = y - h; d.rectangle((x, t, x + w, y), fill=C[a], outline=C["ink"]); d.rectangle((x + w - 9, t + 1, x + w - 1, y), fill=C[b]); d.polygon([(x - 5, t + 1), (x + 12, t - 26), (x + w - 12, t - 26), (x + w + 5, t + 1)], fill=C[te], outline=C["ink"]); d.polygon([(x - 5, t + 1), (x + 1, t - 9), (x + w - 1, t - 9), (x + w + 5, t + 1)], fill=C["white"], outline=C["ink"]); d.line((x + 13, t - 26, x + w - 13, t - 26), fill=C["white"], width=3)
    n = max(2, (w - 8) // 26); s = (w - 12) / n
    for f in range(max(1, (h - 8) // 36)):
        for k in range(n):
            xx = int(x + 8 + s * k + (s - 13) / 2); yy = t + 9 + f * 36; d.rectangle((xx - 2, yy - 2, xx + 15, yy + 22), fill=C[l], outline=C["ink"]); d.rectangle((xx, yy, xx + 13, yy + 20), fill=C[v if (f * 3 + k * 5 + x) % 4 else "navy"]); d.line((xx + 6, yy, xx + 6, yy + 20), fill=C[l]); d.line((xx, yy + 9, xx + 13, yy + 9), fill=C[l]); d.line((xx - 2, yy + 23, xx + 15, yy + 23), fill=C["white"], width=2)
    if torre_:
        tx = x + (w - 30 if torre_ > 0 else 0); d.rectangle((tx, t - 34, tx + 32, y), fill=C[a], outline=C["ink"]); d.rectangle((tx + 24, t - 33, tx + 31, y), fill=C[b]); d.polygon([(tx - 4, t - 33), (tx + 16, t - 78), (tx + 36, t - 33)], fill=C[te], outline=C["ink"]); d.polygon([(tx + 6, t - 54), (tx + 16, t - 78), (tx + 26, t - 54), (tx + 20, t - 58), (tx + 15, t - 52), (tx + 10, t - 58)], fill=C["white"]); d.line((tx + 16, t - 88, tx + 16, t - 78), fill=C["ink"], width=2)
        for yy in range(t - 24, y - 24, 36): d.pieslice((tx + 8, yy - 6, tx + 24, yy + 8), 180, 360, fill=C[l], outline=C["ink"]); d.rectangle((tx + 9, yy, tx + 23, yy + 20), fill=C[v], outline=C["ink"]); d.line((tx + 16, yy, tx + 16, yy + 20), fill=C[l])


@lru_cache(None)
def _euclid(tipo):
    """La avenida de los millonarios nevada, 760 de ancho; la casa de los Chadwick va de x=250 a 420 y su puerta está en x=330."""
    N = tipo == "noche"; im = Image.new("RGBA", (760, H)); g = cielo("noche") if N else degradado([(0, "dusk"), (70, "mag"), (130, "peach")]) if tipo == "tarde" else _gris(); im.paste(g, (0, 0)); im.paste(g, (376, 0)); d = lapiz(im); v = "gold" if tipo != "gris" else "navy"
    for x, w, h, a, b, l, te, to in ((-20, 120, 70, "slate", "coal", "grey", "ink", 1), (122, 104, 84, "wine", "choco", "sand", "coal", -1), (470, 110, 76, "tan", "brown", "cream", "slate", -1), (610, 130, 88, "brown", "choco", "sand", "ink", 1)): _casa8(d, x, 174, w, h, a, b, l, te, v, to)
    _casa8(d, 250, 174, 170, 92, "orange", "brown", "cream", "slate", v, 1); d.rectangle((292, 118, 368, 174), fill=C["cream"], outline=C["ink"]); d.polygon([(286, 119), (330, 100), (374, 119)], fill=C["white"], outline=C["ink"]); d.rectangle((314, 126, 346, 174), fill=C["choco"], outline=C["ink"]); d.rectangle((318, 130, 342, 146), fill=C[v], outline=C["ink"]); d.ellipse((338, 152, 342, 156), fill=C["gold"]); d.rectangle((304, 170, 356, 178), fill=C["ice"], outline=C["ink"])
    for x in (104, 236, 446, 594):          # olmos pelados
        d.line((x, 176, x, 110), fill=C["ink"], width=4); [d.line([(x, 150 - k * 12), (x + s * (20 - k * 3), 128 - k * 14), (x + s * (26 - k * 3), 112 - k * 14)], fill=C["ink"], width=2) for k in range(4) for s in (-1, 1)]; [d.line((x + s * 4, 137 - k * 12, x + s * (19 - k * 3), 126 - k * 14), fill=C["white"]) for k in range(4) for s in (-1, 1)]
    d.rectangle((0, 174, 760, H), fill=C["ice" if N else "white"]); [d.line((x, y, x + 26, y), fill=C["sky" if N else "ice"], width=2) for y in range(180, H, 9) for x in range(-(y * 7 % 40), 760, 58)]; d.line((0, 174, 760, 174), fill=C["ink"]); return im


def euclid(t, tipo="tarde", cam=140, nieva=True): c = int(cl(cam, 0, 376)); im = _euclid(tipo).crop((c, 0, c + W, H)).copy(); return nieve(im, t) if nieva else im


@lru_cache(None)
def via8():
    """La casa de madera de los Bigley, en Ontario, junto a la vía."""
    im = degradado([(0, "sky"), (70, "ice"), (130, "cream")]).copy(); pega(im, montes(4, "mint", None, (20, 40)), -20, 0); d = lapiz(im); r = random.Random(3)
    for k in range(16): x = k * 27 - 10; h = r.randint(44, 74); [d.polygon([(x + 12 - w, 140 - q), (x + 12, 140 - q - h * .5), (x + 12 + w, 140 - q)], fill=C["pine" if k % 2 else "green"]) for q, w in ((0, 14), (h * .28, 11), (h * .55, 7))]
    d.rectangle((0, 138, W, H), fill=C["mint"]); [d.line((x, y, x + 4, y - 3), fill=C["green"]) for x, y in ((r.randrange(W), r.randrange(142, 166)) for _ in range(70))]
    d.rectangle((226, 84, 336, 150), fill=C["tan"], outline=C["ink"]); [d.line((227, y, 335, y), fill=C["brown"]) for y in range(92, 150, 8)]; d.polygon([(216, 86), (244, 50), (318, 50), (346, 86)], fill=C["brown"], outline=C["ink"]); d.rectangle((306, 40, 318, 62), fill=C["red"], outline=C["ink"]); d.rectangle((270, 108, 292, 150), fill=C["choco"], outline=C["ink"]); [(d.rectangle((x, 104, x + 20, 126), fill=C["cream"], outline=C["ink"]), d.rectangle((x + 3, 107, x + 17, 123), fill=C["navy"]), d.line((x + 10, 107, x + 10, 123), fill=C["cream"])) for x in (238, 304)]
    d.rectangle((0, 168, W, 190), fill=C["sand"]); [d.rectangle((x, 172, x + 12, 188), fill=C["brown"], outline=C["ink"]) for x in range(4, W, 22)]; [(d.rectangle((0, y, W, y + 2), fill=C["grey"]), d.line((0, y + 3, W, y + 3), fill=C["ink"])) for y in (174, 183)]; d.rectangle((0, 190, W, H), fill=C["green"]); return im


@lru_cache(None)
def oberlin_(tipo="dia"):
    """Calle mayor de Oberlin: olmos, el banco en medio (puerta en x=192) y la torre de la universidad."""
    N = tipo == "nieve"; im = (_gris() if N else cielo_dia()).copy(); d = lapiz(im); r = random.Random(9); s = "white" if N else "mint"
    d.rectangle((292, 40, 326, 150), fill=C["tan"], outline=C["ink"]); d.polygon([(286, 42), (309, 6), (332, 42)], fill=C["slate"], outline=C["ink"]); d.ellipse((300, 50, 318, 68), fill=C["cream"], outline=C["ink"]); d.line((309, 59, 309, 53), fill=C["ink"]); d.line((309, 59, 314, 61), fill=C["ink"]); d.rectangle((320, 92, 398, 150), fill=C["tan"], outline=C["ink"]); d.polygon([(316, 94), (332, 76), (400, 76), (400, 94)], fill=C["white" if N else "slate"], outline=C["ink"]); [d.rectangle((x, 104, x + 12, 126), fill=C["navy"], outline=C["cream"]) for x in (332, 354, 376)]
    for x, w, a, b in ((-6, 66, "wine", "choco"), (62, 60, "sand", "tan"), (252, 56, "slate", "coal")):
        d.rectangle((x, 96, x + w, 168), fill=C[a], outline=C["ink"]); d.rectangle((x - 2, 91, x + w + 2, 98), fill=C["white" if N else b], outline=C["ink"]); [d.rectangle((xx, 104, xx + 9, 120), fill=C["navy"], outline=C["cream"]) for xx in range(x + 9, x + w - 9, 17)]; d.rectangle((x + 6, 132, x + w - 6, 168), fill=C["ice"], outline=C["ink"]); d.polygon([(x + 2, 132), (x + w - 2, 132), (x + w + 4, 141), (x - 4, 141)], fill=C["red" if a != "wine" else "green"], outline=C["ink"])
    b = amplia(banquito8("cream", "sand", None), 1).resize((118, 108), Image.NEAREST); pega(im, b, 133, 64); d.rectangle((166, 104, 218, 117), fill=C["cream"], outline=C["ink"]); texto(im, 193, 107, "BANCO", 8, "wine", None, True)
    for x in (128, 262):
        d.rectangle((x - 3, 60, x + 3, 172), fill=C["choco"], outline=C["ink"])
        if N: [d.line([(x, 110 - k * 14), (x + q * 22, 84 - k * 14), (x + q * 28, 66 - k * 14)], fill=C["choco"], width=3) for k in range(4) for q in (-1, 1)]
        else: [d.ellipse((x + a - e, y - e, x + a + e, y + e), fill=C[c]) for a, y, e, c in ((-14, 58, 20, "pine"), (14, 56, 21, "pine"), (0, 36, 24, "green"), (-10, 46, 14, "green"), (12, 44, 12, "mint"))]
    d.rectangle((0, 168, W, H), fill=C["white" if N else "tan"]); d.line((0, 168, W, 168), fill=C["ink"]); [d.line((x, y, x + 22, y), fill=C["ice" if N else "brown"]) for y in range(176, H, 9) for x in range(-(y * 5 % 40), W, 52)]; return im


def oberlin(t, tipo="dia"): im = oberlin_(tipo).copy(); return nieve(im, t) if tipo == "nieve" else im


@lru_cache(None)
def quinta8():
    """La casa de Carnegie en Nueva York, con sitio para el coche a la izquierda. La puerta está en x=274."""
    im = degradado([(0, "sky"), (70, "ice"), (140, "cream")]).copy(); pega(im, rascacielos(7, 420, 120, "sky", "ice", (40, 104)), -10, 40); d = lapiz(im); d.rectangle((172, 26, 400, 176), fill=C["brown"], outline=C["ink"]); [d.line((173, y, 399, y), fill=C["choco"]) for y in range(34, 176, 9)]; d.rectangle((166, 18, 400, 28), fill=C["cream"], outline=C["ink"]); d.rectangle((168, 92, 400, 98), fill=C["cream"], outline=C["ink"])
    for x in (184, 218, 312, 350):
        for y in (38, 108): d.rectangle((x, y, x + 24, y + 46), fill=C["cream"], outline=C["ink"]); d.rectangle((x + 4, y + 4, x + 20, y + 42), fill=C["navy"]); d.line((x + 12, y + 4, x + 12, y + 42), fill=C["cream"]); d.line((x + 4, y + 18, x + 20, y + 18), fill=C["cream"])
    d.rectangle((252, 36, 300, 84), fill=C["cream"], outline=C["ink"]); d.rectangle((257, 41, 295, 80), fill=C["gold"]); d.line((276, 41, 276, 80), fill=C["cream"], width=2); d.rectangle((248, 100, 304, 176), fill=C["cream"], outline=C["ink"]); d.pieslice((256, 104, 296, 140), 180, 360, fill=C["gold"], outline=C["ink"]); d.rectangle((258, 122, 294, 176), fill=C["choco"], outline=C["ink"]); d.line((276, 122, 276, 176), fill=C["ink"]); [d.ellipse((x, 148, x + 3, 151), fill=C["gold"]) for x in (271, 279)]
    [d.rectangle((248 - k * 5, 170 + k * 5, 304 + k * 5, 176 + k * 5), fill=C["ice"], outline=C["ink"]) for k in range(3)]; d.rectangle((0, 186, W, H), fill=C["grey"]); d.line((0, 186, W, 186), fill=C["ink"]); [d.line((x, 187, x - 12, H), fill=C["slate"]) for x in range(0, W + 20, 36)]; return im


# ============ INTERIORES ============
@lru_cache(None)
def salon8(k=1):
    """El salón de los Chadwick: 0 como estaba, 1 como lo dejó ella."""
    a, b, z = (("pine", "green", "tan"), ("wine", "mag", "gold"))[k]; im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im); [d.line((x, 8, x, 142), fill=C[b]) for x in range(6, W, 12)] if not k else [d.polygon([(x, y - 5), (x + 4, y), (x, y + 5), (x - 4, y)], fill=C[b]) for y in range(16, 142, 18) for x in range(10 + (y // 18 % 2) * 13, W, 26)]
    d.rectangle((0, 0, W, 8), fill=C[z], outline=C["ink"]); d.rectangle((0, 142, W, 150), fill=C[z], outline=C["ink"]); d.rectangle((0, 150, W, H), fill=C["brown"]); [d.line((192 + (x - 192) * .8, 151, 192 + (x - 192) * 1.7, H), fill=C["choco"]) for x in range(-40, W + 60, 32)]; d.ellipse((60, 160, 324, 208), fill=C["red" if k else "slate"], outline=C[z], width=2)
    d.rectangle((160, 24, 224, 104), fill=C["cream" if k else "brown"], outline=C["ink"]); v = cielo("noche").crop((40, 10, 96, 82)); im.paste(v, (164, 28)); d = lapiz(im); d.line((192, 28, 192, 100), fill=C["cream" if k else "brown"], width=2); [d.polygon([(x, 18), (x + 18 * s, 18), (x + 10 * s, 64), (x + 16 * s, 124), (x, 124)], fill=C["gold" if k else "slate"], outline=C["ink"]) for x, s in ((150, 1), (234, -1))]; return im


def muebles8(im, k=1, quita=0.0):
    """Los muebles viejos (0) o los nuevos (1); quita 0-1 los levanta hacia el techo."""
    A = ((sofa8("slate", "grey"), 24, 122), (comoda8("choco", "brown", "grey"), 264, 116), (lampara8("sand"), 336, 82)) if not k else ((sofa8("red", "blush", "gold", 112), 16, 122), (comoda8("cream", "white"), 262, 116), (lampara8("mint"), 334, 82))
    for j, (s, x, y) in enumerate(A): pega(im, s, x, y - 210 * cl(quita * 1.6 - j * .3))
    return im


@lru_cache(None)
def gabinete8():
    """El gabinete de la vidente: cortinas, estrellas y mesa redonda."""
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); r = random.Random(6)
    for x in range(0, W, 16): d.rectangle((x, 0, x + 8, 190), fill=C["dusk"]); d.line((x + 8, 0, x + 8, 190), fill=C["mag"])
    im = luz(im, 192, 96, 110, "ink", 180); d = lapiz(im)
    for _ in range(26): x, y = r.randrange(W), r.randrange(12, 120); d.point([(x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill=C["gold"])
    d.pieslice((-60, -70, 90, 60), 0, 90, fill=C["wine"], outline=C["gold"], width=2); d.pieslice((294, -70, 444, 60), 90, 180, fill=C["wine"], outline=C["gold"], width=2); return im


def mesa_red(im, y=164, col="mag", luz_="blush", x=192, r=150):
    d = lapiz(im); d.ellipse((x - r, y - 14, x + r, y + 24), fill=C[col], outline=C["ink"]); d.rectangle((x - r, y + 5, x + r, H), fill=C[col]); d.arc((x - r + 6, y - 11, x + r - 6, y + 20), 180, 360, fill=C[luz_], width=2); [d.line((q, y + 22, q + 6, H), fill=C["gold"]) for q in range(x - r + 6, x + r, 14)]; return im


@lru_cache(None)
def despacho8(tipo="banco"):
    """Despachos: banco (azul, con ventana), abogados (madera), agentes (gris), oberlin (verde)."""
    a, b, z = dict(banco=("navy", "blue", "gold"), abogados=("choco", "brown", "tan"), agentes=("slate", "grey", "ice"), oberlin=("pine", "green", "sand"))[tipo]; im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im)
    if tipo == "abogados": im.paste(estantes().crop((60, 0, 60 + W, 150)), (0, 0)); d = lapiz(im); d.rectangle((120, 0, 264, 150), fill=C["choco"], outline=C["ink"]); [d.rectangle((x, 10, x + 42, 140), outline=C["brown"], width=2) for x in (126, 171, 216)]
    else: [d.rectangle((x, 12, x + 40, 138), outline=C[b]) for x in range(4, W, 48)]
    d.rectangle((0, 0, W, 6), fill=C[z]); d.rectangle((0, 146, W, 152), fill=C[z], outline=C["ink"]); d.rectangle((0, 152, W, H), fill=C["choco"])
    if tipo in ("banco", "oberlin"):
        d.rectangle((150, 20, 234, 112), fill=C["brown"], outline=C["ink"]); v = degradado([(0, "slate"), (60, "grey"), (90, "ice")], 76, 84).copy(); dv = lapiz(v); [dv.rectangle((x, 60 - h, x + 12, 84), fill=C["slate"]) for x, h in ((2, 14), (18, 26), (34, 8), (50, 20), (64, 12))]; [dv.line((x, 60 - h, x + 12, 60 - h), fill=C["white"], width=2) for x, h in ((2, 14), (18, 26), (34, 8), (50, 20), (64, 12))]; im.paste(v, (154, 24)); d = lapiz(im); d.line((192, 24, 192, 108), fill=C["brown"], width=3); d.line((154, 62, 230, 62), fill=C["brown"], width=2)
    return im


@lru_cache(None)
def recibidor8():
    """El vestíbulo de Carnegie: escalera, reloj de pie, helecho y dos sillas."""
    im = Image.new("RGBA", (W, H), C["tan"]); d = lapiz(im); [d.rectangle((x, 16, x + 44, 126), outline=C["sand"], width=2) for x in range(8, W, 54)]; d.rectangle((0, 0, W, 8), fill=C["cream"], outline=C["ink"]); d.rectangle((0, 132, W, 158), fill=C["brown"], outline=C["ink"]); [(d.rectangle((x + (y // 14 % 2) * 20, y, x + 19 + (y // 14 % 2) * 20, y + 13), fill=C["cream"])) for y in range(158, H, 14) for x in range(-20, W, 40)]; d.line((0, 158, W, 158), fill=C["ink"])
    for k in range(8): x, y = 236 + k * 20, 158 - k * 17; d.rectangle((x, y, W, y + 18), fill=C["choco"], outline=C["ink"]); d.rectangle((x - 2, y - 2, x + 20, y + 3), fill=C["red"], outline=C["ink"]); d.line((x + 8, y - 2, x + 8, y - 36), fill=C["cream"], width=2)
    d.line((232, 118, 392, -18), fill=C["gold"], width=4); d.rectangle((52, 34, 86, 158), fill=C["brown"], outline=C["ink"]); d.polygon([(48, 35), (69, 18), (90, 35)], fill=C["brown"], outline=C["ink"]); d.rectangle((58, 78, 80, 142), fill=C["ink"]); d.rectangle((8, 134, 30, 158), fill=C["blue"], outline=C["ink"]); [d.line([(19, 134), (19 + q, 108 - abs(q) // 3), (19 + q * 1.5, 116)], fill=C["green"], width=3) for q in (-16, -8, 0, 8, 16)]; return im


@lru_cache(None)
def sala8():
    """Tribunal federal de Cleveland: madera, escudo de barras y banderas."""
    im = tribunal().copy(); d = lapiz(im); d.polygon([(172, 18), (212, 18), (212, 46), (192, 66), (172, 46)], fill=C["white"], outline=C["ink"]); [d.rectangle((x, 32, x + 3, 50 + (8 if 180 < x < 200 else 0)), fill=C["red"]) for x in range(175, 210, 8)]; d.rectangle((173, 19, 211, 31), fill=C["blue"]); [d.point((x, y), fill=C["white"]) for x in range(177, 210, 6) for y in (22, 27)]
    for x, s in ((146, -1), (238, 1)): d.line((x, 14, x, 110), fill=C["gold"], width=3); d.polygon([(x, 20), (x + 26 * s, 26), (x + 22 * s, 80), (x + 8 * s, 92), (x, 84)], fill=C["red"], outline=C["ink"]); [d.line((x + (3 + q) * s, 40 + q // 2, x + q * s, 84), fill=C["white"], width=2) for q in (4, 12, 18)]; d.polygon([(x, 20), (x + 26 * s, 26), (x + 25 * s, 44), (x, 40)], fill=C["blue"], outline=C["ink"])
    return im


@lru_cache(None)
def _biblio8():
    im = cielo("noche").copy(); d = lapiz(im); d.rectangle((62, 70, 322, 172), fill=C["sand"], outline=C["ink"]); d.rectangle((54, 62, 330, 72), fill=C["cream"], outline=C["ink"]); d.polygon([(142, 63), (192, 30), (242, 63)], fill=C["cream"], outline=C["ink"]); [d.rectangle((x, 74, x + 9, 172), fill=C["cream"], outline=C["ink"]) for x in (146, 166, 210, 230)]; d.pieslice((178, 112, 206, 140), 180, 360, fill=C["gold"]); d.rectangle((178, 126, 206, 172), fill=C["gold"], outline=C["ink"]); d.rectangle((0, 172, W, H), fill=C["ice"]); [d.rectangle((140 - k * 6, 172 + k * 5, 244 + k * 6, 177 + k * 5), fill=C["grey"], outline=C["ink"]) for k in range(3)]; d.line((54, 61, 330, 61), fill=C["white"], width=2); return im


def biblioteca8(t, luces=6):
    """La biblioteca de noche; luces 0-6 enciende las ventanas una a una."""
    im = _biblio8().copy(); d = lapiz(im)
    for k, x in enumerate((74, 98, 122, 248, 272, 296)):
        d.pieslice((x, 84, x + 16, 100), 180, 360, fill=C["gold" if k < luces else "navy"], outline=C["ink"]); d.rectangle((x, 92, x + 16, 152), fill=C["gold" if k < luces else "navy"], outline=C["ink"]); d.line((x + 8, 85, x + 8, 152), fill=C["brown"]); [d.rectangle((x + 2 + j * 4, y, x + 4 + j * 4, y + 8), fill=C[("wine", "green", "blue")[(j + y) % 3]]) for y in (106, 122, 138) for j in range(4) if j != 1 or k % 2] if k < luces else None
    return nieve(im, t, 50, 18)


@lru_cache(None)
def alcoba8():
    """Habitación del hotel, con la cama de frente en el centro."""
    im = pared("navy", "blue").copy(); d = lapiz(im); d.rectangle((0, 0, W, 6), fill=C["gold"]); d.rounded_rectangle((112, 44, 272, 130), 12, fill=C["brown"], outline=C["ink"]); d.rounded_rectangle((120, 52, 264, 126), 8, outline=C["gold"], width=2); d.rounded_rectangle((132, 84, 252, 122), 10, fill=C["white"], outline=C["ink"]); return im


def colcha8(im):
    d = lapiz(im); d.polygon([(112, 124), (272, 124), (292, H), (92, H)], fill=C["red"], outline=C["ink"]); d.polygon([(110, 118), (274, 118), (278, 134), (106, 134)], fill=C["white"], outline=C["ink"]); [d.line((q, 135, 192 + (q - 192) * 1.24, H), fill=C["wine"]) for q in range(120, 270, 18)]; [d.line((104 - (y - 150) // 8, y, 280 + (y - 150) // 8, y), fill=C["wine"]) for y in range(150, H, 18)]; return im


@lru_cache(None)
def teatro8():
    """Agencia de teatro: carteles, bombillas y un escenario pequeño."""
    im = pared("wine", "mag").copy(); d = lapiz(im)
    for x, s, a in ((14, "HAMLET", "navy"), (76, "LA DIVA", "green")): d.rectangle((x, 26, x + 56, 104), fill=C["cream"], outline=C["ink"]); d.rectangle((x + 4, 30, x + 52, 82), fill=C[a]); d.ellipse((x + 18, 40, x + 38, 62), fill=C["skin"]); d.pieslice((x + 10, 58, x + 46, 100), 180, 360, fill=C["red"]); d.rectangle((x + 4, 82, x + 52, 100), fill=C["cream"]); texto(im, x + 29, 88, s[:7], 8, "wine", None, True)
    d.rectangle((148, 0, W, 176), fill=C["ink"], outline=C["gold"], width=3); [d.rectangle((x, 3, x + 9, 170), fill=C["red"]) for x in range(152, 196, 11)]; [d.rectangle((x, 3, x + 9, 170), fill=C["red"]) for x in range(340, W, 11)]; [d.pieslice((x, -14, x + 40, 24), 0, 180, fill=C["red"], outline=C["gold"], width=2) for x in range(150, W, 40)]; d.rectangle((150, 166, W, H), fill=C["brown"], outline=C["ink"]); [d.line((x, 172, x, H), fill=C["choco"]) for x in range(160, W, 22)]; return im


@lru_cache(None)
def pasillo8():
    """Pasillo de la cárcel del condado."""
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.rectangle((x + (y // 14 % 2) * 14, y, x + 27 + (y // 14 % 2) * 14, y + 13), outline=C["coal"]) for y in range(0, 168, 14) for x in range(-28, W, 28)]; d.rectangle((0, 168, W, H), fill=C["coal"]); d.rectangle((196, 14, 372, 168), fill=C["ink"], outline=C["coal"], width=3); d.rectangle((326, 30, 356, 62), fill=C["sky"]); [d.line((x, 30, x, 62), fill=C["ink"], width=2) for x in (334, 342, 350)]; return im


def reja8(im, x0=196, x1=372, y0=14, y1=168):
    d = lapiz(im); [(d.line((x, y0, x, y1), fill=C["grey"], width=3), d.line((x + 2, y0, x + 2, y1), fill=C["ink"])) for x in range(x0 + 8, x1, 18)]; [d.rectangle((x0, y, x1, y + 4), fill=C["grey"], outline=C["ink"]) for y in (y0 + 26, y1 - 40)]; return im


@lru_cache(None)
def fabrica8():
    """Altos hornos de Pittsburgh al rojo."""
    im = degradado([(0, "ink"), (60, "wine"), (130, "orange"), (170, "gold")]).copy(); d = lapiz(im)
    for x, h in ((10, 96), (44, 120), (300, 126), (340, 100)): d.rectangle((x, 172 - h, x + 18, 172), fill=C["ink"]); d.rectangle((x - 2, 172 - h - 4, x + 20, 172 - h + 2), fill=C["coal"])
    d.polygon([(0, 172), (0, 126), (30, 112), (30, 126), (60, 112), (60, 126), (90, 112), (90, 172)], fill=C["coal"]); d.polygon([(290, 172), (290, 130), (320, 116), (320, 130), (350, 116), (350, 130), (384, 114), (384, 172)], fill=C["coal"]); [d.rectangle((x, 142, x + 8, 152), fill=C["gold"]) for x in (10, 28, 46, 64, 304, 322, 340, 358)]; d.rectangle((0, 170, W, H), fill=C["ink"]); return im
