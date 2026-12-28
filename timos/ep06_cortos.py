"""Shorts del episodio 6 (1080x1920): caja, pleito y anonimo.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep06_cortos.py caja --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep06 as E
from vertical import *
from paris import *
import vertical

M = E.M; SINSOMB = E.SINSOMB


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; dy lo baja sin pasarse de ahí."""
    o = "guiño" if guino else parpadeo(t + x * .013) if ojos is None else ojos
    if quien == "anfitrion": sp = busto("anfitrion", boca, o, mira, gesto)
    else: sp = (quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)))(E.q5(boca), o, mira, gesto)
    pega(im, sp.crop((0, 0, sp.width, max(1, int(134 - dy)))), x, y + dy)


def grande(im, y, s, tam=24, col="gold", x=108): texto(im, x, y, s, tam, col, centro=True, sombra="ink")


def centra(im, sp, y, x=108): pega(im, sp, x - sp.width // 2, y)


def escala(sp, z): return sp.resize((int(sp.width * z), int(sp.height * z)), Image.NEAREST)


def rotulo_(im, s, t, t0, y, fondo="gold", col="ink", dx=0, dy=-60, x=108): p = placa(s, col, fondo); entra(im, p, t, t0, x - p.width // 2, y, dx, dy)


def suave(q): q = cl(q); return q * q * (3 - 2 * q)


def tramo(c):
    """Instante del Short en que se dice la palabra w de la frase n del episodio."""
    def f(n, w):
        k = [o[0] if o else -1 for o in c.ORI].index(n); return c.ini(k) + M.cuando(n, w) - c.ORI[k][1]
    return f


def salon_v(t, y=60, x=X0): return encuadra(velas(salon_h().copy(), t), x, y)


def confetiv(im, t, t0, n=70, v=90):
    d = lapiz(im)
    for k in range(n):
        q = t - t0 - (k % 9) * .06; x = (k * 61) % VW + 8 * math.sin(t * 3 + k); y = -10 - (k * 37) % 160 + v * q * (1 + (k % 5) * .15)
        if 0 < q and y < 266: w = 1 + abs(3 * math.sin(t * 6 + k)); d.rectangle((x, y, x + w, y + 3), fill=C[("red", "gold", "mint", "sky", "blush")[k % 5]])


@lru_cache(None)
def alcoba_v():
    """Pared y suelo de la alcoba, sin la cama."""
    im = Image.new("RGBA", (VW, VH), C["pine"]); d = lapiz(im); [d.point((x + (y // 12 % 2) * 6, y), fill=C["green"]) for y in range(6, 230, 12) for x in range(4, VW, 12)]; d.rectangle((0, 206, VW, VH), fill=C["choco"]); d.rectangle((0, 203, VW, 208), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 214, x + 40, 262), outline=C["ink"]) for x in range(4, VW, 48)]
    d.polygon([(0, 0), (34, 0), (20, 96), (30, 202), (0, 202)], fill=C["red"], outline=C["ink"]); [d.line((x, 0, x * .7, 200), fill=C["wine"], width=2) for x in (10, 22)]; return im


def partido(im, t, lado, y0=150):
    """Pantalla partida: Humbert arriba, Crawford abajo. lado: 0, 1 o 2 (los dos)."""
    d = lapiz(im); d.rectangle((0, 0, VW, y0), fill=C["navy"]); d.rectangle((0, y0, VW, VH), fill=C["wine"]); [d.line((x, 0, x, y0), fill=C["blue"]) for x in range(8, VW, 16)]; [d.line((x, y0, x, VH), fill=C["mag"]) for x in range(8, VW, 16)]; return im


def frederics(t, lado, u=9, g="firme", y0=150, bocas=(None, None)):
    """Frédéric contra Frédéric; lado dice quién está sentado (2: los dos)."""
    im = partido(Image.new("RGBA", (VW, VH)), t, lado, y0)
    for k, q in enumerate(("frederic", "fredericb")):
        if lado in (k, 2): s = capa(120, 128); dy = 60 * (1 - sale(u, .2)) if lado < 2 else 0; bustov(s, q, 0, t, y=0, gesto=g, dy=dy, mira=0); pega(im, s.crop((0, 0, 120, 124)), 22, (y0 - 124, y0 + 24)[k])
    d = lapiz(im); d.rectangle((0, y0 - 3, VW, y0 + 3), fill=C["gold"], outline=C["ink"]); d.rectangle((0, y0 + 146, VW, VH), fill=C["choco"], outline=C["ink"]); d.line((0, y0 + 147, VW, y0 + 147), fill=C["tan"], width=2)
    pega(im, placa("HUMBERT", "white", "blue"), 6, 8); pega(im, placa("CRAWFORD", "white", "mag"), 6, y0 + 10); return im


# ============ 1. LA CAJA ============
def caja():
    c = Corto(M, ["Esta señora pidió millones prestados durante veinte años. Su garantía era una caja fuerte que nadie podía abrir.", "Se llamaba Thérèse Humbert, y decía que había heredado cien millones de francos. Pero dos sobrinos del muerto también los querían.", 20, 21, 22, (23, None, "Era la nuera"), 62, 63, 64, "En 1902, un juez mandó abrirla.", 88, 89, "Los sobrinos no existían. La herencia, tampoco. El caso entero está en el vídeo completo."], {0: .3, 1: .25, 4: .3, 5: .3, 8: .4, 9: .3, 11: .4})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b, e = q(0, "veinte") - .1, q(0, "Su garantía") - .1, q(0, "nadie") - .1
        if t < b: im = salon_v(t); vuelan(im, franco(), t, .1, (-30, 60), (250, 90), 12, .28, 30, 1.2, 90); bustov(im, teresa, 48, t, y=134, gesto="pillo", guino=t > b - .5); base(im, 268); (grande(im, 22, "20 AÑOS", 32), grande(im, 60, "PIDIENDO", 16, "white")) if t > a else None; return im
        im = rayosv(t, "wine", "choco"); centra(im, escala(gran_caja(0, 0, t > e), 1.25), 60 - 260 * (1 - rebote(t - b, .45)), 132); (grande(im, 22, "NO SE ABRE", 16, "white")) if t > e else None; return tiembla(im, t, e + .05, 4)
    son(.05, "moneda"); [son(.15 + k * .28, "papel", .6) for k in range(9)]; son(q(0, "veinte"), "zas", .8); son(q(0, "Su garantía"), "golpe", 1.4); son(q(0, "nadie"), "cerrojo", 1.3)

    def herencia(t):
        b, e = q(1, "y decía") - .1, q(1, "Pero dos") - .1
        if t < b: im = salon_v(t); bustov(im, teresa, 48, t, y=134, gesto="pillo"); base(im, 268); rotulo_(im, "THÉRÈSE HUMBERT", t, c.ini(1) + .3, 90); return im
        if t < e: u = t - b; im = rayosv(t, "gold", "orange"); N = int(30 * cl(u / 2.2)); [pega(im, franco(4), 22 + (j % 6) * 28 + (j // 6) * 3, 250 - (j // 6) * 18) for j in range(N)]; centra(im, marco(CRA(0)(0, parpadeo(t), 0, "firme").crop((10, 0, 110, 96)), 106, 100, "pine"), 60 - 200 * (1 - rebote(u, .4))); E.rotulin(im, 108, 14, 190, "HERENCIA EN FRANCOS", E.miles(1e8 * cl((t - q(1, "cien") + .1) / 1.1)), "gold", 16) if t > q(1, "cien") - .1 else None; return im
        im = rayosv(t, "navy", "ink"); [pega(im, marco(E.sombra6(k, t > e + .9), 94, 100, "slate"), (5, 110)[k], 90 - 230 * (1 - rebote(t - e - k * .15, .4))) for k in range(2)]; grande(im, 34, "¡ES NUESTRO!", 16, "white") if t > e + .9 else None; return im
    son(c.ini(1) + .3, "pop"); son(q(1, "y decía"), "zas", .7); [son(q(1, "y decía") + .3 + k * .17, "moneda", .5) for k in range(12)]; [son(q(1, "Pero dos") + k * .15, "golpe", .8) for k in range(2)]; son(q(1, "Pero dos") + .8, "pop")

    def encasa(t):
        a, b = ep(20, "en una caja") - .1, ep(20, "Con una") - .1; im = alcoba_v().copy(); d = lapiz(im); pega(im, gran_caja(), 88, 84 - 260 * (1 - rebote(t - a, .45))) if t > a else None; pega(im, amplia(teresita("senala" if t > a else "pie"), 2), -14, 122); centra(im, cartela("1 CONDICIÓN"), 92 - 180 * (1 - rebote(t - b, .4)), 150) if t > b else None; return tiembla(im, t, a + .15, 4)
    son(ep(20, "en una caja"), "golpe", 1.4); son(ep(20, "Con una"), "pop", 1.2)

    def centimo(t):
        b = ep(21, "lo perdía") - .1; u = t - c.ini(3); im = rayosv(t, "slate" if t < b else "red", "coal" if t < b else "wine"); base(im, 246, "wine", "choco", "gold"); N = 24
        if t < b: [pega(im, franco(4), 22 + (j % 6) * 28 + (j // 6) * 3, 226 - (j // 6) * 18) for j in range(N)]; pega(im, amplia(gira(palma6(), -90), 1), 88, 40 + 66 * suave(u / max(.4, b - c.ini(3))))
        else: [humo(im, x, 200, t - b, .6) for x in (50, 90, 130, 170)]; cruz(im, 108, 196, 26, 9)
        E.rotulin(im, 108, 14, 206, "HERENCIA", "100 MILLONES" if t < b else "0", "gold" if t < b else "red", 16); return tiembla(im, t, b, 5)

    def prestas(t):
        b = ep(22, "¿Me") - .1; im = alcoba_v().copy(); pega(im, gran_caja(0, 0, True), 76, 20); bustov(im, teresa, 36, t, c.boca(4, t), y=134, gesto="pillo" if t > b else "normal", mira=0); base(im, 268, "choco", "ink", "brown"); dice(im, 12, 96, ["100 MILLONES"], 60) if ep(22, "tengo") - .1 < t < b else None
        if t > b: dice(im, 12, 88, ["¿ME PRESTAS", "ALGO?"], 66); pega(im, amplia(palma6(), 1), 140, 216 + 40 * (1 - sale(t - b, .3)))
        return im

    def leprestan(t): u = t - c.ini(5); im = rayosv(t, "gold", "orange"); k = sale(u, .3); bustov(im, "prestab", -26 - 130 * (1 - k), t, y=132, gesto="pillo", mira=1); bustov(im, "prestac", 122 + 130 * (1 - k), t, y=132, gesto="pillo", mira=-1); base(im); [pega(im, franco(4), 62 + (j % 4) * 24, 250 - (j // 4) * 17 - 40 * (1 - sale(u - j * .06, .12))) for j in range(min(40, int(u / .06)))]; grande(im, 28, "CLARO", 32) if t > ep(23, "Claro") - .1 else None; return im
    [son(c.ini(5) + k * .16, "moneda", .6) for k in range(13)]; son(c.ini(5), "zas", .7)

    def fondo_caja(abre, gira_=0): im = alcoba_v().copy(); pega(im, gran_caja(abre, 0, False, gira_), 30, 18); return im

    def sobre_(t):
        a, b = ep(62, "abría") + .1, ep(62, "y sacaba") - .1; on = t > a; im = fondo_caja(1 if on else 0, int(cl((t - c.ini(6)) / 1.2) * 20)); d = lapiz(im); [d.line((44, 80 + s, 14, 80 + s * 2.6), fill=C["gold"], width=2) for s in (-20, 0, 20)] if on else None; bustov(im, teresa, -14, t, y=140, gesto="pillo", mira=1 if t < b + .4 else 0); bustov(im, "prestab", 110, t, y=140, gesto="susto" if on else "normal", mira=-1); base(im, 274, "choco", "ink", "brown"); centra(im, gira(escala(cartita_(), 1.4), -6), 222 + 90 * (1 - sale(t - b, .35))) if t > b else None; return im

    def cierra(t):
        b = ep(63, "¡cierra") - .1; u = t - c.ini(7); im = fondo_caja(1); x = -150 + 198 * sale(u, .6); bustov(im, HER(0, 0), int(x), t, c.boca(7, t) if t > ep(63, "gritando") else 0, y=140, gesto="susto", ojos=False); base(im, 274, "choco", "ink", "brown"); d = lapiz(im); [d.line((x - 40 - k * 8, 170 + k * 14, x + 10, 170 + k * 14), fill=C["white"], width=2) for k in range(5)] if u < .6 else None
        dice(im, 30, 92, ["¡CIERRA!"], 70) if t > b else None; return tiembla(im, t, b + .05, 5)

    def propio(t):
        a, b = ep(64, "el que pedía") - .1, ep(64, "la cerrara") + .1; im = fondo_caja(0 if t > b else 1); bustov(im, "prestab", 48, t, y=140, gesto="susto" if t < b else "pena", mira=0); base(im, 274, "choco", "ink", "brown"); dice(im, 16, 100, ["¡CIERRE, POR", "FAVOR!"], 74) if t > a else None; return tiembla(im, t, b, 6)

    def orden(t):
        a = q(9, "mandó") - .05; im = encuadra(sala6(), X0, 60); bustov(im, "jf0", 48, t, y=112, gesto="firme"); base(im, 246, "brown", "choco", "tan"); pega(im, amplia(maza(-50 if t < a else 0), 1), 122, 190 if t < a else 214); sella(im, "¡ABRIR!", t, a + .3, 108, 96, "red", 6, 24); entra(im, placa("1902", "ink", "cream", t=16), t, c.ini(9), 14, 24, -120); return tiembla(im, t, a, 4)
    son(q(9, "mandó"), "maza", 1.4); son(q(9, "mandó") + .35, "sello", 1.2)

    def habia(t):
        T = [ep(n, w) - .1 for _, _, n, w in E.COSAS]; k = sum(t > a for a in T) - 1; u = t - T[k] if k >= 0 else 0; e = ep(89, "Cada") - .1; im = rayosv(t, *(("navy", "dusk"), ("wine", "choco"), ("pine", "green"), ("mag", "dusk"), ("brown", "choco"), ("ink", "coal"), ("navy", "dusk"))[k])
        if t > e: [E.en_mesa(im, E.periodico6(s), t, e + j * .09, (4, 86)[j % 2], 2 + j * 38, 0, 240, (-4, 3, 4, -3, -2, 4)[j]) for j, (_, s, *_r) in enumerate(E.COSAS)]; return im
        ab = k >= 0 and u > .1; pega(im, gran_caja(2 if ab else 0), 24 if ab else 47, 24)
        if ab and E.COSAS[k][0]: o = mundo(E.COSAS[k][0]); pega(im, o, 24 + 61 - o.width // 2, 24 + 70 - o.height + (4 if u < .2 else 0)); [destello(im, x, y, t + x) for x, y in ((44, 46), (124, 56))]
        if ab and not E.COSAS[k][0]: telaranas(im, 44, 42, 24)
        E.en_mesa(im, E.periodico6(E.COSAS[k][1]), t, T[k] + .1, 44, 182, 180, 0, 4) if k >= 0 else grande(im, 200, "¿?", 32); return im

    def final(t):
        b, v = q(12, "La herencia") - .1, q(12, "El caso") - .1
        if t < v:
            im = rayosv(t, "navy", "ink")
            if t < b: [(pega(im, marco(E.sombra6(k), 94, 100, "slate"), (5, 110)[k], 90), cruz(im, (58, 162)[k], 142, 26, 9)) for k in range(2)]; grande(im, 40, "NO EXISTÍAN", 16, "white")
            else: E.rotulin(im, 108, 70, 180, "HERENCIA", "0 FRANCOS", "red", 16); centra(im, escala(gran_caja(2), .9), 128, 116)
            return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(12, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    [son(c.ini(12) + .3 + k * .15, "tacha") for k in range(1)]; son(q(12, "La herencia"), "golpe", .9); son(q(12, "El caso"), "zas"); son(q(12, "El caso") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, herencia, 306), (2, 0, encasa, 300), (3, 0, centimo, 300), (4, 0, prestas, 304), (5, 0, leprestan, 300), (6, 0, sobre_, 308), (7, 0, cierra, 308), (8, 0, propio, 308), (9, 0, orden, 300), (10, 0, habia, 306), (12, 0, final, 300)])
    return c, S, "vals"


cartita_ = E.cartita


# ============ 2. EL PLEITO CONTRA SÍ MISMO ============
def pleito():
    c = Corto(M, ["Este hombre se demandó a sí mismo. Y ganó.", "Frédéric Humbert y su mujer vivían de una herencia inventada. Para que nadie pidiera verla, hacía falta un pleito. Contra unos sobrinos.", 31, 32, 33, 35, 36, 37, 52, 53, 54, "En trece años de pleitos, nadie preguntó dónde vivían los sobrinos. El caso entero está en el vídeo completo."], {0: .4, 1: .3, 7: .4, 10: .8})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b = q(0, "a sí mismo") - .1, q(0, "Y ganó") - .1
        if t < b: im = frederics(t, 0 if t < a else 2, t - .0, "firme"); dice(im, 124, 40, ["¡LE", "DEMANDO!"], 6) if t > q(0, "se demandó") - .1 else None; dice(im, 128, 190, ["¿A MÍ?"], 6) if t > a + .25 else None; return im
        im = rayosv(t, "gold", "orange"); bustov(im, "frederic", 48, t, y=134 - 5 * abs(math.sin(t * 7)), gesto="pillo"); base(im, 262); confetiv(im, t, b, 80); sella(im, "¡GANÓ!", t, b, 108, 76, "green", 6, 32); return tiembla(im, t, b + .1, 3)
    son(.05, "zas"); son(q(0, "se demandó"), "pop", 1.2); son(q(0, "a sí mismo"), "zas"); son(q(0, "a sí mismo") + .25, "pop", 1.2); son(q(0, "Y ganó"), "sello", 1.4); son(q(0, "Y ganó") + .1, "viva", .8)

    def hacefalta(t):
        a, b, e = q(1, "Para que") - .1, q(1, "un pleito") - .1, q(1, "Contra") - .1
        if t < a: im = salon_v(t); bustov(im, "frederic", -18, t, y=134, gesto="pillo", mira=1); bustov(im, teresa, 112, t, y=134, gesto="pillo", mira=-1); base(im, 268); rotulo_(im, "FRÉDÉRIC", t, c.ini(1) + .1, 112, x=44, dx=-90, dy=0); rotulo_(im, "THÉRÈSE", t, q(1, "y su mujer") - .1, 104, x=170, dx=90, dy=0); E.rotulin(im, 108, 24, 176, "HERENCIA", "INVENTADA", "red", 16) if t > q(1, "inventada") - .1 else None; return im
        if t < e:
            im = salon_v(t); pega(im, gran_caja(), 47, 76)
            for k, (y, g) in enumerate(((106, 12), (164, -9))):
                u = t - b - k * .25; s = capa(300, 26); d = lapiz(s); d.rectangle((0, 2, 299, 23), fill=C["gold"], outline=C["ink"]); [texto(s, 32 + j * 62, 9, "PLEITO", 8, "ink", None, True) for j in range(5)]; g = gira(s, g); pega(im, g, 108 - g.width // 2 + (1 - 2 * k) * -340 * (1 - sale(u, .3)), y - 26) if u > 0 else None
            dice(im, 30, 26, ["¿LA PUEDO VER?"], 60) if t < b else None; return im
        im = rayosv(t, "navy", "ink"); [pega(im, marco(E.sombra6(k, 1), 94, 100, "slate"), (5, 110)[k] + 2 * math.sin(t * 40), 90 - 230 * (1 - rebote(t - e - k * .15, .4))) for k in range(2)]; return im
    son(c.ini(1) + .1, "pop", .7); son(q(1, "y su mujer"), "pop", .7); son(q(1, "inventada"), "sello"); son(q(1, "Para que"), "zas", .7); [son(q(1, "un pleito") + k * .25, "zas") for k in range(2)]; [son(q(1, "Contra") + k * .15, "golpe", .8) for k in range(2)]

    def noexisten(t):
        b = ep(31, "Pero eso") - .1; u = t - c.ini(2)
        if t < b: im = rayosv(t, "navy", "ink"); [centra(im, E.sombra6(k), 130 + 4 * math.sin(t * 3 + k), (52, 164)[k]) for k in range(2) if u < 1.0 or int(u * 12) % 2]; return im
        u = t - b; im = salon_v(t)
        for k in range(2):
            on = u > .9 + k * .3; x = (-16, 112)[k]; bustov(im, HER(k, 1 if on else 0), x, t, y=134, gesto="pillo" if on else "normal", mira=1 - 2 * k)
            if not on: z = cl((u - .5 - k * .3) / .4); [pega(im, mechon(j < 1), x + (30, 70)[j] + (-60, 60)[j] * (1 - z), 10 + 170 * z) for j in range(2)] if z > 0 else None
        base(im, 268); rotulo_(im, "PATILLAS POSTIZAS", t, b + 1.3, 70); return im
    son(ep(31, "Pero eso") + 1.3, "pop")

    def despacho_v(): return encuadra(desp_proc(), 140, 60)

    def entran(t):
        b = ep(32, "en el despacho") - .1; im = despacho_v()
        if t < b: [bustov(im, HER(k), (-16, 112)[k] - 230 * (1 - sale(t - c.ini(3) - .1 - (1 - k) * .25, .5)), t, y=134, gesto="firme", mira=1) for k in range(2)]; base(im, 268, "choco", "ink", "brown"); return im
        bustov(im, "procurador", 48, t, y=120, gesto="normal"); base(im, 254, "choco", "ink", "brown"); pega(im, expediente(3, 60), 10, 220); pega(im, E.campanilla(), 178, 232); rotulo_(im, "PARMENTIER", t, b + .3, 36); rotulo_(im, "PROCURADOR", t, ep(32, "un procurador") - .1, 58, "cream"); return im
    son(ep(32, "en el despacho"), "zas", .7); son(ep(32, "un procurador"), "pop")

    def disfraz(t):
        b = ep(33, "Eran los hermanos") - .1; im = despacho_v() if t < b else rayosv(t, "red", "wine"); u = t - b
        for k in range(2):
            x = (-16, 112)[k]; bustov(im, HER(k, 1 if t < b else 2 if u < .7 else 0), x, t, y=134, gesto="firme" if t < b else "susto" if u < .7 else "pillo", ojos=False if 0 < u < .7 else None)
            [pega(im, gira(mechon(j < 1), 300 * (u - .7) * (1 - 2 * j)), x + 26 + j * 50 + (2 * j - 1) * 40 * (u - .7), 184 + 200 * (u - .7) ** 2 - 40 * (u - .7)) for j in range(2) if .7 <= u < 1.4]
        base(im, 268, "choco", "ink", "brown"); dice(im, 22, 84, ["SOMOS LOS CRAWFORD"], 60) if c.ini(4) + .4 < t < b else None; rotulo_(im, "HERMANOS DE THÉRÈSE", t, b + .8, 84); return im

    def cartas(t):
        a, b, e = ep(35, "Casi") - .1, ep(35, "Siempre con") - .1, ep(35, "Y se las") - .1
        if t < b:
            im = despacho_v(); k = cl((t - c.ini(5)) / (b - c.ini(5))); bustov(im, "procurador", 48, t, y=130 + 8 * k, gesto="susto"); r = random.Random(7)
            for j in range(int(96 * k)): x, y = r.randint(-20, VW - 30), 264 - (j // 6) * 11; z = cl((k * 96 - j) / 5); pega(im, gira(cartita_(), r.randint(-25, 25)), x, y - 160 * (1 - z))
            base(im, 288, "choco", "ink", "brown"); E.rotulin(im, 108, 24, 140, "CARTAS", E.miles(3990 * cl((t - c.ini(5)) / (b - c.ini(5) - .2))), "gold", 24) if t > a - .4 else None; return im
        if t < e:
            im = mesav().copy()
            for k, (x, y, g) in enumerate(((12, 24, 5), (48, 104, -6), (20, 186, 3))): s = capa(150, 74); d = lapiz(s); d.rectangle((1, 1, 148, 72), fill=C["cream"], outline=C["ink"]); [E.garabato(d, 12, 18 + j * 13, 118) for j in range(4)]; pega(im, gira(s, g), x, y)
            pega(im, amplia(lupa(16), 2), 74 + 40 * math.sin((t - b) * 2.2), 90 + 60 * math.cos((t - b) * 2.6)); return im
        im = salon_v(t); [pega(im, figura(z, "sentado", 0, k == 1), (6, 152)[k], 126) for k, z in enumerate(("romain", "emile"))]; [pega(im, gira(reduce(pluma_(), 22, 31), 8 * math.sin(t * 14 + k)), (36, 142)[k], 150) for k in range(2)]; d = lapiz(im); [(d.rectangle((x, 188, x + 62, 270), fill=C["brown"], outline=C["ink"]), d.line((x, 190, x + 62, 190), fill=C["tan"], width=3)) for x in (-2, 156)]; bustov(im, "frederic", 48, t, y=134, gesto="firme"); base(im, 268); rotulo_(im, "EL MARIDO", t, ep(35, "El marido") - .1, 60) if t > ep(35, "El marido") - .1 else dice(im, 48, 40, ["ESTIMADO", "PROCURADOR:"], 50); return im

    def doble(t):
        T = [ep(36, w) - .1 for w in ("Se demandaba", "se indignaba", "y se contestaba")]; n = sum(t > a for a in T); lado = int((t - c.ini(6)) / .9) % 2 if n == 0 else (n + 1) % 2; u = min([t - a for a in T if t > a] or [(t - c.ini(6)) % .9]); im = frederics(t, lado, u, "firme" if n in (1, 2) else "pillo"); dice(im, (124, 128)[lado], (40, 190)[lado], [("¡LE", "DEMANDO!"), ("¡QUÉ", "FALTA!"), ("¡PRO-", "TESTO!")][n - 1], 6) if n else None; return im

    def ajedrez(t):
        b = ep(37, "siempre") - .1; im = rayosv(t, "pine", "green"); bustov(im, "frederic", -20, t, y=96, gesto="pillo", mira=1); bustov(im, "fredericb", 116, t, y=96, gesto="susto" if t > b else "normal", mira=-1); d = lapiz(im)
        for j in range(4):
            for k in range(8): x0, x1 = [108 + (z - 4) * (18 + j * 2.4) for z in (k, k + 1)]; x2, x3 = [108 + (z - 4) * (18 + (j + 1) * 2.4) for z in (k, k + 1)]; d.polygon([(x0, 206 + j * 17), (x1, 206 + j * 17), (x3, 223 + j * 17), (x2, 223 + j * 17)], fill=C["cream" if (j + k) % 2 else "choco"])
        z = cl((t - b) / .4); [E.pieza6(im, x, y, w, r) for x, y, w, r in ((50, 218, "white", 0), (38, 246, "white", 1), (164, 218, "ink", 0), (180, 252, "ink", 0), (138, 244, "ink", 1) if z < 1 else (138, 500, "ink", 1), (76 + 62 * z, 246 - 40 * math.sin(z * math.pi), "white", 0))]; dice(im, 56, 62, ["¡LO SABÍA!"], 20) if t > b + .5 else None; return tiembla(im, t, b + .4, 3)

    def final(t):
        b, v = q(11, "nadie") - .1, q(11, "El caso") - .1
        if t < v:
            im = encuadra(sala6(), X0, 60); bustov(im, "jf1", 48, t, y=112, gesto="firme" if t < b else "susto", mira=0 if t < b else (1, -1)[int(t * 1.5) % 2]); base(im, 246, "brown", "choco", "tan"); E.rotulin(im, 108, 18, 150, "AÑOS DE PLEITOS", str(int(13 * cl((t - c.ini(11)) / 1.1))), "gold", 24)
            if t > b: d = lapiz(im); y = 120 - (t * 26) % 50; x = 170 + 6 * math.sin(t * 3); d.ellipse((x, y + 10, x + 9, y + 18), fill=C["cream"]); d.line((x + 9, y + 14, x + 9, y - 6), fill=C["cream"], width=2)
            return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(11, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    [son(c.ini(11) + k * .085, "tecla", .7) for k in range(13)]; son(q(11, "nadie") + .1, "pito", .5); son(q(11, "El caso"), "zas"); son(q(11, "El caso") + .3, "brillo")
    mesa = lambda k, fn, x: lambda t: encuadra(fn(c.ep(k, t)), x(c.ep(k, t)), 60, cielo=E.cena(0))
    pan = lambda a, b, n, i, d: (lambda u: a + (b - a) * suave((u - M.ini(n) - i) / d))
    c.monta([(0, 0, gancho, 312), (1, 0, hacefalta, 306), (2, 0, noexisten, 304), (3, 0, entran, 304), (4, 0, disfraz, 304), (5, 0, cartas, 304), (6, 0, doble, 314), (7, 0, ajedrez, 306), (8, 0, mesa(8, E.s_cena, pan(0, 168, 52, .9, 1.0)), 300), (9, 0, mesa(9, E.s_postre, pan(6, 150, 53, 1.7, 1.2)), 300), (10, 0, mesa(10, E.s_departe, pan(168, 0, 54, .5, .7)), 300), (11, 0, final, 300)])
    return c, S, "tango"


# ============ 3. EL ANÓNIMO ============
@lru_cache(None)
def cartel6():
    s = capa(170, 206); d = lapiz(s); d.rectangle((1, 1, 168, 204), fill=C["cream"], outline=C["ink"]); texto(s, 85, 10, "SE BUSCA", 16, "red", None, True); d.rectangle((25, 32, 145, 146), fill=C["sand"], outline=C["ink"]); f = capa(119, 113); f.alpha_composite(teresa(0, False, 0, "firme").crop((0, 0, 119, 113))); pega(s, f, 26, 33); texto(s, 85, 154, "25.000", 24, "ink", None, True); texto(s, 85, 184, "FRANCOS", 8, "ink", None, True); return s


def anonimo():
    c = Corto(M, ["Denunció con un anónimo a la mujer más buscada de Francia. Y luego fue a cobrar la recompensa.", "Thérèse Humbert había estafado millones en París. Y había desaparecido con toda la familia.", 91, (92, "Con nombre", None), 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, "¿Tú habrías ido a cobrar? La historia entera está en el vídeo completo."], {0: .35, 1: .3, 8: .5, 13: .7})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def ventanilla(t, quien, gesto="normal"):
        s = taquilla("EMBAJADA", "slate", "coal", "navy", "blue").copy(); s2 = s.copy(); E.cara(s2, quien, 132, 34, t, None, gesto, -1); s.paste(s2.crop((121, 37, 264, 158)), (121, 37)); mostrador(s, 160); return encuadra(s, 40, 30)

    def gancho(t):
        a, b, e = q(0, "a la mujer") - .1, q(0, "Y luego") - .1, q(0, "la recompensa") - .1
        if t < a: im = mesav().copy(); u = t - .05; centra(im, gira(carta5("A LA EMBAJADA", 184, 104), -4), 96 - 220 * (1 - sale(u, .3))); sella(im, "SIN FIRMA", t, q(0, "un anónimo") - .05, 108, 196, "red", 6, 16); return tiembla(im, t, q(0, "un anónimo"), 4)
        if t < b: im = encuadra(E.muro6(), X0, 60); centra(im, cartel6(), 52 - 260 * (1 - rebote(t - a, .45))); return im
        im = ventanilla(t, "funcionario", "susto" if t > e else "normal"); bustov(im, "cotarelob", -12, t, y=136, gesto="firme" if t < e else "pillo", mira=1); base(im, 270); dice(im, 10, 100, ["VENGO A", "COBRAR"], 36) if t > e - .3 else None; return im
    son(.05, "papel", 1.4); son(q(0, "un anónimo"), "sello", 1.5); son(q(0, "a la mujer"), "golpe", 1.2); son(q(0, "Y luego"), "zas"); son(q(0, "la recompensa") - .2, "pop", 1.2); son(q(0, "la recompensa") + .2, "moneda", 1.2)

    def desaparece(t):
        b = q(1, "Y había") - .1
        if t < b: im = salon_v(t); bustov(im, teresa, 48, t, y=134, gesto="pillo"); base(im, 268); vuelan(im, franco(), t, c.ini(1) + .3, (-30, 90), (108, 60), 9, .2, 30, .6, 90); rotulo_(im, "THÉRÈSE HUMBERT", t, c.ini(1) + .1, 92); return im
        u = t - b; im = salon_v(t); pega(im, gran_caja(2), 30, 64) if u > 0 else None; [pega(im, amplia(figura("gendarme", "anda" if u < 1.2 else "pie", int(t * 8) % 4), 2), -70 + (60 + k * 90) * sale(u - k * .1, 1.1), 126) for k in range(2)]; dice(im, 60, 92, ["¿HOLA?"], 30) if u > 1.0 else None; return im
    son(c.ini(1) + .1, "pop"); [son(c.ini(1) + .4 + k * .2, "papel", .6) for k in range(8)]; [son(q(1, "Y había") + k * .2, "paso", 1.0) for k in range(6)]; son(q(1, "Y había") + 1.0, "pop")

    def buscan(u):
        P = [(M.cuando(91, w) - d, x) for w, d, x in (("Bélgica", .35, 62), ("Grecia", .45, 168), ("Portugal", .45, 14), ("Y estaban", .3, 60))]; x = 30
        for a, b in P: x += (b - x) * suave((u - a) / .4)
        return x

    def vecinos(t):
        a = ep(92, "y muy") - .1; u = t - c.ini(3); im = encuadra(ferraz(t), 158, 60); s = "viva" if t > a and int(t * 3) % 2 else "pie"; pega(im, figura("frederic", s, 0, True), 88, 172); pega(im, teresita("senala" if t > a and int(t * 3) % 2 == 0 else "pie", 0, True), 128, 172); k = cl(u / 1.4); pega(im, damita("vecina", "anda" if k < 1 else "pie", int(t * 8) % 4), -40 + 66 * k, 172); rotulo_(im, "«SEÑORES DE LO QUE SEA»", t, c.ini(3), 34, "cream"); dice(im, 86, 140, ["¡BUENOS DÍAS!"], 30) if t > a else None; return im

    def llega(t): u = t - c.ini(4); im = mesav().copy(); centra(im, calendario("DICIEMBRE", "1902", 100), 22 - 120 * (1 - rebote(u, .4))); centra(im, gira(carta5("EMBAJADA DE FRANCIA", 190, 104), -5), 104 + 260 * (1 - sale(u - .3, .4))); sella(im, "SIN FIRMA", t, ep(93, "anónimo") - .05, 108, 216, "red", 6, 16); return im

    def nota(t):
        L = (("LA", "La"), ("ESTAFADORA", "estafadora"), ("MADAMA", "madama"), ("HUMBERT", "Humbert"), ("HABITA EN LA", "habita"), ("CALLE FERRAZ", "calle"), ("N.º 33", "número")); im = mesav().copy(); s = capa(210, 206); d = lapiz(s); d.rectangle((1, 1, 208, 204), fill=C["cream"], outline=C["ink"]); [d.line((8, 32 + j * 27, 200, 32 + j * 27), fill=C["sand"]) for j in range(7)]; T = [ep(94, w) - .1 for _, w in L]; [texto(s, 10, 14 + j * 27, w, 16, "red" if j == 6 else "navy", None) for j, (w, _) in enumerate(L) if t > T[j]]; pega(im, s, 3, 34); n = max(0, sum(t > a for a in T) - 1); pega(im, pluma_(), 160 + 4 * math.sin(t * 16), 34 + n * 27 - 8); return im

    def madru(u): return 98 if u < M.cuando(95, "de madrugada") + .3 else 84

    def puertav(t, k):
        im = encuadra(E.puerta_cerca(), X0, 60); x = 48 if k == 7 else 48 - 62 * sale(t - c.ini(8), .4); bustov(im, "frederic", int(x), t, c.boca(k, t), y=134, gesto="pena" if k == 7 else "firme")
        if k == 8: bustov(im, SINSOMB, int(112 + 120 * (1 - sale(t - c.ini(8), .4))), t, y=138, gesto="pena", mira=-1)
        return base(im, 270, "navy", "ink", "tan")

    def recompensa(t):
        b, e = ep(98, "Y el anónimo") - .1, ep(98, "Fue a") - .1
        if t < b: im = encuadra(E.muro6(), X0, 60); centra(im, cartel6(), 52 - 260 * (1 - rebote(t - c.ini(9), .45))); return im
        im = ventanilla(t, "funcionario", "normal" if t < e + .4 else "susto"); x = -130 + 118 * sale(t - b - .1, .6); bustov(im, "cotarelob", int(x), t, y=136, gesto="firme" if t < e else "pena"); base(im, 270); z = t - e - .1; k = max(0, z); g = placa("ANÓNIMO", "white", "red"); pega(im, gira(g, 200 * k), int(x) + 24, 116 + 220 * k * k) if t > b + .6 and k < 1 else None; dice(im, 6, 88, ["VENGO", "POR LO DEL", "CARTEL"], 36) if t > e + .8 else None; return im

    def cotarelo(t):
        b, e = ep(99, "de la Real") - .1, ep(99, "Dijo") - .1; im = encuadra(estantes(), 120, 50); bustov(im, "cotarelo", 48, t, y=134, gesto="firme" if t < e else "normal"); base(im, 268, "choco", "ink", "brown"); rotulo_(im, "EMILIO COTARELO", t, c.ini(10) + .1, 40); rotulo_(im, "REAL ACADEMIA ESPAÑOLA", t, b, 62, "cream") if t < e else None; dice(im, 40, 78, ["ES PARA LOS", "POBRES"], 56) if t > e + .3 else None; return im

    def periodicos(t): b = ep(100, "Y un periódico") - .1; im = rayosv(t, "slate", "coal"); E.en_mesa(im, E.capa_per(("¡%&#@!",), "MADRID"), t, c.ini(11), 20, 8, -220, 0, -4); E.en_mesa(im, E.capa_per(("«NO FUE", "POR EL", "DINERO»"), "PARÍS"), t, b, 26, 142, 220, 0, 3); return im

    def boda(t):
        r = c.ini(13) - .05; im = encuadra(escalera6(), 90, 60); k = 0 if t < r else sale(t - r, 1.2); g = silueta(figura("novio"), "ink", "grey"); m = silueta(damita("marie", "pie", 0, True), "ink", "grey"); pega(im, g, 82 - 50 * k, 164 + 14 * k); pega(im, m, 142 + 40 * k, 126 - 24 * k); rotulo_(im, "SEGÚN UN PERIÓDICO", t, c.ini(12) + .2, 26, "cream") if t < r else None
        if t < r: [pega(im, amplia(E.corazon6(), 2), 112 + 6 * math.sin(t * 2 + j * 2), 126 - (t * 20 + j * 34) % 68) for j in range(2)]
        else: u = t - r; h = amplia(E.corazon6(), 3); w = h.width // 2; y = 80 + 140 * max(0, u - .5) ** 2; s = 10 * cl(u / .4); pega(im, gira(h.crop((0, 0, w, h.height)), 14 * cl(u / .4)), 108 - w - s, y); pega(im, gira(h.crop((w, 0, h.width, h.height)), -14 * cl(u / .4)), 108 + s, y)
        return im

    def final(t):
        v = q(14, "La historia") - .1; im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(14, t), gesto="pillo"); base(im)
        if t > v: completo(im, t, 22, 252); return im
        [pega(im, gira(contorno(s), (5, -5)[k] * math.sin(t * 4)), (30, 130)[k], 50 - 130 * (1 - rebote(t - c.ini(14) - .1 - k * .2, .35))) for k, s in enumerate((placa("SÍ", "white", "green", t=24), placa("NO", "white", "red", t=24)))]; return im
    son(c.ini(14), "zas"); [son(c.ini(14) + .2 + k * .2, "pop") for k in range(2)]; son(q(14, "La historia"), "zas"); son(q(14, "La historia") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, desaparece, 304), (2, 0, c.rec(2, E.s_buscan, buscan, 60), 300), (3, 0, vecinos, 300), (4, 0, llega, 300), (5, 0, nota, 306), (6, 0, c.rec(6, E.s_madrugada, madru, 60), 300), (7, 0, lambda t: puertav(t, 7), 304), (8, 0, lambda t: puertav(t, 8), 304), (9, 0, recompensa, 304), (10, 0, cotarelo, 304), (11, 0, periodicos, 310), (12, 0, boda, 304), (14, 0, final, 300)])
    return c, S, "sigilo"


CORTOS = dict(caja=caja, pleito=pleito, anonimo=anonimo)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
