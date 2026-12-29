"""Episodio 8: la hija secreta del rey del acero (Cassie Chadwick, Ohio, 1902-1904).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep08.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from cleveland import *
from cleveland import _gris, _euclid
from paris import _marquesina
from paris import *

M = Montaje(f"{AQUI}/episodios/08-chadwick.md", pausas={}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()
RET = lambda q: (lambda *a: (dama if q in DAMAS else retrato)(q, *a))


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None, b=None):
    """Busto; x, y son los de un retrato de 120x140 (sombreros y plumas sobresalen por arriba y por los lados)."""
    f = quien if callable(quien) else RET(quien); d = .4 + x * .013
    s = f(q5(b if b is not None else boca(n, t) if n is not None else 0), "guiño" if guino else parpadeo(t, d) if ojos is None else ojos, mira, gesto); pega(im, s, x - (s.width - 120) // 2, y - s.height + 140)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False, boca_=None):
    pega(im, busto("anfitrion", boca_ if boca_ is not None else boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


def miles(v): return f"{int(v):,}".replace(",", ".")


def rotulin(im, x, y, w, arriba, abajo, col="gold", t=16):
    """Marcador negro con título y cifra, centrado en x."""
    d = lapiz(im); d.rectangle((x - w // 2, y, x + w // 2, y + 24 + t), fill=C["ink"], outline=C["gold"], width=2); texto(im, x + 1, y + 7, arriba, 8, "white", centro=True); texto(im, x + 1, y + 19, abajo, t, col, centro=True)


def en_mesa(im, sp, t, t0, x, y, dx=0, dy=30, ang=0):
    if t < t0: return
    pega(im, gira(sp, ang) if ang else sp, x + dx * (1 - sale(t - t0, .3)), y + dy * (1 - sale(t - t0, .3)))


def ve(t, a, b, x0, x1): return x0 + (x1 - x0) * cl((t - a) / max(.01, b - a))


def panel(im, box, fondo, dibuja, marco_="gold"):
    """Viñeta: dibuja(capa) pinta dentro de box."""
    x0, y0, x1, y1 = box; d = lapiz(im); d.rectangle((x0 - 2, y0 - 2, x1 + 1, y1 + 1), fill=C[marco_], outline=C["ink"]); m = Image.new("RGBA", (x1 - x0, y1 - y0), C[fondo]) if isinstance(fondo, str) else fondo.crop((0, 0, x1 - x0, y1 - y0)).copy(); dibuja(m); im.paste(m, (x0, y0))


def pasos(a, b, d=.28, g=.8): [son(a + k * d, "paso", g) for k in range(int((b - a) / d))]


def sudor(im, x, y, t):
    d = lapiz(im); q = (t * 1.4) % 1; [(d.polygon([(xx, y - 3 + 14 * q), (xx - 4, y + 6 + 14 * q), (xx + 4, y + 6 + 14 * q)], fill=C["ice"], outline=C["ink"]), d.ellipse((xx - 4, y + 2 + 14 * q, xx + 4, y + 10 + 14 * q), fill=C["ice"], outline=C["ink"]), d.rectangle((xx - 1, y + 2 + 14 * q, xx + 1, y + 5 + 14 * q), fill=C["ice"])) for xx in (x, x + 13)]


def carroza(im, x, y, t, anda=True, quien=None, izq=False):
    """El coche negro de Cassie; quien asoma por la ventanilla."""
    coche(im, x, y, int(t * 9) if anda else 0, "coal", "slate", izq=izq)


# ============ 1. EL GANCHO ============
def s_avenida(t):
    im = euclid(t, "tarde", 120 + 10 * t); carroza(im, -150 + 92 * t, 118, t); nieve(im, t, 40, 34, 7)
    entra(im, placa("CLEVELAND, OHIO", "ink", "cream", t=16), t, .12, 8, 12, -260); entra(im, placa("1904", "ink", "gold"), t, cuando(0, "1904") - .15, 8, 44, -80); return im


son(.12, "zas"); son(cuando(0, "1904") - .1, "pop"); son(.3, "galope", .6)


def s_boveda(t):
    a, b, c = cuando(0, "La señora") - .1, cuando(0, "cinco") - .1, cuando(0, "en un sobre") - .1; im = camara().copy() if t >= b else giro(t, "wine", "ink", 4)
    if t < b: cara(im, CAS, 132, 74, t, None, "pillo", 0); entra(im, placa("CASSIE CHADWICK", "ink", "gold", t=16), t, a + .1, 62, 12, 0, -60); return im
    im = luz(im, 176, 96, 46 + 8 * math.sin(t * 3), "ink", 110); d = lapiz(im); d.polygon([(128, 178), (224, 178), (214, 142), (138, 142)], fill=C["slate"], outline=C["ink"]); d.rectangle((130, 136, 222, 143), fill=C["grey"], outline=C["ink"])
    if t > c: y = 44 + 3 * math.sin(t * 2.4); k = rebote(t - c, .45); pega(im, sobre8(120, 76), 116, y - 150 * (1 - k)); [destello(im, x, yy, t + x) for x, yy in ((108, 50), (246, 62), (238, 116))]
    v = 5e6 * sale(t - b, .9); rotulin(im, 176, 6 if t < c else 4, 186, "DENTRO DICEN QUE HAY", miles(v) + " $"); return im


son(cuando(0, "La señora") - .05, "zas", .7); son(cuando(0, "cinco") - .05, "cerrojo", .9); [son(cuando(0, "cinco") + k * .12, "tecla", .5) for k in range(7)]; son(cuando(0, "en un sobre"), "brillo")


def s_poresc(t):
    b = cuando(1, "Lo dice") - .1; im = despacho8("banco").copy()
    if t < b: cara(im, CAS, 132, 88, t, None, "normal", 0); mesa6(im, 186); sella(im, "ELLA, NO", t, ini(1) + .4, 192, 38, "red", 6, 16); return im
    cara(im, "reynolds", 20, 64, t, None, "firme", 1); mesa6(im, 176); s = recibo8(1, cl((t - b - .5) / .6), sello_=t > cuando(1, "por escrito") + .3); en_mesa(im, s, t, b, 160, 26, 230, 0, 3); return im


son(ini(1) + .4, "sello", .8); son(cuando(1, "Lo dice"), "papel"); son(cuando(1, "Lo dice") + .5, "pluma"); son(cuando(1, "por escrito") + .35, "sello", 1.1)


def s_prestan(t):
    im = giro(t, "green", "pine", 6); q = t - ini(2)
    for k, (w, x) in enumerate((("bq0", -26), ("bq1", 40), ("bq2", 226), ("bq3", 292))): cara(im, w, x, 78 + 3 * abs(math.sin(t * 7 + k)), t, None, "pillo", 1 if x < 130 else -1)
    cara(im, CAS, 132, 50, t, None, "pillo", 0); s = reduce(recibo8(1, 1), 88, 58); pega(im, s, 148, 134)
    for x0, k0 in ((70, 0), (314, 3)): vuelan(im, saco8() if k0 else fajo(3), t, ini(2) + .15 * (k0 > 0), (x0, 150), (150 if x0 < 190 else 232, 186), 9, .32, 40, .7, 200)
    return im


son(ini(2), "zas", .7); [son(ini(2) + .3 + k * .32, "moneda", .5) for k in range(8)]


def s_susurra(t):
    b, c, e = cuando(3, "ella baja") - .1, cuando(3, "Es la hija") - .1, cuando(3, "de Andrew") - .1
    if t < c:
        im = salon8(1).copy() if t > b else despacho8("banco").copy(); cara(im, "bq1", 8, 72, t, None, "susto" if t < b else "normal", 1)
        if t < b: dice(im, 96, 20, ["¿Y DE DÓNDE SALE", "TANTO DINERO?"], 14); cara(im, CAS, 238, 74, t, None, "normal", -1); return im
        k = sale(t - b, .3); cara(im, CAS, 216 - 16 * k, 74, t, None, "pillo", -1); f = abanico(k); pega(im, f, 214, 118 - 8 * k); return luz(im, 170, 110, 150, "ink", 120)
    im = Image.new("RGBA", (W, H), C["ink"]); im.paste(giro(t, "dusk", "ink", 2)); s = CAS(q5(boca(3, t)), parpadeo(t), -1, "pillo"); pega(im, s, 224, 66); f = abanico(1.0); pega(im, f, 238, 120)
    dice(im, 26, 26, ["SOY LA HIJA", "SECRETA DE..."], 150, col="wine") if t < e else None
    if t > e: k = rebote(t - e, .5); panel(im, (40, int(14 - 170 * (1 - k)), 170, int(150 - 170 * (1 - k))), "slate", lambda m: cara(m, "carnegie", 5, 0, t, None, "normal", 0)); sella(im, "¿PAPÁ?", t, e + .75, 106, 146, "red", 7, 16)
    return im


son(ini(3), "pop"); son(cuando(3, "ella baja"), "telon", .5); son(cuando(3, "Es la hija"), "zas", .6); son(cuando(3, "de Andrew") + .15, "golpe", .9); son(cuando(3, "de Andrew") + .8, "sello", .8)


def s_acero(t):
    b = cuando(4, "Uno de") - .1; im = fabrica8().copy(); [humareda(im, x, y, t + x, 7, ("slate", "grey")) for x, y in ((18, 72), (52, 48), (308, 42), (348, 68))]; q = sale(t - ini(4) + .1, .35); cara(im, "carnegie", 132, 70 + 100 * (1 - q), t, None, "firme", 0)
    entra(im, placa("EL REY DEL ACERO", "ink", "gold", t=16), t, ini(4) + .1, 56, 10, 0, -50)
    if t > b: [pega(im, moneda(7, math.cos(t * 5 + j)), 20 + j * 45 + (6 if j > 3 else 0), (j * 47 + (t - b) * 130) % 250 - 24) for j in range(8) if not 100 < 20 + j * 45 < 240]; pega(im, corona_(64), 160, 38 - 60 * (1 - rebote(t - b, .5)))
    return im


son(ini(4), "golpe"); son(ini(4) + .1, "humo", .7); son(cuando(4, "Uno de") + .15, "brillo")


def s_facil(t):
    a, b, c = cuando(5, "Bastaba") - .1, cuando(5, "Que sepamos") - .1, cuando(5, "ningún") - .1
    if t < a:
        im = giro(t, "blue", "navy", 5); entra(im, sobre5("MR. CARNEGIE"), t, ini(5), 60, 34, -260); entra(im, placa("SELLO: 2 CENTAVOS", "ink", "gold"), t, ini(5) + .5, 214, 142, 180); return im
    if t < b:
        im = quinta8().copy(); q = t - a; pisa(im, figura("abog8b", "anda" if q < .8 else "senala", int(t * 7) % 4), 140 + 110 * cl(q / .8), 186)
        if q > .8: dice(im, 116, 88, ["¿ES SU HIJA?"], 90); [lapiz(im).arc((284 - r, 150 - r, 284 + r, 150 + r), 300, 60, fill=C["gold"], width=2) for r in (8, 14) if int(t * 8) % 2]
        return im
    im = despacho8("banco").copy(); m = -1 if int(t * .9) % 2 else 1
    for k, x in enumerate((-8, 84, 176, 268)): cara(im, f"bq{k}", x, 64 + 2 * math.sin(t * 5 + k), t, None, "normal", m if t > c else 0, b=.2 if t > c and int(t * 3 + k) % 2 else 0)
    mesa6(im, 176)
    if t > c: [texto(im, 40 + k * 96, 34 - ((t * 20 + k * 13) % 22), "~", 16, "gold", centro=True) for k in range(4)]; sella(im, "NINGUNO", t, cuando(5, "lo hizo") - .05, 192, 100, "red", 8, 24)
    return im


@lru_cache(None)
def sobre5(a, w=168, h=100):
    """Sobre con dirección y sello de correos."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, h - 2, w, h), fill=C["sand"]); d.rectangle((w - 34, 8, w - 8, 40), fill=C["red"], outline=C["wine"]); d.ellipse((w - 29, 14, w - 13, 30), fill=C["blush"]); [d.arc((w - 60 + k * 5, 8, w - 24 + k * 5, 42), 130, 230, fill=C["ink"]) for k in range(3)]; texto(c, 16, 46, a, 8, "navy", None); texto(c, 16, 62, "NUEVA YORK", 8, "navy", None); d.line((16, 74, 110, 74), fill=C["grey"]); return contorno(c)


son(ini(5), "papel"); son(ini(5) + .5, "pop"); pasos(cuando(5, "Bastaba"), cuando(5, "Bastaba") + .75, .2); son(cuando(5, "Bastaba") + .8, "campana", .6); son(cuando(5, "Que sepamos"), "zas", .6); son(cuando(5, "ningún"), "pito", .25); son(cuando(5, "lo hizo"), "sello", 1.2)


def s_niega(t):
    b, c = cuando(6, "el banquero") - .1, cuando(6, "sacó una") - .1
    if t < b: im = giro(t, "slate", "coal", 3); m = int(round(math.sin((t - ini(6)) * 8))); cara(im, "carnegie", 132 + 5 * m, 70, t, None, "firme", m); dice(im, 214, 22, ["NO LA", "CONOZCO."], 20, t=16) if t > cuando(6, "que no") - .1 else None; return im
    im = despacho8("banco").copy(); cara(im, "reynolds", 132, 56, t, None, "normal" if t < c else "pillo", 0); mesa6(im, 178); s = prensa8(("CARNEGIE:", "NO LA CONOZCO"), 150, 78); pega(im, s, 117, 118 + 40 * cl((t - c) / .3))
    if t > c: [engrana(im, 192 + a, 28 + e, r, t * v) for a, e, r, v in ((-24, 0, 15, 2.4), (6, 8, 11, -3.2), (30, -6, 13, 2.8))]
    return im


def engrana(im, x, y, r, g, col="gold"):
    d = lapiz(im); [d.line((x, y, x + (r + 4) * math.cos(g + k * math.pi / 4), y + (r + 4) * math.sin(g + k * math.pi / 4)), fill=C["ink"], width=7) for k in range(8)]; [d.line((x, y, x + (r + 3) * math.cos(g + k * math.pi / 4), y + (r + 3) * math.sin(g + k * math.pi / 4)), fill=C[col], width=5) for k in range(8)]
    d.ellipse((x - r, y - r, x + r, y + r), fill=C[col], outline=C["ink"]); d.ellipse((x - r * .4, y - r * .4, x + r * .4, y + r * .4), fill=C["ink"])


son(ini(6), "zas", .6); son(cuando(6, "que no"), "pop", 1.1); son(cuando(6, "el banquero"), "papel"); son(cuando(6, "sacó una"), "engranaje", .8)


def s_verdad(t):
    q = t - ini(7); im = giro(t, "gold", "orange", 10); s = amplia(retrato("reynolds", 0, "guiño" if q > .5 else False, 0, "pillo"), 2); pega(im, s, 72, 4 + 40 * (1 - sale(q, .15))); sella(im, "¡ERA VERDAD!", t, cuando(7, "verdad"), 192, 152, "green", -5, 24); return tiembla(im, t, cuando(7, "verdad") + .1, 4)


son(ini(7), "zas"); son(cuando(7, "verdad") + .02, "sello", 1.4)
P += [(0, 0, s_avenida), (0, "La señora", s_boveda), (1, 0, s_poresc), (2, 0, s_prestan), (3, 0, s_susurra), (4, 0, s_acero), (5, 0, s_facil), (6, 0, s_niega), (7, 0, s_verdad)]


# ============ 2. LA HEREDERA ============
def s_nombre(t):
    b, c = cuando(8, "Elizabeth") - .1, cuando(8, "Había nacido") - .1
    if t < c:
        im = giro(t, "dusk", "ink", 4); cara(im, CAS if t < b else "betsy", 132, 72, t, None, "normal", 0); humo(im, 192, 100, t - b, .6); d = lapiz(im); d.rectangle((58, 10, 326, 40), fill=C["cream"], outline=C["gold"], width=3)
        texto(im, 192, 18, "CASSIE CHADWICK" if t < b else "ELIZABETH BIGLEY", 16, "ink" if t < b else "wine", None, True)
        if t < b: d.line((66, 26, 66 + 252 * cl((t - ini(8)) / 1.2), 26), fill=C["red"], width=4)
        return im
    im = via8().copy(); pajaros(im, t); pega(im, crio("green", "choco", int(t * 5) % 2), 180 + 8 * math.sin(t * 2), 118); entra(im, placa("ONTARIO, CANADÁ", "ink", "gold"), t, c, 8, 12, -170); entra(im, placa("1857", "ink", "cream", t=16), t, cuando(8, "1857") - .1, 8, 32, -100); return im


son(ini(8), "zas", .6); son(ini(8) + .2, "tacha"); son(cuando(8, "Elizabeth"), "humo", 1.2); son(cuando(8, "Había nacido"), "gaviota", .3); son(cuando(8, "1857"), "pop")


def s_padre(t):
    im = via8().copy(); q = t - ini(9); x = 420 - 330 * q; k = int(t * 5) % 2; pisa(im, figura("padre8", "senala", brazo=(0, 10)[k]), 120, 174); d = lapiz(im); d.line((140, 128 - 12 * k, 160, 140 - 26 * k), fill=C["brown"], width=3); d.rectangle((154, 136 - 28 * k, 168, 146 - 28 * k), fill=C["grey"], outline=C["ink"])
    if k == 0: [d.line((161, 150, 161 + a, 150 - b), fill=C["gold"]) for a, b in ((-8, 6), (0, 9), (8, 6))]
    c = capa(720, 116); pega(c, locomotora(int(t * 16) % 24, True).transpose(Image.FLIP_LEFT_RIGHT), 0, 0); [pega(c, coche_t(int(t * 16) % 4, 21), 206 + j * 164, 40) for j in range(3)]; pega(im, c, x, 80); humareda(im, x + 40, 84, t, 6); return tiembla(im, t, ini(9) + .5, 2)


[son(ini(9) + .4 * k, "maza", .4) for k in range(6)]; son(ini(9) + .3, "tren", .9)


def s_carta(t):
    b, c = cuando(10, "Se le había") - .1, cuando(10, "y le dejaba") - .1
    if t < b:
        im = Image.new("RGBA", (W, H), C["ink"]); im.paste(mapa_atlantico().crop((0, 0, W, H))); q = cl((t - cuando(10, "llegó")) / 1.5); x, y = ruta(im, [(322, 78), (240, 40), (150, 36), (80, 66)], q, "red"); pega(im, sobre(), x - 13, y - 10); entra(im, placa("21 AÑOS", "ink", "gold"), t, ini(10) + .1, 8, 12, -90); return im
    im = granja().copy(); cara(im, "betsy", 132, 66, t, None, "pena" if t < c else "pillo", 0); d = lapiz(im); s = hoja8(None, (("QUERIDA BETSY:", "ink"), "", ("HA MUERTO TÍO...", "wine")), 150, 56); dd = lapiz(im); pega(im, s, 117, 128); dd.rectangle((117, 128, 268, 185), outline=C["ink"], width=3)
    if t > c: cae(im, amplia(saco8("$"), 2), t, c, 66, 96, .5); cae(im, amplia(saco8("$"), 2), t, c + .2, 318, 96, .5)
    return im


son(ini(10), "pop", .6); son(cuando(10, "llegó"), "gaviota", .4); son(cuando(10, "llegó") + .2, "ola", .5); son(cuando(10, "Se le había"), "papel"); son(cuando(10, "y le dejaba") + .15, "caida"); son(cuando(10, "y le dejaba") + .4, "moneda")


def s_leyo(t):
    b = cuando(11, "Así que") - .1; c = cuando(11, "se la leyó") - .1; im = granja().copy()
    if t < c:
        cara(im, "padre8", 4, 72, t, None, "susto" if t > b else "normal", 1, b=.6 if t > b else 0); cara(im, "madre8", 100, 76, t, None, "susto" if t > b else "normal", 1, b=.5 if t > b else 0); cara(im, "betsy", 248, 60, t, None, "firme", -1, b=.7 * abs(math.sin(t * 11)) if t > b else 0); d = lapiz(im); d.polygon([(236, 140), (300, 134), (304, 180), (240, 184)], fill=C["cream"], outline=C["ink"])
        if t < b: [texto(im, x, 48, "?", 16, "gold", centro=True) for x in (64, 160)]
        else: dice(im, 150, 16, ["...Y TODA MI FORTUNA,", "PARA ELIZABETH."], 140)
        return im
    k = sale(t - c, .25); im = giro(t, "wine", "ink", 3); s = garabato8().resize((228, 180), Image.NEAREST); s = s.crop((0, 0, 228, 180)); pega(im, s, 78, 4 + 40 * (1 - k)); return im


son(ini(11), "pop", .5); [son(cuando(11, "Así que") + k * .13, "tecla", .35) for k in range(7)]; son(cuando(11, "se la leyó"), "bip", 1.1); son(cuando(11, "se la leyó") + .5, "pito", .3)


def s_tarjetas(t):
    im = giro(t, "slate", "coal", 0); d = lapiz(im); p = prensa(int(t * 8) % 8).resize((168, 108), Image.NEAREST); d.rectangle((0, 168, W, H), fill=C["brown"], outline=C["ink"]); pega(im, p, 20, 62)
    for k in range(9):
        q = (t - ini(12) - .1 - k * .22) / .5
        if q > 0: s = tarjeta8(1); x = 186 + (56 + (k * 37) % 84) * cl(q); y = 116 - 60 * math.sin(cl(q) * math.pi) + (26 - k * 3) * cl(q); pega(im, gira(s, (k * 47) % 50 - 25 if q >= 1 else 240 * q), x, y)
    return im


@lru_cache(None)
def tarjeta8(k=3):
    """La tarjeta de visita. k=1 pequeña."""
    if k == 1: c = capa(54, 32); d = lapiz(c); d.rectangle((1, 1, 52, 30), fill=C["white"]); d.rectangle((3, 3, 50, 28), outline=C["gold"]); [d.line((10, y, 44, y), fill=C["ink" if y < 14 else "wine"], width=2) for y in (12, 20)]; return contorno(c)
    c = capa(290, 132); d = lapiz(c); d.rectangle((1, 1, 288, 130), fill=C["white"]); d.rectangle((1, 127, 288, 130), fill=C["ice"]); d.rectangle((7, 7, 282, 122), outline=C["gold"], width=2); texto(c, 145, 34, "SRTA. BIGLEY", 16, "ink", None, True); d.line((80, 58, 210, 58), fill=C["gold"], width=2)
    if k > 2: texto(c, 145, 72, "HEREDERA DE", 8, "slate", None, True); texto(c, 145, 90, "15.000 $", 16, "wine", None, True)
    return contorno(c)


[son(ini(12) + k * .26, "prensa", .6) for k in range(9)]


def s_heredera(t):
    im = giro(t, "green", "pine", 4); q = sale(t - ini(13) + .1, .25); pega(im, gira(tarjeta8(2 if t < ini(14) - .05 else 3), -4), 44, 12 + 200 * (1 - q)); [destello(im, x, y, t + x) for x, y in ((62, 40), (326, 34), (316, 138))] if t > ini(14) else None; return im


son(ini(13) - .05, "papel"); son(ini(14), "brillo")


def s_compras(t):
    b, c = cuando(15, "compró") - .1, cuando(15, "Y un órgano") - .1; e = cuando(15, "La juzgaron") - .1
    if t < b:
        im = escritorio().copy(); en_mesa(im, tarjeta8(1).resize((108, 64), Image.NEAREST), t, ini(15), 34, 40, -160, 0, 8); f = cuando(15, "y con la firma") - .1
        if t > f: en_mesa(im, hoja8("PAGARÉ", ("250 $", "", ""), 170, 104, "green"), t, f, 178, 34, 200, 0); k = cl((t - f - .4) / 1.1); g = firma4_(im, 210, 104, k); pega(im, pluma_(), g[0] - 3, g[1] - 60) if k < 1 else sella(im, "FALSA", t, f + 1.55, 262, 74, "red", 9, 16)
        return im
    if t < e:
        im = ultramarinos().copy(); cara(im, "betsy", 14, 70, t, None, "pillo", 1); mesa6(im, 168); [cae(im, tela8(k), t, b + .1 + k * .14, 180 + (k % 2) * 8, 158 - k * 15, .3) for k in range(5)]
        if t > c: y = 48 - 210 * (1 - rebote(t - c, .5)); pega(im, organo8(), 254, y); im = tiembla(im, t, c + .2, 5)
        return im
    im = sala8().copy(); cara(im, "juez8", 132, 36, t, None, "firme", 0); estrado(im, 192, 200, 126); y = -26 * abs(math.sin((t - e) * 7)) if t < e + .9 else 0; m = maza(int(-y)); pega(im, m, 262, 96 + y); cara(im, "betsy", 10, 84, t, None, "pena", 1); return im


def firma4_(im, x, y, k):
    Q = [(0, 12), (6, 0), (10, 14), (18, 5), (22, 13), (30, 4), (34, 13), (44, 6), (50, 14), (60, 2), (66, 13), (78, 7), (100, 11)]; n = k * (len(Q) - 1); j = int(n); R = [(x + a, y + b) for a, b in Q[:j + 1]]
    if j < len(Q) - 1: f = n - j; R.append((x + Q[j][0] + (Q[j + 1][0] - Q[j][0]) * f, y + Q[j][1] + (Q[j + 1][1] - Q[j][1]) * f))
    lapiz(im).line(R, fill=C["navy"], width=2) if len(R) > 1 else None; return R[-1]


@lru_cache(None)
def tela8(k): c = capa(84, 20); d = lapiz(c); a, b = (("red", "blush"), ("sky", "ice"), ("gold", "cream"), ("green", "mint"), ("mag", "blush"))[k % 5]; d.rounded_rectangle((1, 1, 82, 18), 6, fill=C[a]); [d.line((x, 3, x, 16), fill=C[b], width=2) for x in range(14, 78, 12)]; d.ellipse((2, 2, 14, 17), fill=C["cream"], outline=C[a], width=2); return contorno(c)


son(ini(15), "papel"); son(cuando(15, "y con la firma") + .4, "pluma"); son(cuando(15, "y con la firma") + 1.5, "sello", .8); [son(cuando(15, "compró") + .15 + k * .14, "golpe", .35) for k in range(5)]; son(cuando(15, "Y un órgano") + .15, "golpe", 1.4); son(cuando(15, "Y un órgano") + .3, "telon", .6); [son(cuando(15, "La juzgaron") + .1 + k * .42, "maza", .9) for k in range(2)]


def s_medicos(t):
    b, c = cuando(16, "no estaba") - .1, cuando(16, "La absolvieron") - .1; im = pared("green", "mint").copy()
    for k in range(3): y = 5 * abs(math.sin((t - b) * 7)) if b < t < c else 0; cara(im, f"m8{k}", (2, 132, 262)[k], 62 + y, t, None, "firme", 0); pega(im, lupa(9), (40, 170, 300)[k], 142 + y) if k == 1 else None
    if t > ini(16) + .5 and t < c: dice(im, 116, 14, ["EN DINERO...", "FATAL."] if t > b else ["HMMM..."], 60)
    sella(im, "ABSUELTA", t, c + .1, 192, 104, "green", -7, 24); return im


son(ini(16), "zas", .5); [son(cuando(16, "no estaba") + k * .45, "pop", .5) for k in range(3)]; son(cuando(16, "La absolvieron") + .15, "sello", 1.2)


def s_endinero(t):
    b = cuando(17, "Ahora") - .1; im = giro(t, "navy", "dusk", 5); presentador(im, 40, 74, t, 17, "pillo", 1 if t < b else 0, t > fin(17)); v = .12 if t < b else .12 + .8 * sale(t - b, 1.2) + .03 * math.sin(t * 12); aguja(im, 274, 124, cl(v), "MAL", "BIEN", 48, "SE LE DABA..."); return im


son(ini(17), "zas", .6); son(cuando(17, "Ahora"), "cuerda", .8)
P += [(8, 0, s_nombre), (9, 0, s_padre), (10, 0, s_carta), (11, 0, s_leyo), (12, 0, s_tarjetas), (13, 0, s_heredera), (15, 0, s_compras), (16, 0, s_medicos), (17, 0, s_endinero)]


# ============ 3. MADAME DE VERE ============
def s_hermana(t):
    b = cuando(18, "La hermana") - .1; im = casa_hermana(0, 0).copy(); q = t - b
    if t < b: pisa(im, damita("betsy", "anda", int(t * 6) % 4), ve(t, ini(18), ini(18) + 1.4, -20, 120), 186); pega(im, maleta(), ve(t, ini(18), ini(18) + 1.4, -4, 136), 164); pisa(im, damita("hermana8", "pie", 0, True), 228, 186)
    else: x = 228 + 96 * cl(q / 1.4); pisa(im, damita("betsy"), 120, 186); pisa(im, damita("hermana8", "anda", int(t * 6) % 4), x, 186); pega(im, maleta(), x + 14, 164); dice(im, 40, 74, ["¡BUEN VIAJE!"], 80) if q > .5 else None
    return im


@lru_cache(None)
def casa_hermana(vacia=0, marcas=0):
    im = pared("blue", "sky").copy(); d = lapiz(im); d.rectangle((318, 48, 372, 160), fill=C["choco"], outline=C["cream"], width=3); d.ellipse((324, 104, 330, 110), fill=C["gold"]); d.rectangle((0, 160, W, H), fill=C["tan"]); d.line((0, 160, W, 160), fill=C["ink"]); [d.line((x, 161, x - 10, H), fill=C["brown"]) for x in range(0, W + 20, 30)]
    pega(im, sofa8("orange", "peach"), 20, 112); pega(im, comoda8(), 134, 104); pega(im, lampara8("cream"), 208, 72); pega(im, sofa8("green", "mint", w=60), 250, 112); return im


pasos(ini(18), ini(18) + 1.4, .24); pasos(cuando(18, "La hermana"), cuando(18, "La hermana") + 1.4, .24); son(cuando(18, "La hermana") + .5, "pop")


def s_hipoteca(t):
    b = cuando(19, "estaban") - .1; im = casa_hermana().copy(); d = lapiz(im); d.rectangle((318, 48, 372, 160), fill=C["ice"], outline=C["cream"], width=3); cara(im, "hermana8", 266, 82, t, None, "susto" if t > b else "normal", -1, b=.8 if t > b + .5 else 0)
    for k, (x, y) in enumerate(((22, 118), (118, 104), (188, 72))): entra(im, etiqueta8(), t, b + k * .18, x, y, 0, -60)
    if t > cuando(19, "Todos") - .1: e = etiqueta8("TODOS").resize((ancho("TODOS") * 2 + 40, 52), Image.NEAREST); cae(im, e, t, cuando(19, "Todos") - .1, 130, 12, .35)
    return im


son(ini(19), "llaves", .7); [son(cuando(19, "estaban") + k * .18, "papel", .8) for k in range(3)]; son(cuando(19, "Todos"), "golpe", .9)


def s_boda1(t):
    b, c = cuando(20, "A los") - .1, cuando(20, "él pidió") - .1; im = pared("mag", "blush").copy(); k = sale(t - ini(20) + .1, .3)
    foto = capa(150, 132); d = lapiz(foto); d.rectangle((0, 0, 149, 131), fill=C["gold"], outline=C["ink"]); m = Image.new("RGBA", (138, 120), C["sand"]); cara(m, "medico8", -12, 6, t, None, "normal", 1); cara(m, "novia8", 40, 10, t, None, "pillo", -1); foto.paste(m, (6, 6))
    if t < c: pega(im, foto, 28, 24 - 160 * (1 - k))
    else:
        q = cl((t - c - .15) / .5); a = foto.crop((0, 0, 72, 132)); z = foto.crop((72, 0, 150, 132)); pega(im, gira(a, 12 * q), 28 - 16 * q, 24 + 18 * q); pega(im, gira(z, -12 * q), 100 + 14 * q, 24 + 18 * q)
    n = 1 if t < b else min(12, 1 + int((t - b) / max(.1, c - b) * 12)); pega(im, calendario("DÍA", str(n), 100, 24), 240, 42)
    for j in range(max(0, n - 4), n - 1): q = (t - b - j * (c - b) / 12) / .7; pega(im, gira(calendario("DÍA", str(j + 1), 60, 16), 200 * q), 250 - 60 * q, 60 + 150 * q * q - 60 * q) if 0 < q < 1.4 else None
    sella(im, "DIVORCIO", t, c + .1, 200, 128, "red", 8, 24); return im


son(ini(20), "campana", .7); [son(cuando(20, "A los") + k * .1, "papel", .4) for k in range(10)]; son(cuando(20, "él pidió") + .15, "sello", 1.2)


def s_devere(t):
    b = cuando(21, "madame") - .1; c = cuando(21, "El de") - .1; im = gabinete8().copy(); k = sale(t - b, .4) if t > b else 0; cara(im, devere, 92, 56 + 130 * (1 - k), t, None, "pillo", 1 if t > c else 0) if k else None; mesa_red(im, 172); s = bola8(); pega(im, s, 217, 100); d = lapiz(im); a = t * 2; [destello(im, 256 + 24 * math.cos(a + j * 2), 134 + 20 * math.sin(a + j * 2), t + j) for j in range(3)]
    humo(im, 152, 100, t - b, .7); entra(im, placa("1890", "ink", "cream", t=16), t, ini(21) + .1, 12, 14, -90); entra(im, placa("TOLEDO", "ink", "gold", t=16), t, cuando(21, "en Toledo") - .1, 262, 14, 140); entra(im, placa("EL DE OHIO", "ink", "cream"), t, c, 274, 44, 120); return im


son(ini(21), "telon", .7); son(cuando(21, "madame"), "humo", 1.2); son(cuando(21, "madame") + .3, "brillo"); son(cuando(21, "en Toledo"), "pop"); son(cuando(21, "El de"), "bip", .7)


def s_poli(t):
    b = cuando(22, "de la chica") - .1; im = gabinete8().copy(); cara(im, POL8, 14, 66, t, None, "pena" if t < b else "normal", 1); cara(im, devere, 254, 66, t, None, "pillo", -1); mesa_red(im, 176); pega(im, bola8(), 153, 106); u = 2 * math.sin(t * 7); pega(im, casco8(), 60 + u, 146)
    if t > b: im.alpha_composite(tinte(reduce(foto8("hermana8", 42, 42, "ice"), 38, 38), "sky", .3), (173, 118)); [pega(im, corazon8(), 176 + 24 * math.sin(t * 2 + j * 2), 96 - ((t - b) * 34 + j * 30) % 90) for j in range(3)]
    return im


POL8 = lambda b, p, m, g: policia8(b, p, m, g, False)


@lru_cache(None)
def corazon8(): c = capa(20, 18); d = lapiz(c); d.ellipse((1, 1, 10, 10), fill=C["red"]); d.ellipse((8, 1, 17, 10), fill=C["red"]); d.polygon([(1, 7), (17, 7), (9, 16)], fill=C["red"]); d.point((5, 4), fill=C["white"]); return contorno(c)


son(ini(22), "paso"); son(cuando(22, "de la chica"), "brillo"); son(cuando(22, "de la chica") + .5, "pop", .5)


def s_almohada(t):
    b, c = cuando(23, "para que") - .1, cuando(23, "El oro") - .1
    if t < b:
        im = gabinete8().copy(); mesa_red(im, 160, "mag"); q = t - ini(23); pega(im, palma6(), 40, 120); vuelan(im, moneda(9), t, ini(23) + .3, (330, 90), (100, 128), 10, .16, 50, .5, 0); n = 250 * cl((q - .3) / 1.3); rotulin(im, 192, 26, 150, "ORO PARA SOÑAR", f"{int(n)} $"); return im
    im = pared("dusk", "ink" if t > c else "mag").copy(); d = lapiz(im); d.rectangle((40, 60, 344, 176), fill=C["brown"], outline=C["ink"]); d.rectangle((40, 150, 344, H), fill=C["wine"], outline=C["ink"]); u = 2 * abs(math.sin(t * 6)) if t < c else 0
    if t < c: [pega(im, moneda(8), 88 + k * 26, 128 + (k % 2) * 6 - u) for k in range(8)]; d = lapiz(im); d.rounded_rectangle((76, 84 - u, 308, 134 - u), 16, fill=C["white"], outline=C["ink"], width=2); d.arc((90, 92 - u, 290, 128 - u), 20, 160, fill=C["ice"], width=3); pega(im, gira(devere(0, True, 0, "pillo").crop((22, 0, 98, 98)), 78), 128, 46 - u); [texto(im, 262 + k * 18, 60 - k * 16 - 4 * math.sin(t * 3 + k), "Z", 8 + 8 * (k > 0), "gold", centro=True) for k in range(3)]
    else:
        d.rounded_rectangle((76, 100, 308, 146), 16, fill=C["white"], outline=C["ink"], width=2); q = t - c; x = 200 - 130 * cl(q / 1.6); y = 92 - 46 * cl(q / 1.6) + 5 * math.sin(q * 9); pega(im, moneda(9), x - 10, y - 4); d.polygon([(x, y), (x - 9, y - 6 * (1 + int(t * 10) % 2)), (x - 6, y + 3)], fill=C["grey"], outline=C["ink"]); d.polygon([(x, y), (x + 9, y - 6 * (1 + int(t * 10) % 2)), (x + 6, y + 3)], fill=C["grey"], outline=C["ink"]); cara(im, POL8, 256, 86, t, None, "pena", -1); entra(im, placa("QUEDAN: 0 $", "white", "red", t=16), t, c + .5, 150, 26, 0, -60)
    return im


[son(ini(23) + .5 + k * .16, "moneda", .5) for k in range(9)]; son(cuando(23, "para que"), "telon", .4); [son(cuando(23, "para que") + .5 + k * .6, "moneda", .35) for k in range(3)]; son(cuando(23, "El oro"), "apaga", .8); son(cuando(23, "El oro") + .5, "pop")


def s_hierro(t):
    b, c = cuando(24, "Pagarés") - .1, cuando(24, "que no") - .1
    if t < b: im = giro(t, "red", "wine", 9); cara(im, devere, 132, 66, t, None, "pillo", 0); sella(im, "GOLPE Nº 1", t, cuando(24, "golpe") - .05, 192, 40, "red", -5, 24); return im
    im = fabrica8().copy(); cara(im, "hierro8", 232, 74, t, None, "normal" if t < c else "susto", -1); [en_mesa(im, pagarito8(k), t, b + .15 + k * .25, 24 + k * 34, 28 + k * 32, -170, 0, 5 - k * 5) for k in range(3)]; entra(im, placa("MILLONARIO DEL HIERRO", "ink", "gold"), t, cuando(24, "por un") - .1, 200, 12, 0, -40) if t < c else None
    if t > c: dice(im, 214, 14, ["¿MADAME QUÉ?"], 80)
    return im


@lru_cache(None)
def pagarito8(k=0): c = hoja8("PAGARÉ", (("10.000 $", "wine"),), 128, 74, "green"); firma4_(c, 18, 48, 1); return c


son(cuando(24, "golpe"), "sello", 1.2); [son(cuando(24, "Pagarés") + .15 + k * .25, "papel", .8) for k in range(3)]; son(cuando(24, "que no"), "pop", 1.1)


def s_carcel1(t):
    b = cuando(25, "Salió") - .1; im = pasillo8().copy(); q = t - ini(25); z = capa(); cara(z, DEV0, 224, 56, t, None, "firme", -1) if t < b else None; im.alpha_composite(z.crop((198, 16, 371, 167)), (198, 16))
    x = 196 + 176 * (1 - sale(q, .3)) if t < b else 196 + 150 * sale(t - b, .4); m = capa(); reja8(m); pega(im, m.crop((196, 0, 372, 172)).crop((0, 0, max(1, int(384 - x)), 172)), x, 0)
    if t > b: pisa(im, damita("devere", "anda", int(t * 6) % 4, True), 230 - 60 * (t - b), 184)
    rotulin(im, 94, 40, 150, "CONDENA", "9 AÑOS Y 1/2", "red", 8); d = lapiz(im)
    if t > b: d.line((34, 63, 154, 63), fill=C["white"], width=2); entra(im, placa("CUMPLE 3", "ink", "gold", t=16), t, b + .1, 24, 90, -180)
    return im


DEV0 = lambda b, p, m, g: dama("devere", b, p, m, g)
son(ini(25) + .25, "golpe", 1.3); son(cuando(25, "Salió"), "cerrojo"); pasos(cuando(25, "Salió") + .2, fin(25) + .2, .22)


def s_receta(t):
    a, b, c, e = cuando(26, "Un millonario") - .1, cuando(26, "y una firma") - .1, cuando(26, "Porque") - .1, ini(27) - .1; im = cocina5().copy(); mesa6(im, 178); g = "HIERRO" if t < e else "ACERO"
    s = capa(224, 150); d = lapiz(s); d.rectangle((1, 1, 222, 148), fill=C["cream"], outline=C["ink"]); d.rectangle((1, 1, 222, 20), fill=C["red"]); texto(s, 112, 7, "TIMO AL HORNO", 8, "white", None, True); [d.line((12, y, 210, y), fill=C["ice"]) for y in range(38, 146, 18)]
    if t > a: texto(s, 16, 42, "1 MILLONARIO DEL", 8, "ink", None); texto(s, 32, 58, g, 16, "wine" if g == "HIERRO" else "blue", None); (lapiz(s).ellipse((22, 50, 134, 82), outline=C["red"], width=2) if t > e + .2 else None)
    if t > b: texto(s, 16, 90, "1 FIRMA FALSA", 8, "ink", None); firma4_(s, 100, 104, cl((t - b - .3) / .8)); visto(s, 200, 94, 7, 3)
    if t > a + .4: visto(s, 200, 46, 7, 3)
    if t > c: texto(s, 16, 128, "REPETIR AL GUSTO", 8, "green", None)
    pega(im, gira(s, 2), 12, 16)
    if t < e: presentador(im, 254, 76, t, 26, "pillo", -1)
    else: humo(im, 316, 120, t - e, .5); cara(im, "carnegie", 254, 76, t, None, "susto", -1)
    return im


son(ini(26), "papel"); son(cuando(26, "Un millonario"), "pop"); son(cuando(26, "y una firma") + .2, "pluma"); son(cuando(26, "Porque"), "campana", .4); son(ini(27), "humo", 1.1); son(ini(27) + .1, "maza", .8)
P += [(18, 0, s_hermana), (19, 0, s_hipoteca), (20, 0, s_boda1), (21, 0, s_devere), (22, 0, s_poli), (23, 0, s_almohada), (24, 0, s_hierro), (25, 0, s_carcel1), (26, 0, s_receta)]


# ============ 4. OCHO PIANOS ============
def s_boda2(t):
    a, b, c = cuando(28, "Médico") - .1, cuando(28, "viudo") - .1, cuando(28, "y con casa") - .1
    if t > c + .2: im = euclid(t, "noche", 60 + 14 * (t - c)); entra(im, placa("AVENIDA DE LOS MILLONARIOS", "ink", "gold"), t, c + .3, 8, 12, -230); return im
    im = pared("navy", "blue").copy(); f = capa(168, 140); d = lapiz(f); d.rectangle((0, 0, 167, 139), fill=C["gold"], outline=C["ink"]); m = Image.new("RGBA", (156, 128), C["sand"]); cara(m, "doctor8", -12, 14, t, None, "pillo", 1); cara(m, CASD, 54, 18, t, None, "pillo", -1); f.paste(m, (6, 6)); pega(im, f, 20, 30 - 180 * (1 - sale(t - ini(28), .3)))
    entra(im, placa("1897", "ink", "cream", t=16), t, ini(28) + .3, 252, 160, 0, 60); d = lapiz(im); d.rectangle((210, 36, 366, 150), fill=C["cream"], outline=C["ink"]); d.rectangle((210, 36, 366, 52), fill=C["wine"]); texto(im, 289, 41, "DR. CHADWICK", 8, "white", None, True)
    for k, (s, x) in enumerate((("MÉDICO", a), ("VIUDO", b), ("CON CASA", c))):
        texto(im, 222, 68 + k * 26, s, 8, "ink", None) if t > x else None
        if t > x + .12: visto(im, 344, 70 + k * 26, 8, 4)
    return im


son(ini(28), "campana", .8); [son(cuando(28, w) + .1, "pop", .8) for w in ("Médico", "viudo", "y con casa")]


def s_diamantes(t):
    b, c, e = cuando(29, "Los diamantes") - .1, cuando(29, "Señalaba") - .1, cuando(29, "estos") - .1; im = pared("dusk", "mag").copy()
    if t < b: cara(im, CAS, 132, 60, t, None, "pillo", 0); vuelan(im, billete(), t, ini(29) + .1, (190, 150), (340, 20), 9, .14, 60, .8, 300); vuelan(im, billete(), t, ini(29) + .15, (190, 150), (30, 20), 9, .14, 60, .8, 300); return im
    n = 3 - sum(t > x for x in (b + .7, b + 1.2)) - (t > e + .25); mesa6(im, 150); pega(im, bandeja8(max(0, n)), 28, 40); s = gira(guante8(), -8); f = 0 if t < b + .7 else 1 if t < c else 2; x = 212 + 14 * math.sin(t * 6) - (22 if e < t < e + .3 else 0); pega(im, s, x, (40, 72, 104)[f])
    if t > e: dice(im, 250, 46, ["ESTOS."], 14, t=16)
    return im


[son(ini(29) + .1 + k * .14, "papel", .4) for k in range(9)]; [son(cuando(29, "Los diamantes") + x, "brillo", .8) for x in (.6, 1.1)]; son(cuando(29, "estos"), "pop", 1.2); son(cuando(29, "estos") + .15, "brillo")


def s_pianos(t):
    b, c = cuando(30, "Ninguno") - .1, cuando(30, "Eran") - .1; im = pared("wine", "mag").copy(); d = lapiz(im); d.rectangle((0, 100, W, 104), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 104, W, H), fill=C["brown"]); x0 = cuando(30, "encargó") - .1; n = 0
    for k in range(8):
        a = x0 + k * .16
        if t > a: n += 1; q = rebote(t - a, .35); pega(im, piano8(t > c + (k % 4) * .06), 2 + (k % 4) * 95, (32 if k < 4 else 108) - 200 * (1 - q))
    rotulin(im, 192, 2, 104, "PIANOS", str(n), t=8) if t < b else entra(im, placa("PARA ELLA: 0", "white", "red", t=16) if t < c else placa("DE REGALO", "ink", "gold", t=16), t, b if t < c else c, 100, 6, 0, -40)
    return tiembla(im, t, x0 + 1.2, 3)


[son(cuando(30, "encargó") + k * .16 + .1, "golpe", .6) for k in range(8)]; [son(cuando(30, "encargó") + k * .16 + .2, "cuerda", .3) for k in range(0, 8, 2)]; son(cuando(30, "Ninguno"), "pop"); son(cuando(30, "Eran"), "brillo", .9)


def s_teatro(t):
    b, c = cuando(31, "Al volver") - .1, cuando(31, "se habían") - .1
    if t < b: im = euclid(t, "noche", 130); q = t - ini(31); x = 150 + 95 * max(0, q - .9); carroza(im, x, 116, t, q > .9); entra(im, placa("NOCHEBUENA", "ink", "gold", t=16), t, ini(31) + .1, 8, 12, -180); return nieve(im, t, 40, 34, 3)
    im = muebles8(salon8(1).copy(), 1); k = sale(t - b, .3); cara(im, "doctor8b", 132 - 90 * (1 - k), 74, t, None, "susto" if t > b + .5 else "normal", (int(t * 3) % 3 - 1) if t > c else 0); [texto(im, x, 60 - 4 * math.sin(t * 6 + x), "?", 24, "gold", centro=True) for x in (112, 276)] if t > c else None; return im


[son(ini(31) + x, "campana", .5) for x in (.1, .5)]; son(ini(31) + 1, "galope", .6); son(cuando(31, "Al volver"), "cerrojo", .7); son(cuando(31, "se habían"), "pop")


def s_mudanza(t):
    q = (t - ini(32)) / (fin(32) - ini(32)); im = capa(); L = salon8(0 if q < .5 else 1).copy(); muebles8(L, 0, cl(q / .42)) if q < .5 else muebles8(L, 1, cl(1 - (q - .52) / .36)); d = lapiz(L)
    [pisa(L, figura("mozo8", "anda", int(t * 12 + k) % 4, izq=k % 2), (t * (150 + 30 * k) + k * 110) % 460 - 40 if not k % 2 else 420 - (t * (150 + 30 * k) + k * 110) % 460, 206) for k in range(3)]
    im.paste(L.crop((40, 0, 280, H)), (144, 0)); T = Image.new("RGBA", (140, H), C["ink"]); dt = lapiz(T); telon(T, .82, t); T = T.crop((0, 0, 140, H)); dt = lapiz(T); dt.rectangle((0, 0, 140, 150), fill=C["navy"]); [dt.rectangle((x, 0, x + 12, 150), fill=C["red"]) for x in (0, 14, 114, 128)]; dt.rectangle((0, 150, 140, H), fill=C["brown"], outline=C["ink"]); f = teatro_actriz(int(t * 4) % 2); pega(T, f, 70 - f.width // 2, 150 - f.height)
    [dt.ellipse((x - 11, 186, x + 11, 210), fill=C["ink"]) for x in (24, 54, 86, 116)]; [dt.rectangle((x - 14, 206, x + 14, H), fill=C["ink"]) for x in (24, 54, 86, 116)]; dt.rectangle((78, 172, 94, 190), fill=C["ink"]); dt.rectangle((75, 188, 97, 191), fill=C["ink"]); im.paste(T, (0, 0)); d = lapiz(im); d.rectangle((139, 0, 145, H), fill=C["gold"], outline=C["ink"]); placa_ = placa("MIENTRAS TANTO", "ink", "gold"); pega(im, placa_, 150, 6); return im


def teatro_actriz(k): return damita("adele", "senala" if k else "pie")


son(ini(32), "telon", .7); pasos(ini(32), fin(32), .14, .5); [son(ini(32) + .2 + k * .35, "caida", .35) for k in range(3)]; [son(ini(32) + 1.8 + k * .4, "golpe", .7) for k in range(3)]


def s_regalo(t):
    im = muebles8(salon8(1).copy(), 1); cara(im, CAS, 40, 74, t, 33, "pillo", 1); cara(im, "doctor8b", 236, 74, t, None, "susto", -1); d = lapiz(im); q = rebote(t - ini(33) + .1, .4); y = 40 - 80 * (1 - q); d.line((170, 0, 170, y + 8), fill=C["red"], width=3); [d.ellipse((x, y, x + 26, y + 20), fill=C["red"], outline=C["ink"]) for x in (144, 170)]; d.ellipse((162, y + 4, 178, y + 18), fill=C["blush"], outline=C["ink"]); return im


son(ini(33), "brillo", .9)


def s_sabia(t):
    b = cuando(34, "Pero sabía") - .1
    if t < b: im = pared("slate", "grey").copy(); pega(im, caja_fuerte(1), 116, 52); d = lapiz(im); q = t - ini(34); x, y = 192 + 26 * math.sin(q * 4), 96 + 12 * math.sin(q * 7); d.polygon([(x, y), (x - 8, y - 5 - 4 * (int(t * 10) % 2)), (x - 5, y + 3)], fill=C["grey"], outline=C["ink"]); d.polygon([(x, y), (x + 8, y - 5 - 4 * (int(t * 10) % 2)), (x + 5, y + 3)], fill=C["grey"], outline=C["ink"]); entra(im, placa("FORTUNA: 0 $", "white", "red", t=16), t, ini(34) + .3, 100, 14, 0, -50); return im
    im = giro(t, "gold", "tan", 0); d = lapiz(im); d.rectangle((40, 40, 344, 168), fill=C["cream"], outline=C["ink"]); d.line((70, 140, 314, 140), fill=C["grey"]); k = cl((t - b - .1) / 1.2); g = firma8(im, 66, 72, k, 2.35, "navy", 0, 4); pega(im, pluma_().resize((66, 93), Image.NEAREST), g[0] - 4, g[1] - 90) if g and k < 1 else destello(im, 312, 66, t); return im


son(ini(34), "cerrojo", .7); son(ini(34) + .3, "pop"); son(cuando(34, "Pero sabía"), "pluma", 1.2); son(cuando(34, "Pero sabía") + .7, "pluma", 1.0)
P += [(28, 0, s_boda2), (29, 0, s_diamantes), (30, 0, s_pianos), (31, 0, s_teatro), (32, 0, s_mudanza), (33, 0, s_regalo), (34, 0, s_sabia)]


# ============ 5. LA VISITA ============
@lru_cache(None)
def _calle_ny():
    im = Image.new("RGBA", (1100, H)); g = degradado([(0, "sky"), (80, "ice"), (150, "cream")]); [im.paste(g, (x, 0)) for x in (0, 384, 768)]; [pega(im, rascacielos(5 + k, 420, 130, ("sky", "blue")[k % 2], "ice", (50, 124)), k * 390 - 10, 32) for k in range(3)]; d = lapiz(im); r = random.Random(8); x = 0
    while x < 1100: w = r.randint(56, 92); h = r.randint(60, 104); a = r.choice(("brown", "wine", "tan", "slate", "pine")); d.rectangle((x, 172 - h, x + w, 172), fill=C[a], outline=C["ink"]); d.rectangle((x - 2, 168 - h, x + w + 2, 174 - h), fill=C["cream"], outline=C["ink"]); [d.rectangle((xx, yy, xx + 9, yy + 15), fill=C["gold" if (xx + yy) % 5 == 0 else "navy"], outline=C["cream"]) for xx in range(x + 9, x + w - 12, 18) for yy in range(182 - h, 134, 26)]; d.rectangle((x + 8, 142, x + w - 8, 172), fill=C["ice"], outline=C["ink"]); d.polygon([(x + 4, 142), (x + w - 4, 142), (x + w + 1, 151), (x - 1, 151)], fill=C[r.choice(("red", "green", "gold"))], outline=C["ink"]); x += w
    d.rectangle((0, 172, 1100, H), fill=C["grey"]); d.line((0, 172, 1100, 172), fill=C["ink"]); [d.line((x, y, x + 20, y), fill=C["slate"]) for y in range(180, H, 9) for x in range(-(y * 7 % 40), 1100, 46)]; return im


def dentro8(t, vel=70, mira_=0):
    """Interior del coche: ventanilla con la calle pasando."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.polygon([(x, y - 7), (x + 7, y), (x, y + 7), (x - 7, y)], fill=C["mag"]) for y in range(10, H, 26) for x in range(10 + (y // 26 % 2) * 14, W, 28)]; c = int(t * vel) % 700; d.rounded_rectangle((132, 18, 252, 104), 8, fill=C["gold"], outline=C["ink"]); im.paste(_calle_ny().crop((c, 70, c + 108, 144)), (138, 24)); d = lapiz(im); d.line((192, 24, 192, 98), fill=C["gold"], width=3); [d.polygon([(x, 16), (x + 14 * s, 16), (x + 5 * s, 70), (x + 10 * s, 106), (x, 106)], fill=C["dusk"], outline=C["ink"]) for x, s in ((134, 1), (250, -1))]; return im


def s_ny1902(t):
    b = cuando(35, "Un abogado") - .1; k = cuando(35, "a la señora") - .1
    if t < b: c = int(60 * (t - ini(35))) + 100; im = _calle_ny().crop((c, 0, c + W, H)).copy(); carroza(im, 60 + 14 * (t - ini(35)), 112, t); entra(im, placa("1902", "ink", "cream", t=16), t, ini(35) + .1, 300, 12, 90); entra(im, placa("NUEVA YORK", "ink", "gold"), t, cuando(35, "Nueva York") - .1, 280, 40, 120); return im
    im = dentro8(t); v = 1.5 * math.sin(t * 11); cara(im, "abog8b", 8, 74 + v, t, None, "firme" if t < k else "pillo", 0 if t < k else 1); cara(im, CAS, 256, 74 - v, t, None, "normal" if t < k else "pillo", -1); return im


son(ini(35), "galope", .8); son(ini(35) + 1.4, "campana", .3); son(cuando(35, "Un abogado"), "galope", .4)


def s_herencia(t):
    b = cuando(36, "El coche") - .1
    if t < b: im = dentro8(t); v = 1.5 * math.sin(t * 11); cara(im, "abog8b", 8, 74 + v, t, None, "normal", 1); cara(im, CAS, 256, 74 - v, t, None, "pillo", -1, b=.7 * abs(math.sin(t * 9))); dice(im, 160, 108, ["CARNEGIE ME", "ADMINISTRA TODO"], 124) if t > cuando(36, "que Carnegie") - .1 else None; return im
    im = quinta8().copy(); q = t - b; x = -170 + 178 * sale(q, 1.3); carroza(im, x, 128, t, q < 1.1); entra(im, placa("CASA DE CARNEGIE", "ink", "gold"), t, b + .9, 214, 6, 0, -30); return im


son(cuando(36, "que Carnegie"), "pop", .7); son(cuando(36, "El coche"), "galope", .8); son(cuando(36, "El coche") + 1.2, "campana", .4)


def s_espereme(t): im = dentro8(0, 0); cara(im, CAS, 40, 70, t, 37, "normal", 1); cara(im, "abog8b", 236, 74, t, None, "normal", -1); return im


def s_entra8(t):
    a, b, c, e = cuando(38, "Y a la") - .1, cuando(38, "sale con") - .1, cuando(38, "Firmados") - .1, fin(38)
    if t < c:
        im = quinta8().copy(); carroza(im, 8, 128, t, False); d = lapiz(im); q = t - ini(38)
        if q < 1.0: x = 186 + 88 * cl(q / .8); pisa(im, cassita("anda" if q < .8 else "pie", int(t * 7) % 4), x, 186) if q < .85 else None
        if a - .1 < t < b + .1: h = 11 + .5 * cl((t - a) / (b - a)); pega(im, reloj(22, h), 60, 40); entra(im, placa("MEDIA HORA", "ink", "cream"), t, a + .1, 36, 90, -120)
        if t > b: q = t - b; x = 274 - 66 * cl(q / .8); pisa(im, cassita("senala", int(t * 7) % 4, True), x, 186); pega(im, reduce(pagare8(), 40, 24), x - 54, 126)
        return im
    im = giro(t, "green", "pine", 3); s = amplia(pagare8("5.000.000 $", 1.0), 2); k = sale(t - c, .35); pega(im, s, -48 - 60 * k, 60 - 90 * k); d = lapiz(im); return im


pasos(ini(38), ini(38) + .8, .2); son(ini(38) + .85, "cerrojo", .8); [son(cuando(38, "Y a la") + k * .16, "tic", .7) for k in range(7)]; son(cuando(38, "sale con"), "cerrojo", .7); son(cuando(38, "Firmados"), "papel", 1.0); son(cuando(38, "Andrew"), "brillo", .7)


def s_encima(t):
    b, c = cuando(39, "Qué hizo") - .1, cuando(39, "no lo sabe") - .1
    if t < b: im = giro(t, "mag", "dusk", 3); y = 82; pega(im, amplia(bolsa8(), 2), 114, y); [entra(im, gira(reduce(pagare8(), 96, 54), an), t, ini(39) + .35 + k * .2, x, yy, 0, 70, .3) for k, (x, yy, an) in enumerate(((104, 30, 14), (182, 26, -12), (144, 14, 0)))]; s = amplia(bolsa8(), 2); im.alpha_composite(s.crop((0, 44, s.width, s.height)), (114, y + 44)); return im
    im = recibidor8().copy(); d = lapiz(im); h = 11 + .5 * cl((t - b) / 3); pega(im, reloj(13, h), 54, 44); d = lapiz(im); xx = 69 + 6 * math.sin(t * 4); d.line((69, 80, xx, 126), fill=C["gold"], width=2); d.ellipse((xx - 5, 122, xx + 5, 132), fill=C["gold"], outline=C["ink"]); pega(im, silla4(), 132, 118); pega(im, silla4(), 186, 118)
    k = int((t - b) / .85) % 3; pisa(im, cassita("sentada" if k == 0 else "pie" if k == 1 else "senala", 0, k == 2), (152, 118, 212)[k], (178, 188, 188)[k])
    if t > c: [texto(im, x, 88 - 4 * math.sin(t * 5 + x), "?", 24, "gold", centro=True) for x in (110, 170, 230)]
    return im


@lru_cache(None)
def bolsa8():
    """Bolso de señora con cierre dorado, 78x62."""
    c = capa(80, 64); d = lapiz(c); d.arc((22, 1, 56, 34), 180, 360, fill=C["gold"], width=3); d.polygon([(10, 20), (68, 20), (77, 58), (70, 62), (8, 62), (1, 58)], fill=C["coal"]); d.polygon([(56, 20), (68, 20), (77, 58), (70, 62), (58, 62)], fill=C["ink"]); d.rectangle((8, 16, 70, 23), fill=C["gold"], outline=C["ink"]); d.ellipse((34, 14, 44, 26), fill=C["red"], outline=C["gold"]); d.line((14, 28, 10, 54), fill=C["slate"], width=2); return contorno(c)


son(ini(39), "zas", .5); [son(ini(39) + .35 + k * .2, "papel", .7) for k in range(3)]; [son(cuando(39, "Qué hizo") + k * .5, "tic", .8) for k in range(6)]; son(cuando(39, "no lo sabe"), "pop", .6)


def s_nohablo(t):
    im = Image.new("RGBA", (W, H), C["ink"]); a = pared("pine", "green").crop((0, 0, W, 104)).copy(); cara(a, "carnegie", 200, 10, t, None, "normal", -1); d = lapiz(a); d.polygon([(196, 74), (262, 66), (268, 104), (200, 104)], fill=C["cream"], outline=C["ink"]); [d.line((204, y, 258, y - 6), fill=C["grey"]) for y in range(84, 104, 5)]
    z = recibidor8().crop((0, 56, W, 162)).copy(); pega(z, silla4(), 132, 64); pisa(z, cassita("sentada"), 152, 122); im.paste(a, (0, 0)); im.paste(z, (0, 110)); d = lapiz(im); d.rectangle((0, 103, W, 111), fill=C["cream"], outline=C["ink"]); k = cl((t - ini(40) - .2) / .3); flecha(im, 152, 124, 152 + 70 * k, 124 - 50 * k, "gold", 4) if k > .1 else None; cruz(im, 190, 96, 14, 6) if k >= 1 else None; return im


son(ini(40) + .2, "zas", .6); son(ini(40) + .5, "tacha", .9)


def s_secreto8(t):
    a, b, c = cuando(41, "Carnegie") - .1, cuando(41, "Es su") - .1, fin(41); im = dentro8(0 if t < a else t, 40); k = sale(t - ini(41), .4); cara(im, "abog8b" if t < b + .1 else "abog8", 40 , 76, t, None, "normal" if t < b else "susto", 1, b=.9 if t > b + .1 else 0); cara(im, CAS, 236 - 62 * k, 74, t, 41 if t > a else None, "pillo", -1)
    if t < a: texto(im, 128, 34, "PST...", 8, "gold", centro=True)
    elif t < b: dice(im, 170, 22, ["NO ES MI", "ADMINISTRADOR..."], 60, col="wine")
    else: dice(im, 186, 18, ["ES MI PADRE."], 60, col="wine", t=8); q = t - b - .1; h = sombrero8(); pega(im, gira(h, q * 160), 58 + 10 * q, 66 - 130 * q + 90 * q * q) if q > 0 else None
    return im


@lru_cache(None)
def sombrero8():
    """El bombín del abogado, suelto."""
    a = np.array(retrato("abog8b")); b = np.array(retrato("abog8")); m = (a != b).any(-1); m[46:] = False; o = np.zeros_like(a); o[m] = a[m]; c = Image.fromarray(o); return c.crop(c.getbbox())


son(cuando(41, "Carnegie"), "pop", .6); son(cuando(41, "Es su") + .05, "pop", 1.2); son(cuando(41, "Es su") + .15, "caida", .7)


def s_nadie(t):
    im = giro(t, "dusk", "ink", 2); cara(im, CAS, 132, 62, t, 42, "pillo", 0, guino=t > fin(42) - .1); pega(im, dedo8(), 176, 133); return im


@lru_cache(None)
def dedo8():
    """Mano con el índice levantado: silencio."""
    c = capa(40, 66); d = lapiz(c); d.polygon([(8, 50), (34, 50), (38, 65), (4, 65)], fill=C["dusk"], outline=C["ink"]); d.rectangle((6, 46, 36, 52), fill=C["white"], outline=C["ink"]); d.rounded_rectangle((15, 1, 24, 34), 4, fill=C["skin"]); d.rounded_rectangle((7, 26, 35, 47), 6, fill=C["skin"]); [d.line((25 + 0 * k, 30 + k * 5, 34, 30 + k * 5), fill=C["skin3"]) for k in range(3)]; d.rounded_rectangle((9, 30, 26, 37), 3, fill=C["skin2"]); d.line((22, 4, 22, 28), fill=C["skin2"], width=2); return contorno(c)


def s_todo_cleveland(t):
    b = cuando(43, "Que era") - .1; im = Image.new("RGBA", (W, H), C["navy"]); G = ("bq0", "hermana8", "bq1", "esposa8", "bq2", "gacet8", "bq3", "vecina"); n = 0
    for k in range(8):
        x, y = (k % 4) * 96, (k // 4) * 108; a = ini(43) - .05 + k * .14
        if t < a: continue
        n += 1; m = giro(t, ("wine", "green", "blue", "mag")[k % 4], "ink", 4).crop((96, 40, 192, 148)); cara(m, G[k], -12, 20, t, None, "susto", (-1, 1)[k % 2], b=.3 + .6 * abs(math.sin(t * 11 + k))); d = lapiz(m); d.rectangle((0, 0, 95, 107), outline=C["ink"], width=2); im.paste(m, (x, y))
    [texto(im, 48 + (k % 4) * 96, 6 + (k // 4) * 108, "¡SU HIJA!", 8, "gold", centro=True) for k in range(n)]
    if t > b: sella(im, "ESA ERA LA IDEA", t, b + .1, 192, 104, "red", 5, 16)
    return im


[son(ini(43) + k * .14, "bip" if k % 2 else "campana", .5) for k in range(8)]; son(cuando(43, "Que era") + .1, "sello", .9)


@lru_cache(None)
def revista8(adornos=0):
    """La revista que contó la escena en 1916; adornos 0-5."""
    c = capa(162, 190); d = lapiz(c); d.rectangle((5, 5, 156, 184), fill=C["cream"], outline=C["ink"]); d.rectangle((5, 5, 156, 32), fill=C["red"]); texto(c, 81, 12, "REVISTA", 16, "cream", None, True); texto(c, 81, 38, "1916", 16, "ink", None, True); d.rectangle((24, 62, 138, 150), fill=C["peach"], outline=C["ink"]); m = quinta8().crop((166, 28, 384, 186)).resize((112, 86), Image.NEAREST); c.paste(m, (25, 63)); s = cassita(); pega(c, s, 54, 66); [d.line((24, y, 138, y), fill=C["grey"], width=2) for y in (160, 168, 176)]
    X = ((8, 60, "gold", "*"), (140, 58, "red", "¡"), (6, 128, "mag", "!"), (142, 132, "green", "*"), (72, 154, "blue", "¡"))
    for k in range(adornos): x, y, q, _ = X[k]; d = lapiz(c); d.ellipse((x - 5, y - 5, x + 19, y + 19), fill=C[q], outline=C["ink"]); [d.ellipse((x + 7 + 11 * math.cos(a) - 4, y + 7 + 11 * math.sin(a) - 4, x + 7 + 11 * math.cos(a) + 4, y + 7 + 11 * math.sin(a) + 4), fill=C["cream"], outline=C[q]) for a in [j * math.pi / 3 for j in range(6)]]; d.ellipse((x + 2, y + 2, x + 12, y + 12), fill=C["gold"], outline=C["ink"])
    return contorno(c)


def s_revista(t):
    b = cuando(44, "Hoy") - .1; im = pared("blue", "sky").copy(); n = 0 if t < b else min(5, 1 + int((t - b) / .34)); en_mesa(im, revista8(n), t, ini(44), 24, 12, -200, 0, -3); presentador(im, 238, 74, t, 44, "normal" if t < b else "pillo", -1); return im


son(ini(44), "papel", .9); [son(cuando(44, "Hoy") + k * .34, "pop", .6) for k in range(5)]


def s_adornos(t):
    b, c, e = cuando(45, "un pagaré") - .1, cuando(45, "En los periódicos") - .1, cuando(45, "eso no") - .1
    if t < c:
        im = recibidor8().copy(); cara(im, "ama8", 14, 72, t, None, "normal" if t < b else "susto", 1)
        if t > b: q = t - b; y = min(146, 16 + 100 * q); pega(im, gira(reduce(pagare8(), 90, 50), 20 * math.sin(q * 5) if y < 146 else 0), 236 + 24 * math.sin(q * 4) * (y < 146), y)
        return im
    im = giro(t, "slate", "coal", 0); [pega(im, gira(prensa8((w,), 122, 96, "1904"), a), x, y) for w, x, y, a in (("CHADWICK", 8, 24, 6), ("CARNEGIE", 134, 14, -4), ("OBERLIN", 254, 28, 5))]; x = 192 + 130 * math.sin((t - c) * 1.6); y = 96 + 20 * math.sin((t - c) * 3.1); pega(im, lupa(30), x - 30, y - 30); sella(im, "NO SALE", t, e, 192, 150, "red", 7, 24); return im


son(ini(45), "paso", .6); son(cuando(45, "un pagaré"), "papel", 1.0); [son(cuando(45, "En los periódicos") + x, "papel", .6) for x in (0, .8, 1.6)]; son(cuando(45, "eso no") + .1, "sello", 1.1)
P += [(35, 0, s_ny1902), (36, 0, s_herencia), (37, 0, s_espereme), (38, 0, s_entra8), (39, 0, s_encima), (40, 0, s_nohablo), (41, 0, s_secreto8), (42, 0, s_nadie), (43, 0, s_todo_cleveland), (44, 0, s_revista), (45, 0, s_adornos)]


# ============ 6. EL SOBRE ============
def s_problema(t):
    a, b, c = cuando(46, "Y un pagaré") - .1, cuando(46, "Si intentas") - .1, cuando(46, "te pillan") - .1
    if t < b: im = giro(t, "green", "pine", 3); pega(im, gira(pagare8(), -4), 86, 34 + 160 * (1 - sale(t - ini(46), .3))); sella(im, "FALSO", t, ini(46) + 1.1, 268, 64, "red", 10, 16); sella(im, "PROBLEMA", t, a + .6, 192, 150, "red", -6, 24) if t > a else None; return im
    im = taquilla("COBROS").copy(); d = lapiz(im); cara(im, CAS, 20, 84, t, None, "normal" if t < c else "susto", 1)
    if t > c:
        im = Image.blend(im, Image.new("RGBA", (W, H), C["red"]), .28 if int(t * 7) % 2 else .06); pega(im, amplia(esposas(), 2), 228, 118 - 150 * (1 - rebote(t - c, .4))); sella(im, "¡PILLADA!", t, c + .15, 250, 60, "red", -7, 16)
    else: x = 130 + 60 * sale(t - b - .2, .5); pega(im, reduce(pagare8(), 84, 46), x, 128)
    return im


son(ini(46), "papel"); son(ini(46) + 1.1, "sello", .9); son(cuando(46, "Y un pagaré") + .6, "sello", .8); son(cuando(46, "Si intentas") + .2, "papel"); son(cuando(46, "te pillan"), "sirena", .8); son(cuando(46, "te pillan") + .15, "cerrojo", 1.0)


def s_nocobro(t):
    b = cuando(47, "Los guardó") - .1
    if t < b: im = giro(t, "gold", "orange", 5); cara(im, CAS, 132, 74, t, None, "pillo", 0); k = rebote(t - ini(47) - .1, .4); pega(im, amplia(bombilla(True), 2), 256, 24 - 80 * (1 - k)); return im
    im = cielo_dia().copy(); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["tan"]); q = cl((t - b - .1) / .7); y = 0 + 78 * q * q; k = 1 - .7 * q; s = pagare8(); s = s.resize((max(8, int(s.width * k * .8)), max(6, int(s.height * k * .8))), Image.NEAREST); u = 4 * math.sin((t - b - .8) * 24) * (0 < t - b - .8 < .3); f = banquito8().resize((172, 160), Image.NEAREST); pega(im, f, 106, 22 + u) if q >= 1 else None
    if q < 1: pega(im, f, 106, 22); pega(im, s, 192 - s.width // 2, y - 20)
    return im


son(ini(47) + .1, "brillo"); son(cuando(47, "Los guardó"), "papel"); son(cuando(47, "Los guardó") + .75, "cerrojo", 1.0)


def s_llamo(t):
    b = cuando(48, "banquero") - .1; c = cuando(48, "y amigo") - .1; im = Image.new("RGBA", (W, H), C["ink"]); L = salon8(1).crop((0, 0, 188, H)).copy(); R = despacho8("banco").crop((100, 0, 288, H)).copy(); cara(L, CAS, 20, 74, t, None, "pillo", 1, b=.6 * abs(math.sin(t * 9)) if t < b else 0); pega(L, reduce(telefono06(), 42, 66), 136, 104); cara(R, "reynolds", 46, 74, t, None, "normal" if t < c else "pillo", -1, b=.6 * abs(math.sin(t * 8)) if t > c else 0); pega(R, reduce(telefono06(), 42, 66), 4, 104); im.paste(L, (0, 0)); im.paste(R, (196, 0)); d = lapiz(im); d.rectangle((188, 0, 195, H), fill=C["gold"], outline=C["ink"]); entra(im, placa("IRI REYNOLDS", "ink", "gold"), t, cuando(48, "Iri") - .1, 238, 14, 190); entra(im, placa("AMIGO DE LA CASA", "ink", "cream"), t, c, 224, 36, 160); return im


[son(ini(48) + x, "campana", .5) for x in (0, .22)]; son(cuando(48, "Iri"), "pop"); son(cuando(48, "y amigo"), "pop", .7)


def s_guarda(t):
    a, b, c = cuando(49, "lo metió") - .1, cuando(49, "y le pidió") - .1, cuando(49, "que se lo") - .1; im = despacho8("banco").copy(); cara(im, "reynolds", 6, 50, t, None, "susto" if t < a else "normal", 1); cara(im, CAS, 258, 50, t, None, "pillo", -1); mesa6(im, 150)
    if t < a: en_mesa(im, reduce(pagare8(), 168, 90), t, ini(49), 108, 86, 200, 0, -2); return im
    q = cl((t - a) / .7); s = sobre8(152, 92, q >= 1); 
    if q < 1: pega(im, s, 116, 100); p = reduce(pagare8(), 130, 70); pega(im, p.crop((0, 0, p.width, max(1, int(70 * (1 - q))))), 127, 48 + 70 * q)
    else: k = sale(t - c, .5) if t > c else 0; pega(im, s, 116 - 60 * k, 100); [destello(im, 192 - 60 * k, 146, t)] if t < b + .4 else None
    return im


son(ini(49), "papel"); son(cuando(49, "lo metió") + .1, "papel", 1.0); son(cuando(49, "lo metió") + .7, "sello", .9); son(cuando(49, "que se lo"), "papel", .7)


def s_lapiz(t):
    b = cuando(50, "¿Le importaría") - .1; im = escritorio().copy(); en_mesa(im, recibo8(0), t, ini(50), 26, 36, 0, 170, -3); q = t - b; pega(im, lapiz8(), 206 + 5 * math.sin(t * 5), 96); cara(im, CAS, 258, 70, t, 50 if t > b else None, "pillo", -1)
    if t > b: dice(im, 214, 14, ["¿ME LO PASA", "A TINTA?"] if t < cuando(50, "y firmarlo") - .1 else ["¿Y ME LO", "FIRMA?"], 90)
    return im


son(ini(50), "papel"); son(cuando(50, "a lápiz"), "pluma", .5); son(cuando(50, "¿Le importaría"), "pop"); son(cuando(50, "y firmarlo"), "pop")


def s_copio(t):
    a, b = cuando(51, "Lo copió") - .1, cuando(51, "y lo firmó") - .1; im = escritorio().copy(); k = cl((t - a) / (b - a)); f = cl((t - b) / .6); pega(im, recibo8(round(k, 2), round(f, 2)), 92, 40); x, y = (104 + 150 * ((k * 4) % 1), 62 + 14 * min(3, int(k * 4))) if f <= 0 else (190 + 92 * f, 146); pega(im, pluma_(), x, y - 56) if f < 1 else sella(im, "FIRMADO", t, b + .6, 282, 60, "navy", 8, 16); return im


son(cuando(51, "Lo copió"), "pluma", 1.1); son(cuando(51, "y lo firmó"), "pluma", 1.2); son(cuando(51, "y lo firmó") + .6, "sello", .8)


def s_entero(t):
    a, b, c, e = cuando(52, "El papel") - .1, cuando(52, "era falso") - .1, cuando(52, "Pero el") - .1, cuando(52, "era auténtico") - .1; im = giro(t, "wine", "dusk", 3)
    if t < a: s = amplia(sobre8(), 1); pega(im, s, 116, 50 + 3 * math.sin(t * 5)); entra(im, placa("EL TIMO ENTERO", "ink", "gold", t=16), t, ini(52) + .2, 76, 14, 0, -50); return im
    d = lapiz(im); pega(im, gira(pagare8().resize((168, 90), Image.NEAREST), 4), 8, 52); sella(im, "FALSO", t, b, 96, 146, "red", 8, 24)
    if t > c: k = sale(t - c, .3); pega(im, gira(recibo8(1, 1).resize((168, 110), Image.NEAREST), -4), 202 + 200 * (1 - k), 38)
    sella(im, "AUTÉNTICO", t, e, 290, 158, "green", -6, 16); return im


son(ini(52), "zas", .6); son(cuando(52, "El papel"), "papel"); son(cuando(52, "era falso"), "sello", 1.0); son(cuando(52, "Pero el"), "papel"); son(cuando(52, "era auténtico"), "sello", 1.2)


def s_deverdad(t): im = giro(t, "navy", "blue", 2); d = lapiz(im); r = 62 + 3 * math.sin(t * 4); d.ellipse((192 - r, 96 - r, 192 + r, 96 + r), fill=C["gold"]); cara(im, "reynolds", 132, 66, t, None, "firme", 0); entra(im, placa("100% BANQUERO", "ink", "gold", t=16), t, ini(53) + .3, 88, 10, 0, -50); return im


son(ini(53) + .3, "brillo")


def s_pedian(t):
    b = cuando(54, "Pedían") - .1; im = despacho8("banco").copy()
    if t < b: d = lapiz(im); mesa6(im, 170); pega(im, sobre8(), 117, 78); d = lapiz(im); [d.line(q, fill=C["ice"]) for q in ((118, 80, 160, 60), (118, 80, 100, 120), (118, 80, 96, 92), (150, 66, 104, 108), (134, 72, 110, 100))]; x = 262; y = 60 + 14 * math.sin(t * 2); d.line((x, 0, x, y), fill=C["grey"]); d.ellipse((x - 4, y, x + 4, y + 7), fill=C["ink"]); [d.line((x, y + 3, x + s * 8, y + 3 + e), fill=C["ink"]) for s in (-1, 1) for e in (-4, 0, 4)]; entra(im, placa("VISITAS: 0", "ink", "cream", t=16), t, ini(54) + .8, 8, 30, -170); return im
    pega(im, gira(recibo8(1, 1), 0), 94, 22); [cara(im, w, x, 100, t, None, "susto", m) for w, x, m in (("bq0", -8, 1), ("bq2", 90, 0), ("bq1", 184, 0), ("bq3", 276, -1))]; x = 192 + 70 * math.sin(t * 2.4); pega(im, lupa(22), x - 22, 74 + 6 * math.sin(t * 5)); return im


son(ini(54), "tic", .4); son(ini(54) + .8, "pop", .6); son(cuando(54, "Pedían"), "viva", .4); son(cuando(54, "Pedían") + .1, "papel")
P += [(46, 0, s_problema), (47, 0, s_nocobro), (48, 0, s_llamo), (49, 0, s_guarda), (50, 0, s_lapiz), (51, 0, s_copio), (52, 0, s_entero), (53, 0, s_deverdad), (54, 0, s_pedian)]


# ============ 7. LA PREGUNTA ============
def viene(im, sp, t, t0, A, B, d=.5, alto=30, vuelve=None):
    """Objeto que salta de A a B en t0 y, si vuelve, regresa."""
    q = cl((t - t0) / d); r_ = cl((t - vuelve) / d) if vuelve else 0; k = q - r_
    if t > t0: pega(im, sp, A[0] + (B[0] - A[0]) * k - sp.width // 2, A[1] + (B[1] - A[1]) * k - alto * math.sin(math.pi * k) - sp.height)


def s_poco(t):
    b, c, e = cuando(55, "y lo devolvía") - .1, cuando(55, "Cinco mil") - .1, cuando(55, "para poder") - .1; im = cielo_dia().copy(); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["mint"]); pega(im, banquito8().resize((129, 120), Image.NEAREST), 14, 54); cara(im, CAS, 246, 78, t, None, "normal" if t < c else "pillo", -1)
    if t < c: viene(im, saco8(), t, ini(55) + .5, (80, 168), (226, 176), .5, 60, b); (visto(im, 80, 36, 14, 6) if t > b + .6 else None); entra(im, placa("A TIEMPO", "ink", "gold"), t, b + .5, 104, 32, 0, -40) if t > b + .5 else None
    else: viene(im, saco8(), t, c, (80, 168), (170, 176), .4, 50); viene(im, amplia(saco8(), 2), t, e + .3, (80, 168), (186, 184), .5, 60); rotulin(im, 192, 12, 160, "PRÉSTAMO", "5.000 $" if t < e + .5 else "10.000 $")
    return im


son(ini(55) + .5, "caida", .5); son(cuando(55, "y lo devolvía") + .3, "moneda", .8); son(cuando(55, "y lo devolvía") + .6, "campana", .4); son(cuando(55, "Cinco mil"), "caida", .5); son(cuando(55, "para poder") + .7, "golpe", .7)


def s_cadena8(t):
    b = cuando(56, "A un banco") - .1; im = cielo("ocaso").copy(); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"]); d.line((0, 160, W, 160), fill=C["ink"])
    if t < b: k = 1 + sale(t - ini(56) - .2, .3) + 2 * sale(t - cuando(56, "veinte") + .1, .3); n = int(round(k)); f = amplia(saco8(), min(4, n)); pega(im, f, 192 - f.width // 2, 176 - f.height); rotulin(im, 192, 8, 164, "PRÉSTAMO", "10.000 $" if t < cuando(56, "veinte") - .1 else "20.000 $"); return im
    N = [("BANCO", "cream", "sand"), ("BANCO", "ice", "sky"), ("BANCO", "peach", "orange"), ("BANCO", "mint", "green")]
    for k, (r_, a, z) in enumerate(N): pega(im, banquito8(a, z), 4 + k * 97, 86)
    for k in range(3):
        q = ((t - b) * .9 - k * .28) % 1.25
        if q < 1: x0 = 46 + (k + 1) * 97; pega(im, saco8(), x0 - 97 * q - 19, 96 - 46 * math.sin(math.pi * q) - 30)
    pega(im, placa("PAGA AL DE ANTES", "ink", "gold"), 122, 14); [flecha(im, 330 - k * 97, 180, 266 - k * 97, 180, "gold", 4) for k in range(3)]; return im


son(ini(56) + .2, "golpe", .5); son(cuando(56, "veinte"), "golpe", .9); [son(cuando(56, "A un banco") + .2 + k * .36, "moneda", .6) for k in range(7)]


def s_propina(t):
    im = pared("pine", "green").copy(); mesa6(im, 158); d = lapiz(im); d.ellipse((112, 142, 272, 178), fill=C["grey"], outline=C["ink"]); d.ellipse((122, 145, 262, 170), fill=C["ice"]); n = min(16, int((t - ini(57)) / .1)); [pega(im, moneda(9, .7), 130 + (k * 41) % 104, 150 - (k // 6) * 11 - (k * 3) % 5) for k in range(n)]; vuelan(im, moneda(9), t, ini(57), (60, 20), (190, 140), 14, .11, 20, .4, 0); entra(im, placa("PROPINA", "ink", "gold", t=16), t, ini(57) + .1, 132, 30, 0, -60); return im


[son(ini(57) + .35 + k * .11, "moneda", .45) for k in range(14)]


@lru_cache(None)
def palma8():
    """Mano en alto, de jurar."""
    c = capa(52, 78); d = lapiz(c); d.polygon([(14, 56), (38, 56), (42, 77), (10, 77)], fill=C["navy"], outline=C["ink"]); d.rectangle((12, 52, 40, 58), fill=C["white"], outline=C["ink"]); [d.rounded_rectangle((12 + k * 7, 6 + abs(k - 1.4) * 3, 18 + k * 7, 36), 3, fill=C["skin"], outline=C["skin3"]) for k in range(4)]; d.rounded_rectangle((12, 26, 40, 53), 6, fill=C["skin"]); d.polygon([(40, 44), (50, 30), (46, 26), (36, 34)], fill=C["skin"], outline=C["skin3"]); d.line([(16, 40), (26, 44), (36, 40)], fill=C["skin3"]); return contorno(c)


def s_dudaba(t):
    a, b, c, e = cuando(58, "sacaba el recibo") - .1, cuando(58, "Y si seguía") - .1, cuando(58, "sacaba el secreto") - .1, cuando(58, "Con juramento") - .1; im = despacho8("banco").copy(); cara(im, "bq2", 18, 68, t, None, "firme" if t < a else "normal" if t < b else "firme" if t < c else "susto", 1); mesa6(im, 178)
    if t > e: d = lapiz(im); y = 118 - 6 * sale(t - e, .2); pega(im, palma8(), 128, y - 6); dice(im, 96, 16, ["LO JURO."], 14, t=16)
    cara(im, CAS, 246, 72, t, None, "normal" if t < c else "pillo", -1)
    if t < a: texto(im, 78, 40, "?", 24, "gold", centro=True)
    elif t < b: en_mesa(im, reduce(recibo8(1, 1), 118, 77), t, a, 134, 92, 160, 0, -4)
    elif t < c: texto(im, 78, 40, "??", 24, "gold", centro=True)
    elif t < e: dice(im, 168, 20, ["ES QUE...", "ES MI PADRE."], 110, col="wine")
    return im


son(ini(58) + .2, "pop", .6); son(cuando(58, "sacaba el recibo"), "papel"); son(cuando(58, "Y si seguía"), "pop", .8); son(cuando(58, "sacaba el secreto"), "pop", 1.0); son(cuando(58, "Con juramento"), "campana", .6)


def carta_yo(t, L, k):
    """Primera persona: la carta que no vas a mandar."""
    im = escritorio().copy(); d = lapiz(im); d.polygon([(82, 26), (300, 20), (310, H), (74, H)], fill=C["cream"], outline=C["ink"]); [d.line((98, y, 288, y - 1), fill=C["ice"]) for y in range(62, H, 18)]; n = int(k * sum(map(len, L))); g = (100, 44)
    for j, l in enumerate(L): f = l[:max(0, n)]; n -= len(l); texto(im, 100, 44 + j * 24, f, 16, "navy", None) if f else None; g = (100 + ancho(f, 16), 60 + j * 24) if f else g
    pega(im, pluma_(), g[0] + 2, g[1] - 60 + 2 * math.sin(t * 20) * (k < 1)); return im


def s_sitio(t):
    b, c, e = cuando(59, "Eres") - .1, cuando(59, "¿Qué haces") - .1, cuando(59, "Muy señor") - .1
    if t < b: im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 59, "pillo", 0); return im
    if t < c: im = despacho8("banco").copy(); d = lapiz(im); d.rounded_rectangle((122, 62, 262, H), 16, fill=C["wine"], outline=C["ink"]); [d.ellipse((x, y, x + 4, y + 4), fill=C["gold"]) for x in range(138, 256, 22) for y in (80, 104, 128)]; mesa6(im, 160); entra(im, placa("SEÑOR BANQUERO: TÚ", "ink", "gold", t=16), t, b + .1, 48, 20, 0, -50); return im
    return carta_yo(t, ("MUY SEÑOR", "MÍO:"), cl((t - e) / .9) if t > e else 0)


son(ini(59), "zas", .6); son(cuando(59, "Eres") + .1, "golpe", .7); son(cuando(59, "¿Qué haces"), "papel"); [son(cuando(59, "Muy señor") + x, "pluma", .9) for x in (0, .5)]


def s_hija(t): return carta_yo(t, ("MUY SEÑOR", "MÍO:", "¿TIENE USTED", "UNA HIJA POR", "AHÍ?"), .36 + .64 * cl((t - ini(60)) / (fin(60) - ini(60))))


[son(ini(60) + x, "pluma", .9) for x in (0, .6, 1.2)]


def s_callas(t):
    a, b, c = cuando(61, "Te callas") - .1, cuando(61, "Por educación") - .1, cuando(61, "Y porque") - .1
    if t < a: im = escritorio().copy(); q = cl((t - ini(61)) / .35); r_ = int(70 - 44 * q); d = lapiz(im); R = random.Random(4); P0 = [(192 + (r_ + R.randint(-8, 8)) * math.cos(j * .52), 110 + (r_ * .8 + R.randint(-8, 8)) * math.sin(j * .52)) for j in range(12)]; d.polygon(P0, fill=C["cream"], outline=C["ink"]); [d.line((P0[j], P0[(j + 5) % 12]), fill=C["sand"], width=2) for j in range(6)]; sella(im, "NO", t, ini(61) + .15, 280, 60, "red", 8, 24); return im
    im = despacho8("banco").copy(); cara(im, "bq3", 132, 60, t, None, "firme" if t < c else "pillo", 0); k = rebote(t - a, .35); pega(im, amplia(candado(), 2), 170, 128 - 150 * (1 - k)); mesa6(im, 184)
    if t > b: pega(im, placa("POR EDUCACIÓN", "ink", "cream", t=16), 88, 12)
    if t > c: [pega(im, moneda(8), 40 + (j * 53) % 304, (j * 47 + (t - c) * 210) % 250 - 24) for j in range(12) if not 120 < 40 + (j * 53) % 304 < 250]
    return im


son(ini(61), "papel", 1.2); son(ini(61) + .15, "sello", .8); son(cuando(61, "Te callas") + .15, "cerrojo", 1.2); son(cuando(61, "Por educación"), "pop", .5); [son(cuando(61, "Y porque") + .2 + k * .13, "moneda", .5) for k in range(9)]


def tapada(im, x, y, k, t):
    """Una pregunta gigante debajo de una sábana; k 0-1 la destapa."""
    d = lapiz(im); texto(im, x, y - 92, "¿?", 48, "gold", centro=True) if k > 0 else None; yy = y - 118 - 150 * k; o = 3 * math.sin(t * 2.4)
    P0 = [(x - 60, y), (x - 52, yy + 60), (x - 40, yy + 22), (x - 14, yy + 4), (x + 16, yy + 2), (x + 42, yy + 20), (x + 54, yy + 60), (x + 62, y)]
    if k < 1: P0 = [(a, b - (150 * k if b == y else 0)) for a, b in P0]; h = P0[0][1]; d.polygon(P0 + [(x + 62 - j * 20, h + (6 if j % 2 else 0) + o * (j % 2)) for j in range(7)], fill=C["white"], outline=C["ink"]); [d.line((x + a, yy + 30, x + a * 1.4, h - 4), fill=C["ice"], width=3) for a in (-26, -6, 18, 34)]


def s_unica(t):
    b, c = cuando(62, "era justo") - .1, cuando(62, "no podía") - .1; im = giro(t, "dusk", "ink", 2); tapada(im, 274, 176, 0, t); presentador(im, 40, 74, t, 62, "pillo", 1); d = lapiz(im)
    if t > b: k = sale(t - b, .3); y = 150 - 30 * k; d.line((206, y, 346, y), fill=C["red"], width=5); [(d.line((x, y - 8, x, 184), fill=C["gold"], width=4), d.ellipse((x - 5, y - 14, x + 5, y - 5), fill=C["gold"], outline=C["ink"])) for x in (206, 346)]
    sella(im, "MALA EDUCACIÓN", t, c, 276, 30, "red", 4, 8); return im


son(ini(62), "telon", .6); son(cuando(62, "era justo"), "pop"); son(cuando(62, "no podía") + .1, "sello", .8)
P += [(55, 0, s_poco), (56, 0, s_cadena8), (57, 0, s_propina), (58, 0, s_dudaba), (59, 0, s_sitio), (60, 0, s_hija), (61, 0, s_callas), (62, 0, s_unica)]


# ============ 8. LOS QUE NO PICARON ============
def s_bufete(t): im = despacho8("abogados").copy(); [cara(im, w, x, 66, t, 63 if k == 1 else None, "firme", 0) for k, (w, x) in enumerate((("socio8", 26), ("abog8", 236)))]; mesa6(im, 178); entra(im, placa("ABOGADOS", "ink", "gold", t=16), t, ini(63) + .1, 226, 10, 160); sella(im, "¿A NOSOTROS? NO", t, cuando(63, "aseguró") - .05, 192, 152, "green", 4, 16); return im


son(ini(63), "zas", .5); son(cuando(63, "aseguró"), "sello", .9)


def s_dospalabras(t):
    b = cuando(64, "un socio") - .1; c = ini(64) + (fin(64) - ini(64)) * .66; im = despacho8("abogados").copy(); d = lapiz(im); ab = cl((t - ini(64)) / .4) if t < b else 1 - cl((t - b) / .2); d.rectangle((158, 34, 226, 150), fill=C["gold"], outline=C["ink"]); w = int(68 * (1 - .75 * ab)); d.rectangle((158, 34, 158 + w, 150), fill=C["brown"], outline=C["ink"]); d.ellipse((150 + w, 92, 156 + w, 98), fill=C["gold"])
    if t < b: pisa(im, cassita("anda", int(t * 6) % 4), 196 + 24 * (t - ini(64)), 150)
    cara(im, "socio8", 8, 72, t, None, "normal" if t < c else "pillo", 1, b=.7 * abs(math.sin(t * 10)) if t > c else 0); cara(im, "abog8", 256, 74, t, None, "normal", -1); dice(im, 96, 20, ["MADAME", "HUMBERT."], 14, t=16) if t > c else None; return im


pasos(ini(64), cuando(64, "un socio"), .26); son(cuando(64, "un socio"), "golpe", .7); son(ini(64) + (fin(64) - ini(64)) * .66, "pop", 1.1)


def s_humbert(t):
    b, c = cuando(65, "La de la caja") - .1, cuando(65, "Episodio") - .1; im = giro(t, "wine", "ink", 3)
    if t < b: presentador(im, 132, 72, t, 65, "pillo", 0); return im
    cara(im, teresa, 20, 74, t, None, "pillo", 1); k = sale(t - b, .3); pega(im, gran_caja(2 if t > c + .6 else 0), 184 + 200 * (1 - k), 34); entra(im, placa("EPISODIO 6", "ink", "gold", t=16), t, c, 104, 8, 0, -50); return im


son(ini(65), "zas", .6); son(cuando(65, "La de la caja"), "zas", .6); son(cuando(65, "Episodio"), "pop"); son(cuando(65, "Episodio") + .6, "cerrojo", .9)


def bufete2(t, g1="normal", g2="pillo", b1=None, b2=None, dy=0, ang=0):
    im = despacho8("abogados").copy(); cara(im, "abog8", 14, 66, t, None, g2, 1, b=b2)
    if ang: s = gira(cassie(0, True, 0, "susto"), ang); pega(im, s, 236 + dy, 52 + dy)
    else: cara(im, CAS, 246, 66 + dy, t, None, g1, -1, b=b1)
    return im


def s_cuarentamil(t):
    b = cuando(66, "Qué suerte") - .1; im = bufete2(t, "firme" if t < b else "normal", "normal" if t < b else "pillo", .7 * abs(math.sin(t * 12)) if t < b else 0, .7 * abs(math.sin(t * 9)) if t > b + .1 else 0); mesa6(im, 176)
    if t < b: dice(im, 168, 12, ["40.000 $.", "PARA HOY."], 100, t=16) if t > ini(66) + .5 else None; pega(im, reloj(16, 2 + t * 2), 170, 100)
    else: dice(im, 104, 16, ["¡QUÉ SUERTE!"], 14, t=16)
    return im


son(ini(66) + .5, "pop"); [son(ini(66) + .7 + k * .25, "tic", .7) for k in range(9)]; son(cuando(66, "Qué suerte"), "pop", 1.1)


def s_estanoche(t):
    b = cuando(67, "Ya se los") - .1; im = bufete2(t, "normal" if t < b else "susto", "pillo", 0, .7 * abs(math.sin(t * 9))); mesa6(im, 176); s = maletin(); cae(im, s, t, ini(67) + .3, 170, 126, .4); L = ["ESTA NOCHE VEO", "A CARNEGIE."] if t < b else ["YA SE LOS PIDO", "YO."]; dice(im, 100, 14, L, 14)
    if t > b: sudor(im, 340, 96, t)
    return im


son(ini(67), "pop"); son(ini(67) + .55, "golpe", .8); son(cuando(67, "Ya se los"), "pop"); son(cuando(67, "Ya se los") + .4, "bip", .6)


def s_casicae(t):
    b = cuando(68, "No, por favor") - .1; c = cuando(68, "Que se") - .1; q = t - ini(68)
    if t < b: k = sale(q - .2, .5); im = bufete2(t, "susto", "pillo", None, None, 26 * k, 34 * k); mesa6(im, 176); pega(im, maletin(), 170, 126); return im
    im = giro(t, "red", "wine", 5); cara(im, CAS, 150, 62, t, 68, "susto", -1); dice(im, 34, 18, ["¡NO, POR FAVOR!"] if t < c else ["¡QUE SE ENFADA", "CONMIGO!"], 120); sudor(im, 270, 88, t); return im


son(ini(68) + .25, "caida", .9); son(ini(68) + .7, "golpe", .6); son(cuando(68, "No, por favor"), "zas", .7); son(cuando(68, "No, por favor") + .1, "pop"); son(cuando(68, "Que se"), "pop")


def s_versiones(t):
    b, c = cuando(69, "En una") - .1, cuando(69, "En esta") - .1; im = Image.new("RGBA", (W, H), C["ink"])
    if t < b: im = giro(t, "green", "pine", 3); cara(im, "abog8b" if int(t * 2.2) % 2 else "abog8", 132, 70, t, None, "normal", 0); entra(im, placa("¿EL MISMO?", "ink", "gold", t=16), t, ini(69) + .3, 112, 10, 0, -50); return im
    A = dentro8(t).crop((60, 0, 248, H)).copy(); cara(A, "abog8b", 34, 72, t, None, "susto", 0); B = despacho8("abogados").crop((0, 0, 188, H)).copy(); cara(B, "abog8", 34, 72, t, None, "pillo", 0); im.paste(A, (0, 0)); im.paste(B if t > c else B.point(lambda v: v // 3), (196, 0)); d = lapiz(im); d.rectangle((188, 0, 195, H), fill=C["gold"], outline=C["ink"]); sella(im, "SE LO CREE", t, b + .4, 94, 40, "red", 6, 16); sella(im, "NI UNA", t, c + .5, 290, 40, "green", -6, 16); return im


son(ini(69) + .3, "pop"); son(cuando(69, "En una") + .4, "sello", .8); son(cuando(69, "En esta") + .5, "sello", .9)


def s_nuncacreida(t):
    b = cuando(70, "Cuando resulta") - .1
    if t < b: im = giro(t, "slate", "coal", 2); en_mesa(im, prensa8(("NOSOTROS", "YA LO SABÍAMOS"), 190, 130), t, ini(70), 98, 26, 0, 170, 3); entra(im, etiqueta8("RECIÉN DESTAPADO"), t, ini(70) + 1.2, 190, 14, 160); return im
    im = giro(t, "navy", "ink", 3)
    for k, (w, x) in enumerate((("bq0", -30), ("bq2", 50), ("bq1", 132), ("newton8", 214), ("bq3", 294))): m = int(round(math.sin(t * 9 + k))); cara(im, w, x + 3 * m, 84 + 6 * (k % 2), t, None, "firme", m); 
    dice(im, 40, 18, ["YO, NUNCA."], 14); dice(im, 156, 34, ["NI YO."], 30) if t > b + .4 else None; dice(im, 258, 18, ["SE VEÍA VENIR."], 40) if t > b + .9 else None; return im


son(ini(70), "papel"); son(ini(70) + 1.2, "pop", .6); [son(cuando(70, "Cuando resulta") + x, "pop", .8) for x in (0, .4, .9)]
P += [(63, 0, s_bufete), (64, 0, s_dospalabras), (65, 0, s_humbert), (66, 0, s_cuarentamil), (67, 0, s_estanoche), (68, 0, s_casicae), (69, 0, s_versiones), (70, 0, s_nuncacreida)]


# ============ 9. UN BANCO PEQUEÑO ============
def s_oberlin(t):
    b = cuando(71, "y un banco") - .1; im = oberlin(t); pajaros(im, t); pisa(im, cliente(1, "anda", int(t * 5) % 4), 60 + 26 * (t - ini(71)), 190); pisa(im, damita("vieja8", "pie"), 330, 188); entra(im, placa("OBERLIN, OHIO", "ink", "gold", t=16), t, ini(71) + .1, 168, 10, 230) if t < b else rotulin(im, 192, 6, 170, "CAPITAL DEL BANCO", miles(6e4 * sale(t - b, .8)) + " $"); return im


son(ini(71), "campana", .5); son(ini(71) + .6, "gaviota", .25); [son(cuando(71, "y un banco") + k * .1, "tecla", .4) for k in range(7)]


@lru_cache(None)
def paraguas8():
    c = capa(150, 104); d = lapiz(c); d.line((74, 8, 74, 98), fill=C["brown"], width=4); d.pieslice((4, 6, 144, 104), 180, 360, fill=C["coal"], outline=C["ink"]); [d.line((74, 8, x, 55), fill=C["slate"]) for x in (28, 52, 97, 121)]; [d.pieslice((4 + k * 28, 48, 32 + k * 28, 64), 180, 360, fill=(0, 0, 0, 0)) for k in range(5)]; return contorno(c)


def s_beckwith(t):
    b, c = cuando(72, "Sesenta") - .1, cuando(72, "y fama") - .1; im = oberlin(t); im = im.resize((W * 2, H * 2), Image.NEAREST).crop((190, 60, 190 + W, 60 + H)); cara(im, "beckwith", 132, 74, t, None, "normal", 0); entra(im, placa("CHARLES BECKWITH", "ink", "gold", t=16), t, cuando(72, "Charles") - .1, 70, 8, 0, -50) if t < c else None; entra(im, placa("62 AÑOS", "ink", "cream", t=16), t, b, 262, 150, 130)
    if t > c: k = rebote(t - c, .4); pega(im, paraguas8(), 117, 14 - 120 * (1 - k)); cara(im, "beckwith", 132, 74, t, None, "normal", 0); sol = capa(40, 40); ds = lapiz(sol); ds.ellipse((6, 6, 33, 33), fill=C["gold"], outline=C["ink"]); pega(im, sol, 330, 8); entra(im, placa("POR SI ACASO", "ink", "cream"), t, c + .5, 14, 150, -140)
    return im


son(cuando(72, "Charles"), "pop"); son(cuando(72, "Sesenta"), "pop", .6); son(cuando(72, "y fama") + .1, "telon", .8)


def _trato(t, g="normal"):
    im = despacho8("oberlin").copy(); mesa6(im, 176); cara(im, "beckwith", 6, 66, t, None, g, 1); cara(im, CAS, 256, 66, t, None, "pillo", -1); mesa6(im, 186); return im


def s_ochenta(t):
    a, b, c, e = cuando(73, "y lo devolvió") - .1, cuando(73, "Pidió otro") - .1, cuando(73, "Y un día") - .1, cuando(73, "ochenta") - .1; im = _trato(t, "normal" if t < e else "susto"); f = b + 1.0
    if t < b: viene(im, saco8(), t, ini(73) + .2, (130, 196), (244, 196), .4, 40, a); visto(im, 192, 44, 14, 6) if t > a + .4 else None
    elif t < c: viene(im, amplia(saco8(), 2), t, b, (130, 200), (244, 200), .4, 40, f); visto(im, 192, 44, 14, 6) if t > f + .4 else None
    else: viene(im, amplia(saco8(), 3), t, e + .2, (120, 214), (232, 214), .6, 50); rotulin(im, 192, 12, 160, "AHORA PIDE", "80.000 $", "red") if t > e else None
    return im


son(ini(73) + .2, "caida", .4); son(cuando(73, "y lo devolvió") + .3, "campana", .5); son(cuando(73, "Pidió otro"), "caida", .5); son(cuando(73, "Pidió otro") + 1.3, "campana", .5); son(cuando(73, "ochenta"), "pop"); son(cuando(73, "ochenta") + .7, "golpe", 1.2)


def s_novolvieron(t):
    im = despacho8("oberlin").copy(); mesa6(im, 176); cara(im, "beckwith", 6, 66, t, None, "pena", 1); mesa6(im, 186); x = 420 - 330 * (t - ini(74)); y = 172 - 14 * abs(math.sin(t * 6)); d = lapiz(im); [d.arc((x - 13 + a, y - 13 + b, x + 13 - b, y + 13 - a), a * 30, a * 30 + 300, fill=C["tan"], width=2) for a, b in ((0, 0), (3, 1), (5, 6), (2, 8))]; return im


def s_masprestamo(t):
    im = giro(t, "slate", "ink", 1); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"]); d.ellipse((206, 158, 350, 200), fill=C["ink"], outline=C["choco"], width=3); cara(im, "beckwith", 30, 70, t, None, "pena" if t < cuando(75, "él le") else "firme", 1)
    for k in range(6):
        q = (t - ini(75) - .1 - k * .36) / .55
        if 0 < q < 1: s = amplia(saco8(), 1 + k // 3); pega(im, s, 128 + 150 * q - s.width // 2, 118 - 70 * math.sin(math.pi * q) + 60 * q * q - s.height // 2)
    d = lapiz(im); d.pieslice((206, 158, 350, 200), 0, 180, fill=C["brown"]); d.arc((206, 158, 350, 200), 0, 180, fill=C["choco"], width=3); return im


[son(ini(75) + .3 + k * .36, "caida", .45) for k in range(6)]


def s_diezmil(t):
    b, c = cuando(76, "diez mil") - .1, cuando(76, "por administrar") - .1; im = pared("green", "mint").copy(); [cara(im, w, x, 72, t, None, "normal" if t < b else "pillo", 0) for w, x in (("beckwith", 26), ("cajero8", 238))]
    if t > b: rotulin(im, 192, 10, 170, "A CADA UNO, AL AÑO", "10.000 $"); [texto(im, x, 60 - ((t * 30 + k * 17) % 34), "$", 16, "gold", centro=True) for k, x in enumerate((60, 86, 112, 272, 298, 324))]
    if t > c: entra(im, etiqueta8("NO EXISTE"), t, c + .4, 142, 128, 0, 60)
    return im


son(cuando(76, "diez mil"), "moneda", .9); son(cuando(76, "por administrar") + .4, "pop", .7)


def s_cuatroveces(t):
    b, c = cuando(77, "Cuatro veces") - .1, cuando(77, "Y otros") - .1
    if t < c:
        im = giro(t, "pine", "ink", 2); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["brown"]); pega(im, banquito8(), 24, 108); texto(im, 66, 92, "60.000 $", 8, "cream", centro=True); rotulin(im, 270, 8, 176, "LE HA PRESTADO", miles(6e4 + 18e4 * sale(t - ini(77), 1.0)) + " $", "red"); f = saco8()
        for k in range(4):
            a = b + .1 + k * .2
            if t > a: q = rebote(t - a, .3); pega(im, banquito8("peach", "red", None).resize((60, 34), Image.NEAREST), 240, 150 - k * 33 - 160 * (1 - q)); 
        if t > b + .9: texto(im, 338, 118, "X4", 24, "gold", centro=True)
        return im
    im = pared("pine", "green").copy(); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["brown"], outline=C["ink"]); f = amplia(figura("beckwith"), 2); x0 = 192 - f.width // 2; pega(im, f, x0, 190 - f.height); d = lapiz(im); q = sale(t - c - .2, .4); y = 190 - int(f.height * .5)
    for s_ in (-1, 1): x = 192 + 15 * s_; d.polygon([(x, y), (x + s_ * 22 * q, y + 1), (x + s_ * 26 * q, y + 24), (x + s_ * 4, y + 24)], fill=C["white"], outline=C["ink"])
    entra(im, placa("+ 100.000 $", "white", "red", t=16), t, cuando(77, "cien mil") - .1, 104, 14, 0, -50); [pega(im, moneda(5), x + s_ * 30 * cl((t - c - .4) * 2), 130 + 160 * cl(t - c - .4) ** 2) for x, s_ in ((146, -1), (228, 1))] if t > c + .4 else None; return im


[son(ini(77) + k * .1, "tecla", .5) for k in range(10)]; [son(cuando(77, "Cuatro veces") + .2 + k * .2, "golpe", .6) for k in range(4)]; son(cuando(77, "Y otros") + .2, "telon", .7); son(cuando(77, "cien mil"), "pop"); son(cuando(77, "Y otros") + .7, "moneda", .6)


def s_inspector8(t):
    b = cuando(78, "Vio que") - .1; c = cuando(78, "de puro") - .1; im = despacho8("oberlin").copy()
    if t < b: q = sale(t - ini(78), .3); cara(im, "inspe8", 132, 66, t, None, "firme", int(t * 2) % 3 - 1); pega(im, lupa(26), 190 + 120 * (1 - q), 116); entra(im, placa("INSPECTOR", "ink", "gold", t=16), t, ini(78) + .1, 118, 8, 0, -50); return im
    cara(im, "inspe8", 6, 62, t, None, "susto", 1); mesa6(im, 178); s = hoja8("PRÉSTAMO", ("MÁXIMO LEGAL", ("MUCHO MENOS", "green"), "", "ESTE:", ("240.000 $", "red")), 176, 112, "navy"); pega(im, gira(s, -3), 158, 36); sella(im, "ILEGAL", t, cuando(78, "ilegal") - .05, 262, 134, "red", 8, 24); return im


son(ini(78), "cerrojo", .6); pasos(ini(78), ini(78) + 1, .25); son(cuando(78, "Vio que"), "papel"); son(cuando(78, "ilegal"), "sello", 1.2)


def informe8(k):
    L = [("PELIGRO: NO", "green"), "", ("GARANTÍA:", "ink"), ("EXCELENTE", "green")]; return hoja8("INFORME", tuple(L[:k]), 170, 118, "navy")


def s_informe(t):
    b, c = cuando(79, "porque") - .1, cuando(79, "excelente") - .1; k = 1 if t < b else 3 if t < c else 4; im = despacho8("oberlin").copy(); cara(im, "inspe8", 6, 62, t, None, "pillo" if t > c else "normal", 1); mesa6(im, 178); pega(im, gira(informe8(k if t > cuando(79, "no había") - .1 else 0), -3), 160, 32); pega(im, pluma_(), 268 + 5 * math.sin(t * 14), 60) if t < c + .3 else [destello(im, x, y, t + x) for x, y in ((186, 100), (312, 96))]; return im


son(cuando(79, "no había"), "pluma"); son(cuando(79, "porque"), "pluma"); son(cuando(79, "excelente"), "brillo", .9)


def s_noapunto(t):
    b = cuando(80, "Ni que") - .1; im = giro(t, "slate", "ink", 1)
    if t < b: pega(im, gira(informe8(4), 3), 8, 40); k = sale(t - cuando(80, "un pagaré") + .1, .3); pega(im, gira(reduce(pagare8(), 168, 90), -5), 204 + 200 * (1 - k), 54); flecha(im, 150, 150, 236, 150, "gold", 5) if k > .9 else None; entra(im, placa("GARANTÍA", "ink", "gold", t=16), t, cuando(80, "un pagaré") + .3, 222, 16, 0, -50); return im
    c = cuando(80, "era una") - .1; k = sale(t - b, .3); panel(im, (24, 34, 164, 174), "ice", lambda m: pega(m, silueta(retrato("hierro8"), "slate", "ink"), 10, 14)); texto(im, 94, 16, "EL SR. CHADWICK", 8, "white", centro=True)
    if t > c: panel(im, (218, 34, 358, 174), "mag", lambda m: cara(m, CAS, 10, 22, t, None, "pillo", -1)); texto(im, 288, 16, "EL SR. CHADWICK", 8, "gold", centro=True)
    return im


son(ini(80), "papel"); son(cuando(80, "un pagaré"), "papel"); son(cuando(80, "un pagaré") + .3, "pop", .6); son(cuando(80, "Ni que"), "zas", .5); son(cuando(80, "era una"), "pop", 1.1)
P += [(71, 0, s_oberlin), (72, 0, s_beckwith), (73, 0, s_ochenta), (74, 0, s_novolvieron), (75, 0, s_masprestamo), (76, 0, s_diezmil), (77, 0, s_cuatroveces), (78, 0, s_inspector8), (79, 0, s_informe), (80, 0, s_noapunto)]


# ============ 10. EL ENVIADO ============
def s_prueba(t):
    b = cuando(81, "Quiso") - .1; im = despacho8("oberlin").copy(); cara(im, "beckwith", 132, 62, t, None, "normal" if t < b else "firme", 0); mesa6(im, 180); dice(im, 200, 18, ["QUIERO UNA", "PRUEBA."], 20, t=16) if t > b else None; return im


son(ini(81), "zas", .5); son(cuando(81, "Quiso"), "golpe", .8); son(cuando(81, "Quiso") + .05, "pop")


def s_enviado(t):
    a, b, c = cuando(82, "un abogado") - .1, cuando(82, "que decía") - .1, cuando(82, "Todo en orden") - .1; im = despacho8("oberlin").copy(); d = lapiz(im)
    if t < a: n = 1 if t < cuando(82, "dos días") else 2; pega(im, calendario("DÍA", str(n), 120, 24), 132, 58 - 3 * abs(math.sin(t * 8))); return im
    ab = cl((t - a) / .3); d.rectangle((250, 28, 326, 152), fill=C["ice"], outline=C["ink"]); w = int(76 * (1 - .8 * ab)); d.rectangle((250, 28, 250 + w, 152), fill=C["choco"], outline=C["ink"]); cara(im, "enviado8", 226, 70 + 60 * (1 - ab), t, None, "normal" if t < c else "pillo", -1); cara(im, "beckwith", 14, 70, t, None, "susto" if t < b else "normal" if t < c else "pillo", 1)
    if b < t < c: dice(im, 148, 16, ["VENGO DE PARTE", "DE CARNEGIE."], 110)
    sella(im, "TODO EN ORDEN", t, c, 192, 108, "green", 5, 24); return im


son(cuando(82, "dos días"), "papel"); son(cuando(82, "un abogado"), "cerrojo", .9); son(cuando(82, "que decía"), "pop"); son(cuando(82, "Todo en orden") + .05, "sello", 1.2)


def s_agencia(t):
    b = cuando(83, "ella había") - .1; im = teatro8().copy()
    if t < b: en_mesa(im, revista8(0), t, ini(83), 190, 14, 200, 0, 3); return im
    cara(im, CAS, 60, 74, t, None, "normal", 1); cara(im, "agente8t", 236, 70, t, None, "normal", -1); d = lapiz(im); d.rectangle((216, 178, W, H), fill=C["brown"], outline=C["ink"]); entra(im, placa("AGENCIA DE TEATRO", "ink", "gold", t=16), t, b + .3, 88, 8, 0, -50); return im


son(ini(83), "papel"); son(cuando(83, "ella había"), "telon", .7); son(cuando(83, "ella había") + .3, "pop", .6)


def s_actores(t):
    b, c = cuando(84, "de pariente") - .1, cuando(84, "No se lo") - .1; im = teatro8().crop((148, 0, W, H)).resize((W, H), Image.NEAREST).copy(); d = lapiz(im)
    for k, w in enumerate(("actor0", "actor1", "actor2")):
        a = ini(84) + .3 + k * .35; x = 18 + k * 114; y = 58 + 130 * (1 - sale(t - a, .3)) + (150 * sale(t - c - .3 - k * .1, .4) if t > c else 0); cara(im, w, x, y, t, None, "pillo" if t < c else "pena", 0)
        g = b + .1 + k * .2
        if t > g: q = rebote(t - g, .35); pega(im, barba8(), x, y - 160 * (1 - q))
    if t < c: entra(im, placa("SE BUSCA PARIENTE RICO", "ink", "gold"), t, b + .9, 112, 14, 0, -40)
    else: cara(im, CAS, 132, 62 + 120 * (1 - sale(t - c - .4, .35)), t, None, "firme", 0); sella(im, "NINGUNO", t, c + .5, 192, 46, "red", 6, 24)
    return im


[son(ini(84) + .3 + k * .35, "zas", .4) for k in range(3)]; [son(cuando(84, "de pariente") + .1 + k * .2, "pop", .8) for k in range(3)]; son(cuando(84, "No se lo") + .5, "sello", 1.0)


def s_casachad(t):
    b, c = cuando(85, "Lo suyo") - .1, cuando(85, "Solo") - .1
    if t < b: q = t - ini(85); im = euclid(t, "gris", 138); x = 40 + 150 * cl(q / (b - ini(85))); pisa(im, figura("beckwithb", "anda", int(t * 5) % 4), x, 192); entra(im, placa("NOVIEMBRE DE 1904", "ink", "cream"), t, ini(85) + .1, 232, 10, 170); return im
    im = muebles8(salon8(1).copy(), 1); im = im.point(lambda v: int(v * .8)); cara(im, "beckwith", 30, 70, t, None, "pena", 1, b=.6 * abs(math.sin(t * 8)) if t > c else 0); cara(im, CASD, 240, 70, t, None, "normal", -1); dice(im, 120, 22, ["SOLO LO DEL BANCO."], 14) if t > c + .2 else None; return im


pasos(ini(85), cuando(85, "Lo suyo") - .2, .34, .6)


@lru_cache(None)
def rodillas8():
    """Beckwith de rodillas."""
    f = figura("beckwith"); h = int(f.height * .6); c = capa(f.width + 14, h + 12); d = lapiz(c); x = 12; d.rectangle((x + 8, h - 6, x + 18, h + 6), fill=C["coal"], outline=C["ink"]); d.rectangle((x - 8, h + 2, x + 16, h + 9), fill=C["coal"], outline=C["ink"]); d.rectangle((x - 11, h, x - 6, h + 9), fill=C["ink"]); pega(c, f.crop((0, 0, f.width, h)), x, 0); return c


def s_rodillas(t):
    b, c = cuando(86, "Ella le") - .1, cuando(86, "Y él") - .1; im = muebles8(salon8(1).copy(), 1); s = rodillas8(); pisa(im, damita("cassie", "pie", 0, True), 236, 196)
    if t < c + .15: pega(im, s, 128, 198 - s.height)
    else: q = sale(t - c - .15, .4); f = gira(figura("beckwith"), 90 * q); pega(im, f, 130, 200 - f.height)
    im = im.point(lambda v: int(v * .72)); return luz(im, 192, 160, 190 - 80 * sale(t - c, 1.4), "ink", 60)


son(cuando(86, "Y él") + .3, "golpe", .7)
P += [(81, 0, s_prueba), (82, 0, s_enviado), (83, 0, s_agencia), (84, 0, s_actores), (85, 0, s_casachad), (86, 0, s_rodillas)]


# ============ 11. EL DESMENTIDO ============
def s_newton(t): im = giro(t, "wine", "ink", 3); cara(im, "newton8", 132, 72, t, None, "firme", 0); entra(im, placa("NEWTON", "ink", "gold", t=16), t, ini(87) + .5, 144, 34, 0, -60); pega(im, reloj(24, 3 + t * 3), 40, 84); return im


son(ini(87), "zas", .7); [son(ini(87) + .3 + k * .3, "tic", .8) for k in range(7)]


def s_debia(t):
    b = cuando(88, "y la llevó") - .1
    if t < b: im = giro(t, "wine", "ink", 3); cara(im, "newton8", 14, 72, t, None, "firme", 1); en_mesa(im, hoja8("FACTURA", (("SRA. CHADWICK", "ink"), "", ("190.000 $", "red"), "", ("POR FAVOR", "slate")), 170, 120), t, ini(88), 176, 30, 210, 0, 4); return im
    im = sala8().copy(); cara(im, "juez8", 132, 36, t, None, "firme", 0); estrado(im, 192, 150, 126); cara(im, "newton8", -4, 78, t, None, "firme", 1); cara(im, CAS, 272, 78, t, None, "normal", -1); pega(im, maza(int(26 * abs(math.sin((t - b) * 7))) if t < b + .9 else 0), 232, 92); return im


son(ini(88), "papel"); [son(cuando(88, "y la llevó") + .15 + k * .42, "maza", .9) for k in range(2)]


def s_noabrio(t):
    b = cuando(89, "el banco") - .1; im = oberlin(t, "nieve"); [pisa(im, damita(w, "pie", 0, z) if w in DAMAS else figura(w, izq=z), x, y) for w, x, y, z in (("vieja8", 96, 192, False), ("padre8", 126, 196, False), ("hermana8", 268, 194, True), ("abuelo", 300, 190, True), ("madre8", 66, 198, False))]
    pega(im, calendario("NOVIEMBRE", "28", 90, 24), 282, 8 - 90 * (1 - sale(t - ini(89) - .1, .3))) if t < b else None; sella(im, "CERRADO", t, b + .3, 192, 146, "red", 7, 16); return nieve(im, t, 60, 24, 5)


son(ini(89) + .1, "papel"); son(ini(89) + .5, "campana", .5); son(cuando(89, "el banco") + .35, "sello", 1.1)


def s_hicieron(t):
    a, b, c = cuando(90, "hicieron") - .1, cuando(90, "Carnegie contestó") - .1, cuando(90, "No conocía") - .1; im = pared("green", "pine").copy()
    if t < b: [cara(im, w, x, 82, t, None, "normal", 1 if x < 130 else -1, b=.5 * abs(math.sin(t * 10 + x))) for w, x in (("gacet8", -6), ("m81", 74), ("gacet9", 196), ("m80", 276))]; dice(im, 116, 20, ["¿ES SU HIJA?"], 60, t=16) if t > a + .2 else None; [pega(im, reduce(hoja8(None, ("", "", ""), 60, 46), 40, 32), x, 170 - 2 * abs(math.sin(t * 14 + x))) for x in (34, 116, 236, 314)]; return im
    cara(im, "carnegie", 132, 70, t, None, "normal" if t < c else "firme", 0, b=.7 * abs(math.sin(t * 9)) if t > c else 0); dice(im, 216, 26, ["NO LA", "CONOZCO."], 20, t=16) if t > c else None; f = 1 if int(t * 7) % 5 == 0 else 0
    return Image.blend(im, Image.new("RGBA", (W, H), C["white"]), .5) if f and t < c else im


son(cuando(90, "hicieron") + .2, "pop", 1.0); son(cuando(90, "Carnegie contestó"), "flash", .8); son(cuando(90, "Carnegie contestó") + .5, "flash", .6); son(cuando(90, "No conocía"), "pop", 1.1)


def s_absurdo(t): im = giro(t, "green", "pine", 2); cara(im, "carnegie", 26, 72, t, None, "firme", 1); pega(im, gira(reduce(pagare8(), 150, 80), -4), 200, 60); sella(im, "ABSURDO", t, cuando(91, "absurdo") - .05, 268, 104, "red", 9, 24); return im


son(cuando(91, "absurdo"), "sello", 1.0)


def s_tampoco(t): im = giro(t, "mag", "dusk", 3); cara(im, CAS, 40, 72, t, None, "normal", 1, b=.6 * abs(math.sin(t * 9))); dice(im, 164, 34, ["NI YO", "A ÉL."], 14, t=16) if t > ini(92) + .7 else None; cara(im, "gacet8", 250, 86, t, None, "susto" if t > ini(92) + 1 else "normal", -1); return im


son(ini(92) + .7, "pop", 1.0)


@lru_cache(None)
def corcho8():
    c = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(c); d.rectangle((10, 8, 373, 176), fill=C["tan"], outline=C["ink"]); r = random.Random(3); [d.point((r.randrange(12, 372), r.randrange(10, 174)), fill=C[r.choice(("brown", "sand"))]) for _ in range(900)]; return c


def s_cabos(t):
    b, c, e = cuando(93, "Pues no") - .1, cuando(93, "Porque") - .1, cuando(93, "Están") - .1
    if t < c: im = giro(t, "navy", "blue", 5); presentador(im, 132, 72, t, 93, "normal" if t < b else "pillo", 0); k = sale(t - ini(93), .3); entra(im, placa("FIN", "ink", "gold", t=16), t, ini(93) + .2, 262, 60, 120) if t < b else None; return im
    im = corcho8().copy(); A = ((30, 22, foto8("carnegie", 48, 48)), (174, 18, foto8(cassie, 48, 48)), (300, 26, foto8("reynolds", 48, 48)))
    for x, y, f in A: d = lapiz(im); d.rectangle((x - 3, y - 3, x + 51, y + 58), fill=C["white"], outline=C["ink"]); im.alpha_composite(f, (x, y))
    pega(im, gira(reduce(sobre8(), 64, 40), 5), 96, 88); k = cl((t - c) / 1.8); hilo(im, [(56, 24), (198, 20), (324, 28), (128, 106), (56, 24)], k, "red"); cara(im, "reynolds", 218, 78, t, None, "normal" if t < e else "pillo", -1)
    if t > e: dice(im, 24, 122, ["¡DISIMULAN", "LOS DOS!"], 150, t=16)
    return im


son(ini(93) + .2, "pop"); son(cuando(93, "Pues no"), "golpe", .7); son(cuando(93, "Porque"), "zas", .6); [son(cuando(93, "Porque") + .2 + k * .42, "cuerda", .5) for k in range(4)]; son(cuando(93, "Están"), "brillo"); son(cuando(93, "Están") + .1, "pop")


def s_logica(t):
    b = cuando(94, "Eso es") - .1; im = pizarra().copy(); cara(im, "reynolds", 262, 72, t, None, "pillo", -1); L = (("ÉL: NO", "white", ini(94)), ("+ ELLA: NO", "white", ini(94) + .7), ("= SÍ", "gold", b))
    for k, (s_, q, a) in enumerate(L): texto(im, 40, 40 + k * 32, s_, 16 if k < 2 else 24, q, None) if t > a else None
    d = lapiz(im); d.line((40, 98, 210, 98), fill=C["white"], width=2) if t > b - .2 else None; entra(im, fajo(5), t, b + .5, 150, 108, 0, 60); return im


[son(ini(94) + x, "tacha", .7) for x in (0, .7)]; son(cuando(94, "Eso es"), "tacha", 1.0); son(cuando(94, "Eso es") + .5, "moneda", .8)


def s_noeschiste(t):
    b = cuando(95, "Lo contó") - .1; im = giro(t, "slate", "ink", 1)
    if t < b: presentador(im, 132, 72, t, 95, "normal", 0); return im
    en_mesa(im, prensa8(("REYNOLDS:", "«ES UN TRUCO", "PARA GUARDAR", "EL SECRETO»"), 206, 170, foto=None), t, b, 88, 12, 0, 170, 2); return im


son(cuando(95, "Lo contó"), "papel", 1.0)
P += [(87, 0, s_newton), (88, 0, s_debia), (89, 0, s_noabrio), (90, 0, s_hicieron), (91, 0, s_absurdo), (92, 0, s_tampoco), (93, 0, s_cabos), (94, 0, s_logica), (95, 0, s_noeschiste)]


# ============ 12. SE ABRE EL SOBRE ============
def s_siete(t):
    a, b = cuando(96, "en la cama") - .1, cuando(96, "con siete") - .1
    if t < a: im = broadway(262).copy(); im = Image.alpha_composite(im, Image.new("RGBA", (W, H), C["navy"][:3] + (90,)) if isinstance(C["navy"], tuple) else capa()); entra(im, placa("NUEVA YORK", "ink", "gold", t=16), t, cuando(96, "Nueva York") - .1, 8, 40, -190); return im
    im = alcoba8().copy(); n = 0
    for k, (x, y) in enumerate(((-30, 34), (54, 22), (212, 22), (292, 34), (-14, 86), (276, 86))):
        g = b + .05 + k * .13; n += t > g
        if k < 4 and t > g: cara(im, f"ag{k}", x, y + 70 * (1 - sale(t - g, .2)), t, None, "firme", 1 if x < 130 else -1)
    cara(im, CASD, 132, 42, t, None, "normal" if t < b + .6 else "firme", 0); colcha8(im)
    for k, (x, y) in enumerate(((-14, 86), (276, 86)), 4):
        g = b + .05 + k * .13
        if t > g: cara(im, f"ag{k}", x, y + 70 * (1 - sale(t - g, .2)), t, None, "firme", 1 if x < 130 else -1)
    g = b + .05 + 6 * .13; n += t > g
    if t > g: s = capa(120, 140); s = tinte(retrato("ag6"), "ink", .55); im.alpha_composite(s.crop((0, 0, 120, 60)), (132, 160)) if sale(t - g, .2) > .5 else None
    if n: pega(im, placa(f"AGENTES: {n}", "ink", "cream", t=16), 122, 6)
    return im


son(ini(96), "galope", .4); son(cuando(96, "en la cama"), "cerrojo", .8); [son(cuando(96, "con siete") + k * .13, "pop", .7) for k in range(7)]


def oficina8(t, abre, g="normal", n=None, gA="normal"):
    im = despacho8("agentes").copy(); pega(im, gran_caja(abre), 196, 6); d = lapiz(im); d.rectangle((0, 158, W, H), fill=C["coal"]); d.line((0, 158, W, 158), fill=C["ink"]); cara(im, CAS, 20, 72, t, n, g, 1); cara(im, "ag0", 124, 84, t, None, gA, -1); return im


def s_consejo(t):
    b = cuando(97, "Y les dio") - .1; im = oficina8(t, 2, "normal" if t < b else "pillo"); q = (t - cuando(97, "caja fuerte")) / 1.2; d = lapiz(im); flecha(im, 330, 184, 300, 158, "gold", 5) if 0 < q < 1.6 and int(t * 5) % 2 else None; return im


son(ini(97), "zas", .5); son(cuando(97, "caja fuerte"), "pop", .7)


def s_nodeberian(t): q = (t - ini(98)) / (fin(98) - ini(98)); return oficina8(t, 2 if q < .72 else 1 if q < .92 else 0, "pillo", 98, "normal" if q < .5 else "susto")


son(ini(98) + (fin(98) - ini(98)) * .72, "engranaje", .6); son(ini(98) + (fin(98) - ini(98)) * .92, "cerrojo", 1.2)


def s_paquetes(t):
    a, b = cuando(99, "El pagaré") - .1, cuando(99, "falso") - .1; im = giro(t, "wine", "dusk", 2); k = sale(t - a, .4) if t > a else 0; o = ini(99) + .9
    if t < o: pega(im, sobre8(170, 104, True), 107, 74 + (3 * math.sin(t * 40) if t > o - .4 else 0)); return im
    pega(im, sobre8(170, 104, False), 107, 74 + 60 * k)
    if t > a: s = pagare8(); y = 80 - 58 * k; h = int(s.height * min(1, .4 + .6 * k)); pega(im, s.crop((0, 0, s.width, h)), 87, y); d = lapiz(im)
    sella(im, "FALSO", t, b, 192, 82, "red", 8, 24); return im


son(ini(99) + .5, "papel"); son(ini(99) + .9, "tacha", .8); son(cuando(99, "El pagaré"), "papel"); son(cuando(99, "falso"), "sello", 1.3)


def s_bonos(t):
    a, b = cuando(100, "había bonos") - .1, cuando(100, "De una") - .1; im = giro(t, "navy", "ink", 2); pega(im, sobre8(170, 104, t > a, "BONOS DEL ACERO") if t < a else sobre8(170, 104, False, "BONOS DEL ACERO"), 14, 66); k = sale(t - a, .35)
    if t > a:
        s = bono8("telefonos").resize((208, 124), Image.NEAREST); x = 164 + 120 * (1 - k)
        if t < b: c = s.crop((0, 0, 208, 124)).copy(); d = lapiz(c); d.rectangle((10, 8, 197, 34), fill=C["orange"]); d.rectangle((14, 38, 194, 118), fill=C["cream"]); texto(c, 104, 14, "BONOS", 16, "white", centro=True); visto(c, 104, 76, 26, 9); s = c
        pega(im, gira(s, -4), x, 34)
    return im


son(ini(100), "papel"); son(cuando(100, "había bonos"), "campana", .6); son(cuando(100, "De una"), "pito", .4); son(cuando(100, "De una") + .1, "campana", .8)


def s_pescado(t):
    b = cuando(101, "Pescado") - .1; im = giro(t, "blue", "sky", 3); [en_mesa(im, bono8("pez"), t, ini(101) + .1 + k * .2, 4 + (k % 3) * 114, 14 + (k // 3) * 86, 0, 160, (k * 5) % 9 - 4) for k in range(6)]
    if t > b: q = t - b; s = amplia(pez("sky", "ice", bigote=False), 3); y = 40 + 10 * math.sin(q * 9); pega(im, gira(s, 12 * math.sin(q * 14)), 192 - s.width // 2, y)
    return im


[son(ini(101) + .1 + k * .2, "papel", .7) for k in range(6)]; son(cuando(101, "Pescado"), "chapuzon", 1.0)


def s_estacion(t):
    b = cuando(102, "¿Dónde") - .1; im = anden(t, 420 - 330 * sale(t - ini(102), 1.6), 0, 5, 3, True); im.alpha_composite(_marquesina()); G = ("hermana8", "ag4", "m81", "vecina", "bq2", "padre8", "madre8", "ag1", "m82", "esposa8", "gacet8")
    for k, w in enumerate(G): x = -40 + k * 40; y = 132 + 12 * (k % 2) - 4 * abs(math.sin(t * 8 + k)); s = tinte(RET(w)(0, True, 0, "normal"), "ink", .62); im.alpha_composite(s.crop((0, 0, 120, max(1, int(H - y)))), (int(x), int(y))) if x >= 0 else pega(im, s, x, y)
    entra(im, placa("10.000 PERSONAS", "ink", "cream", t=16), t, cuando(102, "diez mil") - .1, 78, 8, 0, -50) if t < b else dice(im, 60, 26, ["¿DÓNDE ESTÁ", "EL DINERO?"], 40, t=16); return im


son(ini(102), "tren", .8); son(ini(102) + 1.4, "silbato", .5); son(cuando(102, "diez mil"), "viva", .7); son(cuando(102, "¿Dónde"), "viva", 1.0)


def s_puesto(t):
    b = cuando(103, "Y un tónico") - .1; im = _gris().copy(); nieve(im, t, 40); d = lapiz(im); [d.rectangle((x, 30, x + 5, 150), fill=C["brown"], outline=C["ink"]) for x in (30, 348)]; [d.polygon([(20 + k * 43, 24), (63 + k * 43, 24), (63 + k * 43, 48), (41 + k * 43, 58), (20 + k * 43, 48)], fill=C["red" if k % 2 else "cream"], outline=C["ink"]) for k in range(8)]; cara(im, "gacet8", 132, 60, t, None, "pillo", 0, b=.8 * abs(math.sin(t * 10))); mesa6(im, 150)
    if t < b: [pega(im, billete8(), 38 + (k % 2) * 6, 132 - k * 9) for k in range(6) if t > ini(103) + .2 + k * .1]; [pega(im, billete8(), 262 + (k % 2) * 6, 132 - k * 9) for k in range(6) if t > ini(103) + .5 + k * .1]; entra(im, placa("5 CENTAVOS", "white", "red", t=16), t, cuando(103, "a cinco") - .1, 114, 158, 0, 50)
    else: [cae(im, frasco8(), t, b + k * .12, x, 74, .3) for k, x in enumerate((36, 84, 258, 306))]; pega(im, placa("PARA LOS NERVIOS", "ink", "gold", t=16), 72, 160)
    return im


son(ini(103), "viva", .4); [son(ini(103) + .2 + k * .13, "papel", .5) for k in range(7)]; son(cuando(103, "a cinco"), "moneda"); [son(cuando(103, "Y un tónico") + .15 + k * .12, "golpe", .4) for k in range(4)]


def s_visitas(t):
    b = cuando(104, "Cincuenta") - .1; im = euclid(t, "gris", 138); X = 192
    for k in range(9): x = 40 + ((k * 34 + (t - ini(104)) * 26) % 306) - 30; y = 194 + (k % 2) * 6; pisa(im, cliente(k % 6, "anda", int(t * 5 + k) % 4), x, y) if x < 190 else None
    d = lapiz(im); d.rectangle((262, 116, 336, 190), fill=C["red"], outline=C["ink"]); d.polygon([(256, 117), (299, 98), (342, 117)], fill=C["cream"], outline=C["ink"]); d.rectangle((274, 126, 324, 158), fill=C["ink"]); pega(im, reduce(retrato("ag2"), 44, 50).crop((0, 0, 44, 38)), 277, 121); texto(im, 299, 168, "ENTRADA", 8, "white", centro=True); entra(im, placa("VEA LA CASA", "ink", "gold", t=16), t, ini(104) + .1, 190 - 66, 10, 0, -50) if t < b else entra(im, placa("50 CENTAVOS", "white", "red", t=16), t, b, 122, 10, 0, -50); return im


pasos(ini(104), fin(104), .3, .4); son(cuando(104, "Cincuenta"), "moneda"); son(cuando(104, "Cincuenta") + .3, "campana", .5)


def espiral(im, x, y, r, t):
    d = lapiz(im); [d.line([(x + a * r / 40 * math.cos(a * .5 + g + t * 4), y + a * r / 40 * math.sin(a * .5 + g + t * 4)) for a in range(0, 41, 2)], fill=C[q], width=4) for g, q in ((0, "mag"), (math.pi, "white"))]


def s_hipnosis(t):
    b, c = cuando(105, "Un libro") - .1, cuando(105, "De hipnosis") - .1
    if t < b: im = giro(t, "dusk", "ink", 1); espiral(im, 306, 92, 58, t); en_mesa(im, prensa8(("¡LOS", "HIPNOTIZA!"), 196, 150, foto="cassie"), t, ini(105), 20, 22, -220, 0, -3); return im
    im = escritorio().copy(); s = libro("1905", "green", 120, 150) if t < b + .9 else None
    if s: pega(im, s, 132, 30); return im
    d = lapiz(im); d.polygon([(40, 34), (190, 28), (190, 176), (34, 184)], fill=C["cream"], outline=C["ink"]); d.polygon([(194, 28), (344, 34), (350, 184), (194, 176)], fill=C["cream"], outline=C["ink"]); [(d.line((56, y, 176, y), fill=C["grey"])) for y in range(50, 172, 10)]; texto(im, 270, 58, "¿HIPNOSIS?", 8, "ink", None, True); texto(im, 270, 86, "NADA.", 24, "red", None, True) if t > c else None; [d.line((210, y, 332, y), fill=C["grey"]) for y in range(124, 172, 10)]; return im


son(ini(105), "papel"); son(ini(105) + .5, "brillo", .5); son(cuando(105, "Un libro"), "golpe", .7); son(cuando(105, "Un libro") + .9, "papel"); son(cuando(105, "De hipnosis"), "tacha", .9)


def s_sangre(t): im = degradado([(0, "navy"), (110, "blue"), (200, "sky")]).copy(); s = amplia(cassie(0, False, 0, "firme"), 2); pega(im, s, 52, 6); return nieve(im, t, 60, 20, 9)


son(ini(106), "apaga", .8)
P += [(96, 0, s_siete), (97, 0, s_consejo), (98, 0, s_nodeberian), (99, 0, s_paquetes), (100, 0, s_bonos), (101, 0, s_pescado), (102, 0, s_estacion), (103, 0, s_puesto), (104, 0, s_visitas), (105, 0, s_hipnosis), (106, 0, s_sangre)]


# ============ 13. LO QUE NO TIENE GRACIA ============
def frio(im, k=.82): return im.point(lambda v: int(v * k))


def s_celda8(t):
    b = cuando(107, "Se miraron") - .1; c = cuando(107, "y se dieron") - .1
    if t < b: im = pasillo8().copy(); q = t - ini(107); x = 30 + 96 * cl(q / 1.8); k = int(t * 5) % 4; pisa(im, damita("cassie", "pie", 0, True), 268, 184); reja8(im); pisa(im, figura("beckwithb", "anda" if q < 1.8 else "pie", k), x + 36, 190); pisa(im, damita("esposa8", "anda" if q < 1.8 else "pie", k), x, 190); return frio(im)
    if t < c: im = pasillo8().copy(); z = capa(); cara(z, CASD, 224, 62, t, None, "normal", -1); reja8(z); im.alpha_composite(z.crop((196, 14, 373, 169)), (196, 14)); cara(im, "esposa8", -34, 84, t, None, "pena", 1); cara(im, "beckwith", 52, 70, t, None, "pena", 1); return frio(im)
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); [d.rectangle((x, 0, x + 9, H), fill=C["slate"], outline=C["coal"]) for x in range(16, W, 58)]; u = 2 * math.sin((t - c) * 5) * (t - c < 1.2); manos8(im, 192, 108 + u); return frio(im, .9)


def manos8(im, x, y):
    """Dos manos que se saludan entre los barrotes."""
    d = lapiz(im); d.polygon([(x - 200, y - 6), (x - 70, y - 22), (x - 62, y + 24), (x - 200, y + 50)], fill=C["brown"], outline=C["ink"]); d.polygon([(x + 200, y - 6), (x + 66, y - 20), (x + 60, y + 22), (x + 200, y + 50)], fill=C["dusk"], outline=C["ink"]); d.rectangle((x - 74, y - 24, x - 58, y + 26), fill=C["white"], outline=C["ink"]); d.rectangle((x + 54, y - 22, x + 68, y + 24), fill=C["white"], outline=C["ink"])
    d.rounded_rectangle((x - 60, y - 20, x + 26, y + 18), 12, fill=C["skin"], outline=C["ink"], width=2); d.rounded_rectangle((x - 24, y - 14, x + 56, y + 16), 12, fill=C["skin2"], outline=C["ink"], width=2); [d.rounded_rectangle((x - 30, y - 12 + k * 7, x + 6, y - 5 + k * 7), 3, fill=C["skin2"], outline=C["ink"]) for k in range(4)]; d.rounded_rectangle((x - 18, y - 24, x + 22, y - 12), 5, fill=C["skin"], outline=C["ink"], width=2)


pasos(ini(107), ini(107) + 1.8, .4, .5)


def s_arruinado(t):
    im = pasillo8().crop((196, 14, 372, 168)).resize((W, H), Image.NEAREST).copy(); n = 108 if t < ini(109) - .05 else 109; k = .04 * (t - ini(108)); s = amplia(retrato("beckwith", q5(boca(n, t)), parpadeo(t, .7), 0, "pena"), 2); pega(im, s, 72, 6); d = lapiz(im); [(d.line((x, 0, x, H), fill=C["grey"], width=7), d.line((x + 4, 0, x + 4, H), fill=C["ink"], width=2)) for x in (28, 104, 280, 356)]; return frio(im)


def s_murio(t):
    b = cuando(110, "El cajero") - .1
    if t < b: im = oberlin(t, "nieve"); im = frio(im, .7); pega(im, lapida7(("C. BECKWITH", "1905")), 136, 88); return nieve(im, t, 60, 20, 5)
    im = pasillo8().copy(); z = capa(); cara(z, "cajero8", 224, 64, t, None, "pena", 0); reja8(z); im.alpha_composite(z.crop((196, 14, 373, 169)), (196, 14)); return frio(im)


son(ini(110) + .1, "campana", .5); son(cuando(110, "El cajero") + .1, "cerrojo", .7)


def s_sesentaysiete(t):
    b, c = cuando(111, "sesenta") - .1, cuando(111, "Entre ellos") - .1; im = frio(oberlin_("nieve"), .55).copy()
    if t < c:
        nieve(im, t, 40, 18, 5); d = lapiz(im); d.rectangle((52, 66, 332, 142), fill=C["mint"], outline=C["ink"], width=2); d.rectangle((60, 74, 324, 134), outline=C["green"], width=3); d.ellipse((158, 76, 226, 132), fill=C["cream"], outline=C["green"], width=3); texto(im, 193, 97, "1 $", 16, "green", None, True); k = .33 * sale(t - b, .8)
        if t > b: x = 332 - 280 * k; d.rectangle((x, 60, 340, 148), fill=C["slate"]); [d.polygon([(x, y), (x + (6 if j % 2 else -5), y + 6), (x, y + 12)], fill=C["slate"]) for j, y in enumerate(range(60, 144, 12))]; texto(im, 290, 96, "-33 ¢", 16, "red", centro=True) if t > b + .6 else None
        rotulin(im, 192, 14, 150, "DE CADA DÓLAR", f"{int(100 - 33 * sale(t - b, .8))} CENTAVOS", t=8); return im
    cara(im, "estud8", 80, 74, t, None, "pena", 0); cara(im, "estuda8", 190, 78, t, None, "pena", 0); pega(im, reduce(libreta8(), 60, 42), 162, 158); return nieve(im, t, 40, 18, 5)


son(cuando(111, "sesenta"), "papel", .7)


def s_ancianos(t): im = frio(oberlin_("nieve"), .55).copy(); cara(im, "vieja8", 70, 74, t, None, "pena", 1); cara(im, "abuelo", 190, 76, t, None, "pena", -1); pega(im, gira(reduce(libreta8("0,00"), 66, 46), -4), 160, 154); return nieve(im, t, 40, 18, 5)


def s_lopuso(t):
    b, c = cuando(113, "Andrew") - .1, cuando(113, "Unos quince") - .1; im = frio(oberlin_("nieve"), .65).copy(); nieve(im, t, 40, 18, 5); d = lapiz(im)
    k = sale(t - b, .5) if t > b else 0; x0, x1 = 40, 344; d.rectangle((x0, 156, x1, 176), fill=C["ink"], outline=C["cream"], width=2); xm = x0 + int((x1 - x0) * .67); d.rectangle((x0 + 3, 159, xm, 173), fill=C["green"]); d.rectangle((xm, 159, xm + (x1 - 3 - xm) * k, 173), fill=C["gold"]) if k > 0 else None; texto(im, x0 + 8, 163, "67", 8, "white"); texto(im, xm + 34, 163, "+33", 8, "ink", None) if k > .9 else None
    if t < b: cara(im, "vieja8", 70, 20, t, None, "pena", 1); cara(im, "abuelo", 190, 22, t, None, "pena", -1); d = lapiz(im); d.rectangle((0, 154, W, 178), fill=C["slate"]); d.rectangle((x0, 156, x1, 176), fill=C["ink"], outline=C["cream"], width=2); d.rectangle((x0 + 3, 159, xm, 173), fill=C["green"]); texto(im, x0 + 8, 163, "67", 8, "white"); return im
    cara(im, "carnegie", 132, 16 + 60 * (1 - sale(t - b, .4)), t, None, "normal", 0); d = lapiz(im); d.rectangle((0, 154, W, 178), fill=C["slate"]); d.rectangle((x0, 156, x1, 176), fill=C["ink"], outline=C["cream"], width=2); d.rectangle((x0 + 3, 159, xm, 173), fill=C["green"]); d.rectangle((xm, 159, xm + (x1 - 3 - xm) * k, 173), fill=C["gold"]); texto(im, x0 + 8, 163, "67", 8, "white"); texto(im, xm + 34, 163, "+33", 8, "ink", None) if k > .9 else None
    entra(im, placa("15.000 $", "ink", "gold", t=16), t, c, 248, 60, 140); return im


son(cuando(113, "Andrew"), "campana", .4); son(cuando(113, "Unos quince"), "moneda", .5)


def s_biblio(t): return biblioteca8(t, int((t - ini(114)) / .33))


[son(ini(114) + .33 * (k + 1), "bip", .22) for k in range(6)]
P += [(107, 0, s_celda8), (108, 0, s_arruinado), (110, 0, s_murio), (111, 0, s_sesentaysiete), (112, 0, s_ancianos), (113, 0, s_lopuso), (114, 0, s_biblio)]


# ============ 14. EL TESTIGO ============
def s_juicio(t):
    a, b, c = cuando(115, "Carnegie se") - .1, cuando(115, "y la mira") - .1, cuando(115, "Es la primera") - .1; im = sala8().copy()
    if t < a: cara(im, "juez8", 132, 36, t, None, "firme", 0); estrado(im, 192, 200, 126); pega(im, maza(int(26 * abs(math.sin((t - cuando(115, "El juicio")) * 7))) if cuando(115, "El juicio") < t < cuando(115, "El juicio") + .5 else 0), 262, 96); entra(im, placa("MARZO DE 1905", "ink", "cream", t=16), t, ini(115) + .1, 164, 34, 230); return im
    cara(im, "carnegie", 18, 72 + 40 * (1 - sale(t - a, .3)), t, None, "normal", 1 if t > b else 0); cara(im, CAS, 246, 72, t, None, "normal", 1); d = lapiz(im); [d.rectangle((x, 176, x + 150, H), fill=C["brown"], outline=C["ink"]) for x in (0, 234)]
    if t > b: k = sale(t - b, .5); [d.rectangle((126 + j * 12, 126, 132 + j * 12, 128), fill=C["gold"]) for j in range(int(11 * k))]
    entra(im, placa("PRIMERA VEZ", "ink", "gold", t=16), t, c, 106, 78, 0, -90); return im


son(cuando(115, "El juicio"), "maza", 1.0); son(cuando(115, "Carnegie se"), "golpe", .5); son(cuando(115, "y la mira"), "brillo", .5); son(cuando(115, "Es la primera"), "pop")


def s_aloido(t):
    b = cuando(116, "No gira") - .1; im = sala8().copy(); k = sale(t - ini(116) + .1, .3); cara(im, "defensa8", 86 - 40 * (1 - k), 82, t, None, "normal", 1, b=.5 * abs(math.sin(t * 10)) if t < b else 0); cara(im, CAS, 176, 70, t, None, "normal", 0 if t < b else 1); dice(im, 20, 30, ["ESTÁ AHÍ DETRÁS."], 90) if t < b else None; return im if t < b else luz(im, 236, 122, 170 - 40 * sale(t - b, .8), "ink", 60)


son(ini(116), "pop", .4)


def ja(im, x, y, t, n=4):
    [texto(im, x + (k % 2) * 40 - 6 * math.sin(t * 8 + k), y + k * 20 - ((t * 24) % 20), "JA", 16, "gold", centro=True) for k in range(n)]


def s_faltas(t):
    b, c = cuando(117, "Se rio") - .1, cuando(117, "Estaban") - .1; im = pared("pine", "green").copy()
    if t < b: cara(im, "carnegie", 14, 66, t, None, "normal" if t < b - .5 else "susto", 1); mesa6(im, 182); [en_mesa(im, reduce(pagare8(), 170, 90), t, ini(117) + .3 + k * .3, 168 + k * 14, 62 - k * 18, 220, 0, 4 - k * 4) for k in range(3)]; return im
    if t < c: v = abs(math.sin(t * 13)); cara(im, "carnegie", 132, 62 + 5 * v, t, None, "pillo", 0, ojos=True, b=.6 + .4 * v); ja(im, 50, 60, t); ja(im, 300, 60, t + .3); return im
    k = sale(t - c, .3); pega(im, pagare8("5.000.000 $", 1.0, 270, 138, True), 57, 20 + 160 * (1 - k)); return im


[son(ini(117) + .3 + k * .3, "papel", .7) for k in range(3)]; son(cuando(117, "Se rio"), "viva", .3); [son(cuando(117, "Se rio") + k * .24, "pop", .5) for k in range(5)]; son(cuando(117, "Estaban"), "papel"); son(cuando(117, "Estaban") + .3, "tacha")


def s_halague(t): im = pared("pine", "green").copy(); cara(im, "carnegie", 30, 64, t, 118, "pillo", 1); pega(im, gira(pagare8("5.000.000 $", 1.0, 210, 112, True), -4), 158, 44); return im


def s_nodeclara(t):
    b = cuando(119, "A ella") - .1; im = sala8().copy()
    if t < b:
        q = sale(t - ini(119) - .5, .6); cara(im, "carnegieb", 132 + 290 * q, 14, t, None, "normal", 0 if q < .02 else 1)
        d = lapiz(im); d.rectangle((120, 106, 264, H), fill=C["brown"], outline=C["ink"]); d.rectangle((114, 100, 270, 110), fill=C["tan"], outline=C["ink"]); pega(im, placa("TESTIGO", "ink", "gold", t=16), 134, 134); return im
    im = giro(t, "navy", "ink", 2); [en_mesa(im, cheque8("SIN FONDOS", 206, 80, "BANCO DE OBERLIN", "wine"), t, b + .1 + k * .2, 46 + k * 40, 22 + k * 40, 0, 170, 4 - k * 4) for k in range(3)]; return im


pasos(ini(119) + .3, ini(119) + 1.2, .22, .6); [son(cuando(119, "A ella") + .1 + k * .2, "papel", .8) for k in range(3)]


def s_molestias(t):
    b = cuando(120, "Le dieron") - .1; im = pared("navy", "blue").copy()
    if t < b: d = lapiz(im); q = cl((t - ini(120) - .7) / .8); d.rectangle((92, 112, 292, 190), fill=C["brown"], outline=C["ink"]); d.rectangle((104, 104, 280, 120), fill=C["ink"], outline=C["tan"], width=2); s = reduce(pagare8(), 150, 80); y = 28 + 84 * q; pega(im, s.crop((0, 0, s.width, max(1, int(min(s.height, 112 - y))))), 116, y) if y < 111 else None; d = lapiz(im); d.rectangle((92, 118, 292, 190), fill=C["brown"], outline=C["ink"]); d.ellipse((184, 140, 200, 156), fill=C["gold"], outline=C["ink"]); entra(im, placa("NO HACE FALTA", "ink", "cream", t=16), t, cuando(120, "no hizo") - .1, 92, 8, 0, -50); return im
    cara(im, "carnegie", 26, 64, t, None, "normal" if t < b + .7 else "pillo", 1); en_mesa(im, cheque8("?", 180, 76), t, b + .2, 168, 74, 220, 0, 4); return im


son(cuando(120, "no hizo") + .2, "papel"); son(ini(120) + 1.6, "golpe", .7); son(cuando(120, "Le dieron") + .2, "papel", 1.0)


def s_6440(t):
    b = cuando(121, "Fue de") - .1; im = giro(t, "gold", "tan", 3); s = cheque8().resize((300, 128), Image.NEAREST); q = rebote(t - ini(121) + .05, .4); pega(im, gira(s, -2), 40, 32 - 180 * (1 - q)); sella(im, "¡BUENO!", t, cuando(121, "buenos") - .1, 270, 62, "green", -8, 24); [destello(im, x, y, t + x) for x, y in ((56, 40), (330, 36), (322, 146))]; return im


son(ini(121), "golpe", .7); son(ini(121) + .1, "moneda", .8); son(cuando(121, "buenos"), "sello", 1.2)


@lru_cache(None)
def sombrero_c():
    """El sombrero de Cassie, solo, con una pluma."""
    a = np.array(cassie(0, False, 0, "normal", True, 1)); c = Image.fromarray(a).crop((0, 0, 140, 54)); m = np.array(c); m[44:, 34:106] = 0; m[47:] = 0; return Image.fromarray(m)


def s_diez(t):
    b = cuando(122, "Murió") - .1; im = celda().copy()
    if t < b: cara(im, CASD, 132, 66, t, None, "firme" if t < b - .8 else "pena", 0); entra(im, placa("10 AÑOS", "ink", "cream", t=16), t, cuando(122, "diez") - .1, 140, 14, 0, -50); return frio(im)
    im = frio(im, .6).copy(); s = sombrero_c(); d = lapiz(im); d.rectangle((92, 132, 292, 144), fill=C["choco"], outline=C["ink"]); [d.rectangle((x, 144, x + 10, 186), fill=C["choco"], outline=C["ink"]) for x in (102, 272)]; pega(im, s, 122, 87); im = luz(im, 192, 112, 120 - 30 * sale(t - b, 2), "ink", 60); texto(im, 192, 24, "1857 - 1907", 16, "cream", centro=True) if t > cuando(122, "Tenía") - .1 else None; return im


son(cuando(122, "diez"), "maza", .8); son(cuando(122, "Murió"), "cerrojo", .4)
P += [(115, 0, s_juicio), (116, 0, s_aloido), (117, 0, s_faltas), (118, 0, s_halague), (119, 0, s_nodeclara), (120, 0, s_molestias), (121, 0, s_6440), (122, 0, s_diez)]


# ============ 15. EL CIERRE ============
def s_cuanto(t):
    b, c = cuando(123, "Más de") - .1, cuando(123, "La cifra") - .1; im = giro(t, "green", "pine", 4); presentador(im, 24, 74, t, 123, "pillo", 1); n = max(0, min(14, int((t - b) * 7))); [pega(im, fajo(5), 186 + (k % 5) * 34, 160 - (k // 5) * 25) for k in range(n)]; v = miles(1e6 * sale(t - b, 1.0)) + " $" if t < c else "¿" + "".join(str((int(t * 18) * (j + 3) + j * 7) % 10) if j not in (1, 5) else "." for j in range(9)) + "?"; rotulin(im, 270, 26, 190, "SACÓ MÁS DE" if t < c else "CIFRA EXACTA", v, "gold" if t < c else "red"); return im


son(ini(123), "zas", .6); [son(cuando(123, "Más de") + k * .14, "caida", .3) for k in range(10)]; son(cuando(123, "La cifra"), "pop", .8)


def s_denunciar(t):
    b = cuando(124, "Y él") - .1; im = pared("green", "pine").copy(); v = abs(math.sin(t * 13)) if t > b else 0; cara(im, "gacet8", -6, 84, t, None, "normal", 1); cara(im, "gacet9", 268, 84, t, None, "normal", -1); cara(im, "carnegie", 132, 64 + 5 * v, t, None, "normal" if t < b else "pillo", 0, ojos=True if t > b else None, b=.6 + .4 * v if t > b else 0)
    if t < b: dice(im, 88, 18, ["¿LA VA A DENUNCIAR?"], 14) if t > cuando(124, "a Carnegie") - .1 else None
    else: ja(im, 108, 40, t, 2); ja(im, 238, 40, t + .3, 2)
    return im


son(cuando(124, "a Carnegie"), "pop"); [son(cuando(124, "Y él") + .1 + k * .24, "pop", .5) for k in range(6)]


def s_honrado(t):
    b = cuando(125, "juntar") - .1; im = giro(t, "slate", "navy", 1); cara(im, "carnegie", 34, 66, t, 125, "pillo", 1); k = sale(t - b, .4); d = lapiz(im); x = 188; d.rectangle((x, 40, x + 182, 150), fill=C["cream"], outline=C["ink"]); f = cl((t - ini(125) - .4) / 1.4); firma8(im, x + 22, 96, f, 1.28, "navy", 0, 3); texto(im, x + 92, 56, "1.000.000 $", 16, "wine", None, True) if t > b else None; return im


son(ini(125) + .4, "pluma", .9); son(cuando(125, "juntar"), "moneda", .8)


def s_notas(t):
    a, b, c = cuando(126, "La ortografía") - .1, cuando(126, "Y una sola") - .1, cuando(126, "Y una sola") - .1
    if t < b:
        im = pizarra().copy(); presentador(im, 256, 78, t, 126, "pillo", -1); d = lapiz(im); d.rectangle((36, 26, 232, 158), fill=C["cream"], outline=C["ink"]); d.rectangle((36, 26, 232, 44), fill=C["wine"]); texto(im, 134, 32, "NOTAS", 8, "white", None, True); texto(im, 50, 66, "FIRMA", 16, "ink", None); texto(im, 50, 108, "ORTOGRAFÍA", 8, "ink", None); sella(im, "3", t, ini(126) + .5, 200, 74, "red", 6, 24); sella(im, "1", t, a + .7, 200, 118, "red", -6, 24); return im
    im = giro(t, "dusk", "ink", 2); tapada(im, 270, 178, 0, t); presentador(im, 40, 74, t, 126, "normal", 1); return im


son(ini(126) + .5, "sello", .8); son(cuando(126, "La ortografía") + .65, "sello", .9); son(cuando(126, "Y una sola"), "telon", .5)


def s_voz(t):
    im = giro(t, "gold", "orange", 6); b = ini(127) + .55; presentador(im, 40, 74, t, 127, "pillo", 1); k = sale(t - b, .45) if t > b else 0; tapada(im, 270, 178, .001 + k * .999 if t > b else 0, t); d = lapiz(im); [d.arc((270 - r - (t * 60 % 20), 110 - r - (t * 60 % 20), 270 + r + (t * 60 % 20), 110 + r + (t * 60 % 20)), a, a + 60, fill=C["red"], width=3) for r in (70, 90) for a in (-30, 150)] if k > .8 else None; return im


son(ini(127) + .55, "telon", 1.0); son(ini(127) + .9, "brillo", .9)


def s_pregunta8(t):
    b, c = cuando(128, "¿O te") - .1, cuando(128, "Te leo") - .1; im = giro(t, "blue", "navy", 4); presentador(im, 30, 80, t, 128, "pillo", 1 if t < c else 0, t > fin(128) - .2)
    if t < b: en_mesa(im, sobre5("MR. CARNEGIE", 160, 92), t, ini(128) + .3, 196, 50, 190, 0, -4)
    elif t < c: k = rebote(t - b, .35); cara(im, "bq3", 224, 62, t, None, "firme", 0); pega(im, amplia(candado(), 2), 262, 130 - 150 * (1 - k))
    else: k = sale(t - c, .3); pega(im, caja_com(), 180 + 210 * (1 - k), 58)
    return im


@lru_cache(None)
def caja_com():
    c = capa(186, 92); d = lapiz(c); d.rounded_rectangle((1, 1, 184, 90), 8, fill=C["white"]); d.ellipse((10, 12, 34, 36), fill=C["mag"], outline=C["ink"]); d.ellipse((17, 16, 27, 26), fill=C["cream"]); d.pieslice((13, 25, 31, 43), 180, 360, fill=C["cream"]); texto(c, 44, 14, "COMENTARIOS", 8, "ink", None); [d.line((44, y, x, y), fill=C["grey"], width=2) for y, x in ((30, 166), (40, 130))]; d.rounded_rectangle((44, 56, 176, 80), 6, fill=C["ice"], outline=C["slate"]); texto(c, 52, 64, "YO LE HABRÍA...", 8, "slate", None); return contorno(c)


son(ini(128), "zas", .7); son(ini(128) + .3, "papel"); son(cuando(128, "¿O te") + .15, "cerrojo", .9); son(cuando(128, "Te leo"), "pop")


@lru_cache(None)
def sanfran():
    """San Francisco, 1872: cuestas, casas de madera y la bahía."""
    im = cielo("ocaso").copy(); d = lapiz(im); d.rectangle((0, 128, W, H), fill=C["blue"]); [d.line((x, y, x + 16, y), fill=C["peach"]) for y in range(132, 160, 6) for x in range(-(y * 5 % 30), W, 44)]; [(d.line((x, 84, x, 130), fill=C["ink"], width=2), d.line((x - 12, 96, x + 12, 96), fill=C["ink"]), d.line((x - 9, 108, x + 9, 108), fill=C["ink"])) for x in (36, 62, 98)]; d.polygon([(16, 128), (118, 128), (106, 140), (26, 140)], fill=C["ink"])
    d.polygon([(110, H), (150, 176), (W, 96), (W, H)], fill=C["tan"], outline=C["ink"]); cs = ("cream", "mint", "peach", "ice", "sand")
    for k in range(6): x = 158 + k * 40; y = 178 - int((x - 150) * .34); a = cs[k % 5]; d.rectangle((x, y - 46, x + 34, y + 14), fill=C[a], outline=C["ink"]); d.polygon([(x - 3, y - 45), (x + 17, y - 66), (x + 37, y - 45)], fill=C["wine"], outline=C["ink"]); [d.rectangle((x + q, y - 36, x + q + 8, y - 20), fill=C["gold"], outline=C["ink"]) for q in (5, 21)]; d.rectangle((x + 13, y - 12, x + 22, y + 10), fill=C["choco"], outline=C["ink"])
    d.polygon([(100, H), (150, 192), (W, 112), (W, H)], fill=C["brown"], outline=C["ink"]); d.polygon([(0, 184), (166, 184), (200, H), (0, H)], fill=C["brown"], outline=C["ink"]); [d.line((x, 185, x + 4, H), fill=C["choco"]) for x in range(12, 170, 18)]; d.rectangle((120, 186, 200, H), fill=C["brown"]); return im


@lru_cache(None)
def diam8(w=20):
    c = capa(w + 2, int(w * .8) + 2); d = lapiz(c); h = int(w * .8); k = h * .35; d.polygon([(w * .22, 1), (w * .78, 1), (w, k), (w * .5, h), (1, k)], fill=C["ice"]); d.polygon([(w * .78, 1), (w, k), (w * .5, h), (w * .64, k)], fill=C["sky"]); d.line((1, k, w, k), fill=C["white"]); d.line((w * .36, k, w * .5, h), fill=C["white"]); d.line((w * .36, k, w * .5, 1), fill=C["white"]); return contorno(c)


def s_proximo8(t):
    b, c = cuando(129, "dos hombres") - .1, cuando(129, "con una") - .1
    if t < b: im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 129, "pillo", 0); return im
    if t < c: im = sanfran().copy(); q = t - b; [pisa(im, figura(w, "anda", int(t * 6 + k) % 4), 60 + 34 * k + 34 * q, 202 - 6 * k - 6 * q) for k, w in enumerate(("busca0", "busca1"))]; entra(im, placa("SAN FRANCISCO, 1872", "ink", "gold"), t, cuando(129, "a San") - .1, 214, 12, 170); return im
    im = giro(t, "blue", "navy", 4); [cara(im, w, x, 74, t, None, "pillo", m) for w, x, m in (("busca0", 6, 1), ("busca1", 258, -1))]; q = rebote(t - c, .4); s = amplia(saco8("", 1, "tan", "brown"), 3); pega(im, s, 192 - s.width // 2, 190 - s.height + 120 * (1 - q)); [pega(im, diam8(20), 158 + (k * 29) % 62, 74 + (k * 13) % 18) for k in range(6)]; [destello(im, x, y, t + x) for x, y in ((166, 72), (214, 66), (192, 88))]; return im


son(ini(129), "zas"); pasos(cuando(129, "dos hombres"), cuando(129, "con una"), .28); son(cuando(129, "con una") + .1, "golpe", .6); son(cuando(129, "con una") + .4, "brillo", 1.0)


@lru_cache(None)
def monte8():
    im = cielo("noche").copy(); d = lapiz(im); d.polygon([(20, 190), (120, 70), (160, 92), (206, 30), (262, 96), (296, 78), (372, 190)], fill=C["brown"], outline=C["ink"]); d.polygon([(206, 30), (262, 96), (296, 78), (372, 190), (236, 190)], fill=C["choco"]); d.rectangle((0, 188, W, H), fill=C["ink"]); r = random.Random(5); [pega(im, diam8(r.choice((9, 12, 16))), x, y) for x, y in ((206 + (y - 30) * r.uniform(-.95, .95) - 6, y) for y in range(56, 180, 6))]; return im


def s_montana(t):
    b = cuando(130, "Y los") - .1
    if t < b: im = monte8().copy(); [destello(im, 80 + (k * 67) % 230, 90 + (k * 37) % 90, t * 1.3 + k * .4) for k in range(9)]; return im
    im = giro(t, "sky", "blue", 4); s = diam8(150); pega(im, s, 116, 30 + 3 * math.sin(t * 3)); [destello(im, x, y, t + x) for x, y in ((130, 44), (252, 40), (192, 120))]; sella(im, "AUTÉNTICO", t, cuando(130, "auténticos") - .1, 192, 148, "green", -5, 24); return im


son(ini(130), "brillo", 1.0); son(cuando(130, "una montaña"), "brillo", .7); son(cuando(130, "auténticos"), "sello", 1.3)


def s_final(t):
    q = t - ini(131); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(131) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 131, guino=t > fin(131)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(131), "zas"); son(fin(131), "brillo"); son(fin(131) + .5, "zas")
P += [(123, 0, s_cuanto), (124, 0, s_denunciar), (125, 0, s_honrado), (126, 0, s_notas), (127, 0, s_voz), (128, 0, s_pregunta8), (129, 0, s_proximo8), (130, 0, s_montana), (131, 0, s_final)]

# ============ MONTAJE ============
M.monta(P)
PARTES = [(M.PARTE[n], ini(n)) for n in range(1, len(M.TXT)) if M.PARTE[n] != M.PARTE[n - 1]]


def rotulo(im, t):
    """Título de cada parte en sus primeros segundos."""
    for k, (s, a) in enumerate(PARTES[:-1], 1):
        q = t - a + .1
        if 0 <= q < 2.3: p = placa(f"{k}. {s.upper()}", "gold", "ink", "gold"); pega(im, p, -p.width + (p.width + 8) * (sale(q, .3) if q < 2 else 1 - sale(q - 2, .3)), 8)
    return im


M.encima = rotulo


# ============ MÚSICA ============
PIEZA = dict(zip([p for p, _ in PARTES], ("rag", "tango", "rag", "sigilo", "misterio", "maquina", "tango", "rag", "noir", "corte", "rag", "lamento", "vals", "sigilo")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion y en lo de Beckwith."""
    L = [("rag", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .85, "lamento": .8}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(ini(7) - .15, fin(7) + .5), (ini(27) - .1, fin(27) + .4), (cuando(29, "estos") - .15, fin(29) + .3), (cuando(41, "Es su") - .1, fin(42) + .3), (cuando(52, "era auténtico") - .1, fin(53) + .3), (ini(60) - .1, cuando(61, "Te callas")), (cuando(64, "un socio") + 1.0, fin(64) + .4), (ini(74) - .1, fin(74) + .4), (ini(86) - .1, fin(86) + .8), (ini(95) - .1, fin(95) + .5), (cuando(101, "Pescado") - .15, fin(101) + .4), (ini(106) - .1, fin(106) + .6), (ini(108) - .1, fin(109) + .4), (ini(122) - .1, fin(122) + .8), (ini(127) - .1, ini(127) + .6), (fin(130), fin(130) + .4)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
