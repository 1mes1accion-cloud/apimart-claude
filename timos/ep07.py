"""Episodio 7: el falso capitán que tomó un ayuntamiento (Wilhelm Voigt, Köpenick, 1906).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep07.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from berlin import *
from berlin import _gris, _ayunt, _calle7, _fig
from paris import _marquesina

M = Montaje(f"{AQUI}/episodios/07-koepenick.md", pausas={}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None):
    """Busto; x, y son los de un retrato de 120x140 (los cascos sobresalen por arriba)."""
    f = quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)); d = .4 + x * .013
    s = f(q5(boca(n, t)) if n is not None else 0, "guiño" if guino else parpadeo(t, d) if ojos is None else ojos, mira, gesto); pega(im, s, x, y - s.height + 140)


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


def desfile(im, t, x, n, base=188, paso=26, izq=False, anda=True, bayo=False, v=7, k0=0):
    """n soldados al compás; x es el centro del primero (el más adelantado)."""
    for k in range(n - 1, -1, -1):
        xx = x + (paso if izq else -paso) * k
        if -40 < xx < W + 40: pisa(im, soldadito("anda" if anda else "pie", int(t * v) % 4 if anda else 0, izq, "hombro", bayo), xx, base)


def sudor(im, x, y, t):
    d = lapiz(im); q = (t * 1.4) % 1; [d.polygon([(xx, y + 14 * q), (xx - 2, y + 5 + 14 * q), (xx + 2, y + 5 + 14 * q)], fill=C["sky"], outline=C["ink"]) for xx in (x, x + 9)]


def pasos(a, b, d=.28, g=.8): [son(a + k * d, "paso", g) for k in range(int((b - a) / d))]


# ============ 1. EL GANCHO ============
def s_ayunt(t):
    im = ayunt(t, "dia", 15.7); [pisa(im, cliente(k, "anda", int(t * 6 + k) % 4, izq=k % 2 == 0), (x0 + (1 - 2 * (k % 2 == 0)) * t * 17), 192) for k, x0 in ((1, 200), (3, 110), (4, 330))]
    entra(im, placa("16 DE OCTUBRE DE 1906", "ink", "gold"), t, .15, 8, 12, -200); entra(im, placa("KÖPENICK", "ink", "cream", t=16), t, cuando(0, "Köpenick") - .15, 8, 28, -170); return im


son(.15, "zas"); son(cuando(0, "Köpenick") - .1, "zas", .8); son(1.0, "campana", .4)


def s_entran(t):
    a, b, c = ini(1) - .1, cuando(1, "y detiene") - .1, cuando(1, "Por orden") - .1
    if t < b:
        im = ayunt(t, "dia", 15.7); x = -20 + 172 * (t - a) / (b - a) * 1.55
        for k in range(10, -1, -1):
            xx = x - 25 * k
            if xx < 134: pisa(im, capito("anda", int(t * 5.3 + 1) % 4) if k == 0 else soldadito("anda", int(t * 7) % 4, False, "hombro", True), xx, 194)
        return im
    im = despacho7(True).copy(); [cara(im, SOL(k, 1), (4, 260)[k], 84, t, None, "firme", 1 - 2 * k) for k in range(2)]; u = 6 * abs(math.sin(t * 9)) * (t < b + .5); cara(im, "alcalde7", 132, 78 - u, t, None, "susto")
    for s in (0, 1): m = palma_alta(s); pega(im, m, (108, 238)[s], 108 - 40 * sale(t - b, .25))
    sella(im, "POR ORDEN DEL KÁISER", t, c, 192, 44, "red", 4, 16); return tiembla(im, t, c + .12, 3)


@lru_cache(None)
def palma_alta(s=0):
    """Mano levantada con manga negra."""
    c = capa(38, 74); d = lapiz(c); d.polygon([(8, 34), (28, 34), (30, 72), (6, 72)], fill=C["coal"]); d.rectangle((8, 30, 28, 37), fill=C["white"]); d.rounded_rectangle((8, 12, 28, 31), 4, fill=C["skin"]); [d.rounded_rectangle((x, y, x + 4, 18), 2, fill=C["skin"], outline=C["skin2"]) for x, y in ((8, 4), (13, 1), (18, 1), (23, 4))]; d.line((29, 24, 34, 15), fill=C["skin"], width=5); c = contorno(c); return c.transpose(Image.FLIP_LEFT_RIGHT) if s else c


pasos(ini(1), cuando(1, "y detiene"), .21, 1.0); son(cuando(1, "y detiene") - .1, "golpe", 1.1); son(cuando(1, "Por orden") - .05, "sello", 1.2)


def s_sequeda(t):
    T = [ini(2) + .1, cuando(2, "con la policía") - .1, cuando(2, "con la caja") - .1]; c = cuando(2, "Y se va") - .1
    if t < c:
        im = giro(t, "navy", "dusk", 5); V = [reduce(_ayunt("dia").crop((60, 6, 330, 196)), 94, 66), None, None]
        for k in range(3):
            if t < T[k]: continue
            y = 24 - 180 * (1 - rebote(t - T[k], .45)); x = 14 + k * 122; m = capa(112, 132); d = lapiz(m); d.rectangle((0, 0, 111, 131), fill=C["gold"], outline=C["ink"]); d.rectangle((5, 5, 106, 110), fill=C[("sky", "wine", "green")[k]], outline=C["ink"])
            if k == 0: m.paste(reduce(_ayunt("dia").crop((70, 0, 310, 196)), 100, 104), (6, 6))
            else: q = capa(100, 104); s = policia(0) if k == 1 else reduce(gran_caja(), 86, 76); pega(q, s, *((-10, -2) if k == 1 else (18, 12))); m.alpha_composite(q, (6, 6))
            texto(m, 56, 117, ("EDIFICIO", "POLICÍA", "CAJA")[k], 8, "ink", None, True); pega(im, m, x, y); sella(im, "MÍO", t, T[k] + .35, x + 62, 122, "red", 10, 16)
        return im
    im = anden(t, ve(t, c, c + 2.2, -150, 150) * 1.25 - 20, 26, 0, 2); entra(im, placa("Y ADIÓS", "ink", "gold"), t, c + .5, 14, 38, -120); return im


[(son(x, "caida", .5), son(x + .4, "sello", .8)) for x in (ini(2) + .1, cuando(2, "con la policía") - .1, cuando(2, "con la caja") - .1)]; son(cuando(2, "Y se va") - .1, "silbato", .8); son(cuando(2, "Y se va") + .3, "tren", .8)


def s_deverdad(t):
    T = [ini(3), cuando(3, "Los fusiles") - .1, cuando(3, "El capitán") - .1]; S = [fin(3), cuando(3, "también") + .25, fin(3)]; im = giro(t, "navy", "ink", 4); d = lapiz(im)
    for k in range(3):
        if t < T[k]: continue
        x = 10 + k * 124; d.rectangle((x, 26, x + 114, 176), fill=C[("blue", "slate", "wine")[k]], outline=C["gold"], width=2); y = 160 * (1 - sale(t - T[k], .3)); m = capa(111, 147)
        if k == 0: pega(m, soldado(0, 1, 0, parpadeo(t), 0, "firme"), -4, 4 + y)
        elif k == 1: [pega(m, fusil(), 16 + j * 30, 6 + y + j % 2 * 6) for j in range(3)]
        else: pega(m, capitan(0, parpadeo(t, 1), -1 if int(t * 2) % 2 else 1, "pillo"), -4, 18 + y)
        im.alpha_composite(m, (x + 2, 28))
    sella(im, "DE VERDAD", t, cuando(3, "de verdad") + .2, 66, 150, "green", 8, 8); sella(im, "DE VERDAD", t, S[1], 190, 150, "green", -6, 8); sella(im, "FALSO", t, cuando(3, "no.") - .02, 314, 142, "red", 10, 16); return tiembla(im, t, cuando(3, "no.") + .1, 4)


son(ini(3), "zas", .7); son(cuando(3, "de verdad") + .2, "sello", .8); son(cuando(3, "Los fusiles"), "cerrojo"); son(cuando(3, "también") + .25, "sello", .8); son(cuando(3, "El capitán"), "zas", .7); son(cuando(3, "no.") + .02, "sello", 1.3)


def s_botas(t):
    b = cuando(4, "Y no había") - .1
    if t < b:
        im = Image.new("RGBA", (W, H), C["skin3"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["brown"]) for y in range(8, 150, 10)]; [d.line((x + (y // 10 % 2) * 14, y - 9, x + (y // 10 % 2) * 14, y), fill=C["brown"]) for y in range(8, 150, 10) for x in range(-(int(t * 40) % 28), W, 28)]; d.rectangle((0, 150, W, H), fill=C["grey"]); [d.arc((x - int(t * 60) % 16, y, x + 14 - int(t * 60) % 16, y + 9), 180, 360, fill=C["slate"]) for y in (158, 168, 178, 188, 198, 208) for x in range(0, W + 20, 16)]
        for k in range(5):
            vieja = k == 2; f = t * 7 + (1.7 if vieja else 0); x = 6 + k * 76
            for s in (1, 0): h = max(0, math.sin(f + s * math.pi)); q = bota(vieja); pega(im, tinte(q, "ink", .4) if s else q, x + s * 14 - 8 + 8 * math.cos(f + s * math.pi), 78 - 26 * h - s * 5)
        entra(im, placa("ZAPATERO, 57 AÑOS", "ink", "gold"), t, cuando(4, "zapatero") - .05, 118, 26, 0, -50); return im
    im = escritorio().copy(); s = papel7("SERVICIO MILITAR", ("NOMBRE:", "W. VOIGT", "", "TIEMPO:"), 190, 146); en_mesa(im, s, t, b, 96, 18, 0, 200); sella(im, "0 DÍAS", t, cuando(4, "en su vida") + .1, 192, 128, "red", 7, 16); return im


pasos(ini(4), cuando(4, "Y no había"), .45, 1.3); son(cuando(4, "Y no había"), "papel", 1.2); son(cuando(4, "en su vida") + .15, "sello", 1.2)


def pluma_cae(t, a, b, x0, x1, y0, y1):
    k = cl((t - a) / (b - a)); return ve(t, a, b, x0, x1) + 46 * math.sin(k * 10) * (1 - k * .5), y0 + (y1 - y0) * k, 18 * math.cos(k * 10) * (1 - k * .5)


def s_pasaporte0(t):
    c = cuando(5, "Y la contó") - .15; im = degradado([(0, "dusk"), (90, "mag"), (190, "peach")]).copy() if t < c else giro(t, "wine", "choco", 5); p = pasaporte7(); x, y, a = pluma_cae(t, ini(5), cuando(5, "Es una") + .4, 96, 120, -110, 46)
    if t < c:
        [destello(im, x + 20 + j * 34, y + 14 + (j * 37) % 60, t + j * .3) for j in range(4)]; s = gira(p, a); pega(im, s, x, y)
        if t > cuando(5, "Es una"): [pega(im, corazon7(), 56 + j * 66 + 6 * math.sin(t * 3 + j), 170 - ((t - cuando(5, "Es una")) * 60 + j * 31) % 170) for j in range(5)]
        presentador(im, 262, 82 + 60 * (1 - sale(t - cuando(5, "Es una") + .1, .3)), t, 5, "normal", -1) if t > cuando(5, "Es una") - .1 else None; return im
    q = t - c - .35; pega(im, gira(p, a - (400 * q if q > 0 else 0)), 120 - (520 * q * q * 2 + 60 * q if q > 0 else 0), 46 - (90 * q if q > 0 else 0)); presentador(im, 250, 76, t, None if 0 < q < .5 else 5, "pillo", -1, t > fin(5) + .1, .4 if 0 < q < .5 else None)
    if 0 < q < .7: d = lapiz(im); [d.line((238 - 150 * q - j * 14, 154 + j * 7 - 12, 262 - 150 * q - j * 14, 154 + j * 7 - 12), fill=C["white"], width=2) for j in range(5)]
    return im


@lru_cache(None)
def corazon7(): c = capa(20, 18); d = lapiz(c); d.ellipse((1, 1, 10, 10), fill=C["red"]); d.ellipse((8, 1, 17, 10), fill=C["red"]); d.polygon([(1, 7), (17, 7), (9, 16)], fill=C["red"]); d.point((5, 4), fill=C["white"]); return contorno(c)


son(ini(5), "brillo", .8); son(cuando(5, "Es una"), "brillo", .7); son(cuando(5, "Y la contó") + .2, "humo", 1.6)
P += [(0, 0, s_ayunt), (1, 0, s_entran), (2, 0, s_sequeda), (3, 0, s_deverdad), (4, 0, s_botas), (5, 0, s_pasaporte0)]


# ============ 2. EL UNIFORME ============
RANURAS = (("GORRA", 192, 34), ("ABRIGO", 192, 92), ("ESPUELAS", 192, 160))


def s_voigt(t):
    b = cuando(6, "Y el uniforme") - .1
    if t < b: im = taller7().copy(); cara(im, VOI, 132, 76, t, None, "normal", 0); entra(im, placa("WILHELM VOIGT", "ink", "gold", t=16), t, cuando(6, "Wilhelm") - .1, 84, 40, 0, -70); return im
    im = giro(t, "pine", "ink", 4); [pega(im, *q) for q in ((recorte7(None), 146, 14),)]
    for k, (s, x, y) in enumerate((("GORRA", 42, 34), ("ABRIGO", 268, 84), ("SABLE", 42, 112), ("ESPUELAS", 268, 156))):
        if t > b + .3 + k * .25: entra(im, placa(s, "ink", "cream"), t, b + .3 + k * .25, x, y, -40 if x < 190 else 40); flecha(im, x + ancho(s) + 14 if x < 190 else x - 6, y + 9, 168 if x < 190 else 224, (34, 84, 124, 164)[k], "gold", 3)
    return im


@lru_cache(None)
def recorte7(puesto=()):
    """Muñeco recortable: las prendas que faltan se ven a trazos. 94x186."""
    c = capa(96, 190); s = amplia(silueta(figura("voigt"), "slate", "ice"), 2).crop((4, 0, 100, 148)); k = amplia(capito(), 2); f = silueta(k.crop((10, 30, 106, 208)), "coal", "ice"); a = np.array(f); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; m = (a[..., :3] == np.array(C["ice"][:3])).all(-1) & ((xx + yy) // 5 % 2 == 0); a[m] = C["coal"]; pega(c, Image.fromarray(a), 0, 6); return c


son(ini(6), "zas"); son(cuando(6, "Wilhelm"), "pop"); [son(cuando(6, "Y el uniforme") + .2 + k * .25, "pop", .8) for k in range(4)]


def s_tiendas(t):
    T = [ini(7) + .25, cuando(7, "la gorra") - .05, cuando(7, "las espuelas") - .05]; u = cuando(7, "Todo") - .05; c = cuando(7, "El primer") - .1; Q = ("abrigo", "gorra", "espuelas")
    if t < c:
        im = Image.new("RGBA", (W, H), C["ink"])
        for k in range(3):
            x = 5 + k * 126; q = tienda7(Q[k]); pega(im, q if t > T[k] - .15 else tinte(q, "ink", .72), x, 26)
            if t > T[k]: s = (abrigo7(), gorraza().resize((92, 53), Image.NEAREST), amplia(espuela(), 1))[k]; y = (52, 86, 100)[k]; pega(im, s, x + 61 - s.width // 2, y - 60 * (1 - rebote(t - T[k], .4)))
            if t > u + k * .12: sella(im, "USADO", t, u + k * .12, x + 62, 168, "red", (6, -5, 7)[k], 16)
        return im
    im = calle7(t); x = ve(t, c, fin(8) + .4, 60, 250); s = gira(sable().transpose(Image.FLIP_LEFT_RIGHT), 12); pega(im, s, x - 176, 152); pisa(im, capito("anda", int(t * 6) % 4, gorra=False), x, 194); d = lapiz(im)
    if int(t * 12) % 2: [d.point((x - 172 + j * 4, 190 - j % 3 * 3), fill=C["gold"]) for j in range(6)]
    if t > ini(8) - .1: q = sale(t - ini(8) + .1, .5); pega(im, caballo_ofendido(t), 400 - 120 * q, 92); entra(im, placa("DE CABALLERÍA", "ink", "gold"), t, ini(8), 14, 28, -140); dice(im, 214, 52, ["¿Y ESO?"], 54) if q > .9 else None
    return im


@lru_cache(None)
def _caballo7(k): return caballo(k).transpose(Image.FLIP_LEFT_RIGHT)


def caballo_ofendido(t): return amplia(_caballo7(0), 2)


[(son(x - .15, "campana", .3), son(x + .1, "caida", .4)) for x in (ini(7) + .25, cuando(7, "la gorra") - .05, cuando(7, "las espuelas") - .05)]; [son(cuando(7, "Todo") + k * .12, "sello", .8) for k in range(3)]; [son(cuando(7, "El primer") + k * .33, "tacha", .5) for k in range(8)]; son(ini(8), "galope", .7)


def s_rangos(t):
    b, c = cuando(9, "Lo tenía") - .1, cuando(9, "Con su edad") - .1; im = giro(t, "navy", "ink", 3); d = lapiz(im); cara(im, VOI, 8, 78, t, None, "pillo" if t > b else "normal", 1)
    for k, s in enumerate(("TENIENTE", "CAPITÁN", "COMANDANTE")): x, y = 144 + k * 80, 150 - k * 40; d.rectangle((x, y, W, H), fill=C[("slate", "blue", "wine")[k]], outline=C["ink"]); d.rectangle((x, y - 4, W, y + 2), fill=C["gold"], outline=C["ink"])
    for k, s in enumerate(("TENIENTE", "CAPITÁN", "COMANDANTE")): x, y = 144 + k * 80, 150 - k * 40; texto(im, x + 40, y + 10, s, 8, "white", centro=True); q = capito(); pisa(im, q, x + 40, y - 3) if k == 1 or t > c else None; pisa(im, silueta(q, "ink"), x + 40, y - 3) if k != 1 and t < c else None
    if t > c: a = cl((t - c) / .5); flecha(im, 150, 40, 150 + 150 * a, 40 - 6 * a, "red", 5); entra(im, placa("57 AÑOS", "white", "red"), t, c, 146, 18, -60)
    if t > b: entra(im, bombilla(True), t, b, 56, 34, 0, 20) if t < c else None
    return im


son(ini(9), "zas", .7); son(cuando(9, "Lo tenía"), "pop"); son(cuando(9, "Con su edad"), "zas"); son(cuando(9, "comandante"), "brillo", .8)


def s_teniente(t):
    im = giro(t, "dusk", "ink", 3); b = bocadillo(330, 112, 40, True, True, "ice"); pega(im, b, 26, 4); a = cuando(10, "un teniente") - .1; x = 40 + ((t - ini(10)) * 62) % 420; m = capa(318, 102); s = int(t * 6) % 4; d = lapiz(m); d.rectangle((0, 82, 318, 102), fill=C["sky"])
    pisa(m, capito("anda", s), x - 20, 94); pisa(m, teniente7(s), x - 66, 94) if t > a - 1.2 else None; entra(m, placa("COMANDANTE", "ink", "gold"), t, ini(10) + .3, 200, 6, 130); entra(m, placa("TENIENTE", "white", "blue"), t, a, 10, 6, -120); im.alpha_composite(m, (33, 10)); cara(im, VOI, 6, 118, t, None, "normal", 1); return im


@lru_cache(None)
def teniente7(p=0):
    c = figura("oficialito", "anda", p); return c


FIGURAS["oficialito"] = ("navy", "blue", "coal", "choco", "plato", "navy")
pasos(ini(10), fin(10) + .2, .33, .6); son(cuando(10, "un teniente"), "pop")


def s_apuntara(t):
    b = cuando(11, "que se apuntara") - .1; im = calle7(t, "gris"); cara(im, VOI, 26, 78, t, None, "pillo" if t > b else "normal", 1); k = t > b + .7; cara(im, OFI, 236, 78, t, None, "susto" if b + .3 < t < b + .8 else "firme", int(round(math.sin(t * 9))) if k else -1)
    if t > b: dice(im, 50, 34, ["PSST...", "¿UN ATRACO?"], 40)
    if k: dice(im, 246, 44, ["¡NI HABLAR!"], 40)
    return im


OFI = lambda b, p, m, g: _ofi(b, p, m, g)


@lru_cache(2000)
def _ofi(b=0, p=False, m=0, g="normal"): return guerrera(retrato("oficial", b, p, m, g).copy(), "navy", "ink", "blue", "red", 2, "ice")


son(cuando(11, "que se apuntara"), "pop"); son(cuando(11, "que se apuntara") + .75, "pop", 1.2)


def s_bosque(t):
    b = cuando(12, "Y se puso") - .1
    if t < b:
        im = bosque7(t); d = lapiz(im); q = t - ini(12); d.ellipse((214, 176, 338, 202), fill=C["sky"], outline=C["choco"]); d.ellipse((224, 179, 326, 199), fill=C["ice"]); on = q > 1.1
        r = (capito() if on else figura("voigt", "viva", brazo=int(3 * math.sin(t * 20)))).transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, 70, 20)).resize((66, 14), Image.NEAREST); r = tinte(r, "sky", .45); pega(im, r, 248, 181); pisa(im, capito("pie", 0, False) if on else figura("voigt", "viva", brazo=int(3 * math.sin(t * 20))), 278, 184)
        if not on: [pega(im, gira(s, 200 * q + j * 90), 240 + 60 * math.sin(q * 5 + j * 2), 70 + 40 * math.cos(q * 5 + j * 2)) for j, s in enumerate((abrigo7(), gorraza().resize((60, 34), Image.NEAREST), espuela()))]
        else: humo(im, 278, 140, q - 1.1, .5)
        return im
    im = giro(t, "green", "pine", 4); q = t - b; g = gorraza(q > .9 and False); pega(im, g, 77, 46 + 180 * (1 - sale(q, .35))); c = cuando(12, "al revés") - .1
    if t > c: k = .5 + .5 * math.sin(t * 10); flecha(im, 292 + 8 * k, 26, 218 + 8 * k, 66, "red", 7); entra(im, placa("AL REVÉS", "white", "red", t=16), t, c, 238, 10, 150)
    return im


son(ini(12) + .1, "humo", 1.2); son(ini(12) + 1.1, "pop", 1.2); son(cuando(12, "Y se puso"), "zas"); son(cuando(12, "al revés"), "bip", 1.0)


def s_nisabia(t):
    b = cuando(13, "que ni") - .1; im = sala7().copy(); cara(im, "jf0", 256, 52, t, None, "firme" if t < b + 1 else "susto", -1); estrado(im, 316, 150, 146); cara(im, VOJ, 30, 74, t, None, "normal", 1); mesa6(im, 176, -1, 210); s = gorraza().resize((115, 66), Image.NEAREST); en_mesa(im, s, t, ini(13) + .2, 150, 122, 0, -140)
    if t > b: dice(im, 40, 36, ["¿QUÉ ESCARAPELA?"], 50)
    entra(im, placa("EL JUICIO", "ink", "gold"), t, ini(13), 268, 14, 130) if t < fin(13) else None; return im


son(ini(13), "maza", .8); son(ini(13) + .3, "golpe", .5); son(cuando(13, "que ni"), "pop")
P += [(6, 0, s_voigt), (7, 0, s_tiendas), (9, 0, s_rangos), (10, 0, s_teniente), (11, 0, s_apuntara), (12, 0, s_bosque), (13, 0, s_nisabia)]

# ============ 3. ¡ALTO! ============
def s_mediodia(t):
    im = calle7(t); x = 150 + 30 * math.sin((t - ini(14)) * .9); pisa(im, capito("anda" if abs(math.cos((t - ini(14)) * .9)) > .2 else "pie", int(t * 4) % 4, math.cos((t - ini(14)) * .9) < 0), x, 176); entra(im, placa("BERLÍN, MEDIODÍA", "ink", "gold"), t, ini(14), 8, 28, -150); pega(im, reloj(22, 12), 330, 14); return im


son(ini(14), "campana", .5); son(ini(14) + .7, "campana", .5); pasos(ini(14), fin(14), .4, .4)


def s_relevo(t):
    b = cuando(15, "Se baja") - .1; im = calle7(t); q = t - ini(15); x = max(236, 420 - 38 * q); desfile(im, t, x, 4, 206, 30, True, True); k = cl((t - b) / .4); s = -10 * math.sin(k * math.pi); pisa(im, capito("anda" if 0 < k < 1 else "senala" if t > b + .9 else "pie", 1), 96 + 26 * k, 176 + 28 * k + s); return im


pasos(ini(15) + .3, fin(15), .29, 1.0); son(cuando(15, "Se baja") + .25, "golpe", .5)


def s_alto(t):
    q = t - ini(16); im = giro(t, "red", "wine", 14); k = sale(q, .15); pega(im, capitan(1.0 if q < .75 else .4 if q < .9 else 0, False, 1, "firme"), 10, 76 - 6 * k); s = capa(240, 90); texto(s, 118, 24, "¡ALTO!", 32, "gold", sombra="ink", centro=True); s = gira(s, 5, .5 + .5 * k); pega(im, s, 250 - s.width // 2, 82 - s.height // 2); return tiembla(im, t, ini(16), 6)


son(ini(16), "golpe", 1.4); son(ini(16) + .02, "maza", .8)


def s_tiesos(t):
    b = cuando(17, "El cabo") - .1; im = calle7(0); q = t - ini(17)
    for k in range(3, 0, -1): pisa(im, soldadito("anda", 1, True, "hombro"), 236 + 30 * k, 206)
    x = ve(t, b, b + 1.0, 236, 176); pisa(im, soldadito("anda" if t < b + 1.0 else "pie", int(t * 7) % 4 if b < t < b + 1.0 else 1, True, "hombro" if t < b + 1.1 else "presenta"), x, 206); pisa(im, capito("senala" if t < b else "pie"), 122, 204)
    if t < b: d = lapiz(im); [d.rectangle((g, g, W - 1 - g, H - 1 - g), outline=C["white"]) for g in range(10)]; a = np.array(im); a[(BAYER[np.arange(H)[:, None] % 4, np.arange(W)[None] % 4] < 1 - q / .35)] = C["white"]; im = Image.fromarray(a) if q < .35 else im
    if t > b + 1.1: dice(im, 150, 72, ["¡A SUS ÓRDENES!", "¡SIN NOVEDAD EN", "EL CUERPO DE...!"], 28)
    return im


son(ini(17), "flash", 1.2); pasos(cuando(17, "El cabo"), cuando(17, "El cabo") + 1.0, .25, 1.1); son(cuando(17, "El cabo") + 1.0, "golpe", .6)


def s_ninguna(t):
    b = cuando(18, "Lo contó") - .1
    if t < b:
        im = calle7(t, columna=False); cara(im, SOL(0), 250, 84, t, None, "firme", -1); u = 3 * max(0, math.sin(t * 6)); cara(im, CAP, 14, 78 + u, t, None, "firme", 1); g = bocadillo(196, 66, 170, True); d = lapiz(g); r = random.Random(int(t * 7))
        for k in range(4): xs = list(range(12, 184, 6)); d.line([(x, 14 + k * 14 + r.randint(-4, 4)) for x in xs], fill=C[("ink", "red", "ink", "blue")[k]], width=2)
        pega(im, g, 92, 8); texto(im, 46, 54 + 3 * math.sin(t * 5), "¿?", 16, "gold", centro=True) if t > cuando(18, "ni una") else None; return im
    im = sala7().copy(); [cara(im, q, x, 62 + 8 * abs(math.sin(t * 9 + k)), t, None, "pillo", 0, ojos=True if int(t * 3 + k) % 3 else None) for k, (q, x) in enumerate((("m_a", 214), ("m_b", 292), ("frau", 252)))]; d = lapiz(im); d.rectangle((206, 164, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((200, 160, W, 167), fill=C["tan"], outline=C["ink"]); cara(im, VOJ, 30, 78, t, 18, "pillo", 1); mesa6(im, 180, -1, 168)
    [texto(im, 220 + k * 56, 34 + (k % 2) * 16 - (t * 24 + k * 9) % 18, ("JA", "JA JA", "JA")[k], 16 if k == 1 else 8, "gold", centro=True) for k in range(3)]; return im


GENTE["m_a"] = GENTE["bombin"]; GENTE["m_b"] = GENTE["comprador"]
[son(ini(18) + k * .22, ("tecla", "tic")[k % 2], .8) for k in range(9)]; son(cuando(18, "Lo contó"), "maza", .6); son(cuando(18, "se partía"), "viva", .5)


def s_nino7(t):
    b = cuando(19, "Las respuestas") - .1
    if t < b:
        im = degradado([(0, "peach"), (80, "cream"), (150, "cream")]).copy(); pega(im, casas(12, 200, 150, "dia", (120, 140)), 250, 20); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["tan"]); d.rectangle((0, 40, 128, 172), fill=C["orange"], outline=C["ink"]); [d.line((1, y, 127, y), fill=C["tan"]) for y in range(50, 170, 8)]; d.rectangle((22, 60, 98, 142), fill=C["cream"], outline=C["ink"]); d.rectangle((28, 66, 92, 134), fill=C["navy"]); d.rectangle((16, 140, 104, 148), fill=C["sand"], outline=C["ink"])
        n = amplia(crio("sky", "brown", 0), 2).crop((0, 0, 68, 62)); q = capa(64, 68); pega(q, n, 0, 12 + 2 * math.sin(t * 6)); im.alpha_composite(q, (28, 66)); d = lapiz(im); d.rectangle((92, 62, 98, 140), fill=C["cream"]); p = int((t - ini(19)) * 1.6) % 3
        [pisa(im, soldadito("pie", 0, True, ("hombro", "presenta", "presenta")[p], p == 2), 196 + k * 46, 190) for k in range(4)]; dice(im, 150, 26, [("¡DERECHA!", "¡PRESENTEN!", "¡ARMAS!")[p]], 150, col="wine"); return im
    im = escritorio().copy(); en_mesa(im, cuaderno6((("ÓRDENES", "green"), ("¡ALTO!", "ink"), ("¡FIRMES!", "ink"), ("¡EN MARCHA!", "ink")), "LO QUE SABE", 176, 118, "green"), t, b - .1, 14, 26, -200, 0); en_mesa(im, cuaderno6((("RESPUESTAS", "red"),), "LO QUE NO", 176, 118, "wine"), t, b + .1, 196, 32, 200, 0); texto(im, 284, 90, "?", 32, "red", sombra="tan", centro=True) if t > b + .4 else None
    [visto(im, 160, 84 + k * 16, 5, 3) for k in range(3) if t > b + .2 + k * .12]; return im


[son(ini(19) + .1 + k * .625, "golpe", .6) for k in range(6)]; son(cuando(19, "Las respuestas") - .1, "papel", 1.2); son(cuando(19, "Las respuestas") + .35, "bip", .7)


def s_arriba(t):
    b = cuando(20, "Que había") - .1; im = calle7(t) if t < b else degradado([(0, "gold"), (60, "peach"), (170, "sky")]).copy(); q = t - b
    if t < b:
        cara(im, SOL(1), 178, 88, t, None, "susto", -1); cara(im, SOL(0), 264, 84, t, None, "normal", -1); cara(im, CAP, 14, 78, t, 20, "firme", 1); en_mesa(im, letrero("AL CUARTEL"), t, ini(20) + .1, 232, 14, 0, -40); cruz(im, 286, 26, 16, 6) if t > cuando(20, "no volvían") + .2 else None; return im
    k = sale(q, .7); y = 260 * (1 - k); [pega(im, nube(3 + j, 90, "white"), x, yy + y * .7) for j, (x, yy) in enumerate(((96, 96), (188, 100), (140, 110)))]; R = rayos_bg(W, 150, 192, 70, "gold", "cream", 14, t * .4); a = np.array(im); m = np.array(R); by = BAYER[np.arange(150)[:, None] % 4, np.arange(W)[None] % 4] < .5 * k; a[:150][by] = m[by]; im = Image.fromarray(a); cara(im, KAI, 132, 26 + y, t, None, "firme", 0)
    [pega(im, nube(3 + j, 96, "white"), x + 5 * math.sin(t + j), yy + y * .8) for j, (x, yy) in enumerate(((78, 140), (206, 144), (140, 154)))]; pisa(im, capito("senala"), 48, 212 + 60 * (1 - k)); entra(im, placa("ORDEN DE ARRIBA DEL TODO", "ink", "gold"), t, cuando(20, "arriba") - .1, 94, 4, 0, -30); flecha(im, 340, 150 + y, 340, 60 + y, "red", 8); return im


KAI = lambda b, p, m, g: kaiser(b, p, m, g)
son(ini(20) + .15, "golpe", .5); son(cuando(20, "no volvían") + .2, "tacha"); son(cuando(20, "Que había"), "brillo", 1.2); son(cuando(20, "arriba"), "campana", .7)


def s_diez(t):
    b, c = cuando(21, "Y le dio") - .1, cuando(21, "Parece") - .1
    if t < b:
        im = calle7(t); k = cl((t - ini(21) - .3) / (cuando(21, "y ya eran") - ini(21) - .3)); an = k < 1; desfile(im, t, 150 + 0 * k, 4, 206, 26, False, False); desfile(im, t, 410 - 220 * k + (10 if k < 1 else 0), 6, 206, 26, True, an); pisa(im, capito("senala", 0, False), 186 - 14 * k, 184)
        n = 4 + min(6, int(6 * k + .01)); rotulin(im, 192, 14, 104, "SOLDADOS", str(n), "gold" if n < 10 else "mint", 24); return tiembla(im, t, cuando(21, "y ya eran"), 2)
    im = giro(t, "orange", "wine", 5); q = (t - b - .4); T0 = .7; lado = q > T0; cara(im, CAP, 10, 78, t, None, "susto" if not lado else "pillo", 1); cara(im, SOL(0), 254, 84, t, None, "normal" if not lado else "susto", -1); k = cl(q / T0); bote = 8 * abs(math.sin(t * 13)) if lado or k <= 0 else 0; x, y = 128 + 120 * k, 118 - 70 * math.sin(k * math.pi) - bote
    p = patata7(); pega(im, gira(p, 220 * k), x - 22, y - 14); vapor(im, x - 8, y - 14, t, 1.2) if k in (0.0, 1.0) else None; entra(im, placa("EL MANDO", "ink", "gold"), t, b, 154, 24, 0, -50); return im


@lru_cache(None)
def patata7(): c = capa(44, 34); d = lapiz(c); d.polygon([(4, 14), (12, 4), (26, 2), (38, 8), (41, 20), (32, 30), (16, 31), (5, 25)], fill=C["sand"]); d.polygon([(26, 2), (38, 8), (41, 20), (32, 30), (24, 30), (34, 18)], fill=C["tan"]); [d.line((x, y, x + 3, y + 1), fill=C["brown"]) for x, y in ((12, 12), (22, 9), (18, 22), (30, 20))]; return contorno(c)


pasos(ini(21) + .3, cuando(21, "y ya eran"), .28, 1.2); son(cuando(21, "y ya eran") + .02, "golpe", 1.0); son(cuando(21, "Y le dio") + .3, "zas"); son(cuando(21, "Y le dio") + 1.0, "pop", 1.2)


def s_nomanda(t):
    im = giro(t, "navy", "dusk", 3); b = bocadillo(214, 86, 20, True, True); pega(im, b, 138, 10); [texto(im, 246, 26 + k * 20, s, 8, c, None, True) for k, (s, c) in enumerate((("¿DERECHA... MAR?", "ink"), ("¿ROMPAN... QUÉ?", "ink"), ("AY, MADRE", "red"))) if t > ini(22) + .25 + k * .6]; cara(im, CAP, 40, 78, t, None, "susto", 1 if int(t * 2.5) % 2 else -1); sudor(im, 136, 116, t); return im


[son(ini(22) + .25 + k * .6, "pop", .8) for k in range(3)]
P += [(14, 0, s_mediodia), (15, 0, s_relevo), (16, 0, s_alto), (17, 0, s_tiesos), (18, 0, s_ninguna), (19, 0, s_nino7), (20, 0, s_arriba), (21, 0, s_diez), (22, 0, s_nomanda)]


# ============ 4. EN TREN ============
def s_conquista(t):
    b = cuando(23, "En tren") - .1; c, e = cuando(23, "El capitán") - .1, cuando(23, "Los soldados") - .1
    if t < b:
        im = Image.new("RGBA", (W, H), C["mint"]); d = lapiz(im); r = random.Random(4); [d.line((x, y, x + 5, y), fill=C["green"]) for x, y in ((r.randrange(W), r.randrange(H)) for _ in range(120))]; d.line([(-10, 30), (70, 84), (150, 96), (220, 130), (300, 128), (400, 170)], fill=C["blue"], width=20, joint="curve"); d.line([(-10, 30), (70, 84), (150, 96), (220, 130), (300, 128), (400, 170)], fill=C["sky"], width=14, joint="curve"); [(d.rectangle((x, y, x + 10, y + 9), fill=C["cream"], outline=C["ink"]), d.polygon([(x - 2, y), (x + 5, y - 6), (x + 12, y)], fill=C["red"], outline=C["ink"])) for x, y in ((40, 34), (56, 40), (68, 28), (84, 38), (52, 56), (74, 54), (98, 52), (286, 84), (302, 90), (316, 80))]
        texto(im, 70, 14, "BERLÍN", 8, "ink", "cream", True); texto(im, 306, 58, "KÖPENICK", 8, "wine", "cream", True); q = cl((t - ini(23) - .3) / 1.0); flecha(im, 112, 60, 112 + 160 * max(.12, q), 60 + 26 * max(.12, q), "red", 7); entra(im, placa("PLAN DE CONQUISTA", "gold", "ink", "gold"), t, ini(23), 118, 160, 0, 60); return im
    def gente(g):
        for k in range(7): u = 1.2 * abs(math.sin(t * 6 + k)); s = _asiento(k); pega(g, s, 0 + k * 29, 66 - u)
        s = figura("capi", "sentado", 0, True); pega(g, amplia(s, 1), 296, 60 - .8 * abs(math.sin(t * 6)))
    im = tren7(t, 1, gente); en_mesa(im, letrero("SEGUNDA", "wine"), t, c, 278, 28, 0, -60); en_mesa(im, letrero("TERCERA", "brown"), t, e, 76, 28, 0, -60); return im


@lru_cache(None)
def _asiento(k):
    s = capa(56, 78); a = _fig("sold", "sentado", 0, True, "gold", None, False); s = capa(70, 104); pega(s, a, 0, 0); d = lapiz(s); x = 14; d.line((x, 86, x, 32), fill=C["ink"], width=5); d.line((x, 86, x, 50), fill=C["tan"], width=3); d.line((x, 50, x, 32), fill=C["grey"], width=2); return s.crop((8, 22, 70, 104)) if k % 2 == 0 else s.crop((8, 22, 70, 104)).transpose(Image.FLIP_LEFT_RIGHT)


son(ini(23) + .3, "zas"); son(cuando(23, "En tren") - .05, "silbato", 1.0); son(cuando(23, "En tren") + .4, "tren", .9); son(cuando(23, "El capitán"), "pop", .8); son(cuando(23, "Los soldados"), "pop", .8); son(cuando(23, "Los soldados") + .8, "tren", .7)


def s_sospecha(t):
    a = ini(24); D_ = fin(25) - a; n = 3; p = (t - a) / (fin(24) - a) * n; k = min(n - 1, int(p)); u = p - k if p < n else 1; via = (k + sale(cl(u / .42), 1)) * 520; fuera = cl((u - .45) / .12) * (1 - cl((u - .9) / .1)); im = cielo_dia().copy(); pega(im, tejados(23, 460, 60, 0, "sky", "blue", "ice", alt=(16, 36)), -20 - int(via * .08) % 40, 44); d = lapiz(im); d.rectangle((0, 100, W, H), fill=C["tan"]); [d.line((x, 100, x - 16, 130), fill=C["brown"]) for x in range(-int(via) % 40, W + 40, 40)]
    for j in range(1, n + 1):
        x = j * 520 - via + 40
        if -160 < x < W: d.rectangle((x, 52, x + 5, 104), fill=C["ink"]); d.rectangle((x + 100, 52, x + 105, 104), fill=C["ink"]); s = letrero(f"PARADA {j}", "blue"); pega(im, s, x + 52 - s.width // 2, 34); pega(im, cliente(j * 2, izq=True), x + 128, 34)
    for x in range(-int(via) % 180 - 180, W, 180): d.rectangle((x, 10, x + 6, 104), fill=C["pine"], outline=C["ink"])
    d.rectangle((0, 0, W, 14), fill=C["pine"], outline=C["ink"]); y0 = 104 + (int(t * 9) % 2 if u < .42 else 0)
    im2 = im; d.rectangle((0, y0, W, H), fill=C["brown"]); d.rectangle((0, y0 - 6, W, y0 + 4), fill=C["ink"]); d.rectangle((0, y0 + 76, W, y0 + 80), fill=C["gold"]); [d.line((x, y0 + 5, x, y0 + 75), fill=C["choco"]) for x in range(0, W, 24)]
    for j, x in enumerate((22, 128, 270)): d.rectangle((x, y0 + 14, x + 76, y0 + 62), fill=C["ink"], outline=C["tan" if j < 2 else "gold"], width=3); d.rectangle((x + 4, y0 + 18, x + 72, y0 + 58), fill=C["navy" if j < 2 else "wine"])
    q = capa(68, 40); pega(q, reduce(capitan().transpose(Image.FLIP_LEFT_RIGHT), 60, 70), 4, 4); im.alpha_composite(q, (274, y0 + 18)); q = capa(68, 40); pega(q, reduce(soldado(2), 52, 68), 6, 2); im.alpha_composite(q, (26, y0 + 18)); texto(im, 308, y0 + 66, "2", 8, "gold", None, True)
    s = soldado(1, 0, 0, parpadeo(t), 1, "firme" if fuera > .5 else "normal").crop((6, 0, 114, 118)); s = reduce(s, 72, 79); xx, yy = 130 + 20 * fuera, y0 + 24 - 34 * fuera; m = capa(W, H); pega(m, s, xx, yy); a_ = np.array(m); a_[y0 + 59:] = 0; a_[:, :132] = 0; a_[: y0 + 18][:, :] = a_[: y0 + 18] if fuera > .02 else 0; im.alpha_composite(Image.fromarray(a_)); d = lapiz(im); d.rectangle((128, y0 + 58, 204, y0 + 63), fill=C["tan"], outline=C["ink"])
    if fuera > .9: texto(im, 236, y0 - 28, "?", 16, "gold", centro=True)
    if t > cuando(24, "No se bajó") + .1: entra(im, placa("NO SE BAJA", "white", "green"), t, cuando(24, "No se bajó") + .1, 262, 12, 130)
    return im


for _k in range(3): _a = ini(24) + (fin(24) - ini(24)) / 3 * _k; son(_a, "tren", .8); son(_a + (fin(24) - ini(24)) / 3 * .45, "pop", .7)


def s_tranquilo(t):
    im = giro(t, "green", "pine", 4); cara(im, SOL(1), 40, 82, t, None, "pillo", 0, ojos=True if t > ini(25) + .5 else None); s = cuaderno6((("SE HA BAJADO: NO", "ink"), ("ES CAPITÁN: SÍ", "ink")), "INVESTIGACIÓN", 176, 84, "wine"); en_mesa(im, s, t, ini(25) - .1, 190, 38, 200, 0); [visto(im, 348, 76 + k * 16, 6, 3) for k in range(2) if t > ini(25) + .4 + k * .4]; return im


son(ini(25), "papel"); son(ini(25) + .4, "tacha", .8); son(ini(25) + .8, "tacha", .8)


def s_comida(t):
    b = cuando(26, "Y mandó") - .1
    if t < b:
        im = pared("brown", "tan").copy(); q = max(0, math.sin((t - ini(26)) * 5.2)); [cara(im, SOL(k), -18 + k * 74, 78, t, None, "normal", 0, ojos=True if q > .7 else False) for k in range(5)]; d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 166, W, 172), fill=C["sand"], outline=C["ink"])
        for k in range(5): x = 42 + k * 74; d.pieslice((x - 22, 144, x + 22, 180), 0, 180, fill=C["white"], outline=C["ink"]); d.ellipse((x - 22, 156, x + 22, 167), fill=C["orange"], outline=C["ink"]); y = 158 - 52 * q; d.line((x + 26, y + 16, x + 6, y), fill=C["ink"], width=4); d.line((x + 26, y + 16, x + 6, y), fill=C["ice"], width=2); d.ellipse((x - 4, y - 5, x + 9, y + 4), fill=C["ice"], outline=C["ink"])
        entra(im, placa("INVITA EL CAPITÁN", "ink", "gold"), t, ini(26) + .1, 118, 10, 0, -30); return im
    im = giro(t, "slate", "coal", 4); c = cuando(26, "las bayonetas")
    for k in range(10): on = t > c + k * .05; pega(im, fusil(on), 16 + k * 36, 22 + (0 if on else 0)); destello(im, 28 + k * 36, 26, t * 2 + k * .2) if on else None
    entra(im, placa("¡CALEN BAYONETAS!", "white", "red"), t, b, 116, 172 - 164, 0, -30); return im


[son(ini(26) + .3 + k * 1.21, "burbujas", .4) for k in range(2)]; [son(cuando(26, "las bayonetas") + k * .05, "llaves", .45) for k in range(10)]; son(cuando(26, "las bayonetas"), "cerrojo", 1.0)


def s_correa(t):
    b = cuando(27, "había que bajar") - .1; im = calle7(t, "gris"); cara(im, CAP, 14, 78, t, None, "normal" if t < b + .8 else "susto", 1); x = 246; cara(im, SOL(0), x, 84, t, None, "firme", -1); dice(im, 156, 26, ["MI CAPITÁN...", "EL REGLAMENTO"], 100) if t < b else None
    if t > b: k = .5 + .5 * math.sin(t * 9); flecha(im, 210 - 8 * k, 92, 268 - 8 * k, 126, "gold", 6); entra(im, placa("CORREA", "ink", "gold"), t, b, 162, 74, -40); d = lapiz(im); y = 84 + 60 + 6 * abs(math.sin(t * 5))
    return im


son(ini(27), "pop", .8); son(cuando(27, "había que bajar"), "bip", .9)


def s_abajo(t):
    b = ini(29) + .1
    if t < ini(29) - .12: im = giro(t, "wine", "choco", 5); cara(im, CAP, 132, 76, t, 28, "firme", 0); return im
    on = t > b; im = calle7(t, "gris"); [cara(im, SOL(k + 3, 1 if on else 0), -14 + k * 74, 48, t, None, "firme", 0, ojos=False) for k in range(5)]; [cara(im, SOL(k, 1 if on else 0), -22 + k * 77, 92, t, None, "firme", 0, ojos=False) for k in range(5)]
    if on: q = t - b; entra(im, placa("¡CLIC!", "ink", "gold", t=16), t, b, 140, 12, 0, -40)
    return tiembla(im, t, b, 4)


son(ini(29) + .1, "cerrojo", 1.6); son(ini(29) + .1, "golpe", .8); son(ini(28), "zas", .7)
P += [(23, 0, s_conquista), (24, 0, s_sospecha), (25, 0, s_tranquilo), (26, 0, s_comida), (27, 0, s_correa), (28, 0, s_abajo)]

# ============ 5. EL ALCALDE ============
def s_puertas(t):
    b, c = cuando(30, "No entra") - .1, cuando(30, "y no sale") - .1; im = pasillo7().copy()
    for k in range(3):
        a = ini(30) + .1 + k * .3
        if t > a: y = 178 - 60 * (1 - rebote(t - a, .35)); pisa(im, frente("sold", k), 46 + k * 126, y); pisa(im, frente("sold", k + 1), 88 + k * 126, y); x = 67 + k * 126
    if b < t: q = t - b; x = 420 - 190 * sale(q, .7) + 150 * sale(q - .9, .5); pisa(im, cliente(0, "anda", int(t * 8) % 4, izq=q < .85), x, 206); entra(im, placa("NADIE ENTRA", "white", "red"), t, b, 284, 14, 110)
    if c < t: q = t - c; x = 192 - 50 * sale(q, .4) + 50 * sale(q - .6, .3); pisa(im, tinte(figura("tesorero", "anda", int(t * 8) % 4, izq=q < .55), "ink", .0), x, 200); entra(im, placa("NADIE SALE", "white", "red"), t, c, 8, 34, -110)
    return im


[son(ini(30) + .3 + k * .3, "golpe", .9) for k in range(3)]; son(cuando(30, "No entra") + .75, "cerrojo", .9); son(cuando(30, "y no sale") + .4, "cerrojo", .9)


def _mesa_alcalde(im, y=160):
    mesa6(im, y, 40, 262); pega(im, expediente(3, 56), 52, y - 32); pega(im, tintero7(), 226, y - 22); return im


@lru_cache(None)
def tintero7(): c = capa(26, 24); d = lapiz(c); d.polygon([(5, 10), (19, 10), (23, 22), (1, 22)], fill=C["navy"]); d.rectangle((7, 6, 17, 10), fill=C["gold"]); return contorno(c)


def s_langerhans(t):
    b, c, e = cuando(31, "El doctor") - .1, cuando(31, "Jurista") - .1, cuando(31, "y oficial") - .1; im = despacho7().copy(); cara(im, "alcalde7", 92, 66, t, None, "normal", 0, ojos=True if (t % 2.4) < .5 else None); _mesa_alcalde(im); pega(im, hoja7(), 124, 146); pega(im, gira(pluma_(), 6 * math.sin(t * 16)), 156 + 8 * math.sin(t * 4), 94)
    entra(im, placa("DR. LANGERHANS", "ink", "gold", t=16), t, b, 140, 22, 250); entra(im, placa("JURISTA", "ink", "cream"), t, c, 250, 52, 150); entra(im, placa("OFICIAL EN LA RESERVA", "ink", "cream"), t, e, 200, 74, 200); return im


@lru_cache(None)
def hoja7(): c = capa(70, 22); d = lapiz(c); d.polygon([(8, 2), (62, 2), (68, 19), (1, 19)], fill=C["white"]); [d.line((8 + k, 5 + k * 3, 58 - k * 4, 5 + k * 3), fill=C["blue"]) for k in range(4)]; return contorno(c)


[son(ini(31) + k * .5, "pluma", .7) for k in range(5)]; son(cuando(31, "El doctor"), "zas", .8); son(cuando(31, "Jurista"), "pop"); son(cuando(31, "y oficial"), "pop")


def s_esusted(t):
    q = t - ini(32) + .1; ab = q > .06; im = despacho7(ab).copy(); cara(im, "alcalde7", 60, 66 - 16 * sale(q - .15, .2), t, None, "susto", 1, ojos=False); _mesa_alcalde(im); pega(im, gira(pluma_(), -20), 150, 92 - 10 * sale(q - .15, .2)); cara(im, SOL(1, 1), 300, 88 + 90 * (1 - sale(q - .3, .3)), t, None, "firme", -1); cara(im, CAP, 222, 78 + 150 * (1 - sale(q - .05, .25)), t, 32, "firme", -1); return tiembla(im, t, ini(32), 5)


son(ini(32) - .04, "golpe", 1.4); son(ini(32) + .3, "paso", 1.2); son(ini(32) + .5, "paso", 1.2)


def s_detenido(t):
    b = cuando(33, "en nombre") - .1; im = giro(t, "wine", "choco", 4); m = kaiser().crop((10, 0, 110, 130)); x0 = 250; d = lapiz(im); d.rectangle((x0, 14, x0 + 112, 158), fill=C["gold"], outline=C["ink"]); d.rectangle((x0 + 6, 20, x0 + 106, 152), fill=C["wine"], outline=C["tan"], width=2); q = capa(100, 130); pega(q, m, 0, 2); im.alpha_composite(q, (x0 + 6, 22)); cara(im, CAP, 60, 74, t, 33, "firme", 1 if t < b else 0)
    if t > b: [destello(im, x0 + 10 + k * 24, 26 + (k * 41) % 120, t + k * .3) for k in range(5)]
    sella(im, "DETENIDO", t, cuando(33, "detenido") + .15, 118, 36, "red", 7, 16) if t < b + 3 else None; return im


son(ini(33), "zas"); son(cuando(33, "detenido") + .18, "sello", 1.2); son(cuando(33, "en nombre"), "brillo")


def s_ruego(t):
    a, b, c = cuando(34, "le ruego") - .1, cuando(34, "Y el capitán") - .1, cuando(34, "usted") - .1; im = despacho7(True).copy(); cara(im, "alcalde7", 18, 78, t, 34 if a < t < b else None, "normal" if t < c else "susto", 1); cara(im, CAP, 244, 78, t, 34 if t > c else None, "firme", -1); q = t - c
    if a < t and q < .12: dice(im, 40, 40, ["LE RUEGO QUE..."], 50)
    if q > 0: y = -60 + 86 * sale(q, .14); dice(im, 96, y, ["¡USTED NO TIENE", "NADA QUE ROGAR!"], 170, t=8); humo(im, 110, 60, q - .1, .4)
    return tiembla(im, t, c + .12, 4)


son(cuando(34, "le ruego"), "pop", .8); son(cuando(34, "usted"), "golpe", 1.2)


def s_ilegal(t):
    b, c = cuando(35, "Le dijo") - .1, cuando(35, "Y le pidió") - .1; im = despacho7(True).copy() if t < b else giro(t, "blue", "navy", 3); y = 78 - 8 * sale(t - ini(35), .8)
    if t < b: cara(im, "alcalde7", 132, y, t, None, "firme", 0); [cara(im, SOL(k + 1, 1), (-14, 278)[k], 88, t, None, "normal", 1 - 2 * k) for k in range(2)]; return im
    cara(im, "alcalde7", 30, 74, t, None, "firme", 1); cara(im, CAP, 246, 80, t, None, "firme" if t < c else "susto", -1 if t < c + .6 else 1)
    if t < c: dice(im, 58, 24, ["ESTO ES ILEGAL."], 40)
    else: dice(im, 58, 18, ["¿Y SU", "AUTORIZACIÓN?"], 40, t=16); sudor(im, 344, 116, t) if t > c + .6 else None
    return im


son(ini(35), "brillo", .6); son(cuando(35, "Le dijo"), "maza", .7); son(cuando(35, "Y le pidió"), "maza", .9)


def s_misoldados(t):
    b = cuando(36, "son mis") - .1; im = giro(t, "navy", "ink", 2)
    if t < b: cara(im, CAP, 132, 76, t, 36, "firme", 0); return im
    q = t - b; [cara(im, SOL(k, 1), (166, 262)[k], 84 + 60 * (1 - sale(q, .25)), t, None, "firme", -1, ojos=False) for k in (0, 1)]; [pega(im, fusil(True), (156, 268, 366)[k], 40 + 60 * (1 - sale(q, .25))) for k in range(3)]; [destello(im, x + 11, 46, t * 1.5 + x) for x in (156, 268, 366)] if q > .3 else None; cara(im, CAP, 6, 78, t, 36, "pillo", 1); return tiembla(im, t, b + .1, 3)


son(cuando(36, "son mis"), "cerrojo", 1.6); son(cuando(36, "son mis") + .25, "brillo", .9)


def s_lafrase(t):
    im = Image.new("RGBA", (W, H), C["ink"]); [texto(im, 150, 46 + k * 28, s, 16, c, centro=True, sombra="wine") for k, (s, c) in enumerate((("«MI AUTORIZACIÓN", "cream"), ("SON MIS", "cream"), ("SOLDADOS»", "gold")))]; b = cuando(37, "Es el timo") - .1
    if t > b: d = lapiz(im); k = sale(t - b, .4); d.line((76, 128, 76 + 148 * k, 128), fill=C["red"], width=4)
    presentador(im, 262 + 150 * (1 - sale(t - ini(37), .3)), 78, t, 37, "pillo", -1, t > fin(37) - .2); return im


son(ini(37), "zas", .6); son(cuando(37, "Es el timo"), "tacha", 1.0)
P += [(30, 0, s_puertas), (31, 0, s_langerhans), (32, 0, s_esusted), (33, 0, s_detenido), (34, 0, s_ruego), (35, 0, s_ilegal), (36, 0, s_misoldados), (37, 0, s_lafrase)]


# ============ 6. EL BAÑO ============
def s_panuelo(t):
    b = cuando(38, "El alcalde") - .1
    if t < b: im = ayunt(t, "dia", 16.3); k = sale(t - ini(38), .5); c = amplia(capito(), 2); pega(im, c, 330 - c.width // 2 + 150 * (1 - k), 14); [pisa(im, frente("sold", j), 112 + j * 46, 192) for j in range(2)]; sella(im, "SUYA", t, cuando(38, "suya") + .05, 186, 74, "red", 9, 32); return im
    im = pared("pine", "green").copy(); q = t - b; d = lapiz(im); d.rectangle((226, 34, 232, 190), fill=C["brown"], outline=C["ink"]); d.rectangle((206, 186, 252, 192), fill=C["brown"], outline=C["ink"]); [d.line((229, 40, 229 + s * 20, 30), fill=C["brown"], width=4) for s in (1, -1)]; a = amplia(tinte(abrigo_civil(), "ink", 0), 1); pega(im, a, 188, 36)
    c = cuando(38, "ni coger") - .1; e = cuando(38, "pañuelo") + .1; x = ve(t, c, e, -10, 72) - (30 * sale(t - e, .15) if t > e else 0); cara(im, "alcalde7", x - 44, 80, t, None, "normal" if t < e else "susto", 1); d = lapiz(im)
    if t > c: d.line((x + 30, 206, x + 92, 140), fill=C["ink"], width=25); d.line((x + 30, 206, x + 92, 140), fill=C["slate"], width=21); d.line((x + 88, 144, x + 96, 136), fill=C["white"], width=19); d.ellipse((x + 88, 118, x + 112, 142), fill=C["skin"], outline=C["ink"]); [d.line((x + 104, y, x + 111, y), fill=C["skin2"]) for y in (125, 130, 135)]
    cara(im, SOL(3, 1), 278, 84, t, None, "firme", -1)
    if t > e: s = gira(fusil(True), 52); pega(im, s, 106 + 80 * (1 - sale(t - e, .15)), 74)
    return tiembla(im, t, e + .1, 3)


@lru_cache(None)
def abrigo_civil():
    c = capa(84, 126); d = lapiz(c); d.polygon([(28, 6), (56, 6), (72, 18), (80, 70), (68, 72), (64, 38), (68, 120), (16, 120), (20, 38), (16, 72), (4, 70), (12, 18)], fill=C["brown"], outline=C["ink"]); d.polygon([(44, 6), (56, 6), (72, 18), (80, 70), (68, 72), (64, 38), (68, 120), (46, 120)], fill=C["choco"]); d.line((42, 20, 42, 119), fill=C["ink"]); d.polygon([(28, 6), (42, 26), (56, 6)], fill=C["tan"], outline=C["ink"]); d.rectangle((22, 50, 38, 54), fill=C["ink"]); d.polygon([(22, 51), (24, 36), (30, 42), (35, 34), (38, 51)], fill=C["white"], outline=C["ink"]); return contorno(c)


son(cuando(38, "suya") + .08, "sello", 1.2); son(cuando(38, "pañuelo") + .12, "cerrojo", 1.5)


def s_cafe(t):
    b = cuando(39, "y hubo") - .1; c = cuando(39, "diera") - .1; im = pasillo7().copy(); cara(im, "frau", 4, 80, t, None, "normal" if t < b else "pena", 1); cara(im, SOL(4, 1), 262, 84, t, None, "firme", -1, ojos=False); d = lapiz(im); x = 158; d.ellipse((x - 46, 146, x + 46, 162), fill=C["gold"], outline=C["ink"]); d.ellipse((x - 38, 148, x + 38, 158), fill=C["sand"]); pega(im, amplia(taza7(), 1), x - 23, 124); frio = cl((t - b) / 2.0); vapor(im, x - 14, 122, t, 1.6 * (1 - frio))
    if t > b: pega(im, reloj(24, 4 + 2.0 * (t - b)), 134, 34) if t < c + .1 else None; [d.rectangle((x - 16 + j * 14, 116 + (j % 2) * 4 - 6 * (frio > .8), x - 14 + j * 14, 118 + (j % 2) * 4 - 6 * (frio > .8)), fill=C["sky"]) for j in range(3)] if frio > .8 else None
    if t > c: m = gesto7(1 if int(t * 5) % 2 else 0); pega(im, m, -96 + 200 * sale(t - c, .3), 24); entra(im, placa("PERMISO", "white", "green"), t, c + .2, 204, 40, 0, -60)
    return im


son(ini(39) + .1, "burbujas", .5); [son(cuando(39, "y hubo") + k * .3, "tic", 1.0) for k in range(5)]; son(cuando(39, "diera"), "brillo", .7)


def s_cena7(t):
    b = cuando(40, "Tenían") - .1; im = escritorio().copy(); llama(im, 28, 14, t); en_mesa(im, papel7("INVITACIÓN", ("CENA EN CASA", "DEL ALCALDE", "", "ESTA NOCHE"), 160, 130), t, ini(40), 34, 20, -200, 0, 3); sella(im, "ANULADA", t, cuando(40, "anular") + .1, 116, 118, "red", 9, 16)
    if t > b: [pega(im, tinte(cliente(k + 1, "pie", 0, True), "ink", 0), 212 + k * 40, 78 - 4 * abs(math.sin(t * 6 + k)) + 140 * (1 - sale(t - b - k * .1, .3))) for k in range(4)]; dice(im, 226, 34, ["¿Y LA CENA?"], 30)
    else: cara(im, "frau", 240, 78, t, None, "pena", -1)
    return im


son(ini(40), "papel"); son(cuando(40, "anular") + .13, "sello", 1.1); son(cuando(40, "Tenían"), "pop")


@lru_cache(None)
def _gentio(n=46, seed=2):
    """Cabezas de espaldas al borde de abajo, 400x70."""
    c = capa(420, 84); d = lapiz(c); r = random.Random(seed); P_ = sorted([(r.randint(0, 410), r.randint(8, 46)) for _ in range(n)], key=lambda q: q[1])
    for x, y in P_:
        h = r.randrange(4); col = r.choice(("brown", "slate", "wine", "pine", "navy", "tan", "mag")); d.pieslice((x - 14, y + 12, x + 14, y + 56), 180, 360, fill=C[col], outline=C["ink"]); d.rectangle((x - 14, y + 33, x + 14, 84), fill=C[col]); d.ellipse((x - 7, y, x + 7, y + 16), fill=C[r.choice(("choco", "tan", "grey", "ink", "sand"))], outline=C["ink"])
        if h == 0: d.pieslice((x - 8, y - 6, x + 8, y + 12), 180, 360, fill=C["ink"]); d.line((x - 11, y + 3, x + 11, y + 3), fill=C["ink"], width=3)
        elif h == 1: d.rectangle((x - 7, y - 12, x + 7, y + 2), fill=C["coal"], outline=C["ink"]); d.line((x - 11, y + 3, x + 11, y + 3), fill=C["ink"], width=3)
        elif h == 2: d.pieslice((x - 9, y - 4, x + 9, y + 12), 180, 360, fill=C["tan"], outline=C["ink"])
    return c


def s_gentio(t):
    b = cuando(41, "Y la policía") - .1; im = ayunt(t, "dia", 16.6); [pisa(im, frente("poli", k, True), 60 + k * 66, 190 - 80 * 0 + 120 * (1 - sale(t - b - k * .08, .3))) for k in range(5)] if t > b else None; pega(im, _gentio(30, 7), -18 + 3 * math.sin(t * 2.3), 138 + 2 * math.sin(t * 5)); pega(im, _gentio(34, 2), -10 - 3 * math.sin(t * 2), 154 + 2 * math.sin(t * 6 + 1))
    dice(im, 26 + 6 * math.sin(t), 96, ["¿QUÉ PASA?"], 30) if t < b else None; entra(im, placa("CIRCULEN, CIRCULEN", "white", "blue"), t, b + .3, 118, 78, 0, -100); return im


son(ini(41), "viva", .45); son(cuando(41, "Y la policía") + .1, "silbato", .7)


def s_cuidando(t):
    im = Image.new("RGBA", (W, H), C["skin3"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["brown"]) for y in range(8, H, 9)]; d.polygon([(196, H), (196, 74), (270, 14), (344, 74), (344, H)], fill=C["cream"], outline=C["ink"]); d.polygon([(208, H), (208, 78), (270, 30), (332, 78), (332, H)], fill=C["ink"]); k = sale(t - cuando(42, "al ladrón") + .3, .3) if t > cuando(42, "al ladrón") - .3 else 0; m = capa(W, H); cara(m, CAP, 210 + 40 * (1 - k), 74, t, None, "pillo", -1); pega(m, saca("M"), 288 + 40 * (1 - k), 146); a = np.array(m); a[:, :209] = 0; a[:, 332:] = 0
    im.alpha_composite(Image.fromarray(a)) if k > 0 else None; [cara(im, POL(j), (-8, 84)[j], 86, t, None, "firme", -1) for j in range(2)]; entra(im, placa("PUERTA VIGILADA", "ink", "gold"), t, ini(42) + .2, 10, 34, -160); return im


son(ini(42), "zas", .7); son(cuando(42, "al ladrón"), "moneda", 1.0)


@lru_cache(None)
def banera():
    c = capa(190, 92); d = lapiz(c); d.rounded_rectangle((8, 18, 180, 78), 24, fill=C["white"]); d.rectangle((8, 18, 180, 40), fill=C["white"]); d.rectangle((2, 14, 186, 22), fill=C["ice"], outline=C["ink"]); d.line((20, 72, 168, 72), fill=C["ice"], width=3); [d.polygon([(x, 74), (x + 14, 74), (x + 7, 89)], fill=C["gold"], outline=C["ink"]) for x in (34, 142)]; return contorno(c)


def burbujas7(im, t, x0, x1, y):
    d = lapiz(im)
    for j in range(12): q = (t * .5 + j * .083) % 1; r = 3 + j % 4; x = x0 + (x1 - x0) * ((j * .37) % 1) + 3 * math.sin(t * 2 + j); yy = y - 50 * q; d.ellipse((x - r, yy - r, x + r, yy + r), outline=C["white"]); d.point((x - 1, yy - 1), fill=C["white"])


def s_inspector(t):
    b = cuando(43, "Quería") - .1; im = pasillo7().copy(); x = 96 + 180 * (1 - sale(t - ini(43) - .2, .8)) * 1 if t < ini(43) + 1.2 else 96; x = ve(t, ini(43) + .1, ini(43) + 1.2, 400, 40 if t > b else 40); u = 4 * abs(math.sin(t * 9)) if t < ini(43) + 1.2 else 0; cara(im, lambda *a: jaeckel(*a), x, 78 - u, t, None, "pillo" if t > b else "normal", 1); pega(im, amplia(pato(), 1), x + 98, 146 - u); entra(im, placa("INSPECTOR DE POLICÍA", "ink", "gold"), t, cuando(43, "el inspector") - .1, 14, 20, -190) if t < b else None
    if t > b:
        g = bocadillo(188, 112, 22, True, True); q = capa(188, 112); d = lapiz(q); d.rectangle((0, 0, 188, 112), fill=C["ice"]); [d.rectangle((xx, yy, xx + 15, yy + 15), outline=C["white"]) for xx in range(0, 188, 16) for yy in range(0, 112, 16)]; pega(q, reduce(jaeckel(0, True, 0, "pillo").crop((10, 0, 110, 96)), 66, 64), 60, 12); pega(q, reduce(banera(), 150, 72), 20, 46); burbujas7(q, t, 34, 150, 58); pega(q, pato(), 128, 36 + 2 * math.sin(t * 3)); g.alpha_composite(q.crop((0, 0, 178, 100)), (6, 7)); pega(im, g, 180, 8 + 130 * (1 - sale(t - b, .25)))
    return im


pasos(ini(43) + .1, ini(43) + 1.2, .2, .8); son(cuando(43, "el inspector"), "pop"); son(cuando(43, "Quería"), "burbujas", 1.0); son(cuando(43, "un baño"), "chapuzon", .5)


def s_selopidio(t):
    b = cuando(44, "Así que") - .1; im = despacho7(True).copy()
    if t < b: cara(im, "alcalde7", 28, 72, t, None, "pena", 1); [pega(im, fusil(True), x, 40) for x in (12, 144)]; cara(im, lambda *a: jaeckel(*a), 218, 78, t, None, "susto" if t > ini(44) + .8 else "normal", -1); return im
    cara(im, CAP, 20, 76, t, None, "normal" if t < b + 1.0 else "firme", 1); cara(im, lambda *a: jaeckel(*a), 236, 80 + 6 * sale(t - b - .4, .3), t, None, "normal", -1); pega(im, pato(), 330, 146); dice(im, 178, 24, ["¿ME PUEDO IR", "A BAÑAR?"], 110, t=8) if t > b + .3 else None; return im


son(cuando(44, "estaba detenido"), "pop", .6); son(cuando(44, "Así que") + .3, "pop", 1.0)


def s_permiso(t):
    b = cuando(45, "le dio") - .1; im = giro(t, "blue", "navy", 4)
    if t < b: cara(im, CAP, 16, 76, t, None, "firme", 1); k = cl((t - cuando(45, "con un gesto") + .1) / .3); m = amplia(gesto7(int(t * 6) % 2 if k >= 1 else 0), 2); pega(im, m, 400 - 226 * sale(k, 1), 30) if k > 0 else None; return im
    d = lapiz(im); d.rectangle((0, 0, W, H), fill=C["ice"]); [d.rectangle((xx, yy, xx + 23, yy + 23), outline=C["white"]) for xx in range(0, W, 24) for yy in range(0, 168, 24)]; d.rectangle((0, 168, W, H), fill=C["blue"]); cara(im, lambda *a: jaeckel(*a), 118, 34, t, None, "pillo", 0, ojos=True); pega(im, banera(), 92, 98); burbujas7(im, t, 110, 266, 112); pega(im, pato(), 226, 88 + 3 * math.sin(t * 4)); sella(im, "PERMISO CONCEDIDO", t, b + .15, 192, 30, "green", 4, 16); return im


son(cuando(45, "con un gesto"), "zas"); son(cuando(45, "le dio"), "chapuzon", .9); son(cuando(45, "le dio") + .1, "sello", .8)
P += [(38, 0, s_panuelo), (39, 0, s_cafe), (40, 0, s_cena7), (41, 0, s_gentio), (42, 0, s_cuidando), (43, 0, s_inspector), (44, 0, s_selopidio), (45, 0, s_permiso)]


# ============ 7. LA CAJA ============
TES = lambda b, p, m, g: tesorero(b, p, m, g)
TEM = lambda b, p, m, g: tesorero(b, p, m, g, True)


def s_dijono(t):
    b, c = cuando(46, "El tesorero") - .1, cuando(46, "Sin permiso") - .1; im = tesoreria().copy(); pega(im, gran_caja(), 206, 22)
    if t > b:
        x = 150 - 150 * (1 - sale(t - b, .35)); cara(im, TES, x, 62, t, None, "firme", -1 if int(t * 1.6) % 2 else 1); d = lapiz(im); [(d.line(q, fill=C["ink"], width=17), d.line(q, fill=C["pine"], width=13)) for q in ([(x + 100, 176), (x + 150, 150), (x + 164, 118)], [(x + 84, 190), (x + 150, 180), (x + 176, 160)])]; [d.ellipse((x + a, y, x + a + 15, y + 15), fill=C["skin"], outline=C["ink"]) for a, y in ((158, 106), (170, 150))]; dice(im, 96, 22, ["¡NO!"], 60, t=16)
    entra(im, placa("FIRMA DEL ALCALDE: NO HAY", "white", "red"), t, c, 90, 184 - 26, 0, 60) if t > c else None; return im


son(cuando(46, "El tesorero"), "zas"); son(cuando(46, "dijo que no"), "golpe", .9); son(cuando(46, "Sin permiso"), "pop", .8)


def s_superior(t):
    b = cuando(48, "superior") - .05; im = tesoreria().copy(); 
    if t < ini(48) - .1: cara(im, CAP, 132, 76, t, 47, "firme", 1); return im
    cara(im, CAP, 18, 76, t, 48, "firme", 1); on = t > b; cara(im, TEM if on else TES, 238, 78 - 5 * (b < t < b + .2), t, None, "susto" if on else "firme", -1)
    if on: humo(im, 254, 190, t - b, .4); humo(im, 342, 190, t - b, .4); entra(im, placa("¡CLAC!", "ink", "gold"), t, b, 270, 34, 0, -40)
    return im


son(ini(47), "zas", .7); son(cuando(48, "superior"), "cerrojo", 1.3); son(cuando(48, "superior") + .05, "pop", 1.0)


@lru_cache(None)
def libro7(n=0):
    """Libro de cuentas con n renglones ya sumados. 220x120."""
    c = capa(222, 122); d = lapiz(c); d.rectangle((1, 4, 220, 120), fill=C["wine"], outline=C["ink"]); [d.rectangle(q, fill=C["white"], outline=C["ink"]) for q in ((6, 1, 111, 114), (111, 1, 216, 114))]; [d.line((x0 + 6, y, x0 + 98, y), fill=C["ice"]) for x0 in (6, 111) for y in range(18, 112, 10)]; [d.line((x0 + 62, 6, x0 + 62, 110), fill=C["blush"]) for x0 in (6, 111)]; r = random.Random(3)
    for k in range(min(n, 18)): x0 = 6 if k < 9 else 111; y = 10 + k % 9 * 10; d.line((x0 + 8, y + 3, x0 + 8 + r.randint(24, 48), y + 3), fill=C["navy"], width=2); d.line((x0 + 70, y + 3, x0 + 70 + r.randint(12, 26), y + 3), fill=C["choco"], width=2)
    return contorno(c)


def s_cuentas(t):
    b, c = cuando(49, "El tesorero") - .1, cuando(49, "Tardó") - .1; im = tesoreria().copy()
    if t < b: cara(im, TEM, 132, 76, t, 49, "normal", 0); dice(im, 200, 40, ["AH, BUENO."], 8); return im
    q = t - b; k = cl((t - c) / (fin(49) + .2 - c)); cara(im, TEM, 60, 48, t, None, "normal", 0, ojos=True if t % 1.6 < .8 else None); mesa6(im, 160, -1, 250); pega(im, libro7(int(q * 6)), 16, 118); pega(im, gira(pluma_(), 7 * math.sin(t * 18)), 130 + 40 * ((t * .8) % 1), 92)
    pega(im, reloj(34, 15.9 + (k if t > c else 0)), 190, 12); s = amplia(figura("capi", "sentado", 0, True), 2); pega(im, amplia(silla4(), 2), 292, 100); pega(im, s, 270, 70); [texto(im, 300 + j * 14, 58 - j * 12 - 3 * math.sin(t * 3), "Z", 8, "white") for j in range(3)] if t > c + .3 else None; return im


son(ini(49), "pop"); [son(cuando(49, "El tesorero") + k * .32, "pluma", .8) for k in range(8)]; [son(cuando(49, "Tardó") + k * .22, "tic", 1.1) for k in range(6)]


def s_centimos(t):
    b = cuando(50, "y él cuadraba") - .1; im = escritorio().copy()
    if t < b: im = tesoreria().copy(); pega(im, gran_caja(2), 178, 24); pisa(im, capito("anda", int(t * 6) % 4, True), 160 - 40 * (t - ini(50)), 192); vuelan(im, franco(), t, ini(50), (240, 70), (130, 140), 6, .18, 30); return im
    pega(im, amplia(centimo(), 3), 60, 38); x, y = 104 + 30 * math.sin(t * 2.4), 66 + 16 * math.cos(t * 2.9); pega(im, amplia(lupa(16), 2), x, y); [pega(im, moneda(8), 250 + j * 24, 150 - k * 5) for j in range(4) for k in range(1 + min(j * 2 + 1, int((t - b) * 9)))]; rotulin(im, 294, 34, 130, "DIFERENCIA", "0,01", "red" if int(t * 5) % 2 else "gold", 16); return im


@lru_cache(None)
def centimo(): c = capa(42, 42); d = lapiz(c); d.ellipse((1, 1, 39, 39), fill=C["tan"]); d.ellipse((4, 4, 36, 36), outline=C["brown"]); texto(c, 21, 14, "1", 16, "choco", None, True); return contorno(c)


[son(ini(50) + k * .18, "papel", .6) for k in range(6)]; [son(cuando(50, "y él cuadraba") + k * .16, "moneda", .5) for k in range(7)]


def s_marcos(t):
    b = cuando(51, "Voigt") - .1
    if t < b: im = giro(t, "wine", "choco", 5); pega(im, amplia(monton("oro", cl((t - ini(51)) / 1.0)), 2), 80, 26) if t > ini(51) + .1 else None; rotulin(im, 192, 14, 172, "MARCOS, MÁS O MENOS", miles(4000 * sale(t - ini(51) - .2, 1.4)), "gold", 16); return im
    im = carbonera().copy(); x = 190 - 34 * ((t - b) % 3.4); p = int(t * 5) % 4; pisa(im, figura("voigtg", "anda", p, True), x, 194); pega(im, saco7(), x - 2, 194 - 66 - p % 2); entra(im, placa("3,50 MARCOS AL DÍA", "ink", "gold"), t, cuando(51, "por tres") - .1, 14, 26, -180); return im


@lru_cache(None)
def saco7(): c = capa(40, 44); d = lapiz(c); [d.polygon([(x, 10), (x + 4, y), (x + 10, y + 1), (x + 12, 10)], fill=C["ink"], outline=C["coal"]) for x, y in ((8, 3), (16, 1), (22, 4))]; d.polygon([(8, 10), (32, 9), (37, 24), (35, 40), (6, 41), (3, 26)], fill=C["tan"]); d.polygon([(24, 10), (32, 9), (37, 24), (35, 40), (24, 40)], fill=C["brown"]); d.line((8, 12, 32, 11), fill=C["sand"], width=2); [d.line((9 + k * 7, 18, 8 + k * 8, 36), fill=C["brown"]) for k in range(3)]; return contorno(c)


[son(ini(51) + .1 + k * .1, "moneda", .6) for k in range(13)]; son(cuando(51, "Voigt"), "zas", .5); pasos(cuando(51, "Voigt") + .1, fin(51), .4, .6)


def s_sueldo(t):
    im = giro(t, "slate", "coal", 3); k = cl((t - ini(52)) / 1.8); s = monton("carbon", 1.0); pega(im, amplia(s, 1), 24, 104); pega(im, amplia(monton("oro", 1.0), 1), 250, 104); n = min(3, int(k * 3.4)); A = calendario("AÑO", str(max(1, n)), 88); pega(im, A, 192 - A.width // 2, 54 + (4 if (k * 3.4) % 1 < .15 else 0)); texto(im, 80, 84, "DE CARBÓN", 8, "white", centro=True); texto(im, 306, 84, "EN UNA TARDE", 8, "gold", centro=True); return im


[son(ini(52) + 1.8 * k / 3.4, "papel", .9) for k in range(4)]


def s_recibo7(t):
    b, c = cuando(53, "y él lo firmó") - .1, cuando(53, "Con nombre") - .1; im = escritorio().copy(); llama(im, 28, 14, t); en_mesa(im, papel7("RECIBO", ("", "RECIBIDO: TODO", "", "", "FIRMADO:"), 184, 146), t, ini(53), 100, 14, 0, -170)
    if t > b: k = cl((t - b) / 1.0); d = lapiz(im); L = [(126 + q, 132 + (7 * math.sin(q * .35) + 4 * math.sin(q * .9)) * (1 - q / 180)) for q in range(0, max(2, int(130 * k)), 2)]; d.line(L, fill=C["navy"], width=2) if len(L) > 1 else None; pega(im, pluma_(), L[-1][0] - 4, L[-1][1] - 60) if k < 1 else None
    sella(im, "NOMBRE FALSO", t, c + .1, 196, 100, "red", 8, 16); return tiembla(im, t, c + .22, 3)


son(ini(53), "papel", 1.1); [son(cuando(53, "y él lo firmó") + k * .25, "pluma", 1.0) for k in range(4)]; son(cuando(53, "Con nombre") + .13, "sello", 1.4)


def s_igual(t):
    b, c = cuando(54, "reconoció") - .1, cuando(54, "Sin recibo") - .1; im = sala7().copy(); [cara(im, j, x, 50, t, None, "firme" if t < b + 1.2 else "susto", -1) for j, x in (("jf1", 200), ("jf0", 288))]; estrado(im, 308, 176, 150); cara(im, TES, 24, 72, t, None, "normal" if t < c else "pena", 1); mesa6(im, 178, -1, 174); dice(im, 44, 20, ["SE LO HABRÍA", "DADO IGUAL"], 40) if b + .3 < t < c else None; dice(im, 44, 26, ["SIN RECIBO"], 40) if t > c else None; return im


son(ini(54), "maza", .8); son(cuando(54, "reconoció") + .3, "pop"); son(cuando(54, "Sin recibo"), "pop", 1.2)
P += [(46, 0, s_dijono), (47, 0, s_superior), (49, 0, s_cuentas), (50, 0, s_centimos), (51, 0, s_marcos), (52, 0, s_sueldo), (53, 0, s_recibo7), (54, 0, s_igual)]

# ============ 8. ¿QUÉ DETENIDOS? ============
def simon(im, x, y, t, sold=True, izq=False, dentro=None, v=9, **k):
    """Coche de caballos con cochero y, si toca, un soldado en el pescante; dentro: busto que asoma por la ventanilla."""
    c = capa(172, 120); coche(c, 0, 30, int(t * v), "ink", "coal", hueco="gold", **k)
    if dentro is not None: q = capa(21, 17); pega(q, reduce(dentro, 24, 28), -1, 0); c.alpha_composite(q, (29, 66))
    if sold: pega(c, _fig("sold", "sentado", 0, True, "gold", None, False), 30, 8); d = lapiz(c); d.line((57, 72, 50, 22), fill=C["ink"], width=5); d.line((57, 72, 53, 44), fill=C["tan"], width=3); d.line((53, 44, 50, 22), fill=C["grey"], width=2); d.line((50, 22, 49, 8), fill=C["white"], width=2)
    pega(im, c.transpose(Image.FLIP_LEFT_RIGHT) if izq else c, x, y - 30)


def s_coches(t):
    im = calle7(t, "gris", False); q = t - ini(55); d = lapiz(im); [d.line((x, 200 + x % 7, x + 18, 200 + x % 7), fill=C["grey"]) for x in range(-int(q * 60) % 60 - 60, W, 60)]; [simon(im, x + 34 * q, 112 + (int(t * 9 + k) % 2), t, True, dentro=retrato(w)) for k, (x, w) in enumerate(((-150, "tesorero"), (40, "alcalde7")))]; im = lluvia_(im, t); entra(im, placa("A BERLÍN, DETENIDOS", "ink", "gold"), t, cuando(55, "a Berlín"), 8, 28, -170); return im


def lluvia_(im, t, n=70): r = lluvia(im, t, n); return r if r is not None else im


son(ini(55), "galope", .7); son(ini(55) + 2.4, "galope", .6); son(ini(55), "lluvia", .5); son(ini(55) + 2.6, "lluvia", .5)


@lru_cache(None)
def interior7():
    """Interior del coche: acolchado y dos ventanillas."""
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.line((x, 0, x + H, H), fill=C["choco"]) for x in range(-W, W, 26)]; [d.line((x, 0, x - H, H), fill=C["choco"]) for x in range(0, W * 2, 26)]; [d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["gold"]) for y in range(13, H, 26) for x in range((y // 13 % 4) * 13 % 26, W, 26)]; [d.rectangle((x, 24, x + 74, 118), fill=C["tan"], outline=C["ink"], width=2) for x in (24, 286)]; return im


def s_honor(t):
    b = cuando(56, "Y su mujer") - .1; im = interior7().copy(); v = capa(66, 86); g = _gris().crop((0, 40, 66, 126)); v.paste(g, (0, 0)); pega(v, casas(41, 420, 150, "gris", (112, 142)), -int(t * 60) % 354 - 354, 10); lluvia_(v, t, 16); [im.paste(v, (x, 28)) for x in (28, 290)]; u = int(t * 8) % 2; cara(im, "alcalde7", 96 if t < b else ve(t, b, b + .4, 96, 60), 76 + u, t, None, "firme", 0 if t < b else 1)
    if t < b: pega(im, amplia(mano_pecho(), 1), 142, 156 + u); dice(im, 178, 40, ["PALABRA", "DE HONOR."], 12)
    else: cara(im, "frau", 184 + 220 * (1 - sale(t - b, .3)), 78 + u, t, None, "firme", -1); dice(im, 214, 34, ["YO VOY."], 24) if t > b + .5 else None
    return im


@lru_cache(None)
def mano_pecho(): c = capa(70, 40); d = lapiz(c); d.polygon([(2, 36), (6, 22), (34, 14), (36, 30), (20, 38)], fill=C["coal"]); d.rectangle((32, 12, 38, 31), fill=C["white"]); d.rounded_rectangle((38, 12, 62, 29), 6, fill=C["skin"]); [d.line((46, y, 62, y), fill=C["skin2"]) for y in (17, 21, 25)]; return contorno(c)


son(cuando(56, "palabra"), "pop", .8); son(ini(56), "galope", .4); son(cuando(56, "Y su mujer"), "zas", .8); son(cuando(56, "Y su mujer") + .5, "pop", 1.0)


def s_llegan(t):
    b, c = cuando(57, "«Traemos") - .1, cuando(57, "¿Qué") - .1
    if t < b: im = guardia_nueva().copy(); x = -190 + 260 * sale(t - ini(57), 2.0); simon(im, x, 122, t, True, dentro=retrato("alcalde7"), v=9 * (1 - cl((t - ini(57)) / 2.0))); im = lluvia_(im, t); entra(im, placa("CUERPO DE GUARDIA, BERLÍN", "ink", "gold"), t, ini(57) + .2, 8, 8, -220); return im
    im = guardia_nueva().copy(); im = tinte(im, "ink", .35); cara(im, "alcalde7", -16, 82, t, None, "pena", 1); cara(im, SOL(2, 1), 74, 84, t, None, "firme", 1); cara(im, OFI, 246, 76, t, None, "normal" if t < c else "susto", -1); dice(im, 64, 20, ["TRAEMOS A LOS", "DETENIDOS."], 60) if t < c else dice(im, 206, 22, ["¿QUÉ DETENIDOS?"], 90); return im


son(ini(57), "galope", .6); son(ini(57) + .1, "lluvia", .5); son(cuando(57, "«Traemos"), "golpe", .6); son(cuando(57, "¿Qué"), "pop", 1.3)


def s_llaman(t):
    b = cuando(58, "Nadie") - .1; im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((x, 0, x, H), fill=C["coal"]) for x in range(4, W, 18)]; pega(im, telefono06(2, False), 10, 12); cara(im, OFI, 108, 78, t, None, "normal" if t < b else "susto", 1 if t < b else 0); d = lapiz(im); d.line([(36, 128), (70, 172), (112, 150)], fill=C["ink"], width=2); d.rectangle((104, 124, 116, 152), fill=C["ink"], outline=C["grey"]); d.rectangle((101, 120, 119, 128), fill=C["ink"], outline=C["grey"])
    if t < b: [d.arc((92 - r, 134 - r, 92 + r, 134 + r), 140, 220, fill=C["gold"], width=2) for r in (10, 18, 26) if int(t * 9 + r) % 3]
    for k, l in enumerate(("CUARTEL", "COMANDANCIA", "PALACIO")): x, y = 222, 26 + k * 46; d = lapiz(im); d.rectangle((x, y, x + 154, y + 34), fill=C["cream"], outline=C["ink"], width=2); texto(im, x + 10, y + 14, l, 8, "ink", None); sella(im, "NO", t, b + .1 + k * .35, x + 130, y + 17, "red", (8, -6, 5)[k], 16)
    return im


[son(ini(58) + k * .5, "bip", .7) for k in range(3)]; [son(cuando(58, "Nadie") + .02 + k * .35, "sello", .9) for k in range(3)]


def s_mediahora(t):
    b = cuando(59, "Y se fue") - .1; im = ayunt(t, "tarde", 17.6); [pisa(im, soldadito("pie", 0, False, "presenta", True), 44 + k * 27, 200) for k in range(5)]; q = t - b; x = 232 + (max(0, q) * 74); pisa(im, capito("pie" if q < 0 else "anda", int(t * 6) % 4, q < 0), x, 202); pega(im, saca("M"), x + 8, 202 - 46) if q > 0 else None; dice(im, 176, 90, ["AGUANTEN", "MEDIA HORA."], 54) if ini(59) + 1.3 < t < b else None; return im


son(ini(59) + 1.3, "pop"); pasos(cuando(59, "Y se fue"), fin(59) + .2, .32, .9)


@lru_cache(None)
def _anden_t():
    """El mismo andén, al atardecer y sin tren."""
    im = cielo("ocaso").copy(); pega(im, tejados(23, 460, 70, 0, "dusk", "ink", "gold", alt=(20, 44)), -20, 70); d = lapiz(im); d.rectangle((0, 136, W, 170), fill=C["coal"]); d.line((0, 150, W, 150), fill=C["grey"], width=2); im.alpha_composite(tinte(_marquesina(), "dusk", .35)); return im


def s_solo(t):
    b = cuando(60, "Con el") - .1; im = _anden_t().copy(); x = 90 + 46 * (t - ini(60)); pisa(im, capito("anda", int(t * 5) % 4), x, 196); pega(im, saca("M"), x + 8, 150)
    if t > b: destello(im, x + 26, 156, t * 2); entra(im, placa("4.000 MARCOS", "ink", "gold"), t, b, 238, 44, 150)
    return im


pasos(ini(60), fin(60) + .3, .4, 1.1); son(cuando(60, "Con el"), "moneda", .9)


def s_traje(t):
    b, c = cuando(61, "y pidió") - .1, cuando(61, "En el juicio") - .1
    if t < c:
        im = calle7(t, "noche", False); q = t - ini(61); x = 210 + 200 * (1 - sale(q, .8)) if t < c - .9 else 210 - 330 * (t - c + .9) ** 1.5; simon(im, x, 100, t if q < .8 or t > c - .9 else 0, False, True, dentro=capitan() if t > c - 1.0 else None); pisa(im, capito("senala" if q > .3 else "pie"), 150, 190) if t < c - .95 else None; dice(im, 60, 74, ["¡A POR UN TRAJE!"], 96) if b < t < c - .95 else None; return im
    im = sala7().copy(); cara(im, VOJ, 40, 74, t, None, "firme", 1, ojos=False if int(t * 2) % 3 else None); mesa6(im, 178, -1, 200); [cara(im, j, x, 56, t, None, "normal", -1) for j, x in (("jf1", 210), ("jf0", 296))]; estrado(im, 312, 160, 156); dice(im, 12, 26, ["¡UN ROBO!"], 74, t=16) if t > c + .3 else None; return im


son(ini(61), "galope", .5); son(cuando(61, "y pidió"), "pop"); son(cuando(61, "En el juicio"), "maza", .7); son(cuando(61, "En el juicio") + .35, "pop", 1.1)


@lru_cache(None)
def escaparate():
    im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im); d.rectangle((0, 0, W, 34), fill=C["ink"], outline=C["gold"], width=2); texto(im, 192, 10, "SASTRERÍA DE LUJO", 16, "gold", None, True); d.rectangle((14, 42, 250, 178), fill=C["wine"], outline=C["gold"], width=3); [d.line((x, 45, x, 176), fill=C["mag"]) for x in range(24, 248, 12)]; [d.polygon([(x, 44), (x + 30, 44), (x + 6, 90)], fill=C["red"], outline=C["ink"]) for x in (16, 218)]
    for k, x in enumerate((60, 124, 188)): s = np.array(retrato(("emile", "march1", "sastre")[k])); s[:86] = 0; s = Image.fromarray(s); d = lapiz(s); d.ellipse((52, 80, 68, 96), fill=C["sand"], outline=C["ink"]); pega(im, s.resize((90, 105), Image.NEAREST), x - 45, 44); d = lapiz(im); d.rectangle((x - 2, 148, x + 2, 172), fill=C["gold"]); d.rectangle((x - 14, 170, x + 14, 175), fill=C["gold"], outline=C["ink"])
    d = lapiz(im); d.rectangle((0, 182, W, H), fill=C["slate"]); d.rectangle((262, 42, 372, 182), fill=C["choco"], outline=C["gold"], width=2); d.rectangle((272, 52, 362, 172), fill=C["gold"]); return im


def s_cara(t):
    b = cuando(62, "a la tienda") - .1; im = escaparate().copy(); k = cl((t - b) / 1.6); s = _precio(int(112 * k)); pega(im, s, 118, 98); cara(im, "sastre", 276, 60, t, None, "pillo", -1); d = lapiz(im); d.rectangle((262, 176, 372, 182), fill=C["ink"])
    entra(im, placa("LA MÁS CARA", "ink", "gold"), t, cuando(62, "más cara"), 20, 158, -130); [destello(im, x, y, t + x) for x, y in ((40, 60), (150, 54), (226, 100), (340, 50))]; return im


@lru_cache(None)
def _precio(largo):
    c = capa(66, 34 + largo); d = lapiz(c); d.rectangle((4, 2, 60, 28 + largo), fill=C["cream"], outline=C["ink"]); [texto(c, 32, 8 + j * 12, ("1", "0", "0", "0", "0", "0", "0", "0", "0", "0")[j], 8, "red", None, True) for j in range(1 + largo // 12)]; return c


son(cuando(62, "a la tienda"), "brillo"); [son(cuando(62, "a la tienda") + k * .16, "tecla", .7) for k in range(10)]


def s_noseiba(t):
    b, c = cuando(63, "No se iba") - .1, cuando(63, "Se lo había") - .1; im = ayunt(t, "noche", 21 + (t - ini(63)) * .3); q = t - ini(63); tira = 3 * math.sin(t * 9) if q > 1.6 and t < c else 0; x = 214; s = _fig("sold", "pie", 0, True, "gold", "presenta", True); pisa(im, amplia(s, 1), x, 200); telaranas(im, x + 14, 118, 20); d = lapiz(im)
    if q > 1.0 and t < c + .2: xx = max(140 - 30, -40 + 260 * (q - 1.0)) if q < 1.6 else 176 - 0; xx = min(176, -40 + 360 * (q - 1.0)); pisa(im, figura("oficialito", "senala"), xx + tira, 196)
    if b < t < c: dice(im, 226, 70, ["NO."], 12, t=16)
    if t > c: k = sale(t - c, .4); im = luz(im, x, 160, 200 - 130 * k, "ink", 50); dice(im, 120, 58, ["ÓRDENES DEL CAPITÁN"], 100)
    return im


FIGURAS["tenientep"] = FIGURAS["oficialito"]
[son(ini(63) + 1.6 + k * .35, "cuerda", .6) for k in range(4)]; son(cuando(63, "No se iba"), "pop", 1.2); son(cuando(63, "Se lo había"), "pop", .8); son(fin(63) + .2, "campana", .4)
P += [(55, 0, s_coches), (56, 0, s_honor), (57, 0, s_llegan), (58, 0, s_llaman), (59, 0, s_mediahora), (60, 0, s_solo), (61, 0, s_traje), (62, 0, s_cara), (63, 0, s_noseiba)]


# ============ 9. DIEZ DÍAS ============
@lru_cache(None)
def _per7(k): return gotico.__wrapped__((("¡UN FALSO", "CAPITÁN!"), ("¿QUIÉN ERA", "EL CAPITÁN?"), ("KÖPENICK,", "TOMADA"))[k], 150, 130, foto=reduce(capitan().crop((14, 0, 106, 104)), 38, 44))


@lru_cache(None)
def _per7b(): return gotico.__wrapped__(("¿QUIÉN ERA", "EL CAPITÁN?"), 116, 98, foto=reduce(capitan().crop((14, 0, 106, 104)), 34, 38))


def s_rie(t):
    T = [cuando(64, w) - .1 for w in ("Había postales", "obras", "y hasta")]; im = giro(t, "red", "wine", 6)
    if t < T[0]: [en_mesa(im, gira(_per7(k), a), t, ini(64) + k * .3, x, y, 0, -200) for k, (x, y, a) in enumerate(((6, 26, 6), (226, 30, -7), (112, 14, 0)))]; [texto(im, 40 + k * 76, 168 - (t * 40 + k * 23) % 60, "JA", 16 if k % 2 else 8, "gold", centro=True) for k in range(5)]; return im
    if t < T[1]: r = random.Random(3); [pega(im, gira(postal7(k), (k * 37 + t * 40) % 60 - 30), r.randint(-20, 340), (r.randint(0, 260) + t * 110) % 280 - 70) for k in range(16)]; return im
    if t < T[2]:
        im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); im.paste(tinte(_calle7("dia"), "mag", .25).crop((0, 0, W, 170)), (0, 0)); d = lapiz(im); d.rectangle((0, 166, W, H), fill=C["brown"], outline=C["ink"]); [d.ellipse((x, 174, x + 14, 186), fill=C["gold"], outline=C["ink"]) for x in range(20, W, 40)]; pisa(im, amplia(capito("senala"), 1), 150, 168); [pisa(im, soldadito("pie", 0, True, "presenta", True), 210 + k * 30, 168) for k in range(3)]; telon(im, 1 - sale(t - T[1], .5), t); [pega(im, silueta(cliente(k, "viva" if k % 2 else "pie").crop((0, 0, 56, 40)), "ink"), k * 48 - 8, 182 - 5 * abs(math.sin(t * 8 + k))) for k in range(9)]; return im
    im = escritorio().copy(); en_mesa(im, diccionario(), t, T[2], 66, 20, 0, 190); d = lapiz(im); k = sale(t - T[2] - .5, .5); d.line((82, 64, 82 + 98 * k, 64), fill=C["red"], width=3) if k > 0 else None; return im


@lru_cache(None)
def diccionario():
    c = capa(252, 152); d = lapiz(c); d.rectangle((0, 6, 250, 150), fill=C["pine"], outline=C["ink"]); [d.rectangle(q, fill=C["white"], outline=C["ink"]) for q in ((6, 1, 125, 143), (125, 1, 244, 143))]; d.line((125, 1, 125, 143), fill=C["grey"], width=2); texto(c, 65, 12, "DICCIONARIO", 8, "wine", None, True); texto(c, 16, 32, "KÖPENICKEN", 8, "ink", None); texto(c, 16, 50, "VERBO.", 8, "slate", None); [texto(c, 16, 66 + k * 14, l, 8, "ink", None) for k, l in enumerate(("ENGAÑAR A", "ALGUIEN CON", "UN DISFRAZ."))]; r = random.Random(1); [d.line((136, y, 136 + r.randint(60, 98), y), fill=C["grey"]) for y in range(16, 136, 8)]; [d.line((16, y, 16 + r.randint(60, 98), y), fill=C["grey"]) for y in range(116, 136, 8)]; return contorno(c)


son(ini(64), "prensa", .7); [son(ini(64) + k * .3, "papel") for k in range(3)]; son(ini(64) + 1.0, "viva", .4); [son(cuando(64, "Había postales") + k * .2, "papel", .6) for k in range(5)]; son(cuando(64, "obras"), "telon", .9); son(cuando(64, "y hasta"), "papel", 1.1); son(cuando(64, "y hasta") + .5, "tacha", .8)


def s_genial(t):
    b = cuando(65, "que el káiser") - .1; c = cuando(65, "«un") - .1; im = escritorio().copy(); r = capa(172, 176); d = lapiz(r); d.rectangle((1, 1, 170, 174), fill=C["cream"], outline=C["ink"]); d.rectangle((6, 6, 165, 28), fill=C["navy"]); texto(r, 86, 10, "LONDRES", 16, "cream", None, True); q = capa(130, 116); q.paste(rayos_bg(130, 116, 65, 60, "peach", "sand", 12), (0, 0)); pega(q, kaiser(boca(65, t) if t > c else 0, parpadeo(t), 0, "pillo" if t > c else "normal"), 5, 0); r.alpha_composite(q, (21, 34)); d = lapiz(r); d.rectangle((21, 34, 150, 150), outline=C["ink"]); [d.line((14, y, 158, y), fill=C["grey"]) for y in (157, 162, 167)]; en_mesa(im, contorno(r), t, ini(65), 22, 12, -220, 0, 2)
    if t > c: dice(im, 206, 34, ["«UN TIPO", "GENIAL»"], 12, t=16, col="wine")
    entra(im, placa("SEGÚN LA REVISTA", "ink", "gold"), t, b, 222, 158, 170); return im


son(ini(65), "papel", 1.2); son(cuando(65, "que el káiser"), "pop", .7); son(cuando(65, "«un"), "brillo", .9)


def s_recompensa7(t):
    b, c = cuando(66, "Y un antiguo") - .1, cuando(66, "al que todo") - .1
    if t < b: im = calle7(t, "gris", False); s = capa(130, 168); d = lapiz(s); d.rectangle((1, 1, 128, 166), fill=C["cream"], outline=C["ink"]); d.rectangle((6, 6, 123, 26), fill=C["red"]); texto(s, 65, 13, "SE BUSCA", 8, "white", None, True); q = capa(100, 90); d2 = lapiz(q); d2.rectangle((0, 0, 100, 90), fill=C["sand"]); pega(q, silueta(capitan(), "ink"), -10, 4); s.alpha_composite(q, (15, 32)); texto(s, 65, 74, "?", 16, "cream", None, True); texto(s, 65, 128, "RECOMPENSA", 8, "wine", None, True); [d.line((14, y, 114, y), fill=C["tan"]) for y in (142, 148, 154)]; en_mesa(im, contorno(s), t, ini(66), 127, 10, 0, -200); return im
    im = pared("brown", "tan").copy(); cara(im, "callen", 130, 66, t, None, "normal" if t < c else "susto", 0 if t < c else 0); mesa6(im, 168); p = _per7b(); q = t - c - .2; pega(im, p, 8, 72 - (3 if t > c else 0)); d = lapiz(im); y = 104 if q < 0 else min(164, 104 + 400 * q * q); d.line((250, y, 276, y + 20), fill=C["ink"], width=5); d.line((250, y, 276, y + 20), fill=C["ice"], width=3); d.ellipse((242, y - 8, 256, y + 4), fill=C["ice"], outline=C["ink"]); d.pieslice((224, 146, 276, 186), 0, 180, fill=C["white"], outline=C["ink"]); d.ellipse((224, 160, 276, 172), fill=C["orange"], outline=C["ink"]); entra(im, placa("EXCOMPAÑERO DE CÁRCEL", "ink", "gold"), t, b, 180, 24, 210); dice(im, 214, 52, ["A MÍ ESTO", "ME SUENA..."], 8) if t > c + .3 else None; return im


son(ini(66), "papel"); son(cuando(66, "Y un antiguo"), "zas", .7); son(cuando(66, "al que todo") + .5, "llaves", 1.0); son(cuando(66, "al que todo") + .3, "pop")


def s_idea(t):
    b = cuando(67, "que, con") - .1; im = celda().copy(); cara(im, CAL, 246, 80, t, None, "normal", -1); cara(im, VOI, 18, 78, t, None, "pillo", 1)
    if t > b:
        g = bocadillo(164, 96, 24, True, True, "ice"); k = 1 - sale(t - b, .25); pega(im, g, 108, 2 + 60 * k); n = min(4, int((t - b) * 3)); [pisa(im, soldadito("anda", int(t * 6) % 4), 232 - j * 27, 94) for j in range(n)] if t > b + .2 else None; pisa(im, capito("anda", int(t * 6 + 1) % 4), 256, 94) if t > cuando(67, "algo grande") - .2 else None
    entra(im, placa("AÑOS ANTES", "ink", "cream"), t, ini(67), 8, 8, -110); return im


GENTE["callenp"] = dict(pelo="ink", pelo2="slate", traje="obrero", saco=("slate", "coal", "grey"), sombrero=None, patillas=1)
CAL = lambda *a: retrato("callenp", *a)
son(ini(67), "cerrojo", .8); son(cuando(67, "que, con"), "pop"); son(cuando(67, "algo grande"), "brillo", .8)


@lru_cache(None)
def comedor7(abierta=False):
    im = pared("tan", "sand").copy(); d = lapiz(im); d.rectangle((250, 14, 350, 180), fill=C["choco"], outline=C["ink"]); d.rectangle((258, 22, 342, 180), fill=C["ink" if abierta else "brown"], outline=C["ink"]); [d.rectangle(q, outline=C["choco"], width=2) for q in ((266, 32, 334, 88), (266, 98, 334, 168))] if not abierta else None; d.rectangle((28, 24, 90, 84), fill=C["cream"], outline=C["ink"]); im.paste(cielo_dia().crop((0, 20, 54, 72)), (32, 28)); d = lapiz(im); d.line((59, 26, 59, 82), fill=C["cream"], width=3); return im


def desayuno(im, t, bebe=0.0):
    mesa6(im, 170, -1, 246); d = lapiz(im); d.ellipse((24, 160, 66, 172), fill=C["white"], outline=C["ink"]); d.pieslice((30, 148, 60, 172), 180, 360, fill=C["sand"], outline=C["ink"]); pega(im, taza7(), 158 - 38 * bebe, 144 - 17 * bebe); vapor(im, 168 - 38 * bebe, 142 - 17 * bebe, t, .8)


def s_desayuno(t):
    b = cuando(68, "cuatro") - .1; c = cuando(68, "Preguntó") - .1; ab = t > b; im = comedor7(ab).copy()
    if ab: m = capa(W, H); [cara(m, f"com{k}", (246, 236, 262, 250)[k], (104, 78, 50, 16)[k] + 0, t, None, "firme", -1) for k in (3, 2, 1, 0)]; a = np.array(m); a[:, :258] = 0; a[:, 343:] = 0; a[:22] = 0; a[180:] = 0; im.alpha_composite(Image.fromarray(a))
    cara(im, VOI, 70, 56, t, None, "normal" if t > c or t < b else "susto", 1 if t > b else 0); desayuno(im, t); en_mesa(im, calendario("OCTUBRE", "26", 74), t, ini(68), 150, 12, 0, -70) if t < c else None; dice(im, 112, 20, ["¿ME TERMINO", "EL CAFÉ?"], 24) if t > c + .3 else None; return tiembla(im, t, b, 4)


son(ini(68), "papel", .7); son(cuando(68, "cuatro") - .05, "golpe", 1.3); pasos(cuando(68, "cuatro") + .1, cuando(68, "cuatro") + .9, .2, .8); son(cuando(68, "Preguntó") + .3, "pop")


def s_seloacabo(t):
    im = comedor7(True).copy(); m = capa(W, H); [cara(m, f"com{k}", (246, 236, 262, 250)[k], (104, 78, 50, 16)[k], t, None, "normal", -1, ojos=False) for k in (3, 2, 1, 0)]; a = np.array(m); a[:, :258] = 0; a[:, 343:] = 0; a[:22] = 0; a[180:] = 0; im.alpha_composite(Image.fromarray(a)); q = sale(t - ini(69), .35); cara(im, VOI, 70, 56 - 2 * q, t, None, "normal", 0, ojos=True if q > .5 else None); desayuno(im, t, q); return im


son(ini(69) + .3, "burbujas", .7)


def bandeja_p(im, x, y, t):
    d = lapiz(im); d.polygon([(x, y), (x + 150, y), (x + 162, y + 26), (x - 12, y + 26)], fill=C["tan"], outline=C["ink"]); [pega(im, reduce(postal7(k), 38, 27), x + 2 + (k % 4) * 37 - (k // 4) * 4, y - 12 + (k // 4) * 14) for k in range(8)]; d.rectangle((x - 12, y + 26, x + 162, y + 34), fill=C["brown"], outline=C["ink"])


def s_caseros(t):
    b = cuando(70, "sus caseros") - .1
    if t < b: im = escritorio().copy(); en_mesa(im, gotico(("EL CAPITÁN Y", "SUS CASEROS"), 220, 160, "LOS ÁNGELES, 1906"), t, ini(70), 82, 14, 0, -190, 2); return im
    im = calle7(t, "gris", False); cara(im, "casero", 60, 66, t, None, "pillo", 1); cara(im, "casera", 200, 68, t, None, "normal", -1); bandeja_p(im, 116, 152, t); dice(im, 150, 20, ["¡POSTALES!", "¡EL CAPITÁN!"], 20) if int((t - b) * .8) % 2 == 0 else None; return im


def s_encasa7(t):
    im = comedor7(False).copy(); cara(im, "casero", -8, 74, t, None, "pillo", 0); cara(im, "casera", 80, 76, t, None, "normal", 0); cara(im, VOI, 236, 76, t, None, "susto", -1 if int(t * 2) % 2 else 1); k = sale(t - ini(71) - .5, .3); pega(im, amplia(postal7(0), 2), 220, 230 - 142 * k); d = lapiz(im); d.ellipse((214, 246 - 142 * k + 60, 232, 264 - 142 * k + 60), fill=C["skin"], outline=C["ink"]); bandeja_p(im, 24, 166, t); return im


son(ini(70), "papel", 1.1); son(cuando(70, "sus caseros"), "zas", .6); son(cuando(70, "sus caseros") + .2, "pop", .7); son(ini(71) + .5, "zas", .8)


@lru_cache(None)
def comisaria():
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); [d.line((x, 0, x, 110), fill=C["ink"]) for x in range(6, W, 20)]; d.rectangle((0, 110, W, H), fill=C["choco"]); d.line((0, 110, W, 110), fill=C["ink"], width=2); d.rectangle((140, 12, 244, 34), fill=C["navy"], outline=C["gold"], width=2); texto(im, 192, 20, "COMISARÍA", 8, "gold", None, True); [pega(im, amplia(archivador(0, "", 2), 1).crop((0, 0, 110, 96)), x, 30) for x in (-20, 296)]; return im


def s_risas(t):
    b = cuando(72, "¿Cómo") - .1; im = comisaria().copy(); [cara(im, f"com{k}", (-22, 48, 218, 286)[k], (70, 48, 48, 70)[k] + 6 * abs(math.sin(t * 9 + k)), t, None, "pillo", 0, ojos=int(t * 3 + k) % 4 != 0) for k in (1, 2, 0, 3)]; cara(im, VOI, 132, 84, t, None, "normal", 0); mesa6(im, 182); [texto(im, 40 + k * 76, 62 - (t * 26 + k * 13) % 30, "JA JA" if k % 2 else "JA", 8, "gold", centro=True) for k in range(5)] if t < b else dice(im, 40, 30, ["¿Y ESTO COLÓ?"], 40); return im


son(ini(72) + .1, "viva", .5); son(cuando(72, "¿Cómo"), "pop")


def s_nometan(t):
    im = comisaria().copy(); [cara(im, f"com{k}", (4, 262)[j], 72, t, None, "normal", 1 - 2 * j) for j, k in enumerate((0, 1))]; cara(im, VOI, 132, 76, t, None, "firme", 0); mesa6(im, 182); dice(im, 176, 38, ["CON EL ALCALDE,", "NI MEDIA BROMA."], 20) if t > cuando(73, "que no") - .1 else None; return im


son(cuando(73, "que no"), "pop", 1.0)


def s_lomismo(t):
    b = cuando(74, "le habría") - .1; im = despacho7(True).copy(); cara(im, "com1", 60, 60 if t < b else 50, t, None, "pillo" if t < b else "susto", 1); _mesa_alcalde(im); entra(im, placa("EL COMISARIO", "ink", "gold"), t, ini(74) + .8, 60, 20, -160) if t < b + .45 else None
    if t > b: cara(im, SOL(1, 1), 300, 88, t, None, "firme", -1); cara(im, CAP, 222 + 160 * (1 - sale(t - b, .25)), 78, t, None, "firme", -1); sella(im, "DETENIDO", t, b + .5, 134, 44, "red", 7, 16)
    return tiembla(im, t, b + .62, 3)


son(cuando(74, "comisario"), "pop", .7); son(cuando(74, "le habría"), "golpe", .9); son(cuando(74, "le habría") + .43, "sello", 1.2)


@lru_cache(None)
def almendra(): c = capa(20, 14); d = lapiz(c); d.polygon([(1, 7), (5, 2), (12, 1), (18, 6), (12, 11), (5, 11)], fill=C["tan"]); d.line((5, 6, 13, 5), fill=C["brown"]); d.line((6, 9, 12, 8), fill=C["sand"]); return contorno(c)


def s_almendras(t):
    b, c = cuando(75, "A la comisaría") - .1, cuando(75, "Se las dieron") - .1; im = escritorio().copy(); [pega(im, gira(expediente(3, 70), a), x, y) for x, y, a in ((4, 40, 12), (300, 100, -14), (290, 20, 5))]; q = capa(190, 118); d = lapiz(q); d.rectangle((2, 14, 187, 114), fill=C["tan"], outline=C["ink"]); d.rectangle((2, 14, 187, 24), fill=C["sand"], outline=C["ink"]); [d.line(l, fill=C["cream"], width=3) for l in ((60, 14, 60, 114), (2, 88, 187, 88))]; d.rectangle((66, 32, 182, 78), fill=C["white"], outline=C["ink"])
    [texto(q, 124, 40 + k * 13, l, 8, "ink", None, True) for k, l in enumerate(("AL CAPITÁN", "DE KÖPENICK"))]; texto(q, 124, 66, "COMISARÍA", 8, "wine", None, True) if t > b else None; en_mesa(im, q, t, ini(75), 97, 40, 0, -170)
    if t > c - .2: k = t - c + .2; [pega(im, gira(almendra(), j * 50 + 200 * k * (k < .7)), 180 + (j - 5) * 26 * min(1, k * 1.6), 60 - 120 * math.sin(min(1, k * 1.5) * math.pi) * (.5 + (j * 7 % 5) / 8) + 86 * min(1, k * 1.5) + (j * 13) % 26) for j in range(11)]
    else: entra(im, placa("ALMENDRAS", "ink", "gold"), t, cuando(75, "almendras"), 14, 14, -120)
    return im


son(ini(75) + .1, "golpe", .8); son(cuando(75, "almendras"), "pop", .8); son(cuando(75, "A la comisaría"), "sello", .8); [son(cuando(75, "Se las dieron") + k * .08, "tecla", .6) for k in range(8)]


def s_formulario(t):
    b = cuando(76, "si había") - .1; im = comisaria().copy(); cara(im, VOI, 250, 76, t, None, "normal", -1); cara(im, "com1", 10, 70, t, None, "normal", 1 if t > b else 0); mesa6(im, 176); s = papel7("DECLARACIÓN", ("", "", "¿SERVICIO", "MILITAR?"), 128, 108); pega(im, s, 128, 62); pega(im, gira(pluma_(), 6 * math.sin(t * 13)), 206 + 6 * math.sin(t * 5), 98) if t < b else None; return im


son(ini(76) + .2, "pluma", .8); son(ini(76) + .8, "pluma", .8); son(cuando(76, "si había"), "pop", .8)


def s_quince(t):
    """Tres respuestas, cada una más cerca y con menos luz; al final caen los barrotes."""
    k = (t > ini(78) - .1) + (t > ini(79) - .1); n = 77 + k; im = tinte(comisaria(), "ink", (.45, .7, 1.0)[k]) if k < 2 else Image.new("RGBA", (W, H), C["ink"]); s = voigt("voigt", q5(boca(n, t)), parpadeo(t), 0, "normal" if k < 2 else "pena")
    if k == 0: pega(im, s, 132, 76)
    else: pega(im, amplia(s, 2), 72, (30, 34)[k - 1])
    if k == 2: im = luz(im, 192, 130, 96, "ink", 120); rejas(im, sale(t - ini(79) - .55, .35), 44) if t > ini(79) + .5 else None
    return im


son(ini(79) + .85, "cerrojo", 1.5); son(ini(79) + .88, "golpe", .8)
P += [(64, 0, s_rie), (65, 0, s_genial), (66, 0, s_recompensa7), (67, 0, s_idea), (68, 0, s_desayuno), (69, 0, s_seloacabo), (70, 0, s_caseros), (71, 0, s_encasa7), (72, 0, s_risas), (73, 0, s_nometan), (74, 0, s_lomismo), (75, 0, s_almendras), (76, 0, s_formulario), (77, 0, s_quince)]


# ============ 10. LO QUE NO TIENE GRACIA ============
def gris7(im, k=.8):
    """Apaga los colores hacia el gris azulado, sin trama."""
    a = np.array(im).astype(float); l = a[..., :3] @ [.3, .59, .11]; g = np.stack([l * .92, l * .94, l * 1.08], -1); a[..., :3] = a[..., :3] * (1 - k) + g * k; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def s_catorce(t):
    b = cuando(80, "Robó") - .1; im = celda().copy(); k = sale(t - b, .6)
    if t < b: pisa(im, figura("voigt", "sentado"), 76, 176)
    else: pisa(im, amplia(crio("slate", "brown", 0), 1), 76, 172)
    im = gris7(im, .55); im = luz(im, 110, 130, 60, "ink", 150)
    if t > b: texto(im, 270, 72, "14 AÑOS", 16, "cream", centro=True)
    return im


son(ini(80), "cerrojo", .7)


def s_mediavida(t):
    b = cuando(81, "Salió") - .1
    if t < b:
        im = celda().copy(); d = lapiz(im); n = int(30 * cl((t - ini(81)) / (b - ini(81) - .5)))
        for j in range(n): g, r = divmod(j, 5); x, y = 142 + (g % 3) * 50 + r * 8, 34 + (g // 3) * 42; d.line((x, y, x, y + 26), fill=C["ice"], width=2) if r < 4 else d.line((x - 36, y + 20, x - 4, y + 4), fill=C["ice"], width=2)
        pisa(im, amplia(crio("slate", "brown", 0), 1), 76, 172) if n < 10 else pisa(im, figura("oficialp", "sentado"), 76, 176) if n < 20 else pisa(im, figura("voigt", "sentado"), 76, 176); im = gris7(im, .55); return luz(im, 170, 110, 120, "ink", 150)
    im = degradado([(0, "slate"), (120, "ice"), (170, "white")]).copy(); d = lapiz(im); d.rectangle((0, 170, W, H), fill=C["ice"]); d.rectangle((0, 20, 150, 176), fill=C["slate"], outline=C["ink"]); [d.line((0, y, 150, y), fill=C["coal"]) for y in range(30, 176, 14)]; d.rectangle((62, 86, 118, 176), fill=C["ink"]); q = t - b; [d.ellipse((x0 - 1, y0 - 1, x0 + 1, y0 + 1), fill=C["white"]) for x0, y0 in (((j * 71 + 10 * math.sin(t + j)) % W, (j * 43 + t * 26) % 180) for j in range(46))]; pisa(im, figura("voigtg", "anda", int(t * 4) % 4), 110 + 30 * q, 190); pega(im, maleta(), 112 + 30 * q, 160); im = gris7(im, .4); texto(im, 268, 40, "FEBRERO DE 1906", 8, "white", centro=True); return im


FIGURAS["oficialp"] = ("slate", "grey", "brown", "brown", None, None)
[son(ini(81) + (cuando(81, "Salió") - .6 - ini(81)) * k / 30, "tacha", .28) for k in range(0, 30, 2)]; son(cuando(81, "Salió"), "cerrojo", .9)


def s_wismar(t):
    b, c = cuando(82, "Le contó") - .1, cuando(82, "y el hombre") - .1; im = calido(taller7()).copy(); pega(im, banqueta(), 138, 132) if t < b else None; cara(im, "maestro", 246, 76, t, None, "normal" if t < c else "pillo", -1); cara(im, VOI, 18, 78, t, None, "normal" if t < b else "pena" if t < c else "normal", 1); entra(im, placa("WISMAR", "ink", "gold"), t, cuando(82, "Wismar") - .1, 158, 50, 0, -60) if t < b else None
    if b < t < c: g = bocadillo(130, 54, 24, True); d = lapiz(g); [d.line((12, 14 + k * 11, 118 - k * 14, 14 + k * 11), fill=C["slate"], width=2) for k in range(4)]; pega(im, g, 96, 34)
    if t > c: pega(im, apreton(), 140, 126 + 40 * (1 - sale(t - c, .4)))
    return im


@lru_cache(None)
def apreton():
    c = capa(106, 44); d = lapiz(c); d.polygon([(1, 14), (40, 12), (40, 32), (1, 36)], fill=C["slate"]); d.polygon([(105, 14), (66, 12), (66, 32), (105, 36)], fill=C["tan"]); d.rounded_rectangle((36, 11, 62, 31), 6, fill=C["skin"]); d.rounded_rectangle((46, 13, 72, 33), 6, fill=C["skin2"]); [d.line((48, y, 58, y), fill=C["skin3"]) for y in (18, 23, 28)]; d.polygon([(44, 12), (52, 5), (60, 9), (54, 16)], fill=C["skin"]); return contorno(c)


son(cuando(82, "y el hombre") + .1, "golpe", .35)


def s_leia(t):
    b, c = cuando(83, "y a los enfermos") - .1, cuando(83, "Tenía") - .1
    if t < c:
        im = calido(taller7()).copy(); pega(im, amplia(silla4("brown"), 2), 30, 92); pega(im, amplia(figura("voigt", "sentado"), 2), 22, 62); pega(im, libro_ab(), 96, 126); [pega(im, amplia(crio(q, p, 0, True), 2).crop((0, 0, 68, 90)), x, 104 + 2 * math.sin(t * 1.5 + x)) for q, p, x in (("mag", "choco", 176), ("sky", "tan", 236), ("green", "orange", 296))]; return im
    im = iglesia7().copy(); pisa(im, figura("voigt", "sentado"), 196, 186); return im


@lru_cache(None)
def libro_ab(): c = capa(52, 34); d = lapiz(c); d.polygon([(2, 8), (25, 13), (25, 31), (2, 26)], fill=C["white"]); d.polygon([(48, 8), (25, 13), (25, 31), (48, 26)], fill=C["cream"]); [d.line((6, 13 + k * 4, 21, 16 + k * 4), fill=C["grey"]) for k in range(4)]; [d.line((29, 16 + k * 4, 44, 13 + k * 4), fill=C["grey"]) for k in range(4)]; return contorno(c)


@lru_cache(None)
def iglesia7():
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["coal"]) for y in range(12, 150, 16)]
    for x in (40, 160, 280): d.polygon([(x, 120), (x, 44), (x + 32, 14), (x + 64, 44), (x + 64, 120)], fill=C["ink"]); [d.polygon([(x + 5 + j * 18, 114), (x + 5 + j * 18, 48 - (j == 1) * 14), (x + 20 + j * 18, 48 - (j == 1) * 14), (x + 20 + j * 18, 114)], fill=C[("gold", "peach", "sky")[(j + x // 40) % 3]]) for j in range(3)]; [d.line((x + 3, y, x + 61, y), fill=C["ink"]) for y in range(56, 116, 14)]
    d.rectangle((0, 150, W, H), fill=C["choco"]); [d.polygon([(x, 150), (x + 64, 150), (x + 110, H), (x + 34, H)], fill=C["brown"]) for x in (30, 150, 270)]; [d.rectangle((x, 156, x + 120, 162), fill=C["tan"], outline=C["ink"]) for x in (6, 134, 262)]; [d.rectangle((x, 162, x + 6, 186), fill=C["tan"], outline=C["ink"]) for x in (12, 114, 140, 242, 268, 370)]; return im


son(cuando(83, "Tenía"), "campana", .45)


def s_expulsa(t):
    b, c = cuando(84, "Con esos") - .1, cuando(84, "Tenía que") - .1; im = calido(taller7(), 190, 90, 90).copy()
    if t < b: cara(im, POL(1), 226, 84, t, None, "firme", -1); cara(im, VOI, 30, 78, t, None, "susto" if t > ini(84) + 1.2 else "normal", 1); return lluvia_v(im, t)
    im = luz(escritorio(), 192, 100, 100, "ink", 160).copy(); pega(im, papel7("POLICÍA DE WISMAR", ("", "EXPULSADO", "", "PLAZO: ESTA NOCHE" if t > c else ""), 200, 140), 92, 18); return im


def lluvia_v(im, t):
    """Lluvia solo en la ventana del taller."""
    v = capa(70, 66); lluvia(v, t, 26); im.alpha_composite(v, (33, 33)); d = lapiz(im); d.line((68, 30, 68, 102), fill=C["tan"], width=4); d.line((30, 66, 106, 66), fill=C["tan"], width=4); return im


son(ini(84), "golpe", .7); son(cuando(84, "Con esos"), "papel", 1.0); son(cuando(84, "Tenía que"), "golpe", .5)


def s_lloraron(t):
    im = calido(taller7(), 190, 90, 90).copy(); im = lluvia_v(im, t); [cara(im, q, x, 82, t, None, "pena", 0, ojos=True) for q, x in (("maestro", 104), ("maestra", 196))]; [pega(im, amplia(crio(q, p, 0, True), 2).crop((0, 0, 68, 76)), x, 142) for q, p, x in (("mag", "choco", 262), ("sky", "tan", 318))]; pisa(im, figura("voigtg", "anda", int(t * 3) % 4, True), 60 - 18 * (t - ini(85)), 200); return gris7(im, .25)


son(ini(85), "lluvia", .35); son(ini(85) + .8, "cerrojo", .4)


@lru_cache(None)
def mapa7(apagadas=0):
    """Mapa oscuro con ciudades encendidas que se van apagando."""
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); d.polygon([(20, 60), (70, 34), (110, 44), (150, 22), (190, 36), (240, 24), (300, 40), (364, 30), (370, 120), (330, 150), (350, 190), (250, 206), (190, 196), (120, 208), (60, 180), (76, 140), (30, 110)], fill=C["coal"], outline=C["slate"]); L = [(160, 50, "WISMAR"), (250, 96, "BERLÍN"), (96, 76, None), (120, 128, None), (184, 150, None), (300, 62, None), (320, 124, None), (236, 176, None), (86, 160, None), (206, 72, None), (286, 160, None), (152, 98, None)]
    for k, (x, y, s) in enumerate(L):
        on = k >= apagadas; d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C["gold" if on else "slate"], outline=C["ink"]); [d.point((x + a, y + b), fill=C["gold"]) for a, b in ((-7, 0), (7, 0), (0, -7), (0, 7))] if on else None; texto(im, x, y + 8, s, 8, "cream" if on else "slate", None, True) if s else None
    return im


def s_carbon7(t):
    b = cuando(86, "hasta que") - .1; c = cuando(86, "Y también") - .1
    if t < c:
        im = carbonera().copy(); q = t - ini(86); x = 210 - 24 * min(q, b - ini(86) + .8); v = 3.2 if t < b else 1.6; quieto = t > b + .8; p = 0 if quieto else int(t * v) % 4
        if quieto: pisa(im, figura("voigtg", "sentado", 0, True), x, 194); pega(im, saco7(), x + 20, 154); d = lapiz(im)
        else: pisa(im, figura("voigtg", "anda", p, True), x, 194); pega(im, saco7(), x - 2, 128 - p % 2)
        return gris7(lluvia_(im, t, 40), .4)
    return mapa7(2 if t > c + .7 else 1).copy()


son(ini(86), "lluvia", .4); pasos(ini(86) + .1, cuando(86, "hasta que") + .6, .6, .7); son(cuando(86, "hasta que") + .7, "golpe", .5); son(cuando(86, "Y también") + .62, "apaga", .8)


def s_investigo(t):
    b = ini(88) - .1; im = luz(escritorio(), 192, 100, 110, "ink", 160).copy(); s = papel7("EXPULSIÓN DE W. VOIGT", ("", "", "", ""), 220, 146); pega(im, s, 82, 16)
    if t < b: pega(im, amplia(lupa(16), 2), 130 + 90 * cl((t - ini(87)) / 3.4), 60 + 20 * math.sin(t * 1.4))
    else: sella(im, "¿LEGAL?", t, cuando(88, "no había") - .1, 192, 104, "red", 7, 24)
    return im


son(ini(87), "papel", .9); son(cuando(88, "no había") + .03, "sello", .9)
P += [(80, 0, s_catorce), (81, 0, s_mediavida), (82, 0, s_wismar), (83, 0, s_leia), (84, 0, s_expulsa), (85, 0, s_lloraron), (86, 0, s_carbon7), (87, 0, s_investigo)]

# ============ 11. EL PASAPORTE ============
@lru_cache(None)
def pasaporte_s(w=46, h=58):
    """El pasaporte en pequeño, sin letra."""
    c = capa(w + 2, h + 2); d = lapiz(c); m, y = w // 2 + 1, h * 2 // 5; d.rounded_rectangle((1, 1, w, h), 3, fill=C["navy"]); d.rounded_rectangle((4, 4, w - 3, h - 3), 2, outline=C["gold"]); q = w // 5; d.polygon([(m - q, y + 5), (m - q - 2, y - 6), (m - q // 2, y - 2), (m, y - 9), (m + q // 2, y - 2), (m + q + 2, y - 6), (m + q, y + 5)], fill=C["gold"]); [d.line((m - q - 1, yy, m + q + 1, yy), fill=C["gold"]) for yy in (h * 2 // 3, h * 2 // 3 + 4)]; return contorno(c)


def juicio7(t, n=None, gesto="normal", mira=1, jg="firme"):
    im = sala7().copy(); [cara(im, j, x, 50, t, None, jg, -1) for j, x in (("jf1", 200), ("jf0", 288))]; estrado(im, 308, 176, 150); cara(im, VOJ, 24, 72, t, n, gesto, mira); return im


def s_sinpapeles(t):
    b = cuando(89, "Sin papeles") - .1
    if t < b: im = juicio7(t, None, "pena"); pega(im, mano_pecho(), 74, 142 + 40 * (1 - sale(t - ini(89) - 1.0, .3))); mesa6(im, 180, -1, 174); return im
    im = calle7(t, "gris", False); q = t - b; pisa(im, figura("voigtg", "pie", 0, int(q * 1.6) % 2 == 1), 192, 198); pega(im, maleta(), 206, 168); [entra(im, placa("¡FUERA!", "white", "red"), t, b + .2 + k * .4, x, y, dx, 0, .15) for k, (x, y, dx) in enumerate(((40, 96, -110), (278, 80, 110), (64, 132, -130), (262, 126, 130)))]; return im


son(ini(89), "maza", .8); [son(cuando(89, "Sin papeles") + .1 + k * .4, "golpe", .6) for k in range(4)]


def s_extranjero(t):
    b, c = cuando(90, "Fui a") - .1, cuando(90, "¿Y el") - .1
    if t < b: im = degradado([(0, "sky"), (90, "ice"), (130, "cream")]).copy(); d = lapiz(im); d.rectangle((0, 130, W, H), fill=C["blue"]); [d.line(((x + t * 20) % 420 - 20, y, (x + t * 20) % 420, y), fill=C["sky"], width=2) for x, y in ((20, 142), (120, 156), (230, 148), (330, 164), (60, 172), (280, 176))]; v = barco(180); pega(im, v, 210 + 14 * (t - ini(90)), 132 - v.height + 14 + 2 * math.sin(t * 2)); en_mesa(im, pasaporte7(), t, ini(90) + .05, 60, 34, 0, 190, 5); return im
    if t < c: im = juicio7(t, None, "firme"); g = bocadillo(74, 66, 14, True, True); pega(g, pasaporte_s(), 18, 8); pega(im, g, 112, 6 + 40 * (1 - sale(t - b, .25))); mesa6(im, 180, -1, 174); return im
    im = giro(t, "wine", "ink", 3); cara(im, "jf1", 132, 60, t, None, "firme", -1); estrado(im, 192, 200, 158); dice(im, 214, 26, ["¿Y EL DINERO?"], 14) if t > c + .1 else None; return im


son(ini(90), "ola", .5); son(ini(90) + .1, "pop"); son(cuando(90, "¿Y el"), "maza", 1.0)


@lru_cache(None)
def tinte_manga():
    a = np.array(palma6()); a[(a[..., :3] == np.array(C["mag"][:3])).all(-1)] = C["grey"]; return amplia(Image.fromarray(a), 2)


def s_enlamano(t):
    b = cuando(91, "en la mano") - .15; im = tesoreria().copy(); cara(im, CAP, 6, 76, t, None, "normal" if t < b + .2 else "susto" if t < b + .7 else "pillo", 1 if t < b + .7 else 0); cara(im, TEM, 262, 76, t, None, "normal", -1); q = t - b; m = tinte_manga(); pega(im, m, 104, 108 + 5 * (0 < q < .15)); y = -60 if q < 0 else min(90, -60 + 900 * q * q); pega(im, saca("M", k=1), 206, y + 4 + 5 * (0 < q < .15)) if q > 0 else None; return im


son(cuando(91, "en la mano") + .26, "moneda", 1.3)


def butacas(im, t, y=176, col="ink"):
    [pega(im, silueta(cliente(k, "pie").crop((0, 0, 56, 40)), col), k * 48 - 8, y + 2 * math.sin(t * 2 + k)) for k in range(9)]


@lru_cache(None)
def _heroe(k):
    """Voigt de rodillas ante un pasaporte bajado del cielo; en el cine (1), más guapo y con más luz."""
    im = Image.new("RGBA", (260, 130), C["ink"]); im.paste(rayos_bg(260, 130, 176, 20, ("dusk", "gold")[k], ("ink", "peach")[k], 16), (0, 0)); d = lapiz(im); d.rectangle((0, 112, 260, 130), fill=C[("choco", "brown")[k]]); p = pasaporte_s(); pega(im, p, 153, 12); s = amplia(figura(("voigt", "oficialp")[k], "senala"), 1); pega(im, s, 84, 42); return im


def s_teatrocine(t):
    b, c = cuando(92, "La del teatro") - .1, cuando(92, "La del cine") - .1
    if t < c: im = Image.new("RGBA", (W, H), C["ink"]); im.paste(_heroe(0).resize((312, 156), Image.NEAREST), (36, 14)); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["brown"], outline=C["ink"]); [d.ellipse((x, 174, x + 14, 186), fill=C["gold"], outline=C["ink"]) for x in range(20, W, 40)]; telon(im, 1 - sale(t - ini(92) - .3, .9), t); butacas(im, t, 180); return im
    im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); d.rectangle((52, 8, 332, 158), fill=C["white"]); v = gris7(_heroe(1), .85); im.paste(v, (62, 18)); d = lapiz(im); [d.rectangle((x, 11, x + 7, 15), fill=C["ink"]) or d.rectangle((x, 151, x + 7, 155), fill=C["ink"]) for x in range(58, 326, 14)]; r = random.Random(int(t * 12)); [d.line((x, 18, x, 147), fill=C["ice"]) for x in [r.randint(62, 320) for _ in range(2)]]; [destello(im, x, y, t + x) for x, y in ((150, 60), (222, 44), (262, 40))]; butacas(im, t, 166, "coal"); return im


son(ini(92) + .3, "telon", .9); [son(cuando(92, "La del cine") + k * .09, "tic", .6) for k in range(9)]


def s_otraoficina(t):
    b, c = cuando(93, "En aquel") - .1, cuando(93, "Se hacían") - .1
    if t < b: im = juicio7(t, None, "normal", 1, "firme"); mesa6(im, 180, -1, 174); sella(im, "NO CUELA", t, cuando(93, "no se la") + .1, 92, 46, "red", 8, 16); return im
    im = pasillo7().copy(); pega(im, puerta7("PASAPORTES", None), 158, 14)
    if t > c: k = min(1, (t - c) / .25); p = placa("EN OTRA OFICINA", "red", "cream", "red"); pega(im, gira(p, 8 * math.sin((t - c) * 9) * math.exp(-(t - c) * 2.5)), 258 - p.width // 2, -20 + 86 * k)
    cara(im, CAP, 24, 78, t, None, "normal" if t < c + .2 else "susto", 1); return im


son(cuando(93, "no se la") + .13, "sello", 1.1); son(cuando(93, "Se hacían") + .12, "golpe", 1.0)


def s_apuro(t):
    b = cuando(94, "Se ve que") - .1
    if t < b:
        im = despacho7(True).copy(); q = t > cuando(94, "cuando ya") - .1; cara(im, "alcalde7", 60, 76, t, None, "firme", 1); [cara(im, SOL(k, 1), x, 88, t, None, "firme", 1 - 2 * k) for k, x in ((0, -26), (1, 138))]; cara(im, CAP, 258, 78, t, None, "susto" if q else "normal", -1); dice(im, 170, 22, ["¿AQUÍ NO HACEN", "PASAPORTES?"], 120) if q else None; return im
    im = giro(t, "teal" if "teal" in C else "blue", "navy", 4); presentador(im, 34, 78, t, 94, "pillo", 1); g = bocadillo(150, 112, 20, True, True, "ice"); k = 1 - sale(t - b - .1, .25); q = capa(138, 100); pega(q, capitan(0, False, 0, "pena"), 9, 4); d = lapiz(q); [d.ellipse((x, 92, x + 10, 98), fill=C["blush"]) for x in (44, 80)]; g.alpha_composite(q, (6, 6)); pega(im, g, 188, 14 + 140 * k); return im


son(cuando(94, "cuando ya"), "pop", .8); son(cuando(94, "Se ve que"), "zas", .7); son(cuando(94, "preguntar"), "pop", .7)


@lru_cache(None)
def taberna7():
    """Antro de Berlín: lámpara baja, barriles y botellas."""
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["ink"]) for y in range(14, 140, 14)]; [d.line((x + (y // 14 % 2) * 20, y, x + (y // 14 % 2) * 20, y + 14), fill=C["ink"]) for y in range(0, 140, 14) for x in range(0, W, 40)]; d.rectangle((0, 140, W, H), fill=C["ink"]); [d.line((x, 140, x - 40, H), fill=C["choco"]) for x in range(20, W + 60, 34)]
    for y in (40, 78): d.rectangle((236, y, 372, y + 5), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, y - 18, x + 8, y - 1), fill=C[c], outline=C["ink"]) or d.rectangle((x + 2, y - 24, x + 6, y - 18), fill=C[c], outline=C["ink"]) for x, c in zip(range(242, 366, 14), ("pine", "green", "wine", "pine", "tan", "green", "wine", "pine", "green"))]
    [pega(im, amplia(barril(), 2), x, 104) for x in (-10, 44)]; d = lapiz(im); d.line((192, 0, 192, 18), fill=C["ink"], width=2); d.polygon([(176, 30), (184, 18), (200, 18), (208, 30)], fill=C["pine"], outline=C["ink"]); d.ellipse((187, 28, 197, 36), fill=C["cream"]); return luz(im, 192, 80, 110, "ink", 220)


@lru_cache(None)
def vendedor(k=1.0):
    """El hombre del abrigo: k abre las solapas y enseña los pasaportes."""
    c = capa(260, 190); w = int(60 * k); d = lapiz(c); p = pasaporte_s(30, 38)
    for s_ in (-1, 1): d.polygon([(130 + s_ * 30, 100), (130 + s_ * (54 + w), 112), (130 + s_ * (60 + w), 190), (130 + s_ * 20, 190)], fill=C["wine"], outline=C["ink"])
    if k > .8: [pega(c, p, 130 + s_ * 72 - 15 + j * s_ * 0, 116 + j * 40) for s_ in (-1, 1) for j in range(2)]
    pega(c, retrato("callen", 0, False, 0, "pillo"), 70, 30); return c


def s_antro(t):
    b = cuando(95, "Un pasaporte") - .1; c = cuando(95, "en cualquier") - .1
    if t < b: im = sala7().copy(); cara(im, "jf1", 132, 44, t, None, "pillo", 0); estrado(im, 192, 210, 144); return im
    im = taberna7().copy(); pega(im, vendedor(1.0 if t > c + .1 else 0.0), 62, 0); dice(im, 214, 26, ["¿QUERÍA ALGO?"], 8) if t > c + .4 else None; return im


son(ini(95), "maza", .7); son(cuando(95, "Un pasaporte"), "zas", .6); son(cuando(95, "en cualquier") + .1, "papel", 1.2); son(cuando(95, "en cualquier") + .4, "pop")


def s_ejercito(t):
    im = taberna7().copy(); q = t - ini(96); desfile(im, t, 60 + 60 * q, 6, 192, 28, bayo=True, v=8); pisa(im, capito("anda", int(t * 8) % 4), 92 + 60 * q, 192); cara(im, "callen", 270, 74, t, None, "susto", -1); return im


pasos(ini(96), fin(96) + .4, .25, 1.0)
P += [(89, 0, s_sinpapeles), (90, 0, s_extranjero), (91, 0, s_enlamano), (92, 0, s_teatrocine), (93, 0, s_otraoficina), (94, 0, s_apuro), (95, 0, s_antro), (96, 0, s_ejercito)]


# ============ 12. TRES VERSIONES ============
def s_peor(t):
    b, c = cuando(97, "Cuando lo") - .1, cuando(97, "Lo hemos") - .1; im = escritorio().copy()
    if t < b: im = giro(t, "wine", "ink", 3); presentador(im, 132, 66, t, 97, "normal", 0); return im
    en_mesa(im, gotico(("LO QUE DIJO", "AL SER DETENIDO"), 210, 160, "OCTUBRE DE 1906"), t, b, 14, 12, -230, 0, 3); q = cl((t - b) / 3.4); pega(im, amplia(lupa(16), 2), 40 + 110 * abs(math.sin(q * 5)), 62 + 60 * q); presentador(im, 258 + 140 * (1 - sale(t - b - .2, .3)), 78, t, 97, "pillo" if t > c else "normal", -1 if t < c else 0, t > fin(97) - .3); return im


son(ini(97), "zas", .6); son(cuando(97, "Cuando lo"), "papel", 1.1)


def s_viejoplan(t):
    b = cuando(98, "Hay «un") - .1; im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); r = random.Random(5)
    for y in range(6, 200, 12):
        x = 10
        while x < W - 14: w = r.randint(12, 38); (d.rectangle((x, y, min(x + w, W - 12), y + 4), fill=C["sand" if t > b else "tan"]) if not (64 < y < 132) else None); x += w + 6
    if t < b: rotulin(im, 192, 72, 226, "VECES QUE DICE «PASAPORTE»", "0", "red", 24); return im
    k = cl((t - b) / 1.6); d.rectangle((44, 74, 44 + 296 * min(1, k * 2), 94), fill=C["gold"]); d.rectangle((60, 100, 60 + 264 * max(0, k * 2 - 1), 120), fill=C["gold"]) if k > .5 else None; texto(im, 192, 77, "«UN VIEJO PLAN PARA", 16, "ink", None, True); texto(im, 192, 103, "CONSEGUIR DINERO»", 16, "ink", None, True); return im


son(ini(98) + .3, "tic", 1.2); son(cuando(98, "Hay «un"), "tacha", 1.0); son(cuando(98, "Hay «un") + .8, "tacha", 1.0)


def s_dosmillones(t):
    b, c = cuando(99, "Que Voigt") - .1, cuando(99, "dos millones") - .1
    if t < b: im = sala7().copy(); cara(im, "fiscal7", 132, 72, t, None, "firme", 0); mesa6(im, 180); entra(im, placa("EL FISCAL", "ink", "gold"), t, ini(99) + .1, 20, 150, -120); return im
    im = giro(t, "slate", "ink", 3); q = t - c; cara(im, VOI, 2, 80, t, None, "normal" if q < 0 else "susto", 1); pega(im, gotico(("KÖPENICK",), 100, 84), 96, 112) if q < 0 else None; k = sale(t - b - .4, .4); X = gran_caja(2 if q > 0 else 0); pega(im, X, 196, 24 + 200 * (1 - k))
    if q > 0: d = lapiz(im); [d.line((282, 90, 282 + 150 * math.cos(a), 90 + 150 * math.sin(a)), fill=C["gold"], width=2) for a in [j * math.pi / 6 + t * .6 for j in range(12)]]; rotulin(im, 282, 70, 156, "MARCOS", "2.000.000", "gold", 16)
    return im


son(ini(99), "maza", .6); son(cuando(99, "Que Voigt"), "papel", .8); son(cuando(99, "dos millones"), "cerrojo", 1.0); son(cuando(99, "dos millones") + .15, "brillo", 1.0)


def s_cuatromil(t):
    q = t - ini(100); im = giro(t, "slate", "ink", 0); cara(im, VOI, 2, 80, t, None, "susto" if q < .8 else "normal", 1, ojos=True if q > 1.1 else None); pega(im, gran_caja(2), 196, 24); y = min(158, 90 + 420 * max(0, q - .15) ** 2); pega(im, reduce(saca("M"), 28, 34), 176 - 20 * min(1, q * 2), y); telaranas(im, 214, 50, 22); entra(im, placa("4.000", "ink", "gold", t=16), t, ini(100) + .6, 250, 164 - 76, 0, 60); return im


son(ini(100) + .55, "moneda", .8); son(ini(100) + 1.0, "tic", .8)


@lru_cache(None)
def poster7(k):
    """Tres carteles de película: cada versión lo saca más alto y más guapo."""
    tit, fe, a, b = (("EL DINERO", "OCT. DE 1906", "slate", "coal"), ("EL PASAPORTE", "DIC. DE 1906", "blue", "navy"), ("LA PROTESTA", "NUEVA YORK, 1910", "gold", "red"))[k]; w, h = 118, 164; c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); q = Image.new("RGBA", (w - 10, 118), C[b]); q.paste(rayos_bg(w - 10, 118, (w - 10) // 2, 60, a, b, 14), (0, 0)); e = (.62, .82, 1.06)[k]
    if k == 2: d2 = lapiz(q); m = (w - 10) // 2; d2.polygon([(m - 20, 60), (m + 20, 60), (m + 52, 118), (m - 52, 118)], fill=C["wine"], outline=C["ink"]); d2.ellipse((m - 38, 2, m + 38, 78), outline=C["cream"], width=3)
    s = (voigt("voigt", 0, False, 0, "pena"), voigt("voigtj", 0, False, 0, "normal"), retrato("march1", 0, False, 0, "firme"))[k] if k < 2 else voigt("voigtj", 0, False, 0, "firme"); s = s.resize((int(120 * e), int(140 * e)), Image.NEAREST); pega(q, s, (w - 10) // 2 - s.width // 2, (52, 26, 6)[k]); c.alpha_composite(q, (6, 6)); d = lapiz(c); d.rectangle((6, 6, w - 5, 123), outline=C["ink"]); texto(c, w // 2 + 1, 132, tit, 8, "wine", None, True); texto(c, w // 2 + 1, 148, fe, 8, "slate", None, True) if k < 2 else texto(c, w // 2 + 1, 148, "N. YORK, 1910", 8, "slate", None, True); return contorno(c)


def s_versiones(t):
    T = [ini(101) - .02, cuando(101, "En diciembre") - .1, cuando(102, "dio otra") - .5]; h = ini(103) - .1; im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["navy"]) for y in range(8, H, 12)]
    for k, a in enumerate(T):
        if t < a: continue
        f = t - h > k * .45; y = -170 + (184 - 8 * (f and t - h < k * .45 + .25)) * sale(t - a, .25); pega(im, poster7(k), 6 + k * 126, y)
        if f: [destello(im, 6 + k * 126 + x, 14 + yy, t + x) for x, yy in ((16, 20), (98, 40), (30, 90), (90, 100))[:1 + k * 2]]
    return im


[son(a + .1, "golpe", .8) for a in (ini(101), cuando(101, "En diciembre"), cuando(102, "dio otra") - .4)]; [son(ini(103) + k * .45, "brillo", .5 + .2 * k) for k in range(3)]


def s_mintio(t):
    a, b, c = cuando(104, "No.") - .1, cuando(104, "Lo de Wismar") - .1, cuando(104, "La injusticia") - .1
    if t < b: im = Image.new("RGBA", (W, H), C["ink"]); cara(im, VOJ, 132, 78, t, None, "normal", 0); texto(im, 192, 26, "¿MINTIÓ EN TODO?", 16, "cream", centro=True); texto(im, 192, 50, "NO", 16, "gold", centro=True) if t > a else None; return im
    if t < c: im = sala7().copy(); [cara(im, j, x, 50, t, None, "normal", -1) for j, x in (("jf1", 200), ("jf0", 288))]; estrado(im, 308, 176, 150); cara(im, "maestroj", 24, 72, t, None, "firme", 1); mesa6(im, 180, -1, 174); entra(im, placa("EL ZAPATERO DE WISMAR", "ink", "cream"), t, cuando(104, "Lo contó") - .1, 6, 22, -200); return im
    im = luz(escritorio(), 192, 100, 100, "ink", 160).copy(); pega(im, papel7("POLICÍA DE WISMAR", ("", "EXPULSADO", "", "PLAZO: ESTA NOCHE"), 200, 140), 92, 18); return im


son(cuando(104, "La injusticia"), "papel", .8)


def s_sostiene(t):
    b = cuando(105, "es el pasaporte") - .05; im = giro(t, "navy", "ink", 0); mesa6(im, 160); q = t - b; a = 3 * math.sin((t - ini(105)) * 5) if q < 0 else min(90, 200 * q * q); p = amplia(pasaporte7(), 1); g = gira(p, -a); r = math.radians(a); pega(im, g, 192 - 46 + 60 * math.sin(r) - (g.width - p.width) / 2, 160 - 118 + 59 * (1 - math.cos(r)) + 46 * math.sin(r) * -.0 - (g.height - p.height) / 2 + 13 * (a >= 90)); humo(im, 250, 156, q - .67, .5) if q > .67 else None; return im


son(cuando(105, "es el pasaporte") + .62, "golpe", 1.1)
P += [(97, 0, s_peor), (98, 0, s_viejoplan), (99, 0, s_dosmillones), (100, 0, s_cuatromil), (101, 0, s_versiones), (104, 0, s_mintio), (105, 0, s_sostiene)]


# ============ 13. LA ESTATUA ============
def s_cuatro(t):
    b = cuando(106, "El fiscal") - .1; im = sala7().copy()
    if t < b: [cara(im, j, x, 40, t, None, "firme", 0) for j, x in (("jf1", 74), ("jf0", 190))]; estrado(im, 192, 260, 140); sella(im, "4 AÑOS", t, ini(106) + .6, 192, 116 + 40, "red", 6, 16); return im
    cara(im, "fiscal7", 40, 72, t, None, "firme", 1); mesa6(im, 180, -1, 200); en_mesa(im, papel7("PETICIÓN FISCAL", ("", "CINCO AÑOS", "", "Y MÁS DUROS"), 160, 110), t, b + .1, 206, 30, 180, 0, -3); return im


son(ini(106), "maza", 1.2); son(ini(106) + .63, "sello", .9); son(cuando(106, "El fiscal") + .1, "papel")


def s_indulto(t):
    b = cuando(107, "Y en 1908") - .1; c = cuando(107, "lo indultó") - .1
    if t < b: im = sala7().copy(); k = -.9 + 1.0 * sale(t - cuando(107, "en parte"), 1.2); o1, o2 = reduce(voigt("voigtj"), 48, 56), capa(48, 60); pega(o2, amplia(corona7(), 1), 4, 26); balanza(im, 192, 64, k, [o1], [o2] if t > cuando(107, "en parte") - .1 else [], 1.0); return im
    im = giro(t, "wine", "choco", 3); s = kaiser(0, parpadeo(t), -1, "normal"); pega(im, s, 252, 76 - s.height + 140); en_mesa(im, papel7("INDULTO", ("", "WILHELM VOIGT", "", ""), 170, 130, "navy"), t, b, 30, 22, -220, 0, 3); entra(im, calendario("AÑO", "1908", 74), t, b + .1, 214, 10, 0, -80); sella(im, "LIBRE", t, c + .1, 116, 122, "green", 8, 16); return im


@lru_cache(None)
def corona7(): c = capa(42, 32); d = lapiz(c); d.polygon([(4, 28), (1, 8), (12, 17), (20, 2), (28, 17), (39, 8), (36, 28)], fill=C["gold"]); d.rectangle((4, 24, 36, 29), fill=C["tan"]); [d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["red"]) for x, y in ((3, 7), (20, 3), (37, 7))]; return contorno(c)


son(cuando(107, "en parte"), "cuerda", .7); son(cuando(107, "Y en 1908"), "papel"); son(cuando(107, "lo indultó") + .13, "sello", 1.2)


def s_salio7(t):
    b, c = cuando(108, "Vendía") - .1, cuando(108, "En Londres") - .1
    if t < b:
        im = calle7(t, "dia", False); d = lapiz(im); d.rectangle((0, 10, 120, 186), fill=C["slate"], outline=C["ink"]); [d.line((0, y, 120, y), fill=C["coal"]) for y in range(24, 186, 14)]; d.rectangle((52, 96, 104, 186), fill=C["ink"]); d.rectangle((16, 40, 112, 58), fill=C["cream"], outline=C["ink"]); texto(im, 64, 46, "PRISIÓN", 8, "ink", None, True); pisa(im, figura("voigtb", "senala" if int(t * 3) % 2 else "pie"), 112, 196); [(pisa(im, cliente(k + 2, "pie", 0, True), 190 + k * 34, 196 - 3 * abs(math.sin(t * 7 + k))), pega(im, _hoja_m(), 168 + k * 34, 146 - 3 * abs(math.sin(t * 7 + k)))) for k in range(6)]; dice(im, 176, 92, ["¿ME LO FIRMA?"], 14) if t > ini(108) + .5 else None; return im
    if t < c: im = giro(t, "green", "pine", 4); k2 = cuando(108, "y de capitán") - .1; en_mesa(im, amplia(postal7(1), 2), t, b, 24, 44, -190, 0, 5); en_mesa(im, amplia(postal7(0), 2), t, k2, 204, 40, 190, 0, -5); return im
    im = palacio().copy(); q = t - c; [pisa(im, guardia_ing(int(t * 6 + k) % 4), -20 + 62 * q + 34 * k, 182) for k in range(4)]; cara(im, "voigtb", 246, 82, t, None, "firme", -1); return im


@lru_cache(None)
def _hoja_m(): c = capa(14, 12); d = lapiz(c); d.rectangle((1, 1, 11, 9), fill=C["white"]); d.line((3, 4, 9, 4), fill=C["grey"]); return contorno(c)


son(ini(108), "viva", .5); son(cuando(108, "Vendía"), "papel"); son(cuando(108, "y de capitán"), "papel"); pasos(cuando(108, "En Londres"), fin(108) + .1, .27, .7)


@lru_cache(None)
def nuevayork(): im = degradado([(0, "sky"), (90, "ice"), (150, "cream")]).copy(); pega(im, rascacielos(4, 420, 140, "slate", "ice", (50, 120)), -10, 30); pega(im, rascacielos(9, 420, 110, "navy", "gold", (30, 84)), -16, 74); d = lapiz(im); d.rectangle((0, 180, W, H), fill=C["brown"]); d.line((0, 180, W, 180), fill=C["ink"], width=2); return im


def s_nuevayork(t):
    b = cuando(109, "Dijo que") - .1; im = nuevayork().copy(); cara(im, "com2", -10, 80, t, None, "normal" if t < b else "susto", 1); cara(im, "com1", 274, 80, t, None, "normal" if t < b else "susto", -1); cara(im, "voigtb", 132, 74, t, None, "firme" if t < b else "pillo", -1 if t < b else 0); pega(im, micro_l(), 96, 146 + 2 * math.sin(t * 12)); pega(im, micro_l().transpose(Image.FLIP_LEFT_RIGHT), 256, 150 - 2 * math.sin(t * 12)); dice(im, 34, 26, ["¿HA HABLADO CON", "EL KÁISER?"], 20) if ini(109) + .8 < t < b else None; dice(im, 212, 38, ["SÍ."], 8, t=16) if t > b else None; return im


@lru_cache(None)
def micro_l(): c = capa(34, 34); d = lapiz(c); d.polygon([(2, 6), (24, 2), (30, 26), (8, 31)], fill=C["white"]); [d.line((6 + k, 10 + k * 5, 22 + k, 7 + k * 5), fill=C["grey"]) for k in range(4)]; d.line((30, 2, 18, 20), fill=C["gold"], width=3); return contorno(c)


son(ini(109) + .8, "pop"); [son(ini(109) + .3 + k * .5, "flash", .5) for k in range(3)]; son(cuando(109, "Dijo que"), "pop", 1.1)


def s_secreto(t):
    a, b, c = cuando(110, "¿sabe") - .1, cuando(110, "Sí.") - .1, cuando(110, "Pues") - .1; im = giro(t, "wine", "ink", 2); s = kaiser(q5(boca(110, t)) if t > a and not b < t < c else 0, parpadeo(t), 1, "normal" if t < c else "pillo"); pega(im, s, 30, 78 - s.height + 140); cara(im, "voigtb", 234, 78, t, 110 if b < t < c else None, "normal" if t < c + .7 else "susto", -1); entra(im, placa("SEGÚN VOIGT", "ink", "cream"), t, ini(110), 284, 8, 110)
    if a < t < b: dice(im, 116, 20, ["¿SABE GUARDAR", "UN SECRETO?"], 14)
    elif b < t < c: dice(im, 236, 40, ["SÍ."], 24, t=16)
    elif t > c: dice(im, 116, 24, ["PUES YO", "TAMBIÉN."], 14)
    return im


son(cuando(110, "¿sabe"), "pop"); son(cuando(110, "Sí."), "pop", .7); son(cuando(110, "Pues"), "pop", 1.1)


def s_ricaluxemburgo(t):
    b = cuando(111, "Murió") - .1
    if t < b: im = pared("dusk", "mag").copy(); cara(im, "rica", 40, 72, t, None, "pillo", 1); cara(im, "voigtb", 232, 78, t, None, "normal", -1); q = t - ini(111) - .4; y = 128 - 8 * math.sin(t * 3); pega(im, saca("M"), 150 + 26 * sale(q, .8), y - 6); entra(im, placa("UNA PENSIÓN", "ink", "gold"), t, cuando(111, "una pensión") - .1, 148, 30, 0, -60); return im
    im = cielo("ocaso").copy(); d = lapiz(im); [d.ellipse(q, fill=C[c]) for q, c in (((-80, 120, 220, 300), "dusk"), ((160, 110, 480, 320), "navy"), ((-60, 158, 460, 330), "ink"))]; pega(im, lapida7(("W. VOIGT", "1922")), 136, 66); return gris7(im, .25)


son(cuando(111, "una pensión"), "moneda", .8); son(cuando(111, "Murió"), "campana", .6)


def s_estatua(t):
    b = cuando(112, "No es") - .1; im = ayunt(t, "tarde", 18.2); d = lapiz(im); d.rectangle((222, 172, 284, 192), fill=C["slate"], outline=C["ink"]); d.rectangle((216, 188, 290, 196), fill=C["grey"], outline=C["ink"]); s = estatua7(2); pega(im, s, 252 - s.width // 2, 174 - s.height); destello(im, 262, 60, t) if t < b else None
    if t > b: pisa(im, silueta(figura("alcalde7b", "anda", int(t * 6) % 4), "ink"), 20 + 62 * (t - b), 204)
    return im


son(ini(112), "gaviota", .25); son(cuando(112, "hay una estatua"), "brillo", .7); pasos(cuando(112, "No es"), fin(112) + .4, .33, .6)
P += [(106, 0, s_cuatro), (107, 0, s_indulto), (108, 0, s_salio7), (109, 0, s_nuevayork), (110, 0, s_secreto), (111, 0, s_ricaluxemburgo), (112, 0, s_estatua)]


# ============ 14. EL CIERRE ============
def s_dimision(t):
    b, c = cuando(113, "Luego") - .1, cuando(113, "y los concejales") - .1
    if t < c: im = despacho7().copy(); cara(im, "alcalde7", 92, 62, t, None, "pena" if t < b else "firme", 0); _mesa_alcalde(im); x = 170 - 12 * sale(t - ini(113), .3) if t < b else 158 - 220 * sale(t - b, .5); pega(im, papel7("DIMISIÓN", ("", "", ""), 120, 90), 194 if t < b else 194 - 200 * sale(t - b, .5), 90 if t < b else 90 + 120 * sale(t - b, .5)); return im
    im = pared("wine", "mag").copy(); [cara(im, w, x, 74 + 8 * (k % 2) - 3 * abs(math.sin(t * 9 + k)), t, None, "pillo", 0) for k, (w, x) in enumerate((("com1", -16), ("goberna", 66), ("com3", 156), ("tesorero", 244)))]; [pega(im, palmas7(int(t * 9 + k) % 2), 22 + k * 88, 156) for k in range(4)]; return im


@lru_cache(None)
def palmas7(k): c = capa(50, 36); d = lapiz(c); g = 0 if k else 8; d.rounded_rectangle((14 - g, 6, 24 - g, 30), 4, fill=C["skin"], outline=C["ink"]); d.rounded_rectangle((25 + g, 6, 35 + g, 30), 4, fill=C["skin2"], outline=C["ink"]); [d.line(q, fill=C["white"], width=2) for q in ((24, 0, 24, 3), (12, 1, 15, 4), (36, 1, 33, 4))] if k else None; return c


son(ini(113) + .4, "papel"); son(cuando(113, "Luego"), "papel", 1.0); son(cuando(113, "y los concejales"), "viva", .5); [son(cuando(113, "y los concejales") + k * .13, "pop", .35) for k in range(9)]


def s_trampa(t):
    b = cuando(114, "por qué") - .1; im = sala7().copy(); cara(im, "abog7", 24, 72, t, None, "pillo" if t > b else "normal", 1); cara(im, "alcalde7", 246, 72, t, None, "normal" if t < b + 1.4 else "firme", -1); mesa6(im, 180); dice(im, 100, 20, ["¿Y NO LE TENDIÓ", "UNA TRAMPA?"], 10) if t > b + .5 else None; return im


son(ini(114), "maza", .7); son(cuando(114, "por qué") + .5, "pop")


def s_seissemanas(t):
    b = cuando(115, "como usted") - .1; im = giro(t, "navy", "ink", 2)
    if t < b: s = amplia(retrato("alcalde7", q5(boca(115, t)), parpadeo(t, .6), 0, "firme"), 2); pega(im, s, 72, 12); return im
    cara(im, "alcalde7", 40, 72, t, 115, "firme", 1); cara(im, "abog7", 232, 72 + 10 * sale(t - b - .3, .3), t, None, "susto", -1); return im


son(cuando(115, "como usted"), "golpe", .7)


@lru_cache(None)
def _tira():
    """Fondo corrido: calle, despacho y plaza, 1100 de ancho."""
    c = Image.new("RGBA", (1130, H), C["navy"]); c.paste(_calle7("gris").crop((0, 0, W, H)), (0, 0)); c.paste(despacho7(), (384, 0)); c.paste(_ayunt("dia"), (768, 0)); d = lapiz(c); [d.rectangle((x - 6, 0, x + 6, H), fill=C["choco"], outline=C["ink"]) for x in (384, 768)]; return c


def s_cadena7(t):
    T = [ini(116), cuando(116, "Los soldados") - .1, cuando(116, "El alcalde") - .1, cuando(116, "Y la policía") - .1, fin(116) + .4]; X = [(T[0], 0), (T[1] + .3, 0), (T[2], 60), (T[2] + .9, 330), (T[3], 360), (T[3] + .9, 690), (T[4], 730)]; x = 0
    for (a, xa), (b, xb) in zip(X, X[1:]):
        if t >= a: q = cl((t - a) / (b - a)); q = q * q * (3 - 2 * q); x = xa + (xb - xa) * q
    x = int(x); im = _tira().crop((x, 0, x + W, H)); q = -1
    for w, xx, y in ((CAP, 10, 74), (SOL(0, 1), 140, 82), (SOL(1, 1), 236, 82), (SOL(3, 1), 332, 82), ("alcalde7", 500, 72), (POL(0), 800, 82), (POL(1), 896, 82), (POL(0), 992, 82)):
        if -130 < xx - x < W + 10: cara(im, w, xx - x, y, t, None, "normal", 0 if w is CAP else -1, ojos=False if w is not CAP else None)
    return im


son(cuando(116, "Los soldados"), "zas", .5); son(cuando(116, "El alcalde"), "zas", .7); son(cuando(116, "Y la policía"), "zas", .7)


def s_malpuesta(t):
    b = cuando(117, "Pero ya") - .1; im = giro(t, "slate", "coal", 2); g = gorraza(False); pega(im, g, 77, 30); d = lapiz(im)
    if t < b: k = sale(t - ini(117) - .3, .3); d.ellipse((192 - 34, 24, 192 + 34, 86), outline=C["red"], width=3) if k > .5 else None; return im
    return luz(im, 192, 56, 230 - 190 * sale(t - b, 1.0), "ink", 30)


son(ini(117) + .4, "pop", 1.0); son(cuando(117, "Pero ya") + .2, "apaga", .7)


@lru_cache(None)
def gorra_p(bien): return reduce(gorraza(bien), 116, 66)


def s_pregunta7(t):
    b, c = cuando(118, "¿O le") - .1, cuando(118, "Te leo") - .1; im = giro(t, "blue", "navy", 4); d0 = t > c + .5; presentador(im, 30, 80, t, 118, "pillo", 1 if t < c else 0, t > fin(118) - .2); g = gira(gorra_p(d0), 0 if d0 else 14); pega(im, g, 91 - g.width // 2, 60 if d0 else 50)
    if t < b: en_mesa(im, papel7("PAPELES", ("", "¿SÍ O NO?"), 130, 100), t, ini(118) + .3, 206, 40, 190, 0, -4)
    elif t < c: q = capa(172, 96); en_mesa(im, contorno(_banito()), t, b, 184, 40, 200, 0)
    else: k = sale(t - c, .3); pega(im, caja_com(), 180 + 210 * (1 - k), 58)
    return im


@lru_cache(None)
def _banito():
    q = Image.new("RGBA", (182, 112), C["ice"]); d = lapiz(q); [d.rectangle((xx, yy, xx + 15, yy + 15), outline=C["white"]) for xx in range(0, 182, 16) for yy in range(0, 112, 16)]; pega(q, reduce(jaeckel(0, True, 0, "pillo").crop((10, 0, 110, 96)), 66, 64), 56, 12); pega(q, reduce(banera(), 150, 72), 16, 42); pega(q, pato(), 124, 34); d.rectangle((0, 0, 181, 111), outline=C["ink"], width=3); return q


@lru_cache(None)
def caja_com():
    c = capa(186, 92); d = lapiz(c); d.rounded_rectangle((1, 1, 184, 90), 8, fill=C["white"]); d.ellipse((10, 12, 34, 36), fill=C["mag"], outline=C["ink"]); d.ellipse((17, 16, 27, 26), fill=C["cream"]); d.pieslice((13, 25, 31, 43), 180, 360, fill=C["cream"]); texto(c, 44, 14, "COMENTARIOS", 8, "ink", None); [d.line((44, y, x, y), fill=C["grey"], width=2) for y, x in ((30, 166), (40, 130))]; d.rounded_rectangle((44, 56, 176, 80), 6, fill=C["ice"], outline=C["slate"]); texto(c, 52, 64, "YO LE HABRÍA...", 8, "slate", None); return contorno(c)


son(ini(118), "zas", .7); son(ini(118) + .3, "papel"); son(cuando(118, "¿O le"), "burbujas", .8); son(cuando(118, "Te leo") + .5, "brillo", .7); son(cuando(118, "Te leo"), "pop")
DAMAS["cassie"] = dict(pelo=("choco", "brown"), saco=("dusk", "ink", "mag"), adorno=None, cuello="encaje")


@lru_cache(None)
def velada(parpado=False, mira=0, gesto="pillo"):
    """La señora del próximo episodio, con sombrero y velo."""
    c = dama("cassie", 0, parpado, mira, gesto).copy(); v = capa(120, 140); d = lapiz(v); d.ellipse((16, 14, 104, 36), fill=C["ink"], outline=C["mag"]); d.pieslice((32, -2, 88, 44), 180, 360, fill=C["ink"]); d.line((33, 20, 87, 20), fill=C["mag"], width=3); d.polygon([(84, 20), (104, 2), (112, 8), (96, 22)], fill=C["ice"], outline=C["ink"]); [d.point((x + (y // 3 % 2) * 2, y), fill=C["ink"]) for y in range(32, 92, 3) for x in range(28, 94, 4)]; pega(c, v, 0, 0); return contorno(c)


def s_proximo7(t):
    b, c = cuando(119, "una mujer") - .1, cuando(119, "la hija secreta") - .1; r = cuando(119, "de uno de") - .1
    if t < b: im = giro(t, "red", "wine", 6); presentador(im, 132, 72, t, 119, "pillo", 0); return im
    if t < c: im = banco_pt("dia", "BANCO").copy(); q = t - b; coche(im, -150 + 190 * sale(q, .8), 126, int(t * 9) if q < .8 else 0, "wine", "mag"); return im
    im = giro(t, "dusk", "ink", 3); pega(im, velada(parpadeo(t), 1 if t > r else 0), 40, 76)
    if t > r: k = sale(t - r, .3); s = silueta(retrato("banquero"), "ink", "gold"); pega(im, s, 236 + 160 * (1 - k), 76); [pega(im, moneda(8), 236 + (j * 37) % 130, (j * 41 + t * 60) % 230 - 20) for j in range(7)]; texto(im, 296, 110, "?", 24, "gold", centro=True)
    return im


son(ini(119), "zas"); son(cuando(119, "una mujer"), "galope", .7); son(cuando(119, "la hija secreta"), "zas", .6); son(cuando(119, "de uno de"), "moneda", .9)


def s_ningunbanco(t):
    im = pared("pine", "green").copy(); [cara(im, w, x, 62, t, None, "susto", m if int(t * 1.4) % 2 else 0) for w, x, m in (("goberna", 0, 1), ("director", 132, -1), ("banquero", 262, -1))]; mesa6(im, 170); entra(im, placa("BANCO", "gold", "ink", "gold", t=16), t, ini(120) - 1, 150, 8); dice(im, 34, 36, ["PREGÚNTESELO USTED."], 14) if t < cuando(120, "a preguntárselo") else dice(im, 180, 36, ["NO, NO. USTED."], 120); return im


son(ini(120), "pop"); son(cuando(120, "a preguntárselo"), "pop")


def s_final(t):
    q = t - ini(121); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(121) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 121, guino=t > fin(121)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(121), "zas"); son(fin(121), "brillo"); son(fin(121) + .5, "zas")
P += [(113, 0, s_dimision), (114, 0, s_trampa), (115, 0, s_seissemanas), (116, 0, s_cadena7), (117, 0, s_malpuesta), (118, 0, s_pregunta7), (119, 0, s_proximo7), (120, 0, s_ningunbanco), (121, 0, s_final)]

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
PIEZA = dict(zip([p for p, _ in PARTES], ("vals", "marcha", "marcha", "noir", "tango", "paris", "sigilo", "marcha", "lamento", "corte", "misterio", "vals", "sigilo")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion y en lo de Wismar."""
    L = [("marcha", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .85, "lamento": .8}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(ini(36) - .2, fin(37) + .3), (cuando(48, "superior") - .1, fin(48) + .6), (ini(69) - .1, fin(69) + .5), (ini(77) - .3, fin(79) + 1.2), (ini(88) - .1, fin(88) + .5), (cuando(90, "¿Y el") - .1, fin(90) + .3), (ini(100) - .1, fin(100) + .5), (ini(104) - .1, cuando(104, "Lo de Wismar") - .1), (cuando(112, "No es") - .1, fin(112) + .5), (ini(115) - .1, fin(115) + .6), (fin(120), fin(120) + .5)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
