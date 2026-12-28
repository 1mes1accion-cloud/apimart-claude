"""Episodio 6: la caja fuerte que nadie podía abrir (Thérèse Humbert, París, 1880-1903).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep06.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from paris import *
from paris import _gris, _mansion, _marquesina

M = Montaje(f"{AQUI}/episodios/06-humbert.md", pausas={6: 1.6, 21: .8, 22: 1.3, 29: 1.6, 42: .7, 47: 1.5, 50: .8, 54: 1.5, 60: .8, 85: 1.8, 97: .9, 105: 1.4, 106: 2.0, 111: 1.5, 114: 1.0, 117: 1.6}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()


def q5(v): return round(cl(v) * 5) / 5


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None):
    f = quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)); d = .4 if callable(quien) else len(quien) * .3
    pega(im, f(q5(boca(n, t)) if n is not None else 0, "guiño" if guino else parpadeo(t, d) if ojos is None else ojos, mira, gesto), x, y)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False):
    pega(im, busto("anfitrion", boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


def anda(q, t, v=9, **k): return figura(q, "anda", int(t * v) % 4, **k)


def miles(v): return f"{int(v):,}".replace(",", ".")


def rotulin(im, x, y, w, arriba, abajo, col="gold", t=16):
    """Marcador negro con título y cifra, centrado en x."""
    d = lapiz(im); d.rectangle((x - w // 2, y, x + w // 2, y + 24 + t), fill=C["ink"], outline=C["gold"], width=2); texto(im, x + 1, y + 7, arriba, 8, "white", centro=True); texto(im, x + 1, y + 19, abajo, t, col, centro=True)


def en_mesa(im, sp, t, t0, x, y, dx=0, dy=30, ang=0):
    if t < t0: return
    pega(im, gira(sp, ang) if ang else sp, x + dx * (1 - sale(t - t0, .3)), y + dy * (1 - sale(t - t0, .3)))


def brillos(im, t, P_): [destello(im, x, y, t + x) for x, y in P_]


SINSOMB = lambda b, p, m, g: teresa(b, p, m, g, False)


# ============ 1. EL GANCHO ============
def s_mansion(t):
    a, b, c, e = cuando(0, "Un juez") - .1, cuando(0, "la policía") - .1, cuando(0, "y un montón") - .1, cuando(0, "se plantan") - .1; im = mansion(t); q = cl((t - c) / max(.5, e - c))
    if t > c: cola(im, t, 236 + 200 * (1 - q), 118, 6, 24, 1, 2, t > e or q < 1, True)
    if t > b: [pega(im, anda("gendarme", t + k * .1) if t < b + 1.3 + k * .15 else figura("gendarme"), min(76 - k * 26, -60 - k * 26 + 136 * (t - b) / 1.3), 118) for k in range(3)]
    if t > a: pega(im, anda("jf0", t) if t < a + 1.6 else figura("jf0", "senala" if t > e else "pie"), min(114, -60 + 174 * (t - a) / 1.6), 120)
    entra(im, placa("PARÍS, 9 DE MAYO DE 1902", "ink", "gold"), t, .15, 90, 24, 0, -50); return tiembla(im, t, e + .1, 2)


son(.15, "zas"); [son(cuando(0, "Un juez") + k * .22, "paso", .9) for k in range(14)]; son(cuando(0, "se plantan"), "golpe", .7)


def s_orden(t):
    a = cuando(1, "abrir") - .1; im = giro(t, "navy", "dusk", 5); pega(im, gran_caja(), 214, 24); s = hoja_letras((None, None, None, None), 150, 150, "ORDEN", "wine", 16).copy(); pega(s, sellito(1), 104, 112); en_mesa(im, s, t, ini(1) - .05, 28, 16, -190, 0, 4); sella(im, "ABRIR", t, a + .1, 112, 104, "red", 8, 24); return tiembla(im, t, a + .15)


son(ini(1), "papel", 1.2); son(cuando(1, "abrir"), "sello", 1.3)


def s_cien(t):
    a = cuando(2, "cien") - .15; im = giro(t, "wine", "choco", 5); pega(im, gran_caja(0, 0, False, int((t - ini(2)) * 14) % 24), 34, 24); k = cl((t - a) / 1.1)
    if t > a: [pega(im, moneda(7, math.cos(t * 7 + j)), 186 + (j * 47) % 190, (j * 53 + t * 130) % 260 - 30) for j in range(14)]; rotulin(im, 276, 70, 194, "FRANCOS", miles(100000000 * sale(k, 1)), "gold", 16)
    return im


[son(ini(2) + k * .17, "engranaje", .5) for k in range(6)]; [son(cuando(2, "cien") + k * .09, "moneda", .5) for k in range(12)]


def s_medio(t):
    b = cuando(3, "Thérèse") - .12; n = 1882 + int(20 * cl((t - cuando(3, "medio")) / 3.0)); im = velas(salon_h().copy(), t); vuelan(im, franco(), t, ini(3), (-20, 90), (190, 130), 14, .36, 50); vuelan(im, franco(), t, ini(3) + .18, (404, 90), (194, 130), 14, .36, 50); cara(im, teresa, 132, 76, t, None, "pillo", 1 if int(t * 1.2) % 2 else -1)
    if t < b: rotulin(im, 326, 14, 96, "AÑO", str(n), "gold", 16)
    entra(im, placa("THÉRÈSE HUMBERT", "ink", "gold", t=16), t, b, 68, 24, 0, -60); return im


[son(ini(3) + .5 + k * .36, "papel", .6) for k in range(13)]; son(cuando(3, "Thérèse"), "brillo")


def s_noestan(t):
    a, b, c = ini(4), cuando(4, "Eso ya") - .1, cuando(4, "Este canal") - .1; im = velas(salon_h().copy(), t); q = t - b; ab = 0 if q > .22 else 2 if t > a + .55 else 1; pega(im, gran_caja(ab), 112, 26)
    if ab == 2: k = t - a; [pega(im, paloma6(int(t * 12) % 2), 160 + 30 * math.sin(k * 3), 70 - 26 * k)]
    if q > -.25:
        x = 250 + 150 * (1 - sale(q + .25, .3))
        if -.05 < q < .55: d = lapiz(im); e = math.sin(cl((q + .05) / .6) * math.pi); px, py = x + 14 - 34 * e, 150 - 34 * e; d.line((x + 26, 176, px, py), fill=C["ink"], width=19); d.line((x + 26, 176, px, py), fill=C["navy"], width=15); d.polygon([(px - 10, py - 18), (px + 4, py - 14), (px + 8, py + 8), (px - 8, py + 8)], fill=C["wine"], outline=C["ink"])
        presentador(im, x, 82, t, 4, "pillo", -1, guino=t > fin(4) - .35)
    entra(im, placa("HISTORIA DE UN TIMO", "ink", "gold"), t, c, 14, 40, -200); return tiembla(im, t, b + .22, 5)


@lru_cache(None)
def paloma6(k=0): c = capa(20, 16); d = lapiz(c); y = 2 if k else 8; d.polygon([(9, 8), (1, y), (3, y + 6)], fill=C["cream"]); d.polygon([(10, 8), (18, y), (16, y + 6)], fill=C["sand"]); d.rectangle((9, 5, 10, 12), fill=C["brown"]); return contorno(c)


son(ini(4) + .05, "cerrojo"); son(ini(4) + .55, "cajon"); son(cuando(4, "Eso ya") + .08, "golpe", 1.4); son(cuando(4, "Este canal"), "pop")


def s_decorado(t):
    a, b, c = ini(5), cuando(5, "Era el") - .15, cuando(5, "El truco era") - .12; im = Image.new("RGBA", (W, H), C["ink"]); d = lapiz(im); d.polygon([(150, 0), (234, 0), (320, 164), (64, 164)], fill=C["coal"]); d.rectangle((0, 160, W, H), fill=C["brown"]); [d.line((192 + (x - 192) * .6, 161, x, H), fill=C["choco"]) for x in range(-80, 480, 28)]; d.ellipse((60, 158, 324, 186), fill=C["tan"])
    if t < c:
        f = cl((t - b) / .5); k = abs(math.cos(f * math.pi)); s = gran_caja(0) if f < .5 else trasera(); w = max(4, int(s.width * k)); pega(im, s.resize((w, s.height), Image.NEAREST), 192 - w // 2 + 20, 24)
        if t > b + .6: entra(im, placa("CARTÓN", "cream", "wine"), t, b + .6, 270, 70, 130)
    else:
        q = t - c; s = gira(trasera(), -80 * sale(q, .5)); pega(im, s, 130 + 60 * sale(q, .5), 24 + 110 * sale(q, .5) ** 2) if q < .8 else None; [pega(im, silueta(retrato(j), "coal", "gold"), (8, 132, 256)[k], 82 + 120 * (1 - sale(q - .3 - k * .15, .4))) for k, j in enumerate(("jf0", "jf1", "jf2"))]; texto(im, 193, 40, "?", 32, "gold", centro=True)
    return telon6(im)


@lru_cache(None)
def trasera():
    """La caja por detrás: cartón, listones y un puntal."""
    c = capa(130, 150); d = lapiz(c); d.rectangle((4, 2, 122, 134), fill=C["tan"]); [d.line((5, y, 121, y), fill=C["sand"]) for y in range(8, 134, 9)]; [d.rectangle(q, fill=C["brown"], outline=C["ink"]) for q in ((10, 2, 20, 134), (106, 2, 116, 134), (10, 30, 116, 40), (10, 100, 116, 110))]; d.line((16, 106, 110, 34), fill=C["ink"], width=11); d.line((16, 106, 110, 34), fill=C["brown"], width=8); d.polygon([(60, 40), (68, 40), (100, 147), (90, 147)], fill=C["sand"], outline=C["ink"]); return contorno(c)


def telon6(im):
    d = lapiz(im); [(d.polygon([(x0, 0), (x0 + s * 44, 0), (x0 + s * 30, 90), (x0 + s * 40, 190), (x0, 190)], fill=C["red"], outline=C["ink"]), [d.line((x0 + s * q, 2, x0 + s * q * .8, 188), fill=C["wine"], width=3) for q in (10, 24)]) for x0, s in ((0, 1), (W - 1, -1))]; d.rectangle((0, 0, W, 12), fill=C["red"], outline=C["ink"]); [d.pieslice((x, 2, x + 32, 26), 0, 180, fill=C["wine"], outline=C["gold"]) for x in range(0, W, 32)]; return im


son(ini(5), "foco"); son(cuando(5, "Era el"), "zas"); son(cuando(5, "Era el") + .5, "pop"); son(cuando(5, "El truco era"), "caida", .8); [son(cuando(5, "El truco era") + .3 + k * .15, "golpe", .5) for k in range(3)]


def s_jueces6(t):
    b = cuando(6, "sin saberlo") - .1; im = sala6().copy(); q = t - fin(6)
    for k, j in enumerate(("jf0", "jf1", "jf2")): cara(im, j, (8, 132, 256)[k], 60 + 5 * abs(math.sin(t * 3 + k)) * (t > b), t, None, "firme" if t < b else "susto", (1, 0, -1)[k])
    estrado(im, 192, 372, 164)
    if q > -.1: s = maza(-60 + 60 * sale(q, .14)); pega(im, s, 150, 88); [lapiz(im).line((196 + 30 * math.cos(a), 160 + 18 * math.sin(a), 196 + 52 * math.cos(a), 160 + 32 * math.sin(a)), fill=C["gold"], width=3) for a in (3.6, 4.2, 5.2, 5.8)] if .12 < q < .5 else None
    im = tiembla(im, t, fin(6) + .1, 5); return luz(im, 192, 100, max(1, 260 * (1 - sale(q - .9, .5))), "ink", 20) if q > .9 else im


son(ini(6), "foco", .8); son(cuando(6, "sin saberlo"), "pop"); son(fin(6) + .1, "maza", 1.4)
P += [(0, 0, s_mansion), (1, 0, s_orden), (2, 0, s_cien), (3, 0, s_medio), (4, 0, s_noestan), (5, 0, s_decorado), (6, 0, s_jueces6)]


# ============ 2. EL BAÚL ============
def s_toulouse(t):
    b = cuando(7, "Su padre") - .1
    if t < b: im = auteuil().copy(); pajaros(im, t); d = lapiz(im); s = cuna6(); s = gira(s, 5 * math.sin(t * 2.4)); pega(im, s, 110 - s.width // 2, 172 - s.height); entra(im, placa("CERCA DE TOULOUSE, 1856", "ink", "gold"), t, cuando(7, "1856") - .9, 16, 30, -220); return im
    im = banco_pt("gris", "HOSPICIO").copy(); lluvia(im, t, 70, "ice"); d = lapiz(im); d.ellipse((178, 30, 206, 56), fill=C["ice"], outline=C["ink"]); d.rectangle((190, 34, 194, 52), fill=C["wine"]); d.rectangle((183, 40, 201, 44), fill=C["wine"]); y = 174; d.polygon([(224, y), (262, y), (256, y + 16), (230, y + 16)], fill=C["brown"], outline=C["ink"]); [d.line((q, y + 2, q + 1, y + 14), fill=C["choco"]) for q in range(232, 258, 6)]; d.rectangle((228, y - 4, 250, y + 2), fill=C["white"], outline=C["ink"]); d.ellipse((244, y - 9, 258, y + 3), fill=C["skin"], outline=C["ink"]); d.point([(249, y - 4), (253, y - 4)], fill=C["ink"]); return im


son(ini(7), "zas", .6); son(cuando(7, "Su padre"), "campana", .7); son(cuando(7, "Su padre"), "lluvia", .6)


def padre_baul(im, t, habla=None, no=False):
    """El padre sentado sobre un baúl enorme y la niña mirando."""
    pega(im, amplia(baul(), 2), 158, 66); pega(im, figura("padre", "sentado"), 204, 16); pega(im, amplia(nina(0), 1), 104, 134); return im


def s_conde(t):
    b, c, e = cuando(8, "Tenía") - .1, cuando(8, "En un baúl") - .1, cuando(8, "No.") - .1; im = granja().copy(); fuego(im, 38, 158, t)
    if t < c:
        cara(im, "padre", 150, 80, t, None, "firme", -1 if t < b else 1); k = cuando(8, "conde") - .15; pega(im, corona_(44), 188, 62 - 90 * (1 - rebote(t - k, .5))) if t > k else None; pega(im, nina(0), 92, 134)
        if t > b: en_mesa(im, pergamino(["CONDE", "DE VERDAD"], 110, 62), t, b, 262, 74 + 3 * math.sin(t * 3), 120, 0, -4)
        return im
    padre_baul(im, t); dice(im, 100, 98, ["¿Y SE VEN?"], 16) if cuando(8, "¿Y se") - .05 < t < e else None; dice(im, 244, 4, ["NO."], 6) if t > e else None; return tiembla(im, t, c + .12)


son(cuando(8, "conde") + .1, "brillo", .8); son(cuando(8, "Tenía"), "papel"); son(cuando(8, "En un baúl"), "golpe", 1.3); son(cuando(8, "¿Y se"), "pop", .8); son(cuando(8, "No."), "pop", 1.2)


def s_enbaul(t): im = granja().copy(); fuego(im, 38, 158, t); padre_baul(im, t); q = t - ini(9); dice(im, 232, 4, ["ESTÁN AQUÍ."], 8); y = 118 - 4 * abs(math.sin(q * 9)) if q < .9 else 118; return im


def s_nota(t):
    q = t - ini(10); im = giro(t, "mag", "dusk", 5); L = (("1. TENER UN BAÚL", "ink"), ("2. NO ABRIRLO", "red")); pega(im, cuaderno6(L[:1 + (q > .85)] if q > .15 else (), "COSAS QUE APRENDER", 230, 96), 128, 38); pega(im, pluma_(), (300, 270)[q > .85] - 30 * math.sin(q * 14) * .3, (30, 46)[q > .85]); s = amplia(nina(int(t * 4) % 2 if q > .9 else 0), 3); pega(im, s, 14, 42); return im


son(ini(10) + .1, "pluma"); son(ini(10) + .85, "pluma", 1.2)


def nubecilla(im, x, y, k, sp=None):
    """Nube de humo con algo dentro; k 0-1 la infla."""
    if k <= 0: return
    d = lapiz(im); B = ((0, 0, 34), (-38, 8, 24), (38, 8, 24), (-20, -18, 26), (22, -20, 26), (-22, 20, 22), (22, 20, 22))
    for e, col in ((2, "ink"), (0, "white")): [d.ellipse((x + a * k - r * k - e, y + b * k - r * k - e, x + a * k + r * k + e, y + b * k + r * k + e), fill=C[col]) for a, b, r in B]
    if sp and k > .3: w, h = max(1, int(sp.width * k)), max(1, int(sp.height * k)); pega(im, sp.resize((w, h), Image.NEAREST), x - w // 2, y - h // 2)


def s_madrina(t):
    b, c = cuando(11, "que le iba") - .1, cuando(11, "No existía") - .1; im = ultramarinos().copy(); cara(im, SINSOMB, 30, 52, t, None, "pillo", 1); cara(im, "tendera", 246, 52, t, None, "susto" if b < t < c else "normal", -1); mostrador(im, 164); q = t - c
    d = lapiz(im); [d.ellipse((132 + k * 8 - k - 2, 122 - k * 8 - k, 132 + k * 8 + k + 2, 122 - k * 8 + k + 2), fill=C["white"], outline=C["ink"]) for k in range(1, 4)] if b < t and q < .25 else None
    if t > b and q < .3: nubecilla(im, 192, 62, sale(t - b, .5) * (1 - cl(q / .3) if q > 0 else 1), castillo6())
    humo(im, 192, 62, q - .2, .7)
    if t < b - .3: dice(im, 108, 20, ["MI MADRINA", "ES RIQUÍSIMA"], 12)
    if q > .5: entra(im, placa("CASTILLO: NO", "white", "red"), t, c + .5, 146, 50, 0, -70)
    return im


son(ini(11) + .3, "pop", .8); son(cuando(11, "que le iba"), "humo", 1.0); son(cuando(11, "No existía") + .2, "zas", .8); son(cuando(11, "No existía") + .5, "pop")


@lru_cache(None)
def cesta6(n=0):
    c = capa(92, 88); d = lapiz(c); d.arc((14, 20, 76, 84), 180, 360, fill=C["brown"], width=4); L = (((20, 34), "gold", 0), ((46, 28), "red", 1), ((62, 36), "mint", 1), ((34, 24), "sand", 2), ((54, 18), "gold", 0), ((26, 14), "blush", 1), ((44, 4), "cream", 2))
    for (x, y), col, k in L[:n]: (d.pieslice((x - 12, y, x + 14, y + 26), 180, 360, fill=C[col], outline=C["ink"]) if k == 0 else d.rectangle((x - 5, y, x + 7, y + 26), fill=C[col], outline=C["ink"]) if k == 1 else d.rounded_rectangle((x - 5, y - 4, x + 4, y + 30), 4, fill=C[col], outline=C["ink"]))
    d.polygon([(6, 50), (86, 50), (76, 86), (16, 86)], fill=C["tan"]); [d.line((8, 58 + j * 9, 84, 58 + j * 9), fill=C["brown"], width=2) for j in range(3)]; [d.line((x, 51, x + (46 - x) // 6, 85), fill=C["brown"]) for x in range(12, 86, 9)]; return contorno(c)


def s_fiado(t):
    b = cuando(12, "Pero en") - .1; c = cuando(12, "Eso sí") - .1; im = ultramarinos().copy(); n = int(cl((t - b) / 1.6) * 7) if t > b else 0; cara(im, SINSOMB, 14, 52, t, None, "pillo", 1); cara(im, "tendera", 252, 52, t, None, "normal", -1); mostrador(im, 164); pega(im, cesta6(n), 148, 80)
    if t < b: entra(im, placa("MADRINA: NO", "white", "red"), t, ini(12), 148, 40, 0, -60)
    else: sella(im, "FIADO", t, c + .1, 194, 50, "green", 6, 16)
    return im


son(ini(12), "pop"); [son(cuando(12, "Pero en") + .1 + k * .23, "pop", .7) for k in range(7)]; son(cuando(12, "Eso sí"), "sello", 1.2)


@lru_cache(None)
def foto_boda():
    c = Image.new("RGBA", (176, 118), C["ice"]); pega(c, retrato("frederic", 0, False, -1, "normal"), 64, 8); pega(c, velo(), -8, 10); return c


@lru_cache(None)
def velo():
    c = teresa(0, False, 1, "pillo", False).copy(); v = capa(120, 140); d = lapiz(v); d.polygon([(26, 50), (32, 16), (60, 4), (88, 16), (94, 50), (112, 140), (92, 140), (89, 60), (78, 26), (60, 18), (42, 26), (31, 60), (28, 140), (8, 140)], fill=C["white"]); [d.ellipse((60 + k * 9 - 4, 13 + abs(k) * 3 - 4, 60 + k * 9 + 4, 13 + abs(k) * 3 + 4), fill=C["blush"]) for k in range(-2, 3)]; pega(c, contorno(v), 0, 0); return c


SUEGROC = lambda b, p, m, g: cruzados(retrato("suegro", b, p, m, g).copy(), "coal", "slate")


def s_boda(t):
    b, c = cuando(13, "Estudiaba") - .1, cuando(13, "Y su padre") - .1; im = pared("green", "pine").copy(); x = 100 - 74 * sale(t - c, .4) if t > c else 100; cae(im, marco(foto_boda(), 176, 118, "ice"), t, ini(13) + .05, x + 96, 14, .5)
    if t < c: entra(im, placa("1878", "ink", "gold", t=16), t, cuando(13, "1878") - .05, 294, 40, 100); en_mesa(im, libro(["LEYES"], "wine", 62, 76), t, b, 300, 78, 90, 0, -6)
    else: cara(im, SUEGROC, 246 + 140 * (1 - sale(t - c, .35)), 78, t, None, "firme", -1); entra(im, placa("SENADOR", "ink", "gold"), t, cuando(13, "senador") - .05, 270, 52, 120)
    return im


son(ini(13) + .3, "golpe", .8); son(cuando(13, "1878"), "pop"); son(cuando(13, "Estudiaba"), "papel"); son(cuando(13, "Y su padre"), "zas", .8); son(cuando(13, "senador"), "pop")


def s_ministro6(t): q = t - ini(14); im = sala6().copy(); cara(im, SUEGROC, 224, 66, t, None, "firme", -1); cara(im, teresa, 44, 66, t, None, "pillo", 1); estrado(im, 192, 372, 172); [entra(im, placa(s, "ink", "gold"), t, cuando(14, w) - .1, x, y, 160) for s, w, x, y in (("MINISTRO", "ministro", 248, 24), ("DE JUSTICIA", "de Justicia", 236, 45))]; brillos(im, t, ((96, 120), (118, 120))) if q > 1.0 else None; return im


son(cuando(14, "ministro"), "maza", .9); son(ini(14) + 1.3, "brillo", .9)
P += [(7, 0, s_toulouse), (8, 0, s_conde), (9, 0, s_enbaul), (10, 0, s_nota), (11, 0, s_madrina), (12, 0, s_fiado), (13, 0, s_boda), (14, 0, s_ministro6)]


# ============ 3. LA HERENCIA ============
def s_heredado(t):
    a, b, c = cuando(15, "que ha heredado") - .1, cuando(15, "De un millonario") - .1, cuando(15, "el señor") - .1; im = velas(salon_h().copy(), t); x = 132 - 90 * sale(t - b, .4) if t > b else 132
    if t > b: pega(im, marco(crawford(0, 0, parpadeo(t), 0, "normal"), 112, 116, "pine"), 226, 16 - 150 * (1 - rebote(t - b, .5)))
    [cara(im, q, (-34, 298)[k], 96, t, None, "susto" if t > a + .5 else "normal", (1, -1)[k]) for k, q in enumerate(("banquero", "varela"))] if t < b else None
    cara(im, teresa, x, 76, t, None, "pillo" if t > a else "normal", 1 if t > b else 0); dice(im, x + 92, 36, ["¡HE HEREDADO!"], 12) if a + .1 < t < b else None; entra(im, placa("MR. CRAWFORD", "ink", "gold"), t, c, 236, 146, 0, 60); return im


son(cuando(15, "que ha heredado") + .1, "brillo"); son(cuando(15, "De un millonario") + .2, "golpe", .8); son(cuando(15, "el señor"), "pop")


def dia_v(im, t, t0, dia, s): entra(im, placa(dia, "ink", "cream"), t, t0, 12, 12, -120); entra(im, placa(s, "ink", "gold"), t, t0 + .25, 12, 34, -160)


def s_version1(t):
    b = cuando(16, "Le había") - .1
    if t < b: im = velas(salon_h().copy(), t); cara(im, teresa, 132, 76, t, None, "pillo", 1 if int(t * 1.6) % 2 else -1); k = int(t * 5) % 3; pega(im, calendario("HOY ES", ("LUN", "MAR", "MIÉ")[k], 80, 16), 268, 40); dice(im, 14, 40, ["¿DE QUÉ LO", "CONOCÍA?"], 86); return im
    im = tiembla(vagon(t), t, b + .1, 3); x = 3 * math.sin(t * 5); cara(im, CRA(0), 40 + x, 80, t, None, "susto" if t < b + 1.0 else "pena", 1); cara(im, teresa, 214 + x, 80, t, None, "firme", -1); dia_v(im, t, b, "LUNES", "EN UN TREN"); return im


son(ini(16) + .1, "pop"); [son(ini(16) + .2 + k * .2, "tic", .8) for k in range(8)]; son(cuando(16, "Le había"), "tren", .8); son(cuando(16, "Le había"), "silbato", .6)


@lru_cache(None)
def _prado(): im = cielo_dia().copy(); pega(im, montes(9, "sky", "white", (30, 60)), 0, -30); pega(im, follaje(6, 420, 60, "green", "mint", 26), -10, 98); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["mint"]); d.line((0, 150, W, 150), fill=C["green"]); r = random.Random(3); [d.line((x, y, x + 2, y - 4), fill=C["green"]) for x, y in ((r.randrange(W), r.randrange(156, 212)) for _ in range(80))]; return im


def s_version23(t):
    b = cuando(17, "O había sido") - .1
    if t < b:
        a = ini(17); c = cuando(17, "se cayó") - .3; im = _prado().copy(); q = t - c; x = 40 + 60 * (t - a); s = amplia(caballo(int(t * 8) % 4), 2); s = gira(s, 14) if 0 < q < .5 else s; pega(im, s, x, 62 - (10 if 0 < q < .5 else 0)); f = figura("crawford", "sentado" if q < 0 else "viva", 0, False)
        if q < 0: pega(im, f, x + 44, 34)
        else: k = cl(q / .7); s = gira(f, 260 * k if k < 1 else 90); pega(im, s, 236 + 60 * k - s.width // 2 + 28, 60 - 60 * math.sin(k * math.pi * .7) + 92 * k)
        dia_v(im, t, a, "MARTES", "SE CAYÓ DEL CABALLO"); return im
    im = pared("mag", "blush").copy(); pega(im, marco(dama("adele", 0, parpadeo(t), 1, "normal"), 112, 104, "pine"), 40, 60); d = lapiz(im); cara(im, CRA(2), 212, 78, t, None, "pillo", -1); pega(im, gira(ramo(), 10 + 4 * math.sin(t * 4)), 178, 104); [pega(im, corazon6(), 168 + 14 * math.sin(t * 2 + k * 2), 110 - ((t * 30 + k * 26) % 78)) for k in range(3)]; dia_v(im, t, b, "MIÉRCOLES", "NOVIO DE MAMÁ"); return im


@lru_cache(None)
def corazon6(): c = capa(14, 13); d = lapiz(c); d.ellipse((1, 1, 7, 7), fill=C["red"]); d.ellipse((6, 1, 12, 7), fill=C["red"]); d.polygon([(1, 5), (12, 5), (7, 11), (6, 11)], fill=C["red"]); d.point((3, 3), fill=C["white"]); return contorno(c)


son(ini(17), "galope", .9); son(cuando(17, "se cayó") - .2, "caida"); son(cuando(17, "se cayó") + .5, "golpe"); son(cuando(17, "O había sido"), "brillo", .8)


def s_cienm(t):
    b, c = cuando(18, "Cien") - .1, cuando(18, "Pero") - .1; im = giro(t, "gold", "orange", 5); k = cl((t - b) / 1.2); s = franco(4)
    if t > b: [pega(im, s, 192 - (6 - f) * 21 + j * 42, 158 - f * 19 - 6 + 200 * (1 - sale(t - b - f * .12, .25))) for f in range(6) for j in range(6 - f)]; rotulin(im, 192, 14, 196, "FRANCOS", miles(100000000 * k), "gold", 16)
    else: cara(im, teresa, 132, 78, t, None, "pillo")
    sella(im, "PERO", t, c + .05, 192, 100, "red", 8, 32); return tiembla(im, t, c + .1, 5)


[son(cuando(18, "Cien") + k * .09, "moneda", .6) for k in range(13)]; son(cuando(18, "Pero"), "sello", 1.5)


def s_testamentos(t):
    a, b, c = ini(19), cuando(19, "que repartía") - .1, cuando(19, "con dos") - .1; im = escritorio().copy(); llama(im, 28, 14, t); s1 = hoja_letras((("TODO PARA", "ink"), ("THÉRÈSE", "red"), None, None), 146, 138, "TESTAMENTO", "navy", 8).copy(); pega(im, gira(s1, 3), 30, 24); pega(im, lacre(12), 138, 126)
    if t > a + .5:
        s2 = hoja_letras((("A REPARTIR", "ink"),) if t > b else (None,), 160, 148, "OTRO TESTAMENTO", "wine", 8).copy(); d = lapiz(s2)
        if t > b:
            cx, cy, r = 82, 94, 34; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C["gold"], outline=C["ink"], width=2)
            if t > c: [d.pieslice((cx - r, cy - r, cx + r, cy + r), a0, a0 + 120, fill=C[q], outline=C["ink"]) for a0, q in ((-90, "gold"), (30, "sky"), (150, "mint"))]; texto(s2, 100, 78, "T", 8, "ink", None, True); texto(s2, 83, 112, "?", 8, "ink", None, True); texto(s2, 66, 78, "?", 8, "ink", None, True)
        en_mesa(im, s2, t, a + .5, 200, 14, 200, 0, -3)
    return im


son(ini(19) + .5, "papel", 1.4); son(cuando(19, "que repartía"), "pop"); son(cuando(19, "con dos"), "tacha")


def s_encasa(t):
    b, c = cuando(20, "en una caja") - .15, cuando(20, "Con una") - .1; im = alcoba_h().copy(); cae(im, gran_caja(0, 0, t > b + 1.0 and t < c), t, b, 284, 30, .5); q = t - c
    if q > 0: pega(im, cartela("1 CONDICIÓN"), 206, 60 - 120 * (1 - rebote(q, .5)))
    if t < b + .3: pega(im, teresita("pie"), 226, 112)
    else: pega(im, teresita("senala"), 140, 112)
    return tiembla(im, t, b + .18, 5)


son(cuando(20, "en una caja") + .05, "canon", .7); son(cuando(20, "en una caja") + .1, "golpe", 1.4); son(cuando(20, "en una caja") + 1.0, "zas", .7); son(cuando(20, "Con una") + .15, "pop")


def s_centimo(t):
    a, b = cuando(21, "un solo") - .1, cuando(21, "lo perdía") - .1; im = giro(t, "wine", "choco", 4); d = lapiz(im); d.polygon([(110, 150), (274, 150), (290, 172), (94, 172)], fill=C["red"], outline=C["ink"]); d.rectangle((104, 168, 280, 174), fill=C["gold"], outline=C["ink"]); d.rectangle((128, 174, 256, H), fill=C["brown"], outline=C["ink"]); q = t - b
    if q < .15: pega(im, onza(26), 164, 98); s = palma6(); s = gira(s, -90); y = -40 + 90 * cl((t - ini(21)) / max(.4, b - ini(21))); pega(im, s, 178, y); rotulin(im, 306, 24, 130, "HERENCIA", "100 MILL.", "gold", 8)
    else: rotulin(im, 306, 24, 130, "HERENCIA", "0", "red", 16); cruz(im, 192, 124, 26, 8) if q > .3 else None; humo(im, 192, 124, q - .1, .7)
    if 0 < q < .12: lapiz(im).rectangle((0, 0, W, H), fill=C["red"])
    return tiembla(im, t, b + .1, 6)


[son(ini(21) + k * .22, "tic", 1.0 + k * .05) for k in range(7)]; son(cuando(21, "lo perdía"), "sirena", .8); son(cuando(21, "lo perdía") + .1, "canon", .8)


def s_prestas(t):
    b, c = cuando(22, "y no los") - .1, cuando(22, "¿Me") - .1; im = alcoba_h().copy(); pega(im, gran_caja(), 232, 30); pega(im, cartela("NO TOCAR"), 250, 70) if t > b else None; cara(im, teresa, 92, 78, t, None, "pillo", 1 if t < b else 0, guino=t > fin(22) + .2 and t < fin(22) + .7)
    if t > c: k = sale(t - c, .3); pega(im, palma6(), 186, 136 + 60 * (1 - k)); dice(im, 70, 34, ["¿ME PRESTAS ALGO?"], 70)
    elif t < b: dice(im, 84, 34, ["100 MILLONES"], 56)
    return im


son(cuando(22, "y no los"), "pop"); son(cuando(22, "¿Me") + .05, "pop", 1.2); son(fin(22) + .2, "brillo", .7)
P += [(15, 0, s_heredado), (16, 0, s_version1), (17, 0, s_version23), (18, 0, s_cienm), (19, 0, s_testamentos), (20, 0, s_encasa), (21, 0, s_centimo), (22, 0, s_prestas)]

# ============ 4. TRES MIL O TRES MILLONES ============
def s_prestaban(t):
    b, c = cuando(23, "Claro") - .1, cuando(23, "Era la nuera") - .1; im = velas(salon_h().copy(), t); pega(im, marco(retrato("suegro", 0, parpadeo(t), 0, "firme"), 104, 92, "pine"), 134, 8); n = int((t - ini(23)) / .42)
    for k in range(min(n, 18)): f, j = ((k // 6), k % 6); pega(im, franco(4), 262 + j * 20 - f * 3, 150 - f * 17)
    pega(im, teresita("senala", 0, True), 196, 112); Q = ("prestamista", "prestab", "banquero", "prestac", "duret", "picken")
    for k in range(8):
        x = 138 - k * 50 + ((t - ini(23)) * 60) % 50 if t < fin(23) + .2 else 138 - k * 50; q = Q[(k - int((t - ini(23)) * 60 / 50)) % 6]; pega(im, anda(q, t + k * .13), x, 112); pega(im, saca(), x + 20, 134)
    if t > c: entra(im, placa("EL SUEGRO", "ink", "gold"), t, c, 146, 98, 0, 40); brillos(im, t, ((138, 16), (240, 24)))
    return im


[son(ini(23) + .2 + k * .42, "moneda", .7) for k in range(8)]; son(cuando(23, "Era la nuera"), "brillo", .8)


def s_abogado6(t): im = sala6().copy(); cara(im, "waldeck", 132, 74, t, None, "normal", 0); estrado(im, 192, 220, 176); entra(im, placa("UN ABOGADO", "ink", "cream"), t, ini(24) + .1, 262, 70, 120); return im


son(ini(24), "zas", .6)


def persiana(im, k, s=None, col="slate", luz_="grey"):
    """Persiana de la ventanilla; k 0-1 la baja."""
    if k <= 0: return
    d = lapiz(im); y = 37 + int(120 * k); d.rectangle((121, 37, 263, y), fill=C[col]); [d.line((121, yy, 263, yy), fill=C[luz_]) for yy in range(y % 9 + 36, y, 9)]; d.rectangle((121, y - 6, 263, y), fill=C["ink"]); texto(im, 193, y - 66, s, 32, "red", "cream", True) if s and k > .9 else None


def s_tresmil(t):
    a, b = cuando(25, "tres mil") - .1, cuando(25, "y le dicen") - .05; im = taquilla().copy(); g = im.crop((121, 37, 264, 158)); im2 = im.copy(); cara(im2, "banquero", 132, 34, t, None, "firme", -1); im.paste(im2.crop((121, 37, 264, 158)), (121, 37)); persiana(im, rebote(t - b, .35) if t > b else 0, "NO"); mostrador(im, 160)
    cara(im, "abuelo", 6, 76, t, None, "normal" if t < b else "pena", 1); dice(im, 14, 30, ["3.000, POR", "FAVOR"], 60) if a < t < b else None; return tiembla(im, t, b + .15, 5)


son(cuando(25, "tres mil"), "pop"); son(cuando(25, "y le dicen") + .08, "golpe", 1.6)


def s_tresmillones(t):
    a, b = cuando(26, "tres millones") - .1, cuando(26, "y lo reciben") - .1; im = taquilla("BANCO", "gold", "sand", "wine", "red").copy() if t > b else taquilla().copy(); im2 = im.copy(); cara(im2, "banquero", 132, 34, t, None, "susto" if t < b else "pillo", -1); im.paste(im2.crop((121, 37, 264, 158)), (121, 37)); persiana(im, 1 - sale(t - a - .3, .3), "NO" if t < a + .3 else None); mostrador(im, 160); d = lapiz(im)
    if t > b: k = sale(t - b, .5); d.polygon([(168, 158), (216, 158), (216 + 90 * k, 158 + 58 * k), (168 - 90 * k, 158 + 58 * k)], fill=C["red"], outline=C["ink"]); d.line([(172, 158), (172 - 86 * k, 158 + 58 * k)], fill=C["gold"], width=3); d.line([(212, 158), (212 + 86 * k, 158 + 58 * k)], fill=C["gold"], width=3); confeti(im, t, b, 50)
    cara(im, "prestac", 4, 78, t, None, "pillo", 1); dice(im, 8, 38, ["3.000.000"], 60) if a < t < b + .2 else None; dice(im, 268, 60, ["PASE,", "PASE"], 4) if t > b + .4 else None; return im


def confeti(im, t, t0, n=60, v=70):
    d = lapiz(im)
    for k in range(n):
        q = t - t0 - (k % 9) * .06; x = (k * 61) % W + 8 * math.sin(t * 3 + k); y = -10 - (k * 37) % 120 + v * q * (1 + (k % 5) * .15)
        if 0 < q and y < H: w = 1 + abs(3 * math.sin(t * 6 + k)); d.rectangle((x, y, x + w, y + 3), fill=C[("red", "gold", "mint", "sky", "blush")[k % 5]])


son(cuando(26, "tres millones"), "pop"); son(cuando(26, "tres millones") + .3, "telon", .8); son(cuando(26, "y lo reciben"), "viva", .7); son(cuando(26, "y lo reciben"), "brillo")


@lru_cache(None)
def vinetas6():
    a = _mansion("dia").resize((192, 108), Image.NEAREST).crop((8, 6, 184, 78)); b = _prado().crop((0, 60, 176, 132)).copy(); pega(b, castillo6(), 34, -4)
    c = cielo_dia().crop((0, 60, 176, 132)).copy(); d = lapiz(c); d.polygon([(0, 34), (60, 20), (120, 30), (176, 16), (176, 72), (0, 72)], fill=C["mint"]); [(d.line((x, 40 + y * 12, x + 14, 40 + y * 12), fill=C["brown"]), d.ellipse((x, 32 + y * 12, x + 13, 42 + y * 12), fill=C["green"], outline=C["pine"]), [d.point((x + 3 + q * 3, 38 + y * 12 + q % 2), fill=C["mag"]) for q in range(3)]) for y in range(3) for x in range(-6 + y * 7, 176, 20)]
    e = palcos().resize((192, 108), Image.NEAREST).crop((8, 2, 184, 74)).copy(); s = reduce(teresa(), 34, 40); pega(e, s, 78, 14); d = lapiz(e); d.rectangle((68, 41, 116, 47), fill=C["gold"]); return a, b, c, e


def s_compras(t):
    T = [cuando(27, w) - .1 for w in ("se compraron", "Un castillo", "Viñedos", "Un palco")]; im = giro(t, "wine", "choco", 3); V = vinetas6(); S = ("MANSIÓN", "CASTILLO", "VIÑEDOS", "ÓPERA"); q = 0 if t < T[1] else sale(t - T[1], .3)
    if q < 1: [pega(im, franco(4), 210 + (k % 3) * 20 + (k // 3) * 4, 158 - (k // 3) * 17 + 170 * q) for k in range(int(14 * cl((t - ini(27)) / 1.4)))]; cara(im, teresa, 262, 78 + 150 * q, t, None, "pillo", -1)
    for k in range(4):
        if t > T[k]: v = capa(182, 78); d = lapiz(v); d.rectangle((0, 0, 181, 77), fill=C["gold"], outline=C["ink"]); v.paste(V[k], (3, 3)); pega(v, placa(S[k], "ink", "gold"), 4, 58); q = 1 - sale(t - T[k], .3); pega(im, v, (6, 196)[k % 2] + (-200, 200)[k % 2] * q, (12, 96)[k // 2])
    return im


[son(cuando(27, w), n, .8) for w, n in (("se compraron", "golpe"), ("Un castillo", "golpe"), ("Viñedos", "golpe"), ("Un palco", "golpe"))]


def s_intereses(t):
    b = cuando(28, "Con el") - .1; im = giro(t, "dusk", "navy", 5); P_ = ("prestab", "prestac"); cara(im, "prestab", 0, 80, t, None, "normal", 1); cara(im, "prestac", 264, 80, t, None, "pillo", -1); cara(im, teresa, 132, 76, t, None, "pillo", -1 if int(t * 3) % 2 else 1); d = lapiz(im); entra(im, placa("INTERESES", "white", "red"), t, ini(28) + .1, 14, 50, -120)
    if t > b: entra(im, placa("PRÉSTAMO NUEVO", "ink", "gold"), t, b, 252, 50, 160); vuelan(im, franco(), t, b, (300, 120), (212, 110), 6, .3, 24, .5, 60); vuelan(im, franco(), t, b + .25, (172, 110), (82, 120), 6, .3, 24, .5, 60)
    return im


son(ini(28), "pop"); [son(cuando(28, "Con el") + k * .3, "papel", .8) for k in range(5)]


def s_frase(t):
    a, b = ini(29), cuando(29, "«Pues") - .1; q = t - b; im = velas(salon_h().copy(), t); cara(im, "prestamista", 22, 60, t, 29 if t > b else None, "firme" if t > b else "normal", 1); cara(im, teresa, 246, 60, t, None, "firme" if t < b else "susto" if q < 1.0 else "pillo", -1); mantel(im, t, 166)
    if t > b:
        s = "PUES ABRA LA CAJA."; dice(im, 112, 40, [s], 14)
        if q > .95: k = sale(q - .95, .25); pega(im, abanico(q5(k), 88), 98 + 150 * (1 - k), 10 + 40 * (1 - k)); return tiembla(im, t, b + 1.1, 3)
    return im


son(cuando(29, "«Pues") - .1, "pop", 1.3); son(cuando(29, "«Pues") + .85, "zas", 1.4)
P += [(23, 0, s_prestaban), (24, 0, s_abogado6), (25, 0, s_tresmil), (26, 0, s_tresmillones), (27, 0, s_compras), (28, 0, s_intereses), (29, 0, s_frase)]


# ============ 5. LOS SOBRINOS ============
@lru_cache(None)
def sombra6(k, enfado=0):
    """Silueta de un sobrino que no existe, a trazos; enfado le pone cejas."""
    s = silueta(hermano(k, 1), "coal", "ice"); a = np.array(s); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]; m = (a[..., :3] == np.array(C["ice"][:3])).all(-1) & ((xx + yy) // 4 % 2 == 0); a[m] = C["coal"]; s = Image.fromarray(a); d = lapiz(s)
    if enfado: [d.line(q, fill=C["red"], width=4) for q in ((42, 48, 56, 56), (78, 48, 64, 56))]; [d.rectangle((x, 60, x + 4, 64), fill=C["white"]) for x in (49, 67)]
    else: texto(s, 61, 50, "?", 16, "ice", None, True)
    return s


def s_pleito(t):
    b = cuando(30, "Así que") - .1; c = cuando(30, "lo mejor") - .1
    if t < b:
        im = velas(salon_h().copy(), t); pega(im, gran_caja(0, 0, t > c + .6), 132, 26); d = lapiz(im)
        for k, (y, a) in enumerate(((56, 12), (104, -9))): q = t - c - k * .3; s = capa(320, 26); e = lapiz(s); e.rectangle((0, 2, 319, 23), fill=C["gold"], outline=C["ink"]); [texto(s, 32 + j * 66, 9, "PLEITO", 8, "ink", None, True) for j in range(5)]; s = gira(s, a); pega(im, s, 34 + (1 - 2 * k) * -400 * (1 - sale(q, .3)), y - 30) if q > 0 else None
        return im
    im = giro(t, "navy", "ink", 4); q = t - b; [pega(im, marco(sombra6(k, t > cuando(30, "enfadarse") - .4), 118, 118, "slate"), (34, 218)[k] + (2 * math.sin(t * 40) if t > cuando(30, "enfadarse") - .4 else 0), 22 - 150 * (1 - rebote(q - k * .15, .5))) for k in range(2)]; return im


son(cuando(30, "lo mejor"), "zas"); son(cuando(30, "lo mejor") + .3, "zas"); [son(cuando(30, "Así que") + .15 + k * .15, "golpe", .6) for k in range(2)]; son(cuando(30, "enfadarse") - .4, "trueno", .6)


def s_noexisten(t):
    b = cuando(31, "Pero eso") - .1; im = giro(t, "navy", "ink", 4) if t < b else velas(salon_h().copy(), t)
    if t < b: q = t - ini(31); [pega(im, sombra6(k), (50, 214)[k], 78 + 4 * math.sin(t * 3 + k)) for k in range(2) if q < 1.0 or int(q * 12) % 2]; return im
    q = t - b
    for k in range(2):
        on = q > .9 + k * .3; x = (30, 234)[k]; cara(im, HER(k, 1 if on else 0), x, 78 + 140 * (1 - sale(q - k * .1, .3)), t, None, "pillo" if on else "normal", 1 - 2 * k)
        if not on: e = cl((q - .5 - k * .3) / .4); pega(im, mechon(True), x + 30 - 60 * (1 - e), -50 + 174 * e) if e > 0 else None; pega(im, mechon(False), x + 70 + 60 * (1 - e), -50 + 174 * e) if e > 0 else None
    entra(im, placa("PATILLAS POSTIZAS", "ink", "gold"), t, b + 1.4, 122, 30, 0, -50); return im


son(ini(31) + 1.0, "bip", .7); son(cuando(31, "Pero eso"), "zas"); son(cuando(31, "Pero eso") + .8, "pop", 1.2); son(cuando(31, "Pero eso") + 1.1, "pop", 1.2)


def s_parmentier(t):
    a, c = ini(32) + .1, cuando(32, "Parmentier") - .1; im = desp_proc().copy(); [cara(im, HER(k), (92, 10)[k] - 220 * (1 - sale(t - a - k * .25, .5)), 74, t, None, "firme", 1) for k in (1, 0)]; cara(im, "procurador", 252, 70, t, None, "normal", -1); mesa6(im, 176, 196, 390); pega(im, expediente(3, 60), 204, 142); pega(im, campanilla(), 348, 153)
    entra(im, placa("PARMENTIER", "ink", "gold"), t, c, 264, 6, 0, -40); return im


@lru_cache(None)
def campanilla(): c = capa(22, 24); d = lapiz(c); d.pieslice((2, 6, 19, 30), 180, 360, fill=C["gold"]); d.rectangle((1, 18, 20, 21), fill=C["sand"]); d.ellipse((8, 2, 13, 7), fill=C["gold"]); return contorno(c)


son(ini(32) + .1, "campana", .5); [son(ini(32) + .15 + k * .2, "paso", 1.0) for k in range(5)]; son(cuando(32, "Parmentier"), "pop")


def s_disfraz(t):
    b = cuando(33, "Eran los hermanos") - .1; im = desp_proc().copy() if t < b else giro(t, "red", "wine", 6); q = t - b
    if t < b: [cara(im, HER(k), (24, 128)[k], 78, t, None, "firme", 1) for k in range(2)]; cara(im, "procurador", 268, 78, t, None, "normal", -1); dice(im, 60, 34, ["SOMOS LOS CRAWFORD"], 60) if t > ini(33) + .4 and t < cuando(33, "y le") + .2 else None; en_mesa(im, expediente(4), t, cuando(33, "y le") - .1, 238, 150, -100, 0); return im
    for k in range(2): cara(im, HER(k, 2 if q < .7 else 0), (48, 216)[k], 78, t, None, "susto" if q < .7 else "pillo", 0, ojos=False if q < .7 else None); [pega(im, gira(mechon(j < 1), 300 * (q - .7) * (1 - 2 * j)), (48, 216)[k] + 26 + j * 50 + (2 * j - 1) * 50 * (q - .7), 128 + 200 * (q - .7) ** 2 - 40 * (q - .7)) for j in range(2) if .7 <= q < 1.7]
    [entra(im, placa(s, "ink", "gold"), t, b + .8 + k * .2, x, 50, 0, -90) for k, (s, x) in enumerate((("ROMAIN", 82), ("ÉMILE", 256)))]; return im


son(ini(33) + .4, "pop"); son(cuando(33, "y le"), "papel"); son(cuando(33, "Eran los hermanos"), "zas"); son(cuando(33, "Eran los hermanos") + .6, "caida", .8)


def s_viaje(t):
    b = cuando(34, "Siempre") - .1; im = desp_proc().copy(); cara(im, "procurador", 20, 78, t, None, "pena", 1)
    for x in (186, 276): pega(im, amplia(silla4(), 2), x, 92); telaranas(im, x + 10, 98, 26) if t > b else None
    [en_mesa(im, gira(postal6(k), (6, -5, 4, -7)[k]), t, b + k * .35, -4 + k * 97, (12, 20, 10, 18)[k], 0, -120) for k in range(4)]; return im


@lru_cache(None)
def postal6(k):
    c = capa(98, 60); d = lapiz(c); d.rectangle((1, 1, 96, 58), fill=C["white"], outline=C["ink"]); d.rectangle((5, 5, 92, 40), fill=C[("sky", "ice", "blue", "peach")[k]])
    if k == 0: pega(c, reduce(sanpablo(), 60, 34), 18, 6)
    elif k == 1: c.paste(rascacielos(5, 86, 34, "navy", "gold", (14, 32)), (6, 6), rascacielos(5, 86, 34, "navy", "gold", (14, 32)))
    elif k == 2: pega(c, reduce(velero(), 40, 36), 28, 4)
    else: d.polygon([(20, 40), (44, 12), (68, 40)], fill=C["sand"], outline=C["ink"]); d.polygon([(56, 40), (70, 22), (86, 40)], fill=C["tan"], outline=C["ink"]); d.ellipse((72, 8, 84, 20), fill=C["gold"])
    texto(c, 49, 46, ("LONDRES", "NUEVA YORK", "EN EL MAR", "EL CAIRO")[k], 8, "wine", None, True); return c


[son(cuando(34, "Siempre") + k * .35, "papel", .9) for k in range(4)]


def s_cartas6(t):
    a, b, c = cuando(35, "Casi") - .1, cuando(35, "Siempre con") - .1, cuando(35, "Y se las") - .1
    if t < b:
        im = desp_proc().copy(); k = cl((t - ini(35)) / (b - ini(35))); cara(im, "procurador", 132, 76 + 6 * k, t, None, "susto", 0); r = random.Random(7)
        for j in range(int(70 * k)): x, y = r.randint(-20, W - 30), 196 - (j // 9) * 13; q = cl((k * 70 - j) / 5); pega(im, gira(cartita(), r.randint(-25, 25)), x, y - 120 * (1 - q))
        rotulin(im, 326, 8, 104, "CARTAS", miles(3990 * cl((t - ini(35)) / (b - ini(35) - .2))), "gold", 16) if t > a - .4 else None; return im
    if t < c:
        im = escritorio().copy(); llama(im, 28, 14, t)
        for k, (x, y, a_) in enumerate(((60, 22, 5), (196, 16, -6), (110, 92, -3))): s = capa(150, 74); d = lapiz(s); d.rectangle((1, 1, 148, 72), fill=C["cream"], outline=C["ink"]); [garabato(d, 12, 18 + j * 13, 118) for j in range(4)]; pega(im, gira(s, a_), x, y)
        pega(im, amplia(lupa(16), 2), 150 + 70 * math.sin((t - b) * 2.2), 50 + 26 * math.cos((t - b) * 2.6)); return im
    im = velas(salon_h().copy(), t); cara(im, "frederic", 24, 74, t, None, "firme", 1); [pega(im, figura(q, "sentado", 0, True), 214 + k * 76, 104) for k, q in enumerate(("romain", "emile"))]; mesa6(im, 164, 196, 390)
    [pega(im, gira(reduce(pluma_(), 22, 31), 8 * math.sin(t * 14 + k)), 216 + k * 76, 134) for k in range(2)]; dice(im, 118, 40, ["ESTIMADO", "PROCURADOR:"], 8) if t < cuando(35, "El marido") else None; entra(im, placa("EL MARIDO", "ink", "gold"), t, cuando(35, "El marido") - .1, 46, 50, -150); return im


@lru_cache(None)
def cartita(): c = capa(50, 32); d = lapiz(c); d.rectangle((1, 1, 48, 30), fill=C["cream"]); d.line([(1, 1), (24, 17), (48, 1)], fill=C["tan"]); d.ellipse((20, 13, 28, 21), fill=C["red"]); return contorno(c)


def garabato(d, x, y, w, col="navy"): P_ = [(x + q, y + (3 if q % 14 < 7 else -3) * math.sin(q * .9 + y)) for q in range(0, w, 2)]; d.line(P_, fill=C[col])


[son(ini(35) + k * .19, "papel", .6) for k in range(14)]; son(cuando(35, "Siempre con"), "pop"); [son(cuando(35, "Y se las") + k * .3, "pluma", .8) for k in range(5)]; son(cuando(35, "El marido"), "pop")


def s_doble(t):
    T = [cuando(36, w) - .1 for w in ("Se demandaba", "se indignaba", "y se contestaba")]; im = Image.new("RGBA", (W, H), C["navy"]); im.paste(Image.new("RGBA", (192, H), C["wine"]), (192, 0)); d = lapiz(im); [d.line((x, 0, x, 160), fill=C["blue" if x < 192 else "mag"]) for x in range(8, W, 16)]; d.line((192, 0, 192, H), fill=C["gold"], width=4)
    n = sum(t > a for a in T); lado = 0 if t < T[0] and int((t - ini(36)) / .9) % 2 == 0 else 1 if t < T[0] else (n + 1) % 2; u = min([t - a for a in T if t > a] or [((t - ini(36)) % .9)]); y = 66 + 40 * (1 - sale(u, .2)); g = "firme" if n in (1, 2) else "pillo"
    cara(im, "frederic" if not lado else "fredericb", (36, 228)[lado], y, t, None, g, 1 - 2 * lado); humo(im, (288, 96)[lado], 120, u, .4); mesa6(im, 164); lapiz(im).line((192, 158, 192, H), fill=C["gold"], width=4)
    entra(im, placa("HUMBERT", "white", "blue"), t, ini(36), 60, 26, 0, -40); entra(im, placa("CRAWFORD", "white", "mag"), t, ini(36) + .1, 250, 26, 0, -40)
    if n and u < 1.4: dice(im, (134, 122)[lado], 56, [("¡LE DEMANDO!", "¡QUÉ FALTA!", "¡PROTESTO!")[n - 1]], (6, 92)[lado])
    return im


[son(ini(36) + .9 * k, "zas", .5) for k in range(3)]; [son(cuando(36, w), "zas") for w in ("Se demandaba", "se indignaba", "y se contestaba")]; [son(cuando(36, w) + .1, "pop") for w in ("Se demandaba", "se indignaba", "y se contestaba")]


def s_ajedrez(t):
    b = cuando(37, "siempre") - .1; im = giro(t, "pine", "green", 3); cara(im, "frederic", 10, 56, t, None, "pillo", 1); cara(im, "fredericb", 254, 56, t, None, "susto" if t > b else "normal", -1); d = lapiz(im)
    for j in range(4):
        for k in range(8): x0, x1 = 112 - j * 9 + k * (20 + j * 2.25), 112 - j * 9 + (k + 1) * (20 + j * 2.25); d.polygon([(x0, 118 + j * 14), (x1, 118 + j * 14), (x1 + (k - 3) * 2.2, 132 + j * 14), (x0 + (k - 4) * 2.2, 132 + j * 14)], fill=C["cream" if (j + k) % 2 else "choco"])
    q = cl((t - b) / .4); [pieza6(im, x, y, c, r) for x, y, c, r in ((136, 128, "white", 0), (128, 150, "white", 1), (240, 128, "ink", 0), (258, 146, "ink", 0), (222, 146, "ink", 1) if q < 1 else (222, 300, "ink", 1), (160 + 62 * q, 148 - 40 * math.sin(q * math.pi), "white", 0))]
    dice(im, 118, 50, ["¡LO SABÍA!"], 8) if t > b + .5 else None; return tiembla(im, t, b + .4, 3)


def pieza6(im, x, y, col, rey=0):
    d = lapiz(im); o = "grey" if col == "ink" else "ink"; h = 34 if rey else 24; d.polygon([(x - 8, y), (x + 8, y), (x + 4, y - h + 10), (x - 4, y - h + 10)], fill=C[col], outline=C[o]); d.ellipse((x - 6, y - h, x + 6, y - h + 12), fill=C[col], outline=C[o]); d.rectangle((x - 9, y - 3, x + 9, y + 2), fill=C[col], outline=C[o])
    if rey: d.line((x, y - h - 8, x, y - h), fill=C["gold"], width=2); d.line((x - 3, y - h - 5, x + 3, y - h - 5), fill=C["gold"], width=2)


son(cuando(37, "siempre") + .3, "golpe", .9); son(cuando(37, "siempre") + .4, "pop")
P += [(30, 0, s_pleito), (31, 0, s_noexisten), (32, 0, s_parmentier), (33, 0, s_disfraz), (34, 0, s_viaje), (35, 0, s_cartas6), (36, 0, s_doble), (37, 0, s_ajedrez)]

# ============ 6. EL NOVIO QUE NO EXISTE ============
def s_acuerdo(t):
    b, c = cuando(38, "Los sobrinos") - .1, cuando(38, "a cambio") - .1
    if t < b: im = sala6().copy(); cara(im, "frederic", 20, 60, t, None, "firme", 1); cara(im, "pouillet", 244, 60, t, None, "firme", -1); estrado(im, 192, 372, 172); dice(im, 104, 34, ["¡QUE NO!"], 8) if int((t - ini(38)) * 2.2) % 2 == 0 else dice(im, 196, 34, ["¡QUE SÍ!"], 62); return im
    im = escritorio().copy(); llama(im, 28, 14, t); s = hoja_letras((("RENUNCIAMOS A", "ink"), ("LA HERENCIA", "ink"), None) + ((("A CAMBIO DE:", "ink"), ("UNOS MILLONES", "red")) if t > c else ()), 170, 150, "ACUERDO", "navy", 16).copy(); garabato(lapiz(s), 96, 138, 60); en_mesa(im, s, t, b, 60, 12, -240, 0, 3)
    if t > c: [en_mesa(im, franco(5), t, c + .2 + k * .15, 256 + (k % 2) * 44, 112 - (k // 2) * 22, 140, 0) for k in range(6)]
    return im


[son(ini(38) + k * .45, "pop", .7) for k in range(4)]; son(cuando(38, "Los sobrinos"), "papel", 1.2); [son(cuando(38, "a cambio") + .2 + k * .15, "moneda", .6) for k in range(6)]


def s_clausula(t):
    b, c = cuando(39, "La hermana") - .1, cuando(39, "con un Crawford") - .1
    if t < b:
        im = escritorio().copy(); s = hoja_letras((None,) * 6, 250, 150, "ACUERDO", "navy", 16).copy(); texto(s, 126, 134, ". . . . . .", 8, "tan", None, True); pega(im, s, 66, 12); q = sale(t - ini(39), .8); x, y = 250 - 58 * q, 40 + 92 * q; pega(im, amplia(lupa(18), 2), x - 38, y - 38); d = lapiz(im)
        if q > .95: d.ellipse((x - 30, y - 30, x + 29, y + 29), fill=C["cream"], outline=C["tan"]); texto(im, x, y - 14, "SI HAY", 8, "red", None, True); texto(im, x, y - 1, "BODA", 8, "red", None, True)
        return im
    im = pared("mag", "blush").copy(); cara(im, "marie", 60, 76, t, None, "susto" if t > c else "normal", 1); en_mesa(im, traje_novio(), t, c, 204, 76 + 2 * math.sin(t * 3), 180, 0); pega(im, ramo(), 176, 128) if t > c + .3 else None; entra(im, placa("LA HERMANA", "ink", "gold"), t, b + .1, 76, 46, 0, -80); entra(im, placa("UN CRAWFORD", "ink", "cream"), t, c + .2, 222, 60, 160); return im


son(ini(39) + .7, "brillo", .7); son(cuando(39, "La hermana"), "zas", .7); son(cuando(39, "con un Crawford"), "pop", 1.2)


def s_noquiere(t): im = pared("mag", "blush").copy(); cara(im, novia, 60, 72, t, None, "firme", 0); pega(im, traje_novio(True, True), 206, 76); pega(im, ramo(True), 180, 122); dice(im, 142, 46, ["NO."], 6) if t > ini(40) + .55 else None; return im


son(ini(40) + .55, "pop", 1.3); son(ini(40) + .7, "caida", .5)


def s_estudiar(t):
    im = sala6().copy(); q = t - ini(41); [cara(im, j, (4, 132, 260)[k], 52, t, None, "susto" if q > 1.4 else "firme", (1, 0, -1)[k]) for k, j in enumerate(("jf0", "jf1", "jf2"))]; estrado(im, 192, 372, 164); n = 3 + int(cl(q / 2.6) * 7)
    pega(im, expediente(n, 100), 138, 164 - expediente(n, 100).height + 4); return tiembla(im, t, ini(41) + 2.6, 3)


[son(ini(41) + .3 + k * .37, "golpe", .5 + k * .07) for k in range(7)]


def s_absurdo(t):
    F = (("UN ACUERDO", "Si un acuerdo", "", ""), ("UN DINERO", "sobre un dinero", "NO HAY", "que no hay"), ("UNA BODA", "se rompe por", "NO ESCRITA", "que nadie"), ("UN NOVIO", "con un novio", "NO EXISTE", "que no existe")); im = pizarra().copy(); d = lapiz(im)
    for k, (a, w, b, v) in enumerate(F):
        q = t - cuando(42, w) + .1; y = 16 + k * 40
        if q < 0: continue
        d.rectangle((24, y, 24 + 136 * sale(q, .3), y + 30), outline=C["cream"], width=2); texto(im, 34, y + 12, a, 8, "cream", None); d.line((92, y + 30, 92, y + 40), fill=C["cream"], width=2) if k < 3 and t > cuando(42, F[k + 1][1]) - .1 else None
        if v and t > cuando(42, v) - .1: cruz(im, 184, y + 15, 10, 4); texto(im, 200, y + 12, b, 8, "gold", None)
    presentador(im, 284, 84, t, 42, "pillo", -1); return im


for w, n in (("Si un acuerdo", "tecla"), ("sobre un dinero", "tecla"), ("que no hay", "tacha"), ("se rompe por", "tecla"), ("que nadie", "tacha"), ("con un novio", "tecla"), ("que no existe", "tacha")): son(cuando(42, w), n, 1.2)


def s_esperanza(t):
    b, c = cuando(43, "Y explicó") - .1, cuando(43, "no perdía") - .1; im = sala6().copy(); cara(im, "pouillet", 30, 62, t, None, "firme" if t < b else "pena", 1 if t > b else 0)
    if t > b: k = sale(t - b, .4); pega(im, traje_novio(), 226 + 160 * (1 - k), 62 + 2 * math.sin(t * 3)); pega(im, gira(ramo(), 6 * math.sin(t * 4)), 196 + 160 * (1 - k), 106); [pega(im, corazon6(), 230 + 30 * math.sin(t * 1.5 + j * 2), 66 - ((t * 26 + j * 24) % 60)) for j in range(3) if t > c]
    estrado(im, 192, 372, 172); entra(im, placa("DE LOS MEJORES", "ink", "gold"), t, cuando(43, "de los mejores") - .1, 36, 34, -180) if t < b else None; dice(im, 104, 30, ["¡AÚN TIENE", "ESPERANZA!"], 12) if t > c else None; return im


son(cuando(43, "de los mejores"), "pop"); son(cuando(43, "Y explicó") + .1, "zas", .8); son(cuando(43, "no perdía"), "brillo")


def s_tribunales(t):
    T = (ini(44) - .05, cuando(44, "Cuatro años") - .1, ini(45) - .05); V = (cuando(44, "valía") - .05, cuando(44, "lo mismo") - .05, cuando(45, "lo mismo") - .05); S = ("TRIBUNAL", "APELACIÓN", "SUPREMO"); im = Image.new("RGBA", (W, H), C["ink"]); u = cuando(45, "Muy") - .1
    for k in range(3):
        x = 4 + k * 128; on = t > T[k]; v = sala6().crop((132, 0, 252, 172)).copy(); y = 46 - (3 * abs(math.sin((t - u) * 6)) if u < t < u + 1.2 else 0); cara(v, ("jf0", "jf1", "jf2")[k], 0, y, t, None, "firme", 0); d = lapiz(v); d.rectangle((0, 146, 120, 172), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 142, 120, 148), fill=C["tan"], outline=C["ink"])
        v = v if on else tinte(v, "ink", .72); pega(im, v, x, 6); d = lapiz(im); d.rectangle((x, 6, x + 119, 178), outline=C["gold" if on else "slate"], width=3); pega(im, placa(S[k], "ink", "gold" if on else "slate"), x + 60 - ancho(S[k]) // 2 - 4, 10)
        if t > V[k]: sella(im, "VALE", t, V[k], x + 60, 161, "green", (6, -5, 6)[k], 16)
    k = sum(t > a for a in T) - 1; q = cl((t - T[k]) / .5) if k > 0 else 1; e = expediente(3 + 2 * k, 60); x0 = 4 + (k - (1 - q)) * 128 + 26
    if k > 0 and q < 1: pega(im, e, x0, 90 - 60 * math.sin(q * math.pi) - e.height // 2)
    return tiembla(im, t, max([a for a in V if t > a] or [-9]) + .05, 2)


for k, (n, w) in enumerate(((44, "valía"), (44, "lo mismo"), (45, "lo mismo"))): son(cuando(n, w), "maza", 1.1); son(cuando(n, w) + .05, "sello", .8)
son(cuando(44, "Cuatro años"), "zas"); son(ini(45), "zas")


def s_truco6(t):
    b, c = cuando(46, "Si tres") - .1, cuando(46, "¿quién") - .1; n = 0 if t < b else min(3, 1 + int((t - b) / .55)); im = giro(t, "gold", "orange", 5) if n == 3 else giro(t, "wine", "choco", 5); pega(im, gran_caja(0, n), 131, 24)
    if n == 3: brillos(im, t, ((124, 24), (258, 40), (120, 130), (264, 120)))
    if t > c: [cara(im, q, x + s * 150 * (1 - sale(t - c - k * .12, .35)), 86 + 3 * abs(math.sin(t * 4 + k)), t, None, "pillo", 1 if s < 0 else -1) for k, (q, x, s) in enumerate((("prestab", 0, -1), ("prestac", 264, 1)))]; dice(im, 14, 48, ["SERÁ VERDAD"], 40) if t > c + 1.0 else None
    return tiembla(im, t, b + .55 * max(0, n - 1) + .05, 3) if t > b else im


[son(cuando(46, "Si tres") + k * .55, "sello", 1.1) for k in range(3)]; son(cuando(46, "Si tres") + 1.2, "brillo"); son(cuando(46, "¿quién"), "zas", .7); son(cuando(46, "¿quién") + 1.0, "pop")


@lru_cache(None)
def libro_abierto(w=320, h=140):
    c = capa(w + 4, h + 6); d = lapiz(c); d.rectangle((1, 5, w + 1, h + 4), fill=C["wine"], outline=C["ink"]); [d.rectangle((7 - k, 2 + k, w - 5 + k, h - 2 + k), fill=C["cream" if k else "white"], outline=C["tan"]) for k in (2, 1, 0)]; d.polygon([(w // 2 - 14, 3), (w // 2, 9), (w // 2 + 14, 3), (w // 2 + 14, h - 3), (w // 2, h + 2), (w // 2 - 14, h - 3)], fill=C["sand"]); d.line((w // 2, 8, w // 2, h + 1), fill=C["brown"], width=2); return contorno(c)


def s_fortuna(t):
    a, b, c = ini(47), cuando(47, "la fortuna no") - .1, cuando(47, "La fortuna era") - .1
    if t < c:
        im = tinte(estantes().crop((60, 0, 60 + W, H)), "ink", .45); pega(im, libro_abierto(), 30, 22 + 200 * (1 - sale(t - a, .4))); d = lapiz(im)
        if t > a + .4: [d.line((50, 44 + k * 10, 160 - (k * 37) % 30, 44 + k * 10), fill=C["grey"]) for k in range(11)]
        if t > b: [texto(im, 268, 44 + k * 14, s, 8, "ink", None, True) for k, s in enumerate(("LA FORTUNA", "NO ESTABA", "AL FINAL", "DEL PLEITO")) if t > b + k * .45]
        return im
    im = giro(t, "gold", "orange", 5); q = t - c; [texto(im, 193, y + 4 * (1 - sale(q - d0, .2)), s, 32 if k else 16, "white" if k else "cream", centro=True, sombra="wine") for k, (s, y, d0) in enumerate((("LA FORTUNA ERA", 46, 0), ("EL PLEITO", 84, .7))) if q > d0]; return tiembla(im, t, c + .75, 5)


son(ini(47), "papel", 1.2); [son(cuando(47, "la fortuna no") + k * .45, "pluma", .8) for k in range(4)]; son(cuando(47, "La fortuna era"), "pop"); son(cuando(47, "La fortuna era") + .65, "canon", 1.0)
P += [(38, 0, s_acuerdo), (39, 0, s_clausula), (40, 0, s_noquiere), (41, 0, s_estudiar), (42, 0, s_absurdo), (43, 0, s_esperanza), (44, 0, s_tribunales), (46, 0, s_truco6), (47, 0, s_fortuna)]


# ============ 7. GANAR ES UN PROBLEMA ============
def s_ganado(t):
    b = cuando(48, "Ya podían") - .1; c = cuando(48, "abrir la caja") - .1; im = velas(salon_h().copy(), t); pega(im, gran_caja(), 132, 14); g = "pillo" if t < b else "susto"; salto = 6 * abs(math.sin(t * 7)) if t < b else 0
    cara(im, teresa, 20, 76 - salto, t, None, g, 0 if t < b else 1, ojos=None if t < b else False); cara(im, "frederic", 244, 76 - 6 * abs(math.cos(t * 7)) * (t < b), t, None, g, 0 if t < b else -1, ojos=None if t < b else False); confeti(im, min(t, b + .3) if t < b + .3 else b + .3, ini(48) + .3, 90)
    entra(im, placa("¡HEMOS GANADO!", "ink", "gold", t=16), t, cuando(48, "Habían") - .1, 76, 30, 0, -70) if t < b else None; dice(im, 116, 38, ["AY."], 8) if t > c else None; return im


son(cuando(48, "Habían"), "viva", .9); son(cuando(48, "Habían") + .1, "brillo"); son(cuando(48, "Ya podían"), "apaga", .9); son(cuando(48, "abrir la caja"), "pop")


def s_otro(t):
    a, b, c = cuando(49, "Otro pleito") - .1, cuando(49, "Para preguntar") - .1, cuando(49, "¿De la caja") - .1; im = sala6().copy(); cara(im, "jf0", 214, 40, t, None, "firme" if t < c else "susto", -1); estrado(im, 280, 200, 152)
    cara(im, teresa, 26, 76, t, None, "pillo", 1); k = sale(t - a, .3) if t > a else 0; pega(im, gira(palma6(), 90), 134, 200 - 118 * k); sella(im, "PLEITO N.º 2", t, a + .1, 290, 176, "red", 3, 8) if t < b else None; dice(im, 12, 30, ["¿DE DÓNDE SACO", "EL DINERO?"], 60) if b < t < c else None; dice(im, 26, 38, ["¿DE LA CAJA?"], 60) if t > c else None; return im


son(cuando(49, "Otro pleito"), "zas"); son(cuando(49, "Otro pleito") + .15, "sello"); son(cuando(49, "Para preguntar"), "pop"); son(cuando(49, "¿De la caja"), "pop")


@lru_cache(None)
def hucha6(k=2):
    c = capa(52, 40); d = lapiz(c); d.ellipse((4, 6, 42, 34), fill=C["blush"]); d.ellipse((36, 12, 50, 28), fill=C["blush"]); d.rectangle((44, 16, 51, 25), fill=C["peach"]); d.point([(47, 19), (47, 22)], fill=C["ink"]); d.polygon([(30, 9), (36, 2), (38, 11)], fill=C["blush"], outline=C["wine"]); [d.rectangle((x, 31, x + 5, 38), fill=C["blush"]) for x in (11, 31)]; d.line((17, 8, 27, 7), fill=C["ink"], width=2); d.ellipse((38, 14, 40, 16), fill=C["ink"]); d.arc((0, 14, 8, 24), 60, 300, fill=C["blush"], width=2); return amplia(contorno(c), k)


def s_sitio(t): im = giro(t, "navy", "dusk", 4); cara(im, "jf0", 24, 76, t, None, "susto", 1, ojos=False if int((t - ini(50)) * 5) % 4 else True); q = t - ini(50); en_mesa(im, hucha6(), t, ini(50) + .1, 206, 66, 160, 0); texto(im, 300, 34, "?", 32, "gold", centro=True) if q > .4 else None; return im


son(ini(50) + .1, "pop"); son(ini(50) + .4, "bip", .7)


def s_1896(t):
    b, c = cuando(51, "¿De dónde") - .1, cuando(51, "Y los sobrinos") - .1
    if t < c:
        im = sala6().copy(); cara(im, "jf0", 230, 54, t, None, "firme" if t < b else "pena", -1 if t < b else 0); estrado(im, 290, 180, 164); s = hoja_letras((None, None, None, None, None), 180, 142, "SENTENCIA 1896", "wine", 8); en_mesa(im, s, t, ini(51), 16, 14, -220, 0, 3); a = cuando(51, "de la caja") - .05; sella(im, "DE LA CAJA", t, a, 110, 98, "red", 6, 16); dice(im, 206, 24, ["¿DE DÓNDE", "SI NO?"], 60) if t > b else None; return tiembla(im, t, a + .1, 3)
    im = giro(t, "red", "wine", 6); d = lapiz(im); s = fin(51) - .9
    for k in range(2): x = (40, 224)[k]; y = 40 + 100 * (1 - sale(t - c - .15 - k * .15, .3)); d.rectangle((x + 58, y + 20, x + 62, 170), fill=C["brown"], outline=C["ink"]); pega(im, placa("RECURSO", "red", "cream", t=8), x + 24, y); cara(im, HER(k), x, 82, t, None, "firme", 0)
    sella(im, "POR SUPUESTO", t, s, 192, 22, "ink", 0, 8); return im


son(ini(51), "papel", 1.2); son(cuando(51, "de la caja"), "maza", 1.1); son(cuando(51, "¿De dónde"), "pop"); son(cuando(51, "Y los sobrinos"), "zas"); son(cuando(51, "Y los sobrinos") + .2, "pop")


def cena(t, q=1, postre=False, g=("pillo", "pillo", "normal", "normal")):
    im = velas(salon_h().copy(), t); cara(im, teresa, -8, 58, t, None, g[0], 1); cara(im, "frederic", 84, 58, t, None, g[1], 1); [cara(im, HER(k, q), 184 + k * 92, 58, t, None, g[2 + k], -1) for k in range(2)]; return im


def s_cena(t): q = t - ini(52); im = cena(t); mantel(im, t, 164); d = lapiz(im); d.rectangle((190, 142, 194, 164), fill=C["gold"]); d.rectangle((189, 132, 195, 142), fill=C["cream"], outline=C["ink"]); luz_vela6(im, 192, 130, t); entra(im, placa("LOS HUMBERT", "white", "blue"), t, ini(52) + .4, 44, 34, 0, -60); entra(im, placa("«LOS CRAWFORD»", "white", "mag"), t, cuando(52, "los invitaron") - .1, 220, 34, 0, -60); return im


def luz_vela6(im, x, y, t): d = lapiz(im); h = 6 + 2 * math.sin(t * 9); d.ellipse((x - 2, y - h, x + 2, y + 2), fill=C["gold"]); d.ellipse((x - 1, y - h / 2, x + 1, y + 1), fill=C["white"])


son(ini(52) + .4, "pop", .7); son(cuando(52, "los invitaron"), "pop", .7); son(ini(52) + 1.4, "brillo", .6)


@lru_cache(None)
def bandeja6(papel=True):
    c = capa(82, 40); d = lapiz(c); d.ellipse((2, 24, 79, 37), fill=C["ice"]); d.ellipse((10, 26, 71, 34), fill=C["grey"]); (d.polygon([(18, 8), (62, 4), (66, 27), (22, 30)], fill=C["cream"], outline=C["ink"]), [d.line((25, 14 + k * 5, 58, 11 + k * 5), fill=C["wine" if not k else "slate"]) for k in range(3)]) if papel else None; return contorno(c)


def s_postre(t):
    a, b, c = ini(53), cuando(53, "entró") - .1, cuando(53, "y les entregó") - .1; im = cena(t, 1, True, ("pillo", "pillo", "susto" if t > c else "normal", "susto" if t > c else "normal"))
    if t > b: y = 62 + 150 * (1 - sale(t - b, .4)); cara(im, "funcionario", 130, y - 24, t, None, "firme", 1)
    mantel(im, t, 164); en_mesa(im, tarta6(), t, a + .1, 34, 128, -140, 0)
    if t > b + .3: k = sale(t - c, .4) if t > c else 0; pega(im, bandeja6(), 156 + 60 * k, 126)
    entra(im, placa("CITACIÓN", "white", "red"), t, cuando(53, "una citación") - .1, 240, 34, 0, -60); return im


son(ini(53) + .1, "brillo", .7); son(cuando(53, "entró"), "zas"); [son(cuando(53, "entró") + k * .16, "paso") for k in range(3)]; son(cuando(53, "una citación"), "sello", 1.2)


def s_departe(t):
    q = t - ini(54); im = cena(t, 2, True, ("pillo", "pillo", "susto", "susto")); 
    if q > .9: cara(im, teresa, -8, 58, t, None, "pillo", 0, guino=q < 1.8)
    mantel(im, t, 164); s = capa(92, 44); d = lapiz(s); d.rectangle((1, 1, 90, 42), fill=C["cream"], outline=C["ink"]); texto(s, 46, 8, "CITACIÓN", 8, "wine", None, True); [d.line((10, 20 + k * 6, 80 - k * 12, 20 + k * 6), fill=C["slate"]) for k in range(3)]; pega(im, gira(s, -4), 222, 142)
    if q > .5: [(lambda x, y: (lapiz(im).polygon([(x - 7, y - 18), (x + 7, y - 18), (x + 3, y - 4), (x - 3, y - 4)], fill=C["wine"], outline=C["ink"]), lapiz(im).line((x, y - 4, x, y + 8), fill=C["grey"], width=2)))(84 + s * (14 - 7 * abs(math.sin(q * 5))), 130) for s in (-1, 1)]
    entra(im, placa("PAGA: LA CASA", "ink", "gold"), t, ini(54) + .8, 36, 34, 0, -60); return im


son(ini(54), "pop"); son(ini(54) + .8, "moneda", 1.2); son(ini(54) + 1.0, "brillo", .8)
P += [(48, 0, s_ganado), (49, 0, s_otro), (50, 0, s_sitio), (51, 0, s_1896), (52, 0, s_cena), (53, 0, s_postre), (54, 0, s_departe)]

# ============ 8. EL TREN DEL SEÑOR MORGAN ============
def s_teatro6(t):
    im = velas(salon_h().copy(), t); pega(im, gran_caja(1 if t > fin(55) - .5 else 0), 210, 26); cara(im, teresa, 80, 72, t, None, "pillo", 0); telon(im, 1 - sale(t - ini(55) - .35, 1.1), t); return telon6(im)


son(ini(55), "campana", .6); son(ini(55) + .35, "telon", 1.1); son(fin(55) - .5, "cerrojo", .7)


def s_invita(t):
    b, c = cuando(56, "lo invitó") - .1, cuando(56, "con el señor") - .1; im = _prado().copy(); pega(im, castillo6(2), 6, 2); cara(im, "prestamista", 262, 82, t, None, "normal" if t < c else "susto", -1)
    if t > b: s = capa(170, 92); d = lapiz(s); d.rectangle((1, 1, 168, 90), fill=C["white"], outline=C["ink"]); d.rectangle((5, 5, 164, 86), outline=C["gold"], width=2); texto(s, 85, 13, "INVITACIÓN", 8, "wine", None, True); texto(s, 85, 32, "COMIDA EN EL", 8, "ink", None, True); texto(s, 85, 43, "CASTILLO", 8, "ink", None, True); (texto(s, 85, 60, "ASISTIRÁ:", 8, "slate", None, True), texto(s, 85, 72, "MR. MORGAN", 8, "red", None, True)) if t > c else None; en_mesa(im, s, t, b, 74, 74, 0, 150, 3)
    return im


son(cuando(56, "lo invitó"), "papel", 1.2); son(cuando(56, "con el señor"), "brillo")


def s_llega(t):
    b = cuando(57, "El hombre") - .1
    if t < b: im = giro(t, "gold", "orange", 5); pega(im, marco(retrato("morgan", 0, parpadeo(t), 0, "firme"), 126, 112, "navy"), 122, 8); entra(im, placa("MR. MORGAN", "ink", "gold"), t, ini(57) + .1, 150, 142, 0, 60); [pega(im, amplia(saca("$"), 2), (18, 290)[k], 80 + 130 * (1 - sale(t - ini(57) - .3 - k * .2, .3))) for k in range(2)]; return im
    q = t - b; im = anden(t, -720 + 440 * sale(q, 2.0), 20 * (1 - cl(q / 2.0)), 0b00100, 3); u = q - 1.3
    if u > 0: x = 150 + 26 * min(u, 1.6); pega(im, anda("prestamista", t) if u < 1.6 else figura("prestamista"), x, 112); pega(im, reduce(maletin(), 40, 32), x + 14, 152)
    return im


son(ini(57) + .1, "pop"); [son(ini(57) + .4 + k * .2, "moneda") for k in range(2)]; son(cuando(57, "El hombre"), "tren", 1.0); son(cuando(57, "El hombre") + 1.0, "silbato", .7); [son(cuando(57, "El hombre") + 1.3 + k * .22, "paso") for k in range(6)]


def panuelo6(im, x, y, t, k=1): d = lapiz(im); w = 5 * math.sin(t * 9); d.polygon([(x, y), (x + 9 * k, y - 8 + w), (x + 20 * k, y - 3 + w), (x + 16 * k, y + 6 + w), (x + 7 * k, y + 5)], fill=C["white"], outline=C["ink"])


def s_adios(t):
    a, b = ini(58), cuando(58, "diciendo") - .1; q = t - a; im = anden(t, -470 + 7 * q + 26 * max(0, q - .6) ** 2, 10 + 8 * q, 0, 3); humareda(im, 150 + 30 * q, 60, t, 6) if q < 2.2 else None; pega(im, teresita("senala"), 196, 112); panuelo6(im, 244, 138, t); x = -40 + 118 * cl(q / 1.8); pega(im, anda("prestamista", t) if q < 1.8 else figura("prestamista"), x, 112); pega(im, reduce(maletin(), 40, 32), x + 14, 152 + (30 * cl((q - 2.4) / .2) - 0 if q > 2.4 else 0) * .5)
    entra(im, placa("VACÍO", "white", "red"), t, a + 2.5, 300, 60, 100); return im


son(ini(58), "tren", 1.0); son(ini(58) + .3, "silbato", .8); [son(ini(58) + k * .22, "paso", .8) for k in range(8)]; son(ini(58) + 2.45, "golpe", .7)


def s_lastima(t):
    n = 59 if t < ini(60) - .1 else 60; im = anden(t, 900); q = t - ini(59); pega(im, coche_t(int(t * 8) % 4, 0), 190 + 90 * q, 86) if q < 3 else None; im.alpha_composite(_marquesina()) if q < 3 else None
    cara(im, teresa, 40, 76, t, n, "pena", 1); cara(im, "prestamista", 234, 76, t, None, "susto" if t < ini(60) + .8 else "pena", 1 if q < 1.5 else -1); panuelo6(im, 140, 120, t, 1); return im


son(ini(59), "pop", .7); son(ini(59) + .2, "tren", .5)


@lru_cache(None)
def papelera6(): c = capa(58, 62); d = lapiz(c); d.polygon([(3, 8), (54, 8), (46, 59), (11, 59)], fill=C["tan"]); [d.line((3 + k * 6, 8, 11 + k * 4, 59), fill=C["brown"]) for k in range(9)]; [d.line((4 + y // 9, y, 53 - y // 9, y), fill=C["brown"]) for y in range(16, 58, 9)]; d.ellipse((3, 3, 54, 13), fill=C["choco"], outline=C["tan"], width=2); return contorno(c)


def s_telegrama6(t):
    b = cuando(61, "Así que") - .1; c = cuando(61, "y prestó") - .1
    if t < b:
        q = t - ini(61); im = tinte(alcoba_h(), "ink", .5).copy(); a = np.array(im); yy, xx = np.mgrid[:H, :W]; m = (abs(xx - 262) < 26 + yy * .34) & (yy < 184); cl_ = np.array(alcoba_h()); a[m] = cl_[m]; g = np.array(tinte(alcoba_h(), "gold", .35)); a[m] = g[m]; im = Image.fromarray(a); pega(im, papelera6(), 234, 122); k = sale(q - .9, .5) if q > .9 else 0
        if k < .25: s = gira(reduce(telegrama5(("PARA MORGAN",), "NUEVA YORK", 150, 70), 40, 24), 24); pega(im, s, 244, 108)
        else: s = telegrama5(("SEÑOR MORGAN:", "VUELVA YA."), "NUEVA YORK", 170, 80); w, h = int(s.width * k), int(s.height * k); pega(im, gira(s.resize((w, h), Image.NEAREST), 5), 262 - w // 2, 118 - h)
        cara(im, "prestamista", 40, 78, t, None, "susto", 1); return im
    im = velas(salon_h().copy(), t); masc = int(t * 7) % 2 and t < c; cara(im, lambda bo, p, m, g: retrato("prestamista", .4 if masc else 0, p, m, g), 40, 56, t, None, "pillo", 1); d = lapiz(im); d.polygon([(76, 146), (124, 146), (116, 166), (84, 166)], fill=C["white"], outline=C["ink"]); cara(im, teresa, 226, 56, t, None, "pillo", -1); mantel(im, t, 164); vuelan(im, franco(), t, c, (120, 150), (260, 140), 6, .13, 50, .5)
    return im


son(ini(61) + .9, "brillo", 1.0); son(cuando(61, "Así que"), "zas", .6); [son(cuando(61, "y prestó") + k * .13, "papel") for k in range(5)]


def s_sobre6(t):
    b, c = cuando(62, "abría") - .1, cuando(62, "y sacaba") - .1; im = alcoba_h().copy(); pega(im, gran_caja(1 if t > b + .3 else 0, 0, False, int(cl((t - ini(62)) / 1.2) * 20)), 224, 28); d = lapiz(im)
    if t > b + .3: [d.line((236, 90 + s, 200, 90 + s * 3), fill=C["gold"], width=2) for s in (-20, 0, 20)]
    cara(im, teresa, 108, 78, t, None, "pillo", 1 if t < c + .4 else 0); cara(im, "prestab", -14, 78, t, None, "susto" if t > b + .3 else "normal", 1)
    if t > c: k = sale(t - c, .4); pega(im, gira(amplia(cartita(), 1), -8), 236 - 34 * k, 100 + 24 * k); pega(im, lacre(9), 246 - 34 * k + 2, 106 + 24 * k) if 0 else None
    return im


[son(ini(62) + k * .18, "engranaje", .5) for k in range(6)]; son(cuando(62, "abría") + .2, "cerrojo", 1.0); son(cuando(62, "y sacaba"), "papel", 1.2)


def s_cierra(t):
    b = cuando(63, "gritando") - .1; im = alcoba_h().copy(); pega(im, gran_caja(1), 224, 28); q = t - ini(63); x = -150 + 230 * sale(q, .7); d = lapiz(im)
    if q < .9: [d.line((x - 60 - k * 9, 96 + k * 18, x + 4, 96 + k * 18), fill=C["white"], width=2) for k in range(6)]
    s = hermano(0, 0, q5(boca(63, t)) if t > b else 0, False, 1, "susto"); pega(im, gira(s, 10 * (1 - cl(q / .9))), x, 78); dice(im, x + 50, 28, ["¡CIERRA!", "¡LO PERDEMOS", "TODO!"], 20) if t > cuando(63, "¡cierra") - .1 else None; return tiembla(im, t, cuando(63, "¡cierra"), 4)


son(ini(63), "zas", 1.3); son(ini(63) + .3, "caida", .5); son(cuando(63, "¡cierra"), "sirena", .5)


def s_propio(t):
    b = cuando(64, "el que pedía") - .1; c = cuando(64, "la cerrara") + .1; im = alcoba_h().copy(); q = t - c; x = 100 + 24 * cl((t - ini(64)) / .5); pega(im, gran_caja(0 if q > 0 else 1), 224, 28)
    cara(im, "prestab", x, 78, t, None, "susto" if q < 0 else "pena", 1); d = lapiz(im); [(d.line((x + 96, y, 246 - 4 * math.sin(t * 20) * (q < 0), y - 16), fill=C["brown"], width=13), d.ellipse((238, y - 25, 254, y - 8), fill=C["skin"], outline=C["ink"])) for y in (150,)]; cara(im, teresa, -12, 78, t, None, "pillo", 1); dice(im, x - 20, 38, ["¡CIERRE, POR DIOS!"], 70) if t > b else None; return tiembla(im, t, c, 5)


son(cuando(64, "el que pedía"), "pop"); son(cuando(64, "la cerrara") + .1, "golpe", 1.5); son(cuando(64, "la cerrara") + .15, "cerrojo", 1.2)


def s_aojo(t):
    b, c = cuando(65, "cincuenta") - .1, cuando(65, "A ojo") - .1; im = alcoba_h().copy() if t < c else giro(t, "navy", "dusk", 5)
    if t < c: pega(im, gran_caja(1), 224, 28); cara(im, "prestac", 110, 78, t, None, "susto", 1); rotulin(im, 92, 34, 170, "HE CONTADO", miles(50000000 * cl((t - ini(65)) / (b + .6 - ini(65)))), "gold", 16); return im
    cara(im, "prestac", 132, 78, t, None, "pillo", 0); g = lupa6(t); pega(im, g, 164, 92); return im


@lru_cache(8)
def _lupa6(m):
    c = capa(110, 110); d = lapiz(c); d.line((62, 62, 100, 100), fill=C["ink"], width=14); d.line((62, 62, 98, 98), fill=C["brown"], width=10); d.ellipse((4, 4, 74, 74), fill=C["skin"], outline=C["ink"], width=2); d.ellipse((6, 6, 72, 72), outline=C["gold"], width=5); d.ellipse((16, 24, 62, 54), fill=C["white"], outline=C["ink"], width=2); d.ellipse((30 + m, 28, 52 + m, 50), fill=C["brown"]); d.ellipse((36 + m, 34, 46 + m, 44), fill=C["ink"]); d.rectangle((38 + m, 34, 41 + m, 37), fill=C["white"]); d.line([(16, 22), (40, 14), (62, 22)], fill=C["ink"], width=4); return c


def lupa6(t): return _lupa6((-6, 0, 6, 0)[int(t * 3) % 4])


[son(ini(65) + .3 + k * .16, "bip", .5) for k in range(14)]; son(cuando(65, "A ojo"), "pop", 1.2)
P += [(55, 0, s_teatro6), (56, 0, s_invita), (57, 0, s_llega), (58, 0, s_adios), (59, 0, s_lastima), (61, 0, s_telegrama6), (62, 0, s_sobre6), (63, 0, s_cierra), (64, 0, s_propio), (65, 0, s_aojo)]


# ============ 9. BROADWAY, 1302 ============
def s_hunde(t):
    b = cuando(66, "uno de los") - .1; q = t - ini(66); k = cl((q - .5) / 2.6); im = _gris().copy(); f = banco_pt("gris", "BANCO"); s = capa(330, 182); pega(s, f.crop((27, 10, 357, 192)), 0, 0); a = np.array(s); m = _masc_banco(); a[~m] = 0; s = gira(Image.fromarray(a), -7 * k); pega(im, s, 192 - s.width // 2 + 2 * math.sin(t * 30) * (0 < k < 1), 10 + 120 * k); d = lapiz(im); d.rectangle((0, 176, W, H), fill=C["slate"]); d.polygon([(0, 180), (40, 172), (80, 180), (130, 170), (190, 178), (250, 169), (310, 179), (350, 171), (W, 178), (W, 190), (0, 190)], fill=C["coal"])
    [humo(im, 60 + j * 66, 172, (t * 1.3 + j * .37) % .6, .6) for j in range(5)] if 0 < k < 1 else None; [pega(im, anda(z, t + j * .2, izq=j % 2 == 0), (170 - 130 * k * 1.4 if j % 2 == 0 else 180 + 130 * k * 1.4) + j * 8, 126) for j, z in enumerate(("m1", "m2", "m3", "m4"))]; return tiembla(im, t, ini(66) + .6, 4)


@lru_cache(None)
def _masc_banco():
    a = np.array(banco_pt("gris", "BANCO").crop((27, 10, 357, 192))); yy, xx = np.mgrid[:182, :330]; x, y = xx + 27, yy + 10; return ((x >= 44) & (x <= 340) & (y >= 62) & (y <= 176)) | ((y < 63) & (abs(x - 192) <= (y - 12) * 148 / 50)) | ((y >= 176) & (y < 191) & (x >= 40 - (y - 176) * 2) & (x <= 344 + (y - 176) * 2))


son(ini(66) + .5, "trueno", 1.0); son(ini(66) + .7, "canon", .8); son(ini(66) + 1.4, "trueno", .8)


def s_duret(t):
    b, c = cuando(67, "un tal") - .1, cuando(67, "Mirar") - .1; im = tinte(estantes().crop((60, 0, 60 + W, H)), "ink", .35); cara(im, "duret", 18, 76, t, None, "normal" if t < c else "pillo", 1); entra(im, placa("DURET, LIQUIDADOR", "ink", "gold"), t, b, 14, 46, -200)
    s = capa(196, 104); d = lapiz(s); d.rectangle((1, 1, 194, 102), fill=C["cream"], outline=C["ink"]); d.rectangle((166, 8, 187, 34), fill=C["green"], outline=C["ink"]); [d.arc((132, 8 + k * 6, 170, 22 + k * 6), 200, 320, fill=C["slate"]) for k in range(3)]; [texto(s, 14, 44 + k * 16, x, 8, "ink", None) for k, x in enumerate(("SR. CRAWFORD", "BROADWAY, 1302", "NUEVA YORK"))]; en_mesa(im, s, t, ini(67) + .3, 166, 34, 220, 0, -2)
    if t > c: u = (t - c) * 1.6; pega(im, amplia(lupa(14), 2), 160 + 60 * (1 + math.sin(u)), 74 + 8 * math.sin(u * 1.7)); sella(im, "¿?", t, c + .9, 330, 60, "red", 10, 16) if 0 else None
    return im


son(ini(67) + .3, "papel"); son(cuando(67, "un tal"), "pop"); son(cuando(67, "Mirar"), "brillo", .7)


def s_broadway(t):
    a, b, c, e = ini(68), cuando(68, "Ese número") - .1, cuando(68, "Había otra") - .1, cuando(68, "Eso era") - .1; k = cl((t - c) / 1.3); k = k * k * (3 - 2 * k); im = broadway(4 + 372 * k); cam = int(4 + 372 * k); x = 193 - cam; d = lapiz(im)
    if x > -80: s = capa(76, 34); e_ = lapiz(s); e_.rectangle((1, 1, 74, 32), fill=C["cream"], outline=C["ink"], width=2); texto(s, 38, 9, "1302", 16, "wine", None, True); y = 134; pega(im, gira(s, 2 * math.sin(t * 2)), x - 38, y); (cruz(im, x, 92, 18, 7) if int((t - b) * 5) % 2 or t > b + 1.0 else None) if b < t else None
    if t < c: f = int((t - a) * 9); pega(im, figura("duret", "pie"), 40, 122); dice(im, 40, 86, ["¿...?"], 20) if t > b else None
    if k >= 1: [entra(im, placa("1202: UN HOTEL", "ink", "gold"), t, e, 134, 10, 0, -40)]; pega(im, figura("duret"), 100, 122)
    entra(im, placa("BROADWAY, NUEVA YORK", "ink", "cream"), t, a + .2, 200, 10, 200) if t < c else None; return im


son(ini(68), "sirena", .3); son(cuando(68, "Ese número"), "tacha", 1.2); son(cuando(68, "Había otra"), "zas"); son(cuando(68, "Eso era"), "pop")


def s_registro(t):
    b, c = cuando(69, "y revisó") - .1, cuando(69, "Allí nadie") - .1; im = pared("green", "pine").copy(); d = lapiz(im); d.rectangle((120, 8, 264, 78), fill=C["choco"], outline=C["ink"]); [(d.rectangle((126 + (k % 6) * 23, 14 + (k // 6) * 21, 144 + (k % 6) * 23, 30 + (k // 6) * 21), fill=C["ink"]), d.ellipse((132 + (k % 6) * 23, 17 + (k // 6) * 21, 138 + (k % 6) * 23, 23 + (k // 6) * 21), outline=C["gold"])) for k in range(18)]
    cara(im, "notario", 0, 60, t, None, "firme" if t < c else "normal", 1); cara(im, "hotelero", 264, 60, t, None, "normal" if t < c else "pena", -1); mostrador(im, 172); g = libro_abierto(190, 84); pega(im, g, 96, 84); N = ("SMITH", "JONES", "BROWN", "MILLER", "O'HARA", "CLARK", "LEWIS", "MOORE"); r = int(max(0, t - b) * 2.2)
    if t > b: [texto(im, 108 + 94 * (j // 4), 96 + (j % 4) * 15, N[(j + r * 3) % 8] if t < c else N[j], 8, "ink", None) for j in range(8)]; pega(im, amplia(lupa(13), 1), 112 + 70 * (1 + math.sin(t * 3)) , 92 + 20 * (1 + math.cos(t * 2.2)))
    entra(im, placa("CRAWFORD: 0", "white", "red"), t, c + .3, 142, 60, 0, -60) if t > c else None; return im


son(ini(69) + .2, "campana", .7); [son(cuando(69, "y revisó") + k * .45, "papel") for k in range(4)]; son(cuando(69, "Allí nadie") + .3, "tacha")


def s_corre(t):
    b, c = cuando(70, "Buenas") - .1, cuando(70, "los sobrinos") - .1; q = t - ini(70); im = mansion(t); x = -60 + 200 * cl(q / 1.7); G = ("red", "gold", "mint", "sky")
    if t < c:
        [pega(im, gira(globo6(G[k]), -8 + 5 * math.sin(t * 4 + k)), x + 2 + k * 9 - 14, 60 + 6 * (k % 2)) for k in range(4)]; pega(im, anda("duret", t, 14) if q < 1.7 else figura("duret", "viva"), x, 116); dice(im, x + 30, 62, ["¡BUENAS NOTICIAS!"], 14) if t > b else None; return im
    im = giro(t, "sky", "blue", 5); cara(im, "duret", 30, 78, t, None, "pillo", 1); [pega(im, globo6(G[k]), 6 + k * 22, 8 + 5 * math.sin(t * 3 + k)) for k in range(4)]; en_mesa(im, hoja_letras((("CRAWFORD", "ink"), ("BROADWAY, 1302", "ink"), None, None), 160, 120, "DIRECCIÓN", "navy", 8), t, c, 180, 20, 200, 0, 3); sella(im, "FALSA", t, cuando(70, "falsa") - .1, 260, 112, "red", 8, 24); return im


[son(ini(70) + k * .14, "paso", 1.1) for k in range(12)]; son(cuando(70, "Buenas"), "viva", .5); son(cuando(70, "los sobrinos"), "papel"); son(cuando(70, "falsa"), "sello", 1.4)


def s_ayudo(t):
    T = [cuando(71, w) - .1 for w in ("Su recurso", "Os ayudo", "ganáis", "y abrimos")]; S = ("RECURSO: FUERA", "OS AYUDO", "GANÁIS", "¡ABRIMOS LA CAJA!"); im = pizarra().copy(); [texto(im, 24, 20 + k * 36, f"{k + 1}. {S[k]}", 8 if k < 3 else 8, "gold" if k == 3 else "cream", None) for k in range(4) if t > T[k]]; [visto(im, 212, 23 + k * 36, 8, 4) for k in range(4) if t > T[k] + .15]; cara(im, "duret", 250, 80, t, None, "pillo", -1); return im


[son(cuando(71, w), "tecla", 1.2) for w in ("Su recurso", "Os ayudo", "ganáis", "y abrimos")]; son(cuando(71, "y abrimos") + .15, "brillo")


def s_otrodia(t):
    b, c, e = cuando(72, "todavía") - .1, cuando(72, "Y pidieron") - .1, cuando(72, "aplazar") - .1; im = descansillo(0, False).copy(); d = lapiz(im)
    if t > ini(72) + .3: d.rectangle((212, 27, 233, 178), fill=C["ink"]); d.rectangle((210, 27, 212, 178), fill=C["tan"]); d.ellipse((216, 74, 220, 78), fill=C["white"]); d.ellipse((226, 74, 230, 78), fill=C["white"]) if int(t * 1.5) % 4 else None
    G = ("red", "gold", "mint", "sky"); u = t - b - .6; [pega(im, gira(globo6(G[k]), 4 * math.sin(t * 3 + k)), 2 + k * 18, (30 if t < c or k else 30) + 4 * math.sin(t * 2 + k)) for k in range(4) if not (k == 1 and u > 0) and not (k == 2 and t > e + .3)]; humo(im, 36, 48, u, .4); humo(im, 54, 48, t - e - .3, .4); cara(im, "duret", 6, 80, t, None, "pillo" if t < b else "susto" if t < c + .8 else "pena", 1)
    if t > b: k = sale(t - b, .4); d = lapiz(im); x = 226 + 40 * k; d.line((226, 112, x, 112), fill=C["mag"], width=14); d.ellipse((x - 4, 103, x + 14, 121), fill=C["skin"], outline=C["ink"]); s = capa(98, 50); f = lapiz(s); f.rectangle((1, 1, 96, 48), fill=C["cream"], outline=C["ink"]); texto(s, 49, 12, "OTRO DÍA." if t < c else "APLAZAR", 8, "ink", None, True); texto(s, 49, 28, "GRACIAS." if t < c else "EL JUICIO", 8, "ink", None, True); pega(im, gira(s, -5), x + 2, 92)
    return im


son(ini(72) + .3, "cerrojo", .8); son(cuando(72, "todavía"), "papel"); son(cuando(72, "todavía") + .55, "pop", 1.5); son(cuando(72, "aplazar") + .25, "pop", 1.5)


def s_loteria(t):
    b = cuando(73, "y que te") - .1; im = giro(t, "gold", "orange", 5) if t < b else giro(t, "slate", "coal", 5); presentador(im, 10, 82, t, 73, "pillo" if t < b else "normal", 1); s = capa(224, 100); d = lapiz(s); d.rectangle((1, 1, 222, 98), fill=C["cream"], outline=C["ink"]); d.rectangle((5, 5, 218, 94), outline=C["red"], width=3); texto(s, 112, 15, "LOTERÍA", 16, "red", None, True); texto(s, 112, 40, "1.000.000", 16, "ink", None, True); texto(s, 112, 72, "¡PREMIADO!", 8, "green", None, True); pega(im, gira(s, 3 + 2 * math.sin(t * 3)), 138, 14)
    confeti(im, t, ini(73) + .3, 50) if t < b else None; dice(im, 210, 122, ["¿Y EL JUEVES?"], 60) if t > b + .5 else None; return im


son(ini(73), "zas", .7); son(cuando(73, "la lotería"), "viva", .7); son(cuando(73, "y que te"), "apaga", .8); son(cuando(73, "y que te") + .5, "pop")
P += [(66, 0, s_hunde), (67, 0, s_duret), (68, 0, s_broadway), (69, 0, s_registro), (70, 0, s_corre), (71, 0, s_ayudo), (72, 0, s_otrodia), (73, 0, s_loteria)]

# ============ 10. LA FRASE QUE NO DIJO ============
def s_waldeck(t):
    b, c = cuando(75, "No era") - .1, cuando(75, "sería presidente") - .1; im = sala6().copy(); [cara(im, j, x, 58, t, None, "normal", m) for j, x, m in (("duret", 4, 1), ("jf1", 262, -1))]; cara(im, "waldeck", 132, 50 - 3 * (t > b), t, None, "firme", 1 if int(t * .8) % 2 else -1); estrado(im, 192, 372, 164); s = expediente(2, 44); pega(im, s, 238, 164 - s.height + 3)
    entra(im, placa("1898", "ink", "cream", t=16), t, ini(74) + .1, 14, 34, -120) if t < b else None; entra(im, placa("WALDECK-ROUSSEAU", "ink", "gold"), t, b, 122, 8, 0, -40) if t < c else None
    if t > c: entra(im, placa("PRESIDENTE DEL GOBIERNO", "white", "blue"), t, c, 94, 8, 0, -40); entra(im, placa("(EL AÑO QUE VIENE)", "ink", "cream"), t, c + .4, 116, 28, 0, -60)
    return im


son(ini(74), "maza", .9); son(cuando(75, "No era"), "pop"); son(cuando(75, "sería presidente"), "brillo", .8)


@lru_cache(None)
def muro6():
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); r = random.Random(4)
    for j in range(16): [d.rectangle((x, j * 14, x + 27, j * 14 + 11), fill=C["tan" if r.random() < .82 else "sand"]) for x in range(-14 * (j % 2), W, 30)]
    d.rectangle((0, 178, W, H), fill=C["choco"]); d.line((0, 178, W, 178), fill=C["ink"], width=2); return im


def agujero(im, x, y, q):
    if q <= 0: return
    k = rebote(q, .3); d = lapiz(im); r = random.Random(int(x)); A = [j * math.pi / 7 for j in range(14)]; R = [(27 if j % 2 else 20) + r.randint(-3, 3) for j in range(14)]
    [d.line((x, y, x + 44 * k * math.cos(a) * 1.3, y + 34 * k * math.sin(a)), fill=C["choco"], width=2) for a in A[::2]]; [d.polygon([(x + e * k * z * 1.35 * math.cos(a), y + e * k * z * .9 * math.sin(a)) for a, z in zip(A, R)], fill=C[c]) for e, c in ((1.15, "choco"), (1, "ink"))]
    [d.rectangle((x + s * (20 + 50 * q), y + 10 + 160 * q * q - 40 * q, x + s * (20 + 50 * q) + 9, y + 16 + 160 * q * q - 40 * q), fill=C["tan"], outline=C["choco"]) for s in (-1, .4, 1)] if q < 1.2 else None


def s_agujeros(t):
    Q = ((75, "¿Dónde vivía", "¿DÓNDE VIVÍA?", 82, 40), (76, "¿Dónde murió", "¿DÓNDE MURIÓ?", 302, 40), (76, "¿Qué notario", "¿QUÉ NOTARIO?", 82, 114), (76, "¿Quién ha", "¿Y LOS IMPUESTOS?", 302, 114)); im = muro6().copy(); T = [cuando(n, w) - .05 for n, w, *_ in Q]
    for a, (_, _, s, x, y) in zip(T, Q): agujero(im, x, y, t - a); entra(im, placa(s, "ink", "gold"), t, a + .15, x - ancho(s) // 2 - 5, y + 28, 0, 20)
    k = sum(t > a for a in T); pega(im, amplia(figura("waldeck", "senala" if k else "pie", 0, k in (1, 3)), 2), 146, 42); return tiembla(im, t, max([a for a in T if t > a] or [-9]) + .02, 4)


[(son(cuando(n, w), "golpe", 1.2), son(cuando(n, w) + .05, "caida", .4)) for n, w in ((75, "¿Dónde vivía"), (76, "¿Dónde murió"), (76, "¿Qué notario"), (76, "¿Quién ha"))]


def s_nadie(t):
    b = cuando(77, "nadie") - .1; im = sala6().copy(); [cara(im, j, (4, 132, 260)[k], 52, t, None, "firme" if t < b else "susto", (1, 0, -1)[k] if t < b else (-1, 1, 1)[k]) for k, j in enumerate(("jf0", "jf1", "jf2"))]; estrado(im, 192, 372, 164); entra(im, placa("13 AÑOS DE PLEITOS", "ink", "gold"), t, ini(77) + .1, 114, 20, 0, -50)
    if t > b: d = lapiz(im); [(d.ellipse((x + a, y + 5, x + a + 5, y + 9), fill=C["cream"]), d.line((x + a + 5, y + 7, x + a + 5, y - 4), fill=C["cream"])) for x, a0 in ((88, 0), (344, .5)) for a, y in ((6 * math.sin(t * 3 + a0 * 6), 70 - (t * 22 + a0 * 30) % 46),)]
    return im


son(cuando(77, "nadie") + .1, "pito", .5); son(cuando(77, "nadie") + .6, "silbato", .25)


def s_partes(t):
    b, c = cuando(78, "la mayor") - .1, cuando(78, "Pues hemos") - .1
    if t < c:
        im = tinte(estantes().crop((60, 0, 60 + W, H)), "ink", .35); T_ = (("LIBROS", "wine", 20, 14, -5), ("REVISTAS", "navy", 142, 8, 3), ("INTERNET", "pine", 264, 16, -4)); d = lapiz(im)
        for k, (s, col, x, y, a) in enumerate(T_):
            v = capa(104, 116); e = lapiz(v); e.rectangle((1, 1, 102, 114), fill=C["cream"], outline=C["ink"]); e.rectangle((1, 1, 102, 17), fill=C[col], outline=C["ink"]); texto(v, 52, 6, s, 8, "white", None, True); [e.line((10, z, 92, z), fill=C["tan"]) for z in (26, 34, 98, 106)]
            if t > b + k * .3: e.rectangle((6, 42, 97, 90), fill=C["gold"]); [texto(v, 52, 46 + j * 11, w, 8, "red", None, True) for j, w in enumerate(("«LA MAYOR", "ESTAFA", "DEL SIGLO»"))]
            en_mesa(im, v, t, ini(78) + k * .3, x, y + 14, 0, 170, a)
        return im
    im = escritorio().copy(); q = t - c; pega(im, libro_abierto(250, 128), 14, 28); d = lapiz(im); [d.line((x, 44 + j * 9, x + 92 - (j * 31) % 26, 44 + j * 9), fill=C["grey"]) for x in (30, 156) for j in range(11)]; x = 128 - (q * 90) % 120 if q % 1 < .45 else None
    if x: d.polygon([(140, 34), (x, 28), (x, 146), (140, 152)], fill=C["white"], outline=C["tan"])
    presentador(im, 266, 80, t, 78, "normal", -1); pega(im, amplia(lupa(14), 2), 90 + 60 * math.sin(q * 2.4), 50 + 24 * math.cos(q * 1.9)); return im


[son(ini(78) + k * .3, "papel") for k in range(3)]; [son(cuando(78, "la mayor") + k * .3, "tecla", .9) for k in range(3)]; [son(cuando(78, "Pues hemos") + k * .5, "papel", .8) for k in range(5)]


def s_noesta(t):
    b, c = cuando(79, "nunca") - .1, cuando(79, "Es más") - .1; im = escritorio().copy(); q = t - ini(79); pega(im, libro_abierto(250, 128), 14, 28); d = lapiz(im); [d.line((x, 44 + j * 9, x + 92 - (j * 31) % 26, 44 + j * 9), fill=C["grey"]) for x in (30, 156) for j in range(11) if x > 99 or j not in (4, 5, 6)]
    if q < 1.6: k = max(0, q - .25); s = placa("«LA MAYOR ESTAFA DEL SIGLO»", "red", "gold"); pega(im, gira(s, -30 * k), 18 + 30 * k - 20 * math.sin(k * 6), 82 - 120 * k * k)
    else: d.rectangle((30, 78, 124, 100), outline=C["red"], width=2); texto(im, 77, 86, "NO ESTÁ", 8, "red", None, True)
    if t > b: sella(im, "NUNCA LO DIJO", t, b, 140, 128, "wine", 6, 16)
    presentador(im, 266, 80, t, 79, "normal" if t < c else "pillo", -1 if t < c else 0); return tiembla(im, t, b + .1, 3)


son(ini(79) + .25, "zas", .8); [son(ini(79) + .35 + k * .16, "gaviota", .2) for k in range(2)]; son(cuando(79, "nunca"), "sello", 1.2)


def s_creia(t):
    b, c, e = cuando(80, "alguna") - .1, cuando(80, "Más pequeña") - .1, cuando(80, "Pero alguna") - .1; im = tinte(estantes().crop((60, 0, 60 + W, H)), "ink", .35); cara(im, "waldeck", 26, 78, t, None, "normal" if t < b else "pena", 1); d = lapiz(im); [d.ellipse(q, fill=C["white"], outline=C["ink"]) for q in ((132, 98, 142, 108), (148, 84, 164, 98))] if t > b else None
    k = sale(t - b, .4) if t > b else 0; sp = capa(80, 56); [pega(sp, franco(3), 6 + (j % 3) * 22, (38 if t < c else 24) - (j // 3) * 12) for j in range(9 if t < c else 2)]; nubecilla(im, 254, 70, 1.35 * k, sp)
    if t > e: brillos(im, t, ((222, 48), (292, 56), (258, 34)))
    return im


son(cuando(80, "alguna"), "pop"); son(cuando(80, "Más pequeña"), "caida", .5); son(cuando(80, "Pero alguna"), "brillo", .8)


def s_algo(t):
    b = cuando(81, "pensaba") - .1; im = muro6().copy(); [agujero(im, x, y, 9) for x, y in ((56, 34), (186, 30), (120, 86), (344, 34))]; pega(im, gran_caja(), 232, 26); cara(im, "waldeck", 92 + 8 * math.sin(max(0, t - b) * 2) * (t > b), 78, t, None, "firme" if t < b else "pillo", 0 if t < b else 1)
    if t > b: d = lapiz(im); dice(im, 98, 42, ["ALGO HABRÁ..."], 40, pensar=True); [d.line((230 - 6 * k, 60 + k * 20, 222 - 6 * k, 60 + k * 20), fill=C["gold"], width=2) for k in range(3)] if int(t * 4) % 2 else None
    return im


son(cuando(81, "pensaba"), "pop"); son(cuando(81, "en la caja"), "brillo", .6)


def s_cuatro(t):
    q = t - ini(82); D_ = fin(82) - ini(82); n = min(4, int(4.9 * q / D_)); im = velas(salon_h().copy(), t); cara(im, teresa, 30, 76, t, None, "pillo", 1); pega(im, calendario("AÑO", str(1898 + n), 88), 40, 18 + (3 if (4.9 * q / D_) % 1 < .15 else 0)); m = int(26 * cl(q / D_)); [pega(im, franco(4), 190 + (k % 5) * 34 - (k // 5) * 3, 156 - (k // 5) * 17) for k in range(m)]; return im


[son(ini(82) + k * (fin(82) - ini(82)) / 4.9, "papel") for k in range(1, 5)]; [son(ini(82) + .1 + k * .2, "moneda", .6) for k in range(int((fin(82) - ini(82)) / .2))]
P += [(74, 0, s_waldeck), (75, "Y preguntó", s_agujeros), (77, 0, s_nadie), (78, 0, s_partes), (79, 0, s_noesta), (80, 0, s_creia), (81, 0, s_algo), (82, 0, s_cuatro)]


# ============ 11. UNA MONEDA, UN BOTÓN Y UN LADRILLO ============
def grises(im, k=1.0):
    """Baja el color hacia el gris azulado; k 0-1."""
    if k <= 0: return im
    a = np.array(im).astype(float); l = a[..., :3] @ np.array((.3, .59, .11)); g = np.stack([l * .92 + 6, l * .94 + 8, l * 1.02 + 14], -1); a[..., :3] = a[..., :3] * (1 - k) + g * k; return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))


def s_gracia(t):
    b = cuando(83, "Porque") - .1; im = velas(salon_h().copy(), t if t < ini(83) + .6 else 0); cara(im, teresa, 132, 76, t, None, "pillo" if t < b else "firme", 0); k = cl((t - ini(83)) / 1.6); im = grises(im, .85 * k); return luz(im, 192, 130, int(330 - 190 * k), "ink", 90) if k > .05 else im


son(ini(83) + .2, "apaga", .8)


@lru_cache(None)
def cartilla6():
    c = capa(40, 30); d = lapiz(c); d.rectangle((1, 1, 38, 28), fill=C["cream"]); d.rectangle((1, 1, 38, 9), fill=C["navy"]); d.line((8, 15, 32, 15), fill=C["slate"]); d.line((8, 20, 26, 20), fill=C["slate"]); return contorno(c)


def _pension(t, cerrada):
    im = taquilla("PENSIONES", "slate", "coal", "navy", "blue").copy(); im2 = im.copy(); cara(im2, "empleado", 132, 34, t, None, "normal", 0) if cerrada < 1 else None; im.paste(im2.crop((121, 37, 264, 158)), (121, 37)); persiana(im, cerrada); mostrador(im, 160)
    if cerrada >= 1: texto(im, 193, 90, "CERRADO", 16, "cream", None, True)
    return im


def s_pensiones(t):
    b, c = cuando(84, "y mucha") - .1, cuando(84, "sus ahorros") - .1; im = _pension(t, 0); cara(im, "abuelo", -2 - 130 * (1 - sale(t - b + .5, .5)), 78, t, None, "normal", 1); cara(im, "abuela", 266 + 130 * (1 - sale(t - b + .2, .5)), 78, t, None, "normal", -1)
    if t > c: k = sale(t - c, 1.0); [pega(im, reduce(saca("F"), 30, 34), x0 + (x1 - x0) * k, 126) for x0, x1 in ((84, 138), (262, 212))]
    return grises(im, .7)


def s_novieron(t): im = _pension(t, 1); cara(im, "abuelo", -2, 78, t, None, "pena", 1); cara(im, "abuela", 266, 78, t, None, "pena", -1); [pega(im, cartilla6(), x, 148) for x in (96, 248)]; return luz(grises(im, .85), 192, 110, 260, "ink", 110)


son(ini(85) + .05, "cerrojo", .8)


def s_acreedor(t):
    b = cuando(86, "Un periódico") - .1
    if t < b: im = sala6().copy(); cara(im, "jf0", 250, 42, t, None, "normal", -1); estrado(im, 316, 200, 154); cara(im, "acreedor", 40, 76, t, None, "firme", 1); entra(im, placa("1902", "ink", "cream", t=16), t, ini(86) + .1, 14, 34, -120); dice(im, 104, 40, ["ABRAN LA CAJA."], 14) if t > cuando(86, "pidió") - .1 else None; return im
    q = t - b; im = giro(t, "wine", "choco", 6); s = capa(222, 164); d = lapiz(s); d.rectangle((1, 1, 220, 162), fill=C["cream"], outline=C["ink"]); texto(s, 111, 9, "LE MATIN", 24, "ink", None, True); d.line((10, 38, 211, 38), fill=C["ink"], width=2); texto(s, 111, 46, "¿QUÉ HAY EN", 16, "red", None, True); texto(s, 111, 66, "ESA CAJA?", 16, "red", None, True); f = reduce(gran_caja(), 69, 61); d.rectangle((14, 90, 90, 154), fill=C["sand"], outline=C["choco"]); pega(s, f, 24, 92); [d.line((102, 94 + j * 8, 206 - (j * 23) % 30, 94 + j * 8), fill=C["grey"]) for j in range(8)]
    k = sale(q, .5); pega(im, gira(s, -5 + 360 * (1 - k)) if k > .98 else gira(reduce(s, max(8, int(222 * k)), max(6, int(164 * k))), -5 + 360 * (1 - k)), 192 - 114 * k, 90 - 84 * k); return im


son(cuando(86, "pidió"), "pop"); son(cuando(86, "Un periódico"), "zas"); son(cuando(86, "Un periódico") + .4, "golpe", .8)


def s_sehanido(t):
    b = cuando(87, "Cuando") - .1; c = cuando(87, "los Humbert") - .1
    if t < b: im = sala6().copy(); cara(im, "jf0", 132, 52, t, None, "firme", 0); estrado(im, 192, 260, 164); a = cuando(87, "dijo que") + .1; pega(im, maza(-50 if t < a else 0), 262, 78 if t < a else 104); sella(im, "SÍ", t, a, 70, 90, "green", 8, 32); return tiembla(im, t, a, 4)
    im = salon_h().copy(); pega(im, gran_caja(), 214, 26); d = lapiz(im); [d.rectangle(q, fill=C["wine"], outline=C["mag"], width=2) for q in ((24, 26, 84, 90),)]; d.line((54, 20, 54, 26), fill=C["gold"], width=2); q = t - b
    for k, (g, x) in enumerate((("gendarme", 74), ("gendarme", 110), ("funcionario", 146))): u = min(q - k * .15, 1.5); pega(im, anda(g, t + k * .1) if q - k * .15 < 1.5 else figura(g), x - 170 * (1 - cl(u / 1.5)), 112)
    if t > c: dice(im, 128, 78, ["¿HOLA?"], 40); telaranas(im, 360, 14, 30); [pega(im, gira(franco(1), 20), 30 + 6 * math.sin(t), 164)]
    return im


son(cuando(87, "dijo que") + .1, "maza", 1.2); [son(cuando(87, "Cuando") + k * .2, "paso", 1.0) for k in range(8)]; son(cuando(87, "los Humbert") + .1, "pop")


COSAS = (("moneda", "¡UNA MONEDA!", 88, "Una moneda"), ("boton", "¡UN BOTÓN!", 88, "Un botón"), ("ladrillo", "¡UN LADRILLO!", 88, "Un ladrillo"), ("joya", "¡UNA JOYA!", 88, "Una joya"), ("papeles", "¡PAPELES!", 89, "Papeles"), (None, "¡NADA!", 89, "Nada"))


def s_quehabia(t):
    T = [cuando(n, w) - .1 for _, _, n, w in COSAS]; k = sum(t > a for a in T) - 1; u = t - T[k] if k >= 0 else 0; e = cuando(89, "Cada") - .1; im = giro(t, *(("navy", "dusk"), ("wine", "choco"), ("pine", "green"), ("mag", "dusk"), ("brown", "choco"), ("ink", "coal"), ("navy", "dusk"))[k], 5)
    if t > e:
        for j, (_, s, *_r) in enumerate(COSAS): en_mesa(im, periodico6(s), t, e + j * .09, 8 + (j % 3) * 126, 8 + (j // 3) * 86, 0, 200, (-4, 3, -2, 4, -3, 2)[j])
        return im
    ab = k >= 0 and u > .1; pega(im, gran_caja(2 if ab else 0), 40, 26)
    if ab and COSAS[k][0]: o = mundo(COSAS[k][0]); pega(im, o, 40 + 61 - o.width // 2, 26 + 70 - o.height + (4 if u < .2 else 0)); brillos(im, t, ((62, 48), (140, 58)))
    if ab and not COSAS[k][0]: telaranas(im, 60, 44, 24)
    if k >= 0: en_mesa(im, periodico6(COSAS[k][1]), t, T[k] + .1, 236, 46, 170, 0, 5)
    else: dice(im, 226, 50, ["¿Y BIEN?"], 6) if t > cuando(88, "Nadie") else None
    return im


@lru_cache(None)
def periodico6(s): c = capa(124, 90); d = lapiz(c); d.rectangle((1, 1, 122, 88), fill=C["cream"], outline=C["ink"]); d.rectangle((8, 7, 115, 12), fill=C["choco"]); d.line((8, 16, 115, 16), fill=C["tan"]); texto(c, 62, 23, s, 8, "red", None, True); d.rectangle((8, 38, 52, 80), fill=C["sand"], outline=C["choco"]); pega(c, reduce(gran_caja(), 40, 36), 14, 41); [d.line((60, 42 + j * 6, 114 - (j * 17) % 20, 42 + j * 6), fill=C["grey"]) for j in range(7)]; return c


for _, _, n_, w_ in COSAS: son(cuando(n_, w_) - .05, "cerrojo", .9); son(cuando(n_, w_) + .05, "pop", .9 if w_ != "Nada" else .5)
[son(cuando(89, "Cada") + k * .09, "papel", .8) for k in range(6)]


def s_atlanta(t):
    b = cuando(90, "Con lo barato") - .1; c = cuando(90, "¿por qué") - .1; im = giro(t, "gold", "orange", 5); 
    if t < b: en_mesa(im, amplia(periodico6("ATLANTA"), 1), t, ini(90), 34, 40, -170, 0, -4); cara(im, "periodista", 226, 78, t, None, "pillo", -1); return im
    n = int(9 * cl((t - b) / (c - b + .9))); pega(im, gran_caja(2), 40, 26); d = lapiz(im)
    for k in range(n): y = 26 + 124 - k * 6.2 - (k > 8) * 4; d.rectangle((40 + 17, y - 6, 40 + 105, y), fill=C[("cream", "sand", "white")[k % 3]], outline=C["tan"])
    if t > c: [(d.rectangle((57, 96 - 6 - j * 6, 145, 96 - j * 6), fill=C[("cream", "sand", "white")[j % 3]], outline=C["tan"])) for j in range(int(8 * cl((t - c) / 1.0)))]
    cara(im, "periodista", 252, 78, t, None, "pillo" if t < c else "susto", -1); entra(im, placa("PAPEL: 1 FRANCO", "ink", "cream"), t, b + .1, 236, 36, 160); texto(im, 312, 54, "?", 16, "white", centro=True) if t > c + .4 else None; return im


son(ini(90), "papel"); [son(cuando(90, "Con lo barato") + k * .2, "papel", .8) for k in range(9)]; son(cuando(90, "¿por qué") + .3, "bip", .7)
P += [(83, 0, s_gracia), (84, 0, s_pensiones), (85, 0, s_novieron), (86, 0, s_acreedor), (87, 0, s_sehanido), (88, 0, s_quehabia), (90, 0, s_atlanta)]


# ============ 12. CALLE FERRAZ, 33 ============
def s_buscan(t):
    L = (("Inglaterra", 148, 58, 40, 44), ("Bélgica", 186, 62, 200, 48), ("Grecia", 352, 142, 312, 146), ("Portugal", 68, 156, 34, 160)); e = cuando(91, "Y estaban") - .1; im = Image.new("RGBA", (W, H), C["ink"]); im.paste(mapa_europa(), (0, -12)); d = lapiz(im)
    for k, (s, x, y, u, v) in enumerate(L):
        a = cuando(91, s) - .1
        if t > a: g = reduce(figura(("agente", "inspector", "gendarme", "agente")[k], "pie", 0, int(t * 2 + k) % 2 == 0), 22, 34); pega(im, g, x - 11, y - 34 - 60 * (1 - rebote(t - a, .4))); texto(im, x, y - 50, "?", 16, "gold", centro=True) if t > a + .35 and int(t * 3 + k) % 3 else None; pega(im, placa(s.upper(), "ink", "cream"), u, v)
    if t > e: x, y = 116, 154; r = 8 + 30 * ((t - e) * 1.2 % 1); d.ellipse((x - r, y - r, x + r, y + r), outline=C["red"], width=2); d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=C["red"], outline=C["ink"]); entra(im, placa("¡MADRID!", "white", "red", t=16), t, e, 134, 140, 60)
    return im


[son(cuando(91, w), "pop") for w in ("Inglaterra", "Bélgica", "Grecia", "Portugal")]; son(cuando(91, "Y estaban"), "campana", 1.0)


def s_vecinos(t):
    b, c = cuando(92, "Con nombre") - .1, cuando(92, "y muy") - .1; im = ferraz(t); g = "viva" if t > c and int(t * 3) % 2 else "pie"; pega(im, figura("frederic", g, 0, True), 196, 112); pega(im, teresita("senala" if t > c and int(t * 3) % 2 == 0 else "pie", 0, True), 232, 112)
    k = 70 * cl((t - ini(92)) / 2.5); pega(im, damita("vecina", "anda" if k < 70 else "pie", int(t * 8) % 4), -30 + k, 112); pega(im, anda("t2", t) if k < 70 else figura("t2"), 14 + k, 112) if 1 else None
    if t < b: entra(im, placa("CALLE FERRAZ, 33", "white", "blue"), t, ini(92) + .2, 12, 34, -160)
    elif t < c + .2: entra(im, placa("«SEÑORES DE LO QUE SEA»", "ink", "cream"), t, b, 12, 34, -220)
    if t > c: dice(im, 176, 84, ["¡BUENOS DÍAS!"], 30)
    return im


son(ini(92) + .2, "pop"); son(cuando(92, "Con nombre"), "papel"); son(cuando(92, "y muy"), "campana", .5); [son(ini(92) + k * .25, "paso", .6) for k in range(9)]


def s_anonimo(t):
    q = t - ini(93); im = escritorio().copy(); llama(im, 28, 14, t); pega(im, calendario("DICIEMBRE", "1902", 92), 270, 40); s = carta5("EMBAJADA DE FRANCIA", 184, 100); k = sale(q - .3, .5); pega(im, gira(s, -5), 60 - 260 * (1 - k), 50); sella(im, "SIN FIRMA", t, cuando(93, "anónimo") - .05, 176, 150, "red", 6, 16); return im


son(ini(93) + .3, "papel", 1.2); son(cuando(93, "anónimo"), "sello", 1.2)


def s_nota12(t):
    L = (("LA ESTAFADORA", "estafadora"), ("MADAMA HUMBERT", "madama"), ("HABITA EN LA", "habita"), ("CALLE FERRAZ,", "calle"), ("N.º 33", "número")); im = tinte(escritorio(), "ink", .35).copy(); s = capa(262, 156); d = lapiz(s); d.rectangle((1, 1, 260, 154), fill=C["cream"], outline=C["ink"]); [d.line((14, 34 + j * 25, 246, 34 + j * 25), fill=C["sand"]) for j in range(5)]; [texto(s, 18, 16 + j * 25, w, 16, "red" if j == 4 else "navy", None) for j, (w, v) in enumerate(L) if t > cuando(94, v) - .1]; pega(im, gira(s, 2), 54, 12); n = sum(t > cuando(94, v) - .1 for _, v in L); y = 20 + max(0, n - 1) * 25; pega(im, pluma_(), 282 + 4 * math.sin(t * 16), y - 6); return luz(im, 192, 90, 220, "ink", 100)


[son(cuando(94, w) + k * .22, "pluma", .8) for w in ("estafadora", "madama", "habita", "calle", "número") for k in range(2)]


def s_madrugada(t):
    b, c = cuando(95, "de madrugada") + .3, cuando(95, "Abrió") - .1; q = t - ini(95)
    if t < b:
        im = ferraz(t, "noche"); x = -40 + 150 * cl(q / 2.0); [pega(im, anda("guardia", t + k * .1) if q < 2.0 else figura("guardia"), x + k * 30, 114) for k in range(3)]; pega(im, figura("sereno", "senala"), 232, 114); return luz(im, 250, 130, 250, "ink", 120)
    im = descansillo(0 if t < c else 1, True).copy(); [pega(im, figura("guardia", "senala" if k == 1 and t < c and int(t * 7) % 2 else "pie"), 34 + k * 40, 116) for k in range(2)]; pega(im, figura("sereno", "pie", 0, True), 262, 116)
    if t > c: pega(im, figura("frederic", "pie", 0, True), 176, 112)
    else: [lapiz(im).line((148 - r, 100 - r, 144 - r, 96 - r), fill=C["gold"], width=2) for r in (0, 8)] if int(t * 7) % 2 else None
    return im


[son(ini(95) + k * .24, "paso", .9) for k in range(8)]; [son(cuando(95, "de madrugada") + .35 + k * .28, "golpe", .8) for k in range(3)]; son(cuando(95, "Abrió"), "cerrojo", 1.0)


@lru_cache(None)
def puerta_cerca(): return amplia(descansillo(1, True).crop((96, 20, 288, 128)), 2)


def s_somos(t):
    n = 96 if t < ini(97) - .05 else 97; im = puerta_cerca().copy(); cara(im, "frederic", 132, 76, t, n, "pena" if n == 96 else "firme", -1 if n == 96 else 0); pega(im, silueta(retrato("inspector"), "ink", "slate"), -30, 92)
    if n == 97: k = sale(t - ini(97), .5); cara(im, SINSOMB, 236 + 90 * (1 - k), 84, t, None, "pena", -1)
    return im


def s_recompensa(t):
    b, c = cuando(98, "Y el anónimo") - .1, cuando(98, "Fue a") - .1
    if t < b:
        im = muro6().copy(); s = capa(150, 168); d = lapiz(s); d.rectangle((1, 1, 148, 166), fill=C["cream"], outline=C["ink"]); texto(s, 75, 8, "SE BUSCA", 16, "red", None, True); d.rectangle((30, 28, 119, 118), fill=C["sand"], outline=C["ink"]); f = capa(88, 89); f.alpha_composite(teresa(0, False, 0, "firme"), (0, 0), (16, 0, 104, 89)); pega(s, f, 31, 29); texto(s, 75, 124, "25.000", 16, "ink", None, True); texto(s, 75, 143, "FRANCOS", 8, "ink", None, True); pega(im, s, 117, 6 - 180 * (1 - rebote(t - ini(98), .5))); return im
    q = t - b; im = taquilla("EMBAJADA", "slate", "coal", "navy", "blue").copy(); im2 = im.copy(); cara(im2, "funcionario", 132, 34, t, None, "normal" if t < c + .4 else "susto", -1); im.paste(im2.crop((121, 37, 264, 158)), (121, 37)); mostrador(im, 160); x = -120 + 124 * sale(q - .2, .6); cara(im, "cotarelob", x, 76, t, None, "firme" if t < c else "pena", 0 if t < c else 1); g = placa("ANÓNIMO", "white", "red")
    if t > b + .6: k = max(0, t - c - .1); pega(im, gira(g, 200 * k), x + 24, 58 + 200 * k * k) if k < 1 else None
    dice(im, 40, 34, ["VENGO POR LO", "DEL CARTEL"], 20) if t > c + .5 else None; return im


son(ini(98) + .15, "golpe"); son(cuando(98, "veinticinco"), "moneda", 1.2); son(cuando(98, "Y el anónimo") + .2, "zas", .6); son(cuando(98, "Fue a"), "caida", .8); son(cuando(98, "Fue a") + .5, "pop")


def s_cotarelo(t):
    b, c = cuando(99, "de la Real") - .1, cuando(99, "Dijo") - .1; im = estantes().crop((60, 0, 60 + W, H)).copy(); cara(im, "cotarelo", 132, 76, t, None, "firme" if t < c else "normal", 0); entra(im, placa("EMILIO COTARELO", "ink", "gold"), t, ini(99) + .1, 12, 34, -160); entra(im, placa("REAL ACADEMIA ESPAÑOLA", "ink", "cream"), t, b, 12, 54, -220) if t < c else None
    dice(im, 206, 44, ["ES PARA", "LOS POBRES", "DEL BARRIO"], 8) if t > c + .3 else None; return im


son(ini(99) + .1, "pop"); son(cuando(99, "de la Real"), "pop"); son(cuando(99, "Dijo") + .3, "pop")


def s_periodicos(t):
    b = cuando(100, "Y un periódico") - .1; im = giro(t, "slate", "coal", 4); en_mesa(im, amplia(capa_per(("¡%&#@!",), "MADRID"), 1), t, ini(100), 14, 24, -200, 0, -4); en_mesa(im, capa_per(("«NO FUE", "POR EL", "DINERO»"), "PARÍS"), t, b, 200, 24, 200, 0, 4); return im


@lru_cache(None)
def capa_per(L, lugar):
    c = capa(166, 134); d = lapiz(c); d.rectangle((1, 1, 164, 132), fill=C["cream"], outline=C["ink"]); d.rectangle((8, 7, 157, 20), fill=C["choco"]); texto(c, 83, 10, lugar, 8, "cream", None, True); [texto(c, 83, 32 + k * 20 + (12 if len(L) == 1 else 0), s, 16, "red" if len(L) == 1 else "navy", None, True) for k, s in enumerate(L)]; [d.line((12, 98 + j * 7, 152 - (j * 29) % 40, 98 + j * 7), fill=C["grey"]) for j in range(5)]; return c


son(ini(100), "papel", 1.2); son(cuando(100, "Y un periódico"), "papel", 1.2)


def s_escalera(t):
    b = cuando(101, "y se quería") - .1; r = ini(102) - .05; im = escalera6().copy(); k = 0 if t < r else sale(t - r, 1.2); g = silueta(figura("novio", "pie"), "ink", "grey"); m = silueta(damita("marie", "pie", 0, True), "ink", "grey"); pega(im, g, 172 - 60 * k, 104 + 14 * k); pega(im, m, 232 + 50 * k, 66 - 30 * k)
    if t < r: [pega(im, corazon6(), 214 + 5 * math.sin(t * 2 + j * 2), 70 - (t * 16 + j * 22) % 44) for j in range(2)]; entra(im, placa("SEGÚN UN PERIÓDICO", "ink", "cream"), t, ini(101) + .2, 12, 126, -180)
    else:
        q = t - r; d = lapiz(im); y = 52 + 90 * max(0, q - .5) ** 2; c = amplia(corazon6(), 2); a, z = c.crop((0, 0, 14, 26)), c.crop((14, 0, 28, 26)); s = 8 * cl(q / .4); pega(im, gira(a, 14 * cl(q / .4)), 206 - s, y); pega(im, gira(z, -14 * cl(q / .4)), 220 + s, y)
    return im


son(ini(101) + .2, "papel", .7); son(cuando(101, "y se quería"), "brillo", .5); son(ini(102) + .1, "caida", .6)
P += [(91, 0, s_buscan), (92, 0, s_vecinos), (93, 0, s_anonimo), (94, 0, s_nota12), (95, 0, s_madrugada), (96, 0, s_somos), (98, 0, s_recompensa), (99, 0, s_cotarelo), (100, 0, s_periodicos), (101, 0, s_escalera)]

# ============ 13. EL NOMBRE DE VERDAD ============
def s_juicio(t):
    b, c = cuando(103, "Thérèse") - .1, cuando(103, "los Crawford") - .1; im = sala6().copy(); [cara(im, j, (190, 282)[k], 40, t, None, "firme", -1) for k, j in enumerate(("jf1", "jf2"))]; estrado(im, 296, 224, 152); cara(im, SINSOMB, 30, 76, t, None, "firme", 1)
    if t > b: k = sale(t - b, .3); pega(im, gira(palma6(), 90), 126, 200 - 114 * k)
    entra(im, calendario("AGOSTO", "1903", 80), t, ini(103) + .1, 8, 26, 0, -90) if t < c else None; dice(im, 20, 36, ["¡EXISTEN!"], 60) if t > c else None; return im


son(ini(103) + .1, "campana", .7); son(cuando(103, "Thérèse"), "zas", .5); son(cuando(103, "los Crawford"), "pop")


def s_secreto(t):
    b = cuando(104, "Se lo guardó") - .1; q = t - b; im = pared("wine", "choco").copy(); cara(im, SINSOMB, 34, 76, t, None, "firme" if t < b else "pillo", 1); s = capa(126, 74); d = lapiz(s); d.rectangle((1, 1, 124, 72), fill=C["cream"], outline=C["ink"]); d.line([(1, 1), (62, 40), (124, 1)], fill=C["tan"], width=2); pega(s, lacre(13), 46, 24); texto(s, 63, 60, "SU NOMBRE", 8, "wine", None, True); en_mesa(im, s, t, ini(104) + .2, 206, 84, 180, 0, -5)
    if t > b: k = min(6, int(q / .3)); pega(im, calendario("DÍA", str((1, 3, 5, 8, 11, 15, 20)[k]) if k < 6 else "ÚLTIMO", 104), 217, 14 + (3 if q / .3 % 1 < .4 and k < 6 else 0))
    return im


son(ini(104) + .2, "papel"); [son(cuando(104, "Se lo guardó") + k * .3, "papel", .7) for k in range(7)]


def s_regnier(t):
    b = cuando(105, "Como un") - .1; q = t - ini(105)
    if t < b: im = luz(pared("wine", "choco").copy(), 192, 120, 120, "ink", 60); cara(im, SINSOMB, 132, 76, t, None, "firme", 0); im = tiembla(im, t, ini(105) + .5, 3); (texto(im, 193, 28, "REGNIER", 32, "gold", centro=True)) if q > .55 else None; return im
    im = pared("slate", "coal").copy(); pega(im, marco(silueta(retrato("bombin"), "ink", "grey").crop((0, 0, 120, 112)), 126, 118, "coal"), 28, 14); s = hoja_letras((("REGNIER", "ink"), None, ("CONDENADO POR", "ink"), ("TRAICIÓN", "red"), None, ("DESAPARECIDO", "ink")), 164, 146, "FRANCIA, 1873", "navy", 8); en_mesa(im, s, t, b + .1, 190, 14, 200, 0, 3); sella(im, "¿¿??", t, cuando(105, "treinta") - .1, 90, 148, "red", -6, 16); return im


son(cuando(105, "Se llamaban") + .5, "canon", .9); son(cuando(105, "Como un"), "papel", 1.1); son(cuando(105, "treinta"), "sello", 1.1)


def s_risa(t):
    q = t - ini(106); a = .45; im = sala6().copy(); F = (("prestab", -14, 40), ("jf0", 88, 34), ("periodista", 190, 40), ("procurador", 288, 34), ("prestac", -50, 92), ("hotelero", 52, 96), ("notario", 156, 92), ("duret", 258, 96))
    for k, (n, x, y) in enumerate(F): u = q - a - k * .08; r = u > 0; pega(im, retrato(n, q5(.5 + .5 * math.sin(t * 17 + k * 2)) if r else 0, True if r and int(t * 2 + k) % 3 == 0 else parpadeo(t, k), 0, "pillo" if r else "normal"), x, y - (4 * abs(math.sin(t * 9 + k * 1.3)) if r else 0))
    d = lapiz(im); [texto(im, x, y - 6 * abs(math.sin(t * 5 + j)), "JA", 16, ("gold", "white", "mint")[j % 3], centro=True) for j, (x, y) in enumerate(((60, 26), (170, 16), (268, 30), (340, 16))) if q > a + .4 + j * .15]; return im


son(ini(106) + .5, "viva", 1.2); son(ini(106) + 1.3, "viva", 1.0); [son(ini(106) + .5 + k * .19, "pop", .4) for k in range(12)]


def s_sentencia(t):
    A = (("THÉRÈSE", SINSOMB, "5 AÑOS", "Cinco años para ella", 3), ("FRÉDÉRIC", "frederic", "5 AÑOS", "y cinco", 98), ("ROMAIN", HER(0, 0), "3 AÑOS", "Tres", 193), ("ÉMILE", HER(1, 0), "2 AÑOS", "dos", 288)); b = cuando(107, "Muchos") - .1
    if t < b:
        im = pared("slate", "coal").copy(); d = lapiz(im)
        for n, q, a, w, x in A: v = capa(120, 126); cara(v, q, 0, 12, t, None, "pena" if t > cuando(107, w) else "firme", 0); f = Image.new("RGBA", (92, 126), C["dusk"]); f.alpha_composite(v.crop((14, 0, 106, 126))); im.paste(f, (x, 26)); d = lapiz(im); d.rectangle((x, 26, x + 91, 152), outline=C["gold"], width=2); pega(im, placa(n, "ink", "gold"), x + 46 - ancho(n) // 2 - 5, 18); entra(im, placa(a, "white", "red"), t, cuando(107, w) - .05, x + 46 - ancho(a) // 2 - 5, 144, 0, 30)
        return im
    return sillas6(t, 0)


def sillas6(t, n):
    """Fila de sillas de testigos vacías; n cartelitos puestos."""
    im = pared("wine", "choco").copy(); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["tan"]); S = (("QUÉ", "VERGÜENZA"), ("ESTOY", "MALO"), ("YO NO", "FUI"), ("COBRÉ", "AL 60%"))
    for k in range(4):
        x = 8 + k * 96; pega(im, amplia(silla4(("wine", "navy", "pine", "mag")[k]), 2), x + 12, 88)
        if k < n: s = capa(86, 34); e = lapiz(s); e.rectangle((1, 1, 84, 32), fill=C["cream"], outline=C["ink"]); [texto(s, 43, 6 + j * 11, w, 8, "red" if k == 3 else "ink", None, True) for j, w in enumerate(S[k])]; pega(im, gira(s, (-4, 3, -3, 4)[k]), x + 2, 58)
    pega(im, placa("TESTIGOS", "ink", "gold"), 152, 34); return im


for w in ("Cinco años", "y cinco", "Tres", "dos"): son(cuando(107, w), "maza", .9)
son(cuando(107, "Muchos"), "apaga", .7)


def s_verguenza(t):
    b = cuando(108, "Y otros") - .1; T = (ini(108) + .1, ini(108) + .6, b - .3, cuando(108, "unos intereses") - .1); return sillas6(t, sum(t > a for a in T))


[son(a, "papel", 1.0) for a in (ini(108) + .1, ini(108) + .6, cuando(108, "Y otros") - .4)]; son(cuando(108, "unos intereses"), "pop", 1.2)


@lru_cache(None)
def carcel6():
    im = degradado([(0, "sky"), (90, "ice"), (180, "cream")]).copy(); d = lapiz(im); d.rectangle((150, 14, W, 182), fill=C["slate"], outline=C["ink"]); [d.line((150, y, W, y), fill=C["coal"]) for y in range(26, 180, 13)]; [d.line((x + (y // 13 % 2) * 14, y, x + (y // 13 % 2) * 14, y + 13), fill=C["coal"]) for y in range(26, 176, 13) for x in range(156, W, 28)]
    d.pieslice((186, 50, 270, 134), 180, 360, fill=C["ink"]); d.rectangle((186, 92, 270, 182), fill=C["ink"]); d.polygon([(186, 74), (160, 66), (160, 188), (186, 182)], fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 60, x + 30, 92), fill=C["ink"], outline=C["grey"]) for x in (300, 344)]; [d.line((x + q, 60, x + q, 92), fill=C["grey"], width=2) for x in (300, 344) for q in (8, 16, 24)]; d.rectangle((0, 182, W, H), fill=C["tan"]); d.line((0, 182, W, 182), fill=C["ink"], width=2); d.rectangle((192, 30, 264, 44), fill=C["cream"], outline=C["ink"]); texto(im, 228, 33, "PRISIÓN", 8, "ink", None, True); return im


@lru_cache(None)
def lapida6():
    c = capa(104, 116); d = lapiz(c); d.pieslice((4, 2, 98, 96), 180, 360, fill=C["grey"]); d.rectangle((4, 48, 98, 112), fill=C["grey"]); d.arc((10, 8, 92, 90), 185, 265, fill=C["white"], width=2); [texto(c, 52, y, s, t, "ink", None, True) for s, y, t in (("T. HUMBERT", 34, 8), ("CHICAGO", 54, 8), ("1918", 70, 16))]; [d.polygon([(x, 113), (x + 5, 100), (x + 9, 113)], fill=C["green"]) for x in range(0, 98, 9)]; return contorno(c)


def s_salio(t):
    b = cuando(109, "Se suele") - .1
    if t < b: q = t - ini(109); im = carcel6().copy(); k = cl(q / 1.8); pega(im, teresita("anda" if k < 1 else "pie", int(t * 7) % 4, True), 196 - 116 * k, 114); pega(im, calendario("AÑO", "1906", 80), 24, 18); return im
    im = degradado([(0, "dusk"), (110, "slate"), (184, "grey")]).copy(); d = lapiz(im); [pega(im, rascacielos(9, 384, 110, "navy", "gold", (30, 80)), 0, 52)]; d.rectangle((0, 158, W, H), fill=C["pine"]); d.line((0, 158, W, 158), fill=C["green"], width=2); cae(im, lapida6(), t, b + .1, 192, 54, .5); return im


son(ini(109), "cerrojo", .9); [son(ini(109) + .2 + k * .28, "paso", .7) for k in range(6)]; son(cuando(109, "Se suele") + .2, "golpe", 1.0); son(cuando(109, "en Chicago"), "campana", .6)


def s_sigueviva(t):
    b, c = cuando(110, "seguía viva") - .1, cuando(110, "Ni siquiera") - .1; im = pared("slate", "coal").copy(); s = capa(190, 160); d = lapiz(s); d.rectangle((1, 1, 188, 158), fill=C["cream"], outline=C["ink"]); d.rectangle((1, 1, 188, 26), fill=C["mag"], outline=C["ink"]); texto(s, 95, 9, "REVISTA, 1930", 8, "white", None, True); d.rectangle((14, 36, 96, 132), fill=C["dusk"], outline=C["ink"])
    pega(s, silueta(reduce(teresa(), 76, 89), "ink"), 17, 42); [d.line((106, 40 + j * 9, 176 - (j * 23) % 22, 40 + j * 9), fill=C["grey"]) for j in range(10)]; en_mesa(im, s, t, ini(110), 24, 10, -230, 0, -3); [entra(im, placa(w, "ink", f), t, cuando(110, v) - .1, 232, y, 170) for w, f, v, y in (("SIGUE VIVA", "mint", "seguía viva", 34), ("EN PARÍS", "cream", "en París", 60), ("SIN DINERO", "gold", "y sin", 86))]
    if t > c: texto(im, 292, 116, "¿?", 32, "red", centro=True)
    return im


son(ini(110), "papel", 1.2); [son(cuando(110, w), "pop", .8) for w in ("seguía viva", "en París", "y sin")]; son(cuando(110, "Ni siquiera"), "bip", .7)


def carretilla6(im, x, y, t):
    d = lapiz(im); c = gran_caja(0); r = reduce(c, 86, 76); pega(im, r, x + 22, y - 84); d = lapiz(im); d.polygon([(x + 10, y - 16), (x + 92, y - 16), (x + 82, y - 4), (x + 22, y - 4)], fill=C["tan"], outline=C["ink"]); d.line((x + 10, y - 16, x - 22, y - 26), fill=C["brown"], width=4); d.ellipse((x + 74, y - 8, x + 96, y + 14), fill=C["brown"], outline=C["ink"]); a = t * 5; d.line((x + 85 - 9 * math.cos(a), y + 3 - 9 * math.sin(a), x + 85 + 9 * math.cos(a), y + 3 + 9 * math.sin(a)), fill=C["sand"], width=2); d.line((x + 24, y - 4, x + 18, y + 12), fill=C["brown"], width=4)


def s_subasta(t):
    b, c = cuando(111, "Un anticuario") - .1, cuando(111, "Es el único") - .1; m = cuando(111, "mil seiscientos") - .05
    if t < c:
        im = pared("wine", "choco").copy(); pega(im, gran_caja(), 128, 12); d = lapiz(im); d.rectangle((108, 150, 276, 162), fill=C["tan"], outline=C["ink"]); d.rectangle((116, 162, 268, H), fill=C["brown"], outline=C["ink"]); entra(im, placa("SUBASTA", "ink", "gold"), t, ini(111) + .1, 20, 24, -100); cara(im, "anticuario", 268, 78, t, None, "normal" if t < m else "pillo", -1) if t > b - .3 else None; pega(im, amplia(maza(-50 if t < m else 0), 1), 40, 96 if t < m else 122)
        if t > m: entra(im, placa("1.600 FRANCOS", "white", "red"), t, m, 270, 40, 140)
        return tiembla(im, t, m, 4)
    q = t - c; im = mansion(t, "gris"); x = -60 + 90 * q; carretilla6(im, x + 26, 170, t); pega(im, anda("abuelo", t, 7), x - 26, 114); entra(im, placa("INGRESOS DE LA CAJA: 1.600", "ink", "gold"), t, c + .4, 84, 14, 0, -40); return im


son(ini(111) + .1, "pop"); son(cuando(111, "mil seiscientos"), "maza", 1.3); son(cuando(111, "mil seiscientos") + .3, "moneda", 1.0); [son(cuando(111, "Es el único") + k * .35, "engranaje", .4) for k in range(9)]
P += [(103, 0, s_juicio), (104, 0, s_secreto), (105, 0, s_regnier), (106, 0, s_risa), (107, 0, s_sentencia), (108, 0, s_verguenza), (109, 0, s_salio), (110, 0, s_sigueviva), (111, 0, s_subasta)]


# ============ 14. EL CIERRE ============
def s_cadena(t):
    e = cuando(113, "Y las cartas") - .1; K = (("BANQUERO", "banquero", 112, "El banquero", 2), ("JUEZ", "jf0", 112, "del juez", 79), ("ABOGADO", "waldeck", 112, "de los abogados", 156), ("CARTAS", None, 113, "de las cartas", 233), ("FRÉDÉRIC", "frederic", 113, "Frédéric", 310)); im = giro(t, "navy", "ink", 4)
    if t < ini(112) + 2.0 and t < cuando(112, "El banquero") - .1: q = t - ini(112); pega(im, gran_caja(), 132, 22); [texto(im, x, y + 3 * math.sin(t * 3 + x), "?", 32, "gold", centro=True) for k, (x, y) in enumerate(((70, 50), (312, 40), (48, 110), (334, 112))) if q > .2 + k * .2]; return im
    for k, (s, g, n, w, x) in enumerate(K):
        a = cuando(n, w) - .1
        if t < a: continue
        y = 46 + 130 * (1 - sale(t - a, .3)); f = Image.new("RGBA", (72, 92), C["wine" if k == 4 else "dusk"])
        if g: v = capa(120, 140); cara(v, g, 0, 0, t, None, "pillo" if k == 4 else "firme", 1 if k < 4 else -1); f.alpha_composite(v.crop((24, 18, 96, 110)))
        else: [f.alpha_composite(gira(cartita(), z), (10 + j * 3, 14 + j * 20)) for j, z in enumerate((-8, 6, -4))]
        im.paste(f, (x, int(y))); d = lapiz(im); d.rectangle((x, y, x + 71, y + 91), outline=C["gold" if k < 4 else "red"], width=2); pega(im, placa(s, "ink", "gold" if k < 4 else "cream"), x + 36 - ancho(s) // 2 - 5, y + 92)
        if k: flecha(im, x - 24, 34, x + 16, 34, "gold" if k < 4 else "red", 4)
    return im


[son(ini(112) + .2 + k * .2, "bip", .5) for k in range(4)]; [son(cuando(n, w), "zas", .7) for n, w in ((112, "El banquero"), (112, "del juez"), (112, "de los abogados"), (113, "de las cartas"))]; son(cuando(113, "Frédéric"), "golpe", 1.2)


def s_circulo(t):
    q = t - ini(114); n = int(cl(q / 1.6) * 8); im = giro(t, "gold", "orange", 4); pega(im, reduce(gran_caja(), 108, 96), 145, 40); Q = (("prestamista", 40, 10, 0), ("banquero", 104, 4, 0), ("waldeck", 236, 4, 0), ("jf0", 306, 10, 0), ("prestac", 312, 96, 1), ("duret", 232, 108, 1), ("procurador", 112, 108, 1), ("prestab", 42, 96, 1))
    for k, (g, x, y, z) in enumerate(Q): pega(im, figura(g if g in FIGURAS else "abogado", "senala" if k < n else "pie", 0, bool(z)), x, y)
    return im


[son(ini(114) + .1 + k * .2, "pop", .7) for k in range(8)]


def s_pregunta(t):
    b, c = cuando(115, "Te leo") - .1, ini(115) + .4; im = giro(t, "navy", "dusk", 5); presentador(im, 16, 82, t, 115, "pillo", 1 if t < b else 0)
    for k, s in enumerate(("LA DIRECCIÓN", "EL TESTAMENTO", "UN CRAWFORD", "LA CAJA")): y = 18 + k * 36; a = c + k * .2; (entra(im, placa("   " + s, "ink", "cream", t=8), t, a, 196, y, 200), lapiz(im).rectangle((202, y + 4, 210, y + 12), fill=C["white"], outline=C["ink"])) if t > a + .35 else entra(im, placa("   " + s, "ink", "cream", t=8), t, a, 196, y, 200)
    if t > b: d = lapiz(im); s = capa(48, 40); e = lapiz(s); e.rounded_rectangle((1, 1, 46, 28), 5, fill=C["white"]); e.polygon([(10, 28), (22, 28), (10, 38)], fill=C["white"]); [e.ellipse((10 + j * 11, 12, 15 + j * 11, 17), fill=C["ink" if int(t * 5) % 3 != j else "red"]) for j in range(3)]; en_mesa(im, contorno(s), t, b, 128, 42, 0, 40)
    return im


[son(ini(115) + .4 + k * .2, "tecla", 1.0) for k in range(4)]; son(cuando(115, "Te leo"), "pop", 1.1)


def s_proximo6(t):
    b, c = cuando(116, "un zapatero") - .1, cuando(116, "un uniforme") - .1
    if t < b: q = t - ini(116); im = giro(t, "red", "wine", 6); pega(im, reduce(gran_caja(2 if q > .5 else 0), 172, 152), 176, 28); pega(im, casco6(), 206, 34) if q > .6 else None; presentador(im, 24, 80, t, 116, "pillo", 1); return im
    im = pared("green", "pine").copy(); cara(im, "zapatero6", 40, 78, t, None, "normal" if t < c else "pillo", 1)
    if t > c: k = sale(t - c, .35); pega(im, uniforme6(), 214 + 180 * (1 - k), 74); pega(im, casco6(), 242 + 180 * (1 - k), 14); entra(im, cartela("2.ª MANO"), t, cuando(116, "de segunda") - .1, 290, 96, 0, 40)
    return im


@lru_cache(None)
def uniforme6():
    c = capa(122, 142); d = lapiz(c); d.polygon([(4, 141), (8, 34), (34, 14), (88, 14), (114, 34), (118, 141)], fill=C["navy"]); d.rectangle((44, 4, 78, 20), fill=C["red"]); d.rectangle((44, 4, 78, 7), fill=C["gold"]); [d.ellipse((x - 4, y, x + 4, y + 8), fill=C["gold"], outline=C["tan"]) for x in (48, 74) for y in range(34, 130, 20)]; d.line((61, 20, 61, 141), fill=C["ink"], width=2); d.rectangle((4, 116, 118, 126), fill=C["ink"]); d.rectangle((52, 113, 70, 129), fill=C["gold"], outline=C["tan"])
    for x in (6, 84): d.ellipse((x, 22, x + 32, 38), fill=C["gold"], outline=C["tan"]); [d.line((x + 3 + j * 4, 34, x + 3 + j * 4, 46), fill=C["gold"], width=2) for j in range(8)]
    d.line((36, 20, 20, 112), fill=C["ink"], width=3); return contorno(c, "ink")


son(ini(116), "zas"); son(ini(116) + .5, "cerrojo"); son(cuando(116, "un zapatero"), "zas", .7); son(cuando(116, "un uniforme"), "papel", 1.2); son(cuando(116, "de segunda"), "pop")


@lru_cache(None)
def ayuntamiento6():
    im = cielo_dia().copy(); pega(im, casas(8, 420, 110, "dia", (60, 90)), -10, 72); d = lapiz(im); d.rectangle((70, 60, 314, 182), fill=C["orange"], outline=C["ink"]); [d.line((71, y, 313, y), fill=C["brown"]) for y in range(70, 180, 9)]; d.polygon([(60, 62), (90, 30), (294, 30), (324, 62)], fill=C["choco"], outline=C["ink"]); d.rectangle((168, 6, 216, 62), fill=C["sand"], outline=C["ink"]); d.polygon([(162, 8), (192, -22), (222, 8)], fill=C["choco"], outline=C["ink"]); d.ellipse((178, 16, 206, 44), fill=C["white"], outline=C["ink"], width=2); d.line((192, 30, 192, 20), fill=C["ink"], width=2); d.line((192, 30, 200, 33), fill=C["ink"], width=2)
    for x in (84, 118, 236, 270): [(d.rectangle((x, y, x + 26, y + 34), fill=C["cream"], outline=C["ink"]), d.rectangle((x + 4, y + 4, x + 22, y + 30), fill=C["blue"]), d.line((x + 13, y + 4, x + 13, y + 30), fill=C["cream"], width=2)) for y in (74, 126)]
    d.pieslice((164, 104, 220, 160), 180, 360, fill=C["ink"]); d.rectangle((164, 132, 220, 182), fill=C["ink"]); d.rectangle((130, 72, 254, 92), fill=C["cream"], outline=C["ink"]); texto(im, 192, 78, "AYUNTAMIENTO", 8, "wine", None, True); d.rectangle((0, 182, W, H), fill=C["tan"]); d.line((0, 182, W, 182), fill=C["ink"], width=2); return im


def s_ayuntamiento(t):
    b = cuando(117, "toma") + .25; im = ayuntamiento6().copy(); q = t - b
    if q > 0: h = casco6(3); y = -h.height + (h.height - 88) * sale(q, .18) + 4 * (q < .3); pega(im, h, 192 - h.width // 2, y); [humo(im, 192 + s * 110, 60, q, .5) for s in (-1, 1)]
    return tiembla(im, t, b + .15, 6)


son(cuando(117, "toma") + .35, "canon", 1.1); son(fin(117) + .3, "campana", .8)


def s_final(t):
    q = t - ini(118); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(118) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 118, guino=t > fin(118)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(118), "zas"); son(fin(118), "brillo"); son(fin(118) + .5, "zas")
P += [(112, 0, s_cadena), (114, 0, s_circulo), (115, 0, s_pregunta), (116, 0, s_proximo6), (117, 0, s_ayuntamiento), (118, 0, s_final)]

# ============ MONTAJE ============
M.monta(P)
PARTES = [(M.PARTE[n], ini(n)) for n in range(7, len(M.TXT)) if M.PARTE[n] != M.PARTE[n - 1]]


def rotulo(im, t):
    """Título de cada parte en sus primeros segundos."""
    for k, (s, a) in enumerate(PARTES[:-1], 1):
        q = t - a + .1
        if 0 <= q < 2.3: p = placa(f"{k}. {s.upper()}", "gold", "ink", "gold"); pega(im, p, -p.width + (p.width + 8) * (sale(q, .3) if q < 2 else 1 - sale(q - 2, .3)), 8)
    return im


M.encima = rotulo


# ============ MÚSICA ============
PIEZA = dict(zip([p for p, _ in PARTES], ("vals", "paris", "maquina", "sigilo", "corte", "vals", "tango", "marcha", "misterio", "noir", "sigilo", "corte", "vals")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion y en los ahorradores."""
    L = [("sigilo", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .8}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(fin(6) - .05, fin(6) + 1.5), (ini(9) - .15, fin(9) + .4), (cuando(21, "lo perdía") - .1, fin(21) + .6), (cuando(22, "¿Me") - .15, fin(22) + .9), (cuando(29, "«Pues") - .15, fin(29) + 1.0), (ini(40) - .1, fin(40) + .4), (cuando(47, "La fortuna era") - .15, fin(47) + 1.0), (ini(50) - .1, fin(50) + .5),
              (ini(83) - .3, fin(85) + 1.7), (cuando(89, "Nada") - .1, cuando(89, "Nada") + 1.0), (ini(94) - .1, fin(94) + .1), (ini(96) - .1, fin(97) + .6), (cuando(105, "Se llamaban") - .3, cuando(105, "Como un") - .1), (fin(105), ini(106) - .1), (fin(114), fin(114) + .9), (fin(117), fin(117) + 1.4)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
