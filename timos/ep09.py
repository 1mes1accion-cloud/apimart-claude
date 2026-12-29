"""Episodio 9: el desierto sembrado de diamantes (Arnold, Slack y Clarence King, 1870-1872).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep09.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from colorado import *
from colorado import _desierto, _marco9
from lisboa import celda

M = Montaje(f"{AQUI}/episodios/09-diamantes.md", pausas={}, cola=8.6)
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


def cabalgata(im, t, x, y, quienes=("arnold", "janinc", "harpc", "rubery"), izq=False, paso=62, v=8):
    """Fila de jinetes; el primero de la lista va delante."""
    for k, q in enumerate(quienes): xx = x - k * paso * (-1 if izq else 1); -90 < xx < W and pega(im, jinete(q, int(t * v + k) % 4, izq), xx, y + (int(t * v + k) % 2))


def lluvia_gemas(im, t, n=16, v=70, y1=H, tipos=("diamante", "rubi", "zafiro", "esmeralda"), tam=(10, 14, 18), x0=0, x1=W, seed=5):
    r = random.Random(seed); [pega(im, gema(tipos[k % len(tipos)], r.choice(tam)), r.randrange(x0, x1) - 8, (r.randrange(y1) + t * v * r.uniform(.8, 1.3)) % (y1 + 30) - 26) for k in range(n)]


# ============ 1. EL GANCHO ============
MONT = hormiguero(True, False, True, 4)


def s_agacha(t):
    b = cuando(0, "se agacha") - .1; im = desierto(t); s = hormiguero(False, True).resize((132, 63), Image.NEAREST); sombra(im, 268, 184, 74); pega(im, s, 206, 122); x = min(120, 14 + 46 * t); q = t < b
    f = amplia(figura("kingc", "anda" if q and x < 120 else "pie" if q else "sentado", int(t * 6) % 4), 2); pega(im, f, x, 44 if q else 48 + 0); d = lapiz(im)
    entra(im, placa("COLORADO", "ink", "cream", t=16), t, cuando(0, "en Colorado") - .1, 8, 12, -200); entra(im, placa("NOVIEMBRE DE 1872", "ink", "gold"), t, .15, 8, 44, -200); return im


son(.12, "zas"); pasos(.2, 2.4, .3); son(cuando(0, "en Colorado") - .1, "pop"); son(cuando(0, "se agacha"), "paso", 1.2)


def monton9(im, cam, y=-20, rubi_=True, t=0, dos=False):
    """El hormiguero de cerca, con la cámara en la columna cam."""
    pega(im, MONT, -cam, y)
    if rubi_: pega(im, amplia(bruta("rubi", 13, 1), 3), 400 - cam, y + 128)
    if dos: pass


def s_rubi(t):
    im = Image.new("RGBA", (W, H), C["ice"]); pega(im, degradado([(0, "slate"), (70, "ice")]), 0, 0); monton9(im, 110); k = (t * .8) % 1; pega(im, hormiga(1.0, int(t * 8), ojo=1), 172 + 34 * math.sin(t * .9), 62); [destello(im, x, y, t * 1.4 + x) for x, y in ((300, 118), (326, 128), (312, 140))]
    entra(im, placa("UN RUBÍ", "white", "wine", t=16), t, cuando(1, "rubí") - .05, 250, 160, 0, 60); return im


son(ini(1), "zas", .6); son(cuando(1, "rubí"), "brillo", 1.1)


def s_normal(t):
    b = cuando(2, "Lo dice") - .1
    if t < b:
        im = desierto(t, "verano"); r = random.Random(4); [(pega(im, bruta(("diamante", "rubi", "zafiro")[k % 3], 12, k), x, y), destello(im, x + 6, y + 4, t + k)) for k, (x, y) in enumerate((r.randrange(10, 370), r.randrange(128, 186)) for _ in range(20))]
        for k, (w, x) in enumerate((("geo1", 20), ("rubery", 150), ("dir1", 280))): q = int(t * 3 + k) % 3; pega(im, amplia(figura(w, "sentado" if q else "senala"), 2), x, 40 + 6 * (q > 0))
        return im
    k = sale(t - b, .5); im = giro(t, "sky", "blue", 4); s = sede9(4); pega(im, s, 26, 196 - (s.height) * k); rotulin(im, 274, 70, 210, "CAPITAL", miles(10000000 * cl((t - cuando(2, "de diez")) / .8)) + " $"); return im


son(cuando(2, "se recogen"), "brillo", .7); son(cuando(2, "Lo dice"), "golpe", .7); [son(cuando(2, "de diez") + k * .12, "moneda", .5) for k in range(6)]


def s_seiscientas(t):
    b = cuando(3, "y no ha") - .1; im = pared("navy", "blue").copy(); cara(im, "janinc", 26, 72, t, None, "pillo" if t > b else "normal", 1); rotulin(im, 268, 40, 186, "MINAS VISTAS", str(int(600 * cl((t - ini(3) - .6) / 1.4)))); t > b and rotulin(im, 268, 98, 186, "FALLOS", "0", "mint"); return im


[son(ini(3) + .6 + k * .1, "tic", .8) for k in range(14)]; son(cuando(3, "y no ha"), "sello", .9)


def s_tiffany0(t):
    im = museo().copy(); pega(im, escaparate9(int(cl((t - ini(4)) * 4, 0, 5))), 166, 40); cara(im, "tiffany", 26, 72, t, None, "normal", 1); entra(im, placa("TIFFANY", "ink", "sky", t=16), t, cuando(4, "Tiffany") - .1, 22, 26, -160); [destello(im, 200 + k * 34, 116, t + k * .3) for k in range(5)]; return im


son(ini(4), "zas", .5); son(cuando(4, "Tiffany") - .05, "brillo", .9)


def s_dosagujeros(t):
    b, c = cuando(5, "dos agujeros") - .2, cuando(5, "Uno lo") - .1; cam = 110 + 190 * sale(t - b, .8) if t > b else 110; im = Image.new("RGBA", (W, H), C["ice"]); pega(im, degradado([(0, "slate"), (70, "ice")]), 0, 0); monton9(im, cam)
    if t < b: k = sale(t - ini(5), .5); s = amplia(lupa(24), 2); pega(im, s, 250 + 100 * (1 - k) + 6 * math.sin(t * 2), 70 + 4 * math.cos(t * 2))
    if t > b + .6: pega(im, placa("1", "ink", "gold", t=16), 22, 34); pega(im, placa("2", "ink", "gold", t=16), 330, 84)
    if t > c: y = 74 - 34 * sale(t - c, .5); pega(im, hormiga(1.0, int(t * 8), ojo=1), 40, y); t > c + .5 and visto(im, 114, 56, 12)
    return im


son(cuando(5, "dos agujeros"), "telon", .4); son(cuando(5, "dos agujeros") + .4, "pop"); son(cuando(5, "Uno lo") + .4, "bip")


def s_palo(t):
    b = cuando(6, "con un palo") - .5; k = sale(t - b, .5) if t > b else 0; im = corte(t, True, True, k); pega(im, hormiga(1.0, int(t * 5), brazo=1), 176, 32); return im


son(ini(6), "zas", .6); son(cuando(6, "con un palo") - .2, "golpe", .9); son(cuando(6, "con un palo") + .4, "tacha", .5)
P += [(0, 0, s_agacha), (1, 0, s_rubi), (2, 0, s_normal), (3, 0, s_seiscientas), (4, 0, s_tiffany0), (5, 0, s_dosagujeros), (6, 0, s_palo)]


# ============ 2. UNA BOLSA DE CUERO ============
def s_sf(t):
    b = cuando(7, "un par") - .1; im = sanfran("noche"); q = t - ini(7); pega(im, farol9(), 128, 92); im = im.copy(); [pisa(im, figura(w, "anda", int(t * 6 + k) % 4), 30 + 32 * k + 24 * q, 206) for k, w in enumerate(("slack", "arnold"))]
    entra(im, placa("SAN FRANCISCO", "ink", "cream", t=16), t, ini(7) - .05, 160, 26, 240); entra(im, placa("UN PAR DE AÑOS ANTES", "ink", "gold"), t, b, 214, 54, 180); return im


son(ini(7), "campana", .4); pasos(ini(7), fin(7), .3)


def s_roberts(t):
    a, b = cuando(8, "George") - .1, cuando(8, "un tipo") - .1; im = oficina9().copy(); cara(im, "roberts", 130, 70, t, None, "normal" if t < b else "pillo", 1 if t < b else 0, guino=t > fin(8) - .5); mesa6(im, 176); pega(im, monton_papeles(), 40, 146)
    if t < a: k = int((t - ini(8)) * 5) % 2; texto(im, 306, 60 + 3 * k, "TOC", 24, "gold", centro=True); t > ini(8) + .4 and texto(im, 316, 96 - 3 * k, "TOC", 24, "gold", centro=True)
    entra(im, placa("GEORGE ROBERTS", "ink", "cream", t=8), t, a, 250, 80, 170); entra(im, placa("PREGUNTA POCO", "ink", "gold"), t, cuando(8, "pocas") - .1, 254, 102, 170); return im


@lru_cache(None)
def monton_papeles():
    c = capa(70, 34); d = lapiz(c); [d.rectangle((2 + (k * 5) % 9, 26 - k * 5, 56 + (k * 5) % 9, 32 - k * 5), fill=C["cream" if k % 2 else "white"], outline=C["ink"]) for k in range(5)]; return c


[son(ini(8) + .1 + k * .22, "golpe", .5) for k in range(3)]; son(cuando(8, "pocas"), "pop", .7)


def s_polvo(t):
    b = cuando(9, "y una") - .1; im = oficina9().copy(); [cara(im, w, x, 70, t, None, "normal", m, polvo=.34) for w, x, m in (("arnold", 34, 1), ("slack", 230, -1))]; r = random.Random(2); d = lapiz(im)
    for k in range(30): x = r.choice((40, 236)) + r.randrange(110); y = 70 + (r.randrange(110) + t * 50) % 120; d.rectangle((x, y, x + 1, y + 1), fill=C["sand"])
    mesa6(im, 176)
    if t > b: k = rebote(t - b, .45); pega(im, bolsa(2), 152, 92 - 130 * (1 - k)); t > b + .3 and humo(im, 192, 172, t - b - .3)
    return im


son(ini(9), "humo", .6); son(cuando(9, "y una") + .1, "golpe", 1.0)


def s_banco9(t):
    b = cuando(10, "Pero el banco") - .2; k = int(cl((t - b) / .35) * 6); im = portal_banco(k).copy(); [pisa(im, figura(w, "anda" if t < b else "pie", int(t * 7 + j) % 4), min(110 + 32 * j, -40 + 32 * j + 90 * (t - ini(10))), 206) for j, w in enumerate(("slack", "arnold"))]
    if t > b + .5: q = rebote(t - b - .5, .4); pega(im, cartela("CERRADO"), 154, 84 - 100 * (1 - q))
    return im


pasos(ini(10), ini(10) + 1.6, .25); son(cuando(10, "Pero el banco"), "golpe", 1.1); son(cuando(10, "Pero el banco") + .5, "cerrojo", .8)


def s_nada(t):
    L = [("Nada", "NADA."), ("Cosas", "COSAS NUESTRAS.")]; c = cuando(11, "Y al rato") - .1; im = oficina9("wine", "mag").copy(); q = 14 * sale(t - ini(11), .5); cara(im, "roberts", 10 + q, 72, t, None, "normal", 1, b=.5 * abs(math.sin(t * 11)) if t < cuando(11, "Nada") - .2 else 0); cara(im, "arnold", 262, 72, t, None, "normal" if t < c else "pillo", -1 if t < c else 0); mesa6(im, 176); pega(im, bolsa(2), 158, 92)
    if t < cuando(11, "Nada") - .1: dice(im, 116, 20, ["¿QUÉ LLEVÁIS", "AHÍ?"], 14)
    elif t < c:
        for k, (p, s) in enumerate(L):
            if t > cuando(11, p) - .1: dice(im, 226 - 60 * k, 14 + 26 * k, [s], 60 + 60 * k)
    else: h = 11 + 8 * ((t - c) / 1.6); pega(im, reloj(26, h), 164, 18)
    return im


son(ini(11), "pop", .7); son(cuando(11, "Nada"), "pop", .7); son(cuando(11, "Cosas"), "pop", .7); [son(cuando(11, "Y al rato") + k * .18, "tic") for k in range(7)]


def s_enbruto1(t):
    im = giro(t, "gold", "orange", 7); lluvia_gemas(im, t, 14, 60, tipos=("diamante",)); cara(im, "arnold", 132, 66, t, 12, "susto" if t > fin(12) - .5 else "pillo", 0); cara(im, "slack", 10, 86, t, None, "susto", 1); return im


son(ini(12) - .05, "brillo", 1.1)


def s_nadie(t):
    b, c = cuando(13, "Y que no") - .1, cuando(13, "Roberts") - .1; im = oficina9("dusk", "mag").copy()
    if t < b: cara(im, "arnold", 132, 70, t, None, "normal", 1 if int(t * 2) % 2 else -1); [texto(im, x, 60 + 6 * math.sin(t * 3 + x), "?", 24, "gold", centro=True) for x in (60, 320)]; return im
    cara(im, "arnold", 20, 72, t, None, "pillo", 1); cara(im, "slack", 104, 82, t, None, "normal", 1); cara(im, "roberts", 254, 72, t, None, "normal", -1 if t < c else 0)
    if t < c: dice(im, 86, 16, ["SHHH..."], 30, t=16)
    else: k = sale(t - c, .3); pega(im, palma9(), 214, 100 + 90 * (1 - k)); dice(im, 232, 18, ["LO PROMETO"], 50)
    return im


@lru_cache(None)
def palma9():
    """Mano levantada para jurar, 40x72."""
    c = capa(42, 90); d = lapiz(c); d.rectangle((10, 44, 32, 88), fill=C["wine"]); d.rectangle((9, 42, 33, 50), fill=C["white"]); d.rounded_rectangle((9, 20, 33, 44), 4, fill=C["skin"]); [d.rounded_rectangle((x, y, x + 5, 28), 2, fill=C["skin"], outline=C["skin2"]) for x, y in ((9, 6), (15, 2), (21, 3), (27, 7))]; d.polygon([(9, 34), (2, 24), (5, 20), (12, 28)], fill=C["skin"]); return contorno(c)


son(cuando(13, "Y que no"), "apaga", .6); son(cuando(13, "Roberts"), "pop", .8)


def s_primos(t):
    a, b, c = cuando(14, "John") - .1, cuando(14, "Primos") - .1, cuando(14, "Arnold hablaba") - .1; im = giro(t, "tan", "brown", 2); cara(im, "arnold", 34, 62, t, None, "normal", 0, b=.7 * abs(math.sin(t * 13)) if t > c else 0); t > a and cara(im, "slack", 230, 62 + 90 * (1 - sale(t - a, .3)), t, None, "normal", 0, ojos=True if t > c + .4 else None)
    entra(im, placa("PHILIP ARNOLD", "ink", "cream"), t, ini(14) + .4, 42, 176, 0, 50); entra(im, placa("JOHN SLACK", "ink", "cream"), t, a, 248, 176, 0, 50)
    if b < t < c: k = rebote(t - b, .35); pega(im, placa("KENTUCKY", "ink", "gold", t=16), 124, 22 - 60 * (1 - k)); d = lapiz(im); d.line((154, 120, 230, 120), fill=C["gold"], width=3); texto(im, 192, 104, "PRIMOS", 8, "gold", centro=True)
    if t > c: [texto(im, 168 + 26 * (k % 2), 96 - ((t * 40 + k * 26) % 86), "BLA", 8 if k % 2 else 16, "cream", centro=True) for k in range(4)]
    return im


son(ini(14) + .4, "pop"); son(cuando(14, "John"), "pop"); son(cuando(14, "Primos"), "sello", .7); [son(cuando(14, "Arnold hablaba") + k * .16, "tecla", .9) for k in range(8)]


def s_suelo(t):
    k = sale(t - cuando(15, "miraba"), .7) if t > cuando(15, "miraba") else 0; y = int(130 * k); im = Image.new("RGBA", (W, H + 130), C["dusk"]); im.paste(oficina9("dusk", "mag"), (0, 0)); d = lapiz(im); d.rectangle((0, 160, W, H + 130), fill=C["choco"]); [d.line((192 + (x - 192) * .6, 160, x, H + 130), fill=C["ink"]) for x in range(-160, 560, 48)]
    s = RET("slack")(0, True, 0, "normal"); pega(im, s, 132, 40); d = lapiz(im); d.rectangle((150, 178, 186, 300), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((198, 178, 234, 300), fill=C["brown"], outline=C["ink"], width=2); d.line((156, 182, 156, 296), fill=C["sand"], width=2); [(d.rounded_rectangle((x, 286, x + 54, 312), 7, fill=C["wine"], outline=C["ink"], width=2), d.line((x + 6, 291, x + 40, 291), fill=C["mag"], width=2)) for x in (142, 198)]; pega(im, hormiga(1.0, int(t * 6), True, -1), 272, 274); im = im.crop((0, y, W, y + H)); return im


son(cuando(15, "miraba"), "caida", .3)


def s_ralston(t):
    b = cuando(16, "el banquero") - .1; im = oficina9("navy", "blue", "ocaso", False).copy(); cara(im, "ralston", 196, 68, t, None, "normal" if t < b else "susto", -1 if t < b else 0); k = sale(t - ini(16), .5); cara(im, "roberts", 86 - 130 * (1 - k), 82, t, None, "pillo", 1, b=.4 * abs(math.sin(t * 12))); mesa6(im, 178)
    for q in range(4): x = 184 + 5 * q; d = lapiz(im); d.point((x, 134 - q % 2 * 3), fill=C["white"])
    entra(im, placa("WILLIAM RALSTON", "ink", "cream"), t, cuando(16, "William") - .1, 226, 22, 180); entra(im, placa("BANCO DE CALIFORNIA", "ink", "gold"), t, b, 212, 44, 190); return im


son(ini(16) + .2, "zas", .5); [son(ini(16) + .6 + k * .2, "tecla", .5) for k in range(8)]; son(cuando(16, "William"), "pop"); son(cuando(16, "el banquero"), "moneda", .7)


def s_vuela(t):
    b = cuando(17, "Un secreto") - .1
    if t < b: im = giro(t, "wine", "dusk", 5); cara(im, "arnold", 52, 66, t, None, "pillo", 0, guino=t > ini(17) + 1.0); cara(im, "slack", 212, 66, t, None, "pillo", 0); return im
    q = (t - b) / (fin(17) - b); im = sanfran("noche"); X = [(20 + 58 * k) for k in range(7)]; n = int(q * 8.4); [pega(im, farol9(k < n), x, 96 - max(0, k - 2) * 9) for k, x in enumerate(X)]; f = q * 8.4; x = -10 + 58 * f; y = 74 - max(0, f - 2) * 9 - 16 * abs(math.sin(f * math.pi)); s = sobre("SHH", 34); d = lapiz(im); w = 6 * math.sin(t * 22); [d.polygon([(x + 17, y + 6), (x + 17 + m * 22, y - 6 - w), (x + 17 + m * 10, y + 10)], fill=C["white"], outline=C["ink"]) for m in (-1, 1)]; pega(im, s, x, y)
    k = sale(t - cuando(17, "corre"), .3) if t > cuando(17, "corre") else 0; k and pega(im, placa("ANUNCIO", "white", "slate"), 10 + 14 * (t - cuando(17, "corre")), 166); return im


son(cuando(17, "Un secreto"), "zas"); [son(cuando(17, "Un secreto") + .1 + k * .3, "tic", .9) for k in range(9)]
P += [(7, 0, s_sf), (8, 0, s_roberts), (9, 0, s_polvo), (10, 0, s_banco9), (11, 0, s_nada), (12, 0, s_enbruto1), (13, 0, s_nadie), (14, 0, s_primos), (15, 0, s_suelo), (16, 0, s_ralston), (17, 0, s_vuela)]


# ============ 3. SALAR UNA MINA ============
def s_autent(t):
    b, c = cuando(18, "Pero los") - .1, cuando(18, "Venían de") - .1
    if t < b: im = giro(t, "sky", "blue", 5); pega(im, amplia(bruta("diamante", 40, 2), 3), 130, 36 + 3 * math.sin(t * 3)); [destello(im, x, y, t + x) for x, y in ((150, 60), (230, 56), (190, 120))]; sella(im, "AUTÉNTICO", t, cuando(18, "auténticos") - .05, 192, 140, "green", 6, 16); return im
    if t < c: im = mina9().copy(); t > b + .8 and cruz(im, 192, 126, 34, 12); return im
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((x, 0, x, 160), fill=C["coal"]) for x in range(0, W, 18)]; d.rectangle((0, 160, W, H), fill=C["coal"]); [d.rectangle((x, 60, x + 44, 116), fill=C["ice"], outline=C["ink"], width=2) for x in (24, 312)]
    for k, x in enumerate((104, 162, 220)): pega(im, taladro(int(t * 9 + k) % 4), x, 46 + 5 * math.sin(t * 9 + k))
    d = lapiz(im); d.rectangle((92, 154, 296, 176), fill=C["tan"], outline=C["ink"]); entra(im, placa("EMPRESA DE TALADROS", "ink", "gold"), t, cuando(18, "de taladros") - .2, 110, 10, 0, -40); return im


son(cuando(18, "auténticos"), "sello", 1.1); son(cuando(18, "Pero los") + .8, "tacha"); [son(cuando(18, "Venían de") + k * .14, "engranaje", .7) for k in range(12)]


def s_broca(t):
    im = giro(t, "slate", "coal", 3); s = amplia(taladro(int(t * 10) % 4), 2); pega(im, s, 126, -70 + 4 * math.sin(t * 20)); r = random.Random(int(t * 12)); d = lapiz(im); [d.rectangle((x, y, x + 3, y + 2), fill=C["sand"]) for x, y in ((r.randrange(110, 280), r.randrange(176, 212)) for _ in range(16))]
    t > cuando(19, "punta") - .1 and [flecha(im, 40, 150, 122, 160), flecha(im, 344, 150, 262, 160)]; [destello(im, 150 + k * 28, 164, t * 2 + k * .3) for k in range(4)]; return im


[son(ini(19) + k * .13, "engranaje", .9) for k in range(16)]; son(cuando(19, "punta"), "brillo", .8)


def s_salero(t):
    a, b = cuando(20, "Coges") - .1, cuando(20, "Le echas") - .1
    if t < a: im = pizarra().copy(); presentador(im, 226, 78, t, 20, "pillo", -1); texto(im, 118, 52, "TRUCO", 24, "white", None, True); texto(im, 118, 92, "MUY VIEJO", 16, "gold", None, True); return im
    im = mina9().copy()
    if t < b: texto(im, 192, 100, "0 $", 24, "red", centro=True); [pega(im, contorno(_telar()), x, y) for x, y in ((152, 84), (208, 84))]; return im
    k = sale(t - b, .4); s = salero(150 + 6 * int(math.sin(t * 16) * 2)); pega(im, s, 180, -90 + 84 * k); r = random.Random(int(t * 14)); d = lapiz(im)
    if k > .9: [d.rectangle((x, y, x + 2, y + 2), fill=C[r.choice(("gold", "cream", "gold"))]) for x, y in ((r.randrange(160, 226), r.randrange(78, 172)) for _ in range(60))]; [pega(im, moneda(5), 158 + (j * 17) % 66, 164 + (j * 5) % 8) for j in range(int((t - b) * 5))]
    return im


@lru_cache(None)
def _telar():
    c = capa(26, 26); telaranas(c, 0, 0, 24); return c


son(ini(20), "zas", .5); son(cuando(20, "Coges"), "golpe", .5); [son(cuando(20, "Le echas") + .4 + k * .2, "caida" if k % 3 == 0 else "moneda", .35) for k in range(8)]


def s_salar(t):
    b = cuando(21, "A eso") - .1; im = mina9().copy(); [destello(im, 160 + (k * 23) % 66, 96 + (k * 31) % 74, t * 1.5 + k * .3) for k in range(9)]
    if t < b: pega(im, cartel("SE VENDE"), 14, 12); pisa(im, amplia(figura("dir1", "pie"), 2), 312, 208); k = cl((t - ini(21) - .4) / .5); pisa(im, amplia(figura("ag2", "senala"), 2), 78, 208); k and pega(im, saco8("$", 1), 270 - 130 * k, 120 - 40 * math.sin(k * 3.14)); return im
    k = sale(t - b, .3); pega(im, salero(0, 2), 20, 216 - 196 * k); sella(im, "SALAR UNA MINA", t, cuando(21, "salar") - .1, 238, 90, "wine", 5, 16); return im


son(ini(21), "pop"); son(ini(21) + .9, "moneda", .9); son(cuando(21, "salar"), "sello", 1.2)


def s_quien_pica(t):
    b, c = cuando(22, "Así que") - .1, cuando(22, "¿Y si") - .1
    if t < b:
        im = mina9().copy(); pega(im, cartel("SE VENDE"), 14, 12); q = (t - ini(22)); [pisa(im, figura(w, "anda", int(t * 7 + k) % 4), -30 + 110 * q - 60 * k, 206) for k, w in enumerate(("dir0", "ag1", "dir4"))]; dice(im, 190, 26, ["OTRA VEZ, NO."], 20) if q > .6 else None; return im
    if t < c: im = giro(t, "navy", "ink", 3); cara(im, "cooper", 132, 74, t, None, "pillo", 0); k = rebote(t - b - .3, .4) if t > b + .3 else 0; pega(im, amplia(bombilla(k > .8), 2), 168, -80 + 82 * k); return im
    k = sale(t - c, .5); im = desierto(t, "verano"); pega(im, salero(150 + 5 * int(math.sin(t * 16) * 2), 1), 164, -90 + 88 * k); pega(im, placa("¿Y SI...?", "ink", "gold", t=16), 16, 20) if t > c + .2 else None; return im


pasos(ini(22), cuando(22, "Así que"), .2); son(cuando(22, "Así que") + .4, "bip", 1.2); son(cuando(22, "¿Y si"), "zas")


def s_condiam(t):
    im = desierto(t, "verano"); s = salero(150 + 5 * int(math.sin(t * 16) * 2), 1); pega(im, s, 164, -2); q = t - ini(23) + .1; r = random.Random(3)
    for k in range(34):
        t0 = k * .035; x, v = r.uniform(-1, 1), r.uniform(.8, 1.2)
        if q > t0: u = min(1, (q - t0) * 1.8 * v); pega(im, gema(("diamante", "diamante", "rubi", "zafiro")[k % 4], 13), 186 + x * 170 * u, 76 + (56 + (k * 29) % 54) * u * u)
    return im


son(ini(23), "brillo", 1.2); [son(ini(23) + .1 + k * .12, "tic", .8) for k in range(9)]


def s_cooper(t):
    b, c = cuando(24, "Lo confesó") - .1, cuando(24, "No porque") - .1; im = sala8().copy(); v = 2 * math.sin(t * 30) if t > b else 0; cara(im, "cooper", 132 + v, 40, t, None, "normal" if t < b else "firme" if t < c else "pena", 0, b=.6 * abs(math.sin(t * 12)) if t < c else 0); d = lapiz(im); d.rectangle((108, 150, 276, H), fill=C["brown"], outline=C["ink"]); d.rectangle((102, 144, 282, 154), fill=C["tan"], outline=C["ink"]); pega(im, placa("COOPER", "ink", "gold", t=16), 138, 166 - 8)
    if cuando(24, "la idea") - .1 < t < b: dice(im, 244, 26, ["¡LA IDEA", "ERA MÍA!"], 14)
    if b < t < c: humo(im, 172, 48, (t * 1.6) % .6); humo(im, 214, 48, (t * 1.6 + .3) % .6)
    return im


son(ini(24), "maza", .8); son(cuando(24, "la idea"), "pop"); son(cuando(24, "Lo confesó"), "golpe", .8); son(cuando(24, "Lo confesó") + .4, "humo", .7)


def s_parte(t):
    im = pared("green", "pine").copy(); [cara(im, w, x, 38, t, None, g, m) for w, x, g, m in (("arnold", 6, "pillo", 1), ("slack", 132, "pillo", 0), ("cooper", 258, "firme", -1))]; mantel9(im); c = cuando(25, "su parte") - .15
    for k, x in enumerate((66, 192, 318)):
        d = lapiz(im); d.ellipse((x - 40, 158, x + 40, 180), fill=C["ice"], outline=C["ink"]); d.ellipse((x - 26, 162, x + 26, 176), fill=C["white"])
        if k < 2: puno(im, x, 174, 15, 0, 22, (10, 13), k + 1)
        elif t > c: texto(im, x, 165, "NADA", 8, "red", centro=True)
    if t > c: flecha(im, 366, 120, 344, 156, "red")
    return im


def mantel9(im, y=166): d = lapiz(im); d.rectangle((-1, y, W, H), fill=C["white"], outline=C["ink"]); [d.polygon([(x, y + 1), (x + 40, y + 1), (x + 20, y + 14)], fill=C["blush"]) for x in range(-20, W, 40)]


son(ini(25), "zas", .5); son(cuando(25, "su parte"), "tacha", .8)
P += [(18, 0, s_autent), (19, 0, s_broca), (20, 0, s_salero), (21, 0, s_salar), (22, 0, s_quien_pica), (23, 0, s_condiam), (24, 0, s_cooper), (25, 0, s_parte)]


# ============ 4. DE COMPRAS POR LONDRES ============
def s_sinprisa(t):
    b, c = cuando(26, "y los dos") - .1, cuando(26, "Qué gente") - .1; im = oficina9("navy", "blue", "ocaso").copy()
    if t < c:
        cara(im, "roberts", -18, 78, t, None, "normal", 1, b=.5 * abs(math.sin(t * 12)) if t < b else 0); cara(im, "ralston", 62, 70, t, None, "normal", 1, b=.5 * abs(math.sin(t * 10)) if t < b else 0); cara(im, "slack", 278, 78, t, None, "normal", 1 if t > b else -1); cara(im, "arnold", 206, 70, t, None, "normal" if t < b else "pillo", 1 if t > b else -1); mesa6(im, 178)
        k = 12 * abs(math.sin(t * 5)); [pega(im, fajo(5), 150 + k - 14 * j, 150 - 9 * j) for j in range(3)]; t > b and dice(im, 214, 20, ["NO HAY PRISA."], 40); return im
    im = giro(t, "sky", "ice", 4); cara(im, "arnold", 60, 72, t, None, "pillo", 0, guino=t > c + 1.0); cara(im, "slack", 204, 72, t, None, "normal", 0); d = lapiz(im); [d.ellipse((x, 48 + 2 * math.sin(t * 3), x + 60, 62 + 2 * math.sin(t * 3)), outline=C["gold"], width=4) for x in (90, 234)]; return im


son(ini(26), "zas", .5); [son(ini(26) + .4 + k * .3, "papel", .6) for k in range(4)]; son(cuando(26, "Qué gente"), "brillo", .9)


def s_cienmil(t):
    a, b = cuando(27, "aceptó") - .1, cuando(27, "Cincuenta") - .1; im = giro(t, "green", "pine", 4); cara(im, "slack", 26, 72, t, None, "normal", 1 if t > a else 0, ojos=None if t > a else True); q = cl((t - a) / 1.2); rotulin(im, 266, 38, 196, "SU MITAD", miles(100000 * q) + " $") if t > a else None
    if t > b: k = sale(t - b, .3); rotulin(im, 266, 96 + 100 * (1 - k), 196, "POR ADELANTADO", "50.000 $", "mint"); [pega(im, fajo(5), 160 + j * 38, 152) for j in range(int(cl((t - b) * 5, 0, 5)))]
    return im


[son(cuando(27, "aceptó") + k * .13, "moneda", .5) for k in range(8)]; son(cuando(27, "Cincuenta"), "golpe", .8)


def s_amas(t):
    im = mapa_usa(("sf", "campo")).copy(); q = cl((t - ini(28) - .3) / 1.4); x0, y0 = CIUDAD["sf"]; x1, y1 = CIUDAD["campo"]; ruta(im, [(x0, y0), ((x0 + x1) / 2, 84), (x1 - 14, y1 - 2)], q * .8); c = cuando(28, "a por") - .1
    x = x0 + (x1 - x0) * .72 * q; y = y0 - 46 * math.sin(q * 2.2); [pega(im, figura(w, "anda" if q < 1 else "pie", int(t * 7) % 4), x - 30 + 20 * k, y - 60) for k, w in enumerate(("slack", "arnold"))]
    if t > c: dice(im, 128, 22, ["¿Y SI...?"], 14, pensar=True)
    return im


son(ini(28), "papel"); pasos(ini(28) + .3, ini(28) + 1.7, .22); son(cuando(28, "a por"), "pop", .7)


def s_alondres(t):
    b, c = cuando(29, "Con nombres") - .1, cuando(29, "A una") - .1
    if t < b: q = sale(t - ini(29) + .1, 1.2); im = mapa_usa(("sf", "londres")).copy(); ruta(im, [CIUDAD["sf"], (150, 60), (262, 90), (310, 96), CIUDAD["londres"]], q); return im
    if t < c:
        im = giro(t, "slate", "coal", 3); k = sale(t - b - .25, .25) if t > b + .25 else 0
        for w, x, s in (("arnold", 44, "ARNOLD"), ("slack", 220, "SLACK")): cara(im, w, x, 62, t, None, "pillo", 0); pega(im, placa(s, "ink", "cream"), x + 60 - ancho(s) // 2 - 5, 168); d = lapiz(im); k and d.line((x + 60 - ancho(s) // 2 - 6, 176, x + 60 - ancho(s) // 2 - 6 + (ancho(s) + 12) * k, 176), fill=C["red"], width=3); k > .9 and pega(im, placa("SEÑOR X" if s == "ARNOLD" else "SEÑOR Y", "ink", "gold"), x + 28, 18)
        return im
    im = tienda9(t); mostrador9(im); return im


son(ini(29), "gaviota", .5); son(ini(29) + .1, "sirena", .25); son(cuando(29, "Con nombres") + .3, "tacha"); son(cuando(29, "A una"), "campana", .5)


def s_keller(t):
    a, b = cuando(30, "El local") - .1, cuando(30, "Eligen") - .1; im = tienda9(t)
    if t < b: cara(im, "keller", 150, 46, t, None, "normal", 0); mostrador9(im); entra(im, placa("LONDRES, 1871", "ink", "gold"), t, ini(30), 12, 10, -200); entra(im, placa("LEOPOLD KELLER", "ink", "cream"), t, cuando(30, "Leopold") - .1, 20, 32, -200); return im
    cara(im, "arnold", -4, 50, t, None, "pillo", 1); cara(im, "slack", 82, 56, t, None, "normal", 1); cara(im, "keller", 262, 46, t, None, "normal", -1); mostrador9(im); q = ((t - b) * 1.1) % 1; pega(im, pala9(), 150 + 50 * math.sin(q * 6.28), 112 - 24 * abs(math.sin(q * 3.14))); pega(im, bolsapapel(4 + int((t - b) * 4)), 222, 98); return im


son(ini(30), "lluvia", .3); son(cuando(30, "Leopold"), "pop"); [son(cuando(30, "Eligen") + k * .45, "caida", .4) for k in range(6)]


def s_baratos(t):
    a, b, c = cuando(31, "Rubíes") - .1, cuando(31, "Unos veinte") - .1, cuando(31, "El vendedor") - .1
    if t < c:
        im = giro(t, "tan", "brown", 3); r = [("diamante", 70, ini(31)), ("rubi", 192, a)]
        for q, x, t0 in r:
            if t > t0: puno(im, x + (16 if x < 100 else 34), 150, 30, 0, 44, (10, 13, 16), 4, (q,)); pega(im, etiqueta8("BARATO"), x - 20, 24 + 4 * math.sin(t * 3 + x))
        if t > b: im = im.copy(); rotulin(im, 192, 76, 210, "LA CUENTA", miles(20000 * cl((t - b) / .9)) + " $")
        return im
    im = tienda9(t); cara(im, "keller", 252, 46, t, None, "normal", -1, b=.5 * abs(math.sin(t * 11)) if t < fin(31) - .3 else 0); k = t > cuando(31, "a tallar") - .2; cara(im, "arnold", 2, 50, t, None, "susto" if k else "normal", 1); cara(im, "slack", 92, 56, t, None, "susto" if k else "normal", -1 if k else 1); mostrador9(im); dice(im, 168, 8, ["¿DÓNDE LOS VAN", "A TALLAR?"], 100); return im


son(ini(31), "caida", .5); son(cuando(31, "Rubíes"), "caida", .5); [son(cuando(31, "Unos veinte") + k * .13, "moneda", .5) for k in range(6)]; son(cuando(31, "El vendedor"), "pop")


def s_plantar(t):
    b = cuando(32, "Los iban") - .1; im = desierto(t, "verano"); n = 7
    if t < b: pega(im, amplia(gema("diamante", 40), 3), 132, 48); d = lapiz(im); t > ini(32) + .5 and cruz(im, 192, 96, 40, 12); return im
    for k in range(n):
        x = 40 + k * 50; q = sale(t - b - .15 * k, .5) if t > b + .15 * k else 0; d = lapiz(im); d.ellipse((x - 16, 166, x + 16, 176), fill=C["brown"], outline=C["choco"])
        if q: d.line((x, 170, x, 170 - 34 * q), fill=C["pine"], width=3); [d.ellipse((x + m * 9 - 6, 170 - 18 * q - 3, x + m * 9 + 6, 170 - 18 * q + 3), fill=C["mint"], outline=C["pine"]) for m in (-1, 1)]; pega(im, gema(("diamante", "rubi", "zafiro")[k % 3], 22), x - 11, 170 - 34 * q - 16)
    x = ve(t, b, b + 1.3, -20, 300); pega(im, regadera(), x - 40, 60); d = lapiz(im); r = random.Random(int(t * 14)); [d.line((x + 40 + r.randrange(-8, 10), y, x + 41 + r.randrange(-8, 10), y + 5), fill=C["sky"]) for y in range(90, 160, 9)]; return im


son(ini(32) + .5, "tacha", .7); son(cuando(32, "Los iban"), "lluvia", .6); [son(cuando(32, "Los iban") + .1 + k * .15, "pop", .5) for k in range(7)]


def s_fijate(t): im = giro(t, "wine", "dusk", 5); presentador(im, 40, 74, t, 33, "pillo", 1); k = sale(t - ini(33) - .2, .35) if t > ini(33) + .2 else 0; pega(im, hoja8("LA CUENTA", ("PIEDRAS", "20.000 $", ("PAGA: ¿?", "red")), 150, 110), 200, 40 + 170 * (1 - k)); return im


son(ini(33) + .2, "papel")


NODOS = dict(inv=(66, 96), arn=(192, 46), kel=(318, 96), dia=(192, 156))


def s_vuelta(t):
    b = cuando(34, "se compraron") - .1; im = giro(t, "navy", "ink", 2); d = lapiz(im); O = [NODOS[k] for k in ("inv", "arn", "kel", "dia", "inv")]; [flecha(im, *(p[0] + (q[0] - p[0]) * .3, p[1] + (q[1] - p[1]) * .3), *(p[0] + (q[0] - p[0]) * .68, p[1] + (q[1] - p[1]) * .68), "gold", 3) for p, q in zip(O, O[1:])]
    for k, (x, y) in NODOS.items(): d.ellipse((x - 33, y - 33, x + 33, y + 33), fill=C[dict(inv="blue", arn="brown", kel="pine", dia="sky")[k]], outline=C["gold"], width=2)
    for w, k in (("ralston", "inv"), ("arnold", "arn"), ("keller", "kel")): x, y = NODOS[k]; f = retrato(w).crop((14, 0, 106, 100)).resize((56, 60), Image.NEAREST); pega(im, f, x - 28, y - 32)
    puno(im, 192, 172, 14, 0, 16, (10, 13), 3)
    [pega(im, placa(s, "ink", "cream"), x - ancho(s) // 2 - 5, y) for s, x, y in (("INVERSORES", 66, 134), ("LONDRES", 318, 134))]
    f = ((t - ini(34)) * .9) % 4; k = int(f); p, q = O[k], O[k + 1]; f -= k; s = gema("diamante", 16) if k >= 2 else billete(); pega(im, amplia(s, 2) if k < 2 else amplia(s, 2), p[0] + (q[0] - p[0]) * f - s.width, p[1] + (q[1] - p[1]) * f - s.height); return im


[son(ini(34) + k * 1.11, "zas" if k % 2 else "moneda", .7) for k in range(6)]
P += [(26, 0, s_sinprisa), (27, 0, s_cienmil), (28, 0, s_amas), (29, 0, s_alondres), (30, 0, s_keller), (31, 0, s_baratos), (32, 0, s_plantar), (33, 0, s_fijate), (34, 0, s_vuelta)]


# ============ 5. LA BOLSA DEL RÍO ============
def s_duerme(t):
    b = cuando(35, "Slack") - .1; im = vagon(t); cara(im, "arnold", 60, 66, t, None, "normal", 1); cara(im, "slack", 206, 70 + 3 * math.sin(t * 1.6), t, None, "normal", 0, ojos=t > b or None); d = lapiz(im); d.rectangle((0, 196, W, H), fill=C["choco"])
    if t > b: [texto(im, 300 + 12 * k + 4 * math.sin(t * 2 + k), 76 - k * 20, "Z", 8 + 8 * (k > 0), "white") for k in range(3)]
    return im


son(ini(35), "tren", .7); son(ini(35) + 1.7, "tren", .7)


def s_vigila(t):
    b = cuando(36, "Y traen") - .1
    if t < b: im = vagon(t); cara(im, "arnold", 132, 60, t, None, "firme", 1 if int(t * 1.2) % 2 else -1); t > cuando(36, "con un rifle") - .1 and pega(im, rifle9(), 74, 30); t > cuando(36, "y un paquete") - .1 and pega(im, bolsa(2), 262, 104); return im
    im = teatro9(t); return telon(im, 1 - sale(t - b, .8), t) or im


son(ini(36), "tren", .6); son(cuando(36, "con un rifle"), "cerrojo", .8); son(cuando(36, "y un paquete"), "golpe", .5); son(cuando(36, "Y traen"), "telon", 1.0)


def s_dosbolsas(t):
    b = cuando(37, "Un millón") - .1; im = teatro9(t, 0, .06 + .02 * math.sin(t * 2)); entra(im, placa("DOS BOLSAS", "ink", "cream", t=16), t, ini(37) - .05, 112, 26, 0, -60) if t < b else None; t > b and [pega(im, placa("1.000.000 $", "ink", "gold"), x, y) for x, y in ((66, 78), (238, 104))]; return im


son(cuando(37, "dos bolsas"), "pop"); son(cuando(37, "Un millón"), "moneda"); son(cuando(37, "Un millón") + .3, "moneda")


def s_rio(t):
    a, b, c = cuando(38, "la balsa") - .1, cuando(38, "y una") - .1, cuando(38, "Qué desgracia") - .1; k = cl((t - a) / .5) * (1 if t < b + .4 else max(.15, 1 - (t - b - .4))); im = teatro9(t, 1.2 * k, .06 + .94 * cl((t - b) / .7) ** 1.6 if t < b + 1 else 0)
    if b + .5 < t < b + 1.3: q = t - b - .5; d = lapiz(im); [d.line((288 + m * 10, 160 - 40 * q, 288 + m * (16 + 40 * q), 160 - 60 * q + 70 * q * q), fill=C["white"], width=3) for m in (-2, -1, 1, 2)]
    if t > c: pega(im, placa("QUÉ DESGRACIA", "white", "wine", t=16), 82, 34)
    return im


son(cuando(38, "la balsa"), "ola", .9); son(cuando(38, "y una") + .5, "chapuzon", 1.2); son(cuando(38, "Qué desgracia"), "caida", .5)


def s_laotra(t): im = giro(t, "gold", "tan", 5); cara(im, "arnold", 40, 72, t, None, "pena", 1); k = sale(t - cuando(39, "les") + .1, .35) if t > cuando(39, "les") - .1 else 0; pega(im, bolsa(3), 216, 66 + 150 * (1 - k)); k > .9 and [destello(im, x, y, t + x) for x, y in ((226, 96), (322, 90), (280, 160))]; return im


son(cuando(39, "les"), "golpe", .6); son(cuando(39, "les") + .4, "brillo", .9)


def s_pesame(t):
    b, c = cuando(40, "Nadie") - .1, cuando(40, "cuando te") - .1
    if t < b: im = giro(t, "orange", "wine", 6); presentador(im, 132, 72, t, 40, "pillo", 0); return im
    im = pared("coal", "ink").copy(); [cara(im, w, x, 76, t, None, "pena", m) for w, x, m in (("roberts", 0, 1), ("harp", 262, -1))]; d = lapiz(im); d.rectangle((128, 44, 256, 150), fill=C["ink"], outline=C["gold"], width=3); s = silueta(bolsa(2), "slate"); pega(im, s, 152, 52); d.rectangle((138, 134, 246, 146), fill=C["gold"]); texto(im, 192, 137, "LA QUE FALTA", 8, "ink", None, True)
    [pega(im, _corona9(), 154, 100) for _ in (0,)] if t > c else None; velas(im, t, (120, 264)) if t > c else None; mesa6(im, 184); t > c + .5 and dice(im, 14, 28, ["LO SIENTO", "MUCHO"], 40); return im


@lru_cache(None)
def _corona9():
    c = capa(78, 34); d = lapiz(c); [d.ellipse((x, 8 + (x * 3) % 7, x + 13, 20 + (x * 3) % 7), fill=C[("green", "pine", "mint")[x // 9 % 3]], outline=C["ink"]) for x in range(2, 64, 9)]; [d.ellipse((x, 12, x + 7, 19), fill=C["white"]) for x in (14, 34, 54)]; return c


son(ini(40), "zas"); son(cuando(40, "Nadie"), "campana", .4); son(cuando(40, "cuando te") + .5, "pop", .6)


def s_sabana(t):
    b = cuando(41, "y la vaciaron") - .1; im = billar().copy(); q = sale(t - cuando(41, "una sábana") + .2, .6) if t > cuando(41, "una sábana") - .2 else 0
    if q: pega(im, sabana(), 0, -130 * (1 - q))
    if t < b: cara(im, "roberts", -10, 22, t, None, "normal", 1); cara(im, "ralston", 274, 22, t, None, "normal", -1); im2 = billar().crop((30, 114, 356, H)); mk = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return _delante(im, q)
    n = int(cl((t - b) / 1.0) * 64); puno(im, 192, 162, max(1, n), 0, 84, (9, 12, 15), 4); cs = gira(bolsa(2, True), 150); pega(im, cs, 156, 20 + 4 * math.sin(t * 14)); r = random.Random(int(t * 16)); [pega(im, bruta(r.choice(("diamante", "rubi", "zafiro")), 11, r.randrange(5)), r.randrange(168, 214), r.randrange(100, 150)) for _ in range(8 if n < 64 else 0)]; return im


def _delante(im, q):
    """Vuelve a poner la mesa delante de los socios."""
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(70, 116), (314, 116), (350, 176), (350, H), (34, H), (34, 176)], fill=255); b = billar().copy(); q and pega(b, sabana(), 0, -130 * (1 - q)); im.paste(b, (0, 0), m); return im


son(cuando(41, "una sábana"), "telon", .8); son(cuando(41, "y la vaciaron") + .1, "caida", 1.0); [son(cuando(41, "y la vaciaron") + .1 + k * .1, "tic", .8) for k in range(9)]


def s_harpending(t):
    b = cuando(42, "Lo contó") - .1; v = t > b + .35; im = giro(t, "pine", "ink", 2); cara(im, "harpv" if v else "harp", 50, 66, t, 42, "normal", 1 if not v else 0); entra(im, placa("ASBURY HARPENDING", "ink", "cream"), t, cuando(42, "Asbury") - .1, 200, 60, 190)
    if b < t < b + .7: humo(im, 110, 110, t - b, .7)
    if t > b: k = sale(t - b, .3); pega(im, libro(("1913",), "wine", 74, 92), 240, 84 + 130 * (1 - k)); entra(im, placa("40 AÑOS DESPUÉS", "ink", "gold"), t, cuando(42, "cuarenta") - .1, 214, 36, 180)
    return im


son(cuando(42, "Asbury"), "pop"); son(cuando(42, "Lo contó") + .1, "humo", .9); son(cuando(42, "Lo contó") + .3, "papel")


def s_catarata(t):
    im = giro(t, "dusk", "navy", 6); lluvia_gemas(im, t, 60, 210, tipos=("diamante", "rubi", "diamante", "zafiro", "esmeralda", "amatista"), tam=(12, 18, 24), x0=176, x1=W + 6); cara(im, "harpv", 26, 72, t, 43, "normal", 1); return im


son(ini(43), "brillo", 1.0); son(ini(43) + .2, "caida", .9); son(ini(43) + 1.6, "caida", .7)


def s_saldos(t):
    k = rebote(t - ini(44) + .05, .4); im = giro(t, "slate", "coal", 1); pega(im, amplia(bruta("diamante", 44, 3), 3), 118, 40); d = lapiz(im); d.line((210, 70, 262, 40 + 60 * k), fill=C["cream"], width=2); s = gira(etiqueta8("SALDO"), -8 * math.sin(t * 3)); pega(im, amplia(etiqueta8("SALDO"), 2), 200, -70 + 130 * k); return im


son(ini(44), "golpe", .9); son(ini(44) + .3, "caida", .3)
P += [(35, 0, s_duerme), (36, 0, s_vigila), (37, 0, s_dosbolsas), (38, 0, s_rio), (39, 0, s_laotra), (40, 0, s_pesame), (41, 0, s_sabana), (42, 0, s_harpending), (43, 0, s_catarata), (44, 0, s_saldos)]


# ============ 6. EL SEÑOR TIFFANY ============
def s_experto(t):
    a, b, c = cuando(45, "Querían") - .1, cuando(45, "El mejor") - .1, cuando(45, "Así que") - .1
    if t < c:
        im = oficina9("navy", "blue", "dia").copy(); g = "normal" if t < a else "firme"; [cara(im, w, x, y, t, None, g, m) for w, x, y, m in (("roberts", 4, 78, 1), ("harp", 260, 78, -1), ("ralston", 132, 66, 0))]; mesa6(im, 180); t > a and dice(im, 208, 14, ["QUE LO VEA UN", "EXPERTO."] if t < b else ["EL MEJOR."], 20); return im
    im = mapa_usa(("sf", "ny")).copy(); q = sale(t - c, 1.5); (x0, y0), (x1, y1) = CIUDAD["sf"], CIUDAD["ny"]; ruta(im, [(x0, y0), (100, 90), (170, 100), (x1, y1)], q); pega(im, bolsa(1), x0 + (x1 - x0) * q - 18, y0 + (y1 - y0) * q - 46 - 20 * math.sin(q * 3.1)); return im


son(ini(45), "zas", .5); son(cuando(45, "Querían"), "pop"); son(cuando(45, "Así que"), "tren", .7)


def s_salon(t):
    a, b = cuando(46, "Abogados") - .1, cuando(46, "Hace") - .1; im = salon_h().copy(); lampara(im, 192, t); c = cuando(46, "y el señor") - .1
    for w, x, y, t0, m in (("bq0", -8, 66, a, 1), ("general9", 78, 62, cuando(46, "un general") - .1, 1), ("socio8", 274, 66, a + .15, -1)): t > t0 and cara(im, w, x, y + 80 * (1 - sale(t - t0, .3)), t, None, "normal", m)
    t > c and cara(im, "tiffany", 180, 56 + 90 * (1 - sale(t - c, .3)), t, None, "normal", 0, ojos=True if t > b else None); mesa_v(im)
    if t < c: puno(im, 200, 176, 30, 0, 40, (8, 10, 12), 3)
    else: n = 3 if t > b else 1; [puno(im, 200 + (k - (n - 1) / 2) * 60 * sale(t - b, .5) if n > 1 else 200, 176, 30 // n, 0, 40 // n + 2, (8, 10, 12), 3 + k, (("diamante",), ("rubi",), ("zafiro", "esmeralda"))[k] if n > 1 else ("diamante", "rubi", "diamante", "zafiro", "esmeralda")) for k in range(n)]
    entra(im, placa("NUEVA YORK, OCTUBRE DE 1871", "ink", "gold"), t, ini(46) + .05, 82, 66, 300) if t < a + 1.6 else None; return im


def mesa_v(im, y=164): d = lapiz(im); d.rectangle((40, y, 344, H), fill=C["pine"], outline=C["ink"]); d.rectangle((34, y - 5, 350, y + 4), fill=C["green"], outline=C["ink"]); d.line((36, y - 3, 348, y - 3), fill=C["mint"])


son(cuando(46, "Abogados"), "pop", .5); son(cuando(46, "un general"), "pop", .5); son(cuando(46, "y el señor"), "brillo", .7); [son(cuando(46, "Hace") + k * .16, "tic", .8) for k in range(6)]


def s_luz(t):
    b = cuando(47, "Nadie") - .1; k = sale(t - ini(47) - .3, 1.2) if t > ini(47) + .3 else 0; im = salon_h().copy(); y = 150 - 118 * k; [cara(im, w, x, yy - 12 * k, t, None, "susto" if k > .3 else "normal", m, ojos=False if t > b else None) for w, x, yy, m in (("bq0", -8, 70, 1), ("general9", 72, 64, 1), ("tiffany", 158, 60, 0), ("socio8", 264, 68, -1))]; mesa_v(im)
    s = bruta("diamante", 26, 2); pega(im, s, 262 - 13, y - 13); d = lapiz(im); d.line((262, y - 14, 252, y - 60), fill=C["grey"], width=3); d.line((266, y - 14, 276, y - 60), fill=C["ice"], width=3); k > .9 and destello(im, 262, y - 4, t * 2)
    return luz(im, 262, y, 130 - 30 * k, "ink", 120)


son(ini(47) + .3, "brillo", .8); son(cuando(47, "Nadie"), "apaga", .5)


def s_caballeros(t):
    im = salon_h().copy(); velas(im, t); cara(im, "tiffany", 132, 60, t, 48, "normal", 0); mesa_v(im, 176); puno(im, 192, 186, 24, 0, 60, (10, 13, 15), 6); entra(im, placa("CHARLES TIFFANY", "ink", "cream"), t, ini(48) + .3, 232, 66, 170); [destello(im, x, 60 + 40 * math.sin(x), t + x) for x in (60, 100, 300, 340)] if t > cuando(48, "de enorme") else None; return im


son(cuando(48, "de enorme"), "brillo", 1.0)


def s_tasacion(t):
    b = cuando(49, "Ciento") - .1; im = giro(t, "gold", "tan", 5)
    if t < b: k = sale(t - ini(49), .4); pega(im, gira(carta5("LA TASACIÓN", 180, 100), -4), 96, 40 + 180 * (1 - k)); return im
    v = 150000 * cl((t - b) / 1.1); rotulin(im, 192, 28, 214, "TASACIÓN DE TIFFANY", miles(v) + " $"); [cara(im, w, x, 82 - 10 * abs(math.sin(t * 6 + x)), t, None, "susto" if v < 149000 else "pillo", 0) for w, x in (("roberts", 6), ("ralston", 132), ("harp", 258))]; return im


son(ini(49), "papel"); [son(cuando(49, "Ciento") + k * .1, "tic") for k in range(10)]; son(cuando(49, "Ciento") + 1.1, "moneda", 1.1)


def s_compara(t):
    b = cuando(50, "de lo que") - .1; im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im); d.rectangle((192, 0, W, H), fill=C["wine"]); d.line((192, 0, 192, H), fill=C["gold"], width=3)
    pega(im, placa("NUEVA YORK", "ink", "cream"), 48, 26); puno(im, 96, 116, 8, 0, 18, (10, 13), 2); texto(im, 96, 126, "UNA PARTE", 8, "cream", centro=True); texto(im, 96, 148, "150.000 $", 16, "gold", centro=True)
    if t > b: k = sale(t - b, .3); pega(im, placa("LONDRES", "ink", "cream"), 256, 26); puno(im, 288, 116 + 90 * (1 - k), 44, 0, 62, (10, 13, 15), 3); texto(im, 288, 126, "TODO", 8, "cream", centro=True); texto(im, 288, 148, "20.000 $", 16, "mint", centro=True)
    return im


son(ini(50), "zas", .5); son(cuando(50, "de lo que"), "zas", .6); son(cuando(50, "veinte mil"), "caida", .6)


def vitrina9(im, x, titulo, q, col="cream"):
    d = lapiz(im); d.rectangle((x, 60, x + 116, 170), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((x + 8, 68, x + 108, 128), fill=C["navy"], outline=C["ink"]); d.polygon([(x + 12, 70), (x + 40, 70), (x + 22, 126), (x + 12, 126)], fill=C["blue"]); texto(im, x + 58, 146, titulo, 8, col, centro=True)
    if q == "tallados": [pega(im, gema(g, 22), x + 14 + (k % 4) * 23, 76 + (k // 4) * 26) for k, g in enumerate(("diamante",) * 8)]
    else: [pega(im, bruta("diamante", 12 + k % 3 * 3, k), x + 16 + (k % 5) * 18, 76 + (k // 5) * 24) for k in range(10)]


def s_tallados(t):
    b = cuando(51, "Es que") - .1; im = museo().copy()
    if t < b: cara(im, "tiffany", 132, 66, t, None, "firme", 0); t > ini(51) + .3 and sella(im, "COMPRADO", t, ini(51) + .3, 96, 60, "slate", 6, 16); t > ini(51) + .8 and cruz(im, 96, 60, 30, 9); return im
    vitrina9(im, 28, "TALLADOS", "tallados"); cara(im, "tiffany", 184, 68, t, None, "pillo", -1); [destello(im, 44 + k * 24, 84 + (k % 2) * 26, t * 1.3 + k * .3) for k in range(4)]; t > cuando(51, "tallados") - .1 and visto(im, 300, 60, 22, 9); return im


son(ini(51) + .3, "sello", .6); son(ini(51) + .8, "tacha"); son(cuando(51, "tallados"), "bip", 1.1)


def s_brutos(t):
    b = cuando(52, "Eso se") - .1; im = museo().copy(); vitrina9(im, 28, "EN BRUTO", "brutos", "peach"); cara(im, "tiffany", 164, 70, t, None, "normal" if t < b else "pena", 1 if t > cuando(52, "ni su") else -1); cara(im, "abog8", 270, 76, t, None, "normal" if t < b else "pena", -1); [texto(im, x, 36 + 4 * math.sin(t * 4 + x), "?", 24, "gold", centro=True) for x in (224, 330)] if t < b else [sudor(im, x, 92, t + x) for x in (264, 366)]; return im


son(cuando(52, "ni él"), "pop", .6); son(cuando(52, "ni su"), "pop", .6); son(cuando(52, "Eso se"), "caida", .5)


def s_otros(t):
    b, c = cuando(53, "Se los") - .1, cuando(53, "Y se fue") - .1
    if t < c:
        im = giro(t, "green", "pine", 4); cara(im, "arnold", 24, 72, t, None, "pillo" if t > b else "pena", 1, b=.5 * abs(math.sin(t * 12)) if t < b else 0); pega(im, palma6(), 118, 140) if t < b else None; k = sale(t - b, .4) if t > b else 0
        if t < b: dice(im, 140, 40, ["¿OTROS 100.000?"], 14)
        else: pega(im, amplia(saco8("$"), 3), 200, 60 - 190 * (1 - k)); rotulin(im, 268, 14, 190, "OTROS", "100.000 $")
        return im
    q = cl((t - c) / 1.3); im = mapa_usa(("ny", "londres")).copy(); (x0, y0), (x1, y1) = CIUDAD["ny"], CIUDAD["londres"]; ruta(im, [(x0, y0), (300, 100), (x1, y1)], q); pega(im, figura("arnold", "anda", int(t * 8) % 4), x0 + (x1 - x0) * q - 28, 24 + 12 * abs(math.sin(q * 9))); return im


son(ini(53), "pop"); son(cuando(53, "Se los"), "golpe"); son(cuando(53, "Se los") + .2, "moneda"); son(cuando(53, "Y se fue"), "gaviota", .6)
P += [(45, 0, s_experto), (46, 0, s_salon), (47, 0, s_luz), (48, 0, s_caballeros), (49, 0, s_tasacion), (50, 0, s_compara), (51, 0, s_tallados), (52, 0, s_brutos), (53, 0, s_otros)]


# ============ 7. LOS OJOS VENDADOS ============
@lru_cache(None)
def vendado(quien, boca_=0.0):
    c = retrato(quien, boca_, True, 0, "pillo").copy(); d = lapiz(c); d.polygon([(32, 50), (88, 50), (87, 66), (33, 66)], fill=C["cream"], outline=C["ink"]); d.line((34, 58, 86, 55), fill=C["sand"]); d.polygon([(88, 54), (108, 46), (104, 58), (112, 66), (88, 62)], fill=C["cream"], outline=C["ink"]); return c


VEN = lambda q: (lambda b=0, p=False, m=0, g="normal": vendado(q, b))


def s_versitio(t):
    b, c = cuando(54, "Cuentan") - .1, cuando(54, "Con una") - .1
    if t < b: im = desierto(t, "verano"); texto(im, 192, 60 + 4 * math.sin(t * 3), "¿?", 48, "gold", centro=True); return im
    im = giro(t, "blue", "navy", 3); [cara(im, w, x, 72 + 80 * (1 - sale(t - b - .15 * k, .3)), t, None, "normal", m) for k, (w, x, m) in enumerate((("dir2", 50, 1), ("dir4", 214, -1)))]
    if t > c: k = rebote(t - c, .4); pega(im, placa("UNA CONDICIÓN", "white", "wine", t=16), 86, 22 - 60 * (1 - k))
    return im


son(ini(54), "zas", .5); son(cuando(54, "Cuentan") + .1, "pop"); son(cuando(54, "Con una"), "golpe", .8)


def s_vendados(t):
    b, c = cuando(55, "y volver") - .1, cuando(55, "Volvieron") - .1
    if t < c:
        im = desierto(t, "verano"); iz = t > b; q = t - (b if iz else ini(55)); x = 330 - 110 * q if iz else 40 + 110 * q
        for k, w in enumerate(("arnold", "dir2", "dir4")):
            xx = x + (k * 66 if iz else -k * 66); s = jinete(w, int(t * 8 + k) % 4, iz).copy(); d = lapiz(s); k and d.rectangle((25, 12, 45, 17) if iz else (32, 12, 52, 17), fill=C["cream"], outline=C["ink"]); pega(im, s, xx - 39, 96)
        return im
    im = giro(t, "gold", "orange", 5); cara(im, VEN("dir2"), 40, 72, t, None, b=.3 + .3 * abs(math.sin(t * 9))); cara(im, VEN("dir4"), 220, 72, t, None, b=.3 + .3 * abs(math.sin(t * 8 + 1))); dice(im, 96, 20, ["¡PRECIOSO!"], 20, t=16); return im


[son(ini(55) + k * .75, "galope", .5) for k in range(5)]; son(cuando(55, "Volvieron"), "viva", .5); son(cuando(55, "Volvieron") + .1, "pop")


def s_janin(t):
    b, c = cuando(56, "Y el nombre") - .1, cuando(56, "El ingeniero") - .1; im = oficina9("dusk", "mag", "dia", False).copy()
    if t < b: d = lapiz(im); s = silueta(retrato("janin"), "ink"); pega(im, s, 132, 70); texto(im, 193, 104, "?", 24, "gold", centro=True); mesa6(im, 180); return im
    cara(im, "janin", 60, 68, t, None, "normal" if t < c else "pillo", 1, b=.2 if b + .2 < t < b + .7 else 0); mesa6(im, 180); pega(im, amplia(lupa(16), 2), 178, 96); d = lapiz(im); r = random.Random(3)
    if b + .2 < t < b + 1.3: q = (t - b - .2) / 1.1; [d.rectangle((x, y, x + 2, y + 2), fill=C["sand"]) for x, y in ((190 + r.random() * 60 + 150 * q * r.random(), 110 + r.random() * 40 - 50 * q * r.random()) for _ in range(30))]
    entra(im, placa("HENRY JANIN", "ink", "cream", t=16), t, cuando(56, "Henry") - .1, 194, 16, 200); entra(im, placa("600 MINAS, 0 FALLOS", "ink", "gold"), t, c, 216, 48, 200); return im


son(cuando(56, "Y el nombre") + .2, "humo", .8); son(cuando(56, "Henry"), "brillo", .7); son(cuando(56, "El ingeniero"), "pop")


def s_sueldo(t):
    b = cuando(57, "y el derecho") - .1; im = giro(t, "slate", "navy", 3); cara(im, "janin", 14, 72, t, None, "normal" if t < b else "pillo", 1); rotulin(im, 268, 24, 176, "SUELDO", miles(2500 * cl((t - ini(57) - .2) / .8)) + " $")
    if t > b: [pega(im, accion9(), 188 + k * 14, 84 + k * 7 + 150 * (1 - sale(t - b - k * .1, .3))) for k in range(6) if t > b + k * .1]; t > cuando(57, "mil acciones") - .1 and pega(im, placa("1.000 ACCIONES", "ink", "gold"), 214, 66)
    if t > cuando(57, "a precio") - .1: s = gira(etiqueta8("10 $"), 6 * math.sin(t * 4)); pega(im, s, 312, 96)
    return im


[son(ini(57) + .3 + k * .12, "moneda", .5) for k in range(5)]; [son(cuando(57, "y el derecho") + k * .1, "papel", .5) for k in range(6)]; son(cuando(57, "a precio"), "pop")


def estacion9(t, q):
    """Un apeadero en mitad del desierto; q 0-1 trae el tren."""
    im = desierto(t, "verano"); d = lapiz(im); d.rectangle((0, 164, W, 172), fill=C["brown"]); [d.rectangle((x, 172, x + 8, 177), fill=C["choco"]) for x in range(0, W, 18)]; d.line((0, 163, W, 163), fill=C["slate"], width=2); d.rectangle((262, 92, 352, 150), fill=C["tan"], outline=C["ink"]); d.polygon([(252, 94), (307, 66), (362, 94)], fill=C["wine"], outline=C["ink"]); d.rectangle((296, 112, 318, 150), fill=C["choco"], outline=C["ink"]); d.rectangle((268, 98, 346, 110), fill=C["cream"], outline=C["ink"]); texto(im, 307, 100, "RAWLINS", 8, "ink", None, True); x = -330 + 256 * q; s = tren(); pega(im, s, x, 164 - s.height + 2); humareda(im, x + s.width - 30, 164 - s.height, t, 6); return im


def s_viaje(t):
    a, b, c = cuando(58, "Tren hasta") - .1, cuando(58, "Y luego") - .1, cuando(58, "Se pierde") - .2
    if t < a: im = desierto(t, "verano"); pega(im, nube(3, 54, "white"), 20 + 12 * (t - ini(58)), 12); pega(im, nube(5, 54, "white"), 250 + 9 * (t - ini(58)), 26); polvo9(im, t, "cream"); entra(im, placa("PRIMAVERA DE 1872", "ink", "gold", t=16), t, ini(58), 50, 60, -300); return im
    if t < b: return estacion9(t, sale(t - a, 1.8))
    im = desierto(t, "verano"); x = ve(t, b, fin(58), 150, 330) if t < c else ve(c, b, fin(58), 150, 330); cabalgata(im, t if t < c else c, x, 98); t > c and texto(im, x + 42, 70 + 3 * math.sin(t * 6), "?", 24, "gold", centro=True); return im


son(ini(58), "zas"); son(cuando(58, "Tren hasta"), "tren"); son(cuando(58, "Tren hasta") + .4, "silbato"); [son(cuando(58, "Y luego") + k * .75, "galope", .55) for k in range(3)]; son(cuando(58, "Se pierde"), "pop")


def s_vueltas(t):
    a, b, c = cuando(59, "Baja") - .1, cuando(59, "Da la") - .1, cuando(59, "Así") - .1
    if t < b:
        im = desierto(t, "verano"); d = lapiz(im); d.polygon([(110, 178), (170, 92), (222, 84), (292, 178)], fill=C["tan"], outline=C["ink"]); d.polygon([(222, 84), (292, 178), (226, 178)], fill=C["brown"]); q = ve(t, ini(59), a - .7, 0, 1) if t < a else 1 - ve(t, a, b, 0, 1); x = 116 + 78 * q; y = 176 - 88 * q; up = .98 < q; f = figura("arnold", "senala" if up else "anda", int(t * 8) % 4, t > a); pisa(im, f, x, y + 2); up and texto(im, 248, 30, "MMM...", 8, "ink", "white", True); [pisa(im, jinete(w, 0), 20 + k * 60, 214) for k, w in enumerate(("rubery", "harpc"))]; return im
    if t < c: im = desierto(t, "verano"); cabalgata(im, t, 300 - 170 * (t - b) - 60, 98, izq=True); return im
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["sand"]) for y in range(12, H, 14)]; d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=6); k = cl((t - c) / (fin(59) - c - .1)); pega(im, amplia(ovillo(int(k * 20) * 5), 1), 160, 40); rotulin(im, 82, 60, 110, "DÍA", str(1 + int(min(3, k * 4)))); d = lapiz(im); d.ellipse((248, 98, 256, 106), fill=C["red"], outline=C["ink"]); return im


pasos(ini(59), cuando(59, "Baja") - .6, .2); pasos(cuando(59, "Baja"), cuando(59, "Da la"), .16); son(cuando(59, "Da la"), "galope", .6); [son(cuando(59, "Así") + k * .33, "bip", .8) for k in range(4)]


def s_humor(t):
    b, c = cuando(60, "Y sin") - .1, cuando(60, "Que era") - .1
    if t < b: im = desierto(t, "ocaso"); [cara(im, w, x, 76, t, None, "firme", m) for w, x, m in (("rubery", 0, 1), ("harpc", 262, -1), ("janinc", 132, 0))]; [humo(im, x, 66, (t * 1.3 + x * .01) % .6) for x in (60, 192, 322)]; return im
    if t < c: im = desierto(t, "ocaso"); d = lapiz(im); d.ellipse((132, 34, 252, 154), fill=C["gold"], outline=C["ink"], width=2); d.ellipse((142, 44, 242, 144), fill=C["cream"], outline=C["ink"]); [texto(im, x, y, s, 8, "wine", None, True) for s, x, y in (("N", 192, 49), ("S", 192, 132), ("E", 233, 90), ("O", 151, 90))]; a = t * 9; d = lapiz(im); [d.polygon([(192 + 38 * m * math.cos(a), 94 + 38 * m * math.sin(a)), (192 + 6 * math.cos(a + 1.57), 94 + 6 * math.sin(a + 1.57)), (192 - 6 * math.cos(a + 1.57), 94 - 6 * math.sin(a + 1.57))], fill=C[q], outline=C["ink"]) for m, q in ((1, "red"), (-1, "slate"))]; return im
    im = giro(t, "tan", "brown", 4); cara(im, "arnold", 132, 66, t, None, "pillo", 0, guino=t > c + .8); return im


son(ini(60), "humo", .6); [son(cuando(60, "Y sin") + k * .2, "tic") for k in range(9)]; son(cuando(60, "Que era") + .8, "brillo", .8)
P += [(54, 0, s_versitio), (55, 0, s_vendados), (56, 0, s_janin), (57, 0, s_sueldo), (58, 0, s_viaje), (59, 0, s_vueltas), (60, 0, s_humor)]


# ============ 8. EL CAMPO ============
def s_meseta(t):
    a, b = cuando(61, "Una meseta") - .1, cuando(61, "Arnold señala") - .1; im = desierto(t, "verano"); entra(im, placa("4 DE JUNIO, 16:00", "ink", "gold"), t, cuando(61, "cuatro de la") - .1, 230, 12, 180); t > cuando(61, "a dos mil") - .1 and pega(im, placa("2.100 METROS", "ink", "cream"), 266, 34)
    if t < b: cabalgata(im, t if t < a else a, min(290, 40 + 60 * (min(t, a) - ini(61))), 98); return im
    [pisa(im, figura(w), x, 178) for w, x in (("rubery", 250), ("janinc", 290), ("harpc", 330))]; pega(im, amplia(figura("arnold", "senala", 0, False, -14), 2), 60, 40); return im


son(ini(61), "galope", .5); son(ini(61) + .8, "galope", .5); son(cuando(61, "a dos mil"), "pop", .6); son(cuando(61, "Arnold señala"), "zas", .7)


def s_porahi(t): im = desierto(t, "verano"); a = np.array(im); im = Image.fromarray(a).crop((0, 108, W, H)).resize((W * 2, 216), Image.NEAREST).crop((180, 0, 180 + W, H)); m = guante8(); s = cambia(amplia(guante9(), 2), {}); pega(im, gira(s, -34), 4, -20 + 3 * math.sin(t * 6)); [pega(im, bruta(q, 13, k), x, y) for k, (q, x, y) in enumerate((("diamante", 268, 128), ("rubi", 322, 96), ("diamante", 210, 168)))]; return im


@lru_cache(None)
def guante9():
    """Mano que señala, con manga marrón. 96x40."""
    c = capa(98, 42); d = lapiz(c); d.rectangle((0, 8, 38, 34), fill=C["tan"]); d.rectangle((0, 26, 38, 34), fill=C["brown"]); d.rectangle((36, 10, 44, 32), fill=C["cream"]); d.rounded_rectangle((42, 8, 70, 34), 5, fill=C["skin"]); d.rounded_rectangle((62, 9, 94, 18), 4, fill=C["skin"]); [d.line((60, y, 70, y), fill=C["skin2"], width=2) for y in (21, 27)]; d.rounded_rectangle((44, 28, 68, 35), 3, fill=C["skin2"]); return contorno(c)


son(ini(62), "pop")
RUB = [("diamante", "Un diamante"), ("diamante", "Y luego otro"), ("rubi", "Y un rubí"), ("zafiro", "Y zafiros")]


def s_grito(t):
    b = cuando(63, "Un diamante") - .1; im = desierto(t, "verano")
    if t < b: v = t > cuando(63, "pega un") - .1; cara(im, "rubery", 132 + (2 * math.sin(t * 40) if v else 0), 62, t, None, "susto" if v else "normal", 0, b=1 if v else 0); v and dice(im, 212, 14, ["¡AAAH!"], 14, t=16); return im
    x = 30
    for k, w in enumerate(("rubery", "harpc", "janinc")): pega(im, amplia(figura(w, "sentado"), 1), 30 + k * 130 + 6 * math.sin(t * 5 + k), 104)
    for k, (q, s) in enumerate(RUB): salta(im, gema(q, 54), t, cuando(63, s) - .05, 56 + k * 90, 64)
    return im


son(cuando(63, "pega un"), "viva", .8); [son(cuando(63, s), "brillo", .8) for _, s in RUB]


def s_esmeraldas(t):
    b = cuando(64, "Harpending") - .1; im = desierto(t, "verano")
    if t < b: salta(im, gema("esmeralda", 110), t, ini(64) - .1, 192, 84); [destello(im, x, y, t + x) for x, y in ((160, 60), (232, 66))]; return im
    cara(im, "harp", 132, 60, t, None, "susto", 0); s = gira(sombrero9("green", "pine"), 180); puno(im, 306, 150, 26, 0, 24, (10, 13, 15), 4); pega(im, s, 262, 140); entra(im, placa("ASBURY HARPENDING", "ink", "cream"), t, b + .1, 14, 14, -190); return im


@lru_cache(None)
def sombrero9(c1="tan", c2="brown"):
    c = capa(92, 46); d = lapiz(c); d.polygon([(22, 34), (26, 12), (34, 5), (46, 10), (58, 4), (66, 12), (70, 34)], fill=C[c1]); d.polygon([(58, 4), (66, 12), (70, 34), (60, 34)], fill=C[c2]); d.rectangle((22, 26, 70, 34), fill=C["ink"]); d.polygon([(0, 38), (10, 32), (82, 32), (91, 38), (78, 43), (14, 43)], fill=C[c1]); return contorno(c)


son(ini(64), "brillo", .9); son(cuando(64, "Harpending"), "pop")


@lru_cache(None)
def ostra9(k=1):
    """Ostra con su perla; k 0 cerrada, 1 abierta. 70x56."""
    c = capa(72, 58); d = lapiz(c)
    if k: d.pieslice((6, 0, 66, 56), 180, 360, fill=C["slate"]); d.pieslice((11, 5, 61, 50), 180, 360, fill=C["blush"]); [d.line((36, 28, 36 + 24 * math.cos(a), 28 - 21 * math.sin(a)), fill=C["mag"]) for a in (.5, 1.1, 1.57, 2.0, 2.6)]
    d.pieslice((4, 8, 68, 56), 0, 180, fill=C["slate"]); d.line((6, 32, 66, 32), fill=C["grey"], width=3); [d.arc((14 + q * 10, 30, 30 + q * 10, 54), 0, 120, fill=C["coal"]) for q in range(4)]
    if k: d.ellipse((27, 18, 45, 36), fill=C["white"], outline=C["ink"]); d.ellipse((31, 21, 36, 26), fill=C["ice"])
    return contorno(c)


def s_perlas(t):
    b = cuando(65, "unas perlas") - .15; im = desierto(t, "verano"); r = random.Random(2); [pega(im, bruta(("diamante", "rubi", "zafiro", "esmeralda")[k % 4], 15, k), 190 + r.randrange(180), 132 + r.randrange(50)) for k in range(22)]; cara(im, "harpv", 24, 72, t, 65, "normal", 1); k = rebote(t - b, .4) if t > b else 0; k and pega(im, amplia(ostra9(), 2), 206, 216 - 130 * k); k > .9 and [destello(im, x, y, t + x) for x, y in ((276, 130), (300, 110))]; return im


son(cuando(65, "unas perlas"), "burbujas", 1.2); son(cuando(65, "unas perlas") + .4, "brillo", .8)


def s_descuido(t):
    im = pared("wine", "mag").copy(); d = lapiz(im); d.rectangle((168, 14, 366, 186), fill=C["cream"], outline=C["ink"]); d.rectangle((168, 14, 366, 34), fill=C["brown"]); texto(im, 267, 20, "LISTA DE LA COMPRA", 8, "gold", None, True)
    for k, s in enumerate(("DIAMANTES", "RUBÍES", "ZAFIROS", "PERLAS")): texto(im, 206, 50 + k * 32, s, 16, "ink" if k < 3 else "red", None); visto(im, 188, 58 + k * 32, 9) if k < 3 else cruz(im, 188, 58 + k * 32, 8, 5)
    cara(im, "arnold", 30, 72, t, None, "pena", 1); return im


son(ini(66), "tacha"); son(ini(66) + .5, "caida", .4)


@lru_cache(None)
def plato9(): c = capa(40, 40); d = lapiz(c); d.ellipse((1, 1, 38, 38), fill=C["ice"]); d.ellipse((8, 8, 31, 31), fill=C["white"], outline=C["sky"]); return contorno(c)


def s_platos(t):
    b = cuando(67, "nadie") - .1; im = desierto(t, "noche"); [cara(im, w, x, y + 4 * math.sin(t * 4 + x), t, None, "pillo", m, b=.5 * abs(math.sin(t * 5 + x)) if t > b else 0) for w, x, y, m in (("harpc", -16, 62, 1), ("janinc", 62, 56, 1), ("rubery", 202, 56, -1), ("arnold", 280, 62, -1))]
    if t > b: [pega(im, plato9(), x, 142 + 8 * math.sin(t * 7 + x)) for x in (24, 102, 242, 320)]; d = lapiz(im); [(d.ellipse((x + 4 * math.sin(t * 3 + x), y, x + 5 + 4 * math.sin(t * 3 + x), y + 4), fill=C["gold"]), d.line((x + 5 + 4 * math.sin(t * 3 + x), y + 2, x + 5 + 4 * math.sin(t * 3 + x), y - 12), fill=C["gold"], width=2)) for x, y in ((40 + k * 46, 58 - ((t * 20 + k * 19) % 46)) for k in range(7))]; [destello(im, x + 20, 156, t * 2 + x) for x in (24, 102, 242, 320)]
    fuego(im, 169, 188, t, 1.45); return luz(im, 192, 150, 150, "ink", 170)


son(ini(67), "mecha", .5); [son(cuando(67, "nadie") + k * .3, "bip" if k % 2 else "tic", .7) for k in range(9)]


def s_silbato9(t):
    b, c = cuando(68, "Como el") - .1, cuando(68, "¿Eso") - .1; im = _desierto("alba").copy()
    cara(im, "harpc", 34, 72, t, None, "normal" if t < c else "susto", 0 if t < b else 1)
    if t > b: q = (t - b) % 1.4; d = lapiz(im); [d.arc((296 - r, 108 - r * .6, 296 + r, 108 + r * .6), 200, 340, fill=C["cream"]) for r in (10 + q * 30, 4 + q * 20)]; humo(im, 300, 112, q * .3, .8); texto(im, 296, 72 - 4 * q, "PIIII", 8, "cream", "ink", True)
    if t > c: dice(im, 150, 30, ["¿ESO NO ES", "UN TREN?"], 14)
    return im


son(cuando(68, "Como el"), "silbato", .22); son(cuando(68, "Como el") + 1.3, "silbato", .16); son(cuando(68, "¿Eso"), "pop")


def s_sonrie(t):
    b = cuando(69, "El tren") - .1; im = _desierto("alba").copy(); cara(im, "arnold", 34, 66, t, None, "pillo", 1, b=.5 * abs(math.sin(t * 12)) if t > b else 0)
    if t > b: rotulin(im, 280, 40, 180, "SEGÚN ARNOLD", str(int(160 * cl((t - b) / 1.3))) + " KM"); d = lapiz(im); d.line((196, 104, 196 + 168 * cl((t - b) / 1.3), 104), fill=C["gold"], width=4)
    return im


son(ini(69), "pop", .6); [son(cuando(69, "El tren") + k * .13, "tic", .8) for k in range(10)]


def s_colina(t):
    b = cuando(70, "Los cuatro") - .1
    if t < b:
        im = desierto(t, "verano"); s = tren(); q = (t - ini(70)) / (b - ini(70)); x = -300 + 560 * q; humareda(im, x + s.width - 36, 92, t, 6); pega(im, s, x, 90); d = lapiz(im); a = np.array(_desierto("verano")); d.polygon([(-4, 160), (70, 134), (180, 148), (290, 130), (W, 152), (W, H), (-4, H)], fill=C["tan"], outline=C["ink"]); [_mata9(d, x, y) for x, y in ((40, 168), (120, 180), (250, 170), (340, 190), (190, 196))]
        pisa(im, figura("harpc", "pie"), 96, 152); pisa(im, figura("arnold", "senala", 0, True), 150, 156); rotulin(im, 292, 12, 170, "EN REALIDAD", "< 80 KM", "mint"); return im
    im = teatro9(t); d = lapiz(im); im = desierto(t, "verano"); cabalgata(im, t, 230, 92, ("arnold", "janinc", "harpc")); pega(im, _marco9(), 0, 0); return im


def _mata9(d, x, y): [d.line((x, y, x + q * 4, y - 12 + abs(q) * 2), fill=C["green" if q % 2 else "mint"]) for q in range(-3, 4)]


son(ini(70), "tren", 1.0); son(ini(70) + .5, "silbato", .9); son(cuando(70, "Los cuatro"), "telon", .9)
P += [(61, 0, s_meseta), (62, 0, s_porahi), (63, 0, s_grito), (64, 0, s_esmeraldas), (65, 0, s_perlas), (66, 0, s_descuido), (67, 0, s_platos), (68, 0, s_silbato9), (69, 0, s_sonrie), (70, 0, s_colina)]


# ============ 9. EL INGENIERO ============
@lru_cache(None)
def batea9(): c = capa(94, 34); d = lapiz(c); d.polygon([(2, 8), (90, 8), (72, 30), (20, 30)], fill=C["slate"]); d.ellipse((2, 2, 90, 16), fill=C["grey"], outline=C["ink"]); d.ellipse((10, 4, 82, 14), fill=C["tan"]); return contorno(c)


def s_grava(t):
    b = cuando(71, "y salieron") - .1; im = desierto(t, "verano"); d = lapiz(im); d.polygon([(214, 190), (252, 120), (306, 104), (356, 130), (380, 190)], fill=C["tan"], outline=C["ink"]); r = random.Random(4); [d.ellipse((x, y, x + 5, y + 4), fill=C[r.choice(("sand", "grey", "brown"))]) for x, y in ((r.randrange(240, 356), r.randrange(134, 186)) for _ in range(50))]
    cara(im, "janinc", 40, 58, t, None, "normal", 0, ojos=True); o = 5 * math.sin(t * 9); s = batea9(); pega(im, amplia(s, 2), 8 + o, 134); n = int(cl((t - ini(71) - 1.0) / 3) * 12); [pega(im, bruta("diamante", 12, k), 48 + (k * 23) % 92 + o, 140 + (k * 7) % 8) for k in range(n)]
    if t < b: t > cuando(71, "tonelada") - .1 and pega(im, placa("1.500 KILOS DE GRAVA", "ink", "cream"), 206, 82)
    else: rotulin(im, 292, 40, 164, "QUILATES", "+ " + str(int(800 * cl((t - b) / 1.2))))
    return im


[son(ini(71) + .3 + k * .35, "ola" if k == 0 else "caida", .3) for k in range(9)]; [son(cuando(71, "y salieron") + k * .12, "tic", .8) for k in range(10)]


def s_preguntas(t):
    b = cuando(72, "Se puso") - .1; im = giro(t, "slate", "navy", 2); cara(im, "janin", 20, 72, t, None, "normal", 1, ojos=True if t > b else None)
    if t < b: dice(im, 130, 26, ["¿QUÉ HACEN", "AQUÍ?"], 14, pensar=True, t=16); t > cuando(72, "qué hacían") + .4 and cruz(im, 222, 52, 26, 8); return im
    k = sale(t - b, .3); pega(im, amplia(abaco9(int(t * 7)), 1), 172, 26 + 170 * (1 - k)); pega(im, placa("¿CUÁNTOS HABRÁ?", "ink", "gold"), 204, 164); return im


@lru_cache(None)
def abaco9(p=0, rojo=False):
    c = capa(180, 126); d = lapiz(c); d.rectangle((2, 2, 176, 122), outline=C["brown"], width=8); g = random.Random(p)
    for k in range(5):
        y = 22 + k * 20; d.line((8, y, 170, y), fill=C["sand"], width=2); n = g.randrange(1, 8)
        for j in range(8): x = 18 + j * 15 + (26 if j >= n else 0); d.ellipse((x, y - 7, x + 12, y + 7), fill=C[("red", "gold", "sky", "mint", "blush")[k]], outline=C["ink"])
    return contorno(c)


son(cuando(72, "qué hacían") + .4, "tacha", .8); [son(cuando(72, "Se puso") + .2 + k * .14, "tecla", 1.0) for k in range(12)]


@lru_cache(None)
def plano9():
    """El terreno visto desde arriba."""
    im = Image.new("RGBA", (W * 2, H * 2), C["sand"]); d = lapiz(im); r = random.Random(3)
    for n in range(14): d.line([(q * 24, 20 + n * 32 + 16 * math.sin(q * .4 + n) + 6 * math.sin(q * 1.1)) for q in range(34)], fill=C["tan"], width=2)
    [d.ellipse((x, y, x + r.randrange(4, 11), y + r.randrange(3, 8)), fill=C[r.choice(("green", "pine", "tan"))]) for x, y in ((r.randrange(768), r.randrange(432)) for _ in range(160))]; return im


def s_estacas(t):
    b = cuando(73, "Lo sembrado") - .1; im = plano9().resize((W, H), Image.NEAREST); d = lapiz(im); k = cl((t - ini(73)) / 2.2); Q = [(24, 24), (360, 24), (360, 168), (24, 168), (24, 24)]; L = [math.dist(a, z) for a, z in zip(Q, Q[1:])]; tot = sum(L); s = k * tot; n = 0
    for (a, z), l in zip(zip(Q, Q[1:]), L):
        m = int(l // 24)
        for j in range(m):
            if (n + j * 24) < s: x = a[0] + (z[0] - a[0]) * j / m; y = a[1] + (z[1] - a[1]) * j / m; d.rectangle((x - 2, y - 10, x + 2, y + 2), fill=C["wine"], outline=C["ink"]); d.polygon([(x + 2, y - 10), (x + 9, y - 7), (x + 2, y - 4)], fill=C["red"])
        n += l
    if t < b: rotulin(im, 192, 74, 190, "RECLAMADO", "12 KM "); texto(im, 234, 90, "2", 8, "gold"); return im
    q = sale(t - b, .8); d.rectangle((189, 94, 194, 97), fill=C["gold"], outline=C["red"]); r = 60 - 46 * q; d.ellipse((192 - r, 96 - r, 192 + r, 96 + r), outline=C["red"], width=3)
    if t > b + .7: z = sale(t - b - .7, .3); d = lapiz(im); d.line((204, 104, 236, 122), fill=C["red"], width=2); m = campo9().crop((0, 0, 120, 78)); pega(im, m, 232 + 160 * (1 - z), 92); texto(im, 292, 82, "LO SEMBRADO", 8, "wine", "cream", True) if z > .9 else None
    return im


@lru_cache(None)
def campo9():
    """Medio campo de fútbol visto desde arriba, con piedras."""
    c = capa(120, 78); d = lapiz(c); d.rectangle((0, 0, 119, 77), fill=C["green"], outline=C["ink"]); [d.rectangle((x, 1, x + 13, 76), fill=C["pine"]) for x in range(1, 118, 28)]; d.rectangle((5, 5, 114, 72), outline=C["white"]); d.rectangle((5, 20, 32, 57), outline=C["white"]); d.arc((98, 22, 132, 56), 90, 270, fill=C["white"]); d.line((114, 5, 114, 72), fill=C["white"]); r = random.Random(2); [pega(c, bruta(r.choice(("diamante", "rubi", "zafiro")), 8, k), r.randrange(8, 104), r.randrange(6, 64)) for k in range(18)]; return c


[son(ini(73) + .1 + k * .16, "golpe", .35) for k in range(13)]; son(cuando(73, "Lo sembrado") + .7, "zas"); son(cuando(73, "medio campo"), "pito", .7)


def s_riquisimo(t):
    k = cl((t - ini(74)) / .9); im = giro(t, "mag", "dusk", 5); cara(im, "janin", 14, 72, t, None, "pillo", 1); pega(im, hoja8("INFORME", ("H. JANIN",), 170, 130), 180, 24 - 150 * (1 - sale(t - ini(74), .4))); d = lapiz(im); [d.line((194, y, 194 + 140 * cl(k * 6 - j), y), fill=C["slate"], width=2) for j, y in enumerate(range(76, 124, 8)) if k * 6 > j]; sella(im, "RIQUÍSIMO", t, cuando(74, "riquísimo") - .05, 266, 112, "red", 9, 16); return im


son(ini(74), "papel"); [son(ini(74) + .3 + k * .12, "pluma" if k == 0 else "tecla", .7) for k in range(8)]; son(cuando(74, "riquísimo"), "sello", 1.2)


def s_prensa9(t):
    b = cuando(75, "con veinticinco") - .1; im = giro(t, "tan", "brown", 4); k = sale(t - ini(75), .4); pega(im, gira(prensa8(("DIAMANTES", "EN EL OESTE"), 160, 130, "SAN FRANCISCO, 1872"), 5 + 340 * (1 - k)), 6, 24)
    if t > b: [pisa(im, figura("obrero9", "viva" if (int(t * 5) + j) % 2 else "pie"), 204 + (j % 9) * 20, 86 + (j // 9) * 28) for j in range(int(cl((t - b) / .9) * 25))]
    if t > cuando(75, "un millón") - .1: rotulin(im, 280, 146, 196, "AL MES", "1.000.000 $")
    return im


FIGURAS["obrero9"] = ("blue", "sky", "brown", "choco", "gorra", "tan")
son(ini(75), "prensa", .8); [son(cuando(75, "con veinticinco") + k * .07, "tecla", .7) for k in range(13)]; son(cuando(75, "un millón"), "moneda", 1.1)
P += [(71, 0, s_grava), (72, 0, s_preguntas), (73, 0, s_estacas), (74, 0, s_riquisimo), (75, 0, s_prensa9)]


# ============ 10. EL NEGOCIO ============
def s_sede(t):
    b, c = cuando(76, "nace") - .1, cuando(76, "Diez") - .1; im = sanfran("dia"); [pega(im, nube(s, 54, "white"), x + 9 * (t - ini(76)), y) for s, x, y in ((2, 20, 34), (5, 150, 50))]; n = 0 if t < b else min(4, 1 + int((t - b) * 3.2))
    if n: s = sede9(n); q = (t - b) * 3.2 % 1; pega(im, s, 12, 186 - s.height + (4 * (1 - q) if t < b + 1.2 else 0)); t < b + 1.3 and humo(im, 90, 186, q * .5)
    entra(im, placa("VERANO DE 1872", "ink", "gold"), t, ini(76), 250, 12, 150); t > c and rotulin(im, 276, 40, 208, "CAPITAL", miles(10000000 * cl((t - c) / 1.0)) + " $"); return im


[son(cuando(76, "nace") + k * .31, "golpe", .8) for k in range(4)]; [son(cuando(76, "Diez") + k * .12, "moneda", .5) for k in range(8)]


def s_ricos(t):
    im = giro(t, "wine", "ink", 3); n = int(cl((t - ini(77)) / 1.1) * 25)
    for k in range(n): x, y = 14 + (k % 9) * 28 + (14 if k // 9 % 2 else 0), 30 + (k // 9) * 34; f = figura(f"dir{(k * 3) % 5}").crop((8, 0, 44, 36)); pega(im, f, x, y)
    b = cuando(77, "ochenta") - .1
    if t > b: [pega(im, moneda(5), 30 + (k * 37) % 250, (60 + k * 31 + t * 190) % 130 + 60) for k in range(12)]; rotulin(im, 322, 60, 112, "CADA UNO", "80.000", "gold"); rotulin(im, 144, 146, 204, "EN TOTAL", miles(2000000 * cl((t - b) / .9)) + " $", "mint")
    return im


[son(ini(77) + k * .09, "pop", .35) for k in range(12)]; [son(cuando(77, "ochenta") + k * .12, "moneda", .6) for k in range(8)]


def s_mapac(t):
    im = despacho8("abogados").copy(); k = sale(t - ini(78) - .1, .7); T = [cuando(78, s) - .1 for s in ("Barranco", "Llano", "Hondonada")]; n = sum(t > x for x in T); s = mapa_cia(n); h = max(10, int(s.height * k)); s2 = capa(s.width, h); pega(s2, s.crop((0, 0, s.width, h)), 0, 0); pega(im, s2, 66, 14); d = lapiz(im); d.rectangle((60, 12 + h - 8, 326, 12 + h), fill=C["brown"], outline=C["ink"])
    sx = ve(t, ini(78) + .5, ini(78) + 1.0, 0, -90); q = silla4("wine"); pega(im, gira(q, sx), 320, 138 - (0 if sx > -80 else -12)); return im


son(ini(78) + .1, "telon"); son(ini(78) + 1.0, "golpe", .9); [son(cuando(78, s), "brillo", .7) for s in ("Barranco", "Llano", "Hondonada")]


def s_vendio(t):
    b = cuando(79, "Entre los") - .1; im = giro(t, "green", "pine", 4); cara(im, "arnold", 10, 72, t, None, "pillo", 1)
    if t > b: cara(im, "slack", 104, 80, t, None, "normal", 1)
    n = min(18, int((t - ini(79)) * 7)); [pega(im, fajo(5), 226 + (k % 4) * 36, 154 - (k // 4) * 18) for k in range(n)]; t > b and rotulin(im, 270, 20, 212, "MÁS DE", miles(500000 * cl((t - cuando(79, "más de") + .2) / 1.2)) + " $"); return im


[son(ini(79) + k * .18, "papel", .5) for k in range(12)]; son(cuando(79, "medio millón"), "moneda", 1.2)


def s_casa9(t):
    b = cuando(80, "A Slack") - .1
    if t < b: im = porche9().copy(); q = sale(t - ini(80), .9); pisa(im, amplia(figura("arnold", "anda" if q < .95 else "viva", int(t * 7) % 4), 2), 60 + 160 * q, 182); entra(im, placa("KENTUCKY", "ink", "gold", t=16), t, cuando(80, "a Kentucky") - .1, 8, 24, -160); return im
    q = cl((t - b) / 2.0); im = desierto(t, "ocaso"); k = 1 - .97 * q ** .7; f = amplia(figura("slack", "anda", int(t * 7) % 4), 2); w, h = max(1, int(112 * k)), max(2, int(148 * k)); s = f.resize((w, h), Image.NEAREST); y = 196 - 78 * (1 - k); pega(im, s, 192 - w // 2, y - h); return im


pasos(ini(80), ini(80) + .9, .24); son(cuando(80, "y se compró"), "llaves", .9); pasos(cuando(80, "A Slack"), cuando(80, "A Slack") + 1.4, .24, .6); son(cuando(80, "A Slack") + 1.9, "tic", 1.0)


def s_janinv(t):
    b = cuando(81, "Treinta") - .1; im = pared("navy", "blue").copy(); cara(im, "janin", 26, 72, t, None, "pillo", 1); [pega(im, accion9(), 180 + k * 12, 40 + k * 6 - (120 * sale(t - ini(81) - .5 - k * .06, .4) if t > ini(81) + .5 + k * .06 else 0)) for k in range(6)]
    if t > b: rotulin(im, 268, 60, 176, "BENEFICIO", miles(30000 * cl((t - b) / .8)) + " $", "mint"); [pega(im, fajo(5), 196 + k * 38, 140) for k in range(4)]
    return im


[son(ini(81) + .5 + k * .08, "papel", .5) for k in range(6)]; [son(cuando(81, "Treinta") + k * .12, "moneda", .5) for k in range(6)]


def s_quince(t):
    im = desierto(t, "ocaso"); q = t - ini(82); [pisa(im, figura(("geo1", "ag0", "obrero9", "dir1", "ag2")[k % 5], "anda", int(t * 7 + k) % 4), -10 + 26 * k - 20 + 26 * q, 172 + (k % 3) * 10) for k in range(15)]; pega(im, placa("15 HOMBRES MÁS", "ink", "gold", t=16), 74, 22); return im


pasos(ini(82), fin(82), .14); son(ini(82), "zas", .5)


@lru_cache(None)
def navaja9(): c = capa(96, 30); d = lapiz(c); d.rounded_rectangle((2, 10, 48, 24), 6, fill=C["wine"]); [d.ellipse((x, 15, x + 4, 19), fill=C["gold"]) for x in (10, 36)]; d.polygon([(46, 11), (86, 11), (93, 18), (46, 22)], fill=C["ice"]); d.line((48, 13, 86, 13), fill=C["white"]); return contorno(c)


def s_navaja(t):
    b, c = cuando(83, "sacados") - .1, cuando(83, "¿Quién") - .1; im = giro(t, "orange", "wine", 4)
    if t < c: rotulin(im, 192, 24, 200, "DIAMANTES", str(int(286 * cl((t - ini(83)) / 1.6)))); puno(im, 192, 176, 14 + int(cl((t - ini(83)) / 1.6) * 40), 0, 96, (12, 15, 18), 3, ("diamante",)); t > b and pega(im, gira(amplia(navaja9(), 2), 24 + 8 * math.sin(t * 9)), 130, 70); return im
    [cara(im, w, x, 74, t, None, "pillo", m) for w, x, m in (("dir0", 2, 1), ("dir3", 132, 0), ("dir2", 262, -1))]; dice(im, 116, 14, ["¿YO? ¡NUNCA!"], 60, t=8); return im


[son(ini(83) + k * .14, "tic", .8) for k in range(12)]; [son(cuando(83, "sacados") + k * .25, "tacha", .5) for k in range(4)]; son(cuando(83, "¿Quién"), "pop")


def s_cola9(t):
    a, b = cuando(84, "Vender") - .1, cuando(84, "A todo") - .1; im = taquilla("ACCIONES").copy()
    if t < b:
        d = lapiz(im); d.rectangle((142, 28, 262, 128), fill=C["wine"], outline=C["ink"]); [d.line((143, y, 261, y), fill=C["choco"]) for y in range(36, 126, 8)]; pega(im, cartela("PRONTO"), 170, 60); t > a and (rotulin(im, 66, 40, 120, "ACCIONES", "100.000"), rotulin(im, 322, 40, 116, "A", "100 $", "mint")); mostrador(im); return im
    im = calle9("dia").copy(); n = 14; [pisa(im, figura(("obrero9", "ag0", "ag2", "padre8", "gacet8", "ag1", "zapatero")[k % 7]), 344 - 24 * k - 6 * (1 - sale(t - b, .4)) * k, 204 - 3 * (k % 2)) for k in range(int(cl((t - b) / .8) * n) + 1)]; [pisa(im, mujer(c, l), x, 206) for c, l, x in (("wine", "mag", 116), ("blue", "sky", 236))] if t > b + .6 else None; return im


son(ini(84), "golpe", .5); son(cuando(84, "cien mil"), "moneda"); son(cuando(84, "a cien"), "moneda"); pasos(cuando(84, "A todo"), fin(84) + .3, .12)
P += [(76, 0, s_sede), (77, 0, s_ricos), (78, 0, s_mapac), (79, 0, s_vendio), (80, 0, s_casa9), (81, 0, s_janinv), (82, 0, s_quince), (83, 0, s_navaja), (84, 0, s_cola9)]


# ============ 11. EL TREN ============
def s_trengeo(t):
    b = cuando(85, "viajan") - .1
    if t < b: im = desierto(t, "ocaso"); d = lapiz(im); d.rectangle((0, 164, W, 172), fill=C["brown"]); d.line((0, 163, W, 163), fill=C["slate"], width=2); x = -330 + 150 * (t - ini(85)); s = tren(); humareda(im, x + 300, 100, t, 6); pega(im, s, x, 102); entra(im, placa("6 DE OCTUBRE DE 1872", "ink", "gold"), t, ini(85) + .1, 200, 14, 200); return im
    im = vagon(t); cara(im, "geo0", 56, 66, t, None, "normal", 1); cara(im, "geo1", 208, 66, t, None, "normal", -1); pega(im, _mapita(), 164, 142); entra(im, placa("GEÓLOGOS DEL GOBIERNO", "ink", "cream"), t, cuando(85, "geólogos") - .1, 98, 14, 0, -40); return im


@lru_cache(None)
def _mapita():
    c = capa(66, 46); d = lapiz(c); d.polygon([(2, 6), (22, 2), (42, 6), (63, 2), (61, 40), (42, 44), (22, 40), (4, 44)], fill=C["cream"]); d.line((22, 2, 22, 40), fill=C["sand"]); d.line((42, 6, 42, 44), fill=C["sand"]); [d.arc((x, y, x + 22, y + 12), 180, 330, fill=C["tan"]) for x, y in ((6, 12), (24, 20), (38, 12), (10, 28), (32, 30))]; return contorno(c)


son(ini(85), "tren"); son(ini(85) + .9, "silbato", .8); son(cuando(85, "viajan"), "zas", .4)


def s_contentos(t):
    b = cuando(86, "que enseñan") - .1; im = vagon(t); [cara(im, w, x, y + 4 * math.sin(t * 5 + x), t, None, "pillo", m, b=.4 * abs(math.sin(t * 9 + x))) for w, x, y, m in (("dir2", 10, 72, 1), ("ag0", 254, 72, -1), ("dir1", 132, 64, 0))]
    if t > b: k = sale(t - b, .3); [(pega(im, gema(("diamante", "rubi", "diamante")[j], 26), x, 150 + 50 * (1 - k) - 6 * abs(math.sin(t * 4 + j))), destello(im, x + 12, 152, t + j)) for j, x in enumerate((58, 180, 302))]
    return im


son(ini(86), "viva", .3); son(cuando(86, "que enseñan"), "brillo", 1.0); son(cuando(86, "que enseñan") + .7, "brillo", .6)


@lru_cache(None)
def mapon9(hueco=False):
    """El mapa de los geólogos, lleno de anotaciones; hueco: el sitio en blanco."""
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); d.rectangle((16, 12, 368, 186), fill=C["cream"], outline=C["ink"]); r = random.Random(5)
    for n in range(12): d.line([(18 + q * 10, 26 + n * 14 + 7 * math.sin(q * .5 + n) + 4 * math.sin(q * .23 * n)) for q in range(35)], fill=C["sand"])
    for _ in range(60): x, y = r.randrange(24, 350), r.randrange(20, 172); k = r.randrange(3); (d.line((x, y, x + 12, y), fill=C["slate"]) if k == 0 else d.polygon([(x, y), (x + 5, y - 7), (x + 10, y)], outline=C["tan"], fill=C["sand"]) if k == 1 else d.ellipse((x, y, x + 3, y + 3), fill=C["wine"]))
    d.line([(20, 150), (90, 130), (150, 146), (220, 118), (300, 126), (366, 96)], fill=C["sky"], width=2)
    d.rectangle((0, 187, W, H), fill=C["brown"]); d.line((16, 186, 368, 186), fill=C["ink"])
    if hueco: d.ellipse((168, 62, 238, 114), fill=C["white"], outline=C["red"], width=2)
    return im


def s_gracia(t):
    a, b, c = cuando(87, "Llevaban") - .1, cuando(87, "Piedra") - .1, fin(87)
    if t < a: im = vagon(t); q = cl((t - ini(87)) / .8); [cara(im, w, x, 66, t, None, "normal" if q < .5 else "firme", m) for w, x, m in (("geo0", 56, 1), ("geo1", 208, 1))]; return im
    im = mapon9().copy(); n = min(5, 1 + int((t - a) / .45)); rotulin(im, 84, 30, 110, "AÑOS", str(n)); k = sale(t - b, .3) if t > b else 0
    k and [pega(im, _canto(j), 200 + j * 30, 132 + 60 * (1 - sale(t - b - j * .1, .3))) for j in range(5) if t > b + j * .1]; return im


@lru_cache(None)
def _canto(j): c = capa(28, 34); d = lapiz(c); d.ellipse((2, 2, 25, 20), fill=C[("grey", "tan", "slate", "sand", "brown")[j]]); d.arc((5, 5, 18, 16), 190, 280, fill=C["cream"]); d.rectangle((6, 20, 21, 31), fill=C["white"], outline=C["ink"]); texto(c, 14, 22, str(j + 1), 8, "ink", None, True); return contorno(c)


son(cuando(87, "Llevaban"), "papel"); [son(cuando(87, "Llevaban") + k * .45, "bip", .7) for k in range(5)]; [son(cuando(87, "Piedra") + k * .1, "golpe", .3) for k in range(5)]


def s_papelon(t):
    b = cuando(88, "menudo") - .1; im = mapon9(True).copy()
    if t < b: texto(im, 203, 76, "?", 24, "red", centro=True) if int(t * 4) % 2 or t > cuando(88, "y no lo") else None; pega(im, gema("diamante", 26), 191, 40 - 4 * abs(math.sin(t * 4))) if t < cuando(88, "y no lo") else None; return im
    im = vagon(t); [cara(im, w, x, 66, t, None, "susto", 0) for w, x in (("geo0", 56), ("geo1", 208))]; sudor(im, 158, 88, t); sudor(im, 310, 88, t + .4); return im


son(ini(88) + .4, "brillo", .5); son(cuando(88, "y no lo"), "bip", .8); son(cuando(88, "menudo"), "caida", .8)


def s_king(t):
    im = desierto(t, "ocaso"); k = sale(t - ini(89) + .05, .4); cara(im, "kingc", 40 - 160 * (1 - k), 60, t, None, "firme", 1); entra(im, placa("CLARENCE KING", "ink", "cream", t=16), t, cuando(89, "Clarence") - .1, 150, 40, 240); t > cuando(89, "King") and pega(im, placa("GEÓLOGO, 30 AÑOS", "ink", "gold"), 208, 74); return im


son(ini(89), "zas"); son(cuando(89, "Clarence"), "golpe", .9)


def s_arizona(t):
    b = cuando(90, "Los periódicos") - .1
    if t < b: im = giro(t, "dusk", "ink", 3); s = sobre8(170, 100, True, "SECRETO"); pega(im, gira(s, 4 * math.sin(t * 3)), 104, 46); return im
    im = mapa_usa(("arizona",)).copy()
    for k, (x, y) in enumerate(((8, 14), (108, 14), (196, 132), (208, 14))):
        if t > b + .15 * k: s = prensa8(("ARIZONA",), 74, 46, "DIARIO"); q = sale(t - b - .15 * k, .3); pega(im, s, x, y + (H - y) * (1 - q)); X, Y = CIUDAD["arizona"]; cx, cy = x + 37, y + 24; f = 1 - 26 / math.dist((cx, cy), (X, Y)); g = 44 / math.dist((cx, cy), (X, Y)); q > .9 and flecha(im, cx + (X - cx) * g, cy + (Y - cy) * g, cx + (X - cx) * f, cy + (Y - cy) * f, "red", 3)
    if t > cuando(90, "a más de") - .1: x0, y0 = CIUDAD["arizona"]; x1, y1 = CIUDAD["campo"]; pega(im, placa("+ DE 1.000 KM", "white", "wine"), 214, 102)
    return im


son(ini(90), "papel", .6); [son(cuando(90, "Los periódicos") + k * .15, "papel", .8) for k in range(4)]; son(cuando(90, "a más de"), "sello", .8)


def s_dedo(t):
    b, c = cuando(91, "y pusieron") - .1, cuando(91, "Aquí") - .1; im = mapon9().copy(); T = [ini(91) + .3, ini(91) + .8, ini(91) + 1.3, cuando(91, "miraron")]
    for (x, y, s), t0 in zip(((34, 24, "HAY TREN CERCA"), (222, 28, "UNA MESETA"), (30, 160, "MIRA AL NORTE"), (240, 156, "CUATRO DÍAS")), T):
        if t > t0: pega(im, placa(s, "ink", "gold"), x, y); d = lapiz(im); X, Y = x + ancho(s) // 2, y + 9; d.line((X, Y + (10 if y < 80 else -10), 203, 88), fill=C["red"], width=2)
    if t > b: k = sale(t - b, .7) if t < c else 1; s = guante9().transpose(Image.ROTATE_90); s = amplia(s, 2); pega(im, s, 203 - 27, 88 + 170 * (1 - k))
    if t > c: r = ((t - c) * 60) % 34; d = lapiz(im); d.ellipse((203 - r, 84 - r, 203 + r, 84 + r), outline=C["red"], width=2); pega(im, placa("AQUÍ", "white", "red", t=16), 176, 42)
    return im


[son(x, "pop", .6) for x in (ini(91) + .3, ini(91) + .8, ini(91) + 1.3, cuando(91, "miraron"))]; son(cuando(91, "Aquí") - .05, "golpe", 1.2)


def s_cabalga(t):
    b = cuando(92, "Y allí") - .1; im = desierto(t); q = t - ini(92)
    if t < b:
        cabalgata(im, t, 90 + 78 * q, 96, ("kingc", "geo0", "geo1")); nieve(im, t * 2.4, 130, 44, 8); entra(im, placa("CINCO DÍAS A CABALLO", "ink", "cream"), t, ini(92) + .1, 200, 14, 200) if t < cuando(92, "con el") + 2 else None; return im
    k = (t - b) / (fin(92) - b); s = letrero9(((" ", "ink"),), 0); z = .35 + .3 * k; s = s.resize((int(s.width * z), int(s.height * z)), Image.NEAREST); d = lapiz(im); d.rectangle((189, 118, 194, 176), fill=C["brown"], outline=C["ink"]); pega(im, s, 192 - s.width // 2, 118 - s.height // 2); pisa(im, jinete("kingc", 0), 50, 208); return im


[son(ini(92) + k * .75, "galope", .6) for k in range(3)]; son(ini(92) + .2, "humo", .9); son(cuando(92, "Y allí") + .1, "humo", .8)


def s_letrero9(t):
    im = desierto(t); a = 3 * math.sin(t * 3); d = lapiz(im); d.rectangle((182, 60, 202, H), fill=C["brown"], outline=C["ink"], width=2); s = letrero9((("PROPIEDAD PRIVADA", "ink"), ("FIRMADO: H. JANIN", "wine"))); s = amplia(s, 2); pega(im, gira(s, a), 14, 30); nieve(im, t * 2, 60, 40, 3); return im


son(ini(93), "humo", .7); son(ini(93) + .2, "cuerda", .6)
P += [(85, 0, s_trengeo), (86, 0, s_contentos), (87, 0, s_gracia), (88, 0, s_papelon), (89, 0, s_king), (90, 0, s_arizona), (91, 0, s_dedo), (92, 0, s_cabalga), (93, 0, s_letrero9)]


# ============ 12. EL SEGUNDO AGUJERO ============
def s_hartaron(t):
    b = cuando(94, "Lo escribió") - .1; im = desierto(t); cara(im, "kingc", 30, 66, t, None, "pillo" if t < b else "normal", 1 if t < b else 0); n = min(30, int((t - ini(94)) * 12)); puno(im, 270, 176, n, 0, 56, (12, 15, 18), 5)
    if t < b: [pega(im, bruta(("diamante", "rubi")[k % 2], 13, k), 200 + (k * 41) % 130, 70 + ((t * 170 + k * 36) % 100)) for k in range(5)]
    else: pega(im, gira(hoja8("INFORME DE KING", (("CONVENCIDOS", "wine"),), 150, 90), -4), 196, 30)
    return im


[son(ini(94) + .1 + k * .17, "tic", .8) for k in range(12)]; son(cuando(94, "Lo escribió"), "pluma", .9)


def s_convencidos(t):
    b = cuando(95, "se van") - .1; im = desierto(t, "noche"); d = lapiz(im); d.polygon([(40, 186), (192, 24), (344, 186)], fill=C["cream"], outline=C["ink"]); d.polygon([(192, 24), (344, 186), (260, 186)], fill=C["sand"]); d.polygon([(110, 186), (192, 70), (274, 186)], fill=C["coal"], outline=C["ink"]); c = fin(95) - .55
    cara(im, "king", 132, 86 + 2 * math.sin(t * 2), t, None, "pillo" if t < c else "normal", 0, ojos=True if t < c else False); d = lapiz(im); d.rectangle((108, 168, 276, H), fill=C["wine"], outline=C["ink"]); d.rectangle((108, 164, 276, 172), fill=C["cream"], outline=C["ink"])
    if t < c: [texto(im, 262 + 12 * k, 96 - k * 18, "Z", 8 + 8 * (k > 0), "white") for k in range(2)]
    else: texto(im, 246, 72, "!", 24, "gold", centro=True)
    return im


son(ini(95), "humo", .4); son(fin(95) - .55, "bip", 1.2)


def s_quedaron(t):
    a, b = cuando(96, "E hicieron") - .1, cuando(96, "Buscar") - .1; im = desierto(t); d = lapiz(im)
    for x, s, q in ((84, "AQUÍ HAY", "green"), (284, "AQUÍ NO HAY", "wine")): d.rectangle((x - 3, 100, x + 3, 160), fill=C["brown"], outline=C["ink"]); p = placa(s, "cream", q); pega(im, p, x - p.width // 2, 84)
    puno(im, 84, 176, 14, 0, 40, (9, 12), 3); q = ve(t, a, a + 1.6, 0, 1) if t > a else 0; x = 118 + 150 * q; pega(im, amplia(figura("kingc", "anda" if 0 < q < 1 else "pie" if q < 1 or t < b else "sentado", int(t * 7) % 4), 1), x - 28, 104); [pisa(im, figura(w, "pie"), 60 + 24 * k, 206) for k, w in enumerate(("geo0", "geo1"))]
    if t > b: k = sale(t - b, .3); r = 44; d = lapiz(im); pega(im, amplia(lupa(18), 2), 262 + 5 * math.sin(t * 3), 120 + 90 * (1 - k))
    return im


pasos(cuando(96, "E hicieron"), cuando(96, "E hicieron") + 1.6, .24); son(cuando(96, "Buscar"), "zas", .8)


def s_uno(t):
    b, c = cuando(97, "salían") - .1, cuando(97, "La naturaleza") - .1; im = lamina(1, "UN DIAMANTE, DOCE RUBÍES").copy()
    if t < c:
        for f in range(2 if t < b else 2):
            y = 62 + f * 58; t > cuando(97, "Por cada") - .1 and pega(im, gema("diamante", 34), 72, y - 4); n = int(cl((t - b) / .9) * 12); [pega(im, bruta("rubi", 18, k), 124 + (k % 6) * 38, y - 10 + (k // 6) * 24) for k in range(n)]
        t > b and texto(im, 116, 66, "+", 8, "ink", None); return im
    pega(im, abaco9(int(t * 6)), 62, 46); d = lapiz(im); n = _hoja_arbol(); pega(im, n, 262, 66 + 3 * math.sin(t * 3)); dice(im, 250, 36, ["UNA, DOS..."], 40); return im


@lru_cache(None)
def _hoja_arbol():
    """Un pino que hace cuentas."""
    c = capa(84, 104); d = lapiz(c); d.rectangle((36, 82, 48, 102), fill=C["brown"]); [d.polygon([(42, y), (42 + w, y + 34), (42 - w, y + 34)], fill=C[q]) for y, w, q in ((52, 38, "pine"), (28, 31, "green"), (4, 23, "pine"))]; [d.ellipse((x, 50, x + 12, 62), fill=C["white"], outline=C["ink"]) for x in (28, 45)]; [d.rectangle((x, 54, x + 3, 58), fill=C["ink"]) for x in (31, 48)]; d.line((36, 70, 50, 70), fill=C["ink"], width=2); return contorno(c)


son(ini(97), "campana", .6); son(cuando(97, "Por cada"), "brillo", .6); [son(cuando(97, "salían") + k * .075, "tic", .9) for k in range(12)]; [son(cuando(97, "La naturaleza") + .2 + k * .16, "tecla", .9) for k in range(10)]


def s_dosp(t):
    b = cuando(98, "no había") - .1; im = lamina(2, "TIERRA SIN TOCAR").copy(); d = lapiz(im); d.rectangle((66, 92, 206, 176), fill=C["brown"], outline=C["ink"]); d.line((66, 92, 206, 92), fill=C["green"], width=4); [_mata9(d, x, 92) for x in (84, 130, 184)]; d.rectangle((222, 92, 360, 176), fill=C["tan"], outline=C["ink"]); [d.arc((x, y, x + 22, y + 10), 180, 330, fill=C["brown"], width=2) for x, y in ((230, 100), (262, 108), (300, 98), (330, 112), (244, 128), (284, 134), (322, 138))]; texto(im, 136, 70, "INTACTA", 8, "pine", None, True); texto(im, 291, 70, "REMOVIDA", 8, "wine", None, True); [pega(im, bruta(("diamante", "rubi")[k % 2], 14, k), 232 + (k * 27) % 112, 106 + (k * 19) % 52) for k in range(9)]
    if t > b: k = rebote(t - b, .35); s = amplia(placa("0", "white", "ink", t=24), 1); pega(im, s, 136 - s.width // 2, 118 - 120 * (1 - k))
    return im


son(ini(98), "campana", .6); [son(ini(98) + .8 + k * .35, "tacha", .4) for k in range(4)]; son(cuando(98, "no había"), "golpe", .8)


def s_tresp(t):
    b = cuando(99, "Un par") - .1; im = lamina(3, "ENCIMA DE UNA ROCA PELADA").copy(); d = lapiz(im); d.polygon([(90, 176), (104, 120), (150, 104), (290, 104), (330, 126), (346, 176)], fill=C["grey"], outline=C["ink"]); d.polygon([(290, 104), (330, 126), (346, 176), (300, 176)], fill=C["slate"]); [d.line(q, fill=C["slate"], width=2) for q in ([(120, 140), (170, 130)], [(190, 160), (250, 148)])]
    q = max(0, t - b - .35); [pega(im, bruta("rubi", 17, k), 138 + k * 24 + 250 * max(0, q - k * .1) ** 1.6, 90 - 40 * max(0, q - k * .1) + (4 if k % 2 else 0)) for k in range(6)]
    if t > b: d = lapiz(im); [d.arc((40 + ((t * 230 + k * 97) % 330), 60 + k * 16, 90 + ((t * 230 + k * 97) % 330), 76 + k * 16), 180, 350, fill=C["sky"], width=2) for k in range(6)]; [d.rectangle((x, y, x + 2, y + 2), fill=C["sky"]) for x, y in (((k * 67 + t * 260) % 350 + 20, 50 + (k * 31) % 120) for k in range(22))]
    return im


son(ini(99), "campana", .6); son(cuando(99, "Un par"), "humo", 1.2); son(cuando(99, "Un par") + .7, "ola", .9)


def s_cuatrop(t):
    T = [cuando(100, s) - .08 for s in ("Diamantes", "rubíes", "esmeraldas", "zafiros", "amatistas")]; b = cuando(100, "Eso no") - .1
    if t < b:
        im = lamina(4, "TODO JUNTO").copy(); [salta(im, gema(q, 48), t, t0, 94 + k * 62, 104, .3) for k, (q, t0) in enumerate(zip(("diamante", "rubi", "esmeralda", "zafiro", "amatista"), T))]
        if t > cuando(100, "Todo") - .1: d = lapiz(im); d.rounded_rectangle((62, 72, 366, 136), 8, outline=C["wine"], width=3)
        return im
    im = desierto(t, "nieve"); c = cuando(100, "Es un escaparate") - .1
    if t < c: pega(im, mina9().crop((130, 60, 256, 180)), 129, 66); d = lapiz(im); d.rectangle((128, 65, 255, 186), outline=C["ink"], width=2); cruz(im, 192, 126, 40, 13); return im
    k = rebote(t - c, .5); pega(im, escaparate9(), 90, 52 - 190 * (1 - k)); [destello(im, 124 + j * 34, 130, t * 1.3 + j * .3) for j in range(5)]; pisa(im, figura("kingc"), 340, 194); return im


son(ini(100), "campana", .6); [son(cuando(100, s), "pop", .8) for s in ("Diamantes", "rubíes", "esmeraldas", "zafiros", "amatistas")]; son(cuando(100, "Eso no") + .3, "tacha", .8); son(cuando(100, "Es un escaparate") + .1, "golpe", 1.1); son(cuando(100, "Es un escaparate") + .5, "brillo", .8)


def s_cincop(t):
    a, b = cuando(101, "Unos") - .1, cuando(101, "y otros") - .1; im = lamina(5, "LOS HORMIGUEROS").copy(); s1, s2 = hormiguero(False, False, False), hormiguero(False, True, False); q = (150, 72)
    if t > ini(101) + .4: [pega(im, s.resize(q, Image.NEAREST), x, 92) for s, x in ((s2, 60), (s1, 214))]
    if t > a: pega(im, placa("CON RUBÍ", "white", "wine"), 98, 66)
    if t > b: pega(im, placa("SIN RUBÍ", "ink", "cream"), 252, 66)
    pega(im, hormiga(.5, int(t * 8)), 236 + 40 * math.sin(t), 160); return im


son(ini(101), "campana", .7); son(cuando(101, "Unos"), "brillo", .7); son(cuando(101, "y otros"), "pop", .6)


def s_corte5(t):
    a, b, c = cuando(102, "tenían un segundo") - .1, cuando(102, "con la piedra") - .1, cuando(102, "Y alrededor") - .1
    if t < c:
        im = corte(t, t > a, t > a)
        if t > a: r = 34 + 4 * math.sin(t * 6); d = lapiz(im); q = 74 if t < b else 130; d.ellipse((309 - r, q - r * .8, 309 + r, q + r * .8), outline=C["gold"], width=3)
        t > a and pega(im, hormiga(1.0, int(t * 5), ojo=1), 196, 34); return im
    im = Image.new("RGBA", (W, H), C["white"]); d = lapiz(im); r = random.Random(3); [d.line((x, y, x + 12, y), fill=C["ice"]) for x, y in ((r.randrange(W), r.randrange(H)) for _ in range(70))]; pega(im, hormiguero(True, False, False).resize((180, 86), Image.NEAREST), 102, 52)
    n = int(cl((t - c) / 1.5) * 12)
    for k in range(n): a_ = math.pi * (1.25 + k * 1.5 / 11) + math.pi; x, y = 192 + 150 * math.cos(a_ - 1.5), 108 + 74 * math.sin(a_ - 1.5); s = gira(pisada(k % 2, "sky"), -math.degrees(a_ - 1.5) % 360); pega(im, s, x - s.width // 2, y - s.height // 2)
    return im


son(cuando(102, "tenían un segundo"), "bip", 1.0); son(cuando(102, "con la piedra"), "brillo", .7); pasos(cuando(102, "Y alrededor"), cuando(102, "Y alrededor") + 1.5, .125, 1.1)


def s_dehombre(t):
    im = Image.new("RGBA", (W, H), C["white"]); d = lapiz(im); r = random.Random(8); [d.line((x, y, x + 12, y), fill=C["ice"]) for x, y in ((r.randrange(W), r.randrange(H)) for _ in range(70))]; s = gira(pisada(0, "sky", 5), 90); pega(im, s, 96, 58); s = gira(pisada(0, "grey", 5), 90); pega(im, s, 100, 62); pega(im, hormiga(1.0, int(t * 5), True, -1, 1), 296, 128); return im


son(ini(103) - .02, "golpe", 1.2)
P += [(94, 0, s_hartaron), (95, 0, s_convencidos), (96, 0, s_quedaron), (97, 0, s_uno), (98, 0, s_dosp), (99, 0, s_tresp), (100, 0, s_cuatrop), (101, 0, s_cincop), (102, 0, s_corte5), (103, 0, s_dehombre)]


# ============ 13. NI UNA HORA ============
def s_ciudad(t):
    b, c = cuando(104, "Los había") - .1, cuando(104, "y los espiaba") - .1; im = desierto(t)
    if t < b: x = min(150, -100 + 190 * (t - ini(104))); pega(im, amplia(figura("berry", "anda" if x < 150 else "pie", int(t * 7) % 4), 2), x, 40); entra(im, placa("DÍA 4", "ink", "gold", t=16), t, ini(104) + .1, 280, 40, 120); t > cuando(104, "vestido") and dice(im, 236, 84, ["BRRR."], 14); return im
    if t < c: [pega(im, pisada(k % 2, "sky"), 20 + k * 30, 150 + (k % 2) * 18) for k in range(12)]; pisa(im, jinete("kingc", int(t * 8) % 4), 340, 150); pisa(im, figura("berry", "anda", int(t * 7) % 4), 90 + 14 * (t - b), 150); return im
    z = 1.6 + .2 * math.sin(t); im = desierto(t); pisa(im, amplia(figura("kingc", "sentado"), 2), 190, 186); pisa(im, figura("geo0"), 262, 170); return catalejo(im, 192 + 18 * math.sin(t * 1.3), 104 + 8 * math.cos(t * 1.7), 84)


son(ini(104), "zas", .5); pasos(ini(104), ini(104) + 1.4, .24); son(cuando(104, "y los espiaba"), "cerrojo", .7)


def s_quilates(t): im = desierto(t); cara(im, "berry", 60, 62, t, 105, "pillo", 1); cara(im, "kingc", 236, 62, t, None, "firme", -1); return im


def s_escapo(t):
    b, c = cuando(106, "A uno") - .1, cuando(106, "que era") - .1; im = desierto(t)
    if t < b: cara(im, "berry", 34, 66, t, None, "normal", 1); entra(im, placa("J. F. BERRY", "ink", "cream", t=16), t, ini(106) + .1, 180, 30, 220); entra(im, placa("DIAMANTES, NUEVA YORK", "ink", "gold"), t, cuando(106, "de diamantes") - .1, 188, 62, 220); [pega(im, gema("diamante", 22), 210 + k * 40, 100 + 4 * math.sin(t * 4 + k)) for k in range(4)]; return im
    cara(im, "geo1", 132, 66, t, None, "normal" if t < fin(106) - .7 else "susto", 0, b=.6 * abs(math.sin(t * 12)) if t < fin(106) - .7 else 0); cara(im, "berry", -14, 74, t, None, "susto", 1); cara(im, "kingc", 276, 74, t, None, "firme", -1); t > c and dice(im, 150, 10, ["ES TODO", "MENTIRA."], 30, t=8); t > fin(106) - .6 and pega(im, _manoboca(), 168, 138); return im


@lru_cache(None)
def _manoboca(): c = capa(52, 60); d = lapiz(c); d.rounded_rectangle((6, 2, 44, 20), 6, fill=C["skin"]); [d.line((x, 4, x, 16), fill=C["skin2"], width=2) for x in (15, 25, 35)]; d.rectangle((14, 20, 40, 58), fill=C["wine"]); return contorno(c)


son(cuando(106, "de diamantes"), "pop", .6); son(cuando(106, "que era"), "pop"); son(fin(106) - .6, "golpe", .6)


def s_notriste(t): im = giro(t, "slate", "coal", 2); q = cl((t - ini(107) - .5) / .7); cara(im, "berry", 132, 60, t, None, "normal" if q < .6 else "pillo", 0, guino=t > fin(107) - .35); return im


son(ini(107) + .9, "brillo", .7)


def s_corto(t):
    im = giro(t, "green", "pine", 6); cara(im, "berry", 26, 70, t, 108, "pillo", 1); k = cl((t - ini(108) - .3) / 1.6); grafica9(im, 188, 34, k); return im


def grafica9(im, x, y, k, w=176, h=120):
    d = lapiz(im); d.rectangle((x, y, x + w, y + h), fill=C["ink"], outline=C["gold"], width=2); [d.line((x + 6, yy, x + w - 6, yy), fill=C["coal"]) for yy in range(y + 16, y + h, 18)]; Q = [(0, .2), (.12, .14), (.22, .24), (.32, .12), (.42, .3), (.52, .26), (.62, .52), (.74, .6), (.86, .84), (1, .94)]; P_ = [(x + 10 + a * (w - 20), y + 10 + b * (h - 20)) for a, b in Q if a <= k + .001]
    if len(P_) > 1: d.line(P_, fill=C["red"], width=4)
    if P_: a, b = P_[-1]; d.ellipse((a - 4, b - 4, a + 4, b + 4), fill=C["gold"])


son(ini(108) + .3, "caida", .9); son(ini(108) + 1.2, "caida", .7)


def s_hunden(t):
    b, c = cuando(109, "El geólogo") - .1, cuando(109, "que había") - .1
    if t < b: im = giro(t, "wine", "ink", 4); grafica9(im, 60, 24, cl((t - ini(109)) / 2.0), 264, 150); t > cuando(109, "se hunden") - .1 and pega(im, gira(placa("¡CLINC!", "ink", "gold", t=16), 8), 210, 30); return im
    im = desierto(t, "noche"); cara(im, "kingc", 132, 62, t, None, "susto" if t < c else "firme", 0 if t < c else 1); t > c and [texto(im, 300 + 18 * k, 80, "!", 24, "gold", centro=True) for k in range(2)]; return im


son(ini(109) + .5, "caida", .8); son(cuando(109, "se hunden"), "moneda", 1.0); son(cuando(109, "que había"), "zas", 1.0)


def s_galope(t):
    im = _desierto("noche" if t < ini(110) + 1.6 else "alba").copy(); d = lapiz(im)
    if t < ini(110) + 1.6: d.ellipse((270, 18, 318, 66), fill=C["cream"]); d.ellipse((282, 26, 292, 36), fill=C["sand"]); d.ellipse((296, 42, 304, 50), fill=C["sand"])
    s = amplia(jinete("kingc", int(t * 12) % 4), 2); q = t - ini(110); pega(im, s, 96 + 20 * math.sin(t * .9), 0 + 6 * abs(math.sin(t * 12))); r = random.Random(4); d = lapiz(im); [d.line((x, y, x + 26, y), fill=C["ice"]) for x, y in (((r.randrange(W) - t * 420 * r.uniform(.8, 1.3)) % (W + 40) - 30, r.randrange(124, 200)) for _ in range(16))]; [humo(im, 96 - 24 * k, 186, (t * 1.8 + k * .3) % .6) for k in range(2)]
    t > cuando(110, "Setenta") - .1 and rotulin(im, 322, 88, 104, "A CABALLO", str(int(70 * cl((t - cuando(110, "Setenta")) / 1.2))) + " KM"); return im


[son(ini(110) + k * .5, "galope", .8) for k in range(9)]; son(cuando(110, "hasta el tren") + .2, "silbato", .9)


def s_butaca(t):
    q = cl((t - ini(111)) / (fin(111) - ini(111))); im = oficina9("dusk", "mag", "noche", False).copy(); pega(im, reloj(24, 21 + 8 * q), 176, 16); d = lapiz(im); y = 26 * q; d.rounded_rectangle((224, 70, 370, H), 16, fill=C["wine"], outline=C["ink"], width=2); d.rounded_rectangle((236, 82, 358, H), 12, fill=C["mag"]); cara(im, "janin", 238, 66 + y, t, None, "normal" if q < .4 else "pena", -1 if q < .7 else 0); d = lapiz(im); [d.rounded_rectangle((x, 140, x + 30, H), 10, fill=C["wine"], outline=C["ink"], width=2) for x in (212, 352)]
    cara(im, "king", 30 + 6 * math.sin(t * 3), 66, t, None, "firme", 1, b=.6 * abs(math.sin(t * 11)))
    k = int(q * 5.9); k and dice(im, 90, 10, [("", "HORMIGAS...", "DOCE RUBÍES...", "PISADAS...", "UN PALO...", "MENTIRA.")[k]], 20); return im


[son(ini(111) + k * .3, "tic", .7) for k in range(15)]; [son(ini(111) + (fin(111) - ini(111)) * (k / 5.9), "pop", .5) for k in range(1, 6)]


def consejo9(im, t, g="normal", mira=0, king=True, quien=None):
    king and pega(im, retrato("king", 0, parpadeo(t), 0, "firme").resize((80, 93), Image.NEAREST), 152, 10)
    d = lapiz(im); d.polygon([(150, 100), (234, 100), (330, H), (54, H)], fill=C["brown"], outline=C["ink"]); d.polygon([(154, 103), (230, 103), (312, H), (72, H)], fill=C["tan"]); [d.line((192 + k * 9, 103, 192 + k * 30, H), fill=C["sand" if k % 2 else "brown"]) for k in range(-3, 4)]
    [cara(im, w, x, y, t, None, g, m) for w, x, y, m in (("ralston", 42, 58, 1), ("dir1", 232, 58, -1), ("dir2", -36, 88, 1), ("dir3", 304, 88, -1))]


def s_directores(t):
    b, c = cuando(112, "El campo") - .1, cuando(112, "Son víctimas") - .1; im = mesa_consejo().copy(); consejo9(im, t, "normal" if t < b else "susto")
    if b < t < c: k = rebote(t - b, .35); pega(im, placa("VALE 0 $", "white", "wine", t=16), 122, 118 - 40 * (1 - k))
    if t > c: sella(im, "FRAUDE", t, cuando(112, "un fraude") - .1, 192, 130, "red", 8, 24)
    return im


son(ini(112), "campana", .4); son(cuando(112, "El campo"), "golpe", 1.1); son(cuando(112, "un fraude"), "sello", 1.3)


def s_callara(t): im = mesa_consejo().copy(); cara(im, "dir2", 60, 62, t, None, "pillo", 1, b=.5 * abs(math.sin(t * 11))); cara(im, "king", 220, 62, t, None, "normal", -1); dice(im, 96, 8, ["¿Y SI ESPERA", "UNOS DÍAS?"], 24) if t > ini(113) + .7 else None; return im


son(ini(113) + .7, "pop")


def s_unahora(t):
    b = cuando(114, "para que") - .1; im = giro(t, "navy", "ink", 2)
    if t < b: pega(im, amplia(saco8("$"), 3), 238, 60)
    else: pega(im, reloj(48, 12 + .25 * (t - b)), 244, 42)
    cara(im, "king", 60, 56, t, 114, "firme", 0); return im


son(ini(114), "moneda", .4); [son(cuando(114, "para que") + k * .5, "tic", 1.0) for k in range(7)]; son(fin(114), "maza", .9)
P += [(104, 0, s_ciudad), (105, 0, s_quilates), (106, 0, s_escapo), (107, 0, s_notriste), (108, 0, s_corto), (109, 0, s_hunden), (110, 0, s_galope), (111, 0, s_butaca), (112, 0, s_directores), (113, 0, s_callara), (114, 0, s_unahora)]


# ============ 14. EL DERRUMBE ============
def s_helada(t):
    b = cuando(115, "se heló") - .1; im = desierto(t); nieve(im, t * 2, 120, 40, 6)
    if t < cuando(115, "Hacía") - .1: [pisa(im, figura(w, "anda", int(t * 7 + k) % 4, True), 360 - 34 * k - 30 * (t - ini(115)), 180 + 8 * (k % 2)) for k, w in enumerate(("kingc", "janinc", "colton", "dir1", "geo0", "geo1"))]; return im
    v = 2 * math.sin(t * 40); [cara(im, w, x + v, 74, t, None, "susto", m) for w, x, m in (("janinc", 6, 1), ("colton", 258, -1))]; h = t > b + .2; pega(im, amplia(botella9(h), 1), 160, 50); s = botella9(h); im2 = amplia(s, 1); h and [destello(im, x, y, t + x) for x, y in ((170, 90), (214, 120))]; return im


pasos(ini(115), cuando(115, "Hacía"), .16); son(cuando(115, "Hacía"), "humo", .9); [son(cuando(115, "Hacía") + .3 + k * .12, "tecla", .6) for k in range(8)]; son(cuando(115, "se heló") + .2, "brillo", 1.0)


def s_colton(t): im = giro(t, "slate", "navy", 2); cara(im, "colton", 40, 66, t, None, "firme", 0); entra(im, placa("GENERAL COLTON", "ink", "cream", t=16), t, cuando(116, "Colton") - .15, 146, 50, 240); return im


son(cuando(116, "Colton"), "pop")


def s_canica(t):
    b = cuando(117, "entonces") - .1
    if t < b: im = desierto(t); cara(im, "colton", 30, 68, t, None, "firme", 1, b=.5 * abs(math.sin(t * 11))); puno(im, 280, 170, 24, 0, 60, (13, 16, 19), 4, ("rubi",)); texto(im, 280, 78 + 3 * math.sin(t * 3), "¿?", 24, "wine", "cream", True); return im
    c = cuando(117, "una canica") - .1; im = mapa_usa(("sf", "boston")).copy(); (x0, y0), (x1, y1) = CIUDAD["sf"], CIUDAD["boston"]; q = cl((t - c) / (fin(117) + .1 - c)); n = 5; x = x0 + (x1 - x0) * q; y = y0 + (y1 - y0) * q - 38 * abs(math.sin(q * n * math.pi)); pisa(im, figura("colton", "senala"), x0 - 4, y0); d = lapiz(im); [d.point((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 38 * abs(math.sin(u * n * math.pi))), fill=C["wine"]) for u in [j / 80 for j in range(int(q * 80))]]; d.ellipse((x - 5, y - 10, x + 5, y), fill=C["mag"], outline=C["ink"]); d.point((x - 2, y - 7), fill=C["white"]); return im


son(cuando(117, "entonces"), "zas", .5); [son(cuando(117, "una canica") + (fin(117) + .2 - cuando(117, "una canica")) * k / 5, "pop", .9) for k in range(5)]


def s_boston(t):
    im = boston9().copy(); c = cuando(118, "un monumento") - .1; q = cl((t - ini(118)) / (c - ini(118) + .3)); x = -20 + 200 * q; y = 20 + 60 * q * q - 30 * q
    if q >= 1: u = t - c - .3; x, y = 180 - 150 * u, 50 - 50 * u + 190 * u * u; pega(im, placa("¡CLONC!", "ink", "gold", t=16), 218, 46)
    d = lapiz(im); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=C["mag"], outline=C["ink"], width=2); d.ellipse((x - 5, y - 6, x - 1, y - 2), fill=C["white"]); return tiembla(im, t, c + .3, 5) if q >= 1 else im


son(ini(118), "caida", .6); son(cuando(118, "un monumento") + .2, "campana", 1.1)


def s_cierra(t):
    b = cuando(119, "La gran") - .1
    if t < b:
        im = sanfran("dia"); s = sede9(4); pega(im, s, 12, 186 - s.height); entra(im, placa("25 DE NOVIEMBRE", "ink", "gold"), t, ini(119), 236, 14, 160); c = cuando(119, "cerraron") - .1; d = lapiz(im)
        if t > c: k = sale(t - c, .25); [d.line((20, y0, 20 + 142 * k, y0 + s_ * 50 * k), fill=C["brown"], width=9) for y0, s_ in ((76, 1), (126, -1))]; t > c + .3 and pega(im, cartela("CERRADO", t=16), 34, 78)
        return im
    im = taquilla("ACCIONES").copy(); d = lapiz(im); d.rectangle((142, 28, 262, 128), fill=C["wine"], outline=C["ink"]); [d.line((143, y, 261, y), fill=C["choco"]) for y in range(36, 126, 8)]; pega(im, cartela("CANCELADO"), 154, 60); mostrador(im); q = t - b; [pisa(im, figura(("obrero9", "ag0", "ag2", "padre8", "gacet8")[k % 5], "anda", int(t * 7 + k) % 4, k % 2 == 0), (150 - 40 * k - 40 * q) if k % 2 == 0 else (190 + 30 * k + 40 * q), 208) for k in range(6)]; return im


son(cuando(119, "cerraron"), "golpe", 1.0); son(cuando(119, "cerraron") + .25, "golpe", .8); son(cuando(119, "La gran"), "telon", .5); pasos(cuando(119, "La gran") + .3, fin(119), .18, .6)


def s_devolvio(t):
    im = pared("navy", "blue").copy(); q = t - ini(120); cara(im, "ralston", 26, 62, t, None, "pena" if q < 1 else "normal", 1); mesa6(im, 170); n = min(25, int(q * 9)); f = (q * 9) % 1; pega(im, saco8("$"), 130 + 200 * f, 124 - 40 * math.sin(f * 3.14)); rotulin(im, 276, 24, 180, "DEVUELTO A", f"{n} SOCIOS"); return im


[son(ini(120) + k * .13, "moneda" if k % 3 == 0 else "tic", .5) for k in range(24)]


def s_marcos(t):
    im = pared("green", "pine").copy(); n = int(cl((t - ini(121) - .3) / 2.4) * 25)
    for k in range(n): x, y = 8 + (k % 9) * 42, 12 + (k // 9) * 44; s = marco_recibo(k, 38, 34); pega(im, gira(s, ((k * 37) % 7 - 3) * 1.6), x, y)
    cara(im, "ralston", 250, 84, t, None, "pillo", -1); return im


[son(ini(121) + .3 + k * .19, "golpe", .4) for k in range(13)]


def casillas9(im, t, a, b):
    """El encargo de Janin con las dos casillas."""
    d = lapiz(im); d.rectangle((166, 26, 366, 158), fill=C["cream"], outline=C["ink"]); d.rectangle((166, 26, 366, 44), fill=C["wine"]); texto(im, 266, 32, "EL ENCARGO", 8, "gold", None, True)
    for y, s, on in ((66, "¿HAY DIAMANTES?", a), (108, "¿CUÁNTOS?", b)):
        d.rectangle((180, y, 200, y + 20), fill=C["white"], outline=C["ink"], width=2); texto(im, 210, y + 7, s, 8, "ink", None)
        if on == 1: visto(im, 192, y + 6, 12, 5)
        elif on == 2: texto(im, 224, y + 24, "SE DA POR HECHO", 8, "red", None)


def s_escrito(t):
    a, b = cuando(122, "Lo explicó") - .1, cuando(122, "Él no había") - .1
    if t < a: im = giro(t, "slate", "navy", 3); cara(im, "janin", 132, 62, t, None, "pena", 0); pega(im, placa("600 MINAS", "ink", "cream", t=16), 14, 30); t > ini(122) + .9 and pega(im, placa("1 FALLO", "white", "wine", t=16), 252, 30); return im
    im = pared("navy", "blue").copy(); cara(im, "janin", 24, 72, t, None, "pena", 1); mesa6(im, 184); casillas9(im, t, 0, 0); return im


son(ini(122) + .9, "sello", .9); son(cuando(122, "Lo explicó"), "pluma", 1.0); son(cuando(122, "Él no había"), "papel")


def s_cuantos9(t): im = pared("navy", "blue").copy(); cara(im, "janin", 24, 72, t, None, "pena", 1, ojos=True if t > fin(123) - .4 else None); mesa6(im, 184); casillas9(im, t, 2 if t > ini(123) + .5 else 0, 1 if t > cuando(123, "a calcular") else 0); return im


son(ini(123) + .5, "sello", .7); son(cuando(123, "a calcular"), "bip", 1.1)


def s_cadena(t):
    a, b, c = ini(124), cuando(124, "Los ricos") - .1, cuando(124, "Y todos") - .1; im = pared("wine", "mag").copy(); L = [("tiffany", 262), ("janin", 132), ("dir0", 2)]; [cara(im, w, x, 70, t, None, "normal", 1) for w, x in L if w != "dir0" or t > b]
    if t < c: t > a + .4 and flecha(im, 226, 60, 284, 60, "gold", 5); t > b + .3 and flecha(im, 96, 60, 154, 60, "gold", 5); return im
    im = desierto(t); n = 7; k = int(cl((t - c) / 1.8) * n); [pisa(im, figura(f"dir{j % 5}" if j < 6 else "janinc", "senala" if j < k else "pie"), 26 + j * 40, 184) for j in range(n)]; pega(im, hormiguero(True, False).resize((90, 43), Image.NEAREST), 290, 144); t > c + 1.9 and pega(im, hormiga(.7, int(t * 6), True, 0, 1), 316, 118); return im


son(ini(124) + .4, "pop"); son(cuando(124, "Los ricos") + .3, "pop"); [son(cuando(124, "Y todos") + .1 + k * .26, "tic", 1.0) for k in range(7)]; son(cuando(124, "Y todos") + 1.9, "bip", .8)
P += [(115, 0, s_helada), (116, 0, s_colton), (117, 0, s_canica), (118, 0, s_boston), (119, 0, s_cierra), (120, 0, s_devolvio), (121, 0, s_marcos), (122, 0, s_escrito), (123, 0, s_cuantos9), (124, 0, s_cadena)]


# ============ 15. EL RIFLE ============
def s_nego(t):
    b, c = cuando(125, "Si alguien") - .1, cuando(125, "habrían") - .1
    if t < b: im = porche9().copy(); cara(im, "arnold", 200, 62, t, None, "normal", 0, b=.5 * abs(math.sin(t * 10)) if ini(125) + 1.2 < t else 0); t > cuando(125, "Arnold lo") + .3 and dice(im, 116, 40, ["¿DIAMANTES?", "¿QUÉ", "DIAMANTES?"], 74); return im
    im = porche9().copy(); cara(im, "arnold", 200, 62, t, None, "pillo" if t > c else "firme", -1); k = sale(t - c, .3) if t > c else 0; k and (pega(im, salero(-18 + 6 * math.sin(t * 6), 2), 30, 30 - 160 * (1 - k)), pega(im, placa("CALIFORNIA", "white", "wine"), 6, 24)); return im


son(cuando(125, "Arnold lo") + .3, "pop"); son(cuando(125, "habrían"), "zas", .7)


def s_mando(t): im = mapa_usa(("sf", "kentucky")).copy(); (x0, y0), (x1, y1) = CIUDAD["kentucky"], CIUDAD["sf"]; q = sale(t - ini(126) - .1, 1.7) if t > ini(126) + .1 else 0; ruta(im, [(x0, y0), (160, 78), (100, 80), (x1, y1)], q); s = gira(sobre8(54, 34, True, ""), 8 * math.sin(t * 6)); pega(im, s, x0 + (x1 - x0) * q - 28, y0 + (y1 - y0) * q - 20 - 46 * math.sin(q * 3.14)); return im


son(ini(126), "papel"); son(ini(126) + .5, "zas", .4); son(ini(126) + 1.8, "pop", .5)


def s_leo(t): im = porche9().copy(); cara(im, "arnold", 226, 62, t, 127, "pillo", -1); pega(im, gira(prensa8(("ABOGADOS", "CONTRA ARNOLD"), 150, 104, "KENTUCKY"), 4), 46, 50); return im


def s_yotambien(t): im = porche9().copy(); q = (t - ini(128)) / (fin(128) - ini(128)); cara(im, "arnold", 132, 58, t, 128, "pillo", 0 if q < .6 else 1); return im


def s_rifle(t):
    k = sale(t - ini(129) + .1, .3); im = porche9().copy(); pega(im, amplia(mecedora(3 * math.sin(t * 3)), 1), 158, 90); pega(im, rifle9(True), 176, 34 - 200 * (1 - k)); pega(im, maletin(), 262, 140); return im


son(ini(127), "papel", .7); son(ini(129), "cerrojo", 1.2); son(ini(129) + .3, "golpe", .8)


def s_pleito(t):
    b = cuando(130, "Luego") - .1
    if t < b: im = giro(t, "slate", "navy", 3); cara(im, "arnold", 24, 72, t, None, "firme", 1); q = sale(t - ini(130) - .2, .8) if t > ini(130) + .2 else 0; [pega(im, fajo(5), 196 + (k % 3) * 34 + 190 * max(0, q * 1.3 - k * .05), 150 - (k // 3) * 20) for k in range(9)]; rotulin(im, 268, 40, 196, "DEVUELTO", miles(150000 * cl((t - ini(130) - .2) / 1.0)) + " $", "mint"); t > cuando(130, "se acabó") - .1 and sella(im, "PLEITO CERRADO", t, cuando(130, "se acabó") - .1, 268, 118, "green", 5, 8); return im
    im = taquilla("BANCO ARNOLD").copy(); cara(im, "arnoldc", 142, 40, t, None, "pillo", 0); mostrador(im); pega(im, amplia(saco8("$"), 1), 262, 116); pega(im, pila_monedas(), 104, 112); return im


@lru_cache(None)
def pila_monedas(): c = capa(40, 40); [pega(c, moneda(5), 4 + 13 * j, 26 - 5 * i) for j in range(2) for i in range((5, 3)[j])]; return c


[son(ini(130) + .3 + k * .12, "papel", .5) for k in range(7)]; son(cuando(130, "se acabó"), "sello"); son(cuando(130, "Luego"), "zas", .5); son(cuando(130, "a banquero"), "moneda")


def s_vecinos(t):
    b = cuando(131, "A ellos") - .1; im = calle9("dia").copy(); [cara(im, w, x, 80 + 4 * abs(math.sin(t * 4 + x)), t, None, "pillo", m, b=.4 * abs(math.sin(t * 9 + x)) if t < b else 0) for w, x, m in (("ag0", 0, 1), ("general9", 132, 0), ("ag2", 264, -1))]
    dice(im, 108, 30, ["¡QUÉ SEÑOR MÁS MAJO!"], 60) if t < b else dice(im, 118, 30, ["AÚN NO, CLARO."], 60); return im


son(ini(131) + .1, "pop"); son(cuando(131, "A ellos"), "pop")


def s_tiros(t):
    a, b = cuando(132, "se lio") - .1, cuando(132, "Hubo") - .1; k = 0 if t < a else min(3, (t - a) * 4); im = calle9("gris", True, k).copy()
    if t < a: [pisa(im, figura(w, "anda", int(t * 6 + x) % 4, z), x + (-14 if z else 14) * (t - ini(132)), 200) for w, x, z in (("ag0", 60, False), ("ag2", 320, True))]; pisa(im, mujer("wine", "mag"), 200, 198); entra(im, placa("1878", "ink", "cream", t=16), t, ini(132) + .1, 300, 14, 100)
    if t > a: [humo(im, x, 150, cl((t - a - .1 - k * .25) * .7), 1.0) for k, x in enumerate((46, 338)) if t > a + .1 + k * .25]
    if t > b: pega(im, sombrero9("sand", "tan"), 146, 150)
    return frio(im, .8) if t > a else im


[son(cuando(132, "se lio") + x, "explosion", .5) for x in (0, .3)]; [son(cuando(132, "se lio") + .5 + k * .2, "golpe", .4) for k in range(3)]


def s_hombro(t):
    """Sobrio: la mecedora vacía, con su sombrero."""
    im = frio(porche9(), .72); q = max(0, 5 - (t - ini(133))) / 5; pega(im, mecedora(3 * q * math.sin(t * 2.4)), 170, 88); pega(im, sombrero9(), 178, 122); t > cuando(133, "Tenía") - .1 and pega(im, placa("49 AÑOS", "cream", "ink"), 20, 40); return im


son(cuando(133, "De neumonía"), "campana", .5)


def s_ataudes(t):
    b, c = cuando(134, "Vivía") - .1, cuando(134, "Hacía") - .1
    if t < b: im = desierto(t, "ocaso"); pisa(im, figura("slackv", "anda", int(t * 4) % 4), 190 + 10 * (t - ini(134)), 180); t > cuando(134, "según") - .1 and pega(im, placa("SEGÚN UN HISTORIADOR", "ink", "cream"), 14, 40); return im
    im = carpinteria().copy(); pega(im, espalda9(k=int(t * 3) if t > c else 0), 138, 84); t < c and pega(im, placa("NUEVO MÉXICO", "ink", "gold"), 104, 14); return im


[son(cuando(134, "Hacía") + k * .33, "golpe", .45) for k in range(4)]


def s_milseis(t): im = carpinteria().copy(); im = luz(im, 88, 120, 90, "ink", 90); rotulin(im, 268, 70, 170, "AL MORIR DEJÓ", "1.600 $", "cream"); return im


P += [(125, 0, s_nego), (126, 0, s_mando), (127, 0, s_leo), (128, 0, s_yotambien), (129, 0, s_rifle), (130, 0, s_pleito), (131, 0, s_vecinos), (132, 0, s_tiros), (133, 0, s_hombro), (134, 0, s_ataudes), (135, 0, s_milseis)]


# ============ 16. EL SECRETO DE KING (serio: sin chistes) ============
def s_famoso(t):
    b = cuando(136, "Clarence") - .1; im = museo("navy", "blue").copy(); d = lapiz(im); cara(im, "king", 44, 62, t, None, "normal", 1 if t > b else 0); s = mapon9().resize((150, 84), Image.NEAREST); d.rectangle((200, 30, 357, 121), fill=C["gold"], outline=C["ink"]); pega(im, s, 204, 34)
    t > b and entra(im, placa("CLARENCE KING", "ink", "cream"), t, b, 222, 132, 170); t > cuando(136, "dirigió") - .1 and pega(im, placa("DIRECTOR DEL SERVICIO GEOLÓGICO", "ink", "gold"), 372 - placa("DIRECTOR DEL SERVICIO GEOLÓGICO", "ink", "gold").width, 154); return im


def s_guardaba(t): im = museo("navy", "blue").copy(); cara(im, "king", 132, 62, t, None, "normal", 0); return luz(im, 192, 116, 190 - 120 * sale(t - ini(137), 1.8), "ink", 70)


def calle_ny(t, noche=True): return brooklyn(noche).copy()


def s_ada(t):
    im = calle_ny(t); a = cuando(138, "Una mujer") - .1; cara(im, RET9(ada), 196, 62, t, None, "normal", -1 if t < a else 0); cara(im, "king", 40, 62, t, None, "normal", 1); entra(im, placa("ADA COPELAND", "ink", "cream", t=16), t, cuando(138, "Ada") - .1, 150, 24, 240); return im


RET9 = lambda f: (lambda b=0, p=False, m=0, g="normal": f(b, p, m, g))


def apagado(s, k=.42): a = np.array(s); a[..., :3] = (a[..., :3] * k).astype(np.uint8); return Image.fromarray(a)


def s_sociedad(t):
    b = cuando(139, "Y aquella") - .1; im = calle_ny(t)
    if t < b: cara(im, "king", 132, 60, t, None, "normal", 0); d = lapiz(im); return im
    q = sale(t - b, .8); pega(im, amplia(figura("king"), 2), 112, 42); pega(im, amplia(adita("pie", 0, True), 2), 162, 40)
    for w, x, y in (("dir0", -34, 74), ("dir1", 24, 92), ("dir2", 298, 74), ("dir4", 238, 92)): s = apagado(retrato(w, 0, False, 1 if x < 150 else -1, "firme"), .42); pega(im, s, x + (120 - s.width) // 2 + (-130 if x < 150 else 130) * (1 - q), y + 140 - s.height)
    return im


def s_todd(t):
    a, b, c = cuando(140, "que se") - .1, cuando(140, "y que trabajaba") - .1, 0; im = calle_ny(t)
    if t < b: cara(im, "king" if t < a else "kingt", 34, 62, t, None, "normal", 1, b=.5 * abs(math.sin(t * 9)) if t < fin(140) - .3 else 0); cara(im, RET9(ada), 214, 62, t, None, "normal", -1); t > a and entra(im, placa("JAMES TODD", "ink", "gold", t=16), t, cuando(140, "James") - .1, 112, 24, 0, -50); return im
    im = desierto(t, "ocaso"); d = lapiz(im); d.rectangle((0, 168, W, 176), fill=C["choco"]); s = tren(); pega(im, s, -40, 106); pisa(im, amplia(figura("kingt"), 1), 330, 190); return im


def s_trece(t):
    b, c = cuando(141, "Tuvieron") - .1, cuando(141, "Ella supo") - .1
    if t > c: im = brooklyn().copy(); im = comedor9().copy(); im = frio(im, .7); cara(im, RET9(ada), 132, 60, t, None, "normal", 0, ojos=True if t > c + .5 else None); pega(im, sobre8(92, 58, True, ""), 146, 150); return im
    im = comedor9().copy(); pega(im, adita("pie", 0, True), 322, 84); d = lapiz(im); d.polygon([(118, 126), (324, 126), (336, 146), (106, 146)], fill=C["white"], outline=C["ink"]); d.rectangle((106, 146, 336, 160), fill=C["cream"], outline=C["ink"]); [d.ellipse((x, 131, x + 22, 139), fill=C["ice"], outline=C["slate"]) for x in range(134, 310, 34)]; d.ellipse((214, 118, 236, 134), fill=C["sand"], outline=C["ink"]); pega(im, espalda9("navy", "ink", "tan"), 14, 86)
    if t > b: d = lapiz(im); [pega(im, nino9(k), 128 + k * 36, 134 + 60 * (1 - sale(t - b - k * .16, .3))) for k in range(5) if t > b + k * .16]; d.rectangle((112, 182, 330, 189), fill=C["brown"], outline=C["ink"])
    else: rotulin(im, 268, 40, 110, "AÑOS", str(1 + int(12.2 * cl((t - ini(141)) / 1.7))), "cream")
    return im


son(cuando(141, "Ella supo"), "papel", .7)


def s_escribio(t):
    im = brooklyn().copy(); im = frio(im, .75); q = cl((t - ini(142)) / (fin(142) - ini(142) + .2)); pega(im, carta9(q), 214, 34); return luz(im, 230, 100, 150, "ink", 150)


son(ini(142), "pluma", .8)
P += [(136, 0, s_famoso), (137, 0, s_guardaba), (138, 0, s_ada), (139, 0, s_sociedad), (140, 0, s_todd), (141, 0, s_trece), (142, 0, s_escribio)]


# ============ 17. EL SEGUNDO AGUJERO ============
def s_unacosa(t): im = giro(t, "navy", "dusk", 5); presentador(im, 132, 72, t, 143, "normal", 0); return im


son(ini(143), "zas")


def s_tallado(t):
    im = museo("wine", "mag").copy(); d = lapiz(im); d.rectangle((148, 136, 236, H), fill=C["cream"], outline=C["ink"]); d.rectangle((140, 128, 244, 138), fill=C["white"], outline=C["ink"]); b = cuando(144, "por un diamante") - .1; pega(im, gema("diamante", 72), 156, 66 + 2 * math.sin(t * 3)); [destello(im, x, y, t + x) for x, y in ((168, 74), (222, 78))]; entra(im, placa("LA ANÉCDOTA", "ink", "gold", t=16), t, ini(144) + .1, 110, 16, 0, -50)
    if t > b: k = sale(t - b, .4); pega(im, amplia(lupa(24), 2), 158 + 200 * (1 - k), 58); t > cuando(144, "ya estaba") - .1 and pega(im, placa("¡YA TALLADO!", "white", "wine"), 270, 60)
    return im


son(ini(144), "brillo", .7); son(cuando(144, "por un diamante"), "zas", .5); son(cuando(144, "ya estaba"), "pop")


def s_titere(t):
    n = 145 if t < ini(146) - .05 else 146; im = desierto(t); y = 3 * math.sin(t * 5); d = lapiz(im); d.line((192, 170, 192, H), fill=C["sand"], width=6); cara(im, "geo1", 118, 52 + y, t, n, "pillo" if n == 146 else "susto", 1); k = 1 if n == 146 else 0; pega(im, gema("diamante", 44) if k else bruta("diamante", 40), 246, 84 + 6 * math.sin(t * 5 + 1)); k and [destello(im, x, 96, t + x) for x in (254, 282)]; pega(im, _marco9(), 0, 0); return im


son(ini(145), "telon", .7); son(ini(146), "brillo", 1.0); son(fin(146), "pito", .6)


def s_nodice(t):
    b = cuando(147, "Pero") - .1
    if t < b: im = giro(t, "gold", "orange", 5); presentador(im, 132, 72, t, 147, "pillo", 0); return im
    im = pared("navy", "blue").copy(); [pega(im, hoja8("INFORME", (), 100, 150), 40 + k * 104, 24 + 6 * k) for k in range(3)]; d = lapiz(im); [d.line((50 + k * 104, y + 6 * k, 130 + k * 104 - (y * 7) % 26, y + 6 * k), fill=C["slate"], width=2) for k in range(3) for y in range(52, 160, 9)]; q = (t - b) / (fin(147) - b); pega(im, amplia(lupa(18), 2), 40 + 230 * cl(q), 60 + 22 * math.sin(q * 12)); sella(im, "NO SALE", t, cuando(147, "no dice") + .4, 192, 108, "red", 8, 24); return im


son(cuando(147, "Pero"), "papel"); son(cuando(147, "no dice") + .4, "sello", 1.2)


def s_cuentah(t):
    b = cuando(148, "y al que") - .1; im = sanfran("ocaso"); cara(im, "harpv", 40, 66, t, None, "normal", 1 if t < b else 0); pega(im, libro(("MEMORIAS",), "wine", 74, 98), 236, 70); entra(im, placa("ASBURY HARPENDING", "ink", "cream"), t, ini(148) + .3, 20, 20, -200)
    t > cuando(148, "que era uno") - .1 and pega(im, placa("UNO DE LOS DUEÑOS", "ink", "gold"), 20, 44); t > cuando(148, "cómplice") - .15 and pega(im, gira(placa("¿CÓMPLICE?", "white", "wine", t=16), -5), 206, 36); return im


son(ini(148), "papel", .7); son(cuando(148, "cómplice"), "pop", .8)


def s_avisa(t): im = sanfran("ocaso"); cara(im, "harpv", 40, 66, t, None, "normal", 0, b=.5 * abs(math.sin(t * 9)) if ini(149) + .6 < t < fin(149) else 0); pega(im, libro(("MEMORIAS",), "wine", 74, 98), 236, 90); t > ini(149) + .6 and dice(im, 150, 30, ["NO LO DOY", "POR CIERTO."], 14, t=16); return im


son(ini(149) + .6, "pop")


def s_segundo(t):
    b = cuando(150, "Cuando algo") - .1
    if t < b: im = giro(t, "navy", "dusk", 5); presentador(im, 132, 72, t, 150, "pillo", 0); return im
    im = desierto(t, "nieve"); s = hormiguero(True, True); pega(im, s, 192 - s.width // 2, 186 - s.height + 20); c = cuando(150, "busca") - .1; k = sale(t - c, .4) if t > c else 0; destello(im, 192 - s.width // 2 + 150, 100, t * 2); k and pega(im, amplia(lupa(22), 2), 226 + 180 * (1 - k), 78); return im


son(ini(150), "zas", .4); son(cuando(150, "Cuando algo"), "brillo", .9); son(cuando(150, "busca"), "zas", .8)


@lru_cache(None)
def caja_com():
    c = capa(186, 92); d = lapiz(c); d.rounded_rectangle((1, 1, 184, 90), 8, fill=C["white"]); d.ellipse((10, 12, 34, 36), fill=C["mag"], outline=C["ink"]); d.ellipse((17, 16, 27, 26), fill=C["cream"]); d.pieslice((13, 25, 31, 43), 180, 360, fill=C["cream"]); texto(c, 44, 14, "COMENTARIOS", 8, "ink", None); [d.line((44, y, x, y), fill=C["grey"], width=2) for y, x in ((30, 166), (40, 130))]; d.rounded_rectangle((44, 56, 176, 80), 6, fill=C["ice"], outline=C["slate"]); texto(c, 52, 64, "YO ME LO...", 8, "slate", None); return contorno(c)


def s_pregunta9(t):
    b, c = cuando(151, "¿avisas") - .1, cuando(151, "Te leo") - .1; im = giro(t, "blue", "navy", 4); presentador(im, 30, 80, t, 151, "pillo", 1 if t < c else 0, t > fin(151) - .2)
    if t < c:
        pega(im, hormiguero(False, True).resize((190, 92), Image.NEAREST), 182, 104); t > cuando(151, "un rubí") - .1 and salta(im, gema("rubi", 48), t, cuando(151, "un rubí") - .1, 278, 78)
        t > b and pega(im, placa("¿AVISAS?", "ink", "cream"), 176, 24); t > cuando(151, "o te lo") - .1 and pega(im, placa("¿TE LO GUARDAS?", "white", "wine"), 254, 24)
    else: k = sale(t - c, .3); pega(im, caja_com(), 180 + 210 * (1 - k), 58)
    return im


son(ini(151), "zas", .7); son(cuando(151, "un rubí"), "brillo", .8); son(cuando(151, "¿avisas"), "pop", .7); son(cuando(151, "o te lo"), "pop", .7); son(cuando(151, "Te leo"), "pop")


@lru_cache(None)
def buzon9():
    """La puerta de casa, por dentro, con la ranura del correo."""
    im = pared("green", "pine").copy(); d = lapiz(im); d.rectangle((112, 8, 272, H), fill=C["brown"], outline=C["ink"], width=2); [d.rectangle(q, fill=C["choco"], outline=C["ink"]) for q in ((126, 22, 184, 88), (200, 22, 258, 88), (126, 132, 184, 206), (200, 132, 258, 206))]; d.rectangle((146, 100, 238, 120), fill=C["gold"], outline=C["ink"]); d.rectangle((154, 107, 230, 113), fill=C["ink"]); return im


def s_proximo9(t):
    b, c = cuando(152, "Está preso") - .1, cuando(152, "y tiene") - .1
    if t < b:
        im = buzon9().copy(); a = cuando(152, "te llega") - .1
        if t < a: im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 152, "pillo", 0); return im
        q = sale(t - a, 1.1); pega(im, gira(sobre8(96, 60, True, ""), 10 * math.sin(q * 5)), 144, 104 + 66 * q); return im
    if t < c: im = celda().copy(); cara(im, "ag1", 132, 74, t, None, "pena", 0); return im
    im = giro(t, "gold", "tan", 5); k = rebote(t - c, .4); s = amplia(cofre9(True), 2); pega(im, s, 108, 60 + 170 * (1 - k)); [destello(im, x, y, t + x) for x, y in ((140, 86), (190, 78), (240, 90))]; return im


son(ini(152), "zas"); son(cuando(152, "te llega") + .1, "papel", 1.2); son(cuando(152, "Está preso"), "cerrojo", 1.1); son(cuando(152, "y tiene"), "golpe"); son(cuando(152, "y tiene") + .2, "brillo", 1.0)


def s_vueltas9(t):
    b = cuando(153, "Esa carta") - .1
    if t < b: im = giro(t, "gold", "tan", 5); pega(im, amplia(cofre9(True), 2), 34, 60); d = lapiz(im); k = sale(t - cuando(153, "una parte") + .1, .3) if t > cuando(153, "una parte") - .1 else 0; k and pega(im, placa("TU PARTE", "white", "wine", t=16), 226 + 170 * (1 - k), 60); k and pega(im, pila_monedas().resize((80, 80), Image.NEAREST), 250 + 170 * (1 - k), 92); return im
    im = giro(t, "slate", "navy", 3); q = (t - b) / (fin(153) + .3 - b); k = min(2, int(q * 3)); s = (sobre8(150, 92, True, "ESPAÑA"), fax9().resize((165, 105), Image.NEAREST), correo9())[k]; u = q * 3 - k; pega(im, s, 192 - s.width // 2 + 300 * (1 - sale(u, .25)), 52); pega(im, placa(("CARTA", "FAX", "CORREO")[k], "ink", "gold", t=16), 192 - placa(("CARTA", "FAX", "CORREO")[k], "ink", "gold", t=16).width // 2, 18); return im


son(cuando(153, "una parte"), "moneda"); [son(cuando(153, "Esa carta") + (fin(153) + .4 - cuando(153, "Esa carta")) * k / 3, "zas" if k else "papel", .8) for k in range(3)]


def s_recibido(t):
    im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 154, "pillo", 0, t > fin(154) - .3); L = ((-6, 14), (238, 8), (-14, 96), (246, 100))
    for k, (x, y) in enumerate(L):
        t0 = ini(154) + .25 + k * .4
        if t > t0: s = correo9().crop((0, 0, 156, 98)); salta(im, s, t, t0, x + 77, y + 48, .3)
    pega(im, busto("anfitrion", boca(154, t), "guiño" if t > fin(154) - .3 else parpadeo(t), 0, "pillo"), 132, 72); return im


[son(ini(154) + .25 + k * .4, "bip", .9) for k in range(4)]


def s_final(t):
    q = t - ini(155); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(155) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 155, guino=t > fin(155)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(155), "zas"); son(fin(155), "brillo"); son(fin(155) + .5, "zas")
P += [(143, 0, s_unacosa), (144, 0, s_tallado), (145, 0, s_titere), (147, 0, s_nodice), (148, 0, s_cuentah), (149, 0, s_avisa), (150, 0, s_segundo), (151, 0, s_pregunta9), (152, 0, s_proximo9), (153, 0, s_vueltas9), (154, 0, s_recibido), (155, 0, s_final)]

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
PIEZA = dict(zip([p for p, _ in PARTES], ("noir", "rag", "tango", "marinera", "vals", "sigilo", "rag", "maquina", "tango", "marcha", "misterio", "fuga", "rag", "corte", "lamento", "sigilo")))


def musica():
    """Una pieza por parte. Sobria desde el tiroteo, y lamento para el secreto de King."""
    L = [("misterio", 0.0, .8)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .85, "lamento": .8}.get(PIEZA[p], 1.0)))
        if PIEZA[p] == "corte": L.append(("noir", ini(132) - .1, .7))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    entre = lambda n, m=None, x=.4: (ini(n) - .12, fin(m or n) + x); desde = lambda n, s, x=.4: (cuando(n, s) - .12, fin(n) + x)
    callar = [entre(6, x=.6), entre(12), entre(15), entre(19), entre(23), desde(32, "Los iban"), entre(44, x=.5), desde(47, "Nadie", .1), desde(60, "Que era", .3), entre(62), desde(68, "Como el", .2), desde(70, "Los cuatro"), desde(83, "¿Quién"), desde(100, "Es un escaparate"), entre(103, x=.6), entre(114, x=.5), entre(118), desde(124, "Y todos", .6), entre(129, x=.5), (cuando(132, "se lio") - .1, cuando(132, "Hubo") + .2), (fin(135), fin(135) + .4), (fin(142), fin(142) + .8), entre(146), desde(150, "busca"), (fin(154) - .1, fin(154) + .3)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
