"""Shorts del episodio 13 (1080x1920): pregunta, jurado y casa.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep13_cortos.py pregunta --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep13 as E
from vertical import *
from iowa import *
from iowa import _stetson
import vertical

M = E.M; G_, mira_ = E.G_, E.mira_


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


def pone(im, sp, t, a, x, y, d=.3, dy=60): t >= a and mira_(im, sp, x, y + dy * (1 - sale(t - a, d)))


def rotulin(im, *a): E.rotulin(im, *a)


def sala(t, x=276): return doble(interrog13(), x, 10, False)


def tribu(x=100): return doble(tribunal(), x, 10, False)


def baranda(im, y=270): return pega(im, banquillo13(4, 230, VH - y + 4), -7, y)


def cola_(tipo, t, x, izq=False, n=9, granero=True):
    """La gente que espera, delante del maizal."""
    im = maiz(t, tipo, granero, False, True); E.gente13(im, t, 374, 176, n + 6, 26, izq=izq, k=1.4, bote=1); return doble(im, x, 20, False)


# ============ 1. LA PREGUNTA ============
def pregunta_():
    c = Corto(M, ["Setenta mil personas pagaban para cobrar la herencia de un pirata. Y un día, alguien preguntó dónde estaba.", "El que cobraba se llama Oscar Hartzell. Según él, son veintidós mil quinientos millones de dólares.", 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, "¿Y dónde estaba? Pues tenía dirección. Y jardín.", "Está en el vídeo completo."], {0: .35, 1: .3, 11: .45, 12: .25})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c); f0 = q(0, "Y un día") - .1

    def gancho(t):
        if t < f0: im = cola_("dia", t, 200); rotulo_(im, "70.000", t, -.3, 22, tam=32); rotulo_(im, "PERSONAS", t, -.3, 70, "ink", "white", tam=16); t > q(0, "pagaban") - .1 and vuelan(im, billete8(44, 22), t, q(0, "pagaban") - .1, (108, 210), (108, 96), 9, .28, 30, .7); return im
        im = rayosv(t, "wine", "red"); a = q(0, "dónde") - .1; bustov(im, HA(4), 48, t, y=140, gesto="normal" if t < a else "susto", mira=0 if t > a else 1 if int(t * 2) % 2 else -1); base(im, 270); t > a and (rotulo_(im, "¿DÓNDE", t, a, 14, tam=32), rotulo_(im, "ESTÁ?", t, a + .15, 58, tam=32)); return im
    son(.03, "campana", .7); [son(q(0, "pagaban") + .28 * k, "moneda", .6) for k in range(7)]; son(f0 + .05, "zas", .8); son(q(0, "dónde"), "golpe", 1.1)

    def presenta(t):
        a, b = q(1, "Oscar") - .1, q(1, "Según") - .1; im = doble(E._pisolujo(), 40, 20, False); bustov(im, HA(4), 48, t, y=140, gesto="pillo", guino=b - .5 < t < b - .1); base(im, 270)
        if t < b: rotulo_(im, "OSCAR", t, a, 16, tam=24); rotulo_(im, "HARTZELL", t, a + .2, 50, tam=24)
        else: k = cl((t - b - .2) / 1.6); rotulin(im, 108, 14, 190, "MILLONES DE $", E.miles(22500 * k), "gold", 24); [pega(im, moneda(7, math.cos(t * 5 + j)), 4 + (j * 53) % 200, 60 + (j * 47 + (t - b) * 130) % 220) for j in range(12) if not 40 < 4 + (j * 53) % 200 < 160]
        return im
    son(c.ini(1), "zas", .6); son(q(1, "Oscar"), "pop", .8); son(q(1, "Según"), "brillo", .7); [son(q(1, "Según") + .3 + .17 * k, "moneda", .5) for k in range(9)]

    def londres_(t): im = londres(t, tipo="noche").copy(); lluvia(im, t, 90); im = doble(im, 300, 10, False); rotulo_(im, "LONDRES", t, c.ini(2), 26, tam=24); rotulo_(im, "DICIEMBRE DE 1932", t, ep(83, "diciembre") - .1, 62, "ink", "white"); return im

    def duo(t, gi="firme", go="normal", mi=1, mo=-1, k=1.0): im = sala(t, 276); bustov(im, "in13", int(-34 - 130 * (1 - k)), t, y=136, gesto=gi, mira=mi); bustov(im, HA(4), 124, t, y=136, gesto=go, mira=mo); mira_(im, gato13(int(3 * math.sin(t * 2))), 92, 246); base(im, 270, "choco", "ink", "brown"); return im

    def inspector(t): b = ep(84, "y le hace") - .1; im = duo(t, k=sale(t - c.ini(3), .5)); t > b and texto(im, 108, 40 + 5 * math.sin(t * 4), "?", 48, "gold", centro=True, sombra="ink"); return im

    def donde(t): im = sala(t); bustov(im, "in13", 48, t, c.boca(4, t), y=140, gesto="firme"); base(im, 270, "choco", "ink", "brown"); return im

    def manos(t):
        b, g = ep(86, "«Así") - .1, ep(86, "Está por") - .1; im = sala(t); u = int((t - g) * 2.2) % 3 if t > g else -1; A = 9 * math.sin(t * 8) if t < b else 4 * math.sin(t * 6)
        P1 = [(52, 330), (22, 250), ((52, 216) if u == 0 else (28, 150 + A))]; P2 = [(166, 330), (194, 250), ((186, 60) if u == 1 else (128, 52) if u == 2 else (190, 150 - A))]
        brazo13(im, P1); bustov(im, HA(4), 48, t, c.boca(5, t) if t > b else 0, y=140, gesto="normal" if t < g else "pillo", mira=0 if t < g else (-1, 1, 0)[u]); brazo13(im, P2); im = base(im, 290, "choco", "ink", "brown"); mira_(im, gato13(int(3 * math.sin(t * 2))), 24, 266)
        if u >= 0: x, y = ((28, 216), (186, 26), (92, 30))[u]; texto(im, x, y, "¿?", 24, "gold", centro=True, sombra="ink")
        return im

    def yadeberia(t):
        b = ep(87, "ya debería") - .1; im = sala(t)
        if t < b: k = sale(t - c.ini(6) - .1, .4); bustov(im, "in13", -30, t, c.boca(6, t), y=140, gesto="firme", mira=1); mira_(im, gato13(int(3 * math.sin(t * 2)), True), 164, 246 - 60 * k); base(im, 270, "choco", "ink", "brown"); k > .5 and brazo13(im, [(100, 330), (150, 290), (164, 232)], "slate", "coal"); return im
        bustov(im, "in13", 48, t, c.boca(6, t), y=140, gesto="firme"); base(im, 270, "choco", "ink", "brown"); return im

    def ojala(t): im = sala(t); bustov(im, HA(4), 48, t, c.boca(7, t), y=140, gesto="pena"); base(im, 270, "choco", "ink", "brown"); return im

    def cinco(t):
        b = ep(89, "cinco mil") - .1; im = sala(t); bustov(im, HA(4), 48, t, c.boca(8, t), y=140, gesto="pillo"); base(im, 270, "choco", "ink", "brown")
        if t > b: rotulo_(im, "5.000 $", t, b, 30, tam=24); [mira_(im, G_(fajo(5), 1.2), 30 + 39 * k, 262) for k in range(min(5, 1 + int((t - b) * 8)))]
        return im

    def diez(t):
        b = ep(90, "Y no sabe") - .1; im = duo(t, "pena" if t > b else "firme", "pillo", mi=0 if t > b else 1); rotulo_(im, "10 AÑOS", t, c.ini(9) + .1, 22, tam=24); rotulo_(im, "COBRANDO", t, c.ini(9) + .3, 58, "ink", "white", tam=16); pone(im, G_(cuaderno6((("¿DÓNDE?", "red"), ("NO SABE", "ink")), "NOTAS", 100, 84, "blue"), 1.2), t, b, 108, 262); return im

    def pub_(t):
        a, g = ep(91, "a un conocido") - .1, ep(91, "«Esto") - .1; im = doble(pub13(), 276, 10, False); bustov(im, "tab13", 48, t, y=76, gesto="normal" if t < g + .4 else "susto", mira=0 if t < g else 1); lapiz(im).rectangle((0, 212, VW, VH), fill=C["choco"]); bustov(im, "cono", -36, t, y=140, gesto="normal" if t < g else "susto", mira=1); bustov(im, HA(2), 128, t, c.boca(10, t) if t > g else 0, y=140, gesto="normal", mira=-1); base(im, 270, "wine", "choco", "tan"); [mira_(im, G_(pinta13(n), 1.3), x, 262) for x, n in ((62, .8), (118, .5))]
        t < a and (rotulo_(im, "2 AÑOS Y MEDIO", t, c.ini(10), 18, tam=16), rotulo_(im, "ANTES", t, c.ini(10) + .2, 44, "ink", "white", tam=16)); t > g and (rotulo_(im, "ES UN", t, g + .2, 14, "red", "white", tam=16), rotulo_(im, "TIMO", t, ep(91, "timo") - .1, 38, "red", "white", tam=32)); return im

    def leyenda(t): im = tinte(doble(pub13(), 276, 10, False), "ink", .35); bustov(im, HA(2), 48, t, c.boca(11, t), y=140, gesto="pillo"); base(im, 270, "wine", "choco", "tan"); return im

    def tenia(t):
        a, b = q(12, "Pues") - .1, q(12, "Y jardín") - .1; im = doble(buckland13(t, "noche", t > a), 268 + int(5 * (t - c.ini(12))), 30, False); [destello(im, x, y, t + x) for x, y in ((14, 60), (200, 84), (26, 110))]
        t < a and texto(im, 108, 40, "¿DÓNDE?", 24, "gold", centro=True, sombra="ink"); t > a and rotulo_(im, "DIRECCIÓN", t, q(12, "dirección") - .1, 34, tam=16); t > b and rotulo_(im, "Y JARDÍN", t, b, 64, "green", "white", tam=24); return im
    son(c.ini(12), "campana", .5); son(q(12, "Pues") + .05, "foco", .8); son(q(12, "dirección"), "golpe", .8); son(q(12, "Y jardín"), "brillo", .8)

    c.monta([(0, 0, gancho, 322), (1, 0, presenta, 318), (2, 0, londres_, 318), (3, 0, inspector, 318), (4, 0, donde, 316), (5, 0, manos, 320), (6, 0, yadeberia, 318), (7, 0, ojala, 316), (8, 0, cinco, 318), (9, 0, diez, 326), (10, 0, pub_, 318), (11, 0, leyenda, 316), (12, 0, tenia, 322), (13, 0, lambda t: final_(c, 13, t), 312)])
    return c, S, "noir"


# ============ 2. EL JURADO ============
def jurado_():
    c = Corto(M, ["Iowa, 1933. Este abogado está a punto de meter la pata. Delante de todo el mundo.", "Defiende a Oscar Hartzell. Miles de personas le han pagado por la herencia de un pirata. Y siguen de su parte.", 105, 106, 107, 108, 109, 110, 111, (113, None, "Otro"), "¿Y los que habían pagado? Siguieron pagando.", "Está en el vídeo completo."], {0: .35, 1: .3, 9: .45, 10: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b = q(0, "Este") - .1, q(0, "meter") - .1; im = tribu(); bustov(im, "aboh", 48, t, habla(t, 0, q(0, "meter")), y=142 + round(2 * math.sin(t * 4)), gesto="pillo", mira=(0, 1, 0, -1)[int(t * 1.6) % 4], guino=t > c.fin(0) - .3); baranda(im)
        if t < b: rotulo_(im, "IOWA", t, -.3, 18, tam=32); rotulo_(im, "1933", t, -.2, 62, "ink", "white", tam=24); t > a and flecha(im, 108, 94 + 4 * math.sin(t * 9), 108, 118 + 4 * math.sin(t * 9), "red", 6); return im
        rotulo_(im, "METER", t, b, 18, "red", "white", tam=24); rotulo_(im, "LA PATA", t, b + .25, 52, "red", "white", tam=24); u = cl((t - b - .1) / .6); mira_(im, gira(contorno(G_(E.zapato_(), 1.6), "gold"), -20 + 20 * u), 250 - 100 * u, 230 - 60 * math.sin(u * math.pi) + 20 * u); return im
    son(.03, "maza", .9); son(q(0, "Este"), "pop", .7); son(q(0, "meter"), "zas", .8); son(q(0, "meter") + .6, "chapuzon", .8)

    def defiende(t):
        a, b, g = q(1, "Oscar") - .1, q(1, "Miles") - .1, q(1, "Y siguen") - .1
        if t < b: im = tribu(); bustov(im, "aboh", -30, t, y=140, gesto="pillo", mira=1); bustov(im, HA(5), int(122 + 150 * (1 - sale(t - a, .4))), t, y=140, gesto="normal", mira=-1); baranda(im); rotulo_(im, "OSCAR", t, a, 14, tam=24); rotulo_(im, "HARTZELL", t, a + .2, 48, tam=24); return im
        im = cola_("tarde", t, 220); rotulo_(im, "HERENCIA", t, q(1, "herencia") - .1, 18, tam=24); rotulo_(im, "DE UN PIRATA", t, q(1, "herencia") + .2, 52, "ink", "white", tam=16); u = cl((t - b) / (g - b)); mira_(im, G_(cubo13(min(4, int(u * 5))), 1.6), 20 + 176 * u, 226 - 14 * abs(math.sin(u * 20))); t > g and [mira_(im, E.corazon13(), x, 110 + 6 * math.sin(t * 5 + x)) for x in (50, 110, 170)]; return im
    son(c.ini(1), "zas", .5); son(q(1, "Oscar"), "golpe", .8); [son(q(1, "Miles") + .35 * k, "moneda", .7) for k in range(9)]; son(q(1, "Y siguen"), "brillo", .7)

    def vitorean(t):
        b = ep(105, "se quitan") - .1; im = banco_pt("dia", "JUZGADO").copy(); u = cl((t - c.ini(2)) / 1.9); E.osc(im, 5, 270 - 76 * u, 176, "anda" if u < 1 else "viva" if t > b else "pie", int(t * 7), True, k=1.6); im = doble(im, 276, 20, False)
        v = capa(W, H); publico13(v, t, 130, 7, 0, t > b, 4 if t > b else 0); v = G_(v, 1.4); pega(im, v, -150, 76)
        if t > b: r = random.Random(1); d = lapiz(im); [d.rectangle((x, (y + t * v_) % 300, x + 5, (y + t * v_) % 300 + 4), fill=C[q_]) for x, y, v_, q_ in ((r.randrange(VW), r.randrange(300), r.uniform(60, 120), r.choice(("red", "gold", "mint", "sky", "white"))) for _ in range(34))]; rotulo_(im, "¡VIVA!", t, ep(105, "y lo vitorean") - .1, 22, tam=32)
        return im

    J3 = ("gra0", "gr2", "gra1")

    def candidatos(t):
        b, e = ep(106, "Y dos") - .1, ep(106, "Fuera") - .1; im = tribu(140); u = t - e
        for k, w in enumerate(J3):
            x = (-40, 48, 136)[k]; fuera = k != 1
            if fuera and u > 0: mira_(im, G_(muelle13(max(10, int(80 * min(1, u * 5) * (1 + .2 * math.cos(u * 22) * math.exp(-u * 3))))), 1.2), x + 60, 230)
            y = 126 - (600 * u if fuera and u > 0 else 0); y > -150 and bustov(im, w, x, t + k, y=int(y), gesto="susto" if fuera and u > 0 else "normal")
        baranda(im, 260); t < b and rotulo_(im, "EL JURADO", t, c.ini(3), 28, tam=16)
        if b < t < e: [pone(im, G_(recibo13(), .5), t, ep(106, "han puesto") - .1, x, 254) for x in (34, 182)]
        t > e and salta(im, placa("FUERA", "white", "red", t=32), t, e, 108, 50); return im

    def juez(t, n=None, k=4, g="firme"): im = tribu(276); bustov(im, "juz13", 48, t, c.boca(k, t) if n else 0, y=110, gesto=g); base(im, 244, "brown", "choco", "tan"); return im

    def prejuicios(t):
        b = ep(107, "«Pues") - .1
        if t < b: im = juez(t); rotulo_(im, "¿PREJUICIOS?", t, ep(107, "sin prejuicios") - .3, 30, tam=16); return im
        e = c.fin(4) - .35; im = tribu(200); bustov(im, "jurx", 48, t, c.boca(4, t) if t < e else 0, y=140, gesto="firme" if t < e else "susto"); baranda(im); t > e - .5 and dice(im, 78, 26, ("UN...",), 40, t=24); return im

    def nohace(t): im = tribu(276); bustov(im, "juz13", 36, t, c.boca(5, t), y=110, gesto="susto"); brazo13(im, [(128, 240), (182, 160 + 5 * math.sin(t * 9))], "coal", "ink"); base(im, 244, "brown", "choco", "tan"); t < ep(108, "le corta") and rotulo_(im, "¡CHSSS!", t, c.ini(5), 26, "red", "white", tam=24); return im

    def abogado(t):
        b, e = ep(109, "El suyo") - .1, ep(109, "Y le pide") - .1; im = tribu(180)
        if t < e: k = sale(t - c.ini(6), .4); bustov(im, "aboh", int(-28 - 140 * (1 - k)), t, y=140, gesto="pillo", mira=1); bustov(im, HA(5), 122, t, y=140, gesto="normal" if t < b else "susto", mira=-1); baranda(im); t > b and (rotulo_(im, "EL SUYO", t, b, 26, "red", "white", tam=24), flecha(im, 60, 70, 40, 104, "red", 6)); return im
        bustov(im, "aboh", -34, t, y=140, gesto="pillo", mira=1); bustov(im, "jurx", 130, t, y=140, gesto="normal", mira=-1); baranda(im); k = sale(t - e - .1, .4); mira_(im, G_(micro13(), 1.1), 46 + 62 * k, 226); rotulo_(im, "TERMINA", t, ep(109, "que termine") - .1, 30, tam=24); return im

    def maldito(t): im = tribu(276); bustov(im, "jurx", 48, t, c.boca(7, t), y=132, gesto="firme"); baranda(im); mira_(im, G_(micro13(), 1.2), 108, 304); rotulo_(im, "UN MALDITO", t, c.ini(7), 20, "red", "white", tam=16); rotulo_(im, "TIMO", t, ep(110, "timo") - .1, 46, "red", "white", tam=32); return im

    def fuera_(t):
        im = tribu(180); u = max(0, t - c.ini(8) - .12); y = 140 - 620 * u; u and mira_(im, G_(muelle13(max(10, int(80 * min(1, u * 5)))), 1.3), 176, 234); y > -170 and bustov(im, "jurx", 118, t, y=int(y), gesto="susto"); bustov(im, "aboh", -30, t, y=140, gesto="susto", ojos=0); baranda(im); return im

    def diez(t): im = juez(t, k=9); k = 1 - rebote(t - c.ini(9), .35); mira_(im, G_(maza(40 * k), 1.3), 170, 222); salta(im, placa("10 AÑOS", "white", "red", t=24), t, c.ini(9) + .2, 108, 40); return E.tiembla(im, t, c.ini(9) + .18, 6)

    def siguieron(t):
        a = q(10, "Siguieron") - .1; im = cola_("noche", t, 220, granero=False)
        if t < a: texto(im, 108, 36, "¿?", 48, "gold", centro=True, sombra="ink"); return im
        u = cl((t - a) / 1.4); mira_(im, G_(cubo13(min(4, int(1 + u * 4))), 1.6), 20 + 176 * u, 226 - 14 * abs(math.sin(u * 14))); rotulo_(im, "SIGUIERON", t, a, 26, tam=16); rotulo_(im, "PAGANDO", t, a + .3, 52, tam=24); return im
    son(c.ini(10), "zas", .5); [son(q(10, "Siguieron") + .22 * k, "moneda", .8) for k in range(6)]

    c.monta([(0, 0, gancho, 320), (1, 0, defiende, 322), (2, 0, vitorean, 326), (3, 0, candidatos, 320), (4, 0, prejuicios, 318), (5, 0, nohace, 318), (6, 0, abogado, 318), (7, 0, maldito, 326), (8, 0, fuera_, 318), (9, 0, diez, 316), (10, 0, siguieron, 322), (11, 0, lambda t: final_(c, 11, t), 312)])
    return c, S, "fuga"


# ============ 3. LA CASA ============
def casa_():
    c = Corto(M, ["La herencia del pirata Drake tenía dirección. Y jardín.", "En 1596, Drake deja un testamento. Lo hace para que no haya ninguna discusión.", 139, 140, 141, 142, (143, None, "Fue la"), 145, 146, 147, "¿Y cómo cobraban por una herencia que ya tenía dueño?", "Está en el vídeo completo."], {0: .35, 1: .3, 9: .4, 10: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def fachada(t, tipo="dia", luz_=False, x=276): return doble(buckland13(t, tipo, luz_), x, 30, False)

    def gancho(t):
        a, b = q(0, "tenía") - .1, q(0, "Y jardín") - .1
        if t < a: im = rayosv(t, "gold", "orange"); mira_(im, G_(cofre9(), 1.9), 108, 196); [destello(im, x, y, t + x) for x, y in ((30, 110), (186, 120), (60, 80), (160, 270))]; rotulo_(im, "LA HERENCIA", t, -.3, 22, tam=16); rotulo_(im, "DE UN PIRATA", t, -.3, 48, "ink", "white", tam=16); return im
        im = fachada(t); pone(im, G_(direccion13(), 1.35), t, a, 108, 252, dy=160); [d_(im, x, y, t) for x, y in ((14, 292), (40, 268), (178, 266), (204, 290))] if t > b else None; t > b and rotulo_(im, "Y JARDÍN", t, b, 40, "green", "white", tam=24); return im

    def d_(im, x, y, t): destello(im, x, y, t + x)
    son(.03, "brillo", .9); son(q(0, "tenía"), "golpe", 1.0); son(q(0, "Y jardín"), "campana", .7)

    def testamento(t):
        a, b = q(1, "un testamento") - .1, q(1, "ninguna") - .1; im = doble(camarote(), 220, 10, False); bustov(im, DRA, 48, t, y=142 + round(2 * math.sin(t * 3)), gesto="pena" if t < b else "firme"); base(im, 270); rotulo_(im, "1596", t, c.ini(1), 12, "ink", "white", tam=16) if t < a else pone(im, G_(pergamino((("NINGUNA", "wine"), ("DISCUSIÓN", "wine")) if t > b else (("TESTAMENTO", "ink"), ("DRAKE", "ink")), 130, 62), 1.4), t, a, 108, 52, dy=-120); return im
    son(c.ini(1), "ola", .7); son(q(1, "un testamento"), "papel", .9); son(q(1, "ninguna"), "pluma", .9)

    def tiran(t):
        b, e = ep(139, "Pero aquello") - .1, ep(139, "se resolvió") - .1; u = int(6 * math.sin(t * 11)) if t < b else 0; im = tribu(276) if t > ep(139, "acabaron") - .1 else doble(camarote(), 220, 10, False); g = "firme" if t < b else "normal"; bustov(im, ELI, -34 + u, t, habla(t, 0, b), y=140, gesto=g, mira=1); bustov(im, THO, 130 + u, t, habla(t + .2, 0, b), y=140, gesto=g, mira=-1); base(im, 270); pega(im, G_(E._mantel(u), .66), 22 + u, 238)
        t < b and [texto(im, 108 + 34 * math.cos(t * 7 + k * 2), 76 + 22 * math.sin(t * 9 + k * 2), "!", 24, "gold", centro=True, sombra="ink") for k in range(3)]; sella(im, "RESUELTO", t, e, 108, 70, "green", 6, 24); return im

    def siglos(t): im = paredv("choco", "brown").copy(); mira_(im, G_(carpeta("DRAKE", 118, 80), 1.6), 108, 190); telaranas(im, 14, 128, 90, 1, 1); telaranas(im, 202, 146, 60, -1, 1); rotulo_(im, "HACE MÁS DE", t, c.ini(3), 34, "ink", "white", tam=16); rotulo_(im, "3 SIGLOS", t, c.ini(3) + .2, 60, tam=24); return im

    def buck(t):
        b, e = ep(141, "Está en") - .1, ep(141, "Fue pasando") - .1
        if t < b: im = fachada(t); rotulo_(im, "BUCKLAND", t, ep(141, "Buckland") - .1, 34, tam=24); return im
        if t < e: im = doble(mapa_britania(), 270, 24, True); X, Y = 2 * E._DEV[0] - 270, 2 * E._DEV[1] - 24; pone(im, G_(pin("red"), 2), t, b + .2, X, Y - 20, dy=-160); rotulo_(im, "DEVON", t, ep(141, "Devon") - .1, 34, tam=32); return im
        im = E.s_buckland(c.ep(4, t)); im = doble(im, 328, 0, False); k = min(4, int((t - e) / (c.fin(4) - e) * 5)); lapiz(im).rectangle((0, 300, VW, VH), fill=C["pine"]); rotulo_(im, str((1600, 1700, 1800, 1900, 1930)[k]), t, 0, 22, tam=32); return im

    def dosmundos(t):
        b = ep(142, "en la casa") - .1; k = sale(t - b, .5) if t > b else 0; im = cola_("tarde", t, 220); rotulo_(im, "ESPERANDO", t, c.ini(5) + .2, 22, "ink", "white", tam=16)
        if k:
            im = im.crop((0, int(110 * k), VW, VH)); im = Image.fromarray(np.concatenate([np.array(im), np.zeros((VH - im.height, VW, 4), np.uint8)])); R = doble(jardin13(), 200, 128, True); E.fig(R, E._regar(), 66, 168, k=1.9); d = lapiz(R); [d.line((128 + j * 4 + 3 * math.sin(j), 108 + (t * 60 + j * 9) % 54, 129 + j * 4, 113 + (t * 60 + j * 9) % 54), fill=C["sky"], width=2) for j in range(7)]; y = int(150 + 240 * (1 - k)); im.paste(R.convert("RGB"), (0, y)); lapiz(im).rectangle((0, y - 6, VW, y), fill=C["cream"], outline=C["ink"]); rotulo_(im, "ESPERANDO", t, 0, 8, "ink", "white", tam=16); rotulo_(im, "REGANDO", t, b + .5, 164, tam=16, dx=220, dy=0, x=146)
        return im

    def senora(t): b = ep(143, "Murió") - .1; im = doble(jardin13(), 150, 40, True); bustov(im, "lady13", 48, t, y=142 + round(2 * math.sin(t * 2.5)), gesto="pillo" if t < b else "normal", mira=(1, 0, -1, 0)[int((t - c.ini(6)) * 1.3) % 4]); [destello(im, x, y, t + x) for x, y in ((16, 250), (200, 246))]; base(im, 270, "pine", "green", "mint"); rotulo_(im, "SEÑORA", t, c.ini(6) + .1, 18, tam=24); rotulo_(im, "DRAKE", t, ep(143, "Drake") - .1, 52, tam=24); return im

    def visita(t):
        b, e = ep(145, "Es lo") - .1, ep(145, "Y la entrada") - .1; im = fachada(t, x=60 if t < e else 276); [E.fig(im, hoy(k, izq=True), 100 + 44 * k - 10 * (t - c.ini(7)) % 60, 306, k=1.8) for k in range(5)] if t < e else None
        if t < e: mira_(im, G_(E._taqb(), 1.5), 48, 244); t > b and rotulo_(im, "EL TESORO", t, b + .2, 30, tam=16); return im
        im = tinte(im, "ink", .3); balanza(im, 108, 96, .75, (moneda(12),), (saco8(),), 1.0); mira_(im, placa("ENTRADA", "ink", "white"), 44, 62); mira_(im, placa("ABOGADO", "ink", "gold"), 168, 62); return im

    def robado(t):
        b, e = ep(146, "Se lo") - .1, ep(146, "Que lo") - .1; im = doble(mundo13(), 214, 20, False); A, B, D_ = (146, 88), (138, 124), (50, 256)
        if t < b: p = A
        elif t < e: u = cl(t - b); p = (A[0] + (B[0] - A[0]) * u + 20 * math.sin(u * math.pi), A[1] + (B[1] - A[1]) * u)
        else: u = cl((t - e) / 1.3); p = (B[0] + (D_[0] - B[0]) * u, B[1] + (D_[1] - B[1]) * u - 50 * math.sin(u * math.pi))
        s = "DRAKE" if t < b else "ESPAÑA" if t < e else "AMÉRICA"; rotulo_(im, "ROBADO", t, ep(146, "robado") - .1, 20, "red", "white", tam=24) if t < b else rotulo_(im, s, t, b if t < e else e, 20, tam=24); mira_(im, G_(cofre9(), 1.0), *p); return im

    def dejamos(t): im = paredv("navy", "blue").copy(); bustov(im, DRA, -44, t, .3, y=112, gesto="normal"); bustov(im, E.ESP, 140, t, .3, y=112, gesto="normal"); lapiz(im).rectangle((0, 244, VW, 272), fill=C["navy"]); bustov(im, "anfitrion", 48, t, c.boca(9, t), y=140, gesto="pillo"); base(im, 270); [E.nota13(im, x + 6 * math.sin(t * 2 + k), 46 - 14 * ((t * .8 + k * .4) % 1)) for k, x in enumerate((40, 176))]; return im
    son(c.ini(9) + .1, "silbato", .25)

    def comocobraban(t): b = q(10, "que ya") - .1; im = rayosv(t, "wine", "ink"); bustov(im, HA(4), 48, t, y=140, gesto="pillo", guino=t > c.fin(10) - .3); base(im, 270); rotulo_(im, "¿CÓMO?", t, c.ini(10), 20, tam=32); mira_(im, G_(cubo13(4), 1.5), 108, 268); t > b and rotulo_(im, "CON DUEÑO", t, b, 64, "red", "white", tam=16); return im
    son(c.ini(10), "zas", .7); son(q(10, "que ya"), "sello", .8)

    c.monta([(0, 0, gancho, 318), (1, 0, testamento, 318), (2, 0, tiran, 318), (3, 0, siglos, 318), (4, 0, buck, 322), (5, 0, dosmundos, 326), (6, 0, senora, 318), (7, 0, visita, 326), (8, 0, robado, 322), (9, 0, dejamos, 318), (10, 0, comocobraban, 318), (11, 0, lambda t: final_(c, 11, t), 312)])
    return c, S, "marinera"


CORTOS = dict(pregunta=pregunta_, jurado=jurado_, casa=casa_)


if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
