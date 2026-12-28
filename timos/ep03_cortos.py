"""Shorts del episodio 3 (1080x1920): cuenta, palco y permiso.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep03_cortos.py cuenta --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep03 as E
from vertical import *
from madrid import *
import vertical

M = E.M


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, dy=0.0, gesto="normal", mira=0, guino=False, ojos=None):
    """Personaje de medio cuerpo apoyado en y+134."""
    o = "guiño" if guino else parpadeo(t + .5) if ojos is None else ojos
    sp = busto("anfitrion", boca, o, mira, gesto) if quien == "anfitrion" else (dama if quien in DAMAS else retrato)(quien, E.q5(boca), o, mira, gesto)
    pega(im, sp.crop((0, 0, sp.width, max(1, int(134 - dy)))), x, y + dy)


def grande(im, y, s, tam=24, col="gold", x=108): texto(im, x, y, s, tam, col, centro=True, sombra="ink")


def celdav(): return encuadra(E.celda(), X0, 60)


def rejasv(k=1.0, y=0):
    c = capa(VW, VH); d = lapiz(c)
    for x in range(6, VW, 34): d.rectangle((x, 0, x + 6, VH), fill=C["slate"], outline=C["ink"]); d.line((x + 2, 0, x + 2, VH), fill=C["grey"])
    for yy in (96, 262): d.rectangle((0, yy, VW, yy + 7), fill=C["slate"], outline=C["ink"]); d.line((0, yy + 2, VW, yy + 2), fill=C["grey"])
    return c


_REJAS = rejasv()


# ============ 1. LA CUENTA ============
def cuenta():
    c = Corto(M, ["Esta mujer pagaba un treinta por ciento al mes. Haz la cuenta conmigo, y verás por qué se hundió.", 25, 26, 27, 28, 29, 30, 31, 32, 33, "¿Y la gente no lo sabía? Algunos presumían de saberlo. Está en el vídeo completo."], {0: .2, 6: .75, 9: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    def gancho(t):
        a, m, h = q(0, "un treinta") - .1, q(0, "al mes") - .1, q(0, "Haz") - .1
        if t < h:
            im = rayosv(t, "wine", "choco"); bustov(im, "baldomera", 48, t, y=134, gesto="pillo", guino=t > m + .3); base(im, 268)
            if t < a: texto(im, 108, 40, "¿?", 48, "gold", centro=True, sombra="wine")
            else: texto(im, 108, 34 - 8 * (1 - sale(t - a, .15)), "30 %", 48, "gold", centro=True, sombra="wine")
            sella(im, "AL MES", t, m, 108, 104, "red", 5, 24); return tiembla(im, t, m + .1)
        im = pizarrav().copy(); v = q(0, "por qué") - .1; grande(im, 34, "LA CUENTA", 16, "cream"); [texto(im, 108, 72 + k * 34, s, 24, "gold", centro=True, sombra="ink") if t > h + .15 + k * .22 else None for k, s in enumerate(("100", "PERSONAS"))]; bustov(im, "anfitrion", 48, t, c.boca(0, t), y=172, gesto="pillo", guino=t > v + .5); return base(im, 306)
    son(q(0, "un treinta") - .1, "moneda", 1.2); son(q(0, "al mes") - .1, "sello", 1.5); son(q(0, "Haz") - .1, "zas"); [son(q(0, "Haz") + .05 + k * .22, "tecla") for k in range(2)]

    def tabla(t):
        """Las tres vueltas, una debajo de otra."""
        im = pizarrav().copy(); w = q(3, "a los cien") - .1; dy = 134 * sale(t - w + .4, .35) if t > w - .4 else 0; bustov(im, "anfitrion", 48, t, c.boca(1, t) if t < c.fin(1) else c.boca(2, t) if t < c.fin(2) else 0, y=172, dy=dy, mira=0 if t < q(1, "¿De") else 1) if dy < 130 else None; im = base(im, 306); d = lapiz(im)
        F = ((q(1, "Cien personas"), q(1, "treinta") - .1, c.ini(2) + .05, 100, "3.000", 30), (q(3, "a los cien") - .1, q(3, "treinta nuevos") + .7, q(3, "treinta y nueve") - .1, 130, "3.900", 39), (c.ini(4) + .1, c.ini(4) + .35, q(4, "cincuenta") - .05, 169, "5.070", 51))
        for j, (a, b, e, n, r, m) in enumerate(F):
            y = 22 + j * 78
            if t < a: continue
            v = int(n * sale(t - a, .5)); [pega(im, E.monigote(*(E.COL[0] if k < 10 else E.COL[1] if k < 13 else E.COL[2])), 8 + k * 11.7, y) for k in range(round(v / 10))]; d = lapiz(im); texto(im, 10, y + 20, f"COBRAN {v}", 8, "white", None)
            if t > b: texto(im, 54, y + 34, r, 16, "gold", centro=True, sombra="ink"); texto(im, 54, y + 53, "REALES", 8, "cream", None, True)
            elif t > a + .3: texto(im, 54, y + 34, "...", 16, "gold", centro=True)
            if j == 0 and q(1, "¿De") < t < e: texto(im, 164, y + 28, "¿?", 24, "red" if int(t * 5) % 2 else "gold", centro=True, sombra="ink")
            if t > e: z = t - e; flecha(im, 98, y + 42, 98 + 28 * sale(z, .2), y + 42, "gold", 4); (texto(im, 168, y + 30, "+" + str(m), 24, ("red", "sky", "mint")[j], centro=True, sombra="ink"), texto(im, 168, y + 56, "NUEVOS", 8, "cream", None, True)) if z > .2 else None
            if j < 2 and t > F[j + 1][0]: d = lapiz(im); d.line((12, y + 69, 204, y + 69), fill=C["green"])
        return im

    def todos(t):
        z = t - c.ini(5); im = rayosv(t, "green", "pine"); n = min(9, 3 + int(z * 1.15)); E.piramide(im, 108, 236 - (n - 1) * 17, n, 0, 15, 17); f = q(5, "Funciona") - .05
        for k in range(9): u = (t * .8 + k / 9) % 1; pega(im, moneda(5, math.cos(t * 9 + k)), 102 + (1 if k % 2 else -1) * (n * 8 * (1 - u) + 6), 238 - u * (n - 1) * 17)
        if t < f: grande(im, 26, "TODOS COBRAN", 16) if t > q(5, "todos cobran") else None; grande(im, 50, "ENTRA GENTE", 16, "white") if t > q(5, "entra más") else None
        else: r = random.Random(3); d = lapiz(im); [d.rectangle((x := r.randrange(VW), y := (r.randrange(VH) + t * r.randint(50, 110)) % VH, x + 3, y + 2), fill=C[r.choice(("red", "gold", "sky", "white", "mint"))]) for _ in range(60)]; grande(im, 30, "¡FUNCIONA!", 16, "white")
        return im

    def cae_(t):
        b = q(6, "deja") - .1; z = t - c.ini(6); im = degradado([(0, "pine"), (200, "ink")], VW, VH).copy(); k = max(0, t - b); dx = 1.2 * math.sin(t * 9) * min(1, z); sub = 40 * sale(z, 1.2)
        for f in range(9):
            for m in range(f + 1): r = (f * 7 + m * 13) % 10 / 10; pega(im, E.monigote(*E.COL[f % 6]), 102 + (m - f / 2) * 15 + dx * (9 - f) * .4 + (r - .5) * 60 * k, 100 + f * 17 - sub + 420 * max(0, k - .1 - r * .15) ** 2)
        if t < b: [texto(im, 28 + j * 40, 222, "?", 16, "slate", None, True) for j in range(5)] if z > .5 else None
        elif k > .75: grande(im, 100, "0", 48, "red"); grande(im, 156, "NUEVOS", 16, "cream")
        return im
    son(q(6, "deja") + .7, "golpe", .8)

    def juez_(t):
        im = encuadra(despacho_juez(), X0, 4); bustov(im, "juez", 48, t, y=20, gesto="firme"); base(im, 154); [cae(im, E.libreta(k, s), t, c.ini(7) + .1 + j * .2, 38 + j * 70, 172, .4) for j, (k, s) in enumerate((("wine", "1"), ("pine", "2"), ("navy", "3")))]; pega(im, amplia(lupa(16), 2), 76 + 66 * math.sin(t * 1.8), 178); return im

    def entra_(t):
        im = rayosv(t, "navy", "ink"); a, b = q(8, "habían") - .1, q(8, "millones") + .5; k = sale(t - a, b - a) if t > a else 0; r = random.Random(2); [pega(im, moneda(6, math.cos(t * 9 + j)), 44 + r.randrange(112), 70 + 70 * ((t * 1.6 + r.random()) % 1)) for j in range(16)] if t > a else None
        E.deposito(im, 32, 134, .95 * k); grande(im, 26, E.miles(37715610 * k), 16); grande(im, 48, "REALES ENTRARON", 8, "white"); return im

    def sale_(t):
        im = rayosv(t, "navy", "ink"); a, b = c.ini(9) + .1, q(9, "para"); k = sale(t - a, b - a); E.deposito(im, 32, 66, .95 - .95 * .533 * k)
        for j in range(8): u = (t * 1.1 + j / 8) % 1; pega(im, moneda(6, math.cos(t * 9 + j)), 180 + 14 * math.sin(u * 3) - 150 * max(0, u - .35), 156 + 60 * u)
        [pega(im, cliente(j, "viva"), 2 + j * 40, 196 - 3 * abs(math.sin(t * 6 + j))) for j in range(5)]; grande(im, 22, E.miles(20097808 * k), 16, "mint"); grande(im, 44, "REALES SALIERON", 8, "white"); return im

    def final(t):
        p, v = q(10, "Algunos") - .1, q(10, "Está") - .1
        if t < v:
            im = rayosv(t, "green", "pine"); bustov(im, "bombin", -12, t, gesto="pillo" if t > p else "normal", mira=0 if t > p else 1, guino=t > p and int((t - p) * 2) % 2 == 0); bustov(im, "clienta", 106, t + .8, gesto="pillo" if t > p else "normal", mira=0 if t > p else -1, guino=t > p and int((t - p) * 2) % 2 == 1); base(im)
            dice(im, 12, 40, ["YO YA", "LO SABÍA"], 60, t=16) if t > p + .1 else grande(im, 50, "¿?", 32); return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(10, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(10), "pop"); son(q(10, "Algunos"), "pop"); son(q(10, "Está"), "zas"); son(q(10, "Está") + .3, "brillo")
    c.monta([(0, 0, gancho, 300), (1, 0, tabla, 290), (5, 0, todos, 290), (6, 0, cae_, 290), (7, 0, juez_, 300), (8, 0, entra_, 290), (9, 0, sale_, 300), (10, 0, final, 288)])
    return c, S, "marcha"


# ============ 2. EL PALCO ============
def palco():
    c = Corto(M, ["Así se fugó de Madrid la mujer que pagaba un treinta por ciento al mes.", 42, 43, 44, 45, 46, 47, 48, 49, 50, 52, "La encontraron año y medio después, con otro nombre. Está en el vídeo completo."], {0: .25, 5: 1.0, 6: .5, 10: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    def noche(t):
        im = cielov("noche").copy(); d = lapiz(im); d.ellipse((16, 84, 46, 114), fill=C["cream"]); pega(im, casas(14, 520, 130, "noche"), -90 - t * 5, 126); d = lapiz(im); d.rectangle((0, 252, VW, VH), fill=C["coal"]); d.line((0, 252, VW, 252), fill=C["slate"]); return im

    def gancho(t):
        m = q(0, "la mujer") - .1; im = noche(t); x = -150 + 210 * t if t < m + .9 else 400; coche(im, x, 172, int(t * 14), "blue", "sky", "m5"); [humo(im, x - 4 - k * 18, 246, (t * 1.4 + k * .3) % .7) for k in range(4)] if x < 300 else None
        if t < m: grande(im, 34, "LA FUGA", 24); return im
        bustov(im, "baldomera", 48, t, y=134, dy=134 * (1 - sale(t - m, .35)), gesto="pillo", guino=t > q(0, "al mes")); base(im, 268, "wine", "choco", "mag"); p = q(0, "un treinta") - .1; texto(im, 108, 30, "30 %", 48, "gold", centro=True, sombra="wine") if t > p else None; grande(im, 86, "AL MES", 16, "white") if t > q(0, "al mes") - .1 else None; return im
    [son(k * .16, "galope", .9) for k in range(8)]; son(.05, "zas", .7); son(q(0, "la mujer") - .1, "zas"); son(q(0, "un treinta") - .1, "moneda", 1.2); son(q(0, "al mes") - .1, "sello")

    def domingo(t):
        im = encuadra(E.calle_teatro(t), X0, 46); a = c.ini(1); b = q(1, "Baldomera") - .1; entra(im, calendario("DOMINGO", "3 DIC", 92, 16), t, a, 62, 12, 0, -80); entra(im, placa("1876", "ink", "gold"), t, q(1, "1876"), 164, 34, 80); coche(im, 230 - 136 * sale(t - a - .5, 1.9), 150, int(t * 12) if t < a + 2.3 else 0, izq=True)
        if t > b: pega(im, andad("baldomera", t), 20 + 66 * min(1.4, t - b), 160) if t < b + 1.4 else None
        return im
    andad = E.andad

    def fuga(t):
        u = c.ep(4, t); z = M.cuando(45, "subió") - .1; s = M.cuando(45, "ella salió"); im = encuadra(E.s_fuga(u), X0 if u < z else 0)
        if u >= z and u > M.cuando(45, "desapareció") - .1: grande(im, 16, "¡ADIÓS!", 24)
        return im

    def espera(t): return base(encuadra(E.s_espera(c.ep(5, t)), 118), 254, "coal", "ink", "slate")

    def impago(t):
        im = paredv("wine", "mag").copy(); b = q(6, "tampoco") - .05; e = q(6, "pagado") - .1; pega(im, gira(E.factura(), 3), 12, 40 - 180 * (1 - sale(t - c.ini(6), .35))); sella(im, "SIN PAGAR", t, e, 108, 128, "red", 7, 16); h = sale(t - b, .4); pega(im, amplia(E.mano_abierta(), 1), 71, 270 - 90 * h); base(im); return tiembla(im, t, e + .1)

    def lunes(t):
        z = t - c.ini(7); im = encuadra(plaza(t, "gris", 72, puerta="cerrada"), X0, 46); s = gira(amplia(E.cartel_cerrado(), 2), 16 * math.exp(-z * 1.6) * math.sin(z * 9)); pega(im, s, 110 - s.width // 2, 178 - s.height // 2 - 230 * (1 - rebote(z - .1, .4))); entra(im, calendario("LUNES", "4 DIC", 92, 16), t, c.ini(7), 62, 12, 0, -80); return tiembla(im, t, c.ini(7) + .3)

    FIL = ((152, 0), (168, 12), (184, 4), (200, 14))

    def plazav(t, n, salta=2.5): im = encuadra(plaza(t, "gris", 72, puerta="cerrada"), X0, 46); E.gentio(im, t, n, FIL, salta=salta); return im

    def multitud(t):
        im = plazav(t, int(57 * cl((t - c.ini(8)) / 4.2))); g = q(8, "más de diez") - .1
        if t > g: k = sale(t - g, .7); texto(im, 108, 26, "+" + E.miles(10000 * k), 24, "gold", centro=True, sombra="wine"); grande(im, 56, "PERSONAS", 16, "white")
        else: entra(im, reloj(24, 16), t, q(8, "a las cuatro") - .1, 84, 18, 0, -80)
        return im

    def gritos(t):
        if t > q(9, "Algunos") - .1: return encuadra(E.s_gritos(c.ep(9, t)), 88)
        im = plazav(t, 57, 6)
        for s, x, y, w in (("¡MI DINERO!", 10, 78, "Había gritos"), ("¡FIII!", 124, 56, "silbidos"), ("¡AY!", 60, 112, "desmayos")): dice(im, x + int(t * 16) % 2, y, [s], 20) if t > q(9, w) - .1 else None
        return im

    def caja(t):
        im = paredv("dusk", "navy").copy(); b = q(10, "aparecieron") - .2; base(im); pega(im, caja_fuerte(int(t > b)), 44, 150); u = t - b
        if u > 0:
            [pega(im, moneda(5), 70 + k * 12, 238) for k in range(3)]; E.polilla(im, 100 + 26 * u + 12 * math.sin(t * 5), 190 - 40 * u + 10 * math.sin(t * 7), t)
            if t > q(10, "ciento") - .1: texto(im, 108, 34, "179", 48, "gold", centro=True, sombra="wine"); grande(im, 90, "REALES", 16, "white")
        return im

    def final(t):
        n, v = q(11, "con otro") - .1, q(11, "Está") - .1
        if t < v:
            im = encuadra(auteuil(), 60, 46); bustov(im, "varela", 48, t, gesto="firme", mira=-1 if int(t * 1.5) % 2 else 1); base(im, 266, "green", "pine", "mint")
            (grande(im, 28, "MADAME", 24, "cream"), grande(im, 58, "VARELA", 24)) if t > n else entra(im, calendario("JULIO", "1878", 84, 16), t, c.ini(11) + .3, 66, 16, 0, -80); return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(11, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(11) + .3, "pop"); son(q(11, "con otro"), "brillo", .8); son(q(11, "Está"), "zas")
    c.monta([(0, 0, gancho, 298), (1, 0, domingo, 288), (2, 0, c.rec(2, E.s_palco, X0), 284), (3, 0, c.rec(3, E.s_cochero, lambda u: 24 + 126 * sale(u - M.ini(44) - .2, 1.2)), 288), (4, 0, fuga, 288), (5, 0, espera, 288), (6, 0, impago, 292), (7, 0, lunes, 290), (8, 0, multitud, 302), (9, 0, gritos, 302), (10, 0, caja, 290), (11, 0, final, 288)])
    return c, S, "sigilo"


# ============ 3. EL PERMISO ============
def permiso():
    c = Corto(M, ["Esta mujer salió de la cárcel porque estaba casada.", "Se llamaba Baldomera Larra. Montó una estafa en Madrid, y la condenaron a seis años.", "Su cómplice recurrió al Supremo.", (76, "Y su abogado", None), 77, 78, 79, 80, 81, 82, 83, 84, "¿Y la gente a la que engañó? Esa es la otra sorpresa. Está en el vídeo completo."], {0: .25, 7: .6, 11: .5})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    def gancho(t):
        s, p = q(0, "salió") - .05, q(0, "porque") - .05; im = celdav(); bustov(im, "baldomera", 48, t, gesto="pena" if t < p else "pillo", guino=t > q(0, "casada") + .3); k = sale(t - s, .6); pega(im, _REJAS, 0, -VH * k) if k < 1 else None; base(im, 266, "coal", "ink", "slate")
        if t > p: pega(im, E.anillo(round(math.cos(t * 3), 1)), 73, 26 - 120 * (1 - rebote(t - p, .4))); [destello(im, x, y, t + x) for x, y in ((66, 40), (152, 60), (140, 32))]
        return im
    son(q(0, "salió"), "cerrojo", 1.5); son(q(0, "porque"), "brillo", 1.0); son(q(0, "casada"), "campana", .8)

    def condena(t):
        k = q(1, "la condenaron") - .1
        if t < k: im = paredv("dusk", "mag").copy(); E.piramide(im, 108, 26, 6, 0, 15, 16); bustov(im, "baldomera", 48, t, y=134, gesto="pillo"); base(im, 268); return im
        im = celdav(); bustov(im, "baldomera", 48, t, gesto="pena"); pega(im, _REJAS, 0, -VH * (1 - rebote(t - k - .05, .45))); base(im, 266, "coal", "ink", "slate"); entra(im, placa("6 AÑOS", "white", "red", t=24), t, q(1, "seis") - .1, 32, 34, 0, -90); return tiembla(im, t, k + .25)
    son(c.ini(1), "zas"); son(q(1, "la condenaron") + .1, "cerrojo", 1.5); son(q(1, "seis") - .1, "maza")

    def complice(t): im = paredv("navy", "blue").copy(); pega(im, E.recurso(), 32, 20 - 150 * (1 - sale(t - c.ini(2) - .5, .35))); bustov(im, "saturnino", 48, t, y=138, gesto="firme"); base(im, 272); entra(im, placa("CÓMPLICE", "white", "red", t=16), t, q(2, "cómplice") - .1, 40, 250, -200); return im
    son(q(2, "cómplice") - .1, "pop"); son(c.ini(2) + .5, "papel")

    def abogado(t):
        e = q(3, "una grieta") - .1; im = encuadra(tribunal(), X0, 20); pega(im, amplia(libro(["LA LEY"], "red", 72, 72), 2), 32, 14); E.grieta(im, 108, 60, cl((t - e) / .5)) if t > e else None; bustov(im, "abogado", 48, t, y=158, gesto="pillo" if t > e else "normal"); base(im, 292); return tiembla(im, t, e + .1, 3)

    def casada(t): im = paredv("mag", "blush").copy(); pega(im, marco(E.boda(), 124, 92, "blue"), 38, 34); pega(im, E.anillo(round(math.cos(t * 3), 1)), 73, 164); [destello(im, x, y, t + x) for x, y in ((66, 176), (150, 196), (138, 170))]; return im

    def firma_(t):
        b, e = q(5, "no podía") - .05, q(5, "sin permiso") - .05
        if t < e:
            im = mesav().copy(); pega(im, E.contrato(), 16, 22 - 170 * (1 - sale(t - c.ini(5), .35))); bustov(im, "baldomera", 48, t, y=164, gesto="firme" if t < b else "susto"); base(im, 298); k = cl((t - c.ini(5) - .8) / 1.4); E.firma(lapiz(im), 78, 118, k) if k > 0 else None; pega(im, E.pluma_(), 78 + 78 * k, 58) if 0 < k < 1 else None; sella(im, "NO VALE", t, b + .1, 108, 80, "red", 8, 24); return im
        z = t - e; im = encuadra(mapa_atlantico(), 46, 50); pega(im, E.contrato().resize((92, 72), Image.NEAREST), 120, 56); pega(im, figura("medico"), 34, 112); pega(im, placa("EL MARIDO", "ink", "gold"), 16, 192); ruta(im, [(160, 130), (150, 160), (120, 168), (84, 156)], z); dice(im, 30, 78, ["¿QUÉ PAPEL?"], 24) if z > .9 else None; grande(im, 20, "¿PERMISO?", 16, "cream"); return im

    L = ("PERMISO", "CONTRATO", "DEUDA", "ACREEDORES", "DELITO"); K = (q(6, "Sin permiso") + .1, q(6, "no hay contrato"), q(6, "no hay deuda"), q(6, "no hay acreedores"), q(7, "no hay delito"))

    def cadena(t):
        """Cinco eslabones colgados uno de otro: cada uno cae cuando falla el de arriba."""
        im = encuadra(despacho_juez(), X0, 20); im = tinte(im, "ink", .35); d = lapiz(im); u = K[4] + .45
        for k, (s, a) in enumerate(zip(L, K)):
            z = t - a; y = 24 + k * 44; p = placa(s, "white", ("wine", "blue", "green", "dusk", "red")[k] if z < 0 else "slate", t=16)
            if k and t < K[k - 1] + .1: d = lapiz(im); [d.ellipse((x - 4, y - 17 + j * 7, x + 4, y - 7 + j * 7), outline=C["gold"], width=2) for x in (92, 124) for j in range(2)]
            an = (14 if k % 2 else -14) * sale(z, .3) if z > 0 else 0; pega(im, g := gira(p, an) if an else p, 108 - g.width // 2, y + p.height // 2 - g.height // 2 + (3 * sale(z, .2) if z > 0 else 0)); cruz(im, 108, y + 9, 12, 5) if z > .12 else None
        pega(im, amplia(E.candado_abierto() if t > u else candado(), 2), 82, 236 if t < u else 240); [destello(im, x, y, t + x) for x, y in ((70, 244), (150, 250), (146, 284))] if t > u else None; return tiembla(im, t, u, 4)
    son(K[4] + .45, "cerrojo", 1.3)

    def fallo(t):
        g = q(8, "le dio la razón") - .1; z = t - g; im = encuadra(tribunal(), X0, 20); bustov(im, "juez", 48, t, y=100, gesto="firme"); base(im, 234); entra(im, placa("TRIBUNAL SUPREMO", "ink", "gold"), t, q(8, "Tribunal") - .1, 44, 210, 0, 60) if z < 0 else None
        if z < 0: entra(im, calendario("1 DE FEBRERO", "1881", 112, 16), t, c.ini(8) + .1, 52, 24, 0, -90)
        else: grande(im, 26, "LE DA", 24, "cream"); grande(im, 58, "LA RAZÓN", 24)
        pega(im, maza(-40 + 50 * cl(z / .15) if z > 0 else -34 + 6 * math.sin(t * 3)), 132, 176); return tiembla(im, t, g + .15)

    def frase(t):
        b, l = q(9, "Pero no") - .05, q(9, "Los dos") - .05
        if t > l: return encuadra(E.s_frase(c.ep(9, t)), 104)
        im = mesav().copy(); pega(im, E.sentencia(170, 150), 23, 16); a = q(9, "«un acto") - .1
        for k, (s, a0, ok) in enumerate((("INMORAL", a, True), ("DELITO", b, False))):
            if t > a0: y = 184 + k * 38; entra(im, placa(s, "white", "wine" if ok else "slate", t=16), t, a0, 26, y, -170); z = q(9, "inmoralidad") if ok else b + .35; (visto(im, 178, y + 12, 13) if ok else cruz(im, 178, y + 12, 12, 6)) if t > z else None
        return im
    m = M.cuando(83, "le abrió") - .7

    def nadie(t):
        b = q(11, "legalmente") - .1; im = paredv("slate", "coal").copy(); k = cl((t - b) / 2.0); r = recibo(1, round(k * 16) / 16).resize((201, 129), Image.NEAREST); pega(im, r, 7, 26 + 2 * math.sin(t * 1.5)); bustov(im, "vecina", 48, t, y=160, gesto="pena", mira=0); return luz(base(im, 294), 108, 130, 180 - 30 * k, "ink", 120)

    def final(t):
        s, v = q(12, "Esa") - .1, q(12, "Está") - .1
        if t < s: im = encuadra(plaza(t, "ocaso", 60), X0, 46); [pega(im, cliente(k), -10 + k * 32, 164 - 2 * abs(math.sin(t * 5 + k * 1.7))) for k in range(7)]; grande(im, 34, "¿ENGAÑADOS?" if ancho("¿ENGAÑADOS?", 16) < 210 else "¿SABÍAN?", 16); return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(12, t), gesto="pillo", guino=s + .6 < t < v); base(im); completo(im, t, 22, 252) if t > v else pega(im, E.sorpresa(2), 52, 26 - 110 * (1 - sale(t - s, .3))); return im
    son(c.ini(12), "pop"); son(q(12, "Esa"), "zas"); son(q(12, "Está"), "brillo")
    c.monta([(0, 0, gancho, 288), (1, 0, condena, 290), (2, 0, complice, 300), (3, 0, abogado, 314), (4, 0, casada, 290), (5, 0, firma_, 316), (6, 0, cadena, 308), (8, 0, fallo, 290), (9, 0, frase, 290), (10, 0, c.rec(10, E.s_puerta, lambda u: 16 + 104 * sale(u - m, .5) * (u > m)), 288), (11, 0, nadie, 314), (12, 0, final, 288)])
    return c, S, "corte"


CORTOS = dict(cuenta=cuenta, palco=palco, permiso=permiso)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
