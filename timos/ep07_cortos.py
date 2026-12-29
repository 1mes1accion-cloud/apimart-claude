"""Shorts del episodio 7 (1080x1920): autorizacion, bano y pasaporte.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep07_cortos.py bano --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep07 as E
from vertical import *
from berlin import *
import vertical

M = E.M; CAP, VOI, VOJ, SOL, POL, OFI = E.CAP, E.VOI, E.VOJ, E.SOL, E.POL, E.OFI
JAE = lambda *a: jaeckel(*a)


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; los cascos asoman por arriba. dy lo baja sin pasarse de ahí."""
    o = "guiño" if guino else parpadeo(t + x * .013) if ojos is None else ojos
    if quien == "anfitrion": sp = busto("anfitrion", boca, o, mira, gesto)
    else: sp = (quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)))(E.q5(boca), o, mira, gesto)
    e = max(0, sp.height - 140); pega(im, sp.crop((0, 0, sp.width, max(1, int(134 + e - dy)))), x, y - e + dy)


def grande(im, y, s, tam=24, col="gold", x=108): texto(im, x, y, s, tam, col, centro=True, sombra="ink")


def centra(im, sp, y, x=108): pega(im, sp, x - sp.width // 2, y)


def escala(sp, z): return sp.resize((int(sp.width * z), int(sp.height * z)), Image.NEAREST)


def rotulo_(im, s, t, t0, y, fondo="gold", col="ink", dx=0, dy=-60, x=108, tam=8): p = placa(s, col, fondo, t=tam); entra(im, p, t, t0, x - p.width // 2, y, dx, dy)


def tramo(c):
    """Instante del Short en que se dice la palabra w de la frase n del episodio."""
    def f(n, w):
        k = [o[0] if o else -1 for o in c.ORI].index(n); return c.ini(k) + M.cuando(n, w) - c.ORI[k][1]
    return f


@lru_cache(None)
def ayuntv(tipo="dia"): return encuadra(E._ayunt(tipo), 27, 60)


def callev(t, tipo="dia"): return encuadra(calle7(t, tipo, False), 60, 60)


def salav(): return encuadra(sala7(), X0, 40)


def despv(ab=True): return encuadra(despacho7(ab), 150, 34)


def fila(im, y, n, x0=2, paso=43, tipo="sold", t0=None, t=0, brazos=False):
    """Fila de guardias de frente apoyada en y."""
    for k in range(n):
        q = 1 if t0 is None else sale(t - t0 - k * .06, .25)
        if q > 0: s = frente(tipo, k, brazos); pega(im, s, x0 + k * paso - (s.width - 44) // 2, y - 86 + 60 * (1 - q))


def fusiles(im, t, t0, X, y=70):
    """Fusiles con bayoneta que suben y brillan."""
    q = sale(t - t0, .25)
    if t > t0: [pega(im, fusil(True), x, y + 160 * (1 - q)) for x in X]; [destello(im, x + 11, y + 6, t * 1.5 + x) for x in X] if q > .9 else None


def desaparece(im, sp, t, t0, x, y, v=(-90, -160), g=420, giro_=260):
    """Un objeto que sale volando dando vueltas."""
    q = t - t0; pega(im, gira(sp, giro_ * q), x + v[0] * q, y + v[1] * q + g * q * q)


# ============ 1. MI AUTORIZACIÓN ============
def autorizacion():
    c = Corto(M, ["Este hombre tomó un ayuntamiento con diez soldados de verdad. Pero él no era capitán. Era zapatero.", "Berlín, 1906. Wilhelm Voigt compró un uniforme usado, se plantó en la calle, y esperó a que pasaran unos soldados.", 16, 17, (18, None, "Lo contó"), (21, None, "Y le dio"), "Se los llevó en tren hasta Köpenick, y entró en el despacho del alcalde.", 32, 33, 34, 35, 36, "El alcalde acabó detenido. Y lo que hizo después el capitán está en el vídeo completo."], {0: .35, 1: .2, 2: .3, 4: .25, 5: .25, 6: .25, 10: .45, 11: .9})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, v, b, z = q(0, "diez") - .1, q(0, "de verdad") - .1, q(0, "Pero") - .1, q(0, "Era zapatero") - .05
        if t < b: im = ayuntv().copy(); fila(im, 232, 5, t0=a, t=t); bustov(im, CAP, 48, t, y=140, gesto="firme"); base(im, 274); grande(im, 24, "10 SOLDADOS", 16, "white") if t > a else None; sella(im, "DE VERDAD", t, v, 108, 62, "green", 5, 16); return im
        im = rayosv(t, "red", "wine")
        if t < z: bustov(im, CAP, 48, t, y=132, gesto="firme"); base(im); sella(im, "FALSO", t, q(0, "no era"), 108, 60, "red", 7, 32); return tiembla(im, t, q(0, "no era") + .1, 3)
        bustov(im, VOI, 48, t, y=132, gesto="normal", mira=-1 if t < z + .5 else 0); base(im); desaparece(im, reduce(gorraza(), 116, 66), t, z, 52, 116); grande(im, 60, "ZAPATERO", 24) if t > z + .15 else None; pega(im, bota(True), 140, 190 + 80 * (1 - sale(t - z - .2, .3))) if t > z + .2 else None; return im
    son(.05, "zas"); [son(q(0, "diez") + k * .06, "golpe", .5) for k in range(5)]; son(q(0, "de verdad"), "sello", 1.2); son(q(0, "no era") + .03, "sello", 1.4); son(q(0, "Era zapatero"), "zas", 1.0); son(q(0, "Era zapatero") + .2, "golpe", .8)

    def compra(t):
        b, e = q(1, "compró") - .1, q(1, "se plantó") - .1
        if t < b: im = callev(t, "gris"); bustov(im, VOI, 48, t, y=134, gesto="normal"); base(im, 268); rotulo_(im, "BERLÍN, 1906", t, c.ini(1) + .05, 40, tam=16); rotulo_(im, "WILHELM VOIGT", t, q(1, "Wilhelm") - .1, 78, "cream"); return im
        if t < e:
            im = rayosv(t, "pine", "green"); u = t - b; Q = [(abrigo7(), 20, 40, 1), (reduce(gorraza(), 116, 66), 92, 40, 1), (sable(False), 60, 180, 1)]
            [pega(im, amplia(s, 1), x, y - 260 * (1 - rebote(u - .05 - k * .28, .35))) for k, (s, x, y, _) in enumerate(Q)]; sella(im, "USADO", t, q(1, "usado") - .05, 108, 226, "red", 6, 24); return im
        im = callev(t); pisa(im, amplia(capito("pie"), 2), 66, 266); k = q(1, "pasaran") - .3; [pisa(im, soldadito("anda", int(t * 7) % 4, True), 236 + j * 30 - 60 * (t - k), 258) for j in range(4)] if t > k else None; return im
    son(c.ini(1) + .05, "pop"); son(q(1, "Wilhelm"), "pop", .7); son(q(1, "compró"), "zas", .7); [son(q(1, "compró") + .1 + k * .28, "golpe", .7) for k in range(3)]; son(q(1, "usado"), "sello", 1.1); [son(q(1, "pasaran") - .3 + k * .28, "paso", 1.0) for k in range(5)]

    def alto(t): im = rayosv(t, "red", "orange"); bustov(im, CAP, 48, t, 1 if c.boca(2, t) > .15 else 0, y=132, gesto="firme"); base(im); grande(im, 44, "¡ALTO!", 32, "white"); return tiembla(im, t, c.ini(2), 6)

    def tiesos(t):
        b = ep(17, "El cabo") - .1
        if t < b: im = callev(t); [bustov(im, SOL(k), (-22, 48, 118)[k], t, y=(134, 118, 134)[k], gesto="susto", ojos=False) for k in (1, 0, 2)]; base(im, 268); return im
        im = callev(t); bustov(im, CAP, -18, t, y=136, gesto="normal", mira=1); bustov(im, SOL(0), 114, t, .8 * abs(math.sin(t * 13)), y=136, gesto="firme", mira=-1); base(im, 270); g = bocadillo(196, 62, 150, True); d = lapiz(g)
        for k in range(4): n = int(168 * cl((t - b - .3 - k * .5) / .7)); L = [(12 + x, 14 + k * 11 + 3 * math.sin(x * (.31 + k * .07)) * math.sin(x * .11 + k)) for x in range(0, n, 2)]; d.line(L, fill=C[("ink", "red", "navy", "blue")[k]], width=2) if len(L) > 1 else None
        pega(im, g, 10, 36 - 110 * (1 - sale(t - b - .1, .25))); return im
    son(ep(17, "El cabo") + .1, "pop"); [son(ep(17, "El cabo") + .4 + k * .33, "tecla", .7) for k in range(9)]

    def nada(t): im = rayosv(t, "dusk", "ink"); bustov(im, CAP, 48, t, y=132, gesto="susto" if t > c.ini(4) + .4 else "normal"); base(im); [texto(im, (40, 108, 176)[k], (84, 54, 84)[k] + 4 * math.sin(t * 5 + k), "¿?", 24, "gold", centro=True, sombra="ink") for k in range(3) if t > c.ini(4) + .3 + k * .15]; return im
    [son(c.ini(4) + .3 + k * .15, "pop", .8) for k in range(3)]

    def diez(t):
        b, e = ep(21, "los juntó") - .1, ep(21, "y ya eran") - .1; im = callev(t); n = 4 if t < c.ini(5) + .5 else 6 if t < b else 8 if t < e else 10; fila(im, 196, max(0, n - 5)); fila(im, 246, min(5, n)); grande(im, 24, "SOLDADOS", 16, "white"); grande(im, 48, str(n), 32, "mint" if n == 10 else "gold"); return tiembla(im, t, e + .02, 3)
    [son(x, "golpe", .8) for x in (c.ini(5) + .5, ep(21, "los juntó") - .1)]; son(ep(21, "y ya eran"), "brillo")

    def viaje(t):
        b = q(6, "y entró") - .1
        if t < b: im = encuadra(tren7(t), lambda_x(t, c.ini(6), b), 60); rotulo_(im, "A KÖPENICK", t, c.ini(6) + .2, 26, tam=16); return im
        im = despv(t > b + .35).copy(); bustov(im, "alcalde7", 48, t, y=134, gesto="normal" if t < b + .4 else "susto", mira=1); base(im, 268, "choco", "ink", "brown"); rotulo_(im, "EL ALCALDE", t, q(6, "alcalde") - .1, 40); return tiembla(im, t, b + .35, 4)
    son(c.ini(6), "tren", .8); son(c.ini(6) + .1, "silbato", .7); son(q(6, "y entró") + .27, "golpe", 1.2); son(q(6, "alcalde"), "pop", .7)

    def duo(t, n, g1="firme", g2="susto", fondo=None):
        """El capitán a la izquierda y el alcalde a la derecha; n es quien habla."""
        im = (fondo or despv(True)).copy(); bustov(im, CAP, -18, t, n[0], y=136, gesto=g1, mira=1); bustov(im, "alcalde7", 114, t, n[1], y=136, gesto=g2, mira=-1); return base(im, 270, "choco", "ink", "brown")

    def esusted(t): return tiembla(duo(t, (c.boca(7, t), 0)), t, c.ini(7), 4)

    def detenido(t):
        im = rayosv(t, "wine", "choco"); b = ep(33, "en nombre") - .1
        if t > b: m = marco(kaiser(0, parpadeo(t)).crop((10, 0, 110, 110)), 106, 114, "wine"); centra(im, m, 6 - 200 * (1 - rebote(t - b, .35))); [destello(im, 60 + k * 28, 20 + (k * 41) % 80, t + k * .3) for k in range(4)] if t > b + .35 else None
        bustov(im, CAP, 48, t, c.boca(8, t), y=134, gesto="firme"); base(im, 268); sella(im, "DETENIDO", t, ep(33, "detenido"), 108, 88, "red", 6, 24) if t < b else None; return im

    def ruego(t):
        a, b, e = ep(34, "le ruego") - .1, ep(34, "Y el capitán") - .1, ep(34, "usted") - .1; im = duo(t, (c.boca(9, t) if t > e else 0, c.boca(9, t) if a < t < b else 0), g2="normal" if t < e else "susto")
        if a < t < e: dice(im, 70, 66, ["LE RUEGO QUE..."], 96)
        if t > e: dice(im, 24, -40 + 92 * sale(t - e, .14), ["¡USTED NO TIENE", "NADA QUE ROGAR!"], 30)
        return tiembla(im, t, e + .12, 4)

    def ilegal(t):
        b, e = ep(35, "Le dijo") - .1, ep(35, "Y le pidió") - .1
        if t < b: im = despv(True).copy(); bustov(im, "alcalde7", 48, t, y=134 - 8 * sale(t - c.ini(10), .8), gesto="firme"); base(im, 268, "choco", "ink", "brown"); return im
        im = duo(t, (0, .7 * abs(math.sin(t * 11)) if t < e + 1.2 else 0), "firme" if t < e + .5 else "susto", "firme", rayosv(t, "blue", "navy"))
        dice(im, 62, 70, ["ESTO ES ILEGAL."], 96) if t < e else dice(im, 4, 44, ["¿Y SU AUTO-", "RIZACIÓN?"], 150, t=16); return im

    def soldados(t):
        b = ep(36, "son mis") - .1; im = rayosv(t, "navy", "ink")
        if t > b: u = sale(t - b, .25); fusiles(im, t, b, (8, 44, 150, 186), 56); [bustov(im, SOL(k, 1), (-26, 122)[k], t, y=130, gesto="firme", ojos=False, dy=100 * (1 - u)) for k in range(2)]
        bustov(im, CAP, 48, t, c.boca(11, t), y=136, gesto="firme" if t < b else "pillo"); base(im, 270); grande(im, 20, "MIS SOLDADOS", 16) if t > c.fin(11) + .1 else None; return tiembla(im, t, b + .1, 3)

    def final(t):
        v = q(12, "Y lo que") - .1
        if t < v: im = rayosv(t, "slate", "coal"); bustov(im, "alcalde7", 48, t, y=134, gesto="pena"); base(im, 268); rejas_v(im, sale(t - c.ini(12) - .5, .3)) if t > c.ini(12) + .5 else None; return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(12, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(12) + .75, "cerrojo", 1.3); son(q(12, "Y lo que"), "zas"); son(q(12, "Y lo que") + .3, "brillo")
    c.monta([(0, 0, gancho, 304), (1, 0, compra, 304), (2, 0, alto, 300), (3, 0, tiesos, 304), (4, 0, nada, 300), (5, 0, diez, 294), (6, 0, viaje, 304), (7, 0, esusted, 304), (8, 0, detenido, 304), (9, 0, ruego, 304), (10, 0, ilegal, 304), (11, 0, soldados, 306), (12, 0, final, 300)])
    return c, S, "marcha"


def lambda_x(t, a, b): return 20 + 140 * cl((t - a) / max(.1, b - a))


def rejas_v(im, k):
    d = lapiz(im); y = int(262 * k); [(d.rectangle((x, 0, x + 6, y), fill=C["slate"], outline=C["ink"]), d.line((x + 2, 0, x + 2, y), fill=C["grey"])) for x in range(12, VW, 32)]; [d.rectangle((0, yy, VW, yy + 7), fill=C["slate"], outline=C["ink"]) for yy in (70, 236) if yy < y]


@lru_cache(None)
def marco(sp, w, h, col="tan"): c = capa(w, h); d = lapiz(c); d.rectangle((0, 0, w - 1, h - 1), fill=C["gold"], outline=C["ink"]); d.rectangle((4, 4, w - 5, h - 5), fill=C[col], outline=C["ink"]); s = capa(w - 10, h - 10); pega(s, sp, (w - 10 - sp.width) // 2, max(0, h - 10 - sp.height)); c.alpha_composite(s, (5, 5)); return c


marco = marco.__wrapped__


# ============ 2. EL BAÑO ============
def bano():
    c = Corto(M, ["Un ladrón ocupa un ayuntamiento. Y el inspector de policía le pide permiso para ir a bañarse.", "Köpenick, 1906. Un zapatero disfrazado de capitán ha detenido al alcalde, con soldados de verdad.", 41, 42, 43, 44, 45, (46, None, "Sin permiso"), 47, 48, 49, 50, (51, None, "Voigt"), 53, "Y se marchó en tren, con el dinero en una bolsa. La historia entera está en el vídeo completo."], {0: .4, 1: .3, 3: .3, 6: .4, 12: .3, 13: .5})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def banera_v(im, t, y=150, g="pillo"):
        d = lapiz(im); d.rectangle((0, 0, VW, VH), fill=C["ice"]); [d.rectangle((x, yy, x + 23, yy + 23), outline=C["white"]) for x in range(0, VW, 24) for yy in range(0, 264, 24)]; d.rectangle((0, 252, VW, VH), fill=C["blue"]); [d.line((x, 252, x - 30, VH), fill=C["navy"]) for x in range(10, VW + 60, 30)]; pega(im, JAE(0, True, 0, g).crop((0, 0, 120, 112)), 48, y - 82); pega(im, banera(), 13, y); E.burbujas7(im, t, 24, 190, y + 14); pega(im, pato(), 150, y - 8 + 3 * math.sin(t * 4)); return im

    def gancho(t):
        b, e = q(0, "Y el inspector") - .1, q(0, "le pide") - .1
        if t < b: im = ayuntv().copy(); bustov(im, CAP, 48, t, y=136, gesto="pillo"); base(im, 270); pega(im, saca("M"), 150, 222 - 60 * (1 - sale(t - .3, .3))); sella(im, "LADRÓN", t, q(0, "ladrón") + .1, 108, 70, "red", 6, 32); return im
        if t < e: im = encuadra(pasillo7(), X0, 60); u = sale(t - b, .3); bustov(im, JAE, int(48 + 160 * (1 - u)), t, y=134, gesto="normal"); base(im, 268); pega(im, pato(), 158, 234); rotulo_(im, "INSPECTOR DE POLICÍA", t, b + .3, 60); return im
        k = q(0, "bañarse") - .15; im = Image.new("RGBA", (VW, VH), C["ice"])
        if t > k: return tiembla(banera_v(im, t, 170), t, k, 4)
        im = encuadra(pasillo7(), X0, 60); bustov(im, CAP, -18, t, y=136, gesto="normal", mira=1); bustov(im, JAE, 114, t, .7 * abs(math.sin(t * 12)), y=140, gesto="pillo", mira=-1); base(im, 272); pega(im, pato(), 96, 238); dice(im, 5, 52, ["¿ME PUEDO", "IR A BAÑAR?"], 150, t=16); return im
    son(.05, "zas"); son(q(0, "ladrón") + .13, "sello", 1.4); son(q(0, "Y el inspector"), "zas", .8); son(q(0, "le pide"), "pop"); son(q(0, "bañarse") - .1, "chapuzon", 1.2)

    def presenta(t):
        a, b, e = q(1, "Un zapatero") - .1, q(1, "disfrazado") - .05, q(1, "ha detenido") - .1
        if t < a: im = ayuntv().copy(); rotulo_(im, "KÖPENICK", t, .05 + c.ini(1), 90, tam=16); rotulo_(im, "1906", t, q(1, "1906") - .1, 122, "cream", tam=16); return im
        if t < e:
            im = rayosv(t, "gold", "orange"); on = t > b + .25; bustov(im, CAP if on else VOI, 48, t, y=134, gesto="firme" if on else "normal"); base(im, 268)
            if not on and t > b: g = reduce(gorraza(), 116, 66); centra(im, g, 126 - 200 * (1 - sale(t - b, .25)))
            return tiembla(im, t, b + .25, 3)
        im = despv(True).copy(); [bustov(im, SOL(k, 1), (-26, 122)[k], t, y=128, gesto="firme", mira=1 - 2 * k) for k in range(2)]; bustov(im, "alcalde7", 48, t, y=136, gesto="firme"); base(im, 270, "choco", "ink", "brown"); sella(im, "DETENIDO", t, q(1, "detenido"), 108, 56, "red", 6, 24); return im
    son(c.ini(1) + .05, "pop"); son(q(1, "Un zapatero"), "zas", .7); son(q(1, "disfrazado") + .2, "golpe", 1.1); son(q(1, "ha detenido"), "zas", .7); son(q(1, "detenido") + .03, "sello", 1.2)

    def gentio(t):
        b = ep(41, "Y la policía") - .1; im = ayuntv().copy(); fila(im, 236, 4, 4, 54, "poli", b, t, True) if t > b else None; [pega(im, E._gentio(34, 2 + j), -40 - 60 * j + 3 * math.sin(t * 2 + j), 196 + 18 * j + 2 * math.sin(t * 5 + j)) for j in range(3)]; d = lapiz(im); d.rectangle((0, 300, VW, VH), fill=C["ink"]); dice(im, 50, 60, ["¿QUÉ PASA?"], 50) if t < b else None; rotulo_(im, "CIRCULEN, CIRCULEN", t, b + .3, 116, "blue", "white"); return im

    def cuidando(t):
        z = ep(42, "al ladrón") - .15; im = Image.new("RGBA", (VW, VH), C["skin3"]); d = lapiz(im); [d.line((0, y, VW, y), fill=C["brown"]) for y in range(8, VH, 9)]; d.polygon([(36, VH), (36, 74), (108, 14), (180, 74), (180, VH)], fill=C["cream"], outline=C["ink"]); d.polygon([(46, VH), (46, 78), (108, 28), (170, 78), (170, VH)], fill=C["ink"])
        if t > z: bustov(im, CAP, 48, t, y=98, gesto="pillo", dy=100 * (1 - sale(t - z, .3))); pega(im, saca("M"), 85, 196) if t > z + .25 else None
        [bustov(im, POL(k), (-22, 118)[k], t, y=152, gesto="firme", mira=0) for k in range(2)]; base(im, 286); return im

    def inspector(t):
        b = ep(43, "Quería") - .1; im = encuadra(pasillo7(), X0, 60); u = cl((t - c.ini(4)) / 1.1); x = 230 - 182 * u; bustov(im, JAE, int(x), t, y=136 - int(4 * abs(math.sin(t * 9))) * (u < 1), gesto="pillo" if t > b else "normal"); base(im, 270); pega(im, pato(), int(x) + 104, 236); rotulo_(im, "INSPECTOR DE POLICÍA", t, ep(43, "el inspector") - .1, 78) if t < b else None
        if t > b:
            g = bocadillo(188, 112, 60, True, True); p = capa(176, 100); d = lapiz(p); d.rectangle((0, 0, 176, 100), fill=C["ice"]); [d.rectangle((xx, yy, xx + 15, yy + 15), outline=C["white"]) for xx in range(0, 176, 16) for yy in range(0, 112, 16)]; pega(p, reduce(jaeckel(0, True, 0, "pillo").crop((10, 0, 110, 96)), 66, 64), 52, 8); pega(p, reduce(banera(), 150, 72), 13, 42); E.burbujas7(p, t, 24, 150, 54); pega(p, pato(), 120, 32 + 2 * math.sin(t * 3)); g.alpha_composite(p, (6, 6)); pega(im, g, 14, 8 + 130 * (1 - sale(t - b, .25)))
        return im

    def alcapitan(t):
        b = ep(44, "Así que") - .1
        if t < b: im = despv(True).copy(); bustov(im, "alcalde7", 48, t, y=134, gesto="pena"); base(im, 268, "choco", "ink", "brown"); fusiles(im, t, c.ini(5) + .1, (22, 172), 84); return im
        im = despv(True).copy(); bustov(im, CAP, -18, t, y=136, gesto="normal" if t < b + 1 else "firme", mira=1); bustov(im, JAE, 114, t, .7 * abs(math.sin(t * 12)) if b + .3 < t < b + 1.6 else 0, y=140, gesto="normal", mira=-1); base(im, 272, "choco", "ink", "brown"); pega(im, pato(), 96, 238); dice(im, 5, 52, ["¿ME PUEDO", "IR A BAÑAR?"], 150, t=16) if t > b + .3 else None; return im

    def permiso(t):
        a, b = ep(45, "con un gesto") - .1, ep(45, "le dio") - .1
        if t < b: im = rayosv(t, "blue", "navy"); bustov(im, CAP, 48, t, y=134, gesto="firme"); base(im, 268); pega(im, amplia(gesto7(int(t * 6) % 2), 2), 230 - 212 * sale(t - a, .3), 14) if t > a else None; return im
        im = banera_v(Image.new("RGBA", (VW, VH), C["ice"]), t, 170); sella(im, "PERMISO", t, b + .1, 108, 40, "green", 4, 24); rotulo_(im, "CONCEDIDO", t, b + .35, 74, "green", "white"); return im

    def dijono(t): b = ep(46, "El tesorero") - .1; im = encuadra(tesoreria(), 40, 60); pega(im, escala(gran_caja(), 1.1), 14, 34); bustov(im, E.TES, 48 if t > b else 260, t, y=134, gesto="firme", mira=-1 if int(t * 1.6) % 2 else 1, dy=100 * (1 - sale(t - b, .25))) if t > b else None; base(im, 268); dice(im, 118, 100, ["¡NO!"], 14, t=16) if t > ep(46, "dijo") else None; return im

    def superior(t):
        im = encuadra(tesoreria(), 40, 60); on = t > ep(48, "superior") - .05
        if t < c.ini(9) - .1: bustov(im, CAP, 48, t, c.boca(8, t), y=134, gesto="firme"); base(im, 268); return im
        bustov(im, CAP, -18, t, c.boca(9, t), y=136, gesto="firme", mira=1); bustov(im, E.TEM if on else E.TES, 114, t, y=136 - 5 * (on and t < ep(48, "superior") + .15), gesto="susto" if on else "firme", mira=-1); base(im, 270); rotulo_(im, "¡CLAC!", t, ep(48, "superior") - .05, 100, x=172) if on else None; return im

    def cuentas(t):
        b, e = ep(49, "El tesorero") - .1, ep(49, "Tardó") - .1; im = encuadra(tesoreria(), 40, 60)
        if t < b: bustov(im, E.TEM, 48, t, y=134, gesto="normal"); base(im, 268); dice(im, 90, 90, ["AH, BUENO."], 14); return im
        bustov(im, E.TEM, 48, t, y=112, gesto="normal", ojos=True if t % 1.6 < .8 else None); base(im, 246); pega(im, libro7(int((t - b) * 6)).crop((0, 0, 222, 76)), -3, 206); pega(im, gira(pluma_(), 7 * math.sin(t * 18)), 118 + 40 * ((t * .8) % 1), 168); k = cl((t - e) / max(.1, c.fin(10) + .2 - e)); centra(im, reloj(32, 15.9 + (k if t > e else 0)), 28); grande(im, 12, "1 HORA", 16, "white") if t > e + .4 else None; return im

    def centimos(t):
        im = mesav().copy(); centra(im, amplia(E.centimo(), 3), 96); x, y = 108 + 34 * math.sin(t * 2.4), 130 + 18 * math.cos(t * 2.9); pega(im, amplia(lupa(16), 2), x - 30, y - 30); E.rotulin(im, 108, 26, 150, "DIFERENCIA", "0,01", "red" if int(t * 5) % 2 else "gold", 16); return im

    def marcos(t): im = rayosv(t, "wine", "choco"); centra(im, amplia(monton("oro", cl((t - c.ini(12)) / .8)), 2), 118) if t > c.ini(12) + .05 else None; E.rotulin(im, 108, 40, 180, "MARCOS, MÁS O MENOS", E.miles(4000 * sale(t - c.ini(12) - .1, 1.1)), "gold", 24); return im

    def recibo(t):
        b, e = ep(53, "y él lo firmó") - .1, ep(53, "Con nombre") - .1; im = mesav().copy(); E.en_mesa(im, papel7("RECIBO", ("", "RECIBIDO: TODO", "", "", "FIRMADO:"), 184, 146), t, c.ini(13), 15, 78, 0, -230)
        if t > b: k = cl((t - b) / 1.0); d = lapiz(im); L = [(40 + z, 196 + (7 * math.sin(z * .35) + 4 * math.sin(z * .9)) * (1 - z / 180)) for z in range(0, max(2, int(130 * k)), 2)]; d.line(L, fill=C["navy"], width=2) if len(L) > 1 else None; pega(im, pluma_(), L[-1][0] - 4, L[-1][1] - 60) if k < 1 else None
        sella(im, "NOMBRE FALSO", t, e + .1, 108, 160, "red", 8, 16); return tiembla(im, t, e + .2, 3)

    def final(t):
        v = q(14, "La historia") - .1
        if t < v: im = encuadra(E._anden_t(), 40, 60); u = t - c.ini(14); x = 40 + 34 * u; pisa(im, amplia(capito("anda", int(t * 5) % 4), 2), x, 262); pega(im, saca("M"), x + 22, 204); destello(im, x + 40, 210, t * 2) if u > 1.2 else None; return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(14, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    [son(c.ini(14) + .1 + k * .36, "paso", 1.0) for k in range(7)]; son(q(14, "en tren"), "silbato", .6); son(q(14, "La historia"), "zas"); son(q(14, "La historia") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, presenta, 306), (2, 0, gentio, 314), (3, 0, cuidando, 312), (4, 0, inspector, 306), (5, 0, alcapitan, 306), (6, 0, permiso, 306), (7, 0, dijono, 304), (8, 0, superior, 304), (10, 0, cuentas, 306), (11, 0, centimos, 290), (12, 0, marcos, 300), (13, 0, recibo, 290), (14, 0, final, 300)])
    return c, S, "tango"


# ============ 3. EL PASAPORTE ============
def pasaporte():
    c = Corto(M, ["Tomó un ayuntamiento con diez soldados. Y dijo que solo quería un pasaporte.", "Berlín, 1906. Un zapatero disfrazado de capitán detiene a un alcalde y se lleva cuatro mil marcos. En el juicio, contó esta historia.", (89, "Sin papeles", None), 90, 91, 93, 95, 96, "Y hay algo peor. Cuando lo detuvieron, salió en los periódicos por qué lo había hecho.", 98, "Pero no mintió en todo. La policía lo había echado de Wismar, y allí se portaba bien. Lo contó su jefe.", "¿Tú le crees? La historia entera está en el vídeo completo."], {0: .4, 1: .25, 4: .35, 7: .45, 9: .5, 10: .4})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def juicio(t, n=0, g="normal", mira=0): im = salav().copy(); bustov(im, VOJ, 48, t, n, y=134, gesto=g, mira=mira); return base(im, 268)

    def gancho(t):
        a, b = q(0, "diez") - .1, q(0, "Y dijo") - .1
        if t < b: im = ayuntv().copy(); fila(im, 232, 5, t0=a, t=t) if t > a else None; bustov(im, CAP, 48, t, y=140, gesto="firme"); base(im, 274); grande(im, 24, "10 SOLDADOS", 16, "white") if t > a else None; return im
        k = q(0, "un pasaporte") - .1; im = juicio(t, 0, "pena"); pega(im, mano_pecho(), 88, 226 + 50 * (1 - sale(t - b - .3, .3))); base(im, 268)
        if t > k: y = 14 - 160 * (1 - sale(t - k, .5)); d = lapiz(im); [d.line((108, y + 60, 108 + 90 * math.cos(r + t), y + 60 + 90 * math.sin(r + t)), fill=C["gold"], width=2) for r in [j * math.pi / 5 for j in range(10)]]; centra(im, pasaporte7(), y)
        return im
    son(.05, "zas"); [son(q(0, "diez") + k * .06, "golpe", .5) for k in range(5)]; son(q(0, "Y dijo"), "zas", .7); son(q(0, "un pasaporte"), "brillo", 1.1)

    def presenta(t):
        a, b, e, v = q(1, "Un zapatero") - .1, q(1, "detiene") - .1, q(1, "y se lleva") - .1, q(1, "En el juicio") - .1
        if t < a: im = callev(t, "gris"); rotulo_(im, "BERLÍN, 1906", t, c.ini(1) + .05, 100, tam=16); return im
        if t < b: z = q(1, "disfrazado"); on = t > z + .2; im = rayosv(t, "gold", "orange"); bustov(im, CAP if on else VOI, 48, t, y=134, gesto="firme" if on else "normal"); base(im, 268); centra(im, reduce(gorraza(), 116, 66), 126 - 200 * (1 - sale(t - z + .05, .25))) if z - .05 < t <= z + .2 else None; return im
        if t < e: im = despv(True).copy(); [bustov(im, SOL(k, 1), (-26, 122)[k], t, y=128, gesto="firme", mira=1 - 2 * k) for k in range(2)]; bustov(im, "alcalde7", 48, t, y=136, gesto="firme"); base(im, 270, "choco", "ink", "brown"); sella(im, "DETENIDO", t, b + .25, 108, 56, "red", 6, 24); return im
        if t < v: im = rayosv(t, "wine", "choco"); centra(im, amplia(monton("oro", cl((t - e) / .6)), 2), 118); E.rotulin(im, 108, 40, 150, "MARCOS", E.miles(4000 * sale(t - e, 1.0)), "gold", 24); return im
        im = salav().copy(); [bustov(im, j, x, t, y=70, gesto="firme") for j, x in (("jf1", -10), ("jf0", 106))]; bustov(im, VOJ, 48, t, y=146, gesto="normal"); return base(im, 280)
    son(c.ini(1) + .05, "pop"); son(q(1, "Un zapatero"), "zas", .6); son(q(1, "disfrazado") + .18, "golpe"); son(q(1, "detiene") + .18, "sello", 1.2); [son(q(1, "y se lleva") + k * .1, "moneda", .6) for k in range(9)]; son(q(1, "En el juicio"), "maza", 1.0)

    def fuera(t):
        im = callev(t, "gris"); u = t - c.ini(2); pisa(im, amplia(figura("voigtg", "pie", 0, int(u * 1.8) % 2 == 1), 2), 108, 262); pega(im, amplia(maleta(), 1), 130, 232); [rotulo_(im, "¡FUERA!", t, c.ini(2) + .1 + k * .4, y, "red", "white", dx, 0, x) for k, (x, y, dx) in enumerate(((44, 86, -90), (174, 66, 90), (38, 142, -90), (176, 124, 90)))]; return im
    [son(c.ini(2) + .1 + k * .4, "golpe", .7) for k in range(4)]

    def explica(t):
        b, e = ep(90, "Fui a") - .1, ep(90, "¿Y el") - .1
        if t < b: im = cielov("dia").copy(); d = lapiz(im); d.rectangle((0, 210, VW, VH), fill=C["blue"]); [d.line(((x + t * 20) % 240 - 20, y, (x + t * 20) % 240, y), fill=C["sky"], width=2) for x, y in ((20, 226), (120, 240), (200, 232), (60, 256), (160, 270))]; v = barco(150); pega(im, v, 50 + 14 * (t - c.ini(3)), 226 - v.height + 2 * math.sin(t * 2)); E.en_mesa(im, pasaporte7(), t, c.ini(3) + .05, 60, 20, 0, -190, 5); return im
        if t < e: im = juicio(t, 0, "firme"); g = bocadillo(74, 72, 24, True, True); pega(g, pasaporte_s(), 13, 7); centra(im, g, 24 + 40 * (1 - sale(t - b, .25))); return im
        im = rayosv(t, "wine", "ink"); bustov(im, "jf1", 48, t, y=134, gesto="firme"); base(im, 262); dice(im, 34, 84, ["¿Y EL DINERO?"], 60) if t > e + .1 else None; return im

    def enlamano(t):
        b = ep(91, "en la mano") - .15; im = encuadra(tesoreria(), 40, 60); u = t - b; g = "normal" if u < .2 else "susto" if u < .7 else "pillo"; bustov(im, CAP, 48, t, y=92, gesto=g, mira=0); base(im, 226); pega(im, E.tinte_manga(), 20, 202 + 5 * (0 < u < .15)); y = -60 if u < 0 else min(187, -60 + 900 * u * u); pega(im, saca("M"), 122, y + 5 * (0 < u < .15)) if u > 0 else None; return im

    def oficina(t):
        b, e = ep(93, "En aquel") - .1, ep(93, "Se hacían") - .1
        if t < b: im = salav().copy(); [bustov(im, j, x, t, y=100, gesto="firme") for j, x in (("jf1", -10), ("jf0", 106))]; base(im, 234); sella(im, "NO CUELA", t, ep(93, "no se la"), 108, 60, "red", 7, 24); return im
        im = encuadra(pasillo7(), X0, 60); centra(im, puerta7("PASAPORTES", None), 14); bustov(im, CAP, 48, t, y=136, gesto="normal" if t < e + .2 else "susto"); base(im, 270)
        if t > e: k = min(1, (t - e) / .25); centra(im, gira(placa("EN OTRA OFICINA", "red", "cream", "red"), 8 * math.sin((t - e) * 9) * math.exp(-(t - e) * 2.5)), -20 + 96 * k)
        return im

    def tabernav(): return encuadra(taberna7(), X0, 60)

    def antro(t):
        b, e = ep(95, "Un pasaporte") - .1, ep(95, "en cualquier") - .1
        if t < b: im = salav().copy(); bustov(im, "jf1", 48, t, y=120, gesto="pillo"); return base(im, 254)
        im = tabernav().copy(); pega(im, vendedor(1.0 if t > e + .1 else 0.0), -22, 84); d = lapiz(im); d.rectangle((0, 274, VW, VH), fill=C["ink"]); dice(im, 60, 66, ["¿QUERÍA ALGO?"], 40) if t > e + .4 else None; return im

    def ejercito(t): u = t - c.ini(7); im = tabernav().copy(); bustov(im, "callen", 48, t, y=62, gesto="susto", mira=-1); base(im, 196, "choco", "ink", "brown"); E.desfile(im, t, 60 + 56 * u, 6, 262, 28, bayo=True, v=8); pisa(im, capito("anda", int(t * 8) % 4), 92 + 56 * u, 262); return im

    def peor(t):
        b = q(8, "Cuando lo") - .1
        if t < b: im = rayosv(t, "wine", "ink"); bustov(im, "anfitrion", 48, t, c.boca(8, t), gesto="normal"); return base(im)
        im = mesav().copy(); E.en_mesa(im, gotico(("LO QUE DIJO", "AL SER DETENIDO"), 196, 220, "OCTUBRE DE 1906"), t, b, 8, 36, -230, 0, 3); u = cl((t - b) / 3.2); pega(im, amplia(lupa(16), 2), 24 + 90 * abs(math.sin(u * 5)), 100 + 80 * u); return im
    son(c.ini(8), "zas", .6); son(q(8, "Cuando lo"), "papel", 1.2)

    def plan(t):
        b = ep(98, "Hay «un") - .1; im = Image.new("RGBA", (VW, VH), C["cream"]); d = lapiz(im); r = random.Random(5)
        for y in range(8, 262, 12):
            x = 8
            while x < VW - 14: w = r.randint(12, 38); (d.rectangle((x, y, min(x + w, VW - 10), y + 4), fill=C["sand" if t > b else "tan"]) if not 72 < y < 206 else None); x += w + 6
        base(im, 262)
        if t < b: E.rotulin(im, 108, 108, 208, "VECES: «PASAPORTE»", "0", "red", 32); return im
        for k, l in enumerate(("«UN VIEJO", "PLAN PARA", "CONSEGUIR", "DINERO»")): u = cl((t - b) / .4 - k); w = ancho(l, 16) // 2 + 8; d.rectangle((108 - w, 84 + k * 30, 108 - w + 2 * w * u, 106 + k * 30), fill=C["gold"]) if u > 0 else None; texto(im, 108, 87 + k * 30, l, 16, "ink", None, True)
        return im

    def wismar(t):
        a, b, e = q(10, "La policía") - .1, q(10, "y allí") - .1, q(10, "Lo contó") - .1
        if t < a: im = Image.new("RGBA", (VW, VH), C["ink"]); bustov(im, VOJ, 48, t, y=134, gesto="normal"); d = lapiz(im); d.rectangle((0, 268, VW, VH), fill=C["ink"]); return im
        if t < b: im = luz(mesav(), 108, 150, 110, "ink", 140).copy(); centra(im, papel7("POLICÍA DE WISMAR", ("", "EXPULSADO", "", "PLAZO: ESTA NOCHE"), 200, 140), 80); return im
        if t < e: im = encuadra(calido(taller7()), X0, 60); pisa(im, amplia(figura("voigt", "sentado"), 2), 60, 262); pega(im, E.libro_ab(), 84, 190); [pega(im, amplia(crio(p, z, 0, True), 2).crop((0, 0, 68, 90)), x, 176 + 2 * math.sin(t * 1.5 + x)) for p, z, x in (("mag", "choco", 122), ("sky", "tan", 164))]; d = lapiz(im); d.rectangle((0, 262, VW, VH), fill=C["choco"]); d.line((0, 262, VW, 262), fill=C["ink"], width=2); return im
        im = salav().copy(); bustov(im, "maestroj", 48, t, y=134, gesto="firme"); base(im, 268); rotulo_(im, "EL ZAPATERO DE WISMAR", t, e + .1, 96, "cream"); return im
    son(q(10, "La policía"), "papel", .9); son(q(10, "Lo contó"), "maza", .5)

    def final(t):
        v = q(11, "La historia") - .1; im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(11, t), gesto="pillo"); base(im)
        if t > v: completo(im, t, 22, 252); return im
        [pega(im, gira(contorno(s), (5, -5)[k] * math.sin(t * 4)), (30, 130)[k], 50 - 130 * (1 - rebote(t - c.ini(11) - .1 - k * .2, .35))) for k, s in enumerate((placa("SÍ", "white", "green", t=24), placa("NO", "white", "red", t=24)))]; return im
    son(c.ini(11), "zas"); [son(c.ini(11) + .2 + k * .2, "pop") for k in range(2)]; son(q(11, "La historia"), "zas"); son(q(11, "La historia") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, presenta, 306), (2, 0, fuera, 304), (3, 0, explica, 306), (4, 0, enlamano, 306), (5, 0, oficina, 306), (6, 0, antro, 306), (7, 0, ejercito, 304), (8, 0, peor, 306), (9, 0, plan, 306), (10, 0, wismar, 306), (11, 0, final, 300)])
    return c, S, "noir"


for n_ in ("banera", "libro7", "pasaporte_s", "vendedor", "taberna7", "mano_pecho"): globals()[n_] = getattr(E, n_)
CORTOS = dict(autorizacion=autorizacion, bano=bano, pasaporte=pasaporte)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
