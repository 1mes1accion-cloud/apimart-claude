"""Episodio 11: Ponzi, el hombre al que hacían cola para dar el dinero (Boston, 1920).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep11.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from boston import *
from boston import _mano, _ventana, _calle11, _seccion11, _oficina11, _fruteria, _correos11, _cine11, _florida, _nola, _puente11, _delantal, _visera, _fabrica11
from fondos import montes

M = Montaje(f"{AQUI}/episodios/11-ponzi.md", pausas={}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()
RET = lambda q: (lambda *a: (dama if q in DAMAS else retrato)(q, *a))


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None, b=None, polvo=0):
    """Busto; x, y son los de un retrato de 120x140 (sombreros y plumas sobresalen por arriba y por los lados)."""
    f = quien if callable(quien) else RET(quien); d = .4 + x * .013
    s = f(q5(b if b is not None else boca(n, t) if n is not None else 0), "guiño" if guino else parpadeo(t, d) if ojos is None else ojos, mira, gesto); s = tinte(s, "sand", polvo) if polvo else s; pega(im, s, x - (s.width - 120) // 2, y - s.height + 140)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False, boca_=None):
    pega(im, busto("anfitrion", boca_ if boca_ is not None else boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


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
MEL = lambda b=0, p=False, m=0, g="normal": meli(b, p, m, g)
ROS = lambda b=0, p=False, m=0, g="normal": rosa(b, p, m, g)
BEN = lambda b=0, p=False, m=0, g="normal": benjamin(b, p, m, g)
MIL = lambda b=0, p=False, m=0, g="normal": miller(b, p, m, g)


def dedos(im, x, y, sp, ang=0):
    """Un papel sujeto por una mano que asoma por abajo."""
    s = gira(sp, ang) if ang else sp; pega(im, s, x, y); d = lapiz(im); mx, my = x + s.width // 2, y + s.height; d.rounded_rectangle((mx - 9, my - 10, mx + 9, my + 8), 4, fill=C["skin"], outline=C["ink"]); d.rectangle((mx - 11, my + 6, mx + 11, my + 40), fill=C["brown"], outline=C["ink"])


# ============ 1. EL GANCHO ============
def s_boston(t):
    im = calle11(10 + 16 * t); fila(im, t, 250 - 16 * t, 188, 9, 24, -1, 0, False); entra(im, calendario("JULIO", "26", 74), t, cuando(0, "Lunes") - .1, 300, 10, 0, -80); entra(im, placa("BOSTON, 1920", "ink", "cream", t=16), t, .1, 20, 18, 0, -60); return im


son(.15, "campana", .6); son(cuando(0, "Lunes"), "papel", .8)


def s_cola(t):
    a = ini(1); b = cuando(1, "sube una") - .1
    if t < b: q = cl((t - a) / (b - a)); cam = 40 + 336 * q * q * (3 - 2 * q); im = calle11(cam); fila(im, t, 606 - 26 - cam, 188, 24, 22, -1, 2, False); return im
    return seccion11(t, 10)


son(ini(1), "zas", .4); pasos(ini(1), fin(1), .24, .4)


def s_fondo(t):
    im = calle11(190); [fila(im, t + k, 400 - k * 6, 178 + k * 9, 20, 24, -1, k * 2) for k in range(4)]; pega(im, placa("DE CUATRO EN FONDO", "ink", "gold", t=16), 48, 34); return im


[son(ini(2) + k * .16, "paso", .9) for k in range(6)]


@lru_cache(None)
def heladero():
    c = capa(92, 84); d = lapiz(c); d.rectangle((6, 34, 76, 66), fill=C["white"], outline=C["ink"]); d.rectangle((6, 34, 76, 42), fill=C["red"]); texto(c, 42, 50, "HELADOS", 8, "wine", None, True); d = lapiz(c); [(d.ellipse((x, 58, x + 22, 80), fill=C["ink"]), d.ellipse((x + 5, 63, x + 17, 75), fill=C["gold"])) for x in (12, 48)]; d.line((41, 6, 41, 34), fill=C["ink"], width=3); [d.polygon([(41 + k * 15, 4), (41 + k * 15 + 15, 16), (41 + k * 15, 16)] if False else [(41, 2), (41 + k * 15, 17), (41 + (k + 1) * 15, 17)], fill=C["red" if k % 2 else "white"], outline=C["ink"]) for k in range(-2, 2)]; d.line((76, 42, 90, 38), fill=C["ink"], width=3); return c


def s_helados(t):
    b, c = cuando(3, "Al revés") - .1, cuando(3, "Vienen") - .1; im = calle11(376); fila(im, t, 214, 186, 14, 24, -1, 1, False); h = heladero(); pega(im, h, 262, 112); s = G_(figura("hela11", "viva" if t < b else "pie", 0, True), 1.15); pega(im, s, 338 - 18, 190 - s.height)
    if t < b: dice(im, 280, 40, ["¿TODOS PARA", "MÍ?"], 60)
    elif t < c: dice(im, 296, 48, ["¿NO?"], 44)
    if t > c: [pega(im, gira(billete(), 12 * math.sin(t * 5 + k)), 196 - 24 * k, 100 - int(4 * abs(math.sin(t * 6 + k)))) for k in range(9)]
    return im


son(ini(3) + .1, "campana", .8); son(cuando(3, "Al revés"), "caida", .5); [son(cuando(3, "Vienen") + k * .12, "papel", .5) for k in range(8)]


def s_chiquito(t):
    b, c = cuando(4, "con bastón") - .1, cuando(4, "una flor") - .1; im = oficina11(t); mesa11(im, 0, 150, 150, 300)
    if t < b: s = pzito(); pega(im, s, 194, 150 - 58); mesa11(im, 5, 158, 90, 286); x = 14 + 40 * cl((t - ini(4)) / 1.4); flecha(im, 210, 38, 222, 84, "gold", 4); pega(im, placa("ES ESTE", "ink", "gold"), 176, 24)
    else:
        im = giro(t, "gold", "tan", 5); s = amplia(pzito("pie"), 2); k = min(1, rebote(t - b, .4)); pega(im, s, 126, 188 - int(s.height * k)); flecha(im, 292, 118, 236, 142, "wine", 4); pega(im, placa("BASTÓN", "white", "wine"), 292, 108); t > c and (flecha(im, 84, 92, 190, 110, "wine", 4), pega(im, placa("FLOR", "white", "wine"), 40, 82))
    return im


son(ini(4), "cerrojo", .6); son(cuando(4, "con bastón"), "golpe", .7); son(cuando(4, "una flor"), "brillo", .8)


def s_promete(t):
    b, c = cuando(5, "En mes") - .1, cuando(5, "Y paga") - .1; im = giro(t, "gold", "tan", 6); cara(im, PZ, 20, 76, t, None, "pillo", 0, guino=t > fin(5) - .3); k = min(1, rebote(t - cuando(5, "cincuenta") + .1, .35)) if t > cuando(5, "cincuenta") - .1 else 0; k and pega(im, placa("+50 %", "white", "wine", t=32), 172, -60 + 84 * k); t > b and pega(im, placa("EN 45 DÍAS", "ink", "cream", t=16), 176, 80); t > c and sella(im, "PAGADO", t, c, 262, 142, "green", -6, 24); return im


son(cuando(5, "cincuenta"), "moneda", 1.1); son(cuando(5, "En mes"), "pop", .8); son(cuando(5, "Y paga"), "sello", 1.2)


def s_papeleras(t):
    b, c = cuando(6, "Los cajones") - .1, cuando(6, "Los meten") - .1; im = oficina11(t); r = random.Random(7); n = 14 + int(26 * cl((t - ini(6)) / 3.4)); [pega(im, gira(billete(), r.randrange(-50, 50)), r.randrange(110, 290), 150 + r.randrange(0, 40)) for _ in range(n)]
    if t > b: k = int((t - b) * 7); vuelan(im, billete(), t, b, (330, 76), (250, 160), 12, .14, 30, .6)
    if t > c - .3:
        y = 2 * abs(math.sin((t - c) * 9)); q = abs(math.sin((t - c) * 6)); [pega(im, papelera11(1), x, 116) for x in (28, 200)]; s = G_(chica("green", "mint", "ink", "pie"), 1.75); im2 = capa(); pega(im2, s, 112, 176 - s.height - 26 - int(16 * q)); im.alpha_composite(im2); pega(im, papelera11(1).crop((0, 34, 66, 90)), 118, 150 - 12); [pega(im, gira(billete(), 60 * math.sin(t * 5 + k)), 120 + k * 16, 122 - int(22 * abs(math.sin(t * 6 + k)))) for k in range(3)]
    else: cara(im, MEL, 124, 62, t, None, "susto", 1 if t > b else 0)
    return im


son(ini(6), "papel", .9); son(cuando(6, "Los cajones"), "cajon", 1.0); [son(cuando(6, "Los meten") + k * .52, "golpe", .8) for k in range(4)]


def s_nada(t):
    b, c = cuando(7, "No vende") - .1, cuando(7, "No fabrica") - .1; im = giro(t, "red", "wine", 5); cara(im, PZ, 30, 76, t, None, "normal" if t < b else "pillo", 1 if t > b else 0); pega(im, placa("PONZI", "ink", "gold", t=24), 184, 22)
    for a, s, y in ((b, "VENDE:", 74), (c, "FABRICA:", 114)):
        if t > a: pega(im, placa(s, "white", "ink"), 186, y); sella(im, "NADA", t, a + .25, 306, y + 8, "red", -5, 16)
    return im


son(ini(7), "zas", .8); [son(cuando(7, s) + .3, "sello", 1.0) for s in ("No vende", "No fabrica")]


def s_arruinado(t):
    b = cuando(8, "es el hombre") - .1
    if t < b: im = calle11(376); [fila(im, t + k, 214 - k * 9, 186 + k * 8, 14, 24, -1, k * 3) for k in range(2)]; [fila(im, t + k, 262 + k * 9, 186 + k * 8, 7, 24, 1, k * 3 + 1, True) for k in range(2)]; s = pzito("viva", 0, False, False); pega(im, s, 206, 186 - s.height); return im
    im = giro(t, "navy", "ink", 4); cara(im, PZ, 6, 76, t, None, "normal", 1 if t < b + 1.6 else 0); d = lapiz(im); texto(im, 140, 44, "TIENE", 8, "mint"); texto(im, 140, 96, "DEBE", 8, "red"); d = lapiz(im); d.rectangle((140, 58, 380, 78), fill=C["ink"], outline=C["slate"]); q = sale(t - b - .1, .5) if t > b + .1 else 0; d.rectangle((143, 61, 143 + 90 * q, 75), fill=C["mint"]); u = sale(t - b - .7, 1.0) if t > b + .7 else 0; d.rectangle((140, 110, 392, 130), fill=C["ink"], outline=C["slate"]); d.rectangle((143, 113, 143 + 250 * u, 127), fill=C["red"]); u >= 1 and int(t * 5) % 2 and flecha(im, 340, 120, 372, 120, "gold", 6); return im


son(ini(8), "viva", .8); son(cuando(8, "es el hombre"), "zas", .6); son(cuando(8, "es el hombre") + .2, "moneda", .8); son(cuando(8, "es el hombre") + .8, "caida", 1.0)
P += [(0, 0, s_boston), (1, 0, s_cola), (2, 0, s_fondo), (3, 0, s_helados), (4, 0, s_chiquito), (5, 0, s_promete), (6, 0, s_papeleras), (7, 0, s_nada), (8, 0, s_arruinado)]


# ============ 2. DOS DÓLARES Y MEDIO ============
PJ = RET("ponzij")


def s_llega(t):
    b = cuando(9, "En América") - .1; c = cuando(9, "Llegó") - .1
    if t < c: im = giro(t, "green", "pine", 4) if t < b else giro(t, "blue", "navy", 4); cara(im, "ponzij", 28, 76, t, None, "normal", 1); q = (t - b) / .4; s = placa("CARLO" if t < b + .2 else "CHARLES", "ink", "cream", t=24); k = abs(1 - 2 * cl(q)) if t > b else 1; s = s.resize((s.width, max(2, int(s.height * k))), Image.NEAREST); mira_(im, s, 264, 92); pega(im, placa("ITALIA" if t < b + .2 else "AMÉRICA", "gold", "ink", "gold"), 236, 40); return im
    im = alta_mar(t, "dia", 134, 14); s = barco(260); x = -70 + 60 * (t - c); pega(im, s, x, 66 + int(2 * math.sin(t * 2))); entra(im, calendario("AÑO", "1903", 92), t, c + .1, 280, 10, 0, -80); return im


son(ini(9), "zas", .5); son(cuando(9, "En América"), "zas", .7); son(cuando(9, "Llegó"), "silbato", .5); son(cuando(9, "Llegó") + .4, "ola", .8)


@lru_cache(None)
def carta_n(s="A", col="red"):
    c = capa(30, 42); d = lapiz(c); d.rounded_rectangle((1, 1, 28, 40), 3, fill=C["white"], outline=C["ink"]); texto(c, 15, 6, s, 8, col, None, True); d = lapiz(c); d.polygon([(15, 18), (22, 26), (15, 35), (8, 26)], fill=C[col]); return c


def s_cartas(t):
    b = cuando(10, "El resto") - .1; im = camarote().copy(); d = lapiz(im)
    if t < b: cara(im, "ponzij", 126, 62, t, None, "pena", 0); d = lapiz(im); [(d.polygon([(x, 164), (x + s * 26, 158), (x + s * 34, 184), (x + s * 8, 188)], fill=C["cream"], outline=C["ink"])) for x, s in ((150, -1), (226, 1))]; pega(im, moneda(8), 116, 190 - 20); pega(im, placa("2,50 $", "ink", "gold", t=24), 222, 40); return im
    cara(im, "gross", 8, 40, t, None, "pillo", 1); cara(im, "agente11", 258, 40, t, None, "pillo", -1); cara(im, "ponzij", 132, 34, t, None, "pena", -1 if int(t * 1.6) % 2 else 1); mesa_red(im, 160, "green", "mint"); [pega(im, gira(carta_n(s, c), a), x, y) for s, c, x, y, a in (("A", "red", 92, 140, 14), ("K", "ink", 122, 150, -8), ("7", "red", 170, 146, 4), ("2", "ink", 200, 152, -12))]; vuelan(im, billete(), t, b + .4, (192, 160), (52, 150), 5, .5, 30, .6); vuelan(im, billete(), t, b + .6, (192, 160), (330, 150), 5, .5, 30, .6); return im


son(ini(10), "zas", .4); son(ini(10) + .3, "moneda", .6); [son(cuando(10, "El resto") + .4 + k * .25, "papel", .6) for k in range(9)]


def s_esperanzas(t):
    b = ini(12) - .06; im = giro(t, "tan", "brown", 4) if t < b else giro(t, "gold", "tan", 6); n = 11 if t < b else 12; cara(im, "ponzij", 20, 76, t, n, "normal" if t < b else "pillo", 1); pega(im, placa("2,50 $", "ink", "cream", t=16), 186, 30)
    if t > b: k = min(1, rebote(t - b, .5)); s = placa("1.000.000", "white", "wine", t=16); pega(im, s, 184, 200 - 132 * k); pega(im, placa("EN ESPERANZAS", "ink", "gold", t=8), 196, 224 - 128 * k); [destello(im, 180 + k2 * 44, 56 + 60 * (k2 % 2), t + k2 * .3) for k2 in range(5)]
    return im


son(ini(12), "brillo", 1.0)


def s_trabajos(t):
    b, c, e = cuando(13, "Sirvió") - .1, cuando(13, "Lo echaron") - .1, cuando(13, "Apúntate") - .1; m = cuando(13, "y por dar") - .1
    if t < b: im = cocina11().copy(); s = espalda9("brown", "choco", "choco" if False else "tan", int(t * 7)); s = figura("ponzij", "sentado"); cara(im, "ponzij", 26, 76, t, None, "normal", 1); [pega(im, plato11(), 172, 116 - k * 6) for k in range(9)]; d = lapiz(im); d.ellipse((140 + 6 * math.sin(t * 9), 138, 166 + 6 * math.sin(t * 9), 150), fill=C["white"], outline=C["ink"]); return im
    if t < c:
        im = comedor9().copy(); q = (t - b) / (c - b); x = 40 + 200 * q; s = G_(figura("ponzij", "senala", 0), 1.7); pega(im, s, x, 188 - s.height); mx = x + 78; roto = q > .62
        if not roto: [pega(im, plato11(), mx - 10, 98 - k * 5) for k in range(5)]; d = lapiz(im); d.ellipse((mx - 14, 104, mx + 34, 112), fill=C["grey"], outline=C["ink"])
        else: u = (q - .62) / .38; [pega(im, gira(plato11(), 200 * u + k * 60), 40 + 200 * .62 + 78 + (k - 2) * 26 * u, 98 + 80 * u * u - 5 * k * (1 - u)) for k in range(5)]
        return im
    if t < e:
        im = giro(t, "wine", "choco", 4)
        if t < m: s = G_(figura("ponzij", "pie"), 1.8); q = cl((t - c) / .7); d = lapiz(im); d.rectangle((20, 24, 116, 188), fill=C["ink"], outline=C["tan"], width=4); pega(im, gira(s, -300 * q), 40 + 210 * q, 60 - 50 * math.sin(math.pi * q) + 60 * q); texto(im, 68, 34, "SALIDA", 8, "gold", centro=True); return im
        cara(im, "ponzij", 10, 76, t, None, "pillo", 1); cara(im, "vecm1", 254, 76, t, None, "firme", -1); [pega(im, moneda(8), 150 + k * 24, 118 - int(6 * abs(math.sin(t * 5 + k)))) for k in range(3 if t < m + .7 else 2)]; pega(im, placa("CUENTA: 3", "ink", "cream"), 152, 40); t > m + .7 and pega(im, placa("HAY: 2", "white", "red"), 164, 60); return im
    im = giro(t, "blue", "navy", 4); presentador(im, 10, 80, t, 13, "pillo", 0); pega(im, apuntes(1, t - e), 188, 22); return im


@lru_cache(None)
def _apuntes(n):
    c = capa(170, 146); d = lapiz(c); d.rectangle((2, 8, 166, 144), fill=C["cream"], outline=C["ink"]); [d.line((8, y, 160, y), fill=C["ice"]) for y in range(48, 140, 18)]; d.rectangle((2, 8, 166, 30), fill=C["wine"]); texto(c, 84, 16, "NO OLVIDAR", 8, "white", None, True); d = lapiz(c); [(d.rectangle((x, 2, x + 4, 16), fill=C["grey"], outline=C["ink"])) for x in range(18, 156, 20)]
    for k, s in enumerate(("1. MAL CAMBIO", "2. EL BANCO")[:n]): texto(c, 14, 53 + k * 36, s, 8, "navy", None)
    return c


def apuntes(n, q): s = _apuntes(n - 1 if q < .35 else n).copy(); return s


son(ini(13), "burbujas", .8); son(cuando(13, "Sirvió"), "zas", .4); son(cuando(13, "Sirvió") + .85, "explosion", .4); son(cuando(13, "Lo echaron"), "golpe", 1.0); son(cuando(13, "y por dar"), "moneda", .8); son(cuando(13, "y por dar") + .75, "pop", .7); son(cuando(13, "Apúntate") + .3, "pluma", 1.0)


def s_anos(t):
    b = cuando(14, "Volveremos") - .1; im = giro(t, "slate", "coal", 3); q = cl((t - ini(14)) / 2.6); y = 1907 + int(10 * q); s = calendario("AÑO", str(y), 92); s = G_(s, 1.7); mira_(im, s, 192, 92); u = (q * 10) % 1
    if q < 1: p = capa(150, 66); d = lapiz(p); d.rectangle((1, 1, 148, 64), fill=C["cream"], outline=C["ink"]); texto(p, 74, 24, str(y - 1), 16, "grey", None, True); pega(im, gira(p, 80 * u), 118 + 190 * u, 74 + 60 * u * u - 60 * u)
    cara(im, "ponzij", -8, 74, t, None, "normal", -1); t > b and sella(im, "LUEGO", t, b, 296, 60, "red", -8, 24); return im


[son(ini(14) + k * .26, "papel", .5) for k in range(10)]; son(cuando(14, "Volveremos"), "sello", 1.0)


def s_rose(t):
    b, c = cuando(15, "Se quedó") - .1, cuando(15, "y la hundió") - .1
    if t < b:
        im = giro(t, "sky", "blue", 3); cara(im, PZS, 30, 76, t, None, "pillo", 1); cara(im, ROS, 214, 76, t, None, "pillo", -1); d = lapiz(im); k = 1 + .12 * math.sin(t * 6); x, y, r = 182, 70, 15 * k; d.polygon([(x - r, y), (x, y + r * 1.5), (x + r, y)], fill=C["red"]); [d.pieslice((x - r + q, y - r * .8, x + q, y + r * .6), 0, 360, fill=C["red"]) for q in (0, r)]; pega(im, placa("ROSE, TAQUÍGRAFA", "ink", "cream"), 226, 26); pega(im, placa("1918", "ink", "gold", t=16), 14, 18); return im
    u = cl((t - c) / 1.1) if t > c else 0; im = _fruteria().copy(); cap = capa(); [pega(cap, cajafruta(k, u < .1 or k == 1), 26 + k * 104, 104) for k in range(2)]; texto(cap, 126, 60, "FRUTAS Y VERDURAS", 8, "ink", "cream", True); im.alpha_composite(cap); cara(im, PZS, 244, 34, t, None, "normal" if t < c else "susto", -1); d = lapiz(im); d.rectangle((0, 154, W, H), fill=C["brown"], outline=C["ink"])
    if u > 0:
        [(lapiz(im).ellipse((x, y, x + 12, y + 12), fill=C[("red", "orange")[k % 2]], outline=C["ink"])) for k in range(14) for x, y in ((40 + k * 19 + 90 * u * (1 if k % 2 else -1), 120 + 60 * abs(math.sin(u * 6 + k)) * (1 - u) + 44 * u),)]
        im = gira(im, -7 * u).crop((0, 0, W, H)) if False else Image.fromarray(np.roll(np.array(im), int(80 * u * u), 0)); d = lapiz(im); d.rectangle((0, 0, W, int(80 * u * u)), fill=C["sky"]); olas(im, 214 - int(76 * u), t, "navy", "sky")
    return im


son(ini(15), "brillo", .8); son(cuando(15, "Se quedó"), "zas", .5); son(cuando(15, "y la hundió"), "chapuzon", 1.0); son(cuando(15, "y la hundió") + .3, "burbujas", .9)


def s_no(t):
    b, c = cuando(16, "Pidió") - .1, cuando(16, "Y el banco") - .1
    if t < b: im = giro(t, "peach", "orange", 4); cara(im, PZS, 14, 76, t, None, "pillo", 1); s = capa(150, 132); d = lapiz(s); d.polygon([(4, 10), (74, 4), (74, 122), (4, 128)], fill=C["white"], outline=C["ink"]); d.polygon([(74, 4), (146, 10), (146, 128), (74, 122)], fill=C["cream"], outline=C["ink"]); [texto(s, x, y, q, 8, c2, None, True) for x, y, q, c2 in ((40, 22, "COMPRE", "wine"), (40, 54, "¡YA!", "navy"), (40, 86, "OFERTA", "green"), (110, 22, "MÁS", "navy"), (110, 54, "VENTAS", "wine"), (110, 86, "ÚNICO", "green"))]; pega(im, gira(s, 4 * math.sin(t * 2)), 190, 30); return im
    im = banco11().copy(); cara(im, "hanov", 222, 40, t, None, "firme" if t > c else "normal", -1); cara(im, PZS, 34, 56, t, None, "normal" if t < c else "pena", 1); d = lapiz(im); d.rectangle((196, 160, W, 172), fill=C["gold"], outline=C["ink"]); d.rectangle((200, 170, W, H), fill=C["wine"], outline=C["ink"]); pega(im, hoja8("PRÉSTAMO", (("2.000 $", "wine"),), 84, 54), 150, 104 + 0); t > c + .4 and sella(im, "NO", t, c + .5, 192, 80, "red", -8, 48); return im


son(ini(16), "papel", .8); son(cuando(16, "Pidió"), "zas", .4); son(cuando(16, "Y el banco") + .5, "sello", 1.3)


def s_acuerdate(t):
    im = giro(t, "blue", "navy", 4); presentador(im, 10, 80, t, 17, "pillo", 1 if t < ini(17) + 1 else 0, t > fin(17) - .3); pega(im, apuntes(2, t - ini(17) - .3), 188, 22); return im


son(ini(17) + .6, "pluma", 1.0)
P += [(9, 0, s_llega), (10, 0, s_cartas), (11, 0, s_esperanzas), (13, 0, s_trabajos), (14, 0, s_anos), (15, 0, s_rose), (16, 0, s_no), (17, 0, s_acuerdate)]


# ============ 3. LA CARTA DE ESPAÑA ============
def s_carta(t):
    b, c = cuando(18, "Preguntan") - .1, cuando(18, "Y dentro") - .1; im = cuartito11().copy(); cara(im, PZS, 14, 76, t, None, "susto" if t > c + .4 else "normal", 1)
    if t < b: entra(im, calendario("VERANO", "1919", 96), t, ini(18), 160, 14, 0, -80); k = min(1, rebote(t - cuando(18, "Llega") + .1, .5)) if t > cuando(18, "Llega") - .1 else 0; k and pega(im, carta5("AL SEÑOR", 150, 88), 176, -100 + 188 * k); return im
    pega(im, carta10(("MUY SR. MÍO:", "¿Y LA REVISTA?"), 5, 160, 130), 170, 14)
    if t > c: k = min(1, rebote(t - c, .5)); s = gira(cupon11(), 6 * math.sin(t * 2)); mira_(im, s, 250, 210 - 100 * k); [destello(im, 194 + 112 * (j % 2), 76 + 60 * (j // 2), t + j * .4) for j in range(4)]
    return im


son(ini(18), "zas", .4); son(cuando(18, "Llega") + .2, "papel", 1.0); son(cuando(18, "Preguntan"), "papel", .7); son(cuando(18, "Y dentro") + .1, "brillo", 1.2)


def s_cupon(t):
    b, c, e = cuando(19, "Un vale") - .1, cuando(19, "Tú lo compras") - .1, cuando(19, "y lo metes") - .1
    if t < c: im = giro(t, "green", "pine", 4); k = min(1, rebote(t - ini(19), .4)); s = cupon11(2); s = G_(s, max(.1, k)); mira_(im, s, 192, 92); t > b and pega(im, placa("CORREOS", "ink", "gold"), 160, 6); return im
    if t < e: im = giro(t, "red", "wine", 4); pega(im, ventanilla(), 190, 20) if False else None; cara(im, "vecina0", 10, 76, t, None, "pillo", 1); cara(im, "correo11", 254, 76, t, None, "normal", -1); q = cl((t - c - .3) / .7); pega(im, moneda(8), 130 + 120 * q, 126 - 40 * math.sin(math.pi * q)); q > .9 and pega(im, G_(cupon11(), .7), 146, 78); pega(im, placa("TU PAÍS", "white", "ink"), 156, 24); return im
    im = giro(t, "red", "wine", 4); q = sale(t - e - .2, .6) if t > e + .2 else 0; c5 = capa(190, 150); s = carta5("", 170, 100, True); pega(im, cupon11(), 130, 6 + 66 * q); pega(im, s, 106, 84); d = lapiz(im); d.polygon([(107, 86), (192, 140), (277, 86), (277, 184), (107, 184)], fill=C["cream"], outline=C["ink"]); d.line((107, 184, 170, 128), fill=C["sand"]); d.line((277, 184, 214, 128), fill=C["sand"]); return im


son(ini(19), "pop", .8); son(cuando(19, "Un vale"), "sello", .6); son(cuando(19, "Tú lo compras") + .3, "moneda", .9); son(cuando(19, "y lo metes") + .3, "papel", 1.0)


def s_sello(t):
    b, c = cuando(20, "por un sello") - .1, cuando(20, "Así te") - .1; im = giro(t, "blue", "navy", 4)
    if t < c: cara(im, "vecm1", 8, 76, t, None, "normal", 1); cara(im, "correo11", 254, 76, t, None, "normal", -1); q = cl((t - ini(20) - .2) / .6); s = G_(cupon11(), .7); q < 1 and pega(im, s, 120 + 90 * q, 92 - 30 * math.sin(math.pi * q)); t > b and salta(im, sello5(2), t, b, 192, 92); pega(im, placa("EL SUYO", "white", "ink"), 160, 22); return im
    pega(im, carta5("CONTESTACIÓN", 190, 112), 98, 34); q = min(1, rebote(t - c, .3)); pega(im, sello5(1), 246, 37 - 60 * (1 - q)); sella(im, "GRATIS", t, cuando(20, "gratis") - .1, 192, 156, "green", -5, 24); return im


son(cuando(20, "por un sello"), "sello", .9); son(cuando(20, "Así te"), "papel", .8); son(cuando(20, "gratis"), "sello", 1.1)

_MA, _BO = (314, 86), (110, 78)


def mapa11(t, k=0.0):
    """El Atlántico entre Boston y Madrid; k 0-1 mueve un cupón."""
    im = mapa_atlantico().copy(); d = lapiz(im); [pega(im, pin("red"), x - 6, y - 18) for x, y in (_MA, _BO)]; return im


def s_mapa(t):
    b = cuando(21, "En Estados") - .1; im = mapa11(t); pega(im, placa("MADRID", "white", "ink"), _MA[0] - 34, _MA[1] + 6); pega(im, placa("BOSTON", "white", "ink"), _BO[0] - 30, _BO[1] + 6); t > ini(21) + .3 and pega(im, placa("30 CTS", "white", "wine", t=16), _MA[0] - 48, _MA[1] + 24); t > b and (salta(im, sello5(2), t, b, 44, 110), pega(im, placa("5 CENTAVOS", "white", "blue"), 76, 120)); return im


son(ini(21), "zas", .4); son(ini(21) + .35, "pop", .8); son(cuando(21, "En Estados"), "sello", .8)


@lru_cache(None)
def peseta(r=26): c = capa(2 * r + 4, 2 * r + 4); d = lapiz(c); d.ellipse((1, 1, 2 * r + 1, 2 * r + 1), fill=C["ice"], outline=C["ink"], width=2); d.ellipse((6, 6, 2 * r - 4, 2 * r - 4), outline=C["grey"], width=2); texto(c, r + 1, r - 10, "1", 8, "slate", None, True); texto(c, r + 1, r + 2, "PTA", 8, "slate", None, True); return c


def s_peseta(t):
    b, c = cuando(22, "había bajado") - .1, cuando(22, "Y el cupón") - .1; im = giro(t, "tan", "brown", 3); d = lapiz(im); [(d.rectangle((40 + k * 34, 86 + k * 18, 74 + k * 34, 190), fill=C["wine"], outline=C["ink"])) for k in range(5)]; q = cl((t - b) / 1.0) * 4; k = int(q); u = q - k; x = 57 + 34 * q; y = 86 + 18 * (k + (u > .5) * 1) - 22 * math.sin(math.pi * u) if k < 4 else 86 + 72; pega(im, gira(peseta(), -90 * q), x - 28, y - 54); d = lapiz(im); d.rectangle((250, 86, 350, 190), fill=C["green"], outline=C["ink"]); pega(im, G_(cupon11(), .8), 250, 24); t > c and sella(im, "IGUAL", t, c + .3, 300, 126, "ink", -4, 16); return im


[son(cuando(22, "había bajado") + .1 + k * .25, "golpe", .5) for k in range(4)]; son(cuando(22, "Y el cupón") + .3, "sello", .8)


def s_diez(t):
    a, b, c = cuando(23, "Comprabas") - .1, cuando(23, "cambiabas") - .1, cuando(23, "y ganabas") - .1; im = mapa11(t); q = cl((t - a - .5) / (b - a)); P_ = [(_MA[0] + (_BO[0] - _MA[0]) * k / 20, _MA[1] + (_BO[1] - _MA[1]) * k / 20 - 40 * math.sin(math.pi * k / 20)) for k in range(21)]; ruta(im, P_, q, "red"); x, y = P_[int(20 * q)]; pega(im, G_(cupon11(), .5), x - 32, y - 22); t > a and pega(im, placa("PAGAS 4,5", "white", "wine"), 268, 112); t > b and pega(im, placa("TE DAN 5", "white", "blue"), 60, 112)
    if t > c: k = min(1, rebote(t - c, .4)); s = placa("+10 %", "ink", "gold", t=32); pega(im, s, 192 - s.width // 2, 200 - 64 * k)
    return im


son(cuando(23, "Comprabas"), "moneda", .7); son(cuando(23, "cambiabas"), "sello", .7); son(cuando(23, "y ganabas"), "brillo", 1.0)


def s_legal(t):
    im = giro(t, "green", "pine", 5); cara(im, PZS, 24, 76, t, None, "pillo", 1); pega(im, cupon11(), 198, 24); t > ini(24) + .25 and visto(im, 312, 40, 18, 7); sella(im, "LEGAL", t, cuando(24, "legal") - .1, 262, 136, "green", -6, 24); return im


son(ini(24) + .25, "bip", .9); son(cuando(24, "legal"), "sello", 1.2)


def s_medio(t):
    b, c = cuando(25, "El diez") - .1, cuando(25, "es medio") - .1; im = pizarra().copy()
    if t < b: presentador(im, 132, 72, t, 25, "pillo", 0); return im
    texto(im, 192, 24, "10 % DE 5 CENTAVOS", 16, "white", centro=True)
    if t > c:
        q = cl((t - c - .2) / .3); m = moneda(34); l, r = m.crop((0, 0, m.width // 2, m.height)), m.crop((m.width // 2, 0, m.width, m.height)); pega(im, l, 158 - 14 * q, 62); 
        if q < 1: pega(im, r, 193 + 14 * q, 62)
        else: pega(im, tinte(r, "pine", .7), 207, 62)
        texto(im, 192, 148, "MEDIO CENTAVO", 16, "gold", centro=True)
    else: pega(im, moneda(34), 158, 62)
    return im


son(cuando(25, "El diez"), "pluma", .9); son(cuando(25, "es medio") + .2, "golpe", .9)


def s_doscientos(t):
    b = cuando(26, "Y no te dan") - .1; c = cuando(26, "Te dan sellos") - .1
    if t < b:
        im = giro(t, "sky", "blue", 3); n = int(200 * cl((t - ini(26) - .3) / 2.0)); r = random.Random(5)
        for k in range(n): row = int(math.sqrt(k * 1.15)); pega(im, gira(cuponcito(), r.randrange(-18, 18)), 128 + (r.random() - .5) * 210 * (1 - k / 230), 176 - k * .62 + r.randrange(-3, 3))
        rotulin(im, 66, 16, 108, "CUPONES", str(n)); pega(im, dolar11(1), 304, 150); texto(im, 337, 138, "1 DÓLAR", 8, "white", centro=True); return im
    im = giro(t, "gold", "tan", 5); cara(im, PZS, 132, 76, t, None, "normal" if t < c else "pena", 0, ojos=True if t > c + .5 else None); q = int((t - c) * 14) if t > c else 0; r = random.Random(3); [pega(im, gira(sello5(), r.randrange(-40, 40)), 140 + r.randrange(0, 82), 74 + r.randrange(0, 78)) for _ in range(min(q, 11))]
    if t < c: pega(im, dolar11(2), 126, 16); cruz(im, 192, 48, 26, 9)
    else: [pega(im, gira(sello5(), 200 * t + k * 50), (k * 53 + 20) % 370, (t * 110 + k * 41) % 230 - 40) for k in range(8)]
    return im


[son(ini(26) + .3 + k * .13, "papel", .4) for k in range(16)]; son(cuando(26, "Y no te dan"), "pop", .8); [son(cuando(26, "Te dan sellos") + k * .1, "sello", .5) for k in range(9)]


def s_igual(t):
    b = cuando(27, "O la hizo") - .1; im = pizarra().copy(); [texto(im, 24, 24 + k * 22, s, 8, "white") for k, s in enumerate(("200 CUPONES = 1 $", "1.000 $ = 200.000", "1 MILLÓN = ...")[:3 if t > b else 0])]; t < b and texto(im, 24, 40, "?", 48, "white"); cara(im, PZS, 222, 62, t, None, "normal" if t < b else "pillo", -1 if t < b + .9 else 0, guino=t > fin(27) - .6); r = random.Random(3); [pega(im, gira(sello5(), r.randrange(-40, 40)), 232 + r.randrange(0, 82), 92 + r.randrange(0, 60)) for _ in range(3)]; t > b + .8 and [cruz(im, 100, 28 + k * 22, 8, 3) for k in range(0)]; return im


son(ini(27), "tacha", .6) if False else None; son(cuando(27, "O la hizo"), "pluma", .9); son(fin(27) - .6, "brillo", .7)
P += [(18, 0, s_carta), (19, 0, s_cupon), (20, 0, s_sello), (21, 0, s_mapa), (22, 0, s_peseta), (23, 0, s_diez), (24, 0, s_legal), (25, 0, s_medio), (26, 0, s_doscientos), (27, 0, s_igual)]


# ============ 4. EL PEOR MOMENTO ============
@lru_cache(None)
def puerta11(dorado=True):
    im = Image.new("RGBA", (W, H), C["tan"]); d = lapiz(im); r = random.Random(6); [d.polygon([(x, y), (x + 14, y + 4), (x + 8, y + 16), (x - 5, y + 10)], fill=C["sand"]) for x, y in ((30, 40), (340, 70), (56, 120), (320, 140), (90, 20))]; d.rectangle((0, 184, W, H), fill=C["choco"]); d.rectangle((122, 14, 262, 186), fill=C["brown"], outline=C["ink"], width=3); [d.rectangle(q, outline=C["choco"], width=2) for q in ((136, 104, 186, 172), (198, 104, 248, 172))]; [d.line(q, fill=C["choco"]) for q in ((150, 30, 158, 60), (236, 80, 228, 100), (130, 150, 140, 168))]; d.ellipse((242, 94, 252, 104), fill=C["gold"], outline=C["ink"]); return im


def s_letrero(t):
    b, c = cuando(28, "Ponzi abre") - .1, cuando(28, "con ciento") - .1; im = puerta11().copy(); entra(im, calendario("DICIEMBRE", "1919", 100), t, ini(28), 10, 28, -110, 0)
    if t > b: k = min(1, rebote(t - b, .4)); s = capa(152, 42); d = lapiz(s); d.rectangle((1, 1, 150, 40), fill=C["gold"], outline=C["ink"], width=2); d.line((4, 5, 146, 5), fill=C["cream"]); texto(s, 76, 11, "SECURITIES", 8, "ink", None, True); texto(s, 76, 24, "EXCHANGE CO.", 8, "ink", None, True); pega(im, s, 116, -50 + 92 * k); s2 = pzito("pie"); pega(im, G_(s2, 1.3), 268, 186 - int(74 * 1.3)); destello(im, 254, 46, t)
    t > c and pega(im, placa("CAPITAL: 150 $", "white", "wine"), 264, 88); return im


son(ini(28), "zas", .4); son(cuando(28, "Ponzi abre") + .1, "golpe", .9); son(cuando(28, "con ciento"), "moneda", .8)


def s_trato(t):
    b = cuando(29, "Yo compro") - .1
    if t < b: im = giro(t, "orange", "wine", 4); cara(im, "tu11", 4, 76, t, None, "normal", 1); cara(im, PZS, 260, 76, t, None, "pillo", -1); a = cuando(29, "Tú me dejas") - .1; q = sale(t - a - .2, .8) if t > a + .2 else 0; mira_(im, dolar11(1), 140 + 104 * q, 96 - 22 * math.sin(math.pi * q)); texto(im, 192, 44, "100 $", 16, "gold", centro=True); return im
    im = mapa_europa().copy(); L = ((60, 150), (120, 96), (176, 70), (230, 120), (264, 76), (200, 160), (296, 140)); n = 1 + int((t - b) / .28); [salta(im, G_(cupon11(), .5), t, b + k * .28, x, y - 10, .3) for k, (x, y) in enumerate(L[:n])]; cara(im, PZS, 268, 84, t, None, "pillo", -1); return im


son(cuando(29, "Tú me dejas") + .3, "papel", .7); [son(cuando(29, "Yo compro") + k * .28, "pop", .6) for k in range(7)]


def s_noventa(t):
    im = giro(t, "orange", "wine", 4); k = min(1, rebote(t - ini(30), .45)); cara(im, PZS, 6, 76, t, None, "pillo", 1); s = pagare11(); pega(im, s, 160, -110 + 134 * k); t > cuando(30, "ciento") - .1 and int(t * 6) % 2 and lapiz(im).rectangle((290, 79, 338, 93), outline=C["red"], width=2); return im


son(ini(30), "papel", .9); son(cuando(30, "ciento"), "moneda", 1.0)


def s_banquero(t):
    im = banco11().copy(); cara(im, "hanov", 132, 42, t, None, "normal", 0, ojos=True); q = (t - ini(31)) % 1.1; [texto(im, 226 + 9 * k + int(6 * math.sin(t * 2 + k)), 50 - 13 * k, "Z", 8 + 8 * (k > 0), "white") for k in range(3)]; d = lapiz(im); d.rectangle((0, 158, W, 170), fill=C["gold"], outline=C["ink"]); d.rectangle((0, 170, W, H), fill=C["wine"], outline=C["ink"]); u = cl((t - ini(31) - .5) / .5); pega(im, moneda(8), 90, 100 + 48 * u * u); b = cuando(31, "Al año") - .1; pega(im, placa("5 %", "white", "ink", t=24), 20, 30); t > b and pega(im, placa("AL AÑO", "ink", "cream", t=16), 262, 60); return im


son(ini(31) + 1.0, "moneda", 1.0); son(cuando(31, "Al año"), "pop", .6)


def s_cunado(t):
    b, c = cuando(32, "Pero tu cuñado") - .1, cuando(32, "Tu cuñado pone") - .1; im = casa_tu().copy(); cara(im, "tu11s", 24, 44, t, None, "firme" if t < b else "normal", 1 if t > b else 0)
    if t < b: dice(im, 104, 24, ["YA, CLARO."], 30)
    if t > b: x = 400 - 206 * sale(t - b, .4); cara(im, "cunadoc", x, 44, t, None, "pillo", 0 if t > c else -1)
    hule(im); t > c and en_mesa(im, dolar11(1), t, c, 160, 150, 100, 0); return im


son(cuando(32, "Pero tu cuñado"), "zas", .8); son(cuando(32, "Tu cuñado pone") + .1, "golpe", .7)


def s_abanico(t):
    b, c = cuando(33, "la mitad") - .1, cuando(33, "vuelve") - .1
    if t < c: im = giro(t, "navy", "dusk", 4); q = cl((t - ini(33)) / (b - ini(33))); n = int(45 * q) if t < b else 45; s = calendario("DÍAS", str(n), 84); mira_(im, G_(s, 1.7), 130, 94); t > b and pega(im, placa("PROMETIÓ 90", "white", "slate"), 236, 70); t > b + .3 and pega(im, placa("PAGA A LOS 45", "ink", "gold"), 236, 94); return im
    im = casa_tu().copy(); q = cl((t - c) / 1.8); cara(im, "tu11s", 24, 44, t, None, "susto", 1); x = 330 - 130 * q; y = 44 - 3 * abs(math.sin(q * 9)); [pega(im, gira(dolar11(1), 70 - k * 24), x - 60 + k * 17, y + 74 - (14 - abs(k - 3) * 4)) for k in range(7)]; cara(im, "cunadoc", x, y, t, None, "pillo", -1); [pega(im, gira(dolar11(1), 60 - k * 20), x - 44 + k * 14, y + 96 - (12 - abs(k - 3) * 4)) for k in range(7)]; hule(im); [destello(im, x - 30 + k * 40, 40 + 30 * (k % 2), t + k * .3) for k in range(4)]; return im


[son(ini(33) + k * .12, "tic", .6) for k in range(12)]; son(cuando(33, "vuelve"), "brillo", 1.0); son(cuando(33, "vuelve") + .6, "papel", .8)


def s_esacara(t):
    im = giro(t, "gold", "orange", 7); q = cl((t - ini(34)) / 2.6); k = 1.2 + .5 * q; g = 7 * math.sin(t * 2) if q > .6 else 0; s = G_(retrato("cunado", 0, "guiño" if fin(34) - 1.3 < t < fin(34) - .8 else False, 0, "pillo"), k); pega(im, s, 192 - s.width // 2, 214 - s.height + 40 * q); [destello(im, 60 + 264 * (j % 2), 40 + 44 * (j // 2), t + j * .25) for j in range(6)]; return im


son(ini(34), "zas", .5); son(fin(34) - 1.3, "brillo", 1.0)


def s_peor(t):
    b, c = cuando(35, "No cuando") - .1, cuando(35, "Cuando pagan") - .1; im = Image.new("RGBA", (W, H), C["ink"])
    if t < b: im = tinte(casa_tu().copy(), "ink", .6); cara(im, "tu11s", 132, 60, t, None, "normal", 0); im = luz(im, 192, 110, 74, "ink", 60); return im
    t > b and texto(im, 192, 56, "¿CUANDO NO PAGAN?", 16, "slate", centro=True); d = lapiz(im); t > c - .25 and d.line((192 - 132, 64, 192 - 132 + 264 * cl((t - c + .25) / .2), 64), fill=C["red"], width=4)
    if t > c: k = min(1, rebote(t - c, .3)); s = placa("CUANDO PAGAN", "ink", "gold", t=24); s = G_(s, max(.1, k)); mira_(im, s, 192, 116)
    return im


son(ini(35), "apaga", .8); son(cuando(35, "Cuando pagan"), "trueno", .9)


def s_hucha(t):
    b = ini(36) + .75; im = casa_tu().copy(); cara(im, "tu11s", 30, 48, t, None, "normal", 1 if t < b + .3 else 0); hule(im); h = amplia(hucha(0 if t < b else 2), 1); s = G_(h, 1.5); pega(im, s, 214, 172 - s.height - (3 if b < t < b + .15 else 0)); return im


son(ini(36), "zas", .4); son(ini(36) + .75, "pop", .9)
P += [(28, 0, s_letrero), (29, 0, s_trato), (30, 0, s_noventa), (31, 0, s_banquero), (32, 0, s_cunado), (33, 0, s_abanico), (34, 0, s_esacara), (35, 0, s_peor), (36, 0, s_hucha)]


# ============ 5. LA CUENTA ============
def s_pizarra(t):
    im = pizarra().copy(); presentador(im, 26, 72, t, 37, "pillo", 1 if t > cuando(37, "que esto") else 0); q = cl((t - ini(37)) / 1.2); texto(im, 268, 40, "LA CUENTA"[:max(1, int(9 * q))], 24 if False else 16, "white", centro=True); t > cuando(37, "Despacio") - .1 and texto(im, 268, 76, "(DESPACIO)", 8, "gold", centro=True); return im


son(ini(37), "pluma", 1.0); son(cuando(37, "Despacio"), "pop", .6)


def _caja(im, t, caja, debe, rot=True):
    texto(im, 26, 22, "EN CAJA", 8, "white"); rot and texto(im, 230, 22, "DEBE", 8, "white"); caja is not None and texto(im, 26, 36, f"{caja} $", 24, "mint"); debe is not None and texto(im, 230, 36, f"{debe} $", 24, "red"); d = lapiz(im); d.line((192, 18, 192, 172), fill=C["white"], width=2)


def s_reparto(t):
    b, c = cuando(38, "Diez se") - .1, cuando(38, "Quedan") - .1; im = pizarra().copy(); _caja(im, t, 100 if t < b + .5 else 90, None, False); q = sale(t - ini(38), .4); r = sale(t - b, .7) if t > b else 0; n = 9
    t > b - .3 and cara(im, "agente11", 400 - 146 * sale(t - b + .3, .4), 60, t, None, "pillo", -1)
    for k in range(10):
        x, y = 32 + (k % 5) * 30, 88 + (k // 5) * 40; m = capa(28, 30); d = lapiz(m); d.rectangle((1, 1, 26, 28), fill=C["mint"], outline=C["ink"]); d.rectangle((4, 4, 23, 25), outline=C["green"]); texto(m, 14, 11, "10", 8, "pine", None, True)
        if k == 9: x += 88 * r; y -= 30 * r
        else: y -= 90 * (1 - q)
        pega(im, m, x, y)
    if t > b - .3: pega(im, placa("EL AGENTE", "ink", "gold"), 268, 26)
    return im


son(ini(38), "papel", .8); son(cuando(38, "Diez se"), "zas", .7); son(cuando(38, "Diez se") + .5, "moneda", .8); son(cuando(38, "Quedan"), "pluma", .8)


def s_debe(t):
    im = pizarra().copy(); _caja(im, t, 90, 150 if t > cuando(39, "ciento") - .1 else None); [pega(im, dolar11(), 30 + k * 14, 96 + k * 20) for k in range(3)]; pega(im, pagare11(172), 200, 78); return im


son(cuando(39, "ciento"), "pluma", 1.1); son(cuando(39, "ciento") + .2, "golpe", .6)


def s_faltan(t):
    b, c = cuando(40, "¿De dónde") - .1, cuando(40, "Del siguiente") - .1; im = pizarra().copy(); _caja(im, t, 90, 150); k = min(1, rebote(t - ini(40), .35)); s = placa("FALTAN 60 $", "white", "wine", t=16); pega(im, s, 192 - s.width // 2, -30 + 94 * k)
    if t > c: x = 420 - 266 * sale(t - c, .5); cara(im, "vecm0", x, 88, t, None, "normal", 0 if t > c + .9 else -1); pega(im, placa("EL SIGUIENTE", "ink", "gold"), 140, 62 + 200 * (1 - sale(t - c, .5)) if False else 116) if False else None
    elif t > b: texto(im, 192, 124, "¿?", 32, "gold", centro=True)
    return im


son(ini(40), "golpe", .9); son(cuando(40, "¿De dónde"), "pop", .7); son(cuando(40, "Del siguiente"), "zas", .8)


def s_agujeros(t):
    b = cuando(41, "Era un") - .1
    if t < b: im = giro(t, "tan", "brown", 4); [cara(im, q, x, 76, t + k, None, "normal", 0) for k, (q, x) in enumerate((("tu11", 4), ("vecina0", 132), ("vecm1", 258)))]; return im
    im = giro(t, "sand", "tan", 4); q = min(1, rebote(t - b, .45)); [pega(im, G_(agujero11(92), max(.1, q)), 12 + k * 122 + 50 * (1 - q), 62 + 3 * math.sin(t * 3 + k)) for k in range(3)]; r = (t - b) % 1.2 / 1.2; [pega(im, gira(billete(), 300 * r + k * 50), 60 + k * 122, 40 + 80 * r) for k in range(3) if r < .8]; return im


son(cuando(41, "Era un"), "caida", 1.0); son(cuando(41, "Era un") + .4, "golpe", .7)


JZ = ("juez1", "juez0", "juez2")


def s_supremo(t):
    n = 42 if t < ini(43) - .06 else 43; b = cuando(42, "«Siempre") - .1; im = supremo11().copy(); [cara(im, q, x, 0, t + k, n if q == "juez0" and (n == 43 or t > b) else None, "firme", 0) for k, (q, x) in enumerate(zip(JZ, (44, 132, 220)))]; estrado11(im, 122)
    if t < b: entra(im, placa("TRIBUNAL SUPREMO, 1924", "ink", "gold"), t, ini(42) + .2, 102, 142, 0, 80)
    else:
        q = cl((t - ini(43)) / 3.2) if n == 43 else 0; d = lapiz(im); d.rectangle((92, 134, 292, 180), fill=C["ink"], outline=C["gold"]); texto(im, 100, 140, "ÉXITO", 8, "mint"); texto(im, 100, 160, "AGUJERO", 8, "red"); d = lapiz(im); d.rectangle((168, 140, 168 + 10 + 108 * q, 148), fill=C["mint"]); d.rectangle((168, 160, 168 + 10 + 108 * q, 168), fill=C["red"])
    return im


son(ini(42), "maza", .9); son(cuando(42, "«Siempre"), "pop", .5); son(ini(43) + .1, "caida", .5)


def s_imagina(t): im = giro(t, "mag", "dusk", 6); presentador(im, 132, 72, t, 44, "pillo", 0, t > fin(44) - .3); [destello(im, 90 + 200 * (k % 2), 40 + 50 * (k // 2), t + k * .3) for k in range(4)]; return im


son(ini(44), "brillo", 1.0)


def s_setenta(t):
    b = cuando(45, "necesitas") - .1; im = giro(t, "navy", "blue", 3); q = 0 if t < b else 1 + min(2, int((t - b) / .85)); N = (6, 10, 17, 28)[q]; r = random.Random(4)
    for k in range(N): fi, co = k // 10, k % 10; s = vec(k * 5 + k // 3); s = G_(s, .9); pega(im, s, 26 + co * 34 + (fi % 2) * 14, 84 + fi * 26 - (6 * abs(math.sin(t * 6 + k)) if k >= ((0, 6, 10, 17)[q]) else 0))
    pega(im, placa(f"DÍA {45 * q}", "ink", "cream", t=16), 16, 18); q and pega(im, placa("+67 %", "white", "wine", t=16), 284, 18); return im


[son(cuando(45, "necesitas") + k * .85, "pop", .9) for k in range(3)]; son(ini(45), "paso", .7)


def s_crece(t):
    a, b = ini(46), fin(46); im = espacio().copy(); q = cl((t - a) / (b - a)); s = 41.8 * q; n = (5 / 3) ** s
    if s < 5: im = giro(t, "navy", "blue", 3); [pega(im, G_(vec(k * 5 + k // 3), .9), 140 + (k % 6) * 30 - 40, 96 + (k // 6) * 22) for k in range(min(14, max(1, int(n))))]
    elif s < 14: im = calle11(190); m = int(4 + (s - 5) * 1.6); [fila(im, t + k, 400 - k * 7, 116 + k * 7, 20, 22, -1, k * 2) for k in range(min(12, m))]
    elif s < 25: im = mapa_usa(()).copy(); r = random.Random(3); d = lapiz(im); [(d.rectangle((x - 1, y, x + 1, y + 3), fill=C["wine"]), d.line((x - 2, y - 1, x + 2, y - 1), fill=C["ink"])) for x, y in ((262 + r.gauss(0, 1) * 6 * (s - 12), 78 + r.gauss(0, 1) * 4 * (s - 12)) for _ in range(int(60 * (s - 13)))) if 14 < x < 290 and 26 < y < 150]
    else: mira_(im, planeta(int(t * 6), 74, round(cl((s - 25) / 16.8) * 20) / 20), 192, 100)
    rotulin(im, 96, 34, 172, f"DÍA {miles(int(s * 45))}", miles(n), "gold", 16 if n < 1e8 else 8); pega(im, placa("CUENTA NUESTRA", "white", "slate"), 254, 14); return im


[son(ini(46) + k * .18, "tic", .5 + k * .02) for k in range(27)]


def s_humanidad(t):
    b = cuando(47, "Y mes y") - .1; im = espacio().copy()
    if t < b: mira_(im, planeta(0, 84, 1.0), 192, 98); pega(im, placa("TODA LA HUMANIDAD", "ink", "gold", t=16), 54, 82); pega(im, placa("CUENTA NUESTRA", "white", "slate"), 254, 14); return im
    mira_(im, planeta(0, 60, 1.0), 60, 176); s = G_(pzito("senala", 0, False, False), 1.5); pega(im, s, 46, 122 - s.height + 6); pega(im, gira(catalejo11(), 18), 112, 34 - 4 * math.sin(t * 2)); d = lapiz(im); [d.point((250 + (k * 37) % 120, 30 + (k * 23) % 70), fill=C["gold"]) for k in range(12)]; t > b + .8 and dice(im, 214, 74, ["¿HAY ALGUIEN?"], 14); return im


son(ini(47) + .1, "campana", 1.0); son(cuando(47, "Y mes y"), "zas", .6); son(cuando(47, "Y mes y") + .8, "pop", .8)
P += [(37, 0, s_pizarra), (38, 0, s_reparto), (39, 0, s_debe), (40, 0, s_faltan), (41, 0, s_agujeros), (42, 0, s_supremo), (44, 0, s_imagina), (45, 0, s_setenta), (46, 0, s_crece), (47, 0, s_humanidad)]


# ============ 6. EL DINERO QUE NO SALÍA ============
def s_ocho(t):
    b = cuando(48, "Porque") - .1
    if t < b: im = giro(t, "blue", "navy", 4); presentador(im, 14, 80, t, 48, "pillo", 0); n = 1 + int(7 * cl((t - ini(48)) / 1.6)); [pega(im, calendario("1919" if k == 0 else "1920", m, 48, 8), 168 + (k % 4) * 53, 24 + (k // 4) * 64) for k, m in enumerate(("DIC", "ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL")[:n])]; return im
    im = oficina11(t, False); q = ((t - b) * .7) % 1; pega(im, puerta_banco(1.0), 120, 24); u = q * 2 if q < .5 else 2 - q * 2; x = 176 + 120 * u; s = G_(vec(0, "anda", int(t * 8), q >= .5), 1.4); pega(im, s, x - 40, 186 - s.height); pega(im, G_(billete(), 1.6), x + 4 - (20 if q >= .5 else 0), 122); flecha(im, 196, 44, 150, 44, "gold", 5) if q >= .5 else flecha(im, 150, 44, 196, 44, "slate", 5); return im


[son(ini(48) + k * .2, "papel", .5) for k in range(8)]; pasos(cuando(48, "Porque"), fin(48), .25, .6)


def s_benjamin(t):
    b = cuando(49, "Dieciocho") - .1; c = cuando(49, "Trabaja") - .1; im = banco11().copy(); cara(im, BEN, 132, 36, t, None, "normal" if t < c else "pillo", 0); d = lapiz(im); d.rectangle((0, 150, W, 162), fill=C["gold"], outline=C["ink"]); d.rectangle((0, 162, W, H), fill=C["wine"], outline=C["ink"]); pega(im, placa("BENJAMIN BROWN", "ink", "cream", t=8), 14, 40); t > b and pega(im, placa("18 AÑOS", "ink", "gold", t=16), 14, 60); t > c and pega(im, placa("CAJA DE AHORROS", "white", "navy"), 246, 48); [pega(im, fajo(3), 20 + k * 34, 130) for k in range(3)]; return im


son(ini(49), "zas", .6); son(cuando(49, "Dieciocho"), "pop", .7); son(cuando(49, "Trabaja"), "tecla", .7)


def s_cobra(t):
    b = cuando(50, "En julio") - .1; im = giro(t, "sky", "blue", 4); cara(im, BEN, 8, 76, t, None, "normal" if t < b else "pillo", 1); k = min(1, rebote(t - ini(50) - .1, .4)) if t > ini(50) + .1 else 0; pega(im, placa("JUNIO", "ink", "cream"), 170, 22); pega(im, placa("PONE", "white", "slate"), 170, 40); [pega(im, fajo(3), 168 + j * 24, 200 - 116 * k) for j in range(2)]; texto(im, 200, 114, "400 $", 16, "white", centro=True) if k > .6 else None
    if t > b: k = min(1, rebote(t - b, .4)); pega(im, placa("JULIO", "ink", "cream"), 288, 22); pega(im, placa("COBRA", "white", "green"), 288, 40); [pega(im, fajo(3 + (j == 1) * 2), 280 + j * 28, (84 if j != 1 else 76) + 116 * (1 - k)) for j in range(3)]; texto(im, 326, 114, "600 $", 16, "gold", centro=True)
    return im


son(ini(50) + .2, "papel", .8); son(cuando(50, "En julio"), "moneda", 1.1)


def s_vuelve(t):
    im = oficina11(t, False); q = ((t - ini(51)) / 1.6) % 1; pega(im, puerta_banco(1.0), 250, 24); u = math.sin(math.pi * q); s = G_(figura("benja", "anda", int(t * 10), q >= .5), 1.4); x = 124 + 116 * u; pega(im, s, x, 186 - s.height); pega(im, fajo(4 if q < .5 else 5), x + (46 if q < .5 else 0), 120); s2 = G_(pzito("pie", 0, False, False), 1.4); pega(im, s2, 20, 186 - s2.height); mesa11(im, 0, 164, -2, 116); pega(im, placa("SALE: 600 $" if q < .5 else "ENTRA: 600 $", "white", "wine" if q < .5 else "green", t=8), 126, 22); return im


pasos(ini(51), fin(51), .2, .7); son(ini(51) + .7, "papel", .7); son(ini(51) + 2.2, "papel", .7)


def s_papel(t):
    b = cuando(52, "Y el chico") - .1; im = giro(t, "orange", "wine", 4); cara(im, PZ, -2, 76, t, None, "pillo", 1); cara(im, BEN, 266, 76, t, None, "normal" if t < b else "pillo", -1); q = sale(t - ini(52) - .3, .8); p = pagarito(); s = G_(p, 1.8); A, B = 120, 212
    if t < b: pega(im, s, A + (B - A) * q, 84 - 16 * math.sin(math.pi * q))
    else: u = sale(t - b - .3, .8) if t > b + .3 else 0; pega(im, s, B - (B - A) * u, 64 + 30 * u if False else 72 - 12 * math.sin(math.pi * u)); pega(im, s, A + (B - A) * u, 122 + 8 * math.sin(math.pi * u))
    return im


son(ini(52) + .3, "papel", .9); son(cuando(52, "Y el chico") + .3, "papel", .9)


def s_amigo(t):
    b, c = ini(54) - .1, cuando(54, "tuviera") - .1; im = alcoba11().copy(); s = G_(figura("gross", "pie"), 1.45); q = cl((t - ini(53) - .2) / 1.6); x = 214 - 40 * q
    if t > c - 1.0: m = G_(damita("madreg", "anda", int(t * 7), True), 1.3); xm = 400 - 130 * cl((t - c + 1.0) / 2.6); im2 = capa(); pega(im2, m, xm, 160 - m.height); a = np.array(im2); a[:, :302] = 0; a[:, 366:] = 0; im.alpha_composite(Image.fromarray(a))
    if t < b: pega(im, s, 224, 188 - s.height); pega(im, G_(pagarito(), 1.3), 208, 118); pega(im, placa("A NOMBRE DE BENJAMIN", "ink", "cream"), 104, 22) if t > cuando(53, "A nombre") - .1 else pega(im, placa("600 $", "ink", "gold", t=16), 112, 20)
    else: u = cl((t - b) / .7); s = G_(figura("gross", "sentado" if u > .4 else "pie", 0, True), 1.45); pega(im, s, 224, 188 - s.height); px = 206 - 70 * u; pega(im, G_(pagarito(), 1.3), px, 118 + 42 * u); d = lapiz(im); (u >= 1) and d.rectangle((44, 124, 222, 142), fill=C["red"], outline=C["ink"]); t > c + .8 and pega(im, silba(int(t * 6) % 2), 268, 76)
    return im


@lru_cache(None)
def silba(k=0): c = capa(22, 24); d = lapiz(c); y = 4 * k; d.ellipse((2, 14 - y // 2, 9, 20 - y // 2), fill=C["white"], outline=C["ink"]); d.line((9, 2, 9, 17 - y // 2), fill=C["white"], width=2); d.line((9, 2, 17, 5), fill=C["white"], width=3); return contorno(c)


son(ini(53), "papel", .8); son(ini(54), "zas", .5); pasos(cuando(54, "tuviera") - 1.0, cuando(54, "tuviera") + 1.4, .36, .7)


def s_todos(t):
    im = giro(t, "green", "pine", 4)
    if t < cuando(55, "Hubo") - .1: cara(im, BEN, 58, 76, t, None, "normal", 1); cara(im, "gross", 206, 76, t, None, "pillo", -1); return im
    for k, (q, w, x, r) in enumerate((("flor11", "un florista", 2, "FLORISTA"), ("meca11", "un mecánico", 132, "MECÁNICO"), (CURA, "un cura", 262, "CURA"))):
        a = cuando(55, w) - .1
        if t > a: cara(im, q, x, 76 + 150 * (1 - min(1, rebote(t - a, .4))), t, None, "pillo" if k == 2 and t > a + .5 else "normal", 0); pega(im, placa(r, "ink", "cream"), x + 60 - ancho(r) // 2, 40); pega(im, G_(pagarito(), 1.3), x + 78, 150)
    return im


CURA = lambda b=0, p=False, m=0, g="normal": cura(b, p, m, g)
[son(cuando(55, w), "pop", .9) for w in ("un florista", "un mecánico", "un cura")]


def s_inspectores(t):
    b = cuando(56, "y le dieron") - .15; im = seccion_puerta(t); q = cl((t - ini(56)) / 1.5); u = sale(t - b, 1.0) if t > b else 0; dentro = 1.6 < t - ini(56) and t < b
    for k, n in enumerate(("insp11", "insp12")):
        x = (-30 - 40 * k + 210 * q) if t < b else 160 - 40 * k - 120 * u + 30 * k * u; s = G_(figura(n, "anda" if q < 1 or 0 < u < 1 else "pie", int(t * 8) + k, t > b), 1.5)
        if not dentro: pega(im, s, x, 188 - s.height); pega(im, G_(lupa(11), 1.0) if t < b else G_(pagarito(), 1.2), x + (62 if t < b else -10), 104)
    dentro and pega(im, placa("...", "ink", "cream", t=16), 244, 24); return im


def seccion_puerta(t):
    im = _pasillo().copy(); a = ini(56) + 1.3; b = cuando(56, "y le dieron") - .15; ab = cl((t - a) / .25) if t < a + .5 else 1 - cl((t - a - .5) / .25) if t < b - .2 else 1; pega(im, puerta_banco(round(ab, 1)), 206, 54); return im


@lru_cache(None)
def _pasillo():
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); d.rectangle((0, 120, W, 188), fill=C["tan"]); d.line((0, 120, W, 120), fill=C["brown"], width=3); d.rectangle((0, 186, W, H), fill=C["choco"]); [(d.line((x, 0, x, 16), fill=C["ink"]), d.polygon([(x - 10, 26), (x + 10, 26), (x + 5, 14), (x - 5, 14)], fill=C["green"], outline=C["ink"])) for x in (70, 180, 330)]; return im


pasos(ini(56), ini(56) + 1.5, .22, .8); son(ini(56) + 1.6, "cerrojo", .8); son(cuando(56, "y le dieron"), "cerrojo", .7); son(cuando(56, "y le dieron") + .3, "papel", .9)


def s_chofer(t):
    b, c = cuando(57, "Aparcaban") - .1, cuando(57, "y salía") - .1; q = sale(t - b, .9) if t > b else 0
    if t < b: im = giro(t, "slate", "coal", 4); cara(im, "chofer", 20, 76, t, None, "pillo", 1); pega(im, pagare11(), 182, 36 + 4 * math.sin(t * 3)); return im
    im = calle11(150); x = -300 + 330 * q; co = G_(coche11(int(t * 10) if q < 1 else 0), 1.5); pega(im, co, x, 74)
    if t > c - .2: k = min(1, rebote(t - c + .2, .4)); d = lapiz(im); x0 = int(x) + 78; d.rectangle((x0, 92, x0 + 62, 170), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((x0 + 5, 98, x0 + 57, 138), fill=C["navy"], outline=C["ink"]); [d.line((q2, 98, q2, 124), fill=C["gold"]) for q2 in range(x0 + 11, x0 + 57, 8)]; texto(im, x0 + 31, 150, "CAJA", 8, "ink", None, True)
    s = G_(vec(2, "anda" if t < c else "pie", int(t * 7), True), 1.35); pega(im, s, 400 - 150 * cl((t - b - .7) / 1.4), 190 - s.height); s = G_(figura("chofer", "senala" if t > c else "pie"), 1.35); q >= 1 and pega(im, s, 4 + 0, 190 - s.height); return im


son(ini(57), "zas", .4); son(cuando(57, "Aparcaban"), "engranaje", .7); son(cuando(57, "y salía") - .15, "cerrojo", .9); son(cuando(57, "y salía") + .2, "campana", .8)
P += [(48, 0, s_ocho), (49, 0, s_benjamin), (50, 0, s_cobra), (51, 0, s_vuelve), (52, 0, s_papel), (53, 0, s_amigo), (55, 0, s_todos), (56, 0, s_inspectores), (57, 0, s_chofer)]


# ============ 7. DE COMPRAS ============
@lru_cache(None)
def _super():
    im = Image.new("RGBA", (W, H), C["peach"]); d = lapiz(im); [d.rectangle((0, y, W, y + 6), fill=C["tan"], outline=C["ink"]) for y in (46, 92)]; r = random.Random(4); [d.rectangle((x, y - h, x + 13, y - 1), fill=C[r.choice(("red", "green", "blue", "gold", "mag", "white", "sky"))], outline=C["ink"]) for y in (46, 92) for x in range(4, W, 16) for h in (r.randrange(16, 30),)]; d.rectangle((0, 170, W, H), fill=C["cream"]); [d.rectangle((x, 170 + (x // 24 % 2) * 23, x + 24, 192 + (x // 24 % 2) * 23), fill=C["ice"]) for x in range(0, W, 24)]; d.line((0, 170, W, 170), fill=C["ink"], width=2); return im


def compra(im, t, x, cosas, anda=True, izq=False):
    """Ponzi empujando su carrito; cosas = (sprite, dx, y de la base, instante)."""
    for s, dx, y, t0 in cosas:
        if t > t0: k = min(1, rebote(t - t0, .45)); pega(im, s, x + dx - s.width // 2, y - s.height - 170 * (1 - k))
    pega(im, carro11(), x, 78); s = G_(pzito("anda" if anda else "senala", int(t * 8)), 1.45); pega(im, s, x - 62, 192 - s.height)


def s_millon(t):
    b = cuando(58, "Y Ponzi") - .1
    if t < b: im = oficina11(t); q = cl((t - ini(58)) / 2.2); [pega(im, gira(billete(), t * 200 + k * 40), (k * 47) % 370, (t * 150 + k * 37) % 230 - 24) for k in range(22)]; rotulin(im, 192, 56, 236, "ESTA SEMANA", f"{miles(1000000 * q)} $"); return im
    im = _super().copy(); compra(im, t, -120 + 220 * cl((t - b) / 1.6), ()); return im


[son(ini(58) + k * .2, "moneda", .5) for k in range(10)]; son(cuando(58, "Y Ponzi"), "campana", .8); pasos(cuando(58, "Y Ponzi"), fin(58), .24, .6)


def s_carro(t):
    a, b, c = ini(59) + .2, cuando(59, "Un coche") - .1, cuando(59, "Bastones") - .1; im = _super().copy(); co = G_(coche11(), .72); L = [(casam(), 60, 158, a), (co, 128, 158 if False else 150, b)] + [(baston11(), 30 + k * 13, 152 - k * 2, c + k * .12) for k in range(4)]; compra(im, t, 110 + 6 * math.sin(t * 1.5), L, True)
    pega(im, placa("PUÑOS DE ORO" if t > c else "A MEDIDA, CON CHÓFER" if t > b else "12 HABITACIONES", "ink", "gold"), 10, 14); return im


son(ini(59) + .55, "golpe", 1.0); son(cuando(59, "Un coche") + .3, "golpe", 1.0); [son(cuando(59, "Bastones") + .2 + k * .12, "moneda", .7) for k in range(4)]


def s_madre(t):
    b = cuando(60, "en primera") - .1; im = alta_mar(t, "dia", 134, 14)
    if t < b: pega(im, barco(250), 60 + 10 * (t - ini(60)), 62 + int(2 * math.sin(t * 2))); return im
    im = pared("wine", "mag").copy(); [ojo_buey(im, x, 74, 28, t, "dia") for x in (66, 318)]; cara(im, "madrep", 132, 60, t, None, "pillo", 0); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["white"], outline=C["ink"]); [pega(im, taza7(), x, 146) for x in (90, 250)]; pega(im, placa("1.ª CLASE", "ink", "gold", t=16), 116, 12); return im


son(ini(60), "ola", .8); son(cuando(60, "en primera"), "campana", .9)


def s_empresa(t):
    b = cuando(61, "¿Y te") - .1
    if t < b: im = giro(t, "sand", "tan", 4); s = banquito8("tan", "brown", "OFICINA"); pega(im, G_(s, 1.7), 200, 40); cara(im, PZ, 14, 76, t, None, "pillo", 1); sella(im, "COMPRADO", t, cuando(61, "donde") + .4, 270, 104, "red", -8, 16); return im
    im = giro(t, "blue", "navy", 4); presentador(im, 10, 80, t, 61, "pillo", 0); pega(im, _apuntes(2), 188, 22); d = lapiz(im); q = cl((t - b - .5) / .5); q and d.rectangle((196, 106, 196 + 118 * q, 122), outline=C["red"], width=2); return im


son(ini(61), "zas", .4); son(cuando(61, "donde") + .4, "sello", 1.0); son(cuando(61, "¿Y te") + .5, "pluma", .8)


def s_banco_carro(t):
    im = _super().copy(); q = t - ini(62) + .1; k = min(1, rebote(max(0, q), .4)); x = 96; b = G_(banquito8("cream", "sand", "HANOVER"), 1.35); pega(im, casam(), x + 26, 82 - 0); pega(im, b, x + 78, 120 - b.height - 130 * (1 - k) + (8 * cl((q - .7) / .2))); f = retrato("hanov", 0, parpadeo(t), 0, "susto").crop((20, 24, 100, 104)); f = G_(f, .42); pega(im, f, x + 78 + 40, 120 - b.height + 54 - 130 * (1 - k) + (8 * cl((q - .7) / .2))); compra(im, t, x, (), False); q > .6 and pega(im, gira(placa("NO", "white", "red", t=16), -12), x + 176, 24); return im


son(ini(62) + .1, "golpe", 1.2); son(ini(62) + .75, "golpe", .9)


def s_macarrones(t):
    b = cuando(63, "Que, bien") - .1; im = _fabrica11().copy(); m = G_(maca11(), 1.2); mx, my = 170, 54; pega(im, m, mx + (int(t * 14) % 2), my); [pega(im, macarron(int(t * 200 + k * 70) % 360), mx + 50 + (k * 17) % 74, my + 108 + ((t * 70 + k * 23) % 40)) for k in range(7)]; r = random.Random(1); n = int(70 * cl((t - ini(63)) / 5)); [pega(im, macarron(r.randrange(360)), mx + 88 + r.gauss(0, 1) * 34 - 12, 184 - r.random() * 14 * (1 + n / 70)) for _ in range(n)]; cara(im, PZ, 6, 60, t, None, "pillo", 1); d = lapiz(im); d.rectangle((0, 188, W, H), fill=C["tan"]); t > b + .4 and pega(im, placa("FABRICA: ALGO", "ink", "gold"), 218, 30); return im


[son(ini(63) + k * .4, "engranaje", .6) for k in range(12)]; son(cuando(63, "Que, bien") + .4, "campana", .9)


def s_queria(t):
    im = giro(t, "gold", "tan", 6); cara(im, PZ, 132, 76, t, 64, "pillo", 0); [pega(im, s, x, y + 5 * math.sin(t * 2 + k)) for k, (s, x, y) in enumerate(((casam(), 10, 40), (G_(coche11(), .6), 262, 46), (baston11(), 96, 24), (G_(banquito8(), .8), 20, 120), (G_(maca11(), .6), 272, 116)))]; return im


son(ini(64), "brillo", .7)


def s_ahorrador(t):
    b = cuando(65, "Ahí") - .1; im = _super().copy(); im = tinte(im, "ink", .55); d = lapiz(im); d.rectangle((112, 40, 272, 170), fill=C["brown"], outline=C["ink"], width=3); d.rectangle((122, 62, 262, 160), fill=C["ink"]); texto(im, 192, 48, "CUPONES", 8, "gold", centro=True); telaranas(im, 124, 64, 46); telaranas(im, 260, 64, 40, -1, 1); u = 8 * math.sin(t * 2); d = lapiz(im); d.line((222, 64, 222, 104 + u), fill=C["ice"]); d.ellipse((217, 104 + u, 227, 113 + u), fill=C["coal"], outline=C["ice"]); d.point([(220, 109 + u), (224, 109 + u)], fill=C["white"]); t > b and pega(im, placa("0", "red", "ink", t=24), 178, 122) if False else None; cara(im, PZ, 4, 76, t, None, "pillo", 1 if t < b else 0, guino=t > fin(65) - .35); return im


son(ini(65), "apaga", .7)
P += [(58, 0, s_millon), (59, 0, s_carro), (60, 0, s_madre), (61, 0, s_empresa), (62, 0, s_banco_carro), (63, 0, s_macarrones), (64, 0, s_queria), (65, 0, s_ahorrador)]


# ============ 8. EL ARTÍCULO ============
@lru_cache(None)
def PORT1(): return post11((("DOBLA EL", 16, "ink"), ("DINERO EN", 16, "wine"), ("TRES MESES", 16, "ink")), 210, 156, foto8(PZ, 50, 50))


def s_portada(t):
    b = cuando(66, "El Boston") - .1; im = giro(t, "red", "wine", 6); q = cl((t - b) / .7) if t > b else 0
    if q: k = max(.1, q); s = PORT1(); mira_(im, gira(G_(s, k), 720 * (1 - q)) if q < 1 else s, 192, 94)
    else: s = G_(calendario("SÁBADO", "24", 84), 1.7); mira_(im, s, 192, 90)
    return im


son(ini(66), "zas", .5); son(cuando(66, "El Boston"), "zas", .8); son(cuando(66, "El Boston") + .65, "sello", 1.1)


def s_ochomillones(t):
    im = giro(t, "gold", "tan", 6); cara(im, PZ, 8, 76, t, None, "pillo", 0); q = cl((t - ini(67) - .2) / 1.4); rotulin(im, 256, 40, 236, "DICEN QUE TIENE", f"{miles(8500000 * q)} $"); [pega(im, saco8("$"), 170 + k * 46, 116 + 0 * k) for k in range(4) if q * 4 > k]; return im


[son(ini(67) + .2 + k * .16, "moneda", .6) for k in range(9)]


@lru_cache(None)
def diario11(n="EL OTRO", w=132, h=110, col="navy"): c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.line((w // 2, 1, w // 2, h), fill=C["sand"], width=2); texto(c, w // 2, 10, n, 8, col, None, True); d = lapiz(c); d.line((8, 22, w - 8, 22), fill=C["ink"]); [(d.line((10, y, w // 2 - 6, y), fill=C["grey"]), d.line((w // 2 + 6, y, w - 10, y), fill=C["grey"])) for y in range(30, h - 6, 6)]; return contorno(c)


@lru_cache(None)
def POSTM(): return post11((("DOBLA EL", 16, "ink"), ("DINERO", 16, "wine")), 140, 104)


def s_horan(t):
    b = cuando(68, "Trabaja") - .1; c = cuando(68, "en la competencia") - .1; im = oficina9("dusk", "navy", "dia" if False else "noche").copy(); cara(im, "horan", 132, 50, t, None, "susto" if t < b else "normal", 0 if t < b else (1 if int(t * 2) % 2 else -1)); s = POSTM()
    q = sale(t - c, .4) if t > c else 0; pega(im, s, 122, 116); q and pega(im, diario11(), 126, 230 - 118 * q); t < b and pega(im, placa("PATRICK HORAN", "ink", "cream"), 20, 40); t > b and pega(im, placa("DE OTRO PERIÓDICO", "white", "navy"), 16, 40); return im


son(ini(68), "papel", .8); son(cuando(68, "en la competencia"), "papel", 1.0)


def s_mil600(t):
    im = calle11(376); fila(im, t, 214 - 30, 186, 12, 24, -1, 1, False); q = cl((t - ini(69)) / 1.4); s = figura("horan", "anda" if q < 1 else "pie", int(t * 9), True); pega(im, s, 390 - 184 * q, 190 - s.height); pega(im, fajo(4), 390 - 184 * q - 6, 142); q >= 1 and pega(im, placa("1.600 $", "white", "green", t=16), 240, 60); return im


pasos(ini(69), ini(69) + 1.4, .18, .9); son(ini(69) + 1.5, "moneda", 1.0)


def s_reflejo(t):
    b = cuando(70, "Ponzi se") - .1
    if t < b:
        im = giro(t, "slate", "coal", 3); s = G_(retrato("chofer", 0, False, 0, "susto"), 2.4); pega(im, s, 192 - s.width // 2, -66); c = calle11(100 + 40 * (t - ini(70))); fila(c, t, 400, 188, 22, 22, -1); c = c.crop((60, 66, 324, 204)).resize((132, 69), Image.NEAREST)
        g = gafas11(); pega(im, g, 42, 30); R = Image.new("RGBA", (W, H)); [R.paste(c.convert("RGB").crop((0, 0, 114, 69)).resize((114, 92), Image.NEAREST), (x, 38)) for x in (62, 208)]; M_ = Image.new("L", (W, H), 0); [lapiz(M_).ellipse((x, 38, x + 114, 130), fill=255) for x in (62, 208)]; im.paste(R.convert("RGB"), (0, 0), M_); d = lapiz(im); [d.line((x + 24, 52, x + 14, 74), fill=C["white"], width=3) for x in (62, 208)]; return im
    im = calle11(150); fila(im, t, 420, 172, 22, 22, -1, 3); co = coche11(); pega(im, co, 10, 116); q = cl((t - b) / .8); s = pzito("anda" if q < 1 else "pie", int(t * 8)); pega(im, s, 150 + 40 * q, 194 - s.height); return im


son(ini(70), "zas", .5); son(cuando(70, "Ponzi se"), "cerrojo", .8); pasos(cuando(70, "Ponzi se"), cuando(70, "Ponzi se") + .8, .22, .8)


def s_codicia(t):
    n = 71 if t < ini(72) - .06 else 72; b = cuando(71, "«Locura") - .1; im = giro(t, "orange", "wine", 5) if t < b else giro(t, "red", "ink", 7); L = ("tu11", "vecina0", "vecm1", "gross"); q = (t - ini(71)) * 1.0
    for k in range(4):
        x = -10 + k * 92; cara(im, L[k], x, 60 + 10 * (k % 2), t + k * .7, None, "susto" if t < b else "pillo", 0)
        if t > b: d = lapiz(im); [(d.ellipse((x + ex - 9, 50 + 10 * (k % 2) + 60, x + ex + 9, 68 + 10 * (k % 2) + 60), fill=C["gold"], outline=C["ink"]), texto(im, x + ex + 1, 55 + 10 * (k % 2) + 60, "$", 8, "pine", None, True)) for ex in (50, 70)] if int(t * 3 + k) % 4 else None
    t < b and (pega(im, placa("ESPERANZA", "white", "green", t=16), 14, 20), t > cuando(71, "codicia") - .1 and pega(im, placa("CODICIA", "white", "wine", t=16), 236, 20)); t > b and texto(im, 192, 20, "LOCURA DEL DINERO", 16, "gold", centro=True); return im


son(ini(71), "pop", .6); son(cuando(71, "codicia"), "pop", .8); son(cuando(71, "«Locura"), "trueno", .7); son(ini(72), "viva", .5)


def s_sabia(t): im = tinte(calle11(376), "ink", .62); q = cl((t - ini(73)) / 1.4); s = G_(ponzi(0, parpadeo(t), 0, "normal"), 1.1 + .25 * q); pega(im, s, 192 - s.width // 2, 214 - s.height + 20 * q); return im


son(ini(73), "apaga", .9)


def s_fiscal(t):
    b = cuando(74, "Pacta") - .1; im = despacho8("abogado").copy() if False else giro(t, "navy", "blue", 4); cara(im, PZ, 0, 76, t, None, "pillo", 1); cara(im, "fiscal11", 264, 76, t, None, "firme" if t < b else "normal", -1); pega(im, placa("EL FISCAL", "ink", "cream"), 288, 44)
    q = sale(t - b, .4) if t > b else 0; d = lapiz(im); y = 126 + int(4 * math.sin(t * 9) * (q >= 1)); q and [d.line(z, fill=C[k], width=16) for z, k in (((96, 170, 96 + 84 * q, y), "brown"), ((288, 170, 288 - 84 * q, y), "ink"))]; q > .5 and (d.rounded_rectangle((174, y - 13, 210, y + 13), 7, fill=C["skin"], outline=C["ink"], width=2), [d.line((x, y - 9, x, y + 8), fill=C["skin3"]) for x in (184, 192, 200)]); t < b and texto(im, 192, 40, "?", 48, "gold", centro=True); return im


son(ini(74), "misterio", .1) if False else None; son(cuando(74, "Pacta") + .3, "golpe", .8)


def s_auditor(t):
    b = cuando(75, "no aceptará") - .1; im = oficina11(t); cara(im, CON(0), 10, 46, t, None, "normal", 1 if t < b else 1); mesa11(im, 0, 160); [pega(im, libro("CAJA", c, 70, 60), 120 + k * 8, 104 - k * 6) for k, c in enumerate(("wine", "navy"))]; pega(im, lupa(14), 100 + 14 * math.sin(t * 2), 120)
    if t > b: k = min(1, rebote(t - b, .4)); s = hoja8("AVISO", (("NO SE ADMITE", "ink"), ("NI UN DÓLAR", "wine"), ("MÁS", "wine")), 132, 84); pega(im, s, 210, -120 + 150 * k)
    return im


son(ini(75), "papel", .8); son(cuando(75, "no aceptará") + .15, "golpe", 1.0)


def _tubo(im, t, chorro=1.0, a=0, mango=True):
    g = grifo11(); pega(im, g, 120, 24); mango and pega(im, volante11(a), 156, 20 - 2); d = lapiz(im)
    if chorro > 0: [pega(im, gira(billete(), t * 220 + k * 60), 126 + (k * 7) % 12, 96 + (t * 130 + k * 17) % 74) for k in range(int(6 * chorro))]
    pega(im, caja_abierta(), 88, 152); return im


@lru_cache(None)
def caja_abierta(): c = capa(112, 44); d = lapiz(c); d.rectangle((2, 6, 108, 42), fill=C["slate"], outline=C["ink"], width=2); d.rectangle((8, 10, 102, 16), fill=C["ink"]); texto(c, 56, 24, "LA CAJA", 8, "gold", centro=True); return c


def s_entrada(t):
    b, c = cuando(76, "Pero haz") - .1, cuando(76, "Ese negocio") - .1
    if t < b: im = giro(t, "sky", "blue", 4); cara(im, PZ, 132, 76, t, None, "normal", 0); d = lapiz(im); d.ellipse((160, 34, 224, 48), outline=C["gold"], width=4); [destello(im, 96 + 190 * (k % 2), 50 + 50 * (k // 2), t + k * .3) for k in range(4)]; return im
    if t < c: im = giro(t, "blue", "navy", 4); presentador(im, 132, 72, t, 76, "pillo", 0); return im
    im = tuberia11().copy(); d = lapiz(im); _tubo(im, t); pega(im, placa("LOS NUEVOS", "white", "green"), 270, 78); t > cuando(76, "una entrada") - .1 and pega(im, placa("LA ÚNICA ENTRADA", "ink", "gold"), 14, 14); return im


son(ini(76), "brillo", .9); son(cuando(76, "Pero haz"), "zas", .4); [son(cuando(76, "Ese negocio") + k * .16, "moneda", .4) for k in range(12)]


def s_cierra(t):
    q = cl((t - ini(77)) / .8); u = t - ini(77) - 1.0; im = tuberia11().copy(); _tubo(im, t, 1 - q, int(q * 8) * 45, u < 0); s = G_(pzito("viva" if u < .3 else "pie", 0, True, False), 1.5); pega(im, s, 200, 188 - s.height)
    if u > 0: k = min(1, rebote(u, .4)); pega(im, gira(volante11(0), 200 * (1 - k)), 174, 40 + 88 * k); d = lapiz(im); q2 = (t * 1.2) % 1; d.ellipse((140, 102 + 44 * q2, 146, 110 + 44 * q2), fill=C["mint"], outline=C["ink"])
    return im


son(ini(77), "engranaje", 1.0); son(ini(77) + 1.0, "pop", 1.0); son(ini(77) + 1.4, "golpe", .6)
P += [(66, 0, s_portada), (67, 0, s_ochomillones), (68, 0, s_horan), (69, 0, s_mil600), (70, 0, s_reflejo), (71, 0, s_codicia), (73, 0, s_sabia), (74, 0, s_fiscal), (75, 0, s_auditor), (76, 0, s_entrada), (77, 0, s_cierra)]


# ============ 9. NO HAY BASTANTES ============
def s_correos(t):
    b = cuando(78, "Y echa") - .1; im = _correos11().copy(); pega(im, armario11(0), 196, 14) if t < b else None; cara(im, "correo11", 60 if t < b else 236, 40, t, None, "normal" if t < b else "firme", 1 if t < b else -1); d = lapiz(im); d.rectangle((0, 166, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 162, W, 169), fill=C["tan"], outline=C["ink"])
    if t < b: t > cuando(78, "le preguntan") - .1 and dice(im, 196, 70, ["¿Y ESOS OCHO", "MILLONES?"], 100); pega(im, placa("EL JEFE", "ink", "gold"), 14, 40)
    else: L = ("8.000.000 $", "ENTRE 5 CTS", "="); pega(im, hoja8("CUENTA", tuple((s, "ink") for s in L[:1 + int((t - b) / .45)]), 130, 96), 70, 54)
    return im


son(ini(78), "campana", .6); son(cuando(78, "le preguntan"), "pop", .7); [son(cuando(78, "Y echa") + k * .45, "pluma", .8) for k in range(3)]


def s_torre(t):
    im = degradado([(0, "blue"), (120, "sky"), (216, "ice")]).copy(); a = ini(79); q = cl((t - a - .2) / (fin(79) - a - .4)); cam = 620 * q * q * (3 - 2 * q); y0 = cam
    for k, (x, yy, w) in enumerate(((20, -140, 90), (250, -200, 110), (60, -330, 120), (260, -420, 90), (10, -520, 110))): pega(im, nube(k + 2, w, "white"), x + 6 * math.sin(t + k), yy + y0)
    if 120 < 188 + cam - 0: pass
    d = lapiz(im); g = 188 + cam
    if g - 160 < H: r = _correos11().crop((0, 22, W, 182)); im.paste(r.convert("RGB"), (0, int(g - 160))); d = lapiz(im); d.rectangle((0, g - 172, W, g - 160), fill=C["wine"], outline=C["ink"]); [d.polygon([(110 + k * 22, g - 160), (122 + k * 22, g - 190 + 10 * (k % 2)), (134 + k * 22, g - 160)], fill=C["brown"], outline=C["ink"]) for k in range(-1, 8) if q > .1]
    torre = torre_cupones(); alto = int(900 * min(1, .12 + q * 1.4)); pega(im, torre.crop((0, 900 - alto, 130, 900)), 214, g - alto); pega(im, avion11(), 400 - 130 * (t - a), -286 + y0 + 6 * math.sin(t * 4)); rotulin(im, 97, 16, 182, "HACEN FALTA", miles(160000000 * cl(q * 1.15))) if q > .05 else None
    return im


son(ini(79) + .2, "zas", .7); [son(ini(79) + .2 + k * .16, "papel", .5) for k in range(18)]; son(ini(79) + .6, "explosion", .4); son(ini(79) + 2.2, "engranaje", .5)


def s_mundo(t):
    im = espacio().copy(); mira_(im, planeta(int(t * 8), 76, 0), 104, 96); s = placa("NO LOS HAY", "white", "wine", t=16); k = min(1, rebote(t - ini(80) - .3, .4)) if t > ini(80) + .3 else 0; k and pega(im, s, 400 - 206 * k, 84); return im


son(ini(80) + .3, "golpe", .8)


def s_armario(t):
    b = cuando(81, "tenemos") - .1; c = ini(82) - .1; im = _correos11().copy(); a = min(1, (t - ini(81) - .4) / .3); pega(im, armario11(1 if a > 0 else 0), 170, 10); 
    if t > b: k = min(1, rebote(t - b, .4)); pega(im, cajita27(), 229, 100 - 40 * (1 - k) + 2 - 40 + 40)
    cara(im, "correo11", 24, 40, t, 81 if t < c else 82, "normal" if t < c else "pena", 1 if t < c else 0); d = lapiz(im); d.rectangle((0, 166, 150, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 162, 152, 169), fill=C["tan"], outline=C["ink"]); t > c + .3 and pega(im, polilla(int(t * 8) % 2), 250 + 26 * math.sin(t * 2), 40 + 10 * math.sin(t * 5)); return im


son(ini(81) + .4, "cerrojo", .9); son(cuando(81, "tenemos"), "golpe", .7); son(ini(82) + .2, "apaga", .6)


def s_secreto(t):
    b, c = cuando(83, "«Ese") - .1, ini(84) - .1; im = calle11(376) if t < b else giro(t, "orange", "wine", 5)
    if t < b: [cara(im, q, x, 60, t + k, None, "normal", 1 if x < 130 else -1) for k, (q, x) in enumerate((("gacet0", -12), ("gacet1", 262)))]; cara(im, PZ, 128, 60, t, None, "pillo", 0); L = cuando(83, "¿Cómo") - .1; t > L and dice(im, 40, 16, ["¿CÓMO LO HACE?"], 20); [pega(im, _libreta(), x, 150) for x in (70, 282)]; return im
    cara(im, PZ, 132, 76, t, 83 if t < c else 84, "pillo", 0, guino=t > fin(84) - .1)
    if t > fin(84) + .05: q = cl((t - fin(84) - .05) / .35); pega(im, cremallera(round(q, 1)), 172, 151)
    return im


@lru_cache(None)
def _libreta(): c = capa(34, 34); d = lapiz(c); d.rectangle((4, 4, 29, 32), fill=C["white"], outline=C["ink"]); [d.line((8, y, 26, y), fill=C["grey"]) for y in (12, 18, 24)]; [d.rectangle((x, 1, x + 2, 7), fill=C["slate"]) for x in (9, 16, 23)]; return c


son(ini(83), "flash", .8); son(cuando(83, "¿Cómo"), "pop", .8); son(cuando(83, "«Ese"), "zas", .5); son(fin(84) + .05, "engranaje", .6)


def s_torpe(t):
    n = 85 if t < ini(86) - .06 else 86; b = cuando(85, "«Puede") - .1; im = _fruteria().copy(); [pega(im, cajafruta(k), 6 + k * 290 - (k == 1) * 6, 108) for k in range(2)]; cara(im, MIL, 132, 40, t, n if t > b else None, "normal" if n == 85 else "firme", -1 if n == 86 and t < ini(86) + 2 else 0); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 156, W, 163), fill=C["tan"], outline=C["ink"]); n == 86 and pega(im, G_(POSTM(), 1), 236, 40); return im


son(ini(85), "campana", .7); son(ini(86), "papel", .7)


@lru_cache(None)
def _millerp():
    """Miller de espaldas: el delantal tapaba el número de preso."""
    s = espalda9("grey", "slate", "grey").copy(); d = lapiz(s); [d.rectangle((14, y, 90, y + 7), fill=C["slate"]) for y in (72, 88, 104, 120)]; d.rectangle((26, 80, 80, 104), fill=C["white"], outline=C["ink"]); texto(s, 53, 84, "9520" if False else "PRESO", 8, "ink", None, True); texto(s, 53, 94, "N.º 1", 8, "wine", None, True); d = lapiz(s); [d.line(q, fill=C["white"], width=3) for q in ((40, 60, 36, 80), (64, 60, 70, 80))]; return s


def s_experto(t):
    b, c = cuando(87, "Y era un") - .1, cuando(87, "Veinte") - .1; im = _fruteria().copy(); [pega(im, cajafruta(k), 6 + k * 284, 108) for k in range(2)]; q = cl((t - c) / .5)
    if q < .5: s = miller(0, parpadeo(t), 0, "normal"); s = s.resize((max(3, int(120 * (1 - 2 * q))), 140), Image.NEAREST); pega(im, s, 192 - s.width // 2, 40)
    else: s = _millerp(); s = s.resize((max(3, int(s.width * 1.05 * (2 * q - 1))), int(s.height * 1.05)), Image.NEAREST); pega(im, s, 192 - s.width // 2, 40)
    d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 156, W, 163), fill=C["tan"], outline=C["ink"]); pega(im, placa("WILLIAM MILLER", "ink", "cream"), 12, 44); t > b and t < c + .4 and sella(im, "EXPERTO", t, b, 312, 66, "green", -6, 16); return im


son(cuando(87, "Y era un"), "sello", .9); son(cuando(87, "Veinte") + .1, "zas", .8); son(cuando(87, "Veinte") + .5, "cerrojo", 1.0)


def s_mismo(t):
    im = giro(t, "slate", "coal", 4); cara(im, MIL, 14, 76, t, None, "pena", 1); cara(im, PZ, 250, 76, t, None, "pillo", -1); pega(im, placa("HACE 20 AÑOS", "ink", "cream"), 14, 40); pega(im, placa("AHORA", "ink", "gold"), 290, 40); k = min(1, rebote(t - ini(88) - .5, .3)) if t > ini(88) + .5 else 0; k and texto(im, 192, 230 - 126 * k, "=", 48, "gold", centro=True, sombra="ink"); return im


son(ini(88) + .5, "campana", .9)
P += [(78, 0, s_correos), (79, 0, s_torre), (80, 0, s_mundo), (81, 0, s_armario), (83, 0, s_secreto), (85, 0, s_torpe), (87, 0, s_experto), (88, 0, s_mismo)]


# ============ 10. BOCADILLOS Y CAFÉ ============
def s_quieren(t):
    b = cuando(89, "La gente") - .1; im = calle11(376); [fila(im, t * 1.6 + k, 240 - k * 9, 180 + k * 8, 14, 24, -1, k * 3) for k in range(2)]; [fila(im, t * 1.6 + k, 268 + k * 9, 180 + k * 8, 7, 24, 1, k * 3 + 1, True) for k in range(2)]
    if t > b: [pega(im, gira(pagarito(), 14 * math.sin(t * 7 + k)), 6 + 40 * k, 84 - int(8 * abs(math.sin(t * 6 + k * 1.3)))) for k in range(10)]; dice(im, 130, 24, ["¡MI DINERO!"], 40)
    return im


son(ini(89), "viva", .5); son(cuando(89, "La gente"), "trueno", .5); son(cuando(89, "La gente") + .1, "viva", .9)


def s_bocadillos(t):
    b = cuando(90, "Ponzi manda") - .1; c = cuando(90, "y café") - .1
    if t < b: im = _pasillo().copy(); q = cl((t - ini(90) - .5) / .5); pega(im, G_(puerta_banco(round(1 - q, 1)), 1.2), 114, 28); q >= 1 and pega(im, gira(placa("CERRADO", "white", "red", t=16), -6), 136, 80); return im
    im = calle11(330); fila(im, t, 330, 178, 18, 23, -1, 2)
    for k in range(4): x = 400 - (t - b) * 74 + k * 92; -110 < x < W and pega(im, camarero11(int(t * 8) + k, True, "cafe" if k % 2 else "bocata"), x, 106)
    pega(im, placa("INVITA LA CASA", "ink", "gold"), 14, 40); return im


son(ini(90) + .9, "cerrojo", 1.1); son(cuando(90, "Ponzi manda"), "campana", .9); pasos(cuando(90, "Ponzi manda"), fin(90), .2, .6)


def s_pagatodos(t):
    b, c = cuando(91, "Y si no") - .1, cuando(91, "te devuelve") - .1; im = oficina11(t); mesa11(im, 0, 160); im2 = None
    if t < b: cara(im, PZ, 24, 46, t, None, "pillo", 1); cara(im, "vecm0", 250, 46, t, None, "normal", -1); mesa11(im, 6, 160); q = ((t - ini(91)) * 1.3) % 1; mira_(im, dolar11(1), 140 + 110 * q, 116 - 24 * math.sin(math.pi * q)); return im
    im = giro(t, "green", "pine", 4); d = lapiz(im); d.rectangle((30, 40, 184, 166), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((200, 40, 354, 166), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((30, 40, 184, 62), fill=C["green"]); d.rectangle((200, 40, 354, 62), fill=C["wine"]); texto(im, 107, 48, "45 DÍAS O MÁS", 8, "white", centro=True); texto(im, 277, 48, "MENOS DE 45", 8, "white", centro=True); texto(im, 107, 84, "150 $", 24, "green", None, True); texto(im, 107, 126, "CON BENEFICIO", 8, "slate", None, True)
    if t > c: texto(im, 277, 84, "100 $", 24, "wine", None, True); t > cuando(91, "sin beneficios") - .1 and texto(im, 277, 126, "LO TUYO Y YA", 8, "slate", None, True)
    return im


[son(ini(91) + k * .38, "moneda", .5) for k in range(4)]; son(cuando(91, "te devuelve"), "sello", .9)


def s_encargada(t):
    b, c = cuando(92, "Dice") - .1, cuando(92, "medio millón") - .1; im = oficina11(t)
    if t < b: y = 40 - int(9 * abs(math.sin(t * 7))); cara(im, MEL, 132 + int(10 * math.sin(t * 3.5)), y, t, None, "pillo", 0); s = capa(150, 90); d = lapiz(s); d.rectangle((60, 40, 100, 86), fill=C["wine"], outline=C["ink"]); mesa11(im, 4, 164); [pega(im, silba(int(t * 6) % 2), x, 40 + 10 * math.sin(t * 4 + x)) for x in (100, 262)]; return im
    cara(im, MEL, 16, 40, t, None, "pillo", 1); mesa11(im, 0, 164); N = ("150", "300", "75", "450", "150"); pega(im, hoja8("BENEFICIOS", (), 116, 130, "green"), 150, 18); n = int((t - b) / .42); [(texto(im, 208, 42 + k * 19, f"{s} $", 8, "ink", None, True), k < n and lapiz(im).line((178, 46 + k * 19, 240, 46 + k * 19), fill=C["red"], width=3)) for k, s in enumerate(N)]
    if t > c: rotulin(im, 296, 96, 164, "AHORRO", "500.000 $", "gold", 16)
    return im


son(ini(92), "brillo", .8); [son(cuando(92, "Dice") + .42 * k, "tacha", .8) for k in range(1, 6)]; son(cuando(92, "medio millón"), "moneda", 1.1)


def s_vuelven(t):
    b, c = cuando(93, "Se vuelven") - .1, cuando(93, "Con la ilusión") - .1
    if t < b: im = calle11(330); fila(im, t, 200, 178, 12, 23, -1, 2); q = (t - ini(93)); s = vec(0, "anda", int(t * 7)); pega(im, s, 176 + 44 * q, 192 - s.height); pega(im, G_(bocata11(), .5), 176 + 44 * q + 30, 146); s = vec(5, "anda", int(t * 7) + 1); pega(im, s, 130 + 40 * q, 192 - s.height); pega(im, G_(bocata11(), .5), 130 + 40 * q + 30, 146); return im
    im = giro(t, "gold", "orange", 5) if t > c else calle11(200); m = int(t * 6) % 2 if t < c else 0; cara(im, "vecm0", 60, 76, t, None, "pillo", 0, b=.5 * m); pega(im, bocata11(), 150, 118 + 2 * m) if t < c else None; pega(im, G_(pagarito(), 2), 214, 92 + 3 * math.sin(t * 2)); t > c and [destello(im, 206 + 44 * (k % 3), 84 + 56 * (k // 3), t + k * .3) for k in range(6)]; return im


pasos(ini(93), cuando(93, "Se vuelven"), .26, .6); son(cuando(93, "Se vuelven"), "papel", .7); son(cuando(93, "Con la ilusión"), "brillo", 1.0)


@lru_cache(None)
def tienda11(rot="CAMBIOS", col="blue"):
    f = capa(130, 130); d = lapiz(f); d.rectangle((2, 10, 126, 128), fill=C[col], outline=C["ink"], width=2); d.rectangle((14, 74, 62, 112), fill=C["ice"], outline=C["ink"]); d.rectangle((74, 70, 114, 128), fill=C["ink"]); return f


def s_competencia(t):
    im = calle11(20); pega(im, tienda11(), 236, 48); pega(im, letrero_fresco(min(10, int((t - ini(94)) * 3))), 226, 38); q = t - ini(94)
    for k in range(9): x = -60 - k * 44 + 74 * q; s = vec(k + 1, "anda", int(t * 8) + k); x < 296 and pega(im, s, x, 192 - s.height) or None; x < 296 and pega(im, billete(), x + 30, 146)
    return im


pasos(ini(94), fin(94), .22, .6); son(cuando(94, "Porque"), "pop", .8)


def s_mismopasillo(t):
    b = cuando(95, "Y otro") - .1
    if t < b: im = mapa_boston(t); return im
    im = _pasillo().copy(); pega(im, puerta_banco(0.0), 26, 54); pega(im, puerta_banco(0.0, "226") , 218, 54); pega(im, placa("PONZI", "ink", "gold"), 64, 36); pega(im, letrero_fresco(min(10, 3 + int((t - b) * 4))).resize((112, 68), Image.NEAREST) if False else letrero_fresco(min(10, 3 + int((t - b) * 4))), 208, 0); s = G_(pzito("pie", 0, False, True), 1.3); pega(im, s, 140, 188 - s.height); t > b + .9 and dice(im, 158, 60, ["¡OIGA!"], 20); return im


def mapa_boston(t):
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); r = random.Random(5); [d.rectangle((x + r.randrange(4), y + r.randrange(4), x + 34, y + 24), fill=C["cream"], outline=C["tan"]) for x in range(6, W, 42) for y in range(6, H, 32)]; d.polygon([(300, 0), (W, 0), (W, 130), (340, 90)], fill=C["sky"], outline=C["ink"]); [(pega(im, pin(c), x, y)) for x, y, c in ((100, 92, "red"),)]; pega(im, placa("PONZI", "white", "wine"), 80, 120); a = ini(95); L = ((196, 50), (240, 120), (160, 150)); [(pega(im, pin("blue"), x, y - 90 * (1 - min(1, rebote(t - a - .2 - k * .35, .4)))), pega(im, placa("50 %", "white", "blue"), x - 12, y + 26)) for k, (x, y) in enumerate(L) if t > a + .2 + k * .35]; return im


[son(ini(95) + .2 + k * .35, "pop", .8) for k in range(3)]; son(cuando(95, "Y otro"), "zas", .5); son(cuando(95, "Y otro") + .9, "pop", .8)


def s_cine(t):
    b, c = cuando(96, "Sale el") - .1, cuando(96, "Y el de") - .1

    def dentro(v):
        if t < b: texto(v, 100, 50, "3" if t < b - 1.2 else "2" if t < b - .6 else "1", 24, "ink", None, True); lapiz(v).ellipse((66, 24, 134, 92), outline=C["ink"], width=3)
        elif t < c: texto(v, 100, 36, "NOTICIARIO", 16, "ink", None, True); texto(v, 100, 66, "BOSTON", 16, "ink", None, True)
        else: v.alpha_composite(ponzi(0, parpadeo(t), 0, "pillo"), (28, -2)); a = 14 * math.sin(t * 8); d = lapiz(v); d.line((132, 112, 156 + a, 62), fill=C["tan"], width=14); d.ellipse((148 + a, 44, 168 + a, 66), fill=C["skin"], outline=C["ink"])
    im = cine11(t, dentro)
    if t > c - .6: q = sale(t - c + .6, .5); s = G_(ponzi(0, parpadeo(t), 0, "pillo"), 1); pega(im, s, 262, 220 - 134 * q); d = lapiz(im); k = 8 * abs(math.sin(t * 11)); t > c + .7 and [d.rounded_rectangle((322 + s2 * k - 6, 170, 322 + s2 * k + 6, 192), 4, fill=C["skin"], outline=C["ink"]) for s2 in (-1, 1)]
    return im


[son(cuando(96, "Sale el") - 1.8 + k * .6, "bip", .5) for k in range(3)]; son(cuando(96, "Sale el"), "foco", .8); son(cuando(96, "Y el de"), "brillo", .8); [son(cuando(96, "Y el de") + .8 + k * .28, "golpe", .35) for k in range(4)]
P += [(89, 0, s_quieren), (90, 0, s_bocadillos), (91, 0, s_pagatodos), (92, 0, s_encargada), (93, 0, s_vuelven), (94, 0, s_competencia), (95, 0, s_mismopasillo), (96, 0, s_cine)]


# ============ 11. EL PUBLICISTA ============
@lru_cache(None)
def _cuadroPZ(peinado=0): s = marco(retrato("ponzis", 0, False, 0, "pillo"), 104, 116, "sky"); return s


def s_publicista(t):
    b = cuando(97, "Se llamaba") - .1; im = pared("blue", "sky").copy() if False else pared("navy", "blue").copy(); pega(im, _cuadroPZ(), 226, 10); cara(im, "mcms", 40, 60, t, None, "pillo", 1); q = math.sin(t * 5); x, y = 262 + 14 * q, 30 + 4 * abs(q); pega(im, gira(peine11(), 12 * q), x, y); d = lapiz(im); d.line((132, 164, x + 6, y + 14), fill=C["sky"], width=12); d.ellipse((x - 4, y + 4, x + 14, y + 22), fill=C["skin"], outline=C["ink"]); [destello(im, 238 + 84 * (k % 2), 30 + 70 * (k // 2), t + k * .3) for k in range(4)]; t > b and pega(im, placa("MCMASTERS, PUBLICISTA", "ink", "gold"), 14, 40); return im


[son(ini(97) + k * .62, "escobilla", .1) if False else None for k in range(1)]; son(ini(97), "brillo", .7); son(cuando(97, "Se llamaba"), "pop", .6)


def s_miro(t):
    b = cuando(98, "Miró") - .1; im = pared("navy", "blue").copy(); cara(im, "mcms", 132, 36, t, None, "normal" if t < b + .3 else "susto", 0, ojos=False if t > b + .3 else None); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["brown"], outline=C["ink"]); k = cl((t - ini(98) - .6) / .3)
    if t < b: pega(im, libro("CUENTAS", "wine", 92, 60) if False else G_(libro("", "wine", 100, 50), 1), 142, 128); texto(im, 192, 146, "CUENTAS", 8, "gold", centro=True); return im
    d.polygon([(92, 178), (188, 166), (188, 112), (92, 122)], fill=C["cream"], outline=C["ink"]); d.polygon([(292, 178), (196, 166), (196, 112), (292, 122)], fill=C["white"], outline=C["ink"]); [d.line((100, y, 180, y - 6), fill=C["grey"]) for y in range(134, 176, 8)]; [d.line((204, y - 6, 284, y), fill=C["red"]) for y in range(134, 176, 8)]; u = cl((t - b - .4) / .5); t > b + .4 and pega(im, gira(peine11(), 300 * u), 270 + 20 * u, 60 + 130 * u * u); return im


son(cuando(98, "Miró"), "papel", 1.0); son(cuando(98, "Miró") + .9, "golpe", .8)


@lru_cache(None)
def PORT2(): return post11((("INSOLVENTE", 16, "wine"), ("SIN REMEDIO", 16, "ink")), 214, 156, foto8(PZ, 50, 58), "2 DE AGOSTO")


def s_insolvente(t):
    a = cuando(99, "Portada") - .1; b = cuando(99, "Firmado") - .1; im = giro(t, "red", "wine", 6); q = cl((t - a) / .7) if t > a else 0
    if not q: mira_(im, G_(calendario("AGOSTO", "2", 84), 1.7), 192, 90); return im
    s = PORT2(); mira_(im, gira(G_(s, max(.1, q)), 720 * (1 - q)) if q < 1 else s, 150, 92)
    if t > b: k = min(1, rebote(t - b, .4)); cara(im, "mcms", 268, 76 + 150 * (1 - k), t, None, "firme", -1); pega(im, placa("FIRMA:", "white", "ink"), 268, 36 - 90 * (1 - k)); pega(im, placa("SU PUBLICISTA", "white", "ink"), 268, 54 - 90 * (1 - k))
    return im


son(ini(99), "zas", .4); son(cuando(99, "Portada"), "zas", .8); son(cuando(99, "Portada") + .65, "sello", 1.1); son(cuando(99, "Firmado"), "pop", .9)


def s_tranquilo(t):
    b = cuando(100, "Ponzi, tan") - .1; im = calle11(376); [fila(im, t * 1.7 + k, 226 - k * 9, 176 + k * 9, 14, 24, -1, k * 3) for k in range(2)]; [fila(im, t * 1.7 + k, 288 + k * 9, 176 + k * 9, 7, 24, 1, k * 3 + 1, True) for k in range(2)]; [pega(im, gira(pagarito(), 14 * math.sin(t * 7 + k)), 6 + 40 * k, 82 - int(8 * abs(math.sin(t * 6 + k * 1.3)))) for k in range(10)]
    if t > b: im = tinte(im, "ink", .45); s = G_(pzito("anda", int(t * 5)), 1.5); pega(im, s, 150, 200 - s.height); pega(im, silba(int(t * 6) % 2), 238, 86)
    return im


son(ini(100), "viva", .9); son(cuando(100, "Ponzi, tan"), "brillo", .5); pasos(cuando(100, "Ponzi, tan"), fin(100), .3, .6)


def s_calambre(t):
    b = cuando(101, "De tanto") - .1; im = oficina11(t); cara(im, PZ, 30, 46, t, 101, "pillo", 1); mesa11(im, 0, 160); n = int((t - ini(101)) * 6); [pega(im, cheque8("150 $", 128, 50, "C. PONZI"), 220 + (k % 4) * 3 - 2, 128 - k * 2) for k in range(min(16, n))]; u = (t * 6) % 1; vuelan(im, G_(cheque8("150 $", 128, 50, "C. PONZI"), .5), t, ini(101), (170, 150), (290, 120), 28, .17, 20, .4, 90); d = lapiz(im); hx, hy = 168 + 10 * math.sin(t * 38), 148 + 3 * math.cos(t * 38); d.line((128, 172, hx, hy), fill=C["brown"], width=15); d.ellipse((hx - 8, hy - 8, hx + 9, hy + 9), fill=C["skin"], outline=C["ink"]); d.line((hx + 2, hy + 4, hx + 14, hy - 16), fill=C["ink"], width=3)
    for k in range(5): q = (t * 1.3 + k * .2) % 1; r = 3 + 6 * q; d.ellipse((hx + 6 * math.sin(k * 2 + t) - r, hy - 16 - 44 * q - r, hx + 6 * math.sin(k * 2 + t) + r, hy - 16 - 44 * q + r), fill=C["ice" if k % 2 else "grey"])
    return im


[son(ini(101) + k * .34, "pluma", .7) for k in range(13)]


def s_bombillita(t):
    b = cuando(102, "Ha tardado") - .1; im = calle11(376); fila(im, t, 190, 188, 9, 25, -1, 1); fila(im, t, 262, 188, 6, 25, 1, 4); s = figura("benja", "pie", 0); pega(im, s, 222, 190 - s.height); on = t > cuando(102, "pero lo ha") - .1; flecha(im, 249, 62, 249, 92, "gold", 4) if t < b else pega(im, bombilla(on), 238, 78 - int(3 * abs(math.sin(t * 5)))); t < b and pega(im, placa("BENJAMIN", "ink", "cream"), 210, 44); on and [destello(im, 230 + 38 * k, 80, t + k * .3) for k in range(2)]; return im


son(ini(102), "zas", .3); son(cuando(102, "pero lo ha"), "bip", 1.1)


def s_aldos(t):
    b = cuando(103, "¿por qué") - .1; im = giro(t, "sky", "blue", 4); cara(im, BEN, 132, 76, t, None, "normal" if t < b else "firme", -1 if t < b else 1); pega(im, placa("PONZI PAGA", "white", "wine"), 18, 30); pega(im, placa("50 %", "white", "wine", t=24), 18, 50); t > b and (pega(im, placa("MI BANCO", "white", "navy"), 268, 30), pega(im, placa("2 %", "white", "navy", t=24), 268, 50)); t > cuando(103, "en mi banco") - .1 and (pega(im, saco8("$"), 284, 96), pega(im, placa("SU DINERO", "ink", "gold"), 268, 140)); t > fin(103) - .4 and texto(im, 192, 22, "¿?", 32, "gold", centro=True); return im


son(ini(103), "pop", .6); son(cuando(103, "¿por qué"), "zas", .6); son(cuando(103, "en mi banco"), "moneda", .8); son(fin(103) - .4, "campana", .7)


def s_casinadie(t):
    b = cuando(104, "Y acababa") - .1; im = calle11(330); im = tinte(im, "ink", .5); [fila(im, t + k, 390 - k * 7, 150 + k * 10, 20, 24, -1, k * 2) for k in range(4)]; im = tinte(im, "ink", .4); im2 = im; s = G_(BEN(0, parpadeo(t), 0, "normal"), .9); pega(im2, s, 192 - s.width // 2, 84); pega(im2, bombilla(True), 180, 40 - int(3 * abs(math.sin(t * 4)))); [destello(im2, 164 + 56 * k, 44, t + k * .3) for k in range(2)]; pega(im2, placa("18 AÑOS", "ink", "gold", t=16), 14, 40) if t < b else None; return im2


son(ini(104), "brillo", .8)


def s_comida(t):
    b = cuando(105, "Han traído") - .1; im = comedor11().copy(); cara(im, PZS, 132, 44, t, None, "pillo" if t < b + .6 else "normal", 0 if t < b else 1)
    for k, (q, x) in enumerate((("emp0", 10), ("emp1", 252))):
        if k == 1 and t > b: break
        cara(im, q, x, 44, t + k, None, "normal", 1 if x < 130 else -1)
    t > b and cara(im, "adivi", 400 - 148 * sale(t - b, .5), 44, t, None, "firme", -1); d = lapiz(im); d.rectangle((0, 162, W, H), fill=C["white"], outline=C["ink"]); d.line((0, 166, W, 166), fill=C["ice"]); [(d.ellipse((x, 164, x + 44, 176), fill=C["ice"], outline=C["ink"]), d.ellipse((x + 10, 160, x + 34, 172), fill=C["brown"], outline=C["ink"])) for x in (46, 170, 294)]; t > b + .5 and pega(im, placa("ADIVINO", "gold", "ink", "gold", 16), 252, 18); return im


son(ini(105), "campana", .6); son(cuando(105, "Han traído"), "trueno", .5); son(cuando(105, "Han traído") + .5, "brillo", .7)


@lru_cache(None)
def dia11(cab, ls, col="ink"): c = capa(166, 128); d = lapiz(c); d.rectangle((1, 1, 164, 126), fill=C["cream"]); texto(c, 83, 8, cab, 8, "slate", None, True); d.line((8, 20, 156, 20), fill=C["ink"], width=2); [texto(c, 83, 32 + k * 22, s, 16, col, None, True) for k, s in enumerate(ls)]; [d.line((12, y, 152 - y * 7 % 30, y), fill=C["grey"]) for y in range(84, 120, 6)]; return contorno(c)


def s_nodeacuerdo(t):
    a, b, c = cuando(106, "Unos dicen") - .1, cuando(106, "Otros") - .1, cuando(106, "Y que Ponzi") - .1; im = giro(t, "mag", "dusk", 4)
    if t < a: cara(im, "gacet0", 30, 76, t, None, "firme", 1); cara(im, "gacet1", 234, 76, t, None, "firme", -1); int(t * 4) % 2 and texto(im, 192, 100, "¡!", 24, "gold", centro=True); return im
    entra(im, gira(dia11("UN PERIÓDICO", ("NO DIO", "TIEMPO")), 4), t, a, 10, 24, -190); t > b and entra(im, gira(dia11("OTRO PERIÓDICO", ("SÍ, Y SE", "ASUSTÓ") if t > c else ("SÍ QUE", "LEYÓ"), "wine"), -4), t, b, 200, 24, 190); return im


son(ini(106), "zas", .4); son(cuando(106, "Unos dicen"), "papel", 1.0); son(cuando(106, "Otros"), "papel", 1.0); son(cuando(106, "Y que Ponzi"), "pop", .7)


def s_mente(t):
    b = cuando(107, "A ver si") - .1; im = giro(t, "mag", "ink", 6)
    if t < b: cara(im, PZS, 30, 76, t, 107, "susto", 1); x = 254 - 4 * math.sin(t * 6); cara(im, "adivi", x, 76, t, None, "firme", -1); d = lapiz(im); [d.line((280 + k * 8, 150 - k * 10, 170 + 8 * math.sin(t * 5 + k), 88 + k * 18), fill=C["coal"], width=11) for k in range(2)]; [d.ellipse((162 + 8 * math.sin(t * 5 + k), 80 + k * 18, 180 + 8 * math.sin(t * 5 + k), 98 + k * 18), fill=C["skin"], outline=C["ink"]) for k in range(2)]; return im
    s = cabeza_abierta(); pega(im, s, 84, 36); k = math.cos(t * 7); m = moneda(18, k); mira_(im, m, 192, 70 + 3 * math.sin(t * 3)); d = lapiz(im); [(d.line((x0, 24, x1, 40 + 4 * math.sin(t * 5 + x0)), fill=C["coal"], width=14), d.ellipse((x1 - 10, 32 + 4 * math.sin(t * 5 + x0), x1 + 10, 52 + 4 * math.sin(t * 5 + x0)), fill=C["skin"], outline=C["ink"])) for x0, x1 in ((20, 110), (364, 274))]; return im


son(ini(107), "trueno", .4); son(cuando(107, "A ver si"), "zas", .6); [son(cuando(107, "A ver si") + .2 + k * .45, "moneda", .5) for k in range(4)]
P += [(97, 0, s_publicista), (98, 0, s_miro), (99, 0, s_insolvente), (100, 0, s_tranquilo), (101, 0, s_calambre), (102, 0, s_bombillita), (103, 0, s_aldos), (104, 0, s_casinadie), (105, 0, s_comida), (106, 0, s_nodeacuerdo), (107, 0, s_mente)]


# ============ 12. LA FOTO CON BIGOTE ============
@lru_cache(None)
def PORT3(big=True):
    c = post11((("MONTREAL, 1908", 8, "wine"),), 214, 168, None, "11 DE AGOSTO").copy(); d = lapiz(c); d.rectangle((40, 52, 176, 162), fill=C["cream"]); c.alpha_composite(fichado(big), (41, 54)); return c


def s_ficha(t):
    b = cuando(108, "Es de Montreal") - .1; c = cuando(108, "Es una ficha") - .1; a = cuando(108, "El periódico") - .1
    if t < a: im = giro(t, "red", "wine", 5); mira_(im, G_(calendario("AGOSTO", "11", 84), 1.7), 192, 90); return im
    im = giro(t, "slate", "coal", 4); s = PORT3(); pega(im, s, 85, 10 + 200 * (1 - sale(t - a, .4))); t > a + .4 and pega(im, dedo11(), 296 - 0, 96) if False else None
    if t > a + .35: pega(im, dedo11(), 254 - 28, 112); pega(im, dedo11().transpose(Image.FLIP_LEFT_RIGHT), 46, 112)
    if t > c: sella(im, "FICHA POLICIAL", t, c, 192, 34, "red", -5, 16)
    return im


son(ini(108), "zas", .4); son(cuando(108, "El periódico"), "papel", 1.0); son(cuando(108, "Es una ficha"), "sello", 1.1)


def s_bigote(t):
    q = sale(t - ini(109) - .15, .4) if t > ini(109) + .15 else 0; im = giro(t, "slate", "coal", 4); s = G_(fichado(True).crop((69, 6, 129, 80)), 2); pega(im, s, 40, 20); d = lapiz(im); d.rectangle((40, 20, 40 + s.width, 20 + s.height), outline=C["ink"], width=3); pega(im, G_(dedo11(), 1.2), 74 + 330 * q, 104 + 60 * q); cara(im, PZ, 240, 76, t, None, "susto" if q > .5 else "normal", -1); q > .8 and (flecha(im, 226, 90, 262, 90, "gold", 5), texto(im, 196, 60, "=", 32, "gold", centro=True)); return im


son(ini(109) + .15, "zas", .7); son(ini(109) + .6, "trueno", 1.0)


def s_chequefalso(t):
    b, c = cuando(110, "Un cheque") - .1, cuando(110, "y la cárcel") - .1
    if t < b: im = giro(t, "slate", "coal", 3); mira_(im, G_(calendario("AÑO", "1908", 92), 1.7), 192, 92); cara(im, "ponzim", -8, 74, t, None, "normal", -1); sella(im, "AHORA", t, ini(110) + .3, 296, 60, "green", -8, 24); return im
    if t < c: im = giro(t, "tan", "brown", 4); cara(im, "ponzim", 10, 76, t, None, "pillo", 1); pega(im, gira(cheque8("423 $" if False else "FALSO", 200, 84, "FIRMA: OTRO"), 3), 156, 40); return im
    im = celda().copy(); cara(im, "ponzip", 132, 58, t, None, "pena", 0); rejas(im, min(1, rebote(t - c, .4))); return im


son(ini(110) + .3, "sello", .8); son(cuando(110, "Un cheque"), "pluma", .9); son(cuando(110, "y la cárcel"), "cerrojo", 1.3)


@lru_cache(None)
def _italia():
    im = cielo_dia().copy(); pega(im, montes(8, "sky", "white", (50, 90)), -30, 10); d = lapiz(im)
    for k, (x, w, c) in enumerate(((0, 90, "peach"), (92, 74, "sand"), (250, 80, "tan"), (330, 60, "peach"))): d.rectangle((x, 60 + k * 7 % 20, x + w, 170), fill=C[c], outline=C["ink"]); d.polygon([(x - 6, 60 + k * 7 % 20), (x + w // 2, 38 + k * 7 % 20), (x + w + 6, 60 + k * 7 % 20)], fill=C["red"], outline=C["ink"]); [d.rectangle((x + 12 + j * 34, 84, x + 26 + j * 34, 106), fill=C["green"], outline=C["ink"]) for j in range(2)]
    d.line((164, 50, 252, 58), fill=C["ink"]); [d.rectangle((172 + k * 20, 52, 184 + k * 20, 70), fill=C[q], outline=C["ink"]) for k, q in enumerate(("white", "sky", "white", "red"))]; d.rectangle((0, 168, W, H), fill=C["tan"]); d.line((0, 168, W, 168), fill=C["ink"], width=2); return im


def s_carta_madre(t):
    b, c = cuando(111, "En una") - .1, cuando(111, "De ayudante") - .1
    if t < b: im = celda().copy(); cara(im, "ponzip", 20, 58, t, None, "pillo" if t > ini(111) + 2 else "normal", 1); rejas(im, 1.0); q = carta10(("QUERIDA MAMÁ:", "¡TRABAJO!"), 4 if t > ini(111) + 1.6 else 2, 170, 116); pega(im, q, 188, 30); return im
    im = _italia().copy(); cara(im, "vecina1", 0, 76, t, None, "susto", 1); cara(im, "madrep", 120, 70, t, None, "pillo", 0); cara(im, "vecina0", 258, 76, t, None, "susto", -1); pega(im, hoja8("CARTA", (("EN UNA CÁRCEL", "ink"),) + ((("AYUDANTE DEL", "wine"), ("DIRECTOR", "wine")) if t > c else ()), 122, 66, "navy"), 132, 6 + 20); return im


son(ini(111) + .3, "pluma", .9); son(ini(111) + 1.6, "pluma", .8); son(cuando(111, "En una"), "campana", .7); son(cuando(111, "De ayudante"), "brillo", .8)


def s_atlanta(t):
    b = cuando(112, "por colar") - .1; a = cuando(112, "Dos años") - .1
    if t < b: im = giro(t, "navy", "ink", 4); cara(im, "ponzip", 20, 76, t, None, "pena", 1); pega(im, placa("ATLANTA", "ink", "cream", t=16), 190, 40); t > a and sella(im, "2 AÑOS", t, a, 262, 104, "red", -7, 24); return im
    im = frontera11().copy(); q = t - b
    for k in range(6): x = 40 - k * 38 + 62 * q; s = figura("ponzis" if False else ("ponzij" if k == 0 else f"v{k - 1}"), "anda", int(t * 7) + k); pega(im, s, x, 188 - s.height)
    return im


son(cuando(112, "Dos años"), "sello", 1.0); pasos(cuando(112, "por colar"), fin(112), .24, .5)


def s_conocido(t):
    im = Image.new("RGBA", (W, H), C["ink"]); b = cuando(113, "Y cuenta") - .1; pega(im, silueta(retrato("pre2"), "coal", "slate"), 132, 76) if t < b else cara(im, "pre2", 132, 76, t, None, "pena", 0); im = luz(im, 192, 120, 84, "ink", 50) if t > b else im; return im


son(ini(113), "apaga", .8)


def s_enfermera(t):
    b = cuando(114, "Allí") - .1
    if t < b: im = minas11().copy(); q = (t - ini(114)); s = figura("ponzij", "anda", int(t * 5)); pega(im, s, 30 + 26 * q, 188 - s.height); return im
    im = hospital11(True).copy(); catre11(im, 118, 146); d = lapiz(im); [d.polygon([(x, 12), (x + 20, 12), (x + 22, 172 + k % 2 * 3), (x - 2, 172 + (k + 1) % 2 * 3)], fill=C["ice" if k % 2 else "white"]) for k, x in enumerate(range(110, 240, 19))]; d.line((104, 12, 384, 12), fill=C["grey"], width=3); s = G_(figura("ponzis" if False else "ponzij", "pie", 0, False, sombrero=False), 1.3); pega(im, s, 26, 186 - s.height); return im


def s_seofrecio(t):
    a, b, c = cuando(115, "Y se ofreció") - .1, cuando(115, "Le quitaron") - .1, cuando(115, "A las dos") - .1; im = hospital11(True).copy()
    if t < a: d = lapiz(im); cara(im, "medico8", 60, 60, t, None, "pena", 1); return im
    if t < b: cara(im, "medico8", 4, 60, t, None, "normal", 1); cara(im, "ponzib", 124, 60, t, None, "normal", 0); return im
    catre11(im, 90, 142); d = lapiz(im); d.rectangle((44, 130, 78, 178), fill=C["choco"], outline=C["ink"]); sh = 1 if t < c else 0
    if sh: d.rounded_rectangle((128, 126, 206, 146), 8, fill=C["sky"], outline=C["ink"]); d.ellipse((98, 124, 122, 146), fill=C["ink"]); pega(im, _gorrita(), 44, 116); d.rectangle((90, 146, 210, 156), fill=C["white"], outline=C["ink"])
    else: q = cl((t - c) / 1.2); s = G_(figura("ponzij", "anda" if q < 1 else "pie", int(t * 6), False), 1.35); pega(im, s, -60 + 60 * q, 188 - s.height); pega(im, calendario("DÍAS", str(int(14 * q)), 74), 200, 24) if False else None
    t > c and pega(im, placa("DOS SEMANAS DESPUÉS", "white", "slate"), 128, 40); return im


@lru_cache(None)
def _gorrita(): c = capa(40, 18); d = lapiz(c); d.polygon([(4, 14), (8, 4), (24, 2), (36, 14)], fill=C["tan"], outline=C["ink"]); d.line((2, 15, 38, 15), fill=C["brown"], width=3); return c


def s_espalda(t):
    im = hospital11(True).copy(); catre11(im, 90, 142); s = G_(espalda9("white", "grey", "ink"), .74); pega(im, s, 118, 146 - s.height + 8); d = lapiz(im); d.rectangle((90, 144, 210, 156), fill=C["white"], outline=C["ink"]); d.rectangle((44, 130, 78, 178), fill=C["choco"], outline=C["ink"]); pega(im, _gorrita(), 41, 114); return im


def s_rabia(t):
    b = cuando(117, "Qué rabia") - .1
    if t < b: im = giro(t, "gold", "tan", 3); im2 = hospital11(True); im.paste(im2.crop((0, 0, 192, H)).convert("RGB"), (0, 0)); a = ponzi(0, parpadeo(t), 0, "normal"); b_ = retrato("ponzij", 0, parpadeo(t), 0, "normal"); c = capa(120, 140); c.alpha_composite(b_.crop((0, 0, 60, 140)), (0, 0)); c.alpha_composite(a.crop((60, 0, 120, 140)), (60, 0)); pega(im, c, 132, 76); lapiz(im).line((192, 0, 192, H), fill=C["ink"], width=2); return im
    im = giro(t, "slate", "coal", 3); presentador(im, 132, 72, t, 117, "normal", 0); return im


P += [(108, 0, s_ficha), (109, 0, s_bigote), (110, 0, s_chequefalso), (111, 0, s_carta_madre), (112, 0, s_atlanta), (113, 0, s_conocido), (114, 0, s_enfermera), (115, 0, s_seofrecio), (116, 0, s_espalda), (117, 0, s_rabia)]


# ============ 13. MEDIA HORA ============
def s_cierran(t):
    b = cuando(118, "Y al día") - .1; im = banco11().copy(); k = cl((t - ini(118) - .3) / 1.1)
    if t < b:
        cara(im, "hanov", 132, 42, t, None, "susto", -1 if int(t * 3) % 2 else 1); d = lapiz(im); d.rectangle((0, 158, W, H), fill=C["wine"], outline=C["ink"]); persiana11(im, k)
        if k >= 1: ojos = retrato("hanov" if False else "hanov", 0, parpadeo(t), -1 if int(t * 2) % 2 else 1, "susto").crop((26, 48, 96, 72)); ojos = G_(ojos, 1.4); d = lapiz(im); d.rectangle((140, 88, 246, 126), fill=C["ink"], outline=C["slate"], width=3); pega(im, ojos, 144, 91); pega(im, gira(placa("CERRADO", "white", "red", t=16), -5), 134, 26)
        return im
    im = giro(t, "slate", "coal", 4); s = G_(pzito("anda" if t < b + 1.2 else "pie", int(t * 6), False, False, True), 1.6); pega(im, s, 10 + 100 * cl((t - b) / 1.2), 190 - s.height); s = G_(figura("poli11", "pie", 0, True), 1.6); pega(im, s, 226, 190 - s.height); t > b + 1.1 and dice(im, 140, 26, ["BUENAS."], 20); return im


son(ini(118) + .3, "cajon", .9); son(ini(118) + 1.35, "golpe", 1.1); pasos(cuando(118, "Y al día"), cuando(118, "Y al día") + 1.2, .22, .7); son(cuando(118, "Y al día") + 1.1, "pop", .7)


def s_fichero(t):
    b = cuando(119, "No hay") - .1; im = banco11().copy(); im = tinte(im, "ink", .35); cara(im, CON(0), -2, 40, t, None, "normal", 1); cara(im, CON(1), 266, 40, t, None, "normal", -1); q = cl((t - b) / .3); s = G_(fichero11(0 if t > b else 5), 1.3); s = gira(s, 180 * q) if q else s; mira_(im, s, 192, 70 - 4 * math.sin(math.pi * q)); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 156, W, 163), fill=C["tan"], outline=C["ink"])
    if t > b + .4: u = t - b - .4; pega(im, G_(polilla(int(t * 9) % 2), 1.5), 172 + 26 * math.sin(u * 2.4), min(118, 96 + 40 * u) - 10 * abs(math.sin(u * 3)))
    return im


[son(ini(119) + .3 + k * .22, "papel", .5) for k in range(6)]; son(cuando(119, "No hay"), "cajon", .9); son(cuando(119, "No hay") + .5, "pop", .5)


def s_sesentayuno(t):
    b, c = cuando(120, "aparecieron") - .1, cuando(120, "Sesenta") - .1; im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.line((0, y, W, y + 3), fill=C["choco"]) for y in range(8, H, 14)]; k = sale(t - ini(120) - .2, .5); mira_(im, G_(cajon11(t > b), 1.35), 192, 88 - 120 * (1 - k)); t > c and pega(im, placa("61 $", "ink", "gold", t=24), 262, 30); t > c and [destello(im, 160 + 34 * j, 60 + 20 * (j % 2), t + j * .3) for j in range(3)]; return im


son(ini(120) + .2, "cajon", 1.0); son(cuando(120, "aparecieron"), "papel", .7); son(cuando(120, "Sesenta"), "moneda", .7)


def s_barras13(t):
    b = cuando(121, "Y había") - .1; im = giro(t, "navy", "ink", 3); d = lapiz(im); y0 = 164; d.rectangle((30, y0, 354, y0 + 4), fill=C["white"])
    for x, v, col, lu, s, n, t0 in ((70, 9.5, "green", "mint", "ENTRÓ", "9.500.000 $", ini(121) + .8), (232, 14, "wine", "red", "PROMETIÓ", "14.000.000 $", b)):
        if t > t0: h = 7.4 * v * sale(t - t0, .6); d.rectangle((x, y0 - h, x + 82, y0), fill=C[col], outline=C["ink"]); h > 5 and d.rectangle((x + 4, y0 - h + 4, x + 14, y0), fill=C[lu]); pega(im, placa(n, "ink", "cream"), x + 41 - placa(n, "ink", "cream").width // 2, y0 - h - 22); texto(im, x + 48, y0 - 16, s, 8, "white", centro=True, sombra="ink")
        d = lapiz(im)
    return im


son(ini(121) + .8, "moneda", 1.0); son(cuando(121, "Y había"), "trueno", .6)


def s_noencaja(t):
    b, c = cuando(122, "Tenía pasaporte") - .1, cuando(122, "Tenía millones") - .1; im = giro(t, "blue", "navy", 4); presentador(im, 26, 76, t, 122, "normal" if t < b else "pillo", 1); t < b and texto(im, 270, 60, "?", 64, "gold", centro=True, sombra="ink"); t > b and entra(im, G_(pasaporte11(), 1.4), t, b, 174, 40, 0, -170); t > c and [entra(im, saco8("$"), t, c + .12 * k, 276 + (k % 2) * 44 - (k // 2) * 0, 96 - (k // 2) * 44, 0, -190) for k in range(4)]; return im


son(ini(122), "zas", .5); son(cuando(122, "Tenía pasaporte"), "papel", .9); [son(cuando(122, "Tenía millones") + .12 * k, "moneda", .7) for k in range(4)]


@lru_cache(None)
def _reloj11(): return reloj(46, 6)


def reloj_r(im, x, y, r, m):
    """Reloj con el minutero en m y la hora a juego."""
    d = lapiz(im); d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=C["gold"], outline=C["ink"], width=2); d.ellipse((x - r, y - r, x + r, y + r), fill=C["cream"], outline=C["ink"]); [d.line((x + (r - 7) * math.cos(a), y + (r - 7) * math.sin(a), x + (r - 3) * math.cos(a), y + (r - 3) * math.sin(a)), fill=C["ink"], width=3) for a in (k * math.pi / 6 for k in range(12))]; a = math.radians(6 * m - 90); d.pieslice((x - r + 10, y - r + 10, x + r - 10, y + r - 10), -90, -90 + 6 * m, fill=C["peach"]) if m > 1 else None; d.line((x, y, x + (r - 12) * math.cos(a), y + (r - 12) * math.sin(a)), fill=C["ink"], width=4); a = math.radians(300 + .5 * m - 90); d.line((x, y, x + r * .5 * math.cos(a), y + r * .5 * math.sin(a)), fill=C["wine"], width=5); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["ink"])


def s_mediahora(t):
    b, c = cuando(123, "podía") - .1, cuando(123, "y coger") - .1
    if t < b: im = sala8().copy(); cara(im, "abog11", 132, 48, t, 123, "normal", -1); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 166, W, 173), fill=C["tan"], outline=C["ink"]); pega(im, placa("SU ABOGADO", "ink", "gold"), 14, 40); return im
    if t < c: im = giro(t, "green", "pine", 4); q = cl((t - b) / (c - b - .2)); reloj_r(im, 92, 90, 56, 30 * q); n = int(9 * q); [pega(im, saco8("$"), 196 + (k % 4) * 44, 118 - (k // 4) * 46) for k in range(n)]; pega(im, placa("MEDIA HORA", "ink", "cream", t=16) if q > .9 else placa("...", "ink", "cream"), 196, 12); return im
    im = muelle11(t); s = G_(pzito("anda", int(t * 7), False, False), 1.3); pega(im, s, 10 + 40 * (t - c), 192 - s.height); pega(im, maletin(), 50 + 40 * (t - c), 142); return im


son(cuando(123, "podía"), "zas", .5); [son(cuando(123, "podía") + k * .25, "tic", .8) for k in range(9)]; son(cuando(123, "y coger"), "sirena", .3); son(cuando(123, "y coger") + .3, "ola", .8)


def s_porque(t):
    im = muelle11(t); s = G_(pzito("pie", 0, False, False), 1.5); pega(im, silla10(False) if False else s, 60, 196 - s.height); k = int(t * 3) % 5; dice(im, 14, 26, [f"{(14, 23, 31, 12, 25)[k]} Y ME LLEVO {(1, 2, 3, 1, 2)[k]}"], 70); return im


son(ini(124), "sirena", .5); son(ini(124) + .4, "ola", .8)


def s_creia(t):
    b = cuando(125, "Creía") - .1; im = pizarra().copy(); cara(im, PZS, 14, 72, t, None, "normal" if int(t * .8) % 2 else "pillo", 1); L = ("90 + 90 = 180", "150 + 150 = 300", "300 - 180 = 120", "OTRA VEZ...") ; n = 1 + int((t - ini(125)) / 1.05)
    for k in range(min(n, 4)): y = 26 + k * 24; texto(im, 256, y, L[k], 16 if k < 3 else 8, "white" if k < 3 else "gold", centro=True); d = lapiz(im); k < n - 1 and k < 3 and d.line((156, y + 8, 356, y + 6), fill=C["red"], width=3)
    t > b and texto(im, 256, 128, "= ¿?", 32, "gold", centro=True); return im


[son(ini(125) + k * 1.05, "pluma", .8) for k in range(4)]; son(cuando(125, "Creía"), "pop", .7)


@lru_cache(None)
def globito(): c = capa(40, 96); d = lapiz(c); d.line((20, 44, 16, 94), fill=C["white"]); d.ellipse((3, 2, 37, 42), fill=C["red"], outline=C["ink"]); d.ellipse((10, 8, 17, 16), fill=C["cream"]); d.polygon([(17, 42), (23, 42), (20, 47)], fill=C["red"]); return c


@lru_cache(None)
def as11(): c = capa(44, 60); d = lapiz(c); d.rounded_rectangle((1, 1, 41, 57), 4, fill=C["white"], outline=C["ink"]); texto(c, 6, 5, "A", 8, "ink", None); d = lapiz(c); d.polygon([(21, 16), (33, 32), (9, 32)], fill=C["ink"]); [d.ellipse((x, 26, x + 13, 39), fill=C["ink"]) for x in (8, 21)]; d.polygon([(21, 34), (26, 46), (16, 46)], fill=C["ink"]); return c


def s_fiscal13(t):
    b = cuando(126, "«Es una") - .1; n1, n2 = cuando(126, "de niño") - .1, cuando(126, "y de") - .1
    if t < b: im = sala8().copy(); cara(im, "fisc11", 132, 48, t, 126, "firme", 1); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 166, W, 173), fill=C["tan"], outline=C["ink"]); pega(im, placa("EL FISCAL", "ink", "cream"), 14, 40); return im
    im = giro(t, "dusk", "ink", 4); cara(im, PZ, 132, 76, t, None, "pillo" if t > n2 else "normal", 1 if t > n2 else -1); t > n1 and (pega(im, globito(), 92 + 3 * math.sin(t * 2), 60 - 6 * math.sin(t * 1.6)), pega(im, placa("NIÑO", "ink", "sky", t=16), 14, 40)); t > n2 and (pega(im, gira(as11(), -10), 256, 100), pega(im, placa("TRAMPOSO", "white", "wine", t=16), 236, 40)); return im


son(cuando(126, "«Es una"), "zas", .5); son(cuando(126, "de niño"), "pop", .8); son(cuando(126, "y de"), "zas", .7)


def s_nota(t):
    b, c = cuando(127, "Antes") - .1, cuando(127, "En latín") - .1
    if t < b: im = sala8().copy(); cara(im, PZS, 132, 60, t, None, "normal", 0); d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 174, W, 181), fill=C["tan"], outline=C["ink"]); sella(im, "5 AÑOS", t, ini(127) + .1, 300, 92, "red", -7, 24); return im
    im = sala8().copy(); cara(im, PZS, 6, 60, t, None, "pillo", 1); cara(im, "gacet0", 150, 60, t, None, "normal", -1 if t < c else 0); cara(im, "gacet1", 262, 60, t, None, "normal", -1); q = sale(t - b, .9); pega(im, gira(hoja8("", ("...",), 44, 34), 8 * math.sin(t * 5)), 100 + 82 * q, 150 - 30 * math.sin(math.pi * q))
    t > c and entra(im, libro("LATÍN", "navy", 62, 82), t, c, 292, 112, 0, 120); return im


son(ini(127) + .1, "maza", 1.1); son(cuando(127, "Antes"), "papel", .8); son(cuando(127, "En latín"), "golpe", .6)


def s_gloria(t):
    im = Image.new("RGBA", (W, H), C["ink"]); im = luz(giro(t, "navy", "ink", 2), 192, 96, 110, "ink", 50); c = _notita(); mira_(im, c, 192, 94 + 2 * math.sin(t * 1.5)); return im


@lru_cache(None)
def _notita(): c = capa(190, 112); d = lapiz(c); d.rectangle((1, 1, 188, 110), fill=C["cream"]); [d.line((8, y, 181, y), fill=C["ice"]) for y in range(18, 108, 14)]; texto(c, 95, 26, "SIC TRANSIT", 16, "navy", None, True); texto(c, 95, 50, "GLORIA MUNDI", 16 if False else 8, "navy", None, True) if False else texto(c, 95, 50, "GLORIA", 16, "navy", None, True); texto(c, 95, 74, "MUNDI", 16, "navy", None, True); return gira(contorno(c), 3)


son(ini(128), "campana", .7)
P += [(118, 0, s_cierran), (119, 0, s_fichero), (120, 0, s_sesentayuno), (121, 0, s_barras13), (122, 0, s_noencaja), (123, 0, s_mediahora), (124, 0, s_porque), (125, 0, s_creia), (126, 0, s_fiscal13), (127, 0, s_nota), (128, 0, s_gloria)]


# ============ 14. LOS RÁPIDOS ============
def s_centavos(t):
    b = cuando(129, "treinta y siete") - .1; im = giro(t, "slate", "ink", 3); s = dolar11(4); w = s.width; q = cl((t - ini(129) - .8) / max(.1, b - ini(129) - .8)); n = 10; quedan = 10 - int(6.3 * q + .001) if t < b else 4; x0 = 192 - w // 2
    for k in range(n):
        p = s.crop((k * w // n, 0, (k + 1) * w // n, s.height))
        if k < quedan and not (k == 3 and t > b): pega(im, p, x0 + k * w // n, 20)
        elif k == 3: pega(im, p.crop((0, 0, p.width * 7 // 10, p.height)), x0 + k * w // n, 20)
        else: tk = ini(129) + .8 + (9 - k + 1) / 6.3 * (b - ini(129) - .8); u = max(0, t - tk); u < 1.4 and pega(im, gira(p, 120 * u), x0 + k * w // n + 30 * u, 20 + 260 * u * u)
    t > b and pega(im, placa("37 CENTAVOS", "ink", "gold", t=16), 192, 100); return im


son(ini(129), "papel", .7); [son(ini(129) + .8 + k * (cuando(129, "treinta y siete") - ini(129) - .9) / 6, "zas", .4) for k in range(6)]; son(cuando(129, "treinta y siete"), "moneda", 1.0)


def s_rose(t):
    b, c = cuando(130, "Había metido") - .1, cuando(130, "Y los de") - .1; im = salita11().copy(); f = lambda t0: cl((t - t0) / 1.5)
    q3 = f(c); q3 < 1 and pega(im, cuadrito11(), 30 - 130 * q3, 30 + 60 * min(1, q3 * 4)); q3 and q3 < 1 and pega(im, G_(figura("v1", "anda", int(t * 8), True), 1.4), 40 - 130 * q3, 90)
    q2 = f(b); x = 300 + 130 * q2; q2 < 1 and pega(im, lampara11(), x, 86 - 8 * (q2 > 0)); q2 and q2 < 1 and pega(im, G_(figura("v0", "anda", int(t * 8)), 1.4), x + 10, 90)
    q1 = f(ini(130) + .7); x = 26 - 130 * q1; q1 < 1 and pega(im, G_(mudanza11(), 1.1), x, 116 - 10 * (q1 > 0)); q1 and q1 < 1 and (pega(im, G_(figura("v2", "anda", int(t * 8), True), 1.4), x + 50, 92))
    cara(im, ROS, 132, 76, t, None, "pena", 0); return im


pasos(ini(130) + .7, ini(130) + 2.2, .24, .5); pasos(cuando(130, "Había metido"), cuando(130, "Había metido") + 1.4, .24, .5); pasos(cuando(130, "Y los de"), cuando(130, "Y los de") + 1.4, .24, .5)


def s_rose2(t):
    im = tinte(salita11().copy(), "ink", .35); cara(im, ROS, 132, 70, t, 131, "pena", 0); d = lapiz(im); q = (t * .55) % 1; x, y = 170, 128 + 40 * q; q < .95 and (d.polygon([(x, y - 4), (x - 3, y + 3), (x + 3, y + 3)], fill=C["ice"]), d.ellipse((x - 3, y, x + 3, y + 6), fill=C["ice"])); return luz(im, 192, 130, 110, "ink", 50)


def s_corrieron(t):
    b, h = cuando(132, "Benjamin") - .1, cuando(132, "Horan") - .1; c = cuando(132, "Los que") - .1
    if t < c: im = calle11(200 - 90 * cl((t - ini(132)) / 2)); [pega(im, s, (330 + k * 62 - 120 * (t - ini(132))) % 520 - 70, 194 - s.height) or pega(im, billete(), (330 + k * 62 - 120 * (t - ini(132))) % 520 - 70 + 10, 140) for k, s in ((k, vec(k, "anda", int(t * 11) + k, True)) for k in range(7))]; return im
    im = calle11(376); fila(im, t, 190, 188, 9, 25, -1, 1); pega(im, G_(fajo(3), 1), 196, 126 - int(5 * abs(math.sin(t * 6)))) if t < b else None
    if t > b: im = giro(t, "green", "pine", 4); cara(im, BEN, 40, 76, t, None, "susto" if t > h else "normal", 0); pega(im, placa("BENJAMIN", "ink", "cream"), 60, 40); pega(im, fajo(3), 140, 150)
    if t > h: cara(im, "horan", 224, 76, t, None, "susto", 0); pega(im, placa("HORAN", "ink", "cream"), 262, 40); pega(im, fajo(4), 326, 146)
    return im


pasos(ini(132), cuando(132, "Los que"), .13, .5); son(cuando(132, "Benjamin"), "foco", .7); son(cuando(132, "Horan"), "foco", .7)


def s_mecanico(t):
    im = calle11(300); pega(im, studebaker(), 170, 112); pega(im, placa("1.000 $", "ink", "gold", t=16), 206, 40) if t > cuando(133, "mil dólares") - .1 else None; q = 10 * math.sin(t * 7); s = G_(figura("meca11", "senala", 0), 1.4); pega(im, s, 108, 192 - s.height); d = lapiz(im); d.ellipse((176 + q, 138, 192 + q, 150), fill=C["white"], outline=C["ink"]); [destello(im, 210 + 50 * k, 124 + 12 * (k % 2), t + k * .35) for k in range(3)]; return im


[son(ini(133) + .2 + k * .45, "brillo", .3) for k in range(7)]; son(cuando(133, "mil dólares"), "moneda", .8)


@lru_cache(None)
def _sobre_sup():
    c = capa(110, 74); d = lapiz(c); d.rectangle((1, 1, 108, 72), fill=C["cream"], outline=C["ink"]); [d.line(q, fill=C["tan"], width=2) for q in ((2, 2, 55, 36), (108, 2, 55, 36))]; d.ellipse((44, 24, 66, 46), fill=C["red"], outline=C["wine"]); texto(c, 55, 56, "TRIBUNAL", 8, "ink", None, True); return c


def s_supremo14(t):
    a, b, c = cuando(134, "Llegaron") - .1, cuando(134, "Y en 1924") - .1, cuando(134, "perdieron") - .1
    if t < a: im = calle11(300); pega(im, studebaker(), 170, 112); s = G_(figura("meca11", "pie", 0), 1.4); pega(im, s, 108, 192 - s.height); k = sale(t - ini(134), .3); pega(im, gira(_sobre_sup(), 6), 120, 40 - 100 * (1 - k)); return im
    im = supremo11().copy(); [cara(im, q, 44 + 88 * k, 16, t + k, None, "firme" if t > c else "normal", 0) for k, q in enumerate(JZ)]; estrado11(im); t > b and t < c and pega(im, placa("1924", "ink", "gold", t=24), 150, 142)
    if t > c: ang = -50 * (1 - min(1, (t - c) / .12)); pega(im, maza(ang), 270, 84); sella(im, "PIERDEN", t, c, 192, 158, "red", -4, 24)
    return im


son(ini(134), "papel", 1.0); son(cuando(134, "Llegaron"), "telon", .7); son(cuando(134, "perdieron"), "maza", 1.4)


def s_devolver(t):
    b, c = cuando(135, "Era el de otro") - .1, cuando(135, "Así que") - .1; im = giro(t, "wine", "ink", 3); cara(im, BEN, 262, 76, t, None, "normal" if t < c else "pena", -1); cara(im, PZ, 132, 76, t, None, "pillo", 1 if t < c else -1); t > b and cara(im, "vecm1", 4, 76, t, None, "pena", 1)
    pega(im, placa("RÁPIDO", "ink", "cream"), 292, 30); t > b and pega(im, placa("EL QUE LLEGÓ TARDE", "ink", "cream"), 6, 30); d = lapiz(im)
    if t > b: q = ((t - b) / 1.5) % 1; q = q if t < c else 1 - q; pega(im, dolar11(1), 26 + 270 * q, 70 - 34 * math.sin(math.pi * q)); flecha(im, *((120, 58, 280, 58) if t < c else (280, 58, 120, 58)), "gold", 4)
    else: pega(im, gira(dolar11(1), 6 * math.sin(t * 4)), 290, 60)
    return im


son(cuando(135, "Era el de otro"), "zas", .6); son(cuando(135, "Así que"), "zas", .8); son(cuando(135, "a devolverlo"), "moneda", .9)


def s_alacola(t):
    b = ini(136) + 1.25
    if t < b: im = supremo11().copy(); [cara(im, q, 44 + 88 * k, 16, t + k, None, "firme", 1) for k, q in enumerate(JZ)]; estrado11(im); ang = -50 * (1 - cl((t - ini(136) - .1) / .12)); pega(im, maza(ang), 270, 84); t > ini(136) + .3 and (pega(im, placa("AL FINAL", "ink", "gold", t=16), 74, 146), flecha(im, 214, 157, 214 + 60 * sale(t - ini(136) - .3, .3), 157, "gold", 6)); return im
    im = calle11(330); fila(im, t, 214, 190, 9, 25, -1, 1); s = figura("horan", "pie", 0, True); s2 = figura("benja", "pie", 0, True); q = sale(t - b, .5); [pega(im, vec(k + 2, "pie", 0, True), 60 + k * 0 - 200, 0) for k in range(0)]; im = calle11(330); [pega(im, vec(k, "pie", 0, True), -10 + 28 * k, 190 - 78 - int(1.5 * abs(math.sin(t * 3 + k)))) for k in range(8)]; pega(im, s, 222 + 180 * (1 - q), 116); q = sale(t - b - .35, .5) if t > b + .35 else 0; pega(im, s2, 252 + 160 * (1 - q), 116); t > b + .8 and (flecha(im, 277, 70, 277, 108, "gold", 5), pega(im, placa("EL ÚLTIMO", "ink", "gold"), 240, 50)); return im


son(ini(136) + .2, "maza", 1.0); pasos(ini(136) + 1.25, ini(136) + 2.2, .18, .7)


def s_listos(t):
    b = cuando(137, "Y también") - .1; im = giro(t, "gold" if t < b else "slate", "orange" if t < b else "coal", 4); [cara(im, q, x, 76, t + k, None, "pillo" if t < b else "pena", 0) for k, (q, x) in enumerate(((BEN, 8), ("horan", 132), ("meca11", 256)))]; t < b and pega(im, placa("MÁS LISTOS QUE PONZI", "ink", "cream"), 106, 30)
    if t > b: [pega(im, gira(fajo(3), 8 * math.sin(t * 5 + k)), 48 + 124 * k, 150 - 190 * cl((t - b - .2 - .15 * k) / .7)) for k in range(3)]; pega(im, placa("A PAGAR", "white", "wine", t=16), 134, 26)
    return im


son(ini(137), "brillo", .8); son(cuando(137, "Y también"), "caida", .6); [son(cuando(137, "Y también") + .2 + .15 * k, "zas", .5) for k in range(3)]
P += [(129, 0, s_centavos), (130, 0, s_rose), (131, 0, s_rose2), (132, 0, s_corrieron), (133, 0, s_mecanico), (134, 0, s_supremo14), (135, 0, s_devolver), (136, 0, s_alacola), (137, 0, s_listos)]


# ============ 15. ¿SABE USTED QUIÉN SOY? ============
def s_florida15(t):
    a, b, c = cuando(138, "Lo vuelven") - .1, cuando(138, "Y mientras") - .1, cuando(138, "a vender") - .1
    if t < a: im = giro(t, "slate", "coal", 3); d = lapiz(im); d.rectangle((40, 20, 140, 186), fill=C["ink"], outline=C["grey"], width=4); [d.line((x, 22, x, 184), fill=C["slate"], width=4) for x in range(56, 140, 18)] if t < ini(138) + .7 else None; s = G_(pzito("anda", int(t * 6), False, False), 1.5); q = cl((t - ini(138) - .8) / 1.4); pega(im, s, 46 + 130 * q, 186 - s.height); pega(im, placa("3 AÑOS Y MEDIO", "ink", "cream"), 200, 40); return im
    if t < b: im = sala8().copy(); cara(im, PZS, 132, 60, t, None, "susto", 0); d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 174, W, 181), fill=C["tan"], outline=C["ink"]); sella(im, "OTRA VEZ", t, a, 296, 96, "red", -7, 16); return im
    im = _florida().copy(); q = cl((t - b) / 1.3); s = G_(pzito("anda" if q < 1 else "pie", int(t * 7), False, False), 1.4); pega(im, s, -60 + 150 * q, 194 - s.height); t > c and pega(im, venta11(), 186, 96 - 130 * (1 - min(1, rebote(t - c, .4)))); return im


son(ini(138) + .7, "cerrojo", 1.0); son(cuando(138, "Lo vuelven"), "maza", 1.2); pasos(cuando(138, "Y mientras"), cuando(138, "Y mientras") + 1.3, .2, .5); son(cuando(138, "a vender"), "golpe", .8)


def s_pantano(t):
    im = _florida().copy(); q = cl((t - ini(139)) / 2.0); y = 96 + 62 * q; s = venta11(); pega(im, s.crop((0, 0, 110, max(1, int(168 - y)))), 186, y); d = lapiz(im); [d.ellipse((240 - 18 - 14 * k, 164 - 3 - 3 * k, 240 + 18 + 14 * k, 170 + 3 * k), outline=C["mint"]) for k in range(2)]; s = G_(pzito("pie", 0, False, False), 1.4); pega(im, s, 90, 194 - s.height + int(6 * q)); x = 400 - 128 * sale(t - ini(139) - .3, .7) if t > ini(139) + .3 else 400; pega(im, cocodrilo(int(t * 5) % 2, True), x, 154); t > ini(139) + .9 and dice(im, 244, 104 - 0, ["¿CUÁNTO PIDE?"], 60); return im


son(ini(139), "burbujas", 1.0); son(ini(139) + .5, "chapuzon", .5); son(ini(139) + .9, "pop", .9)


def s_camarero(t):
    b, c, e, f = (cuando(140, s) - .1 for s in ("De camarero", "Con la cabeza", "y un bigote", "Nadie"))
    if t < b: im = alta_mar(t, "dia" if False else "noche"); s = barco(230); pega(im, s, 30 + 22 * (t - ini(140)), 74 + 2 * math.sin(t * 2)); pega(im, placa("1926", "ink", "gold", t=16), 14, 14); return im
    if t < f:
        im = giro(t, "sky", "blue", 4); q = "ponziw" if t < c else "ponzic0" if t < e else "ponzic"; cara(im, q, 132, 76, t, None, "normal", 0); pega(im, G_(bandeja11(3), .8), 236, 60) if t > b else None; d = lapiz(im); (d.line((232, 190, 268, 94), fill=C["ink"], width=17), d.line((232, 190, 268, 95), fill=C["white"], width=13), d.ellipse((259, 84, 279, 102), fill=C["skin"], outline=C["ink"])) if t > b else None; t > c and t < c + .5 and [destello(im, 160 + 30 * k, 70 + 12 * (k % 2), t + k * .2) for k in range(3)]; return im
    im = pared("navy", "blue").copy(); [ojo_buey(im, x, 48, 24, t, "dia") for x in (60, 192, 324)]; cara(im, "gacet2", 10, 50, t, None, "normal", 0); cara(im, "vecina0", 254, 50, t, None, "normal", 0); s = "ponzic"; cara(im, s, 132, 40, t, None, "normal", 1 if int(t * 1.5) % 2 else -1); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["white"], outline=C["ink"]); [(d.ellipse((x, 164, x + 54, 180), fill=C["ice"], outline=C["ink"]), d.ellipse((x + 6, 166, x + 48, 176), fill=C["orange"])) for x in (44, 288)]; pega(im, taza7(), 176, 140) if False else None; return im


son(ini(140), "ola", 1.0); son(cuando(140, "De camarero"), "pop", .7); son(cuando(140, "Con la cabeza"), "corte" if False else "zas", .7); son(cuando(140, "y un bigote"), "pop", .9)


def s_salvado(t):
    im = alta_mar(t, "dia"); cara(im, "ponzic", 132, 76, t, None, "pillo", 0, ojos=True if int(t * 1.2) % 3 else None); d = lapiz(im); d.rectangle((0, 184, W, 190), fill=C["white"], outline=C["ink"]); [d.rectangle((x, 190, x + 5, H), fill=C["white"], outline=C["ink"]) for x in range(8, W, 30)]; return im


son(ini(141), "gaviota", .8); son(ini(141) + .1, "ola", .7)


def s_nosoporta(t):
    im = alta_mar(t, "dia"); im = tinte(im, "ink", .25); x = 132 + (int(t * 16) % 2) * 2 - 1; cara(im, "ponzic", x, 76, t, None, "susto", -1 if int(t * 5) % 2 else 1); d = lapiz(im); d.rectangle((0, 184, W, 190), fill=C["white"], outline=C["ink"]); [d.rectangle((q, 190, q + 5, H), fill=C["white"], outline=C["ink"]) for q in range(8, W, 30)]; sudor(im, 236, 98, t); return im


[son(ini(142) + k * .18, "tic", .7) for k in range(9)]


def s_quien(t):
    b = cuando(143, "«¿Usted") - .1; im = radio11(t); q = sale(t - ini(143), 1.0); k = sale(t - b, .4) if t > b else 0; cara(im, RADC, 250, 40, t, None, "normal", -1 if t > ini(143) + 1 else 1); s = retrato("ponzic", q5(boca(143, t)) if t > b else 0, parpadeo(t), 1, "pillo" if t > b else "normal"); s = s.resize((int(120 * (1 + .16 * k)), int(140 * (1 + .1 * k))), Image.NEAREST); pega(im, s, -120 + 150 * q - 8 * k, 180 - s.height); d = lapiz(im); d.rectangle((0, 166, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 162, W, 169), fill=C["tan"], outline=C["ink"]); return im


[son(ini(143) + k * .22, "bip", .35) for k in range(7)]; son(cuando(143, "«¿Usted"), "trueno", .7)


@lru_cache(None)
def _golfo():
    """El golfo de México, de Florida a Houston, para el barco y el chivatazo."""
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); r = random.Random(8); [d.line((x, y, x + 10, y), fill=C["sky"]) for x, y in ((r.randrange(W), r.randrange(80, H)) for _ in range(60))]; d.polygon([(0, 0), (W, 0), (W, 60), (352, 70), (344, 100), (352, 140), (336, 168), (318, 140), (314, 104), (296, 84), (250, 78), (224, 92), (206, 104), (190, 84), (140, 82), (96, 96), (60, 128), (44, 170), (40, H), (0, H)], fill=C["cream"], outline=C["ink"]); d.line([(300, 0), (300, 80)], fill=C["sand"]); d.line([(150, 0), (150, 82)], fill=C["sand"]); [d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["wine"], outline=C["ink"]) for x, y in ((96, 78), (206, 82), (322, 90))]; texto(im, 82, 54, "HOUSTON", 8, "ink", None, True); texto(im, 206, 40, "NUEVA", 8, "ink", None, True); texto(im, 206, 52, "ORLEANS", 8, "ink", None, True); texto(im, 344, 40, "TAMPA", 8, "ink", None, True); return im


def s_secreto15(t):
    b = cuando(144, "Le dura") - .1; h = cuando(144, "Houston") - .1
    if t < b: im = radio11(t); cara(im, RAD, 132, 40, t, None, "firme", 0); d = lapiz(im); d.line((226, 172, 206, 146), fill=C["white"], width=15); d.ellipse((190, 132, 210, 152), fill=C["skin"], outline=C["ink"]); d.rectangle((0, 170, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 166, W, 173), fill=C["tan"], outline=C["ink"]); t > cuando(144, "jura") and dice(im, 236, 40, ["LO JURO."], 20); return im
    im = _golfo().copy(); q = cl((t - b) / max(.1, h - b)); P_ = ((322, 150), (240, 136), (160, 128), (110, 104)); d = lapiz(im); [d.ellipse((x - 1, y - 1, x + 1, y + 1), fill=C["white"]) for x, y in ((P_[0][0] + (P_[3][0] - P_[0][0]) * k / 24, 150 - 46 * k / 24 + 14 * math.sin(math.pi * k / 24)) for k in range(25))]; x, y = 322 - 212 * q, 150 - 46 * q + 14 * math.sin(math.pi * q); mira_(im, G_(barco(200), .3), x, y - 8)
    if t > h: k = t - h; d = lapiz(im); [d.ellipse((110 - r, 92 - r * .6, 110 + r, 92 + r * .6), outline=C["red"], width=2) for r in ((k * 60 + 26 * j) % 90 + 6 for j in range(3))]; dice(im, 138, 120, ["¡LLEVO A PONZI!"], 6)
    return im


son(cuando(144, "jura"), "campana", .5); son(cuando(144, "Le dura"), "ola", .7); [son(cuando(144, "Houston") + k * .12, "bip", .8) for k in range(8)]


def s_nola(t):
    b, c, e = cuando(145, "El barco") - .1, cuando(145, "Sic vos") - .1, cuando(145, "Es latín") - .1
    if t < b: im = _nola().copy(); q = cl((t - ini(145)) / 1.2); s = G_(figura("ponzic", "pie", 0), 1.5); pega(im, s, 120, 204 - s.height); s = G_(figura("sheriff11", "senala" if q >= 1 else "anda", int(t * 8), True), 1.5); pega(im, s, 340 - 150 * q, 204 - s.height); q >= 1 and dice(im, 196, 34, ["¿CARLO PONZI?"], 40); return im
    im = popa11(0 if t < c else 1 if t < cuando(145, "non") - .05 else 2).copy(); t > e and entra(im, libro("LATÍN", "navy", 62, 82), t, e, 304, 116, 0, 120); return im


pasos(ini(145), ini(145) + 1.2, .18, .6); son(ini(145) + 1.25, "silbato", .7); son(cuando(145, "El barco"), "ola", .8); son(cuando(145, "Sic vos"), "golpe", .7); son(cuando(145, "non"), "golpe", .7); son(cuando(145, "Es latín"), "golpe", .5)


def s_traduce(t):
    b = cuando(146, "Ni hecho") - .1
    if t < b: im = oficina11(t, False); mesa11(im, 0, 160); im = calle11(376); d = lapiz(im); fila(im, t, 196, 190, 9, 25, -1, 1); s = G_(pzito("pie"), 1.5); pega(im, s, 282, 196 - s.height); vuelan(im, dolar11(1), t, ini(146), (60, 110), (300, 118), 30, .16, 54, .7, 60); return im
    im = popa11(2).copy(); presentador(im, -6, 76, t, 146, "pillo", 1, guino=t > fin(146) - .15); return im


[son(ini(146) + k * .32, "moneda", .5) for k in range(10)]; son(cuando(146, "Ni hecho"), "zas", .7)


def s_expulsado(t):
    b = cuando(147, "«Fui") - .1; im = muelle11(t, "dia", 140, 58)
    if t < b: s = G_(figura("ponziv", "anda", int(t * 5)), 1.4); q = t - ini(147); pega(im, s, 20 + 26 * q, 194 - s.height); pega(im, G_(maletin(), .8), 58 + 26 * q, 150); pega(im, placa("1934", "ink", "gold", t=16), 14, 14); s = G_(figura("poli11", "pie", 0), 1.4); pega(im, s, -14, 194 - s.height); return im
    cara(im, "ponziv", 132, 76, t, 147, "pillo", 1); return im


son(ini(147), "sirena", .5); pasos(ini(147), cuando(147, "«Fui"), .3, .5); son(cuando(147, "«Fui"), "ola", .6)


def s_problemas(t):
    im = alta_mar(t, "noche"); q = t - ini(148); s = barco(200); pega(im, s, 120 + 12 * q, 78 + 2 * math.sin(t * 2)); return im


son(ini(148), "sirena", .4); son(ini(148) + .3, "ola", .9)


def s_rio(t):
    b, c = cuando(149, "En un hospital") - .1, cuando(149, "Casi ciego") - .1; im = cama_rio().copy(); catre11(im, 40, 146); s = G_(espalda9("slate", "coal", "grey"), .74); pega(im, s, 176, 177 - s.height + int(1.9 * math.sin(t * 1.9))); d = lapiz(im); d.rectangle((300, 128, 344, 184), fill=C["brown"], outline=C["ink"]); pega(im, _sombrerito(), 300, 112); t < b and pega(im, placa("RÍO DE JANEIRO, 1949", "ink", "cream"), 14, 14)
    if t > c: k = cl((t - c) / 1.2); im = im.resize((int(W / (1 + 5 * k)), int(H / (1 + 5 * k))), Image.BILINEAR).resize((W, H), Image.NEAREST).convert("RGBA")
    return im


@lru_cache(None)
def _sombrerito(): c = capa(48, 22); d = lapiz(c); d.ellipse((1, 12, 46, 20), fill=C["tan"], outline=C["ink"]); d.rectangle((12, 3, 35, 15), fill=C["tan"], outline=C["ink"]); d.rectangle((12, 10, 35, 14), fill=C["wine"]); return c


def s_entierro(t):
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); d.rectangle((0, 130, W, H), fill=C["brown"]); d.line((0, 130, W, 130), fill=C["tan"], width=3); pega(im, G_(_sombrerito(), 2.6), 88, 88); [mira_(im, moneda(8), x, y) for x, y in ((246, 138), (262, 142), (240, 148), (278, 136))]; return luz(im, 196, 126, 130, "ink", 50)


P += [(138, 0, s_florida15), (139, 0, s_pantano), (140, 0, s_camarero), (141, 0, s_salvado), (142, 0, s_nosoporta), (143, 0, s_quien), (144, 0, s_secreto15), (145, 0, s_nola), (146, 0, s_traduce), (147, 0, s_expulsado), (148, 0, s_problemas), (149, 0, s_rio), (150, 0, s_entierro)]


# ============ 16. EL CIERRE ============
def s_pulitzer(t):
    b, c = cuando(151, "ganó") - .1, cuando(151, "Por bajarlo") - .1; im = giro(t, "red", "wine", 4); y = int(3 * abs(math.sin(t * 4))); d = lapiz(im)
    for x in (166, 206): d.line((x, 128 - y, x + (6 if t > c and x == 206 else 0), 172), fill=C["ink"], width=6); d.rectangle((x - 6, 170, x + 12, 178), fill=C["ink"])
    s = _post_medalla(); mira_(im, s, 192, 78 - y); t > b and pega(im, medalla11(), 262, 44 - y - 90 * (1 - min(1, rebote(t - b, .35)))); t > b and [destello(im, 262 + 40 * k, 64 + 26 * (k % 2), t + k * .3) for k in range(3)]
    if t > c: k = sale(t - c, .3); pega(im, _pisada(), 176 + 50 * (1 - k), 164); d = lapiz(im); d.rectangle((200, 164, 226, 176), fill=C["ink"]); dice(im, 262, 128, ["¿QUÉ PÁGINA?"], 6)
    return im


@lru_cache(None)
def _post_medalla(): return post11((("CAYÓ", 24, "wine"), ("PONZI", 24, "ink")), 168, 112, None, "BOSTON", "ink")


@lru_cache(None)
def _pisada(): c = capa(132, 22); d = lapiz(c); d.polygon([(8, 4), (122, 2), (130, 19), (1, 20)], fill=C["cream"], outline=C["ink"]); texto(c, 88, 8, "24 JUL.", 8, "wine", None, True); return c


son(ini(151), "prensa", .6); son(cuando(151, "ganó"), "brillo", 1.0); son(cuando(151, "Por bajarlo"), "golpe", .7)


def s_nombre(t):
    b, c = cuando(152, "Esquema") - .1, cuando(152, "Aunque") - .1; im = giro(t, "gold", "tan", 4); cara(im, PZ, 132, 76, t, None, "pillo" if t < c else "normal", 0 if t < c else -1); k = min(1, rebote(t - b, .4)) if t > b else 0; k and pega(im, placa("ESQUEMA PONZI", "white", "wine", t=16), 82, 26 - 90 * (1 - k)); t > c and (cara(im, MIL, -130 + 138 * sale(t - c, .4), 76, t, None, "firme", 1), t > c + .5 and dice(im, 14, 62, ["¡EH! 1899"], 40)); return im


son(cuando(152, "Esquema"), "golpe", 1.0); son(cuando(152, "Aunque"), "zas", .7); son(cuando(152, "Aunque") + .5, "pop", .7)


def s_baldomera(t):
    b = cuando(153, "Está en") - .1; im = giro(t, "mag", "dusk", 4); cara(im, MIL, 8, 76, t, None, "susto", 1); cara(im, PZ, 256, 76, t, None, "susto", -1); x = sale(t - ini(153), .4); cara(im, "baldomera", 132, 76 + 150 * (1 - x), t, None, "pillo", 0, guino=t > fin(153) - .3); pega(im, placa("MADRID, 1876", "ink", "cream") if t < b else placa("EPISODIO 3", "ink", "gold", t=16), 142 if t < b else 112, 24); return im


son(ini(153), "zas", .6); son(ini(153) + .3, "brillo", .8); son(cuando(153, "Está en"), "pop", .7)


def s_ahora(t):
    b = cuando(154, "Ya no") - .1; im = calle_hoy().copy(); [pega(im, G_(hoy(k, 0, False, "pie"), 1.25), 236 - k * 40, 190 - 97 - int(1.6 * abs(math.sin(t * 3 + k)))) for k in range(7)]
    if t > b: pega(im, G_(cupon11(1), .9), 40, 24); d = lapiz(im); q = cl((t - b - .3) / .3); d.line((40, 90, 40 + 116 * q, 90 - 62 * q), fill=C["red"], width=6)
    return im


son(ini(154), "bip", .6); son(ini(154) + .6, "bip", .5); son(cuando(154, "Ya no") + .3, "tacha", 1.0)


@lru_cache(None)
def _cosa(k): c = capa(100, 100); d = lapiz(c); d.rectangle((6, 6, 92, 92), fill=C[("mag", "blue", "green")[k]], outline=C["ink"], width=3); [d.rectangle((10 + 14 * a, 10 + 14 * b, 23 + 14 * a, 23 + 14 * b), fill=C[random.Random(k * 40 + a * 7 + b).choice((("blush", "mag", "dusk"), ("sky", "blue", "navy"), ("mint", "green", "pine"))[k])]) for a in range(6) for b in range(6)]; texto(c, 50, 36, "¿?", 24, "white", None, True); return c


def s_otras(t):
    im = giro(t, "blue", "navy", 4); [mira_(im, _cosa(k), 70 + 122 * k, 96 + 5 * math.sin(t * 2 + k)) for k in range(3) if t > ini(155) + .2 + .3 * k]; return im


[son(ini(155) + .2 + .3 * k, "pop", .7) for k in range(3)]


def s_mismo16(t):
    b, h = cuando(156, "«Funciona") - .1, cuando(156, "A mi cuñado") - .1; im = calle11(300); H2 = calle_hoy(); im.paste(H2.crop((120, 0, 312, H)).convert("RGB"), (192, 0)); f = (t - b) if t > b else 0
    cara(im, "cunado", 36, 76, t, 156 if t > b else None, "pillo", 0); v = Image.new("RGBA", (W, H)); s = retrato("cuhoy", q5(boca(156, t)) if t > b else 0, parpadeo(t), 0, "pillo"); pega(im, s, 206, 76); d = lapiz(im); d.rectangle((190, 0, 194, H), fill=C["gold"]); pega(im, placa("1920", "ink", "gold", t=16), 62, 16); pega(im, placa("HOY", "ink", "gold", t=16), 262, 16); d = lapiz(im); pega(im, movil10(("+50 %",), "mint", 60, 84), 318, 100); pega(im, gira(pagarito(), -8), 142, 140); return im


son(ini(156), "zas", .5); son(cuando(156, "«Funciona"), "pop", .8); son(cuando(156, "A mi cuñado"), "moneda", .6)


def s_frase(t):
    b, c = cuando(157, "Que te paguen") - .1, cuando(157, "no demuestra") - .1; im = pizarra().copy(); presentador(im, 14, 72, t, 157, "normal", 1 if t > b else 0); t > b and texto(im, 256, 36, "QUE TE PAGUEN", 16, "white", centro=True); t > c and texto(im, 256, 64, "NO DEMUESTRA", 16, "red", centro=True); t > c + .7 and texto(im, 256, 92, "QUE HAYA NEGOCIO", 8 if False else 8, "white", centro=True); return im


son(cuando(157, "Que te paguen"), "pluma", .9); son(cuando(157, "no demuestra"), "pluma", .9); son(cuando(157, "no demuestra") + .7, "pluma", .7)


def s_detras(t):
    b = cuando(158, "detrás") - .1; u = fin(158) - .1; im = calle_hoy().copy(); [pega(im, G_(hoy(k, 0, False, "pie"), 1.25), 250 - k * 38, 190 - 97 - int(1.6 * abs(math.sin(t * 3 + k)))) for k in range(4)]; mira = t > b; pega(im, G_(hoy(5, 0, mira, "pie"), 1.25), 98, 93); t < b + 1.0 and pega(im, G_(hoy(1, int(t * 7), False, "anda"), 1.25), 56 - 0, 93) if t < b else None
    if t > b + .3: pega(im, placa("¿HOLA?", "ink", "cream"), 74, 74); d = lapiz(im); [d.line((10 + 24 * k, 186, 22 + 24 * k, 186), fill=C["grey"], width=2) for k in range(3)]
    return im


son(cuando(158, "detrás"), "apaga", .8)


def s_pregunta16(t):
    b, c = cuando(159, "¿Te han") - .1, cuando(159, "¿Quién fue") - .1; e = cuando(159, "o alguien") - .1; im = giro(t, "blue", "navy", 4); presentador(im, 26, 80, t, 159, "pillo", 1)
    if t < c: t > b and pega(im, gira(movil10(("¿QUIERES", "GANAR UN", "50 %?"), "mint", 104, 146), 5), 210, 14 + 190 * (1 - min(1, rebote(t - b, .4))))
    else: pega(im, silueta(retrato("vecm0"), "ink", "slate"), 156, 76); pega(im, placa("DESCONOCIDO", "ink", "cream"), 168, 44); t > e and (cara(im, "cuhoy", 262, 76, t, None, "pillo", -1), pega(im, placa("DE CASA", "ink", "gold"), 290, 44))
    return im


son(ini(159), "zas", .6); son(cuando(159, "¿Te han"), "bip", .9); son(cuando(159, "¿Quién fue"), "pop", .7); son(cuando(159, "o alguien"), "pop", .8)


@lru_cache(None)
def caja_com():
    c = capa(186, 92); d = lapiz(c); d.rounded_rectangle((1, 1, 184, 90), 8, fill=C["white"]); d.ellipse((10, 12, 34, 36), fill=C["mag"], outline=C["ink"]); d.ellipse((17, 16, 27, 26), fill=C["cream"]); d.pieslice((13, 25, 31, 43), 180, 360, fill=C["cream"]); texto(c, 44, 14, "COMENTARIOS", 8, "ink", None); [d.line((44, y, x, y), fill=C["grey"], width=2) for y, x in ((30, 166), (40, 130))]; d.rounded_rectangle((44, 56, 176, 80), 6, fill=C["ice"], outline=C["slate"]); texto(c, 52, 64, "FUE MI CUÑADO", 8, "slate", None); return contorno(c)


def s_comentarios(t): im = giro(t, "blue", "navy", 4); presentador(im, 26, 80, t, 160, "pillo", 0, t > fin(160) - .2); k = sale(t - ini(160), .3); pega(im, caja_com(), 176 + 214 * (1 - k), 58); return im


son(ini(160), "pop", .9)


def s_puente(t):
    b, c = cuando(161, "Un señor") - .1, cuando(161, "está poniendo") - .1; im = puente11(t); k = sale(t - c - .2, .9) if t > c else 0
    if t > b: q = cl((t - b) / 1.1); s = G_(figura("parker", "anda" if q < 1 else "pie", int(t * 6)), 1.25); pega(im, s, 20 + 60 * q, 190 - s.height)
    if t > c: d = lapiz(im); d.rectangle((126, 128, 138, 190), fill=C["ink"], outline=C["slate"]); ang = 70 * (1 - k); B = barrera11(int(ang / 5) * 5, 190); pega(im, B, 130, 142 - (B.height if ang >= 5 else 24) + 6)
    entra(im, placa("NUEVA YORK", "ink", "gold", t=16), t, ini(161) + .4, 14, 40, -210); return im


son(ini(161), "zas", .4); son(ini(161) + .4, "sirena", .3); pasos(cuando(161, "Un señor"), cuando(161, "Un señor") + 1.1, .22, .6); son(cuando(161, "está poniendo") + .4, "engranaje", .8); son(cuando(161, "está poniendo") + 1.2, "golpe", .8)


@lru_cache(None)
def _escritura(): c = capa(150, 112); d = lapiz(c); d.rectangle((1, 1, 148, 110), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 6, 143, 105), outline=C["tan"]); texto(c, 75, 14, "ESCRITURA", 16, "wine", None, True) if False else texto(c, 75, 14, "ESCRITURA", 8, "wine", None, True); texto(c, 75, 30, "DEL PUENTE", 8, "ink", None, True); [d.line((14, y, 136 - y % 30, y), fill=C["grey"]) for y in (50, 58, 66, 74)]; d = lapiz(c); d.ellipse((104, 74, 134, 104), fill=C["red"], outline=C["wine"]); d.line((18, 92, 72, 88), fill=C["ink"]); return c


def s_peaje(t):
    a, b, c = cuando(162, "Dice") - .1, cuando(162, "Lo ha") - .1, cuando(162, "Y tiene") - .1; im = puente11(t); d = lapiz(im); pega(im, barrera11(0, 190), 200, 150); d.rectangle((192, 134, 204, 200), fill=C["ink"], outline=C["slate"]); cara(im, "parker", 30, 72, t, None, "firme" if t < b else "pillo", 1 if t < c else 0)
    if t < a: k = min(1, rebote(t - ini(162) - .2, .35)) if t > ini(162) + .2 else 0; pega(im, placa("PEAJE", "white", "red", t=24), 226, 60 - 120 * (1 - k))
    elif t < c: pega(im, placa("ES MÍO" if t < b else "COMPRADO", "ink", "gold", t=16), 220, 60)
    else: k = min(1, rebote(t - c, .4)); pega(im, gira(_escritura(), 5), 200, 40 + 180 * (1 - k))
    return im


son(ini(162) + .2, "golpe", .8); son(cuando(162, "Dice"), "pop", .7); son(cuando(162, "Lo ha"), "moneda", .9); son(cuando(162, "Y tiene"), "papel", 1.1)


def s_final(t):
    q = t - ini(163); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(163) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 163, guino=t > fin(163)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(163), "zas"); son(fin(163), "brillo"); son(fin(163) + .5, "zas")
P += [(151, 0, s_pulitzer), (152, 0, s_nombre), (153, 0, s_baldomera), (154, 0, s_ahora), (155, 0, s_otras), (156, 0, s_mismo16), (157, 0, s_frase), (158, 0, s_detras), (159, 0, s_pregunta16), (160, 0, s_comentarios), (161, 0, s_puente), (162, 0, s_peaje), (163, 0, s_final)]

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
PIEZA = dict(zip([p for p, _ in PARTES], ("rag", "tango", "noir", "maquina", "paris", "marcha", "fuga", "misterio", "rag", "sigilo", "noir", "vals", "maquina", "marinera", "sigilo")))


def musica():
    """Una pieza por parte; lamento con la enfermera, con Rose y en Río."""
    L = [("rag", 0.0, .9)]; vuelta = {131: "maquina"}
    for p, a in PARTES:
        L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .85}.get(PIEZA[p], 1.0)))
        if a == ini(108): L.append(("lamento", ini(113) - .1, .7))
        if a == ini(129): L += [("lamento", ini(130) - .1, .7), ("maquina", ini(132) - .1, 1.0)]
        if a == ini(138): L.append(("lamento", ini(149) - .1, .7))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    entre = lambda n, m=None, x=.4: (ini(n) - .12, fin(m or n) + x); desde = lambda n, s, x=.4: (cuando(n, s) - .12, fin(n) + x)
    callar = [desde(5, "Y paga"), entre(8, x=.5), desde(13, "Apúntate"), entre(17), entre(27), entre(35, 36, .6), desde(40, "Del siguiente"), entre(41, x=.5), desde(47, "Y mes"), entre(54), entre(62), entre(65, x=.5), entre(73, x=.5), entre(77, x=.6), entre(80), entre(88, x=.6), desde(96, "Y el de"), desde(104, "Y acababa", .5), desde(107, "A ver"), entre(109, x=.5), entre(116, x=.6), entre(124), entre(128, x=.6), entre(131, x=.3), desde(135, "Así que"), entre(139), entre(141, 142, .5), desde(143, "«¿Usted", .5), desde(146, "Ni hecho"), entre(150, x=.7), entre(157, 158, .6), (fin(162) - .1, fin(162) + .3)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
