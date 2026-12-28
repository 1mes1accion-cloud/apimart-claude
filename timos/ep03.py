"""Episodio 3: Madrid sabía que era una trampa (Baldomera Larra).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep03.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from madrid import *

M = Montaje(f"{AQUI}/episodios/03-baldomera.md", pausas={5: 3.9, 46: 1.5, 47: 1.7, 55: 1.9, 70: 1.7, 80: 1.0, 84: 1.6}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None):
    f = dama if quien in DAMAS else retrato
    pega(im, f(quien, q5(boca(n, t)) if n is not None else 0, "guiño" if guino else parpadeo(t, len(quien) * .3) if ojos is None else ojos, mira, gesto), x, y)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False):
    pega(im, busto("anfitrion", boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


def anda(q, t, v=9, **k): return figura(q, "anda", int(t * v) % 4, **k)
def andad(q, t, v=9, **k): return damita(q, "anda", int(t * v) % 4, **k)


# ============ 1. EL GANCHO ============
def s_treinta(t):
    a, b, c = cuando(0, "treinta") - .05, cuando(0, "No al") - .05, cuando(0, "Al mes") - .05; im = plaza(t, "dia", 30 + 5 * t); cola(im, t, 190, 116, 9, k0=2)
    cara(im, "baldomera", 262, 216 - 136 * sale(t - .1, .4), t, gesto="pillo", mira=-1 if a < t < b else 0, guino=t > c + .35)
    if t < a: entra(im, placa("MADRID, 1876", "ink", "gold", t=16), t, .12, 12, 10, -240)
    if t > a: texto(im, 132, 34 - 8 * (1 - sale(t - a, .15)), "30 %", 48, "gold", centro=True, sombra="wine")
    if b < t < c: texto(im, 132, 90, "AL AÑO", 24, "white", centro=True, sombra="ink"); q = sale(t - b - .3, .2); d = lapiz(im); d.line((52, 106, 52 + 160 * q, 98), fill=C["red"], width=6) if t > b + .3 else None
    sella(im, "AL MES", t, c, 132, 104, "red", 5, 24); return tiembla(im, t, c + .1)


son(.12, "zas"); son(cuando(0, "treinta") - .05, "moneda", 1.2); son(cuando(0, "No al") + .25, "tacha"); son(cuando(0, "Al mes") - .05, "sello", 1.5)


def s_avisan(t):
    im = giro(t, "wine", "choco"); a = ini(1)
    for k, (l, x, y, an) in enumerate(((["¡TRAMPA!"], 66, 30, 9), (["¡OJO!"], 306, 26, -8), (["NO", "PIQUEN"], 190, 58, 3))): sp = gira(periodico(l, 100, 84), an); cae(im, sp, t, a + .1 + k * .55, x, y, .45)
    return tiembla(im, t, a + 1.45, 3)


[son(ini(1) + .25 + k * .55, "papel", 1.2) for k in range(3)]


def s_colaza(t):
    """La cola sale por la derecha arriba y vuelve a entrar por la izquierda abajo; el presentador es el último."""
    q = t - cuando(1, "Y la gente") + .1; im = cielo_dia().copy(); pega(im, casas(21, 420, 90, "dia", (40, 66)), -10, 6); d = lapiz(im); [(d.rectangle((0, y, W, y + 96), fill=C["tan"]), d.line((0, y, W, y), fill=C["sand"]), d.line((0, y + 9, W, y + 9), fill=C["brown"])) for y in (94, 188)]
    for k in range(18): pega(im, cliente(k, "anda", int(t * 7 + k) % 4), k * 28 + q * 26 - 90, 24)
    for k in range(13): pega(im, cliente(k + 3, "anda", int(t * 7 + k) % 4), k * 28 + q * 26 + 62, 118)
    pega(im, persona("anfitrion", "anda", int(t * 11)), -60 + 76 * sale(q - .6, .8) + q * 26, 118); return im


[son(cuando(1, "Y la gente") + k * .2, "paso", .8) for k in range(9)]


@lru_cache(None)
def monigote(col="gold", som="sand"): c = capa(11, 16); d = lapiz(c); d.ellipse((3, 1, 7, 5), fill=C[col]); d.polygon([(2, 7), (8, 7), (9, 14), (1, 14)], fill=C[col]); d.line((8, 8, 9, 14), fill=C[som]); return contorno(c)


COL = (("gold", "sand"), ("red", "wine"), ("sky", "blue"), ("mint", "green"), ("peach", "orange"), ("cream", "sand"))


def piramide(im, cx, y, filas, dx=0.0, paso=13, alto=17):
    """Pirámide de monigotes: la cúspide en (cx, y); cada fila tiene uno más. dx la inclina."""
    for f in range(filas):
        for k in range(f + 1): pega(im, monigote(*COL[f % 6]), cx - 5 + (k - f / 2) * paso + dx * (filas - f), y + f * alto)


def s_dicen(t):
    im = pared("dusk", "slate").copy(); a, b = ini(2), cuando(2, "Y casi"); c = cuando(2, "inventó"); pega(im, marco(dama("baldomera", 0, parpadeo(t), 1 if t > c else 0, "pillo"), 126, 112, "blue"), 26, 12 - 150 * (1 - rebote(t - a, .5))); entra(im, placa("BALDOMERA LARRA", "ink", "gold"), t, cuando(2, "Baldomera"), 32, 142, 0, 90)
    if t > c: piramide(im, 284, 20, 1 + min(7, int((t - c) * 9))); entra(im, placa("LA ESTAFA PIRAMIDAL", "ink", "gold"), t, cuando(2, "la estafa"), 206, 162, 200)
    return im


son(ini(2) + .2, "golpe", .7); son(cuando(2, "Baldomera"), "pop"); [son(cuando(2, "inventó") + k * .11, "bip", .6) for k in range(8)]


def s_noprimera(t): c = cuando(3, "no fue") - .05; im = s_dicen(fin(2)).copy() if t < fin(2) + 9 else None; sella(im, "NO FUE LA PRIMERA", t, c, 192, 88, "red", 6, 16); return tiembla(im, t, c + .1)


son(cuando(3, "no fue") - .05, "sello", 1.6)


def s_guinos(t):
    q = t - cuando(3, "Y tampoco"); im = giro(t, "green", "pine")
    for k, (s, x) in enumerate((("obrero", 6), ("clienta", 132), ("bombin", 258))): cara(im, s, x, 82 + 134 * (1 - sale(q - k * .15, .35)), t, gesto="pillo", guino=q > .9 + k * .42)
    texto(im, 192, 26, "¿ENGAÑADOS?", 24, "gold", centro=True, sombra="ink") if q > .5 else None; return im


son(cuando(3, "Y tampoco"), "zas"); [son(cuando(3, "Y tampoco") + .9 + k * .42, "brillo", .6) for k in range(3)]


@lru_cache(None)
def sentencia(w=150, h=150, tit="SENTENCIA", pie="1 DE FEBRERO DE 1881"):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.rectangle((1, 1, w, h), outline=C["sand"], width=2); texto(c, w // 2 + 1, 10, "TRIBUNAL SUPREMO", 8, "slate", None, True); texto(c, w // 2 + 1, 24, tit, 16, "wine", None, True); r = random.Random(4)
    for y in range(48, h - 32, 6):
        x = 12
        while x < w - 14: q = r.randint(5, 20); d.line((x, y, min(w - 12, x + q), y), fill=C["slate"]); x += q + 4
    texto(c, w // 2 - 6 if w < 150 else w // 2 + 1, h - 14, pie, 8, "slate", None, True) if ancho(pie) < w - 6 else None; d.ellipse((w - 36, h - 40, w - 12, h - 16), fill=C["red"]); d.ellipse((w - 32, h - 36, w - 16, h - 20), outline=C["wine"], width=2); return contorno(c)


@lru_cache(None)
def sorpresa(n, abierta=False):
    c = capa(116, 100); d = lapiz(c); y = 26; d.rectangle((1, y, 112, 96), fill=C["cream"]); d.polygon([(1, y), (56, 66), (112, y)], fill=C["sand"]); d.line([(1, y), (56, 66), (112, y)], fill=C["tan"], width=2)
    if abierta: d.polygon([(1, y), (56, 1), (112, y)], fill=C["sand"]); d.polygon([(6, y), (56, 6), (106, y)], fill=C["tan"])
    else: d.ellipse((40, 48, 74, 82), fill=C["red"]); d.ellipse((44, 52, 70, 78), outline=C["wine"], width=2); texto(c, 58, 58, str(n), 16, "cream", None, True)
    return contorno(c)


def s_jueces(t):
    im = escritorio().copy(); llama(im, 28, 14, t); a, b, c = ini(4), cuando(4, "Y hay dos") - .05, cuando(4, "Una es") - .05
    if t < b: q = sale(t - a, .4); pega(im, gira(sentencia(170, 168), 3), 104, 10 + 200 * (1 - q)); x = 130 + 90 * abs(math.sin((t - a) * 1.4)); pega(im, amplia(lupa(16), 2), x, 60 + 20 * math.sin(t * 2)); return im
    for k in (0, 1): entra(im, sorpresa(k + 1, t > c and k == 0), t, b + .2 * k, 58 + k * 152, 66, 0, 170)
    if t > c: entra(im, placa("¿QUIÉN SABÍA QUÉ?", "ink", "gold"), t, c + .1, 44, 46, 0, 60, .3)
    return im


son(ini(4), "papel"); son(cuando(4, "Y hay dos"), "zas"); son(cuando(4, "Y hay dos") + .2, "zas"); son(cuando(4, "Una es"), "brillo")


@lru_cache(None)
def celda():
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); r = random.Random(5)
    for f, y in enumerate(range(0, 176, 18)): [d.rectangle((x + (f % 2) * 20, y, x + 38 + (f % 2) * 20, y + 16), fill=C[r.choice(("slate", "slate", "coal"))], outline=C["ink"]) for x in range(-40, W, 40)]
    d.rectangle((158, 24, 226, 70), fill=C["ink"]); im.paste(cielo("noche").crop((60, 10, 120, 48)), (162, 28)); d = lapiz(im); [d.rectangle((x, 24, x + 3, 70), fill=C["grey"]) for x in (174, 191, 208)]; d.rectangle((0, 176, W, H), fill=C["ink"]); d.line((0, 176, W, 176), fill=C["grey"]); return luz(im, 192, 80, 110, "ink", 170)


def s_ley(t):
    a, b = cuando(5, "que la sacó") - .05, cuando(5, "Y esa") - .05
    if t < b:
        im = celda().copy(); q = sale(t - a - .3, .7); cara(im, "baldomera", 132, 82, t, None, "susto" if t > a + .3 else "pena", 1 if t < a + .3 else 0); r = capa(); rejas(r, 1, 30); pega(im, r, 0, -230 * q)
        if t < a + .4: cae(im, libro(["LA", "LEY"], "red", 62, 82), t, ini(5) + .05, 316, 50, .5)
        else: pega(im, gira(amplia(llave(), 2), -20), 284, 60)
        return im
    im = giro(t, "red", "wine", 12); q = t - b; x = 132 + (2 if int(t * 20) % 2 else -2); presentador(im, x, 82, t, 5, "normal", 0); [humo(im, xx, 134, (q + dt) % .9, .9) for xx, dt in ((122, 0), (262, .1))]; return im


son(ini(5) + .3, "golpe"); son(cuando(5, "que la sacó") + .25, "cerrojo", 1.2); son(cuando(5, "Y esa"), "mecha", 1.1)


def s_titulo(t):
    q = t - fin(5) - .3; im = giro(t, "navy", "dusk", 6); d = lapiz(im); d.rectangle((0, 0, W, 16), fill=C["ink"]); d.line((0, 17, W, 17), fill=C["gold"]); x = -260 * (1 - sale(q, .35)); texto(im, 22 + x, 44, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22 - x * 1.5, 76, "DE UN TIMO", 24, "gold", sombra="wine")
    pega(im, busto("anfitrion", 0, "guiño" if q > 2.3 else parpadeo(t), 0, "pillo"), 262, 184 - 132 * sale(q - .1, .4)); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"])
    if q > .8: entra(im, placa("EPISODIO 3", "ink", "gold"), t, fin(5) + 1.1, 22, 116, 0, 90); texto(im, 23, 140, "MADRID SABÍA"[:int((q - .8) * 30)], 8, "white"); texto(im, 23, 154, "QUE ERA UNA TRAMPA"[:max(0, int((q - 1.2) * 30))], 8, "white")
    return im


son(fin(5) + .3, "zas", 1.3); son(fin(5) + 1.1, "moneda"); son(fin(5) + 2.6, "brillo")
P += [(0, 0, s_treinta), (1, 0, s_avisan), (1, "Y la gente", s_colaza), (2, 0, s_dicen), (3, 0, s_noprimera), (3, "Y tampoco", s_guinos), (4, 0, s_jueces), (5, 0, s_ley), (5, (.3,), s_titulo)]


# ============ 2. LA HIJA DE LARRA ============
@lru_cache(None)
def cartel_manana(k=1):
    c = capa(96, 62); d = lapiz(c); d.line([(20, 16), (47, 1), (76, 16)], fill=C["choco"], width=2); d.rectangle((1, 15, 94, 60), fill=C["brown"]); d.rectangle((4, 18, 91, 57), fill=C["cream"]); [texto(c, 48, 22 + 12 * j, s, 8, "wine", None, True) for j, s in enumerate(("VUELVA", "USTED", "MAÑANA"))]; return amplia(contorno(c), k)


def s_larra(t):
    im = pared("pine", "green").copy(); a, b, c = ini(6), cuando(6, "Mariano"), cuando(6, "El de") - .05; pega(im, marco(retrato("larra", 0, parpadeo(t), 1 if t > c else (-1 if int(t * .9) % 2 else 0), "pillo" if t > c else "normal"), 126, 112, "wine"), 30, 12 - 150 * (1 - rebote(t - a, .5))); entra(im, placa("MARIANO JOSÉ DE LARRA", "ink", "gold"), t, b, 14, 142, 0, 90)
    if t < c: pega(im, damita("baldomera"), 250, 104); entra(im, placa("SU HIJA", "white", "wine"), t, cuando(6, "hija"), 246, 84, 0, -90)
    elif t > c: an = 14 * math.exp(-(t - c) * 1.6) * math.sin((t - c) * 8); s = gira(cartel_manana(2), an); pega(im, s, 276 - s.width // 2, 70 - s.height // 2)
    return im


son(ini(6) + .25, "golpe", .7); son(cuando(6, "hija"), "pop"); son(cuando(6, "El de") - .05, "zas"); son(cuando(6, "El de") + .2, "campana", .5)


@lru_cache(None)
def alcoba_nina():
    im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im); [d.rectangle((x, 0, x + 7, 160), fill=C["ink"]) for x in range(0, W, 18)]; d.rectangle((0, 160, W, H), fill=C["choco"]); d.line((0, 160, W, 160), fill=C["brown"]); pega(im, marco(retrato("larra").resize((72, 84), Image.NEAREST), 88, 76, "wine"), 150, 14); d = lapiz(im); d.rectangle((40, 40, 104, 116), fill=C["brown"]); im.paste(cielo("noche").crop((100, 20, 156, 88)), (44, 44)); d = lapiz(im); d.line((72, 42, 72, 114), fill=C["brown"], width=2); d.line((42, 78, 104, 78), fill=C["brown"], width=2); d.rectangle((290, 128, 344, 134), fill=C["brown"]); d.rectangle((296, 134, 300, 176), fill=C["brown"]); d.rectangle((334, 134, 338, 176), fill=C["brown"]); d.rectangle((313, 112, 321, 128), fill=C["cream"]); return im


@lru_cache(None)
def palacio(w=330, h=104):
    c = capa(w + 2, h + 14); d = lapiz(c); d.rectangle((4, 16, w - 4, h + 12), fill=C["cream"]); d.rectangle((1, 12, w, 18), fill=C["sand"]); [d.rectangle((x, 4, x + 6, 13), fill=C["cream"], outline=C["sand"]) for x in range(4, w - 6, 24)]
    for x in range(10, w - 16, 26): d.rectangle((x, 24, x + 4, h - 22), fill=C["white"]); d.line((x + 5, 24, x + 5, h - 22), fill=C["sand"]); [(d.rectangle((x + 10, y, x + 20, y + hh), fill=C["blue"], outline=C["tan"]), d.line((x + 15, y, x + 15, y + hh), fill=C["ice"])) for y, hh in ((26, 9), (42, 22), (70, 10))]
    d.rectangle((4, h - 20, w - 4, h + 12), fill=C["sand"]); [(d.pieslice((x, h - 14, x + 16, h + 6), 180, 360, fill=C["ink"]), d.rectangle((x, h - 4, x + 16, h + 12), fill=C["ink"])) for x in range(18, w - 20, 40)]; return contorno(c)


def s_familia(t):
    b = cuando(7, "De mayor") - .05
    if t < b: im = alcoba_nina().copy(); llama(im, 317, 113, t); pega(im, amplia(crio("dusk", "ink"), 1), 186, 130); return luz(im, 240, 100, 120 + 2 * math.sin(t * 9), "ink", 110)
    q = t - b; im = cielo_dia().copy(); [pega(im, nube(k + 2, 90, "white"), (k * 140 + t * 6) % 480 - 90, 10 + k * 16) for k in range(3)]; suelo(im, 176, "tan", "brown"); pega(im, palacio(), 27, 60); x = -60 + 150 * sale(q, 2.2); pega(im, anda("medico", t) if q < 2 else figura("medico"), x + 48, 118); pega(im, andad("baldomera", t) if q < 2 else damita("baldomera"), x, 118)
    entra(im, placa("MÉDICO DE LA CASA REAL", "ink", "gold"), t, cuando(7, "un médico"), 104, 12, 0, -40)
    if t > cuando(7, "y le iba"): e = sale(t - cuando(7, "y le iba"), .3); c = capa(170, 26); lapiz(c).rectangle((0, 0, 168, 24), fill=C["ink"], outline=C["gold"]); barra(c, 8, 8, "LE VA BIEN", min(9, int((t - cuando(7, "y le iba")) * 14)), "mint", 9, 90); pega(im, c, 200 + 200 * (1 - e), 40)
    return im


son(cuando(7, "De mayor"), "campana", .8); son(cuando(7, "De mayor") + .5, "campana", .6); son(cuando(7, "un médico"), "pop"); [son(cuando(7, "y le iba") + k * .07, "bip", .5) for k in range(8)]


@lru_cache(None)
def trono():
    c = capa(66, 100); d = lapiz(c); d.polygon([(10, 12), (32, 1), (54, 12), (54, 70), (10, 70)], fill=C["gold"]); d.polygon([(15, 16), (32, 8), (49, 16), (49, 62), (15, 62)], fill=C["red"]); d.rectangle((6, 60, 58, 72), fill=C["wine"]); d.rectangle((4, 44, 11, 74), fill=C["gold"]); d.rectangle((53, 44, 60, 74), fill=C["gold"]); d.rectangle((6, 72, 58, 78), fill=C["gold"]); [d.rectangle((x, 78, x + 6, 98), fill=C["sand"]) for x in (8, 50)]; d.ellipse((27, 0, 37, 10), fill=C["cream"]); return contorno(c)


@lru_cache(None)
def salon_trono():
    im = salon(False).copy(); d = lapiz(im); d.polygon([(118, 0), (266, 0), (282, 150), (102, 150)], fill=C["red"]); d.polygon([(150, 0), (234, 0), (240, 150), (144, 150)], fill=C["wine"]); d.rectangle((108, 0, 276, 14), fill=C["gold"]); d.rectangle((110, 176, 274, 184), fill=C["wine"], outline=C["gold"]); d.rectangle((94, 184, 290, 193), fill=C["red"], outline=C["gold"]); pega(im, trono(), 159, 78); return im


def s_amadeo(t):
    b = cuando(8, "renunció") - .05; im = salon_trono().copy(); lampara(im, 60, t); lampara(im, 324, t + 1); entra(im, calendario("AÑO", "1873", 84, 16), t, cuando(8, "1873"), 14, 60, -120)
    if t < b: pega(im, figura("amadeo"), 164, 106); entra(im, placa("AMADEO I", "ink", "gold"), t, cuando(8, "el rey"), 154, 58, 0, -90); return im
    q = t - b; x = 164 + 70 * max(0, q - .4); pega(im, anda("amadeo", t, sombrero=False), x, 112); pega(im, maleta(), x + 24, 158 + int(t * 9) % 2); k = q / .7; pega(im, gira(corona_(), 200 * min(k, 1)), 186 - 60 * min(k, 1), 96 + 70 * k * k if k < 1 else 164) ; return im


son(cuando(8, "1873"), "pop"); son(cuando(8, "renunció"), "zas"); son(cuando(8, "renunció") + .65, "moneda", 1.3); [son(cuando(8, "renunció") + .5 + k * .22, "paso", .8) for k in range(6)]


@lru_cache(None)
def vapor():
    c = capa(52, 34); d = lapiz(c); d.polygon([(2, 20), (50, 18), (44, 31), (8, 31)], fill=C["coal"]); d.line((2, 20, 50, 18), fill=C["cream"]); d.rectangle((14, 14, 38, 19), fill=C["cream"]); d.rectangle((22, 5, 28, 14), fill=C["red"]); d.rectangle((22, 5, 28, 7), fill=C["ink"]); [d.line((x, 3, x, 19), fill=C["choco"]) for x in (9, 42)]; [d.point((x, 24), fill=C["gold"]) for x in range(12, 42, 5)]; return contorno(c)


def telarana(im, x, y, k, s=1):
    """Telaraña de esquina; k 0-1 y s=-1 la dibuja hacia la izquierda."""
    d = lapiz(im); n = 5
    for a in range(n): an = math.pi / 2 * a / (n - 1); d.line((x, y, x + s * 40 * k * math.cos(an), y + 40 * k * math.sin(an)), fill=C["ice"])
    for r in (12, 22, 32):
        if r < 40 * k: Q = [(x + s * r * math.cos(math.pi / 2 * a / (n - 1)), y + r * math.sin(math.pi / 2 * a / (n - 1))) for a in range(n)]; d.line(Q, fill=C["ice"])


def s_sinrey(t):
    b = cuando(9, "Se marchó") - .05
    if t < b:
        im = salon_trono().copy(); telarana(im, 172, 92, cl((t - ini(9)) / 2)); pega(im, figura("medico"), 84, 116); pega(im, maletin().resize((37, 29), Image.NEAREST), 112, 158)
        if t > cuando(9, "tiene"): pega(im, reloj(20, 3 + (t - cuando(9, "tiene")) * 3), 296, 40); texto(im, 108, 100, "...", 8, "white")
        return im
    im = mapa_atlantico().copy(); q = cl((t - b) / 1.7); x, y = ruta(im, [(302, 104), (250, 116), (180, 120), (104, 116)], q); pega(im, vapor().transpose(Image.FLIP_LEFT_RIGHT), x - 26, y - 28 + math.sin(t * 5)); texto(im, 334, 84, "MADRID", 8, "wine", "cream", True); texto(im, 76, 60, "AMÉRICA", 8, "wine", "cream", True); return im


[son(cuando(9, "tiene") + k * .25, "tic", .8) for k in range(5)]; son(cuando(9, "Se marchó"), "ola"); son(cuando(9, "Se marchó") + .3, "silbato", .5)


def s_sola(t):
    im = cielo("noche").copy(); pega(im, casas(12, 420, 140, "noche"), -10, 40); d = lapiz(im); d.rectangle((0, 180, W, H), fill=C["coal"]); d.line((0, 180, W, 180), fill=C["slate"]); b = cuando(10, "Ella") - .1; d.rectangle((150, 84, 216, 180), fill=C["ink"]); d.rectangle((156, 90, 210, 180), fill=C["gold" if t < b else "brown"])
    if t < b: pega(im, anda("medico", t), 210 + 90 * (t - ini(10)), 112); pega(im, maleta(), 234 + 90 * (t - ini(10)), 156)
    pega(im, damita("baldomera"), 152, 110); c = cuando(10, "con los hijos") - .1
    for k, (col, pe) in enumerate((("blue", "ink"), ("wine", "choco"), ("green", "ink"), ("tan", "choco"), ("mag", "ink"))):
        if t > c + k * .12: pega(im, crio(col, pe, izq=k > 1), (118, 96, 204, 226, 246)[k], 138 - 4 * (1 - sale(t - c - k * .12, .2)))
    entra(im, placa("SIN DINERO", "white", "wine"), t, cuando(10, "sin dinero"), 146, 58, 0, -80); return luz(im, 184, 130, 92 if t > b else 170, "ink", 110)


[son(ini(10) + k * .2, "paso", .8) for k in range(5)]; [son(cuando(10, "con los hijos") - .1 + k * .12, "pop", .6) for k in range(5)]; son(cuando(10, "sin dinero"), "apaga")
P += [(6, 0, s_larra), (7, 0, s_familia), (8, 0, s_amadeo), (9, 0, s_sinrey), (10, 0, s_sola)]


# ============ 3. LA PRIMERA ONZA ============
def vuela(t, a, d, x0, y0, x1, y1, alto=50):
    """Posición de algo que vuela en arco entre dos puntos durante d segundos desde a."""
    k = cl((t - a) / d); return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k - alto * math.sin(math.pi * k)


def s_onza(t):
    a, b, c = cuando(11, "una onza") - .1, cuando(11, "Y le") - .05, cuando(11, "devolverle") - .05; im = rellano().copy(); pega(im, damita("baldomera", "senala" if t > ini(11) + 1 else "pie"), 62, 108); pega(im, damita("vecina", "senala" if a < t < b else "pie", izq=True), 264, 108); entra(im, placa("CUENTAN QUE...", "ink", "gold"), t, ini(11), 130, 26, 0, -60)
    if t < a: dice(im, 78, 72, ["¿ME PRESTA...?"], 14)
    elif t < b + .1: x, y = vuela(t, a, .9, 262, 130, 104, 130); pega(im, onza(9), x, y)
    if t > c: dice(im, 78, 64, ["¡DOS, EN", "UN MES!"], 14); [pega(im, onza(7), 200 + k * 18, 66 + 3 * math.sin(t * 5 + k)) for k in (0, 1)]
    return im


son(ini(11), "zas"); son(cuando(11, "una onza") - .1, "moneda", 1.2); son(cuando(11, "Y le") - .05, "pop"); son(cuando(11, "devolverle"), "brillo")


@lru_cache(None)
def finca():
    """Casa de vecinos abierta: 3 pisos x 4 ventanas."""
    im = cielo("noche").copy(); d = lapiz(im); d.rectangle((52, 14, 332, 190), fill=C["orange"], outline=C["ink"], width=2); d.polygon([(44, 16), (60, 2), (324, 2), (340, 16)], fill=C["wine"], outline=C["ink"]); [d.rectangle((54, y, 330, y + 4), fill=C["tan"]) for y in (70, 128)]; suelo(im, 190); return im


def vent(k): return 66 + (k % 4) * 66, 22 + (k // 4) * 58


def s_dos(t):
    b = cuando(12, "Y algo") - .05
    if t < b:
        im = rellano().copy(); pega(im, damita("baldomera", "senala"), 62, 108); pega(im, damita("vecina", izq=True), 264, 108); entra(im, calendario("UN MES", "DESPUÉS", 126, 16), t, ini(12), 130, 14, 0, -70)
        for k in (0, 1):
            if t > cuando(12, "tenía") + k * .2: x, y = vuela(t, cuando(12, "tenía") + k * .2, .7, 104, 130, 250 + k * 6, 126); pega(im, onza(9), x, y)
        return im
    q = t - b; im = finca().copy(); c = cuando(12, "ganas") - .1; ord_ = [8, 9, 5, 4, 0, 1, 2, 6, 10, 11, 7, 3]
    for k in range(12):
        x, y = vent(k); n = ord_.index(k); on = q > .15 + n * .17; d = lapiz(im); d.rectangle((x, y, x + 46, y + 44), fill=C["gold" if on else "ink"], outline=C["ink"], width=2)
        if on: s = (damita("vecina") if n == 0 else cliente(n)); pega(im, s.crop((8, 0, 50, 42)), x + 2, y + 3); d = lapiz(im); d.rectangle((x, y, x + 46, y + 44), outline=C["choco"], width=2); d.line((x + 1, y + 34, x + 45, y + 34), fill=C["ink"], width=2); [d.line((xx, y + 34, xx, y + 44), fill=C["ink"]) for xx in range(x + 2, x + 46, 5)]
    for k in range(12):
        x, y = vent(k); n = ord_.index(k)
        if .15 + n * .17 < q < .15 + n * .17 + .75: dice(im, x + 14, y - 14, ["¡DOS!" if n % 3 else "¿DOS?"], 8)
    return im


son(ini(12), "papel"); [son(cuando(12, "tenía") + k * .2, "moneda") for k in (0, 1)]; [son(cuando(12, "Y algo") + .1 + k * .17, "pop", .55) for k in range(12)]


def s_leyenda(t):
    b = cuando(13, "Lo que Bal") - .05
    if t < b: im = tinte(s_onza(cuando(11, "devolverle") + .8), "brown", .55); sella(im, "¿LEYENDA?", t, cuando(13, "leyenda") - .1, 192, 92, "red", 7, 16); return im
    im = despacho_juez().copy(); cara(im, "juez", 236, 20, t); estrado(im, 296, 150, 134); cara(im, "baldomera", 34, 82, t, None, "pena", 1); entra(im, placa("DECLARACIÓN", "ink", "gold"), t, cuando(13, "declaró"), 48, 40, 0, -60); return im


son(cuando(13, "leyenda") - .1, "sello", 1.5); son(cuando(13, "Lo que Bal"), "maza", .8)


def s_bola(t):
    im = cielo("ocaso").copy(); pega(im, montes(5, "dusk", "ice", (40, 90)), -60, 66); d = lapiz(im); d.polygon([(0, 96), (W, 190), (W, H), (0, H)], fill=C["ice"]); d.line((0, 96, W, 190), fill=C["white"], width=3); a, b, c = ini(14), cuando(14, "Le cobraban"), cuando(14, "Para pagarlos"); u = t - a; r = 12 + 8 * sale(t - b, .5) * (t > b) + 6 * max(0, t - b) + (12 * sale(t - c, .4) if t > c else 0); x = 70 + 22 * u; y = 96 + x * 94 / W
    for k in range(9): yy = 104 + ((k * 43 + u * 70) % W) * 94 / W; xx = W - (k * 43 + u * 70) % W; d.line((xx - 8, 96 + xx * 94 / W + 14 + k % 3 * 9, xx + 4, 99 + xx * 94 / W + 14 + k % 3 * 9), fill=C["sky"])
    pega(im, andad("baldomera", t, 13), x + 44 + r * .6, y - 64 + (44 + r) * 94 / W); o = Image.new("RGBA", (int(2 * r) + 2, int(2 * r) + 2)); e = lapiz(o); e.ellipse((0, 0, 2 * r, 2 * r), fill=C["white"]); e.chord((0, 0, 2 * r, 2 * r), 20, 130, fill=C["ice"]); an = u * 5; [e.line((r + r * .55 * math.cos(an + j * 2.1), r + r * .55 * math.sin(an + j * 2.1), r + r * .8 * math.cos(an + j * 2.1 + .5), r + r * .8 * math.sin(an + j * 2.1 + .5)), fill=C["sky"], width=2) for j in range(3)]; pega(im, contorno(o), x - r, y - 2 * r); texto(im, x, y - r - 4, "DEUDA", 8, "wine", None, True) if r > 21 else None
    if t > b: entra(im, placa("+ INTERESES", "white", "red"), t, cuando(14, "intereses") - .1, 220, 26, 200)
    if t > c: entra(im, placa("+ PRÉSTAMOS", "white", "wine"), t, cuando(14, "pidió más") - .2, 220, 48, 200)
    return im


[son(ini(14) + k * .3, "paso", .7) for k in range(18)]; son(cuando(14, "intereses") - .1, "golpe"); son(cuando(14, "pidió más") - .2, "golpe")


def s_ofrece(t):
    im = giro(t, "mag", "dusk"); q = t - cuando(15, "ofreció") + .1; cara(im, "baldomera", 246, 82, t, None, "firme" if q < 0 else "pillo", -1)
    for k in range(4):
        on = t > ini(15) + .2 + k * .45; h = 34 + k * 26; d = lapiz(im); d.rectangle((26 + k * 50, 176 - h, 64 + k * 50, 176), fill=C["ink"], outline=C["slate"], width=2)
        if on: e = sale(t - ini(15) - .2 - k * .45, .25); d.rectangle((28 + k * 50, 174 - (h - 4) * e, 62 + k * 50, 174), fill=C[("mint", "gold", "orange", "red")[k]]); texto(im, 46 + k * 50, 160 - h, "+" * (k + 1) if k < 3 else "¡+!", 8, "white", centro=True)
    texto(im, 118, 20, "INTERÉS", 16, "gold", centro=True, sombra="ink"); return im


[son(ini(15) + .2 + k * .45, "bip", .9) for k in range(4)]


def s_ofrecen(t):
    b = cuando(16, "Ya no") - .05; im = rellano().copy()
    if t < b: pega(im, damita("baldomera", "sentada"), 62, 108); d = lapiz(im); d.rectangle((60, 158, 90, 178), fill=C["brown"], outline=C["ink"]); entra(im, placa("YA NO PIDE", "ink", "gold"), t, cuando(16, "dejó"), 146, 26, 0, -60); return im
    pega(im, damita("baldomera"), 62, 108); q = t - b
    for k in range(8, -1, -1):
        x = 112 + k * 29 + 260 * (1 - sale(q - k * .07, .5)); y = 108 - 2 * abs(math.sin(t * 6 + k)); pega(im, cliente(k, "viva" if k % 9 in (1, 4, 7) else "senala", izq=True, **({} if k % 9 in (1, 4, 7) else dict(brazo=6))), x, y); pega(im, saca().resize((30, 33), Image.NEAREST), x - 6 + (8 if k % 9 in (1, 4, 7) else 0), y - 2 + 3 * math.sin(t * 7 + k))
    c = cuando(16, "la gente"); [dice(im, x, y, [s], 10) for s, x, y, dt in (("¡TOME!", 120, 74, 0), ("¡Y LO MÍO!", 206, 58, .5), ("¡COJA, COJA!", 268, 82, 1.0)) if t > c + dt]; return im


son(cuando(16, "dejó"), "pop"); [son(cuando(16, "Ya no") + k * .15, "paso", .8) for k in range(8)]; [son(cuando(16, "la gente") + k * .5, "pop") for k in range(3)]; [son(cuando(16, "la gente") + .2 + k * .3, "moneda", .6) for k in range(6)]
P += [(11, 0, s_onza), (12, 0, s_dos), (13, 0, s_leyenda), (14, 0, s_bola), (15, 0, s_ofrece), (16, 0, s_ofrecen)]


# ============ 4. LA CAJA ============
SEDES = ((286, 64, "GREDA"), (112, 154, "CEBADA"), (70, 96, "PAJA"))


def s_abre(t):
    b = cuando(17, "Empezó") - .05
    if t < b:
        im = cielo_dia().copy(); pega(im, casas(16, 420, 150, "dia"), -14, 30); d = lapiz(im); d.rectangle((92, 84, 292, 180), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((110, 110, 180, 180), fill=C["wine"], outline=C["ink"], width=2); d.rectangle((200, 110, 276, 156), fill=C["blue"], outline=C["ink"], width=2); d.line((238, 110, 238, 156), fill=C["ice"]); d.ellipse((168, 144, 172, 148), fill=C["gold"]); suelo(im, 180, "tan", "brown"); c = cuando(17, "Caja") - .1
        [d.polygon([(196 + k * 14, 100), (210 + k * 14, 100), (208 + k * 14 + 4, 114), (194 + k * 14, 114)], fill=C["red" if k % 2 else "cream"], outline=C["ink"]) for k in range(6)]; d.polygon([(84, 84), (100, 70), (284, 70), (300, 84)], fill=C["wine"], outline=C["ink"]); cae(im, placa("CAJA DE IMPOSICIONES", "gold", "ink", "gold"), t, c, 192, 82, .5)
        pega(im, damita("baldomera", "senala" if t > c else "pie"), 50, 110); return tiembla(im, t, c + .2, 3)
    im = plano_madrid().copy(); return sedes(im, t, [cuando(17, "Greda") - .3])


def sedes(im, t, T):
    for k, a in enumerate(T):
        x, y, s = SEDES[k]
        if t > a: e = rebote(t - a, .4); pega(im, amplia(pin(("red", "blue", "gold")[k]), 2), x - 16, (y - 46) * e - 40 * (1 - e)); p = placa(s, "ink", "gold"); pega(im, p, x - p.width // 2, y + 6) if t > a + .25 else None
    return im


son(cuando(17, "Caja") + .1, "golpe", 1.1); son(cuando(17, "Greda") - .15, "pop", 1.2)


def s_mudanza(t):
    c = cuando(18, "dentro") - .1
    if t < c:
        im = plano_madrid().copy(); T = [0, cuando(18, "Cebada") - .2, cuando(18, "Paja") - .1]; sedes(im, t, T); A = (ini(18), T[1]) if t < T[1] + .3 else (cuando(18, "Y acabó") - .1, T[2]); i = 0 if t < T[1] + .3 else 1; k = cl((t - A[0]) / (A[1] - A[0])); (x0, y0, _), (x1, y1, _) = SEDES[i], SEDES[i + 1]; x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        cc = capa(172, 90); coche(cc, 0, 0, int(t * 12), "brown", "tan", "m5", izq=True); cc = cc.resize((86, 45), Image.NEAREST); pega(im, cc, x - 40, y - 36 + int(t * 12) % 2); [pega(im, cajon_(18, 12), x + 6 + j * 12, y - 34 - j % 2 * 8) for j in range(3)]; return im
    q = t - c; im = plaza(t, "dia", 70); pega(im, damita("baldomera", "senala"), 60, 116); return luz(im, 194, 100, 260 - 160 * sale(q, .5), "ink", 60)


son(cuando(18, "Cebada") - .1, "pop", 1.2); son(cuando(18, "Paja") - .05, "pop", 1.2); [son(ini(18) + k * .28, "galope", .5) for k in range(6)]; son(cuando(18, "dentro"), "foco", 1.1)


@lru_cache(None)
def garita():
    """La ventanilla de la Caja puesta en mitad del escenario. El hueco va de (22, 30) a (98, 82)."""
    c = capa(122, 128); d = lapiz(c); d.rectangle((6, 14, 114, 126), fill=C["brown"]); d.polygon([(1, 15), (60, 1), (119, 15)], fill=C["gold"]); d.rectangle((22, 30, 98, 82), fill=(0, 0, 0, 0)); d.rectangle((20, 28, 100, 84), outline=C["gold"], width=2); d.rectangle((14, 84, 106, 90), fill=C["tan"]); d.rectangle((16, 94, 104, 122), outline=C["choco"], width=2); d.rectangle((38, 17, 82, 27), fill=C["ink"]); texto(c, 60, 18, "CAJA", 8, "gold", None, True); return contorno(c)


@lru_cache(None)
def mesita():
    c = capa(58, 36); d = lapiz(c); d.polygon([(6, 1), (51, 1), (57, 13), (1, 13)], fill=C["mint"]); [d.line((x, 1, x + (x - 28) // 6, 13), fill=C["green"]) for x in range(10, 52, 7)]; d.line((3, 7, 54, 7), fill=C["green"]); d.polygon([(1, 13), (57, 13), (55, 18), (3, 18)], fill=C["green"]); [d.rectangle((x, 18, x + 3, 34), fill=C["brown"]) for x in (8, 46)]; return contorno(c)


def escena_caja(t, k=0.0, gente=True):
    im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im); [d.rectangle((x, 0, x + 14, 188), fill=C["dusk"]) for x in range(0, W, 28)]; d.rectangle((0, 170, W, H), fill=C["brown"]); r = capa(82, 58); lapiz(r).rectangle((0, 0, 82, 58), fill=C["gold"]); pega(im, r, 152, 72); pega(im, dama("baldomera", 0, parpadeo(t), 0, "pillo").resize((66, 77), Image.NEAREST), 159, 58 + 6); pega(im, garita(), 131, 44)
    if gente: [(pega(im, mesita(), x, y), pega(im, cliente(j + 2, izq=j > 1), x + (-22 if j < 2 else 26), y - 40)) for j, (x, y) in enumerate(((70, 138), (76, 160), (252, 160), (262, 138)))]
    im = telon(im, k, t); return im


def s_teatro(t):
    b = cuando(19, "Tampoco") - .05
    if t < b: q = t - ini(19); return escena_caja(t, 1 - sale(q - .1, 1.3))
    im = rayos(int(t * 6) % 24, "red", "wine").copy(); d = lapiz(im); presentador(im, 132, 82, t, 19, "pillo", 0, guino=t > fin(19) - .35); [entra(im, amplia(capilla_mascara(k), 2), t, b + .1 + k * .15, 26 + k * 262, 34, 0, -110) for k in (0, 1)]; return im


@lru_cache(None)
def capilla_mascara(k):
    c = capa(36, 42); d = lapiz(c); d.polygon([(2, 4), (18, 1), (33, 4), (32, 24), (18, 40), (4, 24)], fill=C["white" if k == 0 else "gold"]); [d.ellipse((x, 11, x + 7, 17), fill=C["ink"]) for x in (8, 21)]; d.chord((9, 16, 27, 34), 0, 180, fill=C["ink"]) if k == 0 else d.chord((9, 25, 27, 39), 180, 360, fill=C["ink"]); return contorno(c)


son(ini(19), "telon", 1.2); son(cuando(19, "Tampoco"), "pop"); son(fin(19) - .35, "brillo", .7)


def s_imponentes(t):
    b = cuando(20, "Aunque") - .05
    if t < b:
        im = pared("wine", "mag").copy()
        for k, s in enumerate(("bombin", "clienta", "medico")): e = rebote(t - ini(20) - k * .18, .45); pega(im, marco((dama if s in DAMAS else retrato)(s, 0, parpadeo(t, k), 0, "firme").crop((10, 0, 110, 104)), 92, 96, ("blue", "pine", "navy")[k]), 12 + k * 122, 8 - 130 * (1 - e))
        c = cuando(20, "«imponentes") - .1; [entra(im, placa("IMPONENTE", "ink", "gold"), t, c + k * .12, 25 + k * 122, 122, 0, 90) for k in range(3)]; return im
    q = t - b; im = plaza(t, "dia", 190 - 150 * sale(q, 2.2)); x = 40 + 150 * sale(q, 2.2); cola(im, t, x + 20, 116, 22, 20); d = lapiz(im); entra(im, placa("LA COLA", "ink", "gold", t=16), t, b + .2, 12, 12, -160); return im


[son(ini(20) + .2 + k * .18, "golpe", .6) for k in range(3)]; [son(cuando(20, "«imponentes") - .1 + k * .12, "pop") for k in range(3)]; [son(cuando(20, "Aunque") + k * .2, "paso", .8) for k in range(8)]


def pila(n, r=9):
    c = capa(2 * r + 4, 8 + 5 * n); d = lapiz(c); [(d.ellipse((1, 1 + 5 * (n - 1 - k), 2 * r + 1, 8 + 5 * (n - 1 - k)), fill=C["sand"]), d.ellipse((1, 5 * (n - 1 - k), 2 * r + 1, 6 + 5 * (n - 1 - k)), fill=C["gold"])) for k in range(n)]; return contorno(c)


def s_recibo(t):
    a, r, m, tr, q_ = ini(21), cuando(21, "te daban") - .05, cuando(21, "Al mes") - .05, cuando(21, "treinta") - .1, cuando(21, "¿Y en qué") - .05
    if t < q_:
        im = escritorio(False).copy()
        if t < m: [pega(im, pila(10), -40 + (76 + k * 26) * sale(t - a - k * .08, .5), 86) for k in range(3)]; texto(im, 72, 150, "100 REALES", 8, "gold", centro=True)
        else: pega(im, calendario("DESPUÉS", "1 MES", 92, 16), 26, 54); [entra(im, pila(6), t, tr + k * .08, 142 + k * 0, 200, 0, 0) for k in ()]; [cae(im, pila(5), t, tr + k * .1, 58 + k * 28, 130, .4) for k in range(3)] if t > tr else None; texto(im, 86, 166, "+30", 16, "mint", centro=True, sombra="ink") if t > tr + .3 else None
        if t > r: s = gira(recibo(1), -4); s = s.resize((int(s.width * 1.4), int(s.height * 1.4)), Image.NEAREST); pega(im, s, 160, 24 + 200 * (1 - sale(t - r, .35)))
        return im
    im = giro(t, "navy", "ink"); cara(im, "bombin", 132, 82, t, None, "normal", (-1, 0, 1, 0)[int(t * 3) % 4])
    for k, s in enumerate(("¿TRENES?", "¿MINAS?", "¿BARCOS?")): dice(im, (18, 132, 262)[k], (52, 26, 52)[k], [s], (60, 40, 20)[k], pensar=True) if t > q_ + .3 + k * .42 else None
    return im


[son(ini(21) + .1 + k * .08, "moneda", .8) for k in range(3)]; son(cuando(21, "te daban"), "papel", 1.2); son(cuando(21, "Al mes"), "papel"); [son(cuando(21, "treinta") + .1 + k * .1, "moneda") for k in range(3)]; [son(cuando(21, "¿Y en qué") + .25 + k * .42, "pop") for k in range(3)]


@lru_cache(None)
def huevo(k=2, roto=False):
    c = capa(26, 34); d = lapiz(c); d.ellipse((1, 1, 23, 32), fill=C["cream"]); d.chord((1, 1, 23, 32), 10, 100, fill=C["sand"]); d.ellipse((6, 6, 11, 13), fill=C["white"])
    if roto: d.rectangle((0, 29, 25, 33), fill=(0, 0, 0, 0)); d.line([(4, 28), (8, 24), (12, 28), (16, 24), (20, 28)], fill=C["brown"])
    return amplia(contorno(c), k)


def s_huevo(t):
    im = pared("pine", "green").copy(); a, b = cuando(22, "contestaba") - .1, cuando(22, "huevo") - .1; cara(im, "baldomera", 34, 40, t, 22 if t > a else None, "pillo", 1 if t > a else 0); d = lapiz(im); d.rectangle((0, 150, W, 158), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 158, W, H), fill=C["brown"])
    if t < a: [dice(im, 180 + k * 26, 24 + k * 30, [s], 10) for k, s in enumerate(("¿EN QUÉ?", "¿CÓMO?", "¿DE DÓNDE?")) if t > ini(22) + .3 + k * .4]
    else:
        q = t - a; k = t - b
        if k < 0: s = gira(huevo(3), -80 * cl(1 - q * .0) + 14 * math.sin(t * 6)); pega(im, s, 226, 150 - s.height + 6)
        else: pega(im, huevo(3, True), 236, 150 - 84 - 30 * max(0, 1 - k / .12)); [destello(im, x, y, t + x) for x, y in ((226, 60), (320, 80), (300, 44))] if k > .15 else None
        entra(im, placa("¡TAN SIMPLE!", "ink", "gold"), t, cuando(22, "simple"), 212, 24, 200)
    return im


[son(ini(22) + .3 + k * .4, "pop", .8) for k in range(3)]; son(cuando(22, "huevo"), "golpe", .8); son(cuando(22, "huevo") + .2, "brillo")


@lru_cache(None)
def cuaderno(tit="INVERSIONES", w=252, h=150):
    c = capa(w + 4, h + 4); d = lapiz(c); d.rectangle((1, 4, w + 2, h + 2), fill=C["wine"]); d.rectangle((6, 1, w - 3, h - 4), fill=C["cream"]); d.rectangle((w // 2 - 3, 1, w // 2 + 3, h - 4), fill=C["sand"]); d.line((w // 2, 1, w // 2, h - 4), fill=C["tan"]); [d.line((14, y, w // 2 - 10, y), fill=C["sky"]) for y in range(38, h - 10, 12)]; [d.line((w // 2 + 10, y, w - 12, y), fill=C["sky"]) for y in range(38, h - 10, 12)]; texto(c, w // 4 + 3, 16, tit, 8, "wine", None, True); return contorno(c)


def s_nada(t):
    im = escritorio().copy(); llama(im, 28, 14, t); pega(im, cuaderno(), 66, 18 + 200 * (1 - sale(t - ini(23), .4))); b = cuando(23, "nada") - .1; q = t - ini(23); d = lapiz(im)
    if .5 < q: x, y = 210 + 60 * math.sin(t * 1.7), 90 + 30 * math.sin(t * 2.9); a = 5 if int(t * 14) % 2 else 2; d.polygon([(x, y), (x - 6, y - a), (x - 5, y + 3)], fill=C["grey"], outline=C["ink"]); d.polygon([(x, y), (x + 6, y - a), (x + 5, y + 3)], fill=C["grey"], outline=C["ink"])
    sella(im, "NADA", t, b, 192, 100, "red", 8, 32); return tiembla(im, t, b + .1)


son(ini(23), "papel"); son(cuando(23, "nada") - .1, "sello", 1.7)
P += [(17, 0, s_abre), (18, 0, s_mudanza), (19, 0, s_teatro), (20, 0, s_imponentes), (21, 0, s_recibo), (22, 0, s_huevo), (23, 0, s_nada)]


# ============ 5. LA CUENTA ============
def s_pizarra(t):
    im = pizarra().copy(); presentador(im, 250, 82 + 134 * (1 - sale(t - ini(24), .35)), t, 24, "pillo", -1); entra(im, placa("LA CUENTA", "ink", "gold", t=16), t, ini(24) + .15, 28, 30, -200); d = lapiz(im); q = sale(t - cuando(24, "que no hizo"), .4)
    if q > 0: texto(im, 100, 78, "QUE NO HIZO", 8, "cream", centro=True); texto(im, 100, 92, "LA COLA", 8, "cream", centro=True)
    return im


son(ini(24), "zas"); son(cuando(24, "que no hizo"), "tecla")


def s_cuenta(t):
    """Las tres primeras vueltas de la pirámide, escritas en la pizarra al ritmo de la voz."""
    im = pizarra().copy(); d = lapiz(im)
    for x, s in ((78, "COBRAN"), (206, "HACEN FALTA"), (330, "NUEVOS")): texto(im, x, 14, s, 8, "sand", None, True)
    d.line((14, 26, 370, 26), fill=C["sand"])
    F = ((cuando(25, "Cien personas"), cuando(25, "treinta") - .1, ini(26) + .1, 100, "3.000", 30), (cuando(27, "a los cien") - .1, cuando(27, "treinta nuevos") + .7, cuando(27, "treinta y nueve") - .1, 130, "3.900", 39), (ini(28) + .1, ini(28) + .35, cuando(28, "cincuenta") - .05, 169, "5.070", 51))
    for j, (a, b, c, n, r, m) in enumerate(F):
        y = 34 + j * 50; col = COL[j]
        if t > a: v = int(n * sale(t - a, .5)); [pega(im, monigote(*(COL[0] if k < 10 else COL[1] if k < 13 else COL[2])), 16 + (k % 9) * 12, y + 18 * (k // 9) - 2) for k in range(round(v / 10))]; texto(im, 146, y + 10, str(v), 8, "white", centro=True)
        if t > b: d = lapiz(im); texto(im, 206, y + 6, r, 16, "gold", centro=True, sombra="ink"); texto(im, 206, y + 25, "REALES", 8, "cream", None, True) if t > b + .15 else None
        elif t > a + .3: texto(im, 206, y + 6, "...", 16, "gold", centro=True)
        if j == 0 and cuando(25, "¿De") < t < c: texto(im, 330, y + 4, "¿?", 24, "red" if int(t * 5) % 2 else "gold", centro=True, sombra="ink")
        if t > c: q = t - c; flecha(im, 252, y + 14, 252 + 34 * sale(q, .2), y + 14, "gold", 4); [pega(im, monigote(*COL[j + 1]), 292 + k * 13 + 90 * (1 - sale(q - .1 - k * .05, .3)), y - 4) for k in range((3, 4, 5)[j])]; texto(im, 330, y + 14, "+" + str(m), 16, "white", centro=True, sombra="ink") if q > .25 else None
    return im


son(cuando(25, "Cien personas"), "tecla"); son(cuando(25, "treinta") - .1, "moneda"); son(cuando(25, "¿De"), "pop"); son(ini(26) + .1, "pop"); [son(ini(26) + .3 + k * .1, "bip", .6) for k in range(3)]; son(cuando(27, "a los cien"), "tecla"); son(cuando(27, "treinta nuevos") + .7, "moneda"); son(cuando(27, "treinta y nueve"), "pop"); son(ini(28) + .1, "tecla"); son(cuando(28, "cincuenta"), "pop")


def s_gira(t):
    q = t - ini(29); im = giro(t, "green", "pine"); n = min(9, 3 + int(q * 1.15)); piramide(im, 192, 158 - (n - 1) * 17, n, 0, 15, 17)
    for k in range(9): u = (t * .8 + k / 9) % 1; f = u * (n - 1); pega(im, moneda(5, math.cos(t * 9 + k)), 192 - 6 + (1 if k % 2 else -1) * (n * 8 * (1 - u) + 6), 160 - f * 17)
    c = cuando(29, "Funciona") - .05
    entra(im, placa("TODOS COBRAN", "ink", "gold"), t, cuando(29, "todos cobran"), 14, 34, -140); entra(im, placa("ENTRA MÁS GENTE", "ink", "gold"), t, cuando(29, "entra más"), 244, 34, 160)
    if t > c: r = random.Random(3); d = lapiz(im); [d.rectangle((x := r.randrange(W), y := (r.randrange(H) + t * r.randint(50, 110)) % H, x + 3, y + 2), fill=C[r.choice(("red", "gold", "sky", "white", "mint"))]) for _ in range(60)]; texto(im, 192, 10, "¡DE MARAVILLA!", 16, "white", centro=True, sombra="wine")
    return im


[son(ini(29) + k * .38, "moneda", .5) for k in range(14)]; son(cuando(29, "todos cobran"), "pop"); son(cuando(29, "entra más"), "pop"); son(cuando(29, "Funciona"), "viva", .8)


def s_deja(t):
    """La cámara baja hasta la base de la pirámide: debajo ya no hay nadie."""
    b = cuando(30, "deja") - .1; q = t - ini(30); im = degradado([(0, "pine"), (120, "ink")]).copy(); baja = 120 * sale(q, 1.2); k = max(0, t - b); dx = 1.2 * math.sin(t * 9) * min(1, q)
    for f in range(9):
        for m in range(f + 1): r = (f * 7 + m * 13) % 10 / 10; pega(im, monigote(*COL[f % 6]), 186 + (m - f / 2) * 15 + dx * (9 - f) * .4 + (r - .5) * 60 * k, 22 + f * 17 + 60 - baja + (9 - f) * 0 + 420 * max(0, k - .1 - r * .15) ** 2)
    if t < b: d = lapiz(im); [texto(im, 72 + j * 60, 128 + 60 - 0 * baja - 40 * sale(q - .5, .5), "?", 16, "slate", None, True) for j in range(5)]
    return im


son(ini(30), "cuerda", .8); son(cuando(30, "deja") - .05, "caida", 1.4); son(cuando(30, "deja") + .55, "golpe", 1.2)


@lru_cache(None)
def libreta(col="wine", s="1876"):
    c = capa(74, 94); d = lapiz(c); d.rectangle((4, 4, 72, 92), fill=C["cream"]); d.rectangle((1, 1, 68, 90), fill=C[col]); d.rectangle((1, 1, 10, 90), fill=C["ink"]); d.rectangle((20, 14, 60, 40), fill=C["cream"]); texto(c, 40, 19, "CAJA", 8, "ink", None, True); texto(c, 40, 30, s, 8, "ink", None, True); return contorno(c)


def s_cuadernos(t):
    im = despacho_juez().copy(); cara(im, "juez", 24, 20, t, None, "firme", 1); estrado(im, 192, 372, 134); [cae(im, libreta(c, s), t, ini(31) + .15 + k * .2, 188 + k * 74, 37, .45) for k, (c, s) in enumerate((("wine", "1"), ("pine", "2"), ("navy", "3")))]; x = 226 + 76 * math.sin(t * 1.8); pega(im, amplia(lupa(16), 2), x, 44); return im


[son(ini(31) + .3 + k * .2, "golpe", .7) for k in range(3)]


def miles(v): return f"{int(v):,}".replace(",", ".")


@lru_cache(None)
def tinaja():
    c = capa(152, 116); d = lapiz(c); d.rounded_rectangle((8, 8, 142, 110), 18, fill=C["slate"]); d.rounded_rectangle((16, 18, 134, 104), 12, fill=C["ink"]); d.rectangle((1, 1, 149, 14), fill=C["grey"]); d.line((2, 2, 148, 2), fill=C["ice"]); d.rectangle((140, 84, 151, 98), fill=C["grey"]); return contorno(c)


def deposito(im, x, y, k):
    pega(im, tinaja(), x, y); d = lapiz(im); h = int(82 * cl(k)); d.rectangle((x + 19, y + 103 - h, x + 132, y + 102), fill=C["gold"]) if h > 1 else None; [d.ellipse((xx, yy, xx + 6, yy + 4), outline=C["sand"]) for xx in range(x + 22, x + 128, 13) for yy in range(y + 104 - h, y + 98, 9)] if h > 6 else None


def s_entra(t):
    im = giro(t, "navy", "ink", 5); a, b = cuando(32, "habían") - .1, cuando(32, "millones") + .5; k = sale(t - a, b - a) if t > a else 0; r = random.Random(2)
    for j in range(16): u = (t * 1.6 + r.random()) % 1; pega(im, moneda(6, math.cos(t * 9 + j)), 244 + r.randrange(110), -14 + 76 * u) if t > a else None
    deposito(im, 226, 58, .95 * k); entra(im, calendario("11 SEP", "2 DIC", 92, 16), t, ini(32) + .1, 64, 92, -170); texto(im, 112, 38, miles(37715610 * k), 16, "gold", centro=True, sombra="wine"); texto(im, 112, 64, "REALES ENTRARON", 8, "white", centro=True); return im


son(ini(32) + .1, "pop"); [son(cuando(32, "habían") + k * .16, "moneda", .5) for k in range(18)]


def s_salio(t):
    im = giro(t, "navy", "ink", 5); a, b = ini(33) + .1, cuando(33, "para"); k = sale(t - a, b - a); deposito(im, 40, 58, .95 - .95 * .533 * k); d = lapiz(im)
    for j in range(7): u = (t * 1.3 + j / 7) % 1; pega(im, moneda(6, math.cos(t * 9 + j)), 190 + 110 * u, 142 + 26 * u * u - 6)
    [pega(im, cliente(j, izq=True), 238 + j * 32, 110 - 3 * abs(math.sin(t * 6 + j))) for j in range(4)]; texto(im, 192, 14, miles(20097808 * k), 24, "mint", centro=True, sombra="pine"); texto(im, 192, 42, "REALES SALIERON", 8, "white", centro=True); entra(im, placa("LOS ANTERIORES", "ink", "gold"), t, cuando(33, "a los ant"), 244, 84, 160); return im


[son(ini(33) + .1 + k * .2, "moneda", .5) for k in range(14)]; son(cuando(33, "a los ant"), "pop")
P += [(24, 0, s_pizarra), (25, 0, s_cuenta), (29, 0, s_gira), (30, 0, s_deja), (31, 0, s_cuadernos), (32, 0, s_entra), (33, 0, s_salio)]


# ============ 6. LOS AVISOS ============
def s_nadie(t):
    b = cuando(34, "Lo vio") - .05
    if t < b: im = giro(t, "slate", "coal"); presentador(im, 132, 82, t, 34, "normal", -1 if int(t * 3) % 2 else 1); pega(im, amplia(lupa(16), 2), 196 + 20 * math.sin(t * 4), 96); return im
    im = giro(t, "red", "wine", 12); q = t - b
    for k, (s, x, y) in enumerate((("obrero", -20, 30), ("vecina", 74, 22), ("cochero", 172, 26), ("clienta", 268, 32), ("bombin", 26, 92), ("medico", 128, 88), ("saturnino", 230, 92))): cara(im, s, x, y + 180 * (1 - sale(q - k * .05, .3)), t, gesto="susto")
    texto(im, 192, 8, "¡TODOS!", 16, "gold", centro=True, sombra="ink"); return im


son(cuando(34, "Lo vio"), "golpe"); son(cuando(34, "Lo vio"), "viva", .6)


@lru_cache(None)
def quiosquero(col, tit, paso=0, papel="cream"):
    c = capa(112, 126); sp = amplia(crio(col, "choco", paso), 2); pega(c, sp, 26, 34); p = np.array(periodico(tit, 80, 44)); p[(p == np.array(C["cream"])).all(-1)] = C[papel]; p = Image.fromarray(p); d = lapiz(c); d.line((52, 86, 40, 50), fill=C[col], width=7); d.line((64, 86, 76, 50), fill=C[col], width=7); pega(c, p, 16, 4); return c


def s_prensa(t):
    im = cielo_dia().copy(); pega(im, casas(9, 420, 140, "dia"), -8, 44); suelo(im, 178, "tan", "brown"); b = cuando(35, "De todos") - .05
    for k, (c, s, x) in enumerate((("blue", "¡OJO!", 6), ("red", "¡TRAMPA!", 134), ("green", "¡CUIDADO!", 262))):
        q = t - ini(35) - k * .22; pega(im, quiosquero(c, (s,), int(t * 5 + k) % 2, ("sky", "blush", "mint")[k] if t > b + k * .15 else "cream"), x, 66 + 150 * (1 - sale(q, .3)) - 4 * abs(math.sin(t * 6 + k)))
        if b + k * .15 < t < b + k * .15 + .5: destello(im, x + 20, 70, t); destello(im, x + 92, 78, t + .1)
    return im


[son(ini(35) + k * .22, "papel", 1.2) for k in range(3)]; [son(cuando(35, "De todos") - .05 + k * .15, "pop") for k in range(3)]


@lru_cache(None)
def cajonera():
    c = capa(190, 150); d = lapiz(c); d.rectangle((1, 1, 186, 148), fill=C["brown"]); d.rectangle((1, 1, 186, 8), fill=C["tan"])
    for y in (16, 82): d.rectangle((12, y, 176, y + 56), fill=C["choco"], outline=C["ink"], width=2)
    return contorno(c)


def cajon_vacio(im, x, y, s, k):
    d = lapiz(im); q = int(16 * k); d.rectangle((x, y, x + 160, y + 20), fill=C["ink"]); d.rectangle((x - q // 3, y + q, x + 160 + q // 3, y + 50 + q // 2), fill=C["tan"], outline=C["ink"], width=2); d.rectangle((x + 14, y + q + 8, x + 146, y + q + 22), fill=C["cream"], outline=C["choco"]); texto(im, x + 80, y + q + 11, s, 8, "ink", None, True); d.ellipse((x + 74, y + 32 + q // 2, x + 86, y + 42 + q // 2), fill=C["gold"], outline=C["ink"])


def s_agotado(t):
    a, b, c = cuando(36, "agotado") - .1, cuando(36, "las adv") - .1, cuando(36, "consejos") - .1; im = pared("dusk", "slate").copy(); pega(im, gira(periodico(["EL", "IMPARCIAL"], 116, 112), 4), 14, 32 + 160 * (1 - sale(t - ini(36), .35))); pega(im, cajonera(), 168, 20); cajon_vacio(im, 183, 40, "ADVERTENCIAS", sale(t - b, .3)); cajon_vacio(im, 183, 106, "CONSEJOS", sale(t - c, .3)); sella(im, "AGOTADAS", t, b + .3, 262, 62, "red", 7, 16); sella(im, "AGOTADOS", t, c + .3, 266, 128, "red", -5, 16); return im


son(ini(36), "papel"); son(cuando(36, "las adv") - .1, "cajon"); son(cuando(36, "las adv") + .2, "sello", 1.2); son(cuando(36, "consejos") - .1, "cajon"); son(cuando(36, "consejos") + .2, "sello", 1.2)


def s_sombrilla(t):
    im = plaza(t, "dia", 60); d = lapiz(im); d.ellipse((20, 8, 52, 40), fill=C["gold"]); cola(im, t, 200, 116, 9, 28)
    for k in range(9):
        x = 200 - 28 * k; p = periodico(("¡OJO!",) if k % 2 else ("¡TRAMPA!",), 74, 26).resize((44, 18), Image.NEAREST); pega(im, gira(p, 6 * (-1) ** k), x - 1, 100 - 1.5 * abs(math.sin(t * 5 + k * 1.7)))
    return im


son(ini(37), "papel")


@lru_cache(None)
def oficina():
    im = Image.new("RGBA", (W, H), C["tan"]); d = lapiz(im); [d.line((x, 0, x, 96), fill=C["brown"]) for x in range(0, W, 20)]; d.rectangle((0, 96, W, 178), fill=C["brown"]); d.line((0, 96, W, 96), fill=C["sand"]); d.rectangle((0, 178, W, H), fill=C["choco"]); d.line((0, 178, W, 178), fill=C["sand"]); d.rectangle((318, 40, 372, 178), fill=C["ink"]); d.rectangle((322, 44, 368, 178), fill=C["cream"])
    for x in (18, 82, 146): d.rectangle((x, 18, x + 48, 72), fill=C["choco"]); [d.rectangle((x + 3 + q * 9, 22 + j * 25, x + 10 + q * 9, 42 + j * 25), fill=C[("wine", "pine", "navy", "sand", "tan")[(q + j) % 5]]) for q in range(5) for j in (0, 1)]
    pega(im, marco(retrato("ministro").resize((42, 49), Image.NEAREST), 46, 44, "navy"), 232, 14); return im


def mesa_oficina(im, x, y):
    d = lapiz(im); d.rectangle((x, y, x + 62, y + 6), fill=C["sand"], outline=C["ink"]); d.rectangle((x + 4, y + 6, x + 58, y + 34), fill=C["wine"], outline=C["ink"]); [d.rectangle((x + 8 + k, y - 4 - k * 2, x + 30 + k, y - 2 - k * 2), fill=C["cream"], outline=C["tan"]) for k in range(4)]; d.line((x + 48, y, x + 52, y - 10), fill=C["white"], width=2)


def s_oficina(t):
    im = oficina().copy(); a, b, c = ini(38), cuando(38, "hasta") - .1, cuando(38, "llevaron") - .1; u = t - a; entra(im, placa("OFICINA DEL ESTADO", "ink", "gold"), t, cuando(38, "una oficina"), 40, 82, -220)
    for k in range(6):
        x0 = 20 + k * 38; q = t - (a + .9 + (5 - k) * .28); x = x0 + 88 * max(0, q); s = ("m2", "m1", "m4", "m5", "m3", "m2")[k]
        if x < 330: pega(im, figura(s, "anda" if q > 0 else "pie", int(t * 9 + k) % 4), x, 112); pega(im, saca().resize((24, 26), Image.NEAREST), x + 30, 136 + int(t * 9) % 2) if q > 0 else None
    [mesa_oficina(im, x, 152) for x in (18, 104, 190)]; q = t - b
    if q > 0: x = -50 + 110 * q; pega(im, anda("portero", t, 11), x, 114) if x < 330 else None; pega(im, saca().resize((24, 26), Image.NEAREST), x + 30, 138) if x < 330 else None; entra(im, placa("EL PORTERO", "white", "wine"), t, b + .1, 20, 108, -160) if t < c + .6 else None
    if t > c + .4: an = 12 * math.exp(-(t - c - .4) * 1.4) * math.sin((t - c) * 8); s = gira(cartel_manana(1), an); pega(im, s, 328 - s.width // 2, 84 - s.height // 2)
    return im


[son(ini(38) + .9 + k * .24, "paso", .9) for k in range(18)]; son(cuando(38, "una oficina"), "pop"); son(cuando(38, "hasta"), "pop"); [son(cuando(38, "llevaron") + k * .22, "moneda", .6) for k in range(6)]; son(cuando(38, "llevaron") + .3, "campana", .5)


@lru_cache(None)
def instancia(n=0):
    """La petición de los clientes al ministro con n firmas."""
    c = capa(182, 172); d = lapiz(c); d.rectangle((1, 1, 180, 170), fill=C["cream"]); d.rectangle((1, 1, 180, 170), outline=C["sand"], width=2); texto(c, 90, 10, "SEÑOR MINISTRO", 8, "wine", None, True); texto(c, 90, 22, "DE JUSTICIA:", 8, "wine", None, True); [d.line((14, y, 166 - (y * 7) % 23, y), fill=C["slate"]) for y in range(38, 62, 6)]; r = random.Random(8)
    for k in range(24):
        x, y = 14 + (k % 4) * 40, 72 + (k // 4) * 16; x1 = [(x + j * 4, y + r.randint(0, 9)) for j in range(8)]; col = r.choice(("navy", "ink", "blue", "wine")); d.line(x1, fill=C[col]) if k < n else None; d.line((x, y + 11, x + 32, y + 11), fill=C["sand"])
    return contorno(c)


def s_carta(t):
    im = escritorio().copy(); llama(im, 28, 14, t); b = cuando(39, "Pero no") - .05; n = int(cl((t - cuando(39, "escribieron")) / 2.0) * 24); pega(im, instancia(n), 60, 8 + 200 * (1 - sale(t - ini(39), .35))); e = pluma_(); pega(im, e, 74 + (n % 4) * 40 + 10, 66 + (n // 4) * 16 - 40) if 0 < n < 24 else None
    entra(im, placa("DENUNCIA", "white", "red", t=16), t, b, 236, 80, 160); cruz(im, 306, 94, 18, 7) if t > cuando(39, "denunciarla") else None; return im


son(ini(39), "papel"); [son(cuando(39, "escribieron") + k * .35, "pluma", .9) for k in range(6)]; son(cuando(39, "Pero no"), "pop"); son(cuando(39, "denunciarla"), "tacha", 1.3)


def s_ministro(t):
    im = oficina().copy(); d = lapiz(im); cara(im, "ministro", 176, 36, t, None, "susto" if t > cuando(40, "dejaran") else "normal", -1); d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["wine"], outline=C["ink"]); d.rectangle((0, 164, W, 172), fill=C["gold"], outline=C["ink"]); pega(im, instancia(24).resize((91, 86), Image.NEAREST), 74, 82 + 100 * (1 - sale(t - ini(40), .3))); dice(im, 16, 24, ["¡DÉJELA", "SEGUIR!"], 100, t=16) if t > cuando(40, "dejaran") - .1 else None; return im


son(cuando(40, "dejaran") - .1, "golpe", .8)


def s_argumento(t):
    b = cuando(41, "a ellos") - .05; im = giro(t, "gold", "orange") if t > b else giro(t, "navy", "ink"); q = t - b
    if t < b: presentador(im, 132, 82, t, 41, "normal", 0, guino=t > cuando(41, "un argumento")); return im
    r = random.Random(6); [pega(im, moneda(7, math.cos(t * 8 + k)), r.randrange(W), (r.randrange(H) + t * r.randint(90, 160)) % (H + 20) - 20) for k in range(26)]; cara(im, "bombin", 132, 82 + 134 * (1 - sale(q, .3)), t, 41, "pillo", 0); dice(im, 218, 40, ["A MÍ ME", "PAGA"], 20, t=16) if q > .3 else None; return im


son(cuando(41, "a ellos"), "brillo"); [son(cuando(41, "a ellos") + .1 + k * .2, "moneda", .7) for k in range(8)]
P += [(34, 0, s_nadie), (35, 0, s_prensa), (36, 0, s_agotado), (37, 0, s_sombrilla), (38, 0, s_oficina), (39, 0, s_carta), (40, 0, s_ministro), (41, 0, s_argumento)]


# ============ 7. EL PALCO ============
def calle_teatro(t, tipo="ocaso", cam=0):
    im = cielo(tipo).copy(); [pega(im, nube(k + 2, 100, "orange" if tipo == "ocaso" else "navy"), (k * 160 + t * 4) % 480 - 90, 12 + k * 14) for k in range(3)]; pega(im, casas(14, 520, 130, tipo), -60 - cam, 50); pega(im, teatrillo(tipo, "abierta", "TEATRO DE LA ZARZUELA"), 102 - cam, 40); suelo(im, 180, "brown" if tipo == "ocaso" else "coal", "ink"); [pega(im, farola(True), x - cam, 74) for x in (70, 296)]; return im


def s_domingo(t):
    im = calle_teatro(t); a = ini(42); b = cuando(42, "Baldomera") - .1; entra(im, calendario("DOMINGO", "3 DIC", 92, 16), t, a, 10, 30, -120); entra(im, placa("1876", "ink", "gold"), t, cuando(42, "1876"), 36, 92, -120)
    x = 400 - 236 * sale(t - a - .6, 2.0); coche(im, x, 104, int(t * 12) if t < a + 2.4 else 0, izq=True)
    if t > b: pega(im, andad("baldomera", t, izq=False), 128 + 42 * min(1.4, t - b), 114) if t < b + 1.4 else pega(im, damita("baldomera", izq=False).resize((62, 74)), 187, 114)
    return im


son(ini(42), "pop"); [son(ini(42) + .5 + k * .24, "galope", .6) for k in range(9)]; son(cuando(42, "Baldomera"), "cerrojo", .6); [son(cuando(42, "Baldomera") + .1 + k * .2, "paso", .8) for k in range(7)]


def sala(t, ella="sentada", foco_=True):
    """La sala desde el escenario; ella: sentada | pie | None (silla vacía)."""
    im = palcos().copy(); r = random.Random(3)
    for k, (x, y) in enumerate(((34, 32), (62, 34), (274, 32), (304, 34), (-14, 128), (16, 130), (100, 128), (134, 130), (216, 128), (250, 130), (334, 128))): pega(im, cliente(k + 1, izq=x > 180).crop((0, 0, 56, (92 if y < 100 else 188) - y)), x, y - (abs(math.sin(t * 2.4 + k)) > .97))
    pega(im, silla(), 176, 42)
    if ella: y = 32 if ella == "sentada" else 20; pega(im, damita("baldomera", izq=ella == "vase").crop((0, 0, 62, 92 - y)), 168, y)
    baranda(im); baranda(im, 1); return luz(im, 194, 56, 62, "ink", 130) if foco_ else im


@lru_cache(None)
def silla(): c = capa(30, 46); d = lapiz(c); d.rounded_rectangle((3, 1, 24, 28), 6, fill=C["gold"]); d.rounded_rectangle((6, 4, 21, 26), 4, fill=C["red"]); d.rectangle((1, 26, 27, 32), fill=C["red"]); [d.rectangle((x, 32, x + 3, 44), fill=C["gold"]) for x in (3, 22)]; return contorno(c)


def notas(im, t, x, y, n=4):
    d = lapiz(im)
    for k in range(n): u = (t * .5 + k / n) % 1; xx, yy = x + 40 * math.sin(k * 2 + t) + k * 26, y - 60 * u; d.ellipse((xx, yy, xx + 5, yy + 4), fill=C["gold"]); d.line((xx + 5, yy + 2, xx + 5, yy - 9), fill=C["gold"]); d.line((xx + 5, yy - 9, xx + 9, yy - 6), fill=C["gold"])


def s_palco(t):
    im = sala(t); notas(im, t, 40, 176, 4); notas(im, t + .4, 260, 176, 4); entra(im, placa("FUNCIÓN DE TARDE", "ink", "gold"), t, cuando(43, "en la función"), 128, 112, 0, 90); return im


son(ini(43), "telon", .8); son(cuando(43, "en la función"), "pop")


def fuera(t, polvo=False):
    im = calle_teatro(t, "noche", 60); coche(im, 196, 92, 0); return im


def s_cochero(t): return fuera(t)


def s_fuga(t):
    a, b, c = cuando(45, "ella salió") - .05, cuando(45, "subió") - .1, cuando(45, "desapareció") - .1
    if t < a: im = sala(t); notas(im, t, 40, 176, 4); return im
    if t < b: q = t - a; im = sala(t, "vase" if q < .35 else None); entra(im, placa("¿?", "ink", "gold"), t, a + .4, 182, 14, 0, -40); return im
    q = t - b; im = fuera(t); v = 120 * max(0, t - c + .9) ** 2 if t > c - .9 else 0; x = -190 + 150 * sale(q, .5) + v
    coche(im, x, 108, int(t * 14) if q < .5 or v else 0, "blue", "sky", "m5"); pega(im, andad("baldomera", t, 12), 70 - 60 * sale(q - .1, .9), 114) if q < 1.0 else None
    if t > c: [humo(im, 40 + k * 44, 186, t - c - k * .1, .7) for k in range(4)]
    entra(im, placa("COCHE DE ALQUILER", "ink", "gold"), t, cuando(45, "alquiler") - .3, 12, 12, -170); return im


son(cuando(45, "ella salió"), "zas"); [son(cuando(45, "ella salió") + k * .14, "paso", .9) for k in range(6)]; son(cuando(45, "subió") + .8, "cerrojo", .7); [son(cuando(45, "alquiler") + k * .16, "galope", .8) for k in range(10)]; son(cuando(45, "desapareció"), "humo")


def s_espera(t):
    q = t - ini(46); im = cielo("noche").copy(); pega(im, casas(14, 520, 130, "noche"), -80, 60); d = lapiz(im); d.rectangle((0, 190, W, H), fill=C["coal"]); pega(im, farola(True), 40, 80); cara(im, "cochero", 132, 82, t, None, "pena" if q > 1.6 else "normal", 1 if int(t * .9) % 2 else -1, ojos=True if q > 2.4 else None); k = cl((q - .5) / 1.6)
    telarana(im, 214, 118, k * 1.2); d = lapiz(im); r = reloj(22, 5 + q * 2.4); pega(im, r, 286, 26)
    if q > 1.5: pega(im, paloma(int(t * 2) % 2), 176, 66 - 60 * (1 - sale(q - 1.5, .4)))
    return im


@lru_cache(None)
def paloma(k=0): c = capa(28, 22); d = lapiz(c); d.ellipse((4, 7, 21, 18), fill=C["grey"]); d.polygon([(5, 12), (0, 8), (0, 15)], fill=C["slate"]); d.ellipse((16, 2 + k, 24, 10 + k), fill=C["grey"]); d.polygon([(24, 5 + k), (27, 7 + k), (24, 8 + k)], fill=C["gold"]); d.point((20, 5 + k), fill=C["ink"]); d.arc((7, 8, 17, 16), 20, 160, fill=C["slate"], width=2); d.line((11, 18, 11, 20), fill=C["orange"]); d.line((15, 18, 15, 20), fill=C["orange"]); return contorno(c)


[son(ini(46) + k * .5, "tic") for k in range(6)]; son(ini(46) + 1.6, "gaviota", .3)


@lru_cache(None)
def factura():
    c = capa(182, 124); d = lapiz(c); d.rectangle((1, 1, 180, 122), fill=C["cream"]); d.rectangle((5, 5, 176, 118), outline=C["wine"], width=2); texto(c, 91, 13, "TEATRO DE LA ZARZUELA", 8, "wine", None, True); d.line((14, 27, 168, 27), fill=C["tan"]); texto(c, 16, 36, "3 DE DICIEMBRE", 8, "ink", None); texto(c, 16, 52, "UN PALCO", 8, "ink", None); [d.point((x, 58), fill=C["slate"]) for x in range(88, 160, 4)]; texto(c, 16, 76, "PAGADO:", 8, "ink", None); d.rectangle((82, 72, 98, 86), outline=C["ink"], width=2); return contorno(c)


def s_impago(t):
    im = pared("wine", "mag").copy(); b = cuando(47, "tampoco") - .05; pega(im, gira(factura(), 3), 96, 14 + 200 * (1 - sale(t - ini(47), .35))); c = cuando(47, "pagado") - .1; sella(im, "SIN PAGAR", t, c, 194, 116, "red", 9, 24); d = lapiz(im); h = sale(t - b, .4); pega(im, mano_abierta(), 296, 216 - 104 * h) ; return tiembla(im, t, c + .1)


@lru_cache(None)
def mano_abierta():
    c = capa(74, 90); d = lapiz(c); d.rectangle((24, 48, 54, 88), fill=C["red"]); d.rectangle((22, 46, 56, 54), fill=C["gold"]); d.ellipse((18, 22, 58, 50), fill=C["skin"]); [d.rounded_rectangle((x, y, x + 8, 34), 3, fill=C["skin"], outline=C["skin2"]) for x, y in ((20, 8), (30, 3), (40, 4), (50, 11))]; d.polygon([(20, 36), (6, 24), (3, 30), (18, 46)], fill=C["skin"]); d.arc((26, 28, 50, 46), 10, 120, fill=C["skin2"], width=2); return contorno(c)


son(ini(47), "papel"); son(cuando(47, "tampoco"), "pop"); son(cuando(47, "pagado") - .1, "sello", 1.6)
P += [(42, 0, s_domingo), (43, 0, s_palco), (44, 0, s_cochero), (45, 0, s_fuga), (46, 0, s_espera), (47, 0, s_impago)]


# ============ 8. EL LUNES ============
def s_lunes(t):
    q = t - ini(48); im = plaza(t, "gris", 72, puerta="cerrada"); a = ini(48) + .15; cola(im, t, 40, 116, 3, 26); an = 16 * math.exp(-q * 1.6) * math.sin(q * 9); s = gira(amplia(cartel_cerrado(), 2), an); pega(im, s, 194 - s.width // 2, 126 - s.height // 2 - 190 * (1 - rebote(t - a, .4))); entra(im, calendario("LUNES", "4 DIC", 92, 16), t, ini(48), 10, 30, -120); return tiembla(im, t, a + .15)


@lru_cache(None)
def cartel_cerrado(): c = capa(72, 40); d = lapiz(c); d.line([(16, 14), (36, 1), (56, 14)], fill=C["choco"], width=2); d.rectangle((1, 13, 70, 38), fill=C["wine"]); d.rectangle((4, 16, 67, 35), fill=C["cream"]); texto(c, 36, 22, "CERRADO", 8, "red", None, True); return contorno(c)


son(ini(48) + .3, "golpe", 1.5); son(ini(48) + .5, "llaves", .6)


def gentio(im, t, n, filas=((104, 0), (118, 12), (132, 4)), paso=22, salta=2.5, k0=0):
    """Multitud en varias filas; n personas en total, de atrás adelante."""
    r = random.Random(9); q = 0
    for f, (y, dx) in enumerate(filas):
        for k in range(19):
            if (k * 7 + f * 5) % 57 < n: j = k + f * 4 + k0; pega(im, cliente(j, "viva" if (j * 5 + f) % 4 == 0 else "pie", izq=(k * 3 + f) % 2 == 0), -24 + dx + k * paso, y - salta * abs(math.sin(t * 6 + j * 1.3)))


def s_multitud(t):
    im = plaza(t, "gris", 72, puerta="cerrada"); q = t - ini(49); n = int(57 * cl(q / 4.2)); gentio(im, t, n); entra(im, reloj(24, 16), t, cuando(49, "a las cuatro") - .1, 14, 12, -80); c = cuando(49, "más de diez") - .1
    if t > c: k = sale(t - c, .7); texto(im, 224, 14, "+" + miles(10000 * k), 24, "gold", centro=True, sombra="wine"); texto(im, 224, 42, "PERSONAS", 8, "white", centro=True)
    return im


[son(ini(49) + k * .3, "paso", .9) for k in range(18)]; son(cuando(49, "a las cuatro"), "campana"); son(cuando(49, "más de diez"), "viva", .9)


def s_gritos(t):
    b = cuando(50, "Algunos") - .1
    if t < b:
        im = plaza(t, "gris", 72, puerta="cerrada"); gentio(im, t, 57, salta=6); r = [("¡MI DINERO!", 12, 40, "Había gritos"), ("¡FIII!", 176, 58, "silbidos"), ("¡AY!", 306, 48, "desmayos")]
        for s, x, y, w in r: dice(im, x + (int(t * 16) % 2), y, [s], 20) if t > cuando(50, w) - .1 else None
        return im
    im = plaza(t, "noche", 210, puerta="cerrada"); q = t - b; d = lapiz(im); d.rectangle((150, 160, 236, 170), fill=C["slate"], outline=C["ink"]); d.rectangle((140, 170, 246, 182), fill=C["coal"], outline=C["ink"]); pega(im, damita("clienta", "sentada"), 164, 97); s = saca().transpose(Image.FLIP_TOP_BOTTOM).resize((20, 22), Image.NEAREST); pega(im, s, 210, 126); return luz(im, 196, 134, 90, "ink", 90)


son(cuando(50, "Había"), "viva", 1.0); son(cuando(50, "silbidos"), "pito", .9); son(cuando(50, "desmayos"), "golpe", .8)


def s_paran(t):
    q = t - ini(51); im = plaza(t, "gris", 250, teatro=True, puerta="cerrada"); a, b = ini(51) + .9, cuando(51, "por si") - .1; x = 260 - 210 * sale(q, .9); coche(im, x, 104, int(t * 14) if q < .8 else 0, "green", "mint", "m5", izq=True)
    for k in range(5): xx = (8, 34, 60, 250, 280)[k]; e = sale(q - .5 - k * .1, .4); pega(im, cliente(k + 2, "viva" if k % 2 else "senala" if (k + 2) % 9 not in (1, 4, 7) else "viva", izq=k > 2), xx + (-160 if k < 3 else 160) * (1 - e), 118 - 3 * abs(math.sin(t * 9 + k)))
    if t > b:
        d = lapiz(im); e = sale(t - b, .25); w, h = int(150 * e), int(128 * e); x0, y0 = 290 - w // 2, 76 - h // 2; d.rectangle((x0 - 4, y0 - 4, x0 + w + 4, y0 + h + 4), fill=C["ink"]); d.rectangle((x0, y0, x0 + w, y0 + h), fill=C["gold"])
        if e > .95: v = Image.new("RGBA", (150, 128), C["dusk"]); r = retrato("ministro", 0, parpadeo(t), -1 if int(t * 3) % 2 else 1, "susto"); pega(v, r, 15, 14); im.paste(v, (x0, y0)); dice(im, 196, 6, ["¿YO?"], 30, t=16)
    return im


[son(ini(51) + k * .16, "galope", .7) for k in range(6)]; son(ini(51) + .9, "golpe", .8); son(cuando(51, "por si"), "cerrojo"); son(cuando(51, "por si") + .3, "pop")


def polilla(im, x, y, t):
    d = lapiz(im); a = 7 if int(t * 14) % 2 else 2; d.polygon([(x, y), (x - 9, y - a), (x - 7, y + 4)], fill=C["grey"], outline=C["ink"]); d.polygon([(x, y), (x + 9, y - a), (x + 7, y + 4)], fill=C["grey"], outline=C["ink"]); d.line((x, y - 3, x, y + 4), fill=C["ink"], width=2)


def s_179(t):
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); [d.line((x, 0, x, 160), fill=C["navy"]) for x in range(0, W, 24)]; d.rectangle((0, 160, W, H), fill=C["choco"]); b = cuando(52, "aparecieron") - .2; pega(im, caja_fuerte(int(t > b)), 60, 44); q = t - b
    if q > 0:
        [pega(im, moneda(5), 86 + k * 12, 142 - 10) for k in range(3)]; u = min(q, 4); polilla(im, 116 + 50 * u + 12 * math.sin(t * 5), 92 - 26 * u + 10 * math.sin(t * 7), t)
        if t > cuando(52, "ciento") - .1: texto(im, 286, 74, "179", 48, "gold", centro=True, sombra="wine"); texto(im, 290, 132, "REALES", 16, "white", centro=True, sombra="ink")
    return im


son(cuando(52, "aparecieron") - .4, "llaves"); son(cuando(52, "aparecieron") - .2, "cerrojo", 1.2); son(cuando(52, "ciento"), "moneda", .7)


def s_saturnino(t):
    im = pared("navy", "blue").copy(); b = cuando(53, "Se llamaba") - .1; cara(im, "saturnino", 44, 82 + 134 * (1 - sale(t - ini(53), .35)), t, None, "pillo" if t > b else "normal", 1 if t < b else 0, guino=t > fin(53) - .3); c = capa(166, 92); d = lapiz(c); d.rectangle((0, 0, 164, 90), fill=C["ink"], outline=C["gold"]); texto(c, 82, 10, "SATURNINO" if t > b else "¿?", 16, "gold", centro=True)
    for k, (s, v, col) in enumerate((("LETRA", 8, "sky"), ("LEALTAD", 2, "mint"), ("OLFATO", 10, "gold"))): barra(c, 10, 38 + k * 16, s, min(v, int(max(0, t - cuando(53, "su secretario") - k * .25) * 12)), col, 10, 80)
    entra(im, c, t, cuando(53, "su secretario") - .2, 200, 34, 200); entra(im, placa("EL SECRETARIO", "ink", "gold"), t, cuando(53, "su secretario"), 222, 134, 200); return im


son(ini(53), "zas"); [son(cuando(53, "su secretario") + k * .1, "bip", .5) for k in range(9)]; son(cuando(53, "Se llamaba"), "pop"); son(fin(53) - .3, "brillo", .6)


def s_intuicion(t):
    b = cuando(54, "Hay gente") - .05
    if t < b:
        im = plaza(t, "noche", 72); q = t - ini(54); entra(im, calendario("SÁBADO", "2 DIC", 92, 16), t, ini(54), 10, 12, -120); x = 180 + 26 * q; pega(im, figura("saturnino", "anda", int(t * 4) % 4), x, 116 - 3 * abs(math.sin(t * 6))); pega(im, saca(), x + 22, 134 - 3 * abs(math.sin(t * 6))); entra(im, placa("10.000 DUROS", "ink", "gold", t=16), t, cuando(54, "diez mil"), 176, 18, 210); return im
    im = giro(t, "dusk", "ink"); cara(im, "saturnino", 132, 10, t, None, "pillo", 0, guino=t > b + 1.4); d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["wine"], outline=C["ink"]); d.ellipse((160, 112, 224, 176), fill=C["sky"], outline=C["ink"], width=2); d.ellipse((168, 120, 190, 142), fill=C["ice"]); d.polygon([(160, 184), (170, 168), (214, 168), (224, 184)], fill=C["gold"], outline=C["ink"]); pega(im, cartel_cerrado().resize((44, 25), Image.NEAREST), 171, 136); [destello(im, x, y, t + x) for x, y in ((150, 120), (238, 128), (228, 168))]; return im


son(ini(54), "pop"); [son(ini(54) + .3 + k * .42, "paso", .5) for k in range(9)]; son(cuando(54, "diez mil"), "moneda", 1.2); son(cuando(54, "Hay gente"), "brillo")


def s_manana(t):
    b = cuando(55, "Aquel") - .05
    if t < b: return s_larra_vuelta(t)
    im = plaza(t, "gris", 72, puerta="cerrada"); q = t - b; n = int(57 * cl(q / 1.3)); pega(im, cartel_manana(2), 96, -4); gentio(im, t, n, ((116, 0), (128, 12), (140, 4)), salta=1.5); return im


def s_larra_vuelta(t):
    im = pared("pine", "green").copy(); c = cuando(55, "«Vuelva") - .05; pega(im, marco(retrato("larra", 0, parpadeo(t), 1 if t > c else 0, "pillo" if t > c else "normal"), 126, 112, "wine"), 30, 12); pega(im, placa("LARRA PADRE", "ink", "gold"), 50, 142)
    if t > c: an = 14 * math.exp(-(t - c) * 1.6) * math.sin((t - c) * 8); s = gira(cartel_manana(2), an); pega(im, s, 276 - s.width // 2, 70 - s.height // 2)
    return im


son(cuando(55, "«Vuelva"), "zas"); [son(cuando(55, "Aquel") + k * .12, "paso", 1.0) for k in range(14)]
P += [(48, 0, s_lunes), (49, 0, s_multitud), (50, 0, s_gritos), (51, 0, s_paran), (52, 0, s_179), (53, 0, s_saturnino), (54, 0, s_intuicion), (55, 0, s_manana)]


# ============ 9. MADAME VARELA ============
def mesa_jardin(im, x, y):
    d = lapiz(im); d.ellipse((x, y, x + 52, y + 10), fill=C["white"], outline=C["ink"]); d.rectangle((x + 24, y + 9, x + 28, y + 34), fill=C["slate"]); d.line((x + 12, y + 36, x + 40, y + 36), fill=C["ink"], width=3); d.rectangle((x + 20, y - 7, x + 30, y + 3), fill=C["sky"], outline=C["ink"]); d.polygon([(x + 34, y + 3), (x + 46, y - 1), (x + 48, y + 3)], fill=C["sand"])


def s_auteuil(t):
    im = auteuil().copy(); entra(im, calendario("JULIO", "1878", 84, 16), t, cuando(56, "en julio") - .1, 12, 10, -110); pega(im, damita("varela", "sentada"), 110, 112); mesa_jardin(im, 146, 148); d = lapiz(im); q = t - ini(56); [d.arc((168 + 3 * math.sin(t * 3 + k), 126 - k * 6 - (t * 8) % 6, 176 + 3 * math.sin(t * 3 + k), 134 - k * 6 - (t * 8) % 6), 200, 340, fill=C["white"]) for k in range(2)]
    entra(im, placa("AUTEUIL", "ink", "gold"), t, cuando(56, "Auteuil"), 118, 24, 0, -60)
    if t > cuando(56, "madame") - .1: entra(im, placa("MADAME VARELA", "white", "blue"), t, cuando(56, "madame") - .1, 78, 92, -200)
    return im


son(cuando(56, "en julio"), "pop"); son(cuando(56, "Auteuil"), "pop"); son(cuando(56, "madame"), "brillo", .8)


def s_niega(t):
    b, c = cuando(57, "Y luego") - .05, cuando(57, "«Pues") - .05
    if t < c:
        im = auteuil().copy(); cara(im, "varela", 40, 82, t, None, "firme" if t < b else "pena", 1, ojos=True if t > b else None); pega(im, figura("guardia", izq=True), 262, 112); pega(im, figura("m2", izq=True), 300, 112); dice(im, 128, 74, ["¿YO? NO."], 14, t=16) if t < b else None; return im
    im = giro(t, "dusk", "ink", 5); q = t - c; cara(im, "baldomera", 132, 82, t, 57, "firme", 0)
    if q < 1.6: h = dama("varela").crop((0, 0, 120, 34)); pega(im, gira(h, 60 * q), 132 + 130 * q, 82 - 100 * q + 160 * q * q)
    return im


son(ini(57), "pop"); son(cuando(57, "«Pues") - .05, "zas")


def s_arrastrada(t): im = giro(t, "dusk", "ink", 5); cara(im, "baldomera", 132, 82, t, 58, "pena", 0); return im


def s_trae(t):
    a, b = cuando(59, "Declaró") - .05, cuando(59, "Unos") - .05
    if t < a: q = t - ini(59); im = cielo_dia().copy(); pega(im, montes(9, "dusk", None, (40, 84)), -t * 10 % 200 - 220, 60); pega(im, follaje(6, 800, 60, "green", "mint", 16), -((t * 90) % 380), 130); suelo(im, 186, "tan", "brown"); d = lapiz(im); d.line((0, 184, W, 184), fill=C["slate"], width=3); pega(im, tren_madrid(), -330 + 420 * cl(q / 1.4), 124 + int(t * 14) % 2); [humo(im, -20 + 420 * cl(q / 1.4) - k * 20, 116 - k * 5, (t * 1.2 + k * .3) % .6) for k in range(3)]; entra(im, placa("A MADRID", "ink", "gold", t=16), t, ini(59) + .2, 14, 14, -170); return im
    im = tribunal().copy(); cara(im, "baldomera", 34, 82, t, None, "normal", 1); pega(im, amplia(saca(), 2), 226, 92); entra(im, placa("10.000 O 12.000 DUROS", "ink", "gold"), t, cuando(59, "diez o doce"), 182, 26, 210)
    if t > b: texto(im, 268, 56, "200.000", 16, "gold", centro=True, sombra="ink"); texto(im, 268, 78, "REALES", 8, "white", centro=True)
    return im


@lru_cache(None)
def tren_madrid(): im = tren().copy(); d = lapiz(im); d.rectangle((172, 19, 184, 33), fill=C["cream"]); d.rectangle((174, 24, 181, 31), fill=C["skin"]); d.rectangle((172, 19, 183, 24), fill=C["ink"]); d.rectangle((175, 17, 180, 20), fill=C["gold"]); return im


[son(ini(59) + k * .26, "tren", .5) for k in range(4)]; son(ini(59), "silbato", .7); son(cuando(59, "Declaró"), "maza", .7); son(cuando(59, "diez o doce"), "moneda"); son(cuando(59, "Unos"), "tecla")


@lru_cache(None)
def montana(sombra=False):
    c = capa(76, 88); r = random.Random(3)
    for f in range(12):
        for k in range(12 - f): pega(c, moneda(5), 2 + k * 5 + f * 2.6, 76 - f * 6)
    return silueta(c, "slate", "grey") if sombra else c


def s_balanza(t):
    im = tribunal().copy(); a = cuando(60, "faltaban") - .1; b = cuando(60, "más de") - .1; k = sale(t - a, .5) * .75 if t > a else -.3; m = montana(True); balanza(im, 192, 46, k, (saca("200"),), (m,) if t > a else (), .92); texto(im, 74, 16, "DECLARÓ", 8, "white", centro=True)
    if t > a: texto(im, 310, 16, "FALTAN", 8, "white", centro=True)
    if t > b: texto(im, 306, 30, "17.617.802", 8, "gold", centro=True)
    return tiembla(im, t, a + .4, 3)


son(cuando(60, "faltaban"), "golpe", 1.2); son(cuando(60, "más de"), "bip")


def s_supremo(t):
    b = cuando(61, "Hasta") - .05
    if t < b: im = giro(t, "slate", "ink"); presentador(im, 132, 82, t, 61, "normal", 0); [texto(im, 70 + k * 122, 40 + 4 * math.sin(t * 5 + k), "?", 32, "gold", centro=True, sombra="wine") for k in range(3)]; return im
    im = tribunal().copy(); [cara(im, "juez", 18 + k * 114, 28 if k == 1 else 34, t, None, "normal", (1, 0, -1)[k]) for k in range(3)]; estrado(im, 192, 372, 142); c = cuando(61, "imposible") - .1; entra(im, placa("TRIBUNAL SUPREMO", "ink", "gold"), t, b + .1, 126, 6, 0, -40); sella(im, "IMPOSIBLE SABERLO", t, c, 192, 152, "red", 3, 16); return tiembla(im, t, c + .1)


son(ini(61), "pop"); son(cuando(61, "Hasta"), "maza"); son(cuando(61, "imposible") - .1, "sello", 1.5)


def s_carcel(t):
    im = celda().copy(); cara(im, "baldomera", 132, 82, t, None, "pena", 0); a = ini(62) + .15; r = capa(); rejas(r, 1, 30); pega(im, r, 0, -H * (1 - rebote(t - a, .45))); entra(im, placa("6 AÑOS", "white", "red", t=24), t, cuando(62, "seis") - .1, 20, 24, -220); return tiembla(im, t, a + .2)


son(ini(62) + .3, "cerrojo", 1.6); son(cuando(62, "seis"), "maza")
P += [(56, 0, s_auteuil), (57, 0, s_niega), (58, 0, s_arrastrada), (59, 0, s_trae), (60, 0, s_balanza), (61, 0, s_supremo), (62, 0, s_carcel)]


# ============ 10. EL DETALLE ============
def s_encaja(t):
    im = escritorio().copy(); llama(im, 28, 14, t); q = t - ini(63); [entra(im, sorpresa(n), t, ini(63) + .1 + k * .12, 20 + k * 118, 62, 0, 170) for k, n in enumerate((1, 2, 3))]; x = -60 + 330 * cl(q / 1.7); pega(im, amplia(lupa(16), 2), x, 66 + 10 * math.sin(t * 4)); return im


[son(ini(63) + .1 + k * .12, "zas", .7) for k in range(3)]


@lru_cache(None)
def munich():
    im = degradado([(0, "blue"), (70, "sky"), (150, "ice")]); pega(im, montes(5, "slate", "white", (40, 70)), -80, 20); pega(im, tejados(41, 440, 80, 0, "orange", "wine", "cream", alt=(20, 40)), -20, 96); d = lapiz(im)
    for x in (56, 96): d.rectangle((x, 40, x + 24, 170), fill=C["tan"], outline=C["ink"]); d.rectangle((x + 16, 41, x + 23, 169), fill=C["brown"]); d.pieslice((x - 1, 20, x + 25, 60), 180, 360, fill=C["mint"], outline=C["ink"]); d.ellipse((x + 8, 14, x + 16, 24), fill=C["mint"], outline=C["ink"]); d.line((x + 12, 6, x + 12, 15), fill=C["gold"]); [d.rectangle((x + 8, y, x + 13, y + 14), fill=C["ink"]) for y in (58, 88, 118)]
    d.rectangle((40, 112, 136, 172), fill=C["tan"], outline=C["ink"]); d.polygon([(36, 112), (52, 92), (124, 92), (140, 112)], fill=C["wine"], outline=C["ink"]); [d.rectangle((x, 124, x + 8, 150), fill=C["ink"]) for x in (52, 74, 96, 118)]; suelo(im, 172, "slate", "coal"); return im


def s_adele(t):
    a = cuando(64, "En 1869") - .05
    if t < a: im = giro(t, "wine", "ink"); pega(im, marco(dama("baldomera", 0, parpadeo(t), 0, "pena"), 126, 112, "blue"), 122, 24); sella(im, "NO FUE LA PRIMERA", t, cuando(64, "no fue") - .05, 192, 100, "red", 6, 16); entra(im, placa("1", "ink", "gold", t=16), t, ini(64), 12, 12, -40); return im
    im = munich().copy(); b = cuando(64, "Adele") - .1; cara(im, "adele", 236, 82 + 134 * (1 - sale(t - cuando(64, "una actriz") + .1, .35)), t, None, "pillo", 0); entra(im, calendario("MÚNICH", "1869", 84, 16), t, a, 12, 96, -110); entra(im, placa("ADELE SPITZEDER", "ink", "gold"), t, b, 226, 56, 200); entra(im, placa("ACTRIZ", "white", "wine"), t, cuando(64, "una actriz"), 226, 34, 200); return im


son(ini(64), "pop"); son(cuando(64, "no fue") - .05, "sello", 1.4); son(cuando(64, "En 1869"), "zas"); son(cuando(64, "una actriz"), "pop"); son(cuando(64, "Adele"), "brillo", .7)


ANOS = ((1869, 60, "MÚNICH"), (1876, 104, "MADRID"), (1920, 336, "BOSTON"))


def linea_anos(im, t, T):
    d = lapiz(im); d.rectangle((24, 150, 360, 154), fill=C["gold"], outline=C["ink"]); [d.line((60 + (y - 1869) * 5.41, 146, 60 + (y - 1869) * 5.41, 158), fill=C["sand"]) for y in range(1870, 1921, 10)]
    for (y, x, s), a in zip(ANOS, T):
        if t > a: e = rebote(t - a, .4); pega(im, pin(("mint", "red", "sky")[(y > 1870) + (y > 1900)]), x - 8, 128 - 60 * (1 - e)); texto(im, x, 162, str(y), 8, "white", centro=True)


def s_diez(t):
    im = pared("navy", "blue").copy(); a, b = ini(65), cuando(65, "Siete") - .05; m = cuando(65, "que Bal") - .1; pega(im, marco(dama("adele", 0, parpadeo(t), 0, "pillo").resize((84, 98), Image.NEAREST), 86, 84, "green"), 20, 16); texto(im, 176, 34, "10 %", 24, "mint", centro=True, sombra="ink") if t > cuando(65, "diez") - .1 else None; texto(im, 176, 64, "AL MES", 8, "white", centro=True) if t > cuando(65, "al mes") - .1 else None
    if t > b: e = rebote(t - b, .5); pega(im, marco(dama("baldomera", 0, parpadeo(t), -1, "normal").resize((84, 98), Image.NEAREST), 86, 84, "blue"), 232, 16 - 130 * (1 - e)); linea_anos(im, t, (b, m)); texto(im, 82, 116, "7 AÑOS", 8, "gold", centro=True) if t > m + .3 else None
    return im


son(cuando(65, "diez") - .1, "moneda"); son(cuando(65, "Siete"), "golpe", .7); son(cuando(65, "Siete") + .1, "pop"); son(cuando(65, "que Bal"), "pop")


def s_ponzi(t):
    im = pared("navy", "blue").copy(); a, b = cuando(66, "que Ponzi") - .1, cuando(66, "que es quien") - .05; linea_anos(im, t, (0, 0, a))
    if t < b:
        pega(im, marco(dama("adele", 0, parpadeo(t), 1, "normal").resize((60, 70), Image.NEAREST), 62, 60, "green"), 22, 42)
        if t > a: pega(im, marco(retrato("ponzi", 0, parpadeo(t), 0, "pillo"), 112, 104, "wine"), 252, 6 - 130 * (1 - rebote(t - a, .5)))
        entra(im, placa("50 AÑOS", "ink", "gold", t=16), t, ini(66) + .15, 114, 76, 0, -110); return im
    im = giro(t, "wine", "ink"); piramide(im, 118, 14, 8, 0, 15, 17); cara(im, "ponzi", 246, 82, t, None, "pillo", -1); sella(im, "PONZI", t, cuando(66, "el nombre") - .1, 118, 96, "red", 8, 24); return im


son(ini(66) + .15, "zas"); son(cuando(66, "que Ponzi"), "golpe", .7); son(cuando(66, "el nombre") - .1, "sello", 1.4)


@lru_cache(None)
def libro22(col): return libro(["", "22", "MILLONES"], col, 78, 74)


def s_22(t):
    b = cuando(67, "Se repite") - .05; im = giro(t, "navy", "ink"); entra(im, placa("2", "ink", "gold", t=16), t, ini(67), 12, 12, -40) if t < b else None
    if t < b: texto(im, 192, 78, "LA CIFRA", 32, "gold", centro=True, sombra="wine"); return im
    for k in range(9):
        a = b + .1 + k * .28; x, y = 14 + (k % 4) * 92 + (k // 4) * 20, 24 + (k // 4) * 42
        if t > a: e = sale(t - a, .2); pega(im, gira(libro22(("wine", "pine", "blue", "choco")[k % 4]), (k * 37) % 17 - 8), x, y - 110 * (1 - e))
    return im


son(ini(67), "golpe"); [son(cuando(67, "Se repite") + .1 + k * .28, "papel", .9) for k in range(9)]


def s_sincomprobar(t):
    im = escritorio(False).copy(); p = periodico(["22", "MILLONES"], 190, 160); pega(im, p, 60, 14); d = lapiz(im); texto(im, 156, 138, "SIN COMPROBAR", 8, "wine", None, True); b = cuando(68, "avisaba") - .1; q = sale(t - b, .5); cx, cy = 320 - 164 * q, 60 + 82 * q; r = 46
    if t > b + .2: v = Image.new("RGBA", (2 * r, 2 * r), C["cream"]); [lapiz(v).line((4, y, 88, y), fill=C["grey"], width=2) for y in (12, 20, 72, 80)]; texto(v, r + 1, 32, "SIN", 16, "red", None, True); texto(v, r + 1, 53, "COMPROBAR", 8, "red", None, True); m = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255); im.paste(v, (int(cx - r), int(cy - r)), m)
    d = lapiz(im); d.line((cx + r * .7, cy + r * .7, cx + r * 1.4, cy + r * 1.4), fill=C["ink"], width=14); d.line((cx + r * .7, cy + r * .7, cx + r * 1.4, cy + r * 1.4), fill=C["brown"], width=10); d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=C["ink"], width=8); d.ellipse((cx - r + 1, cy - r + 1, cx + r - 1, cy + r - 1), outline=C["gold"], width=5); return im


son(ini(68), "papel"); son(cuando(68, "avisaba"), "zas"); son(cuando(68, "comprobada"), "brillo", .8)


def s_citados(t):
    b, c = cuando(69, "La Caja") - .05, cuando(69, "El juez") - .05
    if t < b: im = giro(t, "dusk", "ink"); presentador(im, 132, 82, t, 69, "pillo", 0); entra(im, placa("3", "ink", "gold", t=16), t, ini(69), 12, 12, -40); entra(im, placa("LO MÁS RARO", "white", "wine", t=16), t, cuando(69, "lo más"), 104, 30, 0, -70); return im
    if t < c: im = plaza(t, "dia", 72); gentio(im, t, 57, salta=1.5); k = sale(t - cuando(69, "unos") + .1, .6) if t > cuando(69, "unos") - .1 else 0; texto(im, 192, 14, miles(5000 * k), 32, "gold", centro=True, sombra="wine") if k else None; texto(im, 192, 52, "CLIENTES", 8, "white", centro=True) if k else None; return im
    im = despacho_juez().copy(); cara(im, "juez", 132, 26, t, None, "firme", 0); estrado(im, 192, 220, 138); m = maza(-30 + 40 * abs(math.sin((t - c) * 6)) if t < c + 1 else 10); pega(im, m, 262, 76); dice(im, 14, 26, ["¡QUE PASEN", "TODOS!"], 96); return im


son(ini(69), "pop"); son(cuando(69, "lo más"), "zas"); son(cuando(69, "unos"), "viva", .8); [son(cuando(69, "El juez") + k * .5, "maza", 1.1) for k in range(2)]


@lru_cache(None)
def sala_vacia():
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); [d.rectangle((x, 0, x + 40, 54), fill=C["brown"], outline=C["ink"]) for x in range(0, W, 44)]; d.rectangle((0, 54, W, 58), fill=C["gold"]); d.rectangle((0, 58, W, H), fill=C["tan"])
    for j in range(6):
        for k in range(9): y = 70 + j * 22; d.rectangle((8 + k * 42, y, 40 + k * 42, y + 5), fill=C["brown"], outline=C["ink"]); d.line((12 + k * 42, y + 6, 12 + k * 42, y + 12), fill=C["ink"]); d.line((36 + k * 42, y + 6, 36 + k * 42, y + 12), fill=C["ink"])
    return im


def s_55(t):
    im = sala_vacia().copy(); r = random.Random(5)
    for k in range(55): x, y = 6 + (k % 11) * 12, 64 + (k // 11) * 19; pega(im, monigote(*COL[r.randrange(6)]), x, y - (abs(math.sin(t * 3 + k)) > .98))
    c = cuando(70, "cincuenta") - .1
    if t > c: texto(im, 268, 84, "55", 48, "gold", centro=True, sombra="wine")
    if t > fin(70) + .25: dice(im, 226, 150, ["CRI, CRI"], 14)
    return im


son(cuando(70, "cincuenta"), "golpe", .8); [son(fin(70) + .3 + k * .32, "tic", .8) for k in range(4)]


def s_demas(t):
    a, b = cuando(71, "Muchos") - .05, cuando(71, "Y se contó") - .05
    if t < a: im = giro(t, "slate", "ink"); presentador(im, 132, 82, t, 71, "normal", -1 if int(t * 3) % 2 else 1); return im
    if t < b:
        im = finca().copy(); q = t - a
        for k in range(12): x, y = vent(k); d = lapiz(im); d.rectangle((x, y, x + 46, y + 44), fill=C["gold"]); pega(im, cliente(k).crop((8, 0, 50, 42)), x + 2, y + 3); pega(im, moneda(5, math.cos(t * 6 + k)), x + 32, y + 18 - 5 * abs(math.sin(t * 5 + k))); d = lapiz(im); d.rectangle((x, y, x + 46, y + 44), outline=C["choco"], width=2); [d.line((xx, y + 34, xx, y + 44), fill=C["ink"]) for xx in range(x + 2, x + 46, 5)]; d.line((x + 1, y + 34, x + 45, y + 34), fill=C["ink"], width=2)
        dice(im, 118, 2, ["YO YA COBRÉ"], 20) if q > .5 else None; return im
    im = escritorio().copy(); q = t - b
    for k in range(5):
        if q > k * .22: pega(im, gira(instancia(24), (k * 23) % 13 - 6), 40 + k * 18, 6 + 190 * (1 - sale(q - k * .22, .3)))
    entra(im, placa("A SU FAVOR", "white", "green", t=16), t, cuando(71, "a su favor") - .1, 200, 128, 200); return im


son(cuando(71, "Muchos"), "zas"); [son(cuando(71, "Muchos") + .1 + k * .2, "moneda", .6) for k in range(6)]; [son(cuando(71, "Y se contó") + k * .22, "papel") for k in range(5)]; son(cuando(71, "a su favor"), "sello")


def s_camelos(t):
    a, b = cuando(72, "«una") - .1, cuando(72, "Presumían") - .05
    if t < b:
        im = pared("mag", "blush").copy(); pega(im, gira(periodico(["LA MODA"], 116, 132, dama("clienta").resize((54, 63), Image.NEAREST)), 5), 14, 10 + 180 * (1 - sale(t - ini(72), .35)))
        if t > a: [texto(im, 260, 40 + k * 28, s, 16, "white" if k < 2 else "gold", centro=True, sombra="ink") for k, (s, w) in enumerate((("SOCIEDAD", "sociedad"), ("DE CAMELOS", "de camelos"), ("MUTUOS", "mutuos"))) if t > cuando(72, w) - .1]
        return im
    im = giro(t, "green", "pine"); q = t - b
    for k, (s, x) in enumerate((("bombin", 6), ("clienta", 132), ("cochero", 258))): cara(im, s, x, 82, t, gesto="pillo", mira=0, guino=(q * 1.6 + k * .33) % 1 < .5)
    dice(im, 96, 16, ["YO YA LO SABÍA"], 96, t=16); return im


son(ini(72), "papel"); [son(cuando(72, w) - .1, "tecla", 1.1) for w in ("sociedad", "de camelos", "mutuos")]; son(cuando(72, "Presumían"), "zas"); [son(cuando(72, "Presumían") + .3 + k * .4, "brillo", .5) for k in range(4)]


def s_salir(t):
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.line((x, 0, x, 178), fill=C["choco"]) for x in range(0, W, 20)]; d.rectangle((0, 178, W, H), fill=C["choco"]); d.rectangle((316, 70, 364, 178), fill=C["ink"]); d.rectangle((320, 74, 360, 178), fill=C["cream"]); pega(im, placa("SALIDA", "white", "green"), 312, 52); q = t - ini(73); c = cuando(73, "antes") - .1; m = cl((t - ini(73)) / max(.1, c - ini(73)))
    for k in range(11): x = 36 + k * 19 + (252 - k * 11 - 24) * m * (.55 + .045 * k); y = 106 - 4 * abs(math.sin(t * 9 + k)); pega(im, cliente(k, "anda", int(t * 11 + k) % 4), min(x, 296 - (10 - k) * 7), y)
    [dice(im, x, y, ["YO SALGO ANTES"], 40, pensar=True) for x, y, dt in ((24, 26, .4), (176, 10, .9), (96, 56, 1.4)) if q > dt]; return tiembla(im, t, c)


[son(ini(73) + k * .15, "paso", .9) for k in range(16)]; [son(ini(73) + .4 + k * .5, "pop", .8) for k in range(3)]; son(cuando(73, "antes"), "golpe", 1.2)
P += [(63, 0, s_encaja), (64, 0, s_adele), (65, 0, s_diez), (66, 0, s_ponzi), (67, 0, s_22), (68, 0, s_sincomprobar), (69, 0, s_citados), (70, 0, s_55), (71, 0, s_demas), (72, 0, s_camelos), (73, 0, s_salir)]


# ============ 11. EL PERMISO ============
def s_queda(t):
    im = celda().copy(); r = capa(); rejas(r, 1, 30); pega(im, r, 0, 0); d = lapiz(im); d.rectangle((0, 92, W, 124), fill=C["slate"], outline=C["ink"], width=2); d.line((0, 95, W, 95), fill=C["grey"]); s = gira(amplia(candado(), 4), 5 * math.sin(t * 5)); pega(im, s, 192 - s.width // 2, 62); return im


son(ini(74), "llaves", 1.1)


@lru_cache(None)
def recurso(k=1.0):
    c = pergamino([("RECURSO", "wine"), ("AL TRIBUNAL", "ink"), ("SUPREMO", "ink")], 150, 124); d = lapiz(c); [d.line((22, y, 128 - y % 17, y), fill=C["grey"]) for y in range(64, 96, 6)]; return c


def s_recurso(t):
    im = escritorio().copy(); llama(im, 28, 14, t); b = cuando(75, "Y al final") - .05; q = t - ini(75)
    if t < b: x = 90 + 40 * cl(q / 1.6); pega(im, recurso(), x, 22); pega(im, pluma_(), x + 70 + 30 * math.sin(t * 9), 72); cara(im, "baldomera", 258, 82, t, None, "firme", -1); return im
    k = cl((t - b - .2) / .7); pega(im, gira(recurso(), -25 * k), 130, 22 + 230 * k * k); cara(im, "baldomera", 258, 82, t, None, "pena", 0); sella(im, "SE RETIRA", t, cuando(75, "se retiró") - .1, 130, 92, "red", 7, 24); return im


[son(ini(75) + .1 + k * .3, "pluma", .8) for k in range(5)]; son(cuando(75, "Y al final"), "caida", .6); son(cuando(75, "se retiró") - .1, "sello", 1.4)


def grieta(im, x, y, k):
    P = [(0, 0), (5, 12), (-3, 22), (6, 36), (0, 48), (8, 62), (2, 78)]; n = max(2, int(len(P) * k) + 1); d = lapiz(im); Q = [(x + a, y + b) for a, b in P[:n]]; d.line(Q, fill=C["gold"], width=6); d.line(Q, fill=C["cream"], width=3); [d.line((x + a, y + b, x + a + s * 12, y + b + 7), fill=C["gold"], width=2) for (a, b), s in list(zip(P, (1, -1, 1, -1, 1, -1)))[1:n]]


def s_abogado(t):
    a, b = cuando(76, "condenado") - .1, cuando(76, "Y su abogado") - .05
    if t < b:
        im = pared("navy", "blue").copy(); cara(im, "saturnino", 44, 82, t, None, "firme", 1); pega(im, recurso(), 200, 20 + 190 * (1 - sale(t - ini(76), .35))); entra(im, placa("CÓMPLICE", "white", "red", t=16), t, a, 16, 30, -190); return im
    im = tribunal().copy(); e = cuando(76, "una grieta") - .1; k = cl((t - e) / .5); cara(im, "abogado", 20, 82, t, None, "pillo" if t > e else "normal", 1); pega(im, amplia(libro(["LA LEY"], "red", 72, 72), 2), 180, 26); grieta(im, 262, 78, k) if t > e else None; x = 300 - 60 * sale(t - b - .3, .8); pega(im, amplia(lupa(16), 2), x + 4 * math.sin(t * 3), 78) if t < e else None; return tiembla(im, t, e + .1, 3)


son(ini(76), "papel"); son(cuando(76, "condenado"), "maza", .8); son(cuando(76, "Y su abogado"), "zas"); son(cuando(76, "una grieta"), "golpe", 1.0); son(cuando(76, "una grieta") + .2, "brillo")


@lru_cache(None)
def boda(): c = capa(124, 92); [pega(c, sp, x, 18) for sp, x in ((damita("baldomera"), 14), (figura("medico", izq=True), 58))]; return c


@lru_cache(None)
def anillo(k): c = capa(70, 84); d = lapiz(c); w = max(3, int(30 * abs(k))); d.ellipse((35 - w, 22, 35 + w, 82), outline=C["gold"], width=min(8, w)); d.arc((35 - w, 22, 35 + w, 82), 200, 280, fill=C["cream"], width=2); d.polygon([(35, 26), (24, 12), (29, 4), (41, 4), (46, 12)], fill=C["ice"], outline=C["sky"]); return contorno(c)


def s_casada(t): im = pared("mag", "blush").copy(); pega(im, marco(boda(), 124, 92, "blue"), 32, 20); pega(im, anillo(round(math.cos(t * 3), 1)), 256, 38); [destello(im, x, y, t + x) for x, y in ((262, 48), (316, 70), (300, 40))]; return im


son(ini(77), "campana", .9)


@lru_cache(None)
def contrato():
    c = capa(182, 142); d = lapiz(c); d.rectangle((1, 1, 180, 140), fill=C["cream"]); d.rectangle((1, 1, 180, 140), outline=C["sand"], width=2); texto(c, 91, 10, "CONTRATO", 16, "wine", None, True); [d.line((16, y, 164 - (y * 5) % 27, y), fill=C["grey"]) for y in range(36, 78, 6)]; texto(c, 16, 90, "ELLA", 8, "ink", None); d.line((60, 98, 160, 98), fill=C["ink"]); texto(c, 16, 116, "MARIDO", 8, "ink", None); d.line((72, 124, 160, 124), fill=C["ink"]); return contorno(c)


def firma(d, x, y, k, col="navy"): P = [(0, 0), (8, -11), (12, 1), (20, -8), (25, 2), (34, -10), (40, 1), (54, -7), (62, 0), (78, -5)]; d.line([(x + a, y + b) for a, b in P[:max(2, int(len(P) * k) + 1)]], fill=C[col], width=2)


def s_permiso(t):
    b, c = cuando(78, "no podía") - .05, cuando(78, "sin permiso") - .05
    if t < c:
        im = escritorio().copy(); llama(im, 28, 14, t); pega(im, contrato(), 60, 14 + 180 * (1 - sale(t - ini(78), .35))); cara(im, "baldomera", 258, 82, t, None, "firme" if t < b else "susto", -1); k = cl((t - ini(78) - .8) / 1.4); d = lapiz(im); firma(d, 122, 110, k) if k > 0 else None; pega(im, pluma_(), 122 + 78 * k, 50) if 0 < k < 1 else None; sella(im, "NO VALE", t, b + .1, 146, 66, "red", 8, 24); return im
    im = mapa_atlantico().copy(); q = t - c; pega(im, contrato().resize((92, 72), Image.NEAREST), 272, 20); pega(im, figura("medico", "pie"), 78, 60); d = lapiz(im); pega(im, placa("EL MARIDO", "ink", "gold"), 62, 138); ruta(im, [(280, 92), (230, 116), (180, 118), (126, 108)], q / 1.0); dice(im, 110, 30, ["¿QUÉ PAPEL?"], 14) if q > .9 else None; return im


son(ini(78), "papel"); [son(ini(78) + .8 + k * .3, "pluma", .8) for k in range(5)]; son(cuando(78, "no podía") + .05, "sello", 1.6); son(cuando(78, "sin permiso"), "zas"); son(cuando(78, "sin permiso") + .9, "pop")


FICHAS = ("PERMISO", "CONTRATO", "DEUDA", "ACREEDORES", "DELITO")


@lru_cache(None)
def domino(s, col):
    c = capa(30, 112); d = lapiz(c); d.rectangle((1, 1, 28, 110), fill=C[col]); d.rectangle((24, 1, 28, 110), fill=C["ink"]); d.rectangle((3, 3, 22, 108), outline=C["cream"]); n = len(s); paso = min(12, 98 // n); [letras(d, 9, 56 - n * paso // 2 + k * paso + (paso - 8) // 2, ch, 8, "white") for k, ch in enumerate(s)]; return contorno(c)


def cae_ficha(im, k, th):
    """Dibuja la ficha k inclinada th grados, girando sobre su esquina inferior derecha."""
    sp = domino(FICHAS[k], ("wine", "blue", "green", "dusk", "red")[k]); a = math.radians(th); px, py = 44 + k * 62, 176; x, y = -15, -56; cx, cy = px + x * math.cos(a) - y * math.sin(a), py + x * math.sin(a) + y * math.cos(a); g = sp.rotate(-th, Image.NEAREST, expand=True) if th > .5 else sp; pega(im, g, cx - g.width / 2, cy - g.height / 2)


_CAE = (cuando(79, "Sin permiso") + .1, cuando(79, "no hay contrato"), cuando(79, "no hay deuda"), cuando(79, "no hay acreedores"), cuando(80, "no hay delito"))


def s_cadena(t):
    im = despacho_juez().copy(); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["brown"], outline=C["ink"]); d.line((0, 177, W, 177), fill=C["sand"]); u = _CAE[4] + .45; pega(im, amplia(candado_abierto() if t > u else candado(), 2), 336, 124)
    for k in range(4, -1, -1): q = t - _CAE[k]; nx = _CAE[k + 1] if k < 4 else _CAE[4] + .15; th = 0 if q < 0 else 20 * cl(q / .25) ** 2 + (44 * sale(t - nx, .4) if t > nx else 0); cae_ficha(im, k, th)
    [destello(im, x, y, t + x) for x, y in ((332, 120), (378, 130), (356, 112))] if t > u else None; return tiembla(im, t, u, 4)


@lru_cache(None)
def candado_abierto(): c = capa(30, 30); d = lapiz(c); d.arc((12, 1, 25, 20), 180, 360, fill=C["grey"], width=3); d.rectangle((1, 13, 20, 26), fill=C["gold"]); d.rectangle((1, 23, 20, 26), fill=C["sand"]); d.ellipse((8, 16, 13, 20), fill=C["ink"]); d.rectangle((10, 19, 11, 23), fill=C["ink"]); return contorno(c)


[son(a + .2, "tacha", 1.1) for a in _CAE]; son(_CAE[4] + .45, "cerrojo", 1.6); son(_CAE[4] + .6, "brillo")


def s_fallo(t):
    im = tribunal().copy(); [cara(im, "juez", 18 + k * 114, 28 if k == 1 else 34, t, None, "normal", (1, 0, -1)[k]) for k in range(3)]; estrado(im, 192, 372, 142); entra(im, calendario("1 DE FEBRERO", "1881", 112, 16), t, ini(81) + .1, 14, 118, 0, 110); b = cuando(81, "le dio la razón") - .1; q = t - b; pega(im, maza(-40 + 50 * cl(q / .15) if q > 0 else -34 + 6 * math.sin(t * 3)), 214, 88); entra(im, placa("LE DA LA RAZÓN", "ink", "gold", t=16), t, b + .15, 138, 156, 0, 80) if q > 0 else None; return tiembla(im, t, b + .15)


son(ini(81) + .1, "pop"); son(cuando(81, "le dio la razón") + .05, "maza", 1.6)


def s_frase(t):
    b, c = cuando(82, "Pero no") - .05, cuando(82, "Los dos") - .05
    if t < c:
        im = escritorio().copy(); llama(im, 28, 14, t); pega(im, sentencia(170, 150), 24, 14); a = cuando(82, "«un acto") - .1
        for k, (s, a0, ok) in enumerate((("INMORAL", a, True), ("DELITO", b, False))):
            if t > a0: entra(im, placa(s, "white", "wine" if ok else "slate", t=16), t, a0, 212, 44 + k * 52, 190); z = cuando(82, "inmoralidad") if ok else b + .35; (visto(im, 354, 60 + k * 52, 12) if ok else cruz(im, 354, 60 + k * 52, 11, 6)) if t > z else None
        return im
    im = cielo_dia().copy(); d = lapiz(im); q = t - c; pega(im, casas(17, 420, 120, "dia"), 150, 60); d.rectangle((0, 20, 170, 180), fill=C["slate"], outline=C["ink"]); [d.line((0, y, 170, y), fill=C["coal"]) for y in range(36, 180, 16)]; d.rectangle((70, 90, 122, 180), fill=C["ink"]); suelo(im, 180, "tan", "brown"); pega(im, placa("CÁRCEL", "white", "ink"), 64, 62); pega(im, andad("baldomera", t), 90 + 60 * min(q, 1.8), 112); pega(im, anda("saturnino", t), 150 + 60 * min(q, 1.8), 112); d = lapiz(im); d.ellipse((300, 10, 340, 50), fill=C["gold"]); entra(im, placa("LIBRES", "white", "green", t=16), t, cuando(82, "libres"), 210, 60, 180); return im


son(ini(82), "papel"); son(cuando(82, "«un acto"), "pop"); son(cuando(82, "inmoralidad"), "visto" if 0 else "sello", .9); son(cuando(82, "Pero no") + .3, "tacha", 1.2); son(cuando(82, "Los dos"), "cerrojo"); [son(cuando(82, "Los dos") + .2 + k * .2, "paso", .8) for k in range(6)]


def s_puerta(t):
    a, b = cuando(83, "que no la") - .1, cuando(83, "le abrió") - .1; im = celda().copy(); q = t - b
    if t > b: e = sale(q, .5); d = lapiz(im); w = int(84 * e); d.rectangle((216, 40, 216 + 88, 178), fill=C["ink"]); d.rectangle((220 + 80 - w if w < 80 else 220, 44, 300, 178), fill=C["cream"]); d.polygon([(220, 178), (300, 178), (330, H), (180, H)], fill=C["peach"]); pega(im, damita("baldomera"), 228 + 14 * min(q, 2), 106)
    else:
        d = lapiz(im); d.rectangle((216, 40, 304, 178), fill=C["ink"]); d.rectangle((220, 44, 300, 178), fill=C["brown"]); [d.rectangle((x, 44, x + 4, 178), fill=C["choco"]) for x in range(228, 300, 14)]; d.rectangle((244, 62, 276, 78), fill=C["ink"]); [d.line((x, 62, x, 78), fill=C["grey"], width=2) for x in (252, 260, 268)]; pega(im, candado(), 286, 104)
    k = sale(t - ini(83), .35); p = pergamino([("LA LEY", "wine"), "", "NO PUEDE", "FIRMAR"], 130, 106); m = b - .5
    if t < m: pega(im, p, 34, 30 - 150 * (1 - k))
    else: u = cl((t - m) / .5); pega(im, amplia(llave(), 2) if u > .35 else p.resize((max(8, int(130 * (1 - u * 2))), 106), Image.NEAREST), 54 + 110 * u, 60 + 30 * u) if u < 1 else None; destello(im, 210, 100, t) if u >= 1 and q < .6 else None
    return im


son(ini(83), "papel"); son(cuando(83, "le abrió") - .55, "brillo"); son(cuando(83, "le abrió") - .1, "cerrojo", 1.5); son(cuando(83, "le abrió") + .1, "llaves", .7)


def s_nadiedebe(t):
    b = cuando(84, "legalmente") - .1; im = pared("slate", "coal").copy(); cara(im, "vecina", 28, 82, t, None, "pena", 1 if t < b + 1.4 else 0); k = cl((t - b) / 2.0); r = recibo(1, round(k * 16) / 16); r = r.resize((201, 129), Image.NEAREST); pega(im, r, 162, 24 + 2 * math.sin(t * 1.5)); return luz(im, 210, 110, 170 - 40 * k, "ink", 120)


son(ini(84), "papel", .8); son(cuando(84, "legalmente"), "apaga", 1.1)
P += [(74, 0, s_queda), (75, 0, s_recurso), (76, 0, s_abogado), (77, 0, s_casada), (78, 0, s_permiso), (79, 0, s_cadena), (81, 0, s_fallo), (82, 0, s_frase), (83, 0, s_puerta), (84, 0, s_nadiedebe)]


# ============ 12. EL CIERRE ============
@lru_cache(None)
def barco_papel(): c = capa(40, 28); d = lapiz(c); d.polygon([(2, 14), (37, 14), (30, 25), (9, 25)], fill=C["white"]); d.polygon([(20, 1), (30, 14), (10, 14)], fill=C["cream"]); d.polygon([(20, 1), (30, 14), (20, 14)], fill=C["ice"]); d.line((12, 20, 26, 20), fill=C["grey"]); return contorno(c)


def s_destinos(t):
    im = mapa_atlantico().copy()
    for s, w, R, lx, ly in (("CUBA", "en Cuba", [(300, 104), (240, 112), (170, 104), (108, 106)], 82, 124), ("BUENOS AIRES", "en Buenos", [(300, 112), (262, 142), (222, 164), (186, 172)], 104, 160)):
        a = cuando(85, w) - .7
        if t > a: x, y = ruta(im, R, (t - a) / .8); pega(im, barco_papel(), x - 20, y - 24 + 2 * math.sin(t * 5)); texto(im, lx, ly, s, 8, "wine", "cream", True) if t > a + .7 else None
    a = cuando(85, "en Madrid") - .1
    if t > a: pega(im, pin("red"), 322, 74 - 80 * (1 - rebote(t - a, .4))); texto(im, 330, 104, "MADRID", 8, "wine", "cream", True)
    [texto(im, 190 + k * 40, 24 + 3 * math.sin(t * 4 + k), "?", 24, "gold", centro=True, sombra="wine") for k in range(2)] if t < cuando(85, "Unos") + .3 else None; return im


son(ini(85), "ola", .8); [son(cuando(85, w) - .05, "pop") for w in ("en Cuba", "en Buenos", "en Madrid")]


@lru_cache(None)
def telefono():
    c = capa(104, 180); d = lapiz(c); d.rounded_rectangle((1, 1, 102, 178), 10, fill=C["coal"]); d.rounded_rectangle((6, 10, 97, 168), 4, fill=C["navy"]); d.rectangle((40, 5, 62, 7), fill=C["slate"]); return contorno(c)


def s_moderno(t):
    im = giro(t, "blue", "navy"); y0 = 14 + 200 * (1 - sale(t - ini(86), .35)); pega(im, telefono(), 140, y0); a, b = cuando(86, "un treinta") - .1, cuando(86, "le pondrá") - .1; d = lapiz(im)
    if t > a: texto(im, 193, y0 + 30, "30 %", 16, "gold", centro=True); texto(im, 193, y0 + 52, "AL MES", 8, "white", None, True)
    d = lapiz(im); P_ = [(152 + k * 9, y0 + 126 - k * 5 - (k * 7) % 11) for k in range(9)]; d.line(P_, fill=C["mint"], width=2); on = int(t * 3) % 2; d.rectangle((154, y0 + 138, 231, y0 + 156), fill=C["green" if on else "mint"]); texto(im, 193, y0 + 143, "INVERTIR", 8, "white" if on else "pine", None, True); L = ("CRIPTO", "BOT CON IA", "CLUB VIP")
    if t > b:
        for k, (s, x, y) in enumerate(zip(L, (30, 266, 36), (46, 70, 116))): entra(im, placa(s, "ink", "gold"), t, b + k * .4, x, y, -170 if x < 200 else 170)
    return im


son(ini(86), "zas"); son(cuando(86, "un treinta"), "moneda"); [son(cuando(86, "le pondrá") - .1 + k * .4, "bip", 1.0) for k in range(3)]


def movil_cola(im, t, x, y, n, paso=28):
    for k in range(n - 1, -1, -1): xx = x - paso * k; q = 1.5 * abs(math.sin(t * 5 + k * 1.7)); pega(im, cliente(k), xx, y - q); d = lapiz(im); d.rectangle((xx + 34, y + 36 - q, xx + 41, y + 48 - q), fill=C["ink"]); d.rectangle((xx + 35, y + 37 - q, xx + 40, y + 46 - q), fill=C["sky" if int(t * 3 + k) % 3 else "white"])


def s_acuerdate(t): im = plaza(t, "ocaso", 60); movil_cola(im, t, 206, 116, 9); entra(im, placa("PLAZA DE LA PAJA", "ink", "gold", t=16), t, cuando(87, "de la plaza") - .1, 14, 12, -280); return im


son(ini(87), "campana", .7); son(cuando(87, "de la plaza"), "zas", .8)


def s_pregunta(t):
    a, b, c, e = cuando(88, "Sabes") - .1, cuando(88, "Pero ves") - .1, cuando(88, "¿Te") - .1, ini(89) - .1; im = plaza(t, "dia", 72)
    if t < c:
        movil_cola(im, t, 150, 112, 7)
        if t > b: [(pega(im, cliente(k + 2, "anda", int(t * 8 + k) % 4), 216 + ((t - b) * 60 + k * 44) % 190, 114), pega(im, saca().resize((20, 22), Image.NEAREST), 240 + ((t - b) * 60 + k * 44) % 190, 140)) for k in range(4)]
        presentador(im, 132, 82, t, 88, "normal" if t < b else "pillo", 0); entra(im, placa("ES UNA TRAMPA", "white", "red", t=16), t, a, 78, 8, 0, -50) if a < t < b else None; entra(im, placa("PERO PAGA", "white", "green", t=16), t, b, 114, 8, 0, -50) if t > b else None; return im
    im = tinte(im, "ink", .45); presentador(im, 132, 82, t, 88 if t < e else 89, "pillo", 0, guino=t > fin(89) - .3); texto(im, 192, 22, "¿TE PONES A LA COLA?", 16, "gold", centro=True, sombra="ink")
    for s, x, dt, col in (("SÍ", 62, .7, "mint"), ("NO", 322, 1.0, "red")): d = lapiz(im); on = t > c + dt; y = 70 - (3 * math.sin(t * 7 + x) if on else 0); d.rectangle((x - 46, y, x + 46, y + 56), fill=C["ink"], outline=C["gold" if on else "slate"], width=3); texto(im, x + 1, y + 16, s, 24, col if on else "coal", centro=True)
    if t > e: entra(im, placa("ESCRÍBELO EN COMENTARIOS", "ink", "gold"), t, e, 94, 46, 0, -80)
    return im


son(cuando(88, "Sabes"), "pop"); son(cuando(88, "Pero ves"), "moneda"); [son(cuando(88, "Pero ves") + .2 + k * .25, "moneda", .5) for k in range(5)]; son(cuando(88, "¿Te"), "zas"); son(cuando(88, "¿Te") + .6, "maza", .7); son(cuando(88, "¿Te") + .9, "maza", .7); son(ini(89), "pop")


@lru_cache(None)
def cuadro_antiguo():
    """Un retrato que quiere pasar por antiguo."""
    c = capa(96, 116); d = lapiz(c); d.rectangle((1, 1, 94, 114), fill=C["gold"]); d.rectangle((4, 4, 91, 111), outline=C["tan"], width=2); d.rectangle((9, 9, 86, 106), fill=C["choco"]); d.ellipse((26, 22, 66, 74), fill=C["brown"]); d.ellipse((30, 28, 60, 68), fill=C["skin"]); d.chord((30, 28, 60, 68), 270, 90, fill=C["skin2"]); d.polygon([(24, 40), (34, 20), (56, 18), (68, 34), (68, 92), (58, 70), (58, 38), (34, 36)], fill=C["cream"]); d.polygon([(16, 106), (28, 76), (58, 72), (82, 106)], fill=C["blue"]); d.polygon([(34, 74), (56, 72), (48, 84)], fill=C["white"]); d.rectangle((38, 46, 41, 48), fill=C["ink"]); d.rectangle((49, 46, 52, 48), fill=C["ink"]); d.line((42, 59, 49, 59), fill=C["wine"], width=2); return contorno(c)


def s_pintor(t):
    a, b = cuando(90, "que, para") - .1, cuando(90, "tuvo") - .1; f = cuando(90, "falsificador") - .1; im = celda().copy() if t > a else pared("pine", "green").copy(); d = lapiz(im); d.line((250, 60, 226, 182), fill=C["brown"], width=5); d.line((300, 60, 326, 182), fill=C["brown"], width=5); d.rectangle((222, 142, 332, 148), fill=C["tan"], outline=C["ink"]); pega(im, cuadro_antiguo(), 228, 26); cara(im, "pintor", 56, 82, t, None, "firme" if t < b else "pillo", 1); d = lapiz(im); k = max(0, t - b)
    [d.rectangle((x, y, x + 3, y + min(L, k * 34)), fill=C[co]) for x, y, L, co in ((250, 120, 50, "blue"), (270, 126, 38, "blue"), (290, 122, 58, "blue"), (262, 84, 30, "skin"), (294, 60, 44, "cream"))] if t > b else None; x, y = 196 + 8 * math.sin(t * 9), 96 + 5 * math.cos(t * 7); d.line((150, 150, x + 24, y), fill=C["brown"], width=4); d.rectangle((x + 20, y - 4, x + 30, y + 4), fill=C["blue"], outline=C["ink"])
    if a < t < b + .3: r = capa(); rejas(r, 1, 44); pega(im, r, 0, -H * (1 - sale(t - a, .4)))
    entra(im, placa("PRÓXIMO VÍDEO", "ink", "gold"), t, ini(90) + .1, 14, 12, -170); sella(im, "FALSO", t, f, 276, 82, "red", 10, 24); return im


son(ini(90), "zas"); son(cuando(90, "que, para"), "cerrojo"); son(cuando(90, "falsificador") - .1, "sello", 1.6)


def s_final(t):
    q = t - ini(91); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(91) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 91, guino=t > fin(91)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(91), "zas"); son(fin(91), "brillo"); son(fin(91) + .5, "zas")
P += [(85, 0, s_destinos), (86, 0, s_moderno), (87, 0, s_acuerdate), (88, 0, s_pregunta), (90, 0, s_pintor), (91, 0, s_final)]

# ============ MONTAJE ============
M.monta(P)
PARTES = [(M.PARTE[n], ini(n)) for n in range(6, len(M.TXT)) if M.PARTE[n] != M.PARTE[n - 1]]


def rotulo(im, t):
    """Título de cada parte en sus primeros segundos (la 4 ya lo lleva en la pizarra)."""
    for k, (s, a) in enumerate(PARTES[:-1], 1):
        q = t - a + .1
        if 0 <= q < 2.3 and k != 4: p = placa(f"{k}. {s.upper()}", "gold", "ink", "gold"); pega(im, p, -p.width + (p.width + 8) * (sale(q, .3) if q < 2 else 1 - sale(q - 2, .3)), 8)
    return im


M.encima = rotulo


# ============ MÚSICA ============
PIEZA = dict(zip([p for p, _ in PARTES], ("corte", "sigilo", "maquina", "marcha", "tango", "vals", "fuga", "paris", "misterio", "corte", "vals")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion."""
    L = [("vals", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "lamento": .7}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(cuando(3, "no fue") - .1, cuando(3, "Y tampoco") - .1), (cuando(5, "Y esa") - .1, fin(5) + .2), (cuando(23, "nada") - .15, fin(23) + .6), (cuando(30, "deja") - .1, fin(30) + .5), (cuando(45, "desapareció") - .1, fin(46) + 1.3), (cuando(50, "Algunos") - .1, fin(50) + .2), (ini(58) - .1, fin(58) + .3), (ini(70) - .1, fin(70) + 1.6), (ini(77) - .1, fin(77) + .2), (ini(84) - .1, fin(84) + 1.4), (cuando(88, "¿Te") - .1, ini(89) - .1)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
