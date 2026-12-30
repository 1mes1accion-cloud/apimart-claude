"""Shorts del episodio 12 (1080x1920): abrigo, alambre y barbero.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep12_cortos.py abrigo --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep12 as E
from vertical import *
from nuevayork import *
import vertical

M = E.M; GEA, SHE, POL, JAB, G_, mira_, pone = E.GEA, E.SHE, E.POL, E.JAB, E.G_, E.mira_, E.pone


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; los sombreros asoman por arriba y por los lados."""
    o = "guiño" if guino else parpadeo(t + x * .013) if ojos is None else ojos
    if quien == "anfitrion": sp = busto("anfitrion", boca, o, mira, gesto)
    else: sp = (quien if callable(quien) else E.RET(quien))(E.q5(boca), o, mira, gesto)
    e = max(0, sp.height - 140); pega(im, sp.crop((0, 0, sp.width, max(1, int(134 + e - dy)))), x - (sp.width - 120) // 2, y - e + dy)


def final_(c, k, t):
    im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(k, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im


def _liso(f, n):
    """n filas del color que más se repite en la fila f."""
    c, k = np.unique(f[0], axis=0, return_counts=True); return np.broadcast_to(c[k.argmax()], (n, f.shape[1], f.shape[2]))


def doble(im, x, y=96, espejo=True):
    """Ventana vertical de una escena apaisada ampliada al doble; si falta suelo por abajo, lo repite en espejo o lo deja liso."""
    a = np.array(amplia(im, 2)); x = int(max(0, min(a.shape[1] - VW, x))); a = a[y:y + VH, x:x + VW]; n = VH - len(a); return Image.fromarray(np.concatenate([a, a[-n:][::-1] if espejo else _liso(a[-1:], n)]) if n > 0 else a)


def salta(im, s, t, t0, x, y, d=.35): E.salta(im, s, t, t0, x, y, d)


def rejav(im, k):
    """Barrotes de celda que caen."""
    d = lapiz(im); y = int(VH * cl(k))
    for x in range(10, VW, 36): d.rectangle((x, 0, x + 7, y), fill=C["slate"], outline=C["ink"]); d.line((x + 2, 0, x + 2, y), fill=C["grey"])
    return im


def torre(t, tipo="dia", y=66): return encuadra(puente11(t, tipo), X0, y)       # el puente visto desde la pasarela


# ============ 1. EL ABRIGO DEL SHERIFF ============
def abrigo_():
    c = Corto(M, ["Un preso se escapó de la cárcel por la puerta. Y los guardias le felicitaron el año.", "Brooklyn, hace más de cien años. El preso se llama George Parker.", 33, 34, 35, 36, 37, 38, 39, 40, (41, None, "Y más"), "Años después, los periódicos dijeron algo más de él: que vendió el puente de Brooklyn.", "Si es verdad, está en el vídeo completo."], {0: .35, 1: .2, 10: .45, 11: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c); f0 = q(0, "Y los guardias") - .1

    def ofi(x, dia=None):
        """Oficina de la cárcel; el calendario se cuelga aparte."""
        im = doble(oficina12(False), max(176, x)); dia and pega(im, amplia(calendario(*dia, 52), 2) if False else calendario(*dia, 96), 12, 18); return im

    def felices(im, t, k, n=None):
        bustov(im, "guar1", -22, t, c.boca(n, t) if n is not None else 0, y=136, gesto="pillo", mira=1); saludo12(im, -22, 136); bustov(im, GEA, 118, t, y=136, gesto="firme" if k < .7 else "pillo", mira=-1 if k < .7 else 0, guino=k > .85); base(im, 270); return im

    def gancho(t):
        if t < f0: u = t / f0; im = doble(salida12(t), 420, 60); E.fig(im, pielito(int(t * 5)), 30 + 120 * u, 300, k=2.3); rotulo_(im, "SE FUGA", t, -.3, 26, "red", "white", tam=24); return im
        im = felices(rayosv(t, "gold", "orange"), t, cl((t - f0) / (c.fin(0) - f0))); dice(im, 8, 26, ("¡FELIZ AÑO!",), 40, t=16); return im
    E_ = [son(.05 + k * .3, "paso", 1.0) for k in range(int(f0 / .3))]; son(f0 + .05, "campana", .9); son(q(0, "felicitaron"), "brillo", .7)

    def presenta(t):
        a = q(1, "El preso") - .1
        if t < a: im = encuadra(E.rio12(t, "gris"), 0, 60); rotulo_(im, "BROOKLYN", t, c.ini(1), 34, tam=24); return im
        im = doble(E.celda(), 270, 40); bustov(im, "geol", 48, t, y=140, gesto="pillo"); base(im, 270, "slate", "coal", "grey"); rejav(im, (t - a - .1) / .25); g = q(1, "George") - .1; rotulo_(im, "GEORGE", t, g, 30, tam=24); rotulo_(im, "PARKER", t, g + .3, 72, tam=24); return im
    son(c.ini(1), "zas", .7); son(q(1, "El preso"), "cerrojo", 1.2); son(q(1, "George"), "pop", .8)

    def barre(t):
        im = ofi(330, ("DICIEMBRE", "30")); u = t - c.ini(2); w = math.cos(u * 2.6); x = 104 + 40 * math.sin(u * 2.6); e = gira(G_(escoba12(), 1.4), 16 * math.sin(u * 2.6)); E.fig(im, "geol", x, 290, "anda", int(t * 5), w < 0, k=2.3); mira_(im, e, x + (38 if w > 0 else -38), 210); r = random.Random(int(t * 6)); d = lapiz(im); [d.rectangle((a, b, a + 1, b + 1), fill=C["sand"]) for a, b in ((x + r.randint(-90, 90), 284 + r.randint(-12, 8)) for _ in range(20))]
        rotulo_(im, "DE CONFIANZA", t, ep(33, "Porque") - .1, 86, dx=0, dy=-120, tam=16); return im

    def nuevo(t):
        a, b = ep(34, "Y con") - .1, ep(34, "Es su") - .1; im = ofi(460, ("ENERO", "1") if t > c.ini(3) + .4 else ("DICIEMBRE", "31"))
        if t > a: k = sale(t - a, .5); bustov(im, SHE, int(48 + 170 * (1 - k)), t, y=140, gesto="pillo", mira=-1 if k < 1 else 0)
        base(im, 270); rotulo_(im, "PRIMER DÍA", t, b, 238, "blue", "white", dx=-220, dy=0, tam=16); return im

    def quita(t):
        a, b = ep(35, "y se quita") + .1, ep(35, "Un abrigo") - .1
        if t < b:
            im = ofi(360, ("ENERO", "1")); bustov(im, SHE if t < a else "sher0", 48, t, y=140, gesto="pillo", mira=0 if t < a else 1); base(im, 270); t < a and t > ep(35, "saluda") - .1 and dice(im, 100, 60, ("¡BUENAS!",), 14, t=16) if False else None
            if t > a: u = cl((t - a) / .5); mira_(im, gira(G_(abrigo12(), 1.1), 360 * u), 108 + 60 * u, 170 - 230 * u)
            return im
        im = Image.new("RGBA", (VW, VH), C["ink"]); d = lapiz(im); d.polygon([(84, 0), (132, 0), (230, 300), (-14, 300)], fill=C["choco"]); d.ellipse((-14, 280, 230, 320), fill=C["brown"]); k = min(1, rebote(t - b, .5)); mira_(im, G_(abrigo12(), 1.9), 108, 172 + 260 * (1 - k)); [destello(im, x, y, t + x) for x, y in ((24, 90), (190, 70), (30, 210), (196, 190))]; t > ep(35, "enorme") - .1 and salta(im, placa("ENORME", "ink", "gold", t=24), t, ep(35, "enorme") - .1, 108, 36); return im

    def mira(t):
        a, b = ep(36, "Mira la") - .1, ep(36, "Y se lo") - .1
        if t < a: im = ofi(300, None); bustov(im, "geol", -10, t, y=140, gesto="firme", mira=1); mira_(im, G_(abrigo12(), 1.15), 166, 150); flecha(im, 80, 60, 128, 84, "gold", 6); base(im, 270); return im
        if t < b: im = ofi(552, None); bustov(im, "geol", -10, t, y=140, gesto="pillo", mira=1); flecha(im, 92, 60, 134, 60, "gold", 6); base(im, 270); return im
        im = rayosv(t, "gold", "orange"); bustov(im, GEA, 48, t, y=140, gesto="pillo", guino=t > b + .7); base(im, 270); t < b + .5 and humo(im, 108, 200, (t - b) / .5); return im

    def cruza(t):
        a, b = ep(37, "Los guardias") - .1, ep(37, "Pero el") - .1; u = (t - c.ini(6)) / (c.fin(6) - c.ini(6)); cam = 40 + 300 * u; im = doble(galeria12(cam), 84, 60)
        if t > b: bustov(im, GEA, 48, t, y=140, gesto="firme"); base(im, 270, "slate", "coal", "grey"); rotulo_(im, "EL ABRIGO SÍ", t, b + .15, 30, tam=16); return im
        for k in range(7): x = 14 + 106 * k - 380 * u; E.fig(im, f"guar{k % 3}", x, 276, "viva" if x < 140 else "pie", izq=x > 108, k=1.9)
        E.fig(im, pielito(int(t * 3)), 108, 300 - int(t * 6) % 2, k=2.3); t > a + .2 and dice(im, 20, 34, ("¿ESE QUIÉN", "ES?"), 130, t=16); return im

    def feliz(t): im = doble(galeria12(200), 84, 60); felices(im, t, cl((t - c.ini(7)) / (c.fin(7) - c.ini(7)))if t > c.fin(7) - .5 else 0, 7); dice(im, 10, 18, ("¡FELIZ", "AÑO NUEVO,", "SHERIFF!"), 40, t=16); return im

    def ultima(t): u = cl((t - c.ini(8)) / 1.2); im = doble(salida12(t), 390, 60); E.fig(im, "guar2", 158, 286, "viva", izq=True, k=2); E.fig(im, pielito(int(t * 4) if u < 1 else 0, False, "anda" if u < 1 else "pie"), -20 + 90 * u, 298, k=2.2); u >= 1 and texto(im, 74, 90, "...", 24, "white", centro=True, sombra="ink"); return im

    def pida(t):
        b = ep(40, "le pidiera") - .1
        if t < b: im = doble(salida12(t), 420, 60); bustov(im, "guar2", 112, t, y=140, mira=-1); bustov(im, GEA, -20, t, c.boca(9, t), y=140, gesto="firme", mira=1); base(im, 270, "slate", "coal", "grey"); return im
        im = degradado([(0, "sky"), (150, "ice"), (250, "white")], VW, VH).copy(); pega(im, rascacielos(4, VW, 110, "sky", "ice", (30, 90)), 0, 146); d = lapiz(im); d.rectangle((0, 256, VW, VH), fill=C["white"]); v = Image.new("RGBA", (92, VH)); _pared12(v); pega(im, v, 0, 0); d = lapiz(im); d.rectangle((14, 96, 78, 286), fill=C["ink"], outline=C["grey"], width=3); u = t - b; E.fig(im, "sher0", 48, 292, "viva", k=1.9); dice(im, 6, 30, ("¿Y MI", "ABRIGO?"), 40, t=16); x = 140 + 40 * u; d = lapiz(im); [d.ellipse((a, 298 + (a // 16 % 2) * 5, a + 6, 301 + (a // 16 % 2) * 5), fill=C["ice"]) for a in range(96, int(x), 16)]; E.fig(im, pielito(int(t * 5)), x, 304, k=2.1); r = random.Random(3); d = lapiz(im); [d.rectangle((a, y, a + 1, y + 1), fill=C["white"]) for a, y in ((r.randrange(VW), (r.randrange(VH) + int(t * 60)) % VH) for _ in range(60))]; return im

    def mundo(t):
        P = (("Nueva York", 98, 62, "NUEVA YORK"), ("Washington", 92, 72, "WASHINGTON"), ("Hong Kong", 312, 98, "HONG KONG")); A = [ep(41, w) - .1 for w, *_ in P]; k = max([j for j in range(3) if t > A[j]] or [0]); z = sale(t - A[2] + .25, .5) if t > A[2] - .25 else 0; cam = 90 + 426 * z; im = doble(mapa12(), cam, 24); d = lapiz(im)
        for j, (_, x, y, s) in enumerate(P):
            if t > A[j]: X, Y = 2 * x - int(min(552, cam)), 2 * y - 24; d.ellipse((X - 6, Y - 6, X + 6, Y + 6), fill=C["red"], outline=C["ink"])
        if t > A[0]: pone(im, G_(E._aby(k), 1.6), t, A[k], 108, 226); rotulo_(im, P[k][3], t, A[k], 40, tam=16)
        return im

    def vendio(t):
        b = q(11, "que vendió") - .1; im = rayosv(t, "wine", "ink")
        if t < b: bustov(im, GEO_, 48, t, y=140, gesto="pena"); base(im, 270); rotulo_(im, "1928", t, c.ini(11) + .1, 40, tam=32); return im
        k = sale(t - b, .5); s = prensa8(("VENDIÓ", "EL PUENTE"), 150, 112, "EL ECO"); mira_(im, G_(s, .1 + 1.2 * k) if k >= 1 else gira(G_(s, .1 + 1.2 * k), 360 * (1 - k)), 108, 150); salta(im, placa("¿SEGURO?", "white", "red", t=24), t, q(11, "de Brooklyn") - .1, 108, 254); return im
    son(c.ini(11), "zas", .6); son(q(11, "que vendió"), "prensa", 1.1); son(q(11, "de Brooklyn"), "golpe", .8)

    c.monta([(0, 0, gancho, 318), (1, 0, presenta, 318), (2, 0, barre, 326), (3, 0, nuevo, 316), (4, 0, quita, 326), (5, 0, mira, 316), (6, 0, cruza, 326), (7, 0, feliz, 316), (8, 0, ultima, 326), (9, 0, pida, 326), (10, 0, mundo, 320), (11, 0, vendio, 316), (12, 0, lambda t: final_(c, 12, t), 312)])
    return c, S, "sigilo"


GEO_ = E.GEO


@lru_cache(None)
def _muro(): v = Image.new("RGBA", (92, VH)); E._piedra(v, VH); return v


def _pared12(v): v.paste(_muro(), (0, 0))


# ============ 2. EL ALAMBRE ============
def alambre_():
    c = Corto(M, ["El puente de Brooklyn lleva un timo dentro. Y no se puede sacar.", "En 1878 lo estaban construyendo. El alambre de los cables lo vendía un tal Lloyd Haigh.", 124, 125, 126, 127, 128, 129, 130, (131, "El malo", None), "¿Y el puente aguanta? Sí. Los cables eran seis veces más fuertes de lo necesario. Con el alambre malo, cinco.", "¿Y Haigh? Acabó en la cárcel. Pero por otra cosa. Está en el vídeo completo."], {0: .35, 1: .3, 9: .4, 10: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c); s0 = q(0, "Y no se") - .1

    def gancho(t):
        if t < s0:
            im = torre(t); p = .5 + .5 * math.sin(t * 9); d = lapiz(im); [d.line([(x - X0, y + 66) for x, y in Q], fill=C["red" if p > .4 else "wine"], width=5) for Q in ([(166, 20), (120, 74), (60, 118), (0, 140)], [(218, 20), (264, 74), (324, 118), (384, 140)])]; rotulo_(im, "UN TIMO", t, -.3, 24, "red", "white", tam=24); rotulo_(im, "DENTRO", t, q(0, "dentro") - .1, 226, tam=24, dy=60); return im
        im = Image.new("RGBA", (VW, VH), C["ink"]); u = cl((t - s0) / 1.0); mira_(im, G_(cable12(round(.24 * u, 2)), 1.28), 108, 168); salta(im, placa("NO SE PUEDE", "white", "red", t=16), t, s0 + .3, 108, 34); salta(im, placa("SACAR", "white", "red", t=24), t, q(0, "sacar") - .1, 108, 294 - 20) if False else None; return im
    son(.03, "golpe", .9); son(q(0, "dentro"), "zas", .8); son(s0 + .05, "cuerda", .9); son(q(0, "sacar"), "cerrojo", 1.1)

    def presenta(t):
        a = q(1, "El alambre") - .1; h = q(1, "Lloyd") - .1
        if t < a: im = encuadra(obra12(t, cl((t - c.ini(1)) / 2.2)), X0, 56); rotulo_(im, "1878", t, c.ini(1), 20, tam=32); return im
        im = rayosv(t, "orange", "tan"); [pega(im, rollo12(), (0, 70, 140, 34, 106)[k], (194, 194, 194, 134, 134)[k] - int(5 * abs(math.sin(t * 6 + k * .8)))) for k in range(5)] if t < h else None
        if t >= h: k = sale(t - h, .3); [pega(im, rollo12(), x, 196) for x in (-22, 160)]; bustov(im, "hai0", 48, t, y=140 + int(150 * (1 - k)), gesto="pillo", guino=t > c.fin(1) - .3)
        base(im, 270); rotulo_(im, "HAIGH", t, h, 24, tam=24); return im
    son(c.ini(1), "zas", .7); [son(c.ini(1) + .3 + k * .35, "cuerda", .6) for k in range(6)]; son(q(1, "El alambre"), "cajon", .7); son(q(1, "Lloyd"), "golpe", .9)

    def cinta(t, im=None): im = doble(fabrica12(t), 40, 40); return im

    def revisan(t):
        a, b = ep(124, "El bueno") - .1, ep(124, "El malo") - .1; im = cinta(t); u = t - c.ini(2)
        if t < a: [pega(im, G_(rollo12(k % 3 == 2), 1.4), int((k * 120 + u * 56) % 480) - 130, 134) for k in range(4)]; mira_(im, G_(lupa(), 3), 112 + 14 * math.sin(t * 3), 170); bustov(im, "ing0", 112, t, y=190 - 40, gesto="firme", mira=-1) if False else None; rotulo_(im, "REVISIÓN", t, c.ini(2) + .1, 34, tam=24); return im
        if t < b: k = sale(t - a, .4); mira_(im, G_(rollo12(False, "feliz"), 2.0), int(108 - 200 * (1 - k)), 164); pone(im, G_(cert12(), 1.5), t, a + .6, 108, 72); [destello(im, x, y, t + x) for x, y in ((24, 130), (192, 150), (180, 226))]; return im
        k = cl((t - b - .25) / .6); [pega(im, rollo12(True, "malo" if j in (0, 4) else None), 76 + (j % 3) * 46 - 20 * (j // 3), 226 - 50 * (j // 3)) for j in range(5)]; pega(im, gira(G_(rollo12(True, "malo"), 1.3), -300 * k), int(-20 + 130 * k), int(120 - 90 * 4 * k * (1 - k) - 10 * k)); rotulo_(im, "AL MONTÓN", t, b, 34, "red", "white", tam=16); return im

    def carro(t):
        b, e = ep(125, "Pero no va") - .1, ep(125, "Entra en") - .1; u = c.ep(3, t); im = E.s_carro(u)
        if t < e: x = int(-180 + 230 * cl((u - E.ini(125)) / (E.cuando(125, "Pero no va") - .1 - E.ini(125) + .4)) + (150 * (t - b - .4) if t > b + .4 else 0)); im = doble(im, 2 * x + 120, espejo=False); rotulo_(im, "AL PUENTE", t, c.ini(3) + .6, 40, tam=16); t > b and cruz(im, 108, 50, int(34 * sale(t - b, .2)), 9); return im
        return doble(im, 130, espejo=False)

    def cambio(t): b = ep(126, "y cargan") + .4; im = doble(E.s_cambio(c.ep(4, t)), 304 if t < b else min(552, 304 + 420 * (t - b)), espejo=False); rotulo_(im, "CAMBIAZO", t, c.ini(4) + .2, 30, "red", "white", tam=24); return im

    def dos(t):
        a, b, g = ep(127, "¿Y el bueno") - .1, ep(127, "A pasar") - .1, ep(127, "con su") - .1
        if t < a: im = doble(E.rio12(t, "alba", True), 260); u = cl((t - c.ini(5)) / 1.4); pega(im, G_(carro12(int(t * 8) % 4, True), 1.3), int(-250 + 230 * u), 164); pone(im, G_(cert12(), 1.5), t, g, 108, 80); return im
        im = cinta(t); k = sale(t - a, .9); mira_(im, G_(rollo12(False, "feliz" if t < b else "cansado"), 2.2), int(-90 + 198 * k), 158); rotulo_(im, "OTRA VEZ", t, b, 34, tam=24); return im

    def alumno(t):
        b = ep(128, "El mejor") - .1; im = rayosv(t, "sky", "blue"); n = min(6, 1 + int((t - c.ini(6)) / .36)); mira_(im, G_(rollo12(False, "cansado"), 2.0), 108, 172); L = ((52, 52), (164, 60), (46, 252), (170, 246), (40, 108), (180, 118))
        for j in range(n):
            if t < b or j < 4: sella(im, "APTO", t, c.ini(6) + j * .36, *L[j], ("green", "blue", "wine")[j % 3], (-8, 7, 5, -7, 9, -5)[j], 16)
        if t > b: im = rayosv(t, "sky", "blue"); mira_(im, G_(rollo12(False, "cansado"), 2.0), 108, 180); s = capa(56, 40); birrete12(s, 28, 14); mira_(im, amplia(s, 2), 108, 100 - int(160 * (1 - cl((t - b) / .3)))); rotulo_(im, "EL PRIMERO", t, b + .2, 20, tam=16); rotulo_(im, "DE LA CLASE", t, b + .45, 262, tam=16, dy=60)
        return im

    @lru_cache(None)
    def miniv(m): return G_(rollo12(bool(m), None, 26), .3)

    def rollos(im, n, malos=0, marca=False):
        O = E._orden(); d = lapiz(im)
        for j in range(n): x, y = 6 + (j % 8) * 26, 16 + (j // 8) * 24; pega(im, miniv(1 if O[j] < malos else 0), x, y); marca and O[j] >= 75 and d.rectangle((x - 2, y - 1, x + 24, y + 23), outline=C["gold"], width=2)

    def valla(t):
        b = ep(129, "Miraron") - .1; k = sale(t - c.ini(7) - .2, .5) if t > c.ini(7) + .2 else 0
        if t < b:
            im = doble(E.nave12(), 130); pega(im, G_(carro12(int(t * 7) % 4), 1.1), int(-10 + 34 * (t - c.ini(7))), 104); [bustov(im, w, x, t + j * .6, y=int(140 + 130 * (1 - k)) + (5 if int(t * 1.4 + j * .5) % 3 == 0 else 0), gesto="firme", mira=1 if int(t) % 2 else -1) for j, (w, x) in enumerate((("ing0", -30), ("ing2", 126), ("ing1", 48)))]
            v = capa(W, H); valla12(v, 0); v = amplia(v, 2).crop((0, 0, VW, 176)); pega(im, v, 0, 222); return im
        im = Image.new("RGBA", (VW, VH), C["choco"]); n = int(80 * cl((t - b) / 1.2)); rollos(im, n); mira_(im, placa(f"{n} ROLLOS", "ink", "gold", t=16), 108, 274); return im

    def cinco(t): u = cl((t - c.ini(8) - .1) / .6); im = Image.new("RGBA", (VW, VH), C["choco"]); rollos(im, 80, int(75 * u), u >= 1); u >= 1 and salta(im, placa("BUENOS: 5", "white", "red", t=16), t, c.ini(8) + .7, 108, 274); return im

    def tejido(t): b = ep(131, "Y de ahí") - .1; im = Image.new("RGBA", (VW, VH), C["ink"]); u = cl((t - c.ini(9)) / 1.6); mira_(im, G_(cable12(round(.24 * u, 2)), 1.28), 108, 158); salta(im, placa("NO SALE", "white", "red", t=24), t, b, 108, 270); return im

    def aguanta(t):
        a, b, e = q(10, "Sí") - .1, q(10, "Los cables") - .1, q(10, "Con el") - .1; im = torre(t); n = 6 if t < e + .7 else 5; n = 5 if e + .3 < t < e + .7 and int(t * 16) % 2 else n
        if t < b: t > a and (salta(im, placa("SÍ", "white", "green", t=48) if False else placa("AGUANTA", "white", "green", t=24), t, a, 108, 40), visto(im, 108, 170, 40, 14)); return im
        rotulo_(im, "RESISTENCIA", t, b, 26, "cream", tam=16); pone(im, G_(barras12(n), .98), t, b, 108, 90); mira_(im, placa("x " + str(n), "ink", "mint" if n == 6 else "gold", t=32), 108, 150); t > e + .8 and rotulo_(im, "DESDE 1883", t, e + .8, 240, "green", "white", dy=60, tam=16); return im
    son(q(10, "Sí"), "brillo", 1.0); [son(q(10, "seis") + k * .08, "tic", .8) for k in range(6)]; son(q(10, "malo") + .1, "caida", .8)

    def fin_(t):
        a, b = q(11, "Pero por") - .1, q(11, "Está en") - .1
        if t > b: return final_(c, 11, t)
        im = doble(E.patio12(), 260, 60); s = capa(W, H); E.rocas12(s, 250, 192); pega(im, amplia(s, 2), -360, -90); E.pica(im, 84, 296, t, "presoh", 2.2); rotulo_(im, "A LA CÁRCEL" if t < a else "POR OTRA COSA", t, q(11, "Acabó") - .1 if t < a else a, 34, "red" if t < a else "gold", "white" if t < a else "ink", tam=16 if t < a else 8 if False else 16) if t < a else rotulo_(im, "POR OTRA", t, a, 34, tam=24); return im
    son(q(11, "Acabó"), "cerrojo", 1.1); [son(q(11, "Acabó") + .5 + k / 1.1, "golpe", .4) for k in range(3)]; son(q(11, "Pero por"), "pop", .8); son(q(11, "Está en"), "zas", .7)

    c.monta([(0, 0, gancho, 318), (1, 0, presenta, 316), (2, 0, revisan, 324), (3, 0, carro, 326), (4, 0, cambio, 326), (5, 0, dos, 326), (6, 0, alumno, 318), (7, 0, valla, 320), (8, 0, cinco, 320), (9, 0, tejido, 324), (10, 0, aguanta, 318), (11, 0, fin_, 318)])
    return c, S, "maquina"


# ============ 3. EL BARBERO ============
def barbero_():
    c = Corto(M, ["Un barbero compró el puente de Brooklyn. Y después, compró diez mil barbas.", "Nueva York, 1913. Se llama Karl Hoopes, y ha pagado quinientos dólares. Así que se va para allá, a dar órdenes.", 102, 103, 104, 105, 106, 107, 108, 109, "¿Y alguien compró el puente de verdad?", "Está en el vídeo completo."], {0: .35, 1: .3, 9: .4, 10: .25})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c); b0 = q(0, "Y después") - .1

    @lru_cache(None)
    def barberiav(x=60): return doble(barberia12(), x, 0)

    def tropa(im, t, y0=140):
        for f in range(4):
            k = 1.3 + .25 * f; p = int(34 + 7 * f); y = y0 + 44 * f + 40; [E.fig(im, jabonito((j + f) % 3), -60 + p * j + (t * 30) % (p * 3) - p, y, k=k) for j in range(VW // p + 6)]

    def gancho(t):
        if t < b0: im = rayosv(t, "gold", "orange"); pega(im, G_(puente_lado(430, 132), .5), 0, 30) if False else None; mira_(im, puente_lado(214, 84), 108, 74); bustov(im, "karl", 48, t, y=140, gesto="pillo"); base(im, 270); g = q(0, "el puente") - .1; t > g and salta(im, gira(placa("ES MÍO", "white", "red", t=24), 6), t, g, 108, 264); return im
        im = rayosv(t, "sky", "blue"); tropa(im, t, 120); im = base(im, 290, "ink", "coal", "slate"); rotulo_(im, "10.000", t, b0, 20, tam=32); rotulo_(im, "BARBAS", t, q(0, "barbas") - .1, 70, "cream", tam=24); return im
    son(.03, "pop", .9); son(q(0, "el puente"), "golpe", .9); son(b0 + .05, "zas", .9); son(q(0, "diez"), "campana", .7); [son(b0 + .1 + k * .2, "paso", .5) for k in range(9)]

    def presenta(t):
        a, b, e = q(1, "Se llama") - .1, q(1, "y ha pagado") - .1, q(1, "Así que") - .1; g = q(1, "quinientos") - .1
        if t < e:
            im = barberiav().copy(); poste12(im, 24, 96, t, 100); poste12(im, 178, 96, t, 100); bustov(im, "karl", 48, t, y=140, gesto="normal" if t < b else "pillo", mira=0 if t < b else 1 if int(t * 1.5) % 2 else 0); base(im, 270, "cream", "ice", "white")
            if t < a: rotulo_(im, "1913", t, c.ini(1), 26, tam=32)
            elif t < b: rotulo_(im, "KARL", t, a, 26, tam=32)
            else: pone(im, G_(escritura12(), .8), t, b, 108, 64); pone(im, etiq12("500 $", "red", 16), t, g, 152, 250)
            return im
        im = torre(t); u = t - e; pega(im, G_(carro12(int(t * 8) % 4, False, True), 1.0), int(-190 + 66 * u), 178); f = int(t * 1.1) % 2; E.fig(im, "karl", 128, 292, "senala" if int(t * 2.2) % 2 else "viva", 0, f == 1, k=2.2); dice(im, 24, 34, ("¡TÚ, POR", "ALLÍ!") if f else ("¡DESPACIO!",), 100, t=16); return im
    son(c.ini(1), "zas", .6); son(q(1, "Se llama"), "pop", .7); son(q(1, "y ha pagado"), "papel", .9); son(q(1, "quinientos"), "moneda", 1.1); son(q(1, "Así que"), "silbato", .9); son(q(1, "a dar"), "silbato", .8)

    def crono(t): v = min(2.9, max(0, (t - c.ini(2)) * 1.25)); im = torre(t); mira_(im, G_(crono12(round(v / 3 * 40)), 1.5), 108, 186); E.rotulin(im, 108, 18, 176, "AL MANDO", f"{v:.1f} s".replace(".", ","), "gold" if v < 2.9 else "red", 32); return im

    def llega(t):
        k = sale(t - c.ini(3), .5); im = torre(t); bustov(im, "karl", -14, t, y=140, gesto="pillo" if k < .7 else "susto", mira=0 if k < .7 else 1); bustov(im, POL, int(112 + 150 * (1 - k)), t, y=138, gesto="firme", mira=-1)
        if k > .9: d = lapiz(im); d.line([(136, 250), (96, 236)], fill=C["ink"], width=19); d.line([(138, 250), (96, 236)], fill=C["navy"], width=15); d.ellipse((72, 224, 100, 246), fill=C["skin"], outline=C["ink"])
        base(im, 270); rotulo_(im, "SE ACABÓ", t, c.ini(3) + .7, 34, "red", "white", tam=24); return im

    def negocios(t):
        b = ep(104, "Y le venden") - .1; im = doble(E._calle12(), 200, 40)
        if t < b: bustov(im, "karlb", 48, t, y=140, gesto="firme"); base(im, 270); rotulo_(im, "HOMBRE DE", t, c.ini(4) + .3, 26, tam=16); rotulo_(im, "NEGOCIOS", t, c.ini(4) + .55, 56, tam=24); return im
        k = sale(t - b, .4); bustov(im, "karlb", -18, t, y=140, gesto="pillo", mira=1); bustov(im, "vend0", int(116 + 150 * (1 - k)), t, y=140, gesto="pillo", mira=-1); base(im, 270); pone(im, amplia(maletin(), 1), t, b + .4, 108, 248); return im

    def exclusiva(t):
        b, e = ep(105, "Diez mil") - .1, ep(105, "Todos los") - .1
        if t < b: im = barberiav(300).copy(); [bustov(im, JAB(k), x, t + k * .7, y=y, gesto="firme" if k == 1 else "normal") for k, x, y in ((0, -30, 118), (2, 126, 118), (1, 48, 140))]; base(im, 270); rotulo_(im, "EXCLUSIVA", t, c.ini(5) + .2, 26, "blue", "white", tam=16); rotulo_(im, "POLICÍA DE N. Y.", t, c.ini(5) + .4, 56, "cream"); return im
        im = barberiav(300).copy(); tropa(im, t, 126); im = base(im, 294, "ink", "coal", "slate"); E.rotulin(im, 108, 14, 200, "BARBAS" if t < e else "BARBAS AL DÍA", "10.000", "gold", 32); return im

    def cuenta(t):
        a, b, g, e = ep(106, "A diez") - .1, ep(106, "y sin dormir") - .1, ep(106, "Karl tarda") - .1, ep(106, "sesenta") - .1; im = pizarrav().copy(); t > a - .5 and grande(im, 24, "10.000", 32, "white"); t > a - .5 and grande(im, 62, "BARBAS", 16, "white"); t > a and grande(im, 88, "x 10 MINUTOS", 16, "gold"); t > b and t < g and grande(im, 126, "SIN DORMIR", 16, "blush")
        if t > g: lapiz(im).line((20, 114, 196, 114), fill=C["white"], width=2); grande(im, 126, "1.667 HORAS", 16, "white")
        t > e and salta(im, placa("69 DÍAS", "white", "red", t=24), t, e, 108, 184); t > e and grande(im, 214, "(CUENTA NUESTRA)", 8, "mint")
        if t > b: E.fig(im, "karl", 108 if t < g else 34, 304, "pie", k=1.5 if t >= g else 1.9) if t < g else None
        return im

    def undia(t): u = cl((t - c.ini(7)) / 1.3); im = barberiav().copy(); s = amplia(calendario("DÍA", str(1 + int(68 * u)), 56), 2); mira_(im, s, 108, 70); bustov(im, "guar3" if u < .5 else "guar2", 112, t, y=140, gesto="normal" if u < .5 else "firme", mira=-1); bustov(im, "karl", -14, t, y=146, gesto="pena", mira=1); base(im, 270, "cream", "ice", "white"); return im

    def alaska(t):
        b, e = ep(108, "Y otro") - .1, ep(108, "Falsa") - .1; im = tinte(doble(E._calle12(), 200, 40), "ink", .4); pone(im, gira(prensa8(("15.000", "BARBAS"), 150, 110, "ALASKA"), 4), t, c.ini(8) + .1, 92, 76)
        if t > b: pone(im, gira(prensa8(("Y UNA NOVIA", "RICA"), 150, 110, "OTRO DIARIO"), -3), t, b, 126, 186); pone(im, E.mini("novia12", 74), t, b + .3, 150, 240)
        sella(im, "FALSA", t, e, 92, 250, "red", 10, 24); return im

    def verdad(t):
        b = ep(109, "Pero cada") - .1; im = rayosv(t, "sky", "blue")
        if t < b: bustov(im, "anfitrion", 48, t, c.boca(9, t), y=140, gesto="pillo"); base(im, 270); texto(im, 108, 40, "¿?", 48, "gold", centro=True, sombra="ink"); return im
        n = min(4, int((t - b) / .55)); [mira_(im, G_(prensa8(("EL PUENTE", "DE KARL"), 120, 92, "EL DIARIO"), .5 + .3 * k), 34 + 20 * k, 40 + 36 * k) for k in range(n + 1)]; return im

    def quien(t): im = encuadra(corcho12(), 60, 50); mira_(im, G_(foto12("comp0", interr=True), 1.5), 108, 150); rotulo_(im, "¿QUIÉN?", t, c.ini(10) + .1, 24, tam=24); return im
    son(c.ini(10), "zas", .6); son(c.ini(10) + .1, "papel", .8); son(q(10, "de verdad"), "bip", .7)

    c.monta([(0, 0, gancho, 322), (1, 0, presenta, 318), (2, 0, crono, 322), (3, 0, llega, 316), (4, 0, negocios, 316), (5, 0, exclusiva, 322), (6, 0, cuenta, 330), (7, 0, undia, 316), (8, 0, alaska, 326), (9, 0, verdad, 318), (10, 0, quien, 318), (11, 0, lambda t: final_(c, 11, t), 312)])
    return c, S, "rag"


CORTOS = dict(abrigo=abrigo_, alambre=alambre_, barbero=barbero_)


if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
