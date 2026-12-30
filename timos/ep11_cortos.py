"""Shorts del episodio 11 (1080x1920): cuenta, quien y rapidos.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep11_cortos.py cuenta --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep11 as E
from vertical import *
from boston import *
from boston import _nola, _correos11
from cleveland import sala8
import vertical

M = E.M; PZ, PZS, BEN, RAD, RADC, G_ = E.PZ, E.PZS, E.BEN, E.RAD, E.RADC, E.G_


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; los sombreros asoman por arriba y por los lados."""
    o = "guiño" if guino else parpadeo(t + x * .013) if ojos is None else ojos
    if quien == "anfitrion": sp = busto("anfitrion", boca, o, mira, gesto)
    else: sp = (quien if callable(quien) else E.RET(quien))(E.q5(boca), o, mira, gesto)
    e = max(0, sp.height - 140); pega(im, sp.crop((0, 0, sp.width, max(1, int(134 + e - dy)))), x - (sp.width - 120) // 2, y - e + dy)


def final_(c, k, t):
    im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(k, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im


def doble(im, x, y=0):
    """Ventana vertical de una escena apaisada ampliada al doble; si falta suelo por abajo, lo repite en espejo."""
    a = np.array(amplia(im, 2))[y:y + VH, x:x + VW]; n = VH - len(a); return Image.fromarray(np.concatenate([a, a[-n:][::-1]]) if n > 0 else a)


@lru_cache(None)
def callev(x=0): return doble(calle11(x // 2), x % 2, 96)       # calle de Boston; el suelo queda en y = 284


def fig(im, s, x, y=284, k=2): s = amplia(s, k) if k != 1 else s; pega(im, s, x, y - s.height)


def colav(im, t, x, n, paso=46, k0=0, y=284, anda=False, izq=False, papel=None):
    """Cola a tamaño doble desde x hacia la izquierda; papel: lo que lleva cada uno en alto."""
    for k in range(n - 1, -1, -1):
        xx = x - paso * k
        if -130 < xx < VW + 20: fig(im, vec(k + k0, "anda" if anda else "pie", int(t * 7) + k if anda else 0, izq), xx, y - (0 if anda else int(3 * abs(math.sin(t * 5 + k * 1.7)))))
    if papel: [pega(im, gira(papel, 12 * math.sin(t * 5 + k)), x - paso * k + 34, y - 178 - int(10 * abs(math.sin(t * 6 + k * 1.3)))) for k in range(n) if -60 < x - paso * k < VW]


def saltav(im, s, t, t0, x, y, d=.35): E.salta(im, s, t, t0, x, y, d)


def renglones(im, y, L, paso=28):
    """Rótulos de tiza: (texto, tamaño, color, aparece ya)."""
    for s, tam, col, si in L: si and grande(im, y, s, tam, col); y += tam + paso - 16
    return y


def cajas(im, t, caja, debe):
    """Pizarra partida: lo que hay en caja y lo que se debe."""
    for v, x, s, col in ((caja, 58, "EN CAJA", "mint"), (debe, 160, "DEBE", "red")):
        if v is not None: w = 24 * len(str(v)) + 20; texto(im, x, 18, s, 8, "white", centro=True); texto(im, x - w // 2, 34, str(v), 24, col); texto(im, x + w // 2 - 16, 41, "$", 16, col)
    lapiz(im).line((109, 16, 109, 64), fill=C["white"], width=2)


def lluvia(im, t, sp, n=8, v=110, seed=3):
    r = random.Random(seed)
    for k in range(n): x, f = r.randrange(0, 180), r.random(); pega(im, gira(sp, 40 * math.sin(t * 3 + k)), x, -40 + (t * v * r.uniform(.8, 1.2) + f * 330) % 330)


def judicatura(im, t, gesto="normal"):
    """Los tres jueces, apretados en vertical, cabeceando un poco."""
    [bustov(im, q, x, t + k, y=y + round(1.6 * math.sin(t * 2.6 + 2 * k)), gesto=gesto) for k, (q, x, y) in enumerate((("juez1", -28, 118), ("juez2", 124, 118), ("juez0", 48, 132)))]; return im


@lru_cache(None)
def supremov(): return doble(supremo11(), 276, 0)


def estradov(im, y=262):
    d = lapiz(im); d.rectangle((0, y, VW, VH), fill=C["brown"], outline=C["ink"], width=2); d.rectangle((0, y - 6, VW, y + 4), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, y + 16, x + 62, y + 104), outline=C["choco"], width=2) for x in (6, 77, 148)]; return im


def presenta_(c, k, son, tras):
    """Boston, 1920 · Ponzi promete un 50 % · tras(t): el resto de la frase."""
    q = c.cuando; a = q(k, "Ponzi promete") - .1; h = q(k, "un cincuenta") - .1; son(c.ini(k) + .1, "campana", .8); son(q(k, "1920"), "golpe", .6); son(q(k, "Ponzi promete"), "brillo", .7); son(q(k, "un cincuenta"), "golpe", .9)

    def f(t):
        if t < a: im = callev(240 + int(10 * (t - c.ini(k)))).copy(); colav(im, t, 150, 6, 44, 1); rotulo_(im, "BOSTON", t, c.ini(k), 26, tam=24); rotulo_(im, "1920", t, q(k, "1920") - .1, 68, "cream", tam=24); return im
        r = tras(t)
        if r is not None: return r
        im = rayosv(t, "gold", "orange"); bustov(im, PZ, 48, t, y=140, gesto="pillo", guino=t > h + .7, boca=habla(t, a, h + .8)); base(im, 272); t > h and saltav(im, placa("+50 %", "white", "wine", t=32), t, h, 108, 52); t < h and rotulo_(im, "PONZI", t, a, 30, tam=32); return im
    return f


# ============ 1. LA CUENTA ============
def cuenta_():
    c = Corto(M, ["Cuanto más éxito tenía este hombre, más arruinado estaba. Se ve con una sola cuenta.", "Boston, 1920. Ponzi promete un cincuenta por ciento en noventa días. Y la gente hace cola para darle el dinero.", 38, 39, 40, 41, 45, 46, 47, (154, None, "Ya no son"), 156, 157, 158, "Cómo aguantó ocho meses, y quién lo destapó, está en el vídeo completo."], {0: .35, 1: .25, 8: .3, 12: .55})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b = q(0, "más arruinado") - .1, q(0, "Se ve") - .1
        if t > b: im = pizarrav().copy(); bustov(im, "anfitrion", 48, t, c.boca(0, t), y=140, gesto="pillo"); base(im, 270); grande(im, 30, "90 - 150", 24, "white"); t > q(0, "cuenta") - .25 and grande(im, 74, "= ¿?", 32); return im
        im = rayosv(t, "gold", "orange") if t < a else rayosv(t, "wine", "ink"); lluvia(im, t, billete() if t < a else billete(), 12, 110 if t < a else -140); x = 48 + (2 * math.sin(t * 40) if a < t < a + .3 else 0); bustov(im, PZ, x, t, y=140, gesto="pillo" if t < a else "susto"); base(im, 272); d = lapiz(im)
        for x0, s, col, v in ((10, "ÉXITO", "mint", cl(t / 1.9)), (170, "RUINA", "red", cl((t - a) / 1.0))):
            if s == "RUINA" and t < a: continue
            h = 8 + 168 * v; d.rectangle((x0, 44, x0 + 34, 226), fill=C["ink"], outline=C["gold"], width=2); d.rectangle((x0 + 5, 221 - h, x0 + 29, 221), fill=C[col]); p = placa(s, "ink", "cream"); pega(im, p, min(VW - p.width - 2, max(2, x0 + 17 - p.width // 2)), 24); d = lapiz(im)
        return im
    [son(.05 + k * .16, "tic", .6 + .04 * k) for k in range(11)]; son(.05, "moneda", .9); son(q(0, "más arruinado"), "golpe", 1.2); son(q(0, "más arruinado") + .1, "caida", .8); son(q(0, "Se ve"), "pluma", 1.0); son(q(0, "cuenta"), "pop", .7)

    b1, g1 = q(1, "en noventa") - .1, q(1, "Y la gente") - .1; son(b1 + .1, "papel", .8); [son(g1 + .1 + k * .14, "papel", .5) for k in range(9)]

    def tras(t):
        if t < b1: return None
        if t < g1: im = rayosv(t, "navy", "blue"); centra(im, amplia(calendario("DÍAS", str(max(1, min(90, int((t - b1) * 90 / .9)))), 84), 2), 70); return base(im, 276)
        im = callev(300).copy(); colav(im, t, 178, 7, 38, 0, papel=amplia(billete(), 2)); return im
    presenta = presenta_(c, 1, son, tras)

    def reparto(t):
        b, e = ep(38, "Diez se") - .1, ep(38, "Quedan") - .1; im = pizarrav().copy(); cajas(im, t, 100 if t < b + .6 else 90, None); k0 = sale(t - c.ini(2) + .1, .4); r = sale(t - b - .1, .6) if t > b + .1 else 0
        t > b - .3 and bustov(im, agente(), 88 + 140 * (1 - sale(t - b + .3, .4)), t, y=140, gesto="pillo", mira=-1); base(im, 270, "brown", "choco")
        for k in range(10):
            x, y = 14 + (k % 5) * 38, 78 + (k // 5) * 34; m = capa(36, 28); d = lapiz(m); d.rectangle((1, 1, 34, 26), fill=C["mint"], outline=C["ink"]); d.rectangle((4, 4, 31, 23), outline=C["green"]); texto(m, 18, 6, "10", 16, "pine", None, True)
            if k == 9: x += (52 - x) * r; y += 78 * r
            else: y -= 150 * (1 - k0) if k0 < 1 else 0
            pega(im, m, x, y)
        t > b and pega(im, placa("EL AGENTE", "ink", "gold"), 14, 236); t > e and [destello(im, x, y, t * 1.5 + x) for x, y in ((14, 36), (100, 60))]; return im

    def debe(t):
        g = ep(39, "ciento") - .1; im = pizarrav().copy(); cajas(im, t, 90, 150 if t > g else None); bustov(im, PZ, 48, t, y=124, gesto="pillo", mira=0, guino=t > g + .7); base(im, 258); k = sale(t - c.ini(3), .35); pega(im, gira(pagare11(188), -3), 10, 190 + 200 * (1 - k)); return im

    def faltan(t):
        b, e = ep(40, "¿De dónde") - .1, ep(40, "Del siguiente") - .1; im = pizarrav().copy(); cajas(im, t, 90, 150); saltav(im, placa("FALTAN 60 $", "white", "red", t=16), t, c.ini(4), 108, 96)
        if b < t < e: bustov(im, "anfitrion", 48, t, c.boca(4, t), y=140, gesto="normal", mira=0); base(im, 270)
        elif t > e: k = sale(t - e, .4); bustov(im, "tu11", 48 + 190 * (1 - k), t, y=140, mira=0 if t > e + .5 else -1, ojos=None); base(im, 270); pega(im, gira(dolar11(1), 5 * math.sin(t * 6)), 140 + 190 * (1 - k), 208); t > e + .35 and pega(im, placa("EL SIGUIENTE", "ink", "gold"), 14, 250)
        else: base(im, 270)
        return im

    def agujero(t):
        b = ep(41, "Era un") - .1
        if t < b: im = rayosv(t, "tan", "brown"); bustov(im, "tu11", 48, t, y=140, gesto="normal"); base(im, 270); g = ep(41, "no era") - .1; grande(im, 46, "INGRESO", 24, "cream"); t > g and lapiz(im).line((20, 60, 20 + 176 * cl((t - g) / .2), 56), fill=C["red"], width=6); return im
        im = rayosv(t, "sand", "tan"); k = min(1, rebote(t - b, .45)); s = agujero11(184, ""); saltav(im, s, t, b, 108, 168, .45); t > b + .5 and grande(im, 158, "-60 $", 32, "red"); r = ((t - b) % .9) / .9; t > b + .4 and [pega(im, gira(billete(), 300 * r + j * 70), 60 + j * 34, 60 + 110 * r + 16 * (j % 2)) for j in range(3) if r < .85]; return im
    son(ep(41, "no era"), "tacha", .7)

    def setenta(t):
        b = ep(45, "necesitas") - .1; im = rayosv(t, "navy", "blue"); n = 0 if t < b else 1 + min(2, int((t - b) / .85)); N = (6, 10, 17, 28)[n]; ya = (0, 6, 10, 17)[n]
        d = lapiz(im); d.rectangle((0, 286, VW, VH), fill=C["navy"], outline=C["ink"])
        for fi in range(4, -1, -1):
            for co in range(6):
                k = fi * 6 + co
                if k < N: s = vec(k * 5 + k // 3); pega(im, s, -8 + co * 34 + (fi % 2) * 14, 288 - 38 * fi - s.height - (8 * abs(math.sin(t * 6 + k)) if k >= ya else 0))
        pega(im, placa(f"DÍA {45 * n}", "ink", "cream", t=16), 3, 20); n and pega(im, placa("+67 %", "white", "wine", t=16), 126, 20); return im

    def marcador11(im, dia, n):
        d = lapiz(im); d.rectangle((3, 26, 212, 90), fill=C["ink"], outline=C["gold"], width=2); texto(im, 108, 34, f"DÍA {E.miles(dia)}", 16, "white", centro=True); texto(im, 108, 62, E.miles(n), 16, "gold", centro=True); pega(im, placa("CUENTA NUESTRA", "white", "slate"), 86, 8)

    def crece(t):
        a, b = c.ini(7), c.fin(7); u = cl((t - a) / (b - a)) ** 1.8; s = 41.8 * u; n = (5 / 3) ** s
        if s < 5:
            im = rayosv(t, "navy", "blue"); d = lapiz(im); d.rectangle((0, 286, VW, VH), fill=C["navy"], outline=C["ink"])
            for k in range(min(14, max(1, int(n))) - 1, -1, -1): fig(im, vec(k * 5 + k // 3), 52 + ((k % 4) * 44 if n > 1.9 else 0) - (52 if n > 1.9 else 0) + (k // 4 % 2) * 14, 284 - 40 * (k // 4))
        elif s < 14:
            im = callev(180).copy(); [colav(im, t + k, 210 - k * 9, 7, 36, k * 2, 200 + k * 15) for k in range(min(7, int(2 + (s - 5) * .8)))]
        elif s < 25:
            im = doble(mapa_usa(()), 400, 0); r = random.Random(3); d = lapiz(im)
            for _ in range(int(80 * (s - 13))):
                x, y = 124 + r.gauss(0, 1) * 11 * (s - 12), 176 + r.gauss(0, 1) * 11 * (s - 12)
                if 0 < x < VW and 94 < y < 380 and im.getpixel((int(x), int(y) + 3))[2] < 215: d.rectangle((x - 2, y, x + 2, y + 6), fill=C["wine"]); d.line((x - 4, y - 1, x + 4, y - 1), fill=C["ink"], width=2)
        else: im = espaciov().copy(); E.mira_(im, planeta(int(t * 6), 92, round(cl((s - 25) / 16.8) * 20) / 20), 108, 196)
        marcador11(im, int(s * 45), n); return im

    @lru_cache(None)
    def espaciov(): im = Image.new("RGBA", (VW, VH), C["ink"]); d = lapiz(im); r = random.Random(6); [d.point((r.randrange(VW), r.randrange(VH)), fill=C[r.choice(("white", "ice", "gold"))]) for _ in range(120)]; return im

    def humanidad(t):
        b = ep(47, "Y mes y") - .1; im = espaciov().copy()
        if t < b: E.mira_(im, planeta(0, 98, 1.0), 108, 184); saltav(im, placa("TODA LA", "ink", "gold", t=16), t, c.ini(8), 108, 34); saltav(im, placa("HUMANIDAD", "ink", "gold", t=16), t, c.ini(8) + .1, 108, 64); return im
        E.mira_(im, planeta(0, 66, 1.0), 74, 236); s = G_(pzito("senala", 0, False, False), 1.5); pega(im, s, 24, 180 - s.height); pega(im, gira(catalejo11(), 18), 92, 84 - 4 * math.sin(t * 2)); t > b + .8 and dice(im, 74, 34, ["¿HAY", "ALGUIEN?"], 10, t=16); return im

    def ahora(t):
        im = doble(calle_hoy(), 420, 96); [fig(im, hoy(k), 88 - 46 * k, 284 - int(3 * abs(math.sin(t * 3 + k)))) for k in range(3, -1, -1)]; rotulo_(im, "HOY", t, c.ini(9), 26, tam=24); return im
    son(c.ini(9) + .1, "zas", .7)

    def mismo(t):
        b, h = ep(156, "«Funciona") - .1, ep(156, "A mi cuñado") - .1; im = Image.new("RGBA", (VW, VH), C["ink"]); im.paste(rayosv(t, "tan", "brown", 90).crop((0, 0, VW, 137)), (0, 0)); im.paste(rayosv(t, "dusk", "navy", 220).crop((0, 141, VW, 280)), (0, 141)); v = c.boca(10, t) if t > b else 0
        bustov(im, "cunado", 10, t, v, y=3, gesto="pillo"); im.paste(rayosv(t, "dusk", "navy", 220).crop((0, 141, VW, 280)), (0, 141)); bustov(im, "cuhoy", 10, t, v, y=144, gesto="pillo"); d = lapiz(im); d.rectangle((0, 136, VW, 141), fill=C["gold"], outline=C["ink"]); base(im, 276, "coal", "slate", "slate")
        pega(im, placa("1920", "ink", "gold", t=16), 134, 14); pega(im, placa("HOY", "ink", "gold", t=16), 144, 152); t > h and (pega(im, gira(dolar11(1), 5 * math.sin(t * 5)), 138, 78), pega(im, movil10(("+50",), "mint", 60, 84), 144, 186)); return im

    def frase(t):
        b, e = ep(157, "Que te paguen") - .1, ep(157, "no demuestra") - .1; im = pizarrav().copy(); bustov(im, "anfitrion", 48, t, c.boca(11, t), y=140, gesto="normal"); base(im, 270); renglones(im, 14, (("QUE TE", 16, "white", t > b), ("PAGUEN", 16, "white", t > b), ("NO DEMUESTRA", 16, "red", t > e), ("QUE HAYA", 16, "white", t > e + .7), ("UN NEGOCIO", 16, "white", t > e + .9)), 24); return im

    def detras(t):
        b = ep(158, "detrás") - .1; im = doble(calle_hoy(), 150, 96); [fig(im, hoy(k), 176 - 52 * k, 284 - int(3 * abs(math.sin(t * 3 + k)))) for k in range(2)]; x = 40; fig(im, hoy(5, 0, t > b), x)
        if t > b + .3: rotulo_(im, "¿HOLA?", t, b + .1, 74, "cream", tam=16, x=70); d = lapiz(im); [d.line((4 + 20 * k, 292, 14 + 20 * k, 292), fill=C["grey"], width=3) for k in range(3)]
        return im

    c.monta([(0, 0, gancho, 312), (1, 0, presenta, 312), (2, 0, reparto, 312), (3, 0, debe, 324), (4, 0, faltan, 312), (5, 0, agujero, 312), (6, 0, setenta, 322), (7, 0, crece, 322), (8, 0, humanidad, 322), (9, 0, ahora, 322), (10, 0, mismo, 314), (11, 0, frase, 312), (12, 0, detras, 322), (13, 0, lambda t: final_(c, 13, t), 312)])
    return c, S, "misterio"


# ============ 2. ¿SABE USTED QUIÉN SOY? ============
def quien_():
    c = Corto(M, ["Se había escapado, y nadie lo reconocía. Solo tenía que hacer una cosa: callarse.", "Es Carlo Ponzi. Unos años antes, en Boston, la gente hacía cola para darle su dinero. Ahora lo han condenado otra vez.", *range(140, 149), "Cómo consiguió que le dieran millones, está en el vídeo completo."], {0: .35, 1: .25, 10: .6})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c); CAM = "ponzic"; a0 = q(0, "Solo tenía")

    def marv(t, tipo="dia", x=280): return doble(alta_mar(t, tipo), x, 40)

    def borda(im, y=270):
        d = lapiz(im); d.rectangle((0, y, VW, y + 9), fill=C["white"], outline=C["ink"]); d.rectangle((0, y + 9, VW, VH), fill=C["navy"]); d.rectangle((0, y + 16, VW, y + 19), fill=C["gold"]); return im

    def brazo(im, x, y, n=3):
        """Brazo en alto con la bandeja."""
        d = lapiz(im); d.line((x, y, x + 32, y - 128), fill=C["ink"], width=21); d.line((x, y, x + 32, y - 127), fill=C["white"], width=17); pega(im, bandeja11(n), x - 16, y - 176); d = lapiz(im); d.ellipse((x + 20, y - 140, x + 44, y - 116), fill=C["skin"], outline=C["ink"])

    def cartel(im, t, t0):
        k = min(1, rebote(t - t0, .35)); s = capa(100, 116); d = lapiz(s); d.rectangle((1, 1, 98, 114), fill=C["cream"], outline=C["ink"], width=2); texto(s, 50, 8, "SE BUSCA", 8, "wine", None, True); s.paste(foto8(PZ, 80, 86).convert("RGB").resize((80, 86)), (10, 22)); pega(im, gira(s, -4), 4, 8 - 150 * (1 - k))

    def gancho(t):
        a, b = q(0, "Solo tenía") - .1, q(0, "callarse") - .1
        if t < a: im = rayosv(t, "sky", "blue"); bustov(im, CAM, 22, t, y=140, mira=-1 if int(t * 1.6) % 2 else 1); brazo(im, 134, 274); base(im, 272, "navy", "ink", "gold"); cartel(im, t, -.3); t > q(0, "nadie") - .1 and texto(im, 158, 34, "¿?", 32, "gold", centro=True, sombra="ink"); return im
        im = rayosv(t, "slate", "navy"); x = 48 + (int(t * 18) % 2 * 2 - 1 if t > b else 0); bustov(im, CAM, x, t, y=140, gesto="susto" if t > b else "normal", ojos=False if t > b else None); base(im, 272, "navy", "ink", "gold")
        if t > b: pega(im, amplia(cremallera(max(.1, cl((t - b) / .35)), 22), 2), x + 32, 206); saltav(im, placa("CALLARSE", "white", "red", t=24), t, b, 108, 56)
        else: rotulo_(im, "UNA COSA", t, a + .3, 40, tam=24)
        return im
    son(.03, "pop", .9); son(q(0, "nadie"), "pop", .8); son(q(0, "Solo tenía"), "zas", .6); son(a0 + .3, "brillo", .7); son(q(0, "callarse"), "zas", .8); son(q(0, "callarse") + .3, "golpe", 1.1)

    def presenta(t):
        a, b, e = q(1, "Unos años") - .1, q(1, "la gente") - .1, q(1, "Ahora lo") - .1
        if t < a: im = rayosv(t, "gold", "orange"); u = t - c.ini(1) - .45; bustov(im, PZ if u > 0 else CAM, 48, t, y=140, gesto="pillo" if u > 0 else "normal"); 0 < u + .1 < .5 and humo(im, 108, 200, u + .1); base(im, 272); u > .1 and rotulo_(im, "PONZI", t, c.ini(1) + .55, 34, tam=32); return im
        if t < b: im = callev(240).copy(); rotulo_(im, "BOSTON", t, a + .1, 30, tam=24); rotulo_(im, "1920", t, a + .4, 72, "cream", tam=24); colav(im, t, 60 + 60 * cl((t - a) / 1.2), 5, 44, 1); return im
        if t < e: im = callev(300).copy(); colav(im, t, 34, 5, 38, 0); fig(im, pzito(izq=True), 92); [pega(im, gira(amplia(billete(), 2), 200 * u), 40 + 90 * u, 170 - 96 * math.sin(math.pi * u)) for k in range(3) for u in (((t - b) * 1.3 + k / 3) % 1,)]; return im
        im = doble(sala8(), 276, 0); bustov(im, PZS, 48, t, y=140, gesto="susto"); base(im, 270); sella(im, "OTRA VEZ", t, q(1, "otra vez") - .1, 108, 250, "red", -7, 24); return im
    son(c.ini(1) + .4, "zas", .9); son(q(1, "en Boston"), "campana", .7); [son(q(1, "la gente") + k * .16, "papel", .5) for k in range(9)]; son(q(1, "Ahora lo"), "zas", .5); son(q(1, "otra vez"), "maza", 1.3)

    def camarero(t):
        b, e, f, g = (ep(140, w) - .1 for w in ("De camarero", "Con la cabeza", "y un bigote", "Nadie"))
        if t < b: im = marv(t, "noche", 200); pega(im, barco(210), -60 + 34 * (t - c.ini(2)), 178 + 3 * math.sin(t * 2)); rotulo_(im, "1926", t, c.ini(2) + .1, 34, tam=32); return im
        if t < g: im = rayosv(t, "sky", "blue"); bustov(im, "ponziw" if t < e else "ponzic0" if t < f else CAM, 22, t, y=140); brazo(im, 134, 274); base(im, 272, "navy", "ink", "gold"); t > e and t < e + .5 and [destello(im, 56 + 26 * k, 130 + 12 * (k % 2), t + k * .2) for k in range(3)]; return im
        im = paredv("navy", "blue").copy(); [ojo_buey(im, x, 64, 30, t, "dia") for x in (54, 162)]; bustov(im, "gacet2", -36, t, y=122, ojos=None, mira=0); bustov(im, "vecina0", 132, t, y=122, mira=0); bustov(im, CAM, 48, t, y=140, mira=1 if int(t * 1.5) % 2 else -1); d = lapiz(im); d.rectangle((0, 266, VW, VH), fill=C["wine"], outline=C["ink"]); d.rectangle((0, 266, VW, 290), fill=C["white"], outline=C["ink"]); [d.pieslice((x, 278, x + 27, 302), 0, 180, fill=C["white"], outline=C["ink"]) for x in range(0, VW, 27)]; d.rectangle((0, 267, VW, 289), fill=C["white"]); [(d.ellipse((x, 260, x + 58, 278), fill=C["ice"], outline=C["ink"]), d.ellipse((x + 6, 262, x + 52, 274), fill=C["orange"])) for x in (4, 154)]; return im

    def salvado(t): im = marv(t, "dia"); bustov(im, CAM, 48, t, y=140, gesto="pillo", ojos=True if int(t * 1.2) % 3 else None); borda(im); rotulo_(im, "A SALVO", t, c.ini(3) + .1, 44, "mint", tam=24); return im

    def nosoporta(t):
        im = rayosv(t * 2, "wine", "ink"); s = retrato(CAM, 0, False, -1 if int(t * 5) % 2 else 1, "susto").crop((14, 8, 106, 122)); s = amplia(s, 2); pega(im, s, 16 + int(t * 16) % 2 * 2, 56); base(im, 282, "navy", "ink", "gold"); E.sudor(im, 188, 96, t); E.sudor(im, 12, 130, t + .4); return im

    def quien(t):
        b = ep(143, "«¿Usted") - .1; im = doble(radio11(t), 380, 24); bustov(im, RADC, 104, t, y=130, mira=-1 if t > c.ini(5) + .8 else 0); k = sale(t - c.ini(5), .9); g = sale(t - b, .4) if t > b else 0; s = retrato(CAM, E.q5(c.boca(5, t)) if t > b else 0, parpadeo(t), 1, "pillo" if t > b else "normal"); w, h = int(120 * (1 + .2 * g)), int(140 * (1 + .14 * g)); s = s.resize((w, h), Image.NEAREST); pega(im, s, -140 + 126 * k - 14 * g, 274 - h + 6); base(im, 270)
        if t > b: dice(im, 6, 26, ["¿SABE USTED", "QUIÉN SOY?"], 52, t=16)
        return im

    def secreto(t):
        b, h = ep(144, "Le dura") - .1, ep(144, "Houston") - .1
        if t < b: im = doble(radio11(t), 380, 24); bustov(im, RAD, 48, t, y=136, gesto="firme"); d = lapiz(im); d.line((172, 272, 146, 236), fill=C["white"], width=17); d.ellipse((130, 218, 152, 240), fill=C["skin"], outline=C["ink"]); base(im, 270); t > ep(144, "jura") and dice(im, 34, 70, ["LO JURO."], 70, t=16); return im
        u = cl((t - b) / max(.1, h - b)); x, y = 322 - 212 * u, 150 - 46 * u + 14 * math.sin(math.pi * u); cx = int(max(60, min(552, 2 * x - 118))); im = doble(E._golfo(), cx, 48); d = lapiz(im); [d.ellipse((a - 2, e - 2, a + 2, e + 2), fill=C["white"]) for a, e in ((2 * (322 - 212 * k / 24) - cx, 2 * (150 - 46 * k / 24 + 14 * math.sin(math.pi * k / 24)) - 48) for k in range(25))]; X, Y = 2 * x - cx, 2 * y - 48; E.mira_(im, G_(barco(200), .5), X, Y - 12)
        if t > h: k = t - h; d = lapiz(im); [d.ellipse((X - r, Y - 30 - r * .6, X + r, Y - 30 + r * .6), outline=C["red"], width=3) for r in ((k * 80 + 34 * j) % 110 + 6 for j in range(3))]; dice(im, 20, 216, ["¡LLEVO", "A PONZI!"], 100, abajo=False, t=16)
        return im

    nolav = c.rec(7, E.s_nola, X0, 60)

    def nola(t):
        b = ep(145, "El barco") - .1
        if t > b: return nolav(t)
        im = doble(_nola(), 90, 96); u = cl((t - c.ini(7)) / 1.1); fig(im, figura(CAM, "pie", 0), -4); fig(im, figura("sheriff11", "senala" if u >= 1 else "anda", int(t * 8), True), 230 - 120 * u); u >= 1 and dice(im, 40, 74, ["¿PONZI?"], 96, t=16); return im

    def traduce(t):
        b = ep(146, "Ni hecho") - .1
        if t < b:
            im = rayosv(t, "gold", "tan"); bustov(im, PZ, 48, t, y=10, gesto="pillo", ojos=True if t > c.ini(8) + 1 else None); d = lapiz(im); d.rectangle((0, 144, VW, 150), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 150, VW, VH), fill=C["slate"], outline=C["ink"]); [colav(im, t + k, 196 - 14 * k, 6, 40, k * 3, 252 + 40 * k) for k in range(1)]; r = random.Random(4)
            for k in range(14): u = ((t - c.ini(8)) * .9 + k / 14) % 1; x = r.randrange(6, 190); pega(im, gira(billete(), 200 * u + 40 * k), x + (96 - x) * u, 186 - 80 * u) if t > c.ini(8) + .1 else None
            return im
        im = encuadra(popa11(2), X0, 30); bustov(im, "anfitrion", 48, t, c.boca(8, t), y=146, gesto="pillo", guino=t > c.fin(8) - .3); base(im, 276); return im

    def expulsado(t):
        b = ep(147, "«Fui") - .1; im = doble(muelle11(t, "dia", 140, 58), 240, 40)
        if t < b: u = t - c.ini(9); im = doble(muelle11(t, "dia", 140, 58), 240, 96); fig(im, figura("ponziv", "anda", int(t * 5)), 30 + 30 * u); fig(im, maletin(), 92 + 30 * u, 284, 1); fig(im, figura("poli11", "pie", 0), -40); rotulo_(im, "1934", t, c.ini(9) + .1, 34, tam=32); return im
        bustov(im, "ponziv", 48, t, c.boca(9, t), y=140, gesto="pillo"); base(im, 272, "slate", "coal", "grey"); return im

    def problemas(t): im = marv(t, "noche", 200); pega(im, barco(210), 4 + 16 * (t - c.ini(10)), 178 + 3 * math.sin(t * 2)); return im

    c.monta([(0, 0, gancho, 312), (1, 0, presenta, 316), (2, 0, camarero, 314), (3, 0, salvado, 314), (4, 0, nosoporta, 320), (5, 0, quien, 312), (6, 0, secreto, 316), (7, 0, nola, 320), (8, 0, traduce, 318), (9, 0, expulsado, 316), (10, 0, problemas, 316), (11, 0, lambda t: final_(c, 11, t), 312)])
    return c, S, "marinera"


# ============ 3. LOS RÁPIDOS ============
def rapidos_():
    c = Corto(M, ["Fueron los más rápidos. Sacaron su dinero de un timo, a tiempo. Y el Supremo les obligó a devolverlo.", "Boston, 1920. Ponzi promete un cincuenta por ciento, y medio Boston le lleva sus ahorros. Hasta que un periódico cuenta que está arruinado. Y todos corren a sacarlos.", 129, (132, None, "Benjamin"), 133, 134, 135, 136, 137, "Por qué su negocio estaba hundido desde el primer día, está en el vídeo completo."], {0: .35, 1: .25, 8: .55})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c); MEC, HOR = "meca11", "horan"; TRES = ((HOR, -30, 118), (BEN, 126, 118), (MEC, 48, 134))

    def corren(im, t, t0, n=6, v=230, papel=None, y=284):
        for k in range(n):
            x = (VW + 20 + k * 74 - v * (t - t0)) % (n * 74) - 110; fig(im, vec(k, "anda", int(t * 11) + k, True), x, y - int(4 * abs(math.sin(t * 11 + k)))); papel and pega(im, papel, x + 6, y - 96)
        return im

    def trio(im, t, gesto): [bustov(im, w, x, t + .7 * k, y=y, gesto=gesto) for k, (w, x, y) in enumerate(TRES)]; return im

    def gancho(t):
        a, b, e = q(0, "Sacaron") - .1, q(0, "Y el Supremo") - .1, q(0, "devolverlo") - .15
        if t < a: im = callev(300 - int(60 * t)).copy(); return corren(im, t, -.9, papel=amplia(billete(), 2))
        if t < b: im = trio(rayosv(t, "gold", "orange"), t, "pillo"); base(im, 270); [pega(im, gira(amplia(fajo(3), 2), 6 * math.sin(t * 6 + k)), 6 + 68 * k, 224 - int(6 * abs(math.sin(t * 6 + k)))) for k in range(3)]; rotulo_(im, "A TIEMPO", t, q(0, "a tiempo") - .1, 46, tam=24); return im
        im = judicatura(supremov().copy(), t, "firme"); estradov(im); ang = -50 * (1 - cl((t - e) / .12)); pega(im, maza(ang), 128, 196); t > e and (saltav(im, placa("DEVOLVER", "white", "red", t=24), t, e, 108, 62)); return tiembla(im, t, e + .1, 3)
    [son(.02 + k * .13, "paso", .8) for k in range(11)]; son(q(0, "Sacaron"), "moneda", 1.0); son(q(0, "a tiempo"), "brillo", .8); son(q(0, "Y el Supremo"), "telon", .9); son(q(0, "devolverlo") - .03, "maza", 1.5)

    m1, h1, r1 = q(1, "y medio") - .1, q(1, "Hasta que") - .1, q(1, "Y todos") - .1; [son(m1 + .1 + k * .15, "papel", .5) for k in range(11)]; son(h1 + .1, "zas", .9); son(q(1, "está arruinado"), "sello", 1.2); [son(r1 + k * .13, "paso", .8) for k in range(12)]

    @lru_cache(None)
    def portadav():
        s = post11((("INSOLVENTE", 16, "wine"), ("SIN REMEDIO", 16, "ink")), 206, 176, foto8(PZ, 60, 70), "2 DE AGOSTO"); return s

    def tras(t):
        if t < m1: return None
        if t < h1: im = callev(300).copy(); colav(im, t, 178, 7, 38, 0, papel=amplia(billete(), 2)); return im
        if t < r1:
            im = rayosv(t, "red", "wine"); u = cl((t - h1) / .6); s = portadav(); s = s if u >= 1 else gira(G_(s, max(.1, u)), 720 * (1 - u)); E.mira_(im, s, 108, 150); t > q(1, "está arruinado") - .1 and saltav(im, gira(placa("ARRUINADO", "white", "red", t=16), 6), t, q(1, "está arruinado") - .1, 108, 250); return im
        im = callev(300 - int(50 * (t - r1))).copy(); corren(im, t, r1 - .9, papel=pagarito()); return im
    presenta = presenta_(c, 1, son, tras)

    def centavos(t):
        b = ep(129, "treinta y siete") - .1; im = rayosv(t, "slate", "ink"); s = dolar11(3); w = s.width; u = cl((t - c.ini(2) - .8) / max(.1, b - c.ini(2) - .8)); quedan = 10 - int(6.3 * u + .001) if t < b else 4; x0 = 9
        for k in range(10):
            p = s.crop((k * w // 10, 0, (k + 1) * w // 10, s.height)); x = x0 + k * w // 10
            if k < quedan and not (k == 3 and t > b): pega(im, p, x, 84)
            elif k == 3: pega(im, p.crop((0, 0, p.width * 7 // 10, p.height)), x, 84)
            else: tk = c.ini(2) + .8 + (10 - k) / 6.3 * (b - c.ini(2) - .8); v = max(0, t - tk); v < 1.4 and pega(im, gira(p, 120 * v), x + 20 * v, 84 + 260 * v * v)
        if t > b: saltav(im, placa("37 CTS", "ink", "gold", t=24), t, b, 130, 230); rotulo_(im, "DE CADA DÓLAR", t, b + .4, 260, "cream", dy=60, x=130)
        return im

    def corrieron(t):
        b = ep(132, "¿Los que") - .1
        if t < b: return corren(callev(300 - int(60 * (t - c.ini(3)))).copy(), t, c.ini(3) - .9, papel=amplia(billete(), 2))
        im = trio(rayosv(t, "green", "pine"), t, "pillo"); base(im, 270); [pega(im, gira(amplia(fajo(3), 2), 6 * math.sin(t * 6 + k)), 6 + 68 * k, 224 - int(6 * abs(math.sin(t * 6 + k)))) for k in range(3)]; g = ep(132, "y se llevaron") - .1; rotulo_(im, "¡COBRADO!", t, g, 46, tam=16); return im

    def cochev(t, gesto="pillo", frota=True):
        im = callev(420).copy(); bustov(im, MEC, 48, t, y=92, gesto=gesto); s = G_(studebaker(), 1.25); pega(im, s, 3, 288 - s.height); u = 14 * math.sin(t * 7); d = lapiz(im)
        if frota: d.ellipse((92 + u, 212, 118 + u, 230), fill=C["white"], outline=C["ink"]); [destello(im, 40 + 64 * k, 214 + 14 * (k % 2), t + k * .35) for k in range(3)]
        return im

    def mecanico(t): im = cochev(t); g = ep(133, "mil dólares") - .1; t > g and saltav(im, placa("1.000 $", "ink", "gold", t=24), t, g, 108, 46); return im

    def supremo(t):
        a, b, e = ep(134, "Llegaron") - .1, ep(134, "Y en 1924") - .1, ep(134, "perdieron") - .1
        if t < a: im = cochev(t, "susto", False); k = sale(t - c.ini(5), .3); pega(im, gira(amplia(E._sobre_sup(), 1), 6), 50, 20 - 120 * (1 - k)); return im
        im = judicatura(supremov().copy(), t, "firme" if t > e else "normal"); estradov(im); t > b and t < e and rotulo_(im, "1924", t, b, 40, tam=32)
        if t > e: ang = -50 * (1 - cl((t - e) / .12)); pega(im, maza(ang), 128, 196); saltav(im, placa("PERDIERON", "white", "red", t=16), t, e, 108, 60)
        return im

    def devolver(t):
        b, e = ep(135, "Era el de otro") - .1, ep(135, "Así que") - .1; im = rayosv(t, "wine", "ink"); bustov(im, MEC, 106, t, y=140, gesto="pillo" if t < e else "pena", mira=-1 if t > b else 0); t > b and bustov(im, "vecm1", -12, t, y=140, gesto="pena" if t < e else "normal", mira=1); base(im, 270)
        pega(im, placa("EL RÁPIDO", "ink", "cream"), 130, 250); t > b and pega(im, placa("LLEGÓ TARDE", "ink", "cream"), 6, 250)
        if t < b: pega(im, gira(dolar11(1), 6 * math.sin(t * 4)), 132, 84); g = ep(135, "no era") - .1; t > g and rotulo_(im, "NO ERA SUYO", t, g, 34, "red", "white", tam=16); return im
        u = ((t - b) / 1.4) % 1; u = u if t < e else 1 - u; pega(im, dolar11(1), 12 + 126 * u, 100 - 40 * math.sin(math.pi * u)); flecha(im, *((40, 44, 176, 44) if t < e else (176, 44, 40, 44)), "gold", 6); return im

    def alacola(t):
        im = callev(300).copy(); b = c.ini(7) + .7; colav(im, t, 60, 4, 38, 2, izq=False); u = sale(t - c.ini(7) - .1, .6); fig(im, figura(MEC, "pie" if u > .95 else "anda", int(t * 9), True), 106 + 160 * (1 - u)); t > b and (rotulo_(im, "EL ÚLTIMO", t, b, 60, tam=16, x=126), flecha(im, 158, 90, 158, 128, "gold", 6)); return im

    def listos(t):
        b = ep(137, "Y también") - .1; im = trio(rayosv(t, *(("gold", "orange") if t < b else ("slate", "coal"))), t, "pillo" if t < b else "pena"); base(im, 270)
        if t < b: rotulo_(im, "MÁS LISTOS", t, c.ini(8), 26, "cream", tam=16); rotulo_(im, "QUE PONZI", t, c.ini(8) + .25, 58, "cream", tam=16)
        else: [pega(im, gira(amplia(fajo(3), 2), 8 * math.sin(t * 5 + k)), 6 + 68 * k, 224 - 300 * cl((t - b - .2 - .15 * k) / .7)) for k in range(3)]; saltav(im, placa("A PAGAR", "white", "red", t=24), t, b, 108, 52)
        return im

    c.monta([(0, 0, gancho, 316), (1, 0, presenta, 316), (2, 0, centavos, 316), (3, 0, corrieron, 316), (4, 0, mecanico, 318), (5, 0, supremo, 318), (6, 0, devolver, 312), (7, 0, alacola, 318), (8, 0, listos, 312), (9, 0, lambda t: final_(c, 9, t), 312)])
    return c, S, "fuga"


CORTOS = dict(cuenta=cuenta_, quien=quien_, rapidos=rapidos_)


if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
