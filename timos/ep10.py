"""Episodio 10: el prisionero español, el timo que lleva tu nombre en una carta (1792-1932).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep10.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from valencia import *
from valencia import _mano, _posada, _tiendita, _cafe10, _obra10, _ventana
from colorado import _desierto, _marco9

M = Montaje(f"{AQUI}/episodios/10-prisionero.md", pausas={}, cola=8.6)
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


TEN = lambda b=0, p=False, m=0, g="normal": tendero(b, p, m, g)
CAP = lambda b=0, p=False, m=0, g="normal": capellan(b, p, m, g)
ANI = lambda b=0, p=False, m=0, g="normal": anita(b, p, m, g)


# ============ 1. EL GANCHO ============
@lru_cache(None)
def _aldea():
    """El pueblo inglés, con la tiendecita a la derecha."""
    im = Image.new("RGBA", (W, H)); im.paste(degradado([(0, "sky"), (90, "ice"), (150, "cream")])); d = lapiz(im); [d.ellipse((x, 96, x + 110, 190), fill=C["mint"]) for x in range(-40, W, 80)]; s = pueblo_ing(400, 100); a = np.array(s); a[:18] = 0; q = np.array(s.crop((60, 0, 61, 100)).resize((400, 100))); a[(a == q).all(-1)] = 0; pega(im, Image.fromarray(a), -10, 74); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["green"])
    f = fachada("LA TIENDA", 128, 130, "wine", "mag"); pega(im, f, 236, 172 - f.height); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["sand"]); [d.line((x, y, x + 8, y), fill=C["tan"]) for x, y in ((k * 47 % W, 174 + k * 13 % 40) for k in range(60))]; return im


def s_aldea(t):
    im = _aldea().copy(); q = t - ini(0); x = -30 + 62 * q; s = figura("cartero10", "anda", int(t * 8)); sombra(im, x + 30, 180, 20); pega(im, s, x, 182 - s.height); e = carta5("INGLATERRA", 104, 58); pega(im, gira(e, -6 + 3 * math.sin(t * 8)), x + 26, 108); entra(im, calendario("OCTUBRE", "1913", 84), t, ini(0) + .1, 14, 12, 0, -80); return im


son(ini(0) + .15, "papel", .7); pasos(.2, 2.0, .25, .5)


def s_tiendecita(t):
    im = tiendita(t); cara(im, TEN, 40, 28, t, None, "normal", 1 if t > cuando(0, "en un pueblo") else 0); mostrador10(im); pega(im, balanza10(), 268, 104); d = lapiz(im); [(d.rectangle((x, 132, x + 14, 150), fill=C[q], outline=C["ink"]), d.rectangle((x + 1, 128, x + 13, 132), fill=C["cream"], outline=C["ink"])) for x, q in ((196, "red"), (214, "gold"), (232, "mint"))]; pega(im, placa("TÚ", "gold", "ink", "gold", 16), 156, 40) if t > cuando(0, "Tienes") + .3 else 0; return im


son(cuando(0, "Tienes"), "zas", .5); son(cuando(0, "Tienes") + .3, "pop", .8)


def s_cartero(t):
    a = cuando(0, "Y el cartero") - .1; b = cuando(0, "un sobre") - .15; im = tiendita(t, 1.0 if t < b + .4 else .3); q = sale(t - a, .7); s = figura("cartero10", "anda" if q < 1 else "pie", int(t * 9), True); s = s; pega(im, s, 300 - 46 * q, 170 - s.height); cara(im, TEN, 20, 28, t, None, "normal", 1); mostrador10(im); pega(im, balanza10(), 316, 104)
    if t > b: k = rebote(t - b, .5); e = carta5("AL SEÑOR", 150, 88); d = lapiz(im); pega(im, e, 150, -100 + 198 * k); s = None; p = capa(64, 62); d = lapiz(p); d.rectangle((1, 1, 62, 60), fill=C["white"], outline=C["ink"]); [d.ellipse((x, y, x + 3, y + 3), fill=C["tan"]) for x in range(1, 62, 6) for y in (0, 58)]; d.rectangle((6, 6, 57, 55), fill=C["gold"]); p.alpha_composite(escudo(), (14, 7)); pega(im, gira(contorno(p), 5), 240, -92 + 180 * k); t > b + .7 and pega(im, placa("ESPAÑA", "white", "red"), 246, 80)
    return im


son(cuando(0, "Y el cartero"), "campana", .7); son(cuando(0, "un sobre") + .1, "golpe", .9); son(cuando(0, "un sobre") + .75, "sello", .7)


def s_ingles(t):
    im = giro(t, "tan", "brown", 4); pega(im, carta10(("DEAR SIR", "AND RELATIF,", "I NOT KNOWN YU", "BUT I DIE"), 3, 216, 142, t=8), 24, 26); a = ini(1)
    for k, (x, y, w) in enumerate(((68, 59, 56), (52, 72, 72), (132, 72, 16), (68, 85, 40))):
        t0 = a + .4 + k * .3
        if t > t0: d = lapiz(im); q = max(.3, cl((t - t0) / .15)); d.line([(x + i, y + (i // 4) % 2 * 2) for i in range(0, int(w * q) + 1, 4)], fill=C["red"], width=2)
    cara(im, TEN, 256, 66, t, None, "pena" if t > cuando(1, "espantoso") else "normal", -1); t > cuando(1, "espantoso") - .1 and pega(im, gira(placa("¡AY!", "white", "red", t=16), 8), 270, 18); return im


son(ini(1), "papel", .8); [son(ini(1) + .4 + k * .3, "pluma", .7) for k in range(4)]; son(cuando(1, "espantoso"), "pop", .7)


def s_lee(t):
    im = tinte(tiendita(t), "ink", .45); n = 2 if t < ini(3) - .06 else 3; pega(im, carta10(("QUERIDO SEÑOR", "Y PARIENTE:") + (("NO TENGO EL HONOR", "DE CONOCERLE.") if n == 3 else ()), 6 if n == 2 else 4, 222, 142), 14, 24); cara(im, TEN, 246, 66, t, None, "normal", -1, ojos=n == 3 and .5 < t - ini(3) < .7)
    if t > ini(3) + 1.2: dice(im, 258, 14, ["¿PARIENTE?"], 30)
    return im


son(ini(2), "papel", .7); son(ini(3) + 1.2, "pop", .7)


@lru_cache(None)
def _escena():
    """Escenario de teatrillo para las figuras de cartón."""
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); a = np.array(im); yy, xx = np.mgrid[:H, :W]; by = np.tile(BAYER, (H // 4, W // 4)); f = 1 - np.hypot(xx - 192, (yy - 100) * 1.3) / 230; a[(f > by * 1.0)] = C["mag"]; im = Image.fromarray(a); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["brown"]); [d.line((192 + (x - 192) * .7, 160, x, H), fill=C["choco"]) for x in range(-90, 480, 34)]; d.line((0, 160, W, 160), fill=C["ink"], width=2); return im


def teatrillo10(im, t):
    m = _marco9().copy() if callable(_marco9) else _marco9; pega(im, m, 0, 0)


def s_coronel(t):
    im = _escena().copy(); a = ini(4); q = rebote(t - a, .4); s = carton("blanco"); y = 176; pega(im, s, 192 - s.width // 2, y - s.height * q if q < 1 else y - s.height); b = cuando(4, "Está preso") - .1; c = cuando(4, "y se muere") - .1
    if t > b: k = rebote(t - b, .35); r = capa(170, 176); d = lapiz(r); [d.rectangle((x, 0, x + 6, 175), fill=C["slate"], outline=C["ink"]) for x in range(17, 150, 26)]; [d.rectangle((14, y2, 156, y2 + 6), fill=C["slate"], outline=C["ink"]) for y2 in (8, 160)]; pega(im, r, 107, -176 + 184 * k)
    if t > c: im = tinte(im, "ink", .35); mira_(im, llama_(t, c), 330, 110)
    teatrillo10(im, t); return im


@lru_cache(None)
def _vela(k):
    c = capa(30, 70); d = lapiz(c); d.rectangle((9, 26, 21, 60), fill=C["cream"], outline=C["ink"]); d.ellipse((2, 56, 28, 68), fill=C["gold"], outline=C["ink"]); d.line((15, 20, 15, 27), fill=C["ink"], width=2); return c


def llama_(t, t0):
    c = _vela(0).copy()
    if t < t0 + .7: llama(c, 15, 22, t)
    else: q = t - t0 - .7; d = lapiz(c); [d.point((15 + 3 * math.sin(k * .8 + t * 5), 18 - k), fill=C["ice"]) for k in range(int(min(18, q * 40)))]
    return c


son(ini(4), "pop", .9); son(cuando(4, "Está preso"), "cerrojo", 1.1); son(cuando(4, "y se muere") + .7, "apaga", 1.0)


def _reparto(im, t, t1, t2, t3, caen=None):
    """Coronel, niña y baúl de cartón; t1-t3 son los instantes en que asoman y caen los de la caída."""
    for k, (sp, x, y, t0) in enumerate(((carton("blanco"), 84, 176, t1), (carton(ANI), 184, 178, t2), (carton(baul10), 280, 176, t3))):
        if t < t0: continue
        if caen and t > caen[k]: cae_carton(im, sp, t, caen[k], x, y)
        else: q = rebote(t - t0, .35); s = sp if q >= .98 else sp.crop((0, 0, sp.width, max(1, int(sp.height * min(1, q))))); pega(im, s, x - s.width // 2, y - s.height)


def s_hijabaul(t):
    im = _escena().copy(); c = cuando(5, "treinta y nueve") - .1; _reparto(im, t, 0, cuando(5, "una hija") - .1, cuando(5, "un baúl") - .1); teatrillo10(im, t); t > cuando(5, "el resguardo") - .1 and entra(im, resguardo(), t, cuando(5, "el resguardo") - .1, 246, 12, 0, -90); return im


son(cuando(5, "una hija"), "pop", .9); son(cuando(5, "un baúl"), "golpe", .7); son(cuando(5, "el resguardo"), "papel", .8)


def pastel(im, x, y, r, saca, t=0):
    """Moneda enorme de la que sale un cuarto."""
    d = lapiz(im); d.pieslice((x - r, y - r + 8, x + r, y + r + 8), 0, 270, fill=C["tan"], outline=C["ink"]); d.pieslice((x - r, y - r, x + r, y + r), 0, 270, fill=C["gold"], outline=C["ink"], width=2); d.arc((x - r + 8, y - r + 8, x + r - 8, y + r - 8), 4, 266, fill=C["sand"], width=3); k = 26 * saca; d.pieslice((x - r + k, y - r - k + 5, x + r + k, y + r - k + 5), 270, 360, fill=C["tan"], outline=C["ink"]); d.pieslice((x - r + k, y - r - k, x + r + k, y + r - k), 270, 360, fill=C["cream"], outline=C["ink"], width=2)


def s_cuarta(t):
    b = cuando(6, "la cuarta") - .1; im = giro(t, "navy", "dusk", 5); pastel(im, 150, 100, 66, sale(t - b, .4) if t > b else 0); texto(im, 142, 110, "39.000", 16, "ink", None, True); t > b + .1 and pega(im, placa("TU PARTE", "ink", "gold"), 212, 34); t > b + .3 and pega(im, placa("9.750 £", "white", "wine", t=16), 234, 54); cara(im, TEN, 262, 80, t, None, "pillo", -1); return im


son(cuando(6, "la cuarta"), "zas", .7); son(cuando(6, "la cuarta") + .3, "moneda")


def s_nohay(t):
    im = _escena().copy(); _reparto(im, t, 0, 0, 0, [cuando(7, s) + .22 for s in ("No hay coronel", "No hay hija", "No hay baúl")]); [humo(im, x, 170, t - cuando(7, s) - .5) for x, s in ((92, "No hay coronel"), (200, "No hay hija"), (304, "No hay baúl"))]; teatrillo10(im, t); return im


[son(cuando(7, s) + .52, "golpe", 1.1) for s in ("No hay coronel", "No hay hija", "No hay baúl")]


@lru_cache(None)
def pila_sobres(seed=1, w=384, h=150, n=230):
    """Montaña de sobres."""
    r = random.Random(seed); im = capa(w, h + 30); L = []
    for k in range(n): u = r.random(); x = w * u; top = h * (1 - (2 * abs(u - .5)) ** 2 * .75); y = h + 20 - r.random() * top; L.append((y, x, r.randrange(4), r.uniform(-24, 24)))
    e = [sobre8(48, 30, True, ""), carta5("", 48, 30), sobre8(40, 26, True, ""), carta5("", 42, 28)]
    for y, x, q, g in sorted(L): pega(im, gira(e[q], g), x - 26, y - 20)
    return im


def s_monton(t):
    a = cuando(8, "llegó a mandar") - .3; q = cl((t - a) / 2.6); im = tiendita(t); cara(im, TEN, 132, 36, t, None, "susto" if q > .5 else "normal", 1 if t < a + 1 else 0); s = pila_sobres(); y = H - 184 * (q ** .8); pega(im, s, 0, y + 20); b = cuando(8, "más de") - .1
    if t > b: rotulin(im, 192, 18, 220, "CARTAS EN UN AÑO", f"+{miles(50000 * sale(t - b, 1.0))}")
    return im


son(cuando(8, "llegó a mandar"), "papel", 1.0); [son(cuando(8, "llegó a mandar") + .4 + k * .3, "papel", .8) for k in range(6)]; son(cuando(8, "más de"), "sello", .8)


def s_correo(t):
    b = cuando(9, "Solo que") - .1; im = giro(t, "red", "wine", 6); presentador(im, 14, 80, t, 9, "pillo", 1 if t > b else 0, t > fin(9) - .2)
    if t < b: pega(im, gira(sobre8(150, 92, True, "PARA TI"), 4 * math.sin(t * 3)), 172, 44)
    else:
        q = (t - b) / .45
        if q < .5: s = sobre8(150, 92, True, "PARA TI"); s = s.resize((max(2, int(s.width * (1 - 2 * q))), s.height), Image.NEAREST); mira_(im, s, 252, 92)
        else: k = min(1, (q - .5) * 2); s = correo9().resize((max(2, int(200 * k)), 124), Image.NEAREST); mira_(im, s, 262, 92); t > fin(9) - .6 and pega(im, placa("1 NUEVO", "white", "red"), 306, 18)
    return im


son(ini(9), "zas"); son(cuando(9, "Solo que"), "zas", .7); son(cuando(9, "Solo que") + .3, "bip", 1.0); son(fin(9) - .6, "bip", .9)
P += [(0, 0, s_aldea), (0, "Tienes", s_tiendecita), (0, "Y el cartero", s_cartero), (1, 0, s_ingles), (2, 0, s_lee), (4, 0, s_coronel), (5, 0, s_hijabaul), (6, 0, s_cuarta), (7, 0, s_nohay), (8, 0, s_monton), (9, 0, s_correo)]


# ============ 2. QUERIDO PARIENTE ============
def s_mary(t):
    b = cuando(10, "Y su difunta") - .1; c = cuando(10, "era de tu") - .1
    if t < b: im = giro(t, "sand", "tan", 3); pega(im, foto10("blanco", 104, 132), 46, 24); pega(im, placa("JUAN BLANCO", "ink", "cream", t=16), 168, 60); t > cuando(10, "se llama") - .1 and pega(im, placa("CORONEL", "white", "navy"), 168, 94); return im
    im = pared("green", "pine").copy(); q = t > c; pega(im, arbolg(q), 28, 14); t > b and not q and pega(im, gira(foto10("mary", 60, 74, sepia=False), -8), 268, 40); q and (cara(im, TEN, 262, 70, t, None, "normal", -1), dice(im, 266, 20, ["¿MARY?"], 34)); return im


son(ini(10), "zas", .6); son(cuando(10, "Y su difunta"), "papel", .7); son(cuando(10, "era de tu"), "golpe", .8)


def s_quienmary(t):
    b, c = cuando(11, "Pero, claro") - .1, cuando(11, "¿Quién") - .1
    if t < c:
        im = tiendita(t); cara(im, TEN, 30, 28, t, None, "normal", 1 if int(t * .9) % 2 else -1); mostrador10(im); k = "¿?" if t < b else "CLARO..."; bo = bocadillo(168, 104, 14, True, True); pega(im, bo, 150, 10); s = foto10("mary", 58, 74, sepia=False) if int((t - ini(11)) * 1.4) % 2 == 0 or t > b else foto10("blanco", 58, 74); pega(im, s, 164, 20); texto(im, 270, 48, k, 16 if k == "¿?" else 8, "wine", None, True); d = lapiz(im); [(d.ellipse((222 + a, 88 - a % 3, 228 + a, 94 - a % 3), fill=C["mag"])) for a in ()]; return im
    im = pared("wine", "mag").copy(); L = ("tendero0", "tenderoc", TEN, "mary", "tenderoc", "tendero0", "copista3", "tendero0", TEN, "mary"); u = int(cl((t - c) / 1.1) * 10)
    for k in range(10): x, y = 12 + k % 5 * 74, 8 + k // 5 * 88; k <= u and pega(im, foto10(L[k], 62, 80, "gold", False), x, y); k <= u and L[k] in ("mary", "copista3") and pega(im, bigote("orange", 1), x + 16, y + 41)
    return im


son(cuando(11, "Pero, claro"), "pop", .7); [son(cuando(11, "¿Quién") + k * .11, "tecla", .7) for k in range(10)]


def s_conspira(t):
    b, c = cuando(12, "Lo descubrieron") - .1, cuando(12, "y dejó") - .1
    if t < b:
        im = luz(sacristia(), 192, 130, 120 + 4 * math.sin(t * 9), "ink", 90); [pega(im, silueta(retrato(q), "ink"), x, 66) for q, x in (("lector0", 10), ("elegante", 254))]; cara(im, "blanco", 132, 62, t, None, "pillo", 1 if int(t * 1.2) % 2 else -1); d = lapiz(im); d.rectangle((40, 176, 344, H), fill=C["brown"], outline=C["ink"]); pega(im, _vela(0), 60, 112); llama(im, 75, 134, t); s = pergamino(("¡VIVA LA", "REPÚBLICA!"), 124, 58); t > cuando(12, "la república") - .1 and pega(im, s, 206, 20); return im
    im = mapa_europa(("londres",)).copy(); A, B = (90, 128), EUROPA["londres"]; q = cl((t - b - .3) / (c - b - .3)); P_ = [A, (84, 108), (96, 82), (130, 76), B]; x, y = ruta(im, P_, q); pega(im, barquito10(int(t * 5) % 2, q), x - 20, y - 26)
    if t < b + .9: dice(im, 86, 110, ["¡A POR ÉL!"], 14)
    if t > c: k = sale(t - c, .3); pega(im, banquito8("cream", "sand", "BANCO"), 214, 18 - 100 * (1 - k)); t > cuando(12, "el dinero") - .1 and vuelan(im, moneda(6), t, cuando(12, "el dinero") - .1, (150, 60), (258, 54), 8, .12, 26, .5); t > cuando(12, "en un banco") and pega(im, placa("39.000 £", "white", "wine", t=16), 224, 116)
    return im


@lru_cache(None)
def barquito10(p=0, q=0, quien="blanco"):
    """Barquito de papel con el coronel dentro."""
    c = capa(44, 44); d = lapiz(c); s = reduce(retrato(quien).crop((16, 0, 104, 110)), 18, 22); y = p % 2; c.alpha_composite(s.convert("RGBA"), (13, 4 + y)); d = lapiz(c); d.polygon([(2, 24 + y), (41, 24 + y), (33, 38 + y), (10, 38 + y)], fill=C["white"], outline=C["ink"]); d.line((21, 25 + y, 21, 37 + y), fill=C["ice"]); return contorno(c)


son(cuando(12, "la república"), "papel", .7); son(cuando(12, "Lo descubrieron"), "silbato", .8); son(cuando(12, "huyó"), "chapuzon", .7); [son(cuando(12, "el dinero") + k * .15, "moneda", .7) for k in range(5)]


def s_vuelve(t):
    b, c = cuando(13, "y lo detuvieron") - .1, cuando(13, "Doce años") - .1
    if t < b: im = mapa_europa(("londres",)).copy(); q = cl((t - ini(13)) / (b - ini(13))); B, A = (92, 142), EUROPA["londres"]; x, y = ruta(im, [A, (130, 76), (96, 82), (84, 108), B], q); pega(im, barquito10(int(t * 5) % 2), x - 20, y - 26); pega(im, nina10(True), 58, 128); t > cuando(13, "a por la niña") - .1 and dice(im, 100, 116, ["¡PAPÁ!"], 14); return im
    im = celda().copy(); cara(im, "preso10", 132, 66, t, None, "pena", 0)
    if t < c: pega(im, amplia(esposas(), 2), 136, 14 + 116 * min(1, rebote(t - b, .4))); return im
    rejas(im, min(1, sale(t - b, .4))); q = min(12, int((t - c) / .09)); d = lapiz(im); [d.line((26 + k * 9 + (k // 5) * 10, 44, 26 + k * 9 + (k // 5) * 10, 66), fill=C["white"], width=3) for k in range(q)]; pega(im, placa("12 AÑOS", "white", "wine", t=16), 236, 40); return im


son(cuando(13, "a por la niña"), "pop", .6); son(cuando(13, "y lo detuvieron") + .2, "llaves", 1.0); son(cuando(13, "Doce años"), "cerrojo", 1.1); [son(cuando(13, "Doce años") + .1 + k * .09, "tecla", .5) for k in range(12)]


def s_baultrib(t):
    b, c = cuando(14, "Dentro") - .1, cuando(14, "está el resguardo") - .1
    if t < b: im = tribunal().copy(); pega(im, juezp(0, parpadeo(t), gesto="firme"), 246, 40); d = lapiz(im); d.rectangle((222, 158, W, H), fill=C["brown"], outline=C["ink"]); s = baul10(); s = s.resize((180, 138), Image.NEAREST); pega(im, s, 24, 40); q = cuando(14, "el tribunal") - .1; t > q and [pega(im, gira(cadena(200), g), 12, y) for g, y in ((18, 62), (-18, 62))]; t > q + .15 and pega(im, amplia(candado(), 2), 96, 92); return im
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); s = baul10(3, etq=None); s = tinte(s, "ink", .55); pega(im, s, 12, -40); d = lapiz(im); P_ = capa(150, 100); q = lapiz(P_); q.rectangle((0, 0, 149, 99), fill=C["wine"], outline=C["ink"], width=2); [q.point((x, y), fill=C["mag"]) for x in range(6, 148, 8) for y in range(6, 98, 8)]; q.line([(10, 22), (140, 22)], fill=C["gold"], width=1)
    k = sale(t - b, .5); pega(im, P_, 117, 66)
    if t > c: u = sale(t - c, .5); s = resguardo(); pega(im, s, 131, 80 + 30 * (1 - u)); d = lapiz(im); y = 88 + 74 * u; d.polygon([(117, y), (266, y), (266, 165), (117, 165)], fill=C["wine"], outline=C["ink"]); destello(im, 250, 74, t * 2); destello(im, 124, 90, t * 2 + 1)
    else: texto(im, 192, 108, "¿?", 24, "gold", centro=True)
    t < c and pega(im, placa("SOLO LO SABE ÉL", "white", "wine"), 130, 34); return im


son(ini(14), "golpe", .7); son(cuando(14, "el tribunal"), "cerrojo", 1.0); son(cuando(14, "Dentro"), "cajon", .8); son(cuando(14, "está el resguardo"), "brillo", 1.0)


def pila_monedas(): c = capa(40, 40); [pega(c, moneda(5), 4 + 13 * j, 26 - 5 * i) for j in range(2) for i in range((5, 3)[j])]; return c


def s_costas(t):
    b = cuando(15, "Y si nadie") - .1
    if t < b: im = giro(t, "gold", "tan", 6); pega(im, resguardo(), 40, 58); d = lapiz(im); flecha(im, 176, 94, 214, 94, "red", 7); q = cuando(15, "cobra") - .15; mira_(im, pila_monedas().resize((60, 60), Image.NEAREST), 280, 110) if t < q else (pega(im, monton("oro"), 216, 52), pega(im, placa("COBRA", "white", "wine", t=16), 238, 22)); return im
    im = tribunal().copy(); c = cuando(15, "se pierde") - .1; q = 0 if t < c else (t - c); s = baul10().resize((180, 138), Image.NEAREST); d = lapiz(im); d.rectangle((40, 158, 236, H), fill=C["coal"]); d.rectangle((0, 158, 40, H), fill=C["brown"], outline=C["ink"]); d.rectangle((236, 158, W, H), fill=C["brown"], outline=C["ink"])
    if q == 0: d.rectangle((40, 158, 236, 166), fill=C["brown"], outline=C["ink"])
    pega(im, s, 48, 22 + (0 if q < .1 else 520 * (q - .1) ** 2)); d = lapiz(im); d.rectangle((0, 200, W, H), fill=C["brown"]) if q else 0; k = min(1, (t - cuando(15, "las costas")) / .3) if t > cuando(15, "las costas") else 0; m = maza(0 if q < .1 and k < 1 else 30); pega(im, m, 268, 60 if q == 0 else 84); pega(im, placa("COSTAS: SIN PAGAR", "white", "red"), 234, 24); return im


son(cuando(15, "cobra"), "moneda", 1.2); son(cuando(15, "cobra") + .15, "moneda"); son(cuando(15, "se pierde"), "maza", 1.2); son(cuando(15, "se pierde") + .15, "caida", 1.0)


@lru_cache(None)
def dedo10(k=1):
    """Dedo índice levantado, con manga del coronel."""
    c = capa(60, 112); d = lapiz(c); d.rectangle((10, 84, 50, 111), fill=C["navy"], outline=C["ink"]); d.rectangle((8, 78, 52, 88), fill=C["gold"], outline=C["ink"]); d.rounded_rectangle((12, 44, 48, 80), 8, fill=C["skin"], outline=C["ink"]); d.rounded_rectangle((12, 4, 25, 60), 6, fill=C["skin"], outline=C["ink"]); d.rectangle((13, 46, 24, 62), fill=C["skin"]); d.rectangle((15, 7, 22, 14), fill=C["peach"]); [d.rounded_rectangle((x, 40, x + 9, 62), 4, fill=C["skin"], outline=C["ink"]) for x in (24, 32, 40)]; d.rounded_rectangle((14, 56, 44, 68), 5, fill=C["skin2"], outline=C["ink"]); c = contorno(c); return amplia(c, k) if k > 1 else c


def s_doscosas(t):
    b, c = cuando(16, "Cuidar") - .1, cuando(16, "Y no") - .1
    if t < b: im = giro(t, "blue", "navy", 5); cara(im, "blanco", 76, 70, t, None, "pillo", 1); pega(im, dedo10(), 214, 72); pega(im, dedo10().transpose(Image.FLIP_LEFT_RIGHT), 262, 72) if t > cuando(16, "dos cosas") - .1 else 0; return im
    if t < c: im = giro(t, "blue", "navy", 5); pega(im, foto10(ANI, 104, 128, sepia=False), 140, 22); texto(im, 60, 70, "1", 48, "gold", sombra="ink"); t > b + .3 and mira_(im, corazon_(), 290, 84); return im
    im = Image.new("RGBA", (W, H), C["wine"]); s = amplia(retrato("blanco", 0, False, 0, "pillo").crop((22, 48, 98, 104)), 5); pega(im, s, 2, -20); q = sale(t - c, .3); pega(im, dedo10(4), 118, 60 + 260 * (1 - q)); t > c + .5 and pega(im, placa("¡CHIST!", "white", "wine", t=16), 254, 16); return im


@lru_cache(None)
def corazon_():
    c = capa(40, 36); d = lapiz(c); d.ellipse((2, 2, 20, 20), fill=C["red"]); d.ellipse((18, 2, 36, 20), fill=C["red"]); d.polygon([(3, 14), (36, 14), (19, 33)], fill=C["red"]); d.arc((6, 6, 16, 16), 180, 270, fill=C["white"], width=2); return contorno(c)


son(cuando(16, "dos cosas"), "pop", .8); son(cuando(16, "Cuidar"), "zas", .7); son(cuando(16, "Y no"), "zas", .9); son(cuando(16, "Y no") + .5, "paso", .6)


def s_importante(t):
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["choco"]) for y in range(12, H, 22)]; d.rectangle((46, -8, 338, 196), fill=C["cream"], outline=C["ink"], width=2); r = random.Random(6); b = cuando(17, "lo único") - .1; c = cuando(17, "eso último") - .1
    for k in range(9): _mano(d, 66, 14 + k * 14, 230 - (k * 37) % 60, "navy" if t < b else "grey", k)
    if t > b: [d.line((62, 14 + k * 14, 62 + 240 * cl((t - b - k * .06) / .12), 14 + k * 14), fill=C["red"], width=2) for k in range(9) if t > b + k * .06]
    if t > c: d.rectangle((58, 142, 58 + 266 * cl((t - c) / .35), 170), fill=C["gold"])
    texto(im, 66, 148, "Y NO SE LO DIGA A NADIE.", 8, "ink", None); d = lapiz(im); d.line((66, 162, 262, 162), fill=C["wine"], width=1); q = sale(t - c, .4) if t > c else 0; q and pega(im, amplia(lupa(26), 1), 330 - 58 * q, 128); return im


son(cuando(17, "lo único"), "tacha", 1.0); son(cuando(17, "eso último"), "pluma", 1.0); son(cuando(17, "eso último") + .3, "brillo", .7)


def s_pepeta(t):
    b, c = cuando(18, "Contesta a") - .1, cuando(18, "Plaza Mayor") - .1
    if t < b: im = celda().copy(); rejas(im); pega(im, carta5("CÁRCEL", 150, 88), 117, 54); t > cuando(18, "a la cárcel") - .1 and cruz(im, 192, 98, 44, 12); return im
    im = posada(t); q = math.sin(t * 7); s = damita("abuela", "pie", 0); [pega(im, gira(carta5("", 42, 26), g), x, y) for x, y, g in ((176, 158, 8), (196, 160, -10), (184, 150, 0), (206, 150, 14), (168, 166, -4), (214, 164, 6), (190, 140, -6))]; pega(im, s, 240 + 4 * q, 186 - s.height); d = lapiz(im); x = 236 + 6 * q; d.line((262 + 4 * q, 148, x, 184), fill=C["tan"], width=3); d.polygon([(x - 8, 194), (x + 6, 194), (x + 3, 182), (x - 3, 182)], fill=C["gold"], outline=C["ink"]); t > c and entra(im, placa("PLAZA MAYOR, VALENCIA", "ink", "cream"), t, c, 14, 14, -190); t > c + .8 and vuela10(im, t, -10, 60, 5, 60, 20, .3, c + .8, 4); return im


son(cuando(18, "a la cárcel"), "tacha", .9); son(cuando(18, "Contesta a"), "zas", .5); [son(cuando(18, "Contesta a") + .4 + k * .45, "papel", .5) for k in range(7)]
P += [(10, 0, s_mary), (11, 0, s_quienmary), (12, 0, s_conspira), (13, 0, s_vuelve), (14, 0, s_baultrib), (15, 0, s_costas), (16, 0, s_doscosas), (17, 0, s_importante), (18, 0, s_pepeta)]


# ============ 3. EL CAPELLÁN ============
def s_contestas(t):
    b = cuando(19, "Por educación") - .1
    if t < b: im = escritorio().copy(); k = cl((t - ini(19)) / .9); pega(im, carta10(("ESTIMADO", "PARIENTE:"), 1 + int(5 * k), 180, 140, "blue"), 88, 24); pega(im, pluma_(), 120 + 120 * ((k * 5) % 1), 40 + 14 * int(k * 5)); return im
    im = _aldea().copy(); s = buzon(); s = s.resize((int(s.width * 1.5), int(s.height * 1.5)), Image.NEAREST); pega(im, s, 210, 190 - s.height); q = sale(t - b, .4); f = tenderito("pie", 0); f = f.resize((int(f.width * 1.4), int(f.height * 1.4)), Image.NEAREST); pega(im, f, 116, 188 - f.height); pega(im, sobre8(48, 30, True, ""), 160 + 54 * q, 120 - 8 * q); q > .9 and dice(im, 96, 62, ["DE NADA."], 40); return im


son(ini(19), "pluma", .9); son(cuando(19, "Por educación") + .3, "papel", .8)


def s_capellan(t):
    b = cuando(20, "don Pedro") - .15; c = cuando(20, "Malas") - .1; im = sacristia().copy(); y0 = b + .5 < t < b + 1.4; cara(im, CAP, 70, 40, t, None, "normal" if y0 else "pena", 0, ojos=y0 or None, b=1.0 if y0 else 0); d = lapiz(im); d.rectangle((-1, 156, W, H), fill=C["tan"], outline=C["ink"]); d.line((0, 160, W, 160), fill=C["sand"]); pega(im, _vela(0), 24, 102); llama(im, 39, 124, t); pega(im, carta10((), 5, 92, 46), 196, 134); q = 0 if y0 else (t * 2.4) % 1; pega(im, pluma_(), 214 + 44 * q, 96 + 6 * math.sin(t * 20) * (not y0))
    if y0: dice(im, 176, 48, ["AAAH..."], 6)
    t > b and pega(im, placa("DON PEDRO MORENO", "ink", "cream"), 206, 14); t > c and pega(im, gira(placa("MALAS NOTICIAS", "white", "wine"), -4), 216, 82); return im


son(ini(20), "zas", .5); son(ini(20) + .4, "pluma", .8); son(cuando(20, "don Pedro") + .4, "pop", .6); son(cuando(20, "Malas"), "campana", .9)


def s_alasseis(t):
    im = giro(t, "slate", "navy", 3); pega(im, carta10(("AYER POR LA TARDE,", "A LAS SEIS,", "MURIÓ SU PARIENTE."), 5, 194, 140, "ink", True), 16, 24); cara(im, CAP, 236, 66, t, 21, "pena", -1); c = cuando(21, "a las seis") - .1; k = sale(t - c, .3) if t > c else 0; k and mira_(im, reloj(22, 18.0), 340, 38 - 70 * (1 - k)); return im


son(ini(21), "papel", .7); [son(cuando(21, "a las seis") + k * .32, "campana", .75) for k in range(6)]


def s_considerado(t):
    b = cuando(22, "Aguantó") - .1; c = cuando(22, "hasta que") + .35
    if t < b: im = giro(t, "slate", "navy", 3); s = foto10("blancos", 104, 132); pega(im, s, 140, 20); d = lapiz(im); d.polygon([(214, 20), (246, 20), (246, 52)], fill=C["ink"]); t > cuando(22, "considerado") - .2 and pega(im, placa("QUÉ DETALLE", "ink", "gold"), 146, 158); return im
    im = Image.new("RGBA", (W, H), C["ink"]); L = _aldea().crop((190, 0, 380, H)); im.paste(L, (0, 0)); s = buzon(); s = s.resize((int(s.width * 1.5), int(s.height * 1.5)), Image.NEAREST); pega(im, s, 62, 196 - s.height); e = sobre8(48, 30, True, ""); q = cl((t - b) / (c - b)); q < 1 and pega(im, e, 62 + s.width // 2 - 24, -34 + (196 - s.height + 48) * q ** 2)
    R = celda().crop((190, 0, 384, H)); im.paste(R, (194, 0)); s = carton("preso10"); s = s.resize((int(s.width * .9), int(s.height * .9)), Image.NEAREST); cae_carton(im, s, t, c, 262, 192); pega(im, reloj(20, 17.8 + .2 * q), 340, 14); d = lapiz(im); d.rectangle((189, 0, 193, H), fill=C["gold"], outline=C["ink"]); pega(im, placa("TU PUEBLO", "ink", "cream"), 8, 8); pega(im, placa("LA CÁRCEL", "ink", "cream"), 202, 8); t > c + .35 and humo(im, 262, 186, t - c - .35); return im


son(cuando(22, "hasta que") + .3, "cajon", .8); son(cuando(22, "hasta que") + .35, "campana", .9); son(cuando(22, "hasta que") + .7, "golpe", 1.0)


@lru_cache(None)
def recorte10():
    """El recorte del periódico, mal cortado."""
    s = hoja8("EL DIARIO", (("MUERE EN", "ink"), ("PRISIÓN UN", "ink"), ("CORONEL", "wine")), 112, 92, "wine", "ice"); m = Image.new("L", s.size, 0); d = lapiz(m); r = random.Random(3); P_ = [(x, r.randint(0, 5)) for x in range(0, s.width, 8)] + [(s.width - r.randint(1, 6), y) for y in range(0, s.height, 8)] + [(x, s.height - r.randint(1, 6)) for x in range(s.width, 0, -8)] + [(r.randint(0, 5), y) for y in range(s.height, 0, -8)]; d.polygon(P_, fill=255); c = capa(*s.size); c.paste(s, (0, 0), m); return contorno(c)


@lru_cache(None)
def chistera10():
    c = capa(120, 86); d = lapiz(c); d.rectangle((26, 12, 94, 72), fill=C["coal"], outline=C["ink"]); d.rectangle((26, 54, 94, 66), fill=C["wine"]); d.ellipse((18, 2, 102, 24), fill=C["slate"], outline=C["ink"], width=2); d.ellipse((28, 6, 92, 20), fill=C["ink"]); d.pieslice((26, 60, 94, 84), 0, 180, fill=C["coal"], outline=C["ink"]); return contorno(c)


def s_pruebas10(t):
    b, c = cuando(23, "La última") - .1, cuando(23, "El recorte") - .1; im = giro(t, "dusk", "ink", 5); s = chistera10().resize((156, 112), Image.NEAREST); cara(im, CAP, -4, 70, t, None, "pillo", 1); V = (("CON PRUEBAS", None),)
    for t0, sp, x, y, g in ((b, carta10(("ÚLTIMA CARTA",), 7, 130, 104, tiembla_=1), 116, 10, -7), (c, recorte10(), 254, 16, 6)):
        if t > t0: q = sale(t - t0, .5); sp = gira(sp, g); mira_(im, sp, 210 + (x + sp.width / 2 - 210) * q, 150 + (y + sp.height / 2 - 150) * q)
    pega(im, s, 132, 110); [destello(im, 150 + 40 * k, 104 - 8 * (k % 2), t * 2 + k) for k in range(4)]; t < b and pega(im, placa("LAS PRUEBAS", "white", "wine", t=16), 122, 40); return im


son(ini(23), "zas", .6); son(cuando(23, "La última"), "brillo", .8); son(cuando(23, "La última") + .1, "papel", .8); son(cuando(23, "El recorte"), "brillo", .8); son(cuando(23, "El recorte") + .1, "papel", .8)


def s_certificado(t):
    b, c, e = cuando(24, "con el escudo") - .1, cuando(24, "y un sello") - .1, cuando(24, "Hepatitis") - .1; im = escritorio(False).copy(); s = certificado("DEFUNCIÓN", ("CAUSA:", "HEPATITIS CRÓNICA") if t > e else (), 210, 176, False); en_mesa(im, s, t, ini(24) - .2, 30, 8, 0, 60); t > c and sella(im, "SELLADO", t, c, 178, 156); k = rebote(t - b, .4) if t > b else 0
    k and mira_(im, escudo(3), 306, 86 + 130 * (1 - k)); return im


son(ini(24), "papel", .8); son(cuando(24, "con el escudo"), "pop", .9); son(cuando(24, "y un sello"), "sello", 1.1); son(cuando(24, "Hepatitis"), "pluma", .8)


def s_reparto(t):
    b = cuando(25, "A ti") - .1; im = giro(t, "wine", "ink", 4)
    if t < b: cara(im, CAP, 44, 66, t, None, "pillo", 1); k = rebote(t - cuando(25, "un anillo") + .1, .4) if t > cuando(25, "un anillo") - .1 else 0; k and mira_(im, anillo10(3), 254, 90 + 180 * (1 - k)); k and destello(im, 290, 40, t * 2); k and destello(im, 222, 34, t * 2 + 1); return im
    cara(im, TEN, 6, 66, t, None, "normal", 1); s = carton(ANI); q = rebote(t - b, .35); pega(im, s, 126, 182 - s.height * q if q < 1 else 182 - s.height); u = cuando(25, "y la cuarta") - .1; k = rebote(t - u, .4) if t > u else 0; k and (mira_(im, gira(saco8("£", 2), 0), 306, 116 + 150 * (1 - k)), pega(im, placa("9.750 £", "white", "wine", t=16), 248, 26)); return im


son(cuando(25, "un anillo"), "brillo", 1.1); son(cuando(25, "A ti"), "pop", .8); son(cuando(25, "y la cuarta"), "moneda", 1.0)


@lru_cache(None)
def bolsillos():
    """Dos forros de bolsillo, del revés, con una polilla."""
    c = capa(110, 44); d = lapiz(c); [(d.polygon([(x, 2), (x + 24, 2), (x + 20, 34), (x + 10, 42), (x + 2, 32)], fill=C["cream"], outline=C["ink"]), d.line((x + 11, 6, x + 11, 34), fill=C["sand"])) for x in (4, 80)]; return contorno(c)


def s_detalle(t):
    b, c = cuando(26, "Para sacar") - .1, cuando(26, "El capellán no") - .1
    if t < b: im = giro(t, "wine", "ink", 4); s = amplia(gira(dedo10(), 0), 1); cara(im, CAP, 84, 66, t, None, "normal", 0); pega(im, dedo10(), 222, 60 + 8 * math.sin(t * 6)); pega(im, placa("UN DETALLE", "ink", "gold", t=16), 208, 24); return im
    if t < c: im = giro(t, "navy", "dusk", 5); [pega(im, s, x, y) for s, x, y in ((carton(baul10), 14, 70),)]; pega(im, amplia(candado(), 2), 60, 118); e = cuando(26, "noventa") - .1; t > e and pega(im, amplia(etiqueta("92 LIBRAS", "red"), 2), 156 + 230 * (1 - sale(t - e, .3)), 70); return im
    im = sacristia().copy(); cara(im, CAP, 90, 42, t, None, "pena", 0); d = lapiz(im); d.rectangle((86, 181, 214, H), fill=C["coal"]); k = rebote(t - c - .2, .35) if t > c + .2 else 0; k and pega(im, bolsillos().crop((0, 0, 112, max(4, int(46 * min(1, k))))), 95, 152); d = lapiz(im); q = t - c; [(d.polygon([(x, y), (x - 6, y - 4 + 5 * (int(t * 10) % 2)), (x - 2, y + 4)], fill=C["grey"]), d.polygon([(x, y), (x + 6, y - 4 + 5 * (int(t * 10) % 2)), (x + 2, y + 4)], fill=C["ice"])) for x, y in ((230 + 26 * q + 8 * math.sin(t * 5), 120 - 34 * q + 6 * math.cos(t * 7)),)]; t > c + .5 and dice(im, 214, 60, ["NI UNA."], 6); return im


son(cuando(26, "Solo falta") if "Solo falta" in M.TXT[26] else ini(26), "pop", .8); son(cuando(26, "noventa"), "golpe", .8); son(cuando(26, "El capellán no") + .2, "tacha", .7)


def s_dedios(t):
    im = Image.new("RGBA", (W, H), C["navy"]); im = _rayos_dios().copy(); cara(im, CAP, 132, 66, t, None, "pillo" if t > fin(27) - .5 else "normal", 0, ojos=t < fin(27) - .5); d = lapiz(im); y = 40 + 2 * math.sin(t * 4); d.ellipse((160, y, 224, y + 14), outline=C["gold"], width=4); s = anillo10(1); pega(im, s, 236, 150); destello(im, 254, 150, t * 3); return im


@lru_cache(None)
def _rayos_dios():
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); [d.polygon([(192, -40), (192 + 420 * math.cos(a), -40 + 420 * math.sin(a)), (192 + 420 * math.cos(a + .13), -40 + 420 * math.sin(a + .13))], fill=C["sky"]) for a in np.arange(.1, 3.1, .26)]; return im


son(ini(27), "brillo", 1.1); son(ini(27), "campana", .6)


def s_anita(t):
    b, c, e = cuando(28, "En papel") - .1, cuando(28, "«Mi querido") - .1, cuando(28, "Te manda") - .1; im = pared("dusk", "navy").copy()
    if t < e: k = sale(t - ini(28) + .1, .4); pega(im, carta10(("MI QUERIDO", "TUTOR:") if t > c else (), 8 if t < c else 5, 180, 156, "ink", t > b or True, firma="ANITA"), 24, 14 + 200 * (1 - k)); cara(im, ANI, 236, 66, t, None, "pena", -1); t > b and pega(im, placa("LUTO", "white", "ink"), 160, 8); return im
    pega(im, carta10(("MI QUERIDO", "TUTOR:"), 5, 180, 156, "ink", True, firma="ANITA"), 24, 14); q = rebote(t - e, .4); s = gira(foto10(COM, 120, 150, sepia=False), 5); pega(im, s, 206, 12 + 210 * (1 - min(1, q))); return im


COM = lambda b=0, p=False, m=0, g="normal": comunion(b, p, m, g)
son(ini(28), "papel", .8); son(cuando(28, "«Mi querido"), "pluma", .8); son(cuando(28, "Te manda"), "flash", .8)


def s_hucha(t):
    b, c = cuando(29, "A cambio") - .1, cuando(29, "Rompes") - .1
    if t < c: im = giro(t, "navy", "dusk", 4); k = -.1 if t < b else .9 * sale(t - b, .5); balanza(im, 192, 34, k if t > b else -.5, [libra()], [saco8("£", 1)] * (3 if t > b else 0), 1.1); pega(im, placa("92 £", "white", "wine", t=16), 24, 20); t > b and pega(im, placa("CASI 10.000 £", "ink", "gold"), 256, 22); return im
    im = tiendita(t); mostrador10(im); h = c + .55; q = t < h; g = cl((t - c) / .45); s = hucha(2 if t < c + .3 else 1, 0) if q else hucha(0, 1); s = s.resize((int(s.width * 1.4), int(s.height * 1.4)), Image.NEAREST); pega(im, s, 120, 158 - s.height); m = amplia(martillo(), 2); pega(im, gira(m, 50 * (1 - g ** 3) if q else -20), 190, -20 + 60 * g ** 3 if q else 34); not q and [pega(im, moneda(5), 168 + math.cos(a) * 130 * (t - h), 120 + math.sin(a) * 90 * (t - h) + 220 * (t - h) ** 2) for a in np.arange(-2.9, -.1, .3)]; not q and marcador(im, 92 if t > h + .3 else 0, t, h + .3, 90, 14); return im


son(cuando(29, "A cambio"), "caida", .7); son(cuando(29, "Rompes") + .45, "explosion", .9); son(cuando(29, "Rompes") + .55, "moneda", 1.2); son(cuando(29, "Rompes") + .85, "sello", .8)
P += [(19, 0, s_contestas), (20, 0, s_capellan), (21, 0, s_alasseis), (22, 0, s_considerado), (23, 0, s_pruebas10), (24, 0, s_certificado), (25, 0, s_reparto), (26, 0, s_detalle), (27, 0, s_dedios), (28, 0, s_anita), (29, 0, s_hucha)]


# ============ 4. LA MÚSICA VA APARTE ============
EUROPA.update(valencia=(136, 178), madrid=(106, 168), zurich=(220, 106), toulouse=(152, 126), barcelona=(160, 158), valladolid=(94, 154))


def s_testamento(t):
    b, c, e = cuando(30, "Y te mandan") - .1, cuando(30, "Todo en") - .1, cuando(30, "Bueno") - .1
    if t < b: im = mapa_europa(("londres", "valencia")).copy(); vuelan(im, libra(), t, ini(30) - .1, EUROPA["londres"], EUROPA["valencia"], 6, .18, 14, .8, 20); marcador(im, 92, t, 0, 290, 12); return im
    im = escritorio(False).copy(); en_mesa(im, certificado("TESTAMENTO", (), 210, 176, False), t, b, 40, 8, 0, 60); k = [sella(im, s, t, c + i * .22, x, y, q, g, 8) for i, (s, x, y, q, g) in enumerate((("SELLADO", 90, 130, "red", 10), ("VISTO", 160, 150, "blue", -8), ("CONFORME", 206, 116, "green", 6)))]
    if t > e: pega(im, amplia(lupa(26), 2), 236, 60); d = lapiz(im); d.ellipse((245, 69, 337, 161), fill=C["white"], outline=C["ink"]); texto(im, 292, 98, "LETRA", 8, "wine", None, True); texto(im, 292, 112, "PEQUEÑA", 8, "wine", None, True)
    return im


son(ini(30), "zas", .5); son(cuando(30, "Y te mandan"), "papel", .8); [son(cuando(30, "Todo en") + i * .22, "sello", .8) for i in range(3)]; son(cuando(30, "Bueno"), "pop", .8)


def s_internado(t):
    b, c = cuando(31, "y debe") - .1, cuando(31, "Treinta") - .1; im = colegio10().copy(); s = amplia(nina10(True), 2); pega(im, s, 104, 196 - s.height); pega(im, maleta().resize((56, 44), Image.NEAREST), 176, 154); t > b and dice(im, 150, 52, ["DEBE LA", "CUENTA..."], 10); t > c and pega(im, amplia(etiqueta("35 LIBRAS", "red"), 1), 172, 140); t > c + .1 and rotulin(im, 306, 44, 120, "LE FALTAN", "35 £"); return im


son(ini(31), "zas", .5); son(cuando(31, "y debe"), "pop", .7); son(cuando(31, "Treinta"), "golpe", .7)


def s_directora(t):
    b = cuando(32, "y no le") - .1; im = colegio10().copy(); m = maleta().resize((92, 72), Image.NEAREST); pega(im, m, 230, 126); t > b and pega(im, gira(cadena(110), 12), 222, 146); s = amplia(nina10(True, int(t * 8) if t > b else 0, True), 1); pega(im, s, 320 + (2 * math.sin(t * 22) if t > b else 0), 196 - s.height); cara(im, "directora", 76, 58, t, None, "firme", 1); t > b + .2 and dice(im, 178, 40, ["NI", "HABLAR."], 6, t=16); return im


son(ini(32), "zas", .4); son(cuando(32, "y no le") + .1, "cerrojo", 1.0); son(cuando(32, "y no le") + .3, "pop", .8)


def s_factura(t):
    b, c = cuando(33, "de arpas") - .1, cuando(33, "y globos") - .1; im = escritorio(False).copy(); e = cuando(33, "la factura") - .1
    if t < b:
        q = sale(t - e, .6) if t > e else 0; s = factura10(3, 200, 186); h = max(20, int(s.height * q)); pega(im, s.crop((0, 0, s.width, h)), 92, 6); d = lapiz(im); q < 1 and d.rectangle((92, 4 + h, 92 + s.width, 12 + h), fill=C["ice"], outline=C["ink"]); return im
    im = giro(t, "sky", "blue", 4); mira_(im, arpa(3), 108, 90 + 3 * math.sin(t * 6)); d = lapiz(im); [texto(im, 40 + (k * 53) % 150, 150 - ((t - b) * 60 + k * 31) % 150, "", 8, "white") for k in range(4)]; [nota10(im, 36 + (k * 47) % 150, 150 - ((t - b) * 60 + k * 37) % 150) for k in range(4)]
    if t > c: k = rebote(t - c, .4); mira_(im, globot(int(t * 6) % 11, 3), 272, 90 + 170 * (1 - k))
    return im


def nota10(im, x, y, col="white"): d = lapiz(im); d.ellipse((x, y + 10, x + 7, y + 16), fill=C[col], outline=C["ink"]); d.line((x + 6, y, x + 6, y + 12), fill=C[col], width=2); d.line((x + 6, y, x + 12, y + 4), fill=C[col], width=2)


son(cuando(33, "la factura"), "papel", 1.0); son(cuando(33, "de arpas"), "cuerda", 1.0); [son(cuando(33, "de arpas") + .1 + k * .09, "brillo", .4) for k in range(4)]; son(cuando(33, "y globos"), "pop", .8)


def s_pesetas(t):
    b, c = cuando(34, "Música") - .1, cuando(34, "aparte") - .1; im = escritorio(False).copy(); s = factura10(4, 170, 156); d = lapiz(im)
    if t < b: pega(im, s, 107, 14); d.rectangle((112, 142, 272, 162), outline=C["red"], width=3); return im
    z = amplia(s.crop((4, 62, 170, 118)), 2); d.rectangle((22, 30, 362, 150), fill=C["ink"]); pega(im, z, 26, 34); k = cl((t - b) / .3); d = lapiz(im); d.rectangle((40, 78, 40 + 300 * k, 104), outline=C["red"], width=3); u = cuando(34, "e inglés") - .05; t > u and d.rectangle((40, 112, 40 + 300 * cl((t - u) / .3), 138), outline=C["red"], width=3); t > c and pega(im, gira(placa("APARTE", "white", "red", t=16), -8), 150, 78); return im


son(ini(34), "sello", .7); son(cuando(34, "Música"), "cuerda", .9); son(cuando(34, "e inglés"), "pluma", .7); son(cuando(34, "aparte"), "sello", 1.0)


def s_artista(t):
    b, c = cuando(35, "Este te") - .1, cuando(35, "Ahí hay") - .1
    if t < c:
        im = giro(t, "tan", "brown", 3); p = hoja8("CUENTA", (("TOTAL:", "ink"), ("945", "wine")), 116, 80, "slate"); pega(im, gira(p, 5), 40, 52); pega(im, placa("UN MENTIROSO", "white", "slate"), 48, 24)
        if t > b: k = rebote(t - b, .35); pega(im, factura10(4), 200, 8 + 190 * (1 - min(1, k)))
        return im
    im = luz(Image.new("RGBA", (W, H), C["wine"]), 192, 120, 96, "ink", 50); cara(im, NEM(3), 132, 58, t, None, "pillo", 0, ojos=t > c + .9); telon(im, .1, t); d = lapiz(im); r = random.Random(4); q = t - c; [(d.ellipse((x + 6 * math.sin(t * 3 + k), y, x + 6 + 6 * math.sin(t * 3 + k), y + 6), fill=C["red"], outline=C["ink"]), d.line((x + 3 + 6 * math.sin(t * 3 + k), y + 6, x + 3 + 6 * math.sin(t * 3 + k), y + 12), fill=C["green"], width=2)) for k in range(9) for x, y in ((r.randrange(60, 320), -20 + q * r.uniform(70, 130)),)]; pega(im, placa("BRAVO", "ink", "gold", t=16), 150, 12); return im


son(cuando(35, "Este te"), "cuerda", .8); son(cuando(35, "Ahí hay"), "telon", 1.0); son(cuando(35, "Ahí hay") + .2, "viva", .7)


def s_pagas(t):
    b, c = cuando(36, "¿Cómo") - .1, cuando(36, "Si no") - .1; im = tiendita(t); cara(im, TEN, 40, 28, t, None, "pena" if t > b else "normal", 1 if t < b else 0); t > b and sudor(im, 142, 60, t); mostrador10(im); vuelan(im, libra(), t, ini(36), (180, 140), (420, 60), 5, .16, 30, .6, 30); marcador(im, 127 if t > ini(36) + .5 else 92, t, ini(36) + .5, 292, 60); t > c and dice(im, 150, 8, ["¿Y PERDER LAS 92?"], 14); return im


son(ini(36), "papel", .8); son(ini(36) + .5, "sello", .9); son(cuando(36, "Si no"), "pop", .7)


@lru_cache(None)
def puno10():
    """Mano que aprieta, con anillo de diamantes."""
    c = capa(110, 90); d = lapiz(c); d.rectangle((70, 24, 109, 66), fill=C["coal"], outline=C["ink"]); d.rectangle((62, 22, 74, 68), fill=C["white"], outline=C["ink"]); d.rounded_rectangle((14, 16, 66, 74), 14, fill=C["skin"], outline=C["ink"]); [d.rounded_rectangle((6, y, 40, y + 15), 7, fill=C["skin"], outline=C["ink"]) for y in (16, 30, 44, 58)]; d.rectangle((14, 32, 22, 43), fill=C["gold"], outline=C["ink"]); c.alpha_composite(gema("diamante", 14), (2, 30)); return contorno(c)


def s_limon(t):
    A = [ini(37), cuando(37, "Y luego"), cuando(37, "Cada vez")]; c = cuando(37, "Hasta que") - .1; im = giro(t, "green", "pine", 4); V = (127, 139, 146, 149); k = sum(t > a + .3 for a in A); q = 0 if t < c else 1; ap = max([1 - cl((t - a) / .5) for a in A if t > a] + [0]) if not q else .5 + .5 * math.sin(t * 30) * (t < fin(37) - .4)
    s = limon(4, False); h = max(20, int(s.height * (1 - .22 * k - .14 * ap))); s = s.resize((int(s.width * (1 + .05 * ap)), h), Image.NEAREST); mira_(im, s, 116, 74); p = puno10(); p = p.resize((int(p.width * 1.4), int(p.height * 1.4)), Image.NEAREST); mira_(im, p, 170 + 3 * math.sin(t * 40) * (ap > .1), 78); d = lapiz(im); d.polygon([(88, 134), (146, 134), (140, 180), (94, 180)], fill=C["ice"], outline=C["ink"]); d.polygon([(92, 172 - k * 9), (142, 172 - k * 9), (139, 178), (95, 178)], fill=C["gold"])
    for a, n in zip(A, (6, 3, 1)): [d.ellipse((112 + i % 3 * 5, y, 117 + i % 3 * 5, y + 7), fill=C["gold"], outline=C["ink"]) for i in range(n) for y in (100 + 260 * max(0, t - a - .1 - i * .09) ** 2,) if t > a + .1 + i * .09 and y < 168]
    marcador(im, V[k], t, max([a + .3 for a in A if t > a + .3] + [0]), 294, 26); t > fin(37) - .7 and pega(im, placa("SE ACABÓ", "white", "wine", t=16), 224, 88); return im


for a, g in ((ini(37), 1.0), (cuando(37, "Y luego"), .8), (cuando(37, "Cada vez"), .6)): son(a + .1, "chapuzon", .4 * g); son(a + .3, "sello", .8 * g)
son(cuando(37, "Hasta que") + .5, "cuerda", .5)


def s_ultima(t):
    im = frio(tiendita(t), .7); q = sale(t - ini(38), 2.0); s = carta5("", 96, 30); pega(im, gira(s, 14 * math.sin(q * 7) * (1 - q)), 146 + 26 * math.sin(q * 7) * (1 - q), -34 + 164 * q); mostrador10(im); im = luz(im, 194, 120, 110, "ink", 70); return im


son(ini(38), "zas", .3); son(ini(38) + 1.7, "papel", .7)
P += [(30, 0, s_testamento), (31, 0, s_internado), (32, 0, s_directora), (33, 0, s_factura), (34, 0, s_pesetas), (35, 0, s_artista), (36, 0, s_pagas), (37, 0, s_limon), (38, 0, s_ultima)]


# ============ 5. NEMO ============
def impresa(ls, w=214, h=150, n=6):
    """La última carta: letra de imprenta y renglones rectos."""
    return _impresa(tuple(ls), w, h, n)


@lru_cache(None)
def _impresa(ls, w, h, n):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"]); d.rectangle((1, h - 2, w, h), fill=C["ice"]); y = 14
    for l in ls: texto(c, 14, y, l, 8, "ink", None); y += 14
    y += 2
    for k in range(n):
        if y > h - 10: break
        [d.rectangle((x, y, x + 5, y + 2), fill=C["slate"]) for x in range(14, w - (20 if k % 3 < 2 else 70), 8) if (x * 7 + k * 5) % 11 > 1]; y += 9
    return contorno(c)


def s_muysenor(t): im = tinte(tiendita(t), "ink", .55); q = sale(t - ini(39), .35); pega(im, impresa(("MUY SEÑOR MÍO:",)), 85, 18 + 200 * (1 - q)); return im


son(ini(39), "papel", .9)


def s_fijate(t):
    b = cuando(40, "Ya no") - .1; im = giro(t, "red", "wine", 5); presentador(im, 0, 80, t, 40, "pillo", 1); k = sale(t - ini(40), .3); pega(im, carta10(("QUERIDO SEÑOR", "Y PARIENTE:"), 1, 210, 58), 134 + 260 * (1 - k), 22); pega(im, impresa(("MUY SEÑOR MÍO:",), 210, 58, 2), 134 + 260 * (1 - k), 98); d = lapiz(im)
    if t > b: q = cl((t - b) / .3); d.rectangle((141, 29, 141 + 118 * q, 60), outline=C["red"], width=3)
    return im


son(ini(40), "zas", .6); son(cuando(40, "Ya no"), "tacha", .9)


def s_fabula(t):
    b = cuando(41, "todo lo") - .1; c = cuando(41, "pura fábula") - .15
    if t < b: im = tinte(tiendita(t), "ink", .4); pega(im, impresa(("MI CONCIENCIA", "ME OBLIGA A", "INFORMARLE...")), 14, 22); cara(im, TEN, 254, 66, t, None, "normal" if t < ini(41) + 1.4 else "pena", -1); return im
    im = tinte(tiendita(t), "ink", .5); cara(im, TEN, 132, 66 - 0, t, None, "susto" if t > c else "pena", 0)
    if t > c: k = 1 + 1.2 * (1 - sale(t - c, .18)); s = placa("PURA FÁBULA", "white", "red", t=24); s = s if k < 1.02 else s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST); mira_(im, gira(s, -3), 192 + (2 * math.sin(t * 50) if t < c + .3 else 0), 46)
    return im


son(ini(41), "zas", .4); son(cuando(41, "pura fábula"), "golpe", 1.2)


def quita(im, k, disfraz, x, y, t, t0, mira=0):
    """El disfraz cae y debajo está el del bigote, con la misma ropa."""
    if t < t0: cara(im, disfraz, x, y, t, None, "normal", mira, b=0); return
    cara(im, NEM(k), x, y, t, None, "pillo", mira, b=0); q = t - t0; s = careta(disfraz); pega(im, gira(s, -140 * q), x + 30 - 60 * q, y + 48 + 40 * q + 420 * q ** 2)


@lru_cache(None)
def careta(disfraz):
    """La cara recortada de un disfraz, con su palito."""
    s = disfraz(0.0, False, 0, "normal"); a = s.crop((s.width // 2 - 32, s.height - 104, s.width // 2 + 32, s.height - 42)); m = Image.new("L", a.size, 0); lapiz(m).ellipse((2, 0, 61, 61), fill=255); c = capa(66, 92); lapiz(c).rectangle((30, 54, 35, 90), fill=C["tan"], outline=C["ink"]); q = capa(*a.size); q.paste(a, (0, 0), m); c.alpha_composite(contorno(q), (1, 0)); return c


BLA = lambda b=0, p=False, m=0, g="normal": retrato("blanco", b, p, m, g)


def s_noninha(t): im = giro(t, "dusk", "ink", 4); quita(im, 2, COM, 132, 66, t, ini(42) + .45); return im


son(ini(42), "zas", .6); son(ini(42) + .45, "pop", 1.0)


def s_nomaleta(t):
    im = colegio10().copy(); d = lapiz(im); a = ini(43) + .4; m = maleta().resize((150, 116), Image.NEAREST)
    if t < a: pega(im, m, 117, 70); return im
    q = min(1, rebote(t - a, .3)); d.rectangle((112, 118, 272, 184), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((120, 124, 264, 176), fill=C["choco"]); d.polygon([(112, 118), (272, 118), (272 + 16 * q, 118 - 62 * q), (112 - 16 * q, 118 - 62 * q)], fill=C["tan"], outline=C["ink"]); d.polygon([(122, 112), (262, 112), (262 + 12 * q, 112 - 48 * q), (122 - 12 * q, 112 - 48 * q)], fill=C["peach"]); d.line([(122, 176), (150, 150), (190, 158), (264, 124)], fill=C["grey"]); d.line([(122, 140), (150, 150), (156, 176)], fill=C["grey"]); pega(im, placa("VACÍA", "white", "wine", t=16), 148, 134); return im


son(ini(43) + .4, "cajon", 1.0)


def s_nadareal(t): im = giro(t, "dusk", "ink", 4); quita(im, 0, BLA, 4, 66, t, ini(44) + .35, 1); cara(im, NEM(2), 132, 66, t, None, "pillo", 0, b=0); quita(im, 1, CAP, 260, 66, t, ini(44) + .65, -1); return im


son(ini(44) + .35, "pop", 1.0); son(ini(44) + .65, "pop", 1.0)


def s_dinero(t):
    b = cuando(45, "que le agradezco") - .1; im = giro(t, "gold", "tan", 6); cara(im, NEM(3), 132, 66, t, None, "pillo", 0, ojos=t > b + .8, b=0); [pega(im, gira(libra(2), a), -14 + 12 * k, 92 - 7 * k) for k, a in enumerate((24, 12, 0, -12))]
    x, y = 286 + 14 * math.sin(t * 7), 70 + 6 * math.cos(t * 7); d = lapiz(im); d.line((276, 150, x, y + 30), fill=C["brown"], width=14); d.polygon([(x - 6, y + 26), (x - 26, y - 4), (x + 4, y - 14), (x + 26, y + 6)], fill=C["white"], outline=C["ink"]); d.ellipse((x - 9, y + 20, x + 9, y + 36), fill=C["skin"], outline=C["ink"]); t > b and [mira_(im, corazon_(), 60 + k * 120, 40 - 30 * ((t - b + k * .3) % 1)) for k in range(3)]; return im


son(ini(45), "moneda", .9); son(cuando(45, "que le agradezco"), "brillo", .8)


def s_serie(t):
    im = comisaria10().copy(); r = lambda k: 3 * abs(math.sin(t * 15 + k * 1.3))
    for k, (q, x) in enumerate((("poliE", 8), ("poli1" if "poli1" in GENTE else "poliE", 132), ("poliE", 256))): cara(im, "poliE" if k != 1 else "carcelero", x, 60 - r(k), t, None, "pillo", 0, ojos=True, b=.4 + .6 * abs(math.sin(t * 11 + k)))
    [texto(im, x, y - 4 * math.sin(t * 9 + k), "JA", 16, "gold", centro=True) for k, (x, y) in enumerate(((112, 36), (152, 44), (238, 40), (330, 34)))]; return im


son(ini(46), "viva", .9)


def s_leccion(t):
    im = pizarra().copy(); texto(im, 26, 28, "LECCIÓN 1", 16, "gold", None); L = ("NO PAGUES", "A TU TÍO", "DE ESPAÑA."); k = int((t - ini(47)) * 24); y = 58
    for l in L: texto(im, 26, y, l[:max(0, k)], 16, "white", None); k -= len(l); y += 24
    cara(im, NEM(3), 254, 58, t, None, "pillo", -1, b=0); d = lapiz(im); d.line((250, 150, 206, 100), fill=C["tan"], width=4); return im


son(ini(47), "campana", .7); son(ini(47) + .2, "pluma", .8)


def s_antiguo(t):
    A = [ini(48), cuando(48, "pariente"), cuando(48, "sobrina"), cuando(48, "o lo que")]; k = max(i for i, a in enumerate(A) if t >= a - .1 or i == 0); im = giro(t, *(("wine", "ink"), ("blue", "navy"), ("sky", "blue"), ("tan", "brown"))[k], 5); cara(im, NEM((1, 0, 2, 3)[k]), 132, 66, t, None, "pillo", 0, k == 3 and t > A[3] + .7, b=0); s = placa(("CAPELLÁN", "PARIENTE", "SOBRINA", "¿?")[k], "ink", "gold", t=16); pega(im, s, 192 - s.width // 2, 16); humo(im, 192, 110, t - A[k] + .1, .45); return im


[son(a - .1, "humo", .9) for a in (ini(48) + .1, cuando(48, "pariente"), cuando(48, "sobrina"), cuando(48, "o lo que"))]


def s_firma(t):
    b = cuando(49, "En latín") - .1; im = Image.new("RGBA", (W, H), C["white"]); d = lapiz(im); [[d.rectangle((x, y, x + 9, y + 3), fill=C["ice"]) for x in range(30, 330, 14)] for y in range(8, 60, 14)]; s = "NEMO"; k = cl((t - ini(49)) / .7); c = capa(230, 70); texto(c, 6, 8, s, 48, "ink", None); pega(im, c.crop((0, 0, max(1, int(230 * k)), 70)), 92, 72); d.line((86, 138, 86 + 214 * k, 134), fill=C["wine"], width=3)
    t > b and pega(im, placa("= NADIE", "white", "wine", t=16), 128, 148); return im


son(ini(49), "pluma", 1.0); son(cuando(49, "En latín"), "golpe", .7)


def s_impresa(t):
    b, c, e = cuando(50, "Lo peor es que") - .1, cuando(50, "Está impresa") - .1, cuando(50, "Las hacían") - .1
    if t < b: im = giro(t, "red", "wine", 5); presentador(im, 132, 72, t, 50, "pillo", 0); return im
    if t < e:
        im = escritorio(False).copy(); pega(im, impresa(("MUY SEÑOR MÍO:", "MI CONCIENCIA", "ME OBLIGA A...")), 60, 12); d = lapiz(im); q = sale(t - b, .6); x, y = 236 - 60 * q, 70; pega(im, amplia(lupa(30), 2), x - 64, y - 64); d = lapiz(im); d.ellipse((x - 54, y - 54, x + 50, y + 50), fill=C["white"], outline=C["ink"])
        l = capa(104, 104); texto(l, -6, 34, "SEÑOR", 24, "ink", None); m = Image.new("L", (104, 104), 0); lapiz(m).ellipse((2, 2, 101, 101), fill=255); q2 = capa(104, 104); q2.paste(l, (0, 0), m); pega(im, q2, x - 54, y - 54); t > c and sella(im, "IMPRESA", t, c, 286, 140); return im
    im = _taller().copy() if callable(_taller) else _taller.copy(); s = prensa(int(t * 6) % 3); s = s.resize((int(s.width * 1.7), int(s.height * 1.7)), Image.NEAREST); pega(im, s, 10, 176 - s.height); r = random.Random(2); h = impresa(("MUY SEÑOR",), 84, 60, 3)
    for k in range(18):
        a = t - e - k * .12
        if a > 0: q = cl(a / .5); x1, y1 = 196 + (k * 53) % 110, 150 - (k // 3) * 15 + r.randint(-5, 5); pega(im, gira(h, (1 - q) * 120 + (k * 37) % 30 - 15), 120 + (x1 - 120) * q, 90 + (y1 - 90) * q - 200 * q * (1 - q) * .5)
    return im


from lisboa import _taller
son(ini(50), "zas", .6); son(cuando(50, "Lo peor es que"), "papel", .7); son(cuando(50, "Está impresa"), "sello", 1.1); son(cuando(50, "Las hacían"), "prensa", 1.1); [son(cuando(50, "Las hacían") + .1 + k * .24, "papel", .6) for k in range(6)]


def s_nieleinsulto(t): im = frio(tiendita(t), .8); cara(im, TEN, 132, 38, t, None, "pena", 0, ojos=t > fin(51) - .5 or None); mostrador10(im); pega(im, impresa(("",), 62, 34, 2), 236, 128); return luz(im, 200, 104, 130, "ink", 90)


son(cuando(51, "era para ti"), "caida", .3)


@lru_cache(None)
def revista10():
    """La revista inglesa abierta por las cartas."""
    c = capa(300, 178); d = lapiz(c); d.polygon([(2, 12), (150, 4), (298, 12), (298, 176), (150, 168), (2, 176)], fill=C["wine"], outline=C["ink"]); d.polygon([(8, 8), (150, 2), (150, 162), (8, 170)], fill=C["cream"], outline=C["ink"]); d.polygon([(150, 2), (292, 8), (292, 170), (150, 162)], fill=C["white"], outline=C["ink"]); texto(c, 78, 16, "ENERO 1914", 8, "wine", None, True); d.line((20, 30, 138, 28), fill=C["ink"], width=2); texto(c, 80, 36, "UNA CARTA", 8, "ink", None, True); texto(c, 80, 48, "DE ESPAÑA", 8, "ink", None, True)
    [d.line((18, y, 18 + (112 if y % 3 else 84), y), fill=C["slate"]) for y in range(66, 158, 6)]; c.alpha_composite(carta10(("QUERIDO SEÑOR",), 5, 116, 68).convert("RGBA"), (162, 14)); c.alpha_composite(foto8(COM, 40, 44), (166, 92)); c.alpha_composite(foto8("blancos", 40, 44), (222, 92)); d.rectangle((166, 92, 206, 136), outline=C["ink"]); d.rectangle((222, 92, 262, 136), outline=C["ink"]); [d.line((164, y, 280, y), fill=C["slate"]) for y in range(144, 158, 6)]; return c


def s_verdad(t):
    b = cuando(52, "Las cartas") - .1
    if t < b: im = giro(t, "red", "wine", 5); presentador(im, 132, 72, t, 52, "normal", 0); pega(im, placa("CASO REAL", "ink", "gold", t=16), 122, 26); return im
    im = escritorio(False).copy(); k = rebote(t - b, .4); pega(im, revista10(), 42, 6 + 200 * (1 - min(1, k))); q = t - b - .9; q > 0 and pega(im, lupa(30), 60 + 96 * (1 - math.cos(q * 1.1)) / 2, 52 + 30 * (1 - math.cos(q * 1.1)) / 2); return im


son(ini(52), "zas", .5); son(cuando(52, "Las cartas"), "papel", 1.1)


def s_misma(t):
    im = _escena().copy(); L = ((carton("blanco"), 84, ini(53)), (carton(CAP), 192, cuando(53, "al capellán")), (carton(ANI), 300, cuando(53, "y a la niña"))); d = lapiz(im); b = cuando(53, "los escribía") - .1; d.rectangle((40, 18, 344, 26), fill=C["brown"], outline=C["ink"])
    for k, (s, x, t0) in enumerate(L):
        if t < t0 - .1: continue
        q = min(1, rebote(t - t0 + .1, .35)); s2 = s.resize((int(s.width * .82), int(s.height * .82)), Image.NEAREST); y = 60 + 3 * math.sin(t * 5 + k * 2) - 170 * (1 - q); d = lapiz(im); [d.line((x + a, 24, x + a, y + 10), fill=C["cream"]) for a in (-18, 18)]; pega(im, s2, x - s2.width // 2, y)
    teatrillo10(im, t)
    if t > b: k = sale(t - b, .4); m = gira(puno10(), 90); pega(im, m, 146, -144 + 84 * k)
    return im


son(ini(53), "pop", .7); son(cuando(53, "al capellán"), "pop", .7); son(cuando(53, "y a la niña"), "pop", .7); son(cuando(53, "los escribía"), "cuerda", .9)
P += [(39, 0, s_muysenor), (40, 0, s_fijate), (41, 0, s_fabula), (42, 0, s_noninha), (43, 0, s_nomaleta), (44, 0, s_nadareal), (45, 0, s_dinero), (46, 0, s_serie), (47, 0, s_leccion), (48, 0, s_antiguo), (49, 0, s_firma), (50, 0, s_impresa), (51, 0, s_nieleinsulto), (52, 0, s_verdad), (53, 0, s_misma)]


# ============ 6. LAS CARTAS DE JERUSALÉN ============
@lru_cache(None)
def cartel10():
    c = capa(186, 60); d = lapiz(c); d.rectangle((1, 1, 184, 58), fill=C["wine"], outline=C["gold"], width=3); texto(c, 93, 12, "EL PRISIONERO", 8, "cream", None, True); texto(c, 93, 28, "ESPAÑOL", 24, "gold", "ink", True); return contorno(c)


def s_nombre(t):
    b = cuando(54, "Pero no") - .1; im = _escena().copy(); s = carton("blanco"); k = sale(t - ini(54), .4); q = 0 if t < b else t - b; pega(im, gira(s, 0 if q == 0 else 4 * math.sin(q * 20) * max(0, 1 - q)), 276 - s.width // 2, 178 - s.height + (8 if q else 0)); 0 < q < .8 and pega(im, gira(bigote("grey", 2), 60 * q), 244 + 10 * q, 100 + 260 * q ** 2); teatrillo10(im, t); pega(im, cartel10(), 34 - 230 * (1 - k), 62); q > .3 and sella(im, "NO", t, b + .3, 196, 122); return im


son(ini(54), "telon", .8); son(cuando(54, "Pero no") + .3, "sello", 1.0)


def brazos10(im, x, y, saco="brown", luz_="tan", som="choco"):
    """Brazos cruzados sobre un busto de 120x140 en (x, y)."""
    d = lapiz(im); d.polygon([(x + 12, y + 118), (x + 78, y + 106), (x + 88, y + 118), (x + 22, y + 138)], fill=C[saco], outline=C["ink"]); d.polygon([(x + 108, y + 118), (x + 42, y + 110), (x + 34, y + 122), (x + 98, y + 138)], fill=C[luz_], outline=C["ink"]); d.ellipse((x + 28, y + 108, x + 46, y + 124), fill=C["skin"], outline=C["ink"]); d.ellipse((x + 78, y + 102, x + 94, y + 116), fill=C["skin2"], outline=C["ink"])


def s_vidocq(t):
    b, c = cuando(55, "Allí está") - .1, cuando(55, "acabará") - .1; im = bicetre().copy()
    if t < b: [pega(im, figura(q, "anda", int(t * 6) + k, k % 2), (x + (1 - 2 * (k % 2)) * t * 9) % 420 - 30, 186 - 66 + k % 2 * 8) for k, (q, x) in enumerate((("pre0", 40), ("pre1", 160), ("pre2", 260), ("carcelero", 330)))]; entra(im, placa("PARÍS, 1797", "ink", "cream", t=16), t, ini(55), 14, 14, -200); t > cuando(55, "Cárcel") - .1 and pega(im, placa("CÁRCEL DE BICÊTRE", "white", "wine"), 14, 48); return im
    im = tinte(im, "ink", .3); q = t > c + .25; cara(im, "vidocqp" if q and False else "vidocq", 132, 58, t, None, "pillo", 0, ojos=q and t < c + .5); brazos10(im, 132, 58); pega(im, placa("VIDOCQ", "ink", "gold", t=16), 22, 60)
    if t > c: g = retrato("vidocqp").crop((14, 0, 106, 45)); k = min(1, rebote(t - c, .5)); pega(im, g, 146, -46 + 104 * k); t > c + .5 and pega(im, placa("JEFE DE POLICÍA", "white", "navy"), 254, 62)
    return im


son(ini(55), "campana", .7); son(cuando(55, "Cárcel"), "cerrojo", .9); son(cuando(55, "Allí está"), "zas", .7); son(cuando(55, "acabará") + .15, "pop", 1.0); son(cuando(55, "acabará") + .5, "silbato", .7)


def s_memorias(t): im = giro(t, "navy", "blue", 5); s = libro("MEMORIAS", "wine", 92, 126); k = rebote(t - ini(56), .4); pega(im, s, 210, 28 + 190 * (1 - min(1, k))); cara(im, "vidocqp", 54, 66, t, None, "pillo", 1); return im


son(ini(56), "papel", .9)


def pupitres(im, t, n=3, y=188, L=("pre0", "pre1", "pre2", "vidocq"), lento=1.0):
    """Presos escribiendo en pupitres de colegio."""
    for k in range(n):
        x = 18 + k * (356 // n); s = reduce(retrato(L[k % len(L)], 0, parpadeo(t, k * .7), 1 if int(t * 2 + k) % 3 else 0), 78, 91).convert("RGBA"); pega(im, s, x + 4, y - 106 + int(1.5 * math.sin(t * 6 * lento + k))); p = pupitre().resize((96, 70), Image.NEAREST); pega(im, p, x - 6, y - 40); q = (t * 1.7 * lento + k * .4) % 1; w = pluma_().resize((22, 30), Image.NEAREST); pega(im, w, x + 34 + 20 * q, y - 54 + 2 * math.sin(t * 24 + k))


def s_provincias(t):
    b = cuando(57, "«Soy") - .1; im = bicetre().copy(); pupitres(im, t); t > b and dice(im, 96, 14, ["SOY EL CRIADO", "DE UN MARQUÉS..."], 60); t < b and entra(im, placa("CORRESPONDENCIA", "ink", "cream"), t, ini(57), 128, 16, 0, -60); return im


son(ini(57), "campana", .7); [son(ini(57) + .5 + k * .5, "pluma", .6) for k in range(8)]; son(cuando(57, "«Soy"), "pop", .7)


def s_charca10(t):
    a, b = cuando(58, "y tiré") - .1, cuando(58, "Y mire") - .1; im = charca(t)
    if t < a: x = -130 + 190 * cl((t - ini(58)) / (a - ini(58))); coche(im, x, 48, int(t * 9), "wine", "mag"); t > ini(58) + .7 and dice(im, 170, 6, ["¡DEPRISA!"], 10); return im
    coche(im, 60, 48, 0, "wine", "mag"); q = (t - a) / .8; c = cofre9(True)
    if q < 1: pega(im, gira(c, 200 * q), 130 + 14 * q, 110 + 40 * q - 220 * q * (1 - q))
    else: d = lapiz(im); w = q - 1; [d.ellipse((168 - r, 166 - r * .3, 168 + r, 166 + r * .3), outline=C["white"]) for r in (12 + w * 30, 4 + w * 22) if r < 70]; w < .5 and [d.ellipse((168 + a2 * 34 * w * 2 - 3, 160 - 80 * w * 2 * (1 - w * 2) * h - 3, 168 + a2 * 34 * w * 2 + 3, 160 - 80 * w * 2 * (1 - w * 2) * h + 3), fill=C["ice"], outline=C["ink"]) for a2, h in ((-1, .8), (-.4, 1.3), (.3, 1.5), (.9, .9))]; destello(im, 160, 168, t * 2); destello(im, 186, 160, t * 2 + 1)
    t > b and pega(im, placa("QUÉ CASUALIDAD", "ink", "gold"), 20, 20); return im


son(ini(58), "galope", .9); son(cuando(58, "y tiré"), "zas", .8); son(cuando(58, "y tiré") + .75, "chapuzon", 1.2); son(cuando(58, "Y mire"), "brillo", .7)


def s_tucasa(t): im = charca(t); d = lapiz(im); [d.rectangle((x, 74, x + 18, 94), fill=C["gold"], outline=C["ink"]) for x in (272, 328)]; pega(im, silueta(reduce(retrato("tendero0"), 16, 18).convert("RGBA"), "ink"), 273, 76); destello(im, 160, 168, t * 2); destello(im, 186, 160, t * 2 + 1); k = 4 * math.sin(t * 8); pega(im, placa("SU CASA", "white", "red", t=16), 238, 2); d = lapiz(im); flecha(im, 256, 122 + k * .5, 194, 148, "red", 6); return im


son(ini(59), "pop", .9)


@lru_cache(None)
def _cien():
    c = capa(14, 10); d = lapiz(c); d.rectangle((0, 0, 13, 9), fill=C["cream"], outline=C["ink"]); d.line([(0, 0), (7, 5), (13, 0)], fill=C["tan"]); q = capa(14, 10); d = lapiz(q); d.rectangle((0, 0, 13, 9), fill=C["gold"], outline=C["ink"]); d.line([(0, 0), (7, 5), (13, 0)], fill=C["red"]); return c, q


def s_jerusalen(t):
    b, c = cuando(60, "De cada cien") - .1, cuando(60, "contestaban") - .1
    if t < b: im = giro(t, "sand", "tan", 4); s = placa("CARTAS DE JERUSALÉN", "gold", "ink", "gold", 16); pega(im, s, 192 - s.width // 2, 70); [pega(im, amplia(bandada(int(t * 9) + k), 2), x, y + 6 * math.sin(t * 3 + k)) for k, (x, y) in enumerate(((30, 104), (146, 114), (262, 104)))]; return im
    im = Image.new("RGBA", (W, H), C["navy"]); a, g = _cien(); n = int(cl((t - b) / .9) * 100); u = int(cl((t - c) / .8) * 20)
    for k in range(n): x, y = 22 + k % 20 * 17, 46 + k // 20 * 22; v = (k * 37 % 100) < u; pega(im, g if v else a, x, y - (4 if v else 0))
    texto(im, 26, 20, "100 CARTAS", 16, "white"); t > c and texto(im, 26, 160, f"{u} RESPUESTAS", 16, "gold"); return im


son(ini(60), "campana", .7); [son(cuando(60, "De cada cien") + k * .1, "tecla", .5) for k in range(9)]; [son(cuando(60, "contestaban") + k * .12, "moneda", .5) for k in range(7)]


def s_empresa(t):
    im = Image.new("RGBA", (W, H), C["sky"]); im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["coal"]); d.rectangle((176, 20, 366, 142), fill=C["white"], outline=C["ink"], width=2); texto(im, 270, 28, "RESPUESTAS", 8, "slate", None, True); d = lapiz(im); d.line((192, 130, 352, 130), fill=C["ink"], width=2); k = sale(t - ini(61) - .2, .8); d.rectangle((206, 126, 246, 130), fill=C["red"]); d.rectangle((288, 130 - 80 * k, 328, 130), fill=C["mint"], outline=C["ink"]); texto(im, 226, 112, "1 %", 8, "red", None, True); k > .9 and texto(im, 309, 40, "20 %", 8, "green", None, True)
    cara(im, "am1", 30, 62, t, None, "pena" if t > cuando(61, "lloraría") else "normal", 1); t > cuando(61, "lloraría") - .1 and [sudor(im, x, 118, t + a) for x, a in ((66, 0), (96, .3))]; return im


son(ini(61) + .2, "bip", .8); son(cuando(61, "lloraría"), "pop", .7)


def s_plano(t):
    im = bicetre().copy(); d = lapiz(im); x = ve(t, ini(62), ini(62) + 1.4, -40, 116); s = figura("telas", "anda" if x < 116 else "pie", int(t * 8)); pega(im, s, x, 190 - s.height); pega(im, maleta().resize((30, 24), Image.NEAREST), x + 26, 164); c = cuando(62, "a por el plano") - .1; k = sale(t - c, .4) if t > c else 0; p = hoja8("PLANO", (("X", "red"),), 60, 42, "wine"); mira_(im, figura("pre0", "pie", 0, True), 214, 150); k and mira_(im, gira(p, 6), 186, 128 + 20 * (1 - k)); t > ini(62) + 1.2 and dice(im, 116, 72, ["¿ES AQUÍ?"], 14); return im


pasos(ini(62), ini(62) + 1.4, .24, .6); son(cuando(62, "a por el plano"), "papel", .8)


def s_puente10(t):
    b = cuando(63, "lo pillaron") - .1; im = puente10(t); d = lapiz(im); d.ellipse((196, 172, 262, 190), fill=C["ink"]); [d.ellipse((262 + k * 7, 170 - k % 3 * 7, 278 + k * 7, 186 - k % 3 * 6), fill=C["choco"], outline=C["ink"]) for k in range(5)]; q = (t * 1.5) % 1; s = figura("telas", "pie", 0, False); s = s.resize((int(s.width * 1.3), int(s.height * 1.3)), Image.NEAREST); pega(im, s, 150, 190 - s.height); p = pala10(); pega(im, gira(p, -30 + 26 * math.sin(q * 6.28)), 190, 118 + 10 * abs(math.sin(q * 3.14))); q > .5 and [d.ellipse((230 + 60 * (q - .5) + k * 6, 150 - 60 * (q - .5) + k * 5, 235 + 60 * (q - .5) + k * 6, 155 - 60 * (q - .5) + k * 5), fill=C["choco"]) for k in range(3)]; pega(im, pato().resize((26, 22), Image.NEAREST), 92, 172)
    if t > b: k = sale(t - b, .5); s = figura("gendarme", "pie", 0, True); pega(im, s, 390 - 90 * k, 190 - s.height); k > .9 and dice(im, 262, 84, ["¿SEÑOR?"], 44)
    return im


son(ini(63), "zas", .4); [son(ini(63) + .3 + k * .66, "maza", .4) for k in range(3)]; son(cuando(63, "lo pillaron") + .3, "silbato", .9)


def s_duquesa(t):
    im = puente10(t); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["brown"]); cara(im, "telas", 40, 66, t, None, "normal", 1); bo = bocadillo(150, 90, 14, True, True); pega(im, bo, 164, 16); pega(im, foto8("duquesa" if "duquesa" in GENTE else "abuela", 44, 54), 180, 32); [pega(im, gema("diamante", q), x, y) for x, y, q in ((236, 30, 24), (266, 44, 18), (242, 62, 16), (284, 66, 22))]; destello(im, 262, 34, t * 2); t > ini(64) + 1.1 and pega(im, gira(bota(True).resize((34, 44), Image.NEAREST), -20), 262, 134); return im


son(ini(64), "brillo", .9); son(ini(64) + 1.1, "golpe", .5)


def s_cantina(t):
    b, c = cuando(65, "Y encantados") - .1, cuando(65, "Los presos") - .1
    if t < c: im = bicetre().copy(); cara(im, "carcelero", 132, 56, t, None, "pillo" if t > b else "normal", 0 if t > b else 1, guino=b < t < b + .5); t > b + .1 and [nota10(im, 262 + k * 26, 100 - ((t - b) * 30 + k * 18) % 70) for k in range(3)]; return im
    im = pared("choco", "brown").copy(); d = lapiz(im); d.rectangle((90, 12, 294, 34), fill=C["wine"], outline=C["ink"]); texto(im, 192, 20, "CANTINA", 8, "gold", None, True); cara(im, "carcelero", 132, 46, t, None, "pillo", 0); d = lapiz(im); d.rectangle((0, 158, W, H), fill=C["tan"], outline=C["ink"]); n = int((t - c) / .22) + 1; [pega(im, vino10(), 14 + k * 24 if k < 5 else 266 + (k - 5) * 24, 84) for k in range(min(n, 9))]; d = lapiz(im); [d.line((270 + k * 8 + k // 5 * 6, 48, 270 + k * 8 + k // 5 * 6, 62), fill=C["white"], width=2) for k in range(min(n, 12))]; texto(im, 300, 72, "CUENTA", 8, "white", None, True); return im


son(ini(65), "llaves", .8); son(cuando(65, "Y encantados"), "silbato", .5); [son(cuando(65, "Los presos") + k * .22, "copa" if "copa" in () else "tecla", .7) for k in range(9)]


def s_noescapan(t):
    im = bicetre().copy(); d = lapiz(im); d.pieslice((156, 76, 230, 150), 180, 360, fill=C["sky"], outline=C["ink"], width=2); d.rectangle((156, 112, 230, 156), fill=C["mint"], outline=C["ink"], width=2); d.rectangle((158, 110, 228, 116), fill=C["sky"]); d.polygon([(230, 88), (256, 80), (256, 164), (230, 156)], fill=C["brown"], outline=C["ink"]); pega(im, placa("SALIDA", "white", "green"), 164, 58); pupitres(im, t, 3, 198, lento=1.3); return im


son(ini(66), "cerrojo", .7); [son(ini(66) + .3 + k * .3, "pluma", .6) for k in range(7)]
P += [(54, 0, s_nombre), (55, 0, s_vidocq), (56, 0, s_memorias), (57, 0, s_provincias), (58, 0, s_charca10), (59, 0, s_tucasa), (60, 0, s_jerusalen), (61, 0, s_empresa), (62, 0, s_plano), (63, 0, s_puente10), (64, 0, s_duquesa), (65, 0, s_cantina), (66, 0, s_noescapan)]


# ============ 7. EL ENTIERRO ============
@lru_cache(None)
def _subsuelo():
    """Corte del terreno con cementerio de juguete arriba."""
    im = cielo_dia().copy(); d = lapiz(im); s = montes(5, "sky", None, (30, 60)); pega(im, s, -30, -50); d = lapiz(im); d.rectangle((0, 86, W, H), fill=C["brown"]); d.rectangle((0, 82, W, 92), fill=C["green"], outline=C["ink"]); r = random.Random(7); [d.ellipse((x, y, x + w, y + w * .6), fill=C[q]) for x, y, w, q in ((r.randrange(W), r.randrange(98, 210), r.randrange(3, 11), r.choice(("choco", "tan", "slate"))) for _ in range(90))]; return im


def s_entierro(t):
    b = cuando(67, "Porque") - .1; im = _subsuelo().copy(); d = lapiz(im); d.rectangle((160, 84, 224, 172), fill=C["choco"], outline=C["ink"]); k = cl((t - b) / 1.0) if t > b else 0; d.rectangle((160, 84, 224, 172 - 0), fill=C["choco"]); pega(im, cofre9(True), 153, 40 + (0 if not k else 74 * k)) if k else 0; d = lapiz(im)
    pega(im, amplia(pala10(), 1), 240, 26); pega(im, curita(izq=True), 262, 16); s = placa("EL ENTIERRO", "gold", "ink", "gold", 24); t < b and pega(im, s, 192 - s.width // 2, 108); t > b + 1.0 and [destello(im, x, y, t * 2 + x) for x, y in ((166, 124), (218, 118), (192, 112))]; return im


son(ini(67), "campana", .9); son(cuando(67, "Porque") + .2, "cuerda", .6); son(cuando(67, "Porque") + 1.0, "golpe", .8); son(cuando(67, "Porque") + 1.1, "brillo", .8)


@lru_cache(None)
def bola10(k=1):
    c = capa(70, 34); d = lapiz(c); [d.ellipse((x, 18 + x // 9 % 2, x + 9, 25 + x // 9 % 2), outline=C["grey"], width=2) for x in range(0, 40, 7)]; d.ellipse((38, 4, 66, 32), fill=C["ink"], outline=C["slate"], width=2); d.arc((44, 9, 56, 21), 180, 270, fill=C["white"], width=2); c = contorno(c); return amplia(c, k) if k > 1 else c


def s_libro93(t):
    b, c = cuando(68, "que lo puso") - .1, cuando(68, "condenado") - .1
    if t < b: im = escritorio().copy(); k = min(1, rebote(t - ini(68), .4)); pega(im, libro("", "green", 100, 136), 142, 24 + 190 * (1 - k)); texto(im, 194, 62 + 190 * (1 - k), "1893", 16, "gold", None, True); k == 1 and [destello(im, x, y, t + f) for x, y, f in ((150, 40, 0), (234, 80, .7), (164, 140, 1.4))]; return im
    im = canal10().copy(); im = tinte(im, "ink", .25); cara(im, "milcanal", 70, 58, t, None, "firme" if t > c else "normal", 0); t > c and pega(im, bola10(2), 210, 122); t > c and pega(im, amplia(pico(), 2), 222, 24); pega(im, placa("EL MILITAR", "white", "navy"), 86, 26) if t < c else pega(im, placa("TRABAJOS FORZADOS", "white", "wine"), 62, 26); return im


son(ini(68), "papel", .8); son(cuando(68, "que lo puso"), "zas", .6); son(cuando(68, "condenado"), "cerrojo", 1.0)


def s_canal(t):
    b = cuando(69, "el que lleva") - .1; im = canal10().copy()
    if t > b: k = sale(t - b, 1.4); d = lapiz(im); d.polygon([(0, 178), (W * k, 178 - 23 * k), (W * k, 186 - 12 * k + 6), (0, 200)], fill=C["blue"]); [d.line((x, 184 - x * .06, x + 14, 183 - x * .06), fill=C["sky"], width=2) for x in range(int(t * 40) % 30, int(W * k) - 14, 30)]; pega(im, placa("A MADRID", "white", "blue"), 292, 104); flecha(im, 300, 128, 370, 124, "sky", 6)
    for k, (q, x) in enumerate((("pre1", 40), ("milcanal", 134), ("pre2", 228))): s = figura(q, "pie", 0); y = 158 - x * .06; pega(im, s, x, y - s.height); a = math.sin(t * 5 + k * 1.2); pega(im, gira(pico(), -20 + 50 * a), x + 22, y - 62 + 10 * abs(a)); q == "milcanal" and pega(im, bola10(), x - 40, y - 24)
    return im


[son(ini(69) + .2 + k * .42, "maza", .45) for k in range(8)]; son(cuando(69, "el que lleva"), "chapuzon", .8)


@lru_cache(None)
def tarjeta10(n):
    c = capa(26, 40); d = lapiz(c); d.rectangle((1, 1, 24, 38), fill=C["cream"]); d.rectangle((1, 1, 24, 8), fill=C["wine"]); texto(c, 13, 13, n, 8, "wine", None, True); [d.line((5, y, 20, y), fill=C["slate"]) for y in (26, 30, 34)]; return contorno(c)


def s_condenas(t):
    im = celda().copy(); d = lapiz(im); d.rectangle((0, 30, W, 35), fill=C["brown"], outline=C["ink"]); b = cuando(70, "dos o tres") - .1; n = min(9, 1 + int((t - ini(70)) / .27))
    for k in range(n): a = t - ini(70) - k * .27; x = 14 + k * 27; s = tarjeta10("30"); d = lapiz(im); d.line((x + 13, 34, x + 13, 44), fill=C["ice"], width=2); pega(im, gira(s, 10 * math.sin(a * 9) * max(0, 1 - a)), x, 42)
    cara(im, "milcanal", 254, 66, t, None, "normal" if t < b else "susto", -1); rotulin(im, 118, 112, 190, "CONDENA", f"{min(300, 30 * n) if t < b else 300} AÑOS"); return im


[son(ini(70) + k * .27, "papel", .7) for k in range(9)]; son(cuando(70, "dos o tres"), "sello", .9)


def s_saleley(t):
    b = cuando(71, "y salió") - .1; im = celda().copy(); d = lapiz(im); k = sale(t - b, .4) if t > b else 0; d.rectangle((226, 34, 316, 170), fill=C["sky"] if k else C["ink"], outline=C["coal"], width=3); k and d.rectangle((229, 130, 313, 168), fill=C["mint"])
    if k < 1: [d.rectangle((x, 34, x + 5, 170), fill=C["slate"], outline=C["ink"]) for x in range(int(232 + 90 * k), 316, 14)]
    r = random.Random(3); [pega(im, gira(hoja8("", (), 30, 34, "ink"), a * 90 + g), x - 90 * a * v, y - 60 * a + 30 * a * a) for a in (t - ini(71),) for x, y, g, v in ((60, 60, 0, 1), (110, 50, 30, 1.4), (150, 80, -20, .8), (190, 60, 50, 1.2))]; s = figura("milcanal", "anda" if k else "pie", int(t * 8)); x = 120 + (110 * (t - b) / max(.1, fin(71) - b) if k else 0); pega(im, s, x, 190 - s.height); not k and pega(im, bola10(), x - 40, 164); t < b and pega(im, placa("LEY NUEVA", "ink", "gold", t=16), 20, 14); return im


son(ini(71), "papel", .9); son(cuando(71, "y salió"), "cerrojo", 1.0)


def s_saladero(t):
    b = cuando(72, "Los veteranos") - .1
    if t < b: im = saladero(t); [vuela10(im, t, x, y, 14, vx, -30, .3, ini(72) - 1.6 + k * .23, k + 2) for k, (x, y, vx) in enumerate(((76, 56, -36), (164, 56, -20), (252, 56, 40), (290, 120, 50), (90, 120, -44)))]; return im
    im = aula10().copy(); L = ("1. UN TESORO", "2. UNA NIÑA", "3. PRISA"); k = int((t - b) * 20); y = 32
    for l in L: texto(im, 42, y, l[:max(0, k)], 16, "white", None); k -= len(l); y += 25
    cara(im, "maestrop", 256, 52, t, None, "normal", -1); d = lapiz(im); [pega(im, espalda9("tan", "brown", "ink", k2) if k2 % 2 else espalda9("green", "pine", "choco", k2), x, 150) for k2, x in enumerate((0, 92, 184))]; return im


son(ini(72), "papel", .9); [son(ini(72) + .3 + k * .4, "papel", .5) for k in range(6)]; son(cuando(72, "Los veteranos"), "campana", .7); [son(cuando(72, "Los veteranos") + .1 + k * .35, "pluma", .7) for k in range(6)]


def s_franquicia(t):
    b, c = cuando(73, "Y se llevaban") - .1, cuando(73, "Hoy eso") - .1
    if t < c:
        im = aula10().copy(); cara(im, "maestrop", -4, 58, t, None, "pillo", 1); [cara(im, q, x, 72, t + x, None, "normal", -1) for q, x in (("pre1", 150), ("pre2", 262))]
        if t < b: vuelan(im, carta10((), 3, 40, 34), t, ini(73), (90, 130), (240, 120), 7, .3, 50, .8, 40)
        else: vuelan(im, moneda(8), t, b, (300, 130), (60, 130), 10, .13, 60, .6); vuelan(im, moneda(8), t, b + .06, (210, 130), (60, 130), 10, .13, 40, .6)
        return im
    im = _pueblo10_noche().copy(); d = lapiz(im); q = sale(t - c, .3); d.rectangle((186, 96, 198, 190), fill=C["slate"], outline=C["ink"]); s = letrero_franq(int(t * 4) % 2); mira_(im, s, 192, 62 - 120 * (1 - q)); return im


@lru_cache(None)
def _pueblo10_noche(): return (lambda im: (lapiz(im).rectangle((0, 176, W, H), fill=C["coal"]), pega(im, casas(12, W, 96, "noche", (50, 80)), 0, 80), lapiz(im).rectangle((0, 176, W, H), fill=C["coal"]), im)[3])(cielo("noche").copy())


@lru_cache(None)
def letrero_franq(k):
    c = capa(250, 104); d = lapiz(c); d.rounded_rectangle((2, 2, 247, 101), 12, fill=C["red"], outline=C["ink"]); d.rounded_rectangle((7, 7, 242, 96), 9, outline=C["gold"], width=3); [d.ellipse((x, y, x + 4, y + 4), fill=C["cream" if (x // 14 + k) % 2 else "orange"]) for x in range(16, 236, 14) for y in (11, 88)]; b = bigote("gold", 3); c.alpha_composite(b, (74, 20)); texto(c, 125, 48, "EL ENTIERRO", 16, "white", "ink", True); texto(c, 125, 72, "ABRE TU PRISIÓN HOY", 8, "gold", "ink", True); return contorno(c)


son(ini(73), "papel", .8); [son(cuando(73, "Y se llevaban") + k * .16, "moneda", .7) for k in range(8)]; son(cuando(73, "Hoy eso"), "bip", .9); son(cuando(73, "Hoy eso") + .3, "brillo", .8)


@lru_cache(None)
def _iglesia10():
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); [d.arc((x, 4, x + 128, 140), 180, 360, fill=C["tan"], width=5) for x in (-32, 128, 288)]; d.rectangle((0, 150, W, H), fill=C["brown"]); d.rectangle((168, 14, 216, 86), fill=C["blue"], outline=C["ink"], width=2); [d.polygon([(192, 20 + k * 22), (206, 31 + k * 22), (192, 42 + k * 22), (178, 31 + k * 22)], fill=C[q], outline=C["ink"]) for k, q in enumerate(("red", "gold", "mint"))]; d.rectangle((124, 104, 260, 166), fill=C["white"], outline=C["ink"], width=2); d.rectangle((118, 98, 266, 106), fill=C["gold"], outline=C["ink"]); [d.polygon([(x, 106), (x + 12, 122), (x + 24, 106)], fill=C["gold"], outline=C["ink"]) for x in range(124, 250, 24)]; return im


def s_curas(t):
    b = cuando(74, "Hasta que") - .1; e = cuando(74, "y alcaldes") - .1
    if t < b:
        im = _iglesia10().copy(); pega(im, _vela(0), 134, 38); pega(im, _vela(0), 222, 38); llama(im, 149, 60, t); llama(im, 237, 60, t); u = t > ini(74) + 1.0; s = curita(izq=True); s = s.resize((int(s.width * 1.5), int(s.height * 1.5)), Image.NEAREST)
        if not u: pega(im, s, 262, 190 - s.height); pega(im, carta10((), 3, 34, 30), 250, 122)
        else: d = lapiz(im); d.polygon([(210, 106), (258, 106), (258, 166), (226, 166)], fill=C["ink"], outline=C["ink"]); d.polygon([(210, 106), (244, 106), (214, 150), (196, 140)], fill=C["ice"], outline=C["ink"]); pega(im, gira(s, 62), 218, 104); dice(im, 262, 62, ["¿ESTARÁ AQUÍ?"], 14)
        return im
    im = aula10().copy(); d = lapiz(im); q = t - b; [cara(im, x[0], x[1], 72, t, None, "susto" if q > .6 else "normal", 0) for x in (("pre1", 10), ("maestrop", 132), ("pre2", 254))]; k = min(1, rebote(q, .6)); s = libro("ANUARIO", "navy", 64, 84); [pega(im, gira(s, g), x, -110 + (y + 110) * min(1, rebote(q - o, .6)) if q > o else -200) for x, y, g, o in ((60, 96, 12, 0), (156, 100, -8, .25), (244, 94, 6, .5))]; return im


son(ini(74), "papel", .7); son(ini(74) + 1.0, "pop", .8); [son(cuando(74, "Hasta que") + .3 + k * .25, "golpe", .9) for k in range(3)]


def s_direcciones(t):
    im = Image.new("RGBA", (W, H), C["ink"]); q = sale(t - ini(75), .5); im = _luz_libro(int(t * 5) % 2).copy(); s = guia10(1); s = s.resize((272, 166), Image.NEAREST); pega(im, s, 56, 66 + 40 * (1 - q)); [destello(im, x, y - (t * 20 + x) % 30, t * 2 + x) for x, y in ((90, 70), (150, 50), (230, 54), (300, 72))]; return im


@lru_cache(None)
def _luz_libro(k):
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); [d.polygon([(192, 120), (192 + 400 * math.cos(a), 120 + 400 * math.sin(a)), (192 + 400 * math.cos(a + .11), 120 + 400 * math.sin(a + .11))], fill=C["gold"]) for a in np.arange(-3.1 + k * .06, 0, .24)]; return tinte(im, "ink", .35)


son(ini(75), "brillo", 1.2)


def s_mundo(t):
    im = mapa_europa().copy(); vuela10(im, t, 100, 176, 26, 74, -34, .07, ini(76) - .1, 5, 14); vuela10(im, t, 110, 170, 22, 40, -70, .09, ini(76) - .1, 8, 14); return im


son(ini(76), "papel", 1.0); son(ini(76) + .3, "papel", .8); son(ini(76) + .6, "gaviota", .5)
P += [(67, 0, s_entierro), (68, 0, s_libro93), (69, 0, s_canal), (70, 0, s_condenas), (71, 0, s_saleley), (72, 0, s_saladero), (73, 0, s_franquicia), (74, 0, s_curas), (75, 0, s_direcciones), (76, 0, s_mundo)]


# ============ 8. LA OFICINA ============
COPI = ("copista", "copista2", "copista3")


def copistas(im, t, y=188, maq=True, vel=1.0):
    for k, q in enumerate(COPI):
        x = 14 + k * 122; s = dama(q, 0, parpadeo(t, k * .8), 0, "normal"); s = reduce(s, 84, int(84 * s.height / s.width)).convert("RGBA"); pega(im, s, x + 10, y - 116 + int(1.5 * math.sin(t * 9 * vel + k))); d = lapiz(im); d.rectangle((x - 4, y - 28, x + 108, y + 30), fill=C["tan"], outline=C["ink"]); d.rectangle((x - 4, y - 28, x + 108, y - 22), fill=C["sand"], outline=C["ink"])
        m = maquinita(int(t * 7 * vel + k) % 4); pega(im, m.resize((82, 55), Image.NEAREST), x + 12, y - 76)


def s_oficina10(t):
    b = cuando(77, "ya no hacía") - .1; im = oficina10(t); pega(im, perchero(), 232, 14); copistas(im, t); k = 1 if t < b else 1 - sale(t - b, .7); k > .02 and rejas(im, k); return im


son(ini(77), "tecla", .8); [son(ini(77) + k * .13, "tecla", .5) for k in range(1, 26)]; son(cuando(77, "ya no hacía"), "cerrojo", .9)


@lru_cache(None)
def bandera3(a="blue", b="white", c_="red", w=66, h=42):
    c = capa(w + 2, h + 2); d = lapiz(c); [d.rectangle((1 + k * w // 3, 1, (k + 1) * w // 3, h), fill=C[q]) for k, q in enumerate((a, b, c_))]; return contorno(c)


def s_reiss(t):
    b, c = cuando(78, "Lo contó") - .1, cuando(78, "El jefe") - .1
    if t < b: im = tribunal().copy(); cara(im, "elegante", 24, 58, t, None, "pena", 0); cara(im, "nemos", 128, 58, t, None, "pena", 0); d = lapiz(im); d.rectangle((0, 160, 262, H), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 160, x + 5, H), fill=C["tan"]) for x in range(8, 260, 22)]; pega(im, juezp(1, parpadeo(t), gesto="firme"), 262, 46); entra(im, placa("SUIZA", "white", "red", t=16), t, ini(78), 14, 12, -140); t > cuando(78, "condenaron") - .1 and sella(im, "CULPABLES", t, cuando(78, "condenaron") - .1, 142, 142); return im
    im = pared("navy", "blue").copy(); cara(im, "reiss", 40, 60, t, None, "normal", 1); pega(im, placa("RODOLPHE REISS", "ink", "cream"), 170, 24); pega(im, placa("PROFESOR EN LAUSANA", "white", "navy"), 170, 46)
    if t < c: pega(im, amplia(lupa(24), 2), 214, 74); return im
    k = min(1, rebote(t - c, .35)); d = lapiz(im); x = 186; d.rectangle((x, 72 + 150 * (1 - k), x + 156, 176 + 150 * (1 - k)), fill=C["cream"], outline=C["ink"], width=2); pega(im, silueta(reduce(retrato("nemot"), 60, 72).convert("RGBA"), "coal"), x + 10, 84 + 150 * (1 - k)); pega(im, bandera3(), x + 78, 86 + 150 * (1 - k)); texto(im, x + 112, 140 + 150 * (1 - k), "EL JEFE", 8, "wine", None, True); return im


son(ini(78), "maza", .9); son(cuando(78, "condenaron"), "sello", .9); son(cuando(78, "Lo contó"), "zas", .5); son(cuando(78, "El jefe"), "pop", .9)


def s_ministro(t):
    b, c = cuando(79, "Y la foto") - .1, cuando(79, "la de un") - .1
    if t < b: im = oficina10(t); d = lapiz(im); [d.rectangle((x, 100 - n * 4, x + 34, 104 - n * 4), fill=C["cream"], outline=C["ink"]) for x in () for n in range(3)]; copistas(im, t, vel=1.2); [pega(im, carta10((), 3, 38, 30), 330, 150 - k * 5) for k in range(int((t - ini(79)) * 3))]; return im
    im = pared("wine", "mag").copy(); s = foto10("blancos", 118, 144, "gold"); pega(im, s, 132, 8); q = t < c; p = placa("EL CORONEL" if q else "EL MINISTRO", "ink" if q else "white", "cream" if q else "red", t=16); e = 1 if q else 1 + .6 * (1 - sale(t - c, .2)); p = p.resize((int(p.width * e), int(p.height * e)), Image.NEAREST); mira_(im, p, 192, 166); return im


[son(ini(79) + k * .12, "tecla", .45) for k in range(18)]; son(cuando(79, "Y la foto"), "zas", .6); son(cuando(79, "la de un"), "sello", 1.0)


def s_tiendas(t):
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); [d.line((x, 0, x, H), fill=C["navy"]) for x in range(0, W, 12)]; d.rectangle((24, 34, 360, 170), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((32, 42, 352, 162), fill=C["wine"]); d.rectangle((90, 8, 294, 30), fill=C["ink"], outline=C["gold"], width=2); texto(im, 192, 15, "FOTOS DE FAMOSOS", 8, "gold", None, True)
    for k, q in enumerate(("banq10", "blancos", "directora")): x = 48 + k * 104; pega(im, foto10(q, 74, 96, "white"), x, 48)
    d = lapiz(im); k = min(1, rebote(t - ini(80) - .4, .3)) if t > ini(80) + .4 else 0; k and pega(im, amplia(etiqueta("1 PTA.", "red"), 1), 158, 124); d = lapiz(im); d.rectangle((146, 42, 232, 150), outline=C["cream"], width=2) if k else None; return im


son(ini(80), "zas", .4); son(ini(80) + .4, "moneda", .9)


def s_nini(t):
    im = giro(t, "wine", "ink", 5); b, c = cuando(81, "ni prisionero") - .1, cuando(81, "ni español") - .1; texto(im, 192, 40, "PRISIONERO", 32, "cream", centro=True); texto(im, 192, 100, "ESPAÑOL", 32, "gold", centro=True); d = lapiz(im)
    for y, t0 in ((54, b), (116, c)):
        if t > t0: q = cl((t - t0) / .15); d.line((28, y + 8, 28 + 328 * q, y - 6), fill=C["ink"], width=12); d.line((28, y + 8, 28 + 328 * q, y - 6), fill=C["red"], width=8)
    return im


son(ini(81), "zas", .5); son(cuando(81, "ni prisionero"), "tacha", 1.1); son(cuando(81, "ni español"), "tacha", 1.1)


def s_estudiado(t):
    b, c = cuando(82, "Un señor") - .1, cuando(82, "En el hotel") - .1
    if t < b:
        im = giro(t, "green", "pine", 4); f = ficha(("TIENDA PROPIA", "SIN HIJOS", ("AHORROS: SÍ", "red")), 196, 100, foto8(TEN, 46, 62).convert("RGBA"), "wine", "FICHA N.º 4.127"); pega(im, f, 60, 40); q = t - ini(82); pega(im, amplia(lupa(24), 2), 220 - 90 * abs(math.sin(q * 1.4)), 64 + 20 * math.sin(q * 2.2)); return im
    im = pueblo10(t); x = ve(t, b, c, -40, 26); s = figura("elegante", "anda" if t < c else "pie", int(t * 8)); pega(im, s, x, 188 - s.height)
    if t > c: f = figura("mozo8" if "mozo8" in FIGURAS else "fondista", "pie", 0, True); pega(im, f, 88, 188 - f.height); dice(im, 70, 78, ["BLA BLA"], 34)
    t < c and entra(im, placa("TU PUEBLO", "ink", "cream"), t, b, 14, 12, -110); return im


son(ini(82), "papel", .7); son(cuando(82, "Un señor"), "zas", .4); pasos(cuando(82, "Un señor"), cuando(82, "En el hotel"), .25, .5); son(cuando(82, "En el hotel"), "pop", .6)


def s_pregunta10(t):
    a, b, c, e = ini(83), cuando(83, "En el estanco") - .1, cuando(83, "Quién") - .1, cuando(83, "Y cuánto") - .1
    if t < c: im = pueblo10(t); x = ve(t, a - .2, a + .25, 60, 146) if t < b else ve(t, b, b + .3, 146, 276); m = x not in (146, 276); s = figura("elegante", "anda" if m else "pie", int(t * 10)); pega(im, s, x, 188 - s.height); f = figura("telas", "pie", 0, True); q = 206 if t < b else 330; pega(im, damita("abuela", "pie", 0, True) if t < b else figura("lector1" if "lector1" in FIGURAS else "pre1", "pie", 0, True), q, 188 - 66); dice(im, 88, 78, ["BLA BLA"], 34) ; not m and dice(im, q - 46, 74, ["BLA BLA BLA"], 60); return im
    im = giro(t, "dusk", "ink", 4); s = hoja8("NOTAS", (("TIENDA", "ink"), ("SIN HIJOS", "ink"), ("¿DINERO?", "wine"), (("¡SÍ!"), "red") if t > e else ("", "ink")), 128, 116, "navy"); pega(im, s, 206, 34); pega(im, lapiz8(40 + 12 * math.sin(t * 22)), 268, 84); cara(im, "elegante", 50, 66, t, None, "pillo", 1); return im


son(ini(83) + .2, "pop", .6); son(cuando(83, "En el estanco") + .2, "pop", .6); son(cuando(83, "Quién"), "pluma", .8); son(cuando(83, "Y cuánto"), "moneda", .9)


@lru_cache(None)
def _barna():
    im = cielo_dia().copy(); pega(im, casas(44, W, 150, "dia", (90, 130)), 0, 30); d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["grey"]); [d.line((x, y, x + 9, y), fill=C["slate"]) for x, y in ((k * 43 % W, 182 + k * 7 % 32) for k in range(60))]; d.rectangle((216, 70, 344, 178), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((210, 62, 350, 74), fill=C["sand"], outline=C["ink"]); d.rectangle((234, 82, 326, 100), fill=C["blue"], outline=C["ink"]); texto(im, 280, 87, "CORREOS", 8, "white", None, True); d.rectangle((258, 116, 302, 178), fill=C["choco"], outline=C["ink"]); return im


def s_medico(t):
    b, c = cuando(84, "detuvieron") - .1, cuando(84, "Estaba") - .1; im = _barna().copy()
    if t < b: entra(im, placa("BARCELONA, 1895", "ink", "cream", t=16), t, ini(84), 14, 14, -260); s = figura("medico10", "anda", int(t * 7)); pega(im, s, 40 + 60 * (t - ini(84)), 192 - s.height); return im
    if t < c: im = tinte(im, "ink", .35); cara(im, "medico10", 132, 66, t, None, "firme" if t < cuando(84, "muy conocido") else "normal", 0); pega(im, placa("UN MÉDICO", "white", "wine", t=16), 24, 24); t > cuando(84, "muy conocido") - .1 and pega(im, placa("MUY CONOCIDO", "ink", "gold"), 246, 60); return im
    im = tinte(im, "ink", .2); cara(im, "medico10", 20, 66, t, None, "normal", 1); k = sale(t - c, .5); pega(im, carta5("AL PRESO", 140, 82), 170 + 20 * (1 - k), 70); cara(im, "cartero1", 262, 66, t, None, "normal", -1); return im


son(ini(84), "zas", .5); son(cuando(84, "detuvieron"), "silbato", .8); son(cuando(84, "Estaba"), "papel", .8)


def s_cartero10(t):
    b = cuando(85, "Que se") - .1; im = tinte(_barna(), "ink", .3); cara(im, "medico10", 50, 42, t, None, "pena" if t > b else "susto", 1); cara(im, "cartero1", 214, 42, t, None, "pillo" if t > b else "pena", 0 if t > b else -1, guino=t > b + .5); k = min(1, rebote(t - ini(85) - .1, .4)) if t > ini(85) + .1 else 0; s = esposas(); s = s.resize((s.width * 4, s.height * 3), Image.NEAREST); d = lapiz(im); d.rectangle((0, 181, W, H), fill=C["coal"]); pega(im, s, 192 - s.width // 2, -90 + 220 * k); return im


son(ini(85) + .2, "llaves", 1.1); son(cuando(85, "Que se") + .5, "pop", .7)
P += [(77, 0, s_oficina10), (78, 0, s_reiss), (79, 0, s_ministro), (80, 0, s_tiendas), (81, 0, s_nini), (82, 0, s_estudiado), (83, 0, s_pregunta10), (84, 0, s_medico), (85, 0, s_cartero10)]


# ============ 9. POR QUÉ ESCRIBÍAN TAN MAL ============
def s_yaquel(t): im = giro(t, "red", "wine", 5); presentador(im, 0, 80, t, 86, "pillo", 1); pega(im, gira(carta10(("DEAR SIR", "AND RELATIF,", "I NOT KNOWN YU"), 4, 210, 130), 3), 142, 24); return im


son(ini(86), "zas", .6)


def s_errores(t):
    b, c = cuando(87, "En las cartas") - .1, cuando(87, "los errores") - .1
    if t < b: im = pared("navy", "blue").copy(); pega(im, carta10((), 7, 150, 120), 26, 32); cara(im, "reiss", 212, 60, t, None, "susto" if t > ini(87) + .5 else "normal", -1); pega(im, amplia(lupa(18), 2), 96, 70); return im
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["sand"]) for y in range(24, H, 26)]; d.line((36, 0, 36, H), fill=C["blush"], width=2); L = ("CHER MONSIEUR,", "JE SUIS PRISONNIER."); n = int((t - b) * 22); texto(im, 48, 58, L[0][:n], 16, "navy", None); texto(im, 48, 84, L[1][:max(0, n - 14)], 16, "navy", None); d = lapiz(im)
    F = ((48, 58, 64, "SHER"), (128, 58, 128, "MOSIÚ"), (96, 84, 80, "SUI"))
    for k, (x, y, w, s) in enumerate(((48, 58, 64, "SHER"), (128, 58, 128, "MOSIÚ"), (96, 84, 64, "SUI"))):
        t0 = c + .2 + k * .45
        if t > t0: yy = y - 20 if k < 2 else y + 26; d.line((x, y + 8, x + w * cl((t - t0) / .12), y + 8), fill=C["red"], width=4); texto(im, x + 4, yy, s, 16, "red", None); d = lapiz(im)
    q = (t * 2.2) % 1; m = pluma_(); pega(im, m, 250 + 20 * q, 96 + 6 * math.sin(t * 20)); t > c + 1.5 and pega(im, gira(placa("A PROPÓSITO", "white", "wine", t=16), -5), 150, 142); return im


son(ini(87), "zas", .5); son(ini(87) + .5, "pop", .7); son(cuando(87, "En las cartas"), "pluma", .9); [son(cuando(87, "los errores") + .1 + k * .45, "tacha", .9) for k in range(3)]; son(cuando(87, "los errores") + 1.4, "sello", .8)


def s_parecer(t):
    b, c = cuando(88, "Él estaba") - .1, cuando(88, "de que el autor") - .1
    if t < b: im = giro(t, "gold", "orange", 4); cara(im, NEM(3), 132, 66, t, None, "pillo", 0, b=0); k = min(1, rebote(t - ini(88) - .3, .4)) if t > ini(88) + .3 else 0; k and pega(im, gira(amplia(etiqueta("ESPAÑOL", "red"), 2), -6), 100, -60 + 206 * k); return im
    im = giro(t, "gold", "orange", 4); cara(im, "reiss", 20, 66, t, None, "firme", 1); cara(im, NEM(3), 222, 66, t, None, "normal", -1, b=0); s = amplia(etiqueta("ESPAÑOL", "red"), 1); q = t - c; pega(im, amplia(etiqueta("FRANCÉS", "blue"), 1), 246, 150) if q > 0 else None; pega(im, gira(s, 0 if q < 0 else -90 * q), 246, 150 + (0 if q < 0 else 300 * q * q)) if q < .8 else None; q > .1 and pega(im, bandera3(), 300, 20); return im


son(ini(88) + .4, "pop", .9); son(cuando(88, "Él estaba"), "zas", .5); son(cuando(88, "de que el autor"), "papel", .8)


def s_periodista(t):
    b, c = cuando(89, "Lo escribió") - .1, cuando(89, "Los timadores") - .1
    if t < b: im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 89, "pillo", 0); return im
    if t < c: im = oficina9("dusk", "navy", "noche"); im = im.copy(); cara(im, "lector1", 20, 40, t, None, "normal", 1); m = maquina_escribir(1); m = m.resize((int(m.width * 1.3), int(m.height * 1.3)), Image.NEAREST); d = lapiz(im); d.rectangle((0, 162, W, H), fill=C["tan"], outline=C["ink"]); pega(im, m, 196 - m.width // 2 + int(t * 9) % 2, 186 - m.height); pega(im, calendario("AÑO", "1925", 92), 270, 96); return im
    im = pueblo10(t); im = tinte(im, "ink", .25); q = t - c; e = cuando(89, "tire la carta") - .15; cara(im, "copista3", 60, 60, t, None, "normal" if t < e else "firme", 1); d = lapiz(im); d.polygon([(270, 132), (326, 132), (318, 190), (278, 190)], fill=C["slate"], outline=C["ink"]); [d.line((278 + k * 10, 134, 281 + k * 8, 188), fill=C["ink"]) for k in range(5)]; d.rectangle((266, 126, 330, 134), fill=C["grey"], outline=C["ink"])
    if t < e: pega(im, carta10((), 5, 74, 60), 150, 104)
    else:
        u = (t - e) / .5
        if u < 1: pega(im, gira(bolita10(), 400 * u), 160 + 122 * u, 110 - 160 * u * (1 - u) + 6 * u)
    pega(im, placa("LA GENTE LISTA", "ink", "gold"), 64, 24); return im


@lru_cache(None)
def bolita10():
    c = capa(32, 32); d = lapiz(c); d.polygon([(4, 10), (12, 3), (24, 5), (29, 15), (25, 27), (13, 29), (3, 21)], fill=C["cream"], outline=C["ink"]); d.line([(8, 12), (16, 16), (24, 11)], fill=C["tan"]); d.line([(12, 25), (16, 16), (22, 23)], fill=C["tan"]); return contorno(c)


son(ini(89), "zas", .6); [son(cuando(89, "Lo escribió") + k * .13, "tecla", .6) for k in range(16)]; son(cuando(89, "Los timadores"), "zas", .4); son(cuando(89, "tire la carta"), "papel", 1.0); son(cuando(89, "tire la carta") + .35, "golpe", .4)


def s_desean(t): im = giro(t, "mint", "green", 6); cara(im, NEM(3), 132, 66 - 4 * abs(math.sin(t * 6)), t, None, "pillo", 0, ojos=t > ini(90) + .7, b=0); [mira_(im, s, x, y) for s, x, y in ((gira(bolita10(), t * 40), 70, 60 + (t * 60) % 40), (gira(bolita10(), -t * 50), 316, 40 + (t * 70) % 60))]; pega(im, placa("¡BIEN!", "ink", "gold", t=16), 144, 14); return im


son(ini(90), "brillo", .9)


def s_piensalo(t):
    b, c = cuando(91, "pierdes") - .1, cuando(91, "y al final") - .1; im = giro(t, "slate", "navy", 4); cara(im, "lector0", 14, 66, t, None, "firme", 1); cara(im, NEM(3), 250, 66, t, None, "pena" if t > b else "normal", -1, b=0); t > cuando(91, "Si contesta") - .1 and t < b and dice(im, 104, 24, ["¿Y QUÉ BANCO?", "¿Y QUÉ BARCO?"], 14)
    if b < t: n = min(30, 1 + int((t - b) / .05)); pega(im, calendario("DÍA", str(n), 74, 24), 156, 70); [pega(im, carta10((), 2, 34, 22), 170, 156 - k * 4) for k in range(n // 5)]
    t > c and rotulin(im, 192, 14, 130, "GANANCIA", "0 £", "red"); return im


son(cuando(91, "Si contesta"), "pop", .8); [son(cuando(91, "pierdes") + k * .15, "papel", .45) for k in range(10)]; son(cuando(91, "y al final"), "tacha", .9)


LECT = ("tendero0", "lector0", "copista", "lector1", "am0", "copista2", "suizo", "am1", "copista3", "elliot", "tenderoc", "consulf")


def s_embudo(t):
    b = cuando(92, "Quiere") - .1; im = giro(t, "blue", "navy", 3); r = random.Random(3)
    for k in range(12):
        q = LECT[k]; s = reduce((dama if q in DAMAS else retrato)(q), 40, 48).convert("RGBA"); x0, y0 = 112 + (k * 47) % 150, 18 + (k % 3) * 9
        if t < b: x, y = x0, y0 - 90 * (1 - sale(t - ini(92) - k * .08, .4)) - 4 * abs(math.sin(t * 5 + k))
        elif k == 0: x, y = 176, y0
        else: d_ = -1 if x0 < 176 else 1; a = max(0, t - b - (k % 4) * .1); x, y = x0 + d_ * 130 * a, y0 + 10 * a - 8 * abs(math.sin(t * 9 + k))
        pega(im, s, x, y); t > b + .2 and k in (3, 8) and texto(im, x + 20, y - 10, "JA", 8, "gold", centro=True)
    pega(im, embudo10(), 98, 58); pega(im, placa("TODOS", "ink", "cream"), 20, 90) if t < b else pega(im, placa("LOS DESCONFIADOS SE VAN", "white", "wine"), 98, 160); return im


son(ini(92), "caida", .5); son(cuando(92, "Quiere"), "zas", .7); son(cuando(92, "Quiere") + .3, "viva", .4)


def s_mitad(t):
    b = cuando(93, "ya ha hecho") - .1; im = giro(t, "blue", "navy", 3)
    if t < b:
        e = embudo10(); pega(im, e, 98, -46); q = min(1, rebote(t - ini(93) - .2, .5)) if t > ini(93) + .2 else 0; s = reduce(retrato("tendero0"), 70, 82).convert("RGBA"); pega(im, s, 157, 96 + 0 - 60 * (1 - q)) if q else None; pega(im, e.crop((0, 90, 194, 144)), 98, 44) if q < .95 else None; q >= .9 and pega(im, cartera(), 226, 138); q >= .9 and pega(im, carta10(("QUERIDO", "PARIENTE"), 2, 96, 66), 40, 112); return im
    d = lapiz(im); d.rectangle((226, 26, 330, 190), fill=C["ink"], outline=C["gold"], width=3); k = sale(t - b, .5); d.polygon([(226, 26), (226 - 50 * k + 0, 40), (226 - 50 * k, 200), (226, 190)], fill=C["brown"], outline=C["ink"]); cara(im, NEM(3), 224, 60, t, None, "pillo", -1, b=0); cara(im, TEN, 30, 66, t, None, "normal", 1); v = .5 * sale(t - b, .8); d = lapiz(im); d.rectangle((34, 28, 186, 48), fill=C["ink"], outline=C["white"]); d.rectangle((37, 31, 37 + 146 * v, 45), fill=C["mint"]); texto(im, 110, 14, "TRABAJO HECHO: " + str(int(v * 100)) + " %", 8, "white", centro=True); return im


son(ini(93) + .3, "caida", .5); son(ini(93) + .6, "golpe", .8); son(cuando(93, "ya ha hecho"), "cerrojo", .8); son(cuando(93, "ya ha hecho") + .6, "bip", .7)
P += [(86, 0, s_yaquel), (87, 0, s_errores), (88, 0, s_parecer), (89, 0, s_periodista), (90, 0, s_desean), (91, 0, s_piensalo), (92, 0, s_embudo), (93, 0, s_mitad)]


# ============ 10. AVISADOS ============
SUI = lambda b=0, p=False, m=0, g="normal": retrato("suizo", b, p, m, g)


@lru_cache(None)
def _alpes():
    im = cielo_dia().copy(); s = montes(21, "slate", "white", (80, 124)); pega(im, s, -60, 6); d = lapiz(im); d.rectangle((0, 140, W, H), fill=C["mint"]); [d.ellipse((x, 128, x + 120, 200), fill=C["mint"]) for x in range(-30, W, 90)]; d.rectangle((246, 108, 350, 176), fill=C["brown"], outline=C["ink"], width=2); d.polygon([(230, 112), (298, 66), (366, 112)], fill=C["wine"], outline=C["ink"]); [d.rectangle((x, 122, x + 20, 142), fill=C["gold"], outline=C["ink"]) for x in (258, 318)]; d.rectangle((288, 136, 308, 176), fill=C["choco"], outline=C["ink"]); [(d.rectangle((x - 2, 142, x + 22, 146), fill=C["cream"], outline=C["ink"]), [d.ellipse((x + q, 137, x + q + 5, 142), fill=C["red"]) for q in (0, 7, 14)]) for x in (258, 318)]; return im


def s_suizo(t):
    b, c = cuando(94, "Escribió") - .1, cuando(94, "¿Esto es") - .1
    if t < b: im = _alpes().copy(); cara(im, "suizo", 60, 62, t, None, "firme" if t > cuando(94, "Y fue") else "normal", 1 if t < cuando(94, "Y fue") else 0); k = sale(t - ini(94), .4); pega(im, carta10(("QUERIDO", "PARIENTE"), 3, 84, 74), 190, 100 - 0 + 120 * (1 - k)); pega(im, placa("ZÚRICH", "white", "red"), 316, 14); t > cuando(94, "Y fue") and pega(im, placa("PRUDENTE", "ink", "gold", t=16), 40, 34); return im
    im = mapa_europa(("zurich", "barcelona")).copy(); q = cl((t - b) / 1.6); x, y = ruta(im, [EUROPA["zurich"], (196, 134), EUROPA["barcelona"]], q); pega(im, amplia(bandada(int(t * 9)), 1), x - 23, y - 24); texto(im, 236, 112, "ZÚRICH", 8, "wine", "white"); texto(im, 118, 172, "BARCELONA", 8, "wine", "white"); t > c and dice(im, 196, 24, ["¿ESTO ES", "VERDAD?"], 14, t=16); return im


son(ini(94), "papel", .7); son(cuando(94, "Y fue"), "pop", .6); son(cuando(94, "Escribió"), "zas", .5); son(cuando(94, "¿Esto es"), "pop", .8)


def s_estimo(t):
    b = cuando(95, "Es un timo") - .1; im = comisaria10().copy(); cara(im, "poliE", 20, 60, t, None, "firme", 1); pega(im, carta10(("MUY SEÑOR", "NUESTRO:"), 5, 168, 128), 170, 40); t > b and sella(im, "ES UN TIMO", t, b, 256, 112, "red", -8, 16); return im


son(ini(95), "papel", .7); son(cuando(95, "Es un timo"), "sello", 1.3)


def s_semanas(t):
    b, c = cuando(96, "entra") - .1, cuando(96, "Viene") - .1
    if t < b: im = giro(t, "sand", "tan", 4); n = int((t - ini(96)) / .17); L = ("OCTUBRE", "NOVIEMBRE", "DICIEMBRE"); s = calendario(L[min(2, n // 3)], str(3 + n * 7 % 27), 130, 32); s = s.resize((int(s.width * 1.3), int(s.height * 1.3)), Image.NEAREST); mira_(im, s, 192, 92); return im
    im = comisaria10().copy(); d = lapiz(im); q = ve(t, b, b + .8, 420, 250)
    if t > c: cara(im, "suizo", 236, 56, t, None, "pena", -1); cara(im, "poliE", 20, 52, t, None, "normal", 1); d = lapiz(im); d.rectangle((0, 164, 214, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 160, 218, 168), fill=C["tan"], outline=C["ink"]); dice(im, 196, 22, ["¡ME HAN TIMADO!"], 60); return im
    s = figura("suizo", "anda", int(t * 8), True); s = s.resize((int(s.width * 1.5), int(s.height * 1.5)), Image.NEAREST); pega(im, s, q, 190 - s.height); cara(im, "poliE", 20, 52, t, None, "normal", 1); d = lapiz(im); d.rectangle((0, 164, 214, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 160, 218, 168), fill=C["tan"], outline=C["ink"]); return im


[son(ini(96) + k * .17, "papel", .5) for k in range(8)]; pasos(cuando(96, "entra"), cuando(96, "entra") + .8, .2, .7); son(cuando(96, "Viene"), "pop", .9)


def s_leenombre(t):
    im = comisaria10().copy(); q = t > ini(97) + .9; cara(im, "poliE", 30, 58, t, None, "susto" if q else "normal", 1); s = hoja8("DENUNCIA", (("NOMBRE:", "ink"), ("EL SUIZO", "red"), ("DE ZÚRICH", "red")), 140, 116, "navy"); pega(im, s, 200, 34); return im


son(ini(97), "papel", .7); son(ini(97) + .9, "pop", .7)


def s_peroiga(t):
    if t < ini(99) - .08: im = giro(t, "slate", "navy", 6); s = amplia(retrato("poliE", q5(boca(98, t)), False, 0, "firme"), 2); pega(im, s, 72, -20); return im
    im = giro(t, "slate", "navy", 4); cara(im, "poliE", 40, 66, t, 99, "firme", 1); cara(im, "suizo", 224, 66, t, None, "normal", -1, ojos=1 if t > fin(99) - .35 else None); q = min(1, rebote(t - cuando(99, "no le escribí"), .4)) if t > cuando(99, "no le escribí") else 0; s = carta10((), 3, 84, 62); q and (pega(im, s, 150, -70 + 90 * q), sella(im, "ES UN TIMO", t, cuando(99, "no le escribí"), 192, 52, "red", -8, 8)); return im


son(ini(98), "zas", .7); son(cuando(99, "no le escribí"), "papel", .8)


def s_contraelpreso(t):
    b = cuando(100, "la policía") - .1; im = comisaria10().copy(); cara(im, "suizo", 20, 66, t, None, "pillo" if t < b else "normal", 1); pega(im, bocadillo(196, 124, 14, True, True), 156, 8); s = carton("blanco"); s = s.resize((int(s.width * .7), int(s.height * .7)), Image.NEAREST); p = reduce(retrato("poliE", 0, False, 1, "firme"), 84, 98).convert("RGBA"); pega(im, p, 168, 26) if t > b else None; pega(im, s, 256 + (1.5 * math.sin(t * 30) if t > b + .4 else 0), 20); return im


son(ini(100), "pop", .8); son(cuando(100, "la policía"), "silbato", .5)


@lru_cache(None)
def consulado():
    im = Image.new("RGBA", (W, H), C["blue"]); d = lapiz(im); [d.line((x, 0, x, 126), fill=C["navy"]) for x in range(0, W, 14)]; d.rectangle((0, 126, W, H), fill=C["choco"]); d.line((0, 126, W, 126), fill=C["gold"], width=3); d.rectangle((0, 0, W, 5), fill=C["gold"]); d.rectangle((132, 12, 252, 32), fill=C["wine"], outline=C["gold"], width=2); texto(im, 192, 19, "CONSULADO", 8, "gold", None, True); pega(im, bandera3(w=48, h=32), 20, 20); return im


def s_consul(t):
    b, c = cuando(101, "Es un timo") - .1, cuando(101, "Y él") - .1; im = consulado().copy(); cara(im, "touls", 20, 60, t, None, "normal" if t < c else "pillo", 1, ojos=t > c + .6 and t < c + .8 or None); cara(im, "consulf", 244, 60, t, None, "firme", -1, b=.7 * abs(math.sin(t * 10)) if b < t < c else 0)
    t < b and t > cuando(101, "preguntó") - .1 and dice(im, 120, 40, ["¿ES VERDAD?"], 14); b < t < c and dice(im, 160, 40, ["ES UN TIMO."], 80); t > c and dice(im, 116, 34, ["YA. YA", "ENTIENDO..."], 14); return im


son(ini(101), "zas", .4); son(cuando(101, "preguntó"), "pop", .7); son(cuando(101, "Es un timo"), "pop", .8); son(cuando(101, "Y él"), "brillo", .6)


@lru_cache(None)
def ristra():
    c = capa(110, 60); d = lapiz(c); [(d.ellipse((x - 7, y - 6, x + 7, y + 8), fill=C["white"], outline=C["mag"]), d.line((x, y - 6, x, y + 6), fill=C["ice"])) for k in range(11) for x, y in ((55 - 46 * math.cos(math.pi * k / 10), 8 + 40 * math.sin(math.pi * k / 10)),)]; return contorno(c)


def s_enelajo(t):
    im = tinte(consulado(), "ink", .5); q = sale(t - ini(102), .5); s = silueta(retrato("elegante"), "ink", "wine"); s = s.resize((int(s.width * 1.7), int(s.height * 1.7)), Image.NEAREST); pega(im, s, 92, 186 - s.height + 150 * (1 - q)); cara(im, "consulf", 132, 66, t, None, "pillo", 0); k = min(1, rebote(t - cuando(102, "en el ajo") + .1, .4)) if t > cuando(102, "en el ajo") - .1 else 0; k and pega(im, ristra(), 137, -60 + 204 * k); return im


son(ini(102), "trueno", .7); son(cuando(102, "en el ajo"), "pop", .8)


def s_vendio(t):
    im = auteuil().copy(); t > ini(103) + .5 and pega(im, gira(sello("VENDIDA", "red", 16, 0), -8), 220, 90); b = cuando(103, "para pagar") - .1; x = ve(t, ini(103), fin(103), 150, 60); s = figura("touls", "anda", int(t * 8), True); pega(im, s, x, 194 - s.height); pega(im, saco8("", 1), x - 12, 150); return im


son(ini(103) + .5, "sello", 1.0); pasos(ini(103), fin(103), .24, .5)


def s_devuelve(t):
    b, c = cuando(104, "con un policía") - .1, cuando(104, "y tuvieron") - .1
    if t < c:
        im = _barna().copy(); s = figura("touls", "pie", 0); s = s.resize((int(s.width * 1.4), int(s.height * 1.4)), Image.NEAREST); pega(im, s, 40, 192 - s.height); pega(im, saco8("", 1), 74, 150); x = ve(t, ini(104), ini(104) + 1.2, 400, 170); f = figura("consulf", "anda" if x > 172 else "pie", int(t * 8), True); f = f.resize((int(f.width * 1.4), int(f.height * 1.4)), Image.NEAREST); pega(im, f, x, 192 - f.height)
        if t > b: x2 = ve(t, b, b + .7, 400, 244); g = figura("poliE", "anda" if x2 > 246 else "pie", int(t * 8), True); g = g.resize((int(g.width * 1.4), int(g.height * 1.4)), Image.NEAREST); pega(im, g, x2, 192 - g.height)
        return im
    q = cl((t - c) / (fin(104) - c)); im = frontera10(t, min(1, 3 * q)); x = 250 - 150 * q; [pega(im, figura(n, "anda", int(t * 9) + k, True), x + dx, 196 - 66) for k, (n, dx) in enumerate((("poliE", 66), ("consulf", 38)))]; s = figura("touls", "pie", 0, False); pega(im, gira(s, 14), x - 6, 194 - 68); return im


pasos(ini(104), ini(104) + 1.2, .22, .6); son(cuando(104, "con un policía"), "silbato", .7); son(cuando(104, "y tuvieron"), "zas", .7); pasos(cuando(104, "y tuvieron"), fin(104), .2, .6)


def s_sivolvia(t):
    b = cuando(105, "el detenido") - .1; im = frontera10(t, 0); im = tinte(im, "ink", .15); cara(im, "poliE", 224, 58, t, None, "firme", -1, b=.6 * abs(math.sin(t * 10))); cara(im, "touls", 30, 66, t, None, "susto" if t > b else "pena", 1); k = min(1, rebote(t - b, .35)) if t > b else 0; k and pega(im, amplia(esposas(), 2), 136, -60 + 144 * k); return im


son(ini(105), "zas", .4); son(cuando(105, "el detenido"), "llaves", 1.0)


def s_hubieraunpreso(t):
    im = celda().copy(); s = carton("touls"); k = min(1, rebote(t - ini(106), .4)); pega(im, s, 192 - s.width // 2, 184 - s.height * k); rejas(im); t > ini(106) + .9 and pega(im, placa("RESERVADO", "white", "wine", t=16), 118, 20); return im


son(ini(106), "cerrojo", .9); son(ini(106) + .9, "pop", .7)
P += [(94, 0, s_suizo), (95, 0, s_estimo), (96, 0, s_semanas), (97, 0, s_leenombre), (98, 0, s_peroiga), (100, 0, s_contraelpreso), (101, 0, s_consul), (102, 0, s_enelajo), (103, 0, s_vendio), (104, 0, s_devuelve), (105, 0, s_sivolvia), (106, 0, s_hubieraunpreso)]


# ============ 11. LA SOBRINA DE VALLADOLID ============
g14 = lambda s, k=1.4: s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST)


def s_ingles10(t):
    b, c = cuando(107, "Él no") - .1, cuando(107, "Muy bien") - .1
    if t < c: im = giro(t, "green", "pine", 4); cara(im, "ingles10", 60, 66, t, None, "firme" if t > b else "pillo", 1 if t < b else 0); t < b and pega(im, placa("A LO SEGURO", "ink", "gold", t=16), 150, 28); t > b and (pega(im, dedo10(), 196, 74), pega(im, foto10(COM, 86, 108, sepia=False), 266, 34)); return im
    im = mapa_europa(("valladolid",)).copy(); q = cl((t - c) / 1.0); x, y = ruta(im, [EUROPA["londres"], (112, 100), EUROPA["valladolid"]], q); pega(im, reduce(retrato("ingles10"), 30, 36).convert("RGBA"), x - 15, y - 30); k = t - cuando(107, "En Valladolid"); k > 0 and pega(im, placa("VALLADOLID", "white", "wine", t=16), 118, 140); return im


son(ini(107), "zas", .5); son(cuando(107, "Él no"), "pop", .8); son(cuando(107, "Muy bien"), "zas", .4); son(cuando(107, "En Valladolid"), "sello", .7)


def s_esquina(t):
    b = cuando(108, "a tal hora") - .1; im = soportales(t, 5.0); x = ve(t, ini(108), b, -30, 60); s = g14(figura("ingles10", "anda" if x < 60 else "pie", int(t * 8))); pega(im, s, x, 196 - s.height)
    if t > b: k = min(1, rebote(t - b, .35)); mira_(im, reloj(34, 5.0), 300, 70 - 130 * (1 - k))
    return im


pasos(ini(108), ini(108) + .8, .22, .6); son(cuando(108, "a tal hora"), "campana", 1.0)


def s_alliestaban(t):
    b, c = cuando(109, "Un señor") - .1, cuando(109, "Aquí tiene") - .1; im = soportales(t)
    if t < c:
        s = g14(figura("ingles10", "pie", 0)); pega(im, s, 60, 196 - s.height); e = g14(figura("elegante", "pie", 0, True)); t > b and pega(im, e, 196, 196 - e.height); m = g14(moza("pie", 0, True)); t > cuando(109, "y una") - .1 and pega(im, m, 256, 196 - m.height); return im
    im = tinte(im, "ink", .25); cara(im, "ingles10", 0, 66, t, None, "normal", 1 if int(t * 2) % 2 else 0); pega(im, foto10(COM, 60, 74, sepia=False), 118, 100); cara(im, "moza", 176, 66, t, None, "normal", 0); cara(im, "elegante", 272, 66, t, None, "pillo", -1); pega(im, placa("LA SEÑORITA", "ink", "gold"), 190, 34); t > c + .9 and texto(im, 150, 62, "¿?", 24, "white", centro=True); return im


son(cuando(109, "Un señor"), "pop", .7); son(cuando(109, "y una"), "pop", .7); son(cuando(109, "Aquí tiene"), "zas", .4); son(cuando(109, "Aquí tiene") + .9, "pop", .6)


def s_billetes(t):
    b = cuando(110, "y el señor") - .1; im = soportales(t); s = g14(figura("ingles10", "pie", 0)); pega(im, s, 60, 196 - s.height); m = g14(moza("pie", 0, True)); pega(im, m, 150, 196 - m.height); q = cl((t - b) / 1.1)
    if t < b: e = g14(figura("elegante", "pie", 0, True)); pega(im, e, 216, 196 - e.height); vuelan(im, libra(), t, ini(110), (100, 150), (230, 140), 8, .16, 60, .5, 30); return im
    if q < 1: k = 1.4 - .7 * q; e = figura("elegante", "anda", int(t * 12)); e = e.resize((int(e.width * k), int(e.height * k)), Image.NEAREST); pega(im, e, 216 + 54 * min(1, q * 1.4), 196 - 40 * q - e.height)
    a = np.array(_soportales()); m2 = capa(W, H); 1.1 < t - b < 1.9 and humo(im, 292, 130, t - b - 1.1); return im


from valencia import _soportales
[son(ini(110) + .1 + k * .16, "papel", .6) for k in range(7)]; son(cuando(110, "y el señor"), "zas", 1.0); pasos(cuando(110, "y el señor"), cuando(110, "y el señor") + 1.1, .13, .6)


def s_noentiende(t):
    b = cuando(111, "No entiende") - .1; im = soportales(t); im = tinte(im, "ink", .2); cara(im, "moza", 200, 60, t, None, "normal", -1 if t < b else 0); cara(im, "ingles10", 24, 60, t, None, "pillo", 1); t > b and texto(im, 260, 28, "¿...?", 24, "white", centro=True); return im


son(cuando(111, "No entiende"), "pop", .7)


def s_fonda(t):
    b, c = cuando(112, "y ese señor") - .1, cuando(112, "Así que") - .1
    if t < c:
        im = cocina10(t); cara(im, "moza", 40, 58, t, None, "normal", 1 if t > b else 0); d = lapiz(im); d.rectangle((0, 172, W, H), fill=C["tan"], outline=C["ink"]); [d.ellipse((40 + k * 14, 164 - k % 2 * 3, 52 + k * 14, 175 - k % 2 * 3), fill=C["white"], outline=C["mag"]) for k in range(9)]
        if t > b: cara(im, "elegante", 210, 58, t, None, "pillo", -1); d = lapiz(im); dice(im, 156, 10, ["¿ME ACOMPAÑA", "UN MOMENTITO?"], 70)
        else: pega(im, placa("LA FONDA", "white", "wine", t=16), 236, 14)
        return im
    im = soportales(t, 5.2); s = g14(figura("ingles10", "pie", 0)); pega(im, s, 60, 196 - s.height); x = ve(t, c + .3, fin(112) + .2, 160, 330); m = g14(moza("anda" if t > c + .3 else "pie", int(t * 9))); pega(im, m, x, 196 - m.height); t < c + 1.4 and dice(im, x - 40, 78, ["PUES NADA."], 60); return im


son(ini(112), "tecla", .5); [son(ini(112) + k * .28, "tecla", .5) for k in range(6)]; son(cuando(112, "y ese señor"), "pop", .7); son(cuando(112, "Así que"), "zas", .5); pasos(cuando(112, "Así que") + .3, fin(112), .2, .6)


def s_detras(t):
    im = calle10(t); q = t - ini(113); m = g14(moza("anda", int(t * 12))); pega(im, m, 150 + 70 * q, 194 - m.height); s = g14(figura("ingles10", "anda", int(t * 13))); pega(im, s, -20 + 90 * q, 194 - s.height); pega(im, maleta().resize((40, 32), Image.NEAREST), 20 + 90 * q, 156); q > .4 and dice(im, 30 + 80 * q, 64, ["MISS!", "MISS!"], 14); return im


@lru_cache(None)
def _calle10():
    im = cielo_dia().copy(); pega(im, casas(52, 500, 150, "dia", (90, 130)), 0, 32); d = lapiz(im); d.rectangle((0, 180, W, H), fill=C["grey"]); [d.line((x, y, x + 9, y), fill=C["slate"]) for x, y in ((k * 43 % W, 184 + k * 7 % 30) for k in range(60))]; return im


def calle10(t): return _calle10().copy()


pasos(ini(113), fin(113), .12, .7); son(ini(113) + .4, "pop", .8)


def s_dueno(t):
    b = cuando(114, "se encuentra") - .1; im = cocina10(t); pega(im, reduce(dama("moza", 0, parpadeo(t), 0), 72, 84).convert("RGBA"), 166, 88); d = lapiz(im); d.rectangle((150, 160, 262, 170), fill=C["tan"], outline=C["ink"]); d.rectangle((156, 170, 256, 200), fill=C["brown"], outline=C["ink"]); [d.ellipse((160 + k * 13, 152, 171 + k * 13, 162), fill=C["white"], outline=C["mag"]) for k in range(7)]
    k = sale(t - ini(114), .4); cara(im, FON, -8 - 120 * (1 - k), 66, t, None, "susto" if t > b + .4 else "normal", 1); t > b and (cara(im, "ingles10", 262 + 3 * math.sin(t * 24), 66, t, None, "pena", -1, b=abs(math.sin(t * 13))), sudor(im, 254, 96, t)); return im


FON = lambda b=0, p=False, m=0, g="normal": fondista(b, p, m, g)
son(ini(114), "cerrojo", .7); son(cuando(114, "se encuentra"), "zas", .8)


def s_explica(t):
    b, c = cuando(115, "que esa joven") - .1, cuando(115, "Y una gran") - .1; im = cocina10(t)
    if t < b or t > c: cara(im, "ingles10", 140 + 2 * math.sin(t * 20), 66, t, None, "firme" if t < b else "pillo", 0, b=abs(math.sin(t * 12))); s = ["SHE IS", "MY NIECE!"] if t < b else ["AND VERY,", "VERY RICH!"]; dice(im, 206, 12, s, 14, t=16); return im
    cara(im, "moza", 100, 50, t, None, "firme", 0, ojos=1); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["tan"], outline=C["ink"]); a = abs(math.sin(t * 13)); [d.ellipse((60 + k * 15, 150 + k % 2 * 5, 73 + k * 15, 163 + k % 2 * 5), fill=C["white"], outline=C["mag"]) for k in range(5)]; [d.rectangle((210 + k * 9, 160 + k % 3 * 3, 215 + k * 9, 164 + k % 3 * 3), fill=C["white"], outline=C["ink"]) for k in range(12)]; d = lapiz(im); y = 150 - 22 * a; d.polygon([(160, y), (206, y - 4), (206, y + 10), (160, y + 12)], fill=C["ice"], outline=C["ink"]); d.rectangle((206, y - 4, 230, y + 5), fill=C["choco"], outline=C["ink"]); t > cuando(115, "es su sobrina") - .1 and pega(im, placa("LA SOBRINA", "white", "wine", t=16), 206, 40); return im


son(ini(115), "pop", .8); [son(cuando(115, "que esa joven") + k * .24, "tecla", .8) for k in range(11)]; son(cuando(115, "Y una gran"), "pop", .8)


@lru_cache(None)
def menu10():
    return hoja8("MENÚ DEL DÍA", (("SOPA DE AJO", "ink"), ("AJO ARRIERO", "ink"), ("AJO BLANCO", "ink"), ("FLAN", "wine")), 140, 104, "wine")


def s_nipalabra(t):
    b = cuando(116, "no entendió") - .1; im = cocina10(t); cara(im, FON, 60, 58, t, None, "pillo" if t > b else "normal", 1); q = min(1, rebote(t - b, .4)) if t > b else 0; q and pega(im, menu10(), 200, -110 + 146 * q); t < b and dice(im, 150, 40, ["¿MESA PARA", "UNO?"], 14); return im


son(ini(116), "pop", .7); son(cuando(116, "no entendió"), "papel", .9)
P += [(107, 0, s_ingles10), (108, 0, s_esquina), (109, 0, s_alliestaban), (110, 0, s_billetes), (111, 0, s_noentiende), (112, 0, s_fonda), (113, 0, s_detras), (114, 0, s_dueno), (115, 0, s_explica), (116, 0, s_nipalabra)]


# ============ 12. EL SILENCIO ============
def s_version(t):
    b = cuando(117, "El preso ya") - .1; im = _escena().copy(); q = cl((t - b) / .5) if t > b else 0; k = abs(math.cos(q * math.pi)); s = carton("blanco" if q < .5 else "banq10"); w = max(4, int(s.width * k)); s = s.resize((w, s.height), Image.NEAREST); pega(im, s, 192 - w // 2, 178 - s.height); teatrillo10(im, t); t < b and pega(im, placa("VERSIÓN 2", "ink", "gold"), 44, 60); return im


son(ini(117), "telon", .8); son(cuando(117, "El preso ya"), "zas", .8)


@lru_cache(None)
def colchon10(k=0):
    c = capa(240, 74); d = lapiz(c); d.rounded_rectangle((2, 14, 236, 70), 12, fill=C["cream"], outline=C["ink"], width=2); [d.line((x, 16, x, 68), fill=C["sky"], width=4) for x in range(20, 230, 20)]; d.polygon([(70, 14), (170, 14), (150, 34), (90, 34)], fill=C["ink"]); return c


def s_quebrado(t):
    b = cuando(118, "y había") - .1
    if t < b: im = londres(t, 0); s = amplia(banquito8("cream", "sand", "BANCO"), 1); s = s.resize((int(s.width * 1.9), int(s.height * 1.9)), Image.NEAREST); pega(im, s, 186, 190 - s.height); cara(im, "banq10", 30, 66, t, None, "pena", 1); q = cuando(118, "quebrado") - .15; t > q and sella(im, "QUIEBRA", t, q, 270, 96, "red", -10); return im
    im = pared("dusk", "navy").copy(); cara(im, "banq10", 132, 34, t, None, "pillo", 1 if int(t * 2) % 2 else -1); pega(im, colchon10(), 72, 126); vuelan(im, fajo(3), t, b, (60, 60), (192, 146), 14, .17, 40, .45, 20); im2 = im; t > cuando(118, "para no pagar") - .1 and pega(im, placa("A NADIE", "white", "wine", t=16), 252, 28); return im


son(ini(118), "zas", .4); son(cuando(118, "quebrado"), "sello", 1.0); [son(cuando(118, "y había") + .3 + k * .17, "papel", .5) for k in range(12)]


def s_complice(t):
    b = cuando(119, "eras") - .1; im = giro(t, "red" if t > b else "tan", "wine" if t > b else "brown", 4); cara(im, "banq10", 20, 66, t, None, "pillo", 1); cara(im, TEN, 236, 66, t, None, "susto" if t > b else "normal", -1); t > b and pega(im, gira(placa("CÓMPLICE", "white", "red", t=16), 5), 214, 26); return im


son(cuando(119, "eras"), "sirena", .5); son(cuando(119, "eras"), "sello", .8)


@lru_cache(None)
def media(k):
    """Media denuncia rota."""
    s = hoja8("DENUNCIA", (("YO...", "ink"),), 150, 124, "navy"); m = Image.new("L", s.size, 0); d = lapiz(m); r = random.Random(4); P_ = [(75 + r.randint(-6, 6), y) for y in range(0, s.height + 8, 8)]; d.polygon(([(0, 0)] if k == 0 else [(s.width, 0)]) + P_ + ([(0, s.height)] if k == 0 else [(s.width, s.height)]), fill=255); c = capa(*s.size); c.paste(s, (0, 0), m); return c


def s_denuncia(t):
    b, c = cuando(120, "Para denunciar") - .1, cuando(120, "en qué te") - .1
    if t < b: im = giro(t, "red", "wine", 5); presentador(im, 132, 72, t, 120, "normal", 0); return im
    im = tiendita(t); im = tinte(im, "ink", .3); cara(im, TEN, 222, 40, t, None, "normal" if t < c else "pena", -1); e = c + .8
    if t < e: pega(im, hoja8("DENUNCIA", (("YO...", "ink"),), 150, 124, "navy"), 44, 26); q = (t * 1.6) % 1; t < c and pega(im, pluma_(), 100 + 40 * q, 50 + 4 * math.sin(t * 22)); d = lapiz(im); [_mano(d, 58, 78 + k * 12, 110 - k * 8, "navy", k) for k in range(min(5, int((t - b) * 2.4)))]
    else: q = t - e; pega(im, gira(media(0), 20 * q), 44 - 60 * q, 26 + 160 * q * q); pega(im, gira(media(1), -20 * q), 44 + 60 * q, 26 + 160 * q * q)
    mostrador10(im, 176); return im


son(ini(120), "zas", .6); [son(cuando(120, "Para denunciar") + k * .4, "pluma", .7) for k in range(4)]; son(cuando(120, "en qué te") + .8, "tacha", 1.1)


def s_multa(t):
    b, c = cuando(121, "Y escribir") - .1, cuando(121, "Una multa") - .1; im = comisaria10().copy()
    if t < b: cara(im, "poliE", 132, 58, t, None, "normal", 0, b=.5 * abs(math.sin(t * 10))); dice(im, 226, 34, ["¿Y USTED", "QUÉ HACÍA?"], 14); return im
    im = giro(t, "slate", "navy", 4); cara(im, NEM(3), 20, 66, t, None, "pillo", 1, b=0); pega(im, carta10(("QUERIDO", "PARIENTE"), 4, 110, 90), 150, 60); t > c and pega(im, gira(hoja8("MULTA", (("25 PTAS.", "red"),), 104, 62, "slate"), 6), 262, 40 + 0); return im


son(ini(121), "zas", .4); son(ini(121) + .4, "pop", .6); son(cuando(121, "Y escribir"), "papel", .7); son(cuando(121, "Una multa"), "moneda", .8)


def s_enlamano(t):
    im = Image.new("RGBA", (W, H), C["navy"]); cara(im, NEM(3), 132, 66, t, None, "susto" if t > ini(122) + .6 else "pillo", 0, b=0); [pega(im, gira(libra(1), a), 236 + k * 7, 118 - k * 4) for k, a in enumerate((20, 5, -10))]; t < ini(122) + .5 and None; im = luz(im, 222, 118, 104 if t > ini(122) + .5 else 30, "ink", 20); t > ini(122) + .5 and pega(im, placa("¡AHORA!", "white", "red", t=16), 20, 24); return im


son(ini(122) + .5, "flash", 1.1); son(ini(122) + .5, "silbato", .7)


def s_carteles(t):
    b = cuando(123, "Pero estaban") - .1
    if t < b: im = anden(t, 420, 0); k = min(1, rebote(t - cuando(123, "pusieron") + .2, .4)) if t > cuando(123, "pusieron") - .2 else 0; d = lapiz(im); k and pega(im, aviso3(), 116, -150 + 172 * k); d = lapiz(im); [pega(im, s, x, 190 - s.height) for s, x in ((figura("ingles10", "pie"), 40), (figura("consulf", "pie", 0, True), 300))]; return im
    im = mapa_europa().copy(); r = random.Random(2)
    for k, (x, y) in enumerate(((96, 150), (120, 158), (86, 176), (110, 184), (134, 172), (148, 160))): t > b + k * .1 and pega(im, reduce(aviso3(), 24, 22).convert("RGBA"), x - 12, y - 18)
    [pega(im, bandada(int(t * 8) + k), x + 14 * ((t - b) % 3) * 1.0, y - 10 * (t - b)) for k, (x, y) in enumerate(((150, 90), (190, 74), (230, 96), (160, 60), (250, 60)))]; return im


son(ini(123), "tren", .5); son(cuando(123, "pusieron"), "golpe", .8); [son(cuando(123, "Pero estaban") + k * .1, "tecla", .7) for k in range(6)]


def s_yahabias(t):
    im = anden(t, 420, 0); s = aviso3(); pega(im, s, 192 - s.width // 2, 8)
    for k, (a, b, c) in enumerate((("tan", "brown", "choco"), ("green", "pine", "tan"), ("slate", "coal", "ice"), ("wine", "choco", "ink"))): x = 6 + k * 96; s = espalda9(a, b, c, k % 2); pega(im, s, x, 116); pega(im, maleta().resize((40, 32), Image.NEAREST), x + 52, 184 - 14)
    t > ini(124) + 1.1 and dice(im, 214, 86, ["VAYA."], 14); return im


son(ini(124) + 1.1, "pop", .7); son(ini(124), "silbato", .4)


@lru_cache(None)
def _salida10():
    im = cielo("noche").copy(); pega(im, casas(61, W, 150, "noche", (80, 120)), 0, 28); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["coal"]); [d.line((x, y, x + 9, y), fill=C["ink"]) for x, y in ((k * 43 % W, 180 + k * 7 % 32) for k in range(60))]; return im


def s_toulouse(t):
    b = cuando(125, "En 1924") - .1; im = _salida10().copy(); f = farola(); pega(im, f, 60, 180 - f.height); pega(im, f, 300, 180 - f.height)
    if t > b: x = 90 + 20 * (t - b); s = g14(figura("lector0" if "lector0" in FIGURAS else "consulf", "anda", int(t * 4))); pega(im, silueta(s, "ink", "slate"), x, 194 - s.height); pega(im, placa("TOULOUSE, 1924", "cream", "ink"), 14, 14); t > cuando(125, "treinta") - .1 and pega(im, placa("32.000 FRANCOS", "gold", "ink"), 14, 34)
    return im


son(cuando(125, "En 1924"), "campana", .5); pasos(cuando(125, "En 1924"), fin(125), .5, .5)


def s_cartera(t):
    b, c = cuando(126, "en un rincón") - .1, cuando(126, "Quedaban") - .1; im = jardin10().copy(); q = 0
    if t < b: return im
    im = jardin10().crop((0, 108, 192, H)).resize((W, H), Image.NEAREST); s = cartera(); pega(im, s.resize((int(s.width * 1.6), int(s.height * 1.6)), Image.NEAREST), 130, 100); r = random.Random(8); d = lapiz(im); [d.line((x, y, x + r.choice((-5, 5)), y - 16), fill=C[r.choice(("green", "pine"))], width=3) for x, y in ((r.randrange(110, 270), r.randrange(168, 184)) for _ in range(26))]; im = luz(im, 188, 132, 78, "ink", 90); t > c and pega(im, placa("3.000 FRANCOS", "gold", "ink"), 14, 14); return im


son(cuando(126, "en un rincón"), "paso", .7)


def s_nolohallan(t):
    b = cuando(127, "Que lo habían") - .1; im = jardin10().copy()
    if t < b: x1, x2 = 40 + 26 * math.sin(t * .8), 150 + 30 * math.sin(t * .7 + 2); [pega(im, silueta(figura("gendarme", "pie", 0, k == 1), "ink", "slate"), x, 196 - 66) for k, x in enumerate((x1, x2))]; a = np.array(im); yy, xx = np.mgrid[:H, :W]; m = np.zeros((H, W), bool); [m.__ior__(((xx - (x + dx)) / 26.0) ** 2 + ((yy - 186) / 10.0) ** 2 < 1) for x, dx in ((x1, 60), (x2, -10))]; m &= (xx + yy) % 2 == 0; a[m] = C["gold"]; return Image.fromarray(a)
    im = pared("navy", "ink").copy(); d = lapiz(im); d.rectangle((40, 40, 130, 126), fill=C["ink"], outline=C["brown"], width=3); im.paste(cielo("noche").crop((0, 0, 84, 80)).convert("RGB"), (44, 44)); d = lapiz(im); d.line((87, 44, 87, 123), fill=C["brown"], width=3); d.rectangle((230, 60, 300, 64), fill=C["brown"]); [d.line((x, 64, x, 72), fill=C["gold"], width=2) for x in (242, 266, 290)]; d.rectangle((150, 150, 330, 158), fill=C["brown"], outline=C["ink"]); pega(im, silla10(False), 196, 88); d = lapiz(im); d.rectangle((140, 160, 344, 168), fill=C["tan"], outline=C["ink"]); d.ellipse((214, 154, 262, 164), fill=C["ice"], outline=C["ink"]); return luz(im, 236, 130, 90, "ink", 90)


def s_noseatrevia(t):
    im = jardin10().copy(); s = silueta(figura("lector0" if "lector0" in FIGURAS else "consulf", "pie", 0), "ink", "slate"); pega(im, s, 60, 200 - 66); return im


def s_nosabemos(t): im = jardin10().copy(); q = cl((t - ini(129)) / 1.8); return luz(im, 248, 82, 150 - 118 * q, "ink", 60 - 40 * q)


P += [(117, 0, s_version), (118, 0, s_quebrado), (119, 0, s_complice), (120, 0, s_denuncia), (121, 0, s_multa), (122, 0, s_enlamano), (123, 0, s_carteles), (124, 0, s_yahabias), (125, 0, s_toulouse), (126, 0, s_cartera), (127, 0, s_nolohallan), (128, 0, s_noseatrevia), (129, 0, s_nosabemos)]


# ============ 13. LA ÚLTIMA PALABRA ============
def s_devolvieron(t): im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 130, "pillo", 0, t > fin(130) - .4); return im


son(ini(130), "zas", .9)


def s_tranchard(t):
    b, c = cuando(131, "Un francés") - .1, cuando(131, "y se huele") - .1
    if t < b: im = calle10(t); entra(im, placa("MADRID, 1899", "ink", "cream", t=16), t, ini(131), 14, 14, -220); s = g14(figura("tranchard", "anda", int(t * 8))); pega(im, s, 60 + 50 * (t - ini(131)), 194 - s.height); return im
    im = tinte(calle10(t), "ink", .3); cara(im, "tranchard", 50, 60, t, None, "normal" if t < c else "firme", 1); pega(im, placa("SEÑOR TRANCHARD", "white", "navy"), 40, 24); d = lapiz(im); pega(im, carta10(("QUERIDO", "PARIENTE"), 4, 100, 86), 226, 70)
    if t > c: [d.line([(200 + k * 14 + 4 * math.sin(y * .22 + t * 7), y) for y in range(60, 116, 3)], fill=C["mint"], width=3) for k in range(3)]; pega(im, gira(pez("slate", "grey", True), 8), 238, 108); pega(im, placa("HUELE A TIMO", "white", "wine"), 222, 44)
    return im


son(ini(131), "zas", .5); pasos(ini(131), cuando(131, "Un francés"), .24, .5); son(cuando(131, "Un francés"), "pop", .6); son(cuando(131, "y se huele"), "burbujas", .8)


def s_invita(t):
    b = cuando(132, "En el café") - .1; im = _cafe10().copy()
    if t < b: im = giro(t, "wine", "ink", 5); cara(im, "tranchard", 20, 66, t, None, "pillo", 1); s = hoja8("INVITACIÓN", (("CENA PARA 2", "ink"), ("PAGO YO", "wine")), 170, 84, "gold"); pega(im, gira(s, -4), 170, 50); return im
    cara(im, "tranchard", 26, 36, t, None, "pillo", 1); mesa_cafe(im, t); return im


son(ini(132), "papel", .8); son(cuando(132, "En el café"), "cuerda", .7)


def s_gallo(t):
    b, c, e = cuando(133, "Y en vez") - .1, cuando(133, "llega") - .1, cuando(133, "Lo llamaban") - .1; im = _cafe10().copy(); cara(im, "tranchard", 26, 36, t, None, "pillo", 1); cara(im, "gallo", 232, 36, t, None, "pillo" if t < c else "susto", -1); d = lapiz(im); t < c + .3 and d.polygon([(278, 140), (306, 140), (312, 166), (292, 172), (272, 166)], fill=C["white"], outline=C["ink"]); t < b and [pega(im, carta10((), 2, 24, 30), x, y) for x, y in ((236, 118), (322, 120))]
    mesa_cafe(im, t)
    if t > b and t < e: k = sale(t - b, .5); q = figura("poliE", "pie", 0); cara(im, "poliE", 132, 26 + 150 * (1 - k), t, None, "firme" if t > c else "normal", 1); mesa_cafe(im, t); d = lapiz(im); y = 142; t < c + .1 and (d.ellipse((172, y, 248, y + 10), fill=C["ice"], outline=C["ink"]), d.pieslice((178, y - 26, 242, y + 34), 180, 360, fill=C["grey"], outline=C["ink"])); t > c + .1 and pega(im, amplia(esposas(), 2), 156, 118)
    if t > e: pega(im, amplia(esposas(), 2), 238, 146); pega(im, placa("EL GALLO", "ink", "gold", t=16), 214, 14 + 10); [pega(im, carta10((), 2, 26, 32), x, y) for x, y in ((180, 170), (212, 176), (150, 178))]
    return im


son(ini(133), "campana", .5); son(cuando(133, "llega"), "silbato", .9); son(cuando(133, "llega") + .2, "llaves", 1.0); son(cuando(133, "Lo llamaban"), "pop", .8)


def s_juro(t): im = giro(t, "wine", "ink", 5); cara(im, "gallo", 240, 66, t, None, "susto", -1, b=.7 * abs(math.sin(t * 12))); cara(im, "tranchard", 14, 66, t, None, "pillo", 1); [pega(im, gira(carta10((), 3, 50, 44), g), x, y) for x, y, g in ((140, 60, 10), (168, 92, -12), (138, 118, 4))]; dice(im, 196, 20, ["¡SON SUYOS!"], 60); return im


son(ini(134), "pop", .9)


def s_elliot(t):
    b, c = cuando(135, "El señor") - .1, cuando(135, "y se conoce") - .1
    if t < b: im = londres(t, 20 * (t - ini(135)) / 2 + 10); d = lapiz(im); d.rectangle((60, 40, 66, 190), fill=C["ink"]); d.rectangle((20, 40, 150, 45), fill=C["ink"]); x = 100 + 20 * math.sin(t); d.line((x, 45, x, 96), fill=C["ink"]); d.rectangle((x - 16, 96, x + 16, 108), fill=C["orange"], outline=C["ink"]); entra(im, placa("LONDRES, 1932", "ink", "cream", t=16), t, ini(135), 150, 14, 260); return im
    im = _obra10().copy(); cara(im, "elliot", 60, 44, t, None, "normal" if t < c else "pillo", 0); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["tan"], outline=C["ink"]); d.polygon([(210, 176), (330, 176), (344, 204), (198, 204)], fill=C["blue"], outline=C["ink"]); [d.line((214 + k * 20, 178, 206 + k * 24, 202), fill=C["sky"]) for k in range(6)]; pega(im, placa("SEÑOR ELLIOT", "ink", "cream"), 20, 20); t > c and dice(im, 160, 62, ["UN CORONEL,", "UNA NIÑA, UN BAÚL..."], 14); return im


son(ini(135), "maza", .5); son(cuando(135, "El señor"), "zas", .5); son(cuando(135, "y se conoce"), "pop", .7)


def s_legracia(t):
    b, c, e = cuando(136, "Así que") - .1, cuando(136, "Le muere") - .1, cuando(136, "Le escribe") - .1; im = _obra10().copy()
    if t < b: cara(im, "elliot", 132, 44, t, None, "pillo", 0, b=.6 * abs(math.sin(t * 11))); dice(im, 226, 50, ["JE, JE."], 14); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["tan"], outline=C["ink"]); return im
    if t < c: im = escritorio().copy(); k = cl((t - b) / 1.0); pega(im, carta10(("¡POBRE", "PARIENTE MÍO!"), 1 + int(5 * k), 200, 140, "blue"), 88, 24); pega(im, pluma_(), 120 + 130 * ((k * 5) % 1), 40 + 14 * int(k * 5)); return im
    cara(im, "elliot", 20, 44, t, None, "pillo", 1); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["tan"], outline=C["ink"]); s = carton("blanco"); s = s.resize((int(s.width * .8), int(s.height * .8)), Image.NEAREST); cae_carton(im, s, t, c + .3, 214, 176); 0
    if t > e: q = carton(CAP); q = q.resize((int(q.width * .8), int(q.height * .8)), Image.NEAREST); k = min(1, rebote(t - e, .35)); pega(im, q, 312 - q.width // 2, 176 - q.height * k); d = lapiz(im); d.rectangle((200, 176, W, H), fill=C["tan"])
    return im


son(ini(136), "pop", .6); son(cuando(136, "Así que"), "pluma", .9); son(cuando(136, "Le muere") + .6, "golpe", .9); son(cuando(136, "Le escribe"), "pop", .8)


def s_apenado(t):
    b = cuando(137, "Hasta que") - .1; im = _obra10().copy(); cara(im, "elliot", 60, 44, t, None, "pena" if t < b else "pillo", 0 if t < b else 1, guino=t > b + .9); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["tan"], outline=C["ink"])
    if t < b: y = 118 + 4 * math.sin(t * 8); d.polygon([(146, y), (184, y - 8), (190, y + 22), (160, y + 34)], fill=C["white"], outline=C["ink"]); sudor(im, 92, 118, t); dice(im, 196, 44, ["CUÉNTEME MÁS..."], 14)
    else: k = min(1, rebote(t - b, .4)); pega(im, carta10(("ENVÍE EL", "DINERO."), 4, 130, 100), 216, -120 + 170 * k)
    return im


son(ini(137), "cuerda", .7); son(cuando(137, "Hasta que"), "papel", .8); son(cuando(137, "Hasta que") + .9, "brillo", .7)


@lru_cache(None)
def _club10():
    im = pared("green", "pine").copy()
    for k, l in enumerate((("QUERIDO", "PARIENTE"), ("MURIÓ", "AYER"), ("MI", "TUTOR"))): x = 34 + k * 112; d = lapiz(im); d.rectangle((x, 8, x + 92, 72), fill=C["gold"], outline=C["ink"]); pega(im, carta10(l, 2, 82, 54), x + 4, 13)
    return im


def s_amigos(t):
    im = _club10().copy(); j = t > ini(139) - .1
    for k, (q, x) in enumerate((("am0", 10), ("elliot", 132), ("am1", 254))): r = 4 * abs(math.sin(t * 13 + k * 1.4)) if j or k != 1 else 0; cara(im, q, x, 70 - r, t, None, "pillo", 0, ojos=True if j or k != 1 else None, b=.3 + .7 * abs(math.sin(t * 11 + k)) if j or k != 1 else boca(138, t)); j and sudor(im, x + 34, 128 - r, t + k * .3)
    if not j: pega(im, carta10((), 5, 70, 60), 158, 146)
    else: [texto(im, x, y - 5 * math.sin(t * 9 + k), "JA", 16, "gold", centro=True) for k, (x, y) in enumerate(((132, 84), (250, 80), (18, 88), (366, 88)))]
    return im


son(ini(138), "zas", .4); son(ini(138) + .2, "viva", .4); son(ini(139), "viva", .9)


def s_impagados(t):
    im = sacristia().copy(); d = lapiz(im); d.rectangle((-1, 156, W, H), fill=C["tan"], outline=C["ink"]); q = cl((t - ini(140) - .7) / .6); cara(im, CAP, 24, 40, t, None, "firme" if q < 1 else "pena", 1); d = lapiz(im); d.rectangle((0, 164, 180, H), fill=C["tan"]); f = carpeta("IMPAGADOS", 150, 96); pega(im, carta10(("QUEDA", "CERRADA."), 3, 104, 84), 226, 26 + 74 * sale(q, 1)); pega(im, f, 204, 92 if True else 0); return im


son(ini(140), "papel", .7); son(ini(140) + 1.2, "cajon", 1.0)
P += [(130, 0, s_devolvieron), (131, 0, s_tranchard), (132, 0, s_invita), (133, 0, s_gallo), (134, 0, s_juro), (135, 0, s_elliot), (136, 0, s_legracia), (137, 0, s_apenado), (138, 0, s_amigos), (140, 0, s_impagados)]


# ============ 14. EL PRESO, PRESO ============
def s_banda(t):
    b, c = cuando(141, "La policía") - .1, cuando(141, "Aquello") - .1
    if t < b: im = _barna().copy(); entra(im, placa("BARCELONA, 1923", "ink", "cream", t=16), t, ini(141), 14, 32, -260); [pega(im, g14(figura("poliE", "anda", int(t * 8) + k)), 20 + 40 * k + 40 * (t - ini(141)), 194 - 92) for k in range(3)]; return im
    im = oficina10(t); k = min(1, rebote(t - b, .3)); d = lapiz(im); d.rectangle((262, 30, 336, 160), fill=C["ink"], outline=C["choco"], width=3); d.polygon([(262, 30), (262 - 46 * k, 44), (262 - 46 * k, 172), (262, 160)], fill=C["brown"], outline=C["ink"])
    if t < c: p = figura("poliE", "pie", 0, True); p = g14(p, 1.7); pega(im, p, 270, 162 - p.height + 6); humo(im, 262, 120, t - b, .5); copistas(im, t, vel=.2); t > b + .4 and dice(im, 150, 12, ["¡MANOS ARRIBA!"], 100); return im
    p = g14(figura("poliE", "pie", 0, True), 1.7); pega(im, p, 270, 162 - p.height + 6)
    for k2 in range(3): x = 14 + k2 * 122; d = lapiz(im); [(d.line((x + q, 150, x + q, 96), fill=C[s2], width=9), d.ellipse((x + q - 7, 82, x + q + 7, 98), fill=C["skin"], outline=C["ink"])) for q, s2 in ((8, ("blue", "wine", "green")[k2]), (96, ("navy", "choco", "pine")[k2]))]
    copistas(im, t, vel=.8); return im


son(ini(141), "zas", .5); pasos(ini(141), cuando(141, "La policía"), .22, .6); son(cuando(141, "La policía"), "explosion", .8); son(cuando(141, "La policía") + .1, "silbato", .8); [son(cuando(141, "Aquello") + k * .14, "tecla", .6) for k in range(12)]


def s_ficheros(t):
    b = cuando(142, "Más de") - .1; im = _oficina10().copy(); L = (("Secretarias", 0), ("ficheros", 1), ("nombres", 2), ("direcciones", 3)); T = [cuando(142, w) - .1 for w, _ in L]; T[0] = ini(142) - .2
    for k in range(4): q = sale(t - T[k], .4) if t > T[k] else 0; s = archivador(q if t < b else 1, ("PERSONAL", "TESOROS", "NOMBRES", "SEÑAS")[k]); pega(im, s, -2 + k * 94, 26)
    t > b and rotulin(im, 192, 70, 230, "CARTAS EN UN AÑO", f"+{miles(50000 * sale(t - b, .9))}"); return im


from valencia import _oficina10
[son(a, "cajon", .8) for a in (ini(142), cuando(142, "ficheros"), cuando(142, "nombres"), cuando(142, "direcciones"))]; son(cuando(142, "Más de"), "sello", .9)


@lru_cache(None)
def portada10(k=0):
    T = (("DETENIDO EL", "PRISIONERO", "ESPAÑOL"), ("SPANISH", "PRISONER", "ARRESTED"), ("LE PRISONNIER", "ESPAGNOL", "ARRÊTÉ"))[k]; c = capa(212, 152); d = lapiz(c); d.rectangle((1, 1, 210, 150), fill=C["cream"]); texto(c, 106, 9, ("EL DIARIO", "THE NEWS", "LE JOURNAL")[k] + " · 1925", 8, "ink", None, True); d.rectangle((8, 22, 203, 24), fill=C["ink"]); [texto(c, 106, 32 + i * 19, l, 16 if ancho(l, 16) < 200 else 8, "ink" if i != 1 else "wine", None, True) for i, l in enumerate(T)]; f = foto8("santac", 50, 52); d.rectangle((10, 92, 63, 146), outline=C["ink"]); c.alpha_composite(f.convert("RGBA"), (12, 94)); [d.line((72, y, 200 if y % 3 else 170, y), fill=C["grey"]) for y in range(94, 146, 6)]; return contorno(c)


def s_portadas(t):
    b = cuando(143, "Han detenido") - .1
    if t < b: im = giro(t, "navy", "blue", 5); g = globot(int(t * 9) % 11, 3); mira_(im, g, 192, 100); n = [(math.cos(t * 1.6 + k * 1.57), math.sin(t * 1.6 + k * 1.57)) for k in range(4)]; [mira_(im, gira(portada10(k % 3).resize((64, 46), Image.NEAREST), 10 * math.sin(t * 3 + k)), 192 + 138 * x, 96 + 52 * y) for k, (x, y) in enumerate(n)]; pega(im, placa("MARZO DE 1925", "ink", "gold"), 14, 14); return im
    im = giro(t, "red", "wine", 5); q = cl((t - b) / .7); s = portada10(0); k = max(.1, q); mira_(im, gira(s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST), 720 * (1 - q)), 192, 92); return im


son(ini(143), "zas", .5); [son(ini(143) + .4 + k * .5, "papel", .5) for k in range(6)]; son(cuando(143, "Han detenido"), "zas", .8); son(cuando(143, "Han detenido") + .65, "sello", 1.1)


def s_santaclara(t):
    b, c = cuando(144, "Firmaba") - .1, cuando(144, "Decían") - .1
    if t < b: im = giro(t, "red", "wine", 6); cara(im, "santac", 132, 66, t, None, "pillo", 0); pega(im, placa("EL DE VERDAD", "ink", "gold", t=16), 96, 24); return im
    if t < c: im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); [_mano(d, 40, 14 + k * 12, 290 - k * 30 % 80, "slate", k) for k in range(4)]; k = int((t - b) * 16); texto(im, 44, 74, "GENERAL RAMÓN"[:k], 16, "navy", None); texto(im, 44, 102, "DE SANTA CLARA"[:max(0, k - 13)], 16, "navy", None); d = lapiz(im); d.line((44, 126, 44 + 240 * cl((t - b - 1.6) / .4), 122), fill=C["wine"], width=3); cara(im, "santac", 262, 80, t, None, "pillo", -1); return im
    im = comisaria10().copy(); s = carta10((), 0, 150, 172); pega(im, s, 117, 6); texto(im, 192, 24, "SE BUSCA", 16, "wine", None, True); pega(im, foto8("santac", 62, 70), 160, 50); texto(im, 192, 130, "DESDE", 8, "ink", None, True); y = 1925 - int(50 * cl((t - c) / 1.2)); texto(im, 192, 144, str(y), 16, "red", None, True); return im


son(ini(144), "brillo", .8); son(cuando(144, "Firmaba"), "pluma", 1.0); son(cuando(144, "Decían"), "papel", .8); [son(cuando(144, "Decían") + .1 + k * .12, "tecla", .5) for k in range(9)]


def s_presopreso(t):
    b = cuando(145, "estaba preso") - .1; im = celda().copy(); cara(im, "santac", 132, 58, t, None, "pillo" if t > b else "normal", 0); k = min(1, rebote(t - b, .4)) if t > b else 0; rejas(im, k) if k else None; t > b + .7 and dice(im, 226, 26, ["¿TIENEN PAPEL", "Y PLUMA?"], 14); return im


son(ini(145), "zas", .3); son(cuando(145, "estaba preso"), "cerrojo", 1.3); son(cuando(145, "estaba preso") + .7, "pop", .8)


def s_cincuenta(t):
    b, c, e = cuando(146, "Cincuenta") - .1, cuando(146, "O empezó") - .1, cuando(146, "o aquello") - .1
    if t < b: im = giro(t, "red", "wine", 5); presentador(im, 132, 72, t, 146, "pillo", 0); return im
    if t < c: im = giro(t, "sand", "tan", 4); y = 1875 + int(50 * cl((t - b) / 1.7)); s = calendario("AÑO", str(y), 92); s = s.resize((int(s.width * 1.6), int(s.height * 1.6)), Image.NEAREST); mira_(im, s, 110, 92); pega(im, carta10(("QUERIDO", "PARIENTE"), 5, 130, 116), 222, 40); return im
    if t < e: im = colegio10().copy(); s = reduce(retrato("nemos"), 96, 112).convert("RGBA"); d = lapiz(im); pega(im, amplia(crio("blue", "ink"), 3), 142, 190 - crio("blue", "ink").height * 3); dice(im, 224, 40, ["QUERIDO SEÑOR", "Y PARIENTE..."], 14); return im
    im = giro(t, "dusk", "ink", 4); q = int((t - e) * 5) % 4; [pega(im, silueta(retrato(n), "ink", "gold"), x, 66) for n, x in (("nemot", 4), ("santac", 132), ("elegante", 260))]; texto(im, 192, 26, "¿QUIÉNES?", 16, "gold", centro=True); return im


son(ini(146), "zas", .6); [son(cuando(146, "Cincuenta") + k * .14, "tecla", .5) for k in range(12)]; son(cuando(146, "O empezó"), "pop", .8); son(cuando(146, "o aquello"), "zas", .6)


def s_puesto(t):
    im = _oficina10().copy(); pega(im, silla10(), 56, 68); s = hoja8("SE BUSCA", (("CORONEL", "wine"), ("CON EXPERIENCIA", "ink")), 136, 58, "ink"); pega(im, s, 24, 6)
    for k, q in enumerate(("nemo", "pre1", "gallo", "elegante", "tranchard")): f = g14(figura(q, "pie", 0, True), 1.3); pega(im, f, 164 + k * 44, 192 - f.height - int(2 * abs(math.sin(t * 4 + k))))
    return im


son(ini(147), "campana", .8)


def s_noviembre(t):
    im = tiendita(t, 1.0 if t < ini(148) + .8 else 0); s = figura("cartero10", "pie", 0, True); pega(im, s, 252, 170 - s.height); cara(im, TEN, 30, 28, t, None, "susto" if t > ini(148) + 1.2 else "normal", 1); mostrador10(im); entra(im, calendario("NOVIEMBRE", "1925", 96), t, ini(148), 146, 12, 0, -90); k = min(1, rebote(t - ini(148) - 1.0, .4)) if t > ini(148) + 1.0 else 0; k and pega(im, carta5("AL SEÑOR", 120, 70), 150, -80 + 190 * k); return im


son(ini(148), "campana", .8); son(ini(148) + 1.15, "golpe", .9)
P += [(141, 0, s_banda), (142, 0, s_ficheros), (143, 0, s_portadas), (144, 0, s_santaclara), (145, 0, s_presopreso), (146, 0, s_cincuenta), (147, 0, s_puesto), (148, 0, s_noviembre)]


# ============ 15. EL CIERRE ============
def s_nombres(t):
    A = [ini(149) - .2, cuando(149, "Hace cien") - .1, cuando(149, "Y antes") - .1]; k = max(i for i, a in enumerate(A) if t >= a or i == 0); im = giro(t, *(("blue", "navy"), ("red", "wine"), ("slate", "coal"))[k], 4); s = carton("blanco"); q = t - A[k]; pega(im, s, 104 - s.width // 2, 180 - s.height - int(10 * abs(math.sin(q * 9)) * max(0, 1 - q * 2))); a, b, u = (("HOY", "TIMO NIGERIANO", correo9()), ("1925", "TIMO ESPAÑOL", carta5("AL SEÑOR", 140, 82)), ("1797", "CARTA DE JERUSALÉN", carta10(("SOY EL CRIADO", "DE UN MARQUÉS"), 4, 140, 92)))[k]
    pega(im, placa(a, "ink", "gold", t=16), 190, 20); pega(im, placa(b, "white", "ink"), 190, 50); x = 400 - 206 * sale(q, .3); pega(im, u, x, 76); return im


son(ini(149), "zas", .6); son(cuando(149, "Hace cien"), "zas", .7); son(cuando(149, "Y antes"), "zas", .7)


def s_libreta(t):
    b = cuando(150, "Es de quien") - .1
    if t < b: im = mapa_europa().copy(); s = carton("blanco"); s = s.resize((int(s.width * .8), int(s.height * .8)), Image.NEAREST); x = 60 + 230 * (.5 + .5 * math.sin((t - ini(150)) * 2.6 - 1.57)); pega(im, s, x - s.width // 2, 176 - s.height); sella(im, "DE NADIE", t, cuando(150, "ningún") - .1, 300, 40); return im
    im = _luz_libro(int(t * 5) % 2).copy(); q = t - b; k = min(2, int(q / .95)); L = (libro("ANUARIO", "navy", 92, 126), libro("TELÉFONOS", "wine", 92, 126), correo9().resize((190, 118), Image.NEAREST)); s = L[k]; u = sale(q - k * .95, .25); mira_(im, s, 192 + 260 * (1 - u), 96); return im


son(ini(150), "zas", .4); son(cuando(150, "ningún"), "sello", .9); [son(cuando(150, "Es de quien") + k * .95, "brillo", .7) for k in range(3)]


@lru_cache(None)
def _lab10():
    """Un despacho de hoy, con una pantalla enorme de correos. Nadie en concreto."""
    im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im); [d.line((x, 0, x, H), fill=C["ink"]) for x in range(0, W, 22)]; d.rectangle((60, 12, 324, 142), fill=C["ink"], outline=C["slate"], width=4); d.rectangle((66, 18, 318, 136), fill=C["white"]); d.rectangle((66, 18, 318, 30), fill=C["blue"]); d.rectangle((180, 142, 204, 164), fill=C["slate"]); d.rectangle((0, 162, W, H), fill=C["coal"]); d.line((0, 162, W, 162), fill=C["slate"], width=2); return im


def s_microsoft(t):
    b = cuando(151, "por qué") - .1; im = _lab10().copy(); L = ("SOY UN PRÍNCIPE", "TENGO UN TESORO", "SOY UNA VIUDA RICA", "SOY UN GENERAL", "HA HEREDADO USTED", "SOY SU PARIENTE"); n = min(6, 1 + int((t - ini(151)) / .4)); d = lapiz(im)
    for k in range(n): y = 36 + k * 16; d = lapiz(im); d.rectangle((72, y, 312, y + 12), fill=C["ice"] if k % 2 else C["cream"]); d.ellipse((76, y + 3, 82, y + 9), fill=C["red"]); texto(im, 90, y + 3, L[k], 8, "ink", None)
    pega(im, espalda9("blue", "navy", "choco", 0), 132, 104); pega(im, placa("2012", "ink", "gold", t=16), 6, 170 - 30); t > b and texto(im, 290, 150, "¿POR QUÉ?", 8, "gold", centro=True); return im


[son(ini(151) + k * .4, "bip", .5) for k in range(6)]; son(cuando(151, "por qué"), "pop", .8)


def s_filtro(t):
    b, c = cuando(152, "No es torpeza") - .1, cuando(152, "Es un filtro") - .1
    if t < b:
        im = Image.new("RGBA", (W, H), C["ink"]); L = oficina9("dusk", "navy", "noche").crop((0, 0, 190, H)); im.paste(L.convert("RGB"), (0, 0)); m = maquina_escribir(1); pega(im, m, 95 - m.width // 2 + int(t * 9) % 2, 168 - m.height); R = _lab10().crop((97, 0, 287, H)); im.paste(R.convert("RGB"), (194, 0)); texto(im, 289, 74, "CORREO", 16, "ink", None, True); d = lapiz(im); d.rectangle((189, 0, 194, H), fill=C["gold"]); pega(im, placa("1925", "ink", "gold", t=16), 58, 14); pega(im, placa("2012", "ink", "gold", t=16), 252, 34); t > cuando(152, "a lo mismo") - .1 and texto(im, 192, 100, "=", 48, "gold", centro=True, sombra="ink"); return im
    im = giro(t, "blue", "navy", 4); pega(im, embudo10(), 98, 40); [pega(im, movil10(("HOLA",), ("mint", "gold", "blush")[k % 3], 40, 56), 96 + k * 38, -70 + 90 * min(1, rebote(t - b - k * .1, .4)) if t > b + k * .1 else -90) for k in range(5)]; d = lapiz(im); pega(im, embudo10().crop((0, 24, 194, 144)), 98, 64); t < c and pega(im, placa("¿TORPEZA?", "white", "slate", t=16), 120, 150); t > c and sella(im, "FILTRO", t, c, 192, 112, "red", -6, 24); return im


son(ini(152), "zas", .4); son(cuando(152, "a lo mismo"), "pop", .9); son(cuando(152, "No es torpeza"), "caida", .5); son(cuando(152, "Es un filtro"), "sello", 1.2)


def papelera10(im, x, y):
    d = lapiz(im); d.polygon([(x, y), (x + 56, y), (x + 48, y + 58), (x + 8, y + 58)], fill=C["slate"], outline=C["ink"]); [d.line((x + 8 + k * 10, y + 2, x + 11 + k * 8, y + 56), fill=C["ink"]) for k in range(5)]; d.rectangle((x - 4, y - 6, x + 60, y + 2), fill=C["grey"], outline=C["ink"])


def s_ridicula(t):
    b, c = cuando(153, "enhorabuena") - .1, cuando(153, "No era") - .1; im = tiendita(t); cara(im, TEN, 60, 40, t, None, "normal" if t < b else "pillo", 1 if t < c else 0, guino=t > c + .5); mostrador10(im, 162); papelera10(im, 270, 122)
    if t < b: pega(im, gira(carta10(("QUERIDO SEÑOR", "Y PARIENTE:"), 3, 124, 82), 3 * math.sin(t * 4)), 168, 40)
    else:
        u = (t - b) / .55
        if u < 1: pega(im, gira(bolita10(), 420 * u), 200 + 84 * u, 90 - 150 * u * (1 - u) + 14 * u)
    return im


son(ini(153), "zas", .4); son(cuando(153, "enhorabuena"), "papel", 1.1); son(cuando(153, "enhorabuena") + .45, "golpe", .5); son(cuando(153, "No era") + .5, "brillo", .6)


def s_razonable(t):
    im = tinte(tiendita(t), "ink", .5); k = sale(t - ini(154), .5); c = _banco10(); mira_(im, c, 192, 96 + 160 * (1 - k)); return im


@lru_cache(None)
def _banco10():
    c = capa(214, 150); d = lapiz(c); d.rectangle((1, 1, 212, 148), fill=C["white"]); d.rectangle((1, 1, 212, 30), fill=C["blue"]); texto(c, 107, 12, "SU BANCO", 8, "white", None, True); texto(c, 14, 44, "ESTIMADO CLIENTE:", 8, "ink", None); texto(c, 14, 62, "POR SU SEGURIDAD,", 8, "slate", None); texto(c, 14, 76, "CONFIRME SUS DATOS.", 8, "slate", None); [d.line((14, y, 196 - y % 40, y), fill=C["grey"]) for y in (94, 101, 108)]; d.rectangle((58, 118, 156, 138), fill=C["green"], outline=C["ink"]); texto(c, 107, 125, "CONFIRMAR", 8, "white", None, True); return contorno(c)


son(ini(154), "bip", 1.0); son(cuando(154, "razonable"), "trueno", .5)


@lru_cache(None)
def caja_com():
    c = capa(186, 92); d = lapiz(c); d.rounded_rectangle((1, 1, 184, 90), 8, fill=C["white"]); d.ellipse((10, 12, 34, 36), fill=C["mag"], outline=C["ink"]); d.ellipse((17, 16, 27, 26), fill=C["cream"]); d.pieslice((13, 25, 31, 43), 180, 360, fill=C["cream"]); texto(c, 44, 14, "COMENTARIOS", 8, "ink", None); [d.line((44, y, x, y), fill=C["grey"], width=2) for y, x in ((30, 166), (40, 130))]; d.rounded_rectangle((44, 56, 176, 80), 6, fill=C["ice"], outline=C["slate"]); texto(c, 52, 64, "HOLA, SOY...", 8, "slate", None); return contorno(c)


def s_pregunta10b(t):
    b, c = cuando(155, "¿Cuál") - .1, cuando(155, "Te leo") - .1; im = giro(t, "blue", "navy", 4); presentador(im, 30, 80, t, 155, "pillo", 1 if t < c else 0, t > fin(155) - .2)
    if t < c:
        for k, (l, x, g) in enumerate(((("SOY UN", "PRÍNCIPE"), 162, -5), (("TU TÍO DE", "ESPAÑA"), 268, 5))): t0 = b + k * .5; t > t0 and pega(im, gira(movil10(l, ("mint", "gold")[k], 104, 146), g), x, 14 + 190 * (1 - min(1, rebote(t - t0, .4))))
    else: k = sale(t - c, .3); pega(im, caja_com(), 180 + 210 * (1 - k), 58)
    return im


son(ini(155), "zas", .7); [son(cuando(155, "¿Cuál") + k * .5, "bip", .9) for k in range(2)]; son(cuando(155, "Te leo"), "pop")


def s_boston(t):
    b, c, e = cuando(156, "Boston") - .1, cuando(156, "Un hombre") - .1, cuando(156, "en mes y") - .1
    if t < b: im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 156, "pillo", 0); return im
    if t < c: im = boston10(t); entra(im, placa("BOSTON, 1920", "ink", "cream", t=16), t, b, 14, 14, -210); [pega(im, cliente(k, "anda", int(t * 7) + k), (40 + 90 * k + 26 * t) % 430 - 30, 196 - 66) for k in range(4)]; return im
    im = giro(t, "gold", "tan", 5); s = silueta(retrato("ponzi"), "ink"); pega(im, s, 34, 66); u = cuando(156, "cincuenta") - .1; k = min(1, rebote(t - u, .35)) if t > u else 0; k and pega(im, placa("+50 %", "white", "wine", t=32), 176, -60 + 104 * k); t > e and pega(im, placa("EN 45 DÍAS", "ink", "cream", t=16), 180, 100); return im


son(ini(156), "zas", .8); son(cuando(156, "Boston"), "zas", .5); son(cuando(156, "Un hombre"), "pop", .6); son(cuando(156, "cincuenta"), "moneda", 1.2); son(cuando(156, "en mes y"), "sello", .8)


def s_ponzi(t):
    b, c = cuando(157, "Hay colas") - .1, cuando(157, "Se llamaba") - .1
    if t < b: im = giro(t, "gold", "tan", 6); lluvia_ = [pega(im, fajo(3), (k * 61) % 380 - 10, (t * 120 + k * 47) % 240 - 24) for k in range(14)]; pega(im, silueta(retrato("ponzi"), "ink"), 132, 66); return im
    if t < c: im = boston10(t); [pega(im, cliente(k % 6, "pie", 0, True), 214 + k * 24, 196 - 66 - int(2 * abs(math.sin(t * 5 + k)))) for k in range(8)]; [pega(im, cliente(k % 6, "pie", 0), 150 - k * 24, 196 - 66 - int(2 * abs(math.sin(t * 5 + k + 2)))) for k in range(8)]; vuelan(im, billete(), t, b, (90, 130), (200, 156), 14, .12, 30, .5, 40); return im
    im = giro(t, "gold", "tan", 6); cara(im, "ponzi", 132, 66, t, None, "pillo", 0, guino=t > fin(157) - .5); pega(im, placa("CARLO PONZI", "white", "wine", t=16), 100, 28); return im


son(ini(157), "moneda", .9); son(cuando(157, "Vaya si"), "moneda", 1.0); [son(cuando(157, "Hay colas") + k * .2, "moneda", .5) for k in range(7)]; son(cuando(157, "Se llamaba"), "zas", .9)


def s_final(t):
    q = t - ini(158); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(158) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 158, guino=t > fin(158)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(158), "zas"); son(fin(158), "brillo"); son(fin(158) + .5, "zas")
P += [(149, 0, s_nombres), (150, 0, s_libreta), (151, 0, s_microsoft), (152, 0, s_filtro), (153, 0, s_ridicula), (154, 0, s_razonable), (155, 0, s_pregunta10b), (156, 0, s_boston), (157, 0, s_ponzi), (158, 0, s_final)]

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
PIEZA = dict(zip([p for p, _ in PARTES], ("tango", "corte", "vals", "noir", "paris", "marcha", "maquina", "misterio", "rag", "marinera", "sigilo", "tango", "fuga", "sigilo")))


def musica():
    """Una pieza por parte, y lamento desde el comerciante de Toulouse hasta que acaba la parte."""
    L = [("misterio", 0.0, .8)]
    for p, a in PARTES:
        L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .85}.get(PIEZA[p], 1.0)))
        if a == ini(117): L.append(("lamento", ini(125) - .1, .7))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    entre = lambda n, m=None, x=.4: (ini(n) - .12, fin(m or n) + x); desde = lambda n, s, x=.4: (cuando(n, s) - .12, fin(n) + x)
    callar = [entre(7, x=.5), entre(17), entre(27), desde(35, "Ahí hay"), entre(38, 39), entre(42, 44, .3), desde(49, "Nemo", .5), entre(51, x=.6), entre(59), desde(70, "dos o tres"), entre(81), entre(90), entre(98, 99, .5), entre(102), entre(106, x=.5), desde(111, "No entiende"), entre(116, x=.5), entre(124, x=.6), entre(129, x=.9), entre(134), entre(140, x=.6), entre(145, x=.6), entre(147), entre(154, x=.5), (fin(157) - .1, fin(157) + .3)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
