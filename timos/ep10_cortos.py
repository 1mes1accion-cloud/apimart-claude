"""Shorts del episodio 10 (1080x1920): nemo, sobrina y filtro.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep10_cortos.py nemo --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep10 as E
from vertical import *
from colorado import *
from valencia import *
from valencia import _soportales
from lisboa import _taller, prensa, maquina_escribir, carta5, reduce
from holanda import mapa_europa
from cleveland import hoja8
from epoca import ruta
from paris import vuelan
from berlin import etiqueta
import vertical

M = E.M; TEN, CAP, COM, ANI, FON, NEM = E.TEN, E.CAP, E.COM, E.ANI, E.FON, E.NEM; BLA = E.BLA


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; los sombreros asoman por arriba y por los lados."""
    o = "guiño" if guino else parpadeo(t + x * .013) if ojos is None else ojos
    if quien == "anfitrion": sp = busto("anfitrion", boca, o, mira, gesto)
    else: sp = (quien if callable(quien) else E.RET(quien))(E.q5(boca), o, mira, gesto)
    e = max(0, sp.height - 140); pega(im, sp.crop((0, 0, sp.width, max(1, int(134 + e - dy)))), x - (sp.width - 120) // 2, y - e + dy)


def final_(c, k, t):
    im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(k, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im


# ============ DECORADOS ============
def doble(im, x, y=0):
    """Ventana vertical de una escena apaisada ampliada al doble; si falta suelo por abajo, lo repite en espejo."""
    a = np.array(amplia(im, 2))[y:y + VH, x:x + VW]; n = VH - len(a); return Image.fromarray(np.concatenate([a, a[-n:][::-1]]) if n else a)


def tiendav(t, x=60, campana=0.0): return doble(tiendita(t, campana), x)


def cocinav(t, x=80): return doble(cocina10(t), x)


@lru_cache(None)
def soportalv(x=90, y=62): return doble(_soportales(), x, y)


def tabla(im, y=266, ajos=0):
    """Mesa de cocina, con una hilera de ajos encima."""
    base(im, y, "tan", "sand", "sand"); d = lapiz(im); [d.ellipse((6 + k * 21, y - 9 - k % 2 * 3, 24 + k * 21, y + 6 - k % 2 * 3), fill=C["white"], outline=C["mag"]) for k in range(ajos)]; return im


@lru_cache(None)
def telones(k=0.0):
    """Marco del teatrillo; k 0 abierto, 1 cerrado."""
    c = capa(VW, VH); d = lapiz(c); w = 16 + 94 * k
    for x0, s in ((0, 1), (VW - 1, -1)): d.polygon([(x0, 10), (x0 + s * (w + 10), 10), (x0 + s * w, 90), (x0 + s * max(8, w - 10 + 10 * k), 180), (x0 + s * w, 276), (x0, 276)], fill=C["red"], outline=C["ink"]); [d.line((x0 + s * q, 12, x0 + s * q, 274), fill=C["wine"], width=2) for q in range(5, int(w) - 4, 11)]
    [d.pieslice((x, 6, x + 27, 32), 0, 180, fill=C["red"], outline=C["gold"]) for x in range(0, VW, 27)]; d.rectangle((0, 0, VW, 14), fill=C["gold"], outline=C["ink"]); d.rectangle((0, 276, VW, VH), fill=C["choco"]); d.rectangle((0, 274, VW, 282), fill=C["tan"], outline=C["ink"]); return c


@lru_cache(None)
def _hoja(ls, w, h, n):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["white"]); d.rectangle((1, h - 3, w, h), fill=C["ice"]); y = 16
    for l in ls: texto(c, 12, y, l, 16, "ink", None); y += 24
    d = lapiz(c); y += 4
    for k in range(n):
        if y < h - 10: [d.rectangle((x, y, x + 7, y + 3), fill=C["slate"]) for x in range(12, w - (18 if k % 3 < 2 else 70), 11) if (x * 7 + k * 5) % 13 > 1]; y += 12
    return contorno(c)


def hojav(ls, w=200, h=190, n=8):
    """La última carta, en grande: letra de imprenta y renglones rectos."""
    return _hoja(tuple(ls), w, h, n)


@lru_cache(None)
def cartav():
    """La carta del inglés espantoso, en grande."""
    s = capa(206, 178); d = lapiz(s); d.rectangle((1, 1, 203, 175), fill=C["cream"]); [texto(s, 12, 18 + k * 24, l, 16, "navy", None) for k, l in enumerate(("DEAR SIR", "AND RELATIF,", "I NOT KNOWN", "YU. I DIE."))]; d = lapiz(s); [[d.rectangle((x, y, x + 7, y + 2), fill=C["blue"]) for x in range(12, 190 - (y % 5) * 20, 11) if (x * 7 + y) % 13 > 1] for y in range(122, 168, 12)]; return contorno(s)


def tacha_(im, t, t0, y, w=150):
    """Raya roja que tacha el rótulo de arriba."""
    if t > t0: d = lapiz(im); q = cl((t - t0) / .15); d.line((108 - w / 2, y + 2, 108 - w / 2 + w * q, y - 4 * q), fill=C["ink"], width=9); d.line((108 - w / 2, y + 2, 108 - w / 2 + w * q, y - 4 * q), fill=C["red"], width=5)


def quitav(im, k, disfraz, x, t, t0, y=132, mira=0):
    """Cae el disfraz y debajo está el del bigote, con la misma ropa."""
    if t < t0: bustov(im, disfraz, x, t, y=y, mira=mira); return
    bustov(im, NEM(k), x, t, y=y, gesto="pillo", mira=mira); q = t - t0; pega(im, gira(E.careta(disfraz), -140 * q), x + 30 - 60 * q, y + 48 + 40 * q + 420 * q ** 2)


def billetes(im, t, t0, n=7, v=150):
    """Billetes que se van volando hacia arriba."""
    for k in range(n):
        a = t - t0 - k * .16
        if a > 0: pega(im, gira(libra(), 40 * math.sin(a * 5 + k)), 78 + (-1) ** k * (58 + 14 * math.sin(k * 2.1)) + 10 * math.sin(a * 6), 214 - v * a)


def lineas_rojas(im, t, t0, L, paso=.3):
    """Subrayados rojos en zigzag, uno detrás de otro. L: (x, y, ancho)."""
    for k, (x, y, w) in enumerate(L):
        a = t - t0 - k * paso
        if a > 0: d = lapiz(im); q = max(.3, cl(a / .15)); d.line([(x + i, y + (i // 4) % 2 * 2) for i in range(0, int(w * q) + 1, 4)], fill=C["red"], width=3)


# ============ 1. NO HAY NIÑA, NO HAY MALETA ============
def nemo_():
    c = Corto(M, ["Un timador te ha sacado todo el dinero. Y luego te manda una carta, para contártelo.", "Inglaterra, 1913. Un capellán español te confía a la hija de un coronel preso. Y un baúl, lleno de billetes. Tú solo tienes que pagar el colegio.", 34, 35, 38, 39, 41, 42, 43, 44, 45, 49, (50, "Lo peor es que", None), 51, "Quién escribía estas cartas, y cómo llegaron a mandar más de cincuenta mil en un año, está en el vídeo completo."], {0: .35, 1: .2, 13: .5})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b = q(0, "Y luego") - .1, q(0, "para contártelo") - .1
        if t < a: im = tiendav(t); bustov(im, TEN, 48, t, y=140, gesto="pena" if t > .9 else "normal"); base(im, 270); billetes(im, t, .1); marcador(im, 149, t, .3, 108, 26); return im
        im = rayosv(t, "wine", "dusk"); k = sale(t - a, .35); pega(im, hojav(("NO HAY", "NIÑA.", "NO HAY", "MALETA."), 196, 178, 4), 9, 22 - 210 * (1 - k)); bustov(im, NEM(3), 48, t, y=146 if t > b else 146 + 140 * (1 - sale(t - a - .3, .4)), gesto="pillo", guino=t > b + .5); base(im, 274); return im
    [son(.12 + k * .16, "papel", .7) for k in range(6)]; son(.3, "sello", .8); son(q(0, "Y luego"), "golpe", 1.1); son(q(0, "Y luego") + .35, "pop", .7); son(q(0, "para contártelo") + .4, "brillo", .7)

    def presenta(t):
        a, b, b2, e, f = q(1, "Un capellán") - .1, q(1, "a la hija") - .1, q(1, "de un coronel") - .1, q(1, "Y un baúl") - .1, q(1, "Tú solo") - .1
        if t < a: im = tiendav(t, 20 + int(8 * t)); bustov(im, TEN, 48, t, y=140); base(im, 270); rotulo_(im, "INGLATERRA", t, c.ini(1), 24, tam=16); rotulo_(im, "1913", t, q(1, "1913") - .1, 58, "cream", tam=24); return im
        if t < b: im = rayosv(t, "navy", "blue"); bustov(im, CAP, 48, t, y=142, gesto="pena", mira=0); base(im, 274); rotulo_(im, "EL CAPELLÁN", t, a + .05, 26, tam=16); return im
        if t < e:
            im = rayosv(t, "wine", "dusk"); s = carton(ANI if t < b2 else "blanco"); t0 = b if t < b2 else b2; k = rebote(t - t0, .4); s = s.resize((int(s.width * 1.35), int(s.height * 1.35)), Image.NEAREST); pega(im, s, 108 - s.width // 2, 276 - int(s.height * k))
            if t > b2 + .35: k = min(1, rebote(t - b2 - .35, .35)); r = capa(VW, 240); d = lapiz(r); [d.rectangle((x, 0, x + 7, 239), fill=C["slate"], outline=C["ink"]) for x in range(20, VW, 34)]; [d.rectangle((0, y, VW, y + 8), fill=C["slate"], outline=C["ink"]) for y in (18, 214)]; pega(im, r, 0, 36 - 280 * (1 - k))
            pega(im, telones(), 0, 0); rotulo_(im, "LA HIJA" if t < b2 else "EL CORONEL", t, t0 + .05, 40, tam=16); return im
        if t < f:
            im = rayosv(t, "gold", "orange"); s = amplia(baul10(1, True), 2) if baul10(1, True).width < 104 else baul10(1, True); centra(im, s, 268 - s.height + 4 * math.sin(t * 9)); base(im, 266)
            for k in range(7): a_ = (t * .9 + k / 7) % 1; pega(im, gira(libra(), 30 * math.sin(t * 3 + k)), 79 + 70 * math.sin(k * 2.4) * a_, 150 - 150 * a_ + 40 * a_ * a_)
            [destello(im, x, y, t * 1.5 + x) for x, y in ((30, 170), (186, 150), (108, 120))]; return im
        im = doble(colegio10(), 172, 20); s = amplia(nina10(True), 3); pega(im, s, 12, 288 - s.height); m = maleta(); m = m.resize((m.width * 3, m.height * 3), Image.NEAREST); pega(im, m, 118, 288 - m.height); g = q(1, "pagar") - .1; t > g and salta_(im, amplia(etiqueta("35 LIBRAS", "red"), 2), t, g, 124, 176); return im

    def salta_(im, s, t, t0, x, y): E.salta(im, s, t, t0, min(x, VW - s.width // 2 - 2), y)
    son(q(1, "Inglaterra"), "campana", .7); son(q(1, "1913"), "golpe", .6); son(q(1, "Un capellán"), "brillo", .7); son(q(1, "a la hija"), "pop", .9); son(q(1, "de un coronel"), "pop", .9); son(q(1, "de un coronel") + .4, "cerrojo", 1.0); son(q(1, "Y un baúl"), "cajon", 1.0); son(q(1, "lleno"), "moneda", .9); son(q(1, "Tú solo"), "zas", .5); son(q(1, "pagar"), "golpe", .8)

    def factura(t):
        a, b, e = ep(34, "Música") - .1, ep(34, "e inglés") - .05, ep(34, "aparte") - .1; im = mesav().copy(); s = factura10(4, 200, 186); y0 = 58; pega(im, s, 7, y0 + 200 * (1 - sale(t - c.ini(2) + .15, .35))); d = lapiz(im)
        if t < a: t > c.ini(2) + .3 and d.rectangle((14, y0 + 127, 202, y0 + 148), outline=C["red"], width=3); return im
        d.rectangle((14, y0 + 80, 14 + 188 * cl((t - a) / .3), y0 + 99), outline=C["red"], width=3); t > b and d.rectangle((14, y0 + 98, 14 + 188 * cl((t - b) / .3), y0 + 117), outline=C["red"], width=3); t > e and pega(im, gira(placa("APARTE", "white", "red", t=24), -8), 24, y0 + 28); return im

    def artista(t):
        b, e = ep(35, "Este te") - .1, ep(35, "Ahí hay") - .1
        if t < b: im = rayosv(t, "tan", "brown"); s = amplia(hoja8("CUENTA", (("TOTAL:", "ink"), ("945", "wine")), 92, 78, "slate"), 2); centra(im, gira(s, 4), 74 + 2 * math.sin(t * 3)); pega(im, placa("UN MENTIROSO", "white", "slate", t=16), 8, 36); return im
        if t < e:
            im = rayosv(t, "sky", "blue"); k = min(1, rebote(t - b, .35)); pega(im, factura10(4, 200, 186), 7, 100 + 260 * (1 - k)); s = arpa(3); pega(im, gira(s, 5 * math.sin(t * 8)), 12, 0 - 160 * (1 - k)); [E.nota10(im, 146 + (n * 29) % 58, 104 - ((t - b) * 60 + n * 31) % 104) for n in range(5)]; return im
        im = luz(Image.new("RGBA", (VW, VH), C["wine"]), 108, 180, 90, "ink", 90); bustov(im, NEM(3), 48, t, y=142, gesto="pillo", ojos=True if t > e + .9 else None); r = random.Random(4); u = t - e; d = lapiz(im)
        for k in range(12): x, v = r.randrange(24, 190), r.uniform(90, 170); y = -20 + u * v; x += 6 * math.sin(t * 3 + k); d.line((x + 4, y + 7, x + 4, y + 16), fill=C["green"], width=2); d.ellipse((x, y, x + 8, y + 8), fill=C["red"], outline=C["ink"])
        pega(im, telones(), 0, 0); rotulo_(im, "¡BRAVO!", t, e + .15, 50, tam=24); return im

    def ultima(t):
        im = E.frio(tiendav(t), .7); base(im, 266); u = sale(t - c.ini(4), 1.9); s = amplia(carta5("", 88, 34), 2); s = gira(s, 14 * math.sin(u * 7) * (1 - u)); centra(im, s, -90 + 276 * u, 108 + int(24 * math.sin(u * 7) * (1 - u))); return luz(im, 108, 200, 130, "ink", 90)

    def senor(t): im = tinte(tiendav(t), "ink", .5); pega(im, hojav(("MUY SEÑOR", "MÍO:")), 7, 70 + 330 * (1 - sale(t - c.ini(5) + .1, .35))); return im

    def fabula(t):
        b, e = ep(41, "todo lo") - .1, ep(41, "pura fábula") - .15; im = tinte(tiendav(t), "ink", .5)
        if t < b: L = ("MI", "CONCIENCIA", "ME OBLIGA", "A..."); n = 1 + sum(t > ep(41, w) - .1 for w in ("conciencia", "me obliga", "a informarle")); pega(im, hojav(L[:n], n=0), 7, 70); return im
        bustov(im, TEN, 48, t, y=140, gesto="susto" if t > e else "pena"); base(im, 270)
        if t > e: k = 1 + 1.2 * (1 - sale(t - e, .18)); s = capa(180, 74); pega(s, placa("PURA", "white", "red", t=24), 36, 0); pega(s, placa("FÁBULA", "white", "red", t=24), 12, 36); s = s if k < 1.02 else s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST); E.mira_(im, gira(s, -3), 108 + (2 * math.sin(t * 50) if t < e + .3 else 0), 74)
        return im

    def nina(t): im = rayosv(t, "dusk", "ink"); quitav(im, 2, COM, 48, t, c.ini(7) + .45, 140); base(im, 270); grande(im, 40, "NIÑA"); tacha_(im, t, c.ini(7) + .45, 54, 120); return im
    son(c.ini(7) + .45, "tacha", .8)

    maletav = c.rec(8, E.s_nomaleta, 84, 60)

    def maleta_(t): im = maletav(t); grande(im, 32, "MALETA"); tacha_(im, t, c.ini(8) + .4, 46, 164); return im

    def nada(t):
        im = rayosv(t, "dusk", "ink"); quitav(im, 0, BLA, -26, t, c.ini(9) + .35, 104, 1); quitav(im, 1, CAP, 122, t, c.ini(9) + .65, 104, -1); bustov(im, NEM(2), 48, t, y=146, gesto="pillo"); base(im, 274); grande(im, 40, "NADA"); return im

    def dinero(t):
        b = ep(45, "que le agradezco") - .1; im = rayosv(t, "gold", "tan"); bustov(im, NEM(3), 48, t, y=132, gesto="pillo", ojos=True if t > b + .8 else None); x, y = 182 + 10 * math.sin(t * 7), 128 + 6 * math.cos(t * 7); d = lapiz(im); d.line((170, 268, x, y + 30), fill=C["coal"], width=16); d.polygon([(x - 6, y + 26), (x - 28, y - 6), (x + 4, y - 18), (x + 28, y + 6)], fill=C["white"], outline=C["ink"]); d.ellipse((x - 10, y + 20, x + 10, y + 38), fill=C["skin"], outline=C["ink"])
        [pega(im, gira(libra(2), a), -52 + 10 * k, 216 - 6 * k) for k, a in enumerate((24, 12, 0, -12))]; base(im, 270); t > b and [E.mira_(im, E.corazon_(), 40 + k * 66, 92 - 60 * ((t - b + k * .3) % 1)) for k in range(3)]; return im

    def firma(t):
        b = ep(49, "En latín") - .1; im = Image.new("RGBA", (VW, VH), C["white"]); d = lapiz(im); [[d.rectangle((x, y, x + 9, y + 3), fill=C["ice"]) for x in range(18, 200 - (y % 3) * 30, 14)] for y in range(16, 104, 16)]; k = cl((t - c.ini(11)) / .7); s = capa(204, 70); texto(s, 6, 8, "NEMO", 48, "ink", None); pega(im, s.crop((0, 0, max(1, int(204 * k)), 70)), 6, 128); d = lapiz(im); d.line((14, 196, 14 + 188 * k, 190), fill=C["wine"], width=4); t > b and E.salta(im, placa("= NADIE", "white", "wine", t=24), t, b, 108, 244); return im

    def impresa_(t):
        a, b, e = ep(50, "Lo peor es que") - .1, ep(50, "Está impresa") - .1, ep(50, "Las hacían") - .1
        if t < e:
            im = mesav().copy(); pega(im, hojav(("MUY SEÑOR", "MÍO:"), 188, 190), 14, 56 + 260 * (1 - sale(t - a + .1, .35))); u = sale(t - a - .4, 1.2); x, y = 190 - 100 * u, 230 - 140 * u; s = amplia(lupa(30), 2); pega(im, s, x - 64, y - 64); d = lapiz(im); d.ellipse((x - 54, y - 54, x + 50, y + 50), fill=C["white"], outline=C["ink"]); l = capa(104, 104); texto(l, 4, 26, "SEÑOR"[:3], 48, "ink", None); m = Image.new("L", (104, 104), 0); lapiz(m).ellipse((2, 2, 101, 101), fill=255); q2 = capa(104, 104); q2.paste(l, (0, 0), m); pega(im, q2, x - 54, y - 54); t > b and sella(im, "IMPRESA", t, b, 108, 214, "red", -6, 24); return im
        im = doble(_taller(), 60, 30) if callable(_taller) else doble(_taller, 60, 30); s = amplia(prensa(int(t * 6) % 3), 2); base(im, 270); centra(im, s, 268 - s.height, 78); r = random.Random(2); h = impresa_mini()
        for k in range(20):
            a_ = t - e - k * .11
            if a_ > 0: u = cl(a_ / .5); x1, y1 = 118 + (k * 37) % 62, 244 - (k // 3) * 17 + r.randint(-4, 4); pega(im, gira(h, (1 - u) * 120 + (k * 37) % 30 - 15), 70 + (x1 - 70) * u - 30, 160 + (y1 - 160) * u - 260 * u * (1 - u) * .5 - 20)
        return im

    @lru_cache(None)
    def impresa_mini(): return E.impresa(("MUY SEÑOR",), 84, 56, 3)

    def insulto(t): im = E.frio(tiendav(t), .8); bustov(im, TEN, 48, t, y=140, gesto="pena", ojos=True if t > c.fin(13) - .4 else None); base(im, 270); pega(im, gira(impresa_mini(), 6), 118, 226); return luz(im, 108, 190, 130, "ink", 110)

    c.monta([(0, 0, gancho, 308), (1, 0, presenta, 312), (2, 0, factura, 310), (3, 0, artista, 312), (4, 0, ultima, 308), (5, 0, senor, 310), (6, 0, fabula, 310), (7, 0, nina, 312), (8, 0, maleta_, 314), (9, 0, nada, 312), (10, 0, dinero, 312), (11, 0, firma, 310), (12, 0, impresa_, 312), (13, 0, insulto, 312), (14, 0, lambda t: final_(c, 14, t), 312)])
    return c, S, "sigilo"


# ============ 2. LA SOBRINA DE VALLADOLID ============
def sobrina_():
    c = Corto(M, ["Este inglés está convencido de que la cocinera es una rica heredera. Y sobrina suya.", "Hace más de un siglo, una carta de España te ofrecía un tesoro. A cambio, tenías que ayudar a la hija de un preso. Muchos pagaban sin verla.", (107, "Él no", None)] + list(range(108, 117)) + ["De dónde salían esas cartas, y quién las escribía, está en el vídeo completo."], {0: .35, 1: .2, 11: .6})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)
    def fig(im, q_, x, y=284, pose="pie", paso=0, izq=False): s = amplia(moza(pose, paso, izq) if q_ == "moza" else figura(q_, pose, paso, izq), 2); pega(im, s, x, y - s.height)

    def corona(im, x, y, k):
        s = capa(64, 34); d = lapiz(s); d.polygon([(2, 30), (2, 8), (16, 20), (32, 2), (48, 20), (62, 8), (62, 30)], fill=C["gold"], outline=C["ink"]); [d.ellipse((a - 3, 21, a + 3, 27), fill=C[b]) for a, b in ((14, "red"), (32, "blue"), (50, "red"))]; pega(im, contorno(s), x - 32, y - 200 * (1 - k))

    def gancho(t):
        a, b = q(0, "es una rica") - .1, q(0, "Y sobrina") - .1; im = cocinav(t); bustov(im, "moza", 104, t, y=136, gesto="firme" if t < b else "normal", mira=0 if t > b else 1); bustov(im, "ingles10", -8, t, y=136, boca=habla(t, 0, 9, 12), gesto="pillo", mira=1)
        if t > a: corona(im, 164, 132, min(1, rebote(t - a, .45))); [destello(im, x, y, t * 1.5 + x) for x, y in ((122, 126), (206, 132))]
        tabla(im, 268, 10); y = 262 - 20 * abs(math.sin(t * 9)); d = lapiz(im); d.polygon([(120, y), (162, y - 4), (162, y + 10), (120, y + 12)], fill=C["ice"], outline=C["ink"]); d.rectangle((162, y - 4, 188, y + 5), fill=C["choco"], outline=C["ink"])
        if t < a: dice(im, 12, 66, ["¡MILADY!"], 40, t=16)
        elif t < b: rotulo_(im, "HEREDERA", t, a, 40, tam=24)
        else: dice(im, 8, 56, ["¡SOBRINA!"], 40, t=16); t > b + .7 and texto(im, 178, 96, "¿?", 24, "white", centro=True, sombra="ink")
        return im
    [son(.2 + k * .33, "tecla", .7) for k in range(14)]; son(.05, "pop", .8); son(q(0, "es una rica"), "brillo", 1.1); son(q(0, "Y sobrina"), "pop", .9); son(q(0, "Y sobrina") + .7, "pop", .7)

    def presenta(t):
        a, b, e = q(1, "te ofrecía") - .1, q(1, "A cambio") - .1, q(1, "Muchos") - .1
        if t < a:
            im = mesav().copy(); k = min(1, rebote(t - c.ini(1) - .1, .4)) if t > c.ini(1) + .1 else 0; s = gira(amplia(carta5("AL SEÑOR", 98, 66), 2), -4); centra(im, s, 104 - 320 * (1 - k)); g = q(1, "de España") - .1; t > g and sella(im, "ESPAÑA", t, g, 108, 206, "red", -8, 24); return im
        if t < b:
            im = rayosv(t, "gold", "orange"); s = baul10(1, True); s = amplia(s, 2) if s.width < 104 else s; centra(im, s, 268 - s.height + 3 * math.sin(t * 9)); base(im, 266)
            for k in range(8): a_ = (t * .9 + k / 8) % 1; pega(im, moneda(6) if k % 2 else gira(libra(), 30 * math.sin(t * 3 + k)), (100 if k % 2 else 79) + 74 * math.sin(k * 2.4) * a_, 150 - 150 * a_ + 40 * a_ * a_)
            [destello(im, x, y, t * 1.5 + x) for x, y in ((30, 170), (186, 150), (108, 120))]; return im
        if t < e:
            im = rayosv(t, "navy", "blue"); k = min(1, rebote(t - b - .1, .4)) if t > b + .1 else 0; centra(im, gira(foto10(COM, 150, 186, sepia=False), 3 + 1.5 * math.sin(t * 2)), 52 + 340 * (1 - k)); g = q(1, "de un preso") - .1
            if t > g: r = min(1, rebote(t - g, .35)); d = lapiz(im); [(d.rectangle((x, 0, x + 7, 270 * r), fill=C["slate"], outline=C["ink"]), d.line((x + 2, 0, x + 2, 270 * r), fill=C["grey"])) for x in range(4, VW, 40)]
            return base(im, 270)
        im = rayosv(t, "green", "pine"); bustov(im, "tendero0", 48, t, y=140, ojos=True, gesto="pillo"); base(im, 270); billetes(im, t, e, 9, 190); rotulo_(im, "¡SIN VERLA!", t, q(1, "sin verla") - .1, 34, tam=16); return im
    son(c.ini(1) + .15, "papel", .9); son(q(1, "de España"), "sello", 1.0); son(q(1, "te ofrecía"), "cajon", 1.0); son(q(1, "un tesoro"), "moneda", 1.0); son(q(1, "A cambio") + .1, "flash", .8); son(q(1, "de un preso"), "cerrojo", 1.0); [son(q(1, "Muchos") + k * .16, "papel", .6) for k in range(6)]; son(q(1, "sin verla"), "pop", .8)

    @lru_cache(None)
    def mapa2(): return doble(mapa_europa(("valladolid",)), 100, 48)

    def nopaga(t):
        b = ep(107, "Muy bien") - .1
        if t < b: im = rayosv(t, "green", "pine"); g = ep(107, "hasta ver") - .1; bustov(im, "ingles10", 4, t, y=136, gesto="firme", mira=0); base(im, 270); pega(im, E.dedo10(), 128, 150 + 8 * math.sin(t * 7)); t > g and pega(im, gira(foto10(COM, 96, 118, sepia=False), 6), 112, 18 - 160 * (1 - min(1, rebote(t - g, .4)))); return im
        im = mapa2().copy(); L = (2 * E.EUROPA["londres"][0] - 100, 2 * E.EUROPA["londres"][1] - 48); V = (2 * E.EUROPA["valladolid"][0] - 100, 2 * E.EUROPA["valladolid"][1] - 48); u = cl((t - b) / 1.1); x, y = ruta(im, [L, (124, 152), V], u); s = reduce(retrato("ingles10"), 60, 70).convert("RGBA"); pega(im, s, x - 30, y - 62); g = ep(107, "En Valladolid"); t > g and pega(im, placa("VALLADOLID", "white", "wine", t=16), 24, 34); return im

    def esquina(t):
        b = ep(108, "a tal hora") - .1; im = soportalv().copy(); x = E.ve(t, c.ini(3) - .2, b, -100, 40); fig(im, "ingles10", x, pose="anda" if x < 40 else "pie", paso=int(t * 8))
        if t > b: k = min(1, rebote(t - b, .35)); E.mira_(im, reloj(44, 5.0), 108, 66 - 130 * (1 - k))
        return im

    def alli(t):
        b, m, e = ep(109, "Un señor") - .1, ep(109, "y una") - .1, ep(109, "Aquí tiene") - .1
        if t < e:
            im = soportalv().copy(); fig(im, "ingles10", -26); t > b and fig(im, "elegante", 52, izq=True); t > m and fig(im, "moza", 118, izq=True); return im
        im = tinte(soportalv(), "ink", .3); bustov(im, "elegante", -14, t, y=140, gesto="pillo", mira=1); bustov(im, "moza", 102, t, y=140); base(im, 272, "slate", "dusk", "grey"); rotulo_(im, "LA SEÑORITA", t, e + .1, 30, tam=16); t > e + .9 and texto(im, 164, 84, "¿?", 24, "white", centro=True, sombra="ink"); return im

    def paga(t):
        b = ep(110, "y el señor") - .1
        if t < b: im = soportalv().copy(); fig(im, "ingles10", -8); fig(im, "elegante", 112, izq=True); [pega(im, gira(libra(), 50 * u), 60 + 84 * u, 222 - 70 * u * (1 - u)) for k in range(9) for u in ((t - c.ini(5) - k * .16) / .5,) if 0 < u < 1]; return im
        im = soportalv(500).copy(); u = cl((t - b) / 1.3); g = ep(110, "por una") + .1
        if u < 1: k = 2 - 1.3 * u; s = figura("elegante", "anda", int(t * 12)); s = s.resize((int(s.width * k), int(s.height * k)), Image.NEAREST); pega(im, s, E.ve(t, b, b + .8, -90, 62), 284 - 34 * u - s.height)
        0 < t - b - 1.3 < .9 and humo(im, 88, 214, t - b - 1.3); return im

    def mirando(t):
        b = ep(111, "No entiende") - .1; im = tinte(soportalv(), "ink", .3); bustov(im, "ingles10", -16, t, y=140, gesto="pillo", mira=1); bustov(im, "moza", 102, t, y=140, mira=-1 if t < b else 0); base(im, 272, "slate", "dusk", "grey"); t > b and texto(im, 146, 76, "¿...?", 24, "white", centro=True, sombra="ink"); return im

    def fonda(t):
        b, e = ep(112, "y ese señor") - .1, ep(112, "Así que") - .1
        if t < b: im = cocinav(t); bustov(im, "moza", 48, t, y=136); tabla(im, 268, 10); rotulo_(im, "LA FONDA", t, c.ini(7), 84, "wine", "white", tam=16); return im
        if t < e: im = cocinav(t); bustov(im, "moza", 104, t, y=136, mira=-1); k = sale(t - b, .4); bustov(im, "elegante", -14 - 130 * (1 - k), t, y=136, gesto="pillo", mira=1, boca=habla(t, 0, 99)); tabla(im, 268, 10); t > b + .4 and dice(im, 4, 66, ["¿ME ACOMPAÑA", "UN MOMENTO?"], 40, t=16); return im
        im = soportalv().copy(); fig(im, "ingles10", -20); x = E.ve(t, e + .2, c.fin(7) + .15, 72, 216); t < e + 1.3 and dice(im, 40, 78, ["PUES NADA."], 60, t=16); fig(im, "moza", x, pose="anda", paso=int(t * 9)); return im

    def detras(t):
        im = doble(E.calle10(t), 100, 78); u = t - c.ini(8); fig(im, "moza", 96 + 84 * u, pose="anda", paso=int(t * 12)); m = amplia(maleta(), 2); pega(im, m, -70 + 106 * u, 208 + 4 * math.sin(t * 24)); fig(im, "ingles10", -96 + 106 * u, pose="anda", paso=int(t * 13)); u > .45 and dice(im, 8, 74, ["MISS! MISS!"], 40, t=16); return im

    def dueno(t):
        b = ep(114, "se encuentra") - .1; im = cocinav(t)
        if t < b: k = sale(t - c.ini(9) + .1, .4); bustov(im, FON, 48 - 170 * (1 - k), t, y=136); return base(im, 268)
        bustov(im, FON, -14, t, y=136, gesto="susto", mira=1); k = min(1, rebote(t - b, .35)); bustov(im, "ingles10", 100 + 130 * (1 - k) + 2 * math.sin(t * 24), t, y=136, gesto="pena", mira=-1, boca=abs(math.sin(t * 13))); base(im, 268); E.sudor(im, 104, 168, t); return im

    def explica(t):
        b, e = ep(115, "que esa joven") - .1, ep(115, "Y una gran") - .1; im = cocinav(t)
        if t < b or t > e: bustov(im, "ingles10", 48 + 2 * math.sin(t * 20), t, y=140, gesto="firme" if t < b else "pillo", boca=abs(math.sin(t * 12))); base(im, 272); s = ["SHE IS", "MY NIECE!"] if t < b else ["AND VERY,", "VERY RICH!"]; dice(im, 26, 72, s, 70, t=16); return im
        bustov(im, "moza", 40, t, y=130, gesto="firme", ojos=1); tabla(im, 264); d = lapiz(im); v = abs(math.sin(t * 13)); [d.ellipse((8 + k * 17, 252 + k % 2 * 5, 24 + k * 17, 268 + k % 2 * 5), fill=C["white"], outline=C["mag"]) for k in range(6)]; [d.rectangle((158 + k * 8, 264 + k % 3 * 3, 163 + k * 8, 268 + k % 3 * 3), fill=C["white"], outline=C["ink"]) for k in range(7)]; y = 254 - 24 * v; d.polygon([(110, y), (156, y - 4), (156, y + 10), (110, y + 12)], fill=C["ice"], outline=C["ink"]); d.rectangle((156, y - 4, 184, y + 5), fill=C["choco"], outline=C["ink"]); g = ep(115, "es su sobrina") - .1; rotulo_(im, "LA SOBRINA", t, g, 84, "wine", "white", tam=16); return im

    def nipalabra(t):
        b = ep(116, "no entendió") - .1; im = cocinav(t); bustov(im, FON, 48 if t < b else 4, t, y=136, gesto="pillo" if t > b else "normal", mira=1 if t > b else 0, boca=habla(t, 0, b)); base(im, 268)
        if t < b: dice(im, 40, 66, ["¿MESA", "PARA UNO?"], 60, t=16)
        else: k = min(1, rebote(t - b, .4)); pega(im, gira(E.menu10(), 5), 62, 34 - 180 * (1 - k))
        return im

    c.monta([(0, 0, gancho, 314), (1, 0, presenta, 312), (2, 0, nopaga, 314), (3, 0, esquina, 318), (4, 0, alli, 316), (5, 0, paga, 318), (6, 0, mirando, 314), (7, 0, fonda, 316), (8, 0, detras, 318), (9, 0, dueno, 314), (10, 0, explica, 316), (11, 0, nipalabra, 314), (12, 0, lambda t: final_(c, 12, t), 312)])
    return c, S, "tango"


# ============ 3. POR QUÉ ESCRIBÍAN TAN MAL ============
def filtro_():
    c = Corto(M, ["¿Por qué los correos de los timadores son tan absurdos? Porque no quieren que contestes tú.", "Inglaterra, 1913. Desde España mandaban cartas como esta, en un inglés espantoso. ¿Por qué nadie las corregía?", (89, "Lo escribió", None), 90, 91, 92, 151, 152, 153, 154, "Qué prometía aquella carta, y hasta dónde llegó, está en el vídeo completo."], {0: .35, 1: .25, 9: .6})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)
    MAILS = ("SOY UN PRÍNCIPE", "TENGO UN TESORO", "SOY UNA VIUDA RICA", "SOY UN GENERAL", "HA HEREDADO USTED", "SOY SU PARIENTE")

    @lru_cache(None)
    def movilv(n): return amplia(movil10((("SOY UN", "PRÍNCIPE"), ("TENGO UN", "TESORO"), ("ERES MI", "HEREDERO"))[n], ("mint", "gold", "blush")[n], 98, 116), 2)

    def gancho(t):
        a, b = q(0, "Porque no") - .1, q(0, "tú") - .15
        if t < a: im = rayosv(t, "blue", "navy"); n = min(2, int(t / .95)); k = rebote(t - n * .95 + (.2 if n == 0 else .02), .3); centra(im, gira(movilv(n), 1.4 * math.sin(t * 5)), 26 + 40 * (1 - min(1, k))); return base(im, 280)
        im = rayosv(t, "wine", "dusk"); bustov(im, NEM(3), 48, t, y=140, gesto="pillo", guino=t > b + .5); base(im, 270)
        if t > b: E.salta(im, placa("TÚ", "white", "red", t=48), t, b, 108, 76, .3)
        else: pega(im, amplia(movil10(("HOLA",), "mint", 66, 62), 2), 40 + 2 * math.sin(t * 9), 8)
        return tiembla(im, t, b + .05, 3)
    [son(.03 + k * .95, "bip", .9) for k in range(3)]; son(q(0, "Porque no"), "zas", .7); son(q(0, "tú") - .1, "golpe", 1.2)

    def presenta(t):
        a, b, e = q(1, "Desde España") - .1, q(1, "en un inglés") - .1, q(1, "¿Por qué") - .1
        if t < a: im = tiendav(t, 20 + int(8 * t)); bustov(im, TEN, 48, t, y=140); base(im, 270); rotulo_(im, "INGLATERRA", t, c.ini(1), 24, tam=16); rotulo_(im, "1913", t, q(1, "1913") - .1, 58, "cream", tam=24); return im
        if t < e:
            im = tinte(tiendav(t), "ink", .5); pega(im, cartav(), 6, 44 + 330 * (1 - sale(t - a, .4))); lineas_rojas(im, t, b, ((82, 103, 110), (50, 127, 142), (18, 151, 30))); t > q(1, "espantoso") - .1 and pega(im, gira(placa("¡AY!", "white", "red", t=24), 8), 100, 196); return im
        im = rayosv(t, "red", "wine"); bustov(im, "anfitrion", 48, t, c.boca(1, t), y=140, gesto="pillo"); base(im, 270); pega(im, reduce(cartav(), 122, 104).convert("RGBA"), 47, 14); return im
    son(q(1, "Inglaterra"), "campana", .7); son(q(1, "1913"), "golpe", .6); son(q(1, "Desde España"), "papel", 1.0); [son(q(1, "en un inglés") + k * .3, "pluma", .8) for k in range(3)]; son(q(1, "espantoso"), "pop", .9); son(q(1, "¿Por qué"), "zas", .6)

    def periodista(t):
        b, e = ep(89, "Los timadores") - .1, ep(89, "tire la carta") - .15
        if t < b:
            im = doble(E.oficina9("dusk", "navy", "noche"), 60, 0); bustov(im, "lector1", 48, t, y=88, mira=0); base(im, 258, "tan", "brown", "sand"); centra(im, reduce(maquina_escribir(1), 126, 110).convert("RGBA"), 276 - 110, 108 + int(t * 9) % 2); rotulo_(im, "1925", t, ep(89, "en 1925") - .1, 34, tam=24); return im
        im = tinte(doble(pueblo10(t), 100, 78), "ink", .25); bustov(im, "copista3", 8, t, y=136, gesto="normal" if t < e else "firme", mira=1); base(im, 270); papelera(im, 146, 212)
        if t < e: pega(im, gira(reduce(cartav(), 103, 89).convert("RGBA"), 4 * math.sin(t * 5)), 104, 92)
        else:
            u = (t - e) / .5
            if u < 1: pega(im, gira(amplia(E.bolita10(), 1), 400 * u), 112 + 50 * u, 130 - 200 * u * (1 - u) + 84 * u)
        rotulo_(im, "GENTE LISTA", t, b + .1, 34, tam=16); return im

    def papelera(im, x, y):
        s = capa(68, 70); E.papelera10(s, 5, 8); s = contorno(s); pega(im, s, x, y - 8)

    def desean(t):
        im = rayosv(t, "mint", "green"); [pega(im, gira(E.bolita10(), 60 * t + k * 50), 10 + (k * 61) % 180, -30 + (t * 120 + k * 67) % 300) for k in range(6)]; bustov(im, NEM(3), 48, t, y=140 - 6 * abs(math.sin(t * 6)), gesto="pillo", ojos=True if t > c.ini(3) + .7 else None); base(im, 272); grande(im, 46, "¡BIEN!", 24); return im

    def piensalo(t):
        a, b, e = ep(91, "Si contesta") - .1, ep(91, "pierdes") - .1, ep(91, "y al final") - .1
        if t < b: im = rayosv(t, "slate", "navy"); bustov(im, "lector0", 48, t, y=140, gesto="firme", mira=0, boca=habla(t, a, b)); base(im, 272); t > a and dice(im, 12, 44, ["¿QUÉ BANCO?", "¿QUÉ BARCO?"][:1 + (t > a + .8)], 90, t=16); return im
        im = rayosv(t, "slate", "navy"); n = min(30, 1 + int((t - b) / .055)); bustov(im, NEM(3), 92, t, y=140, gesto="pena", mira=-1); [pega(im, carta10((), 2, 64, 40), 10 + (k * 17) % 13, 226 - k * 11) for k in range(n // 4 + 1)]; base(im, 270)
        if t < e: s = amplia(calendario("DÍA", str(n), 74, 24), 2); centra(im, s, 10)
        else: s = capa(200, 80); E.rotulin(s, 100, 4, 180, "GANANCIA", "0 £", "red", 48); E.salta(im, s, t, e, 108, 66)
        return im

    def embudo(t):
        b = ep(92, "Quiere") - .1; im = rayosv(t, "blue", "navy"); u0 = c.ini(5)
        for k in range(12):
            w = E.LECT[k]; s = reduce(E.RET(w)(), 50, 60).convert("RGBA"); x0, y0 = 2 + 52 * (k % 4) + 8 * (k // 4 % 2), 4 + (k // 4) * 32
            if t < b: x, y = x0, y0 - 130 * (1 - sale(t - u0 - k * .07, .4)) - 4 * abs(math.sin(t * 5 + k))
            elif k == 0: x, y = 83, 66 - 4 * abs(math.sin(t * 5))
            else: d_ = -1 if k % 4 < 2 else 1; a = max(0, t - b - (k % 4) * .12); x, y = x0 + d_ * 120 * a, y0 + 6 * a - 8 * abs(math.sin(t * 9 + k))
            pega(im, s, x, y)
        pega(im, embudo10(), 11, 112); base(im, 262)
        if t > b: [texto(im, x, y - 6 * math.sin(t * 9 + x), "ADIÓS", 16, "gold", centro=True, sombra="ink") for x, y in ((44, 26), (172, 40)) if t > b + .4]
        return im

    @lru_cache(None)
    def labv():
        im = Image.new("RGBA", (VW, VH), C["navy"]); d = lapiz(im); [d.line((x, 0, x, VH), fill=C["ink"]) for x in range(0, VW, 22)]; d.rectangle((8, 22, 207, 178), fill=C["ink"], outline=C["slate"], width=4); d.rectangle((14, 28, 201, 172), fill=C["white"]); d.rectangle((14, 28, 201, 42), fill=C["blue"]); texto(im, 108, 31, "CORREO", 8, "white", centro=True); d = lapiz(im); d.rectangle((96, 178, 120, 226), fill=C["slate"]); return im

    def estudio(t):
        b = ep(151, "por qué") - .1; im = labv().copy(); n = min(6, 1 + int((t - c.ini(6)) / .35)); d = lapiz(im)
        for k in range(n): y = 46 + k * 21; d = lapiz(im); d.rectangle((18, y, 197, y + 17), fill=C["ice"] if k % 2 else C["cream"]); d.ellipse((23, y + 5, 30, y + 12), fill=C["red"]); texto(im, 38, y + 5, MAILS[k], 8, "ink", None)
        pega(im, espalda9("blue", "navy", "choco", 0), 53, 140 + 1.5 * math.sin(t * 2)); base(im, 270, "coal", "slate", "slate"); rotulo_(im, "2012", t, c.ini(6) + .05, 236, tam=24, x=56, dy=60); t > b and texto(im, 172, 196, "¿?", 24, "gold", centro=True, sombra="ink"); return im

    def lomismo(t):
        b, e = ep(152, "No es torpeza") - .1, ep(152, "Es un filtro") - .1
        if t < b:
            im = Image.new("RGBA", (VW, VH), C["ink"]); im.paste(doble(E.oficina9("dusk", "navy", "noche"), 60, 0).crop((0, 0, VW, 142)), (0, 0)); m = reduce(maquina_escribir(1), 134, 117).convert("RGBA"); pega(im, m, 41 + int(t * 9) % 2, 24); im.paste(labv().crop((0, 18, VW, 162)), (0, 146)); d = lapiz(im)
            for k in range(4): y = 146 + 28 + k * 21; d = lapiz(im); d.rectangle((18, y, 197, y + 17), fill=C["ice"] if k % 2 else C["cream"]); d.ellipse((23, y + 5, 30, y + 12), fill=C["red"]); texto(im, 38, y + 5, MAILS[k], 8, "ink", None)
            d = lapiz(im); d.rectangle((0, 141, VW, 146), fill=C["gold"]); base(im, 288, "coal", "slate", "slate"); pega(im, placa("1925", "ink", "gold", t=16), 6, 8); pega(im, placa("2012", "ink", "gold", t=16), 144, 256); t > ep(152, "a lo mismo") - .1 and E.salta(im, placa("=", "ink", "gold", t=48), t, ep(152, "a lo mismo") - .1, 108, 143); return im
        im = rayosv(t, "blue", "navy"); pega(im, embudo10(), 11, 96); [pega(im, movil10(("",), ("mint", "gold", "blush")[k % 3], 42, 56), 22 + k * 32, -80 + 126 * min(1, rebote(t - b - k * .1, .4)) if t > b + k * .1 else -90) for k in range(5)]; pega(im, embudo10().crop((0, 24, 194, 144)), 11, 120); base(im, 262)
        t < e and rotulo_(im, "¿TORPEZA?", t, b, 206, "slate", "white", tam=16); t > e and sella(im, "FILTRO", t, e, 108, 186, "red", -6, 32); return im

    def ridicula(t):
        b, e = ep(153, "enhorabuena") - .1, ep(153, "No era") - .1; im = tiendav(t); bustov(im, TEN, 8, t, y=136, gesto="normal" if t < b else "pillo", mira=1 if t < e else 0, guino=t > e + .5); base(im, 270); papelera(im, 146, 212)
        if t < b: pega(im, gira(reduce(cartav(), 138, 119).convert("RGBA"), 4 * math.sin(t * 4)), 70, 22)
        else:
            u = (t - b) / .55
            if u < 1: pega(im, gira(E.bolita10(), 420 * u), 112 + 50 * u, 90 - 180 * u * (1 - u) + 124 * u)
            rotulo_(im, "¡BIEN HECHO!", t, b + .1, 40, tam=16)
        return im

    def razonable(t):
        im = tinte(tiendav(t), "ink", .5); k = sale(t - c.ini(9), .5); pega(im, E._banco10(), 1, 76 + 2 * math.sin(t * 2) + 330 * (1 - k)); g = ep(154, "razonable") - .1
        if t > g: d = lapiz(im); y = 76 + 128; d.rectangle((56, y - 14, 160, y + 14), outline=C["red"], width=3) if int((t - g) * 8) % 2 == 0 else None
        return im

    c.monta([(0, 0, gancho, 316), (1, 0, presenta, 314), (2, 0, periodista, 314), (3, 0, desean, 314), (4, 0, piensalo, 314), (5, 0, embudo, 308), (6, 0, estudio, 314), (7, 0, lomismo, 314), (8, 0, ridicula, 314), (9, 0, razonable, 306), (10, 0, lambda t: final_(c, 10, t), 312)])
    return c, S, "noir"


CORTOS = dict(nemo=nemo_, sobrina=sobrina_, filtro=filtro_)


if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
