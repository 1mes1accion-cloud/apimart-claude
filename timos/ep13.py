"""Episodio 13: la herencia del pirata Drake, que cobraba Oscar Hartzell (Iowa, Minnesota y Londres, 1915-1943).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep13.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from iowa import *
from iowa import _maiz, _adrian, _stetson, _mano, _buckland, _sala13

M = Montaje(f"{AQUI}/episodios/13-drake.md", pausas={}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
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


def pone(im, sp, t, a, x, y, d=.35, dy=40):
    """Sube a su sitio, centrado en (x, y)."""
    if t >= a: k = min(1, rebote(t - a, d)); pega(im, sp, x - sp.width // 2, y - sp.height // 2 + dy * (1 - k))


def fig(im, q, x, y, pose="pie", paso=0, izq=False, k=1.0, brazo=0):
    """Figura con los pies en y, centrada en x."""
    s = q if isinstance(q, Image.Image) else figura(q, pose, paso, izq, brazo) if brazo else figura(q, pose, paso, izq); s = G_(s, k) if k != 1 else s; pega(im, s, x - s.width // 2, y - s.height)


def osc(im, e, x, y, pose="pie", paso=0, izq=False, k=1.0, som=True, traje="osc", brazo=0): fig(im, oscarito(e, pose, paso, izq, som, traje, brazo), x, y, k=k)


def gente13(im, t, x, y, n, paso=24, k0=0, izq=False, anda=False, k=1.0, bote=1.5):
    """Fila de vecinos, el primero en x y los demás hacia el lado contrario al que miran."""
    for j in range(n - 1, -1, -1): xx = x + (paso if izq else -paso) * j; -40 < xx < W + 40 and fig(im, iow(j + k0, "anda" if anda else "pie", int(t * 7 + j), izq), xx, y - bote * abs(math.sin(t * 4 + j * 1.7)), k=k)


def confeti(im, t, n=60, seed=1):
    d = lapiz(im); r = random.Random(seed)
    for _ in range(n): x, y, v, c = r.randrange(W), r.randrange(H), r.uniform(50, 110), r.choice(("red", "gold", "mint", "sky", "white", "mag")); yy = (y + t * v) % (H + 10) - 5; d.rectangle((x + 4 * math.sin(t * 3 + y), yy, x + 4 * math.sin(t * 3 + y) + 4, yy + 3), fill=C[c])


def cuenta(im, y=6): pega(im, placa("CUENTA NUESTRA", "cream", "ink"), W - 122, y)


@lru_cache(None)
def _girc(k, a, b, cx, cy): return rayos_bg(W, H, cx, cy, a, b, 12, k * math.tau / 24 / 12 * 1.0)


def girc(t, a, b, cx=192, cy=104, v=5): return _girc(int(t * v) % 24, a, b, cx, cy).copy()


def dentro_(im, x, y, w, h, fn, borde="ink"):
    """Viñeta: fn dibuja en un lienzo de 384x216 y se recorta el centro a w x h."""
    c = fn(); c = c.crop(((W - w) // 2, H - h, (W - w) // 2 + w, H)); d = lapiz(im); d.rectangle((x - 3, y - 3, x + w + 2, y + h + 2), fill=C["white"], outline=C[borde]); im.paste(c.convert("RGB"), (int(x), int(y)))


# ============ GANCHO ============
@lru_cache(None)
def sobre13():
    s = sobre8(150, 92, True, "PARA TI").copy(); c = capa(158, 112); c.alpha_composite(s, (0, 14)); d = lapiz(c); d.ellipse((60, 50, 94, 82), fill=C["wine"], outline=C["ink"]); d.ellipse((68, 54, 86, 70), fill=C["cream"]); d.rectangle((72, 68, 82, 75), fill=C["cream"]); [d.ellipse((x, 59, x + 5, 65), fill=C["ink"]) for x in (71, 78)]; [d.line((x, 71, x, 75), fill=C["ink"]) for x in (75, 79)]; return c


def s_enhorabuena(t): im = giro(t, "gold", "orange", 6); confeti(im, t); presentador(im, 26, 84, t, 0, "pillo", 1); pone(im, gira(sobre13(), -5 + 3 * math.sin(t * 3)), t, cuando(0, "Te ha") - .1, 274, 96, dy=-130); return im


son(.1, "brillo", .8); son(.15, "viva", .5); son(cuando(0, "Te ha"), "papel", 1.1)


def s_pirata(t):
    b, c = cuando(1, "Murió") - .1, cuando(1, "y dejó") - .1
    if t < c:
        im = alta_mar(t, "dia", 140); pega(im, G_(velero(), .9), 214, 58 + int(3 * math.sin(t * 1.6))); cara(im, DRA, 30, 72, t, None, "pillo", 1)
        t > b and pone(im, placa("1596", "ink", "gold", t=24), t, b, 290, 34, dy=-60); return im
    im = degradado([(0, "ink"), (110, "navy"), (160, "choco")]).copy(); k = sale(t - c - .5, .5) if t > c + .5 else 0
    if k: im = luz(girc(t, "gold", "orange", 192, 120), 192, 120, 150 * k, "ink", 60)
    s = G_(cofre9(k > 0), 1.9); mira_(im, s, 192, 142); k and [destello(im, x, y, t + x) for x, y in ((150, 96), (190, 84), (236, 100), (120, 70), (268, 64))]; return im


son(ini(1), "ola", .8); son(cuando(1, "Murió"), "campana", .7); son(cuando(1, "y dejó") + .4, "cerrojo", .8); son(cuando(1, "y dejó") + .6, "brillo", 1.0)


@lru_cache(None)
def _grietas():
    c = capa(W, H); d = lapiz(c); r = random.Random(5)
    for k in range(13):
        a = k * math.tau / 13 + r.uniform(-.2, .2); x, y = 192, 104; p = [(x, y)]
        for q in range(6): a += r.uniform(-.35, .35); x += 42 * math.cos(a); y += 42 * math.sin(a); p.append((x, y))
        d.line(p, fill=C["ink"], width=3); d.line(p, fill=C["white"])
    return c


def s_22500(t):
    a, b = cuando(2, "hoy son") - .1, fin(2) - .25; q = cl((t - a) / max(.1, b - a)); im = girc(t, "wine", "red"); [pega(im, moneda(8), (x * 53 + 20) % W, (x * 71 + t * 90) % (H + 20) - 20) for x in range(26 if t > a else 0)]
    if t < a: pega(im, placa("INTERESES DE 3 SIGLOS", "ink", "gold", t=16), 24, 92); return im
    v = miles(22_500_000_000 * q ** 3) + " $"; k = 1 + .25 * (t > b) * (1 - sale(t - b, .3)); d = lapiz(im); d.rectangle((40, 80, 344, 130), fill=C["ink"], outline=C["gold"], width=3); texto(im, 193, 98, v, 16, "gold", centro=True)
    if t > b: im.alpha_composite(_grietas()); im = tiembla(im, t, b, 8)
    return im


[son(cuando(2, "hoy son") + k * .13, "tic", .7) for k in range(22)]; son(fin(2) - .25, "explosion", .8)


def s_casi(t):
    b, c = cuando(3, "Solo falta") - .1, cuando(3, "para los") - .1; im = giro(t, "navy", "blue", 4); d = lapiz(im); v = .99 * cl((t - ini(3)) / 1.2); pega(im, placa("TU PARTE", "ink", "gold"), 22, 30); d = lapiz(im); d.rectangle((22, 46, 214, 66), fill=C["ink"], outline=C["white"], width=2); d.rectangle((25, 49, 25 + 186 * v, 63), fill=C["mint"]); texto(im, 118, 52, f"{int(100 * v)} %", 8, "white", centro=True)
    cara(im, "abo12", 246, 72, t, None, "pillo", -1); t > b and vuelan(im, moneda(8), t, b, (90, 160), (282, 150), 14, .2, 50, .6, 0); t > c and pone(im, placa("ABOGADOS", "ink", "gold"), t, c, 306, 50); return im


son(ini(3) + 1.2, "bip", .7); [son(cuando(3, "Solo falta") + .5 + k * .2, "moneda", .7) for k in range(9)]


def s_cuando(t):
    b = cuando(4, "La semana") - .1; im = pared().copy(); mira_(im, hojacal13("ESTE MES", 24 if t > b else 17, 200, 140, sale(t - (b if t > b else ini(4) + .2), .35)), 192, 92)
    t > b and entra(im, placa("LA SEMANA QUE VIENE", "white", "red", t=16), t, b, 38, 158, 0, 60); return im


son(ini(4) + .2, "pluma", .8); son(cuando(4, "La semana"), "zas", .9)


def s_70mil(t):
    b, c = cuando(5, "Y esperaron") - .1, cuando(5, "Más de") - .1; im = maiz(t, "dia" if t < b else "tarde", True, False, True); n = 14; gente13(im, t, 372, 186, n, 26, k=1.0, bote=1.5 if t < b else .4); gente13(im, t + .5, 380, 208, 15, 26, 3, k=1.15, bote=1.5 if t < b else .4)
    if t < b: entra(im, placa("70.000 PERSONAS", "ink", "gold", t=16), t, ini(5) + .3, 70, 16, 0, -50); cuando(5, "Pagaron") - .1 < t and vuelan(im, billete8(30, 15), t, cuando(5, "Pagaron") - .1, (150, 150), (392, 60), 8, .1, 40, .7); return im
    q = cl((t - c) / 1.0); s = str(1922 + int(11 * q)) if t > c else ("LUNES" if int((t - b) * 2) % 2 == 0 else "OTRO"); mira_(im, calendario("ESPERANDO", s, 104), 300, 58); return im


pasos(ini(5), cuando(5, "Pagaron"), .2, .5); son(cuando(5, "Pagaron"), "moneda", 1.0); [son(cuando(5, w), "papel", .8) for w in ("Una semana", "Y otra")]; [son(cuando(5, "Más de") + k * .09, "tic", .7) for k in range(11)]


def s_detuvieron(t):
    b, c = cuando(6, "Lo condenaron") - .1, cuando(6, "Y siguieron") - .1
    if t < b: im = muelle11(t).copy(); osc(im, 0, 192, 200, k=1.7); fig(im, "guar0", 118, 200, "senala", k=1.7); fig(im, "guar1", 268, 200, "senala", izq=True, k=1.7); mira_(im, G_(esposas(), .8), 192, 60 + 90 * sale(t - ini(6), .35)); return im
    if t < c: im = tribunal().copy(); cara(im, "juz13", 132, 24, t, None, "firme"); estrado(im, 192, 200, 140); k = 40 * (1 - rebote(t - b, .35)); mira_(im, maza(k), 316, 130); return tiembla(im, t, b + .18, 4)
    im = celda().copy(); osc(im, 0, 96, 196, k=1.7); vuelan(im, billete8(40, 20), t, c, (400, 40), (110, 180), 16, .12, 40, .7); [mira_(im, gira(billete8(40, 20), 37 * k), 120 + (k * 47) % 180, 198 - 5 * (k // 4)) for k in range(int((t - c) * 6))]; return im


son(ini(6) + .3, "cerrojo", 1.0); son(cuando(6, "Lo condenaron") + .05, "maza", 1.1); [son(cuando(6, "Y siguieron") + k * .2, "papel", .7) for k in range(8)]


def s_vamos(t):
    b, c = cuando(7, "Y al final") - .1, cuando(7, "Porque") - .1; im = giro(t, "navy", "dusk", 3); presentador(im, 26, 84, t, 7, "pillo" if t < b else "firme" if t < c else "pillo", 1 if t < c else 0, t > fin(7) - .12)
    if t > b: pone(im, G_(mapates13(), 1.4), t, b, 268, 104)
    if t > cuando(7, "dónde") - .1: pone(im, placa("¿DÓNDE?", "white", "red", t=16), t, cuando(7, "dónde") - .1, 268, 34, dy=-30)
    if t < b: s = G_(fajo(5), 1.5); mira_(im, s, 268, 110 + 4 * math.sin(t * 3)); [destello(im, x, y, t + x) for x, y in ((230, 80), (310, 96), (290, 140))]
    return im


son(cuando(7, "Y al final"), "papel", .9); son(cuando(7, "dónde"), "pop", .8); son(cuando(7, "sitio"), "brillo", .5)


def s_vivia(t): on = t > cuando(8, "alguien") - .1; im = buckland13(t, "noche", on); on and destello(im, 247, 114, t); return luz(im, 247, 112, 150 + 40 * cl(ini(8) + 2 - t), "ink", 110)


son(cuando(8, "alguien") - .05, "llaves", .5); son(cuando(8, "alguien"), "brillo", .7)
P += [(0, 0, s_enhorabuena), (1, 0, s_pirata), (2, 0, s_22500), (3, 0, s_casi), (4, 0, s_cuando), (5, 0, s_70mil), (6, 0, s_detuvieron), (7, 0, s_vamos), (8, 0, s_vivia)]


# ============ 1. EL PIRATA ============
def s_francis(t):
    b, c = cuando(9, "En Inglaterra") - .1, cuando(9, "Dio la") - .1; e = cuando(9, "y la reina") - .1
    if t < c:
        im = pared().copy(); mira_(im, G_(foto12(DRA, 84, 96), 1.4), 192, 98); d = lapiz(im); t < b and pone(im, placa("FRANCIS DRAKE", "ink", "gold", t=16), t, ini(9) + .2, 192, 172, dy=30)
        if t > b: [d.polygon([(192 + s * (74 + 6 * math.sin(k * .5)), 160 - 14 * k), (192 + s * (88 + 6 * math.sin(k * .5)), 150 - 14 * k), (192 + s * (72 + 6 * math.sin(k * .5)), 148 - 14 * k)], fill=C["green"], outline=C["pine"]) for s in (-1, 1) for k in range(8)]; pone(im, placa("HÉROE", "white", "blue", t=16), t, b, 192, 172, dy=30); pega(im, corona_(40), 172, 4)
        return im
    if t < e: k = cl((t - c) / (e - c - .1)); im = mundo13().copy(); q = ruta(im, RUTA13[0], k * 2); q = ruta(im, RUTA13[1], k * 2 - 1) if k > .5 else q; s = velero(); s = G_(s, .34); pega(im, s, q[0] - s.width // 2, q[1] - s.height + 4); return im
    im = girc(t, "wine", "choco", v=3); cara(im, REI(), 212, 70, t, None, "firme", -1); cara(im, DRA, 34, 88 + 14 * sale(t - e, .4), t, None, "pillo", 1); a = -50 + 40 * math.sin(min(1, (t - e) / .8) * math.pi); mira_(im, gira(sable(), a), 176, 74); pone(im, placa("SIR FRANCIS", "ink", "gold", t=16), t, e + .5, 110, 34, dy=-40); return im


son(ini(9) + .2, "zas", .6); son(cuando(9, "En Inglaterra"), "viva", .6); son(cuando(9, "Dio la"), "ola", .8); son(cuando(9, "y la reina") + .4, "campana", .8)


def s_draque(t):
    b = cuando(10, "Y no era") - .1; im = pared("choco", "brown").copy(); mira_(im, G_(foto12(DRA, 84, 96), 1.4), 192, 98); d = lapiz(im); k = sale(t - ini(10) - .3, .3) if t > ini(10) + .3 else 0
    if k: [d.polygon([(192 + s * 16, 48), (192 + s * 34, 48 - 2 * k), (192 + s * 40, 48 - 32 * k)], fill=C["red"], outline=C["ink"]) for s in (-1, 1)]; w = 6 * math.sin(t * 6); d.line([(244, 150), (268 + w, 140), (276 + w, 112), (292 + w, 104)], fill=C["ink"], width=6); d.line([(244, 150), (268 + w, 140), (276 + w, 112), (292 + w, 104)], fill=C["red"], width=3); d.polygon([(290 + w, 96), (306 + w, 98), (296 + w, 112)], fill=C["red"], outline=C["ink"])
    pone(im, placa("EL DRAQUE", "gold", "red", t=16), t, cuando(10, "Draque") - .15, 192, 172, dy=30); t > b and cara(im, ESP, -4, 84, t, None, "enfado", 1); return im


son(cuando(10, "Draque"), "trueno", .7); son(cuando(10, "Y no era"), "pop", .6)


def s_cadiz(t):
    b, c = cuando(11, "y un día") - .1, cuando(11, "y se los") - .1
    if t < b: im = alta_mar(t, "dia", 140); q = cl((t - ini(11)) / 1.6); pega(im, G_(velero("choco", "peach", "orange", False), .8), 210, 66 + int(2 * math.sin(t * 2))); s = G_(velero("ink", "white", "ice"), .8); pega(im, s, -120 + 190 * q, 62 + int(2 * math.sin(t * 2 + 1))); q >= 1 and vuelan(im, G_(cofre9(False), .4), t, ini(11) + 1.6, (260, 110), (120, 110), 5, .25, 50, .5, 0); return im
    im = cadiz13(t, cl((t - c) / .8 + .01) if t > c else 0); s = G_(velero("ink", "white", "ice"), .62); pega(im, s, 6 + 6 * math.sin(t), 128); t > c and [humareda(im, x, 84, t, 6, ("coal", "slate"), .5, 20) for x in (120, 260)]; entra(im, placa("CÁDIZ, 1587", "ink", "gold", t=16), t, b + .3, 190, 12, 210); return im


son(ini(11), "ola", .8); [son(ini(11) + 1.6 + k * .25, "moneda", .7) for k in range(5)]; son(cuando(11, "y un día"), "canon", .8); son(cuando(11, "y se los"), "explosion", .8); son(cuando(11, "y se los") + .4, "canon", .6)


def s_muere(t):
    b = cuando(12, "Y muere") - .15; im = camarote().copy(); d = lapiz(im); d.rectangle((92, 60, 320, 170), fill=C["choco"], outline=C["ink"], width=2); d.rounded_rectangle((120, 74, 292, 160), 16, fill=C["cream"], outline=C["ink"], width=2); d.rounded_rectangle((132, 82, 280, 150), 12, fill=C["white"]); cara(im, DRA, 146, 56, t, None, "pena", 0, ojos=True if t > b else None); d = lapiz(im); d.rounded_rectangle((84, 148, 328, 230), 10, fill=C["red"], outline=C["ink"], width=2); d.rectangle((86, 150, 326, 160), fill=C["cream"], outline=C["ink"]); [d.line((x, 162, x - 6, H), fill=C["wine"], width=2) for x in (130, 180, 236, 286)]
    d.rectangle((26, 140, 74, 148), fill=C["tan"], outline=C["ink"]); d.rectangle((44, 148, 56, 200), fill=C["brown"], outline=C["ink"]); d.rectangle((44, 112, 56, 140), fill=C["white"], outline=C["ink"])
    if t < b: d.polygon([(50, 94 + 2 * math.sin(t * 9)), (56, 107), (50, 112), (44, 107)], fill=C["gold"], outline=C["orange"])
    im = luz(im, 110, 110, 190 if t < b else 190 - 110 * cl((t - b) / .4), "ink", 110)
    if t > b: k = (t - b) / 1.6; d = lapiz(im); [d.ellipse((50 + 5 * math.sin(k * 6 + j) - 2 - j, 106 - 44 * k * (.5 + j / 4) - 2 - j, 50 + 5 * math.sin(k * 6 + j) + 2 + j, 106 - 44 * k * (.5 + j / 4) + 2 + j), fill=C["grey"]) for j in range(4)]
    t < b and entra(im, placa("PANAMÁ, ENERO DE 1596", "ink", "gold"), t, cuando(12, "delante") - .1, 12, 14, -200); return im


son(ini(12), "ola", .5); son(cuando(12, "Y muere"), "apaga", 1.0)


def s_testamento(t):
    b, c = cuando(13, "Pero ha") - .1, cuando(13, "Para dejarlo") - .1; im = camarote().copy(); im = tinte(im, "ink", .25)
    if t < b: cara(im, DRA, 132, 64, t, None, "pena", 0); [pone(im, silueta(crio(paso=0), "slate"), t, ini(13) + .2 + .15 * k, x, 150) for k, x in enumerate((70, 316))]; t > ini(13) + .5 and [cruz(im, x, 150, 18, 6) for x in (70, 316)]; return im
    pone(im, G_(testamento12(), 1.35), t, b, 192, 96, dy=120)
    if t > c: entra(im, placa("TODO EN ORDEN", "ink", "gold", t=16), t, c, 84, 158, 0, 60)
    return im


son(ini(13) + .5, "tacha", .8); son(cuando(13, "Pero ha"), "papel", 1.1); son(cuando(13, "Para dejarlo"), "pluma", .9)


def s_sindisc(t):
    im = tinte(camarote(), "ink", .3); pega(im, pergamino((), 300, 104), 40, 38); a = cuando(14, "no haya") - .2; n = int(40 * cl((t - a) / 1.7)); y = 60; X = None
    for l, c in (("QUE NO HAYA", "ink"), ("NINGUNA DISCUSIÓN", "wine"), ("POR MIS COSAS", "ink")):
        x = 192 - ancho(l, 16) // 2; k = l[:max(0, n)]; texto(im, x, y, k, 16, c, None); X = (x + ancho(k, 16), y) if 0 < n < len(l) else X; n -= len(l); y += 25
    X and pega(im, pluma_(), X[0] - 2, X[1] - 26); return im


son(cuando(14, "no haya") - .1, "pluma", 1.0); son(cuando(14, "no haya") + .6, "pluma", .9)


def s_guardate(t):
    q = cl((t - ini(15) - .4) / .8); im = giro(t, "dusk", "navy", 3); B = bolsillo13(); p = G_(pergamino((("NINGUNA", "wine"), ("DISCUSIÓN", "wine")), 120, 60), 1); mira_(im, p, 192, 56 + 90 * q ** 2); c = B.crop((0, 8, B.width, B.height)); pega(im, c, 115, 110); return im


son(ini(15) + .9, "papel", .8); son(ini(15) + 1.25, "pop", .8)
P += [(9, 0, s_francis), (10, 0, s_draque), (11, 0, s_cadiz), (12, 0, s_muere), (13, 0, s_testamento), (14, 0, s_sindisc), (15, 0, s_guardate)]


# ============ 2. LA PRIMERA VÍCTIMA ============
def s_1915(t):
    b, c = cuando(16, "1915") - .1, cuando(16, "el campo") - .1
    if t < b: im = girc(t, "navy", "blue", v=12); q = cl((t - ini(16)) / (b - ini(16))); mira_(im, amplia(calendario("AÑO", str(1596 + int(319 * q ** 1.5)), 74), 2), 192, 98); return im
    im = maiz(t, "dia", True, True); entra(im, placa("1915", "ink", "gold", t=24), t, b, 250, 16, 140); entra(im, placa("ESTADOS UNIDOS", "ink", "gold", t=8), t, c + .6, 250, 52, 140); return im


[son(ini(16) + k * .1, "tic", .6) for k in range(20)]; son(cuando(16, "1915"), "zas", .7); son(cuando(16, "el campo"), "gaviota", .3)


def _mesac(im, y=170): d = lapiz(im); d.rectangle((-2, y, W, H), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((-2, y, W, y + 6), fill=C["tan"], outline=C["ink"])


def s_pareja(t):
    b, c, e = cuando(17, "Son un") - .1, cuando(17, "y una tal") - .1, cuando(17, "Le cuentan") - .1; im = cocina13("dia").copy()
    if t < e:
        cara(im, "viuda13", 262, 62, t, None, "normal", -1); k = sale(t - ini(17) - .1, .4); cara(im, "milo", 6 - 160 * (1 - k), 62, t, None, "pillo", 1, b=.6 * abs(math.sin(t * 8))); cara(im, "sudie", 108 - 260 * (1 - k), 62, t + 1, None, "pillo", 1); _mesac(im, 176)
        t > b and pone(im, placa("ABOGADO", "ink", "gold"), t, b, 66, 34, dy=-30); t > c and pone(im, placa("SUDIE", "ink", "gold"), t, c, 168, 34, dy=-30); return im
    cara(im, "viuda13", 250, 62, t, None, "sorpresa", -1); cara(im, "milo", 14, 62, t, None, "pillo", 1, b=.6 * abs(math.sin(t * 9))); _mesac(im, 176); pone(im, G_(mapates13(), 1.2), t, e + .1, 192, 128, dy=80); t > e + .5 and [destello(im, x, y, t + x) for x, y in ((150, 90), (236, 100), (228, 160))]; return im


son(ini(17) + .2, "campana", .5); [son(cuando(17, w), "pop", .7) for w in ("Son un", "y una tal")]; son(cuando(17, "Le cuentan"), "papel", 1.0); son(cuando(17, "tesoro"), "brillo", .7)


def s_6500(t):
    b = cuando(18, "seis mil") - .15; im = cocina13("dia").copy(); _mesac(im, 150); mira_(im, G_(lata13(t < b), 1.7), 104, 132); q = cl((t - b) / 1.2); t > b - .2 and vuelan(im, billete8(40, 20), t, b - .2, (110, 90), (400, 110), 10, .1, 50, .7); rotulin(im, 270, 40, 150, "LA VIUDA PONE", miles(6500 * q) + " $", "gold", 16); return im


son(ini(18), "cajon", .8); [son(cuando(18, "seis mil") + k * .15, "papel", .6) for k in range(7)]; son(fin(18) - .1, "moneda", .9)


def s_hijo(t):
    b, c = cuando(19, "Pero la") - .1, cuando(19, "Ha sido") - .1
    if t < b: im = cocina13("tarde").copy(); cara(im, "viuda13", 214, 66, t, None, "pena", -1); _mesac(im, 180); mira_(im, G_(lata13(False), 1.1), 110, 166); return im
    if t < c:
        im = cocina13("dia").copy(); cara(im, "viuda13", 4, 62, t, None, "normal", 1); k = sale(t - b, .4); cara(im, HA(0, False, "oscg"), 212 + 200 * (1 - k), 62, t, None, "pena", 0); _mesac(im, 186); t > cuando(19, "y arruinado") - .1 and pone(im, placa("0 $", "white", "red", t=16), t, cuando(19, "y arruinado") - .1, 272, 40, dy=-40); return im
    im = maiz(t, "dia", True, False, True); osc(im, 0, 128, 196, "pie", k=1.7, som=False, traje="oscg"); [mira_(im, gira(mata13("dia", 0, .9), 78 + 8 * j), 40 + 26 * j, 186) for j in range(2)]; pega(im, vaca13(int(t * 2) % 2 * 0, True, True, 2), 206, 110); t > c + .5 and dice(im, 262, 66, ("...",), 14, pensar=True, t=16); return im


son(ini(19), "tic", .6); son(cuando(19, "Pero la"), "paso", .7); son(cuando(19, "y arruinado"), "caida", .7); son(cuando(19, "Ha sido") + .5, "pop", .6)


@lru_cache(None)
def _placash():
    c = capa(64, 64); d = lapiz(c); P = [(32 + (28 if k % 2 == 0 else 13) * math.cos(-math.pi / 2 + k * math.pi / 5), 32 + (28 if k % 2 == 0 else 13) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]; d.polygon(P, fill=C["gold"], outline=C["ink"]); [d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["gold"], outline=C["ink"]) for x, y in P[::2]]; texto(c, 33, 29, "10", 8, "ink", None, True); return c


def s_oficios(t):
    b, c = cuando(20, "Ha sido") - .1, cuando(20, "Se llama") - .1
    if t < b:
        im = maiz(t, "dia", False, False, True); osc(im, 0, 96, 196, k=1.7, som=False, traje="oscg", pose="senala"); K = min(1, max(0, (t - ini(20) - .7) / .35)); s = gira(casa13(), -24 * K); mira_(im, s, 258, 140 + 18 * K); pega(im, placa("SE VENDE", "white", "red", t=8), 158, 176 - 48); K >= 1 and [(lapiz(im).ellipse((x + 6 * math.sin(t * 5 + x), 178 - 14 * ((t * .9 + x / 90) % 1), x + 10 + 6 * math.sin(t * 5 + x), 186 - 14 * ((t * .9 + x / 90) % 1)), fill=C["sand"])) for x in range(206, 320, 18)]; return im
    if t < c: im = maiz(t, "tarde", True, False, True); osc(im, 0, 128, 196, k=1.7, som=True, traje="oscg"); q = cl((t - b) / 1.0); mira_(im, _placash(), 250, 80 + 90 * max(0, (t - b - .5) / .4) ** 2 if t < b + .9 else 178); fig(im, "preso", 300 + 160 * q, 196, "anda", int(t * 9), k=1.5); return im
    im = girc(t, "gold", "orange"); cara(im, HA(0), 132, 76, t, None, "normal", 0); pone(im, placa("OSCAR HARTZELL", "ink", "gold", t=16), t, cuando(20, "Oscar") - .1, 192, 24, dy=-40); return im


son(ini(20) + .7, "caida", .8); son(ini(20) + 1.05, "golpe", .8); son(cuando(20, "Ha sido"), "pito", .5); son(cuando(20, "Ha sido") + .9, "tacha", .7); son(cuando(20, "Oscar"), "sello", .9)


def puno13(im, x, y, col="tan", som="brown"):
    """Puño en alto delante del hombro; (x, y) es el centro del puño."""
    d = lapiz(im); d.polygon([(x - 13, y + 14), (x + 13, y + 14), (x + 24, H), (x - 16, H)], fill=C[col], outline=C["ink"]); d.polygon([(x + 5, y + 15), (x + 12, y + 15), (x + 23, H), (x + 10, H)], fill=C[som]); d.rectangle((x - 13, y + 10, x + 13, y + 18), fill=C["cream"], outline=C["ink"]); d.rounded_rectangle((x - 15, y - 14, x + 15, y + 12), 6, fill=C["skin"], outline=C["ink"], width=2); [d.line((q, y - 11, q, y - 1), fill=C["skin3"], width=2) for q in (x - 7, x, x + 7)]; d.line((x - 11, y + 2, x + 8, y + 2), fill=C["skin3"], width=2)


def s_busca13(t):
    b, c = cuando(21, "Los encuentra") - .1, cuando(21, "¿Y sabes") - .1
    if t < b: im = maiz(t, "dia", True, False, True); q = (t - ini(21)) / (b - ini(21)); osc(im, 0, -30 + 330 * q, 198, "anda", int(t * 9), k=1.7); polvo9(im, t, "tan", 18, -40); t > cuando(21, "a los que") - .1 and dice(im, -10 + 330 * q, 30, ("¡LOS 6.500 $!",), 14, t=8) if q < .62 else None; return im
    im = pared("pine", "green").copy(); cara(im, "milo", 8, 72, t, None, "sorpresa" if t < c else "pillo", 1); cara(im, "sudie", 104, 72, t + 1, None, "sorpresa" if t < c else "pillo", 1); cara(im, HA(0), 250, 72, t, None, "firme", -1); puno13(im, 246, 128 + 8 * math.sin(t * 16) * (t < c)); return tiembla(im, t, b, 5)


pasos(ini(21), cuando(21, "Los encuentra"), .2, .8); son(cuando(21, "Los encuentra"), "golpe", 1.0)


def s_trabajo(t): im = pared("pine", "green").copy(); cara(im, "milo", 8, 72, t, None, "pillo", 1); cara(im, "sudie", 104, 72, t + 1, None, "pillo", 1); cara(im, HA(0), 250, 72, t, None, "sorpresa", 0); k = sale(t - ini(22), .4); mira_(im, G_(maletin(), 1.4), 150 + 110 * k, 176); entra(im, placa("CONTRATADO", "white", "green", t=16), t, ini(22) + .5, 200, 30, 0, -50); return im


son(ini(22) + .1, "zas", .7); son(ini(22) + .5, "campana", .8)


def s_atlantico(t):
    b, c = cuando(23, "Porque") - .1, cuando(23, "Se van") - .1
    if t < c: im = giro(t, "orange", "peach", 4); cara(im, HA(0), 40, 72, t, None, "normal" if t < b else "pillo", 1); mira_(im, G_(maletin(), 1.5), 280, 146); t > b and [destello(im, x, y, t + x) for x, y in ((250, 90), (310, 100), (286, 76))]; t > b and dice(im, 176, 26, ("¡MILLONES!",), 14, t=16); return im
    im = mapa_atlantico().copy(); q = cl((t - c) / 3.6); p = ruta(im, [(118, 92), (170, 78), (230, 72), (296, 74)], q); s = G_(barco(), .34); pega(im, s, p[0] - s.width // 2, p[1] - s.height + 4 + int(2 * math.sin(t * 4))); pega(im, pin("red"), 292, 52); pega(im, placa("LONDRES", "ink", "gold"), 306, 36); return im


son(cuando(23, "Porque"), "brillo", .7); son(cuando(23, "Se van"), "humo", .8); son(cuando(23, "Se van") + .3, "ola", .7)


def s_bombilla(t):
    b = cuando(24, "se da") - .1; im = londres(t).copy(); cara(im, HA(0), 132, 74, t, None, "normal" if t < b else "sorpresa", 0 if t > b else (1 if int(t) % 2 else -1)); t > b - .5 and mira_(im, G_(bombilla(t > b), 1.2), 192, 28); t > b and [destello(im, x, y, t + x) for x, y in ((160, 24), (226, 22), (192, 8))]; t > cuando(24, "timo") - .15 and pone(im, placa("UN TIMO", "white", "red", t=16), t, cuando(24, "timo") - .15, 310, 60, dy=-40); return im


son(ini(24), "campana", .5); son(cuando(24, "se da"), "foco", 1.0); son(cuando(24, "timo"), "golpe", .8)


def s_negocio13(t):
    b = cuando(25, "Él se") - .1; im = londres(t).copy()
    if t < b: fig(im, "bom13", 90, 198, k=1.5); flecha(im, 300, 60, 120, 60, "red"); pega(im, placa("A CASA", "white", "red", t=16), 158, 28); osc(im, 0, 230, 200, "pie", izq=True, k=1.7); return im
    cara(im, HA(0), 132, 74, t, None, "pillo", 0); r = sale(t - b, .4); [texto(im, 192 + int(sx * 92 * r) - 8, 100 - int(60 * r * (1 - abs(sx) * .3)) + int(4 * math.sin(t * 4 + sx * 3)), "$", 24, "gold", sombra="ink") for sx in (-1, -.55, .55, 1)]; return im


son(ini(25), "zas", .5); son(cuando(25, "Él se"), "moneda", 1.1); son(cuando(25, "Él se") + .2, "moneda", .8)
P += [(16, 0, s_1915), (17, 0, s_pareja), (18, 0, s_6500), (19, 0, s_hijo), (20, 0, s_oficios), (21, 0, s_busca13), (22, 0, s_trabajo), (23, 0, s_atlantico), (24, 0, s_bombilla), (25, 0, s_negocio13)]


# ============ 3. UNA VALLA ALREDEDOR DE IOWA ============
@lru_cache(None)
def heredero13(q=None):
    """El retrato del último heredero: nadie lo ha visto."""
    c = capa(124, 150); d = lapiz(c); d.rectangle((2, 2, 121, 147), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((9, 9, 114, 140), fill=C["wine"], outline=C["ink"], width=2); s = silueta(DRA() if q is None else q, "ink"); s = G_(s, .86); m = capa(124, 150); m.alpha_composite(s, (62 - s.width // 2, max(10, 139 - s.height))); a = np.array(m); a[140:] = 0; a[:, :10] = 0; a[:, 114:] = 0; c.alpha_composite(Image.fromarray(a)); texto(c, 62, 66, "?", 24, "gold", None, True); return c


def s_noticias(t):
    b = cuando(26, "Ha encontrado") - .1; im = londres(t).copy()
    if t < b: cara(im, HA(0), 132, 74, t, None, "pillo", 0); [mira_(im, gira(telegrama5(("BUENAS", "NOTICIAS"), "LONDRES", 132, 88), s * 8 + 3 * math.sin(t * 5 + s)), 192 + s * 122, 78) for s in (-1, 1)]; return im
    im = pared().copy(); cara(im, HA(0), 24, 74, t, None, "pillo", 1); pone(im, heredero13(), t, b, 278, 88); pone(im, placa("EL ÚLTIMO HEREDERO", "ink", "gold"), t, cuando(26, "al último") - .1, 278, 174, dy=30); return im


son(ini(26), "tecla", .8); son(ini(26) + .25, "tecla", .8); son(ini(26) + .5, "bip", .6); son(cuando(26, "Ha encontrado"), "golpe", .7)


def s_cedido(t):
    b = cuando(27, "A él") - .1; im = pared().copy(); pega(im, heredero13(), 216, 13); cara(im, HA(0), 24, 74, t, None, "pillo", 1 if t < b else 0, t > fin(27) - .1); q = sale(t - ini(27) - .2, .7); mira_(im, cesion13(), 278 - 84 * q, 100 + 24 * q); entra(im, placa("QUÉ CASUALIDAD", "white", "red", t=8), t, b + .15, 28, 30, 0, -50); return im


son(ini(27) + .2, "papel", 1.0); son(cuando(27, "A él"), "pop", .8)


_LEJ = lambda t: girc(t, "sky", "blue", v=3)


def s_iowa1(t):
    a, b, c, e = cuando(28, "Pues les") - .1, cuando(28, "Coged") - .1, cuando(28, "Todas") - .1, cuando(28, "Las vacas") - .1
    if t < b: im = sala13(t); cara(im, HA(0), 132, 20, t, None, "pillo", 0, b=.6 * abs(math.sin(t * 9)) if t > a else 0); atril13(im); publico13(im, t, 150, 7, 0); return im
    im = _LEJ(t); n = 0 if t < c else 1 if t < e else 2 if t < e + .4 else 3; mira_(im, iowa13(n), 192, 100 + int(3 * math.sin(t * 1.6))); t < c and pone(im, placa("IOWA", "ink", "gold", t=24), t, b + .1, 192, 88); return im


son(cuando(28, "Coged"), "golpe", .7); son(cuando(28, "Todas"), "pop", .9); son(cuando(28, "Las vacas"), "pop", .9); son(cuando(28, "Las vacas") + .4, "pop", .8)


def s_iowa2(t):
    b, c, e, f = cuando(29, "los trenes") - .1, cuando(29, "y las ciudades") - .1, cuando(29, "Le pongo") - .1, cuando(29, "Y me") - .1; im = _LEJ(t); n = 4 if t < b else 5 if t < c else 6; v = round(cl((t - e) / (f - e - .1)), 2) if t > e else 0; y = 100 + int(3 * math.sin(t * 1.6)); g = cuando(29, "Lo compro") - .1
    mira_(im, iowa13(n, v), 172, y); g < t < e and pone(im, placa("¡COMPRADO!", "white", "red", t=16), t, g, 172, 34, dy=-40)
    if t > e: q = cl((t - e) / 1.0); pega(im, vaca13(int(t * 6) if q < 1 else 0, True, True, 1), 400 - 88 * q, 120)
    if t > f: dice(im, 330, 92, ("MU.",), 12, t=8); pone(im, G_(fajo(5), 1.2), t, f, 40, 168)
    return im


[son(cuando(29, w), "pop", .9) for w in ("Los bancos", "los trenes", "y las ciudades")]; son(cuando(29, "Lo compro"), "sello", 1.0); [son(cuando(29, "Le pongo") + k * .15, "tacha", .5) for k in range(10)]; son(cuando(29, "Y me"), "moneda", .9)


@lru_cache(None)
def _sentencia():
    c = capa(230, 176); d = lapiz(c); d.rectangle((2, 2, 227, 173), fill=C["cream"], outline=C["ink"], width=2); texto(c, 115, 12, "SENTENCIA", 16, "ink", None, True); texto(c, 115, 34, "APELACIÓN, 1934", 8, "slate", None, True); d = lapiz(c); r = random.Random(3); [d.line((16, y, 214 - r.randint(0, 40), y), fill=C["grey"], width=2) for y in (52, 62, 72, 82, 132, 142, 152, 162)]; d.rectangle((12, 92, 217, 122), fill=C["gold"]); texto(c, 115, 96, "«...PONER UNA VALLA", 8, "wine", None, True); texto(c, 115, 110, "ALREDEDOR...»", 8, "wine", None, True); return c


def s_nobroma(t):
    b = cuando(30, "Lo de") - .1; im = pared("choco", "brown").copy(); presentador(im, 6, 84, t, 30, "firme", 1); pone(im, _sentencia(), t, ini(30) + .1, 256, 92, dy=120)
    if t > b: q = sale(t - b, .5); mira_(im, amplia(lupa(), 2), 330 - 70 * q, 176 - 56 * q)
    return im


son(ini(30) + .1, "papel", 1.0); son(cuando(30, "Lo de"), "zas", .6); son(cuando(30, "sentencia"), "maza", .8)


def s_pormil(t):
    b = cuando(31, "recibirás") - .15; im = sala13(t); im = tinte(im, "ink", .2); q = cl((t - ini(31) - .3) / .8); on = q >= 1 and t < b + 1; q < 1 and mira_(im, billete8(48, 24), 0 + 64 * q, 142); pega(im, multi13(int(t * 10) % 4 if on else 0, on), 54, 56)
    if t > b: k = sale(t - b, .6); c = capa(170, 90); s = G_(fajo(5), 1.0); [c.alpha_composite(s, (20 + 40 * j - 10 * (i % 2), 58 - 18 * i)) for i in range(3) for j in range(4 - i)]; pega(im, c, 206 + 180 * (1 - k), 104); pone(im, placa("X 1.000", "white", "red", t=24), t, b + .1, 286, 48, dy=-60)
    d = lapiz(im); q < 1 and texto(im, 10, 108, "1 $", 16, "gold"); return im


son(ini(31) + .2, "papel", .8); son(ini(31) + 1.1, "engranaje", .9); son(cuando(31, "recibirás"), "sello", 1.0); [son(cuando(31, "recibirás") + .1 + k * .1, "moneda", .6) for k in range(6)]


def s_cuenta13(t): b = cuando(32, "Veintidós") - .1; im = pizarra().copy(); presentador(im, 262, 84, t, 32, "pillo", -1); texto(im, 26, 40, "DRAKE:", 16, "white", None); t > b and texto(im, 26, 66, "22.500"[:1 + int((t - b) * 9)], 24, "gold", None); t > cuando(32, "millones") - .1 and texto(im, 26, 98, "MILLONES $", 16, "gold", None); cuenta(im); return im


son(ini(32), "tecla", .6); [son(cuando(32, "Veintidós") + k * .15, "pluma", .6) for k in range(5)]


def s_once(t):
    b = cuando(33, "sumaba") - .1; im = girc(t, "gold", "orange", v=3); k = cl((t - ini(33) - .3) / 2.0); s = G_(monton("oro", max(.15, round(k, 1))), 1.5); mira_(im, s, 192, 200 - s.height // 2)
    [pega(im, G_(edificio("banco"), .8), x, 104) for x in (4, 288)]; t > cuando(33, "todo el oro") - .1 and entra(im, placa("TODO EL ORO DEL MUNDO", "ink", "gold", t=8), t, cuando(33, "todo el oro") - .1, 106, 14, 0, -40); t > b and rotulin(im, 192, 34, 240, "BANCOS Y GOBIERNOS", "11.000 MILL. $", "gold", 16); return im


[son(cuando(33, "todo el oro") + k * .16, "moneda", .5) for k in range(9)]; son(cuando(33, "sumaba"), "sello", .8)


@lru_cache(None)
def _lin(n):
    c = capa(74, 50); s = lingote11(); [pega(c, s, 2 + 23 * j + 12 * i, 38 - 11 * i) for i in range(3) for j in range(3 - i) if i * 3 + j < n]; return c


def s_doble(t):
    b = cuando(34, "era el doble") - .1; im = girc(t, "dusk", "navy", v=2); k = -.35 + 1.25 * sale(t - b, .5) if t > b else -.35; balanza(im, 192, 60, k, (_lin(3),), (_lin(9),)); pega(im, placa("EL MUNDO", "ink", "white", t=8), 24, 26); pega(im, placa("DRAKE", "ink", "gold", t=16), 290, 8); t > cuando(34, "doble") - .1 and pone(im, placa("X 2", "white", "red", t=24), t, cuando(34, "doble") - .1, 192, 30, dy=-40); cuenta(im, 176); return im


son(ini(34), "moneda", .6); son(cuando(34, "era el doble"), "golpe", 1.0)


def s_30mil(t):
    q = cl((t - ini(35)) / 2.0); im = girc(t, "wine", "choco", v=3); s = G_(lingote11(), 1.6); n = int(39 * q); f = [(j, i) for i in range(6) for j in range(9 - i)]
    for m, (j, i) in enumerate(f[:n]): pega(im, s, 24 + j * 38 + i * 19, 168 - 16 * i)
    rotulin(im, 192, 12, 250, "EN LINGOTES, MÁS DE", miles(30000 * q) + " TON.", "gold", 16); cuenta(im, 54); return im


[son(ini(35) + k * .13, "tacha", .5) for k in range(16)]


def s_hunde(t):
    b = cuando(36, "De madera") - .1; im = alta_mar(t, "dia", 138); d = max(0, t - b - .1); s = G_(velero(), .95); h = s.height; y = 154 - h + 4 * min(3, int((t - ini(36)) * 3)) + 150 * cl(d / 1.0) ** 1.5; s = gira(s, 14 * cl(d / .8)); c = capa(W, H); pega(c, s, 192 - s.width // 2, y); [pega(c, lingote11(), 136 + 22 * j, y + h - 38 - 6 * (j % 2)) for j in range(min(4, int((t - ini(36)) * 4))) if d <= 0]; a = np.array(c); a[156:] = 0; im.alpha_composite(Image.fromarray(a)); e = lapiz(im); e.rectangle((0, 156, W, H), fill=C["blue"]); olas(im, 156, t, "blue", "sky", 9)
    for j in range(3):
        q = (t - ini(36) - .25 * j) / .3
        if 0 < q < 1: mira_(im, lingote11(), 146 + 22 * j, -10 + 140 * q)
    if d > .9: [e.ellipse((192 + 9 * math.sin(k * 2.4 + t) + (k - 3) * 9 - r, 158 - (t * 16 + k * 5) % 22 - r, 192 + 9 * math.sin(k * 2.4 + t) + (k - 3) * 9 + r, 158 - (t * 16 + k * 5) % 22 + r), outline=C["white"]) for k, r in enumerate((3, 5, 2, 4, 3, 5, 2))]; dice(im, 214, 100, ("BLUP",), 14, t=8)
    return im


[son(ini(36) + .3 + .25 * k, "golpe", .7) for k in range(3)]; son(cuando(36, "De madera") + .2, "chapuzon", .8); son(cuando(36, "De madera") + .9, "burbujas", 1.0)
P += [(26, 0, s_noticias), (27, 0, s_cedido), (28, 0, s_iowa1), (29, 0, s_iowa2), (30, 0, s_nobroma), (31, 0, s_pormil), (32, 0, s_cuenta13), (33, 0, s_once), (34, 0, s_doble), (35, 0, s_30mil), (36, 0, s_hunde)]


# ============ 4. EL DONATIVO ============
def s_truco(t):
    a, b, c, e = cuando(37, "Hartzell") - .1, cuando(37, "No pedía") - .1, cuando(37, "Pedía") - .1, cuando(37, "donativos") - .15; im = giro(t, "green", "pine", 4); presentador(im, 6, 84, t, 37, "firme" if t < c else "pillo", 1); d = lapiz(im)
    if t < a: s = G_(libro("LEY", "red", 62, 82), 1.3); mira_(im, s, 262, 96); return im
    for k, (s, x0) in enumerate((("ACCIONES", a), ("PRÉSTAMOS", b))):
        if t > x0: pone(im, placa(s, "ink", "white", t=16), t, x0, 262, 44 + 40 * k); q = cl((t - x0 - .45) / .2); d = lapiz(im); w = ancho(s, 16) + 16; q and d.line((262 - w // 2, 44 + 40 * k, 262 - w // 2 + w * q, 44 + 40 * k), fill=C["red"], width=5)
    t > e and pone(im, placa("DONATIVOS", "ink", "gold", t=16), t, e, 262, 132); t > e and [destello(im, x, y, t + x) for x, y in ((184, 116), (344, 120), (330, 150))]; return im


son(ini(37), "zas", .6); [(son(cuando(37, w), "pop", .8), son(cuando(37, w) + .45, "tacha", .9)) for w in ("Hartzell", "No pedía")]; son(cuando(37, "donativos"), "campana", .9)


def s_recibo13(t): im = mesa13().copy(); q = sale(t - ini(38) - .3, .7); mira_(im, gira(G_(recibo13(), 1.35), -2), 192, 94); mira_(im, amplia(lupa(), 3), 110 + 200 * q, 96 + 34 * q); return im


son(ini(38), "papel", 1.0); son(cuando(38, "recibo"), "brillo", .6)


def s_estado(t):
    b = cuando(39, "el Estado") - .1; im = oficina9().copy(); cara(im, "expe", 20, 72, t, None, "normal" if t < b else "firme", 1, b=.6 * abs(math.sin(t * 9)) if t > b else 0); mesa11(im, 0, 176)
    pone(im, accion9(120, 76), t, cuando(39, "te vende") - .1, 268, 88); t > b and [pone(im, placa(s, "ink", "white", t=8), t, b + .3 * k, x, y) for k, (s, x, y) in enumerate((("¿QUÉ?", 190, 44), ("¿CÓMO?", 336, 44), ("¿CUÁNTO?", 200, 140)))]; return im


son(cuando(39, "te vende"), "papel", .8); [son(cuando(39, "el Estado") + .3 * k, "pop", .7) for k in range(3)]


def s_regalar(t):
    b = cuando(40, "es tuyo") - .1; im = oficina9().copy(); cara(im, "expe", 20, 72, t, None, "normal" if t < b else "sorpresa", 1); mesa11(im, 0, 176); q = cl((t - ini(40) - .2) / (fin(40) - ini(40))); x = 200 + 230 * q; y = 86 + 12 * math.sin(t * 5)
    k = sale(t - ini(40) - .3, .3) if t > ini(40) + .3 else 0; hx = 130 + 40 * k; brazo13(im, [(60, 206), (hx - 12, 128)], "brown", "choco")
    s = billete8(76, 38); mira_(im, gira(s, 8 * math.sin(t * 6)), x, y); e = lapiz(im); e.line((x + 24, y - 16, x + 34 + 5 * math.sin(t * 14), y - 34), fill=C["skin"], width=5); e.ellipse((x + 29 + 5 * math.sin(t * 14), y - 42, x + 39 + 5 * math.sin(t * 14), y - 32), fill=C["white"], outline=C["ink"]); t < b + .3 and dice(im, int(min(x - 30, 300)), int(y - 66), ("¡ADIÓS!",), 14, t=8); return im


son(ini(40) + .3, "zas", .8); son(ini(40) + .6, "viva", .3); son(cuando(40, "es tuyo"), "pop", .6)


def s_reunion(t):
    b = cuando(41, "Y vieron") - .1; im = sala13(t); q = ("expe", "alca", "guar0", "barn"); g = "firme" if t < b else "pena"; [cara(im, x, 6 + 86 * k, 40, t + k, None, g, (1, 1, -1, -1)[k] if t < b else 0, b=.5 * abs(math.sin(t * 8 + k * 2)) if t < b and k == int(t) % 4 else 0) for k, x in enumerate(q)]; mesa11(im, 0, 148); mira_(im, G_(recibo13(), .5), 192, 158)
    pega(im, placa("MINNESOTA", "white", "blue"), 40, 16); pega(im, placa("IOWA", "white", "wine"), 270, 16); return im


son(ini(41), "golpe", .5); son(cuando(41, "para pararlo"), "maza", .7); son(cuando(41, "Y vieron"), "caida", .6)


@lru_cache(None)
def _hacienda():
    im = Image.new("RGBA", (W, H), C["grey"]); d = lapiz(im); [d.rectangle((x, y, x + 47, y + 23), outline=C["slate"]) for y in range(0, H, 24) for x in range(-24 * (y // 24 % 2), W, 48)]; d.rectangle((160, 34, 360, 150), fill=C["choco"], outline=C["ink"], width=3); d.rectangle((168, 60, 352, 142), fill=C["navy"], outline=C["ink"], width=2); d.rectangle((164, 38, 356, 58), fill=C["ink"], outline=C["gold"]); texto(im, 260, 45, "IMPUESTOS", 8, "gold", None, True); d.rectangle((150, 148, 370, 160), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((158, 160, 362, H), fill=C["brown"], outline=C["ink"], width=2); return im


def s_hacienda(t):
    b = cuando(42, "Hacienda") - .1; im = _hacienda().copy(); v = Image.new("RGBA", (W, H), C["navy"]); cara(v, "nota", 200, 44, t, None, "firme", -1); im.paste(v.crop((170, 62, 351, 141)).convert("RGB"), (170, 62)); k = min(1, rebote(t - cuando(42, "que no") + .15, .45)) if t > cuando(42, "que no") - .15 else 0
    if k: h = int(80 * k); d = lapiz(im); [d.rectangle((170, 62 + y, 350, min(62 + h, 62 + y + 9)), fill=C["slate"], outline=C["coal"]) for y in range(0, h, 10)]; k >= 1 and texto(im, 260, 92, "NO", 24, "red", centro=True, sombra="ink")
    d = lapiz(im); d.rectangle((150, 148, 370, 160), fill=C["tan"], outline=C["ink"], width=2); cara(im, "gr0", 10, 72, t, None, "normal" if t < b else "pena", 1); mira_(im, G_(recibo13(), .5), 168, 122 + (0 if t < b else 6)); return im


son(ini(42) + .3, "papel", .8); son(cuando(42, "que no") - .1, "cerrojo", 1.0); son(cuando(42, "que no") + .2, "golpe", 1.0)


@lru_cache(None)
def _billpato(k=0):
    s = billete8(30, 15); c = capa(52, 40); c.alpha_composite(s, (10, 16)); d = lapiz(c); y = (-10, 2, 10)[k % 3]; d.polygon([(18, 20), (30, 20), (22, 20 + y), (12, 20 + y)], fill=C["mint"], outline=C["ink"]); d.ellipse((38, 10, 48, 20), fill=C["green"], outline=C["ink"]); d.polygon([(47, 13), (52, 16), (47, 18)], fill=C["orange"]); d.point((44, 14), fill=C["white"]); return c


def s_2500(t):
    b, c = cuando(43, "Hartzell") - .1, cuando(43, "Para abogados") - .1
    if t < b: im = girc(t, "green", "pine", v=3); s = G_(saco8(), 1.2); mira_(im, s, 192, 110); texto(im, 270, 70, "?", 24, "gold", sombra="ink"); return im
    im = mapa_atlantico().copy(); pega(im, placa("2.500 $ POR SEMANA", "ink", "gold", t=16), 48, 16); [pega(im, _billpato(int(t * 8 + k)), x - 26, 96 + 9 * (k % 3) - 24 * math.sin(((x - 60) / 250) * math.pi) + 4 * math.sin(t * 4 + k)) for k in range(9) for x in [60 + ((t * 70 + k * 36) % 324)] if x < 310]; pega(im, pin("red"), 296, 52); t > c and (pone(im, placa("ABOGADOS", "ink", "white"), t, c, 130, 178), pone(im, placa("EXPERTOS", "ink", "white"), t, cuando(43, "y expertos") - .1, 250, 178)); return im


son(cuando(43, "Hartzell"), "papel", .8); [son(cuando(43, "necesitaba") + k * .35, "papel", .4) for k in range(10)]; son(cuando(43, "Para abogados"), "pop", .7); son(cuando(43, "y expertos"), "pop", .7)


@lru_cache(None)
def _pisolujo():
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.line((x, 0, x, 150), fill=C["choco"]) for x in range(16, W, 32)]; d.rectangle((0, 150, W, H), fill=C["brown"]); d.line((0, 150, W, 150), fill=C["gold"], width=2); d.ellipse((60, 160, 330, 210), fill=C["red"], outline=C["gold"], width=3); v = degradado([(0, "slate"), (80, "ice")], 90, 86).copy(); pega(v, sanpablo("slate", "grey", 80), 16, 20); d.rectangle((250, 22, 350, 118), fill=C["gold"], outline=C["ink"], width=2); im.alpha_composite(v, (255, 27)); d = lapiz(im); d.line((300, 27, 300, 113), fill=C["gold"], width=3); pega(im, lampara8(), 24, 60); pega(im, G_(sofa8("blue", "sky"), 1.4), 80, 104); return im


def s_sastre(t):
    b, c, e, f = (cuando(44, w) - .1 for w in ("Trajes", "Piso", "Coche", "Clases"))
    if t < c: im = sastre13().copy(); cara(im, HA(1), 214, 62, t, None, "pillo", 0); cara(im, "sast", 20, 72, t, None, "pillo", 1); d = lapiz(im); P = [(120, 150), (160, 132 + 6 * math.sin(t * 4)), (236, 150)]; d.line(P, fill=C["gold"], width=4); t < b and pega(im, placa("EXPERTO", "ink", "gold", t=16), 24, 30); t > b and entra(im, placa("TRAJES A MEDIDA", "ink", "gold"), t, b, 130, 14, 0, -40); return im
    if t < e: im = _pisolujo().copy(); osc(im, 1, 146, 158, "sentado", k=1.5); entra(im, placa("PISO DE LUJO", "ink", "gold"), t, c, 20, 16, 0, -40); return im
    if t < f: im = picc13(t); q = cl((t - e) / 1.6); a = G_(coche11(int(t * 12) % 4), 1.5); pega(im, a, -170 + 330 * q, 196 - a.height); entra(im, placa("COCHE CON CHÓFER", "ink", "gold"), t, e, 20, 16, 0, -40); return im
    im = pared("navy", "blue").copy(); cara(im, "nota", 6, 72, t, None, "firme", 1); cara(im, HA(1), 230, 72, t, None, "normal", -1, b=.8 * abs(math.sin(t * 7))); pega(im, bocadillo(126, 30, 100), 170, 14); texto(im, 176 + 58, 26, "JAU DU YU DU", 8, "ink", None, True); return im


son(cuando(44, "Trajes"), "zas", .5); son(cuando(44, "Piso"), "foco", .7); son(cuando(44, "Coche"), "pito", .5); son(cuando(44, "Clases"), "campana", .6)


def s_paseo(t):
    b = cuando(45, "con un") - .1; im = picc13(t); u = t - ini(45); r = [(k, 40 + 52 * k) for k in range(12)]; pega(im, bus13(int(t * 8)), 420 - 90 * u, 86)
    [fig(im, figura("bom13", "anda", int(t * 7 + k), True), ((x - u * 46) % 560) - 60, 188, k=1.35) for k, x in r]; osc(im, 1, 130 + 26 * u, 206, "anda", int(t * 7), k=1.9); t > b and (flecha(im, 130 + 26 * u + 70, 40, 130 + 26 * u + 36, 64, "red")); return im


son(ini(45), "pito", .4); pasos(ini(45), fin(45), .24, .5); son(cuando(45, "con un"), "pop", .9)
P += [(37, 0, s_truco), (38, 0, s_recibo13), (39, 0, s_estado), (40, 0, s_regalar), (41, 0, s_reunion), (42, 0, s_hacienda), (43, 0, s_2500), (44, 0, s_sastre), (45, 0, s_paseo)]


# ============ 5. EL PUEBLO QUE ESPERABA ============
def s_adrian(t):
    im = adrian13(t); [fig(im, iow(k, "anda", int(t * 6 + k), k % 2 == 1), ((x + (t - ini(46)) * v) % 440) - 28, 196, k=1.15) for k, x, v in ((0, 40, 16), (4, 180, -14), (6, 300, 18), (1, 380, -12))]; entra(im, placa("ADRIAN, MINNESOTA", "ink", "gold", t=16), t, cuando(46, "Adrian") - .1, 96, 32, 300); entra(im, placa("MAYO DE 1929", "ink", "gold"), t, ini(46), 262, 10, 140); return im


son(ini(46) + .1, "campana", .7); son(cuando(46, "Adrian"), "campana", .5)


def s_1500(t):
    b = cuando(47, "Allí") - .1; im = adrian13(t); gente13(im, t, 372, 192, 15, 25, k=1.15, bote=1); gente13(im, t + .4, 380, 212, 15, 26, 5, k=1.3, bote=1)
    v = int(1500 * cl((t - cuando(47, "más de") + .1) / .9)); t > cuando(47, "más de") - .2 and rotulin(im, 192, 30, 210, "HAN PUESTO DINERO", f"+{miles(v)}", "gold", 16); return im


[son(cuando(47, "más de") + .1 * k, "tic", .6) for k in range(9)]


def s_7000(t):
    im = girc(t, "gold", "orange", v=4); q = cl((t - ini(48) - .2) / .8); mira_(im, dolar11(1, "1"), 74, 98); flecha(im, 128, 98, 128 + 40 * max(.35, q), 98, "red", 6); pone(im, placa("7.000 $", "ink", "gold", t=24), t, ini(48) + .1, 276, 98); q >= 1 and [mira_(im, fajo(5), 206 + 34 * k, 150) for k in range(5)]; return im


son(ini(48) + .2, "sello", .9); [son(ini(48) + 1.0 + .08 * k, "moneda", .5) for k in range(5)]


def s_zachman(t):
    b, c = cuando(49, "está") - .1, cuando(49, "Dice") - .1; im = nave13().copy(); cara(im, cura, 132, 72, t, None, "normal" if t < b else "pena", (1 if int(t * .8) % 2 else -1) if t > b else 0); entra(im, placa("PADRE ZACHMAN", "ink", "gold"), t, cuando(49, "Zachman") - .2, 14, 12, -140)
    t > cuando(49, "banco") - .1 and [pone(im, placa("LIBRE", "white", "red"), t, cuando(49, "banco") - .1 + .1 * k, x, y) for k, (x, y) in enumerate(((54, 124), (330, 124), (40, 152), (344, 152)))]; return im


son(ini(49), "campana", .5); [son(cuando(49, "banco") + .1 * k, "sello", .5) for k in range(4)]


def _porche(t, n=4): im = porche13(t); [fig(im, iow(k, "pie", 0, x > 180), x, 180, k=1.25) for k, x in list(zip((0, 1, 6, 4), (128, 156, 212, 238)))[:n]]; return im


_SUE = (("tejado", 128, 74), ("vestido", 160, 40), ("tractor", 214, 76), ("zapatos", 262, 40))


def s_grupos(t):
    b = cuando(50, "«Se juntan") - .1
    if t < b: im = nave13().copy(); cara(im, cura, 132, 72, t, None, "pena", 0, b=.6 * abs(math.sin(t * 9)) if t < ini(50) + 1 else 0); return im
    im = _porche(t); c = cuando(50, "y hablan") - .1
    for k, (q, x, y) in enumerate(_SUE): t > c + .22 * k and salta(im, sueno13(q), t, c + .22 * k, x, y - 14 + 2 * math.sin(t * 2 + k))
    return im


[son(cuando(50, "y hablan") + .22 * k, "pop", .5) for k in range(4)]


def s_deudas(t):
    b = cuando(51, "por las deudas") - .1; im = maiz(t, "gris", True, False, True); fig(im, iow(0), 214, 194, k=1.4); fig(im, iow(1, izq=True), 246, 194, k=1.4); pone(im, cartel("EMBARGO", 16), t, cuando(51, "perder") - .1, 96, 150, dy=60); return im


son(cuando(51, "perder"), "golpe", .7)


def s_otracosa(t):
    b = cuando(52, "se podía") - .1; im = _porche(t); [salta(im, sueno13(q), t, b + .25 * k, x, y - 14 + 2 * math.sin(t * 2 + k)) for k, (q, x, y) in enumerate(_SUE)]; return im


[son(cuando(52, "se podía") + .25 * k, "brillo", .35) for k in range(4)]


def s_ganso(t):
    b, c = cuando(53, "Uno propuso") - .1, cuando(53, "y poner") - .1
    if t < b: im = hemeroteca12().copy(); im = tinte(im, "ink", .25); [mira_(im, gira(prensa8((s,), 120, 92, "THE NEWS"), 6 * (k - 1) + 3 * math.sin(t * 16 + k)), 70 + 122 * k, 96) for k, s in enumerate(("JA JA", "JO JO", "JE JE"))]; return im
    im = girc(t, "wine", "red", v=3); mira_(im, sello13(), 192, 100); u = cl((t - cuando(53, "del escudo")) / 1.1)
    if t < c: mira_(im, aguila13(u > 0), 192 - 230 * u ** 1.4, 100 + (4 * abs(math.sin(t * 9)) if u > 0 else 0))
    else: k = sale(t - c, .5); pega(im, ganso13(), 150 + 220 * (1 - k), 52 - 3 * abs(math.sin(t * 5)) * (k < 1)); k >= 1 and [destello(im, x, y, t + x) for x, y in ((120, 40), (264, 44), (192, 18))]
    return im


[son(ini(53) + .2 + .3 * k, "papel", .7) for k in range(3)]; son(cuando(53, "del escudo"), "zas", .7); pasos(cuando(53, "y poner"), cuando(53, "y poner") + .6, .15, .7); son(cuando(53, "ganso"), "viva", .4)


def _despl(t, e=2, gesto="pillo", b=None, mira=1): im = _pisolujo().copy(); cara(im, HA(e), 40, 72, t, None, gesto, mira, b=b); return im


def s_alfiler(t):
    b, c = cuando(54, "a los que") - .1, cuando(54, "cabezas") - .15
    if t < c: im = _pisolujo().copy(); mesa11(im, 0, 170); cara(im, HA(2), 20, 56, t, None, "pillo", 1); mesa11(im, 0, 176); mira_(im, carta10(("QUERIDOS", "AMIGOS:"), 5, 130, 116), 270, 112); q = (t * 1.1) % 1; pega(im, pluma_(), 216 + 90 * q, 70 + 12 * (int(t * 1.1) % 4)); return im
    im = girc(t, "blue", "navy", v=3); mira_(im, alfiletero13(), 192, 170); [pega(im, cabeza_alf(k, k != 2), 76 + 48 * k + (2 * math.sin(t * 24 + k)), 66 + 10 * abs(k - 2) - 60 * (1 - sale(t - c - .1 * k, .25))) for k in range(5) if t > c + .1 * k]; pega(im, placa("CABEZAS DE ALFILER", "ink", "gold", t=16), 48, 22); return im


son(ini(54) + .5, "pluma", .8); son(cuando(54, "carta"), "pluma", .8); [son(cuando(54, "cabezas") + .1 * k, "tacha", .8) for k in range(5)]


def s_cuatro(t):
    b = cuando(55, "por cuatro") - .1; im = _despl(t, 2, "firme" if t < b else "pillo", .6 * abs(math.sin(t * 9))); t > b and [mira_(im, billete8(60, 30), 262 + 6 * k, 60 + 32 * k) for k in range(min(4, 1 + int((t - b) * 4)))]; return im


[son(cuando(55, "por cuatro") + .25 * k, "papel", .8) for k in range(4)]


def s_deellos(t):
    im = _porche(t); k = 1 - cl((t - ini(56) - .9) / 1.1); s = sueno13("zapatos"); q, x, y = _SUE[3]; se_borra(im, s, int(x - s.width // 2), int(y - 14 - s.height // 2), round(k, 2)); return im


P += [(46, 0, s_adrian), (47, 0, s_1500), (48, 0, s_7000), (49, 0, s_zachman), (50, 0, s_grupos), (51, 0, s_deudas), (52, 0, s_otracosa), (53, 0, s_ganso), (54, 0, s_alfiler), (55, 0, s_cuatro), (56, 0, s_deellos)]


# ============ 6. LA SEMANA QUE VIENE ============
def s_problema(t):
    b, c = cuando(57, "Algún") - .1, cuando(57, "Es lo") - .1
    if t < c: im = girc(t, "navy", "dusk", v=3); mira_(im, G_(saco8(), 1.7), 108, 110); t > b and (flecha(im, 164, 104, 222, 104, "red", 6), [fig(im, iow(k, izq=True), 262 + 30 * k, 190, k=1.4) for k in range(4)], [texto(im, 262 + 30 * k, 70 + 4 * math.sin(t * 5 + k), "?", 16, "gold", centro=True, sombra="ink") for k in range(4)]); t < b and pone(im, placa("UN PROBLEMA", "white", "red", t=16), t, ini(57) + .4, 268, 90); return im
    im = pared("choco", "brown").copy(); q = sale(t - c, .4) * (1 - sale(t - fin(57) + .5, .3)); d = lapiz(im); d.rectangle((110, 20, 274, H), fill=C["ink"], outline=C["tan"], width=4); v = Image.new("RGBA", (W, H), C["ink"]); cara(v, ponzi, 230 - 98 * q, 60, t, None, "pena", 1 if int(t * 5) % 2 else -1); im.paste(v.crop((114, 24, 271, H)).convert("RGB"), (114, 24)); w = int(156 * (1 - .8 * q)); d = lapiz(im); d.rectangle((270 - w, 24, 270, H), fill=C["brown"], outline=C["ink"], width=2); d.ellipse((276 - w, 116, 286 - w, 126), fill=C["gold"], outline=C["ink"]); t > cuando(57, "Ponzi") - .1 and entra(im, placa("PONZI, 1920", "ink", "gold"), t, cuando(57, "Ponzi") - .1, 284, 40, 120); return im


son(ini(57) + .4, "golpe", .7); son(cuando(57, "Algún"), "zas", .6); son(cuando(57, "Es lo"), "cajon", .7); son(fin(57) - .3, "golpe", .9)


def s_solucion(t):
    b, c = cuando(58, "No pagar") - .1, cuando(58, "Solo poner") - .1; im = _despl(t, 3, "pillo", None, 1 if t > b else 0)
    if t > b: pone(im, placa("PAGAR", "ink", "white", t=24), t, b, 280, 50); q = cl((t - b - .5) / .2); d = lapiz(im); q and d.line((214, 50, 214 + 132 * q, 50), fill=C["red"], width=7)
    t > c and pone(im, hojacal13("FECHA", 15, 116, 92, sale(t - c - .3, .4)), t, c, 280, 124); return im


son(cuando(58, "No pagar"), "pop", .8); son(cuando(58, "No pagar") + .5, "tacha", 1.0); son(cuando(58, "Solo poner"), "papel", .8); son(cuando(58, "Solo poner") + .3, "pluma", .8)


def s_cartas(t):
    b = cuando(59, "Se leyeron") - .1; im = tribunal().copy(); cara(im, "juz13", 132, 26, t, None, "firme", -1 if t < b else 0, b=.6 * abs(math.sin(t * 9)) if t > b else 0); estrado(im, 192, 220, 144); [pone(im, gira(carta10(("QUERIDOS",), 4, 88, 74), 7 * (k - 1.5)), t, ini(59) + .12 * k, 60 + 88 * k, 168 + 3 * (k % 2)) for k in range(4)]; return im


[son(ini(59) + .12 * k, "papel", .8) for k in range(4)]; son(cuando(59, "Se leyeron"), "maza", .6)


@lru_cache(None)
def _cita(ls): c = capa(184, 122); d = lapiz(c); d.rectangle((1, 1, 181, 119), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((3, 114, 180, 118), fill=C["sand"]); y = 60 - 7 * len(ls); [texto(c, 92, y + 14 * k, l, 8, "navy", None, True) for k, l in enumerate(ls)]; _mano(lapiz(c), 104, 106, 60, "wine", 3); return c


def _carta13(n, mes, ls, dia, todos=False):
    a = ini(n); b = cuando(n, "«") - .1 if "«" in M.TXT[n] else a + 1.2
    def f(t):
        im = mesa13().copy(); pega(im, gira(_cita(ls), 2), 6, 34 + 160 * (1 - sale(t - b + .1, .4))) if t > b - .1 else None; z = fin(n) - .35; k = sale(t - b - .3, .5) if t < z else 1; x, y = 290, 92
        if todos: s = hojacal13(mes, None, 168, 134).copy(); d = lapiz(s); [d.arc((4 + 23.1 * (q % 7) + 1, 28 + 21 * (q // 7), 4 + 23.1 * (q % 7) + 22, 28 + 21 * (q // 7) + 20), 0, 360, fill=C["red"], width=2) for q in range(1, 32) if t > b + .5 + .09 * q]; mira_(im, s, x, y); return im
        s = hojacal13(mes, dia if t < z else None, 168, 134, k); mira_(im, s, x, y)
        if t > z: q = (t - z) / .35; d = lapiz(im); xx = x - 84 + 4 + 23.1 * (dia % 7) + 11 + 130 * q; yy = y - 67 + 28 + 21 * (dia // 7) + 10 - 90 * math.sin(q * 2.2); d.ellipse((xx - 12, yy - 11, xx + 12, yy + 11), outline=C["red"], width=3); [d.arc((xx - 6, yy + 11 + 5 * j, xx + 6, yy + 17 + 5 * j), 0, 360, fill=C["grey"]) for j in range(4)]
        return im
    f.__name__ = f"s_carta{n}"; son(a + .05, "papel", .9); son(b, "papel", .7); [son(b + .5 + .3 * q, "tacha", .5) for q in range(9)] if todos else (son(b + .35, "pluma", .8), son(fin(n) - .33, "zas", .7), son(fin(n) - .3, "pop", .9)); return f


s_c26 = _carta13(60, "NOV. 1926", ("«EL MOMENTO", "ESTÁ CADA DÍA", "MÁS CERCA.»"), 15)
s_c28 = _carta13(61, "MAR. 1928", ("«LO ENTREGAN TODO", "JUSTO DESPUÉS DE", "LAS VACACIONES DE", "SEMANA SANTA.»"), 26)
s_c29 = _carta13(62, "AGO. 1929", ("«PAGO COMPLETO", "ANTES DE QUE", "ACABE AGOSTO.»"), 31)
s_c31 = _carta13(63, "NOV. 1931", ("«NADIE SABE, NI CON", "UNA SEMANA DE", "ANTELACIÓN, CUÁNDO", "SERÁ EL FINAL.»"), 1, True)


def s_buena(t):
    b = cuando(64, "puede ser") - .1; im = giro(t, "orange", "peach", 4); presentador(im, 26, 84, t, 64, "pillo", 1, t > fin(64) - .1); s = calendario("¿QUÉ DÍA?", "?", 82, 24) if t < b else calendario("SE COBRA", "MAÑANA", 104); mira_(im, G_(s, 1.5), 278, 96); t > b and [destello(im, x, y, t + x) for x, y in ((200, 56), (356, 60), (350, 140))]; return im


son(cuando(64, "Porque"), "pop", .5); son(cuando(64, "puede ser"), "papel", 1.0); son(cuando(64, "mañana"), "brillo", .7)


def s_error(t):
    b, c = cuando(65, "Una vez") - .1, cuando(65, "y hubo") - .1; im = abogados12().copy() if t > b else giro(t, "mint", "green", 4)
    if t < b: cara(im, HA(3), 40, 72, t, None, "pillo", 1); pone(im, placa("¡RETRASO!", "white", "red", t=16), t, ini(65) + .2, 280, 70); u = cuando(65, "También") - .1; t > u and pone(im, placa("¡BUENAS NOTICIAS!", "ink", "gold", t=8), t, u, 280, 106); return im
    [cara(im, f"jz{k}", 14 + 122 * k, 44 + 7 * math.sin(t * 7 + 2 * k), t + k, None, "firme" if t < c else "pena", (1, 0, -1)[k]) for k in range(3)]; r = random.Random(4)
    for k in range(70): x, y, a = r.randrange(-10, 380), 128 + 13 * (k // 14) + r.randrange(8), r.randrange(-30, 30); pega(im, _papelin(a), x - 14, y + (2 * math.sin(t * 14 + k) if k % 3 == 0 else 0))
    vuelan(im, _papelin(0), t, b, (192, 150), (60 + 260 * (int(t * 2) % 2), 170), 14, .3, 90, .8); t > cuando(65, "un error") - .1 and pone(im, placa("ERROR", "white", "red", t=16), t, cuando(65, "un error") - .1, 192, 26, dy=-30); return im


@lru_cache(None)
def _papelin(a): c = capa(32, 40); d = lapiz(c); d.rectangle((1, 1, 29, 37), fill=C["cream"], outline=C["ink"]); [d.line((5, y, 25 - y % 5, y), fill=C["grey"]) for y in range(7, 34, 5)]; return gira(c, a) if a else c


son(ini(65) + .2, "bip", .8); son(cuando(65, "También"), "campana", .7); [son(cuando(65, "Una vez") + .35 * k, "papel", .6) for k in range(10)]; son(cuando(65, "un error"), "golpe", .7)


def s_ganando(t):
    b = cuando(66, "un cuarto") - .1; im = _despl(t, 3, "pillo", .6 * abs(math.sin(t * 9)) if t < b else 0, 1 if t < b else 0); q = cl((t - b) / 1.0)
    if t > b: [mira_(im, gira(libra(), 40 * k), 214 + (k * 37) % 140, -20 + ((t - b) * 90 + k * 31) % 260) for k in range(8)]; rotulin(im, 276, 36, 180, "GANANCIA", f"+{miles(250000 * q)} £", "gold", 16)
    return im


son(cuando(66, "un cuarto"), "sello", .8); [son(cuando(66, "un cuarto") + .12 * k, "moneda", .5) for k in range(9)]


def s_vendia(t):
    b = cuando(67, "Vendía") - .1; im = escaparate13().copy(); mira_(im, G_(cofre9(False), 1.0), 160, 130) if t < b else None
    if t < b: q = cl((t - cuando(67, "No") - .7) / .3); d = lapiz(im); q and d.line((112, 98, 112 + 96 * q, 98 + 62 * q), fill=C["red"], width=6)
    else: pone(im, cartelhoy13(), t, b, 160, 118, dy=-60)
    osc(im, 3, 350, 206, izq=True, k=1.5); return im


son(ini(67) + .75, "tacha", .8); son(cuando(67, "Vendía"), "cuerda", .7); son(cuando(67, "Vendía") + .1, "campana", .7)
P += [(57, 0, s_problema), (58, 0, s_solucion), (59, 0, s_cartas), (60, 0, s_c26), (61, 0, s_c28), (62, 0, s_c29), (63, 0, s_c31), (64, 0, s_buena), (65, 0, s_error), (66, 0, s_ganando), (67, 0, s_vendia)]


# ============ 7. EL ECONOMISTA ============
def s_oct30(t): im = girc(t, "blue", "sky", v=3); pone(im, G_(calendario("OCTUBRE", "1930", 84, 16), 2), t, ini(68), 192, 96, dy=-150); t > cuando(68, "increíble") - .1 and [texto(im, x, 80 + 4 * math.sin(t * 8 + x), "!", 24, "gold", centro=True, sombra="ink") for x in (60, 324)]; return im


son(ini(68) + .1, "golpe", .7); son(cuando(68, "increíble"), "brillo", .7)


def _estudio7(t, gesto="normal", mira=0, n=None, b=None): im = estantes().crop((0, 0, W, H)).copy(); cara(im, "keyn", 40, 64, t, n, gesto, mira, b=b); mesa11(im, 0, 184); return im


def s_escribe(t):
    im = _estudio7(t, "normal", 1); s = carta10(("EL TESORO", "DE DRAKE"), 6, 140, 120); pone(im, gira(s, 3), t, ini(69) + .3, 270, 100, dy=120); q = (t * 1.2) % 1; t > ini(69) + .7 and pega(im, pluma_(), 214 + 90 * q, 66 + 11 * (int(t * 1.2) % 5)); return im


son(ini(69) + .3, "papel", .8); [son(ini(69) + .9 + k * .9, "pluma", .8) for k in range(4)]


def s_keynes(t):
    b, c = cuando(70, "Cuenta") - .1, cuando(70, "Que pagó") - .1
    if t < b: im = _estudio7(t, "pillo", 0); entra(im, placa("JOHN MAYNARD", "ink", "gold", t=16), t, ini(70) + .1, 176, 40, 220); entra(im, placa("KEYNES", "ink", "gold", t=16), t, ini(70) + .3, 176, 68, 220); return im
    im = girc(t, "wine", "choco", v=3); cara(im, REI(True), 14, 74, t, None, "normal" if t < c else "pillo", 1); d = lapiz(im); d.rectangle((168, 156, W, 168), fill=C["tan"], outline=C["ink"]); d.rectangle((176, 168, W, H), fill=C["brown"], outline=C["ink"])
    if t < c: mira_(im, G_(cofre9(), 1.3), 276, 114); vuelan(im, moneda(8), t, b + .2, (390, 60), (276, 100), 12, .16, 30, .6, 0)
    else: pone(im, G_(cuaderno6((("DEUDA DEL PAÍS", "navy"),), "CUENTAS", 170, 110, "wine"), 1), t, c, 276, 100); sella(im, "PAGADA", t, c + .7, 276, 112, "red", 8, 16)
    return im


son(ini(70) + .1, "zas", .6); [son(cuando(70, "Cuenta") + .3 + .2 * k, "moneda", .6) for k in range(9)]; son(cuando(70, "Que pagó") + .7, "sello", 1.0)


def s_40mil(t): b = cuando(71, "cuarenta") - .1; im = girc(t, "wine", "choco", v=3); cara(im, REI(True), 14, 74, t, None, "pillo", 1); s = G_(saco8("£"), 1.3); pone(im, s, t, ini(71) + .1, 276, 128, dy=-120); t > b and pone(im, placa("40.000 £", "ink", "gold", t=16), t, b, 276, 52, dy=-40); return im


son(ini(71) + .3, "golpe", .7); son(cuando(71, "cuarenta"), "moneda", 1.0)


def _maceta(im, x, y, k=1.0): d = lapiz(im); w = 26 * k; d.polygon([(x - w, y - 34 * k), (x + w, y - 34 * k), (x + w * .74, y), (x - w * .74, y)], fill=C["orange"], outline=C["ink"], width=2); d.rectangle((x - w * 1.16, y - 42 * k, x + w * 1.16, y - 30 * k), fill=C["orange"], outline=C["ink"], width=2)


def s_invirtio(t): im = degradado([(0, "sky"), (120, "ice"), (170, "cream")]).copy(); d = lapiz(im); d.rectangle((0, 182, W, H), fill=C["tan"], outline=C["ink"]); q = cl((t - ini(72)) / .5); q < 1 and mira_(im, G_(saco8("£"), .9), 192, 20 + 116 * q * q); _maceta(im, 192, 186, 1.5); q >= 1 and mira_(im, _brote(sale(t - ini(72) - .5, .4)), 192, 108); return im


@lru_cache(None)
def _brote_(n): c = capa(60, 44); d = lapiz(c); h = 4 + 5 * n; d.line((30, 43, 30, 43 - h), fill=C["green"], width=4); n > 2 and [d.ellipse((30 + s * 3 - (14 if s < 0 else 0), 34 - h, 30 + s * 3 + (14 if s > 0 else 0), 43 - h), fill=C["mint"], outline=C["pine"]) for s in (-1, 1)]; return c


def _brote(k): return _brote_(int(5 * k))


son(ini(72) + .45, "golpe", .7); son(ini(72) + .6, "pop", .8)


def s_arbol(t):
    a, b = cuando(73, "durante") - .5, cuando(73, "son cuatro") - .1; im = degradado([(0, "sky"), (120, "ice"), (170, "cream")]).copy(); d = lapiz(im); d.rectangle((0, 188, W, H), fill=C["green"], outline=C["ink"]); q = cl((t - a) / (b - a)); k = min(4, int(q * 4.99)); an = 1580 + int(350 * q); s = arbol13(k)
    pega(im, s, 192 - s.width // 2, 192 - s.height + (0 if t < b else int(1.5 * math.sin(t * 20) * (t < b + .4)))); pega(im, calendario("AÑO", str(an), 66), 10, 18)
    c = cuando(73, "al tres") - .1; t > c and entra(im, placa("3,25 %", "ink", "white", t=16), t, c, 276, 18, 120); t > b and entra(im, placa("4.000 MILLONES £", "ink", "gold", t=16), t, b, 62, 158, 0, 70); return im


son(ini(73), "moneda", .6); [son(cuando(73, "durante") + .3 * k, "pop", .7) for k in range(6)]; son(cuando(73, "son cuatro"), "sello", .9)


def s_repetimos(t):
    b, c = cuando(74, "y nos salen") - .1, cuando(74, "Pero no") - .1; im = pared("navy", "blue").copy()
    if t < c: presentador(im, 6, 84, t, 74, "firme", 1); s = calcu12("2.908" if t > b else f"{int(t * 37) % 9999}", int(t * 7) % 12 if t < b else -1); mira_(im, s, 270, 92); t > b and pone(im, placa("MILLONES DE LIBRAS", "ink", "gold"), t, b, 270, 178, dy=20); cuenta(im); return im
    presentador(im, 6, 84, t, 74, "pillo", 1); cara(im, "keyn", 230, 72, t, None, "firme", -1); q = sale(t - c - .3, .5); mira_(im, G_(calcu12("2.908"), .6), 176, 90 + 160 * q); return im


[son(ini(74) + .2 + .18 * k, "tecla", .7) for k in range(7)]; son(cuando(74, "y nos salen"), "bip", .9); son(cuando(74, "Pero no") + .3, "caida", .5)


def s_dolares(t):
    b = cuando(75, "Hartzell") - .1; im = girc(t, "navy", "blue", v=3); d = lapiz(im); d.rectangle((190, 0, 193, H), fill=C["ink"]); cara(im, "keyn", 36, 96, t, None, "normal", 1); t > b and cara(im, HA(3), 228, 96, t, None, "pillo", -1); rotulin(im, 96, 22, 170, "KEYNES", "20.000 M $", "white", 16); t > b and rotulin(im, 288, 22, 170, "HARTZELL", "22.500 M $", "gold", 16); return im


son(ini(75), "pop", .7); son(cuando(75, "Hartzell"), "pop", .9)


def s_nosuena(t): im = giro(t, "navy", "dusk", 3); presentador(im, 26, 84, t, 76, "pillo", 0, t > cuando(76, "¿verdad") - .1); mira_(im, G_(balanza13(t), 1), 280, 100); return im


def balanza13(t): c = capa(200, 180); balanza(c, 100, 30, .06 * math.sin(t * 2), (saco8("£", 1),), (saco8("$", 1),), .8); return c


son(cuando(76, "¿verdad"), "bip", .5)


def s_copias(t):
    b = cuando(77, "No lo") - .1; im = _sala13_heno().copy(); fig(im, "agen", 92, 192, "senala", k=1.6); [fig(im, iow(k, izq=True), 206 + 44 * k, 194, k=1.5) for k in range(4)]; [pega(im, gira(_papelin(0), 8 * math.sin(t * 5 + k)), 188 + 44 * k, 146) for k in range(4) if t > ini(77) + 1 + .3 * k]; vuelan(im, _papelin(0), t, ini(77) + .8, (116, 140), (290, 150), 8, .3, 50, .6); entra(im, placa("SEGÚN WIKIPEDIA", "ink", "white"), t, ini(77), 8, 10, -160); sella(im, "SIN CONFIRMAR", t, b, 192, 78, "red", 6, 16); return im


@lru_cache(None)
def _sala13_heno():
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.line((x, 0, x, 160), fill=C["choco"]) for x in range(8, W, 20)]; d.polygon([(0, 0), (W, 0), (W, 30), (192, 4), (0, 30)], fill=C["choco"], outline=C["ink"]); d.rectangle((0, 160, W, H), fill=C["tan"]); d.line((0, 160, W, 160), fill=C["ink"], width=2); [(d.rounded_rectangle((x, y, x + 46, y + 28), 4, fill=C["gold"], outline=C["ink"], width=2), d.line((x + 14, y, x + 14, y + 28), fill=C["tan"], width=2), d.line((x + 32, y, x + 32, y + 28), fill=C["tan"], width=2)) for x, y in ((4, 134), (-18, 106), (342, 134), (360, 106))]; return im


[son(ini(77) + .8 + .3 * k, "papel", .6) for k in range(6)]; son(cuando(77, "No lo"), "sello", 1.0)


def s_leelo(t):
    b, c = cuando(78, "Que ese") - .1, cuando(78, "Que lleva") - .1
    if t < b: im = giro(t, "green", "pine", 3); presentador(im, 6, 84, t, 78, "firme", 1); pone(im, carta10(("EL TESORO", "DE DRAKE"), 6, 150, 128), t, ini(78), 278, 90); mira_(im, amplia(lupa(), 2), 230 + 40 * math.sin(t * 2), 116); return im
    im = degradado([(0, "sky"), (120, "ice"), (170, "cream")]).copy(); d = lapiz(im); d.rectangle((0, 188, W, H), fill=C["green"], outline=C["ink"]); s = arbol13(4); pega(im, s, 192 - s.width // 2, 192 - s.height); pone(im, cartela("YA TIENE DUEÑO", "red", None, 8), t, b + .2, 192, 158, dy=-60); [fig(im, iow(k), 30 + 26 * k, 204, k=1.2) for k in range(2)]; t > c and rotulin(im, 192, 14, 190, "INVERTIDO", "350 AÑOS", "gold", 16); return im


son(ini(78), "papel", .7); son(cuando(78, "Que ese") + .3, "golpe", .9); son(cuando(78, "Que lleva"), "sello", .6)


def s_mentiras(t):
    b, c = cuando(79, "algo de") - .1, cuando(79, "Aquí") - .1; im = girc(t, "dusk", "navy", v=2); k = round(sale(t - b, .5), 1) if t > b else 0; mira_(im, cajaver13(k), 192, 112); t > b and pone(im, placa("VERDAD" if t < c else "INTERESES", "ink", "gold", t=16), t, b + .1 if t < c else c, 192, 86, dy=30); t > b and [destello(im, x, y, t + x) for x, y in ((120, 70), (264, 74), (228, 50))]; return im


son(cuando(79, "algo de"), "cajon", .8); son(cuando(79, "algo de") + .2, "brillo", 1.0); son(cuando(79, "Aquí"), "pop", .7)
P += [(68, 0, s_oct30), (69, 0, s_escribe), (70, 0, s_keynes), (71, 0, s_40mil), (72, 0, s_invirtio), (73, 0, s_arbol), (74, 0, s_repetimos), (75, 0, s_dolares), (76, 0, s_nosuena), (77, 0, s_copias), (78, 0, s_leelo), (79, 0, s_mentiras)]


# ============ 8. ¿DÓNDE ESTÁ? ============
_AVI = lambda s, a: comodin13((("AVISO", 16, "red"), (s, 8, "ink"), (a, 8, "slate")), 110, 74)


def s_avisos(t):
    b = cuando(80, "El timo") - .1; im = corcho12().copy(); L = ((70, 60, "ES UN TIMO", "N.º 1"), (300, 66, "NO PAGUE", "N.º 2"), (110, 130, "ES UN TIMO", "N.º 3"), (270, 134, "NO PAGUE", "N.º 4"), (190, 86, "¡QUE NO!", "N.º 5"))
    for k, (x, y, s, a) in enumerate(L): pone(im, gira(_AVI(s, a), (-5, 4, 3, -4, 2)[k]), t, ini(80) + .25 * k, x, y)
    t > b and (telaranas(im, 0, 0, 80, 1, 1), telaranas(im, W - 1, 0, 70, -1, 1), entra(im, placa("VIEJO", "ink", "gold", t=16), t, b + .3, 152, 158, 0, 60)); return im


[son(ini(80) + .25 * k, "tacha", .7) for k in range(5)]; son(cuando(80, "El timo"), "zas", .5)


def s_lincoln(t):
    b, c = cuando(81, "el hijo") - .1, cuando(81, "que era") - .1; im = londres(t).copy() if t > c else pared("navy", "blue").copy()
    if t < b: pone(im, G_(calendario("HACE", "40 AÑOS", 124), 1.4), t, ini(81), 192, 92); return im
    cara(im, LIN, 40, 74, t, None, "normal" if t < c else "firme", 1); pone(im, _AVI("ES UN TIMO", "LONDRES"), t, b + .5, 276, 86); pone(im, placa("EL HIJO DE LINCOLN", "ink", "gold"), t, b, 276, 150); t > c and pone(im, placa("EMBAJADOR", "ink", "gold"), t, c, 276, 168); return im


son(ini(81), "papel", .7); son(cuando(81, "el hijo"), "pop", .8); son(cuando(81, "que era"), "campana", .5)


def s_correos(t):
    b, c = cuando(82, "Y recibió") - .1, cuando(82, "Quejándose") - .1; im = correos13().copy(); cara(im, "corr", 30, 34, t, None, "firme" if t < b else "sorpresa" if t < c else "pena", 1); d = lapiz(im); im.paste(correos13().crop((0, 150, W, H)).convert("RGB"), (0, 150))
    t < b and pone(im, G_(_AVI("ES UN TIMO", "1933"), 1.3), t, ini(82) + .5, 270, 84)
    if t > b:
        q = cl((t - b) / 1.2); r = random.Random(3); n = int(70 * q); [mira_(im, gira(_sobrecito(), r.randrange(-40, 40)), 230 + r.gauss(0, 44) * (1 - (k // 14) * .15), 158 - 9 * (k // 14) + r.randrange(6)) for k in range(n)]; q < 1 and (mira_(im, gira(G_(saco8("@"), 1.3), 130), 250, 34), vuelan(im, _sobrecito(), t, b, (244, 60), (232, 140), 12, .1, 4, .35)); rotulin(im, 330, 22, 92, "CARTAS", str(int(100 * q)), "gold", 16)
    t > c and dice(im, 150, 30, ("¡MAL,", "CORREOS!"), 40, t=8); return im


@lru_cache(None)
def _sobrecito(): c = capa(32, 22); d = lapiz(c); d.rectangle((1, 1, 29, 19), fill=C["cream"], outline=C["ink"]); d.line([(1, 1), (15, 11), (29, 1)], fill=C["tan"], width=2); return c


son(ini(82) + .5, "sello", .8); [son(cuando(82, "Y recibió") + .12 * k, "papel", .6) for k in range(10)]; son(cuando(82, "Quejándose"), "pop", .8)


def s_ldn32(t): im = londres(t, tipo="noche").copy(); lluvia(im, t, 90); entra(im, placa("LONDRES", "ink", "gold", t=16), t, ini(83), 14, 32, -200); entra(im, placa("DICIEMBRE DE 1932", "ink", "gold"), t, cuando(83, "diciembre") - .1, 14, 58, -200); return im


son(ini(83), "lluvia", .8); son(ini(83) + .4, "campana", .7)


def _inter(t, gi="firme", go="normal", ni=None, no=None, mi=1, mo=-1, b=None, gato=True, dx=0):
    """Inspector a la izquierda, Hartzell a la derecha y un gato que no sabe nada."""
    im = interrog13().copy(); cara(im, "in13", 6 + dx, 66, t, ni, gi, mi); cara(im, HA(4), 236, 66, t, no, go, mo, b=b); d = lapiz(im); d.rectangle((-2, 176, W, H), fill=C["choco"], outline=C["ink"], width=2); d.rectangle((-2, 176, W, 184), fill=C["brown"], outline=C["ink"]); gato and pega(im, gato13(int(3 * math.sin(t * 2))), 158, 116); return im


def s_inspector(t): b = cuando(84, "y le hace") - .1; im = _inter(t, dx=-150 * (1 - sale(t - ini(84), .5)), gi="firme"); t > b and texto(im, 192, 54 + 4 * math.sin(t * 4), "?", 24, "gold", centro=True, sombra="ink"); return im


son(ini(84), "paso", .8); son(ini(84) + .3, "paso", .8); son(ini(84) + .55, "foco", .7); son(cuando(84, "y le hace"), "pop", .6)


def s_dondeesta(t): im = interrog13().copy(); cara(im, "in13", 132, 72, t, 85, "firme", 0); return im


def s_manos(t):
    b, c = cuando(86, "«Así") - .1, cuando(86, "Está por") - .1; im = interrog13().copy(); pega(im, gato13(int(3 * math.sin(t * 2))), 30, 130)
    if t < b: A = 8 * math.sin(t * 8); P1 = [(150, 214), (100, 170), (84, 118 + A)]; P2 = [(236, 214), (286, 170), (300, 118 - A)]
    else: u = int((t - c) * 2.2) % 3 if t > c else -1; P1 = [(150, 214), (104, 178), ((96, 150) if u == 0 else (110, 130 + 8 * math.sin(t * 6)))]; P2 = [(236, 214), (286, 172), ((318, 90) if u == 1 else (270, 66) if u == 2 else (290, 130 - 8 * math.sin(t * 6)))]
    brazo13(im, P1); cara(im, HA(4), 132, 66, t, 86 if t > b else None, "normal" if t < c else "pillo", 0 if t < c else (-1, 1, 0)[int((t - c) * 2.2) % 3]); brazo13(im, P2)
    if t > c: u = int((t - c) * 2.2) % 3; x, y = ((56, 112), (354, 30), (226, 24))[u]; texto(im, x, y, "¿?", 16, "gold", centro=True, sombra="ink")
    return im


[son(ini(86) + .3 * k, "zas", .5) for k in range(4)]; [son(cuando(86, "Está por") + .45 * k, "pop", .7) for k in range(4)]


def s_yadeberia(t):
    b = cuando(87, "ya debería") - .1
    if t < b: q = sale(t - ini(87) - .1, .4); im = interrog13().copy(); cara(im, "in13", 20, 72, t, 87, "firme", 1); d = lapiz(im); d.rectangle((190, 176, W, H), fill=C["choco"], outline=C["ink"], width=2); pega(im, gato13(int(3 * math.sin(t * 2)), True), 262, 114 - 34 * q); d = lapiz(im); d.ellipse((276, 164, 310, 172), fill=C["ink"]) if q > .3 else None; q > .5 and brazo13(im, [(150, 214), (210, 180), (256, 164)], "slate", "coal"); return im
    im = interrog13().copy(); cara(im, "in13", 132, 72, t, 87, "firme", 0); return im


son(ini(87) + .15, "pop", .6)


def s_ojala(t): im = interrog13().copy(); cara(im, HA(4), 132, 66, t, 88, "pena", 0); return im


def s_5000(t):
    im = interrog13().copy(); cara(im, HA(4), 30, 66, t, 89, "pillo", 1); b = cuando(89, "cinco mil") - .1; t > b and ([mira_(im, G_(fajo(5), 1.2), 236 + 34 * (k % 4), 168 - 26 * (k // 4) - 0) for k in range(min(7, 1 + int((t - b) * 8)))], pone(im, placa("5.000 $", "ink", "gold", t=16), t, b, 288, 80, dy=-40)); return im


[son(cuando(89, "cinco mil") + .12 * k, "papel", .7) for k in range(7)]


def s_10anos(t):
    b = cuando(90, "Y no sabe") - .1; im = _inter(t, "pena" if t > b else "firme", "pillo", mi=0 if t > b else 1); pone(im, G_(cuaderno6((("¿DÓNDE?", "red"), ("NO SABE", "ink")), "NOTAS", 100, 84, "blue"), 1), t, b, 96, 158); return im


son(cuando(90, "Y no sabe"), "pluma", .9)


def s_pub(t):
    b, c = cuando(91, "a un conocido") - .1, cuando(91, "«Esto") - .1; im = pub13().copy(); s = 5 * math.sin(t * 9) if t < c else 0; cara(im, "tab13", 132, 28, t, None, "normal" if t < c + .4 else "sorpresa", 0 if t < c else 1); mira_(im, pinta13(0), 186 + s, 158); cara(im, "cono", 2, 72, t, None, "normal" if t < c else "sorpresa", 1); cara(im, HA(2), 254, 72, t, 91 if t > c else None, "normal", -1); barrapub13(im, 178); mira_(im, pinta13(.8), 100, 164); mira_(im, pinta13(.5), 256, 164)
    t < b and entra(im, placa("2 AÑOS Y MEDIO ANTES", "ink", "gold"), t, ini(91), 110, 10, 0, -40); return im


son(ini(91), "campana", .4); [son(ini(91) + .4 + .35 * k, "paso", .15) for k in range(6)]


def s_leyenda(t):
    im = pub13().copy(); im = tinte(im, "ink", .35); cara(im, HA(2), 132, 72, t, 92, "pillo", 0); barrapub13(im, 190); return im


P += [(80, 0, s_avisos), (81, 0, s_lincoln), (82, 0, s_correos), (83, 0, s_ldn32), (84, 0, s_inspector), (85, 0, s_dondeesta), (86, 0, s_manos), (87, 0, s_yadeberia), (88, 0, s_ojala), (89, 0, s_5000), (90, 0, s_10anos), (91, 0, s_pub), (92, 0, s_leyenda)]


# ============ 9. LA MEJOR DEFENSA ============
@lru_cache(None)
def ramoesp():
    c = capa(60, 60); [c.alpha_composite(gira(G_(esposas(), .5), a), (x, y)) for a, x, y in ((-30, 0, 2), (30, 22, 2), (0, 12, 0))]; d = lapiz(c); d.polygon([(12, 24), (48, 24), (34, 58), (26, 58)], fill=C["white"], outline=C["ink"]); d.polygon([(18, 24), (42, 24), (30, 40)], fill=C["ice"]); d.rectangle((23, 44, 37, 49), fill=C["red"], outline=C["ink"]); return c


def s_expulsa(t):
    b = cuando(93, "Y en febrero") - .1
    if t < b: im = mapa_atlantico().copy(); q = cl((t - ini(93)) / 1.9); d = lapiz(im); mira_(im, zapato_(), 330, 70 + 14 * math.sin(min(1, q * 4) * math.pi)); p = ruta(im, [(296, 74), (230, 66), (170, 74), (112, 92)], q); s = oscarito(4, "pie", 0, True); mira_(im, gira(G_(s, .8), 14 * math.sin(t * 12)), p[0], p[1] - 14 * math.sin(q * math.pi)); return im
    im = muelle11(t).copy(); q = cl((t - b) / 1.9); c = cuando(93, "lo detienen") - .1; d = lapiz(im); d.polygon([(268, 90), (284, 90), (222, 196), (196, 196)], fill=C["tan"], outline=C["ink"]); osc(im, 4, 278 - 72 * q, 136 + 64 * q, "anda" if q < 1 else "pie", int(t * 7), True, k=1.5); fig(im, "agen", 60, 200, k=1.6); fig(im, "agen", 104, 200, "senala" if t > c else "pie", k=1.6); t > c and pone(im, G_(ramoesp(), 1.1), t, c, 146, 128); entra(im, placa("NUEVA YORK, 1933", "ink", "gold"), t, b, 12, 12, -190); return im


@lru_cache(None)
def zapato_(): c = capa(56, 34); d = lapiz(c); d.polygon([(4, 4), (24, 4), (26, 14), (48, 20), (52, 28), (4, 28)], fill=C["ink"], outline=C["slate"]); d.rectangle((4, 27, 52, 31), fill=C["brown"]); [d.line((24, 8 + 3 * k, 30, 9 + 3 * k), fill=C["white"]) for k in range(3)]; return c


son(ini(93) + .1, "golpe", 1.0); son(ini(93) + .2, "zas", .8); son(cuando(93, "Y en febrero"), "humo", .7); son(cuando(93, "lo detienen"), "cerrojo", .9)


def s_fin13(t):
    b = cuando(94, "¿No") - .1; im = girc(t, "slate", "coal", v=2); s = sello("FIN", "red", 24, 6, 1.6)
    if t < b: sella(im, "FIN", t, ini(94) + .1, 192, 100, "red", 6, 24); return tiembla(im, t, ini(94) + .25, 5)
    q = (t - b) / .7; k = sello("FIN", "red", 24, 6, 1); mira_(im, gira(k, -50 * cl(q)), 192 + 20 * q, 100 + 170 * q * q); return im


son(ini(94) + .12, "sello", 1.3); son(cuando(94, "¿No"), "papel", .8); son(cuando(94, "¿No") + .3, "zas", .5)


def s_sala95(t):
    b = cuando(95, "en libertad") - .1; im = sala13(t); cara(im, HA(4), 132, 20, t, None, "pillo", (1 if int(t) % 2 else -1)); atril13(im); publico13(im, t, 146, 7, 0); entra(im, placa("IOWA, 8 DÍAS DESPUÉS", "ink", "gold"), t, ini(95), 104, 4, 0, -30) if t < b else entra(im, placa("BAJO FIANZA", "white", "red"), t, b, 144, 4, 0, -30); return im


son(ini(95) + .1, "tren", .5); son(cuando(95, "en libertad"), "llaves", .7)


def s_pidemas(t):
    b, c = cuando(96, "Dos mil") - .1, cuando(96, "Que antes") - .1; im = sala13(t); im = tinte(im, "ink", .15); cara(im, HA(4), 20, 66, t, None, "pillo", 1, b=.6 * abs(math.sin(t * 9))); t > b and t < c and pone(im, placa("2.000 $ POR SEMANA", "ink", "gold", t=8), t, b, 280, 80); t < c and mira_(im, G_(cubo13(int((t - ini(96)) * 1.5) % 5), 1.3), 280, 136); t > c and pone(im, hojacal13("JUNIO", 1, 150, 124, sale(t - c - .4, .5)), t, c, 284, 98); return im


son(ini(96), "pop", .7); son(cuando(96, "Dos mil"), "moneda", .8); son(cuando(96, "Que antes"), "papel", .8); son(cuando(96, "Que antes") + .4, "pluma", .8)


_CIR = (("DINERO", 192, 34, "gold"), ("HERENCIA", 296, 104, "white"), ("INOCENTE", 192, 172, "white"), ("", 88, 104, "white"))


def _circulo(im, k, brilla=False, t=0):
    """Dinero, herencia, inocente y vuelta a empezar; k 0-3 lo que se ha dibujado."""
    F = ((232, 40, 288, 84), (288, 124, 240, 162), (140, 166, 112, 108)); d = lapiz(im)
    if k > 0: texto(im, 192, 30, "DINERO", 16, "gold" if brilla and int(t * 5) % 2 else "white", centro=True)
    if k > 1: flecha(im, 246, 42, 292, 84, "gold"); texto(im, 296, 96, "HERENCIA", 16, "white", centro=True)
    if k > 2: flecha(im, 292, 120, 246, 154, "gold"); texto(im, 186, 154, "INOCENTE", 16, "white", centro=True)
    if k > 3: d = lapiz(im); d.arc((78, 38, 190, 166), 110, 262, fill=C["gold"], width=4); d.polygon([(136, 30), (136, 50), (150, 38)], fill=C["gold"])


def s_circulo(t):
    b, c = cuando(97, "es cobrar") - .1, cuando(97, "es inocente") - .1; im = pizarra().copy(); _circulo(im, 0 if t < b else 2 if t < c else 3) if t > b else texto(im, 192, 86, "LA MEJOR DEFENSA", 16, "white", centro=True); return im


son(cuando(97, "es cobrar"), "pluma", .9); son(cuando(97, "es inocente"), "pluma", .9)


def s_circulo2(t): b = cuando(98, "Dinero") - .1; im = pizarra().copy(); _circulo(im, 3 if t < b else 4, t > b, t); return im


son(cuando(98, "Dinero"), "moneda", 1.0); son(cuando(98, "Dinero") + .15, "pluma", .8)


def s_68mil(t):
    a = cuando(99, "juntan") - .3; q = cl((t - ini(99) - .2) / (fin(99) - ini(99) - .6)); im = sala13(t); u = q * 6.0; [fig(im, iow(k + 1, izq=False), 36 + 52 * k, 194, k=1.6) for k in range(7)]; x = 36 + 52 * u; pega(im, cubo13(min(4, int(q * 5))), x - 32, 128 - 14 * abs(math.sin(u * math.pi))); rotulin(im, 192, 14, 200, "EN DOS MESES", miles(68000 * q) + " $", "gold", 16); return im


[son(ini(99) + .2 + .55 * k, "moneda", .6) for k in range(6)]


def s_bancos(t):
    b = cuando(100, "cierran") - .1
    if t < b: im = girc(t, "slate", "coal", v=2); mira_(im, G_(calendario("1933", "MARZO", 92), 1.7), 192, 92); return im
    im = banco_pt("dia", "BANCO").copy(); k = rebote(t - b - .2, .6) if t > b + .2 else 0; h = int(90 * k); d = lapiz(im); [d.rectangle((58, 86 + y, 326, min(86 + h, 86 + y + 9)), fill=C["slate"], outline=C["coal"]) for y in range(0, h, 10)]; k >= 1 and pega(im, placa("CERRADO", "white", "red", t=16), 134, 116); [fig(im, iow(j), 60 + 40 * j, 212, k=1.2) for j in range(4)]; return im


son(ini(100), "papel", .6); son(cuando(100, "cierran") + .1, "cerrojo", .9); son(cuando(100, "cierran") + .5, "golpe", .9)


def s_juez(t):
    b, c = cuando(101, "unos granjeros") - .1, cuando(101, "y están") - .1
    if t < b: im = maiz(t, "gris", True, True); entra(im, placa("ABRIL DE 1933", "ink", "white"), t, ini(101), 14, 14, -150); return im
    if t < c: im = tinte(tribunal(), "ink", .3); d = lapiz(im); estrado(im, 192, 150, 118); mira_(im, maza(0), 192, 104); d = lapiz(im); [(d.ellipse((x - 16, 120 + z, x + 16, 154 + z), fill=C["ink"]), d.polygon([(x - 34, H), (x - 24, 160 + z), (x + 24, 160 + z), (x + 34, H)], fill=C["ink"]), d.polygon([(x - 26, 128 + z), (x + 26, 128 + z), (x + 14, 122 + z), (x + 12, 110 + z), (x - 12, 110 + z), (x - 14, 122 + z)], fill=C["ink"])) for x, z in ((40, 10), (108, 24), (178, 14), (250, 26), (330, 8))]; return im
    im = _sombra13().copy(); q = cl((t - c) / 1.4); f = cuando(101, "ahorcarlo") + .1
    if t > f: return Image.new("RGBA", (W, H), C["ink"])
    a = np.array(im); s = gira(soga13(), 5 * math.sin(t * 1.6)); L = capa(W, H); pega(L, G_(s, 1.3), 160, -30 + 20 * q); m = (np.array(L)[..., 3] > 0); a[m] = C["coal"]; return Image.fromarray(a)


@lru_cache(None)
def _sombra13(): im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((x, 0, x, H), fill=C["coal"]) for x in range(0, W, 24)]; return luz(im, 192, 90, 90, "ink", 120)


son(ini(101), "trueno", .3); son(cuando(101, "unos granjeros"), "paso", .7); son(cuando(101, "unos granjeros") + .3, "paso", .7); son(cuando(101, "y están"), "cuerda", .4)


def s_granjas(t): im = maiz(t, "gris", True, False, True); fig(im, iow(0), 196, 196, k=1.4); fig(im, iow(1), 228, 196, k=1.4); fig(im, crio("red", "tan"), 258, 196, k=1.3); mira_(im, cartel("EMBARGO", 16), 80, 160); return im


def s_esperar(t):
    b = cuando(103, "Es que ya") - .1; im = sala13(t)
    if t < b: cara(im, HA(4), 132, 20, t, None, "normal", 0)
    atril13(im); publico13(im, 0, 140, 7, 0); im = tinte(im, "ink", .18); return luz(im, 192, 120, 210 - 50 * cl((t - b) / 3) if t > b else 210, "ink", 90)


P += [(93, 0, s_expulsa), (94, 0, s_fin13), (95, 0, s_sala95), (96, 0, s_pidemas), (97, 0, s_circulo), (98, 0, s_circulo2), (99, 0, s_68mil), (100, 0, s_bancos), (101, 0, s_juez), (102, 0, s_granjas), (103, 0, s_esperar)]


# ============ 10. EL JURADO ============
def s_sioux(t):
    b = cuando(104, "En la puerta") - .1; im = banco_pt("dia", "JUZGADO").copy(); entra(im, placa("OTOÑO DE 1933", "ink", "gold"), t, ini(104), 8, 30, -150)
    if t > b: k = sale(t - b, .5); gente13(im, t, 372, 206 + 60 * (1 - k), 14, 27, 2, k=1.2, bote=1); publico13(im, t, 166 + 60 * (1 - k), 7, 1)
    t < b and t > cuando(104, "Sioux") - .1 and pone(im, placa("SIOUX CITY, IOWA", "ink", "gold", t=16), t, cuando(104, "Sioux") - .1, 192, 146); return im


son(ini(104), "campana", .6); son(cuando(104, "En la puerta"), "viva", .35)


def s_vitorean(t):
    b = cuando(105, "se quitan") - .1; im = banco_pt("dia", "JUZGADO").copy(); q = cl((t - ini(105)) / 2.0); osc(im, 5, 380 - 180 * q, 196, "anda" if q < 1 else "viva" if t > b else "pie", int(t * 7), True, k=1.8); publico13(im, t, 150, 7, 0, t > b, 4 if t > b else 0)
    t > b and confeti(im, t, 30); return im


pasos(ini(105), ini(105) + 2, .24, .7); son(cuando(105, "se quitan"), "zas", .8); son(cuando(105, "y lo vitorean"), "viva", .9)


_JUR = ("gr0", "gra0", "gr2", "gr3", "gra1", "gr1")


def _jurado(t, fuera=(), t0=0, gesto="normal", mira=0, alto=()):
    """El banquillo del jurado; los de fuera salen disparados por el muelle a partir de t0."""
    im = tribunal().copy()
    for k, q in enumerate(_JUR):
        x = -4 + 54 * k + (18 if k > 2 else 0); u = (t - t0) if k in fuera and t > t0 else 0
        if u: mira_(im, muelle13(max(10, int(70 * min(1, u * 5) * (1 + .2 * math.cos(u * 22) * math.exp(-u * 3))))), x + 60, 130)
        y = 52 - 560 * u * (1 if u else 0); y > -160 and cara(im, q, x, y, t + k, None, "sorpresa" if u else gesto, mira)
    pega(im, banquillo13(6, 384, 70), -1, 150); return im


def s_jurado(t):
    b, c = cuando(106, "Y dos") - .1, cuando(106, "Fuera") - .1; im = _jurado(t, (1, 4), c)
    if b < t < c: [pone(im, G_(recibo13(), .42), t, cuando(106, "han puesto") - .1, x, 148, dy=60) for x in (116, 292)]
    t < b and entra(im, placa("SE BUSCA JURADO", "ink", "gold", t=16), t, ini(106), 72, 14, 0, -40); return im


son(ini(106), "zas", .5); son(cuando(106, "han puesto"), "papel", .8); son(cuando(106, "Fuera"), "cuerda", 1.0); son(cuando(106, "Fuera") + .1, "zas", 1.0)


def s_prejuicios(t):
    b = cuando(107, "«Pues") - .1; im = tribunal().copy()
    if t < b: cara(im, "juz13", 132, 26, t, None, "firme", 0, b=.6 * abs(math.sin(t * 9)) if t > ini(107) + .8 else 0); estrado(im, 192, 220, 144); return im
    c = fin(107) - .35; cara(im, "jurx", 132, 58, t, 107 if t < c else None, "firme" if t < c else "sorpresa", 0); pega(im, banquillo13(3, 384, 50), -1, 176); t > c - .5 and dice(im, 214, 24, ("UN...",), 14, t=16); return im


son(ini(107) + .8, "maza", .5); son(cuando(107, "«Pues"), "pop", .5); son(fin(107) - .5, "tic", .6)


def s_nohace(t): im = tribunal().copy(); cara(im, "juz13", 132, 26, t, 108, "sorpresa", 0); brazo13(im, [(236, 160), (282, 104 + 4 * math.sin(t * 9))], "coal", "ink"); estrado(im, 192, 220, 144); im = tiembla(im, t, ini(108) + .05, 5); return im


son(ini(108), "maza", 1.1)


@lru_cache(None)
def _micromano(): return G_(micro13(), .8)


def s_abogado(t):
    b, c = cuando(109, "El suyo") - .1, cuando(109, "Y le pide") - .1; im = tribunal().copy(); q = sale(t - ini(109), .5)
    if t < c: cara(im, "aboh", 60 - 200 * (1 - q), 58, t, None, "pillo", 1); cara(im, HA(5), 236, 58, t, None, "normal" if t < b else "sorpresa", -1); pega(im, banquillo13(4, 384, 50), -1, 176); t > b and (flecha(im, 210, 40, 150, 58, "red"), pega(im, placa("EL SUYO", "white", "red", t=8), 192, 28)); return im
    cara(im, "aboh", 20, 58, t, None, "pillo", 1, b=.6 * abs(math.sin(t * 9))); cara(im, "jurx", 226, 58, t, None, "normal", -1); pega(im, banquillo13(4, 384, 50), -1, 176); k = sale(t - c - .1, .4); mira_(im, _micromano(), 90 + 110 * k, 136); return im


son(ini(109), "paso", .7); son(ini(109) + .25, "paso", .7); son(cuando(109, "El suyo"), "golpe", .7); son(cuando(109, "Y le pide") + .4, "bip", .7)


def s_maldito(t): im = tribunal().copy(); cara(im, "jurx", 132, 50, t, 110, "firme", 0); pega(im, banquillo13(3, 384, 50), -1, 176); mira_(im, micro13(), 192, 208); return im


def s_fuera(t):
    im = tribunal().copy(); u = max(0, t - ini(111) - .12); q = cl(u / .5); y = 58 - 500 * u; u and mira_(im, muelle13(max(10, int(80 * min(1, u * 5)))), 286, 150); y > -170 and cara(im, "jurx", 226, y, t, None, "sorpresa", 0)
    cara(im, "aboh", 20, 58, t, None, "sorpresa", 0); u > .5 and mira_(im, gira(_papelin(0), 20), 84, 152); pega(im, banquillo13(4, 384, 50), -1, 176); return im


son(ini(111) + .12, "cuerda", 1.0); son(ini(111) + .2, "zas", 1.0)


def s_expertos(t):
    b = cuando(112, "el plazo") - .1; im = tribunal().copy(); cara(im, "expe", 30, 58, t, None, "firme", 1, b=.6 * abs(math.sin(t * 9))); pega(im, banquillo13(4, 384, 50), -1, 176); pone(im, G_(arena13(), 1.25), t, ini(112) + .3, 280, 100, dy=-120); t > b and pone(im, placa("CADUCADO", "white", "red", t=16), t, cuando(112, "se le pasó") - .1, 280, 158, dy=30); return im


son(ini(112) + .4, "golpe", .7); son(cuando(112, "se le pasó"), "sello", 1.0)


def s_diez(t):
    b, c = cuando(113, "Otro") - .1, cuando(113, "Entre") - .1; im = tribunal().copy()
    if t < b: cara(im, "juz13", 132, 26, t, None, "firme", 0); estrado(im, 192, 220, 144); mira_(im, maza(40 * (1 - rebote(t - ini(113), .35))), 316, 130); pone(im, placa("10 AÑOS", "white", "red", t=24), t, ini(113) + .2, 192, 160); return tiembla(im, t, ini(113) + .18, 5)
    im = pared("choco", "brown").copy(); [cara(im, f"jz{k}", 8 + 124 * k, 76, t + k, None, "firme", 0, b=.5 * abs(math.sin(t * 8)) if k == 1 else 0) for k in range(3)]; t > c and (rotulin(im, 192, 14, 292, "COBRADO HASTA 1933", "700.000-800.000 $", "gold", 16)); return im


son(ini(113) + .12, "maza", 1.2); son(cuando(113, "Otro"), "zas", .5); son(cuando(113, "Entre"), "sello", .8)


@lru_cache(None)
def _sent2(): c = capa(250, 170); d = lapiz(c); d.rectangle((2, 2, 247, 167), fill=C["cream"], outline=C["ink"], width=2); texto(c, 125, 12, "SENTENCIA", 16, "ink", None, True); d = lapiz(c); r = random.Random(6); [d.line((16, y, 234 - r.randint(0, 50), y), fill=C["grey"], width=2) for y in range(38, 160, 10)]; return c


def s_absurdas(t):
    im = pared("choco", "brown").copy(); pega(im, _sent2(), 67, 14)
    [sella(im, s, t, cuando(114, w) - .1, x, y, q, a, 16) for s, w, x, y, q, a in (("FALSAS", "falsas", 150, 70, "wine", 6), ("FANTÁSTICAS", "fantásticas", 200, 106, "blue", -4), ("ABSURDAS", "absurdas", 190, 146, "red", 5))]; return im


son(ini(114), "papel", .8); [son(cuando(114, w), "sello", 1.1) for w in ("falsas", "fantásticas", "absurdas")]
P += [(104, 0, s_sioux), (105, 0, s_vitorean), (106, 0, s_jurado), (107, 0, s_prejuicios), (108, 0, s_nohace), (109, 0, s_abogado), (110, 0, s_maldito), (111, 0, s_fuera), (112, 0, s_expertos), (113, 0, s_diez), (114, 0, s_absurdas)]


# ============ 11. LA COSTUMBRE DE LA CASA ============
@lru_cache(None)
def _carcel():
    im = degradado([(0, "slate"), (90, "grey"), (150, "ice")]).copy(); d = lapiz(im); d.rectangle((40, 40, 344, 176), fill=C["grey"], outline=C["ink"], width=2); [d.rectangle((x, y, x + 23, y + 11), outline=C["slate"]) for y in range(42, 174, 12) for x in range(42 - 12 * ((y // 12) % 2), 340, 24) if x > 40 and x < 320]; [(d.rectangle((x, 24, x + 40, 176), fill=C["slate"], outline=C["ink"], width=2), d.polygon([(x - 5, 26), (x + 20, 6), (x + 45, 26)], fill=C["wine"], outline=C["ink"])) for x in (24, 320)]; [(d.rectangle((x, y, x + 24, y + 24), fill=C["ink"], outline=C["coal"], width=2), [d.line((x + 6 + 6 * j, y, x + 6 + 6 * j, y + 24), fill=C["ice"]) for j in range(3)]) for x in (84, 126, 234, 276) for y in (62, 110)]; d.rectangle((166, 96, 218, 176), fill=C["choco"], outline=C["ink"], width=3); [d.line((x, 98, x, 174), fill=C["slate"], width=2) for x in (178, 192, 206)]; d.rectangle((156, 76, 228, 92), fill=C["ink"], outline=C["gold"]); texto(im, 192, 80, "PRISIÓN", 8, "gold", None, True); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["tan"]); d.line((0, 176, W, 176), fill=C["ink"], width=2); return im


def s_rumor(t):
    b, c = cuando(115, "Y entre") - .1, cuando(115, "no está") - .1
    if t < b: im = _carcel().copy(); q = cl((t - ini(115) - .3) / 1.7); s = oscarito(5, "anda", int(t * 7)); q < 1 and fig(im, s, 20 + 172 * q, 196, k=1.3); fig(im, "guar0", -14 + 172 * q, 196, "anda", int(t * 7), k=1.3); entra(im, placa("ENERO DE 1935", "ink", "gold"), t, ini(115), 8, 12, -150); return im
    im = adrian13(t, "dia"); u = int((t - b) * 2.4); [fig(im, iow(k), 40 + 50 * k, 196 - (3 if k == u else 0), k=1.6) for k in range(7)]; k = min(5, u); dice(im, 40 + 50 * k, 60, ("PSS",) if t < c else ("¡NO ESTÁ!",) if k < 5 else ("¡NO ESTÁ!",), 14, t=8) if k < 5 or t < fin(115) else None; return im


pasos(ini(115) + .3, ini(115) + 2, .24, .6); son(cuando(115, "en la cárcel") + .9, "cerrojo", .7); [son(cuando(115, "Y entre") + .42 * k, "tic", .6) for k in range(6)]


def s_maniobra(t): im = girc(t, "wine", "red", v=3); cara(im, "gr2", 30, 72, t, 116, "pillo", 1, t > fin(116) - .3); cara(im, "gra1", 234, 72, t, None, "sorpresa", -1); return im


son(fin(116) - .25, "pop", .7)


_DIR = "alca"


def s_directora(t):
    b = cuando(117, "Y el director") - .1; c = cuando(117, "«Sigue") - .1; im = _carcel().copy() if t < b else pared("pine", "green").copy()
    if t < b: [fig(im, iow((3, 6, 2)[k]), 80 + 46 * k, 200, k=1.5) for k in range(3)]; [pega(im, gira(G_(micro13(), .5), -40), 96 + 46 * k, 120) for k in range(3)]; dice(im, 190, 44, ("¿SIGUE", "AHÍ?"), 14, t=8); return im
    cara(im, _DIR, 132, 60, t, 117 if t > c else None, "firme", 0); d = lapiz(im); d.rectangle((60, 180, 324, H), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((54, 172, 330, 182), fill=C["tan"], outline=C["ink"]); [mira_(im, gira(G_(micro13(), .7), a), x, 186) for x, a in ((110, -30), (150, -12), (234, 12), (276, 30))]; pega(im, placa("DIRECTOR", "ink", "gold"), 156, 190) if t < c else None; return im


son(ini(117), "flash", .6); son(ini(117) + .6, "flash", .5); son(cuando(117, "Y el director"), "cajon", .5)


def s_costumbre(t):
    b = cuando(118, "tenemos") - .1; im = celda().copy(); osc(im, 5, 300, 190, "sentado" if t > b else "pie", izq=True, k=1.5); cara(im, _DIR, 10, 66, t, 118, "firme" if t < b else "pillo", 1); s = felpudo13(); t > b and pone(im, s, t, b, 244, 184, dy=50); return im


son(cuando(118, "tenemos"), "golpe", .7); son(fin(118) - .3, "llaves", .8)


def s_chicago(t):
    b = cuando(119, "En abril") - .1
    if t < b: im = correos13().copy(); vuelan(im, _sobrecito(), t, ini(119), (-10, 90), (390, 70), 14, .12, 30, 1.0); return im
    im = despach13().copy(); c = cuando(119, "la policía") - .1; q = cl((t - c) / .8); fig(im, "milo", 214, 170, "viva" if t > c else "sentado", k=1.5); fig(im, "agen", 272, 170, "viva" if t > c else "sentado", izq=True, k=1.5); im.paste(despach13().crop((0, 146, W, H)).convert("RGB"), (0, 146)); [mira_(im, telefono40(), x, 140) for x in (240, 336)]
    t > c and [fig(im, f"guar{k}", -40 + (100 + 50 * k) * q, 200, "anda" if q < 1 else "senala", int(t * 8), k=1.7) for k in range(2)]; entra(im, placa("CHICAGO, ABRIL DE 1935", "ink", "gold"), t, b, 190, 4, 200) if t > b else None; return im


[son(ini(119) + .15 * k, "papel", .5) for k in range(10)]; son(cuando(119, "la policía"), "pito", .9); son(cuando(119, "la policía") + .3, "golpe", .8)


def s_efectivo(t):
    b = cuando(120, "Y otros") - .1
    if t < b: im = despach13().copy(); q = cl((t - ini(120)) / 1.2); [mira_(im, G_(fajo(5), 1.1), 100 + 32 * (k % 6) + 16 * (k // 6 % 2), 138 - 24 * (k // 6)) for k in range(int(18 * q))]; rotulin(im, 176, 14, 170, "EN EFECTIVO", miles(60000 * q) + " $", "gold", 16); return im
    im = _calle12b(t); q = sale(t - b - .1, .9); s = G_(camion_carta(int(t * 10) if q < .98 else 0), 1.0); pega(im, s, -190 + 250 * q, 190 - s.height); [fig(im, f"guar{k}", 312 + 34 * k, 194, "senala", izq=True, k=1.5) for k in range(2)]; pone(im, placa("40.000 $", "ink", "gold", t=16), t, b + .8, 146, 50, dy=-40); return im


def _calle12b(t): return calle9("dia", True, 3).copy()


@lru_cache(None)
def camion_carta(p=0):
    c = capa(176, 96); d = lapiz(c); d.rectangle((4, 10, 116, 74), fill=C["green"], outline=C["ink"], width=2); texto(c, 60, 20, "MENSAJERÍA", 8, "gold", None, True); [c.alpha_composite(G_(saco8(), .7), (10 + 34 * k, 34)) for k in range(3)]; d = lapiz(c); d.rectangle((116, 30, 150, 74), fill=C["green"], outline=C["ink"], width=2); d.rectangle((122, 36, 142, 54), fill=C["ice"], outline=C["ink"]); d.rectangle((150, 50, 170, 74), fill=C["green"], outline=C["ink"], width=2); d.ellipse((164, 54, 172, 62), fill=C["gold"], outline=C["ink"])
    for x in (20, 126): d.ellipse((x, 62, x + 30, 92), fill=C["ink"]); d.ellipse((x + 8, 70, x + 22, 84), fill=C["sand"]); a = p * math.pi / 4; d.line((x + 15 - 6 * math.cos(a), 77 - 6 * math.sin(a), x + 15 + 6 * math.cos(a), 77 + 6 * math.sin(a)), fill=C["ink"], width=2)
    return c


[son(ini(120) + .1 * k, "moneda", .5) for k in range(12)]; son(cuando(120, "Y otros"), "humo", .6); son(cuando(120, "Y otros") + .8, "zas", .9); son(cuando(120, "Y otros") + .9, "pito", .7)


@lru_cache(None)
def _tromp(n):
    c = capa(W, H); [fig(c, iow(k * 3 + k // 9), 22 + 36 * (k % 10) + (k // 10 % 2) * 14, 120 + 20 * (k // 10), k=1.15) for k in range(n)]; return c


def s_41(t):
    b, c = cuando(121, "A un candidato") - .1, cuando(121, "porque") - .1
    if t < b: im = tribunal().copy(); q = cl((t - ini(121) - .5) / 1.4); im.alpha_composite(_tromp(int(41 * q))); pega(im, banquillo13(6, 384, 50), -1, 168); rotulin(im, 192, 14, 160, "ACUSADOS", str(int(41 * q)), "gold", 16); return im
    if t < c: im = _jurado(t, (3,), c - .25, "normal"); return im
    im = hotel13().copy(); q = cl((t - c) / 1.6); fig(im, "jurh", 60 + 100 * q, 204, "anda" if q < 1 else "pie", int(t * 7), k=1.5); mira_(im, gira(G_(llave(), 2.0), 90), 96 + 100 * q, 150); return im


FIGURAS["jurh"] = FIGURAS["iow3"]
[son(ini(121) + .5 + .1 * k, "tic", .6) for k in range(14)]; son(cuando(121, "porque") - .3, "cuerda", .9); son(cuando(121, "el hotel Drake") - .1, "campana", .7)


def s_charlie(t):
    b, c = cuando(122, "Su abogado") - .1, cuando(122, "Charlie") - .15; im = tribunal().copy()
    if t < b: im.alpha_composite(_tromp(41)); pega(im, banquillo13(6, 384, 50), -1, 168); return luz(im, 192, 130, 150, "ink", 80)
    if t < c: cara(im, "barn", 132, 58, t, None, "normal", 0, b=.6 * abs(math.sin(t * 9))); pega(im, banquillo13(4, 384, 50), -1, 176); return im
    cara(im, "char", 132, 58, t, None, "normal", 0); pega(im, banquillo13(4, 384, 50), -1, 176); entra(im, placa("CHARLIE JONES", "ink", "gold", t=16), t, c, 88, 18, 0, -40); return im


son(cuando(122, "Charlie"), "pop", .6)


def s_padre(t):
    b = cuando(123, "Y los puso") - .1; im = cocina13("tarde").copy() if t < b else pared("choco", "brown").copy()
    if t < b: cara(im, "char", 40, 66, t, None, "normal", 1); _mesac(im, 184); pone(im, G_(sobre8(130, 80, True, "DE PAPÁ"), 1), t, ini(123) + .2, 270, 130); return im
    cara(im, "char", 20, 72, t, None, "normal", 1); pega(im, G_(ranura13(), 1.3), 200, 34); q = cl((t - b - .2) / .9); s = G_(sobre8(130, 80, True, "DE PAPÁ"), .7); y = 40 + 46 * q; c = capa(W, H); mira_(c, s, 288, y); a = np.array(c); a[106:] = 0; im.alpha_composite(Image.fromarray(a)); return im


son(ini(123) + .2, "papel", .8); son(cuando(123, "Y los puso") + .4, "papel", .7); son(cuando(123, "Y los puso") + 1.1, "golpe", .5)


def s_deverdad(t):
    b = cuando(124, "Y se la") - .1; im = pared("choco", "brown").copy(); pega(im, G_(ranura13(), 1.0), 236, 66); cara(im, "char", 60, 72, t, None, "normal" if t < b else "pena", 1 if t < b else 0); return luz(im, 130, 130, 210 - 40 * cl((t - b) / 1.5) if t > b else 210, "ink", 90)


P += [(115, 0, s_rumor), (116, 0, s_maniobra), (117, 0, s_directora), (118, 0, s_costumbre), (119, 0, s_chicago), (120, 0, s_efectivo), (121, 0, s_41), (122, 0, s_charlie), (123, 0, s_padre), (124, 0, s_deverdad)]


# ============ 12. EL ÚLTIMO DRAKE ============
def s_fijado(t):
    b, c = cuando(125, "Al principio") - .1, cuando(125, "Después") - .1; im = pared("navy", "blue").copy()
    if t < b: presentador(im, 26, 84, t, 125, "pillo", 1); [osc(im, k, 210 + 60 * k, 200, k=1.4) for k in range(3)]; return im
    n = 6; d = lapiz(im); q = cl((t - b) / (fin(125) - b - .8))
    for k in range(n):
        if q * n >= k: x = 34 + 63 * k; osc(im, k, x, 178, k=1.35); (k and destello(im, x + (12, 12, 4, -10, 8, 22)[k], (0, 100, 108, 140, 100, 82)[k], t))
    entra(im, placa("CONOCE AL HEREDERO", "ink", "white"), t, b, 12, 34, -180); t > c and entra(im, placa("LO HEREDA TODO", "ink", "gold"), t, c, 236, 34, 180); return im


son(ini(125), "zas", .5); [son(cuando(125, "Al principio") + .75 * k, "pop", .7) for k in range(6)]


def s_nombre(t):
    b, c = cuando(126, "Se iba") - .1, cuando(126, "Y ya") - .1; im = girc(t, "wine", "choco", v=2)
    if t < c: cara(im, HA(5), 132, 84, t, None, "normal" if t < b else "pillo", 0); pone(im, placa("OSCAR HARTZELL", "ink", "white", t=16), t, ini(126), 192, 32, dy=-40) if t < b else pone(im, placa("FRANCIS DRAKE", "ink", "gold", t=16), t, b, 192, 32, dy=-40); return im
    pone(im, G_(escudo13(), 1.35), t, c, 192, 100, dy=-160); return im


son(ini(126), "pop", .6); son(cuando(126, "Se iba"), "sello", .9); son(cuando(126, "Y ya"), "campana", .8)


def s_levanta(t):
    b, c = cuando(127, "No ha") - .1, cuando(127, "Y de pronto") - .1; im = tribunal().copy(); im.alpha_composite(_tromp(30)); q = sale(t - c, .5) if t > c else 0; im = tinte(im, "ink", .35 + .15 * q); cara(im, HA(5), 132, 106 - 50 * q, t, None, "normal", 0); pega(im, banquillo13(6, 384, 50), -1, 176); t < b and entra(im, placa("FEBRERO DE 1936", "ink", "gold"), t, ini(127), 8, 24, -160); return im


son(cuando(127, "Y de pronto") + .1, "paso", .7)


@lru_cache(None)
def _sala12(k=1.5):
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.line((x, 0, x, H), fill=C["choco"], width=2) for x in range(12, W, 40)]; d.rectangle((0, 0, W, 9), fill=C["tan"], outline=C["ink"]); a = np.array(im); s = G_(soloson13(), k); L = capa(W, H); pega(L, s, 276 - s.width // 2, 186 - s.height); m = (np.array(L)[..., 3] > 0); a[m] = C["choco"]; a[m & (np.indices(m.shape).sum(0) % 2 == 0)] = C["ink"]; return Image.fromarray(a)


def _responsable(n, gesto="firme", s=None):
    def f(t): im = _sala12(round(1.05 + .1 * (n - 128) + .08 * cl((t - ini(n)) / 1.4), 2)).copy(); cara(im, HA(5), 40, 62, t, n, gesto, 0); pega(im, banquillo13(4, 384, 50), -1, 180); s and entra(im, placa(s, "ink", "gold", t=16), t, ini(n) + .15, 12, 24, -260); return im
    f.__name__ = f"s_resp{n}"; return f


def s_traicion(t):
    b = cuando(132, "«No") - .1; im = _sala12().copy(); cara(im, HA(5), 40, 62, t, 132 if t > b else None, "firme", 0 if t > b else 1); pega(im, banquillo13(4, 384, 50), -1, 180); return luz(im, 170, 110, 260 - 90 * cl((t - b) / 2), "ink", 100) if t > b else im


@lru_cache(None)
def _consulta():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); d.rectangle((0, 0, W, 70), fill=C["white"]); d.line((0, 100, W, 100), fill=C["sky"], width=2); d.rectangle((160, 24, 224, 88), fill=C["sky"], outline=C["slate"], width=3); [d.line((x, 26, x, 86), fill=C["slate"], width=2) for x in (176, 192, 208)]; return im


def s_psiq(t):
    b = cuando(133, "Y contesta") - .1; im = _consulta().copy()
    if t < b: cara(im, "psi0", 0, 72, t, None, "normal", 1, b=.5 * abs(math.sin(t * 8)) if t > cuando(133, "le preguntan") - .1 else 0); cara(im, "psi1", 96, 72, t + 1, None, "normal", 1); cara(im, HA(5), 248, 72, t, None, "normal", -1); return im
    cara(im, HA(5), 132, 72, t, None, "normal", 0, b=.6 * abs(math.sin(t * 8)) if t < fin(133) else 0); return im


def s_enfermo(t):
    a, z = cuando(134, "No se sabe") - .1, fin(134); im = _consulta().copy(); k = cl((t - a) / (z - a)); s0 = hartzell(0, False, "oscv", 0, parpadeo(t, 2), 0, "pena"); s1 = hartzell(5, False, "osc", 0, parpadeo(t, 2), 0, "normal"); pega(im, s0, 108, 46)
    k < 1 and se_borra(im, s1, 108, 46, round(1 - k, 2)); return im


def s_murio13(t):
    b = cuando(135, "en 1943") - .1; im = hospit13().copy(); d = lapiz(im); d.rounded_rectangle((156, 108, 204, 134), 8, fill=C["white"], outline=C["slate"], width=2); s = capa(140, 60); _stetson(lapiz(s), 70, 44); pega(im, G_(s, .55), 262, 106); return luz(im, 220, 120, 260 - 120 * cl((t - ini(135)) / 4), "ink", 110)


def s_siendoel(t):
    b = cuando(136, "Y acabó") - .1; im = pared().copy(); q = round(cl((t - b) / 1.4), 2) if t > b else 0; s = G_(heredero13(), 1.25); pega(im, s, 192 - s.width // 2, 8)
    if q: c = capa(124, 150); d = lapiz(c); d.rectangle((9, 9, 114, 140), fill=C["wine"], outline=C["ink"], width=2); h = G_(hartzell(5, True, "osc", 0, False, 0, "normal"), .84); m = capa(124, 150); pega(m, h, 62 - h.width // 2, 140 - h.height); a = np.array(m); a[140:] = 0; a[:, :10] = 0; a[:, 114:] = 0; c.alpha_composite(Image.fromarray(a)); c = G_(c, 1.25); se_borra(im, c, 192 - s.width // 2, 8, q)
    return im


P += [(125, 0, s_fijado), (126, 0, s_nombre), (127, 0, s_levanta), *[(n, 0, _responsable(n, s=s)) for n, s in ((128, None), (129, None), (130, "+ INTERESES"), (131, "+ UN EXTRA"))], (132, 0, s_traicion), (133, 0, s_psiq), (134, 0, s_enfermo), (135, 0, s_murio13), (136, 0, s_siendoel)]


# ============ 13. LA DIRECCIÓN ============
def s_prometido(t):
    b = cuando(137, "¿Dónde") - .1; im = giro(t, "navy", "dusk", 3); presentador(im, 26, 84, t, 137, "pillo", 1); t > b and (pone(im, G_(mapates13(), 1.4), t, b, 268, 104), pone(im, placa("¿DÓNDE?", "white", "red", t=16), t, b + .3, 268, 34, dy=-30)); return im


son(cuando(137, "¿Dónde"), "papel", .9); son(cuando(137, "¿Dónde") + .3, "pop", .8)


def s_acuerdate(t): q = cl((t - ini(138) - .3) / .7); im = giro(t, "dusk", "navy", 3); p = pergamino((("NINGUNA", "wine"), ("DISCUSIÓN", "wine")), 120, 60); mira_(im, G_(p, 1 + .35 * q), 192, 150 - 82 * sale(q, 1)); B = bolsillo13(); pega(im, B.crop((0, 8, B.width, B.height)), 115, 122); return im


son(ini(138) + .3, "pop", .8); son(ini(138) + .45, "papel", .9)


@lru_cache(None)
def _mantel(q): c = capa(260, 46); d = lapiz(c); d.polygon([(0, 6 + q), (130, 12), (259, 6 - q), (259, 30 - q), (130, 40), (0, 30 + q)], fill=C["white"], outline=C["ink"], width=2); [d.line((x, 12, x, 34), fill=C["ice"], width=2) for x in range(16, 250, 22)]; [d.ellipse((x, 18, x + 12, 28), fill=C["gold"], outline=C["ink"]) for x in (74, 124, 174)]; return c


def s_tribunales(t):
    b = cuando(139, "Pero aquello") - .1; q = int(5 * math.sin(t * 11)) if t < b else 0; im = camarote().copy() if t < cuando(139, "acabaron") - .1 else tribunal().copy(); g = "firme" if t < b else "normal"; cara(im, ELI, 4 + q, 62, t, None, g, 1, b=.6 * abs(math.sin(t * 9)) if t < b else 0); cara(im, THO, 260 + q, 62, t, None, g, -1, b=.6 * abs(math.sin(t * 9 + 1.6)) if t < b else 0)
    pega(im, _mantel(q), 62 + q, 148); t < b and [texto(im, 192 + 30 * math.cos(t * 7 + k * 2), 66 + 16 * math.sin(t * 9 + k * 2), "!", 16, "gold", centro=True, sombra="ink") for k in range(3)]; sella(im, "RESUELTO", t, cuando(139, "se resolvió") - .1, 192, 92, "green", 6, 16); return im


[son(ini(139) + .8 + .35 * k, "zas", .5) for k in range(5)]; son(cuando(139, "se resolvió"), "sello", 1.1)


def s_3siglos(t): im = pared("choco", "brown").copy(); mira_(im, G_(carpeta("DRAKE", 118, 80), 1.3), 192, 104); telaranas(im, 116, 54, 70, 1, 1); telaranas(im, 268, 54, 50, -1, 1); pone(im, placa("HACE MÁS DE 3 SIGLOS", "ink", "gold", t=8), t, ini(140) + .1, 192, 30, dy=-30); return im


son(ini(140) + .1, "papel", .6)


def s_buckland(t):
    b, c = cuando(141, "Está en") - .1, cuando(141, "Fue pasando") - .1
    if b < t < c: im = mapa_britania().copy(); pone(im, pin("red"), t, b + .2, *_DEV, dy=-90); t > cuando(141, "Devon") - .1 and pone(im, placa("DEVON", "ink", "gold", t=16), t, cuando(141, "Devon") - .1, 92, 160); return im
    im = buckland13(t, "dia" if t < b else "viejo")
    if t < b: entra(im, placa("BUCKLAND", "ink", "gold", t=16), t, cuando(141, "Buckland") - .1, 128, 184 - 24, 0, 60); return im
    q = (t - c) / (fin(141) - c); k = min(4, int(q * 5)); x0, y0, x1, y1 = VENT13; v = Image.new("RGBA", (W, H), C["gold"]); f = (ELI, THO, "gra2", "wili", "lady13")[k]; cara(v, f, 132, 72, t, None, "normal", 0); m = v.crop((150, 78, 234, 180)).resize((x1 - x0 + 1, y1 - y0 + 1), Image.NEAREST); im.paste(m.convert("RGB"), (x0, y0)); im = im.crop((132, 54, 336, 169)).resize((W, H), Image.NEAREST).convert("RGBA"); pega(im, placa(str((1600, 1700, 1800, 1900, 1930)[k]), "ink", "gold", t=16), 14, 160); return im


_DEV = (176, 158)
son(cuando(141, "Buckland"), "campana", .7); son(cuando(141, "Está en") + .3, "golpe", .7); [son(cuando(141, "Fue pasando") + .52 * k, "tic", .8) for k in range(5)]


def tono_reg(r): a = np.array(r); m = a[..., 3] > 0; q = (a[..., 0].astype(int) + a[..., 1] + a[..., 2]) > 200; a[m & q] = C["ice"]; a[m & ~q] = C["slate"]; return Image.fromarray(a)


@lru_cache(None)
def _regar(p=0):
    """La señora de Buckland, de cuerpo entero, con su regadera."""
    c = capa(76, 84); s = chica("blue", "sky", "white", "pie", 0, False); s = G_(s, 1.0); c.alpha_composite(s, (2, 10)); r = regadera(); r = G_(r, 26 / max(r.width, 1)) if r.width > 30 else r; c.alpha_composite(tono_reg(r), (40, 36)); return c


def s_senora(t):
    b = cuando(142, "en la casa") - .1; im = maiz(t, "tarde", False, False, True); gente13(im, t, 374, 196, 15, 26, k=1.4, bote=.5)
    q = sale(t - b, .5) if t > b else 0; R = jardin13().copy(); fig(R, _regar(), 90, 200, k=1.7); d = lapiz(R); [d.line((146 + k * 4 + 3 * math.sin(k), 150 + (t * 60 + k * 9) % 34, 147 + k * 4, 154 + (t * 60 + k * 9) % 34), fill=C["sky"], width=2) for k in range(7)]; R = R.crop((20, 0, 210, H))
    if q: x = int(194 + 190 * (1 - q)); im.paste(R.convert("RGB"), (x, 0)); d = lapiz(im); d.rectangle((x - 5, 0, x, H), fill=C["cream"], outline=C["ink"])
    entra(im, placa("ESPERANDO", "ink", "white"), t, ini(142) + .3, 10, 32, -120); t > b and entra(im, placa("REGANDO", "ink", "gold"), t, b + .5, 310, 32, 90); return im


son(ini(142), "zas", .4); son(cuando(142, "en la casa"), "pop", .7); son(cuando(142, "vivía") , "gaviota", .3)


def s_apellido(t):
    b, c = cuando(143, "Murió") - .1, cuando(143, "Fue la") - .1; im = jardin13().copy(); cara(im, "lady13", 132, 72, t, None, "pillo" if t < b else "normal", 0); entra(im, placa("SEÑORA DRAKE", "ink", "gold", t=16), t, ini(143) + .3, 96, 16, 0, -50)
    if t > c: im = buckland13(t, "tarde", t < fin(143) - .4); entra(im, placa("1937", "ink", "gold", t=16), t, c, 14, 24, -90)
    return im


son(cuando(143, "Drake"), "campana", .5); son(fin(143) - .35, "apaga", .4)


def s_direccion(t):
    b, c = cuando(144, "Tenía") - .1, cuando(144, "Y un") - .1
    if t < b: im = tinte(interrog13(), "ink", .2); cara(im, HA(4), 132, 66, t, None, "pillo", (-1, 1)[int(t * 2) % 2]); sella(im, "NO", t, b - .7, 192, 110, "red", 8, 24); return im
    im = buckland13(t, "dia"); pone(im, G_(direccion13(), 1.1), t, b, 74, 164, dy=60); t > c and [destello(im, x, y, t + x) for x, y in ((276, 190), (320, 180), (350, 200), (300, 206))]; t > c and pajaros(im, t); return im


son(cuando(144, "Tenía") - .75, "sello", .9); son(cuando(144, "Tenía"), "golpe", .8); son(cuando(144, "Y un"), "brillo", .5)


@lru_cache(None)
def _taqb(): c = capa(74, 84); d = lapiz(c); d.rectangle((6, 22, 66, 82), fill=C["green"], outline=C["ink"], width=2); d.polygon([(0, 24), (36, 4), (72, 24)], fill=C["wine"], outline=C["ink"]); d.rectangle((14, 42, 58, 62), fill=C["ink"], outline=C["cream"], width=2); texto(c, 37, 29, "ENTRADA", 8, "gold", None, True); return c


def s_visitar(t):
    c = cuando(145, "Y la entrada") - .1; im = buckland13(t, "dia"); pega(im, G_(_taqb(), 1.2), 6, 96); [fig(im, hoy(k, izq=True), 104 + 34 * k - 6 * ((t - ini(145)) * .8), 206 - 1.2 * abs(math.sin(t * 4 + k)), k=1.2) for k in range(7)]
    if t > c: balanza(im, 270, 40, .75, (moneda(9),), (G_(saco8(), .9),), .8); pega(im, placa("ENTRADA", "ink", "white"), 164, 22); pega(im, placa("ABOGADO", "ink", "gold"), 300, 22)
    return im


son(ini(145), "campana", .5); pasos(ini(145) + .3, ini(145) + 2, .3, .4); son(cuando(145, "Y la entrada") + .2, "moneda", .9)


def s_robado(t):
    b, c = cuando(146, "Se lo") - .1, cuando(146, "Que lo") - .1; im = mundo13().copy(); x = ve(t, b, b + 1.0, 180, 172) if t < c else 0; A, B, D_ = (180, 40), (178, 62), (124, 150)
    if t < b: p = A
    elif t < c: q = cl((t - b) / 1.0); p = (A[0] + (B[0] - A[0]) * q + 40 * math.sin(q * math.pi), A[1] + (B[1] + 20 - A[1]) * q)
    else: q = cl((t - c) / 1.4); p = (B[0] + (D_[0] - B[0]) * q, B[1] + 20 + (D_[1] - B[1] - 20) * q - 40 * math.sin(q * math.pi))
    pega(im, placa("DRAKE", "ink", "white"), 218, 24); t > b and pega(im, placa("ESPAÑA", "ink", "gold"), 218, 70); t > c + 1 and pega(im, placa("AMÉRICA", "ink", "gold"), 24, 146); mira_(im, G_(cofre9(), .8), *p); return im


son(ini(146), "pop", .5); son(cuando(146, "Se lo"), "zas", .8); son(cuando(146, "Que lo"), "zas", .8); son(cuando(146, "Que lo") + 1.4, "golpe", .6)


def s_dejamos(t):
    im = pared("navy", "blue").copy(); u = lambda k: 6 * math.sin(t * 2 + k); cara(im, DRA, 2, 72, t, None, "normal", 0, b=.3); cara(im, ESP, 254, 72, t, None, "normal", 0, b=.3); presentador(im, 128, 84, t, 147, "pillo", 0); [nota13(im, x + u(k), 46 - 12 * ((t * .8 + k * .4) % 1)) for k, x in enumerate((60, 318))]; return im


def nota13(im, x, y): d = lapiz(im); d.ellipse((x - 5, y, x + 3, y + 6), fill=C["gold"], outline=C["ink"]); d.line((x + 2, y + 3, x + 2, y - 12), fill=C["gold"], width=2); d.line((x + 2, y - 12, x + 9, y - 8), fill=C["gold"], width=2)


son(ini(147) + .1, "silbato", .25)
P += [(137, 0, s_prometido), (138, 0, s_acuerdate), (139, 0, s_tribunales), (140, 0, s_3siglos), (141, 0, s_buckland), (142, 0, s_senora), (143, 0, s_apellido), (144, 0, s_direccion), (145, 0, s_visitar), (146, 0, s_robado), (147, 0, s_dejamos)]


# ============ 14. TU HERENCIA ============
_MOV = (("MILLONES", "red"), ("PARA USTED", "ink"), ("HURGENTE", "red"))


def s_tuherencia(t):
    b, c = cuando(148, "Llega") - .1, cuando(148, "Un abogado") - .1; im = giro(t, "sky", "blue", 4); v = 3 * math.sin(t * 60) if b < t < b + .5 else 0; mira_(im, G_(movil13(_MOV if t > b else ()), 1.0), 280 + v, 104) if t < c else mira_(im, movil13(_MOV), 96, 104)
    if t < c: presentador(im, 26, 84, t, 148, "pillo", 0 if t < b else 1)
    else: cara(im, LET, 232 + 160 * (1 - sale(t - c, .4)), 72, t, None, "pillo", -1)
    return im


son(cuando(148, "Llega"), "bip", 1.0); son(cuando(148, "Llega") + .25, "bip", .8); son(cuando(148, "Un abogado"), "zas", .7)


def s_pariente(t):
    b, c = cuando(149, "con tu") - .1, cuando(149, "Y unos") - .1; im = pared("wine", "mag").copy(); d = lapiz(im); s = silueta(retrato("milo"), "ink"); d.rectangle((40, 20, 172, 166), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((48, 28, 164, 158), fill=C["sand"], outline=C["ink"], width=2); m = capa(W, H); pega(m, s, 46, 28); a = np.array(m); a[158:] = 0; im.alpha_composite(Image.fromarray(a)); texto(im, 107, 92, "?", 24, "gold", centro=True)
    pone(im, placa("PARIENTE LEJANO", "ink", "white"), t, ini(149), 278, 44); pone(im, placa("SIN HIJOS", "ink", "white"), t, cuando(149, "sin hijos") - .1, 278, 66); t > b and pone(im, placa("TU APELLIDO", "ink", "gold"), t, b, 278, 88); t > c and ([mira_(im, G_(fajo(5), 1.1), 228 + 34 * (k % 4), 160 - 24 * (k // 4)) for k in range(min(8, 1 + int((t - c) * 9)))]); return im


[son(cuando(149, w), "pop", .7) for w in ("Un pariente", "sin hijos", "con tu")]; [son(cuando(149, "Y unos") + .11 * k, "moneda", .5) for k in range(8)]


def _barra99(im, v, x=22, y=30): pega(im, placa("TU PARTE", "ink", "gold"), x, y); d = lapiz(im); d.rectangle((x, y + 16, x + 192, y + 36), fill=C["ink"], outline=C["white"], width=2); d.rectangle((x + 3, y + 19, x + 3 + 186 * v, y + 33), fill=C["mint"]); texto(im, x + 96, y + 22, f"{int(100 * v)} %", 8, "white", centro=True)


def s_tasas(t):
    b = cuando(150, "Solo faltan") - .1; im = giro(t, "navy", "blue", 4); _barra99(im, .99 * cl((t - ini(150)) / 1.0)); cara(im, LET, 236, 72, t, None, "pillo", -1, b=.6 * abs(math.sin(t * 9))); t > b and vuelan(im, moneda(8), t, b, (90, 160), (280, 150), 12, .2, 50, .6, 0); return im


son(ini(150) + 1.0, "bip", .8); [son(cuando(150, "Solo faltan") + .3 + .2 * k, "moneda", .7) for k in range(5)]


_PIS = ((("1", "PRIMERO", "PAGAS TÚ"), "red"), (("2", "NO SE LO", "CUENTES A", "NADIE"), "blue"), (("3", "SIEMPRE", "FALTA MUY", "POCO"), "green"))


def _pistas(im, t, T): [pone(im, tierno13(*_PIS[k]), t, a, 68 + 124 * k, 96, dy=130) for k, a in enumerate(T) if a is not None]


def s_pistas(t): im = pared("navy", "blue").copy(); T = (cuando(151, "Una") - .1, cuando(151, "Dos") - .1, None); pone(im, placa("TRES PISTAS", "ink", "gold", t=16), t, ini(151), 192, 24, dy=-40); _pistas(im, t, T); return im


[son(cuando(151, w), "golpe", .8) for w in ("Una", "Dos")]


def s_pista3(t): im = pared("navy", "blue").copy(); pega(im, placa("TRES PISTAS", "ink", "gold", t=16), 192 - 97, 12); _pistas(im, t, (0, 0, ini(152) - .05)); return im


son(ini(152), "golpe", .9)


def s_notario(t):
    im = notaria13().copy(); cara_ = Image.new("RGBA", (W, H)); cara(cara_, "nota", 244, 26, t, None, "normal", -1); a = np.array(cara_); a[112:] = 0; im.alpha_composite(Image.fromarray(a)); [fig(im, hoy(k, izq=False), 30 + 34 * k, 196, k=1.2) for k in range(5)]
    [pone(im, placa(s, "ink", "white"), t, cuando(153, w) - .1, x, 100, dy=-20) for s, w, x in (("PAPELES", "papeles", 50), ("NOTARIO", "notario", 130), ("IMPUESTOS", "impuestos", 214))]; return im


son(ini(153), "tic", .5); [son(cuando(153, w), "sello", .7) for w in ("papeles", "notario", "impuestos")]


def s_desconocido(t):
    b = cuando(154, "por adelantado") - .1; im = notaria13().copy(); q = sale(t - ini(154), .5); cara(im, LET, 132 + 260 * (1 - q), 72, t, None, "pillo", 0, b=.6 * abs(math.sin(t * 9))); t > b and (cruz(im, 192, 120, 60, 12), pega(im, placa("POR ADELANTADO", "white", "red"), 132, 180)); return im


son(ini(154), "zas", .6); son(cuando(154, "por adelantado"), "tacha", 1.0)


def s_pregunta(t):
    b = cuando(155, "¿Dónde") - .15; im = interrog13().copy() if t < b else girc(t, "wine", "red", v=4)
    if t < b: cara(im, "in13", 40, 72, t, None, "firme", 1, b=.6 * abs(math.sin(t * 9))); pega(im, gato13(int(3 * math.sin(t * 2))), 240, 130); return im
    q = (t - b) / max(.1, fin(155) + .3 - b); x = 230 - 40 * math.sin(q * 6); cara(im, LET, x, 72, t, None, "sorpresa", -1); s = placa("¿DÓNDE ESTÁ?", "ink", "gold", t=16); mira_(im, G_(s, 1 + .1 * math.sin(t * 9)), 104 - 30 * math.sin(q * 6), 74); return im


son(cuando(155, "¿Dónde"), "golpe", .9)


def s_ninguna(t):
    b = cuando(156, "no está") - .1; im = girc(t, "wine", "red", v=4); k = round(1 - cl((t - b) / 1.0), 2) if t > b else 1; s = letrado13(0, False, -1, "susto"); se_borra(im, s, 224, 48, k); [mira_(im, placa("¿DÓNDE ESTÁ?", "ink", "gold"), x, y) for j, (x, y) in enumerate(((70, 40), (300, 30), (80, 160), (320, 176), (180, 100))) if t > ini(156) + .15 * j]; return im


[son(ini(156) + .15 * k, "pop", .6) for k in range(5)]; son(cuando(156, "no está") + .1, "humo", .8)


def s_017(t):
    b = cuando(157, "En España") - .1
    if t < b: im = girc(t, "slate", "coal", v=2); q = cl((t - ini(157)) / 2.4); mira_(im, G_(saco8(), 1.3), 280, 120); vuelan(im, billete8(40, 20), t, ini(157) + .3, (80, 140), (270, 100), 5, .3, 40, .6); t > cuando(157, "no pongas") - .1 and (cruz(im, 280, 116, 46, 12), pone(im, placa("NO PONGAS MÁS", "white", "red", t=16), t, cuando(157, "no pongas") - .1, 192, 34, dy=-40)); return im
    im = girc(t, "blue", "navy", v=2); _tel017(im, sum(t > a for a in _T017)); return im


_T017 = (cuando(157, "cero") - .1, cuando(157, "uno,") - .1, cuando(157, "siete") - .15)


def _tel017(im, n):
    d = lapiz(im); d.rounded_rectangle((92, 24, 292, 148), 14, fill=C["white"], outline=C["ink"], width=3); n and pega(im, G_(_num("017"[:n]), 2), 122, 48); texto(im, 192, 126, "INCIBE", 8, "blue", None, True)


@lru_cache(None)
def _num(s): c = capa(80, 32); texto(c, 1, 4, s, 24, "red", None); return c


son(cuando(157, "no pongas"), "tacha", 1.0); [son(a, "tecla", 1.0) for a in _T017]


def s_gratis(t):
    b = cuando(158, "y no te") - .1; im = girc(t, "blue", "navy", v=2)
    if t < b: _tel017(im, 3); pone(im, placa("GRATIS", "white", "green", t=24), t, ini(158), 192, 162); return im
    mira_(im, alfiletero13(), 192, 176); mira_(im, alfiler_tel(), 192, 92 + 2 * math.sin(t * 5)); [pega(im, cabeza_alf(k, True), 60 + 214 * k, 84) for k in (0, 1)]; return im


son(ini(158), "campana", .8); son(cuando(158, "cabeza de"), "pop", .8)
P += [(148, 0, s_tuherencia), (149, 0, s_pariente), (150, 0, s_tasas), (151, 0, s_pistas), (152, 0, s_pista3), (153, 0, s_notario), (154, 0, s_desconocido), (155, 0, s_pregunta), (156, 0, s_ninguna), (157, 0, s_017), (158, 0, s_gratis)]


# ============ 15. EL CIERRE ============
def s_sobrevivio(t): im = pared("choco", "brown").copy(); s = percha13(); q = cl((t - ini(159) - .7) / .6); mira_(im, s.crop((0, 0, 150, 12)), 192, 58); h = capa(150, 96); _stetson(lapiz(h), 75, 58); mira_(im, h, 192 + 200 * q ** 2, 92 - 20 * math.sin(q * 3)); q > 0 and brazo13(im, [(390 + 60 * q, 190), (262 + 220 * q ** 2, 108)], "slate", "coal"); return im


son(ini(159) + .65, "zas", .7)


def s_falsos(t):
    b, c = cuando(160, "que el rey") - .1, cuando(160, "por amor") - .1
    if t < b: im = adrian13(t, "dia"); cara(im, FAL(0), 40, 72, t, None, "pillo", 1, b=.6 * abs(math.sin(t * 9))); cara(im, FAL(1), 220, 72, t, None, "pillo", -1, b=.6 * abs(math.sin(t * 9 + 1.6))); entra(im, placa("1939", "ink", "gold", t=16), t, ini(160), 12, 14, -100); return im
    im = pared("wine", "mag").copy(); d = lapiz(im); d.rectangle((226, 60, 306, 184), fill=C["red"], outline=C["gold"], width=4); d.rectangle((214, 130, 318, 150), fill=C["gold"], outline=C["ink"]); [d.rectangle((x, 150, x + 8, 190), fill=C["gold"], outline=C["ink"]) for x in (216, 308)]; q = cl((t - b) / 1.6); cara(im, "rey8", 20, 72, t, None, "normal", -1); mira_(im, gira(corona_(56), -300 * q), 266 - 60 * q, 116 + 64 * sale(q, 1)); t > c and pone(im, corazon13(), t, c, 176, 60, dy=30); return im


@lru_cache(None)
def corazon13(): c = capa(48, 44); d = lapiz(c); d.polygon([(4, 16), (12, 4), (24, 12), (36, 4), (44, 16), (24, 42)], fill=C["red"], outline=C["ink"], width=2); d.line((10, 15, 15, 10), fill=C["white"], width=3); return c


son(ini(160), "zas", .5); son(cuando(160, "que el rey"), "golpe", .5); [son(cuando(160, "que el rey") + .3 * k, "moneda", .4) for k in range(5)]; son(cuando(160, "por amor"), "pop", .7)


def s_porlodrake(t): im = adrian13(t, "dia"); cara(im, FAL(0), 40, 72, t, 161, "pillo", 1); cara(im, FAL(1), 220, 72, t, None, "pillo", 0, t > fin(161) - .4); pone(im, placa("¡POR LO DE DRAKE!", "ink", "gold", t=8), t, cuando(161, "Drake") - .1, 192, 40, dy=-30); return im


son(cuando(161, "Drake"), "bip", .5)


@lru_cache(None)
def _noche13():
    im = _adrian("noche").copy(); d = lapiz(im); return im


def s_mayores(t):
    b = cuando(162, "Cuesta") - .1
    if t < b: im = _noche13().copy(); entra(im, placa("DÉCADAS DESPUÉS", "ink", "white"), t, ini(162), 236, 10, 160); return im
    im = tinte(_porche_vacio(), "ink", .3); s = mecedora(int(2 * math.sin(t * 1.4))); pega(im, s, 150, 182 - s.height); a = figura("abuelo13", "sentado"); fig(im, a, 178, 184, k=1.25); return im


@lru_cache(None)
def _porche_vacio(): return porche13(0)


def s_esperaste(t):
    b = fin(163) - .5; im = cocina13("noche", ("MAYO", 30)).copy(); d = lapiz(im); _mesac(im, 176); [d.rectangle((x, 140, x + 40, 180), outline=C["choco"], width=4) for x in (70, 150)] ; k = cl((t - b) / .5) if t > b else 0; return luz(im, 245, 56, 190 - 150 * sale(t - ini(163), 2.2), "ink", 60)


son(fin(163) - .2, "apaga", .5)


def s_nomerio(t):
    b = cuando(164, "Todos") - .1; im = giro(t, "navy", "dusk", 2); presentador(im, 26, 84, t, 164, "normal" if t < b else "pillo", 0); t > b and mira_(im, hojacal13("PRONTO", 15, 150, 124, sale(t - cuando(164, "la semana") + .1, .6) if t > cuando(164, "la semana") - .1 else 0), 280, 96); return im


son(cuando(164, "Todos"), "papel", .6); son(cuando(164, "la semana"), "pluma", .7)


@lru_cache(None)
def caja_com():
    c = capa(186, 92); d = lapiz(c); d.rounded_rectangle((1, 1, 184, 90), 8, fill=C["white"]); d.ellipse((10, 12, 34, 36), fill=C["mag"], outline=C["ink"]); d.ellipse((17, 16, 27, 26), fill=C["cream"]); d.pieslice((13, 25, 31, 43), 180, 360, fill=C["cream"]); texto(c, 44, 14, "COMENTARIOS", 8, "ink", None); [d.line((44, y, x, y), fill=C["grey"], width=2) for y, x in ((30, 166), (40, 130))]; d.rounded_rectangle((44, 56, 176, 80), 6, fill=C["ice"], outline=C["slate"]); texto(c, 52, 64, "MI TÍO DE...", 8, "slate", None); return contorno(c)


def s_comentarios(t): im = giro(t, "blue", "navy", 4); a = cuando(165, "¿Te ha") - .1; presentador(im, 26, 84, t, 165, "pillo", 0, t > fin(165) - .2); k = sale(t - a, .3) if t > a else 0; pega(im, caja_com(), 176 + 214 * (1 - k), 58); return im


son(cuando(165, "¿Te ha"), "pop", .9)


def s_proximo(t):
    b, c, e = cuando(166, "Metes") - .1, cuando(166, "esperas") - .1, cuando(166, "y salen") - .1; im = _mesaL().copy(); g = t * (9 if c < t < e else 1.2); s = caja(g, luz_=c < t < e); x, y = 192 - s.width // 2, 176 - s.height; pega(im, s, x + (1 if c < t < e and int(t * 14) % 2 else 0), y)
    if t < b: entra(im, placa("PRÓXIMO TIMO", "ink", "gold", t=16), t, ini(166), 96, 14, 0, -40)
    if b < t < c: q = cl((t - b) / .8); mira_(im, billete8(56, 28), x - 60 + 60 * q, y + 40)
    if t > c and t < e: mira_(im, reloj(22, (t - c) * 5 % 12), 192, 36)
    if t > e: [mira_(im, gira(billete8(56, 28), (-8, 8)[k]), x + s.width + 20 + 26 * k + 10 * sale(t - e - .2 * k, .4), y + 24 + 34 * k) for k in range(2) if t > e + .2 * k]
    return im


@lru_cache(None)
def _mesaL(): im = pared("green", "pine").copy(); d = lapiz(im); d.rectangle((-2, 170, W, H), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((-2, 170, W, 178), fill=C["tan"], outline=C["ink"]); return im


son(ini(166), "zas", .6); son(cuando(166, "Metes") + .3, "papel", .9); [son(cuando(166, "esperas") + .3 * k, "engranaje", .7) for k in range(4)]; son(cuando(166, "y salen"), "campana", .8); son(cuando(166, "y salen") + .1, "papel", .9)


def s_lustig(t):
    b = cuando(167, "un viejo") - .1; im = _mesaL().copy(); s = busto("lustig", 0, parpadeo(t), 0, "pillo"); s = silueta(s, "ink") if t < b else s; pega(im, s, 40, H - s.height + 2); c = caja(t * 1.5); pega(im, c, 220, 176 - c.height); t > b and (destello(im, 116, 60, t), destello(im, 60, 90, t + .3)); return im


son(cuando(167, "un viejo"), "foco", .9); son(cuando(167, "un viejo") + .2, "brillo", .6)


def s_final(t):
    im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(168) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 168, guino=t > fin(168)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(168), "zas"); son(fin(168), "brillo"); son(fin(168) + .5, "zas")
P += [(159, 0, s_sobrevivio), (160, 0, s_falsos), (161, 0, s_porlodrake), (162, 0, s_mayores), (163, 0, s_esperaste), (164, 0, s_nomerio), (165, 0, s_comentarios), (166, 0, s_proximo), (167, 0, s_lustig), (168, 0, s_final)]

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
PIEZA = dict(zip([p for p, _ in PARTES], ("marinera", "rag", "marcha", "maquina", "vals", "tango", "corte", "noir", "rag", "marcha", "fuga", "lamento", "marinera", "sigilo", "vals")))


def musica():
    """Una pieza por parte; la gente que esperaba y la enfermedad de Hartzell, casi en silencio."""
    L = [("rag", 0.0, .9)]
    for p, a in PARTES:
        L.append((PIEZA[p], a - .35, {"noir": .85, "lamento": .42}.get(PIEZA[p], 1.0)))
        if a == ini(46): L += [("lamento", ini(51) - .1, .5), ("tango", ini(53) - .1, .9), ("lamento", ini(56) - .1, .45)]
        if a == ini(93): L += [("lamento", ini(100) - .1, .5)]
        if a == ini(115): L += [("lamento", ini(122) - .1, .5)]
        if a == ini(159): L += [("lamento", ini(162) - .1, .5), ("vals", ini(164) - .1, .9), ("marinera", ini(166) - .1, 1.0), ("rag", ini(168) - .1, 1.0)]
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    entre = lambda n, m=None, x=.4: (ini(n) - .12, fin(m or n) + x); desde = lambda n, s, x=.4: (cuando(n, s) - .12, fin(n) + x)
    callar = [entre(4), entre(8, x=.5), desde(12, "Y muere"), entre(15, x=.5), entre(22), desde(27, "A él"), entre(30), desde(36, "De madera", .8), entre(38), desde(42, "Hacienda"), entre(56, x=.8), entre(63), entre(72), desde(77, "No lo"), entre(85, x=.6), entre(88), desde(91, "«Esto"), desde(94, "¿No", .7), entre(103, x=.8), desde(107, "«Pues"), entre(110, x=.5), desde(118, "tenemos"), entre(124, x=.7), entre(128, 132), entre(135, x=.8), entre(136), entre(140), desde(143, "Murió"), entre(152), desde(155, "¿Dónde"), entre(163, x=.8), (fin(167) - .1, fin(167) + .3)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
