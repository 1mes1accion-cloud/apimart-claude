"""Episodio 12: el puente de Brooklyn, que se vendía dos veces por semana (Nueva York, 1878-1928).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep12.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from nuevayork import *
from nuevayork import _piedra, _rio12
from fondos import montes

M = Montaje(f"{AQUI}/episodios/12-puente.md", pausas={}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
M.SUB = [(a, b, l, h and not ini(103) - .2 <= a < fin(103)) for a, b, l, h in M.SUB]      # la 103 ya no es cita
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()
RET = lambda q: (lambda *a: (dama if q in DAMAS else retrato)(q, *a))


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None, b=None, polvo=0):
    """Busto; x, y son los de un retrato de 120x140 (sombreros y plumas sobresalen por arriba y por los lados)."""
    gesto = {"sorpresa": "susto", "enfado": "firme"}.get(gesto, gesto); f = quien if callable(quien) else RET(quien); d = .4 + x * .013
    s = f(q5(b if b is not None else boca(n, t) if n is not None else 0), "guiño" if guino else parpadeo(t, d) if ojos is None else ojos, mira, gesto); s = tinte(s, "sand", polvo) if polvo else s; pega(im, s, x - (s.width - 120) // 2, y - s.height + 140)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False, boca_=None):
    gesto = {"firme": "normal", "sorpresa": "susto", "enfado": "normal"}.get(gesto, gesto); pega(im, busto("anfitrion", boca_ if boca_ is not None else boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


def miles(v): return f"{int(v):,}".replace(",", ".")


def rotulin(im, x, y, w, arriba, abajo, col="gold", t=16):
    """Marcador negro con título y cifra, centrado en x."""
    d = lapiz(im); d.rectangle((x - w // 2, y, x + w // 2, y + 24 + t), fill=C["ink"], outline=C["gold"], width=2); texto(im, x + 1, y + 7, arriba, 8, "white", centro=True); texto(im, x + 1, y + 19, abajo, t, col, centro=True)


def en_mesa(im, sp, t, t0, x, y, dx=0, dy=30, ang=0):
    if t < t0: return
    pega(im, gira(sp, ang) if ang else sp, x + dx * (1 - sale(t - t0, .3)), y + dy * (1 - sale(t - t0, .3)))


def salta(im, sp, t, t0, x, y, d=.35):
    """Aparece creciendo, centrado en (x, y)."""
    if t >= t0: k = max(.08, rebote(t - t0, d)); s = sp if k > .97 else sp.resize((max(1, int(sp.width * k)), max(1, int(sp.height * k))), Image.NEAREST); pega(im, s, x - s.width // 2, y - s.height // 2)


def ve(t, a, b, x0, x1): return x0 + (x1 - x0) * cl((t - a) / max(.01, b - a))


def pasos(a, b, d=.28, g=.8): [son(a + k * d, "paso", g) for k in range(int((b - a) / d))]


def sudor(im, x, y, t):
    d = lapiz(im); q = (t * 1.4) % 1; [(d.polygon([(xx, y - 3 + 14 * q), (xx - 4, y + 6 + 14 * q), (xx + 4, y + 6 + 14 * q)], fill=C["ice"], outline=C["ink"]), d.ellipse((xx - 4, y + 2 + 14 * q, xx + 4, y + 10 + 14 * q), fill=C["ice"], outline=C["ink"]), d.rectangle((xx - 1, y + 2 + 14 * q, xx + 1, y + 5 + 14 * q), fill=C["ice"])) for xx in (x, x + 13)]


def frio(im, k=.82): return im.point(lambda v: int(v * k))


def sombra(im, x, y, w):
    """Sombra tramada en el suelo."""
    a = np.array(im); yy, xx = np.mgrid[:im.height, :im.width]; m = (((xx - x) / w) ** 2 + ((yy - y) / (w * .22)) ** 2 < 1) & ((xx + yy) % 2 == 0); a[m] = C["choco"]; im.paste(Image.fromarray(a), (0, 0))


def polvo9(im, t, col="sand", n=26, v=60, seed=2):
    d = lapiz(im); r = random.Random(seed); [d.rectangle((x, y, x + 1, y), fill=C[col]) for x, y in (((r.randrange(W) + t * v * r.uniform(.6, 1.3)) % W, r.randrange(110, H)) for _ in range(n))]


def mira_(im, s, x, y): pega(im, s, x - s.width // 2, y - s.height // 2)      # centrado en (x, y)

G_ = lambda s, k: s.resize((max(1, int(s.width * k)), max(1, int(s.height * k))), Image.NEAREST)


def barr(im, k=0.0, x=132, y=130, largo=190):
    """Poste y barrera del peaje; k=1 levantada."""
    d = lapiz(im); d.rectangle((x - 6, y - 2, x + 6, 190), fill=C["ink"], outline=C["slate"]); a = int(70 * k / 5) * 5; B = barrera11(a, largo); pega(im, B, x - 2, y + 18 - B.height)


def pone(im, sp, t, a, x, y, d=.35, dy=40):
    """Sube a su sitio, centrado en (x, y)."""
    if t >= a: k = min(1, rebote(t - a, d)); pega(im, sp, x - sp.width // 2, y - sp.height // 2 + dy * (1 - k))


def fig(im, q, x, y, pose="pie", paso=0, izq=False, k=1.0, brazo=0):
    """Figura con los pies en y, centrada en x."""
    s = q if isinstance(q, Image.Image) else figura(q, pose, paso, izq, brazo) if brazo else figura(q, pose, paso, izq); s = G_(s, k) if k != 1 else s; pega(im, s, x - s.width // 2, y - s.height)


def noche(im, k=.62): return im.point(lambda v: int(v * k)).convert("RGBA") if False else tinte(im, "ink", 1 - k)


# ============ GANCHO ============
def s_gancho(t):
    b, c = cuando(0, "Un señor") - .1, cuando(0, "coloca") - .1; im = puente11(t); k = sale(t - c - .2, .8) if t > c else 0; q = cl((t - b) / (c - b + .2))
    if t > b: fig(im, "peaj0", 48 + 50 * q, 192, "anda" if q < 1 else "senala" if t > c else "pie", int(t * 7), k=1.4)
    if t > c: barr(im, 1 - k, 150)
    entra(im, placa("NUEVA YORK", "ink", "gold", t=16), t, .5, 14, 18, -210); return im


son(.1, "gaviota", .7); son(.5, "campana", .6); pasos(cuando(0, "Un señor"), cuando(0, "coloca"), .24, .8); son(cuando(0, "coloca") + .2, "engranaje", .8); son(cuando(0, "coloca") + .95, "golpe", 1.1); son(cuando(0, "puente"), "viva", .25)


@lru_cache(None)
def taco12():
    c = capa(96, 76); [pega(c, gira(ticket12((("PUENTE", 8, "wine"), ("1 CENT.", 8, "ink")), q, 74, 44), 14 - 9 * k), 4 + 5 * k, 4 + 5 * k) for k, q in enumerate(("tan", "sand", "cream"))]; return c


def s_gorra(t):
    a, b = cuando(1, "gorra") - .15, cuando(1, "Saca") - .05; im = puente11(t); barr(im, 0, 262, 140, 130); cara(im, "peaj0" if t < a + .22 else "peaj1", 66, 72, t, None, "firme" if t < b else "pillo", 0 if t < b else 1)
    if a - .3 < t < a + .22: mira_(im, gorra12(), 126, 40 + 62 * cl((t - a + .3) / .5) - 14)
    if t > a + .22 and t < a + .7: destello(im, 98, 88, t); destello(im, 160, 92, t + .3)
    pone(im, taco12(), t, b, 226, 118, dy=90); return im


son(cuando(1, "gorra") + .07, "pop", 1.1); son(cuando(1, "gorra") + .2, "brillo", .5); son(cuando(1, "Saca"), "papel", 1.1)


def s_policia(t):
    q = cl((t - ini(2)) / 1.1); im = puente11(t); barr(im, 0, 150); fig(im, "peaj1", 104, 192, "pie", k=1.4); fig(im, polito(int(t * 8) if q < 1 else 0, True) if False else figura("guar0", "anda" if q < 1 else "pie", int(t * 8), True), 396 - 118 * q, 192, k=1.4)
    if q >= 1: texto(im, 276, 66, "!", 24, "gold", centro=True, sombra="ink")
    return im


son(ini(2), "pito", .8); pasos(ini(2), ini(2) + 1.1, .22, .9); son(ini(2) + 1.1, "golpe", .5)


def s_quehace(t): im = puente11(t); cara(im, POL, 196, 72, t, 3, "enfado", -1); cara(im, "peaj1", 40, 72, t, None, "firme", 1); d = lapiz(im); pega(im, barrera11(0, 390), -10, 168); return im


def s_cobrar(t):
    b = cuando(4, "dice") - .1; im = puente11(t); cara(im, "peaj1", 132, 70, t, 4 if t < b else None, "pillo", 1 if t < b else 0); pega(im, barrera11(0, 390), -10, 168); pone(im, moneda(15), t, ini(4) + .3, 290, 110); pone(im, taco12(), t, b, 74, 122); return im


son(ini(4) + .35, "moneda", 1.1); son(cuando(4, "dice"), "pop", .7)


def s_mio(t):
    im = giro(t, "orange", "peach", 5); k = min(1, rebote(t - ini(5), .4)) if t > ini(5) else 0; mira_(im, gira(escritura12(True, 1), -4 + 2 * math.sin(t * 2)), 262, 92 + 200 * (1 - k)); cara(im, "peaj1", 30, 72, t, 5, "pillo", 1); return im


son(ini(5), "papel", 1.2); son(ini(5) + .3, "brillo", .7)


def s_ayer(t):
    im = giro(t, "orange", "peach", 5); mira_(im, G_(escritura12(), .62), 192, 60); cara(im, "peaj1", 2, 72, t, 6, "pillo", 1); cara(im, POL, 254, 72, t, None, "firme" if t < fin(6) - .3 else "sorpresa", -1 if t < fin(6) - .3 else 0); entra(im, placa("AYER", "white", "red", t=16), t, cuando(6, "ayer") - .1, 158, 112, 0, 60); return im


son(cuando(6, "ayer"), "sello", 1.0); son(fin(6) + .1, "tic", .6)


def s_famoso(t):
    b = cuando(7, "Dicen") - .1
    if t < b: im = giro(t, "wine", "red", 6); pone(im, puente_lado(300, 104, "tan", "cream", "sand"), t, ini(7) - .1, 192, 104); entra(im, placa("EL TIMO MÁS FAMOSO DEL MUNDO", "ink", "gold"), t, ini(7) + .4, 70, 34, 0, -60); return im
    im = pared().copy(); c = cuando(7, "dos veces") - .1; d = lapiz(im); d.rectangle((44, 28, 340, 150), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((44, 28, 340, 46), fill=C["red"], outline=C["ink"]); texto(im, 192, 33, "ESTA SEMANA", 8, "white", centro=True)
    for k, s in enumerate("LMXJVSD"): x = 46 + 42 * k; d = lapiz(im); d.rectangle((x, 46, x + 42, 150), outline=C["tan"]); texto(im, x + 21, 54, s, 16, "ink", centro=True)
    for j, k in enumerate((1, 4)):
        if t > c + j * .45: x = 46 + 42 * k + 21; pega(im, puente_lado(40, 24), x - 20, 82); sella(im, "VENDIDO", t, c + j * .45 + .1, x, 124, "red", 12, 8)
    if t < c: fig(im, "geo0", 192, 190, "viva", k=1.2) if False else None
    return im


son(ini(7) - .05, "golpe", .7); son(ini(7) + .4, "zas", .7); son(cuando(7, "Dicen"), "papel", .8); [son(cuando(7, "dos veces") + j * .45, "sello", 1.1) for j in (0, 1)]


def s_frase8(t):
    b = cuando(8, "Tengo") - .15; im = giro(t, "navy", "blue", 4); presentador(im, 26, 84, t, 8, "pillo", 1 if t < b else 0, t > fin(8) - .1)
    if t < b: dice(im, 176, 44, ("I HAVE A BRIDGE", "TO SELL YOU"), 14); pega(im, puente_lado(150, 54, "tan", "cream", "sand"), 198, 104)
    else: dice(im, 164, 40, ("TENGO UN PUENTE", "QUE VENDERTE"), 14, t=8) if False else pega(im, placa("TENGO UN PUENTE", "ink", "gold", t=8), 210, 46); pega(im, placa("QUE VENDERTE", "ink", "gold", t=8), 222, 66); pone(im, puente_lado(170, 62, "tan", "cream", "sand"), t, b, 282, 126)
    return im


son(ini(8) + .2, "pop", .7); son(cuando(8, "Tengo"), "moneda", .8)


@lru_cache(None)
def vacia12(s, k=0):
    c = carpeta(s, 98, 70) if False else capa(100, 88); d = lapiz(c); d.polygon([(2, 12), (36, 12), (44, 20), (98, 20), (98, 86), (2, 86)], fill=C["brown"], outline=C["ink"]); d.polygon([(2, 30), (98, 30), (92, 86), (2, 86)], fill=C["tan"], outline=C["ink"]); texto(c, 49, 52, s, 8, "ink", None, True); return c


def s_nadie(t):
    im = corcho12().copy(); presentador(im, 26, 84, t, 9, "serio" if False else "firme", 1)
    for k, (s, w) in enumerate((("NOMBRE", "Un nombre"), ("DENUNCIA", "Una denuncia"), ("MULTA", "Una multa"))):
        a = cuando(9, w) - .1; x, y = 222 + (k % 2) * 104, 62 + (k // 2) * 84 if k < 2 else 146
        if k == 2: x = 274; y = 142
        pone(im, vacia12(s), t, a, x, y - 4)
        if t > a + .35: texto(im, x, y - 32, "VACÍA", 8, "red", centro=True) if False else pega(im, gira(sello("VACÍO", "red", 8, 8, 1), 0), x - 24, y + 14)
    return im


[(son(cuando(9, w), "cajon", .8), son(cuando(9, w) + .3, "tacha", .7)) for w in ("Un nombre", "Una denuncia", "Una multa")]


@lru_cache(None)
def _solo(): im = puente11(0).copy(); barr(im, 0, 150); return im


def s_noesta(t):
    k = 1 - cl((t - ini(10)) / .7); im = _solo().copy(); s = G_(figura("peaj0"), 1.4); se_borra(im, s, 104 - s.width // 2, 192 - s.height, k); y = 92 + 88 * cl((t - ini(10) - .35) / .4) ** 2; mira_(im, gorra12(), 104, min(178, y)); return im


son(ini(10) + .1, "apaga", .8); son(ini(10) + .78, "golpe", .6)


def s_busca(t):
    b = cuando(11, "Y te aviso") - .1; im = giro(t, "green", "pine", 4)
    c = capa(166, 124); d = lapiz(c); d.rectangle((2, 2, 163, 121), fill=C["cream"], outline=C["ink"], width=2); texto(c, 83, 12, "SE BUSCA", 16, "red", None, True); texto(c, 83, 34, "COMPRADOR", 16, "ink", None, True); v = silueta(retrato("granj"), "ink"); v = v.resize((72, int(v.height * .6)), Image.NEAREST); pega(c, v.crop((0, 0, 72, 66)), 47, 54); texto(c, 84, 74, "?", 24, "gold", None, True)
    pone(im, gira(c, -3), t, cuando(11, "hoy") - .1, 100, 92); presentador(im, 262, 84, t, 11, "firme" if t < b else "pillo", -1 if t < b else 0)
    if t > b: k = sale(t - b, .4); s = silueta(retrato("hai0"), "ink"); pega(im, s, 156, H - 6 - int(76 * k)); texto(im, 216, 110 + 100 * (1 - k), "¿?", 16, "gold", centro=True)
    return im


son(cuando(11, "hoy"), "papel", 1.0); son(cuando(11, "Y te aviso"), "zas", .7); son(cuando(11, "otro timo"), "bip", .5)


def s_dentro(t):
    b = cuando(12, "Y sigue") - .1; im = rio12(t, "noche"); p = .5 + .5 * math.sin(t * 7); d = lapiz(im)
    if t > b: a = [(x, 143 - (143 - 41) * abs(x - 192) ** 2 / 99 ** 2 * 1.0) for x in range(94, 291, 3)]; a = [(x, 100 + 6 - 62 * ((x - 192) / 99) ** 2) for x in range(94, 291, 3)]; d.line(a, fill=C["red" if p > .4 else "wine"], width=3); [destello(im, x, y, t + x) for x, y in a[4::14]]
    entra(im, placa("UNO DE VERDAD", "white", "red", t=16), t, ini(12), 84, 10, 0, -40); return im


son(ini(12), "golpe", 1.0); son(cuando(12, "Y sigue"), "campana", .7); son(cuando(12, "dentro"), "trueno", .5)
P += [(0, 0, s_gancho), (1, 0, s_gorra), (2, 0, s_policia), (3, 0, s_quehace), (4, 0, s_cobrar), (5, 0, s_mio), (6, 0, s_ayer), (7, 0, s_famoso), (8, 0, s_frase8), (9, 0, s_nadie), (10, 0, s_noesta), (11, 0, s_busca), (12, 0, s_dentro)]


# ============ 1. UN PUENTE CON TAQUILLA ============
def s_1883(t):
    b, c = cuando(13, "Se inaugura") - .1, cuando(13, "Es el puente") - .1; im = fuegos12(rio12(t, "noche", con=False), t) if t > b else rio12(t, "noche", con=False); pega(im, puente_lado(430, 132, "choco", "brown", "slate", round(cl((t - b) / 1.2), 2) if t > b else 0), -23, 34)
    if t < b + .2: pega(im, amplia(calendario("MAYO", "24", 56), 2) if False else placa("24 DE MAYO DE 1883", "ink", "gold", t=16), 40, 150)
    if t > c: k = sale(t - c - .2, .8); flecha(im, 192, 160, 192 - 170 * k, 160); flecha(im, 192, 160, 192 + 170 * k, 160); pega(im, placa("EL PUENTE COLGANTE MÁS LARGO", "ink", "gold"), 76, 166)
    return im


son(ini(13), "campana", .7); [son(cuando(13, "Se inaugura") + k * .5, "explosion", .35) for k in range(4)]; son(cuando(13, "Se inaugura"), "brillo", .9); son(cuando(13, "Es el puente") + .2, "zas", .7); son(cuando(13, "mundo"), "viva", .6)


def s_taquilla(t):
    a, b = cuando(14, "Y a la entrada") - .1, cuando(14, "Cruzar") - .1
    if t < a: im = rio12(t, "noche"); fuegos12(im, t, 3, 9); mira_(im, reloj(46, 12.0 if t > ini(14) + .5 else 11.9), 192, 92); return im
    im = taquilla12().copy(); v = Image.new("RGBA", (128, 80), C["navy"]); cara(v, "guar3", 4, -13, t, None, "pillo" if t > b else "firme", -1); im.paste(v.convert("RGB").crop((0, 0, 124, 76)), (231, 63)); d = lapiz(im); fig(im, "vec2" if False else "granj", 150, 194, "senala" if t > b else "anda" if t < a + .8 else "pie", int(t * 7), k=1.4)
    pone(im, amplia(moneda(12), 2), t, b, 66, 104); entra(im, placa("1 CENTAVO", "ink", "gold", t=16), t, b + .3, 10, 146, -170); return im


son(ini(14) + .5, "campana", 1.0); son(cuando(14, "Y a la entrada"), "zas", .7); son(cuando(14, "Cruzar"), "moneda", 1.2)


def s_150mil(t):
    q = cl((t - ini(15)) / 2.4); im = rio12(t, "dia", True); fila(im, t, 420 + 26 * ((t * 1.7) % 1), 198, 18, 26, -1, int(t * 1.7) * 0, False, True); d = lapiz(im); rotulin(im, 192, 14, 190, "PRIMER DÍA", miles(150000 * q), "gold", 16); [texto(im, 0, 0, "", 8)] if False else None
    r = random.Random(int(t * 10)); [pega(im, moneda(5), 20 + r.randrange(340), 60 + r.randrange(80)) for _ in range(int(9 * q))]; return im


[son(ini(15) + k * .16, "moneda", .5) for k in range(16)]; pasos(ini(15), fin(15), .2, .5)


def s_negocio(t):
    b = cuando(16, "Aquel") - .1; im = giro(t, "gold", "orange", 4); presentador(im, 26, 84, t, 16, "firme" if t < b else "pillo", 1); p = amplia(hucha12(), 1); s = G_(hucha12(), 1.3); mira_(im, s, 278, 124 + (2 * math.sin(t * 20) if t > b else 0))
    if t > b: vuelan(im, moneda(8), t, b, (170, 40), (278, 104), 14, .16, 26, .6, 0)
    entra(im, placa("NEGOCIO", "ink", "gold", t=16), t, cuando(16, "tontería") - .1, 222, 34, 0, -60); return im


[son(cuando(16, "Aquel") + .5 + k * .16, "moneda", .7) for k in range(10)]; son(cuando(16, "tontería"), "pop", .7)


def s_1911(t):
    q = cl((t - ini(17) - .5) / 1.6); im = taquilla12().copy(); v = Image.new("RGBA", (128, 80), C["navy"]); cara(v, "guar3" if q < .6 else "geop", 4, -13, t, None, "firme" if q < 1 else "pena", 0); im.paste(v.convert("RGB").crop((0, 0, 124, 76)), (231, 63)); pega(im, amplia(calendario("PEAJE", str(1883 + int(28 * q)), 74), 2), 30, 46); return im


[son(ini(17) + .5 + k * .1, "tic", .7) for k in range(16)]; son(ini(17) + 2.1, "sello", .8)


def s_empresa(t):
    b = cuando(18, "Con sus") - .1; im = oficina9().copy(); mesa_red(im, 168, "wine", "mag", 192, 180); pega(im, placa("COMPAÑÍA DEL PUENTE", "ink", "gold", t=8), 108, 12)
    for k, q in enumerate(("jef0", "jef1", "jef2")): cara(im, q, 6 + 124 * k, 60, t + k, None, "pillo" if t > b else "firme", (1, 0, -1)[k])
    d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["wine"]); d.line((0, 178, W, 178), fill=C["mag"], width=2)
    for k in range(3):
        if t > b + k * .2: mira_(im, G_(accion12(), .5), 66 + 124 * k, 166)
    return im


son(ini(18), "zas", .6); [son(cuando(18, "Con sus") + k * .2, "papel", .9) for k in range(3)]


def s_trocito(t):
    b, c = cuando(19, "De verdad") - .1, cuando(19, "Con su papel") - .1; im = rio12(t, "dia", True)
    if t < b: fig(im, "geo0" if False else "indi", 96 + 14 * math.sin(t), 196, "anda", int(t * 6), k=1.7); mira_(im, gira(accion12(), 4 * math.sin(t * 2)), 252, 96); return im
    im = giro(t, "mint", "green", 4); mira_(im, G_(accion12(), 1.5), 192, 88)
    if t > c: entra(im, placa("CON SU PAPEL", "ink", "gold", t=8), t, c, 24, 158, -160); entra(im, placa("CON SU FIRMA", "ink", "gold", t=8), t, cuando(19, "con su firma") - .1, 256, 158, 160)
    return im


son(ini(19), "zas", .5); son(cuando(19, "se podía"), "papel", .9); son(cuando(19, "De verdad"), "golpe", .7); son(cuando(19, "Con su papel"), "papel", .9); son(cuando(19, "con su firma"), "pluma", 1.0)


def s_devuelven(t):
    b = cuando(20, "y devolvieron") - .1; im = rio12(t, "dia", True); [(pega(im, G_(edificio("juzgado") if False else edificio("banco"), 1.5), x, 84), pega(im, placa(s, "white", c), x + 60 - ancho(s) // 2, 72)) for x, s, c in ((6, "NUEVA YORK", "blue"), (254, "BROOKLYN", "wine"))]; fig(im, "indi", 192, 194, k=1.4)
    vuelan(im, G_(accion12(), .32), t, ini(20) + .4, (192, 140), (66, 120), 3, .5, 50, .7, 20); vuelan(im, G_(accion12(), .32), t, ini(20) + .6, (192, 140), (314, 120), 3, .5, 50, .7, -20)
    if t > b: vuelan(im, fajo(3), t, b, (66, 120), (186, 140), 3, .4, 46, .6, 0); vuelan(im, fajo(3), t, b + .2, (314, 120), (198, 140), 3, .4, 46, .6, 0)
    return im


[son(ini(20) + .4 + k * .3, "papel", .7) for k in range(5)]; [son(cuando(20, "y devolvieron") + k * .25, "moneda", .8) for k in range(5)]


def s_tercios(t):
    b = cuando(21, "Un tercio") - .1; im = giro(t, "sky", "blue", 3); k = sale(t - ini(21), .5); g = 16 * k
    for j in range(3): pega(im, trozo12(j), 27 + 110 * j + (j - 1) * g, 46 + (0 if t < (ini(21) + .2 if j else b) else 5 * abs(math.sin(t * 4 + j))))
    if t > ini(21) + .2: d = lapiz(im); d.rectangle((146, 154, 372, 157), fill=C["gold"]); pega(im, placa("BROOKLYN", "white", "wine", t=16), 192, 160)
    if t > b: d = lapiz(im); d.rectangle((12, 154, 120, 157), fill=C["gold"]); pega(im, placa("NUEVA YORK", "white", "blue", t=8), 24, 162)
    return im


son(ini(21), "tacha", 1.0); son(ini(21) + .2, "golpe", .8); son(cuando(21, "Un tercio"), "golpe", .8)


def s_seacabo(t):
    b = cuando(22, "La legal") - .1; im = pared().copy()
    if t > b: k = sale(t - b, .4); s = GEA(0, False, 0, "pillo") if False else retrato("geo0", 0, "guiño" if t > b + .5 else False, -1, "pillo"); pega(im, s, W - 150 * k, 76)
    mira_(im, G_(accion12(), 1.2), 132, 96); sella(im, "FIN", t, ini(22) + .2, 132, 96, "red", 12, 24); return im


son(ini(22) + .2, "sello", 1.2); son(cuando(22, "La legal"), "zas", .7); son(cuando(22, "digo"), "pop", .6)
P += [(13, 0, s_1883), (14, 0, s_taquilla), (15, 0, s_150mil), (16, 0, s_negocio), (17, 0, s_1911), (18, 0, s_empresa), (19, 0, s_trocito), (20, 0, s_devuelven), (21, 0, s_tercios), (22, 0, s_seacabo)]


# ============ 2. CIENTO CINCUENTA DÓLARES ============
def s_1928(t):
    im = juzgado12(t); estrado(im, 96, 150, 128); cara(im, "juez12", 36, 28, t, None, "firme", 1); estrado(im, 96, 150, 142); pega(im, calendario("DICIEMBRE", "1928", 76), 176, 22) if t > ini(23) + .5 else None
    fig(im, "geov", 262, 192, k=1.4); entra(im, placa("BROOKLYN", "ink", "gold", t=16), t, ini(23) + .9, 200, 100, 200) if False else None; return im


son(ini(23), "trueno", .3); son(ini(23) + .5, "pop", .7); son(cuando(23, "Un juzgado"), "maza", .9)


def temblor(t, a=1.5): return a * math.sin(t * 31) * (.5 + .5 * math.sin(t * 3))


@lru_cache(None)
def manos12():
    """Las manos del viejo, con los puños deshilachados. 190x96."""
    c = capa(194, 100); d = lapiz(c)
    for s in (0, 1):
        X = lambda v: 97 + (v if s else -v) * .86 + (13 if s else -13)
        d.polygon([(X(92), 98), (X(96), 40), (X(52), 34), (X(46), 78)], fill=C["slate"], outline=C["ink"]); d.polygon([(X(54), 36), (X(40), 36), (X(36), 74), (X(48), 78)], fill=C["cream"], outline=C["ink"]); [d.line((X(38 - k % 2 * 3), 38 + 5 * k, X(28 - k % 3 * 3), 40 + 5 * k), fill=C["cream"]) for k in range(8)]; d.polygon([(X(40), 40), (X(18), 36), (X(2), 48), (X(4), 66), (X(24), 72), (X(38), 70)], fill=C["skin"], outline=C["ink"]); [d.line((X(4 + k), 50 + 5 * k, X(20), 48 + 6 * k), fill=C["skin3"]) for k in range(4)]; d.line((X(30), 44, X(26), 66), fill=C["skin2"])
    return c


def s_viejo(t):
    b, c = cuando(24, "Lleva") - .1, cuando(24, "Le tiemblan") - .1
    if t < b: im = juzgado12(t); cara(im, GEO, 60, 72, t, None, "pena", 0); return im
    im = tribunal().copy(); mira_(im, G_(manos12(), 1.6), 192 + (temblor(t, 2.4) if t > c else 0), 112 + (temblor(t + 1, 1.4) if t > c else 0)); return im


son(ini(24), "zas", .4); son(cuando(24, "Lleva"), "papel", .7); [son(cuando(24, "Le tiemblan") + k * .16, "tic", .5) for k in range(8)]


def s_vestido(t):
    b, c = cuando(25, "La policía") - .1, cuando(25, "en sus tiempos") - .1
    if t < c: im = juzgado12(t); cara(im, GEO, 60, 72, t, None, "firme", 0); entra(im, placa("GEORGE PARKER", "ink", "gold", t=16), t, ini(25) + .5, 170, 130, 230); return im
    im = giro(t, "purple" if False else "dusk", "mag", 5); s = GEO(0, False, 1, "pena"); pega(im, frio(s, .55), 14, 72); cara(im, "geo0", 226, 72, t, None, "pillo", 0); pega(im, baston12(), 340, 108); flecha(im, 210, 120, 158, 120) if False else None
    if t > c + .5: [destello(im, x, y, t + x * .1) for x, y in ((242, 60), (330, 84), (346, 112))]
    entra(im, placa("EL MEJOR VESTIDO", "ink", "gold"), t, cuando(25, "fue el") - .1, 208, 30, 0, -50); return im


son(ini(25) + .5, "golpe", .7); son(cuando(25, "en sus tiempos"), "brillo", 1.0); son(cuando(25, "fue el"), "pop", .7)


def s_doce(t):
    b = cuando(26, "Siete") - .1; im = comisaria12().copy(); pone(im, fpoli12(GEO, "PARKER, G.", "ESTAFADOR"), t, ini(26) - .1, 88, 96); rotulin(im, 266, 34, 180, "DETENCIONES", "12", "gold", 24)
    if t > b: rotulin(im, 266, 100, 180, "CONDENAS", "7", "red", 24)
    return im


@lru_cache(None)
def comisaria12():
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((x, 0, x, 160), fill=C["coal"]) for x in range(0, W, 24)]; d.rectangle((0, 160, W, H), fill=C["coal"]); d.line((0, 160, W, 160), fill=C["ink"], width=2); return im


son(ini(26), "papel", .8); son(ini(26) + .2, "golpe", .8); son(cuando(26, "Siete"), "cerrojo", 1.0)


@lru_cache(None)
def _caja12():
    """La caja de un restaurante de 1928."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.rectangle((x, 0, x + 23, 90), fill=C["mag"] if (x // 24) % 2 else C["wine"]) for x in range(0, W, 24)]; d.rectangle((0, 90, W, 96), fill=C["gold"]); d.rectangle((40, 18, 344, 26), fill=C["tan"], outline=C["ink"]); [(d.rectangle((x, 0, x + 8, 18), fill=C[q], outline=C["ink"])) for x, q in zip(range(56, 330, 20), ("green", "white", "gold", "sky") * 4)]; d.rectangle((0, 150, W, H), fill=C["brown"]); d.rectangle((0, 144, W, 152), fill=C["tan"], outline=C["ink"]); d.rectangle((262, 92, 354, 146), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((276, 70, 340, 92), fill=C["ink"], outline=C["gold"], width=2); [d.ellipse((x, y, x + 8, y + 8), fill=C["cream"], outline=C["ink"]) for x in range(272, 340, 13) for y in (102, 116)]; d.rectangle((270, 130, 346, 142), fill=C["orange"], outline=C["ink"]); texto(im, 308, 77, "150.00", 8, "red", centro=True); return im


def s_cheque(t):
    b, c = cuando(27, "Ciento") - .1, cuando(27, "Lo cobró") - .1
    if t < c:
        im = giro(t, "slate", "coal", 4); mira_(im, G_(cheque8("150 $", 180, 76, "G. PARKER"), 1.0), 192, 104)
        if t > b: x = 250 - 40 * sale(t - b, .5); mira_(im, amplia(lupa(), 3) if False else G_(lupa(), 2.4), x + 34, 118)
        sella(im, "FALSO", t, cuando(27, "falso"), 130, 86, "red", 10, 16); return im
    im = _caja12().copy(); cara(im, "peaj0" if False else "bq0" if "bq0" in GENTE else "agente11", 24, 30, t, None, "normal", 1); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["brown"]); d.rectangle((0, 144, W, 152), fill=C["tan"], outline=C["ink"]); im.alpha_composite(_caja12().crop((256, 66, 360, 152)), (256, 66)); fig(im, "geov", 206, 206, "senala", izq=True, k=1.5); entra(im, G_(cheque8("150 $", 180, 76, "G. PARKER"), .36), t, c + .3, 100, 118, 60, 20); return im


son(ini(27), "papel", .8); son(cuando(27, "falso"), "sello", 1.0); son(cuando(27, "Ciento"), "tic", .7); son(cuando(27, "Lo cobró"), "cajon", .9); son(cuando(27, "Lo cobró") + .4, "moneda", 1.0)


def s_ley(t):
    b, c = cuando(28, "A la cuarta") - .1, cuando(28, "Y el juez") - .1; im = juzgado12(t)
    if t < c: n = 0 if t < b else min(4, 1 + int((t - b) / .3)); pone(im, ley12(n), t, ini(28) + .2, 192, 96); return im
    cara(im, "juez12", 132, 72, t, None, "pena", 0); k = sale(t - c, .4)
    for s in (-1, 1):
        d = lapiz(im); y = 60 * (1 - k); [d.line([(192 + s * 40, 196), (192 + s * 88, 184 + y), (192 + s * 100, 146 + y)], fill=C[c_], width=w, joint="curve") for c_, w in (("slate", 24), ("coal", 20))]; x = 192 + s * 101; d.polygon([(x - 11, 146 + y), (x - 14, 128 + y), (x - 9, 112 + y), (x + 9, 112 + y), (x + 14, 128 + y), (x + 11, 146 + y)], fill=C["skin"], outline=C["ink"]); [d.line((x + q, 113 + y, x + q, 124 + y), fill=C["skin3"]) for q in (-4, 1, 6)]
    entra(im, placa("NO PUEDE ELEGIR", "white", "red"), t, c + .3, 130, 40, 0, -60); return im


son(ini(28) + .2, "papel", 1.0); [son(cuando(28, "A la cuarta") + k * .3, "tacha", .9) for k in range(4)]; son(cuando(28, "cadena"), "cerrojo", 1.1); son(cuando(28, "Y el juez"), "golpe", .6)


def s_toda(t):
    b = cuando(29, "Toda") - .1
    if t < b: im = juzgado12(t); mira_(im, cheque8("150 $", 180, 76, "G. PARKER"), 192, 96); return im
    im = celda().copy(); cara(im, GEO, 132, 72, t, None, "pena", 0); rejas(im, min(1, (t - b) / .3), 44); return im


son(ini(29), "papel", .6); son(cuando(29, "Toda"), "maza", 1.3); son(cuando(29, "Toda") + .28, "cerrojo", 1.2)


@lru_cache(None)
def per12(k):
    L = (("VENDIÓ EL", "PUENTE"), ("¡PERPETUA!",), ("EL HOMBRE", "DEL PUENTE"), ("UN PUENTE", "EN VENTA")); C_ = ("EL ECO DE BROOKLYN", "LA GACETA", "DIARIO DEL ESTE", "LA TARDE")
    return prensa8(L[k % 4], 156, 118, C_[k % 4], None, ("ink", "wine", "navy", "ink")[k % 4]) if k % 4 == 1 else _conpuente(prensa8(L[k % 4], 156, 118, C_[k % 4]), k)


def _conpuente(s, k): s = s.copy(); d = lapiz(s); d.rectangle((40, 72, 118, 108), fill=C["ice"], outline=C["ink"]); pega(s, puente_lado(76, 32), 41, 75); return s


def s_periodicos(t):
    b = cuando(30, "no hablan") - .1; im = juzgado12(t); im = tinte(im, "ink", .4)
    for k, (x, y) in enumerate(((92, 78), (292, 84), (150, 116), (236, 66))):
        a = ini(30) + .2 + k * .38; q = cl((t - a) / .45)
        if t > a: mira_(im, gira(per12(k), int(300 * (1 - q)) + (-8, 7, -4, 5)[k]) if q < 1 else gira(per12(k), (-8, 7, -4, 5)[k]), x, y - 160 * (1 - q))
    if b < t < cuando(30, "Hablan") - .1: mira_(im, G_(cheque8("150 $", 180, 76, "G. PARKER"), .8), 192, 112); mira_(im, cruz(64) if False else placa("NI UNA PALABRA", "white", "red", t=16), 192, 112)
    return im


[son(ini(30) + .2 + k * .38 + .4, "papel", 1.0) for k in range(4)]; son(cuando(30, "no hablan"), "golpe", .7); son(cuando(30, "Hablan"), "zas", .7)


@lru_cache(None)
def portada12():
    c = capa(302, 168); d = lapiz(c); d.rectangle((1, 1, 300, 166), fill=C["cream"], outline=C["ink"], width=2); texto(c, 151, 8, "EL ECO DE BROOKLYN", 8, "slate", None, True); d.line((8, 19, 293, 19), fill=C["ink"]); d.line((8, 21, 293, 21), fill=C["ink"]); texto(c, 151, 28, "CADENA PERPETUA", 16, "ink", None, True); texto(c, 151, 48, "PARA EL HOMBRE QUE VENDIÓ", 8, "ink", None, True); texto(c, 151, 60, "EL PUENTE DE BROOKLYN", 8, "ink", None, True); d.rectangle((14, 76, 204, 156), fill=C["ice"], outline=C["ink"]); pega(c, puente_lado(186, 70), 16, 84); [d.line((214, y, 288 - y % 22, y), fill=C["grey"]) for y in range(78, 158, 6)]; return c


def s_titular(t):
    q = cl((t - ini(31)) / .5); im = giro(t, "wine", "choco", 5); s = portada12(); mira_(im, gira(G_(s, .3 + .7 * q), 360 * (1 - q)) if q < 1 else s, 192, 92); return im


son(ini(31), "zas", .9); son(ini(31) + .5, "prensa", 1.0)
P += [(23, 0, s_1928), (24, 0, s_viejo), (25, 0, s_vestido), (26, 0, s_doce), (27, 0, s_cheque), (28, 0, s_ley), (29, 0, s_toda), (30, 0, s_periodicos), (31, 0, s_titular)]


# ============ 3. FELIZ AÑO NUEVO, SHERIFF ============
def s_preso(t):
    b, c = cuando(32, "Veinte") - .1, cuando(32, "estaba preso") - .1
    if t < b: im = giro(t, "green", "pine", 4); presentador(im, 26, 84, t, 32, "pillo", 0); pone(im, foto12(GEO, 92, 104, "PARKER"), t, cuando(32, "Parker") - .1, 268, 84); return im
    im = celda().copy(); cara(im, "geol", 132, 72, t, None, "pillo", 0); rejas(im, 1 if t > c else 0, 52) if t > c else None; entra(im, placa("VEINTE AÑOS ANTES", "ink", "gold", t=16), t, b, 14, 14, -290); return im


son(ini(32), "zas", .4); son(cuando(32, "Parker"), "papel", .7); son(cuando(32, "Veinte"), "zas", .7); son(cuando(32, "estaba preso"), "cerrojo", 1.1)


def s_escoba(t):
    b = cuando(33, "Porque") - .1; im = oficina12(False, ("DICIEMBRE", "30")).copy(); x = 120 + 26 * math.sin(t * 2.6); e = gira(escoba12(), 16 * math.sin(t * 2.6)); fig(im, "geol", x, 196, "anda", int(t * 5), math.cos(t * 2.6) < 0, k=1.6); mira_(im, e, x + (26 if math.cos(t * 2.6) > 0 else -26), 140); r = random.Random(int(t * 6)); d = lapiz(im); [d.rectangle((x + r.randint(-60, 60), 190 + r.randint(-8, 6), x + r.randint(-60, 60) + 1, 191), fill=C["sand"]) if False else d.point((x + r.randint(-60, 60), 188 + r.randint(-8, 6)), fill=C["sand"]) for _ in range(18)]
    entra(im, placa("PRESO DE CONFIANZA", "ink", "gold"), t, b, 108, 22, 0, -50); return im


[son(ini(33) + k * .6, "papel", .5) for k in range(6)]; son(cuando(33, "Porque"), "pop", .8)


def s_nuevo(t):
    b, c = cuando(34, "Y con") - .1, cuando(34, "Es su") - .1; im = oficina12(False, ("ENERO", "1") if t > ini(34) + .4 else ("DICIEMBRE", "31")).copy()
    if t > b: k = sale(t - b, .5); puerta12(im, k); cara(im, SHE, 158 + 90 * (1 - k) if False else 170, 72, t, None, "pillo", 0) if k > .3 else None
    if t > c: entra(im, placa("PRIMER DÍA", "white", "blue", t=16), t, c, 14, 90, -180)
    return im


son(ini(34) + .4, "campana", .9); son(cuando(34, "Y con"), "cerrojo", .8); son(cuando(34, "Y con") + .3, "paso", .9); son(cuando(34, "Es su"), "pop", .8)


def s_abrigo(t):
    b, c = cuando(35, "y se quita") - .1, cuando(35, "Un abrigo") - .1
    if t < c:
        im = oficina12(t > c).copy(); cara(im, SHE if t < b + .2 else "sher0", 40, 72, t, None, "pillo", 1); t < b and entra(im, placa("¡BUENOS DÍAS!", "ink", "white"), t, cuando(35, "saluda") - .1, 160, 60, 0, -20)
        if t > b + .2: q = cl((t - b - .2) / .5); mira_(im, abrigo12(), 100 + 117 * q, 110 - 40 * 4 * q * (1 - q) - 12 * q)
        return im
    im = tinte(oficina12(False), "ink", .45); g = capa(W, H); dg = lapiz(g); dg.polygon([(192 - 20, 0), (192 + 20, 0), (192 + 100, H), (192 - 100, H)], fill=C["cream"]); a = np.array(g); yy, xx = np.indices(a.shape[:2]); a[(xx + yy) % 2 == 0] = 0; im.alpha_composite(Image.fromarray(a)); s = min(1, rebote(t - c, .5)); mira_(im, G_(abrigo12(), 1.25), 192, 98 + 120 * (1 - s)); [destello(im, x, y, t + x) for x, y in ((138, 60), (250, 80), (150, 140), (240, 150))]; return im


son(ini(35), "cerrojo", .5); son(cuando(35, "saluda"), "pop", .7); son(cuando(35, "y se quita") + .2, "zas", .7); son(cuando(35, "Un abrigo"), "brillo", 1.2); son(cuando(35, "enorme"), "campana", .5)


def s_miraabrigo(t):
    b, c = cuando(36, "Mira la puerta") - .1, cuando(36, "Y se lo") - .1; im = oficina12(t < c).copy()
    if t < c: cara(im, "geol", 14, 72, t, None, "firme" if t < b else "pillo", 1); d = lapiz(im); (flecha(im, 128, 60, 170, 60) if t < b else flecha(im, 262, 60, 288, 60)); return im
    pega(im, gira(escoba12(), -8), 252, 60); cara(im, GEA, 36, 72, t, None, "pillo", 0, t > c + .8); [destello(im, x, y, t + x) for x, y in ((30, 90), (170, 100))] if t < c + .9 else None; return im


son(ini(36), "bip", .5); son(cuando(36, "Mira la puerta"), "bip", .5); son(cuando(36, "Y se lo"), "zas", 1.0); son(cuando(36, "Y se lo") + .5, "brillo", .6)


def s_cruza(t):
    b = cuando(37, "Los guardias") - .1; c = cuando(37, "Pero el") - .1; q = cl((t - ini(37)) / (fin(37) - ini(37))); cam = 300 * q; im = galeria12(cam)
    if t > c: cara(im, GEA, 132, 74, t, None, "firme", 0); entra(im, placa("EL ABRIGO, SÍ", "ink", "gold"), t, c + .2, 138, 24, 0, -50); return im
    for k in range(4):
        x = 150 + 150 * k - cam * 1.0; fig(im, f"guar{k % 3}", x, 186, "viva" if x < 260 else "pie", izq=x > 192, k=1.35)
    fig(im, pielito(int(t * 3)), 192, 196 - int(t * 6) % 2, k=1.6); t > b and t < c and entra(im, placa("¿ESE QUIÉN ES?", "ink", "white"), t, b + .3, 238, 34, 0, -50); return im


pasos(ini(37), fin(37), .5, 1.1); son(cuando(37, "Los guardias") + .3, "pop", .6); son(cuando(37, "Pero el"), "golpe", .7)


def s_feliz(t): im = galeria12(200); cara(im, "guar1", 24, 72, t, 38, "pillo", 1); saludo12(im, 24, 72); cara(im, GEA, 236, 72, t, None, "firme" if t < fin(38) - .4 else "pillo", -1 if t < fin(38) - .4 else 0); return im


son(ini(38), "golpe", .7); son(fin(38) - .3, "brillo", .5)


def s_ultima(t):
    q = cl((t - ini(39)) / 1.2); im = salida12(t); fig(im, "guar2", 172, 190, "viva", k=1.4); fig(im, pielito(int(t * 4) if q < 1 else 0, False, "anda" if q < 1 else "pie"), 20 + 88 * q, 194, k=1.55)
    if q >= 1: texto(im, 110, 40, "...", 16, "white", centro=True)
    return im


pasos(ini(39), ini(39) + 1.2, .3, 1.0); son(cuando(39, "se paró"), "tic", .8)


def s_loquequiera(t):
    b, c = cuando(40, "mientras") - .1, cuando(40, "le pidiera") - .1
    if t < c: im = salida12(t); cara(im, "guar2", 226, 72, t, None, "normal", -1); cara(im, GEA, 20, 72, t, None, "firme", 1); d = lapiz(im); k = sale(t - ini(40), .4); [d.line([(150 if s < 0 else 234, 174), (192 + s * (22 - 20 * k), 156 + 2 * math.sin(t * 14))], fill=C[c_], width=w) for s in (-1, 1) for c_, w in (("ink", 18), ("brown" if s < 0 else "navy", 14))]; d.ellipse((180, 146 + 2 * math.sin(t * 14), 206, 168 + 2 * math.sin(t * 14)), fill=C["skin"], outline=C["ink"]); d.line((193, 149, 191, 164), fill=C["skin3"]); return im
    im = degradado([(0, "sky"), (80, "ice"), (150, "white")]).copy(); pega(im, rascacielos(4, W, 80, "sky", "ice", (20, 64)), 0, 76); d = lapiz(im); d.rectangle((0, 154, W, H), fill=C["white"]); q = t - c; _p = Image.new("RGBA", (112, H)); _piedra(_p, 164); im.paste(_p, (0, 0)); d = lapiz(im); d.rectangle((62, 40, 112, 178), fill=C["ink"], outline=C["grey"], width=3); fig(im, "sher0", 88, 184, "viva", k=1.3); dice(im, 40, 12, ("¿Y MI ABRIGO?",), 50); x = 190 + 46 * q; [lapiz(im).ellipse((xx, 184 + (xx // 14 % 2) * 4, xx + 5, 187 + (xx // 14 % 2) * 4), fill=C["ice"]) for xx in range(118, int(x), 14)]; fig(im, pielito(int(t * 5)), x, 192, k=1.5); nieve(im, t, 90); return im


son(ini(40), "golpe", .5); [son(ini(40) + .3 + k * .4, "paso", .5) for k in range(5)]; son(cuando(40, "le pidiera"), "zas", .7); son(cuando(40, "le pidiera") + .1, "pito", .5); pasos(cuando(40, "le pidiera"), fin(40), .3, .7)


def s_mundo(t):
    im = mapa12().copy(); b = cuando(41, "Y más") - .1
    for k, (w, x, y, xx, yy, s) in enumerate((("Nueva York", 98, 62, 70, 128, "NUEVA YORK"), ("Washington", 92, 72, 192, 132, "WASHINGTON"), ("Hong Kong", 312, 98, 314, 134, "HONG KONG"))):
        a = cuando(41, w) - .1
        if t > a: d = lapiz(im); d.line((x, y, xx, yy - 24), fill=C["red"], width=2); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["red"], outline=C["ink"]); pone(im, _aby(k), t, a, xx, yy); pega(im, placa(s, "ink", "gold"), xx - ancho(s) // 2 - 4, yy + 30)
        if t > b + .1 + k * .3: mira_(im, visto(26) if False else placa("IGUAL", "white", "green"), xx, yy - 6)
    return im


@lru_cache(None)
def _aby(k): s = prensa8(("EL ABRIGO", "DEL SHERIFF"), 106, 62, ("LA GACETA", "EL CAPITAL", "EL PUERTO")[k]); return s


[son(cuando(41, w), "pop", .9) for w in ("Nueva York", "Washington", "Hong Kong")]; [son(cuando(41, "Y más") + .2 + k * .3, "tecla", .8) for k in range(3)]


def s_fijate(t):
    b = cuando(42, "Porque") - .1; im = giro(t, "green", "pine", 4); presentador(im, 132, 84, t, 42, "firme" if t < b else "pillo", 0); mira_(im, G_(abrigo12(), .8), 56, 104); visto(im, 86, 146) if t > ini(42) + .4 else None
    if t > b: mira_(im, puente_lado(110, 60, "tan", "cream", "sand"), 322, 104); texto(im, 322, 90, "?", 24, "gold", centro=True, sombra="ink")
    return im


son(ini(42) + .4, "brillo", .6); son(cuando(42, "Porque"), "bip", .7)
P += [(32, 0, s_preso), (33, 0, s_escoba), (34, 0, s_nuevo), (35, 0, s_abrigo), (36, 0, s_miraabrigo), (37, 0, s_cruza), (38, 0, s_feliz), (39, 0, s_ultima), (40, 0, s_loquequiera), (41, 0, s_mundo), (42, 0, s_fijate)]


# ============ 4. ¿Y EL RECIBO? ============
def hilo(im, x0, y0, x1, y1, k=1): d = lapiz(im); d.line((x0, y0, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k), fill=C["red"], width=2)


def s_tablon(t):
    b = cuando(43, "¿Cuánto") - .1; im = corcho12().copy(); a = ini(43) + .3
    for k, (x, y, s) in enumerate(((70, 48, "PRECIO"), (314, 48, "COMPRADOR"), (192, 160, "FECHA"))):
        q = sale(t - a - .25 * k, .3) if t > a + .25 * k else 0; q and hilo(im, 192, 92, x, y, q)
        if q >= 1: pega(im, placa(s, "ink", "gold" if not (k == 0 and t > b) else "white"), x - ancho(s) // 2 - 5, y - 9 + (int(t * 6) % 2 if k == 0 and t > b else 0))
    d = lapiz(im); d.rectangle((118, 56, 266, 128), fill=C["white"], outline=C["ink"], width=2); d.rectangle((123, 61, 261, 118), fill=C["sky"]); pega(im, puente_lado(136, 54), 124, 62); d = lapiz(im); d.ellipse((188, 50, 197, 59), fill=C["red"], outline=C["ink"])
    if t > b: texto(im, 70, 66, "¿?", 16, "red", centro=True)
    return im


[son(ini(43) + .3 + .25 * k, "tic", .9) for k in range(3)]; son(cuando(43, "¿Cuánto"), "bip", .8)


def _gira12(v, t, sem):
    """Símbolos borrosos de un rodillo en marcha."""
    d = lapiz(v); r = random.Random(sem + int(t * 16)); [d.rectangle((r.randint(4, 30), y, r.randint(40, 66), y + 5), fill=C[r.choice(("grey", "ice", "sand"))]) for y in range(2, 62, 9)]


def tragaperras(im, t, A, B, C_, x=27, y=8, cola=None, pal=0):
    """A, B, C_: listas de (instante, contenido); contenido = texto, tupla de textos, imagen o None (girando)."""
    pega(im, maquina12(pal), x, y)
    for k, L in enumerate((A, B, C_)):
        v = Image.new("RGBA", (69, 61), C["white"]); ult = None
        for a, z in L:
            if t >= a: ult = (a, z)
        if ult is None or ult[1] is None or t - ult[0] < .14: _gira12(v, t, k)
        else:
            z = ult[1]; dy = int(10 * (1 - sale(t - ult[0] - .14, .12)))
            if isinstance(z, Image.Image): pega(v, z, (69 - z.width) // 2, 61 - z.height - dy)
            else: z = (z,) if isinstance(z, str) else z; [texto(v, 35, (18 if s == "?" else 31 - 6 * len(z) + 13 * j + 2) - dy, s, 24 if s == "?" else 16 if ancho(s, 16) < 66 and len(z) == 1 else 8, "wine", None, True) for j, s in enumerate(z)]
        im.paste(v.convert("RGB"), (x + 32 + 82 * k, y + 46))
    if cola: texto(im, x + 150, y + 143, cola, 8, "gold", centro=True)


def mini(q, w=60): s = (q() if callable(q) else RET(q)()); return s.resize((w, int(s.height * w / s.width)), Image.NEAREST)


@lru_cache(None)
def trio12(): c = capa(69, 60); [pega(c, mini(q, 40), x, y) for q, x, y in (("oes0", -4, 10), ("oes2", 32, 10), ("oes1", 14, 18))]; return c


PRE = [(cuando(44, "Cincuenta mil") - .15, "50.000 $"), (cuando(44, "Cinco mil") - .15, "5.000 $"), (cuando(44, "Mil de") - .15, ("1.000 $", "Y PLAZOS"))]
CLI = [(cuando(45, "Un granjero") - .15, mini("granj")), (cuando(45, "Un comerciante") - .15, mini("indi")), (cuando(45, "Un grupo") - .15, trio12())]
VEC = [(cuando(46, "Una.") - .15, "1"), (cuando(46, "O dos,") - .15, "2"), (cuando(46, "y la segunda") - .1, ("2", "A MITAD", "DE PRECIO")), (cuando(46, "O dos por") - .15, ("2 POR", "SEMANA"))]


def s_maq(t):
    im = giro(t, "mag", "dusk", 5); n = 44 if t < ini(45) - .12 else 45 if t < ini(46) - .12 else 46; u = max([a for a, _ in PRE + CLI + VEC if a <= t] or [0]); pal = max(0, 1 - abs(t - u - .12) / .18) if u else 0
    tragaperras(im, t, PRE, CLI, VEC, 27, 6 + (1 if t - u < .3 and int(t * 20) % 2 else 0), {44: "¿CUÁNTO COSTÓ?", 45: "¿QUIÉN LO COMPRÓ?", 46: "¿CUÁNTAS VECES?"}[n], round(pal, 1)); return im


[(son(a, "engranaje", .6), son(a + .26, "cerrojo", .8)) for a, _ in PRE + CLI + VEC]


def s_libertad(t):
    b = cuando(47, "le apuntó") - .1; im = rio12(t, "dia", con=False); pega(im, libertad12(170), 236, 6 + 0); d = lapiz(im); d.rectangle((222, 172, 350, 186), fill=C["green"], outline=C["ink"]); pone(im, prensa8(("DOS VECES", "POR SEMANA"), 150, 96, "PRENSA DE 1928"), t, ini(47) + .1, 100, 86)
    if t > b: k = min(1, rebote(t - b, .4)); pega(im, gira(etiq12("VENDIDA", "red", 16), 8 * math.sin(t * 3)), 256 + 4, -30 + 44 * k) if False else pega(im, gira(etiq12("SE VENDE", "red"), 10 * math.sin(t * 3)), 278, -30 + 52 * k)
    return im


son(ini(47) + .1, "prensa", .9); son(cuando(47, "le apuntó"), "pop", .9); son(cuando(47, "Estatua"), "campana", .6)


ANYO = [(cuando(48, w) - .12, w.strip("., ")) for w in ("1885", "1895", "1900", "1901")]


def s_fechas(t):
    im = giro(t, "wine", "red", 7); u = max([a for a, _ in ANYO if a <= t] or [0]); tr = 2 if u and t - u < .35 else 0; tragaperras(im, t, [(0, "50.000 $")], [(0, mini("granj"))], ANYO, 27 + tr * (1 if int(t * 24) % 2 else -1), 6, "¿CUÁNDO FUE?", round(max(0, 1 - abs(t - u - .12) / .18), 1) if u else 0)
    for a, _ in ANYO: humo(im, 292 + 20 * math.sin(a * 9), 26, t - a - .1, .7)
    if t > ANYO[-1][0]: [humo(im, x, 30, (t - ANYO[-1][0] - k * .2) % .8, .7) for k, x in enumerate((60, 150, 260))]
    return im


[(son(a, "engranaje", .8), son(a + .26, "cerrojo", 1.0)) for a, _ in ANYO]; son(ANYO[-1][0] + .4, "mecha", .7)


def s_comprador(t):
    im = corcho12().copy(); pone(im, G_(foto12("granj", 72, 84, "", interr=True), 1.7), t, ini(49) + .1, 192, 92); [hilo(im, 192, 32, x, y) for x, y in ((40, 40), (344, 40))]; pega(im, placa("COMPRADOR", "ink", "gold"), 22, 34); pega(im, placa("¿NOMBRE?", "ink", "gold"), 306, 34); return im


son(ini(49) + .1, "golpe", .8)


def s_nada(t):
    b = cuando(50, "nadie") - .1; im = giro(t, "slate", "coal", 3) if False else tinte(giro(t, "slate", "coal", 3), "ink", .2); tragaperras(im, t, [(0, "?")], [(ini(50) - .1, "?")], [(0, "?")], 27, 6, "SIN PREMIO" if t > b else "", 0); return im


son(ini(50), "golpe", .7); son(cuando(50, "nadie"), "apaga", .8)


def s_multiplica(t):
    b, c = cuando(51, "Tú multiplica") - .1, cuando(51, "por unos") - .1; im = giro(t, "green", "pine", 5); presentador(im, 26, 84, t, 51, "pillo", 1); tx = "2" if t < cuando(51, "Lo de") + .6 else "2x52" if t < c else "2x52x" + "?" * 1; mira_(im, calcu12(tx, int(t * 9) % 12 if t > cuando(51, "Lo de") else -1), 282 + (int(t * 22) % 3 - 1 if t > c else 0), 98)
    if t > b: [humo(im, x, 26, (t + k * .3) % .9, .8) for k, x in enumerate((246, 284, 318))]
    return im


[son(cuando(51, "Lo de") + k * .32, "tecla", .7) for k in range(12)]; son(cuando(51, "por unos"), "mecha", .7)


def s_tresmil(t):
    q = cl((t - ini(52) - .2) / 2.2); im = giro(t, "navy", "blue", 4); c = capa(262, 142); d = lapiz(c); d.rectangle((1, 1, 260, 140), fill=C["white"], outline=C["ink"], width=2); d.rectangle((1, 1, 260, 16), fill=C["slate"], outline=C["ink"]); [d.ellipse((6 + 11 * j, 5, 13 + 11 * j, 12), fill=C[v]) for j, v in enumerate(("red", "gold", "mint"))]; texto(c, 131, 26, "VENTAS DEL PUENTE", 8, "slate", None, True); texto(c, 131, 42, "+" + miles(3000 * q), 32, "red", None, True); pega(c, puente_lado(140, 50), 61, 84); mira_(im, c, 192, 92)
    if t > fin(52) - .5: texto(im, 0, 0, "", 8)
    return im


[son(ini(52) + .2 + k * .1, "tic", .7) for k in range(22)]; son(ini(52) + 2.4, "brillo", .8)
P += [(43, 0, s_tablon), (44, 0, s_maq), (47, 0, s_libertad), (48, 0, s_fechas), (49, 0, s_comprador), (50, 0, s_nada), (51, 0, s_multiplica), (52, 0, s_tresmil)]


# ============ 5. DOS POR UNO ============
def s_fichas(t):
    b, c = cuando(53, "George") - .1, cuando(53, "Y un tal") - .1; im = giro(t, "sky", "blue", 3)
    if t < b: presentador(im, 26, 84, t, 53, "normal", 1); d = lapiz(im); d.rounded_rectangle((180, 70, 366, 96), 12, fill=C["white"], outline=C["ink"], width=2); s = "vendedor del puente"[:int(cl((t - ini(53) - .6) / 1.6) * 19)]; texto(im, 192, 79, s + ("_" if int(t * 4) % 2 else ""), 8, "ink", None); pega(im, lupa(10), 340, 72); return im
    pone(im, wiki12("geo0", "G. PARKER"), t, b, 100, 92); pone(im, wiki12("mccl", "W. McCLOUNDY"), t, c, 284, 92); return im


[son(ini(53) + .6 + k * .1, "tecla", .6) for k in range(15)]; son(cuando(53, "George"), "pop", .9); son(cuando(53, "Y un tal"), "pop", .9)


def s_tedebo(t):
    im = giro(t, "sky", "blue", 3); cara(im, "mccl", 34, 72, t, None, "pillo", 1); c = capa(150, 92); d = lapiz(c); d.rectangle((1, 1, 148, 90), fill=C["cream"], outline=C["ink"], width=2); texto(c, 75, 14, "TE DEBO", 16, "wine", None, True); texto(c, 75, 40, "UNOS CUANTOS $", 8, "ink", None, True); d = lapiz(c); [d.line((16, y, 134, y), fill=C["grey"]) for y in (56,)]; from_ = None; d.line([(26, 74), (36, 64), (42, 78), (54, 66), (60, 76), (90, 70)], fill=C["navy"], width=2); pone(im, gira(c, -5), t, ini(54) + .15, 262, 92); return im


son(ini(54) + .15, "papel", 1.0)


def s_dosfechas(t):
    b = cuando(55, "A Parker") - .1; im = comisaria12().copy(); pega(im, fpoli12("mccl", "McCLOUNDY", "DETENIDO"), 48, 14); pone(im, placa("VERANO DE 1928", "ink", "gold"), t, cuando(55, "en el verano") - .1, 111, 164)
    if t > b: pone(im, fpoli12(GEO, "PARKER", "CONDENADO"), t, b, 274, 80); pone(im, placa("DICIEMBRE DE 1928", "ink", "gold"), t, cuando(55, "en diciembre") - .1, 274, 164)
    return im


son(ini(55), "papel", .8); son(cuando(55, "en el verano"), "sello", .9); son(cuando(55, "A Parker"), "papel", .8); son(cuando(55, "en diciembre"), "sello", .9)
ALIAS = ("PARKER", "McCLOUNDY", "O'BRIEN", "WARDEN", "Y OTRO", "Y OTRO MÁS")


def s_misma(t):
    a, b = cuando(56, "son la misma") - .1, cuando(56, "Usaba") - .1
    if t < b:
        im = comisaria12().copy(); q = sale(t - a, .5) if t > a else 0; x0, x1 = 48 + 80 * q, 211 - 82 * q; m = (t * 1.6) % 2; m = m if m < 1 else 2 - m
        [pega(im, fpoli12(None, n, "") if q < .1 else fpoli12(None if q < 1 else "mccl" if int(t * 5) % 2 else GEO, n if q < 1 else "¿¿??", ""), x, 14) for n, x in (("McCLOUNDY", x0), ("PARKER", x1))]
        if q < .1: d_ = (t * 1.6) % 2 >= 1; fig(im, "geov", 111 + 163 * m, 116, "anda", int(t * 12), d_, k=1.1); d = lapiz(im); [d.line((111 + 163 * m + (30 if d_ else -30) + (k * 6 if d_ else -k * 6), 60 + 14 * k, 111 + 163 * m + (44 if d_ else -44) + (k * 6 if d_ else -k * 6), 60 + 14 * k), fill=C["ice"], width=2) for k in range(3)]
        elif q >= 1: sella(im, "EL MISMO", t, a + .55, 192, 64, "red", 8, 16)
        return im
    im = comisaria12().copy(); L = tuple(ALIAS[k % 6] for k in range(14)); s = tira12(L); y = 150 - min(s.height, 96 * (t - b) * .55 + 10); c = capa(W, 150); pega(c, s, 128, int(y)); im.alpha_composite(c, (0, 0)); d = lapiz(im); d.rounded_rectangle((104, 138, 280, 184), 6, fill=C["grey"], outline=C["ink"], width=2); d.rectangle((120, 144, 264, 150), fill=C["ink"]); d.ellipse((256, 160, 266, 170), fill=C["mint" if int(t * 6) % 2 else "green"], outline=C["ink"]); texto(im, 176, 162, "NOMBRES", 8, "ink", None, True); cara(im, "guar0", -8, 72, t, None, "susto", 1); return im


[son(ini(56) + k * .3, "paso", .7) for k in range(9)]; son(cuando(56, "son la misma"), "zas", .8); son(cuando(56, "son la misma") + .5, "sello", 1.1); [son(cuando(56, "Usaba") + k * .2, "tecla", .8) for k in range(18)]


def s_repetido(t):
    b = cuando(57, "Y al que") - .1; im = pared().copy(); pone(im, G_(foto12("granj", 72, 84, "", interr=True), 1.3), t, cuando(57, "Al que") - .1, 82, 84); pega(im, placa("COMPRADOR", "ink", "gold"), 41, 154)
    if t > b: pone(im, G_(foto12("geo0", 72, 84), 1.15), t, b, 236, 80); pone(im, G_(foto12("geo0", 72, 84), 1.15), t, cuando(57, "repetido") - .15, 326, 88); pega(im, placa("VENDEDOR", "ink", "gold"), 246, 154)
    return im


son(cuando(57, "Al que"), "papel", .7); son(cuando(57, "Y al que"), "papel", .8); son(cuando(57, "repetido"), "pop", 1.1)


def s_brown(t):
    im = hemeroteca12().copy(); cara(im, "invest", 40, 72, t, None, "firme" if t < cuando(58, "se puso") else "pillo", 1); b = cuando(58, "se puso") - .1; entra(im, placa("PETER JENSEN BROWN", "ink", "gold"), t, cuando(58, "Peter") - .1, 176, 30, 220)
    if t > b: q = t - b; mira_(im, prensa8(("NOTICIAS",), 150, 100, "1895"), 272, 104); mira_(im, G_(lupa(), 2.2), 262 + 34 * math.sin(q * 2.4), 112 + 14 * math.sin(q * 3.7))
    return im


son(cuando(58, "Peter"), "pop", .7); son(cuando(58, "se puso"), "papel", .9); son(cuando(58, "los periódicos"), "papel", .7)


def s_nilinea(t):
    b = cuando(59, "no encontró") - .15; im = tinte(hemeroteca12(), "ink", .45); k = int(t * 9)
    if t < b: A = 1880 + int(47 * cl((t - ini(59)) / (b - ini(59)))); mira_(im, gira(prensa8((("NIEVE",), ("TRENES",), ("BODAS",), ("VAPORES",), ("SUBASTA",))[k % 5], 170, 126, str(A)), (-3, 2, 0, 4, -2)[k % 5]), 192, 92)
    else: mira_(im, prensa8(("",), 170, 126, "1927"), 192, 92); rotulin(im, 192, 70, 170, "RESULTADOS", "0", "red", 24)
    return im


[son(ini(59) + k * .12, "papel", .4) for k in range(int((cuando(59, "no encontró") - ini(59)) / .12))]; son(cuando(59, "no encontró"), "golpe", 1.0)


def s_jefe(t):
    b = cuando(60, "publicó") - .1; im = comisaria12().copy(); cara(im, "byrn", 30, 72, t, None, "firme", 1); pone(im, libro12(), t, b, 268, 94, dy=90); entra(im, placa("1895", "ink", "gold", t=16), t, ini(60) + .1, 14, 14, -90); return im


son(ini(60) + .1, "zas", .6); son(cuando(60, "publicó"), "golpe", 1.1); son(cuando(60, "más de"), "pop", .7)


def s_album(t):
    b = cuando(61, "¿Y el") - .1; im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["green"]) for y in range(6, H, 14)]; mira_(im, album12(t > b), 192, 96)
    if t < b: k = int((t - ini(61)) * 3) % 12; mira_(im, lupa(), 27 + 14 + 16 + (k % 6 % 3) * 48 + (k // 6) * 156 + 6, 10 + 26 + (k % 6 // 3) * 76 + 14)
    elif t > cuando(61, "Tampoco") - .1: mira_(im, placa("TAMPOCO", "white", "red", t=16), 108, 96)
    return im


[son(ini(61) + k * .33, "tic", .7) for k in range(9)]; son(cuando(61, "¿Y el"), "bip", .8); son(cuando(61, "Tampoco"), "golpe", .9)


def s_otro(t):
    b = cuando(62, "Uno que") - .1; im = tinte(hemeroteca12(), "ink", .55); k = sale(t - cuando(62, "se encontró") + .1, .5) if t > cuando(62, "se encontró") - .1 else 0; cara(im, "invest", 20, 72, t, None, "susto" if k else "firme", 1)
    if k: s = silueta(retrato("bas1"), "ink", "gold"); pega(im, s, 226, 74 + 150 * (1 - k)); up = sale(t - b, .4) if t > b else 0; d = lapiz(im); up and d.line([(338, 190), (352, 150), (350, 176 - 84 * up)], fill=C["ink"], width=16); up and d.ellipse((341, 162 - 84 * up, 359, 184 - 84 * up), fill=C["ink"], outline=C["gold"]); t > b and pega(im, placa("¿QUIÉN?", "ink", "gold"), 256, 40)
    return im


son(cuando(62, "se encontró"), "zas", .8); son(cuando(62, "Uno que"), "campana", .6)
P += [(53, 0, s_fichas), (54, 0, s_tedebo), (55, 0, s_dosfechas), (56, 0, s_misma), (57, 0, s_repetido), (58, 0, s_brown), (59, 0, s_nilinea), (60, 0, s_jefe), (61, 0, s_album), (62, 0, s_otro)]


# ============ 6. MEDIO PUENTE Y UN OSO ============
def s_corelli(t):
    b = cuando(63, "Un comerciante") - .1; im = muelle11(t); q = cl((t - ini(63)) / 1.6)
    if t < b: fig(im, "core", 60 + 60 * q, 196, "anda", int(t * 7), k=1.5); entra(im, placa("MAYO DE 1900", "ink", "gold", t=16), t, ini(63) + .1, 14, 30, -220); return im
    cara(im, "core", 40, 72, t, None, "firme", 1); pega(im, maleta(), 150, 160) if False else None; entra(im, placa("LUIGI CORELLI", "ink", "gold", t=16), t, cuando(63, "Luigi") - .1, 160, 34, 230); return im


son(ini(63), "sirena", .5); son(ini(63) + .1, "zas", .5); son(cuando(63, "Luigi"), "golpe", .7)


def s_portazo(t):
    a, b = cuando(64, "con un intérprete") - .1, cuando(64, "un enfado") - .1; im = abogados12().copy(); q = cl((t - ini(64) - .2) / .25)
    if t < a: d = lapiz(im); q >= .5 and (d.rectangle((148, 16, 236, 128), fill=C["sand"]), d.polygon([(146, 14), (124, 26), (124, 140), (146, 128)], fill=C["brown"], outline=C["ink"])); fig(im, "core", 192, 176 - 0, "pie", k=1.5) if q >= .5 else None; cara(im, "abo12", 252, 76, t, None, "susto" if q >= .5 else "normal", -1); dx = 3 * math.sin(t * 60) if 0 < t - ini(64) - .3 < .4 else 0; return im if not dx else im.transform(im.size, Image.AFFINE, (1, 0, dx, 0, 1, 0), Image.NEAREST)
    cara(im, "core", 14, 74, t, None, "firme", 1); cara(im, "intr", 124, 80, t + 1, None, "normal", 1); cara(im, "abo12", 252, 76, t, None, "normal", -1)
    if t > b: humo(im, 48, 66, (t - b) % .9, .8); humo(im, 100, 66, (t - b + .45) % .9, .8)
    return im


son(ini(64) + .25, "golpe", 1.3); son(cuando(64, "con un intérprete"), "paso", .8); son(cuando(64, "un enfado"), "mecha", .7)


def s_quinientos(t):
    b = cuando(65, "Le han vendido") - .1; im = giro(t, "wine", "choco", 4)
    if t < b: mira_(im, amplia(cartera(), 1) if False else fajo(5), 192, 110) if False else None; pone(im, G_(fajo(5), 2.6), t, ini(65), 192, 100); pone(im, placa("500 $", "ink", "gold", t=24), t, cuando(65, "quinientos") - .1, 192, 40); vuelan(im, billete(), t, ini(65) + .5, (192, 100), (400, 30), 9, .16, 30, .8, 120); return im
    pone(im, puente_lado(330, 118, "tan", "cream", "sand"), t, b, 192, 96); sella(im, "VENDIDO", t, cuando(65, "Brooklyn") - .1, 192, 96, "red", 10, 24); return im


son(cuando(65, "quinientos"), "moneda", 1.0); son(cuando(65, "Le han vendido"), "zas", .8); son(cuando(65, "Brooklyn"), "sello", 1.2)


def s_entero(t): im = abogados12().copy(); cara(im, "abo12", 132, 76, t, 66, "normal", -1); return im


def s_nono(t): im = abogados12().copy(); cara(im, "core", 132, 76, t, 67, "firme", 1 if int(t * 5) % 2 else -1); return im


def s_lado(t):
    k = 0 if t < ini(68) + .15 else 1; k = 2 if t > ini(69) - .05 else k; im = cielo("alba").copy(); d = lapiz(im); d.rectangle((0, 158, W, H), fill=C["blue"]); pega(im, corte12(k), 27, 40)
    if k: pega(im, placa("NUEVA YORK", "ink", "gold") if k == 1 else placa("NUEVA YORK", "grey", "slate"), 70, 22)
    if k == 2: pega(im, placa("EL ALCALDE", "ink", "gold"), 250, 22); s = mini("jef0", 70); pega(im, s, 262, 158 - s.height + 24 - 24)
    return im


son(ini(68) + .15, "tacha", 1.2); son(ini(69), "pop", .9)


def s_tiendas(t):
    b = cuando(70, "Y un oso") - .1; im = cielo("alba").copy(); d = lapiz(im); d.rectangle((0, 158, W, H), fill=C["green"]); d.line((0, 158, W, 158), fill=C["ink"], width=2)
    for k, (x, c) in enumerate(((66, "red"), (150, "blue"))): pone(im, G_(tienda12(c), 1.25), t, ini(70) + .1 + k * .3, x, 122)
    if t > b: k = min(1, rebote(t - b, .45)); pega(im, oso12(True, int(3 + 3 * math.sin(t * 9)) if t > cuando(70, "Central") else 0), 238, 46 + 180 * (1 - k)); entra(im, etiq12("OSO", "red", 16), t, b + .4, 296, 28, 60)
    return im


son(ini(70) + .1, "pop", .8); son(ini(70) + .4, "pop", .8); son(cuando(70, "Y un oso"), "golpe", 1.0); son(cuando(70, "Central"), "brillo", .6)


def s_acuario(t):
    b, c = cuando(71, "Ya había") - .1, cuando(71, "el acuario") - .15; im = abogados12().copy()
    if t < b: cara(im, "abo12", 132, 76, t, None, "normal", 0); return im
    if t < c: cara(im, "abo12", 250, 76, t, None, "pillo", -1); pone(im, carpeta12(), t, b, 120, 104); return im
    cara(im, "otro0", 14, 76, t, None, "pillo", 1); pone(im, acuario12(), t, c, 250, 92); return im


son(cuando(71, "Ya había"), "cajon", 1.0); son(cuando(71, "el acuario"), "burbujas", 1.1)


def s_hotel(t):
    b, c = cuando(72, "le dijeron") - .1, cuando(72, "y le vendieron") - .1; im = ayunta12(t > b + .2).copy(); q = cl((t - ini(72)) / 1.4)
    if t < c: fig(im, "otro1", 330 - 30 * q, 194, "anda" if q < 1 else "pie", int(t * 7), True, k=1.3); fig(im, "bas1", 250 - 10 * q, 194, "senala" if q >= 1 else "anda", int(t * 7), True, k=1.3)
    else: x = 300 - 46 * (t - c); so = G_(sofa8("red", "blush"), .9); fig(im, "otro1", x + 40, 196, "anda", int(t * 6), k=1.3) if False else fig(im, "otro1", x, 196, "anda", int(t * 6), True, k=1.3); pega(im, so, x - so.width // 2, 86 - (int(t * 6) % 2)); fig(im, "guar1", 60, 194, "senala", k=1.3); texto(im, 60, 74, "!", 24, "gold", centro=True, sombra="ink")
    return im


son(ini(72), "paso", .6); son(cuando(72, "le dijeron") + .2, "sello", .9); son(cuando(72, "y le vendieron"), "pito", .7); pasos(cuando(72, "y le vendieron"), fin(72), .25, .7)


def s_primera(t):
    b = cuando(73, "Y por fin") - .1; im = corcho12().copy(); pone(im, G_(foto12("core", 72, 84), 1.55), t, ini(73), 108, 84); d = lapiz(im)
    entra(im, placa("PRIMERA VENTA CONOCIDA", "white", "wine"), t, ini(73) + .4, 184, 40, 210); t > ini(73) + .4 and entra(im, placa("1900", "ink", "gold", t=24), t, ini(73) + .6, 220, 64, 170)
    if t > b: pone(im, placa("LUIGI CORELLI", "ink", "white", t=8), t, b, 276, 122); visto(im, 354, 122)
    return im


son(ini(73), "papel", .8); son(ini(73) + .4, "zas", .7); son(cuando(73, "Y por fin"), "brillo", 1.0)


def s_cuidado(t):
    b = cuando(74, "para que") - .1; im = giro(t, "slate", "coal", 3); pone(im, gira(burla12(), 4), t, cuando(74, "El periodista") - .1, 100, 92); cara(im, "core", 228, 72, t, None, "firme" if t < b else "pena", -1 if t < b else 0)
    if t > b: cruz(im, 100, 96, 44, 9)
    return im


son(ini(74), "golpe", .5); son(cuando(74, "El periodista"), "papel", .8); son(cuando(74, "para que"), "tacha", 1.0)


def s_pinzas(t):
    b = cuando(75, "con pinzas") - .1; im = giro(t, "green", "pine", 4); presentador(im, 26, 84, t, 75, "normal" if t < b else "pillo", 1); y = 118 if t < b else 104 + 4 * math.sin(t * 3); s = gira(G_(burla12(), .72), 0 if t < b else 5 * math.sin(t * 3)); mira_(im, s, 276, y)
    if t > b: pega(im, G_(pinzas12(), .8), 254, -30 + int(4 * math.sin(t * 3)) + 0)
    return im


son(ini(75), "zas", .4); son(cuando(75, "con pinzas"), "tic", 1.1)
P += [(63, 0, s_corelli), (64, 0, s_portazo), (65, 0, s_quinientos), (66, 0, s_entero), (67, 0, s_nono), (68, 0, s_lado), (70, 0, s_tiendas), (71, 0, s_acuario), (72, 0, s_hotel), (73, 0, s_primera), (74, 0, s_cuidado), (75, 0, s_pinzas)]


# ============ 7. CINCO DÓLARES ============
def s_tribunal(t):
    im = tribunalc12().copy(); [pega(im, silueta(espalda9("slate", "coal", "ink"), "coal", "ink"), x, y) for x, y in ((-20, 150), (62, 160), (150, 152), (236, 162), (312, 150))]; k = cl((t - ini(76)) / 3); im = luz(im, 192, 70, 90 + 150 * sale(k, 1), "ink", 60); return im


son(ini(76), "maza", .5)


@lru_cache(None)
def papelciu12():
    c = capa(116, 146); d = lapiz(c); d.rectangle((1, 1, 114, 144), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 6, 109, 139), outline=C["tan"]); texto(c, 58, 14, "CIUDADANÍA", 8, "navy", None, True); d.ellipse((44, 30, 72, 58), fill=C["gold"], outline=C["ink"]); texto(c, 59, 38, "*", 16, "wine", None, True) if False else d.polygon([(58 + (10 if j % 2 == 0 else 4) * math.sin(j * math.pi / 5), 44 - (10 if j % 2 == 0 else 4) * math.cos(j * math.pi / 5)) for j in range(10)], fill=C["wine"]); [d.line((16, y, 100 - y % 13, y), fill=C["grey"]) for y in range(70, 124, 8)]; d.line([(20, 132), (30, 126), (40, 134), (60, 128)], fill=C["navy"], width=2); return c


def s_papeles(t):
    im = tribunalc12().copy(); im = tinte(im, "ink", .35); [pone(im, gira(papelciu12(), a), t, ini(77) + .2 + .25 * k, x, 92) for k, (x, a) in enumerate(((94, 5), (192, 0), (290, -5)))]; entra(im, placa("NOVIEMBRE DE 1902", "ink", "gold"), t, ini(77), 14, 14, -190)
    a = cuando(77, "falsos") - .1; [sella(im, "FALSO", t, a + k * .2, x, 104, "red", 10, 8) for k, x in enumerate((94, 192, 290))]; return im


[son(ini(77) + .2 + .25 * k, "papel", .6) for k in range(3)]; [son(cuando(77, "falsos") + k * .2, "sello", .7) for k in range(3)]


def s_testigo(t): im = tribunalc12().copy(); cara(im, "testi", 60, 48, t, None, "firme", 1, b=.6 * abs(math.sin(t * 9)) if t > ini(78) + .6 else 0); d = lapiz(im); d.rectangle((30, 168, 210, H), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((24, 160, 216, 170), fill=C["tan"], outline=C["ink"]); cara(im, "comis12", 250, 72, t, None, "normal", -1); return im


def s_dos(t):
    b = cuando(79, "Tenían") - .1; im = muelle11(t, "dia", 200, 60, 280); cara(im, "comp0", 20, 72, t, None, "normal", 1 if t < b else 0); cara(im, "comp1", 128, 72, t + 1.3, None, "normal", 1 if t < b else 0); pone(im, panuelo12(), t, b, 316, 134); return im


son(ini(79), "ola", .4); son(cuando(79, "Tenían"), "moneda", .5)


def s_amable(t):
    b = cuando(80, "Si ponían") - .1; im = calle11(150) if False else _calle12().copy(); cara(im, "comp0", -14, 78, t, None, "normal", 1); cara(im, "comp1", 74, 78, t + 1.3, None, "normal", 1); cara(im, "bas1", 250, 72, t, None, "pillo", -1, b=.7 * abs(math.sin(t * 10)) if t < b + 1.5 else 0)
    if t < b: k = sale(t - cuando(80, "les conseguía") + .1, .4) if t > cuando(80, "les conseguía") - .1 else 0; k and (dice(im, 168, 8, (" " * 15, " " * 15, " " * 15), 118, col="ink"), pega(im, puente_lado(110, 36), 176, 14))
    else: pone(im, placa("5 $", "ink", "gold", t=16), t, cuando(80, "cinco") - .1, 46, 50); pone(im, placa("5 $", "ink", "gold", t=16), t, cuando(80, "cinco") + .3, 134, 50)
    return im


@lru_cache(None)
def _calle12():
    im = degradado([(0, "sky"), (90, "ice"), (140, "cream")]).copy(); d = lapiz(im); r = random.Random(12); x = -8
    while x < W:
        w = r.randint(50, 72); h = r.randint(92, 128); c = r.choice(("wine", "brown", "choco")); d.rectangle((x, 164 - h, x + w, 164), fill=C[c], outline=C["ink"]); d.rectangle((x - 2, 160 - h, x + w + 2, 166 - h), fill=C["tan"], outline=C["ink"]); [d.rectangle((q, y, q + 9, y + 14), fill=C["navy"], outline=C["sand"]) for q in range(x + 7, x + w - 9, 16) for y in range(176 - h, 150, 24)]; x += w
    d.rectangle((0, 164, W, H), fill=C["grey"]); d.line((0, 164, W, 164), fill=C["ink"], width=2); return im


son(cuando(80, "les conseguía"), "pop", .5); son(cuando(80, "cinco"), "moneda", .7); son(cuando(80, "cinco") + .3, "moneda", .7)


def s_pusieron(t):
    b = cuando(81, "Y se fueron") - .1
    if t < b: im = _calle12().copy(); fig(im, "bas1", 300, 196, "pie", 0, True, k=1.6); fig(im, "comp0", 110, 196, "senala", k=1.6); fig(im, "comp1", 180, 196, "senala", k=1.6); vuelan(im, moneda(7), t, ini(81) + .1, (200, 120), (290, 130), 2, .25, 20, .5, 0); return im
    q = (t - b) / 2.2; im = rio12(t, "dia", True); fig(im, "comp0", 40 + 90 * q, 198, "anda", int(t * 6), k=1.3); fig(im, "comp1", 4 + 90 * q, 198, "anda", int(t * 6) + 1, k=1.3); return im


son(ini(81) + .4, "moneda", .7); pasos(cuando(81, "Y se fueron"), fin(81), .3, .5)


def s_encontraron(t):
    b = cuando(82, "Al que") - .1; im = puente11(t, "dia"); dx = 0 if t < b else int(5 * math.sin((t - b) * 3)); pega(im, dorso12(0), 76 + dx, 80); pega(im, dorso12(1), 196 + (0 if t < b else int(5 * math.sin((t - b) * 3 + 2))), 76); return im


son(ini(82), "gaviota", .5)


def s_aqui(t):
    im = puente11(t, "dia"); pega(im, dorso12(0), 76, 80); pega(im, dorso12(1), 196, 76)
    for w, sp, x, y in (("Sin barrera", G_(barrera11(0, 190), .5), 64, 44), ("Sin gorra", gorra12(), 192, 42), ("Y sin", placa("50.000 $", "ink", "gold", t=8), 318, 44)):
        a = cuando(83, w) - .1
        if t > a: k = 1 - cl((t - a - .5) / .5); se_borra(im, sp, x - sp.width // 2, y - sp.height // 2, k)
    return im


[son(cuando(83, w) + .3, "apaga", .5) for w in ("Sin barrera", "Sin gorra", "Y sin")]


@lru_cache(None)
def pareja12(k=1.0): c = capa(80, 78); pega(c, figura("comp0", "pie", 0, True), 0, 2); pega(c, figura("comp1"), 26, 2); return c


def s_acera(t):
    im = rio12(t, "ocaso", True); b = cuando(84, "con cinco") - .1; fig(im, pareja12(), 192, 200); t > b and pone(im, placa("- 5 $", "ink", "cream"), t, b, 192, 104); return im


def s_sinnombre(t):
    im = tinte(tribunalc12(), "ink", .5); c = capa(212, 124); d = lapiz(c); d.rectangle((1, 1, 210, 122), fill=C["cream"], outline=C["ink"], width=2); texto(c, 106, 10, "EN LOS TRIBUNALES", 8, "ink", None, True); d.line((10, 22, 200, 22), fill=C["ink"]); [d.line((14, y, 196 - y * 7 % 17, y), fill=C["grey"]) for y in list(range(30, 54, 6)) + list(range(92, 116, 6))]; d.rectangle((14, 58, 196, 86), fill=C["white"], outline=C["tan"]); texto(c, 106, 68, "DOS ITALIANOS", 8, "ink", None, True); mira_(im, c, 192, 92)
    b = cuando(85, "sus nombres") - .1
    if t > b: k = sale(t - b, .4); d = lapiz(im); d.rectangle((194 - 96, 86 + 0, 98 + 184 * k, 114), outline=C["red"], width=3)
    return im


son(ini(85), "papel", .6); son(cuando(85, "sus nombres"), "pluma", .7)
P += [(76, 0, s_tribunal), (77, 0, s_papeles), (78, 0, s_testigo), (79, 0, s_dos), (80, 0, s_amable), (81, 0, s_pusieron), (82, 0, s_encontraron), (83, 0, s_aqui), (84, 0, s_acera), (85, 0, s_sinnombre)]


# ============ 8. EL PAISANO ============
def s_basso(t):
    b = cuando(86, "Se llamaba") - .1; im = _calle12().copy(); cara(im, "guar0", 2, 76, t, None, "firme", 1); cara(im, "guar1", 262, 76, t + 1, None, "firme", -1); cara(im, "bas1", 132, 70, t, None, "pena" if t < b else "pillo", 0); mira_(im, G_(esposas(), 1.5), 326, 40 + int(3 * math.sin(t * 5))); entra(im, placa("EDWARD BASSO", "ink", "gold", t=16), t, b, 60, 22, -280); return im


son(ini(86), "pito", .7); son(ini(86) + .3, "cerrojo", 1.0); son(cuando(86, "Se llamaba"), "golpe", .7)


def s_clave(t):
    b = cuando(87, "Lo del puente") - .1; im = giro(t, "green", "pine", 4)
    if t < b: presentador(im, 132, 84, t, 87, "pillo", 0); entra(im, G_(llave(), 2), t, ini(87) + .3, 262, 80, 120); return im
    k = sale(t - b - .3, .7) if t > b + .3 else 0; mira_(im, G_(puente_lado(300, 104, "tan", "cream", "sand"), 1 - .74 * k), 192 - 140 * k, 92 - 50 * k)
    for j, (sp, x, y) in enumerate(((papelciu12(), 118, 104), (ticket12((("TREN", 16, "wine"), ("A CANADÁ", 8, "ink"))), 218, 74), (pase12(), 292, 130))): pone(im, gira(sp, (6, -5, 4)[j]), t, b + .8 + .25 * j, x, y)
    return im


son(ini(87) + .3, "brillo", .7); son(cuando(87, "Lo del puente") + .3, "zas", .7); [son(cuando(87, "Lo del puente") + .8 + .25 * j, "papel", .8) for j in range(3)]


def s_primo(t):
    b, c = cuando(88, "Hablaba") - .1, cuando(88, "Unas veces") - .1; im = muelle11(t, "dia", 170, 62, 300)
    if t < b:
        for k in range(6): q = ((t * .16 + k / 6) % 1); x = 330 - 240 * q; fig(im, vec(k, "anda", int(t * 6) + k, True), x, 196, k=1.15); pega(im, G_(bulto12(k), .6), int(x) - 26, 166)
        fig(im, "bas1", 40, 198, "viva" if t > ini(88) + 1.2 else "pie", k=1.4); return im
    cara(im, "emigr", 236, 74, t, None, "normal", -1); pega(im, bulto12(1), 330, 140); cara(im, "bas1" if t < c else "bas4", 60, 74, t, None, "pillo", 1, b=.7 * abs(math.sin(t * 10)) if t < c else 0)
    if t < c: dice(im, 150, 36, ("¡PAISANA!",), 14)
    else: pone(im, placa("TU PRIMO", "ink", "gold", t=16), t, c, 192, 36)
    return im


son(ini(88), "ola", .5); pasos(ini(88), cuando(88, "Hablaba"), .3, .4); son(cuando(88, "Hablaba"), "pop", .7); son(cuando(88, "Unas veces"), "zas", .9)


def s_otras(t):
    b = cuando(89, "Otras, intérprete") - .1; im = muelle11(t, "dia", 170, 62, 300) if t < b else tribunalc12().copy(); cara(im, "emigr" if t < b else "comp1", 236, 74, t, None, "normal", -1); cara(im, "bas2" if t < b else "bas3", 60, 74, t, None, "pillo" if t < b else "firme", 1); pone(im, placa("AGENTE DE TRENES" if t < b else "INTÉRPRETE", "ink", "gold", t=8 if t < b else 16), t, ini(89) if t < b else b, 192, 36); return im


son(ini(89), "zas", .9); son(cuando(89, "agente"), "silbato", .4); son(cuando(89, "Otras, intérprete"), "zas", .9)


def s_vendia(t):
    b, c = cuando(90, "No valían") - .1, cuando(90, "Vendía billetes") - .1; im = giro(t, "orange", "peach", 4); cara(im, "bas3" if t < c else "bas2", 24, 72, t, None, "pillo", 1)
    if t < c: pone(im, papelciu12(), t, ini(90), 224, 92); pone(im, etiq12("20 $", "red", 16), t, cuando(90, "por veinte") - .1, 316, 60); sella(im, "NO VALE", t, b, 224, 100, "red", 12, 16); return im
    pone(im, gira(G_(ticket12((("TREN", 16, "wine"), ("A CANADÁ", 8, "ink"))), 1.5), 5), t, c, 260, 92); return im


son(ini(90), "papel", .8); son(cuando(90, "por veinte"), "moneda", .9); son(cuando(90, "No valían"), "sello", 1.1); son(cuando(90, "Vendía billetes"), "papel", .9)


@lru_cache(None)
def _estacion12():
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["green"]) for x in range(6, W, 14)]; d.rectangle((150, 30, 330, 146), fill=C["choco"], outline=C["gold"], width=3); d.rectangle((140, 6, 340, 30), fill=C["wine"], outline=C["gold"], width=2); texto(im, 240, 14, "BILLETES", 8, "gold", None, True); return im


def s_estacion(t):
    im = _estacion12().copy(); v = Image.new("RGBA", (174, 110), C["navy"]); cara(v, "ing1" if False else "guar3", 27, -8, t, None, "firme", -1); im.paste(v.convert("RGB"), (153, 33)); d = lapiz(im); d.rectangle((0, 146, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 143, W, 152), fill=C["tan"], outline=C["ink"]); k = 1 - cl((t - ini(91) - .5) / 1.0); s = ticket12((("TREN", 16, "wine"), ("A CANADÁ", 8, "ink"))); se_borra(im, s, 186, 118, k); fig(im, "comp0", 70, 206, "senala", k=1.7)
    if k < .4: cruz(im, 240, 60, 0, 0) if False else pega(im, placa("NO SIRVE", "white", "red"), 206, 128)
    return im


son(ini(91), "campana", .4); son(ini(91) + .6, "papel", .8); son(ini(91) + 1.2, "tacha", .9)


def s_ellis(t):
    b = cuando(92, "la isla") - .1; im = ellis12(t); t < b + 9 and entra(im, placa("ELLIS ISLAND", "ink", "gold", t=16), t, cuando(92, "Ellis") - .1, 92, 12, 0, -40); x = -70 + 30 * (t - ini(92)); pega(im, barco(120), x, 142 + int(2 * math.sin(t * 2))); pone(im, G_(pase12(), .9), t, ini(92), 312, 60); return im


son(ini(92), "papel", .8); son(cuando(92, "Ellis"), "sirena", .5); son(cuando(92, "la isla"), "ola", .5)


def s_familia(t):
    b = cuando(93, "Diez") - .1; im = ellis12(t); d = lapiz(im); d.rectangle((0, 178, 120, H), fill=C["brown"], outline=C["ink"]); fig(im, "comp1", 66, 190, "viva", k=1.3); s = G_(mujer(), .85); pega(im, s, 232, 160 - s.height); s = G_(crio(), .8); pega(im, s, 262, 160 - s.height); pega(im, s, 210, 160 - s.height); pone(im, placa("10 $", "white", "red", t=24), t, b, 192, 44); return im


son(ini(93), "gaviota", .5); son(cuando(93, "Diez"), "cajon", .9)


def s_gratis(t):
    a, b = cuando(94, "El truco") - .1, cuando(94, "Que eran") - .1; im = _calle12().copy(); d = lapiz(im); d.rectangle((206, 134, 356, 184), fill=C["brown"], outline=C["ink"], width=2)
    for k in range(9): pega(im, gira(G_(pase12(), .56), (k * 37) % 17 - 8), 212 + (k % 3) * 44, 122 - (k // 3) * 12)
    if t < b: q = cl((t - a) / .3) if t > a else 0; sp = cartel12("10 $", "red"); pega(im, sp, 281 - sp.width // 2, 20)
    else: k = cl((t - b) / .35); w = abs(math.cos(math.pi * k)); sp = cartel12("10 $" if k < .5 else "GRATIS", "red" if k < .5 else "green"); sp = sp.resize((max(4, int(sp.width * max(.08, w))), sp.height), Image.NEAREST); pega(im, sp, 281 - sp.width // 2, 20)
    cara(im, "bas1", 40, 72, t, None, "pillo" if t < b else "susto", 1 if t < b else 0); return im


son(ini(94), "papel", .7); son(cuando(94, "Que eran"), "zas", 1.0); son(cuando(94, "gratis"), "campana", .7)


def s_zapatero(t):
    b = cuando(95, "En 1905") - .1; im = taller7().copy() if False else tribunalc12().copy(); cara(im, ZAP, 24, 72, t, None, "firme", 1); d = lapiz(im); d.line([(120, 176), (168, 138)], fill=C["ink"], width=17); d.line([(120, 176), (168, 138)], fill=C["green"], width=13); d.ellipse((162, 128, 180, 146), fill=C["skin"], outline=C["ink"]); d.line((176, 134, 190, 126), fill=C["ink"], width=7); d.line((176, 134, 189, 127), fill=C["skin"], width=5); cara(im, "bas1", 238, 72, t, None, "susto" if t < b else "pena", -1)
    if t > b: k = min(1, (t - b) / .3); v = im.crop((226, 40, 372, H)); vv = Image.new("RGBA", (W, H)); [lapiz(im).rectangle((x, 30, x + 4, 30 + int(186 * k)), fill=C["slate"], outline=C["ink"]) for x in range(232, 372, 24)]; pone(im, placa("1 AÑO", "white", "red", t=16), t, cuando(95, "un año") - .1, 300, 24)
    return im


son(ini(95), "golpe", .7); son(cuando(95, "En 1905") + .25, "cerrojo", 1.1); son(cuando(95, "un año"), "maza", 1.0)


def s_compasion(t):
    b = cuando(96, "porque") - .1; im = tribunalc12().copy(); cara(im, "defe", 20, 72, t, None, "pena", 1, b=.6 * abs(math.sin(t * 9)) if t < fin(96) else 0)
    if t > b: k = sale(t - b, .5); c = capa(236, 104); d = lapiz(c); d.rounded_rectangle((1, 1, 234, 102), 8, fill=C["cream"], outline=C["ink"], width=2); c.alpha_composite(crios12().crop((0, 0, 232, 92)), (2, 8)); pega(im, c, 144 + 260 * (1 - k), 36)
    return im


son(cuando(96, "porque"), "pop", .7); [son(cuando(96, "ocho") + k * .1, "tic", .5) for k in range(8)]


def s_razon(t):
    b = cuando(97, "«Mala") - .1; im = tribunalc12().copy(); cara(im, "wyat", 132, 34, t, None, "firme", 0, b=.7 * abs(math.sin(t * 9)) if b < t < fin(97) else 0); estrado(im, 192, 200, 136); [pega(im, silueta(espalda9("slate", "coal", "ink"), "coal", "ink"), x, 168) for x in (-30, 40, 250, 320)] if t > b + 1.6 else None; return im


son(ini(97) + .2, "maza", 1.0)


def s_ninguno(t):
    b = cuando(98, "De los") - .1; im = _calle12().copy(); im = tinte(im, "ink", .5) if t > b else im
    if t < b:
        r = random.Random(3); n = int((t - ini(98)) * 9)
        for k in range(min(n, 16)): x, y = r.randint(4, 300), r.randint(6, 130); q = r.choice(("JA", "JA JA", "JE", "JI JI")); pega(im, placa(q, "ink", ("white", "gold", "mint")[k % 3], t=16 if k % 3 == 0 else 8), x, y)
        pega(im, puente_lado(200, 70), 92, 96); return im
    fig(im, "comp1", 192, 200, "pie", k=1.5); pega(im, placa("10 $", "ink", "cream", t=16), 160, 56); return im


[son(ini(98) + k * .12, "pop", .5) for k in range(14)]; son(cuando(98, "De los"), "apaga", .7)
P += [(86, 0, s_basso), (87, 0, s_clave), (88, 0, s_primo), (89, 0, s_otras), (90, 0, s_vendia), (91, 0, s_estacion), (92, 0, s_ellis), (93, 0, s_familia), (94, 0, s_gratis), (95, 0, s_zapatero), (96, 0, s_compasion), (97, 0, s_razon), (98, 0, s_ninguno)]


# ============ 9. EL BARBERO ============
def s_engorda(t):
    q = sale(t - ini(99), 1.8); im = giro(t, "sky", "blue", 5); r = int(26 + 56 * q); d = lapiz(im); y = 92; d.line([(192, y + r), (188 + 5 * math.sin(t * 5), y + r + 20), (192, 190)], fill=C["ink"], width=2); d.ellipse((192 - r, y - r, 192 + r, y + r), fill=C["red"], outline=C["ink"], width=2); d.arc((192 - r + 7, y - r + 7, 192 + r - 7, y + r - 7), 190, 250, fill=C["white"], width=3); s = puente_lado(max(30, int(r * 1.5)), max(12, int(r * .6)), "cream", "white", "peach"); mira_(im, s, 192, y); texto(im, 192, y - int(r * .62), "JA", 16 if r > 60 else 8, "white", None, True); presentador(im, -8, 84, t, 99, "pillo", 1); return im


[son(ini(99) + .1 + k * .4, "globo" if False else "burbujas", .5) for k in range(4)]


def s_karl(t):
    b, c = cuando(100, "compra") - .1, cuando(100, "Quinientos") - .1; im = barberia12().copy(); poste12(im, 184, 22, t); cara(im, "karl", 40, 72, t, None, "normal" if t < b else "pillo", 1); entra(im, placa("MARZO DE 1913", "ink", "gold"), t, ini(100) + .1, 262, 104, 130) if t < b else None
    if t > b: pone(im, escritura12(), t, b, 276, 92); pone(im, etiq12("500 $", "red", 16), t, c, 316, 32)
    return im


son(ini(100) + .1, "zas", .5); son(cuando(100, "compra"), "papel", 1.0); son(cuando(100, "Quinientos"), "moneda", 1.1)


def s_ordenes(t):
    im = puente11(t, "dia"); x = -150 + 230 * ((t - ini(101)) * .55); pega(im, G_(coche11(int(t * 6) % 4) if False else carro_(t), .8), x, 122); fig(im, "karl", 206, 198, "senala" if int(t * 2.2) % 2 else "viva", 0, int(t * 1.1) % 2 == 1, k=1.6); pega(im, placa("¡TÚ, POR ALLÍ!" if int(t * 1.1) % 2 else "¡DESPACIO!", "ink", "white"), 156, 48); return im


@lru_cache(8)
def _carro(p): return carro12(p, False, True)


def carro_(t): return _carro(int(t * 8) % 4)


son(ini(101), "silbato", .9); son(ini(101) + .9, "silbato", .8); [son(ini(101) + .25 * k, "galope", .3) for k in range(8)]


def s_tressegundos(t):
    v = min(2.9, max(0, (t - ini(102)) * 1.25)); im = puente11(t, "dia"); mira_(im, G_(crono12(round(v * 12) if False else round(v / 3 * 40)), 1.2), 128, 94); rotulin(im, 278, 66, 130, "AL MANDO", f"{v:.1f} s".replace(".", ","), "gold" if v < 2.9 else "red", 24); return im


[son(ini(102) + k * .25, "tic", .8) for k in range(9)]; son(ini(102) + 2.32, "campana", .9)


def s_llega(t):
    q = sale(t - ini(103), .5); im = puente11(t, "dia"); cara(im, "karl", 70, 72, t, None, "pillo" if q < .7 else "susto", 0 if q < .7 else 1); cara(im, POL, 214 + 200 * (1 - q), 70, t, 103 if False else None, "firme", -1)
    if q > .9: d = lapiz(im); d.line([(236, 178), (200, 166)], fill=C["ink"], width=18); d.line([(238, 178), (200, 166)], fill=C["navy"], width=14); d.ellipse((176, 154, 202, 174), fill=C["skin"], outline=C["ink"])
    return im


son(ini(103), "pito", .9); son(ini(103) + .5, "golpe", .8)


def s_negocios(t):
    b = cuando(104, "Y le venden") - .1; im = _calle12().copy(); cara(im, "karlb", 30, 72, t, None, "firme" if t < b else "pillo", 1)
    if t < b: entra(im, placa("HOMBRE DE NEGOCIOS", "ink", "gold"), t, ini(104) + .3, 176, 40, 210)
    else: k = sale(t - b, .4); cara(im, "vend0", 244 + 150 * (1 - k), 72, t, None, "pillo", -1); pone(im, G_(escritura12(), .5) if False else maletin(), t, b + .4, 192, 130)
    return im


son(ini(104) + .3, "pop", .7); son(cuando(104, "Y le venden"), "zas", .8)


def s_exclusiva(t):
    b, c = cuando(105, "Diez mil") - .1, cuando(105, "Todos los") - .1; im = barberia12().copy()
    if t < b: [cara(im, JAB(k), -8 + 130 * k, 72, t + k * .7, None, "normal" if k != 1 else "firme", (1, 0, -1)[k]) for k in range(3)]; entra(im, placa("EXCLUSIVA: LA POLICÍA DE N. Y.", "white", "blue"), t, ini(105) + .2, 66, 108 - 88, 0, -40); return im
    d = lapiz(im); d.rectangle((0, 164, W, H), fill=C["ink"]); x0 = (t * 26) % 30
    for f, (y, k, p) in enumerate(((150, .8, 24), (174, 1.05, 30), (204, 1.35, 36))): [fig(im, jabonito((j + f) % 3), -20 + p * j + ((t * 22) % (p * 3)) - p * 2, y, k=k) for j in range(W // p + 5)]
    rotulin(im, 192, 16, 200, "BARBAS" if t < c else "BARBAS AL DÍA", "10.000", "gold", 24); return im


son(ini(105) + .2, "sello", .8); son(cuando(105, "Diez mil"), "campana", .7); [son(cuando(105, "Diez mil") + k * .22, "paso", .5) for k in range(12)]


def s_cuenta(t):
    a, b, c, e = cuando(106, "A diez") - .1, cuando(106, "y sin dormir") - .1, cuando(106, "Karl tarda") - .1, cuando(106, "sesenta") - .1; im = pizarra().copy()
    if t > a - .5: texto(im, 192, 34, "10.000 BARBAS", 16, "white", centro=True)
    if t > a: texto(im, 192, 60, "x 10 MINUTOS", 16, "gold", centro=True)
    if t > c: d = lapiz(im); d.line((96, 84, 288, 84), fill=C["white"], width=2); texto(im, 192, 92, "1.667 HORAS", 16, "white", centro=True)
    if t > e: k = min(1, rebote(t - e, .35)); texto(im, 192, 122 + 60 * (1 - k), "69 DÍAS", 24, "red", "white", centro=True); texto(im, 192, 160, "(CUENTA NUESTRA)", 8, "mint", centro=True)
    if b < t: cara_ = None; fig(im, "karl", 40, 186, "pie", k=1.3); texto(im, 40, 76, "SIN", 8, "ice", centro=True); texto(im, 40, 86, "DORMIR", 8, "ice", centro=True)
    return im


son(cuando(106, "A diez") - .4, "tecla", .8); son(cuando(106, "A diez"), "tecla", .8); son(cuando(106, "y sin dormir"), "pop", .7); son(cuando(106, "Karl tarda"), "tecla", .8); son(cuando(106, "sesenta"), "campana", 1.0)


def s_undia(t):
    q = cl((t - ini(107)) / 1.3); im = barberia12().copy(); dia = 1 + int(68 * q); pega(im, amplia(calendario("DÍA", str(dia), 56), 2), 14, 30); cara(im, "guar3" if q < .5 else "guar2", 232, 72, t, None, "normal" if q < .5 else "firme", -1); cara(im, "karl", 122, 80, t, None, "pena", 1); return im


[son(ini(107) + k * .07, "tic", .6) for k in range(18)]; son(fin(107), "apaga", .6)


def s_alaska(t):
    b, c = cuando(108, "Y otro") - .1, cuando(108, "Falsa") - .1; im = _calle12().copy(); im = tinte(im, "ink", .35); pone(im, gira(prensa8(("15.000", "BARBAS"), 150, 110, "ALASKA"), 4), t, ini(108) + .1, 96, 92)
    if t > b: pone(im, prensa8(("Y UNA NOVIA", "RICA"), 150, 110, "OTRO DIARIO"), t, b, 280, 70); pone(im, G_(mini("novia12", 74), 1), t, b + .3, 280, 134)
    sella(im, "FALSA", t, c, 292, 130, "red", 12, 16); return im


son(ini(108) + .1, "prensa", .9); son(cuando(108, "Y otro"), "prensa", .9); son(cuando(108, "Falsa"), "sello", 1.1)


def s_deverdad(t):
    b = cuando(109, "Pero") - .1; im = giro(t, "sky", "blue", 5)
    if t < b: presentador(im, 26, 84, t, 109, "pillo", 0); pone(im, G_(escritura12(), .9), t, ini(109) + .2, 276, 110); texto(im, 276, 16, "¿?", 32, "gold", centro=True, sombra="ink") if t > ini(109) + .6 else None; return im
    n = min(4, int((t - b) / .55)); [mira_(im, G_(prensa8(("EL PUENTE", "DE KARL"), 120, 92, "EL DIARIO"), .32 + .22 * k), 26 + sum((22, 50, 74, 92, 0)[:k]) + (0, 6, 14, 26, 40)[k], 150 - 30 * (.32 + .22 * k) - 14 * k) for k in range(n + 1)]; return im


son(ini(109) + .2, "papel", .6); [son(cuando(109, "Pero") + k * .55, "prensa", .5 + .12 * k) for k in range(5)]
P += [(99, 0, s_engorda), (100, 0, s_karl), (101, 0, s_ordenes), (102, 0, s_tressegundos), (103, 0, s_llega), (104, 0, s_negocios), (105, 0, s_exclusiva), (106, 0, s_cuenta), (107, 0, s_undia), (108, 0, s_alaska), (109, 0, s_deverdad)]


# ============ 10. ¿QUIÉN LO HA COMPRADO HOY? ============
def s_1924(t):
    b = cuando(110, "«¿Quién") - .1; im = _calle12().copy() if t < b else giro(t, "sand", "tan", 3)
    if t < b: im = tinte(im, "ink", .3); [pone(im, gira(prensa8(("NOTICIAS",), 120, 96, c), a), t, cuando(110, "En periódicos") + .1 + .22 * k, x, y) for k, (c, a, x, y) in enumerate((("NUEVA YORK", 6, 80, 78), ("TEXAS", -4, 192, 96), ("Y OTROS", 5, 304, 80)))]; entra(im, placa("1924", "ink", "gold", t=24), t, ini(110), 14, 134, -90); return im
    k = sale(t - b, .4); mira_(im, G_(anuncio24(), .4 + .6 * k), 192, 96); return im


son(ini(110), "zas", .6); [son(cuando(110, "En periódicos") + .1 + .22 * k, "papel", .7) for k in range(3)]; son(cuando(110, "«¿Quién"), "prensa", 1.0)


def s_incautos(t):
    im = giro(t, "sand", "tan", 3); pega(im, G_(anuncio24(), .62), 8, 30)
    for k, (q, s) in enumerate((("granj", "LUNES"), ("indi", "MARTES"), ("oes1", "MIÉRCOLES"), ("otro0", "JUEVES"))): x, y = 206 + (k % 2) * 92, 48 + (k // 2) * 76; pone(im, foto12(q, 60, 58), t, ini(111) + .4 + k * .5, x, y + 12); t > ini(111) + .8 + k * .5 and pega(im, placa(s, "ink", "gold"), x - ancho(s) // 2 - 4, y + 34)
    return im


[(son(ini(111) + .4 + k * .5, "pop", .8), son(ini(111) + .7 + k * .5, "moneda", .5)) for k in range(4)]


def s_imagina(t):
    b = cuando(112, "cobrando") - .1; k = sale(t - ini(112), 1.0); im = giro(t, "sand", "tan", 3)
    if t < b: mira_(im, G_(anuncio24(), 1 + .5 * k), 192, 96 - 34 * k); return im
    s = dibbarrera12(0, 344, 176); im = Image.new("RGBA", (W, H), C["cream"]); im.paste(s, (20, 10)); d = lapiz(im); d.rectangle((18, 8, 365, 187), outline=C["ink"], width=2); vuelan(im, moneda(6), t, b + .2, (300, 80), (150, 90), 6, .28, 26, .6, 0); return im


son(ini(112), "zas", .4); [son(cuando(112, "cobrando") + .6 + k * .28, "moneda", .7) for k in range(6)]


def s_ahiesta(t):
    b, c = cuando(113, "No sale") - .1, cuando(113, "Sale en") - .1; im = Image.new("RGBA", (W, H), C["cream"]); s = dibbarrera12(1 if int(t * 3) % 2 or t > b else 0, 344, 176); im.paste(s, (20, 10)); d = lapiz(im); d.rectangle((18, 8, 365, 187), outline=C["ink"], width=2)
    if t > b: im = giro(t, "sand", "tan", 3); cara(im, "peaj1", 30, 72, t, None, "pillo", 1); pone(im, prensa8(("NOTICIA",), 92, 80, "DIARIO"), t, b, 208, 84); pone(im, G_(anuncio24(1), .44), t, c, 316, 88); t > b + .4 and cruz(im, 208, 88, 26, 7); t > c + .3 and visto(im, 352, 132, 16, 7)
    return im


son(ini(113) + .2, "bip", .7); son(ini(113) + 1.0, "pop", .8); son(cuando(113, "No sale") + .4, "tacha", 1.0); son(cuando(113, "Sale en") + .3, "brillo", 1.0)


def s_anuncios(t):
    b = cuando(114, "Los anuncios") - .1; im = giro(t, "sand", "tan", 3); presentador(im, 26, 84, t, 114, "pillo", 1 if t < b else 0)
    c = capa(180, 132); d = lapiz(c); d.rectangle((1, 1, 178, 130), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 6, 173, 125), outline=C["ink"]); texto(c, 90, 24, "¡FÍESE DE", 16, "wine", None, True); texto(c, 90, 48, "NUESTROS", 16, "wine", None, True); texto(c, 90, 72, "ANUNCIOS!", 16, "wine", None, True); texto(c, 90, 102, "ESTO ES UN ANUNCIO", 8, "slate", None, True)
    if t < b: pone(im, G_(anuncio24(), .7), t, ini(114) - .2, 270, 92)
    else: pone(im, c, t, b, 270, 92)
    return im


son(ini(114) + .3, "bip", .5); son(cuando(114, "Los anuncios"), "golpe", .9)


def s_director(t):
    b = cuando(115, "a un estafador") - .1; im = oficina9().copy(); cara(im, "jef1", 226, 72, t, None, "firme", -1); q = sale(t - ini(115), .4); cara(im, "vend0" if t < b else "vend0", 20 - 160 * (1 - q), 72, t, None, "pillo" if t < b else "susto", 1); d = lapiz(im)
    if t > b: x = 176; d.line([(236, 190), (188, 158)], fill=C["ink"], width=18); d.line([(238, 190), (188, 158)], fill=C["navy"], width=14); d.polygon([(166, 158), (164, 130), (170, 118), (190, 118), (196, 132), (196, 158)], fill=C["skin"], outline=C["ink"]); [d.line((q_, 119, q_, 132), fill=C["skin3"]) for q_ in (175, 181, 187)]; entra(im, placa("AQUÍ NO", "white", "red", t=16), t, b, 124, 30, 0, -50)
    return im


son(ini(115), "paso", .7); son(cuando(115, "a un estafador"), "golpe", 1.0)


def s_hucha(t):
    im = oficina9().copy(); cara(im, "jef1", 24, 72, t, None, "pillo", 1, t > fin(116) - .3); d = lapiz(im); d.rectangle((166, 150, W, H), fill=C["brown"], outline=C["ink"], width=2); s = G_(hucha12(), 1.25); pega(im, s, 182, 150 - s.height + int(2 * math.sin(t * 22))); vuelan(im, moneda(8), t, ini(116) + .1, (110, 40), (276, 104), 9, .22, 22, .55, 0); return im


[son(ini(116) + .6 + k * .22, "moneda", .8) for k in range(9)]


def s_guia(t):
    b = cuando(117, "con más") - .1; im = juzgado12(t); cara(im, GEO, 40, 72, t, None, "pena" if t < b else "pillo", 1); entra(im, placa("1928", "ink", "gold", t=24), t, ini(117) + .1, 14, 20, -90); pone(im, gira(guiatel12(), 5), t, b, 268, 96); return im


son(ini(117) + .1, "zas", .5); son(cuando(117, "condenan"), "maza", .9); son(cuando(117, "con más"), "golpe", 1.0)


def s_piezas(t):
    b = cuando(118, "Solo faltaba") - .1; c = cuando(118, "cara") - .1; im = giro(t, "dusk", "mag", 4); f = t > c + .25; k = sale(t - b, 1.0) if t > b else 0
    for j, (sp, x, y) in enumerate(((placa("50.000 $", "ink", "gold"), 70, 50), (foto12("granj", 60, 58), 62, 124), (barrera11(0, 96), 312, 52), (G_(escritura12(), .5), 318, 124))): q = 6 * math.sin(t * 2 + j * 1.6); mira_(im, sp, x + (24 if x < 192 else -24) * (1 if f else 0), y + q)
    mira_(im, hueco12(f), 192, 92)
    if b < t <= c + .25: s = mini(GEO, 84); mira_(im, s, 192 + 0, 92 - 170 * (1 - cl((t - b) / max(.1, c + .25 - b))))
    if f: [destello(im, x, y, t + x) for x, y in ((146, 40), (240, 44), (148, 140), (238, 138))]
    return im


[son(ini(118) + k * .3, "pop", .5) for k in range(4)]; son(cuando(118, "cara") + .15, "cerrojo", 1.2); son(cuando(118, "cara") + .3, "brillo", .8)


def _peli(v, t, saluda=False):
    d = lapiz(v); v.paste(degradado([(0, "slate"), (60, "grey"), (110, "ice")]).crop((0, 0, 200, 116)), (0, 0)); pega(v, puente_lado(230, 76), -14, 22); d = lapiz(v); d.rectangle((0, 98, 200, 116), fill=C["slate"]); s = G_(mujer(), 1.05); pega(v, s, 58, 112 - s.height); s = G_(figura("geo0" if False else "indi", "pie", 0, True), 1.0); pega(v, s, 118, 112 - s.height)


def s_cine(t):
    b = cuando(119, "En una") - .1
    if t < b: im = giro(t, "dusk", "mag", 4); presentador(im, 132, 84, t, 119, "pillo", 0); return im
    im = cine11(t, lambda v: _peli(v, t)); entra(im, placa("1937", "ink", "gold", t=16), t, b + .2, 10, 14, -70); t > cuando(119, "que vende") - .1 and pega(im, placa("SE VENDE", "ink", "white"), 160, 24); return im


son(cuando(119, "En una"), "telon", .7); [son(cuando(119, "En una") + .3 + k * .35, "tic", .35) for k in range(16)]; son(cuando(119, "que vende"), "pop", .6)


def s_turismo(t):
    b, c = cuando(120, "Al personaje") - .1, cuando(120, "De la película") - .1
    if t < b:
        im = giro(t, "sky", "blue", 4); c_ = capa(206, 134); d = lapiz(c_); d.rectangle((1, 1, 204, 132), fill=C["white"], outline=C["ink"], width=2); d.rectangle((1, 1, 204, 16), fill=C["slate"], outline=C["ink"]); [d.ellipse((6 + 11 * j, 5, 13 + 11 * j, 12), fill=C[v]) for j, v in enumerate(("red", "gold", "mint"))]; texto(c_, 103, 24, "VISITE NUEVA YORK", 8, "blue", None, True); texto(c_, 103, 40, "LA PRIMERA VENDEDORA", 8, "wine", None, True); texto(c_, 103, 52, "DEL PUENTE FUE...", 8, "wine", None, True); d.rectangle((64, 66, 142, 126), fill=C["ice"], outline=C["ink"]); s = silueta(G_(mujer(), .9), "coal"); pega(c_, s, 88, 124 - s.height); cara(im, "guiat", 14, 72, t, None, "firme", 1); pone(im, c_, t, ini(120) + .2, 262, 92); return im
    im = cine11(t, lambda v: _peli(v, t), False); d = lapiz(im); x = 196; s = G_(mujer(), 1.5); k = sale(t - b, .5); y = 134 + 56 * k; pega(im, s, 176 + 30 * k, y - s.height); fig(im, "tuh", 70, 200, "senala", k=1.5); t > c and entra(im, placa("ES UNA PELÍCULA", "white", "red"), t, c, 236, 160, 150); return im


son(ini(120) + .2, "pop", .7); son(cuando(120, "la pone"), "bip", .4); son(cuando(120, "Al personaje"), "zas", .8); son(cuando(120, "De la película"), "golpe", .9)
P += [(110, 0, s_1924), (111, 0, s_incautos), (112, 0, s_imagina), (113, 0, s_ahiesta), (114, 0, s_anuncios), (115, 0, s_director), (116, 0, s_hucha), (117, 0, s_guia), (118, 0, s_piezas), (119, 0, s_cine), (120, 0, s_turismo)]


# ============ 11. EL ALAMBRE ============
def s_prometido(t):
    b = cuando(121, "Dentro") - .1; im = rio12(t, "noche"); k = sale(t - b, .5) if t > b else 0
    if not k: presentador(im, 26, 84, t, 121, "pillo", 1); return im
    im = tinte(im, "ink", .35); d = lapiz(im); d.polygon([(-2, 22), (192, 96 - 78 * k), (192, 96 + 78 * k), (-2, 44)], fill=C["choco"], outline=C["tan"]); mira_(im, G_(cable12(0.0), .1 + .9 * k), 192, 96); d = lapiz(im); return im


son(ini(121), "zas", .5); son(cuando(121, "Dentro"), "golpe", 1.1)


def s_1878(t):
    b = cuando(122, "Están tejiendo") - .1; q = cl((t - b) / 5.5); im = obra12(t, q); entra(im, placa("1878", "ink", "gold", t=24), t, ini(122) + .1, 14, 14, -90)
    if b > t > cuando(122, "Faltan") - .1: pega(im, placa("FALTAN 5 AÑOS", "ink", "white"), 136, 24)
    return im


son(ini(122) + .1, "zas", .6); son(cuando(122, "Faltan"), "pop", .6); [son(cuando(122, "Están tejiendo") + k * .75, "cuerda", .6) for k in range(7)]


def s_haigh(t):
    b = cuando(123, "un tal") - .1; im = rio12(t, "alba", False, False); [pega(im, rollo12(), 214 + (k % 3) * 46 - 10 * (k // 3), 134 - 42 * (k // 3)) for k in range(5)]; cara(im, "hai0", 50, 72, t, None, "pillo", 1 if t < b else 0); entra(im, placa("LLOYD HAIGH", "ink", "gold", t=16), t, b, 176, 24, 220); return im


son(ini(123), "cadena" if False else "engranaje", .6); son(cuando(123, "un tal"), "golpe", .7)


def s_revisan(t):
    b, c = cuando(124, "El bueno") - .1, cuando(124, "El malo") - .1; im = fabrica12(t)
    if t < b: [pega(im, rollo12(k % 3 == 2), int(-70 + (k * 84 + t * 30) % 480), 70) for k in range(6)]; cara(im, "ing0", 236, 72, t, None, "firme", -1); mira_(im, G_(lupa(), 2), 214 + 6 * math.sin(t * 3), 100); return im
    if t < c: q = sale(t - b, .4); mira_(im, amplia(rollo12(False, "feliz"), 1) if False else G_(rollo12(False, "feliz"), 1.6), 130, 96); pone(im, cert12(), t, b + .3, 264, 88); sella(im, "APTO", t, b + 1.0, 250, 60, "green", 10, 24) if False else None; [destello(im, x, y, t + x) for x, y in ((90, 60), (176, 60), (168, 134))]; return im
    q = cl((t - c - .2) / .6); [pega(im, rollo12(True, "malo" if k == 0 else None), 270 + (k % 3) * 28 - 14 * (k // 3), 140 - 32 * (k // 3)) for k in range(5)]; pega(im, gira(rollo12(True, "malo"), -300 * q), int(60 + 200 * q), int(70 - 60 * 4 * q * (1 - q) + 10 * q)); pega(im, placa("AL MONTÓN", "white", "red"), 272, 60); return im


[son(ini(124) + k * .5, "engranaje", .4) for k in range(5)]; son(cuando(124, "El bueno") + .3, "sello", 1.1); son(cuando(124, "El bueno") + .4, "brillo", .7); son(cuando(124, "El malo") + .8, "golpe", 1.0)


def s_carro(t):
    b, c = cuando(125, "Pero no va") - .1, cuando(125, "Entra en") - .1
    if t < c:
        im = rio12(t, "alba", True); x = -190 + 74 * (t - ini(125)); x = min(x, 120) if t < b else 120; pega(im, carro12(int(t * 8) % 4), int(-180 + 230 * cl((t - ini(125)) / (b - ini(125) + .4)) + (150 * (t - b - .4) if t > b + .4 else 0)), 112)
        if t > b: d = lapiz(im); pega(im, placa("AL PUENTE", "ink", "gold"), 236, 20); cruz(im, 274, 27, 14, 5)
        return im
    im = nave12(); q = cl((t - c) / 1.6); v = capa(W, H); pega(v, carro12(int(t * 8) % 4), int(-190 + 300 * q), 96); m = np.array(v); m[:, 178:] = 0; im.alpha_composite(Image.fromarray(m)); return im


[son(ini(125) + k * .28, "galope", .4) for k in range(14)]; son(cuando(125, "Pero no va"), "tacha", .9); son(cuando(125, "Entra en"), "zas", .6)


def s_cambio(t):
    b = cuando(126, "y cargan") - .1; im = nave12(); d = lapiz(im); q = cl((t - ini(126)) / 1.1)
    if t < b + .5: [humo(im, x, 150, (t * 1.3 + k * .3) % 1, .8) for k, x in enumerate((136, 276))]; [pega(im, rollo12(j % 2 == 1), int(136 + 140 * ((t * .9 + j / 3) % 1)) - 30, 96 - int(40 * math.sin(math.pi * ((t * .9 + j / 3) % 1)))) for j in range(3)]
    else: v = capa(W, H); pega(v, carro12(int(t * 8) % 4, True), int(170 + 150 * (t - b - .5)), 96); m = np.array(v); m[:, :238] = 0; im.alpha_composite(Image.fromarray(m))
    pega(im, placa("BUENO", "ink", "white"), 112, 78) if False else None; return im


son(ini(126), "golpe", .7); [son(ini(126) + .2 + k * .35, "cajon", .6) for k in range(4)]; son(cuando(126, "y cargan") + .5, "galope", .6)


def s_doscaminos(t):
    b, c = cuando(127, "¿Y el bueno") - .1, cuando(127, "A pasar") - .1
    if t < b: im = rio12(t, "alba", True); pega(im, carro12(int(t * 8) % 4, True), int(-80 + 130 * cl((t - ini(127)) / 1.6)), 112); pone(im, cert12(), t, cuando(127, "con su") - .1, 300, 70); return im
    im = fabrica12(t); q = cl((t - b) / 1.6); pega(im, G_(rollo12(False, "feliz" if t < c else "cansado"), 1.3), int(-90 + 210 * q), 56); t > c and cara(im, "ing0", 236, 72, t, None, "firme", -1); t > c and entra(im, placa("OTRA VEZ", "ink", "gold", t=16), t, c, 14, 14, -160); return im


[son(ini(127) + k * .28, "galope", .4) for k in range(6)]; son(cuando(127, "con su"), "sello", .9); son(cuando(127, "¿Y el bueno"), "zas", .6); son(cuando(127, "A pasar"), "engranaje", .8)


def s_alumno(t):
    b = cuando(128, "El mejor") - .1; im = giro(t, "sky", "blue", 4); mira_(im, G_(rollo12(False, "cansado", 26), 2.0), 128, 104); n = min(5, 1 + int((t - ini(128)) / .42))
    for k in range(n): sella(im, "APTO", t, ini(128) + k * .42, 250 + (k % 2) * 74, 40 + (k // 2) * 44, ("green", "blue", "wine")[k % 3], (-8, 7, 4, -6, 9)[k], 16)
    if t > b: birrete12(im, 128, 48 - int(60 * (1 - cl((t - b) / .3)))); pega(im, placa("PRIMERO DE LA CLASE", "ink", "gold"), 206, 158)
    return im


[son(ini(128) + k * .42, "sello", .9) for k in range(5)]; son(cuando(128, "El mejor") + .2, "viva", .6)


def s_valla(t):
    b = cuando(129, "Miraron") - .1; im = nave12(); k = sale(t - ini(129) - .3, .5) if t > ini(129) + .3 else 0
    if t < b: pega(im, carro12(int(t * 7) % 4), int(60 + 40 * (t - ini(129))), 82); im = im; [cara(im, q, -14 + 94 * j, 66 + 100 * (1 - k) + (4 if int(t * 1.4 + j * .5) % 3 == 0 else 0), t + j * .6, None, "firme", (1 if int(t) % 2 else -1)) for j, q in enumerate(("ing0", "ing1", "ing2", "ing3"))]; valla12(im, 146); return im
    im = fabrica12(t); im = tinte(im, "ink", .35); n = int(80 * cl((t - b) / 1.2)); [pega(im, _mini12(0), 72 + (j % 16) * 15, 40 + (j // 16) * 20) for j in range(n)]; rotulin(im, 192, 146, 150, "ROLLOS", str(n), "gold", 8) if False else pega(im, placa(f"{n} ROLLOS", "ink", "gold", t=16), 124, 150); return im


@lru_cache(None)
def _mini12(m): return G_(rollo12(bool(m), None, 26), .24)


son(ini(129) + .3, "pop", .8); [son(ini(129) + .3 + .4 * k, "paso", .4) for k in range(3)]; [son(cuando(129, "Miraron") + k * .1, "tic", .6) for k in range(12)]


def s_cinco(t):
    q = cl((t - ini(130) - .1) / .6); im = tinte(fabrica12(t), "ink", .35); m = int(75 * q); O = _orden(); [pega(im, _mini12(1 if O[j] < m else 0), 72 + (j % 16) * 15, 40 + (j // 16) * 20) for j in range(80)]; d = lapiz(im); [d.rectangle((71 + (j % 16) * 15, 39 + (j // 16) * 20, 86 + (j % 16) * 15, 57 + (j // 16) * 20), outline=C["gold"]) for j in range(80) if O[j] >= 75 and q >= 1]; pega(im, placa("BUENOS: 5", "ink", "gold", t=16), 116, 150) if q >= 1 else None; return im


@lru_cache(None)
def _orden(): r = random.Random(6); L = list(range(80)); r.shuffle(L); return L


[son(ini(130) + .1 + k * .06, "tacha", .5) for k in range(10)]; son(ini(130) + .75, "golpe", 1.1)


def s_tejido(t):
    b = cuando(131, "Y de ahí") - .1; im = tinte(rio12(t, "alba"), "ink", .4); k = cl((t - cuando(131, "El malo") + .1) / 1.6); mira_(im, cable12(round(.24 * k, 2)), 192, 96); entra(im, placa("NO SE PUEDE SACAR", "white", "red"), t, b, 120, 164, 0, 40); return im


son(cuando(131, "El malo"), "cuerda", .8); son(cuando(131, "El malo") + .6, "cuerda", .8); son(cuando(131, "Y de ahí"), "cerrojo", 1.0)
P += [(121, 0, s_prometido), (122, 0, s_1878), (123, 0, s_haigh), (124, 0, s_revisan), (125, 0, s_carro), (126, 0, s_cambio), (127, 0, s_doscaminos), (128, 0, s_alumno), (129, 0, s_valla), (130, 0, s_cinco), (131, 0, s_tejido)]


# ============ 12. LA MISMA CÁRCEL ============
@lru_cache(None)
def _cuentas(): c = capa(152, 104); d = lapiz(c); d.rectangle((1, 1, 150, 102), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((7, 7, 144, 96), fill=C["pine"], outline=C["ink"]); texto(c, 76, 16, "FUERZA x 6", 8, "white", None, True); texto(c, 76, 32, "ALAMBRE MALO", 8, "white", None, True); texto(c, 76, 44, "- 1", 8, "blush", None, True); d = lapiz(c); d.line((36, 58, 116, 58), fill=C["white"], width=2); texto(c, 76, 68, "x 5", 16, "gold", None, True); return c


def s_roebling(t):
    b = cuando(132, "echó") - .1; im = despachor12().copy(); cara(im, "roeb", 40, 72, t, None, "firme", 1); t < b and pega(im, catalejo11(), 128, 104); entra(im, placa("WASHINGTON ROEBLING", "ink", "gold"), t, cuando(132, "Washington") - .1, 14, 30, -190)
    if t > b: pone(im, _cuentas(), t, b, 262, 112)
    return im


son(ini(132), "zas", .4); son(cuando(132, "Washington"), "pop", .7); [son(cuando(132, "echó") + k * .2, "tic", .7) for k in range(5)]


def s_resistencia(t):
    b, c = cuando(133, "seis") - .1, cuando(133, "se quedaban") - .1; im = rio12(t, "dia"); n = 6 if t < c + .4 else 5; blink = c < t < c + .4 and int(t * 16) % 2; pone(im, barras12(5 if blink else n), t, b, 192, 150) if t > b else None
    if t > b: pega(im, placa("x " + str(n), "ink", "mint" if n == 6 else "gold", t=16), 306, 142)
    entra(im, placa("RESISTENCIA", "ink", "white"), t, b, 144, 120, 0, 40) if False else None; return im


[son(cuando(133, "seis") + k * .06, "tic", .8) for k in range(6)]; son(cuando(133, "se quedaban") + .4, "caida", .8)


def s_aguantaba(t):
    b, c = cuando(134, "Y por si") - .1, cuando(134, "A cuenta") - .1; im = giro(t, "green", "pine", 4)
    if t < b: im = rio12(t, "dia"); pone(im, placa("AGUANTABA", "white", "green", t=16), t, ini(134), 192, 140); return im
    q = cl((t - b - .8) / 1.6); s = cable12(.24); mira_(im, s, 116, 94); d = lapiz(im); n = int(40 * q); [d.rectangle((116 + 83 * math.cos(a) - 2, 94 + 83 * math.sin(a) - 2, 116 + 83 * math.cos(a) + 2, 94 + 83 * math.sin(a) + 2), fill=C["mint"], outline=C["ink"]) for a in [k * math.tau / 40 for k in range(n)]]; pone(im, placa("+" + str(int(150 * q)), "ink", "mint", t=24), t, b + .7, 284, 56)
    if t > c: cc = capa(130, 74); dd = lapiz(cc); dd.rectangle((1, 1, 128, 72), fill=C["cream"], outline=C["ink"], width=2); texto(cc, 65, 10, "FACTURA", 16, "ink", None, True); texto(cc, 65, 36, "PAGA: SR. HAIGH", 8, "red", None, True); pone(im, cc, t, c, 290, 128)
    return im


son(ini(134), "golpe", .8); [son(cuando(134, "ciento") + k * .1, "tic", .7) for k in range(14)]; son(cuando(134, "A cuenta"), "sello", 1.0)


def s_callarse(t):
    b = cuando(135, "Callarse") - .1; im = oficina9().copy()
    for k, q in enumerate(("jef0", "jef1", "jef2")):
        x = 6 + 124 * k; cara(im, q, x, 72, t + k, None, "firme", (1, 0, -1)[k] if t < b else 0)
        if t > b: d = lapiz(im); y = 222 - 46 * min(1, (t - b) / .15); d.line([(x + 82, 216), (x + 66, y + 14)], fill=C["ink"], width=18); d.line([(x + 82, 216), (x + 66, y + 14)], fill=C["coal"], width=14); d.ellipse((x + 52, y - 10, x + 74, y + 12), fill=C["skin"], outline=C["ink"]); d.rectangle((x + 58, y - 28, x + 64, y - 2), fill=C["skin"], outline=C["ink"])
    if t > cuando(135, "Ni denuncia") - .1: pega(im, placa("CHSSS", "ink", "white", t=16), 146, 20)
    return im


son(cuando(135, "Callarse"), "golpe", .7); son(cuando(135, "Ni denuncia"), "apaga", .8)


def s_contrato(t):
    im = oficina9().copy(); cara(im, "hai0", 28, 72, t, None, "pillo", 0 if t > fin(136) - .5 else 1, t > fin(136) - .3); pone(im, G_(hoja8("CONTRATO", ("ALAMBRE", "PARA EL PUENTE", "", ""), 150, 110), 1), t, ini(136) + .1, 272, 92); sella(im, "SIGUE", t, cuando(136, "terminar"), 272, 116, "green", 10, 16); return im


son(ini(136) + .1, "papel", .8); son(cuando(136, "terminar"), "sello", 1.0)


def s_sigueahi(t):
    b, c = cuando(137, "Si cruzas") - .1, cuando(137, "una parte") - .1; p = .5 + .5 * math.sin(t * 6)
    im = puente11(t, "dia")
    [fig(im, hoy(k, int(t * 5) + k, k % 2 == 1, "anda"), (60 + 74 * k + (1 if k % 2 == 0 else -1) * 16 * (t - ini(137))) % 420 - 18, 196 - 5 * (k % 3), k=1.15) for k in range(5)]
    if t > b: d = lapiz(im); [d.line(q, fill=C["red" if p > .4 else "wine"], width=3) for q in ([(166, 20), (120, 74), (60, 118), (0, 140)], [(218, 20), (264, 74), (324, 118), (384, 140)])]
    if t > c: pega(im, placa("AGUANTA DESDE 1883", "white", "green"), 114, 8)
    return im


son(ini(137), "gaviota", .5); [son(cuando(137, "Si cruzas") + k * 1.05, "bip", .35) for k in range(4)]; son(cuando(137, "una parte"), "golpe", .5)


def s_yhaigh(t):
    b = cuando(138, "Terminó") - .1; im = celda().copy(); cara(im, "hai1", 132, 72, t, None, "firme" if t < b else "pena", 0); t > b and rejas(im, min(1, (t - b) / .25), 52); t > cuando(138, "por otra") - .1 and pega(im, placa("POR OTRA COSA", "ink", "gold"), 134, 30); return im


son(cuando(138, "Terminó") + .2, "cerrojo", 1.2); son(cuando(138, "por otra"), "pop", .7)


def pica(im, x, y, t, q, k=1.6):
    """Preso picando piedra: el pico sube y baja."""
    a = (t * 1.1) % 1; ang = 60 * sale(a / .7, 1) if a < .7 else 60 - 120 * ((a - .7) / .3) ** 2; s = _rayaf(q); fig(im, s, x, y, k=k); p = gira(G_(pico(), 1.25), ang); mira_(im, p, x + 34, y - 74 - 14 * math.sin(math.radians(ang)))
    if a > .93: [destello(im, x + 66 + j * 7, y - 16 - j * 5, t + j) for j in range(3)]


@lru_cache(None)
def _rayaf(q):
    s = figura(q).copy(); a = np.array(s); m = np.zeros(a.shape[:2], bool)
    for c in ("white", "ice", "red", "cream"): m |= (a == np.array(C[c])).all(-1)
    yy = np.arange(a.shape[0])[:, None]; m &= (yy > 27); a[m] = C["ice"]; a[m & (yy % 6 < 3)] = C["slate"]; return Image.fromarray(a)


def s_letras(t):
    b, c = cuando(139, "Cuatro años") - .1, cuando(139, "Picando") - .1
    if t < b: im = _calle12().copy(); pega(im, G_(edificio("banco"), 1.7), 214, 72); pone(im, gira(letra12(), 6), t, ini(139), 108, 88); sella(im, "FALSA", t, cuando(139, "falsas") - .1, 108, 92, "red", 10, 16); t > cuando(139, "que tumbaron") - .1 and pega(im, gira(placa("CERRADO", "white", "red", t=16), 6), 216, 112); return im
    im = patio12().copy(); rocas12(im, 250, 192); pica(im, 170, 196, t, "presoh"); entra(im, placa("4 AÑOS", "ink", "gold", t=16), t, b, 14, 14, -130); t > cuando(139, "En Sing") - .1 and pega(im, placa("SING SING", "white", "wine", t=16), 130, 40); return im


son(ini(139), "papel", .8); son(cuando(139, "falsas"), "sello", 1.0); son(cuando(139, "que tumbaron"), "golpe", 1.0); son(cuando(139, "Cuatro años"), "cerrojo", 1.0)
PICO = [k / 1.1 for k in range(int(ini(139) * 1.1), int(fin(143) * 1.1) + 2)]
[son(a, "golpe", .35) for a in PICO if cuando(139, "Cuatro años") + .2 < a < fin(139) + .3]


def s_quecarcel(t):
    b = cuando(140, "a qué") - .1; a0 = ini(139) + 4.0; im = patio12().copy(); rocas12(im, 250, 192); pica(im, 170, 196, a0 if t < b + 1.4 else a0, "presoh"); im = tinte(im, "sand", .28); q = cl((t - b) / 1.2); pega(im, amplia(calendario("AÑO", str(1880 + int(48 * q)), 74), 1), 24, 20); return im


[son(cuando(140, "a qué") + k * .06, "tic", .7) for k in range(20)]


def s_singsing(t):
    q = cl((t - ini(141)) / .5); im = patio12().copy(); rocas12(im, 250, 192); fig(im, _rayaf("preso"), 60 + 60 * q, 198, k=1.8); pega(im, amplia(calendario("AÑO", "1928", 74), 1), 24, 20); pone(im, placa("SING SING", "white", "wine", t=24), t, ini(141) + .15, 206, 54) if False else pega(im, placa("SING SING", "white", "wine", t=16), 124, 34) if t > ini(141) + .15 else None; return im


son(ini(141) + .15, "golpe", 1.3); son(ini(141) + .2, "cerrojo", .9)


def s_papelfalso(t):
    b, c = cuando(142, "y el que") - .1, cuando(142, "A los dos") - .1; im = patio12().copy(); cara(im, HAIP, 24, 72, t, None, "firme", 1 if t > c else 0); t > b and cara(im, GEOP, 240, 72, t + .7, None, "pena", -1 if t > c else 0)
    if t > c: pone(im, gira(G_(letra12(), .62), 6), t, c + .1, 170, 56); pone(im, gira(G_(cheque8("150 $", 180, 76, "G. PARKER"), .54), -5), t, c + .35, 212, 104); sella(im, "FALSO", t, cuando(142, "un papel") - .05, 192, 82, "red", 10, 16)
    return im


son(ini(142), "paso", .6); son(cuando(142, "y el que"), "paso", .8); son(cuando(142, "A los dos") + .1, "papel", .7); son(cuando(142, "A los dos") + .35, "papel", .7); son(cuando(142, "un papel"), "sello", 1.1)


def s_mismositio(t): im = patio12().copy(); rocas12(im, 196, 194, 11); pica(im, 96, 198, t, "presoh", 1.5); pica(im, 262, 198, t + .45, "preso", 1.5); pega(im, placa("SING SING", "white", "wine", t=16), 124, 34); return im


[son(a, "golpe", .4) for a in PICO if ini(143) < a < fin(143) + .3]
P += [(132, 0, s_roebling), (133, 0, s_resistencia), (134, 0, s_aguantaba), (135, 0, s_callarse), (136, 0, s_contrato), (137, 0, s_sigueahi), (138, 0, s_yhaigh), (139, 0, s_letras), (140, 0, s_quecarcel), (141, 0, s_singsing), (142, 0, s_papelfalso), (143, 0, s_mismositio)]


# ============ 13. TU PUENTE ============
def _tele(v, t): im = puente11(t); barr(im, 0, 150); fig(im, "peaj1", 104, 192, "viva" if int(t * 2) % 2 else "senala", k=1.4); v.paste(im.resize((184, 104), Image.NEAREST).convert("RGB"), (-4, 0))


def s_nadieva(t):
    b = cuando(144, "Y ese") - .1; im = salon12(t, lambda v: _tele(v, t)); cara(im, "tuh", 24, 72, t, None, "pillo" if t < b else "susto", 1 if t < b else 0)
    if t < b: r = int(t * 3) % 2; pega(im, placa("JA JA" if r else "JA", "ink", "white"), 116, 66 - 6 * r)
    return im


[son(ini(144) + .3 + k * .5, "pop", .5) for k in range(4)]; son(cuando(144, "Y ese"), "golpe", .7)


def s_nopicaria(t):
    b = cuando(145, "«Yo") - .1; im = salon12(t, lambda v: _tele(v, t)); im = tinte(im, "ink", .3); cara(im, "tuh", 120, 72, t, 145 if t > b else None, "pillo", 0); t > b and dice(im, 210, 40, ("YO NO PICARÍA",), 14); return im


son(cuando(145, "«Yo"), "pop", .8)


def s_piso(t):
    im = giro(t, "sky", "blue", 3); L = [cuando(146, w) - .1 for w in ("En el centro", "Dos hab", "mucha luz", "y baratísimo", "El dueño")]; n = sum(t > a for a in L); vib = 2 * (int(t * 30) % 2) if t < ini(146) + .5 else 0; mira_(im, G_(anuncio12(n), 1.08), 268 + vib, 98); cara(im, "tuh", 40, 72, t, None, "normal" if n < 4 else "susto" if n == 4 else "pillo", 1); return im


son(ini(146), "bip", .9); son(ini(146) + .3, "bip", .9); [son(cuando(146, w), "tecla", .9) for w in ("En el centro", "Dos hab", "mucha luz", "y baratísimo", "El dueño")]


def s_senal(t):
    b, c = cuando(147, "Si mandas") - .1, cuando(147, "te envía") - .1; im = giro(t, "sky", "blue", 3); q = sale(t - c, .6) if t > c else 0; cara(im, "bas2" if False else ANTI("bas1"), int(210 + 62 * q), 44, t, None, "pillo", -1) if q else None; mira_(im, G_(anuncio12(5), 1.08), 214, 98); cara(im, "tuh", 2, 72, t, None, "susto" if t < b else "pillo", 1)
    if t < c: entra(im, placa("7 INTERESADOS MÁS", "white", "red"), t, ini(147) + .3, 142, 86, 240)
    if t > b: pone(im, placa("SEÑAL: 300 €", "ink", "gold"), t, b, 214, 118); t > c and pone(im, G_(llave(), 1.2), t, c + .3, 214, 144)
    return im


son(ini(147) + .3, "bip", .8); son(cuando(147, "Si mandas"), "moneda", .9); son(cuando(147, "te envía"), "llaves", 1.0)


def s_lomismo(t):
    b, c = cuando(148, "Alguien") - .1, cuando(148, "Solo que") - .1; im = giro(t, "wine", "choco", 4); pone(im, G_(escritura12(), .86), t, ini(148) - .05, 92, 88); pone(im, G_(anuncio12(5), .86), t, ini(148) + .2, 300, 88); texto(im, 196, 70, "=", 32, "gold", centro=True, sombra="ink") if t > ini(148) + .4 else None
    if t > b: sella(im, "NO ES SUYO", t, b + .6, 92, 100, "red", 8, 8); sella(im, "NO ES SUYO", t, b + .8, 300, 108, "red", 8, 8)
    if t > c: pega(im, placa("CHISTES: 1.000", "ink", "white"), 34, 158); pega(im, placa("CHISTES: 0", "white", "red"), 258, 172)
    return im


son(ini(148), "papel", .7); son(ini(148) + .4, "golpe", .8); son(cuando(148, "Alguien") + .6, "sello", .9); son(cuando(148, "Alguien") + .8, "sello", .9); son(cuando(148, "Solo que"), "pop", .7)


def s_preguntas(t):
    a, b, c = cuando(149, "dos preguntas") - .1, cuando(149, "¿Esto es") - .1, cuando(149, "¿Y esto") - .1; im = giro(t, "green", "pine", 4); presentador(im, 132, 84, t, 149, "normal", 0)
    for w, ls, x, col in ((b, ("¿ES", "SUYO?"), 70, "gold"), (c, ("¿SERÁ", "GRATIS?"), 314, "mint")):
        if t > a: s = capa(132, 96); d = lapiz(s); d.rectangle((1, 1, 130, 94), fill=C[col if t > w else "slate"], outline=C["ink"], width=3); [texto(s, 66, 24 + 26 * k, l if t > w else ("1" if x < 192 else "2") if k == 0 else "", 16, "ink", None, True) for k, l in enumerate(ls)]; pone(im, s, t, a, x, 72)
    return im


son(cuando(149, "dos preguntas"), "pop", .7); son(cuando(149, "¿Esto es"), "golpe", 1.0); son(cuando(149, "¿Y esto"), "golpe", 1.0)


def s_registro(t):
    b = cuando(150, "Se llama") - .1; im = registro12().copy(); v = Image.new("RGBA", (176, 114), C["navy"]); cara(v, "regis", 28, -4, t, None, "normal", 0); im.paste(v.convert("RGB"), (123, 32)); d = lapiz(im); d.rectangle((0, 146, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 142, W, 152), fill=C["tan"], outline=C["ink"]); cara(im, "tuh", -14, 74, t, None, "normal", 1); pone(im, G_(notas12(), 1.0), t, b, 316, 100); return im


son(ini(150), "zas", .4); son(cuando(150, "Se llama"), "papel", 1.1)


def s_dueno(t):
    b = cuando(151, "Y te dice") - .1; im = giro(t, "mint", "green", 4); mira_(im, G_(notas12(), 1.15), 118, 94)
    if t < b: pone(im, moneda(12), t, ini(151) + .2, 244, 90); pone(im, moneda(12), t, ini(151) + .4, 274, 96); pone(im, moneda(12), t, ini(151) + .6, 304, 90); return im
    d = lapiz(im); y = int(94 + (86 - 73) * 1.15); d.rectangle((58, y - 22, 178, y + 12), outline=C["red"], width=3); q = t - b; x = 262 + 90 * max(0, q - .5); fig(im, "bas1", x, 196, "anda" if q > .5 else "viva", int(t * 12), False, k=1.7); q > .1 and q < .9 and texto(im, 262, 50, "!", 24, "gold", centro=True, sombra="ink"); return im


[son(ini(151) + .2 + .2 * k, "moneda", .7) for k in range(3)]; son(cuando(151, "Y te dice"), "campana", .8); pasos(cuando(151, "Y te dice") + .6, fin(151) + .3, .12, .8)


def s_oficial(t):
    im = giro(t, "green", "pine", 4); presentador(im, 26, 84, t, 152, "normal", 1); c = capa(196, 112); d = lapiz(c); d.rectangle((1, 1, 194, 110), fill=C["white"], outline=C["ink"], width=2); d.rectangle((1, 1, 194, 20), fill=C["ice"], outline=C["ink"]); d.rounded_rectangle((24, 5, 188, 16), 4, fill=C["white"], outline=C["grey"]); pega(c, G_(candado(), .5), 7, 3); texto(c, 98, 36, "REGISTRADORES", 8, "blue", None, True); texto(c, 98, 50, "WEB OFICIAL", 8, "ink", None, True); d = lapiz(c); d.rounded_rectangle((44, 72, 150, 92), 5, fill=C["green"], outline=C["ink"]); texto(c, 98, 79, "NOTA SIMPLE", 8, "white", None, True); pone(im, c, t, ini(152) + .1, 274, 92); t > cuando(152, "oficial") - .1 and visto(im, 352, 144, 18, 8); return im


son(ini(152) + .1, "pop", .7); son(cuando(152, "oficial"), "brillo", .9)


def s_masporlomismo(t):
    b = cuando(153, "El señor") - .1; im = _cuarto12().copy()
    if t < b: pone(im, web12(int(t * 5) % 2), t, ini(153), 192, 94); return im
    mira_(im, G_(web12(int(t * 5) % 2), .62), 296, 70); d = lapiz(im); cara(im, "bas1", 96, 66, t, None, "pillo", 1 if t < fin(153) - .6 else 0, t > fin(153) - .5); d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((108, 170, 204, 182), fill=C["slate"], outline=C["ink"]); [d.rectangle((x, 172 + (1 if int(t * 12 + x) % 3 == 0 else 0), x + 5, 177), fill=C["ice"]) for x in range(112, 200, 8)]; return im


@lru_cache(None)
def _cuarto12(): im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); [d.line((x, 0, x, 178), fill=C["coal"]) for x in range(0, W, 26)]; d.rectangle((0, 178, W, H), fill=C["choco"]); return im


son(ini(153), "bip", .7); son(cuando(153, "cobran"), "cajon", .9); [son(cuando(153, "El señor") + k * .13, "tecla", .5) for k in range(14)]
P += [(144, 0, s_nadieva), (145, 0, s_nopicaria), (146, 0, s_piso), (147, 0, s_senal), (148, 0, s_lomismo), (149, 0, s_preguntas), (150, 0, s_registro), (151, 0, s_dueno), (152, 0, s_oficial), (153, 0, s_masporlomismo)]


# ============ 14. EL CIERRE ============
@lru_cache(None)
def _pationoche(): im = tinte(patio12(), "ink", .45); d = lapiz(im); r = random.Random(5); [d.point((r.randrange(270), r.randrange(56)), fill=C["white"]) for _ in range(34)]; return im


def s_murio(t): im = _pationoche().copy(); mira_(im, G_(gorrapre12(), 1.4), 150, 164); pega(im, placa("SING SING", "white", "wine", t=16), 124, 34); return nieve(im, t, 60, 16) if t > cuando(154, "unos") - .2 else im


@lru_cache(None)
def gorrapre12(): c = capa(44, 24); d = lapiz(c); d.rounded_rectangle((5, 4, 38, 20), 6, fill=C["ice"]); [d.rectangle((5, y, 38, y + 2), fill=C["slate"]) for y in (7, 13)]; d.rectangle((4, 18, 40, 22), fill=C["coal"]); return contorno(c)


son(ini(154), "campana", .5)


def s_historia(t):
    b = cuando(155, "Y él") - .1; im = celda().copy(); im = tinte(im, "ink", .15); cara(im, GEOP, 132, 40, t, None, "pillo", (1 if int(t * .8) % 2 else -1), b=.6 * abs(math.sin(t * 9)) if t > b else 0); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["coal"])
    for k, q in enumerate(("guar0", "preso", "presoh", "guar1", "presoh", "guar2")): x = (36, 84, 128, 262, 306, 350)[k]; s = figura(q, "sentado", 0, x > 192) if q[0] == "g" else _rayasent(q, x > 192); fig(im, s, x, 204 - (3 if int(t * 2 + k * .7) % 4 == 0 else 0), k=1.25)
    if t > b: dice(im, 232, 14, (" " * 13, " " * 13, " " * 13, " " * 13), 14); pega(im, puente_lado(100, 44), 240, 20)
    return im


@lru_cache(None)
def _rayasent(q, izq):
    s = figura(q, "sentado", 0, izq).copy(); a = np.array(s); m = np.zeros(a.shape[:2], bool)
    for c in ("white", "ice", "red", "cream"): m |= (a == np.array(C[c])).all(-1)
    yy = np.arange(a.shape[0])[:, None]; m &= (yy > 27); a[m] = C["ice"]; a[m & (yy % 6 < 3)] = C["slate"]; return Image.fromarray(a)


son(ini(155), "pop", .3); son(cuando(155, "Y él"), "pop", .6)


def s_puede(t):
    b = cuando(156, "No lo") - .1; im = giro(t, "slate", "coal", 3); presentador(im, 26, 84, t, 156, "normal", 1 if t < b else 0); pone(im, G_(foto12("geo0", 72, 84), 1.4), t, ini(156), 236, 88); pone(im, G_(escritura12(), .62), t, cuando(156, "vendiera") - .1, 330, 80); t > b and texto(im, 330, 124, "¿?", 24, "gold", centro=True, sombra="ink"); return im


son(ini(156), "papel", .6); son(cuando(156, "vendiera"), "papel", .7); son(cuando(156, "No lo"), "bip", .6)


def s_haw(t):
    b = cuando(157, "lo dejó") - .1; im = hemeroteca12().copy(); im = tinte(im, "ink", .3); entra(im, placa("RICHARD HAW", "ink", "gold", t=8), t, cuando(157, "Richard") - .1, 14, 14, -120)
    if t < b: pone(im, librohaw12(), t, ini(157) + .2, 192, 100)
    else: pone(im, librohaw12(1), t, b, 192, 98, dy=14)
    return im


son(ini(157) + .2, "papel", .9); [son(cuando(157, "que escribió") + k * .7, "papel", .5) for k in range(4)]; son(cuando(157, "lo dejó"), "golpe", 1.0)


def s_ninguna(t): im = hemeroteca12().copy(); im = tinte(im, "ink", .3); mira_(im, librohaw12(1), 192, 98); sella(im, "PRUEBAS: 0", t, ini(158) + .1, 192, 104, "red", 8, 16); return im


son(ini(158) + .1, "sello", 1.2)


def s_encambio(t):
    b, c = cuando(159, "de cinco") - .1, cuando(159, "y de un") - .1
    if t < cuando(159, "de dos") - .1: im = tribunalc12().copy(); cara(im, "testi", 132, 48, t, None, "firme", 0, b=.6 * abs(math.sin(t * 9)) if t > ini(159) + .8 else 0); d = lapiz(im); d.rectangle((100, 168, 284, H), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((94, 160, 290, 170), fill=C["tan"], outline=C["ink"]); return im
    if t < c: im = _calle12().copy(); cara(im, "comp0", 40, 72, t, None, "normal", 0); cara(im, "comp1", 224, 72, t + 1.3, None, "normal", 0); pone(im, placa("5 $", "ink", "gold", t=16), t, b, 100, 48); pone(im, placa("5 $", "ink", "gold", t=16), t, b + .2, 284, 48); return im
    im = puente11(t, "dia"); pega(im, dorso12(0), 76, 80); pega(im, dorso12(1), 196, 76); return im


son(cuando(159, "de cinco"), "moneda", .5); son(cuando(159, "de cinco") + .2, "moneda", .5)


def s_fueronellos(t):
    b = cuando(160, "Pero si") - .1; q = round(cl((t - b) / 3.2), 2) if t > b else 0; im = _rio12("noche", True, False).copy(); pega(im, puente_lado(430, 132, "brown", "tan", "slate", q), -23, 34); fig(im, pareja12(), 192, 202, k=1.3); mira_(im, gorra12(), 50, 176); return im


son(ini(160), "ola", .4); son(cuando(160, "Pero si"), "brillo", .7); son(cuando(160, "Pero si") + 1.6, "brillo", .5)


def caja_com():
    c = capa(186, 92); d = lapiz(c); d.rounded_rectangle((1, 1, 184, 90), 8, fill=C["white"]); d.ellipse((10, 12, 34, 36), fill=C["mag"], outline=C["ink"]); d.ellipse((17, 16, 27, 26), fill=C["cream"]); d.pieslice((13, 25, 31, 43), 180, 360, fill=C["cream"]); texto(c, 44, 14, "COMENTARIOS", 8, "ink", None); [d.line((44, y, x, y), fill=C["grey"], width=2) for y, x in ((30, 166), (40, 130))]; d.rounded_rectangle((44, 56, 176, 80), 6, fill=C["ice"], outline=C["slate"]); texto(c, 52, 64, "UN PUENTE", 8, "slate", None); return contorno(c)


def s_comentarios(t): im = giro(t, "blue", "navy", 4); presentador(im, 26, 84, t, 161, "pillo", 0, t > fin(161) - .2); k = sale(t - cuando(161, "¿Qué") + .1, .3) if t > cuando(161, "¿Qué") - .1 else 0; pega(im, caja_com(), 176 + 214 * (1 - k), 58); return im


son(cuando(161, "¿Qué"), "pop", .9)


def s_herencia(t):
    b = cuando(162, "La del") - .1; im = _calle12().copy() if False else giro(t, "dusk", "mag", 4)
    if t < b: cara(im, "tuh", 30, 72, t, None, "susto", 1); pone(im, testamento12(), t, cuando(162, "te ha") - .1, 270, 92); return im
    im = degradado([(0, "sky"), (80, "ice"), (120, "cream")]).copy(); olas(im, 128, t, "blue", "sky", 9); pega(im, G_(velero(), .9), 210, 44 + int(3 * math.sin(t * 1.6))); cara(im, DRA, 30, 72, t, None, "pillo", 1); pone(im, cofre9(), t, b + .4, 256, 168) if False else None; entra(im, placa("EL PIRATA DRAKE", "ink", "gold", t=16), t, b + .2, 128, 14, 260); return im


son(ini(162), "zas", .5); son(cuando(162, "te ha"), "papel", 1.0); son(cuando(162, "La del"), "canon", .8)


def s_herederos(t):
    b = cuando(163, "Solo tienes") - .1; im = _calle12().copy()
    if t < b: pega(im, G_(cofre9(), 1.5), 250, 100); [fig(im, _enmasc(k), 214 - 34 * k, 196 - (2 if int(t * 5 + k) % 3 == 0 else 0), k=1.3) for k in range(7)]; [destello(im, x, y, t + x) for x, y in ((270, 104), (330, 112), (300, 96))]; pega(im, placa("300 AÑOS ESPERANDO", "ink", "gold"), 212, 74); return im
    cara(im, "abo12", 226, 72, t, None, "pillo", -1); cara(im, "tuh", 14, 72, t, None, "normal", 1); vuelan(im, moneda(8), t, b + .2, (120, 130), (234, 130), 12, .3, 40, .6, 0); entra(im, placa("PARA LOS ABOGADOS", "ink", "gold"), t, cuando(163, "para los") - .1, 126, 26, 0, -50); return im


@lru_cache(None)
def _enmasc(k): s = figura(("indi", "granj", "karlb", "otro1", "oes0", "core", "comp1")[k % 7]).copy(); d = lapiz(s); d.rectangle((25, 13, 38, 17), fill=C["ink"]); d.rectangle((34, 14, 35, 16), fill=C["white"]); return s


son(ini(163), "paso", .5); son(ini(163) + .5, "brillo", .8); [son(cuando(163, "Solo tienes") + .7 + k * .3, "moneda", .7) for k in range(9)]


def s_final(t):
    im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(164) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 164, guino=t > fin(164)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(164), "zas"); son(fin(164), "brillo"); son(fin(164) + .5, "zas")
P += [(154, 0, s_murio), (155, 0, s_historia), (156, 0, s_puede), (157, 0, s_haw), (158, 0, s_ninguna), (159, 0, s_encambio), (160, 0, s_fueronellos), (161, 0, s_comentarios), (162, 0, s_herencia), (163, 0, s_herederos), (164, 0, s_final)]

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
PIEZA = dict(zip([p for p, _ in PARTES], ("marcha", "noir", "sigilo", "rag", "maquina", "tango", "lamento", "misterio", "vals", "rag", "fuga", "noir", "maquina", "lamento")))


def musica():
    """Una pieza por parte; los dos hombres de los cinco dólares, casi en silencio."""
    L = [("rag", 0.0, .9)]
    for p, a in PARTES:
        L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .85, "lamento": .45}.get(PIEZA[p], 1.0)))
        if a == ini(154): L += [("vals", ini(161) - .1, 1.0), ("marinera", ini(162) - .1, 1.0), ("rag", ini(164) - .1, 1.0)]
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    entre = lambda n, m=None, x=.4: (ini(n) - .12, fin(m or n) + x); desde = lambda n, s, x=.4: (cuando(n, s) - .12, fin(n) + x)
    callar = [entre(3), entre(10, x=.5), desde(12, "Y sigue"), desde(22, "La legal"), entre(29, x=.6), entre(31), desde(36, "Y se lo", .3), entre(38), desde(42, "Porque"), entre(50, x=.6), desde(57, "Y al que"), desde(61, "Tampoco"), entre(66, 67, .3), desde(75, "hay que"), entre(76, x=.8), entre(83, 85, .8), desde(94, "Que eran"), desde(97, "«Mala", .6), desde(98, "De los", .7), desde(103, "un policía"), entre(107), desde(114, "Los anuncios"), desde(118, "Solo faltaba"), desde(121, "Dentro", .5), entre(130, x=.5), desde(131, "Y de ahí", .5), desde(135, "Callarse"), desde(137, "Si cruzas"), entre(141, x=.6), entre(143, x=.7), desde(145, "«Yo"), desde(149, "¿Esto es"), entre(154, x=.5), entre(158, x=.7), (fin(163) - .1, fin(163) + .3)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
