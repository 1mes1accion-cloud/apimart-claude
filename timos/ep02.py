"""Episodio 2: El país que no existía (Gregor MacGregor y Poyais).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep02.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from epoca import *

M = Montaje(f"{AQUI}/episodios/02-poyais.md", pausas={7: 3.9, 62: 2.6, 92: 1.9}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None, sombrero=True):
    pega(im, retrato(quien, q5(boca(n, t)) if n is not None else 0, "guiño" if guino else parpadeo(t, len(quien) * .3) if ojos is None else ojos, mira, gesto, sombrero), x, y)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False, juez=False):
    sp = busto("anfitrion", boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto); pega(im, con_peluca(sp) if juez else sp, x, y)


def anda(q, t, v=9, **k): return figura(q, "anda", int(t * v) % 4, **k)


def marco(sp, w, h, fondo="wine", col="gold"):
    c = capa(w + 14, h + 14); d = lapiz(c); d.rectangle((1, 1, w + 12, h + 12), fill=C[col]); d.rectangle((4, 4, w + 9, h + 9), outline=C["sand"]); v = Image.new("RGBA", (w, h), C[fondo]); pega(v, sp, (w - sp.width) // 2, h - sp.height if sp.height <= h else 3); c.paste(v, (7, 7)); return contorno(c)


def casilla(im, x, y, sp, s, t, t0, w=60, h=46):
    """Hueco de inventario que se llena en t0."""
    d = lapiz(im); d.rectangle((x, y, x + w, y + h), fill=C["ink"], outline=C["gold" if t > t0 else "slate"], width=2)
    if t > t0: e = sale(t - t0, .2); v = sp if e >= 1 else sp.resize((max(1, int(sp.width * e)), max(1, int(sp.height * e))), Image.NEAREST); pega(im, v, x + w // 2 + 1 - v.width // 2, y + h // 2 - 5 - v.height // 2); texto(im, x + w // 2 + 1, y + h - 11, s, 8, "white", None, True)


# ============ 1. EL GANCHO ============
@lru_cache(None)
def cityta(): return edificio("cupula").resize((29, 38), Image.NEAREST)


def s_vende(t):
    im = mapa_costa(False, False).copy(); v = cuando(0, "vendió un") + .15; h = .1
    if t > v: e = rebote(t - v, .5); pega(im, trozo_poyais(), 149, 69 - 26 * (1 - e))
    for k, (s, w, sp) in enumerate((("CAPITAL", "capital", cityta()), ("BANDERA", "bandera", ensena(int(t * 10) % 12, 30, 19)), ("TROPAS", "ejército", figura("inglés").crop((8, 0, 46, 38))), ("MONEDA", "moneda", moneda(9, math.cos(t * 5))))):
        if t > cuando(0, "Con su"): casilla(im, 14 + k * 64, 14 + 0 * k, sp, s, t, cuando(0, w))
    cae(im, cartel(), t, v + .35, 190, 74)
    cara(im, "macgregor", 278, 216 - 134 * sale(t - h, .4) if t > h else 220, t, gesto="pillo", mira=-1 if t < cuando(0, "moneda") else 0, guino=t > fin(0) - .3)
    return tiembla(im, t, v + .57)


son(.1, "zas"); son(cuando(0, "vendió un") + .2, "pop"); son(cuando(0, "vendió un") + .72, "golpe"); [son(cuando(0, w), "moneda" if w == "moneda" else "pop") for w in ("capital", "bandera", "ejército", "moneda")]


def s_noexiste(t):
    n = cuando(1, "no exist"); im = mapa_costa(False, False).copy(); d = lapiz(im); q = t - n
    if q > 0:
        d.polygon(POYAIS, fill=C["ink"], outline=C["wine"]); texto(im, 208, 98, "?", 24, "gold", centro=True, sombra="wine"); g = trozo_poyais(); pega(im, gira(g, -50 * q), 150 + 10 * q, 70 + 260 * q * q)
        pega(im, gira(cartel(), 40 * q), 114, 56 + 300 * q * q)
    else: pega(im, trozo_poyais(), 149 + (2 * math.sin(t * 60) if t > n - .35 else 0), 69); pega(im, cartel(), 190 - 82, 74)
    cara(im, "macgregor", 278, 82, t, gesto="pillo" if q < 0 else "susto", mira=-1); return tiembla(im, t, n)


son(cuando(1, "no exist"), "caida", 1.2)


@lru_cache(None)
def gorro_vuelto(): return bicornio_(2).transpose(Image.FLIP_TOP_BOTTOM)


def s_ahorros(t):
    im = giro(t, "navy", "blue"); a = ini(2)
    for k in range(26):
        q = (t - a + .25 - k * .085) / .62
        if 0 < q < 1: lado = -1 if k % 2 else 1; x = 192 + lado * (150 - 118 * q); pega(im, moneda(6, math.cos(t * 9 + k)), x - 7, 118 - 96 * math.sin(math.pi * q) * .8 - 10 + 16 * q)
    pega(im, gorro_vuelto(), 192 - 117, 106 + 2 * math.sin(t * 14)); texto(im, 192, 26, "SUS AHORROS", 24, "gold", centro=True, sombra="ink")
    for k, sp in enumerate((figura("c1", "senala", brazo=8), mujer(), figura("c3", "senala", brazo=6, izq=True), figura("hastie", "senala", brazo=10, izq=True))): pega(im, sp, (4, 40, 292, 330)[k], 112 - 3 * abs(math.sin(t * 6 + k)))
    return im


[son(ini(2) + .1 + k * .3, "moneda", .6) for k in range(8)]


def boya(txt, izq=False):
    c = capa(ancho(txt) + 26, 54); d = lapiz(c); w = c.width - 4; d.rectangle((w // 2 - 2, 14, w // 2 + 2, 44), fill=C["brown"]); d.polygon([(2, 3), (w - 12, 3), (w, 12), (w - 12, 21), (2, 21)], fill=C["sand"]); d.rectangle((2, 3, w - 12, 4), fill=C["cream"]); texto(c, 8, 9, txt, 8, "wine", None); d.ellipse((w // 2 - 14, 38, w // 2 + 14, 52), fill=C["red"]); d.rectangle((w // 2 - 14, 44, w // 2 + 14, 47), fill=C["cream"]); return contorno(c)


def s_zarpan(t):
    im = alta_mar(t, "ocaso"); u = t - ini(3); x = -150 + 62 * u; y = 38 + 3 * math.sin(t * 2.2); pega(im, velero(), x, y); espuma(im, x + 14, y + 134, t, 140); d = lapiz(im); v = cuando(3, "irse")
    if t > v: pega(im, boya("POYAIS"), 300 + 120 * (1 - sale(t - v, .5)), 140 + 3 * math.sin(t * 2.6 + 1))
    entra(im, placa("250 PERSONAS", "ink", "gold", t=16), t, cuando(3, "doscientas"), 14, 10, -240); return im


son(cuando(3, "doscientas"), "zas"); son(ini(3), "ola"); son(ini(3) + 1.6, "gaviota"); son(cuando(3, "irse"), "pop")


@lru_cache(None)
def pared(a="wine", b="mag"):
    im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im)
    for y in range(0, 150, 14):
        for x in range((y // 14 % 2) * 8, W, 16): d.point([(x, y + 3), (x - 1, y + 4), (x + 1, y + 4), (x, y + 5)], fill=C[b])
    d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["gold"]); d.line((0, 153, W, 153), fill=C["tan"]); [d.rectangle((x, 160, x + 44, 212), outline=C["brown"]) for x in range(6, W, 54)]; return im


@lru_cache(None)
def ingenuos():
    c = capa(128, 100); [pega(c, sp, x, y) for sp, x, y in ((figura("c2"), 0, 28), (mujer("blue", "sky"), 28, 28), (figura("hastie"), 56, 28), (crio(), 46, 54), (figura("c3", izq=True), 80, 28))]; return c


def s_siempre(t):
    im = pared().copy(); a, b = cuando(4, "un timador"), cuando(4, "un montón")
    c0 = ini(4) + .1; pega(im, marco(retrato("macgregor", 0, parpadeo(t), 0, "pillo"), 126, 106, "blue"), 33, 12 - 150 * (1 - rebote(t - c0, .5)))
    if t > a: entra(im, placa("EL TIMADOR GENIAL", "ink", "gold"), t, a, 34, 134, 0, 90)
    if t > b: pega(im, marco(ingenuos(), 128, 104, "pine"), 206, 12 - 150 * (1 - rebote(t - b, .5))); entra(im, placa("LOS INGENUOS", "ink", "gold"), t, b + .4, 226, 134, 0, 90); [texto(im, 230 + k * 36, 26 + 3 * math.sin(t * 5 + k), "?", 8, "gold") for k in range(3) if t > b + .5]
    return im


son(ini(4) + .3, "golpe", .7); son(cuando(4, "un timador"), "pop"); son(cuando(4, "un montón") + .2, "golpe", .7)


@lru_cache(None)
def estantes():
    im = Image.new("RGBA", (760, H), C["ink"]); d = lapiz(im); r = random.Random(5)
    for x in range(0, 760, 96):
        d.rectangle((x, 0, x + 6, 190), fill=C["brown"]); d.line((x + 1, 0, x + 1, 190), fill=C["tan"])
        for y in (44, 90, 136, 182):
            d.rectangle((x, y, x + 96, y + 5), fill=C["brown"]); d.line((x, y, x + 96, y), fill=C["tan"]); xx = x + 9
            while xx < x + 84:
                w = r.choice((8, 10, 24, 30)); h = r.randint(26, 36); w = min(w, x + 92 - xx); c = r.choice(("wine", "pine", "navy", "sand", "tan", "slate")); d.rectangle((xx, y - h, xx + w - 2, y - 1), fill=C[c]); d.line((xx, y - h, xx, y - 1), fill=C["cream" if c in ("sand", "tan") else "grey"])
                if w > 20: d.rectangle((xx + 5, y - h + 8, xx + w - 8, y - h + 15), fill=C["cream"])
                else: d.line((xx + 2, y - h + 5, xx + w - 4, y - h + 5), fill=C["gold"])
                xx += w
    d.rectangle((0, 188, 760, H), fill=C["choco"]); d.line((0, 188, 760, 188), fill=C["brown"]); return im


def s_archivo(t):
    u = t - cuando(4, "Pero"); im = capa(); pega(im, estantes(), -30 - 55 * u, 0); x = 130 + 14 * u; p = persona("anfitrion", "anda", int(t * 8)); pega(im, p, x, 117); d = lapiz(im); lx, ly = x + 48, 146 + (int(t * 8) % 2); d.line((x + 34, 142, lx, ly), fill=C["blue"], width=4); d.rectangle((lx - 4, ly, lx + 5, ly + 12), fill=C["gold"], outline=C["ink"]); d.rectangle((lx - 1, ly + 3, lx + 2, ly + 9), fill=C["white"]); return luz(im, lx, ly, 74 + 2 * math.sin(t * 11), "ink", 90)


[son(cuando(4, "Pero") + k * .25, "paso", .8) for k in range(12)]


GUIA = ["SKETCH", "OF THE", "MOSQUITO", "SHORE"]; RELATO = ["NARRATIVE", "OF A", "VOYAGE", "TO POYAIS"]


def s_fuentes(t):
    im = escritorio().copy(); llama(im, 28, 14, t); a, b = ini(5) + .15, cuando(5, "Y al relato") + .1; e = cuando(5, "hizo")
    if t > a: g = gira(libro(GUIA, "pine", 92, 116, "1822"), 5); pega(im, g, 74, 26 - 170 * (1 - rebote(t - a, .5)))
    if t > b: g = gira(libro(RELATO, "wine", 92, 116, "1823"), -6); pega(im, g, 206, 28 - 170 * (1 - rebote(t - b, .5)))
    entra(im, placa("EL FOLLETO", "ink", "gold"), t, a + .6, 84, 160, 0, 60); entra(im, placa("EL VIAJERO", "ink", "gold"), t, e, 216, 160, 0, 60); return im


son(ini(5) + .35, "golpe", .8); son(cuando(5, "Y al relato") + .3, "golpe", .8)


def pieza_puzle(col, luz_, macho):
    c = capa(110, 84); d = lapiz(c)
    if macho: d.rectangle((26, 2, 106, 80), fill=C[col]); d.rectangle((4, 28, 30, 54), fill=C[col]); d.line((26, 2, 106, 2), fill=C[luz_], width=2); d.line((4, 28, 26, 28), fill=C[luz_], width=2)
    else: d.rectangle((2, 2, 84, 80), fill=C[col]); d.line((2, 2, 84, 2), fill=C[luz_], width=2); d.line((2, 2, 2, 80), fill=C[luz_], width=2); d.ellipse((58, 28, 86, 56), fill=(0, 0, 0, 0)); d.rectangle((74, 34, 90, 50), fill=(0, 0, 0, 0))
    return contorno(c)


def encaje(im, t, t0, fin_=9e9):
    """Dos piezas que se empujan y no encajan."""
    q = t - t0; g = 26 * abs(math.cos(q * 5.2)) * (1 if q < 1.2 else 1.6) if q > 0 else 40; r = 4 * math.sin(q * 40) if q > 0 and g < 6 else 0; a = pieza_puzle("gold", "cream", False); b = pieza_puzle("red", "blush", True); texto(a, 32, 36, "1822", 8, "ink", None, True); texto(b, 70, 36, "HOY", 8, "white", None, True); pega(im, a, 98 - g, 50 + r); pega(im, b, 176 + g, 50 - r)
    if q > 0 and g < 7: d = lapiz(im); [d.line((184 + 18 * math.cos(k), 92 + 18 * math.sin(k), 184 + 30 * math.cos(k), 92 + 30 * math.sin(k)), fill=C["white"], width=2) for k in range(0, 7)]


def s_noencaja(t): im = giro(t, "dusk", "navy"); encaje(im, t, ini(6) + .1); return im


[son(ini(6) + .1 + (math.pi / 2 + k * math.pi) / 5.2, "maza", .6) for k in range(3)]


def s_juez(t):
    im = tribunal().copy(); a, b = cuando(7, "Y esta"), cuando(7, "eres"); u = sale(t - ini(7) + .1, .35); presentador(im, 132, 12 + 90 * (1 - u), t, 7, mira=0, juez=t > a - .1, guino=t > b + .5); estrado(im)
    if t > a: h = t - b; ang = 38 if h < -.12 else 0; pega(im, maza(-ang), 220, 54 + (0 if ang == 0 else -16))
    if t > b: texto(im, 66, 40, "EL JUEZ", 16, "cream", centro=True, sombra="ink"); texto(im, 66, 64, "ERES TÚ", 16, "gold", centro=True, sombra="ink"); d = lapiz(im); q = t - b; [d.line((248 + 26 * math.cos(k), 112 + 12 * math.sin(k), 248 + 38 * math.cos(k), 112 + 18 * math.sin(k)), fill=C["white"], width=2) for k in range(7)] if q < .25 else None
    return tiembla(im, t, b)


son(cuando(7, "Y esta"), "pop"); son(cuando(7, "eres"), "maza", 1.5)


def s_titulo(t):
    q = t - fin(7) - .3; im = giro(t, "navy", "dusk", 6); d = lapiz(im); d.rectangle((0, 0, W, 16), fill=C["ink"]); d.line((0, 17, W, 17), fill=C["gold"]); x = -260 * (1 - sale(q, .35)); texto(im, 22 + x, 44, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22 - x * 1.5, 76, "DE UN TIMO", 24, "gold", sombra="wine")
    pega(im, busto("anfitrion", 0, "guiño" if q > 2.3 else parpadeo(t), 0, "pillo"), 262, 184 - 132 * sale(q - .1, .4)); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"])
    if q > .8: entra(im, placa("EPISODIO 2", "ink", "gold"), t, fin(7) + 1.1, 22, 116, 0, 90); texto(im, 23, 140, "EL PAÍS"[:int((q - .8) * 30)], 8, "white"); texto(im, 23, 154, "QUE NO EXISTÍA"[:max(0, int((q - 1.2) * 30))], 8, "white")
    return im


son(fin(7) + .3, "zas", 1.3); son(fin(7) + 1.1, "moneda"); son(fin(7) + 2.6, "brillo")
P += [(0, 0, s_vende), (1, 0, s_noexiste), (2, 0, s_ahorros), (3, 0, s_zarpan), (4, 0, s_siempre), (4, "Pero", s_archivo), (5, 0, s_fuentes), (6, 0, s_noencaja), (7, 0, s_juez), (7, (.3,), s_titulo)]


# ============ 2. EL GENERAL ============
@lru_cache(None)
def tierras_altas():
    im = degradado([(0, "sky"), (60, "ice"), (120, "cream")]); pega(im, montes(5, "slate", "ice", (60, 100)), -120, 20); pega(im, montes(9, "dusk", None, (40, 74)), -40, 34); d = lapiz(im); d.rectangle((0, 142, W, H), fill=C["blue"]); [d.line((x, y, x + 14, y), fill=C["sky"]) for x, y in ((k * 47 % W, 146 + k * 7 % 40) for k in range(26))]
    pega(im, follaje(4, 420, 60, "green", "mint", 14), -10, 168); return im


@lru_cache(None)
def medalla(): c = capa(30, 46); d = lapiz(c); d.polygon([(6, 1), (14, 1), (18, 22), (12, 24)], fill=C["red"]); d.polygon([(23, 1), (15, 1), (11, 22), (17, 24)], fill=C["wine"]); d.ellipse((4, 20, 25, 42), fill=C["gold"]); d.ellipse((8, 24, 21, 38), outline=C["sand"], width=2); return contorno(c)


def s_general(t):
    im = tierras_altas().copy(); g = cuando(8, "era general"); cara(im, "macgregor", 26, 216 - 136 * sale(t - ini(8) + .1, .35), t, gesto="firme", mira=1 if t < g else 0); p = capa(178, 116); d = lapiz(p); d.rectangle((1, 1, 176, 114), fill=C["ink"], outline=C["gold"], width=2); texto(p, 88, 11, "GREGOR MACGREGOR", 8, "gold", None, True); d.line((10, 24, 166, 24), fill=C["slate"])
    for k, (s, v, c, w) in enumerate((("ESCOCÉS", 10, "sky", "escocés"), ("VALOR", 7, "mint", "Y tenía"), ("LABIA", 10, "gold", "algo"))):
        if t > cuando(8, w): barra(p, 12, 34 + k * 16, s, min(v, int((t - cuando(8, w)) * 22)), c, 10, 84)
    pega(im, p, 184 + 210 * (1 - sale(t - ini(8), .4)), 22)
    if t > g: pega(im, medalla(), 192, 101 + 2 * math.sin(t * 4)); texto(im, 292, 104, "GENERAL", 16, "white", centro=True); sella(im, "DE VERDAD", t, g + .45, 296, 152, "green", 5)
    return im


son(ini(8), "zas"); [son(cuando(8, w), "pop", .7) for w in ("escocés", "Y tenía", "algo")]; son(cuando(8, "era general"), "brillo"); son(cuando(8, "era general") + .5, "sello", 1.4)
barquito = lru_cache(None)(lambda: velero().resize((57, 42), Image.NEAREST))


@lru_cache(None)
def espadas():
    c = capa(60, 60); d = lapiz(c)
    for s in (1, -1): X = lambda x: x if s > 0 else 59 - x; d.line((X(8), 6, X(42), 44), fill=C["ice"], width=4); d.line((X(9), 9, X(41), 45), fill=C["grey"]); d.line((X(32), 46, X(46), 34), fill=C["gold"], width=4); d.line((X(42), 44, X(50), 53), fill=C["brown"], width=4)
    return contorno(c)


def s_oceano(t):
    im = mapa_atlantico().copy(); a = ini(9) + .1; k = cl((t - a) / 2.0); k = k * k * (3 - 2 * k); L = [(302, 40), (270, 74), (230, 104), (180, 128), (122, 150)]; x, y = ruta(im, L, k); pega(im, barquito().transpose(Image.FLIP_LEFT_RIGHT), x - 28, y - 40 + 2 * math.sin(t * 5)) if k < 1 else None
    texto(im, 296, 74, "ESCOCIA", 8, "wine", "cream", True); v = cuando(9, "independencia"); entra(im, placa("1812", "white", "wine", t=16), t, a, 20, 20, -90)
    if t > v: e = rebote(t - v, .4); pega(im, espadas(), 92, 120 - 30 * (1 - e)); destello(im, 122, 142, t)
    if t > cuando(9, "Venezuela"): texto(im, 122, 106, "VENEZUELA", 8, "wine", "cream", True)
    return im


son(ini(9) + .1, "ola"); son(cuando(9, "independencia"), "sello", 1.2); son(cuando(9, "independencia") + .12, "brillo", .7)


@lru_cache(None)
def corazon(k=2): c = capa(20, 18); d = lapiz(c); d.ellipse((1, 1, 10, 10), fill=C["red"]); d.ellipse((9, 1, 18, 10), fill=C["red"]); d.polygon([(1, 7), (18, 7), (10, 16), (9, 16)], fill=C["red"]); d.rectangle((4, 4, 6, 5), fill=C["white"]); return amplia(contorno(c), k)


@lru_cache(None)
def valle(tipo="ocaso"):
    im = cielo(tipo).copy(); pega(im, montes(21, "dusk" if tipo == "ocaso" else "navy", None, (60, 96)), -60, 62); pega(im, montes(14, "wine" if tipo == "ocaso" else "coal", None, (34, 60)), -30, 78); pega(im, tejados(23, 420, 60, 0, *(("choco", "ink", "gold") if tipo == "ocaso" else ("ink", "coal", "gold")), alt=(12, 26)), -10, 134); suelo(im, 188); return im


def s_asciende(t):
    im = valle().copy(); d = lapiz(im); b = cuando(10, "se casó"); a = ini(10); N = ("CAPITÁN", "CORONEL", "GENERAL")
    if t < b:
        for k, s in enumerate(N): x, y = 74 + k * 82, 162 - k * 36; d.rectangle((x, y, x + 82, 188), fill=C["brown"], outline=C["ink"]); d.rectangle((x, y, x + 82, y + 5), fill=C["tan"], outline=C["ink"]); texto(im, x + 42, y + 13, s, 8, "gold", centro=True)
        u = cl((t - a - .1) / .5) * 3; k = min(2, int(u)); f = u - k if u < 3 else 1; x0, y0 = (10 if k == 0 else 90 + (k - 1) * 82), (118 if k == 0 else 92 - (k - 1) * 36); x1, y1 = 90 + k * 82, 92 - k * 36; pega(im, figura("macgregor", "viva" if u >= 3 else "pie"), x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - 26 * math.sin(math.pi * f)); return im
    pega(im, figura("macgregor"), 142, 116); q = sale(t - b, .4); pega(im, mujer("red", "blush", "white", izq=True), 190 + 160 * (1 - q), 116); c = corazon(3 if int(t * 5) % 2 else 2)
    if q >= 1: pega(im, c, 192 - c.width // 2, 76 - c.height // 2 + 10)
    entra(im, placa("PRIMA DE BOLÍVAR", "ink", "gold"), t, cuando(10, "prima"), 126, 26, 0, -60); return im


[son(ini(10) + .15 + k * .17, "pop") for k in range(3)]; son(cuando(10, "se casó") + .35, "brillo"); son(cuando(10, "prima"), "zas")


def s_costumbre(t):
    c = cuando(11, "salir"); im = valle().copy(); d = lapiz(im)
    if t < c: pega(im, figura("macgregor"), 164, 116); [pega(im, medalla(), 78 + k * 38 + (120 if k > 1 else 0), 46 + 3 * math.sin(t * 3 + k)) for k in range(4)]; return im
    q = t - c; x = 164 + (30 * q if q < .5 else 15 + (q - .5) * 260); pega(im, anda("macgregor", t, 18), x, 114 - 4 * abs(math.sin(t * 22)))
    for k in range(5): r = 7 - k; px = x - 6 - k * 12 + 3 * math.sin(t * 14 + k); d.ellipse((px - r, 180 - r, px + r, 180 + r), fill=C["cream" if k % 2 else "sand"])
    texto(im, 192, 34, "SALIR", 24, "cream", centro=True, sombra="wine"); texto(im, 192, 66, "CORRIENDO", 24, "gold", centro=True, sombra="wine"); return im


son(cuando(11, "salir"), "pito", .7); [son(cuando(11, "salir") + .1 + k * .09, "paso") for k in range(12)]


@lru_cache(None)
def cuarto():
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); [d.line((x, 0, x, 160), fill=C["navy"]) for x in range(0, W, 14)]; d.rectangle((0, 160, W, H), fill=C["choco"]); d.line((0, 160, W, 160), fill=C["brown"]); d.rectangle((36, 26, 100, 98), fill=C["tan"]); im.paste(fondo_mar("noche").crop((266, 6, 322, 70)), (40, 30)); d.line((68, 26, 68, 98), fill=C["tan"], width=3)
    d.rectangle((292, 44, 352, 160), fill=C["ink"], outline=C["brown"], width=4); return im


def cama(ojos, t, susto=False):
    c = capa(170, 90); d = lapiz(c); d.rectangle((4, 14, 12, 86), fill=C["brown"]); d.rectangle((156, 40, 164, 86), fill=C["brown"]); d.rectangle((8, 56, 160, 72), fill=C["tan"]); d.ellipse((12, 34, 56, 58), fill=C["white"]); k = 2 * math.sin(t * 2.4) if ojos else 0; r = retrato("macgregor", 0 if not susto else .8, ojos, 1 if not ojos else 0, "susto" if susto else "normal", False).crop((24, 6, 96, 100)).resize((36, 47), Image.NEAREST); pega(c, r, 22, 8 - (8 if susto else 0))
    d = lapiz(c); d.polygon([(40, 48 - k), (70, 40 - k), (156, 44), (160, 72), (40, 72)], fill=C["red"]); d.polygon([(40, 48 - k), (70, 40 - k), (72, 50 - k), (42, 58 - k)], fill=C["cream"]); [d.line((x, 48, x + 4, 70), fill=C["wine"]) for x in (90, 114, 138)]; return contorno(c)


def s_cama(t):
    e = cuando(12, "los esp"); p = cuando(12, "en la cama"); im = cuarto().copy(); d = lapiz(im); entra(im, placa("PORTOBELO, 1819", "white", "ink", "gold"), t, ini(12) + .1, 16, 8, -160)
    if t > e:
        d.rectangle((296, 48, 348, 158), fill=C["gold"]); d.polygon([(292, 160), (352, 160), (300, 214), (150, 214)], fill=C["tan"])
        for k in range(2): pega(im, silueta(figura("español", "senala", izq=True), "choco"), 290 + k * 22 + 40 * (1 - sale(t - e, .3)), 88 + k * 3)
    pega(im, cama(t < p, t, t > p), 84, 92); pega(im, bicornio_().resize((58, 21), Image.NEAREST), 70, 86)
    if t < e: [texto(im, 150 + k * 12, 84 - k * 12 - (t * 8) % 6, "Z", 8 + 8 * (k > 1), "ice") for k in range(3)]
    if t > p: texto(im, 126, 62, "!", 24, "red", centro=True)
    return tiembla(im, t, p)


son(ini(12) + .1, "zas"); son(cuando(12, "los esp"), "cerrojo", 1.3); son(cuando(12, "en la cama"), "golpe")


@lru_cache(None)
def colchon(): c = capa(74, 26); d = lapiz(c); d.rounded_rectangle((1, 4, 72, 24), 6, fill=C["cream"]); [d.line((x, 5, x, 23), fill=C["sky"], width=2) for x in range(9, 68, 9)]; d.rounded_rectangle((1, 1, 22, 9), 4, fill=C["white"]); return contorno(c)


@lru_cache(None)
def tronco(): c = capa(84, 18); d = lapiz(c); d.rounded_rectangle((1, 3, 80, 15), 6, fill=C["brown"]); d.line((8, 6, 70, 6), fill=C["tan"]); d.line((14, 11, 60, 11), fill=C["choco"]); d.ellipse((72, 3, 82, 15), fill=C["sand"]); d.ellipse((75, 6, 79, 12), outline=C["tan"]); return contorno(c)


@lru_cache(None)
def portobelo():
    im = fondo_mar("dia").copy(); d = lapiz(im); olas(im, 140, 0); d.polygon([(0, 166), (150, 172), (210, 188), (200, H), (0, H)], fill=C["sand"]); d.rectangle((0, 18, 92, 172), fill=C["cream"]); d.rectangle((80, 18, 92, 172), fill=C["sand"]); d.rectangle((0, 10, 98, 20), fill=C["wine"]); d.rectangle((0, 18, 98, 22), fill=C["choco"]); d.rectangle((34, 44, 74, 92), fill=C["ink"]); d.rectangle((30, 40, 78, 44), fill=C["tan"]); d.rectangle((30, 92, 78, 97), fill=C["tan"]); d.polygon([(34, 44), (20, 48), (20, 96), (34, 92)], fill=C["green"]); d.polygon([(74, 44), (88, 48), (88, 96), (74, 92)], fill=C["green"]); return im


def s_colchon(t):
    im = portobelo().copy(); c = capa(W - 150, 60); olas(im, 140, t, "blue", "sky", -10); d = lapiz(im); d.polygon([(0, 166), (150, 172), (196 + 3 * math.sin(t), 190), (200, H), (0, H)], fill=C["sand"]); base_ = portobelo().crop((0, 0, 100, 174)); im.paste(base_, (0, 0)); a, b, h, tr = cuando(13, "tiró"), cuando(13, "saltó"), cuando(13, "huyó"), cuando(13, "agarrado"); v = barquito(); pega(im, v, 318, 104); pega(im, v, 280, 100)
    arco = lambda q, x0, y0, x1, y1, alto: (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - alto * math.sin(math.pi * q))
    if t > a: q = cl((t - a) / .7); x, y = arco(q, 20, 60, 96, 158, 46); pega(im, gira(colchon(), -360 * q if q < 1 else 0), x, y + (0 if q < 1 else -3 * abs(math.sin((t - a) * 9)) * cl(1 - (t - a - .7) * 2)))
    if t < b: pega(im, retrato("macgregor", 0, False, 1, "susto", False).crop((20, 4, 100, 70)).resize((40, 33), Image.NEAREST), 34, 58) if t > ini(13) + .1 else None
    elif t < h: q = cl((t - b) / .7); x, y = arco(q, 30, 40, 104, 96, 40) if q < 1 else (104, 96 - 16 * abs(math.sin((t - b - .7) * 7)) * cl(1.4 - (t - b))); pega(im, gira(figura("macgregor", "viva", sombrero=False), 30 * math.sin(q * 6) if q < 1 else 0), x, y)
    else:
        q = t - h; x = 110 + 60 * cl(q / .7) + max(0, q - .7) * 34; y = 118 if q > .7 else 96 + 22 * cl(q / .7); bo = 2.5 * math.sin(t * 5)
        if t > tr - .4: pega(im, tronco(), x - 16, 164 + bo); f = figura("macgregor", "senala", brazo=6 * math.sin(t * 12), sombrero=False).crop((0, 0, 56, 50)); pega(im, f, x, y + 2 + bo); d = lapiz(im); [d.ellipse((x - 22 - k * 9, 176 + 2 * math.sin(t * 9 + k), x - 16 - k * 9, 180 + 2 * math.sin(t * 9 + k)), fill=C["white"]) for k in range(4)]
        else: pega(im, anda("macgregor", t, 18, sombrero=False), x, y)
    return im


son(cuando(13, "tiró"), "zas"); son(cuando(13, "tiró") + .7, "golpe", .7); son(cuando(13, "saltó"), "caida", .8); son(cuando(13, "saltó") + .7, "golpe", .5); [son(cuando(13, "huyó") + k * .1, "paso") for k in range(6)]; son(cuando(13, "agarrado") - .4, "chapuzon")


def s_tierra(t):
    im = playa(t, "dia", False).copy(); q = t - ini(14); s = lapiz(im); x = 236 + 22 * q; pega(im, barquito(), 316, 104); m = tronco().resize((30, 7), Image.NEAREST); pega(im, m, x, 148 + math.sin(t * 5)); pega(im, figura("macgregor", "senala", sombrero=False).crop((0, 0, 56, 50)).resize((22, 20), Image.NEAREST), x + 4, 132 + math.sin(t * 5)); d = lapiz(im); d.polygon([(0, 172), (180, 166), (W, 176), (W, H), (0, H)], fill=C["sand"]); d.line([(0, 172), (180, 166), (W, 176)], fill=C["cream"], width=2)
    for k in range(6): pega(im, figura("inglés"), 6 + k * 36, 124 + k % 2 * 7)
    for k in range(3):
        if q > .5 + k * .3: texto(im, 88 + k * 14, 96, ".", 16, "white")
    return im


son(ini(14) + .1, "gaviota"); son(ini(14), "ola")


def s_inca(t):
    f, m, i = cuando(15, "firmó"), cuando(15, "Majestad") - .15, cuando(15, "Inca"); im = escritorio().copy(); llama(im, 28, 14, t); L = [("PROCLAMA", 16, "wine", ini(15)), ("YO, GREGOR,", 8, "ink", f), ("SU MAJESTAD", 16, "ink", m), ("EL INCA DE", 8, "ink", i - .1), ("NUEVA GRANADA", 16, "ink", cuando(15, "Nueva"))]
    p = pergamino([], 236, 142); y = 18
    for s, tt, c, t0 in L: texto(p, 119, y, s[:max(0, int((t - t0) * 26))] if t0 > ini(15) else s, tt, c, None, True); y += tt + 9
    pega(im, p, 26 + 0, 18); x = 250; cara(im, "macgregor", x, 82, t, 15 if t > m else None, "pillo", -1 if t < m else 0, sombrero=t < m)
    if t > m: k = rebote(t - m, .5); pega(im, corona_(), x + 38, 78 - 100 * (1 - k)); destello(im, x + 84, 84, t) if k >= 1 else None
    return im


son(cuando(15, "firmó"), "pluma"); son(cuando(15, "Majestad"), "pluma"); son(cuando(15, "Majestad") + .1, "brillo"); son(cuando(15, "Nueva"), "pluma")


def s_noinca(t):
    a, b = cuando(16, "inca") - .05, cuando(16, "tampoco"); im = giro(t, "wine", "mag"); q = t - b - .35; im2 = amplia(retrato("macgregor", 0, parpadeo(t), 0, "pillo" if q < 0 else "pena", False), 1); pega(im, im2, 36, 78); c = corona_(50)
    pega(im, c if q < 0 else gira(c, -80 * q), 72 + 70 * max(0, q), 72 + (-40 * q + 330 * q * q if q > 0 else 0))
    for s, t0, y in (("INCA", a, 52), ("MAJESTAD", b, 102)):
        d = lapiz(im); d.rectangle((186, y, 360, y + 34), fill=C["ink"], outline=C["gold"], width=2); texto(im, 198, y + 11, s, 16, "white", None)
        if t > t0: cruz(im, 344, y + 17, 9, 5)
    return im


son(cuando(16, "inca"), "tacha", 1.3); son(cuando(16, "tampoco"), "tacha", 1.3); son(cuando(16, "tampoco") + .35, "caida", .8)
P += [(8, 0, s_general), (9, 0, s_oceano), (10, 0, s_asciende), (11, 0, s_costumbre), (12, 0, s_cama), (13, 0, s_colchon), (14, 0, s_tierra), (15, 0, s_inca), (16, 0, s_noinca)]


# ============ 3. EL PAPEL ============
def s_costa(t):
    im = mapa_costa(False, False).copy(); a = ini(17); k = cl((t - a) / 2.6); x, y = ruta(im, [(384, 26), (330, 36), (280, 44), (226, 58)], k * k * (3 - 2 * k)); pega(im, barquito().transpose(Image.FLIP_LEFT_RIGHT), x - 28, y - 38 + 2 * math.sin(t * 4)); entra(im, calendario("ABRIL", "1820", 80), t, a + .1, 20, 28, 0, -80); c = cuando(17, "la costa")
    if t > c: d = lapiz(im); L = [(152, 88), (176, 80), (204, 78), (236, 72), (264, 74), (290, 78), (316, 92), (322, 102)]; n = max(2, int(len(L) * cl((t - c) / .7) + .99)); d.line(L[:n], fill=C["red"], width=4, joint="curve")
    entra(im, placa("COSTA DE LOS MOSQUITOS", "ink", "gold"), t, c + .1, 150, 100, 0, 30, .25); [texto(im, x, y, s, 16, "wine", "cream", True) for s, x, y in (("HONDURAS", 92, 126), ("NICARAGUA", 206, 160)) if t > cuando(17, s.capitalize())]; return im


son(ini(17), "ola"); son(cuando(17, "la costa"), "tacha"); son(cuando(17, "Honduras"), "pop"); son(cuando(17, "Nicaragua"), "pop")


def s_rey(t):
    im = selva(t, cam=-10 * (t - ini(18))); lianas(im, t); u = sale(t - ini(18) + .1, .4); cara(im, "rey", 46, 216 - 134 * u, t, None, "firme", 1); g = cuando(18, "George"); entra(im, placa("GEORGE FREDERIC", "ink", "gold"), t, g, 196, 84, 200); entra(im, placa("REY DE LOS MISQUITOS", "white", "wine"), t, cuando(18, "rey de"), 196, 106, 220); return im


son(ini(18), "zas"); son(cuando(18, "George"), "pop"); son(cuando(18, "rey de"), "pop")


@lru_cache(None)
def pluma_(): c = capa(44, 62); d = lapiz(c); d.polygon([(4, 60), (18, 30), (40, 2), (34, 26), (20, 44)], fill=C["white"]); d.line((4, 60, 38, 4), fill=C["grey"]); d.polygon([(2, 61), (6, 52), (10, 56)], fill=C["ink"]); return contorno(c)


def s_papel(t):
    f, m = cuando(19, "firmó"), cuando(19, "Más"); im = escritorio().copy(); llama(im, 28, 14, t); n = int(cl((t - f) / .8) * 10); s = t > f + 1.0; x = 85 - (62 * sale(t - m, .4) if t > m else 0); pega(im, concesion(n, s), x, 22)
    if f - .3 < t < f + .95: PP = [(24, 132), (32, 118), (36, 130), (44, 122), (48, 131), (56, 120), (60, 131), (72, 124), (80, 131), (96, 121), (104, 128)]; px, py = PP[min(10, n)]; pega(im, pluma_(), x + px - 3, 22 + py - 60)
    if t > m: v = int(32400 * sale(t - m - .1, 1.2)); texto(im, 310, 74, f"{v:,}".replace(",", "."), 16, "gold", centro=True, sombra="ink"); texto(im, 310, 96, "KM CUADRADOS", 8, "white", centro=True); pega(im, gira(trozo_poyais(), 0), 250, 112)
    return tiembla(im, t, f + 1.0)


son(cuando(19, "firmó"), "pluma"); son(cuando(19, "firmó") + 1.0, "sello", 1.4); [son(cuando(19, "Más") + k * .11, "tic", .8) for k in range(11)]
BELGICA = [(0, 20), (10, 16), (22, 20), (34, 12), (44, 4), (58, 8), (72, 2), (84, 0), (98, 10), (110, 14), (116, 24), (112, 34), (126, 46), (138, 58), (134, 68), (122, 76), (118, 92), (126, 108), (112, 112), (98, 104), (86, 92), (74, 90), (72, 78), (58, 78), (54, 66), (38, 62), (28, 48), (14, 44), (8, 32)]


def _area(Q): return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(Q, Q[1:] + Q[:1]))) / 2


@lru_cache(None)
def belgica(k=1.35):
    """A la misma escala que trozo_poyais(k): superficies en proporción 30.700 / 32.400."""
    e = k * math.sqrt(_area(POYAIS) * 30.7 / 32.4 / _area(BELGICA)); Q = [(x * e + 1, y * e + 1) for x, y in BELGICA]; c = capa(int(138 * e) + 4, int(112 * e) + 4); d = lapiz(c); d.polygon(Q, fill=C["gold"], outline=C["tan"]); return contorno(c)


def km2(im, x, y, n):
    w = ancho(n + " KM") + 9; texto(im, x - w // 2, y, n + " KM", 8, "white"); texto(im, x + w // 2 - 7, y - 4, "2", 8, "white")


def s_belgica(t):
    im = giro(t, "navy", "blue"); q = cuando(20, "Bélgica"); pega(im, trozo_poyais("mint", 1.35), 24, 44); texto(im, 104, 22, "POYAIS", 16, "mint", centro=True); km2(im, 104, 168, "32.400")
    if t > q - .1: e = sale(t - q + .1, .3); pega(im, belgica(1.3), 216 + 180 * (1 - e), 42); texto(im, 290, 22, "BÉLGICA", 16, "gold", centro=True); km2(im, 290, 168, "30.700")
    if t > q + .3: texto(im, 200, 84, ">", 24, "red", centro=True, sombra="ink")
    return im


son(ini(20), "pop"); son(cuando(20, "Bélgica"), "zas")


def s_lupa(t):
    v, p, l = cuando(21, "de verdad") - .1, cuando(21, "Pero"), cuando(21, "letra"); im = escritorio().copy(); llama(im, 28, 14, t); pega(im, concesion(10, True), 85, 22); sella(im, "AUTÉNTICO", t, v, 192, 74, "green", 8) if t < p + .3 else None
    if t > p:
        k = sale(t - p, .6); x, y = 330 - 130 * k, 30 + 82 * k; x += 6 * math.sin(t * 2); r = 46; c = capa(2 * r + 4, 2 * r + 4); d = lapiz(c); d.ellipse((1, 1, 2 * r + 2, 2 * r + 2), fill=C["cream"]); [d.line((14, yy, 2 * r - 12, yy), fill=C["grey"]) for yy in (18, 80)]
        if t > l - .1: texto(c, r + 2, 32, "LETRA", 16, "red", None, True); texto(c, r + 2, 54, "PEQUEÑA", 8, "wine", None, True)
        else: [d.line((12, yy, 2 * r - 10, yy), fill=C["slate"], width=2) for yy in (34, 48, 62)]
        d.ellipse((1, 1, 2 * r + 2, 2 * r + 2), outline=C["gold"], width=5); d.ellipse((5, 5, 2 * r - 2, 2 * r - 2), outline=C["sand"]); im2 = contorno(c); e = lapiz(im); e.line((x + 32, y + 32, x + 72, y + 72), fill=C["ink"], width=12); e.line((x + 32, y + 32, x + 71, y + 71), fill=C["brown"], width=8); pega(im, im2, x - r, y - r)
    return tiembla(im, t, v + .12)


son(cuando(21, "de verdad"), "sello", 1.5); son(cuando(21, "Pero"), "zas"); son(cuando(21, "letra"), "pop")


def s_clausulas(t):
    im = escritorio().copy(); llama(im, 28, 14, t); pega(im, pergamino([("LO QUE DICE EL PAPEL", "wine")], 280, 150), 52, 16)
    for k, (s, w, ok) in enumerate((("POBLAR", "poblar", 1), ("PONER NORMAS", "poner", 1), ("SOBERANÍA", "soberanía", 0))):
        y = 54 + k * 34; d = lapiz(im); d.rectangle((74, y, 94, y + 20), outline=C["ink"], width=2)
        if t > cuando(22, w) - .1: texto(im, 106, y + 3, s, 16, "ink" if ok else "red", None); (visto if ok else cruz)(im, 85, y + 9, 10, 4)
    return tiembla(im, t, cuando(22, "soberanía"))


son(cuando(22, "poblar"), "tacha"); son(cuando(22, "poner"), "tacha"); son(cuando(22, "soberanía"), "golpe")


@lru_cache(None)
def ciudad(w=250, h=130):
    """La capital que nadie construyó."""
    c = capa(w, h); d = lapiz(c)
    for sp, x in ((edificio("palacio"), 64), (edificio("cupula"), 0), (edificio("opera"), 154)): pega(c, sp, x, h - sp.height)
    return c


def nube_pensar(w, h, sp, fondo="ocaso"):
    c = capa(w + 4, h + 4); m = Image.new("L", (w + 4, h + 4), 0); d = ImageDraw.Draw(m); d.rounded_rectangle((8, 8, w - 8, h - 8), 16, fill=255); r = 13
    for x in range(16, w - 14, 18): d.ellipse((x - r, 1, x + r, 2 * r), fill=255); d.ellipse((x - r, h - 2 * r, x + r, h), fill=255)
    for y in range(18, h - 16, 16): d.ellipse((1, y - r, 2 * r, y + r), fill=255); d.ellipse((w - 2 * r, y - r, w, y + r), fill=255)
    f = cielo(fondo).crop((60, 60, 64 + w, 64 + h)).copy(); pega(f, sp, (w - sp.width) // 2, h - sp.height - 6); a = np.array(f); a[np.array(m) == 0] = 0; return contorno(contorno(Image.fromarray(a), "white"))


nube_ciudad = lru_cache(None)(lambda: nube_pensar(246, 112, ciudad(250, 116).resize((200, 93), Image.NEAREST)))


def s_vioupais(t):
    v = cuando(23, "Y él"); im = selva(t); d = lapiz(im)
    for x in (120, 190, 260, 330): d.rectangle((x, 160, x + 4, 184), fill=C["tan"], outline=C["ink"])
    d.line((122, 166, 332, 166), fill=C["red"]); pega(im, cartel("TERRENO", 8).crop((0, 8, 80, 34)), 194, 140) if t < v + 9 else None; pega(im, figura("macgregor"), 40, 112)
    if t > v: e = sale(t - v, .35); n = nube_ciudad(); n = n if e >= 1 else n.resize((max(1, int(n.width * e)), max(1, int(n.height * e))), Image.NEAREST); d = lapiz(im); [d.ellipse((x - r, y - r, x + r, y + r), fill=C["white"], outline=C["ink"]) for x, y, r in ((82, 104, 4), (96, 92, 6))]; pega(im, n, 106 + (250 - n.width) // 2, 8 + (116 - n.height) // 2); [destello(im, 140 + k * 60, 40 + (k * 37 + int(t * 3) * 13) % 60, t + k * .2) for k in range(4)] if e >= 1 else None
    return im


son(cuando(23, "Y él"), "brillo", 1.2); son(cuando(23, "un terreno"), "golpe", .6)


def s_cacique(t):
    p, c, v = cuando(24, "Poyais"), cuando(24, "cacique"), cuando(24, "Allí"); im = selva(t, cam=-8 * (t - ini(24)))
    if t < v:
        if t > p - .1: b = capa(122, 92); d = lapiz(b); d.rectangle((56, 26, 64, 90), fill=C["brown"]); d.rectangle((2, 2, 118, 36), fill=C["tan"]); d.rectangle((2, 2, 118, 6), fill=C["sand"]); texto(b, 61, 12, "POYAIS", 16, "cream", "choco", True); cae(im, contorno(b), t, p - .1, 126, 100, .5)
        pega(im, figura("macgregor", "senala" if t > c else "pie", izq=True), 220, 112)
        if t > cuando(24, "un título"): dice(im, 196, 60, ["CACIQUE"] if t > c else ["..."], 44, t=16)
    else:
        d = lapiz(im); w = cuando(24, "vasallo"); d.rectangle((150, 96, 234, 184), fill=C["brown"], outline=C["ink"]); d.rectangle((146, 90, 238, 98), fill=C["tan"], outline=C["ink"]); pega(im, figura("rey"), 164, 19); d.rectangle((254, 150, 330, 184), fill=C["brown"], outline=C["ink"]); d.rectangle((250, 144, 334, 152), fill=C["tan"], outline=C["ink"]); pega(im, figura("macgregor", izq=True), 262, 73); texto(im, 192, 110, "REY", 16, "gold", centro=True); entra(im, placa("CACIQUE", "ink", "cream"), t, cuando(24, "un cacique"), 262, 160, 100); entra(im, placa("= VASALLO", "white", "red"), t, w, 256, 52, 0, -60, .25)
    return im


son(cuando(24, "Poyais") + .1, "golpe"); son(cuando(24, "cacique"), "pop"); son(cuando(24, "Allí"), "zas"); son(cuando(24, "vasallo"), "sello", 1.3)


def s_principe(t):
    p = cuando(25, "«"); im = salon(False).copy(); lampara(im, 192, t); u = sale(t - ini(25) + .1, .35); cara(im, "macgregor", 132, 216 - 130 * u, t, 25, "pillo", 0, guino=t > fin(25) - .15, sombrero=t < p)
    if t > p: pega(im, corona_(50), 167, 80 - 90 * (1 - rebote(t - p, .45)))
    entra(im, placa("CACIQUE", "ink", "cream", t=16), t, ini(25) + .2, 8, 66, -140); q = cuando(25, "tradujo"); flecha(im, 40, 92, 40, 116, "gold") if t > q else None; entra(im, placa("PRÍNCIPE", "ink", "gold", t=16), t, p, 2, 122, -150, 0, .2); [pega(im, figura(k, izq=True), 262 + i * 40, 116 + (7 if t > p + .2 else 0)) for i, k in enumerate(("c2", "banquero", "picken"))]; [destello(im, 150 + k * 30, 78 + (k * 7) % 12, t + k * .2) for k in range(3)] if t > p + .4 else None; return im


son(ini(25) + .2, "zas"); son(cuando(25, "tradujo"), "pop"); son(cuando(25, "«"), "brillo", 1.3)
P += [(17, 0, s_costa), (18, 0, s_rey), (19, 0, s_papel), (20, 0, s_belgica), (21, 0, s_lupa), (22, 0, s_clausulas), (23, 0, s_vioupais), (24, 0, s_cacique), (25, 0, s_principe)]
# ============ 4. CÓMO SE FABRICA UN PAÍS ============
def s_londres(t):
    q = t - ini(26); im = londres(t, cam=-14 * q); entra(im, calendario("LONDRES", "1821", 80), t, ini(26) + .1, 18, 30, 0, -90); x = -50 + 84 * min(q, 2.4); pega(im, anda("macgregor", t) if q < 2.4 else figura("macgregor", "viva"), x, 115); pega(im, maleta(), x - 4, 158) if q < 2.4 else pega(im, maleta(), x - 24, 164)
    p = cuando(26, "pieza"); entra(im, placa("PIEZA A PIEZA", "ink", "gold", t=16), t, p, 134, 76, 260); return im


son(ini(26) + .1, "zas"); [son(ini(26) + .2 + k * .28, "paso") for k in range(8)]; son(cuando(26, "pieza"), "pop")


@lru_cache(None)
def uniforme(col, luz_, det="gold"):
    """Casaca en una percha, sin nadie dentro. 78x96."""
    c = capa(80, 100); d = lapiz(c); d.arc((33, 1, 46, 14), 150, 400, fill=C["grey"], width=2); d.line((39, 12, 39, 20), fill=C["grey"], width=2); d.line([(12, 30), (39, 18), (66, 30)], fill=C["tan"], width=4)
    d.polygon([(8, 34), (28, 24), (50, 24), (70, 34), (76, 82), (64, 84), (60, 50), (60, 92), (18, 92), (18, 50), (14, 84), (2, 82)], fill=C[col]); d.line([(8, 34), (2, 82)], fill=C[luz_], width=3); d.polygon([(30, 24), (48, 24), (54, 92), (24, 92)], fill=C["cream"]); d.line((39, 28, 39, 92), fill=C["ink"]); d.polygon([(28, 22), (39, 32), (50, 22), (50, 30), (39, 38), (28, 30)], fill=C[det if det != "gold" else "red"])
    for y in range(40, 90, 10): d.rectangle((31, y, 33, y + 2), fill=C["gold"]); d.rectangle((45, y, 47, y + 2), fill=C["gold"])
    for x in (4, 56): d.ellipse((x, 28, x + 18, 38), fill=C["gold"]); [d.line((k, 36, k, 42), fill=C["sand"]) for k in range(x + 2, x + 18, 3)]
    d.rectangle((3, 74, 14, 78), fill=C[det]); d.rectangle((64, 74, 75, 78), fill=C[det]); return contorno(c)


@lru_cache(None)
def icono(k):
    if k == 0: return ensena(2, 26, 16)
    if k == 1: return uniforme("red", "blush").resize((26, 32), Image.NEAREST)
    if k == 2: return fachada("", 60, 100).resize((24, 32), Image.NEAREST)
    if k == 3: return billetito().resize((28, 16), Image.NEAREST)
    return libro([], "pine", 24, 30)


def piezas(im, t, n, t0):
    """Contador de piezas, arriba a la derecha: n ya puestas y la n+1 cae en t0."""
    d = lapiz(im); x0 = 196
    for k in range(5):
        x = x0 + k * 36; d.rectangle((x, 8, x + 33, 44), fill=C["ink"], outline=C["gold" if k < n or (k == n and t > t0) else "slate"], width=2)
        if k < n or (k == n and t > t0): s = icono(k); e = 1 if k < n else rebote(t - t0, .4); pega(im, s, x + 17 - s.width // 2, 26 - s.height // 2 - 40 * (1 - e))
        else: texto(im, x + 18, 23, str(k + 1), 8, "slate", centro=True)


def s_bandera(t):
    im = fondo_mar("dia").copy(); u = cuando(27, "Una cruz"); y = cuando(27, "usado") - .1; [pega(im, nube(k + 3, 110, "white"), W - (k * 130 + t * 9) % (W + 130), 30 + k * 34) for k in range(3)]; pega(im, follaje(4, 420, 50, "green", "mint", 14), -10, 168); asta(im, 60, 186, 160, t, 132, sale(t - ini(27), 1.0)); piezas(im, t, 0, cuando(27, "bandera")); sella(im, "DE SEGUNDA MANO", t, y, 240, 150, "red", 5); return im


son(ini(27) + .2, "cuerda"); son(cuando(27, "bandera"), "pop"); son(cuando(27, "usado") - .1, "sello", 1.3)


@lru_cache(None)
def ropero():
    im = pared("navy", "blue").copy(); d = lapiz(im); d.rectangle((14, 54, 370, 58), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 54, x + 5, 188), fill=C["brown"], outline=C["ink"]) for x in (14, 365)]; return im


def s_ejercito(t):
    im = ropero().copy(); u = cuando(28, "pero"); s0 = cuando(28, "No tenía"); d0 = cuando(28, "Uno")
    for k, (c, l, e) in enumerate((("green", "mint", "red"), ("red", "blush", "navy"), ("blue", "sky", "gold"), ("wine", "mag", "gold"))):
        t0 = u + k * .28; x = 34 + k * 80
        if t > t0: pega(im, gira(uniforme(c, l, e), 7 * math.sin((t - t0) * 7) * math.exp(-(t - t0) * 1.6)), x, 56 - 120 * (1 - sale(t - t0, .25)))
    piezas(im, t, 1, cuando(28, "ejército")); entra(im, placa("SOLDADOS: 0", "white", "red", t=16), t, s0, 5, 14, -190)
    if t > d0: [(entra(im, placa(f"N.{k + 1}", "ink", "gold"), t, d0 + k * .16, 62 + k * 80, 158, 0, 60)) for k in range(4)]
    return im


son(cuando(28, "ejército"), "pop"); son(cuando(28, "No tenía"), "zas"); [son(cuando(28, "pero") + k * .28, "papel", .8) for k in range(4)]; [son(cuando(28, "Uno") + k * .16, "pop", .6) for k in range(4)]


def s_oficinas(t):
    im = londres(t, cupula=60); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["slate"]); d.rectangle((0, 176, W, 179), fill=C["grey"]); [d.line((x, 180, x - 12, H), fill=C["coal"]) for x in range(10, W + 40, 32)]
    for k, (s, c, l) in enumerate((("Londres", "brown", "tan"), ("Edimburgo", "slate", "grey"), ("Glasgow", "wine", "mag"))): cae(im, fachada(s.upper(), 104, 118, c, l), t, cuando(29, s) - .15, 70 + k * 122, 62, .45)
    piezas(im, t, 2, cuando(29, "oficinas")); return tiembla(im, t, cuando(29, "Glasgow") + .05, 2)


son(cuando(29, "oficinas"), "pop"); [son(cuando(29, s) + .05, "golpe") for s in ("Londres", "Edimburgo", "Glasgow")]


@lru_cache(None)
def taller():
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["ink"]) for y in range(0, 160, 20)]; [d.line((x + (y // 20 % 2) * 20, y, x + (y // 20 % 2) * 20, y + 20), fill=C["ink"]) for y in range(0, 160, 20) for x in range(0, W, 40)]; d.rectangle((0, 160, W, H), fill=C["brown"]); d.line((0, 160, W, 160), fill=C["tan"]); return luz(im, 150, 80, 150, "ink", 110)


def s_prensa(t):
    q = (t - ini(30) + .05) % .62; k = 0 if q < .3 else 1; im = taller().copy(); d = lapiz(im); y = 26 + 26 * (sale(q, .22) if q < .3 else 1 - sale(q - .3, .3))
    d.rectangle((66, 20, 78, 176), fill=C["brown"], outline=C["ink"]); d.rectangle((202, 20, 214, 176), fill=C["brown"], outline=C["ink"]); d.rectangle((58, 12, 222, 28), fill=C["tan"], outline=C["ink"]); d.rectangle((134, 24, 146, y + 46), fill=C["grey"], outline=C["ink"]); [d.line((134, yy, 146, yy + 4), fill=C["slate"]) for yy in range(30, int(y + 42), 6)]; d.rectangle((84, y + 44, 196, y + 62), fill=C["slate"], outline=C["ink"]); d.line((86, y + 46, 194, y + 46), fill=C["grey"]); d.rectangle((80, 118, 200, 134), fill=C["coal"], outline=C["ink"]); pega(im, dolar_poyais().resize((100, 40), Image.NEAREST).crop((0, 0, 100, 40)), 90, 100 if q < .3 else 94); d = lapiz(im); d.line((146, y + 34, 246, y + 18), fill=C["ink"], width=7); d.line((146, y + 34, 246, y + 18), fill=C["brown"], width=4)
    for j in range(9): u = (t * 1.6 + j / 9 * 3) % 3; pega(im, gira(billetito(), (j * 50 + t * 200) % 360 // 15 * 15), 210 + 60 * u, 120 - 90 * math.sin(u) + 20 * j % 40) if u < 2.8 else None
    piezas(im, t, 3, cuando(30, "dinero")); return im


son(ini(30), "prensa"); son(ini(30) + .62, "prensa"); son(cuando(30, "dinero"), "pop"); son(ini(30) + 1.2, "prensa")


def s_dolar(t):
    im = giro(t, "pine", "green"); a = ini(31); m = cuando(31, "hechos") - .1; e = cuando(31, "Escocia") - .5
    if t < m: pega(im, gira(dolar_poyais(2), -3), 30 + 2 * math.sin(t * 2), 6 - 200 * (1 - sale(t - a + .05, .35))); return im
    k = sale(t - m, .35); pega(im, dolar_poyais(), 16 + 90 * (1 - k), 58); entra(im, dolar_poyais(1, "white", "BANCO DE ESCOCIA", "UNA LIBRA", True), t, e, 206, 58, 200)
    if t > m + .3: d = lapiz(im); u = sale(t - m - .3, .4); d.line([(96, 142), (96, 158), (96 + 190 * u, 158)], fill=C["gold"], width=3); d.line([(286, 158), (286, 142)], fill=C["gold"], width=3) if u >= 1 else None; pega(im, placa("EL MISMO IMPRESOR", "ink", "gold"), 122, 150) if u > .6 else None
    return im


son(ini(31), "papel", 1.3); son(cuando(31, "hechos") - .1, "zas"); son(cuando(31, "Escocia") - .5, "papel", 1.3)


def s_guia(t):
    im = escritorio().copy(); llama(im, 28, 14, t); a, g, n = cuando(32, "el libro"), cuando(32, "Una guía"), cuando(32, "trescientas") - .2; pega(im, gira(libro(GUIA, "pine", 104, 134, "1822"), 4), 52, 22 - 180 * (1 - rebote(t - a, .5))) if t > a else None; piezas(im, t, 4, a + .1); entra(im, placa("GUÍA PARA COLONOS", "ink", "cream"), t, g, 208, 66, 200)
    if t > n: v = int(355 * cl((t - n) / 1.3)); texto(im, 280, 96, str(v), 24, "gold", centro=True, sombra="ink"); texto(im, 280, 128, "PÁGINAS", 16, "white", centro=True, sombra="ink")
    return im


son(cuando(32, "el libro") + .2, "golpe"); son(cuando(32, "Una guía"), "zas"); [son(cuando(32, "trescientas") - .2 + k * .1, "papel", .5) for k in range(13)]


@lru_cache(None)
def mazorca(k=2):
    c = capa(20, 34); d = lapiz(c); d.ellipse((5, 1, 14, 28), fill=C["gold"]); [d.point((x, y), fill=C["orange"]) for y in range(4, 26, 3) for x in range(7, 14, 3)]; d.polygon([(2, 12), (6, 20), (9, 32), (4, 28)], fill=C["green"]); d.polygon([(17, 12), (13, 20), (10, 32), (15, 28)], fill=C["pine"]); return amplia(contorno(c), k)


def s_maiz(t):
    r = cuando(33, "Y que los"); a = cuando(33, "tres") - .1; im = capa()
    if t < r:
        im = fondo_mar("dia").copy(); d = lapiz(im); pega(im, follaje(4, 420, 70, "green", "mint", 20), -10, 96); d.rectangle((0, 134, W, H), fill=C["brown"]); [d.line((192 + (x - 192) * .3, 134, x, H), fill=C["choco"], width=2) for x in range(-300, 700, 44)]
        for k in range(3): cae(im, mazorca(3), t, a + k * .25, 92 + k * 100, 50, .4)
        entra(im, placa("3 COSECHAS AL AÑO", "ink", "gold", t=16), t, a, 60, 14, 0, -40)
    else:
        im = selva(t, suelo_=False); d = lapiz(im); d.polygon([(150, 118), (236, 118), (420, H), (-40, H)], fill=C["blue"]); d.polygon([(150, 118), (156, 118), (-10, H), (-40, H)], fill=C["sand"]); d.polygon([(230, 118), (236, 118), (420, H), (390, H)], fill=C["sand"]); g = cuando(33, "bolitas") - .1
        for k in range(22): u = ((k * .137 + t * .22) % 1) ** 1.6; x = 192 + (((k * 73) % 100) / 100 - .5) * (70 + 330 * u); y = 124 + 90 * u; d.line((x, y, x + 6 + 14 * u, y), fill=C["sky"])
        if t > g:
            for k in range(14): u = ((k * .191 + t * .16) % 1) ** 1.6; x = 192 + (((k * 61) % 100) / 100 - .5) * (60 + 290 * u); y = 124 + 80 * u; rr = 2 + 6 * u; d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=C["gold"], outline=C["ink"]); d.rectangle((x - rr * .4, y - rr * .5, x, y - rr * .2), fill=C["cream"])
            texto(im, 192, 30, "ORO PURO", 24, "gold", centro=True, sombra="ink")
    return im


[son(cuando(33, "tres") - .1 + k * .25 + .15, "golpe", .7) for k in range(3)]; son(cuando(33, "bolitas") - .1, "brillo", 1.2); son(cuando(33, "Y que los"), "burbujas")


@lru_cache(None)
def recortable(detras=False):
    """El país de cartón montado sobre la mesa; por detrás, cartón visto y palos."""
    c = capa(330, 150); d = lapiz(c); L = [(fachada("OFICINA", 72, 104), 6, 44), (edificio("cupula"), 84, 34), (edificio("banco"), 172, 80), (figura("inglés"), 254, 74), (figura("inglés"), 286, 74)]
    asta(c, 164, 146, 128, .3, 54)
    for sp, x, y in L: pega(c, sp, x, y)
    if detras:
        c = c.transpose(Image.FLIP_LEFT_RIGHT); r = silueta(c, "tan"); a = np.array(r); m = a[..., 3] > 0; yy, xx = np.indices(m.shape); a[m & ((xx + yy) % 9 == 0)] = C["sand"]; c = contorno(Image.fromarray(a)); d = lapiz(c)
        for x, y in ((284, 60), (204, 50), (118, 90), (60, 86), (26, 86)): d.line((x, y, x - 22, 148), fill=C["ink"], width=7); d.line((x, y, x - 22, 148), fill=C["brown"], width=4); d.rectangle((x - 7, y - 4, x + 7, y + 4), fill=C["cream"], outline=C["ink"])
    return c


def s_truco(t):
    v = cuando(34, "Ninguna") - .1; q = (t - v) / .7; e = 1 if q < 0 or q > 1 else abs(math.cos(math.pi * q)); det = q > .5; im = Image.new("RGBA", (W, H), C["wine" if not det else "ink"]); d = lapiz(im); [d.rectangle((x, 0, x + 15, 150), fill=C["mag" if not det else "coal"]) for x in range(0, W, 32)]; d.rectangle((0, 150, W, H), fill=C["brown"]); d.rectangle((0, 150, W, 154), fill=C["tan"]); s = recortable(det); w = max(2, int(s.width * e)); pega(im, s.resize((w, s.height), Image.NEAREST), 192 - w // 2, 12)
    if q > 1: entra(im, placa("PRUEBAS: 0", "white", "red", t=16), t, cuando(34, "demuestra"), 116, 160, 0, 70)
    return im


son(ini(34), "telon"); son(cuando(34, "Ninguna") - .1, "zas", 1.3); son(cuando(34, "demuestra"), "sello", 1.2)


def s_tanto(t):
    c = cuando(35, "juntas") + .1; n = cuando(35, "Nadie") - .1; im = londres(t); pega(im, recortable().resize((198, 90), Image.NEAREST), 10, 98) if t < n else None
    if t < n: x = 230; [pega(im, figura(k, izq=True), 226 + i * 38, 116) for i, k in enumerate(("c2", "banquero", "hastie", "picken"))]; [texto(im, 250 + i * 38, 98 + 3 * math.sin(t * 5 + i), "?", 8, "gold", centro=True) for i in range(4) if t < c]
    else: im = giro(t, "blue", "navy"); cara(im, "picken", 18, 84, t, 35, "normal", 1); cara(im, "zapatero", 246, 84, t + .7, None, "normal", -1); dice(im, 66, 14, ["¡NADIE SE", "INVENTARÍA", "TANTO!"], 34, t=16)
    return im


son(cuando(35, "Nadie") - .1, "pop", 1.3)
P += [(26, 0, s_londres), (27, 0, s_bandera), (28, 0, s_ejercito), (29, 0, s_oficinas), (30, 0, s_prensa), (31, 0, s_dolar), (32, 0, s_guia), (33, 0, s_maiz), (34, 0, s_truco), (35, 0, s_tanto)]


# ============ 5. ¿POR QUÉ PICARON? ============
def s_ingenuos(t):
    im = pared().copy(); pega(im, marco(ingenuos(), 128, 104, "pine"), 206, 12); pega(im, placa("LOS INGENUOS", "ink", "gold"), 226, 134); presentador(im, 40, 216 - 134 * sale(t - ini(36) + .1, .35), t, 36, "normal", 1); [texto(im, 232 + k * 36, 26 + 3 * math.sin(t * 5 + k), "?", 8, "gold") for k in range(3)]; return im


son(ini(36), "zas")


def s_lugar(t):
    p = cuando(37, "Ponte") - .05
    if t < p: im = s_ingenuos(t); cruz(im, 278, 138, 42, 6) if t > cuando(37, "eran") - .1 else None; return tiembla(im, t, cuando(37, "eran") - .1)
    im = londres(t, cam=-8 * (t - p)); pega(im, figura("c2", "anda", int(t * 6) % 4, izq=True), 230 - 24 * (t - p), 116); pega(im, mujer("blue", "sky", paso=int(t * 6) % 2), 90 + 20 * (t - p), 116); k = sale(t - p, .35); d = lapiz(im); y = -70 * (1 - k); d.polygon([(0, y), (W, y), (W, y + 30), (300, y + 46), (192, y + 52), (84, y + 46), (0, y + 30)], fill=C["ink"]); d.line([(0, y + 30), (84, y + 46), (192, y + 52), (300, y + 46), (W, y + 30)], fill=C["slate"], width=3); d.line([(40, y + 26), (120, y + 36), (192, y + 38), (264, y + 36), (344, y + 26)], fill=C["wine"], width=5)
    texto(im, 192, 76, "ESTÁS EN 1822", 16, "white", centro=True) if t > p + .45 else None; return im


son(cuando(37, "eran") - .1, "tacha", 1.3); son(cuando(37, "Ponte") - .05, "zas", 1.2)


@lru_cache(None)
def seta(col, luz_, palo=False):
    """Un país que brota: seta con el sombrero de su color."""
    c = capa(46, 44); d = lapiz(c)
    if palo: d.line((22, 18, 22, 42), fill=C["tan"], width=3); d.line((31, 26, 38, 42), fill=C["brown"], width=2)
    else: d.polygon([(17, 20), (28, 20), (31, 42), (14, 42)], fill=C["cream"]); d.polygon([(24, 20), (28, 20), (31, 42), (26, 42)], fill=C["sand"])
    d.pieslice((2, 2, 43, 42), 180, 360, fill=C[col]); d.arc((6, 5, 30, 36), 190, 260, fill=C[luz_], width=3); [d.ellipse(b, fill=C["white"]) for b in ((12, 9, 18, 15), (24, 6, 30, 12), (32, 14, 37, 19))]; return contorno(c)


def brota(im, sp, t, t0, x, y):
    if t > t0: e = rebote(t - t0, .45); h = max(1, int(sp.height * e)); pega(im, sp.resize((sp.width, h), Image.NEAREST), x - sp.width // 2, y - h)


def s_setas(t):
    im = mapa_america().copy(); a = ini(38); entra(im, placa("1822", "white", "wine", t=16), t, a, 290, 14, 0, -40); b = cuando(38, "América"); [brota(im, seta(c, l), t, b + k * .5, x, y) for k, (x, y, c, l) in enumerate(((228, 124, "sky", "white"), (270, 134, "tan", "cream"), (248, 164, "slate", "grey")))]
    for s, x, y, c, l, der in (("Colombia", 184, 84, "gold", "cream", 1), ("Perú", 164, 136, "wine", "mag", 0), ("Chile", 182, 187, "red", "blush", 0)):
        t0 = cuando(39, s) - .1; brota(im, seta(c, l), t, t0, x, y); texto(im, x + 24 if der else x - 26 - ancho(s.upper()), y - 16, s.upper(), 8, "wine", "cream") if t > t0 + .1 else None
    p = cuando(39, "acaban"); brota(im, seta("green", "mint", True), t, p, 112, 46); texto(im, 58, 34, "POYAIS", 8, "red", "cream", True) if t > p + .1 else None; ps = cuando(39, "ya piden")
    if t > ps: [pega(im, moneda(6, math.cos(t * 6 + k)), x - 6, y - 58 + 3 * math.sin(t * 7 + k)) for k, (x, y) in enumerate(((184, 84), (182, 187), (164, 136), (112, 60)))]; entra(im, placa("¡DINERO!", "ink", "gold", t=16), t, ps, 230, 166, 160)
    return im


son(ini(38), "zas"); [son(cuando(38, "América") + k * .5, "pop") for k in range(3)]; [son(cuando(39, s) - .1, "pop", 1.1) for s in ("Colombia", "Chile", "Perú")]; son(cuando(39, "acaban"), "cuerda"); son(cuando(39, "ya piden"), "moneda")


def s_reconocer(t):
    n = cuando(40, "Y las noticias") - .1; k = cuando(40, "todavía")
    if t < n:
        im = pared("navy", "blue").copy(); pega(im, pergamino([("PAÍSES RECONOCIDOS", "pine")], 250, 146), 66, 18)
        for j, p in enumerate(("COLOMBIA", "CHILE", "PERÚ", "POYAIS")): d = lapiz(im); y = 56 + j * 24; texto(im, 100, y, p, 16, "ink", None); d.rectangle((258, y - 2, 276, y + 16), outline=C["ink"], width=2); cruz(im, 267, y + 7, 8, 4) if t > k + j * .2 else None
        sella(im, "TODAVÍA NO", t, cuando(40, "reconocido"), 192, 100, "red", 8); return im
    im = mapa_atlantico().copy(); q = cl((t - n) / 2.6); x, y = ruta(im, [(122, 150), (180, 128), (230, 104), (270, 74), (302, 40)], q); s = sobre().resize((sobre().width // 2 * 2 // 2, sobre().height // 2), Image.NEAREST) if sobre().width > 60 else sobre(); pega(im, barquito(), x - 28, y - 40 + 2 * math.sin(t * 5)); pega(im, s, x - s.width // 2, y - 62 + 3 * math.sin(t * 5)); m = min(3, int(q * 3.9)); pega(im, calendario(("ENERO", "FEBRERO", "MARZO", "ABRIL")[m], "1822", 80), 22, 14 + (2 if (q * 3.9) % 1 < .15 else 0)); return im


[son(cuando(40, "todavía") + j * .2, "tacha", .6) for j in range(4)]; son(cuando(40, "reconocido"), "sello", 1.4); son(cuando(40, "Y las noticias"), "ola"); [son(cuando(40, "Y las noticias") + k * .68, "papel") for k in range(4)]


def s_interes(t):
    im = pared("pine", "green").copy(); a, b = ini(41) + .1, cuando(41, "La de Poyais"); c, e = cuando(41, "tres") - .1, cuando(41, "seis") - .1
    for x, s, n, t0, tn, col in ((104, "GRAN BRETAÑA", 3, a, c, "navy"), (280, "POYAIS", 6, b, e, "wine")):
        entra(im, placa(s, "white", col), t, t0, x - ancho(s) // 2 - 5, 164, 0, 60); d = lapiz(im)
        for k in range(n * 4 if t > tn else 0):
            if t > tn + k * .03: y = 152 - (k // 2) * 7; xx = x + (-16 if k % 2 else 16); d.ellipse((xx - 13, y - 5, xx + 13, y + 5), fill=C["sand"], outline=C["ink"]); d.ellipse((xx - 13, y - 8, xx + 13, y + 2), fill=C["gold"], outline=C["ink"]); d.line((xx - 6, y - 5, xx + 2, y - 5), fill=C["cream"])
        if t > tn: h = 152 - (n * 2) * 7; texto(im, x, h - 30, f"{n} %", 24, "gold", centro=True, sombra="ink")
    return im


son(ini(41) + .1, "pop"); son(cuando(41, "La de Poyais"), "pop"); [son(cuando(41, "tres") - .1 + k * .07, "moneda", .5) for k in range(4)]; [son(cuando(41, "seis") - .1 + k * .07, "moneda", .6) for k in range(9)]


@lru_cache(None)
def bolsa():
    """Interior de la bolsa de Londres."""
    im = degradado([(0, "tan"), (90, "sand"), (150, "cream")]); d = lapiz(im); d.rectangle((0, 0, W, 22), fill=C["brown"]); d.rectangle((0, 22, W, 26), fill=C["gold"])
    for x in range(-10, W, 78):
        d.pieslice((x + 14, 34, x + 74, 94), 180, 360, fill=C["sky"]); d.rectangle((x + 14, 64, x + 74, 150), fill=C["sky"]); d.line((x + 44, 34, x + 44, 150), fill=C["cream"], width=3); [d.line((x + 14, y, x + 74, y), fill=C["cream"], width=2) for y in (64, 92, 120)]; d.rectangle((x - 2, 26, x + 12, 160), fill=C["cream"]); d.rectangle((x + 7, 26, x + 12, 160), fill=C["sand"]); d.rectangle((x - 5, 26, x + 15, 34), fill=C["gold"])
    d.rectangle((0, 150, W, H), fill=C["choco"]); [d.line((192 + (x - 192) * .6, 150, x, H), fill=C["brown"]) for x in range(-160, 560, 30)]; d.line((0, 150, W, 150), fill=C["ink"]); return im


def s_prestamo(t):
    im = bolsa().copy(); a = ini(42); n = cuando(42, "doscientas") - .3; [pega(im, figura(k, "viva" if (int(t * 5) + i) % 3 == 0 and t > n else "pie", izq=i % 2 == 0), 200 + i * 30, 116 + i % 2 * 6) for i, k in enumerate(("banquero", "c2", "socio", "c1", "picken", "c4"))]; cara(im, "macgregor", 14, 216 - 130 * sale(t - a + .1, .35), t, None, "pillo", 1); entra(im, calendario("OCTUBRE", "1822", 80), t, a + .15, 18, 8, 0, -80)
    if t > n: v = int(200000 * sale(t - n, 1.0)); d = lapiz(im); d.rectangle((134, 34, 374, 74), fill=C["ink"], outline=C["gold"], width=2); texto(im, 254, 44, f"{v:,} £".replace(",", "."), 24, "gold", centro=True); [pega(im, moneda(5, math.cos(t * 9 + k)), 140 + (k * 47) % 230, 76 + ((t - n) * 150 + k * 31) % 90) for k in range(12)]
    return im


son(ini(42), "zas"); son(cuando(42, "doscientas") - .3, "moneda", 1.2); [son(cuando(42, "doscientas") - .2 + k * .1, "moneda", .5) for k in range(9)]


def s_ninguno(t):
    im = Image.new("RGBA", (W, H), C["grey"]); [pega(im, nube(k + 3, 150, ("ice", "white", "slate")[k % 3]), W - (k * 97 + t * (14 + 5 * k)) % (W + 160), 20 + k * 22) for k in range(8)]; n = cuando(43, "ningún")
    if t > n: s = capa(30, 30); texto(s, 15, 3, "?", 24, "red", "white", True); s = amplia(s, 2); pega(im, s, 226, 56 + 4 * math.sin(t * 4))
    im = catalejo(im, 256 + 6 * math.sin(t * 1.3), 88 + 3 * math.sin(t * 1.9), 72); cara(im, "banquero", 24, 82, t, None, "susto" if t > n else "normal", 1); entra(im, placa("INVERSOR", "ink", "gold"), t, cuando(43, "inversor") - .1, 48, 60, -140); return im


son(cuando(43, "ningún"), "pito", .7); son(cuando(43, "inversor") - .1, "pop")


def s_tierras(t):
    v = cuando(44, "Una parcela") - .1; j = cuando(44, "el jornal") - .2; im = giro(t, "green", "pine")
    if t < v:
        im = mapa_costa(False, False).copy(); g = trozo_poyais("mint", 2.2); pega(im, g, 64, 6)
        for k in range(12):
            x, y = 116 + k % 4 * 46, 44 + k // 4 * 38; d = lapiz(im); d.rectangle((x, y, x + 38, y + 30), outline=C["pine"], fill=C["green" if k % 2 else "mint"]); pega(im, cartel("VENDIDO", 8).resize((38, 21), Image.NEAREST), x, y + 4) if t > ini(44) + .15 + k * .06 else None
        return im
    c = capa(112, 74); d = lapiz(c); d.polygon([(24, 8), (108, 8), (88, 68), (3, 68)], fill=C["brown"]); d.polygon([(26, 4), (110, 4), (90, 62), (5, 62)], fill=C["green"]); [d.line((x, y, x + 3, y - 5), fill=C["mint"]) for x, y in ((k * 29 % 70 + 22, 12 + k * 13 % 46) for k in range(26))]; pega(im, contorno(c), 30, 78); texto(im, 88, 50, "1 PARCELA", 16, "white", centro=True, sombra="ink")
    if t > j: texto(im, 192, 100, "=", 24, "gold", centro=True, sombra="ink"); e = sale(t - j, .3); texto(im, 298 + 200 * (1 - e), 50, "1 JORNAL", 16, "white", centro=True, sombra="ink"); f = figura("hastie"); pega(im, f, 240 + 200 * (1 - e), 82); [pega(im, moneda(11, math.cos(t * 4 + k)), 300 + k * 24 + 200 * (1 - e), 108 + 3 * math.sin(t * 4 + k)) for k in range(2)]
    return im


[son(ini(44) + .15 + k * .06, "golpe", .5) for k in range(12)]; son(cuando(44, "Una parcela") - .1, "zas"); son(cuando(44, "el jornal") - .2, "moneda", 1.2)


def s_quinientas(t):
    im = londres(t); n = cuando(45, "quinientas") - .4; q = ("c1", "c2", "hastie", "c3", "zapatero", "picken", "c4", "banquero", "socio"); off = (t - ini(45)) * 16; f = fachada("POYAIS", 92, 112, "wine", "mag"); pega(im, f, 284, 74); [pega(im, figura(q[k % 9], "anda", int(t * 6 + k) % 4), -70 + k * 30 + off, 116 + k % 2 * 5) for k in range(11) if -70 + k * 30 + off < 270]
    if t > n: texto(im, 140, 40, f"{int(500 * sale(t - n, .8))} COMPRADORES", 16, "gold", centro=True, sombra="ink"); texto(im, 140, 64, "(SEGÚN ÉL)", 8, "ink", centro=True, borde="white")
    return im


son(cuando(45, "quinientas") - .4, "moneda"); [son(ini(45) + k * .33, "paso", .7) for k in range(9)]
P += [(36, 0, s_ingenuos), (37, 0, s_lugar), (38, 0, s_setas), (40, 0, s_reconocer), (41, 0, s_interes), (42, 0, s_prestamo), (43, 0, s_ninguno), (44, 0, s_tierras), (45, 0, s_quinientas)]
# ============ 6. EL VIAJE ============
def s_salidas(t):
    im = mapa_britania().copy(); a = ini(46) + .2; b = cuando(46, "El segundo"); texto(im, 300, 152, "LONDRES", 8, "wine", "cream", True); texto(im, 262, 58, "ESCOCIA", 8, "wine", "cream", True); d = lapiz(im); d.ellipse((248, 148, 256, 156), fill=C["red"], outline=C["ink"]); d.ellipse((220, 60, 228, 68), fill=C["red"], outline=C["ink"]); v = barquito().transpose(Image.FLIP_LEFT_RIGHT)
    q = cl((t - a) / 3.4); x, y = ruta(im, [(252, 152), (288, 162), (262, 184), (170, 192), (60, 186), (0, 168)], q); pega(im, v, x - 28, y - 40 + 2 * math.sin(t * 5)) if x > 20 else None
    if t > b: q = cl((t - b) / 2.8); x, y = ruta(im, [(224, 64), (252, 40), (222, 14), (160, 12), (110, 50), (40, 84), (0, 100)], q); pega(im, v, x - 28, y - 40 + 2 * math.sin(t * 5 + 1))
    entra(im, calendario("SEPTIEMBRE", "1822", 88), t, cuando(46, "en septiembre") - .1, 280, 84, 100); entra(im, calendario("ENERO", "1823", 88), t, cuando(46, "enero") - .2, 22, 14, 0, -90); return im


son(ini(46) + .2, "ola"); son(cuando(46, "en septiembre") - .1, "papel"); son(cuando(46, "El segundo"), "ola"); son(cuando(46, "enero") - .2, "papel")


def abordo(t):
    a = 1.3 * math.sin(t * 1.5); im = camarote().copy(); return im


def s_banquero(t):
    im = abordo(t); ojo_buey(im, 60, 74, 26, t); farol(im, 200, t); b = 2.5 * math.sin(t * 1.5); cara(im, "banquero", 214, 216 - 134 * sale(t - ini(47) + .1, .35) + b, t, None, "normal", -1); d = cuando(47, "para dirigir"); entra(im, placa("BANQUERO", "ink", "gold", t=16), t, cuando(47, "un banquero") - .05, 24, 118, -180); entra(im, placa("PARA UN BANCO QUE NO EXISTE", "white", "wine"), t, cuando(47, "Banco"), 6, 146, -240); return im


son(ini(47), "ola"); son(cuando(47, "un banquero"), "pop"); son(cuando(47, "Banco"), "pop")


@lru_cache(None)
def zapato(k=2):
    c = capa(44, 32); d = lapiz(c); d.polygon([(4, 4), (16, 4), (20, 12), (38, 18), (41, 24), (22, 24), (12, 18), (9, 28), (4, 28)], fill=C["mag"]); d.line([(16, 5), (21, 13), (36, 18)], fill=C["blush"], width=2); d.rectangle((20, 11, 26, 16), fill=C["gold"]); return amplia(contorno(c), k)


@lru_cache(None)
def teatro():
    c = Image.new("RGBA", (200, 93), C["gold"]); d = lapiz(c); d.rectangle((0, 70, 200, 93), fill=C["brown"]); d.ellipse((60, 12, 140, 84), fill=C["cream"])
    for x in list(range(0, 48, 10)) + list(range(152, 200, 10)): d.rectangle((x, 0, x + 9, 80), fill=C["red" if (x // 10) % 2 else "wine"])
    d.rectangle((0, 0, 200, 12), fill=C["red"]); [d.pieslice((x, 2, x + 24, 24), 0, 180, fill=C["wine"]) for x in range(0, 200, 25)]; pega(c, figura("picken", "viva"), 72, 8); return c


nube_teatro = lru_cache(None)(lambda: nube_pensar(212, 104, teatro()))


def s_oficios(t):
    j = cuando(48, "Y un joven") - .05; im = abordo(t); b = 2.5 * math.sin(t * 1.5)
    if t < j:
        ojo_buey(im, 320, 66, 26, t); farol(im, 190, t); cara(im, "zapatero", 34, 216 - 134 * sale(t - ini(48) + .1, .35) + b, t, None, "normal", 1); o = cuando(48, "nombrado"); entra(im, placa("ZAPATERO", "ink", "gold", t=16), t, ini(48) + .1, 176, 108, 220)
        if t > o: entra(im, placa("OFICIAL DE LA PRINCESA", "white", "wine"), t, o + .3, 176, 138, 220); pega(im, zapato(), 176, 40 - 100 * (1 - rebote(t - o, .5)) + b); destello(im, 250, 50, t)
        return im
    ojo_buey(im, 60, 60, 26, t); farol(im, 130, t); cara(im, "picken", 34, 216 - 134 * sale(t - j, .35) + b, t, None, "pillo" if t > cuando(48, "dirigir") else "normal", 1); v = cuando(48, "convencido"); e = sale(t - v, .35)
    if t > v: n = nube_teatro(); n = n if e >= 1 else n.resize((max(1, int(n.width * e)), max(1, int(n.height * e))), Image.NEAREST); d = lapiz(im); [d.ellipse((x - r, y - r, x + r, y + r), fill=C["white"], outline=C["ink"]) for x, y, r in ((146, 108, 4), (160, 98, 6))]; pega(im, n, 158 + (216 - n.width) // 2, 12 + (108 - n.height) // 2)
    entra(im, placa("EL TEATRO", "ink", "gold", t=16), t, cuando(48, "teatro") - .1, 196, 132, 200); return im


son(ini(48) + .1, "pop"); son(cuando(48, "nombrado"), "brillo", .8); son(cuando(48, "Y un joven"), "zas"); son(cuando(48, "convencido"), "pop"); son(cuando(48, "teatro") - .1, "telon")


def s_esejoven(t):
    k = sale(t - ini(49) + .1, .3); im = giro(t, "dusk", "navy"); sp = amplia(retrato("picken", 0, parpadeo(t), 0), 2); pega(im, sp, 72, 12 + 60 * (1 - k)); d = lapiz(im); q = cl((t - ini(49) - .25) / .5); d.arc((104, 34, 280, 210), -90, -90 + 360 * q, fill=C["ink"], width=10); d.arc((106, 36, 278, 208), -90, -90 + 360 * q, fill=C["red"], width=6)
    if q >= 1: flecha(im, 372 - 6 * abs(math.sin(t * 6)), 60, 292 - 6 * abs(math.sin(t * 6)), 96, "gold", 7)
    return im


son(ini(49), "foco"); son(ini(49) + .25, "tacha", 1.2)


def s_despedida(t):
    im = muelle(t); a, r = ini(50), cuando(50, "Y anunció"); g = cuando(50, "las mujeres"); pega(im, barril(), 60, 148); pega(im, barril(), 86, 148); pega(im, figura("macgregor", "viva" if t > r and int(t * 3) % 2 else "senala", brazo=6), 58, 77); P_ = ((figura("hastie", izq=True), 0), (mujer("wine", "mag", izq=True), 0), (crio(izq=True), 26), (figura("c1", izq=True), 0), (mujer("blue", "sky", izq=True, saluda=True), 0), (crio("red", "brown", izq=True), 26), (figura("zapatero", izq=True), 0), (figura("picken", izq=True), 0)); x = 150
    for k, (sp, dy) in enumerate(P_): pega(im, sp, x, 112 + dy - (2 * abs(math.sin(t * 6 + k)) if t > g else 0)); x += 28 if dy == 0 else 18
    if t > r: entra(im, placa("¡REGALO!", "ink", "gold", t=16), t, r, 8, 12, 0, -40)
    entra(im, placa("MUJERES Y NIÑOS: GRATIS", "white", "red"), t, g, 8, 44, -240); return im


son(ini(50), "gaviota"); son(cuando(50, "Y anunció"), "brillo"); son(cuando(50, "las mujeres"), "pop"); son(cuando(50, "gratis"), "moneda")


def s_salvas(t):
    a = cuando(51, "seis") - .15; v = fin(51) - .3; im = alta_mar(t, "dia"); y = 26 + 2 * math.sin(t * 2); pega(im, velero(), 96, y); espuma(im, 110, y + 134, t); d = lapiz(im)
    for k in range(6):
        q = t - a - k * .17; x = 134 + k * 18 - 0
        if 0 < q < 1.3:
            r = 5 + 14 * sale(q, .5); yy = y + 112 + 9 * q - 16 * q * q * .4; [d.ellipse((x + dx * r - r * .7, yy + dy * r - r * .7, x + dx * r + r * .7, yy + dy * r + r * .7), fill=C["ice" if (dx + dy) % 2 else "white"]) for dx, dy in ((-.6, 0), (.5, .2), (0, -.6)) if q < .9 or k % 2]
            if q < .12: d.ellipse((x - 9, yy - 9, x + 9, yy + 9), fill=C["gold"]); d.ellipse((x - 5, yy - 5, x + 5, yy + 5), fill=C["white"])
    if t > v: [texto(im, x0, y0 - 3 * abs(math.sin(t * 9 + k)), "¡VIVA!", 16, c, centro=True, sombra="ink") for k, (x0, y0, c) in enumerate(((56, 40, "gold"), (330, 30, "cream"), (330, 84, "gold"))) if t > v + k * .22]
    return tiembla(im, t, a, 2)


[son(cuando(51, "seis") - .15 + k * .17, "canon", .8) for k in range(6)]; [son(fin(51) - .3 + k * .22, "viva") for k in range(3)]


def s_57(t):
    c = cuando(52, "apareció") - .15; p = cuando(52, "preciosa") - .15; a = ini(52)
    if t < c: q = cl((t - a) / max(.1, c - a - .35)); n = int(57 * q); tipo = ("noche", "dia")[int(q * 7.9) % 2] if q < 1 else "dia"; im = alta_mar(t, tipo); y = 58 + 6 * math.sin(t * 3); pega(im, velero(), 150, y - 26); espuma(im, 164, y + 106, t); texto(im, 74, 60, str(n), 24, "gold", centro=True, sombra="ink"); texto(im, 74, 92, "DÍAS", 16, "white", centro=True, sombra="ink"); return im
    im = playa(t, "dia", False); x = 10 + 14 * (t - c); pega(im, barquito(), x, 112 + 2 * math.sin(t * 3)); d = lapiz(im); [d.arc((x0, y0 + 2 * math.sin(t * 6 + k), x0 + 8, y0 + 6), 200, 340, fill=C["ink"]) for k, (x0, y0) in enumerate(((120, 50), (134, 56), (108, 60)))]
    if t > p: e = int(10 * sale(t - p, .2)); d.rectangle((0, 0, W - 1, H - 1), outline=C["white"], width=e); texto(im, 118, 26, "POYAIS", 24, "white", centro=True, sombra="red"); [destello(im, 210 + k * 44, 60 + (k * 31) % 50, t + k * .25) for k in range(4)]
    return im


son(ini(52), "ola"); son(ini(52) + .8, "tic"); son(cuando(52, "apareció") - .15, "gaviota"); son(cuando(52, "preciosa") - .15, "flash")


def s_busca(t):
    q = t - ini(53); im = capa(); x = -60 * q; f = playa(t, "dia", False); f = f.resize((768, 432), Image.NEAREST).crop((int(80 + 70 * q), 130, int(80 + 70 * q) + W, 130 + H)).copy(); im = catalejo(f, 192, 92, 84); c = cuando(53, "Buscaron la")
    for s, t0, xx in (("¿EL PUERTO?", cuando(53, "el puerto") - .1, 54), ("¿LA CIUDAD?", cuando(53, "la ciudad") - .1, 330)): texto(im, xx, 24, s, 8, "gold", centro=True) if t > t0 else None
    return im


son(cuando(53, "el puerto") - .1, "pito", .5); son(cuando(53, "la ciudad") - .1, "pito", .5)


def s_tiendas(t):
    e = cuando(54, "viviendo") - .1; im = claro(t, cam=0); [pega(im, sp, x, y) for sp, x, y in ((figura("c1", "sentado"), 104, 124), (figura("c3", "sentado", izq=True), 172, 126), (mujer("blue", "sky"), 262, 122), (figura("c4"), 6, 122))]
    d = lapiz(im); [d.line((150 + k * 6, 188, 158 - k * 4, 180), fill=C["choco"], width=3) for k in range(3)]; d.polygon([(148, 184), (154, 170 + 3 * math.sin(t * 12)), (158, 178), (162, 168 + 3 * math.cos(t * 10)), (166, 184)], fill=C["orange"]); d.polygon([(153, 184), (157, 176), (162, 184)], fill=C["gold"])
    if t < e: im = catalejo(im, 170 + 10 * math.sin(t), 112, 84)
    elif t < e + .4: im = catalejo(im, 192, 108, 84 + 180 * (t - e) / .4)
    return im


son(ini(54) + .2, "pito", .4); son(cuando(54, "viviendo") - .1, "ola", .7)
P += [(46, 0, s_salidas), (47, 0, s_banquero), (48, 0, s_oficios), (49, 0, s_esejoven), (50, 0, s_despedida), (51, 0, s_salvas), (52, 0, s_57), (53, 0, s_busca), (54, 0, s_tiendas)]


# ============ 7. POYAIS ============
@lru_cache(None)
def fantasma(tipo): return silueta(edificio(tipo), "white")


def s_nohabia(t):
    im = selva(t, cam=-4 * (t - ini(55))); a, b = cuando(55, "ciudad"), cuando(55, "banco"); se_borra(im, fantasma("palacio"), 34, 110, .55 * (1 - cl((t - a) / .9))); se_borra(im, fantasma("cupula"), 158, 72, .55 * (1 - cl((t - a - .1) / .9))); se_borra(im, fantasma("banco"), 262, 118, .55 * (1 - cl((t - b) / .9))); return im


def s_ladrillos(t):
    q = t - ini(56); im = selva(t, cam=10 - 7 * q); pega(im, ruina(), 118 - 9 * q, 80); pega(im, follaje(17, 560, 60, "pine", "green", 26), -20 - 14 * q, 164); return lianas(im, t)


def s_barcoido(t):
    b = cuando(57, "con el botiquín") - .1; q = t - ini(57); im = playa(t, "ocaso"); w = max(24, int(100 - 9 * q)); h = w * 140 // 190; pega(im, velero().resize((w, h), Image.NEAREST), 60 - 5 * q, 146 - h); [pega(im, sp, x, y) for sp, x, y in ((cajon_(40, 30), 214, 160), (cajon_(34, 26), 258, 166), (cajon_(30, 22), 226, 140), (figura("c1", izq=True), 322, 116), (mujer("wine", "mag", izq=True), 294, 118))]
    if t > b: d = lapiz(im); [d.line((x, 156, x + 4, 156), fill=C["cream"]) or d.line((x, 186, x + 4, 186), fill=C["cream"]) for x in range(150, 196, 8)]; [d.line((150, y, 150, y + 4), fill=C["cream"]) or d.line((198, y, 198, y + 4), fill=C["cream"]) for y in range(157, 186, 8)]; d.rectangle((171, 163, 177, 179), fill=C["red"]); d.rectangle((166, 168, 182, 174), fill=C["red"])
    return im


son(ini(57), "ola")


def s_lluvias(t):
    a = ini(58); f = cuando(58, "Y con"); n = 4 - sum(t > f + .35 + k * .5 for k in range(3)); im = claro(t, True, n); lluvia(im, t, 110, "slate"); lluvia(im, t + 5, 50, "blue"); return im


son(ini(58) - .1, "lluvia", 1.2); son(ini(58) + .3, "trueno", .8); [son(cuando(58, "Y con") + .35 + k * .5, "apaga") for k in range(3)]


def s_goleta(t):
    im = alta_mar(t, "gris"); q = t - ini(59); w = int(70 + 14 * min(q, 3)); g = goleta().resize((w, w * 84 // 104), Image.NEAREST); pega(im, g, 250 - 26 * q, 140 - g.height + 14 + 2 * math.sin(t * 2)); d = lapiz(im); d.polygon([(0, 178), (160, 172), (W, 184), (W, H), (0, H)], fill=C["tan"]); [pega(im, sp, x, 118) for sp, x in ((figura("c3"), 20), (mujer("blue", "sky"), 54), (figura("c4"), 92))]; entra(im, placa("MAYO DE 1823", "white", "ink", "gold"), t, ini(59) + .1, 14, 12, -160); return im


son(ini(59), "ola")


def s_anulado(t):
    n = cuando(59, "el papel"); x = cuando(59, "anulado") - .1; im = selva(t); cara(im, "rey", 14, 82, t, None, "firme", 1); e = sale(t - n + .1, .35); pega(im, concesion(10, True), 150 + 240 * (1 - e), 22); sella(im, "ANULADO", t, x, 258, 92, "red", 9, 24); return tiembla(im, t, x + .1, 2)


son(cuando(59, "el papel") - .1, "papel"); son(cuando(59, "anulado") - .1, "sello", 1.3)


def s_lealtad(t):
    im = playa(t, "gris"); pega(im, figura("rey", "senala"), 40, 116); [pega(im, sp, x, 116 + (i % 2) * 5) for i, (sp, x) in enumerate(((figura("c1", izq=True), 210), (mujer("wine", "mag", izq=True), 240), (figura("hastie", izq=True), 268), (figura("c3", izq=True), 298), (mujer("blue", "sky", izq=True), 326)))]; entra(im, placa("JURAR LEALTAD", "white", "ink", "gold", 16), t, cuando(60, "O le") + .1, 20, 24, -260); entra(im, placa("O MARCHARSE", "white", "ink", "gold", 16), t, cuando(60, "o se") - .05, 180, 58, 260); return im


son(cuando(60, "O le") + .1, "pop", .6); son(cuando(60, "o se") - .05, "pop", .6)


def cruces(im, y=150):
    d = lapiz(im)
    for x, h in ((52, 28), (92, 24), (130, 30), (172, 26), (212, 28), (254, 24), (296, 30), (334, 26)): yy = y + (x * 7) % 11; d.rectangle((x - 2, yy - h, x + 2, yy + 6), fill=C["ink"]); d.rectangle((x - 8, yy - h + 7, x + 8, yy - h + 11), fill=C["ink"])


def s_belice(t):
    p = cuando(61, "Para la") - .1; q = t - ini(61)
    if t < p: im = alta_mar(t, "ocaso"); pega(im, goleta(), 40 + 18 * q, 74 + 2 * math.sin(t * 2)); texto(im, 320, 40, "BELICE", 16, "cream", centro=True, sombra="ink"); return im
    im = fondo_mar("tormenta").copy(); d = lapiz(im); d.polygon([(0, 160), (120, 146), (260, 144), (W, 158), (W, H), (0, H)], fill=C["coal"]); cruces(im, 158); lluvia(im, t, 90, "slate"); return im


son(ini(61), "ola"); son(cuando(61, "Para la") - .1, "campana", .9); son(cuando(61, "Para la") - .1, "lluvia", .8)


def s_cifras(t):
    a, b, c = ini(62) + .1, cuando(62, "murieron") + .1, cuando(62, "Menos") - .1; im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); n = int(250 * cl((t - a) / 1.0)); m = int(180 * cl((t - b) / 1.6)); r = random.Random(4); o = list(range(250)); r.shuffle(o); pos = {v: k for k, v in enumerate(o)}
    for k in range(n):
        x, y = 30 + k % 25 * 13, 50 + k // 25 * 12; j = pos[k]; col = "coal" if j < m else "slate" if j < 201 and t > c else "gold" if t > c else "cream"; d.rectangle((x + 1, y, x + 4, y + 3), fill=C[col]); d.rectangle((x, y + 4, x + 5, y + 9), fill=C[col])
    s, cc = (f"{n} PERSONAS", "cream") if t < b else (f"AL MENOS {m} MUERTOS", "white") if t < c else ("MENOS DE 50 VOLVIERON", "gold"); texto(im, 192, 20, s, 16, cc, centro=True); return im


def s_vacio(t):
    im = muelle(t, "noche", nave=False); d = lapiz(im); pega(im, barril(), 300, 148); m = maleta(); pega(im, m, 146, 182 - m.height); return im


son(cuando(62, "murieron"), "campana", 1.1); son(fin(62) + .3, "ola")
P += [(55, 0, s_nohabia), (56, 0, s_ladrillos), (57, 0, s_barcoido), (58, 0, s_lluvias), (59, 0, s_goleta), (59, "Y llegó", s_anulado), (60, 0, s_lealtad), (61, 0, s_belice), (62, 0, s_cifras), (62, (.3,), s_vacio)]


# ============ 8. LA FUGA ============
def s_diligencia(t):
    m = cuando(63, "MacGregor") - .1
    if t < m:
        im = muelle(t, "noche"); [pega(im, sp, x + 6 * (t - ini(63)), 112) for sp, x in ((anda("hastie", t, 5), 40), (mujer("wine", "mag", paso=int(t * 5) % 2), 78), (anda("c1", t + .3, 5), 116))]; entra(im, calendario("OCTUBRE", "1823", 80), t, ini(63) + .1, 14, 30, 0, -90); return im
    q = t - m; im = camino().copy(); d = lapiz(im); 
    for k in range(6): x = W + 30 - (k * 90 + q * 190) % (W + 90); d.polygon([(x, 160), (x + 14, 100), (x + 28, 160)], fill=C["ink"]); d.polygon([(x + 3, 130), (x + 14, 84), (x + 25, 130)], fill=C["ink"])
    b = abs(math.sin(t * 12)) * 2; x = 40 + 14 * q; p = int(t * 12); d.rectangle((0, 184, W, 186), fill=C["slate"]); dl = diligencia(p % 2).copy(); pega(im, dl, x, 102 - b); r = retrato("macgregor", 0, parpadeo(t), -1, "susto").crop((22, 4, 98, 96)).resize((25, 30), Image.NEAREST); pega(im, r, x + 45, 121 - b); d = lapiz(im); d.line((x + 104, 160 - b, x + 160, 150), fill=C["tan"], width=2); pega(im, caballo(p), x + 118, 132 + b); pega(im, caballo(p + 2), x + 176, 132 - b + 2)
    for k in range(5): r_ = 6 - k; px = x - 4 - k * 11; d.ellipse((px - r_, 182 - r_, px + r_, 182 + r_), fill=C["slate" if k % 2 else "grey"])
    z = W - 170 * (t - cuando(63, "a París") + .5); d.polygon([(z, 50), (z + 82, 50), (z + 90, 60), (z + 82, 70), (z, 70)], fill=C["tan"], outline=C["ink"]); d.rectangle((z + 38, 70, z + 43, 158), fill=C["brown"], outline=C["ink"]); texto(im, z + 42, 57, "PARÍS", 8, "ink", None, True); return im


son(ini(63), "ola", .7); son(ini(63) + .1, "papel"); [son(cuando(63, "MacGregor") - .1 + k * 1.24, "galope") for k in range(3)]


def s_paris(t):
    v = cuando(64, "Volver") - .1; c = cuando(64, "El mismo") - .1; im = cielo("alba").copy(); pega(im, tejados(41, 460, 100, 0, "mag", "dusk", "cream", alt=(24, 50)), -30, 82); pega(im, tejados(47, 460, 90, 0, "dusk", "navy", "gold", alt=(16, 34)), -50, 104); suelo(im, 188)
    texto(im, 56, 22, "PARÍS", 16, "wine", centro=True, borde="cream"); pega(im, figura("macgregor", "senala" if t > v else "pie", brazo=5), 20, 116); m = maleta(); pega(im, m, 78, 189 - m.height)
    if t > v: k = rebote(t - v, .55); s = recortable().resize((248, 113), Image.NEAREST); s = s.resize((max(2, int(248 * min(1, k))), max(2, int(113 * k))), Image.NEAREST); pega(im, s, 108, 189 - s.height)
    if t > c: cae(im, cartel("À VENDRE"), t, c, 238, 48, .5); entra(im, placa("CLIENTES NUEVOS", "ink", "gold"), t, cuando(64, "con clientes"), 218, 14, 0, -40)
    return tiembla(im, t, c + .3, 2)


son(cuando(64, "Volver") - .1, "telon"); son(cuando(64, "Volver"), "brillo", .7); son(cuando(64, "El mismo") + .15, "golpe"); son(cuando(64, "con clientes"), "pop")


def s_pasaportes(t):
    n = cuando(65, "Treinta") - .1; b = cuando(65, "la burocracia") - .1; im = ventanilla().copy(); cara(im, "frances", 210, 54, t, None, "normal", -1); d = lapiz(im); d.rectangle((196, 146, 344, 152), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 152, W, H), fill=C["brown"]); [d.rectangle((x, 160, x + 50, 212), outline=C["choco"], width=2) for x in range(4, W, 62)]
    q = ("c2", "c1", "banquero", "c4", "picken", "socio"); m = min(6, int((t - n) * 4) + 1) if t > n else 1; [pega(im, figura(q[k]), 150 - k * 30, 122) for k in range(m)]; sella(im, "ALTO", t, b, 92, 40, "red", 6, 24) if t < n else None
    if t > n: texto(im, 96, 30, f"+{int(30 * cl((t - n) / .8))}", 24, "wine", centro=True, borde="white"); texto(im, 96, 62, "PASAPORTES", 16, "wine", centro=True, borde="white"); [pega(im, pasaporte(), 334 - k * 7, 104 - k * 3) for k in range(min(4, int((t - n) * 4)))]
    return im


son(cuando(65, "la burocracia") - .1, "sello", 1.4); [son(cuando(65, "Treinta") - .1 + k * .25, "papel", .8) for k in range(5)]


@lru_cache(None)
def globo(k=0):
    c = capa(76, 92); d = lapiz(c); d.ellipse((6, 4, 68, 66), fill=C["blue"]); r = random.Random(3)
    for j in range(5): x = (j * 34 + k * 5) % 130 - 34; d.ellipse((x, 14 + j * 9 % 34, x + 24, 28 + j * 9 % 34), fill=C["green"]); d.ellipse((x + 10, 22 + j * 9 % 34, x + 32, 34 + j * 9 % 34), fill=C["mint"])
    a = np.array(c); yy, xx = np.mgrid[:92, :76]; a[(np.hypot(xx - 37, yy - 35) > 31)] = 0; c = Image.fromarray(a); d = lapiz(c); d.arc((2, 0, 72, 70), -60, 130, fill=C["gold"], width=3); d.rectangle((34, 68, 40, 82), fill=C["gold"]); d.rectangle((20, 82, 54, 88), fill=C["brown"]); return contorno(c)


def s_funcionario(t):
    a = cuando(66, "nunca") - .1; im = giro(t, "blue", "navy"); cara(im, "frances", 26, 82, t, None, "susto" if t > a else "normal", 1 if int(t * 1.4) % 2 else -1); pega(im, amplia(globo(int(t * 12) % 26), 1), 172, 104); d = lapiz(im)
    if t > ini(66) + .5: dice(im, 128, 18, ["¿POYAIS?"], 26, t=16)
    if t > a: [texto(im, x + 3 * math.sin(t * 4 + k), y, "?", 24, "gold", centro=True, sombra="ink") for k, (x, y) in enumerate(((300, 70), (344, 104), (276, 128))) if t > a + k * .25]
    return im


son(ini(66) + .5, "pop"); [son(cuando(66, "nunca") - .1 + k * .25, "pop", .7) for k in range(3)]


def s_absuelto(t):
    j = cuando(67, "y en") - .1; s = cuando(67, "¿La") - .1; b = cuando(67, "Absuelto") - .1
    if t < j: im = cielo("noche").copy(); pega(im, tejados(47, 460, 100, 0, "ink", "coal", "gold", alt=(20, 46)), -50, 92); suelo(im, 188); q = t - ini(67); x = 120 + 30 * q; [pega(im, anda(k, t + o), x + dx, 115) for k, o, dx in (("agente", 0, -40), ("macgregor", .2, 0), ("agente", .4, 40))]; texto(im, 192, 40, "DETENIDO", 24, "white", centro=True, sombra="red"); return im
    im = tribunal().copy(); cara(im, "macgregor", 34, 82, t, None, "pillo" if t > b else "pena" if t < s else "normal", 0, guino=t > b + .5, sombrero=False); estrado(im, 280, 170, 112); r = retrato("banquero", 0, parpadeo(t), -1, "firme", False); im2 = im.copy(); pega(im2, con_peluca(r), 220, 10); im2.paste(im.crop((180, 106, W, H)), (180, 106)); im = im2; pega(im, maza(-38 if t < b - .1 else 0), 296, 58 - (16 if t < b - .1 else 0)) if t > s else None
    entra(im, placa("1826", "white", "wine", t=16), t, j, 14, 18, -100); sella(im, "ABSUELTO", t, b, 262, 154, "green", 5, 24); return tiembla(im, t, b)


son(ini(67), "silbato", .7); son(cuando(67, "y en") - .1, "zas"); son(cuando(67, "¿La") - .1, "mecha", .6); son(cuando(67, "Absuelto") - .1, "maza", 1.5); son(cuando(67, "Absuelto"), "sello", 1.2)


def s_socio(t):
    im = Image.new("RGBA", (W, H), C["coal"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["ink"], width=2) for y in range(0, H, 24)]; [d.line((x + (y // 24 % 2) * 24, y, x + (y // 24 % 2) * 24, y + 24), fill=C["ink"], width=2) for y in range(0, H, 24) for x in range(0, W, 48)]; cara(im, "socio", 132, 82, t, None, "susto" if t > cuando(68, "socios") else "pena", 0); rejas(im, sale(t - ini(68) - .2, .25)); entra(im, placa("EL SOCIO", "ink", "gold", t=16), t, cuando(68, "uno"), 124, 20, 0, -50); return tiembla(im, t, ini(68) + .4)


son(ini(68) + .4, "cerrojo", 1.4); son(cuando(68, "uno"), "pop")


def s_diezanos(t):
    im = londres(t, cupula=70); n = 1827 + int(10.99 * cl((t - ini(69)) / max(1, fin(69) - ini(69) - .2))); pega(im, calendario("AÑO", str(n), 92), 146, 16 + (n % 2) * 2); pega(im, figura("macgregor", "senala", brazo=4 * (n % 2)), 160, 116); [pega(im, figura(k, "anda", int(t * 8 + i) % 4, izq=True), W - ((t - ini(69)) * 90 + i * 60) % (W - 170), 116) for i, k in enumerate(("c1", "c2", "banquero"))]; pega(im, cartel(), 14, 88); return im


[son(ini(69) + k * .28, "papel", .7) for k in range(11)]
P += [(63, 0, s_diligencia), (64, 0, s_paris), (65, 0, s_pasaportes), (66, 0, s_funcionario), (67, 0, s_absuelto), (68, 0, s_socio), (69, 0, s_diezanos)]
# ============ 9. EL DETALLE ============
def s_noencaja2(t): im = giro(t, "dusk", "navy"); encaje(im, t, ini(70) + .1); d = lapiz(im); return im


[son(ini(70) + .1 + (math.pi / 2 + k * math.pi) / 5.2, "maza", .6) for k in range(3)]


def s_prometida(t):
    im = cielo("ocaso").copy(); pega(im, montes(21, "dusk", None, (60, 96)), -60, 62); suelo(im, 180, "wine", "choco"); h = lapiz(im)
    for s, w, x in (("opera", "ópera", 24), ("cupula", "catedral", 150), ("palacio", "palacio", 244)):
        t0 = cuando(71, w) - .1; sp = edificio(s); brota(im, sp, t, t0, x + sp.width // 2, 184); entra(im, placa({"cupula": "CATEDRAL", "opera": "ÓPERA"}.get(s, "PALACIO"), "ink", "gold"), t, t0 + .15, x + sp.width // 2 - 30, 44 if s == "cupula" else 74, 0, -30)
    if t < cuando(71, "ópera") + .1: g = libro(GUIA, "pine", 92, 116, "1822"); k = sale(t - ini(71) + .1, .35); u = cl((t - cuando(71, "ópera") + .3) / .35); pega(im, g, 146, 30 + 200 * (1 - k) - 190 * u * u)
    return im


son(ini(71), "zas"); [son(cuando(71, w) - .1, "pop", 1.2) for w in ("ópera", "catedral", "palacio")]


@lru_cache(None)
def reproductor():
    c = capa(112, 78); d = lapiz(c); d.rounded_rectangle((1, 1, 110, 76), 5, fill=C["ink"], outline=C["slate"], width=2); c.paste(cielo("ocaso").crop((100, 70, 202, 126)), (5, 5)); pega(c, edificio("cupula").resize((42, 56), Image.NEAREST), 34, 6); d = lapiz(c); d.rectangle((5, 61, 106, 72), fill=C["ink"]); d.rectangle((9, 65, 102, 68), fill=C["slate"]); d.rectangle((9, 65, 50, 68), fill=C["red"]); d.rounded_rectangle((40, 22, 72, 44), 5, fill=C["red"]); d.polygon([(51, 27), (51, 39), (62, 33)], fill=C["white"]); return contorno(c)


@lru_cache(None)
def hoja_prensa():
    c = capa(92, 108); d = lapiz(c); d.rectangle((1, 1, 90, 106), fill=C["cream"]); texto(c, 46, 7, "POYAIS", 8, "ink", None, True); d.line((6, 18, 85, 18), fill=C["ink"]); texto(c, 46, 24, "¡CON ÓPERA!", 8, "wine", None, True); [d.line((x, y, x + 34, y), fill=C["grey"]) for x in (8, 49) for y in range(40, 102, 6)]; d.rectangle((49, 38, 84, 62), fill=C["sand"]); return contorno(c)


def s_repiten(t):
    im = giro(t, "wine", "choco"); a = ini(72) + .12; b = cuando(72, "artículos") - .1; v = cuando(72, "vídeos") - .1; pila = libro(["EL PAÍS", "QUE NO", "EXISTÍA"], "blue", 84, 108)
    if t > a: pega(im, gira(pila, 6), 20, 32 - 160 * (1 - rebote(t - a, .4)))
    if t > b: pega(im, gira(hoja_prensa(), -4), 138, 34 - 160 * (1 - rebote(t - b, .4)))
    if t > v: pega(im, gira(reproductor(), 3), 256, 52 - 160 * (1 - rebote(t - v, .4)))
    return im


son(ini(72) + .25, "golpe", .8); [son(cuando(72, w) + .05, "golpe", .8) for w in ("artículos", "vídeos")]


@lru_cache(None)
def abierto():
    """La guía abierta por la mitad, 300x150."""
    c = capa(302, 152); d = lapiz(c); d.rectangle((1, 8, 300, 150), fill=C["pine"]); d.polygon([(6, 6), (80, 2), (150, 10), (150, 146), (80, 140), (6, 144)], fill=C["cream"]); d.polygon([(295, 6), (221, 2), (151, 10), (151, 146), (221, 140), (295, 144)], fill=C["cream"]); d.polygon([(146, 9), (150, 10), (150, 146), (146, 145)], fill=C["sand"]); d.polygon([(151, 10), (155, 9), (155, 145), (151, 146)], fill=C["tan"]); r = random.Random(8)
    for x0 in (16, 168):
        for y in range(18, 136, 8):
            x = x0
            while x < x0 + 112: w = r.randint(5, 18); d.line((x, y, min(x0 + 116, x + w), y), fill=C["grey"], width=2); x += w + 4
    return contorno(c)


def lente(im, x, y, r, pinta=None):
    e = lapiz(im); e.line((x + r * .7, y + r * .7, x + r * 1.55, y + r * 1.55), fill=C["ink"], width=12); e.line((x + r * .7, y + r * .7, x + r * 1.53, y + r * 1.53), fill=C["brown"], width=8); c = capa(2 * r + 4, 2 * r + 4); d = lapiz(c); d.ellipse((1, 1, 2 * r + 2, 2 * r + 2), fill=C["white"]); pinta(c, d) if pinta else None; d.ellipse((1, 1, 2 * r + 2, 2 * r + 2), outline=C["gold"], width=5); pega(im, contorno(c), int(x - r), int(y - r))


def s_buscado(t):
    h = cuando(73, "Habla") - .1; im = escritorio(False).copy(); pega(im, abierto(), 42, 18)
    if t < h: u = t - ini(73); x = 110 + 90 * abs(math.sin(u * 1.5)); y = 60 + 26 * math.sin(u * 2.3); lente(im, x, y, 34, lambda c, d: [d.line((12, yy, 58, yy), fill=C["slate"], width=4) for yy in (22, 34, 46)]); return im
    for k, (s, w) in enumerate((("CAPITAL", "capital"), ("TIERRAS", "tierras"), ("COSECHAS", "cosechas"))):
        t0 = cuando(73, w) - .1; y = 34 + k * 40
        if t > t0: d = lapiz(im); d.rectangle((92, y - 6, 292, y + 24), fill=C["white"], outline=C["ink"], width=2); texto(im, 104, y + 2, s, 16, "ink", None); visto(im, 272, y + 8, 11, 5)
    return im


son(ini(73), "papel"); son(ini(73) + 1.2, "papel", .7); [son(cuando(73, w) - .1, "pop") for w in ("capital", "tierras", "cosechas")]


def s_noesta(t):
    im = escritorio(False).copy(); pega(im, abierto(), 42, 18); T = [("ÓPERA", ini(74), cuando(74, "No está") - .1), ("CATEDRAL", cuando(74, "¿La cat") - .1, cuando(74, "¿El pal") - .75), ("PALACIO", cuando(74, "¿El pal") - .1, cuando(74, "Tampoco") - .1)]
    for k, (s, a, b) in enumerate(T):
        y = 26 + k * 46
        if t > a: d = lapiz(im); d.rectangle((36, y - 4, 350, y + 32), fill=C["white"], outline=C["ink"], width=2); texto(im, 46, y + 8, f"¿{s}?", 16, "ink", None); sella(im, ("NO ESTÁ", "NO ESTÁ", "TAMPOCO")[k], t, b, 282, y + 14, "red", 4 if k % 2 else -4)
    return tiembla(im, t, T[2][2], 3)


son(ini(74), "pop"); son(cuando(74, "¿La cat") - .1, "pop"); son(cuando(74, "¿El pal") - .1, "pop"); [son(x, "sello", 1.4) for x in (cuando(74, "No está") - .1, cuando(74, "¿El pal") - .75, cuando(74, "Tampoco") - .1)]


def s_teatro(t):
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); d.rectangle((60, 30, 324, 160), fill=C["choco"]); d.polygon([(60, 160), (324, 160), (364, 192), (20, 192)], fill=C["brown"]); [d.line((192 + (x - 192) * .77, 160, x, 192), fill=C["choco"]) for x in range(20, 370, 24)]; x = 192 + 70 * math.sin((t - ini(75)) * 2.2); d.polygon([(x - 8, 0), (x + 8, 0), (x + 40, 176), (x - 40, 176)], fill=C["brown"]); d.ellipse((x - 42, 164, x + 42, 186), fill=C["gold"]); d.ellipse((x - 34, 167, x + 34, 183), fill=C["cream"]); telon(im, .42, t); texto(im, 192, 74 + 3 * math.sin(t * 4), "?", 24, "gold", centro=True, sombra="ink"); return im


son(ini(75), "telon"); son(ini(75) + .3, "foco")


def s_hastie(t):
    f = cuando(76, "con su familia") - .1; p = cuando(76, "perdió") - .1; im = playa(t, "ocaso"); 
    if t < f: cara(im, "hastie", 34, 82, t, None, "normal", 1); entra(im, placa("JAMES HASTIE", "ink", "gold", t=16), t, cuando(76, "James"), 170, 60, 220); entra(im, placa("ASERRADOR", "white", "wine"), t, cuando(76, "aserrador"), 170, 92, 220); return im
    pega(im, figura("hastie"), 118, 116); pega(im, mujer("wine", "mag", izq=True), 236, 116); k = 1 - cl((t - p) / 1.2); se_borra(im, crio("blue", "brown"), 170, 142, k); se_borra(im, crio("red", "brown", izq=True), 204, 142, 1 - cl((t - p - .35) / 1.2)); return im


son(cuando(76, "James"), "pop"); son(cuando(76, "aserrador"), "pop"); son(cuando(76, "perdió"), "campana", .8)


def s_pasajero(t):
    j = cuando(77, "Aquel") - .1
    if t < j:
        im = escritorio().copy(); llama(im, 28, 14, t); pega(im, gira(libro(RELATO, "wine", 96, 124, "1823"), 4), 52, 26); d = lapiz(im); e = sale(t - cuando(77, "la idea") + .1, .35); n = nube_teatro().resize((160, 80), Image.NEAREST)
        if e > 0: n = n.resize((max(1, int(160 * e)), max(1, int(80 * e))), Image.NEAREST); [d.ellipse((x - r, y - r, x + r, y + r), fill=C["white"], outline=C["ink"]) for x, y, r in ((176, 104, 4), (188, 94, 6))]; pega(im, n, 196 + (160 - n.width) // 2, 40 + (80 - n.height) // 2)
        entra(im, placa("IDEA DE UN PASAJERO", "white", "wine"), t, cuando(77, "un pasajero") - .1, 194, 130, 200); return im
    return s_esejoven(ini(49) + (t - j))


son(ini(77), "papel"); son(cuando(77, "la idea"), "pop"); son(cuando(77, "un pasajero") - .1, "pop"); son(cuando(77, "Aquel") - .1, "foco"); son(cuando(77, "Aquel") + .15, "tacha", 1.2)


@lru_cache(None)
def declaracion(n=6):
    c = capa(232, 152); d = lapiz(c); d.rectangle((1, 1, 230, 150), fill=C["cream"]); d.rectangle((1, 1, 230, 150), outline=C["tan"], width=2); texto(c, 116, 11, "DECLARACIÓN JURADA", 8, "ink", None, True); d.line((16, 24, 214, 24), fill=C["tan"]); r = random.Random(5)
    for y in range(32, 78, 8):
        x = 16
        while x < 206: w = r.randint(6, 22); d.line((x, y, min(214, x + w), y), fill=C["slate"]); x += w + 4
    for k in range(6):
        x, y = 16 + k % 3 * 70, 108 + k // 3 * 28; d.line((x, y, x + 58, y), fill=C["tan"])
        if k < n:
            if k == 4: d.line((x + 22, y - 14, x + 36, y - 2), fill=C["navy"], width=3); d.line((x + 36, y - 14, x + 22, y - 2), fill=C["navy"], width=3)
            else: q = random.Random(k); d.line([(x + 4 + j * 5, y - 3 - q.randint(0, 11)) for j in range(q.randint(7, 11))], fill=C["navy"], width=2)
    return contorno(c)


def s_jurada(t):
    f = cuando(78, "Hastie") - .2; im = escritorio().copy(); llama(im, 28, 14, t); n = 0 if t < f else min(6, int((t - f) / .24)); pega(im, declaracion(n), 76, 18)
    if 0 < n < 6: x, y = 76 + 16 + n % 3 * 70 + 20, 18 + 108 + n // 3 * 28; pega(im, pluma_(), x, y - 62)
    return im


[son(cuando(78, "Hastie") - .2 + k * .48, "pluma", .8) for k in range(3)]


def s_afavor(t):
    a = cuando(79, "A su") - .1; g = cuando(79, "Juraron") - .1
    if t < g: im = escritorio().copy(); llama(im, 28, 14, t); pega(im, declaracion(), 76, 18); (sella(im, "EN CONTRA", t, ini(79), 192, 70, "grey", 6) and cruz(im, 192, 70, 34, 6)) if t < a else sella(im, "A FAVOR", t, a, 192, 72, "green", 7, 24); return tiembla(im, t, a + .1)
    im = selva(t); pega(im, figura("macgregor"), 24, 110); d = lapiz(im); visto(im, 52, 92, 12, 5); [pega(im, figura(k, izq=True), 218 + i * 44, 110) for i, k in enumerate(("c2", "socio", "banquero"))]; entra(im, placa("LOS JEFES", "white", "red", t=16), t, cuando(79, "los jefes") - .1, 220, 60, 200); flecha(im, 110, 140, 196, 140, "red", 6) if t > cuando(79, "la culpa") else None; texto(im, 150, 116, "CULPA", 8, "white", centro=True) if t > cuando(79, "la culpa") else None; return im


son(ini(79), "sello"); son(cuando(79, "A su") - .1, "sello", 1.5); son(cuando(79, "la culpa"), "zas"); son(cuando(79, "los jefes") - .1, "pop")


def s_clavel(t):
    u = t - ini(80); im = capa(); pega(im, estantes(), -60 - 14 * u, 0); im = luz(im, 200, 100, 130, "ink", 90); entra(im, placa("2020", "white", "wine", t=16), t, ini(80) + .1, 22, 16, -120); entra(im, placa("DAMIAN CLAVEL, HISTORIADOR", "ink", "gold"), t, cuando(80, "Damian") - .1, 22, 46, -260); r = cuando(80, "después") - .1
    if t > r:
        for k in range(9): q = t - r - k * .24; (pega(im, gira(sobre() if k % 2 else ficha([], 54, 40, None, ("wine", "pine", "navy")[k % 3]), (k * 37) % 40 - 20), 60 + (k * 83) % 250, 74 + (k * 29) % 60 - 220 * (1 - sale(q, .35))) if q > 0 else None)
    return im


son(ini(80) + .1, "zas"); son(cuando(80, "Damian") - .1, "pop"); [son(cuando(80, "después") - .1 + k * .24, "papel", .7) for k in range(9)]


def s_colonia(t):
    m = cuando(81, "Fue") - .1; im = mapa_costa(False, False).copy(); pega(im, trozo_poyais(), 149, 69); pega(im, tienda().resize((38, 25), Image.NEAREST), 176, 84); pega(im, tienda().resize((38, 25), Image.NEAREST), 212, 96); n = cuando(81, "no nació") + .1; p = placa("TIMO", "white", "red", t=24); pega(im, p, 192 - p.width // 2, 24) if t < m else None
    if n < t < m: cruz(im, 192, 24 + p.height // 2, 24, 7)
    if t > m: entra(im, placa("COLONIA FALLIDA", "white", "pine", t=16), t, m, 74, 26, 0, -50)
    return im


son(ini(81), "pop"); son(cuando(81, "no nació") + .1, "tacha", 1.3); son(cuando(81, "Fue") - .1, "golpe")
P += [(70, 0, s_noencaja2), (71, 0, s_prometida), (72, 0, s_repiten), (73, 0, s_buscado), (74, 0, s_noesta), (75, 0, s_teatro), (76, 0, s_hastie), (77, 0, s_pasajero), (78, 0, s_jurada), (79, 0, s_afavor), (80, 0, s_clavel), (81, 0, s_colonia)]


# ============ 10. EL JUICIO ============
def s_jurado(t):
    im = tribunal().copy(); presentador(im, 132, 12, t, 82, "normal", 0, juez=True); estrado(im); q = cuando(82, "Señoras") - .1; ang = -38 if t < ini(82) + .15 or q - .15 < t < q else 0; pega(im, maza(ang), 220, 54 - (16 if ang else 0)); entra(im, placa("EL JURADO: TÚ", "ink", "gold", t=16), t, cuando(82, "jurado") - .1, 82, 150, 0, 80); return tiembla(im, t, ini(82) + .15, 3)


son(ini(82) + .15, "maza", 1.4); son(cuando(82, "Señoras") - .1, "maza", 1.4); son(cuando(82, "jurado") - .1, "pop")


@lru_cache(None)
def mini(k):
    """Argumento en pequeño, para los platillos de la balanza."""
    R = lambda sp, w, h: sp.resize((w, h), Image.NEAREST)
    if k == "papel": return R(concesion(10, True), 38, 27)
    if k == "barco": return R(barquito(), 40, 29)
    if k == "comida": return cajon_(34, 22)
    if k == "jurada": return R(declaracion(), 38, 25)
    if k == "dibujo":
        c = capa(40, 27); d = lapiz(c); d.rectangle((1, 1, 38, 25), fill=C["cream"], outline=C["tan"]); d.rectangle((3, 18, 36, 23), fill=C["sky"]); [(d.rectangle((x, 11, x + 6, 18), fill=C["wine"]), d.polygon([(x - 1, 11), (x + 3, 6), (x + 7, 11)], fill=C["brown"])) for x in (6, 16, 26)]; return contorno(c)
    if k == "tropa": return R(uniforme("red", "blush"), 26, 32)
    if k == "dolar": return billetito()
    if k == "venta": return R(cartel("VENDO", 8), 40, 24)
    return R(maleta(), 34, 26)


def platillo(L):
    """Junta los objetos de un platillo en dos columnas apoyadas abajo."""
    if not L: return []
    c = capa(84, 96); H_ = [0, 0]
    for i, sp in enumerate(L): q = i % 2; pega(c, sp, 2 + q * 40 + (40 - sp.width) // 2, 96 - H_[q] - sp.height); H_[q] += sp.height - 2
    return [c]


def juicio(im, t, L, lado):
    """La balanza con los argumentos de cada parte; L=[(quien, objeto, instante)]."""
    k = 0.0; izq, der = [], []
    for q, o, t0 in L:
        if t > t0: k += (-.25 if q < 0 else .35) * rebote(t - t0, .5); (izq if q < 0 else der).append(mini(o))
    balanza(im, 192, 66, max(-1, min(1, k)), platillo(izq), platillo(der), 1.02); texto(im, 66, 16, "DEFENSA", 16, "mint" if lado < 0 else "slate", centro=True, sombra="ink"); texto(im, 306, 16, "ACUSACIÓN", 16, "red" if lado > 0 else "slate", centro=True, sombra="ink"); return im


ARG = [(-1, "papel", cuando(83, "un papel") - .1), (-1, "barco", cuando(84, "barcos") - .1), (-1, "comida", cuando(84, "comida") - .1), (-1, "jurada", cuando(84, "víctimas") - .1), (1, "dibujo", cuando(85, "un dibujo") - .1), (1, "tropa", cuando(86, "un ejército") - .1), (1, "dolar", cuando(86, "un banco") - .1), (1, "maleta", cuando(86, "Nunca") - .1), (1, "venta", cuando(86, "siguió") - .1)]


def s_defensa(t): return juicio(tribunal().copy(), t, ARG[:4], -1)


def s_acusacion(t): return juicio(tribunal().copy(), t, ARG, 1)


[son(t0 + .1, "golpe", .8) for _, _, t0 in ARG]


def s_dibujo(t):
    """Lo que decía el dibujo y lo que había."""
    m = cuando(85, "Al llegar") - .1; im = playa(t, "dia", False); d = lapiz(im)
    if t < m:
        for k, x in enumerate((60, 112, 168, 236, 292)): h = 26 + k % 2 * 8; d.rectangle((x, 142 - h, x + 36, 142), fill=C["wine" if k % 2 else "cream"], outline=C["ink"]); d.polygon([(x - 3, 142 - h), (x + 18, 124 - h), (x + 39, 142 - h)], fill=C["brown"], outline=C["ink"]); d.rectangle((x + 14, 128, x + 22, 142), fill=C["ink"]); [d.rectangle((x + dx, 146 - h + 4, x + dx + 6, 146 - h + 11), fill=C["gold"]) for dx in (5, 25)]
        d.rectangle((40, 142, 346, 148), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 148, x + 5, 160), fill=C["choco"]) for x in range(50, 340, 30)]; a = np.array(im); g = a[..., :3].astype(int).mean(-1); a[..., :3] = np.where(g[..., None] > 130, C["cream"][:3], np.where(g[..., None] > 80, C["sand"][:3], np.where(g[..., None] > 45, C["tan"][:3], C["choco"][:3]))); im = Image.fromarray(a.astype(np.uint8)); d = lapiz(im); d.rectangle((0, 0, W - 1, H - 1), outline=C["cream"], width=10); d.rectangle((11, 11, W - 12, H - 12), outline=C["brown"], width=2); texto(im, 192, 24, "EL PUERTO, SEGÚN LA GUÍA", 8, "choco", centro=True, borde="cream")
    else: pega(im, barquito(), 30, 116 + 2 * math.sin(t * 3)); texto(im, 192, 30, "CASAS: 0", 24, "white", centro=True, sombra="red") if t > cuando(85, "ni una") - .1 else None
    return im


son(cuando(85, "Al llegar") - .1, "flash"); son(cuando(85, "ni una") - .1, "caida", .8)


def s_espejo(t):
    c = cuando(87, "creerse") - .1; im = pared("navy", "blue").copy(); d = lapiz(im); d.rectangle((214, 6, 364, 182), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((222, 14, 356, 174), fill=C["sky"]); d.polygon([(222, 60), (268, 14), (300, 14), (222, 92)], fill=C["ice"]); v = im.crop((222, 14, 356, 174)); r = retrato("macgregor", q5(.6 if t > c and int(t * 7) % 2 else 0), parpadeo(t), -1 if t < c else 0, "pillo", t < c).transpose(Image.FLIP_LEFT_RIGHT); pega(v, r, 8, 36)
    if t > c: pega(v, corona_(50), 43, 30 - 60 * (1 - rebote(t - c, .45))); pega(v, cartel("SE VENDE", 8), 28, 128)
    im.paste(v, (222, 14)); cara(im, "macgregor", 26, 82, t, None, "normal" if t < c else "susto", 1); 
    if t > c + .5: [pega(im, moneda(6, math.cos(t * 8 + k)), 150 + ((t * 70 + k * 26) % 76), 120 - 26 * math.sin(((t * 70 + k * 26) % 76) / 76 * math.pi)) for k in range(3)]
    return im


son(cuando(87, "creerse") - .1, "brillo", 1.1); [son(cuando(87, "creerse") + .4 + k * .37, "moneda", .6) for k in range(4)]


def s_mentiroso(t):
    m = cuando(88, "Porque") - .1; im = giro(t, "wine", "ink")
    if t < m: cara(im, "macgregor", 132, 82, t, None, "firme", 0); texto(im, 192, 30, "PELIGRO", 24, "red", centro=True, sombra="ink") if int(t * 4) % 2 or t > ini(88) + 1.2 else None; return im
    im = giro(t, "slate", "coal"); x = 3 * math.sin(t * 30); cara(im, "socio", 40 + x, 82, t, None, "susto", 1 if int(t * 3) % 2 else -1); d = lapiz(im); [d.ellipse((72 + k * 26 + x, 118 + ((t * 40 + k * 17) % 40), 76 + k * 26 + x, 124 + ((t * 40 + k * 17) % 40)), fill=C["sky"]) for k in range(3)]; entra(im, placa("MENTIROSO", "white", "red", t=16), t, cuando(88, "un mentiroso") - .1, 196, 60, 200); entra(im, placa("SE LE PILLA", "ink", "gold", t=16), t, cuando(88, "pillar") - .3, 188, 96, 210); return im


son(ini(88), "pito", .6); son(cuando(88, "un mentiroso") - .1, "pop"); son(cuando(88, "pillar") - .3, "cerrojo")


def s_ojos(t):
    q = t - ini(89); k = 4 if q < cuando(89, "te mira") - ini(89) - .05 else 6; r = retrato("macgregor", 0, False, 0, "normal"); w, h = W // k, H // k; cy = 60 if k == 6 else 56; c = r.crop((60 - w // 2, cy - h // 2, 60 - w // 2 + w, cy - h // 2 + h)); f = Image.new("RGBA", c.size, C["navy"]); pega(f, c, 0, 0); return amplia(f, k).crop((0, 0, W, H)) if f.width * k >= W and f.height * k >= H else amplia(f, k + 1).crop((0, 0, W, H))


son(cuando(89, "te mira") - .05, "golpe")


def s_vuelve(t):
    im = mapa_atlantico().copy(); q = cl((t - ini(90)) / 1.9); x, y = ruta(im, [(302, 40), (270, 74), (230, 104), (180, 128), (122, 150)], q * q * (3 - 2 * q)); pega(im, barquito().transpose(Image.FLIP_LEFT_RIGHT), x - 28, y - 40 + 2 * math.sin(t * 5)); texto(im, 122, 164, "VENEZUELA", 8, "wine", "cream", True) if t > cuando(90, "Venezuela") - .1 else None; return im


son(ini(90), "ola")


def s_honores(t):
    r, p, m = cuando(91, "el rango") - .1, cuando(91, "una pensión") - .1, cuando(91, "cuando") - .1; e = cuando(91, "lo enterraron") - .1
    if t < m:
        im = valle("ocaso").copy(); cara(im, "macgregor", 30, 82, t, None, "pillo", 0); entra(im, medalla(), t, r, 184, 40, 0, -80); texto(im, 214, 56, "GENERAL", 16, "gold", centro=False, sombra="ink") if t > r + .2 else None; entra(im, moneda(14), t, p, 184, 100, 0, -120); texto(im, 214, 106, "PENSIÓN", 16, "gold", sombra="ink") if t > p + .2 else None; return im
    im = degradado([(0, "navy"), (60, "dusk"), (120, "mag"), (180, "orange")]).copy(); suelo(im, 184); pega(im, catedral(), 214, 34)
    if t < e: texto(im, 100, 60, "1845", 24, "cream", centro=True, sombra="ink"); pega(im, bicornio_(), 42, 146); return im
    q = t - e; x = -20 + 30 * q; d = lapiz(im); [pega(im, silueta(figura("inglés", "anda", int(t * 4 + k) % 4), "ink"), x + dx, 114) for k, dx in enumerate((-46, 66, 100))]; d = lapiz(im); d.rectangle((x - 4, 140, x + 74, 160), fill=C["brown"], outline=C["ink"]); d.rectangle((x - 4, 138, x + 74, 144), fill=C["gold"]); pega(im, bicornio_().resize((44, 16), Image.NEAREST), x + 12, 123); [d.rectangle((x + dx, 160, x + dx + 4, 184), fill=C["ink"]) for dx in (4, 60)]; return im


son(cuando(91, "el rango") - .1, "brillo"); son(cuando(91, "una pensión") - .1, "moneda"); son(cuando(91, "cuando") - .1, "campana"); son(cuando(91, "lo enterraron") + .6, "campana")


def s_existia(t):
    q = t - ini(92); im = degradado([(0, "sky"), (90, "ice"), (184, "cream")]).copy(); [pega(im, nube(k + 3, 120, "white"), W - (k * 150 + t * 6) % (W + 130), 16 + k * 26) for k in range(3)]; suelo(im, 196, "sand", "tan"); s = catedral("sky", "cream", "sand"); k = 1.36; pega(im, s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST), 88, -4); d = lapiz(im); sella(im, "SÍ ESTÁ", t, cuando(92, "sí") - .05, 312, 56, "green", 8); [d.arc((x0 + 24 * q, 40 + 3 * math.sin(t * 7 + j), x0 + 8 + 24 * q, 44 + 3 * math.sin(t * 7 + j)), 200, 340, fill=C["ink"]) for j, x0 in enumerate((20, 34, 50))]; return im


son(ini(92), "campana", 1.2); son(cuando(92, "sí") - .05, "sello", 1.5)
P += [(82, 0, s_jurado), (83, 0, s_defensa), (85, 0, s_dibujo), (86, 0, s_acusacion), (87, 0, s_espejo), (88, 0, s_mentiroso), (89, 0, s_ojos), (90, 0, s_vuelve), (91, 0, s_honores), (92, 0, s_existia)]


# ============ 11. EL CIERRE ============
def s_veredicto(t):
    a, b, c = cuando(93, "¿timador") - .1, cuando(93, "o iluso") - .1, cuando(93, "Te leo") - .1; im = tribunal().copy(); presentador(im, 132, 76, t, 93, "pillo", 0, guino=t > fin(93) - .2, juez=False); r = random.Random(int(t * 8))
    for s, x, t0, col in (("TIMADOR", 70, a, "red"), ("ILUSO", 314, b, "sky")):
        d = lapiz(im); d.rectangle((x - 62, 22, x + 62, 84), fill=C["ink"], outline=C["gold"] if t > t0 else C["slate"], width=3); texto(im, x + 1, 30, s, 16, col if t > t0 else "coal", centro=True); texto(im, x + 1, 54, f"{r.randrange(1000):03d}" if t > t0 else "---", 24, "gold" if t > t0 else "slate", centro=True)
    if t > c: entra(im, placa("ESCRÍBELO EN COMENTARIOS", "ink", "gold"), t, c, 94, 4, 0, -40)
    return im


son(cuando(93, "¿timador") - .1, "maza"); son(cuando(93, "o iluso") - .1, "maza"); son(cuando(93, "Te leo") - .1, "pop")


@lru_cache(None)
def madrid():
    im = degradado([(0, "sky"), (90, "ice"), (188, "peach")]).copy(); pega(im, tejados(53, 460, 90, 0, "orange", "wine", "cream", alt=(24, 48)), -30, 66); d = lapiz(im); d.rectangle((214, 20, 372, 188), fill=C["peach"], outline=C["ink"]); d.rectangle((206, 12, 380, 24), fill=C["wine"], outline=C["ink"])
    for x in (226, 276, 326): d.rectangle((x, 34, x + 32, 74), fill=C["cream"]); d.rectangle((x + 3, 37, x + 29, 74), fill=C["blue"]); d.line((x + 16, 37, x + 16, 74), fill=C["cream"], width=2); d.rectangle((x - 4, 74, x + 36, 77), fill=C["ink"]); [d.line((xx, 62, xx, 74), fill=C["ink"]) for xx in range(x - 3, x + 37, 4)]; d.line((x - 4, 62, x + 36, 62), fill=C["ink"])
    d.rectangle((226, 106, 306, 160), fill=C["choco"], outline=C["ink"], width=2); d.rectangle((222, 158, 310, 166), fill=C["brown"], outline=C["ink"]); d.rectangle((324, 104, 360, 188), fill=C["brown"], outline=C["ink"]); d.rectangle((222, 88, 364, 101), fill=C["ink"], outline=C["gold"]); texto(im, 293, 91, "30 % AL MES", 8, "gold", None, True); suelo(im, 188, "tan", "brown"); return im


def s_madrid(t):
    im = madrid().copy(); m = mujer("ink", "slate", "ink", izq=True).crop((0, 0, 56, 44)); pega(im, m, 238, 116); d = lapiz(im); d.rectangle((222, 158, 310, 166), fill=C["brown"], outline=C["ink"]); [d.rectangle((226 + k * 9, 152 - (k * 5) % 7, 233 + k * 9, 158), fill=C["gold"], outline=C["ink"]) for k in range(3)]; q = ("c1", "c3", "zapatero", "c4", "hastie", "c1", "c3", "c4"); n = min(7, 2 + int((t - ini(94)) * 2)); u = 2 * abs(math.sin(t * 5)); [pega(im, mujer(("wine", "blue", "green")[k % 3], ("mag", "sky", "mint")[k % 3], "tan") if k % 3 == 1 else figura(q[k]), 176 - k * 27, 116 - (u if k % 2 else 0)) for k in range(n)]; entra(im, placa("PRÓXIMO VÍDEO: MADRID", "ink", "gold"), t, cuando(94, "España") - .1, 14, 14, -260); entra(im, placa("MÁS DE 40 AÑOS ANTES", "white", "wine"), t, cuando(94, "más de cuarenta"), 14, 36, -260); return im


son(ini(94), "zas"); son(cuando(94, "España") - .1, "pop"); [son(cuando(94, "treinta") + k * .15, "moneda", .6) for k in range(5)]; son(cuando(94, "más de cuarenta"), "pop")


def s_final(t):
    q = t - ini(95); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(95) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 95, guino=t > fin(95)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(95), "zas"); son(fin(95), "brillo"); son(fin(95) + .5, "zas")
P += [(93, 0, s_veredicto), (94, 0, s_madrid), (95, 0, s_final)]


# ============ MONTAJE ============
M.monta(P)
PARTES = [(M.PARTE[n], ini(n)) for n in range(8, len(M.TXT)) if M.PARTE[n] != M.PARTE[n - 1]]


def rotulo(im, t):
    """Título de cada parte en sus primeros segundos."""
    for k, (s, a) in enumerate(PARTES[:-1], 1):
        q = t - a + .1
        if 0 <= q < 2.3: p = placa(f"{k}. {s.upper()}", "gold", "ink", "gold"); pega(im, p, -p.width + (p.width + 8) * (sale(q, .3) if q < 2 else 1 - sale(q - 2, .3)), 8)
    return im


M.encima = rotulo


# ============ MÚSICA ============
PIEZA = dict(zip([p for p, _ in PARTES], ("marcha", "sigilo", "maquina", "corte", "marinera", "lamento", "fuga", "misterio", "corte", "vals")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion."""
    L = [("vals", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "lamento": .7, "fuga": 1.05}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(cuando(1, "no exist") - .1, fin(1) + .2), (cuando(16, "tampoco") - .1, fin(16) + .1), (ini(53) - .1, ini(55) - .2), (cuando(62, "Menos") - .1, fin(62) + .4), (cuando(67, "¿La") - .1, cuando(67, "Absuelto") - .1), (cuando(74, "No está") - .1, fin(74) + .1), (ini(89) - .1, fin(89) + .1), (cuando(93, "¿timador") - .1, cuando(93, "Te leo") - .1)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
