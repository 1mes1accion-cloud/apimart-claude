"""Episodio 4: para salvarse, tuvo que demostrar que era un falsificador (Han van Meegeren).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep04.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from holanda import *
from holanda import _gris

M = Montaje(f"{AQUI}/episodios/04-van-meegeren.md", pausas={9: 4.0, 30: 1.8, 38: 1.5, 62: 1.0, 63: 2.0, 69: 1.7, 74: 1.3, 84: 1.0, 85: 2.0, 95: .9, 96: 2.4}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()
ESPECIAL = {"goring": mariscal, "enfermera": enfermera}


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None):
    f = ESPECIAL.get(quien) or (lambda *a: retrato(quien, *a)); pega(im, f(q5(boca(n, t)) if n is not None else 0, "guiño" if guino else parpadeo(t, len(quien) * .3) if ojos is None else ojos, mira, gesto), x, y)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False):
    pega(im, busto("anfitrion", boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


def anda(q, t, v=9, **k): return figura(q, "anda", int(t * v) % 4, **k)


def miles(v): return f"{int(v):,}".replace(",", ".")


# ============ 1. EL GANCHO ============
TES = ("t1", "t2", "t3", "t4", "t5", "t6")


def seis(im, t, x, y, izq=True, barba=0, paso=26):
    """Los seis testigos sentados en dos filas."""
    for k, q in enumerate(TES):
        xx, yy = x + (k % 3) * paso + (k // 3) * 12, y + (k // 3) * 17; s = figura(q, "sentado", 0, izq); b = 1 if (int(t * 1.3) + k) % 7 == 0 else 0; pega(im, silla4(), xx + (16 if izq else 4), yy + 14); pega(im, s, xx, yy + b)
        if barba: d = lapiz(im); bx = xx + (21 if izq else 26); d.polygon([(bx, yy + 17 + b), (bx + 9, yy + 17 + b), (bx + 7, yy + 20 + barba + b), (bx + 2, yy + 20 + barba + b)], fill=C["ice" if k % 2 else "grey"], outline=C["ink"])


def taller(t, k, noche=False, pinta_=True, barba=0, sala=None):
    """La escena de la prueba: cuadro en el caballete, pintor y testigos."""
    im = (sala or estudio(noche)).copy(); en_caballete(im, doctores(q20(k)), 134, 142, 150); seis(im, t, 262, 104, True, barba); pega(im, pinta(int(t * 5) % 4 if pinta_ else 0, True), 176, 104); return im


def q20(v): return round(cl(v) * 24) / 24


def s_prueba(t): im = taller(t, .25 + .04 * t); entra(im, placa("ÁMSTERDAM, 1945", "ink", "gold", t=16), t, .12, 10, 8, -270); return im


son(.12, "zas"); [son(.7 + k * .55, "pluma", .8) for k in range(8)]


@lru_cache(None)
def puerta():
    im = pared("slate", "coal").copy(); d = lapiz(im); d.rectangle((126, 14, 258, 150), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((134, 22, 250, 150), fill=C["ink"]); im.paste(cielo("noche").crop((60, 0, 174, 128)), (135, 23)); return im


def s_testigos(t):
    a, b = ini(1), cuando(1, "la policía") - .1
    if t < b:
        im = tinte(estudio(), "ink", .35); m = 1 if int(t * 2.4) % 2 else -1
        for k, q in enumerate(TES):
            x = 4 + k * 54; y = 70 + 3 * math.sin(t * 5 + k * .8); pega(im, amplia(figura(q, "pie", 0, m < 0), 2), x - 8, y)
            if t > a + .15 * k + .1: texto(im, x + 48, 38 - 6 * (1 - sale(t - a - .15 * k - .1, .15)), str(k + 1), 24, "gold", centro=True, sombra="wine")
        return im
    im = puerta().copy(); cara(im, "poli45", 132, 24, t, gesto="firme", mira=(-1, 0, 1, 0)[int((t - b) * 2.5) % 4]); d = lapiz(im); d.rectangle((92, 14, 126, 164), fill=C["tan"], outline=C["ink"]); d.rectangle((97, 24, 121, 80), outline=C["brown"], width=2); d.rectangle((97, 92, 121, 150), outline=C["brown"], width=2); d.ellipse((113, 84, 119, 90), fill=C["gold"]); return im


[son(ini(1) + .15 * k + .1, "bip", .7) for k in range(6)]; son(cuando(1, "la policía"), "cerrojo", 1.1)


@lru_cache(None)
def desastre():
    """El cuadro, si sale mal."""
    c = capa(116, 94); d = lapiz(c); d.rectangle((0, 0, 115, 93), fill=C["mint"]); d.rectangle((0, 60, 115, 93), fill=C["tan"]); d.ellipse((38, 14, 78, 62), fill=C["peach"], outline=C["ink"], width=2); d.ellipse((46, 28, 53, 37), fill=C["white"], outline=C["ink"]); d.ellipse((60, 24, 70, 36), fill=C["white"], outline=C["ink"]); d.point([(49, 33), (50, 33), (66, 29), (66, 30)], fill=C["ink"]); d.line([(48, 48), (54, 52), (62, 47), (70, 51)], fill=C["red"], width=2); d.line([(58, 62), (58, 88)], fill=C["blue"], width=9); d.line([(58, 68), (30, 78)], fill=C["blue"], width=4); d.line([(58, 68), (88, 60)], fill=C["blue"], width=4); [d.line([(40 + k * 5, 18 - k % 2 * 3), (38 + k * 5, 4)], fill=C["brown"], width=2) for k in range(8)]; d.ellipse((6, 6, 20, 20), fill=C["gold"]); [d.line((x, 60, x + 1, 66 + x % 7 * 3), fill=C["mint"], width=2) for x in (12, 26, 84, 97, 108)]; return marcodo(c)


def s_mal(t):
    a, b = ini(2), cuando(2, "vendió") - .1; im = giro(t, "red", "wine", 5); q = sale(t - b, .5) if t > b else 0; pega(im, gira(desastre(), 4 * math.sin(t * 3) if t < b else 0), 128 - 92 * q, 40 + 4 * abs(math.sin(t * 6)) * (t < b))
    if t > b: pega(im, amplia(gordo("senala", 0, True), 2), 226 + 160 * (1 - q), 24); flecha(im, 176, 92, 176 + 54 * sale(t - b - .3, .3), 92, "gold", 6) if t > b + .3 else None
    if t < b: cruz(im, 292, 50, 18, 8) if t > a + .5 else None
    sella(im, "TRAIDOR", t, fin(2) - .75, 192, 118, "red", 7, 32); return tiembla(im, t, fin(2) - .65)


son(ini(2) + .5, "caida"); son(cuando(2, "vendió"), "zas"); son(fin(2) - .75, "sello", 1.6)


def s_bien(t):
    a, b = ini(3), cuando(3, "lo condenarán") - .1; im = giro(t, "green", "pine", 5); pega(im, doctores(), 126, 30 + 4 * math.sin(t * 4)); [destello(im, x, y, t + x) for x, y in ((120, 34), (262, 50), (250, 130))] if t < b else None
    if t < b + .1: visto(im, 306, 64, 20, 9) if t > a + .4 else None
    sella(im, "FALSIFICADOR", t, b + .25, 192, 116, "red", -6, 24); return tiembla(im, t, b + .35)


son(ini(3) + .4, "brillo"); son(cuando(3, "lo condenarán") + .15, "sello", 1.6)


def s_desea(t):
    im = tinte(estudio(), "ink", .2); q = t - ini(4); cara(im, "hanpinta", 36, 76, t, None, "pena", 1, ojos=int(q * 2) % 3 == 1); d = lapiz(im)
    for x in (22, 152): y = 164 - 3 * abs(math.sin(t * 7)); d.rounded_rectangle((x - 13, y, x + 13, y + 26), 5, fill=C["skin"], outline=C["ink"]); d.line((x - 5, y + 4, x + 5, y - 22), fill=C["ink"], width=9); d.line((x + 5, y + 4, x - 5, y - 22), fill=C["ink"], width=9); d.line((x - 5, y + 4, x + 5, y - 22), fill=C["skin"], width=6); d.line((x + 5, y + 4, x - 5, y - 22), fill=C["skin2"], width=6)
    en_caballete(im, doctores(.75), 296, 136, 150); L = ["QUE ME SALGA...", "QUE ME SALGA..."][:1 + (q > .9)]; dice(im, 112, 20, L, pensar=True); return im


son(ini(4), "burbujas", .7); son(ini(4) + .9, "burbujas", .7)


def s_nombre(t): im = pared("pine", "green").copy(); a = ini(5); pega(im, marco(retrato("han", 0, parpadeo(t), 0, "pillo"), 126, 112, "wine"), 122, 10 - 150 * (1 - rebote(t - a, .5))); entra(im, placa("HAN VAN MEEGEREN", "ink", "gold", t=16), t, cuando(5, "Han") + .1, 60, 142, 0, 90); return im


son(ini(5) + .25, "golpe", .8); son(cuando(5, "Han") + .1, "pop")


@lru_cache(None)
def cuento():
    """Libro de cuentos abierto a toda pantalla."""
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); r = random.Random(7); [d.point((r.randrange(W), r.randrange(H)), fill=C["gold"]) for _ in range(60)]; d.rectangle((12, 12, 372, 184), fill=C["wine"], outline=C["ink"], width=2); d.rectangle((20, 8, 364, 178), fill=C["cream"]); d.rectangle((188, 8, 196, 178), fill=C["sand"]); d.line((192, 8, 192, 178), fill=C["tan"]); [d.line((20 + k, 178 + k, 364 - k, 178 + k), fill=C["sand"]) for k in (1, 3)]; d.rectangle((26, 14, 358, 172), outline=C["gold"]); texto(im, 107, 22, "ÉRASE UNA VEZ", 8, "wine", None, True); return im


@lru_cache(None)
def escalera():
    c = capa(34, 96); d = lapiz(c); [d.line((x, 2, x + s * 6, 94), fill=C["brown"], width=4) for x, s in ((9, -1), (23, 1))]; [d.line((8 - y // 18, y, 24 + y // 18, y), fill=C["tan"], width=3) for y in range(8, 92, 13)]; return contorno(c)


def s_pelo(t):
    a, b = cuando(6, "el pequeño") - .1, cuando(6, "que le tomó") - .05; c = cuando(6, "al número") - .1; im = cuento().copy()
    if t < a: q = sale(t - ini(6), .5); [texto(im, 107, 50 + k * 14, "~ ~ ~ ~ ~ ~", 8, "sand", None, True) for k in range(7)]; pega(im, castillo().crop((196, 30, 336, 170)), 206, 22); return im
    g = sale(t - a, .3); x = 214; y = 44; tira = b + .35 < t; pega(im, retrato("goring", 0, tira or parpadeo(t), 0, "susto" if tira else "normal", False).resize((150, 140), Image.NEAREST).crop((0, 0, 150, 134)), x - 8, y); d = lapiz(im)
    ex, ey = 176, 40 - (10 * sale(t - b - .3, .3) if tira else 0); pega(im, escalera(), 150, 86); d = lapiz(im); d.line([(x + 62, y + 17), ((x + 62 + ex + 28) / 2, ey + 22 - (6 if tira else -8)), (ex + 30, ey + 24)], fill=C["brown"], width=2) if t > b else None
    pega(im, figura("han", "senala", 0, False, 4), ex - 24, 30 - (4 if tira else 0)); texto(im, 107, 46, "EL PEQUEÑO", 8, "ink", None, True); texto(im, 107, 58, "PINTOR", 16, "wine", None, True) if t > cuando(6, "pintor") else None
    if tira: dice(im, 296, 20, ["¡AY!"], 10); [d.line((x + 62 + 9 * math.cos(q), y + 14 + 9 * math.sin(q), x + 62 + 15 * math.cos(q), y + 14 + 15 * math.sin(q)), fill=C["red"], width=2) for q in (-2.6, -1.6, -.6)]
    entra(im, placa("EL Nº 2", "white", "wine", t=16), t, c, 230, 152, 0, 60); return im


son(ini(6), "papel", 1.2); son(cuando(6, "el pequeño"), "pop"); son(cuando(6, "que le tomó") + .3, "cuerda", 1.4); son(cuando(6, "que le tomó") + .4, "pop", 1.2); son(cuando(6, "al número"), "zas", .7)


@lru_cache(None)
def corcho():
    im = Image.new("RGBA", (W, H), C["tan"]); d = lapiz(im); r = random.Random(9); [d.point((r.randrange(W), r.randrange(H)), fill=C[r.choice(("brown", "sand", "brown"))]) for _ in range(1500)]; d.rectangle((0, 0, W - 1, H - 1), outline=C["choco"], width=7); d.rectangle((7, 7, W - 8, H - 8), outline=C["brown"]); return im


def s_hilo(t):
    q = t - ini(7); im = giro(t, "navy", "dusk", 6); s = marco(retrato("han", 0, False, 1, "susto" if q > .5 else "normal"), 126, 112, "wine"); a = np.array(s); k = cl((q - .3) / 1.1); y0 = int(a.shape[0] * (1 - .55 * k)); yy = np.arange(a.shape[0])
    a[(yy >= y0)] = 0; pega(im, Image.fromarray(a), 22, 24); d = lapiz(im); y = 24 + y0; x = 40 + 90 * abs(math.sin(q * 9)); hx, hy = 246 + 14 * math.sin(q * 9), 128
    [d.line([(24 + (j * 37 + 11) % 120, 24 + y0), (30 + (j * 53) % 130, 176 - j % 3 * 6)], fill=C[("wine", "coal", "gold")[j % 3]], width=1) for j in range(int(7 * k))]; hilo(im, [(x, y), (hx, hy)]); presentador(im, 262, 82, t, 7, "pillo", -1); d = lapiz(im); d.rectangle((hx - 6, hy - 8, hx + 10, hy + 8), fill=C["skin"], outline=C["ink"]); [d.line((hx - 5, hy + k2, hx + 4, hy + k2), fill=C["skin2"]) for k2 in (-3, 1, 5)]; return im


son(ini(7) + .3, "cuerda", 1.2); son(ini(7) + .75, "cuerda", 1.2)


@lru_cache(None)
def librito(k=1): c = libro(["DIBUJOS"], "coal", 74, 92); d = lapiz(c); d.rectangle((14, 30, 68, 34), fill=C["red"]); d.ellipse((30, 44, 54, 68), outline=C["gold"], width=2); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def postal(): c = capa(104, 74); c.paste(bilbao().crop((20, 14, 304, 196)).resize((96, 62), Image.NEAREST), (4, 4)); d = lapiz(c); d.rectangle((1, 1, 102, 72), outline=C["cream"], width=3); d.rectangle((3, 60, 100, 70), fill=C["cream"]); texto(c, 52, 61, "BILBAO", 8, "wine", None, True); return contorno(c)


def tablon(t, T, foco=None):
    im = corcho().copy(); S = ((telegrama(("NO LO COMPRÉIS",), 134, 78, grande=8), 20, 24, -5), (postal(), 160, 78, 4), (librito(), 288, 22, -4)); L = []
    for k, (s, x, y, a) in enumerate(S):
        if t > T[k]: g = gira(s, a, 1); pega(im, g, x, y - 26 * (1 - sale(t - T[k], .16))); L.append((x + g.width // 2, y + 6))
    hilo(im, L, 1) if len(L) > 1 else None; [pega(im, pin(), x - 8, y - 14) for x, y in L]; return im


T8 = [cuando(8, "un telegrama") - .1, cuando(8, "el puerto") - .1, cuando(8, "y un libro") - .1]


def s_tablon(t): return tablon(t, T8)


[son(a, "golpe", .8) for a in T8]


def s_peor(t): q = sale(t - ini(9) + .1, .9); return luz(tablon(t, T8), 330, 74, 300 - 246 * q, "ink", 60)


son(ini(9), "foco", 1.2)


def s_titulo(t):
    q = t - fin(9) - .4; im = giro(t, "navy", "dusk", 6); d = lapiz(im); d.rectangle((0, 0, W, 16), fill=C["ink"]); d.line((0, 17, W, 17), fill=C["gold"]); x = -260 * (1 - sale(q, .35)); texto(im, 22 + x, 44, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22 - x * 1.5, 76, "DE UN TIMO", 24, "gold", sombra="wine")
    pega(im, busto("anfitrion", 0, "guiño" if q > 2.3 else parpadeo(t), 0, "pillo"), 262, 184 - 132 * sale(q - .1, .4)); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"])
    if q > .8: entra(im, placa("EPISODIO 4", "ink", "gold"), t, fin(9) + 1.2, 22, 116, 0, 90); texto(im, 23, 140, "TUVO QUE DEMOSTRAR QUE"[:int((q - .8) * 30)], 8, "white"); texto(im, 23, 154, "ERA UN FALSIFICADOR"[:max(0, int((q - 1.4) * 30))], 8, "white")
    return im


son(fin(9) + .4, "zas", 1.3); son(fin(9) + 1.2, "moneda"); son(fin(9) + 2.7, "brillo")
P += [(0, 0, s_prueba), (1, 0, s_testigos), (2, 0, s_mal), (3, 0, s_bien), (4, 0, s_desea), (5, 0, s_nombre), (6, 0, s_pelo), (7, 0, s_hilo), (8, 0, s_tablon), (9, 0, s_peor), (9, (.4,), s_titulo)]


# ============ 2. EL PINTOR DEL CERVATILLO ============
def s_fecha(t):
    b = cuando(10, "Su problema") - .1; im = estudio().copy(); en_caballete(im, marcodo(mini(5, 58, 64)), 168, 136, 150); pega(im, pinta(int(t * 5) % 4, False, "hanjoven"), 82, 104)
    if t < b: entra(im, placa("PINTA: SOBRESALIENTE", "ink", "mint"), t, cuando(10, "muy bien") - .1, 214, 30, 180)
    else: q = t - b; s = amplia(calendario("AÑO", "1928", 74), 2); an = 9 * math.exp(-q * 3) * math.sin(q * 14); g = gira(s, an); pega(im, g, 292 - g.width // 2, 14 - 150 * (1 - rebote(q, .5)))
    return im


son(cuando(10, "muy bien") - .1, "brillo", .8); son(cuando(10, "Su problema") + .15, "golpe", 1.1)


def s_siglos(t):
    b = cuando(11, "y estaba") - .1; im = museo("slate", "coal").copy(); pega(im, amplia(moderno(0), 1), 24, 44); pega(im, moderno(1), 98, 40); pega(im, moderno(2), 292, 44); s = marcodo(mini(5, 58, 64)); pega(im, s, 192 - s.width // 2 + 26, 24)
    entra(im, placa("SIGLO XVII", "ink", "gold"), t, cuando(11, "siglo") - .1, 174, 112, 0, 60)
    if t > b: [entra(im, placa("SIGLO XX", "white", "red"), t, b + k * .1, x, 112, 0, 60) for k, x in enumerate((20, 94, 288))]
    for k, (q, x0, v) in enumerate((("t2", 30, 9), ("comprador", 260, -7), ("t5", 330, -10))): pega(im, anda(q, t, 7, izq=v < 0), x0 + (t - ini(11)) * v, 126)
    return im


son(cuando(11, "siglo") - .1, "pop"); [son(cuando(11, "y estaba") + k * .1, "pop", .8) for k in range(3)]


@lru_cache(None)
def ventanas():
    """Fachada holandesa en primer plano con ocho ventanas."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im)
    for f, y in enumerate(range(0, H, 9)): d.line((0, y, W, y), fill=C["choco"]); [d.line((x, y, x, y + 9), fill=C["choco"]) for x in range((f % 2) * 11, W, 22)]
    for j, y in enumerate((14, 108)):
        for k in range(4): x = 14 + k * 92; d.rectangle((x - 5, y - 5, x + 77, y + 82), fill=C["cream"], outline=C["ink"]); d.rectangle((x, y, x + 72, y + 74), fill=C["ink"]); d.rectangle((x - 7, y + 78, x + 79, y + 84), fill=C["white"], outline=C["ink"])
    return im


def s_cervatillo(t):
    a, b, c = ini(12), cuando(12, "El de") - .1, cuando(12, "Estaba") - .1
    if t < c:
        im = giro(t, "green", "pine", 4); s = amplia(cervatillo(), 2); pega(im, s, 70, 34 - 150 * (1 - rebote(t - a, .6))); entra(im, placa("SU MAYOR ÉXITO", "ink", "gold"), t, cuando(12, "éxito") - .2, 196, 52, 200)
        if t > b: pega(im, amplia(corona_(44), 1), 98, 12 - 60 * (1 - rebote(t - b, .4))); entra(im, placa("EL CERVATILLO DE LA", "white", "wine"), t, b, 196, 80, 200); entra(im, placa("PRINCESA JULIANA", "white", "wine"), t, b + .15, 196, 98, 200)
        return im
    im = ventanas().copy(); d = lapiz(im); q = t - c; n = 0
    for k in range(8):
        x, y = 14 + (k % 4) * 92, (14, 108)[k // 4]; o = (0, 5, 2, 7, 4, 1, 6, 3).index(k)
        if q > o * .2: d.rectangle((x, y, x + 72, y + 74), fill=C["gold"]); d.rectangle((x, y + 60, x + 72, y + 74), fill=C["sand"]); pega(im, cervatillo(), x + 11, y + 2); d = lapiz(im); d.line((x + 36, y, x + 36, y + 2), fill=C["ink"]); d.polygon([(x, y), (x + 12, y), (x + 5, y + 74), (x, y + 74)], fill=C["white"]); d.polygon([(x + 72, y), (x + 60, y), (x + 67, y + 74), (x + 72, y + 74)], fill=C["ice"]); n += 1
    return im


son(ini(12) + .25, "golpe", .8); son(cuando(12, "éxito") - .2, "pop"); son(cuando(12, "El de"), "brillo"); [son(cuando(12, "Estaba") - .1 + k * .2, "bip", .6) for k in range(8)]


def s_critico(t):
    im = despacho_critico().copy(); cara(im, "critico", 12, 78, t, None, "firme" if t > cuando(13, "menos") else "normal", 1); d = lapiz(im); d.rectangle((150, 12, 370, 172), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((150, 12, 370, 34), fill=C["wine"], outline=C["ink"]); texto(im, 261, 20, "BOLETÍN DE NOTAS", 8, "cream", None, True); a = cuando(13, "tenía") - .1; e = cuando(13, "menos") - .05
    for k, s in enumerate(("DIBUJO", "COLOR", "LUZ", "PACIENCIA", "ORIGINALIDAD")):
        t0 = a + k * .26 if k < 4 else e + .25; y = 46 + k * 25; texto(im, 164, y + 3, s, 8, "ink", None); d.line((164, y + 16, 356, y + 16), fill=C["sand"])
        if t > t0: visto(im, 340, y + 4, 9, 4) if k < 4 else cruz(im, 340, y + 5, 9, 5)
    return tiembla(im, t, e + .3)


@lru_cache(None)
def despacho_critico(): im = estantes().crop((40, 0, 40 + W, H)).copy(); return tinte(im, "ink", .25)


[son(cuando(13, "tenía") - .1 + k * .26, "tic", 1.4) for k in range(4)]; son(cuando(13, "menos") + .2, "tacha", 1.3)


def s_idea(t):
    b = cuando(14, "A un falsificador") - .1; c = cuando(14, "le da") - .05; im = estudio(True).copy(); q = t > c
    if t < b:
        cara(im, "hanjoven", 132, 80, t, None, "pena", 0, ojos=int(t * 2) % 4 == 0); dh = cuando(14, "le duele") - .1
        if t > dh: s = corazon(3); x = 300; k = sale(t - dh - .25, .3); a, z = s.crop((0, 0, s.width // 2, s.height)), s.crop((s.width // 2, 0, s.width, s.height)); pega(im, gira(a, 14 * k), x - s.width // 2 - 9 * k, 50); pega(im, gira(z, -14 * k), x + 9 * k, 50)
        return im
    im = tinte(im, "ink", .5) if not q else im; cara(im, "hanjoven", 132, 80, t, None, "pillo" if q else "normal", 0, guino=t > fin(14) - .1)
    if q: im = im if t > c + .1 else tinte(im, "gold", .3); s = amplia(bombilla(True), 2); pega(im, s, 192 - s.width // 2, 4); d = lapiz(im); [d.line((192 + 30 * math.cos(a), 30 + 30 * math.sin(a), 192 + (38 + 4 * math.sin(t * 9)) * math.cos(a), 30 + (38 + 4 * math.sin(t * 9)) * math.sin(a)), fill=C["gold"], width=2) for a in (3.3, 3.9, 5.5, 6.1)]
    else: pega(im, amplia(bombilla(False), 2), 168, 4)
    return im


@lru_cache(None)
def corazon(k=2): c = capa(18, 17); d = lapiz(c); d.ellipse((1, 1, 9, 9), fill=C["red"]); d.ellipse((8, 1, 16, 9), fill=C["red"]); d.polygon([(1, 6), (16, 6), (9, 15), (8, 15)], fill=C["red"]); d.point([(4, 3), (3, 4)], fill=C["white"]); return amplia(contorno(c), k)


son(cuando(14, "le duele") + .15, "tacha", 1.2); son(cuando(14, "le da"), "foco"); son(cuando(14, "le da") + .1, "brillo", 1.2)
P += [(10, 0, s_fecha), (11, 0, s_siglos), (12, 0, s_cervatillo), (13, 0, s_critico), (14, 0, s_idea)]


# ============ 3. LA RECETA ============
def s_vermeer(t):
    a, b, c = cuando(15, "Vermeer") - .1, cuando(15, "se conocen") - .1, cuando(15, "y casi") - .1; im = museo("wine", "choco").copy()
    if t < b: s1, s2 = marcodo(perla()), marcodo(lechera()); cae(im, amplia(s1, 1), t, ini(15), 110, 30, .5); cae(im, s2, t, ini(15) + .2, 274, 30, .5); entra(im, placa("VERMEER", "ink", "gold", t=16), t, a, 132, 120, 0, 80); return im
    entra(im, ficha([("JOHANNES", "wine"), ("VERMEER", "wine"), "DELFT", "1632-1675"], 178, 98, perla(), "navy", "PINTOR"), t, b, 12, 40, -200); k = min(35, int((t - b) * 26)); x0 = 204; d = lapiz(im); d.rectangle((x0, 34, 376, 82), fill=C["ink"], outline=C["gold"], width=2); texto(im, 292, 40, "CUADROS CONOCIDOS", 8, "white", centro=True); texto(im, 292, 56, str(k), 16, "gold", centro=True)
    if t > c: d.rectangle((x0, 90, 376, 140), fill=C["ink"], outline=C["gold"], width=2); texto(im, 292, 96, "DATOS DE SU VIDA", 8, "white", centro=True); texto(im, 292, 114, "CASI NADA"[:int((t - c - .2) * 16)], 16, "red", centro=True) if t > c + .25 else None
    return im


son(ini(15) + .2, "golpe", .8); son(ini(15) + .4, "golpe", .8); son(cuando(15, "Vermeer"), "pop"); [son(cuando(15, "se conocen") + k * .1, "bip", .4) for k in range(12)]; son(cuando(15, "y casi"), "zas")


def s_hueco(t):
    im = museo("wine", "choco").copy(); d = lapiz(im); a = ini(16)
    for k in range(36):
        x, y = 12 + (k % 12) * 30, 18 + (k // 12) * 42
        if k == 19: d.rectangle((x, y, x + 26, y + 36), fill=C["gold" if int(t * 5) % 2 else "ink"], outline=C["gold"], width=2); texto(im, x + 14, y + 12, "?", 16, "ink" if int(t * 5) % 2 else "gold", None, True)
        else: pega(im, marcodo(mini(k, 20, 30), 3), x, y)
    pega(im, figura("hanjoven", "senala", 0, False, 10), 170 - 60 * (1 - sale(t - a, .5)), 108); return im


[son(ini(16) + k * .4, "bip", .7) for k in range(4)]


@lru_cache(None)
def caracol():
    c = capa(40, 24); d = lapiz(c); d.polygon([(2, 21), (34, 21), (38, 12), (33, 11), (30, 17), (8, 17)], fill=C["sand"]); d.ellipse((7, 1, 26, 20), fill=C["orange"]); d.arc((10, 4, 23, 17), 0, 300, fill=C["brown"], width=2); d.arc((13, 7, 20, 14), 90, 400, fill=C["brown"]); d.line((35, 12, 34, 6), fill=C["sand"]); d.line((37, 12, 38, 6), fill=C["sand"]); d.point([(34, 5), (38, 5)], fill=C["ink"]); return contorno(c)


def s_seca(t):
    b = cuando(17, "El óleo") - .1; im = estudio(t < b).copy(); s = marcodo(mini(5, 74, 84)); en_caballete(im, s, 192, 142, 156); q = t - b; pega(im, cartel("RECIÉN PINTADO", 8), 132, 118)
    if t < b: return im
    k = cl(q / (fin(17) - b)); [telaranas(im, x, y, 46 * cl(k * 1.6 - .2), sx, 1) for x, y, sx in ((0, 0, 1), (W - 1, 0, -1))] if k > .15 else None; d = lapiz(im); d.rectangle((262, 26, 372, 76), fill=C["ink"], outline=C["gold"], width=2); texto(im, 318, 32, "SECÁNDOSE", 8, "white", centro=True); texto(im, 318, 50, f"AÑO {int(1 + 49 * k)}", 16, "gold", centro=True)
    pega(im, caracol(), 20 + 110 * k, 160); presentador(im, 266, 84, t, None, "normal", -1); return im


son(cuando(17, "El óleo"), "zas", .7); [son(cuando(17, "El óleo") + k * .3, "tic", 1.1) for k in range(12)]


def s_algodon(t):
    a, b = cuando(18, "algodón") - .5, cuando(18, "y se") - .05; im = giro(t, "mag", "dusk", 3); s = marcodo(mini(5, 74, 84)).copy(); k = cl((t - a) / max(.1, b - a)); d = lapiz(s)
    if k > 0: r = random.Random(4); [d.line((26 + j * 3, 34 + j % 5 * 3, 26 + j * 3 + r.randint(6, 20) * k, 62 + r.randint(0, 22) * k), fill=C[r.choice(("gold", "skin", "tan", "blue", "sand"))], width=4) for j in range(int(15 * k))]
    s = amplia(s, 1); pega(im, s, 60, 30); x, y = 136 + 14 * math.sin(t * 13) * (0 < k < 1), 64 + 24 * k; d = lapiz(im); d.line((x + 12, y + 4, x + 74, y + 40), fill=C["cream"], width=5); d.line((x + 40, y + 20, x + 90, y + 52), fill=C["skin"], width=18); d.line((x + 86, y + 48, x + 160, y + 90), fill=C["blue"], width=24); d.ellipse((x - 9, y - 9, x + 15, y + 13), fill=C["white" if k < .2 else "peach"], outline=C["ink"])
    if t < b: d.rectangle((292, 20, 330, 70), fill=C["ice"], outline=C["ink"], width=2); d.rectangle((302, 8, 320, 20), fill=C["brown"], outline=C["ink"]); d.rectangle((294, 40, 328, 54), fill=C["white"]); texto(im, 312, 44, "ALC", 8, "red", None, True)
    sella(im, "¡ES NUEVO!", t, b, 236, 52, "red", 7, 16); return tiembla(im, t, b + .1)


son(cuando(18, "algodón") - .4, "tacha", .8); son(cuando(18, "algodón"), "tacha", .8); son(cuando(18, "y se"), "sello", 1.4)


@lru_cache(None)
def quemado(k): c = marcodo(mini(k + 40, 44, 50)).copy(); a = np.array(c); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; m = np.hypot(xx - 30, yy - 40) < 24 + 5 * np.sin(np.arctan2(yy - 40, xx - 30) * 5); g = a[..., 3] > 0; a[m & g] = C["ink"]; a[(np.hypot(xx - 30, yy - 40) < 12) & g] = C["coal"]; return Image.fromarray(a)


@lru_cache(None)
def frasco(s="BAQUELITA"):
    c = capa(92, 104); d = lapiz(c); d.rectangle((34, 1, 58, 14), fill=C["brown"]); d.polygon([(38, 14), (54, 14), (54, 34), (84, 50), (84, 100), (8, 100), (8, 50), (38, 34)], fill=C["orange"]); d.polygon([(54, 34), (84, 50), (84, 100), (72, 100), (72, 54), (54, 42)], fill=C["tan"]); d.line([(12, 54), (12, 94)], fill=C["cream"], width=2); d.rectangle((8, 60, 84, 84), fill=C["cream"]); texto(c, 47, 68, s, 8, "ink", None, True); return contorno(c)


def s_baquelita(t):
    a, b = ini(19), cuando(19, "mezclar") - .1; im = estudio(True).copy()
    if t < b:
        k = int((t - a) / .62); q = (t - a) % .62; s = quemado(min(k, 4)) if q > .22 else marcodo(mini(min(k, 4) + 40, 44, 50)); en_caballete(im, s, 192, 134, 146); humo(im, 192, 104, q - .18, .5); pega(im, figura("hanjoven", "pie" if q > .2 else "senala"), 110, 104); s = placa(str(1932 + min(4, k)), "gold", "ink", "gold", t=16); pega(im, s, 262, 40); texto(im, 294, 78, "PRUEBA " + str(k * 7 + 3), 8, "white", centro=True); return im
    q = t - b; im = giro(t, "orange", "tan", 5); [pega(im, amplia(pastilla(c), 1), 30 + j * 44, 128) for j, c in enumerate(("red", "gold", "blue", "white"))]; k = cl(q / .6); s = gira(frasco(), 28 * k); pega(im, s, 228, 6 + 120 * (1 - sale(q, .3))); d = lapiz(im); [d.ellipse((212 - j * 9 - 3, 60 + ((t * 90 + j * 21) % 74), 212 - j * 9 + 3, 68 + ((t * 90 + j * 21) % 74)), fill=C["orange"], outline=C["ink"]) for j in range(5)] if k > .8 else None; return im


@lru_cache(None)
def pastilla(col): c = capa(46, 34); d = lapiz(c); d.ellipse((1, 10, 43, 32), fill=C["cream"]); d.ellipse((5, 6, 39, 24), fill=C[col]); d.arc((9, 9, 30, 20), 180, 270, fill=C["white"]); return contorno(c)


[son(ini(19) + .2 + k * .62, "explosion" if k % 2 else "humo", .45 if k % 2 else 1.2) for k in range(int((cuando(19, "mezclar") - ini(19)) / .62))]; son(cuando(19, "mezclar"), "zas"); son(cuando(19, "baquelita") - .1, "burbujas")


def s_telefono(t): q = t - ini(20); im = giro(t, "tan", "brown", 4); on = q % 1 < .55; s = gira(amplia(telefono40(1, on), 3), (4 if int(t * 24) % 2 else -4) if on else 0); pega(im, s, 192 - s.width // 2, 96 - s.height // 2); d = lapiz(im); [d.arc((192 - r, 40 - r, 192 + r, 40 + r), 200, 340, fill=C["white"], width=2) for r in (50, 66)] if on else None; return im


[son(ini(20) + k * 1.0 + j * .07, "bip", .8) for k in range(3) for j in range(7)]


@lru_cache(None)
def chef(q="hanjoven", izq=False):
    c = capa(56, 92); pega(c, figura(q, "senala"), 0, 18); d = lapiz(c); d.rectangle((20, 16, 34, 28), fill=C["white"], outline=C["ink"]); d.ellipse((15, 3, 28, 18), fill=C["white"], outline=C["ink"]); d.ellipse((25, 2, 39, 18), fill=C["white"], outline=C["ink"]); d.rectangle((21, 12, 33, 20), fill=C["white"]); d.rectangle((19, 50, 32, 68), fill=C["white"]); return c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c


T21 = [cuando(21, "Un lienzo") - .1, cuando(21, "Se le quita") - .1, cuando(21, "Se pinta") - .1]


def s_receta(t):
    im = plato_cocina().copy(); entra(im, placa("COCINANDO UN VERMEER", "ink", "gold", "wine"), t, ini(21) + .05, 128, 10, 0, -40); c = chef(); pega(im, amplia(c, 2), 2, 22); d = lapiz(im); a, b, e = T21
    if t > a:
        w, h = 100, 78; x, y = 122, 52; s = marcodo(mini(77, w - 14, h - 14)).copy() if t < e else marcodo(emaus(False).resize((w - 14, h - 14), Image.NEAREST)).copy(); q = np.array(s); yy, xx = np.mgrid[:q.shape[0], :q.shape[1]]; I = (xx > 7) & (xx < q.shape[1] - 9) & (yy > 7) & (yy < q.shape[0] - 9)
        if t < e: k = cl((t - b) / 1.0); m = I & (xx < 8 + (w - 14) * k + 3 * np.sin(yy)); q[m] = C["cream"]; q[m & ((xx * 7 + yy * 5) % 23 < 2)] = C["sand"]
        else: k = cl((t - e) / .9); m = I & (yy > 8 + (h - 14) * k + 2 * np.sin(xx / 3)); q[m] = C["cream"]
        s = Image.fromarray(q); pega(im, s, x, y - 90 * (1 - rebote(t - a, .4))); d = lapiz(im)
        if b < t < e: xx_ = x + 8 + (w - 14) * cl((t - b) / 1.0); yy_ = y + 30 + 20 * math.sin(t * 16); d.rectangle((xx_ - 9, yy_ - 7, xx_ + 9, yy_ + 7), fill=C["grey"], outline=C["ink"]); [d.point((xx_ + (j * 13) % 20 - 10, y + h + (t * 80 + j * 17) % 30), fill=C["brown"]) for j in range(8)]
        if t > e: yy_ = y + 8 + (h - 14) * cl((t - e) / .9); xx_ = x + 48 + 34 * math.sin(t * 15); d.line((xx_, yy_, xx_ + 26, yy_ - 26), fill=C["tan"], width=4); d.rectangle((xx_ - 4, yy_ - 4, xx_ + 4, yy_ + 4), fill=C["blue"], outline=C["ink"])
    d.rectangle((246, 34, 378, 118), fill=C["cream"], outline=C["ink"], width=2); texto(im, 313, 40, "RECETA", 8, "wine", None, True); d.line((254, 51, 370, 51), fill=C["tan"])
    for k, (s1, s2) in enumerate((("LIENZO DE", "1650"), ("QUITAR EL", "CUADRO"), ("PINTAR", "OTRO"))):
        if t > T21[k]: texto(im, 252, 57 + k * 20, f"{k + 1}", 8, "red", None); texto(im, 266, 57 + k * 20, f"{s1} {s2}" if len(s1 + s2) < 13 else s1, 8, "ink", None); texto(im, 266, 66 + k * 20, s2, 8, "ink", None) if len(s1 + s2) >= 13 else None
    return im


son(ini(21), "campana", .5); son(T21[0] + .2, "golpe", .8); [son(T21[1] + k * .25, "tacha", .8) for k in range(4)]; [son(T21[2] + k * .3, "pluma", .9) for k in range(3)]


def s_horno(t):
    a, b = ini(22), cuando(22, "Hay quien") - .1; c = cuando(22, "pizza") - .1; im = plato_cocina().copy(); s = horno().copy(); d = lapiz(s); g = int(20 + 85 * cl((t - a - .4) / 1.2)); texto(s, 80, 8, f"{g}ºC", 8, "red", None, True); e = emaus(False).resize((62, 34), Image.NEAREST); pega(s, e, 30, 40 + (1 if int(t * 7) % 2 else 0))
    if t > c - .1: k = sale(t - c + .1, .3); pega(s, pizza(11), 14 - 30 * (1 - k) + 1, 64); pega(s, pizza(11), 80 + 30 * (1 - k), 64)
    d = lapiz(s); [d.line((x_, 86, x_ + 2 * math.sin(t * 9 + x_), 79), fill=C["gold"], width=2) for x_ in range(18, 106, 8)]; z = amplia(s, 1); pega(im, z.resize((int(z.width * 1.5), int(z.height * 1.5)), Image.NEAREST), 104, 26); pega(im, amplia(chef(), 1), 40, 76)
    if t > b: entra(im, placa("SEGÚN CUENTAN", "white", "wine"), t, b, 272, 10, 140); presentador(im, 280, 84, t, None, "pillo", -1)
    if t > c + .3: texto(im, 194, 6, "¡DING!", 16, "gold", centro=True, sombra="wine")
    return im


son(ini(22) + .1, "cajon", .8); son(ini(22) + .5, "mecha", 1.0); son(cuando(22, "Hay quien"), "zas", .7); son(cuando(22, "pizza") + .25, "campana", 1.0)


@lru_cache(200)
def grietas(k, col="brown", w=112, h=102):
    """Red de grietas transparente que crece con k."""
    c = capa(w, h); d = lapiz(c); r = random.Random(15)
    for j in range(int(46 * k)):
        x, y = r.randrange(w), r.randrange(h); a = r.uniform(0, 6.28)
        for _ in range(r.randint(3, 6)): x2, y2 = x + r.randint(5, 11) * math.cos(a), y + r.randint(5, 11) * math.sin(a); d.line((x, y, x2, y2), fill=C[col]); x, y = x2, y2; a += r.uniform(-.9, .9)
    return c


def s_grietas(t):
    a, b, c = ini(23), cuando(23, "Y en las") - .1, cuando(23, "Que hace") - .1; im = plato_cocina().copy(); en = q20(cl((t - a) / 1.2)); s = emaus(False).copy()
    if t < cuando(23, "para que") - .1:      # el lienzo se enrolla en el cilindro
        k = cl((t - a) / 1.0); w = int(112 * (1 - .8 * k)); v = s.crop((0, 0, w, 102)); pega(im, v, 126, 26); d = lapiz(im); x = 126 + w; r = 13 + 5 * k; d.rectangle((x - 4, 14, x - 4 + 2 * r, 140), fill=C["tan"], outline=C["ink"]); d.rectangle((x - 1, 22, x - 7 + 2 * r, 132), fill=C["sand"], outline=C["brown"]); [d.line((x - 1, y, x - 7 + 2 * r, y - 7), fill=C["brown"]) for y in range(30 + int(t * 30) % 14, 132, 14)]; d.ellipse((x - 4, 9, x - 4 + 2 * r, 19), fill=C["cream"], outline=C["ink"]); return im
    k = q20(cl((t - cuando(23, "para que") + .1) / .9)); pega(s, grietas(k, "choco" if t > b + .5 else "cream"), 0, 0); s = marcodo(s); pega(im, s, 44 if t > b else 126, 22); d = lapiz(im)
    if t > b:
        q = sale(t - b, .3); z = tintero(); g = gira(z, 40 * q); pega(im, g, 190, 8 + 60 * (1 - q)); [d.rectangle((178 + j * 3, 60 + (t * 70 + j * 23) % 50, 180 + j * 3, 64 + (t * 70 + j * 23) % 50), fill=C["ink"]) for j in range(4)]
        entra(im, placa("TINTA CHINA", "white", "ink", "gold"), t, b + .2, 254, 40, 160)
    if t > c: entra(im, placa("=", "ink", "gold"), t, c, 296, 62, 160); entra(im, placa("300 AÑOS", "ink", "gold", t=16), t, c + .1, 236, 84, 160); entra(im, placa("DE MUGRE", "ink", "gold", t=16), t, c + .25, 236, 112, 160)
    return im


@lru_cache(None)
def tintero(): c = capa(62, 58); d = lapiz(c); d.rectangle((20, 1, 42, 10), fill=C["slate"]); d.polygon([(22, 10), (40, 10), (40, 18), (58, 28), (58, 54), (4, 54), (4, 28), (22, 18)], fill=C["ink"]); d.rectangle((4, 32, 58, 48), fill=C["cream"]); texto(c, 32, 37, "TINTA", 8, "ink", None, True); return contorno(c, "grey")


[son(ini(23) + k * .24, "cuerda", .8) for k in range(4)]; [son(cuando(23, "para que") + k * .16, "tic", 1.5) for k in range(6)]; son(cuando(23, "Y en las"), "burbujas"); son(cuando(23, "Que hace"), "moneda")
P += [(15, 0, s_vermeer), (16, 0, s_hueco), (17, 0, s_seca), (18, 0, s_algodon), (19, 0, s_baquelita), (20, 0, s_telefono), (21, 0, s_receta), (22, 0, s_horno), (23, 0, s_grietas)]


# ============ 4. EL VERMEER QUE FALTABA ============
@lru_cache(None)
def album():
    """Doble página de un álbum de cromos con un hueco; el hueco es (214, 36)-(292, 112)."""
    im = escritorio(False).copy(); d = lapiz(im); d.rectangle((14, 8, 370, 180), fill=C["blue"], outline=C["ink"], width=2); d.rectangle((20, 12, 364, 176), fill=C["cream"]); d.rectangle((188, 12, 196, 176), fill=C["sand"]); d.line((192, 12, 192, 176), fill=C["tan"]); texto(im, 104, 19, "MI ÁLBUM DE VERMEER", 8, "wine", None, True)
    for k, s in enumerate((perla(), lechera(), mini(61, 60, 70), mini(5, 60, 70))): x, y = 32 + (k % 2) * 78, 32 + (k // 2) * 72; s = s.resize((56, 62), Image.NEAREST); d = lapiz(im); d.rectangle((x - 3, y - 3, x + 58, y + 64), fill=C["white"], outline=C["grey"]); pega(im, s, x, y)
    for k in range(2): x = 210 + k * 78; s = mini(81 + k, 56, 46); d = lapiz(im); d.rectangle((x - 3, 121, x + 58, 172), fill=C["white"], outline=C["grey"]); pega(im, s, x, 124)
    d = lapiz(im); [d.line((x, y, min(x + 5, 352), y), fill=C["red"], width=2) for x in range(212, 352, 10) for y in (22, 112)]; [d.line((x, y, x, min(y + 5, 112)), fill=C["red"], width=2) for y in range(22, 112, 10) for x in (212, 352)]; texto(im, 282, 52, "¿?", 32, "sand", None, True); return im


def s_invento(t):
    a, b = cuando(24, "No copió") - .1, cuando(24, "Se inventó") - .1
    if t < b:
        im = estudio(True).copy(); en_caballete(im, marcodo(perla()), 84, 136, 146); en_caballete(im, marcodo(perla()), 262, 136, 146); pega(im, pinta(int(t * 5) % 4, False, "hanjoven"), 158, 104); texto(im, 173, 60, "=", 24, "white", centro=True)
        if t > a + .35: cruz(im, 262, 94, 34, 11)
        return im
    im = album().copy(); q = t - b - .25
    if q > 0: k = sale(q, .35); s = emaus(False).resize((126, 82), Image.NEAREST); g = gira(s, 16 * (1 - k), 1 + .5 * (1 - k)); pega(im, g, 282 - g.width // 2, 67 - g.height // 2 - 60 * (1 - k)); [destello(im, x, y, t + x) for x, y in ((216, 26), (348, 30), (344, 108))] if q > .4 else None
    return im


son(cuando(24, "No copió") + .25, "tacha", 1.3); son(cuando(24, "Se inventó") + .2, "papel"); son(cuando(24, "Se inventó") + .5, "sello", .9); son(cuando(24, "faltaba"), "brillo")


def s_italia(t):
    a, b = cuando(25, "había") - .1, cuando(25, "Pero no") - .1
    if t < b:
        im = mapa_europa().copy(); d = lapiz(im); x, y = ruta(im, [(192, 56), (206, 84), (228, 112), (258, 146)], cl((t - a) / .9)) if t > a else (192, 56); texto(im, 152, 44, "DELFT", 8, "wine", "cream", True); texto(im, 226, 160, "ITALIA", 8, "wine", "cream", True) if t > a else None; pega(im, pin(), 184, 34); pega(im, pin("blue"), 250, 124) if t > a + .8 else None
        for k, q in enumerate(("experto", "director")): cara(im, q, 2 + k * 270, 100, t, None, "pillo", 1 if k == 0 else -1)
        if t > ini(25) + .6: dice(im, 66, 62, ["¿Y SI..."], 14) ; dice(im, 214, 48, ["...FUE A ITALIA?"], 100) if t > a + .4 else None
        return im
    im = escritorio().copy(); llama(im, 28, 14, t); s = amplia(carpeta("PRUEBAS", 118, 80), 2); pega(im, s, 74, 14 + 170 * (1 - sale(t - b, .3))); q = t - b - .5
    if q > 0: x, y = 180 + 40 * math.sin(q * 3.2), 34 - 10 * math.sin(q * 5); w = 6 if int(t * 14) % 2 else 2; d = lapiz(im); d.polygon([(x, y), (x - 9, y - w), (x - 7, y + 5)], fill=C["grey"], outline=C["ink"]); d.polygon([(x, y), (x + 9, y - w), (x + 7, y + 5)], fill=C["grey"], outline=C["ink"])
    sella(im, "VACÍA", t, b + .8, 192, 138, "red", 8, 16); return im


son(ini(25) + .6, "pop"); [son(cuando(25, "había") + k * .16, "tic", 1.1) for k in range(6)]; son(cuando(25, "Pero no"), "papel"); son(cuando(25, "Pero no") + .7, "sello", 1.2)


def s_aparece(t):
    a, b, c = cuando(26, "La cena") - .1, cuando(26, "Tres") - .1, cuando(26, "y volvía") - .1; im = giro(t, "gold", "sand", 6)
    if t < c:
        s = amplia(emaus(), 1); q = sale(t - a, .6) if t > a else 0; pega(im, s, 129, 12 - 140 * (1 - q)); entra(im, placa("LA CENA DE EMAÚS", "ink", "gold", "wine", t=16), t, a + .25, 60, 134, 0, 80)
        if t < a: texto(im, 192, 70, "¡TACHÁN!" if t > ini(26) + .5 else "", 32, "white", centro=True, sombra="wine")
        if t > b: [entra(im, sello(s_, "red", 8, an), t, b + k * .15, x, y, dx, 0) for k, (s_, x, y, dx, an) in enumerate((("300 AÑOS", 22, 40, -150, 8), ("PERDIDA", 276, 48, 150, -8)))]
        return im
    im = tinte(museo("wine", "choco"), "ink", .1); pega(im, emaus(), 129, 6); [cara(im, q, x, 86 + 130 * (1 - sale(t - c - k * .12, .35)), t + k, None, "pillo", 0, guino=t > c + 1.0 + k * .3) for k, (q, x) in enumerate((("experto", 6), ("director", 132), ("march1", 258)))]; entra(im, placa("¡LO SABÍAMOS!", "ink", "gold", t=16), t, cuando(26, "darles") - .1, 86, 152, 0, 60); return im


son(ini(26) + .5, "brillo", 1.2); son(cuando(26, "La cena") + .1, "campana", .8); son(cuando(26, "La cena") + .3, "zas"); [son(cuando(26, "Tres") + k * .15, "sello", .9) for k in range(2)]; son(cuando(26, "y volvía"), "zas"); son(cuando(26, "darles") - .1, "viva", .8)


def monaco(t):
    im = alta_mar(t, "dia", 122); pega(im, montes(23, "green", None, (40, 66)), -330, -16); pega(im, casas(12, 170, 44, "dia", (22, 34)), -6, 82); pega(im, velero_blanco(), 280 - (t * 6) % 60, 94 + math.sin(t * 2)); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["cream"]); d.rectangle((0, 156, W, 163), fill=C["white"], outline=C["sand"]); [d.rectangle((x, 132, x + 6, 157), fill=C["white"], outline=C["sand"]) for x in range(6, W, 24)]; d.rectangle((0, 128, W, 133), fill=C["white"], outline=C["sand"]); [d.line((192 + (x - 192) * .7, 164, x, H), fill=C["sand"]) for x in range(-80, 480, 40)]; return im


@lru_cache(None)
def velero_blanco(): c = capa(40, 40); d = lapiz(c); d.polygon([(18, 2), (18, 28), (4, 28)], fill=C["white"]); d.polygon([(21, 6), (34, 28), (21, 28)], fill=C["ice"]); d.polygon([(2, 31), (38, 31), (32, 38), (8, 38)], fill=C["wine"]); return contorno(c)


def s_monaco(t):
    b, c = cuando(27, "Abraham") - .1, cuando(27, "Tenía") - .1; im = monaco(t); en_caballete(im, emaus(), 280, 146, 156); cara(im, "bredius", 24, 80, t, None, "normal", 1); x, y = 224 + 34 * math.sin(t * 1.6), 60 + 16 * math.sin(t * 2.7); entra(im, placa("MÓNACO, 1937", "ink", "gold"), t, ini(27) + .1, 10, 10, -140) if t < b else None
    if t > b: entra(im, placa("ABRAHAM BREDIUS", "ink", "gold"), t, b, 10, 10, -160); entra(im, placa("EL GRAN ESPECIALISTA", "white", "wine"), t, cuando(27, "el gran") - .1, 10, 28, -190)
    if t > c: entra(im, placa("82 AÑOS", "ink", "mint"), t, c, 10, 46, -160)
    pega(im, amplia(lupa(14), 2), x, y); return im


son(ini(27) + .1, "gaviota", .8); son(cuando(27, "Abraham"), "zas", .7); son(cuando(27, "el gran"), "pop"); son(cuando(27, "Tenía"), "pop")


@lru_cache(None)
def revista():
    c = capa(226, 166); d = lapiz(c); d.rectangle((1, 1, 224, 164), fill=C["cream"]); d.rectangle((1, 160, 224, 164), fill=C["sand"]); d.rectangle((1, 1, 224, 22), fill=C["pine"]); texto(c, 113, 8, "REVISTA DE ARTE, 1937", 8, "cream", None, True); pega(c, emaus(False).resize((74, 66), Image.NEAREST), 10, 30); d = lapiz(c); d.rectangle((9, 29, 84, 96), outline=C["ink"]); r = random.Random(3); [d.line((94, y, 94 + r.randint(96, 118), y), fill=C["grey"]) for y in range(32, 98, 5)]; return contorno(c)


def s_maravilloso(t):
    a, b = cuando(28, "un momento") - .1, cuando(28, "La obra") - .1; im = giro(t, "blush", "wine", 5); pega(im, revista(), 8, 10); L = ("«UN MOMENTO", "MARAVILLOSO EN LA", "VIDA DE UN AMANTE", "DEL ARTE»"); n = max(0, int((t - a) * 17)); d = lapiz(im); d.rectangle((14, 108, 226, 168), fill=C["gold"])
    for k, l in enumerate(L): s = l[:max(0, n)]; n -= len(l); texto(im, 121 - ancho(l) // 2, 114 + k * 13, s, 8, "ink", None) if s else None
    cara(im, "bredius", 252, 82, t, None, "pillo", -1); [pega(im, corazon(1 + k % 2), 252 + (k * 41) % 110 + 6 * math.sin(t * 3 + k), 100 - ((t - a) * 34 + k * 27) % 110) for k in range(5)] if t > a else None
    if t > b: sella(im, "OBRA MAESTRA", t, b + .15, 180, 60, "red", 7, 16)
    return tiembla(im, t, b + .25, 3)


son(ini(28), "papel"); [son(cuando(28, "un momento") + k * .13, "tecla", .9) for k in range(22)]; [son(cuando(28, "un momento") + .4 + k * .9, "burbujas", .4) for k in range(4)]; son(cuando(28, "La obra") + .1, "sello", 1.4)


def s_museo(t):
    a, b = cuando(29, "pagó") - .1, cuando(29, "medio") + .2; im = museo("green", "pine").copy(); pega(im, emaus(), 40, 20); cordon(im, (24, 104, 184), 160); [pega(im, figura(q, "pie", 0, True), 196 + k * 34, 126 + (k % 2) * 6 - abs(math.sin(t * 4 + k))) for k, q in enumerate(("comprador", "t2", "march1", "t4", "director"))]
    entra(im, placa("RÓTERDAM, 1938", "ink", "gold"), t, ini(29) + .1, 206, 20, 190)
    if t > a: k = cl((t - a) / max(.3, b - a)); d = lapiz(im); d.rectangle((192, 44, 376, 92), fill=C["ink"], outline=C["gold"], width=2); texto(im, 285, 53, miles(520000 * k), 16, "gold", centro=True); texto(im, 285, 76, "FLORINES", 8, "white", centro=True); [pega(im, moneda(6, math.cos(t * 6 + j)), 200 + (j * 37) % 170, (t * 120 + j * 53) % 60 + 92) for j in range(4)] if k < 1 else None
    return im


son(ini(29) + .1, "pop"); [son(cuando(29, "pagó") + k * .15, "moneda", .6) for k in range(9)]


@lru_cache(None)
def tarta():
    c = capa(92, 62); d = lapiz(c); d.ellipse((2, 46, 89, 60), fill=C["ice"]); d.rectangle((12, 26, 79, 52), fill=C["cream"]); d.ellipse((12, 46, 79, 58), fill=C["cream"]); d.rectangle((68, 28, 79, 52), fill=C["sand"]); d.ellipse((12, 18, 79, 34), fill=C["blush"]); [d.ellipse((x, 27 + abs(x - 45) // -9 + 3, x + 11, 40 + (x % 3) * 3), fill=C["blush"]) for x in range(13, 72, 11)]; d.rectangle((43, 4, 48, 26), fill=C["white"]); [d.line((43, y, 48, y - 3), fill=C["red"], width=2) for y in (10, 17, 24)]; return contorno(c)


def s_tarta(t):
    a, b = ini(30), cuando(30, "tenía") - .1; im = tinte(museo("green", "pine"), "ink", .15); pega(im, emaus(), 129, 16); entra(im, placa("SIGLO XVII", "ink", "gold"), t, a + .2, 148, 134, 0, 60) if t < b else None
    if t > b:
        d = lapiz(im); q = sale(t - b, .3); d.polygon([(178, 20), (192, -12 + 2 * math.sin(t * 5)), (206, 20)], fill=C["red"], outline=C["ink"]); d.line((183, 9, 201, 9), fill=C["gold"], width=2); pega(im, tarta(), 146, 126 + 90 * (1 - q)); llama(im, 192, 131 + 90 * (1 - q), t); r = random.Random(5); [d.rectangle((x, (y + t * v) % 200, x + 2, (y + t * v) % 200 + 3), fill=C[c]) for x, y, v, c in ((r.randrange(W), r.randrange(200), r.randint(30, 70), r.choice(("red", "gold", "mint", "sky"))) for _ in range(46))]
        texto(im, 62, 60, "¡FELIZ", 16, "gold", centro=True, sombra="wine"); texto(im, 322, 60, "1 AÑO!", 16, "gold", centro=True, sombra="wine")
    return im


son(ini(30) + .2, "pop"); son(cuando(30, "tenía"), "viva", 1.1); son(cuando(30, "tenía") + .1, "pito", .8)
P += [(24, 0, s_invento), (25, 0, s_italia), (26, 0, s_aparece), (27, 0, s_monaco), (28, 0, s_maravilloso), (29, 0, s_museo), (30, 0, s_tarta)]


# ============ 5. EL TELEGRAMA ============
def s_todos(t):
    a, b = cuando(31, "cayeron") - .2, cuando(31, "No es") - .05; im = museo("dusk", "ink").copy(); d = lapiz(im); Q = ("director", "t2", "comprador", "march1", "march2", "t4", "experto")
    for k, q in enumerate(Q):
        x = 10 + k * 52; cae_ = q not in ("march1", "march2"); t0 = a + (k if k < 3 else k - 2) * .14; d.rectangle((x + 4, 194, x + 50, 200), fill=C["ink"]) if cae_ and t > t0 - .05 else None
        if not cae_: pega(im, figura(q, "senala" if t > b else "pie", 0, q == "march1"), x, 122)
        elif t < t0 + .7: u = max(0, t - t0); s = figura(q, "viva" if u else "pie"); c = capa(56, 78); pega(c, s, 0, 0); r = capa(); pega(r, s, x, 122 + 260 * u * u); r.paste((0, 0, 0, 0), (0, 198, W, H)); im.alpha_composite(r)
    sella(im, "NO ES VERDAD", t, b, 192, 66, "red", 6, 24); return tiembla(im, t, b + .1)


[son(cuando(31, "cayeron") - .2 + k * .14, "caida", .5) for k in range(5)]; son(cuando(31, "No es"), "sello", 1.6)


def linterna(im, x, y, tx, ty, r=40):
    """Cono de luz de una linterna: lo que cae fuera queda oscuro."""
    a = np.array(im); yy, xx = np.mgrid[:im.height, :im.width]; L = math.hypot(tx - x, ty - y); u = ((xx - x) * (tx - x) + (yy - y) * (ty - y)) / L; v = np.abs((xx - x) * (ty - y) - (yy - y) * (tx - x)) / L; m = ((u > 0) & (v < r * u / L) & (u < L)) | (np.hypot(xx - tx, yy - ty) < r); by = np.tile(BAYER, (im.height // 4 + 1, im.width // 4 + 1))[:im.height, :im.width]; a[(~m) & (by > .28)] = C["ink"]; return Image.fromarray(a)


def s_camara(t):
    b, c = cuando(32, "dos marchantes") - .1, cuando(32, "en la cámara") - .1; im = camara().copy(); en_caballete(im, emaus(), 212, 142, 156); q = sale(t - b, .4) if t > b else 0
    if t > b: pega(im, retrato("march1", 0, parpadeo(t), 1, "pena"), -128 + 122 * q, 80)
    im = linterna(im, 120 if t > b else 60, 150, 212 + 26 * math.sin(t * 1.4), 86 + 12 * math.sin(t * 2.1), 58)
    if t > b: cara(im, "march1", -126 + 118 * q, 82, t, None, "pena", 1); cara(im, "march2", 384 - 116 * q, 82, t, None, "pena", -1)
    entra(im, placa("PARÍS, 4 DE OCTUBRE DE 1937", "ink", "gold"), t, ini(32) + .1, 76, 10, 0, -40); return im


son(ini(32), "cerrojo", 1.3); son(ini(32) + .3, "foco", .6); son(cuando(32, "dos marchantes"), "zas")


def s_telegrama(t):
    a, b = ini(33), cuando(33, "Lo llamaban") - .1; c = cuando(33, "falsificación") - .1
    if t < b:
        im = mapa_atlantico().copy(); k = cl((t - a) / max(.4, b - a - .3)); x, y = 338 + (92 - 338) * k, 74 - 6 * k - 46 * math.sin(math.pi * k); ruta(im, [(338 + (92 - 338) * j / 20, 74 - 6 * j / 20 - 46 * math.sin(math.pi * j / 20)) for j in range(21)], k); pega(im, sobre("STOP", 42), x - 22, y - 10); texto(im, 336, 84, "PARÍS", 8, "wine", "cream", True); texto(im, 70, 78, "NUEVA YORK", 8, "wine", "cream", True); return im
    im = giro(t, "blue", "navy", 5); s = telegrama(); pega(im, s, 76, 30 - 160 * (1 - rebote(t - b, .5))); d = lapiz(im)
    if t < c: d.rectangle((84, 73, 300, 126), fill=C["sand"]); [d.rectangle((92 + j * 14, 90, 98 + j * 14, 96), fill=C["ink"]) for j in range(int((t * 8) % 14))]
    else: entra(im, placa("EN EL ORIGINAL: «ROTTEN FAKE»", "white", "wine"), t, c + .7, 72, 146, 0, 70)
    return tiembla(im, t, c, 3)


[son(ini(33) + k * .11, "bip", .35 if k % 3 else .7) for k in range(14)]; son(cuando(33, "Lo llamaban") + .15, "golpe"); son(cuando(33, "falsificación") - .1, "sello", 1.4); son(cuando(33, "falsificación") + .6, "pop")


@lru_cache(None)
def linoleo():
    """La cena de Emaús convertida en losetas."""
    c = Image.new("RGBA", (W, 130), C["sand"]); s = emaus(False).resize((48, 43), Image.NEAREST); [c.paste(s if (j + k) % 2 else s.transpose(Image.FLIP_LEFT_RIGHT), (j * 48, k * 43)) for j in range(8) for k in range(4)]; d = lapiz(c); [d.line((x, 0, x, 130), fill=C["choco"]) for x in range(0, W, 48)]; [d.line((0, y, W, y), fill=C["choco"]) for y in range(0, 130, 43)]; return c


def s_linoleo(t):
    b = cuando(34, "parecía") - .1; im = giro(t, "slate", "coal", 4); q = t - b
    if t < b: pega(im, marcodo(emaus(False)), 210, 28); cara(im, "march1", 30, 80, t, None, "pena", 1); return im
    k = cl(q / 1.3); s = linoleo().crop((0, 0, 288, 129)); r = capa(); n = int(24 * k); [r.paste(s.crop((i % 6 * 48, i // 6 * 43, i % 6 * 48 + 48, i // 6 * 43 + 43)), (90 + i % 6 * 48, 16 + i // 6 * 43)) for i in range(min(18, n))]; pega(im, marcodo(emaus(False)), 210, 28); im.alpha_composite(r); cara(im, "march1", -10, 80, t, None, "firme", 1); entra(im, placa("LINÓLEO PINTADO", "ink", "gold", t=16), t, cuando(34, "linóleo") - .1, 122, 150, 0, 60); return im


son(ini(34), "zas", .7); [son(cuando(34, "parecía") + k * .07, "tic", 1.2) for k in range(18)]; son(cuando(34, "linóleo"), "pop")


@lru_cache(None)
def cocina_():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); [d.line((x, 0, x, 110), fill=C["sky"]) for x in range(0, W, 14)]; [d.line((0, y, W, y), fill=C["sky"]) for y in range(0, 110, 14)]
    for x, w in ((0, 110), (274, 110)): d.rectangle((x, 60, x + w, 118), fill=C["cream"], outline=C["ink"]); d.rectangle((x, 56, x + w, 63), fill=C["tan"], outline=C["ink"]); [d.rectangle((q, 68, q + 44, 112), outline=C["sand"], width=2) for q in (x + 6, x + 58)]
    d.rectangle((28, 36, 62, 56), fill=C["red"], outline=C["ink"]); d.rectangle((300, 26, 346, 56), fill=C["slate"], outline=C["ink"]); [d.ellipse((q, 40, q + 9, 49), fill=C["ink"]) for q in (306, 320, 334)]; s = linoleo(); a = np.array(im); L = np.array(s)
    for y in range(118, H): k = 1.3 + 1.1 * (y - 118) / (H - 118); xs = ((np.arange(W) - 192) / k + 192).astype(int) % W; a[y] = L[int((y - 118) * .86) % 129][xs]
    return Image.fromarray(a)


def s_cocina(t):
    im = cocina_().copy(); x = 186 + 60 * math.sin(t * 3.4); d = lapiz(im); d.line((x, 184, x + 26 * math.cos(t * 3.4) + 10, 92), fill=C["ink"], width=6); d.line((x, 184, x + 26 * math.cos(t * 3.4) + 10, 92), fill=C["sand"], width=3); d.polygon([(x - 16, 196), (x - 9, 180), (x + 9, 180), (x + 16, 196)], fill=C["white"], outline=C["ink"]); [d.line((x + q, 183, x + q * 1.5, 196), fill=C["grey"]) for q in (-7, -2, 3, 8)]
    pega(im, busto("anfitrion", 0, parpadeo(t), 0, "pillo").crop((0, 0, 120, 104)), x + 26 * math.cos(t * 3.4) - 40, 26); d = lapiz(im); hx = x + 20 * math.cos(t * 3.4) + 8; d.rectangle((hx - 6, 118, hx + 10, 132), fill=C["skin"], outline=C["ink"]); [d.ellipse((bx - 3, 176 + k * 5 - 3, bx + 3, 176 + k * 5 + 3), outline=C["white"]) for k, bx in enumerate((x - 34, x + 30, x - 48, x + 44))]; return im


[son(ini(35) + k * .45, "ola", .5) for k in range(5)]


@lru_cache(None)
def portal():
    """La puerta de la casa de Bredius: hueco (222, 24)-(330, 176)."""
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); [d.line((x, 0, x, 178), fill=C["sand"]) for x in range(0, W, 26)]; d.rectangle((212, 14, 340, 178), fill=C["white"], outline=C["ink"]); d.rectangle((222, 24, 330, 178), fill=C["dusk"], outline=C["ink"]); d.rectangle((0, 178, W, H), fill=C["tan"]); d.line((0, 178, W, 178), fill=C["ink"]); [d.line((0, y, W, y), fill=C["brown"]) for y in (188, 200)]; [(d.rectangle((x, 156, x + 22, 178), fill=C["wine"], outline=C["ink"]), d.ellipse((x - 5, 124, x + 27, 160), fill=C["green"], outline=C["ink"])) for x in (184, 350)]; d.rectangle((60, 30, 150, 92), fill=C["blue"], outline=C["white"], width=4); d.line((105, 30, 105, 92), fill=C["white"], width=3); return im


def s_nofiaba(t):
    a, b, c = cuando(36, "El propio") - .1, cuando(36, "no se fiaba") - .05, cuando(36, "No quiso") - .05; im = portal().copy()
    if t < a: im = giro(t, "navy", "dusk", 6); presentador(im, 132, 82, t, 36, "pillo", 0); return im
    q = t - c; r = capa(); cara(r, "bredius", 216, 60, t, None, "firme" if t > b else "normal", -1); r.paste((0, 0, 0, 0), (0, 0, 222, H)); r.paste((0, 0, 0, 0), (331, 0, W, H)); r.paste((0, 0, 0, 0), (0, 178, W, H)); im.alpha_composite(r)
    if q > .9: k = sale(q - .9, .12); d = lapiz(im); d.rectangle((222, 24, 222 + 108 * k, 178), fill=C["pine"], outline=C["ink"], width=2); [d.rectangle((234, y, 318, y + 56), outline=C["ink"], width=2) for y in (36, 108)] if k >= 1 else None; d.ellipse((308, 98, 318, 108), fill=C["gold"], outline=C["ink"])
    s = emaus(); x = 74 - (24 * sale(q - .9, .3) if q > .9 else 0); pega(im, figura("boon", "pie", 0, False), x + 74 if q < 0 else x + 74, 108); pega(im, s.resize((84, 78), Image.NEAREST), x + 14, 100)
    dice(im, 118, 22, ["AQUÍ NO", "SE QUEDA"], 90) if q > 0 else dice(im, 150, 34, ["MMM..."], 44) if t > b else None; return tiembla(im, t, c + 1.0, 3)


son(cuando(36, "El propio"), "zas", .7); son(cuando(36, "no se fiaba"), "pop"); son(cuando(36, "No quiso"), "pop"); son(cuando(36, "No quiso") + .95, "golpe", 1.4)


def s_cajon(t):
    q = t - ini(37); im = tinte(estantes().crop((0, 0, W, H)), "ink", .4); k = 1 if q < 1.1 else 1 - sale(q - 1.1, .25); s = amplia(archivador(k, "1937"), 1); s = s.resize((int(s.width * 1.35), int(s.height * 1.35)), Image.NEAREST); x = 118; pega(im, s, x, 0 + 2)
    if q < 1.1: y = -60 + 170 * cl(q / .8) ** 2; g = gira(telegrama(("PODRIDA",), 134, 78, grande=8).resize((67, 40), Image.NEAREST), 20 * math.sin(q * 6)); pega(im, g, 192 - g.width // 2 - 1, y) if y < 84 else None
    if q > 1.3: e = cl((q - 1.3) / .8); [telaranas(im, xx, yy, 40 * e, sx, sy) for xx, yy, sx, sy in ((130, 74, 1, 1), (246, 74, -1, 1), (130, 206, 1, -1))]
    texto(im, 326, 60, "¿?", 32, "gold", centro=True, sombra="wine") if q > 1.5 else None; return im


son(ini(37) + .2, "papel"); son(ini(37) + 1.1, "cajon", 1.2)


def s_boon(t):
    b, c = cuando(38, "a lo mejor") - .1, cuando(38, "para") - .1; im = pared("dusk", "slate").copy(); cara(im, "boon", 26, 82, t, 38, "pillo", 1); d = lapiz(im); d.rounded_rectangle((116, 150, 130, 186), 6, fill=C["skin"], outline=C["ink"]); [d.line((117, y, 128, y), fill=C["skin2"]) for y in (158, 166, 174)]; entra(im, placa("EL INTERMEDIARIO", "ink", "gold"), t, ini(38) + .15, 12, 34, -150)
    if t > b: dice(im, 168, 34 if t < c else 14, ["LO CRITICAN..."] if t < c else ["LO CRITICAN PARA", "QUE BAJE EL PRECIO"], 14)
    if t > c: k = cl((t - c) / 1.0); y = 74 + 46 * k; s = etiqueta(miles(520000 * (1 - .8 * k))); an = 8 * math.sin(t * 5); g = gira(s, an); pega(im, g, 262 - g.width // 2, y); flecha(im, 352, 74, 352, 146, "red", 6)
    return im


@lru_cache(300)
def etiqueta(s, col="cream", t=16):
    w = ancho(s, t) + 34; c = capa(w + 2, t + 18); d = lapiz(c); d.polygon([(1, (t + 16) // 2), (14, 1), (w, 1), (w, t + 15), (14, t + 15)], fill=C[col]); d.ellipse((10, t // 2 + 5, 16, t // 2 + 11), fill=C["ink"]); texto(c, 24, 9, s, t, "wine", None); return contorno(c)


son(ini(38) + .15, "pop"); son(cuando(38, "a lo mejor"), "pop"); son(cuando(38, "para"), "caida", 1.1)
P += [(31, 0, s_todos), (32, 0, s_camara), (33, 0, s_telegrama), (34, 0, s_linoleo), (35, 0, s_cocina), (36, 0, s_nofiaba), (37, 0, s_cajon), (38, 0, s_boon)]


# ============ 6. CUESTA ABAJO ============
def s_facil(t):
    b, c = cuando(39, "Los siguientes") - .1, ini(40) - .1; im = museo("green", "pine").copy(); pega(im, emaus(), 24, 26); entra(im, placa("VERMEER", "ink", "gold"), t, ini(39) + .2, 56, 146, 0, 60)
    if t < b: pega(im, figura("comprador"), 176, 118); pega(im, figura("han", "senala", 0, True), 224, 118); return im
    s = marcodo(falso(1, 1, 84, 76)); entra(im, s, t, b, 266, 28, 150); entra(im, placa("EL SIGUIENTE", "white", "wine"), t, b + .1, 266, 124, 150)
    if t < c: s = marcodo(perla()); r = capa(); pega(r, s, 168, 34); im.alpha_composite(r); d = lapiz(im); q = cuando(39, "parecerse") - .1; (flecha(im, 262, 70, 246, 70, "gold", 5), cruz(im, 205, 74, 30, 10)) if t > q else None
    else: flecha(im, 258, 72, 162, 72, "gold", 6); visto(im, 210, 48, 16, 7) if t > c + .4 else None; entra(im, placa("SE PARECE A ESE", "ink", "gold"), t, c + .1, 146, 92, 0, 70)
    return im


son(ini(39) + .2, "pop"); son(cuando(39, "Los siguientes"), "zas"); son(cuando(39, "parecerse"), "tacha", 1.2); son(ini(40), "zas", .8); son(ini(40) + .35, "brillo")


def s_tobogan(t):
    a, b = ini(41), cuando(41, "Cada vez") - .1; im = cielo_dia().copy(); [pega(im, nube(k + 3, 100, "white"), (k * 140 + t * 6) % 480 - 90, 14 + k * 20) for k in range(3)]; suelo(im, 178, "green", "pine"); d = lapiz(im); C0 = [(x, 44 + 118 * (1 / (1 + math.exp(-(x - 190) / 46)))) for x in range(10, 385, 6)]
    [d.line((x, 60 + 118 * (1 / (1 + math.exp(-(x - 190) / 46))), x, 178), fill=C["slate"], width=4) for x in (24, 90, 160, 230)]; d.line(C0, fill=C["ink"], width=15); d.line(C0, fill=C["red"], width=11); d.line([(x, y - 4) for x, y in C0], fill=C["blush"], width=2); T = (b - a + 1.0) / 8; n = 0
    for k in range(8):
        u = (t - a - k * T * .82) / 1.5
        if u < 0: continue
        n = k + 1; x = 20 + 400 * u ** 1.25; y = 34 + 118 * (1 / (1 + math.exp(-(x - 190) / 46))); pend = 118 / 46 * math.exp(-(x - 190) / 46) / (1 + math.exp(-(x - 190) / 46)) ** 2; g = gira(marcodo(falso(k, min(3, k // 2), 50, 44), 4), -math.degrees(math.atan(pend))); pega(im, g, x - g.width // 2, y - g.height + 8) if x < 440 else None
    d = lapiz(im); d.rectangle((262, 12, 372, 56), fill=C["ink"], outline=C["gold"], width=2); texto(im, 318, 18, "VENDIDOS", 8, "white", centro=True); texto(im, 318, 34, f"{n}", 16, "gold", centro=True)
    if t > b: entra(im, placa("CADA VEZ PEORES", "white", "red", t=16), t, b, 70, 150, 0, 70)
    return im


[son(ini(41) + k * (cuando(41, "Cada vez") - ini(41) + .9) / 8 * .82, "caida", .4) for k in range(8)]; son(cuando(41, "Cada vez"), "zas")


@lru_cache(None)
def registradora(abierta=False):
    c = capa(96, 92); d = lapiz(c); d.rectangle((24, 1, 72, 20), fill=C["ink"], outline=C["gold"], width=2); d.polygon([(14, 24), (82, 24), (92, 62), (4, 62)], fill=C["wine"]); [d.ellipse((18 + j * 13 - k * 2, 28 + k * 11, 26 + j * 13 - k * 2, 36 + k * 11), fill=C["cream"], outline=C["ink"]) for k in range(3) for j in range(5)]; d.rectangle((2, 62, 93, 84), fill=C["brown"]); d.rectangle((44, 70, 52, 75), fill=C["gold"])
    if abierta: d.rectangle((0, 74, 95, 90), fill=C["tan"], outline=C["ink"]); [d.ellipse((6 + k * 14, 72, 18 + k * 14, 80), fill=C["gold"], outline=C["sand"]) for k in range(6)]
    return contorno(c)


def s_igual(t):
    b = cuando(42, "contestó") - .1; im = pared("pine", "green").copy(); on = t > b + .5; s = marcodo(falso(3, 3), 5); s = s.resize((int(s.width * 1.6), int(s.height * 1.6)), Image.NEAREST); pega(im, gira(s, 3), 12, 26); texto(im, 70, 140, "¿ESTE?", 8, "white", centro=True) if t > ini(42) + .7 else None
    cara(im, "han", 136, 82 - (4 if on and t < fin(42) else 0), t, None, "pillo", 0, ojos=True if on else None); z = registradora(on); pega(im, z, 276, 84); texto(im, 325, 94, "+++" if on else "---", 8, "mint", centro=True)
    if on: [pega(im, moneda(6, math.cos(t * 8 + j)), 290 + (j * 29) % 66, 76 - 50 * abs(math.sin((t - b) * 3 + j))) for j in range(4)]; entra(im, placa("SE VENDE IGUAL", "ink", "gold", t=16), t, b + .5, 140, 28, 0, -60)
    return im


son(ini(42) + .7, "pop"); son(cuando(42, "contestó") + .4, "campana", .8); son(cuando(42, "contestó") + .45, "moneda", 1.2); son(cuando(42, "contestó") + .6, "moneda", .9)


def s_estado(t):
    im = museo("navy", "ink").copy(); s = marcodo(falso(5, 2, 92, 82)); pega(im, s, 139, 16); d = lapiz(im); entra(im, placa("1943", "ink", "gold", t=16), t, ini(43) + .1, 16, 40, -90); entra(im, placa("COMPRA: EL ESTADO", "white", "red"), t, cuando(43, "el Estado") - .1, 122, 118, 0, 60); [pega(im, figura(q, "senala" if t > cuando(43, "compró") and k == 0 else "pie", 0, k > 1), x, 120) for k, (q, x) in enumerate((("comprador", 70), ("director", 24), ("experto", 270), ("t1", 312)))]; return im


son(ini(43) + .1, "zas", .7); son(cuando(43, "el Estado"), "pop")


COM = ("director", "experto", "comprador")


def s_nogusta(t):
    b = cuando(44, "A ninguno") - .1; im = pared("wine", "mag").copy(); m = int((t - ini(44)) * 1.6)
    for k, q in enumerate(COM): mir = (0, 0, 0) if t > b + 1.0 else (1, -1, -1) if m % 2 else (0, 1, 0); cara(im, q, 6 + k * 126, 82 if q != "comprador" else 80, t + k, 44 if t > b and k == 1 else None, "pena" if t > b else "normal", mir[k])
    if t > b: dice(im, 84, 24, ["A NINGUNO NOS", "GUSTABA MUCHO..."], 90)
    else: s = marcodo(falso(5, 2)); pega(im, s, 192 - s.width // 2, 6)
    return im


son(ini(44) + .3, "tic"); son(cuando(44, "A ninguno"), "pop")


def s_miedo(t):
    im = museo("wine", "choco").copy(); q = t - ini(45); k = math.sin(q * 7) * 7; s = marcodo(falso(5, 2, 92, 82)); x = 146 + k; pega(im, s, x, 52); d = lapiz(im)
    for y in (74, 112): d.line((x + 106, y, W, y + 4), fill=C["ink"], width=30); d.line((x + 110, y, W, y + 4), fill=C["slate"], width=26); d.rounded_rectangle((x + 94, y - 13, x + 124, y + 13), 6, fill=C["ink"], outline=C["grey"]); [d.line((x + 95, y + j, x + 106, y + j), fill=C["slate"]) for j in (-5, 1, 7)]
    for j, p in enumerate(("experto", "director")): pega(im, figura(p, "senala", 0, False, -8), x - 46 - j * 34, 86 + j * 6)
    [d.line((x - 12, 40 + j * 14, x - 22 - abs(k), 36 + j * 14), fill=C["white"]) for j in range(3)]; dice(im, 24, 34, ["¡QUE SE", "LO LLEVAN!"], 60) if q > .7 else None; return im


[son(ini(45) + k * .45, "cuerda", 1.1) for k in range(6)]; son(ini(45) + .7, "pop")


@lru_cache(None)
def cheque():
    c = capa(284, 118); d = lapiz(c); d.rectangle((1, 1, 282, 116), fill=C["mint"]); d.rectangle((5, 5, 278, 112), outline=C["green"], width=2); texto(c, 14, 14, "PÁGUESE A: UN VERMEER", 8, "pine", None); d.line((14, 28, 266, 28), fill=C["green"]); d.rectangle((14, 38, 268, 70), fill=C["cream"], outline=C["green"]); texto(c, 142, 47, "+1.000.000 FL", 16, "ink", None, True); texto(c, 14, 88, "EL ESTADO", 8, "pine", None); firma4(d, 178, 88, 1, "navy", .8); return contorno(c)


def s_cheque(t):
    a, b, c = ini(46), cuando(46, "no les") - .05, cuando(46, "no era") - .05; im = escritorio().copy(); llama(im, 28, 14, t); pega(im, gira(cheque(), 2), 48, 24 + 170 * (1 - sale(t - a, .35))); sella(im, "NO LES GUSTABA", t, b, 150, 66, "red", 7, 16); sella(im, "NO ERA DE VERMEER", t, c, 214, 128, "red", -5, 16); return tiembla(tiembla(im, t, b + .1), t, c + .1)


son(ini(46), "papel"); son(ini(46) + .7, "pluma"); son(cuando(46, "no les"), "sello", 1.4); son(cuando(46, "no era"), "sello", 1.6)
P += [(39, 0, s_facil), (41, 0, s_tobogan), (42, 0, s_igual), (43, 0, s_estado), (44, 0, s_nogusta), (45, 0, s_miedo), (46, 0, s_cheque)]


# ============ 7. EL CLIENTE ============
def s_cliente(t):
    a, b, c = cuando(47, "Hermann") - .1, cuando(47, "el número") - .1, cuando(47, "Coleccionaba") - .1
    if t < a:
        im = puerta().copy(); d = lapiz(im); q = t - ini(47); k = sale(q - .7, .5) if q > .7 else 0; d.rectangle((134, 22, 250, 150), fill=C["gold"]); s = silueta(mariscal(), "ink"); v = capa(); pega(v, s, 116, 34 + 40 * (1 - k)); v.paste((0, 0, 0, 0), (0, 0, 135, H)); v.paste((0, 0, 0, 0), (251, 0, W, H)); v.paste((0, 0, 0, 0), (0, 151, W, H)); im.alpha_composite(v) if k else None
        d.rectangle((134, 22, 134 + 116 * (1 - .85 * k), 150), fill=C["green"], outline=C["ink"], width=2); x = 192 + (5 * math.sin(q * 26) if q > .6 else 0); d.arc((186, 2, 198, 14), 180, 360, fill=C["ink"], width=2); d.polygon([(x - 8, 20), (x - 5, 8), (x + 5, 8), (x + 8, 20)], fill=C["gold"], outline=C["ink"]); return im
    im = galeria(1).copy(); im = tinte(im, "ink", .25); cara(im, "goring", 214, 76 + 140 * (1 - sale(t - a, .4)), t, None, "pillo" if t > c else "normal", -1 if t > c else 0)
    for s, t0, y, u, v in (("HERMANN GÖRING", a + .1, 40, "ink", "gold"), ("EL Nº 2 DE HITLER", b, 62, "white", "wine"), ("COLECCIONISTA DE ARTE", c, 80, "ink", "cream")): entra(im, placa(s, u, v), t, t0, 26, y, -230)
    return im


son(ini(47) + .6, "campana", .9); son(ini(47) + .8, "paso", 1.4); son(cuando(47, "Hermann"), "golpe", 1.1); son(cuando(47, "el número"), "pop"); son(cuando(47, "Coleccionaba"), "pop")


@lru_cache(None)
def carrito(n):
    c = capa(112, 88); d = lapiz(c); [pega(c, gira(marcodo(mini(k + 20, 26, 28), 4), (-8, 6, -4, 9, 3, -7, 5)[k]), 8 + (k % 3) * 28, 34 - (k // 3) * 20) for k in range(min(n, 7))]; d = lapiz(c); d.rectangle((4, 66, 104, 72), fill=C["brown"], outline=C["ink"]); d.line((104, 68, 110, 40), fill=C["ink"], width=3); [(d.ellipse((x - 7, 71, x + 7, 85), fill=C["ink"]), d.ellipse((x - 3, 75, x + 3, 81), fill=C["grey"])) for x in (20, 88)]; return c


def s_demas(t):
    k = cl((t - ini(48)) / max(.5, fin(48) + .3 - ini(48))); n = int(k * 12); im = galeria(1 - n / 12).copy(); x = 330 - 330 * k; pega(im, carrito(1 + int(k * 7)), x - 88, 116); pega(im, gordo("anda", int(t * 9) % 4, True), x + 10, 128); entra(im, placa("EL DE LOS DEMÁS", "white", "red", t=16), t, cuando(48, "el de") - .1, 72, 60, 0, -70); return im


[son(ini(48) + k * .2, "paso", 1.0) for k in range(9)]; [son(ini(48) + k * .3, "papel", .7) for k in range(6)]


def s_queria(t):
    b = cuando(49, "Y hubo") - .1; c = cuando(49, "Cristo") - .1; im = giro(t, "sky", "blue", 5)
    if t < b: cara(im, "goring", 12, 78, t, None, "pillo", 1); z = bocadillo(96, 98, 10, True, True); pega(z, marcodo(perla()), 11, 7); pega(im, z, 176, 14 + 2 * math.sin(t * 3)); return im
    k = sale(t - b, .4); cara(im, "goring", 12, 78, t, None, "susto" if t < c else "pillo", 1, ojos=False); pega(im, adultera(), 200, 14 - 130 * (1 - k)); [pega(im, corazon(1 + j % 2), 110 + (j * 31) % 60, 90 - ((t - b) * 40 + j * 24) % 90) for j in range(3)]; entra(im, placa("CRISTO Y LA ADÚLTERA", "ink", "gold"), t, c, 176, 136, 0, 60); return im


son(ini(49), "burbujas", .7); son(cuando(49, "Y hubo"), "zas"); son(cuando(49, "Y hubo") + .2, "brillo"); son(cuando(49, "Cristo"), "pop")


def s_precio(t):
    a = ini(50); im = giro(t, "gold", "sand", 8); pega(im, adultera(), 133, 6); k = cl((t - a - .3) / max(.6, fin(50) - a - .9)); s = etiqueta(miles(1650000 * k)); s = s.resize((s.width * 3 // 2, s.height * 3 // 2), Image.NEAREST); pega(im, s, 192 - s.width // 2, 120); texto(im, 192, 172, "FLORINES", 8, "white", centro=True); return tiembla(im, t, fin(50) - .5, 3)


[son(ini(50) + .3 + k * .13, "bip", .5) for k in range(int((fin(50) - ini(50) - .8) / .13))]; son(fin(50) - .5, "moneda", 1.3)


def s_pago(t):
    a = ini(51); b = cuando(51, "con cuadros") - .1; im = museo("wine", "choco").copy(); n = min(5, max(0, int((t - b) / .16))) if t > b else 0; k = -.75 + 1.05 * (n / 5) * sale(t - b, .5) if t > b else -.75; balanza(im, 192, 36, k, (adultera().resize((62, 56), Image.NEAREST),), tuple(marcodo(mini(j + 33, 36, 16), 3) for j in range(n)), 1.0); cara(im, "goring", 262, 84, t, None, "pillo", -1); entra(im, placa("PAGO EN CUADROS", "ink", "gold"), t, b, 12, 150, -150); return im


[son(cuando(51, "con cuadros") - .1 + k * .16, "golpe", .7) for k in range(1, 6)]


def s_150(t):
    a = ini(52); im = cielo_dia().copy(); pega(im, casas_canal(31, 460, 116, "dia", alt=(60, 84)), -30, 34); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["slate"]); d.line((0, 150, W, 150), fill=C["ice"], width=2); [d.rectangle((x - (t * 90) % 60, 186, x + 26 - (t * 90) % 60, 189), fill=C["cream"]) for x in range(0, W + 80, 60)]; k = cl((t - a) / 1.7)
    for j in range(5): x = W + 20 + j * 166 - (t - a) * 190; pega(im, camion(int(t * 14) % 8, carga=j + 1), x, 106 + (1 if int(t * 12 + j) % 3 == 0 else 0)) if -160 < x < W else None
    d = lapiz(im); d.rectangle((130, 12, 254, 60), fill=C["ink"], outline=C["gold"], width=2); texto(im, 193, 19, "CUADROS", 8, "white", centro=True); texto(im, 193, 35, str(int(150 * k)), 16, "gold", centro=True); return im


[son(ini(52) + k * .5, "engranaje", .7) for k in range(5)]


def s_billetes(t):
    a, b, c = ini(53), cuando(53, "a través") - .1, cuando(53, "Quince") - .1; im = pared("pine", "green").copy(); k = cl((t - c) / 1.3) if t > c else 0; cara(im, "han", 24, 78, t, None, "pillo", 1 if t < c else 0, guino=t > fin(53) - .2); n = 3 + int(24 * k)
    F = [(x, y) for y in range(5) for x in range(8 - y)]
    for j in range(min(n, len(F))): x, y = F[j]; pega(im, fajo_fl(2), 6 + x * 47 + y * 23, 184 - y * 19 - (6 if j == n - 1 and k < 1 else 0)) if k else None
    if k == 0: [pega(im, florines(), 118 + j * 14, 120 - j * 5 + 3 * math.sin(t * 6 + j)) for j in range(4)]
    if t > b and t < c + .1 or t > c: pega(im, marco(retrato("miedl", 0, parpadeo(t), -1, "normal").resize((90, 105), Image.NEAREST), 92, 86, "slate"), 262, 6 - 110 * (1 - sale(t - b, .35))) if t > b else None
    if b < t < c: entra(im, placa("UN BANQUERO ALEMÁN", "white", "wine"), t, b + .1, 104, 22, 0, -40); entra(im, placa("ALOIS MIEDL", "ink", "gold"), t, cuando(53, "Alois") - .1, 154, 44, 0, -60)
    if t > c: d = lapiz(im); d.rectangle((112, 20, 252, 66), fill=C["ink"], outline=C["gold"], width=2); texto(im, 183, 28, miles(15000 * k), 16, "gold", centro=True); texto(im, 183, 50, "BILLETES DE 100", 8, "white", centro=True)
    return im


son(ini(53), "moneda"); son(cuando(53, "a través"), "zas", .8); son(cuando(53, "Alois"), "pop"); [son(cuando(53, "Quince") + k * .1, "papel", .7) for k in range(13)]


def s_guardate(t):
    im = corcho().copy(); a = ini(54); q = sale(t - a, .2); f = capa(96, 112); d = lapiz(f); d.rectangle((1, 1, 94, 110), fill=C["white"], outline=C["ink"]); d.rectangle((6, 6, 89, 88), fill=C["slate"]); s = retrato("miedl", 0, False, 0, "normal").resize((84, 98), Image.NEAREST); r = capa(84, 83); pega(r, s, 0, 0); pega(f, r, 6, 6); texto(f, 48, 96, "MIEDL", 8, "ink", None, True); g = gira(f, -5, 1 + .3 * (1 - q)); pega(im, g, 60, 22); pega(im, pin(), 104, 10) if t > a + .2 else None; presentador(im, 226, 82, t, 54, "pillo", -1, guino=t > fin(54) + .1); entra(im, placa("VOLVERÁ", "white", "red", t=16), t, cuando(54, "que vuelve") - .05, 52, 148, -200); return im


son(ini(54) + .15, "golpe", 1.0); son(cuando(54, "que vuelve"), "zas"); son(fin(54) + .1, "brillo")
P += [(47, 0, s_cliente), (48, 0, s_demas), (49, 0, s_queria), (50, 0, s_precio), (51, 0, s_pago), (52, 0, s_150), (53, 0, s_billetes), (54, 0, s_guardate)]


# ============ 8. EL TUBO DE ESTUFA ============
def s_mayo(t):
    b = cuando(55, "y un capitán") - .1; im = castillo().copy(); q = t - ini(55); x = -110 + 230 * sale(q - .2, 2.0) if q > .2 else -110; pega(im, jeep(int(t * 14) % 8 if q < 2 else 0), x, 142 + (1 if int(t * 12) % 2 and q < 1.8 else 0)); entra(im, placa("MAYO DE 1945", "ink", "gold", t=16), t, ini(55) + .9, 14, 40, -220)
    if t > b: im = tinte(im, "ink", .25); cara(im, "capitan", 24, 78 + 140 * (1 - sale(t - b, .35)), t, None, "firme", 1); k = t - cuando(55, "la colección"); d = lapiz(im); dice(im, 140, 74, ["¿DÓNDE ESTÁN", "LOS CUADROS?"], 12) if k > -.1 else None
    return im


[son(ini(55) + .2 + k * .4, "engranaje", .6) for k in range(4)]; son(ini(55) + .9, "zas", .7); son(cuando(55, "y un capitán"), "zas"); son(cuando(55, "la colección"), "pop")


def s_enfermera(t):
    b, c = cuando(56, "Enrollado") - .1, cuando(56, "en un tubo") + .35; im = salon(False).copy()
    if t < b: cara(im, "enfermera", 132, 78, t, None, "normal", 0 if int(t * 1.6) % 3 else 1); pega(im, tubo(1), 246, 92); entra(im, placa("¿QUIÉN, YO?", "ink", "cream"), t, cuando(56, "enfermera") + .3, 148, 40, 0, -50); return im
    k = sale(t - c, .7) if t > c else 0; im = giro(t, "sand", "tan", 5); w = int(104 * k); v = adultera(False)
    if w > 3: r = v.crop((0, 0, w, 94)).resize((int(w * 1.5), 141), Image.NEAREST); d = lapiz(im); d.rectangle((166 - 3, 25, 166 + r.width + 3, 172), fill=C["cream"], outline=C["ink"]); im.paste(r, (166, 28))
    s = tubo(2).crop((0, 0, 72, 212)).resize((60, 176), Image.NEAREST); pega(im, s, 122, 4); entra(im, placa("TUBO DE ESTUFA", "ink", "gold"), t, cuando(56, "en un tubo") - .1, 6, 60, -140); return im


son(cuando(56, "enfermera") + .3, "pop"); son(cuando(56, "Enrollado"), "zas"); son(cuando(56, "en un tubo") + .35, "telon", 1.1)


def s_dinero(t):
    b = cuando(57, "no tendría") - .1; im = salon(False).copy(); cara(im, "enfermera", 6, 80, t, None, "normal" if t < b else "pillo", 1); z = bocadillo(222, 120, 12, True, True); im2 = im; pega(im, z, 138, 10); r = capa(210, 104); q = mariscal(q5(abs(math.sin(t * 7)) * .8), parpadeo(t), -1, "pillo").resize((112, 104), Image.NEAREST); pega(r, q, 100, 4); pega(im, r, 144, 18); pega(im, tubo(1).resize((26, 80), Image.NEAREST), 226, 40)
    if t > b: [pega(im, fajo_fl(1), 148, 104 - j * 17) for j in range(min(5, int((t - b) / .3)))]
    if t > cuando(57, "preocuparse"): entra(im, placa("VALOR REAL: 0", "white", "red"), t, cuando(57, "por el dinero") - .1, 152, 146, 0, 50)
    return im


son(ini(57), "burbujas"); [son(cuando(57, "no tendría") + .3 * k, "moneda", .5) for k in range(1, 5)]; son(cuando(57, "por el dinero"), "sello", 1.0)


def nieve(im, t, n=60, col="ice"):
    d = lapiz(im); [d.rectangle((x, y, x + (k % 3 == 0), y + (k % 3 == 0)), fill=C[col]) for k, x, y in ((k, (k * 71 + 9 * math.sin(t + k)) % W, (k * 47 + t * (14 + k % 4 * 6)) % (H - 40)) for k in range(n))]


def s_papeles(t):
    b = cuando(58, "Holanda") - .1
    if t < b:
        im = mapa_europa(("amsterdam", "alpes")).copy(); k = cl((t - ini(58)) / max(.5, cuando(58, "Ámsterdam") - ini(58) + .2)); A, B = EUROPA["alpes"], EUROPA["amsterdam"]; x, y = ruta(im, [A, (240, 74), (222, 60), B], k); texto(im, 252, 114, "GÖRING", 8, "wine", "cream", True); texto(im, 158, 34, "ÁMSTERDAM", 8, "wine", "cream", True)
        g = gira(factura4(), 10 * math.sin(t * 9)); pega(im, g, x - g.width // 2, y - g.height // 2 - 14); pega(im, pin(), B[0] - 8, B[1] - 23) if k >= 1 else None; return im
    im = canal(t, "oscuro", 8, 20, prende=99, barco_=False); nieve(im, t); entra(im, placa("INVIERNO DE 1944-45", "ice", "ink"), t, b + .3, 116, 12, 0, -40); return im


@lru_cache(None)
def factura4(): c = capa(44, 54); d = lapiz(c); d.rectangle((1, 1, 42, 52), fill=C["cream"]); texto(c, 22, 6, "VENTA", 8, "wine", None, True); [d.line((6, y, 36 - y % 7, y), fill=C["grey"]) for y in range(20, 40, 4)]; firma4(d, 7, 44, 1, "navy", .3, 1); return contorno(c)


[son(ini(58) + k * .22, "tic", 1.0) for k in range(9)]


def s_mansion(t):
    b = cuando(59, "y tenía") - .1; im = canal(t, "oscuro", 8, 20, prende=4, barco_=False); nieve(im, t); im = luz(im, 178, 70, 60 + 3 * math.sin(t * 2), "ink", 170); entra(im, placa("SU CASA", "ink", "gold"), t, ini(59) + .3, 146, 150, 0, 50) if t < b else None
    if t > b: k = cl((t - b) / 1.1); d = lapiz(im); d.rectangle((238, 26, 380, 74), fill=C["ink"], outline=C["gold"], width=2); texto(im, 311, 33, "Y OTRAS", 8, "white", centro=True); texto(im, 311, 50, f"{int(50 * k)} CASAS", 16, "gold", centro=True)
    return im


son(ini(59) + .3, "apaga"); [son(cuando(59, "y tenía") + k * .1, "tic", .9) for k in range(11)]


def s_piller(t):
    b = cuando(60, "un teniente") - .1; c = cuando(60, "Joop") - .1; im = portal().copy(); d = lapiz(im); d.rectangle((222, 24, 330, 178), fill=C["pine"], outline=C["ink"], width=2); [d.rectangle((234, y, 318, y + 56), outline=C["ink"], width=2) for y in (36, 108)]; d.ellipse((230, 98, 240, 108), fill=C["gold"], outline=C["ink"]); im = tinte(im, "ink", .2); q = t - ini(60)
    toc = q % .9 < .15 and q < 1.9; cara(im, "piller", 64, 78, t, None, "firme", 1); d = lapiz(im); d.line((168, 176, 206 + 8 * toc, 112), fill=C["ink"], width=19); d.line((168, 176, 206 + 8 * toc, 112), fill=C["tan"], width=15); d.rounded_rectangle((198 + 8 * toc, 92, 218 + 8 * toc, 114), 6, fill=C["skin"], outline=C["ink"]); [d.line((224, 84 + j * 14, 234, 78 + j * 20), fill=C["white"], width=2) for j in range(3)] if toc else None
    entra(im, placa("29 DE MAYO DE 1945", "ink", "gold"), t, ini(60) + .1, 16, 14, -170); entra(im, placa("TENIENTE JOOP PILLER", "white", "wine"), t, b, 16, 34, -190); entra(im, placa("DE LA RESISTENCIA", "ink", "cream"), t, cuando(60, "la Resistencia") - .1, 16, 52, -190); return im


[son(ini(60) + k * .9 + j * .14, "maza", .8) for k in range(2) for j in range(2)]; son(cuando(60, "un teniente"), "pop"); son(cuando(60, "la Resistencia"), "pop")


@lru_cache(None)
def acusacion():
    c = capa(210, 164); d = lapiz(c); d.rectangle((1, 1, 208, 162), fill=C["cream"], outline=C["sand"]); texto(c, 105, 12, "ACUSACIÓN", 16, "wine", None, True); d.line((14, 32, 196, 32), fill=C["tan"]); texto(c, 105, 44, "COLABORAR CON", 8, "ink", None, True); texto(c, 105, 58, "EL ENEMIGO", 16, "ink", None, True); d.line((14, 82, 196, 82), fill=C["tan"]); texto(c, 105, 92, "VENDER UN TESORO", 8, "ink", None, True); texto(c, 105, 106, "DEL PAÍS", 8, "ink", None, True); [d.line((20, y, 118 + y % 9 * 5, y), fill=C["grey"]) for y in range(126, 152, 6)]; d.ellipse((160, 120, 196, 156), fill=C["red"]); d.ellipse((166, 126, 190, 150), outline=C["wine"], width=2); return contorno(c)


def s_acusacion(t):
    b = cuando(61, "Podía") - .1; im = escritorio().copy(); llama(im, 28, 14, t); pega(im, gira(acusacion(), -3), 82 - 60 * (sale(t - b, .4) if t > b else 0), 4 + 190 * (1 - sale(t - ini(61), .35)))
    if t > b: k = cl((t - b) / 1.6); d = lapiz(im); d.rectangle((252, 50, 372, 132), fill=C["ink"], outline=C["red"], width=2); texto(im, 312, 58, "PENA", 8, "white", centro=True); [texto(im, 312, 78 + j * 25, s, 16, "red", centro=True) for j, s in enumerate(("AÑOS", "Y AÑOS")) if k > .1 + j * .3]
    return im


son(ini(61), "papel", 1.2); son(ini(61) + .4, "golpe"); son(cuando(61, "Podía"), "cerrojo", 1.3)


@lru_cache(None)
def celda4():
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); r = random.Random(5); [[d.rectangle((x + (f % 2) * 20, y, x + 38 + (f % 2) * 20, y + 16), fill=C[r.choice(("slate", "slate", "coal"))], outline=C["ink"]) for x in range(-40, W, 40)] for f, y in enumerate(range(0, 176, 18))]
    d.rectangle((158, 20, 226, 66), fill=C["ink"]); im.paste(cielo("noche").crop((60, 10, 120, 48)), (162, 24)); d = lapiz(im); [d.rectangle((x, 20, x + 3, 66), fill=C["grey"]) for x in (174, 191, 208)]; d.rectangle((0, 176, W, H), fill=C["ink"]); d.line((0, 176, W, 176), fill=C["grey"]); return im


def s_vida(t): q = t - ini(62); im = celda4().copy(); pega(im, silla4("coal"), 178, 122); pega(im, figura("han", "sentado"), 168, 110); return luz(im, 192, 128, 90 - 40 * sale(q, 2.4), "ink", 60)


son(ini(62), "apaga", 1.2)


def s_confiesa(t):
    b, c, e = cuando(63, "Y lo que") - .1, cuando(63, "«Ese") - .08, fin(63); im = celda4().copy(); im = tinte(im, "ink", .4)
    if t < c:
        k = cl((t - ini(63)) / max(.4, b - ini(63))); n = int(14 * k); s = calendario("MAYO" if n < 3 else "JUNIO", str(29 + n if n < 3 else n - 2)); pega(im, amplia(s, 1), 298, 14); d = lapiz(im); d.rectangle((0, 164, W, H), fill=C["brown"]); d.line((0, 164, W, 164), fill=C["tan"], width=2); v = capa(); cara(v, "han", 196, 58, t, None, "pena" if t < b else "firme", -1 if int(t * 1.4) % 2 else 0); v.paste((0, 0, 0, 0), (0, 164, W, H)); im.alpha_composite(v); im = luz(im, 250, 110, 74, "ink", 90); cara(im, "piller", 10, 80, t, None, "firme", 1); flexo(im, 170, 166); return im
    im = giro(t, "gold", "orange", 6); cara(im, "han", 24, 80, t, 63 if t < e else None, "pillo", 0, guino=t > e + .5); cara(im, "piller", 246, 80, t, None, "susto", -1, ojos=False); [texto(im, 192, 12 + k * 26, s, 24 if k else 16, "white", centro=True, sombra="wine") for k, s in enumerate(("ESE CUADRO", "LO PINTÉ YO")) if t > c + k * .55]; return tiembla(im, t, c + .55)


[son(ini(63) + k * .13, "tic", 1.1) for k in range(14)]; son(cuando(63, "«Ese") - .05, "zas"); son(cuando(63, "«Ese") + .5, "golpe", 1.5); son(fin(63) + .5, "brillo")
P += [(55, 0, s_mayo), (56, 0, s_enfermera), (57, 0, s_dinero), (58, 0, s_papeles), (59, 0, s_mansion), (60, 0, s_piller), (61, 0, s_acusacion), (62, 0, s_vida), (63, 0, s_confiesa)]


# ============ 9. LA PRUEBA ============
def foto_han(gesto="normal"):
    f = capa(100, 104); d = lapiz(f); d.rectangle((1, 1, 98, 102), fill=C["white"], outline=C["ink"]); d.rectangle((6, 6, 93, 86), fill=C["sky"]); r = capa(88, 81); pega(r, retrato("han", 0, False, 0, gesto).resize((88, 103), Image.NEAREST), 0, 0); pega(f, r, 6, 6); return f


def s_nocreen(t):
    b = cuando(64, "El director") - .1; c = cuando(64, "un fantasioso") - .1; im = museo("navy", "ink").copy()
    if t < b: [cara(im, q, 4 + k * 126, 82, t + k, None, "normal", (1, 0, -1)[k], ojos=None) for k, q in enumerate(("piller", "director", "experto"))]; texto(im, 192, 30, "NO TE CREO", 24, "white", centro=True, sombra="wine") if t > ini(64) + .25 else None; return im
    y = 80 + 3 * abs(math.sin(t * 11)); cara(im, "director", 20, y, t, None, "pillo", 1, ojos=int(t * 3) % 2 == 0); texto(im, 86, 50 - 3 * math.sin(t * 11), "JA JA JA", 16, "gold", centro=True, sombra="wine"); pega(im, gira(foto_han(), 4), 226, 26); sella(im, "FANTASIOSO", t, c, 280, 104, "red", 8, 16); return tiembla(im, t, c + .1, 3)


son(ini(64) + .25, "zas"); [son(cuando(64, "El director") + k * .28, "pop", .8) for k in range(5)]; son(cuando(64, "un fantasioso"), "sello", 1.4)


@lru_cache(None)
def medalla4():
    c = capa(56, 74); d = lapiz(c); d.polygon([(14, 34), (24, 34), (22, 70), (14, 62), (6, 70)], fill=C["red"]); d.polygon([(32, 34), (42, 34), (50, 70), (42, 62), (34, 70)], fill=C["wine"]); d.ellipse((6, 1, 50, 45), fill=C["gold"]); d.ellipse((11, 6, 45, 40), outline=C["sand"], width=2); d.polygon([(28, 10), (31, 19), (40, 19), (33, 25), (36, 34), (28, 28), (20, 34), (23, 25), (16, 19), (25, 19)], fill=C["cream"]); return contorno(c)


def s_restaurador(t):
    b, c = cuando(65, "si aquello") - .1, cuando(65, "el falsificador") - .1; im = estudio().copy(); cara(im, "restaurador", 10, 78, t, None, "normal" if t < c else "pillo", 1); en_caballete(im, adultera(), 200, 140, 154) if t < c else None; x, y = 170 + 34 * math.sin(t * 1.8), 60 + 18 * math.sin(t * 2.6)
    if t < c: pega(im, amplia(lupa(14), 2), x, y); entra(im, placa("¿FALSO?", "white", "red", t=16), t, b, 256, 24, 130); return im
    k = sale(t - c, .35); pega(im, gira(foto_han("pillo"), -4), 214, 32); s = amplia(medalla4(), 1); pega(im, s, 290, 84 - 120 * (1 - k)); entra(im, placa("UN GENIO", "ink", "gold", t=16), t, cuando(65, "un genio") - .1, 200, 150, 0, 60); return im


son(cuando(65, "si aquello"), "zas", .8); son(cuando(65, "el falsificador") + .2, "moneda"); son(cuando(65, "un genio"), "viva", .8)


@lru_cache(None)
def blanco(w=116, h=94): c = Image.new("RGBA", (w, h), C["cream"]); d = lapiz(c); r = random.Random(1); [d.point((r.randrange(w), r.randrange(h)), fill=C["sand"]) for _ in range(160)]; return marcodo(c, 4, "tan", "sand")


def s_otro(t):
    b = cuando(66, "Que pintara") - .1; im = estudio(True).copy(); q = t - b
    if t < b: im = tinte(im, "ink", .35); [cara(im, x_, 4 + k * 126, 82, t + k, None, "pena" if k == 1 else "normal", (1, 0, -1)[k]) for k, x_ in enumerate(("director", "piller", "restaurador"))]; dice(im, 158, 34, ["MMM..."], 26, pensar=True) if t > ini(66) + .6 else None; return im
    y = 140 - 170 * (1 - rebote(q, .5)); en_caballete(im, blanco(), 236, 140, 156) if q > .45 else pega(im, blanco(), 236 - 62, y - 100); im = luz(im, 236, 88, 82, "ink", 40); cara(im, "han", 20, 82, t, None, "susto" if q < .9 else "pillo", 1); texto(im, 92, 40, "¿OTRO?", 24, "gold", centro=True, sombra="wine") if q > .5 else None; return im


son(ini(66) + .6, "burbujas", .6); son(cuando(66, "Que pintara"), "foco", 1.1); son(cuando(66, "Que pintara") + .35, "golpe", 1.2)


def calle_galeria(t, tapado=True, caida=0.0):
    """La galería junto al canal. El rótulo provisional tapa el nombre; caida 0-1 lo descuelga."""
    im = canal(t, "gris" if not tapado or caida else "dia", 14, 60, barco_=tapado); s = fachada("GOUDSTIKKER", 132, 128, "wine", "tan"); pega(im, s, 126, 16)
    if caida < 1: c = placa("GALERÍA DE ARTE", "ink", "sand", "brown"); g = gira(c, -78 * caida) if caida else c; pega(im, g, 126 + 5, 16 + 47 + 60 * caida ** 2) if caida < .95 else None
    return im


def s_galeria(t):
    b = cuando(67, "y lo instalaron") - .1; c = cuando(67, "junto a") - .1
    if t < b:
        im = giro(t, "mint", "green", 5); pega(im, blanco(), 26, 24 + 160 * (1 - sale(t - ini(67), .3)))
        for k, col in enumerate(("red", "gold", "blue", "white", "ink", "green")):
            if t > cuando(67, "y pinturas") - .1 + k * .1: pega(im, bote(col), 176 + (k % 3) * 62, 26 + (k // 3) * 66)
        return im
    im = calle_galeria(t); q = t - b; pega(im, anda("han", t) if q < 1.3 else figura("han"), -20 + 146 * cl(q / 1.3), 78); pega(im, anda("poli45", t) if q < 1.3 else figura("poli45"), -56 + 146 * cl(q / 1.3), 78); return im


@lru_cache(None)
def bote(col): c = capa(54, 58); d = lapiz(c); d.arc((8, 2, 44, 30), 180, 360, fill=C["grey"], width=2); d.rectangle((6, 16, 46, 52), fill=C["grey"]); d.rectangle((38, 16, 46, 52), fill=C["slate"]); d.ellipse((6, 10, 46, 22), fill=C[col], outline=C["slate"]); d.rectangle((6, 28, 46, 44), fill=C[col]); d.rectangle((38, 28, 46, 44), fill=C["slate"]); d.line([(14, 20), (14, 30)], fill=C[col], width=4); return contorno(c)


son(ini(67) + .1, "zas"); [son(cuando(67, "y pinturas") + k * .1, "pop", .7) for k in range(6)]; [son(cuando(67, "y lo instalaron") + k * .22, "paso") for k in range(6)]


def s_seis(t):
    a, b, c = ini(68), cuando(68, "Meses") - .1, cuando(68, "cómo") - .1; u = cl((t - b) / max(.5, fin(68) - b)); k = .2 + .15 * cl((t - a) / max(.1, b - a)) if t < b else .35 + .6 * u; im = taller(t, k, True, True, int(16 * u) if t > b else 0, galeria(.35)); entra(im, placa("6 TESTIGOS", "ink", "gold"), t, cuando(68, "seis") - .1, 268, 84, 110) if t < b else None
    if t > b: m = ("AGOSTO", "SEPT.", "OCTUBRE", "NOV.")[min(3, int(u * 4))]; pega(im, calendario(m, str(1 + int(u * 116) % 30)), 292, 14); [telaranas(im, x, y, 44 * u, sx, 1) for x, y, sx in ((0, 0, 1), (W - 1, 0, -1), (270, 96, 1))]; pega(im, caracol(), 8 + 60 * u, 176)
    if t > c: entra(im, placa("PINTURA FRESCA", "white", "red"), t, c, 80, 150, 0, 60)
    return im


son(cuando(68, "seis"), "pop"); [son(cuando(68, "Meses") + k * .3, "tic", 1.2) for k in range(12)]; son(cuando(68, "cómo"), "pop")


@lru_cache(None)
def nota10(): c = capa(30, 46); d = lapiz(c); d.rectangle((12, 24, 16, 45), fill=C["tan"]); d.rectangle((1, 1, 28, 25), fill=C["white"], outline=C["ink"]); texto(c, 15, 9, "10", 8, "red", None, True); return contorno(c)


def s_salio(t):
    b, c = cuando(69, "Nunca") - .1, cuando(69, "que era culpable") - .1; im = galeria(.35).copy(); q = t - ini(69)
    if t < b:
        en_caballete(im, doctores(), 192, 140, 156); [destello(im, x, y, t + x) for x, y in ((126, 40), (262, 60), (250, 134))]
        for k, w in enumerate(TES): x = (10, 40, 70, 268, 298, 328)[k]; pega(im, figura(w, "pie", 0, k > 2), x, 118); pega(im, nota10(), x + (28 if k < 3 else -2), 92 + 50 * (1 - sale(q - .25 - k * .08, .15))) if q > .25 + k * .08 else None
        return im
    im = giro(t, "gold", "orange", 7); cara(im, "han", 132, 80 - 4 * abs(math.sin(t * 7)), t, None, "pillo", 0, ojos=int(t * 2) % 3 == 0); r = random.Random(5); d = lapiz(im); [d.rectangle((x, (y + t * v) % 200, x + 2, (y + t * v) % 200 + 3), fill=C[k]) for x, y, v, k in ((r.randrange(W), r.randrange(200), r.randint(30, 70), r.choice(("red", "white", "mint", "sky"))) for _ in range(50))]
    pega(im, doctores().resize((98, 81), Image.NEAREST), 12, 50); pega(im, medalla4(), 290, 60) if t > c + .3 else None; sella(im, "¡CULPABLE!", t, c + .15, 192, 40, "red", 5, 32); return tiembla(im, t, c + .25)


[son(ini(69) + .25 + k * .08, "pop", .8) for k in range(6)]; son(ini(69) + .3, "viva", 1.2); son(cuando(69, "que era culpable") + .05, "sello", 1.6); son(cuando(69, "que era culpable") + .3, "viva", 1.1)
P += [(64, 0, s_nocreen), (65, 0, s_restaurador), (66, 0, s_otro), (67, 0, s_galeria), (68, 0, s_seis), (69, 0, s_salio)]


# ============ 10. EL MEJOR SITIO ============
@lru_cache(None)
def sala_juicio():
    """El tribunal convertido en exposición."""
    im = tribunal().copy(); S = ((0, 8, 14), (1, 80, 26), (7, 152, 10), (3, 224, 26), (5, 304, 14)); [pega(im, marcodo(falso(k, 1)), x, y) for k, x, y in S]; d = lapiz(im); d.rectangle((0, 132, W, 137), fill=C["tan"]); return im


def s_juicio(t):
    a, b = ini(70), cuando(70, "Colgaron") - .1; im = tribunal().copy() if t < b else sala_juicio().copy()
    if t < b: cara(im, "juez", 134, 26, t, None, "firme", 0); estrado(im, 192, 220, 138); m = maza(-30 + 40 * abs(math.sin((t - a) * 6)) if t < a + 1 else 10); pega(im, m, 262, 76); entra(im, placa("OCTUBRE DE 1947", "ink", "gold", t=16), t, a + .3, 70, 154, 0, 60); return im
    cordon(im, (20, 134, 250, 364), 168); [pega(im, figura(q, "senala" if (int(t * .8) + k) % 5 == 0 else "pie", 0, k % 2 == 1), 6 + k * 48 + 6 * math.sin(t * .7 + k), 128 + (k % 3) * 5) for k, q in enumerate(("t2", "director", "comprador", "t5", "march1", "periodista", "t3"))]; entra(im, placa("¿JUICIO O EXPOSICIÓN?", "ink", "gold"), t, cuando(70, "en las paredes"), 106, 96, 0, -110); return im


[son(ini(70) + .1 + k * .5, "maza", 1.1) for k in range(2)]; son(cuando(70, "Colgaron"), "zas"); [son(cuando(70, "Colgaron") + .15 + k * .13, "golpe", .5) for k in range(5)]; son(cuando(70, "en las paredes"), "pop")


@lru_cache(None)
def reservado(): c = capa(82, 22); d = lapiz(c); d.rectangle((1, 1, 80, 20), fill=C["cream"]); d.rectangle((3, 3, 78, 18), outline=C["wine"]); texto(c, 41, 8, "RESERVADO", 8, "wine", None, True); return contorno(c)


def s_mejor(t):
    b = cuando(71, "Te he") - .1; im = sala_juicio().copy() if t < b else tinte(sala_juicio(), "ink", .3)
    if t < b:
        pega(im, amplia(silla4("red"), 2), 226, 100); pega(im, reservado(), 206, 116); x = 40 + 110 * cl((t - ini(71)) / 2.2); pega(im, anda("piller", t) if x < 150 else figura("piller"), x, 124); pega(im, figura("han", "senala", 0, True), 296, 124); return im
    cara(im, "han", 8, 80, t, 71, "pillo", 1); cara(im, "piller", 246, 80, t, None, "normal", -1, guino=False); d = lapiz(im); dice(im, 96, 22, ["TE HE GUARDADO", "EL MEJOR SITIO"], 14)
    if t > fin(71) - .3: d.polygon([(214, 150), (246, 150), (242, 186), (218, 186)], fill=C["white"], outline=C["ink"]); [d.polygon([(x, 150), (x + 5, 150), (x + 4, 186), (x + 1, 186)], fill=C["red"]) for x in (219, 229, 239)]; [d.ellipse((x, y, x + 8, y + 7), fill=C["cream"], outline=C["sand"]) for x, y in ((214, 143), (222, 140), (230, 141), (238, 144), (226, 136))]
    return im


[son(ini(71) + k * .25, "paso", .8) for k in range(9)]; son(cuando(71, "Te he"), "pop"); son(fin(71) - .3, "pop", .8)


def s_caros(t):
    b, c = cuando(72, "Y él") - .1, ini(73) - .1
    if t < b: im = despacho_juez().copy(); cara(im, "juez", 20, 26, t, None, "firme", 1); estrado(im, 80, 170, 138); s = marcodo(falso(4, 1)); pega(im, s, 230, 16); g = gira(etiqueta(miles(1650000)), 6 * math.sin(t * 5)); pega(im, g, 270 - g.width // 2, 92) if t > cuando(72, "carísimos") - .1 else None; texto(im, 270, 146, "¡CARÍSIMO!", 16, "gold", centro=True, sombra="wine") if t > cuando(72, "carísimos") else None; return im
    if t < c: im = tinte(sala_juicio(), "ink", .3); cara(im, "han", 128, 80, t, 72, "pena", 0); dice(im, 118, 30, ["NO TUVE MÁS", "REMEDIO..."], 60); return im
    im = giro(t, "sky", "blue", 5); s = marcodo(falso(4, 1)); pega(im, s, 40, 22); g = gira(etiqueta("5 FL"), 7 * math.sin(t * 5)); pega(im, g, 78 - g.width // 2, 92); cara(im, "han", 238, 80, t, 73, "pillo", -1, guino=t > fin(73)); sella(im, "¡FALSO!", t, cuando(73, "que eran") - .05, 150, 62, "red", 8, 24); entra(im, placa("¡OFERTA!", "white", "red"), t, c + .15, 12, 10, -120); return im


son(cuando(72, "carísimos"), "moneda", 1.1); son(cuando(72, "Y él"), "zas", .7); son(cuando(72, "No tuve"), "pop"); son(ini(73), "zas"); son(cuando(73, "que eran"), "sello", 1.5)


def s_muere(t):
    b, c = cuando(74, "No llegó") - .1, cuando(74, "murió") - .15
    if t < b: im = tribunal().copy(); cara(im, "juez", 24, 26, t, None, "firme", 1); estrado(im, 84, 170, 138); cara(im, "han", 262, 82, t, None, "pena", -1); texto(im, 240, 30, "1 AÑO", 32, "gold", centro=True, sombra="wine") if t > cuando(74, "un año") - .1 else None; return im
    im = estudio(True).copy(); q = t - b
    if t < c: en_caballete(im, blanco(), 236, 136, 150); pega(im, silla4(), 128, 134); pega(im, figura("hanpinta", "sentado"), 118, 124); return luz(im, 180, 120, 110, "ink", 70)
    en_caballete(im, blanco(), 236, 136, 150); pega(im, silla4(), 128, 134); im = luz(im, 190, 116, 100 - 24 * sale(t - c, 2.5), "ink", 70); entra(im, placa("1889 - 1947", "ice", "ink"), t, c + .4, 146, 12, 0, -34); return im


son(cuando(74, "un año"), "maza", 1.3); son(cuando(74, "No llegó"), "apaga"); son(cuando(74, "murió") + .1, "campana", .5)


def s_podio(t):
    b, c = cuando(75, "Se cuenta") - .1, cuando(75, "solo") - .1; im = giro(t, "gold", "sand", 5)
    if t < b: im = giro(t, "red", "wine", 5); s = cartelheroe(); pega(im, s, 126, 6 - 180 * (1 - rebote(t - ini(75), .5))); [destello(im, x, y, t + x) for x, y in ((110, 40), (284, 60), (270, 150))]; return im
    d = lapiz(im); [(d.rectangle((x, y, x + 84, 184), fill=C[f], outline=C["ink"]), d.rectangle((x, y, x + 84, y + 6), fill=C["cream"], outline=C["ink"]), texto(im, x + 43, y + 14, n, 24, "white", centro=True, sombra="ink")) for x, y, n, f in ((60, 138, "3", "brown"), (150, 112, "1", "wine"), (240, 126, "2", "pine"))]; d.rectangle((0, 184, W, H), fill=C["choco"])
    if t > c: pega(im, figura("comprador"), 166, 40 - 120 * (1 - rebote(t - c, .4))); entra(im, placa("PRIMER MINISTRO", "ink", "gold"), t, c + .1, 132, 22, 0, -50)
    pega(im, figura("han", "viva" if int(t * 3) % 2 else "pie", 0, True), 256, 54 - (3 if int(t * 3) % 2 else 0)); entra(im, placa("HAN", "white", "wine"), t, b + .2, 312, 96, 90); entra(im, placa("SEGÚN CUENTAN", "ink", "cream"), t, b + .1, 8, 8, -130); return im


@lru_cache(None)
def cartelheroe():
    c = capa(136, 170); d = lapiz(c); d.rectangle((1, 1, 134, 168), fill=C["cream"]); d.rectangle((6, 6, 129, 163), fill=C["orange"]); r = capa(124, 128); pega(r, rayos(3, "gold", "orange").crop((230, 60, 354, 188)), 0, 0); pega(r, retrato("han", 0, False, 0, "pillo"), 6, 12); pega(c, r, 6, 6); d = lapiz(c); d.rectangle((6, 132, 129, 163), fill=C["wine"]); texto(c, 68, 141, "HÉROE", 16, "gold", None, True); return contorno(c)


son(ini(75) + .2, "golpe"); son(ini(75) + .3, "viva", 1.1); son(cuando(75, "Se cuenta"), "zas"); son(cuando(75, "solo"), "pito", .8)
P += [(70, 0, s_juicio), (71, 0, s_mejor), (72, 0, s_caros), (74, 0, s_muere), (75, 0, s_podio)]


# ============ 11. LO QUE NO ENCAJA ============
def s_grieta(t):
    q = t - cuando(76, "lo que no") + .05; im = tinte(giro(t if q < 0 else cuando(76, "lo que no"), "red", "wine", 5), "ink", .25 if q > 0 else 0); s = cartelheroe().copy()
    if q > 0: g = grietas(q20(cl(q / 1.0)), "ink", 124, 158); pega(s, g, 6, 6)
    pega(im, gira(s, -5 * sale(q - .9, .2) if q > .9 else 0), 218, 6 + (4 if q > .9 else 0)); return tiembla(im, t, cuando(76, "lo que no"), 3)


[son(cuando(76, "lo que no") + k * .15, "tic", 1.5) for k in range(6)]; son(cuando(76, "lo que no") + .85, "golpe", 1.1)


def s_marcador(t):
    a, b, c = cuando(77, "¿a quién") - .1, cuando(77, "De los") - .1, cuando(77, "siete") - .1; im = museo("navy", "ink").copy(); d = lapiz(im)
    if t < b: presentador(im, 132, 82, t, 77, "pillo", 0); texto(im, 192, 34, "¿A QUIÉN ENGAÑÓ?", 16, "gold", centro=True, sombra="wine") if t > a else None; return im
    k7 = max(0, min(7, int((t - c) / .17) + 1)) if t > c else 0; g = t > cuando(77, "holandeses") + .3
    for k in range(8):
        x, y = 14 + (k % 4) * 92, 8 + (k // 4) * 66; s = marcodo(falso(k, min(3, k // 2), 52, 42), 5); q = sale(t - b - k * .07, .25); pega(im, s, x + 9, y - 150 * (1 - q)) if t > b + k * .07 else None
        if k != 4 and k - (k > 4) < k7: pega(im, placa("HOLANDA", "white", "blue"), x + 8, y + 40)
        elif k == 4 and g: pega(im, placa("GÖRING", "white", "red"), x + 12, y + 40)
    d = lapiz(im)
    for x, n, v, col, w in ((52, "HOLANDESES", k7, "blue", 130), (222, "NAZIS", int(g), "red", 90)): d.rectangle((x, 142, x + w, 180), fill=C["ink"], outline=C[col], width=2); texto(im, x + 11, 157, n, 8, "white"); texto(im, x + w - 16, 153, str(v), 16, "gold", centro=True)
    return im


son(cuando(77, "¿a quién"), "pop"); [son(cuando(77, "De los") + k * .07, "golpe", .4) for k in range(8)]; [son(cuando(77, "siete") - .1 + k * .17, "sello", .7) for k in range(7)]; son(cuando(77, "holandeses") + .3, "bip", .9)


def s_vuelven(t):
    b = cuando(78, "Van Meegeren") - .1; c = cuando(78, "habían vuelto") - .1
    if t < b: im = tinte(galeria(1), "ink", .3); cara(im, "goring", 214, 76, t, None, "normal", -1); entra(im, placa("Nº 2", "ink", "gold", t=16), t, ini(78) + .1, 20, 24, -90); entra(im, placa("LOS CUADROS DE GÖRING", "white", "wine"), t, cuando(78, "los cuadros") - .05, 20, 54, -210); return im
    im = mapa_europa(("amsterdam", "alpes")).copy(); A, B = EUROPA["alpes"], EUROPA["amsterdam"]; k = cl((t - c) / 1.3) if t > c else 0; ruta(im, [A, (240, 74), (222, 60), B], k); texto(im, 158, 34, "HOLANDA", 8, "wine", "cream", True)
    for j in range(3):
        u = cl((t - b - .3 - j * .95) / 2.2); x, y = A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u; pega(im, camion(int(t * 12) % 8, carga=j + 1).resize((56, 28), Image.NEAREST).transpose(Image.FLIP_LEFT_RIGHT), x - 28, y - 26) if 0 < u < 1 else None
    cara(im, "han", 262, 82, t, None, "pillo", -1, guino=t > fin(78)); dice(im, 252, 40, ["¡DE NADA!"], 40) if t > cuando(78, "gracias") - .1 else None; return im


son(ini(78) + .1, "zas"); son(cuando(78, "los cuadros"), "pop"); [son(cuando(78, "Van Meegeren") + k * .4, "engranaje", .5) for k in range(6)]; son(cuando(78, "gracias"), "pop")


def s_miedl(t):
    a, b = cuando(79, "fue Miedl") - .1, cuando(79, "El banquero") - .1; im = galeria(.35).copy(); im = tinte(im, "ink", .2); q = t - a; [pega(im, gira(marcodo(mini(k + 20, 38, 44), 5), (-9, 5, 11, -6, 8, -4)[k]), (6, 40, 74, 252, 290, 326)[k], (98, 112, 92, 100, 112, 90)[k] + 130 * (1 - sale(q + .4 - k * .08, .3))) for k in range(6)]
    if t > a: cara(im, "miedl", 132, 80 + 140 * (1 - sale(q, .35)), t, None, "pillo", 0, guino=t > fin(79) - .2); entra(im, placa("MIEDL", "ink", "gold", t=16), t, a + .1, 148, 26, 0, -60)
    if t > b: entra(im, placa("EL BANQUERO ALEMÁN", "white", "wine"), t, b, 118, 54, 0, -80)
    return im


[son(ini(79) + .1 + k * .08, "golpe", .4) for k in range(6)]; son(cuando(79, "fue Miedl"), "zas", 1.1); son(cuando(79, "El banquero"), "pop")


@lru_cache(None)
def puerta_galeria():
    """La placa de la puerta de la galería."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["choco"]) for y in range(0, H, 9)]; [d.line((x + (y // 9 % 2) * 11, y, x + (y // 9 % 2) * 11, y + 9), fill=C["choco"]) for y in range(0, H, 9) for x in range(0, W, 22)]
    d.rectangle((250, 14, 372, H), fill=C["cream"], outline=C["ink"]); d.rectangle((260, 24, 362, H), fill=C["pine"], outline=C["ink"], width=2); [d.rectangle((272, y, 350, y + 58), outline=C["ink"], width=2) for y in (38, 110)]; d.ellipse((266, 104, 276, 114), fill=C["gold"], outline=C["ink"]); d.rectangle((34, 52, 224, 124), fill=C["ink"]); d.rectangle((36, 50, 226, 122), fill=C["gold"], outline=C["ink"]); d.rectangle((41, 55, 221, 117), outline=C["tan"], width=2); [d.ellipse((x, y, x + 3, y + 3), fill=C["brown"]) for x in (45, 214) for y in (59, 110)]; texto(im, 131, 66, "J. GOUDSTIKKER", 8, "ink", None, True); texto(im, 131, 86, "GALERÍA", 16, "ink", None, True); return im


def s_goud(t):
    b = cuando(80, "que murió") - .15; q = t - ini(80)
    if t < b: return luz(puerta_galeria(), 150, 86, 190 - 70 * cl(q / 4), "ink", 80)
    im = alta_mar(t, "noche", 138); s = silueta(barco(170), "ink"); pega(im, s, 60 + (t - b) * 7, 146 - s.height + 2 * math.sin(t * 1.4)); im = luz(im, 190, 110, 150, "ink", 80); entra(im, placa("JACQUES GOUDSTIKKER", "ink", "cream"), t, b + .2, 116, 22, 0, -50); entra(im, placa("1897 - 1940", "ice", "ink"), t, b + .4, 148, 40, 0, -60); return im


son(ini(80), "apaga", .8); son(cuando(80, "que murió"), "ola", .8); son(cuando(80, "que murió") + 1.6, "ola", .7)


def s_salieron(t): q = t - ini(81); n = min(8, int(q / .3)); im = galeria(1 - n / 12).copy(); im = tinte(im, "ink", .15); return luz(im, 192, 86, 190 - 20 * cl(q / 2), "ink", 80)


[son(ini(81) + .3 + k * .3, "papel", .6) for k in range(8)]


def s_linz(t):
    a, b = cuando(82, "acabaron") - .1, cuando(82, "el museo") - .1; im = mapa_europa().copy(); A, B = EUROPA["amsterdam"], EUROPA["linz"]; k = cl((t - a) / 1.4); x, y = ruta(im, [A, (222, 62), (250, 76), B], k); texto(im, 156, 34, "ÁMSTERDAM", 8, "wine", "cream", True); s = cajon_(34, 26); pega(im, s, x - 17, y - 24 - 3 * abs(math.sin(t * 7)) * (k < 1))
    if t > b: entra(im, placa("MUSEO PROYECTADO", "white", "ink", "grey"), t, b, 236, 104, 150); entra(im, placa("NUNCA SE HIZO", "ink", "cream"), t, cuando(82, "que planeaba") + .1, 248, 122, 150)
    return im


son(cuando(82, "acabaron"), "cajon", .8); son(cuando(82, "el museo"), "pop", .7)


@lru_cache(None)
def mapa_iberia(): return mapa_europa().crop((40, 84, 232, 192)).resize((W, H), Image.NEAREST)


IB = {k: ((EUROPA[k][0] - 40) * 2, (EUROPA[k][1] - 84) * 2) for k in ("paris", "irun", "bilbao")}


def s_espana(t):
    a, b, c = ini(83), cuando(83, "con veintidós") - .1, cuando(83, "Estuvieron") - .1
    if t < c:
        im = mapa_iberia().copy(); k = cl((t - a - .2) / max(.4, b - a)); x, y = ruta(im, [(300, 30), (240, 70), IB["irun"], IB["bilbao"]], k); entra(im, placa("1944", "ink", "gold", t=16), t, a + .1, 292, 14, 100); texto(im, 96, 160, "ESPAÑA", 16, "wine", "cream", True); g = marco(retrato("miedl", 0, parpadeo(t), -1, "firme").resize((60, 70), Image.NEAREST), 60, 56, "slate"); pega(im, g, x - 34, y - 74)
        if t > b: [pega(im, marcodo(mini(j + 20, 22, 24), 3), 176 + (j % 8) * 25, 94 + (j // 8) * 28) for j in range(min(22, int((t - b) / .035)))]; entra(im, placa("22 CUADROS", "ink", "gold"), t, b + .3, 292, 44, 120)
        return im
    q = t - c; im = bilbao().copy(); [pega(im, cajon_(34, 26), 186 + (j % 5) * 38 + (j // 5 % 2) * 6, 170 - (j // 5) * 25) for j in range(22)]
    entra(im, placa("BILBAO", "ink", "gold", t=16), t, c + .05, 14, 14, -130); n = min(5, int(q / max(.3, (fin(83) - c) / 5))); pega(im, calendario("AÑO", str(1944 + n)), 14, 46); [telaranas(im, 184, 96, 30 * cl(q / 2), 1, 1)]; entra(im, placa("RETENIDOS", "white", "red"), t, cuando(83, "retenidos") - .1, 14, 120, -110); return im


[son(ini(83) + .2 + k * .25, "tic", 1.0) for k in range(8)]; [son(cuando(83, "con veintidós") + k * .1, "papel", .6) for k in range(8)]; son(cuando(83, "Estuvieron"), "gaviota", .7); son(cuando(83, "retenidos"), "sello")


@lru_cache(None)
def orden49():
    c = capa(210, 158); d = lapiz(c); d.rectangle((1, 1, 208, 156), fill=C["cream"], outline=C["sand"]); d.rectangle((1, 1, 208, 24), fill=C["slate"]); texto(c, 105, 9, "ORDEN DE ENTREGA, 1949", 8, "cream", None, True); texto(c, 16, 36, "22 CUADROS", 16, "ink", None); [d.line((16, y, 150 + y % 11 * 4, y), fill=C["grey"]) for y in range(64, 90, 6)]; texto(c, 16, 104, "SE DEVUELVEN A:", 8, "ink", None); d.line((16, 140, 192, 140), fill=C["ink"]); return contorno(c)


def s_1949(t):
    b = cuando(84, "A él") - .08; im = escritorio().copy(); llama(im, 28, 14, t); s = orden49().copy()
    if t > b: texto(s, 22, 121, "ALOIS MIEDL", 16, "wine", None)
    else: lapiz(s).rectangle((22 + (int(t * 3) % 2) * 0, 122, 30, 136), fill=C["ink" if int(t * 3) % 2 else "cream"])
    pega(im, gira(s, 2), 66, 6 + 180 * (1 - sale(t - ini(84), .35))); sella(im, "DEVUELTO", t, cuando(84, "devolvió") - .05, 268, 78, "green", 8, 16)
    if t > b: k = sale(t - b, .3); cara(im, "miedl", 262, 82 + 140 * (1 - k), t, None, "pillo", -1, guino=t > fin(84) + .5)
    return im


son(ini(84), "papel"); son(cuando(84, "devolvió") - .05, "sello", 1.3); son(cuando(84, "A él") - .05, "golpe", 1.4)


def s_delate(t):
    b, c = cuando(85, "de la galería") - .1, cuando(85, "Era la") - .1
    if t < b: im = giro(t, "navy", "dusk", 6); presentador(im, 132, 82, t, 85, "pillo", 0); return im
    if t < c - .7: return taller(t, .8, True, True, 6, galeria(.35))
    q = t - c; im = calle_galeria(t, False, cl(q / .55) ** 1.5 if q > 0 else 0); im = luz(im, 192, 70, 210 - 110 * sale(q - .4, .8) if q > .4 else 210, "ink", 60); return tiembla(im, t, c + .5, 3)


son(cuando(85, "de la galería"), "zas", .7); son(cuando(85, "Era la") - .1, "cuerda", 1.1); son(cuando(85, "Era la") + .4, "golpe", 1.5)
P += [(76, 0, s_grieta), (77, 0, s_marcador), (78, 0, s_vuelven), (79, 0, s_miedl), (80, 0, s_goud), (81, 0, s_salieron), (82, 0, s_linz), (83, 0, s_espana), (84, 0, s_1949), (85, 0, s_delate)]


# ============ 12. LA DEDICATORIA ============
def s_libro(t): q = t - ini(86); im = Image.new("RGBA", (W, H), C["wine"]); pega(im, librito(2), 178, 4 - 6 * (1 - sale(q, .5))); return luz(im, 254, 100, 30 + 90 * sale(q, 1.0), "ink", 60)


son(ini(86), "foco", 1.1)


def s_ruinas(t):
    b, c = cuando(87, "un periodista") - .1, cuando(87, "en las ruinas") - .1
    if b <= t < c: im = giro(t, "slate", "coal", 4); pega(im, amplia(periodico(["LO QUE HE", "ENCONTRADO"], 92, 74), 2), 8, 18); cara(im, "periodista", 250, 82, t, None, "normal", -1); entra(im, placa("JULIO DE 1945", "ink", "gold"), t, b, 246, 24, 150); return im
    im = ruinas().copy(); humo_lento(im, t); entra(im, placa("BERLÍN, 1945", "ink", "gold", t=16), t, ini(87) + .1, 12, 14, -210) if t < b else None
    if t > c: q = t - c; x = 40 + 110 * cl(q / 1.8); pega(im, anda("periodista", t, 6) if q < 1.8 else figura("periodista", "senala", 0, False, -10), x, 120); s = librito().resize((37, 46), Image.NEAREST); pega(im, gira(s, 12), 212, 158); destello(im, 236, 156, t); im = luz(im, x + 60, 150, 120, "ink", 70)
    return im


def humo_lento(im, t):
    d = lapiz(im); r = random.Random(4)
    for k in range(9): x0, v, s = r.choice((60, 236, 340)), r.uniform(8, 16), r.randint(5, 11); u = (t * v + k * 23) % 110; x, y = x0 + 12 * math.sin(u * .05 + k), 70 - u; z = s * (.5 + u / 90); d.ellipse((x - z, y - z, x + z, y + z), fill=C["coal" if k % 2 else "slate"])


son(ini(87), "zas", .7); son(cuando(87, "un periodista"), "papel"); [son(cuando(87, "en las ruinas") + k * .33, "paso") for k in range(6)]; son(cuando(87, "en las ruinas") + 1.9, "brillo", .8)


def s_dedica(t):
    b = cuando(88, "«A mi") - .1; im = pared("dusk", "ink").copy(); k = cl((t - b) / max(.6, fin(88) + .15 - b)) if t > b else 0; q = sale(t - ini(88), .4)
    if t < cuando(88, "Con una") - .1: pega(im, gira(librito(2), -4), 110, 4 + 200 * (1 - q)); return im
    pega(im, dibujos(q20(k)), 76, 16); return luz(im, 250 if t > b else 192, 90, 190, "ink", 60)


son(ini(88), "papel", 1.1); son(cuando(88, "Con una"), "papel"); [son(cuando(88, "«A mi") + k * .18, "pluma", .8) for k in range(int((fin(88) - cuando(88, "«A mi")) / .18))]


def s_firma(t):
    a, b = cuando(89, "la firma") - .1, cuando(89, "lo demás") - .1; im = pared("dusk", "ink").copy(); pega(im, dibujos(1.0), 150, 16); d = lapiz(im); cara(im, "han", 4, 80, t, None, "normal" if t < b else "susto", 1); d = lapiz(im)
    if t > a: d.rounded_rectangle((276, 120, 374, 154), 6, outline=C["mint"], width=2); entra(im, placa("MÍA", "ink", "mint", t=16), t, a + .1, 214, 126, 0, 70)
    if t > b: d.rounded_rectangle((276, 26, 374, 110), 6, outline=C["red"], width=2); entra(im, placa("DE OTRO", "white", "red", t=16), t, b + .1, 158, 54, 0, -80)
    return im


son(cuando(89, "la firma"), "pop"); son(cuando(89, "lo demás"), "zas")


@lru_cache(None)
def denuncia():
    c = capa(226, 160); d = lapiz(c); d.rectangle((1, 1, 224, 158), fill=C["cream"], outline=C["sand"]); texto(c, 113, 12, "DENUNCIA", 24, "wine", None, True); d.line((14, 42, 210, 42), fill=C["tan"]); texto(c, 16, 54, "ME HAN FALSIFICADO", 8, "ink", None); texto(c, 16, 68, "LA LETRA.", 8, "ink", None); [d.line((16, y, 170 + y % 7 * 4, y), fill=C["grey"]) for y in (86, 92, 98)]; texto(c, 16, 112, "PROFESIÓN:", 8, "ink", None); texto(c, 16, 128, "FALSIFICADOR", 16, "red", None); return contorno(c)


def s_denuncia(t):
    b = cuando(90, "se quejaba") - .1; im = pared("navy", "slate").copy(); s = denuncia().copy()
    if t < cuando(90, "falsificador") - .1: lapiz(s).rectangle((12, 108, 214, 152), fill=C["cream"])
    pega(im, gira(s, -2), 8, 8 + 190 * (1 - sale(t - ini(90) - .1, .35))); cara(im, "han", 250, 82, t, None, "pena" if t < fin(90) else "normal", -1)
    if t > cuando(90, "lo habían") - .1: dice(im, 246, 34, ["¡QUÉ POCA", "VERGÜENZA!"], 50)
    return im


son(ini(90) + .1, "papel"); son(cuando(90, "falsificador") - .05, "sello", .9); son(cuando(90, "lo habían"), "pop")


@lru_cache(None)
def letra(s, inc=0):
    """Una letra ampliada en su papel cuadriculado."""
    c = capa(92, 92); d = lapiz(c); d.rectangle((1, 1, 90, 90), fill=C["cream"]); [d.line((1, y, 90, y), fill=C["ice"]) for y in range(12, 90, 13)]; [d.line((x, 1, x, 90), fill=C["ice"]) for x in range(12, 90, 13)]; P = {"h": [(26, 78), (34, 14), (28, 52), (44, 42), (54, 50), (50, 74), (66, 70)], "m": [(14, 50), (22, 42), (22, 76), (30, 50), (40, 42), (40, 76), (50, 50), (60, 42), (60, 72), (74, 68)]}[s]; d.line([(x + (3 * math.sin(y) if inc else 0), y) for x, y in P], fill=C["navy"], width=6, joint="curve"); return contorno(c)


@lru_cache(None)
def actas():
    c = capa(172, 160); d = lapiz(c); d.rectangle((8, 6, 170, 158), fill=C["sand"], outline=C["ink"]); d.rectangle((1, 1, 163, 153), fill=C["cream"], outline=C["ink"]); texto(c, 82, 12, "ACTAS", 24, "wine", None, True); d.line((12, 42, 152, 42), fill=C["tan"]); [d.line((14, y, 116 + y % 13 * 3, y), fill=C["grey"]) for y in list(range(52, 82, 6)) + list(range(128, 148, 6))]; d.rectangle((12, 90, 152, 118), fill=C["gold"]); texto(c, 82, 97, "MISMA MANO", 16, "ink", None, True) if ancho("MISMA MANO", 16) < 150 else texto(c, 82, 101, "LA MISMA MANO", 8, "ink", None, True); return contorno(c)


def s_perito(t):
    b, c = cuando(91, "Según") - .1, cuando(91, "todo era") - .1; im = escritorio().copy(); llama(im, 28, 14, t)
    if t < b: pega(im, letra("h"), 86, 30); pega(im, letra("h", 1), 206, 30); texto(im, 132, 130, "DEDICATORIA", 8, "white", centro=True); texto(im, 252, 130, "SU LETRA", 8, "white", centro=True); x = 90 + 120 * (.5 + .5 * math.sin(t * 2.4)); pega(im, amplia(lupa(16), 2), x, 30 + 8 * math.sin(t * 3)); return im
    s = actas().copy()
    if t < c: lapiz(s).rectangle((12, 90, 152, 118), fill=C["cream"]); [lapiz(s).line((14, y, 130, y), fill=C["grey"]) for y in (94, 100, 106, 112)]
    pega(im, gira(s, -3), 40, 4 + 190 * (1 - sale(t - b, .35))); entra(im, placa("LO LEYÓ EL HISTORIADOR", "ink", "cream"), t, cuando(91, "el historiador") - .1, 196, 40, 200); entra(im, placa("JONATHAN LOPEZ", "ink", "gold"), t, cuando(91, "Jonathan") - .1, 228, 58, 200); return im


son(ini(91), "zas", .7); son(cuando(91, "Según"), "papel", 1.1); son(cuando(91, "Jonathan"), "pop"); son(cuando(91, "todo era"), "sello", 1.1)


def s_noprobado(t):
    b, c = cuando(92, "Y otros") - .1, cuando(92, "no lo dan") - .1; im = tinte(estantes().crop((0, 0, W, H)), "ink", .45)
    if t < b: s = archivador(1 if t > ini(92) + .4 else 0, "INFORME"); s = s.resize((int(s.width * 1.35), int(s.height * 1.35)), Image.NEAREST); pega(im, s, 118, 2); sella(im, "NO APARECE", t, cuando(92, "no aparece") - .05, 192, 60, "red", 7, 16); return im
    im = giro(t, "slate", "coal", 3)
    for k in range(3): s = silueta(retrato(("banquero", "experto", "director")[k], 0, False, 0), "ink"); pega(im, s, 6 + k * 126, 82); d = lapiz(im); texto(im, 66 + k * 126, 44 - 3 * abs(math.sin(t * 4 + k)), "?", 24, "gold", centro=True, sombra="wine") if t > b + k * .12 else None
    sella(im, "NO PROBADO", t, c, 192, 116, "red", -6, 24); return tiembla(im, t, c + .1)


son(ini(92) + .4, "cajon"); son(cuando(92, "no aparece") - .05, "sello", 1.2); son(cuando(92, "Y otros"), "zas", .7); son(cuando(92, "no lo dan") - .05, "sello", 1.5)


@lru_cache(None)
def libro51(k=1): c = libro(["LA", "HISTORIA", "DE HAN"], "wine", 84, 108, "1951"); s = retrato("han", 0, False, 0, "pillo").resize((48, 56), Image.NEAREST).crop((0, 0, 48, 42)); pega(c, s, 22, 46); return amplia(contorno(c), k) if k > 1 else c


def s_1951(t):
    b = cuando(93, "En parte") - .1; im = giro(t, "red", "wine", 5)
    if t < b: s = cartelheroe().copy(); pega(s, grietas(1.0, "ink", 124, 158), 6, 6); pega(im, gira(s, -5), 120, 4); texto(im, 56, 60, "¿DE", 24, "gold", centro=True, sombra="ink"); texto(im, 326, 60, "DÓNDE?", 16, "gold", centro=True, sombra="ink"); return im
    s = libro51(); s = s.resize((int(s.width * 1.5), int(s.height * 1.5)), Image.NEAREST); im = pared("pine", "green").copy(); pega(im, s, 192 - s.width // 2, 4 + 190 * (1 - sale(t - b, .4))); [destello(im, x, y, t + x) for x, y in ((110, 30), (276, 50), (268, 140))]; return im


son(ini(93), "pop"); son(cuando(93, "En parte"), "golpe", 1.0); son(cuando(93, "de un libro"), "brillo", .8)


@lru_cache(None)
def pagina51(txt="experto"):
    c = capa(300, 168); d = lapiz(c); d.rectangle((1, 1, 298, 166), fill=C["wine"], outline=C["ink"]); d.rectangle((7, 3, 149, 160), fill=C["cream"]); d.rectangle((151, 3, 292, 160), fill=C["cream"]); d.rectangle((146, 3, 154, 160), fill=C["sand"]); r = random.Random(6); [d.line((18, y, 130 + r.randint(-20, 8), y), fill=C["grey"]) for y in range(18, 150, 7)]
    if txt == "experto": [d.line((164, y, 270 + r.randint(-16, 10), y), fill=C["grey"]) for y in list(range(18, 52, 7)) + list(range(118, 150, 7))]
    return contorno(c)


def s_contrario(t):
    a, b = ini(94), cuando(94, "demostró") - .1; im = escritorio(False).copy(); s = pagina51().copy()
    if t > b: d = lapiz(s); d.rectangle((160, 56, 286, 112), fill=C["gold"]); texto(s, 223, 64, "EL EXPERTO", 8, "ink", None, True); texto(s, 223, 78, "DEMOSTRÓ QUE LO", 8, "ink", None, True); texto(s, 223, 92, "ESCRIBIÓ OTRO", 8, "wine", None, True)
    pega(im, s, 42, 6 + 190 * (1 - sale(t - a, .35))); pega(im, gira(sello("AL REVÉS", "red", 16, 8), 0), 36, 60) if t > cuando(94, "justo") - .05 else None; return im


son(ini(94), "papel", 1.1); son(cuando(94, "demostró"), "pluma"); son(cuando(94, "justo") - .05, "sello", 1.2)


def s_primera(t):
    a, b = ini(95), ini(96) - .02; im = escritorio(False).copy(); s = pagina51("vacia").copy(); d = lapiz(s); d.rectangle((7, 3, 149, 160), fill=C["wine"]); d.rectangle((14, 10, 142, 153), outline=C["mag"], width=2); L = ("ESTE LIBRO SE", "ESCRIBIÓ A", "PETICIÓN DE"); n = int((t - cuando(95, "el autor") + .1) * 17)
    for k, l in enumerate(L): u = l[:max(0, n)]; n -= len(l); texto(s, 223 - ancho(l) // 2, 38 + k * 14, u, 8, "ink", None) if u else None
    if t < b: d.rectangle((168, 88, 278, 122), fill=C["ink"]) if t > cuando(95, "quién") - .1 else None
    else: texto(s, 223, 92, "LA FAMILIA", 8, "wine", None, True); texto(s, 223, 108, "VAN MEEGEREN", 8, "wine", None, True); d.line((166, 122, 280, 122), fill=C["wine"], width=2)
    pega(im, s, 42, 6); q = t - b
    return luz(im, 265, 106, 230 - 150 * sale(q, 1.2) if q > 0 else 230, "ink", 60)


son(ini(95), "papel", 1.1); [son(cuando(95, "el autor") + k * .14, "tecla", .7) for k in range(12)]; son(ini(96), "golpe", 1.2)
P += [(86, 0, s_libro), (87, 0, s_ruinas), (88, 0, s_dedica), (89, 0, s_firma), (90, 0, s_denuncia), (91, 0, s_perito), (92, 0, s_noprobado), (93, 0, s_1951), (94, 0, s_contrario), (95, 0, s_primera)]


# ============ 13. ELIGE TÚ ============
def s_elige(t):
    T = (cuando(97, "¿Un héroe") - .1, cuando(97, "¿Un timador") - .1, ini(98) - .1); c = cuando(98, "Te leo") - .1; im = museo("navy", "ink").copy(); D = (("HÉROE", "pillo", "gold", "ink", "red"), ("TIMADOR", "normal", "red", "white", "green"), ("¿AMIGO?", "firme", "ink", "white", "slate"))
    for k, (s, g, f, col, fo) in enumerate(D):
        q = t - T[k]; x = 8 + k * 126
        if q < 0: continue
        r = retrato("han", 0, parpadeo(t, k), 0, g); m = marco(r, 100, 104, fo); act = q > 0 and (k == 2 or t < T[k + 1]); y = 12 - 150 * (1 - rebote(q, .45)) + (3 if act else 0); pega(im, m if k < 2 else tinte(m, "ink", .3), x + 4, y); entra(im, placa(s, col, f, "gold" if k == 2 else None, t=16) if ancho(s, 16) < 118 else placa(s, col, f), t, T[k] + .15, x + 62 - ancho(s, 16) // 2 - 4, 124, 0, 70)
    if t < T[0]: presentador(im, 132, 82, t, 97, "pillo", 0)
    if t > c: im = tinte(im, "ink", .4); presentador(im, 132, 82, t, 98, "pillo", 0); [entra(im, globo(s, col), t, c + .1 + k * .15, x, y, 0, 120) for k, (s, col, x, y) in enumerate((("1", "gold", 40, 60), ("2", "red", 176, 14), ("3", "ice", 312, 60)))]
    return im


@lru_cache(None)
def globo(s, col): c = capa(50, 48); d = lapiz(c); d.rounded_rectangle((2, 2, 46, 34), 8, fill=C[col]); d.polygon([(12, 33), (26, 33), (12, 45)], fill=C[col]); texto(c, 25, 8, s, 24, "ink", None, True); return contorno(c)


son(ini(97), "zas", .8); son(cuando(97, "¿Un héroe") + .1, "golpe", .9); son(cuando(97, "¿Un timador") + .1, "golpe", .9); son(ini(98) + .1, "golpe", 1.1); [son(cuando(98, "Te leo") + .1 + k * .15, "pop") for k in range(3)]


@lru_cache(None)
def autorretrato(): r = capa(110, 104); d = lapiz(r); r.paste(rayos(3, "gold", "orange").crop((230, 60, 340, 164)), (0, 0)); pega(r, retrato("han", 0, False, 0, "pillo"), -4, 6); pega(r, corona_(44), 34, 0); return marcodo(r)


def s_mejorfalso(t):
    b = cuando(99, "Y puede") - .1; c = cuando(99, "fuera él") - .1; im = museo("wine", "choco").copy()
    if t < b: [cae(im, marcodo(falso(k, min(3, k // 2), 64, 50), 5), t, ini(99) + k * .13, 52 + (k % 4) * 93, 12 + (k // 4) * 70, .35) for k in range(8)]; return im
    im = estudio(True).copy(); en_caballete(im, autorretrato(), 232, 142, 158); pega(im, pinta(int(t * 5) % 4 if t < fin(99) else 0, False, "hanpinta"), 118, 104); im = luz(im, 216, 92, 120, "ink", 70)
    if t > c: sella(im, "FALSO", t, c + .3, 300, 128, "red", 8, 24)
    return tiembla(im, t, c + .4, 3)


[son(ini(99) + .15 + k * .13, "golpe", .5) for k in range(8)]; [son(cuando(99, "Y puede") + k * .35, "pluma", .8) for k in range(6)]; son(cuando(99, "fuera él") + .2, "sello", 1.6)


@lru_cache(None)
def escudos(): c = capa(96, 52); d = lapiz(c); d.rectangle((1, 1, 94, 50), fill=C["peach"]); d.rectangle((5, 5, 90, 46), outline=C["wine"], width=2); d.ellipse((12, 10, 38, 42), fill=C["cream"], outline=C["wine"]); pega(c, silueta(retrato("larra", 0, False, 0), "wine").resize((24, 28), Image.NEAREST), 13, 13); texto(c, 63, 14, "500", 16, "wine", None, True); d = lapiz(c); [d.line((46, y, 82, y), fill=C["wine"]) for y in (36, 40)]; return contorno(c)


def s_siguiente(t):
    b, c = cuando(100, "Con un") - .1, cuando(100, "eran") - .1; im = giro(t, "mint", "green", 6); q = t - ini(100)
    for k in range(12): u = (q * .55 + k / 12) % 1; pega(im, gira(escudos(), (k * 37 + int(q * 60)) % 360 // 15 * 15), (k * 71) % 330 - 10, -70 + 290 * u) if t < b else None
    if t < b: s = silueta(retrato("larra", 0, False, 0), "ink"); pega(im, s, 132, 80); texto(im, 192, 112, "?", 32, "gold", centro=True); return im
    pega(im, gira(amplia(escudos(), 2), 4 * math.sin(t * 2)), 90, 34); pega(im, amplia(lupa(14), 2), 100 + 60 * (.5 + .5 * math.sin(t * 2.6)), 40)
    sella(im, "AUTÉNTICO", t, c, 192, 96, "green", 7, 32); return tiembla(im, t, c + .1)


son(ini(100), "zas"); [son(ini(100) + .3 + k * .3, "papel", .6) for k in range(8)]; son(cuando(100, "Con un"), "pop"); son(cuando(100, "eran") - .05, "sello", 1.6)


def s_final(t):
    q = t - ini(101); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(101) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 101, guino=t > fin(101)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(101), "zas"); son(fin(101), "brillo"); son(fin(101) + .5, "zas")
P += [(97, 0, s_elige), (99, 0, s_mejorfalso), (100, 0, s_siguiente), (101, 0, s_final)]

# ============ MONTAJE ============
M.monta(P)
PARTES = [(M.PARTE[n], ini(n)) for n in range(10, len(M.TXT)) if M.PARTE[n] != M.PARTE[n - 1]]


def rotulo(im, t):
    """Título de cada parte en sus primeros segundos."""
    for k, (s, a) in enumerate(PARTES[:-1], 1):
        q = t - a + .1
        if 0 <= q < 2.3: p = placa(f"{k}. {s.upper()}", "gold", "ink", "gold"); pega(im, p, -p.width + (p.width + 8) * (sale(q, .3) if q < 2 else 1 - sale(q - 2, .3)), 8)
    return im


M.encima = rotulo


# ============ MÚSICA ============
PIEZA = dict(zip([p for p, _ in PARTES], ("paris", "maquina", "vals", "misterio", "tango", "marcha", "sigilo", "corte", "vals", "noir", "silencio", "vals")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion."""
    L = [("sigilo", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .8, "silencio": .8}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(ini(9) - .1, fin(9) + .3), (cuando(31, "No es") - .1, fin(31) + .3), (cuando(58, "Holanda") - .1, fin(58) + .3), (ini(62) - .1, fin(62) + .9), (cuando(63, "«Ese") - .1, fin(63) + .4), (cuando(74, "No llegó") - .1, fin(74) + 1.1), (cuando(76, "lo que no") - .1, fin(76) + .3), (cuando(80, "que murió") - .1, fin(80) + .5), (cuando(84, "A él") - .1, fin(84) + .9), (cuando(85, "Era la") - .7, fin(85) + 1.7), (cuando(88, "«A mi") - .1, fin(88) + .4), (ini(96) - .1, fin(96) + 2.0), (cuando(99, "fuera él") - .1, fin(99) + .3)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
