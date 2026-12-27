"""Shorts del episodio 1 (1080x1920): soborno, maquina y pruebas.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep01_cortos.py soborno --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep01 as E
from montaje import *
from objetos import *

M = E.M; VW, VH = 216, 384; X0 = 84      # X0: columna que centra las escenas apaisadas


# ============ DECORADOS VERTICALES ============
@lru_cache(None)
def _rayos(k, a, b, cy): return rayos_bg(VW, VH, 108, cy, a, b, 12, k * math.pi / 144, 330)


def rayosv(t, a, b, cy=190, v=8): return _rayos(int(t * v) % 24, a, b, cy).copy()


def base(im, y=288, a="brown", b="choco", l="tan"):
    d = lapiz(im); d.rectangle((0, y, VW, VH), fill=C[a]); d.rectangle((0, y, VW, y + 4), fill=C[l], outline=C["ink"])
    for x in range(12, VW, 48): d.rectangle((x, y + 16, x + 36, VH - 12), outline=C[b])
    return im


@lru_cache(None)
def _cielo(tipo):
    P = dict(ocaso=[(20, "navy"), (90, "dusk"), (165, "mag"), (225, "orange"), (285, "peach")], noche=[(0, "ink"), (90, "navy"), (200, "blue"), (290, "dusk")])[tipo]; im = degradado(P, VW, VH); d = lapiz(im); r = random.Random(4)
    if tipo == "ocaso": d.ellipse((128, 170, 206, 248), fill=C["peach"]); d.ellipse((134, 176, 200, 242), fill=C["cream"])
    for _ in range(46): d.point((r.randrange(VW), r.randrange(130)), fill=C[r.choice(["cream", "sky", "white"])])
    return im


def parisv(t, h=244, tx=108, tipo="ocaso", desv=0.0, y0=0.0):
    """París en vertical. desv 0-1 deshace la torre en puntos; y0 la hunde en el suelo."""
    im = _cielo(tipo).copy(); oc = tipo == "ocaso"
    for k in range(4): pega(im, nube(k, 90, ("mag", "orange")[k % 2] if oc else ("navy", "dusk")[k % 2]), (k * 90 + t * (5 + 2 * k)) % (VW + 110) - 100, 60 + k * 30)
    pega(im, tejados(5, 420, 96, 0, *(("dusk", "navy", "peach") if oc else ("navy", "ink", "gold")), alt=(28, 52)), -10, 196)
    if h:
        tw = np.array(torre_c(h) if oc else torre_c(h, "gold", "tan", "brown"))
        if desv: by = np.tile(BAYER, (tw.shape[0] // 4 + 1, tw.shape[1] // 4 + 1))[:tw.shape[0], :tw.shape[1]]; tw[by < desv * 1.05] = 0
        tw = Image.fromarray(tw); tw = tw.crop((0, 0, tw.width, max(1, int(tw.height - y0)))); pega(im, tw, tx - tw.width // 2, 288 - h + y0)
    cer = ("choco", "ink", "gold") if oc else ("ink", "coal", "gold"); pega(im, tejados(11, 90, 90, 0, *cer, alt=(20, 40)), tx - 176, 206); pega(im, tejados(19, 120, 90, 0, *cer, alt=(20, 40)), tx + 58, 206)
    d = lapiz(im); d.rectangle((0, 288, VW, VH), fill=C["choco"]); d.line((0, 288, VW, 288), fill=C["brown"]); [d.line((0, y, VW, y), fill=C["ink"]) for y in (293, 301, 312, 328, 350)]
    return im


def bustov(im, quien, x, t, boca=0, y=156, dy=0.0, **k):
    """Personaje de medio cuerpo apoyado en y+134."""
    v = capa(140, 140); pega(v, busto(quien, boca, k.pop("parpado", None) or parpadeo(t + .5), **k), 0, 0); v = v.crop((0, 0, 140, max(1, int(134 - dy)))); pega(im, v, x, y + dy)


def sobre_grande(txt):
    c = capa(134, 80); d = lapiz(c); d.rectangle((1, 1, 130, 76), fill=C["cream"]); d.line([(1, 1), (65, 38), (130, 1)], fill=C["tan"], width=2); d.rectangle((1, 1, 130, 76), outline=C["sand"]); texto(c, 66, 50, txt, 16, "red", None, True); return contorno(contorno(c))


@lru_cache(None)
def pizarrav():
    im = Image.new("RGBA", (VW, VH), C["pine"]); d = lapiz(im); r = random.Random(2)
    for _ in range(280): x, y = r.randrange(VW), r.randrange(VH); d.line((x, y, x + r.randint(2, 9), y - 1), fill=C["green"])
    im = luz(im, 108, 150, 170, "ink", 200); d = lapiz(im); d.rectangle((0, 0, VW, 5), fill=C["tan"]); d.rectangle((0, 0, 4, VH), fill=C["tan"]); d.rectangle((VW - 5, 0, VW, VH), fill=C["tan"]); d.rectangle((0, 306, VW, VH), fill=C["brown"]); d.line((0, 306, VW, 306), fill=C["sand"]); return im


@lru_cache(None)
def _mar(): return degradado([(0, "sky"), (130, "blue"), (330, "navy")], VW, VH)


def marv(t):
    im = _mar().copy(); d = lapiz(im)
    for k in range(3): x = 30 + k * 80 + 10 * math.sin(t + k); d.polygon([(x, 0), (x + 18, 0), (x - 20, 230), (x - 52, 230)], fill=C["blue"])
    for k in range(18): y = VH + 10 - (t * (28 + k % 4 * 9) + k * 37) % (VH + 20); x = (k * 53) % VW + 3 * math.sin(t * 3 + k); r = 1 + k % 3; d.ellipse((x - r, y - r, x + r, y + r), outline=C["ice"])
    return im


# ============ 1. EL SOBORNO ============
def soborno():
    c = Corto(M, ["Este hombre vendió la Torre Eiffel. Y lo consiguió pidiendo un soborno.",
                  "Se llamaba Victor Lustig. Cuentan que, en 1925, se hizo pasar por funcionario y ofreció la torre como chatarra.",
                  "Un chatarrero estaba a punto de picar. Pero algo no le cuadraba. ¿Tanta prisa? ¿Tanto secreto?",
                  (34, "Otro timador", None), 35, 36, 37, 38, (39, None, "¿Cuánto?"),
                  "¿Y si nada de esto ocurrió? El detalle que casi nadie cuenta está en el vídeo completo."], {0: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    def gancho(t):
        v, s = q(0, "vendió") - .1, q(0, "pidiendo"); im = parisv(t, tx=66); cae(im, cartel(), t, v, 84, 84)
        bustov(im, "lustig", 90, t, dy=10 * (1 - sale(t + .1, .3)), mira=0 if t > s else -1, gesto="pillo", parpado="guiño" if t > q(0, "soborno") + .2 else None); entra(im, gira(sobre_grande("SOBORNO"), 6), t, s, 0, 128, -170, 40); return tiembla(im, t, v + .22)
    son(q(0, "vendió") + .1, "golpe"); son(q(0, "pidiendo"), "zas"); son(q(0, "soborno") + .2, "brillo")

    def conde(t):
        im = rayosv(t, "wine", "mag"); bustov(im, "lustig", 48, t, gesto="pillo"); base(im); texto(im, 108, 44, "VICTOR", 24, "cream", centro=True, sombra="ink"); texto(im, 108, 76, "LUSTIG", 24, "gold", centro=True, sombra="ink")
        entra(im, placa("PARÍS, 1925", "ink", "cream", t=16), t, q(1, "en 1925"), 10, 112, -200); sella(im, "FUNCIONARIO", t, q(1, "funcionario"), 108, 126, "green", 4); return tiembla(im, t, q(1, "funcionario") + .1)
    son(c.ini(1), "zas"); son(q(1, "en 1925"), "pop"); son(q(1, "funcionario") + .1, "sello", 1.4)

    def oferta(t):
        a = q(1, "y ofreció"); im = parisv(t); ch = q(1, "chatarra") - .15
        for k, w in enumerate("abce"):
            if t > a + k * .1: pega(im, persona(w), 2 + k * 32, 218 - 8 * abs(math.sin(cl((t - a - k * .1) / .3) * math.pi)))
        pega(im, persona("lustig", "senala", izq=True, brazo=6), 160, 218); cae(im, cartel("CHATARRA"), t, ch, 108, 100); return tiembla(im, t, ch + .22)
    [son(q(1, "y ofreció") + k * .1, "pop", .7) for k in range(4)]; son(q(1, "chatarra") + .05, "golpe", 1.2)

    def pezv(t):
        im = marv(t); m = q(2, "Pero"); at = 22 * sale(t - m, .6) if t > m else 0; pega(im, amplia(pez(ojo=-2 if t > m else 0), 2), 22 - at + 3 * math.sin(t * 2), 176 + 4 * math.sin(t * 2.6)); anzuelo(im, 188, 152 * rebote(t - c.ini(2) - .05, .8) + 3 * math.sin(t * 3), torre_c(70))
        if t < m: entra(im, placa("UN CHATARRERO", "ink", "gold", t=16), t, c.ini(2) + .1, 0, 60, 0, -90)
        for s, w, x, y in (("¿PRISA?", "¿Tanta", 10, 122), ("¿SECRETO?", "¿Tanto", 12, 74)):
            if t > q(2, w): dice(im, x, y, [s], 30, t=16)
        return im
    son(c.ini(2), "burbujas", .5); son(q(2, "¿Tanta"), "pop"); son(q(2, "¿Tanto"), "pop")

    def otro(t):
        im = Image.new("RGBA", (VW, VH), C["blue"]); h = q(3, "honrado"); pega(im, silueta(busto("lustig"), "slate", "ink"), 48, 156 + 60 * (1 - sale(t - c.ini(3) + .1, .3))); texto(im, 108, 196, "?", 24, "ice", centro=True); base(im, 288, "navy", "blue", "sky"); texto(im, 108, 42, "OTRO", 24, "white", centro=True, sombra="ink"); texto(im, 108, 72, "TIMADOR", 24, "white", centro=True, sombra="ink")
        if t > h: E.halo(im, 108, 150 + 2 * math.sin(t * 4), t); entra(im, placa("SOY HONRADO", "ink", "white", t=16), t, h, 15, 112, -220)
        return im

    def yo(t):
        im = Image.new("RGBA", (VW, VH), C["wine"]); j = q(3, "justo"); z = max(0, t - j - .3); bustov(im, "lustig", 48, t, gesto="pillo" if t > j else "normal"); base(im); texto(im, 108, 54, "LUSTIG", 24, "gold", centro=True, sombra="ink"); E.halo(im, 108 + 60 * z, 150 + 2 * math.sin(t * 4) + 500 * z * z, t)
        entra(im, placa("SOBÓRNAME", "white", "red", t=16), t, j + .4, 31, 98, 220); return im

    def quejas(t):
        n = 35 if t < c.ini(5) else 36 if t < c.ini(6) else 37; u = c.ep(n - 31, t); W37 = lambda s: q(6, s); so, tr = W37("soborno"), W37("respiró"); im = encuadra(E.cafe(), 84); f = q(4, "Que si") - .1
        bustov(im, "lustig", -16, t, mira=1, gesto="pena" if t < so else "pillo"); bustov(im, "poisson", 104, t + .7, mira=-1, gesto="susto" if so <= t < so + .5 else "normal", parpado=True if tr + .3 < t < tr + 1.4 else None); base(im)
        aguja(im, 108, 78, .82 + .02 * math.sin(t * 8) if t < tr else .82 - .72 * sale(t - tr, .9), "", "", 34); texto(im, 108, 20, "SOSPECHA", 16, "white", centro=True)
        if q(4, "quejarse") < t < f: dice(im, 8, 120, ["¡AY, SEÑOR!"], 30, t=16)
        elif f < t < c.ini(5): dice(im, 8, 86, ["EL ESTADO", "PAGA TAN", "POCO..."], 30, t=16)
        elif c.ini(5) < t < c.ini(6): dice(im, 4, 86, ["Y HAY QUE", "VESTIR BIEN,", "COMER BIEN"], 34, t=16)
        if W37("lo entendió") < t < so: entra(im, bombilla(t > W37("instante")), t, W37("lo entendió"), 152, 122, 0, 30, .2)
        if t > so: dice(im, 6, 112, ["¡UN SOBORNO!"], 150, t=16)
        return im

    def logica(t):
        im = pizarrav().copy(); d = lapiz(im); texto(im, 108, 30, "¿QUIÉN PIDE", 16, "cream", centro=True); texto(im, 108, 50, "UN SOBORNO?", 16, "cream", centro=True); d.line((14, 72, 202, 72), fill=C["mint"])
        texto(im, 108, 82, "UN TIMADOR", 16, "white", centro=True); pega(im, persona("e"), 54, 98)
        if t > q(7, "no te pide"): cruz(im, 142, 134, 18, 7)
        if t > q(7, "Eso solo"): d.line((14, 176, 202, 176), fill=C["mint"]); texto(im, 108, 186, "FUNCIONARIO", 16, "gold", centro=True); pega(im, persona("lustig"), 54, 202)
        if t > q(7, "de verdad"): visto(im, 142, 238, 18, 7)
        return im

    def final(t):
        o, v = q(9, "nada"), q(9, "está"); im = parisv(t, tx=66, tipo="noche", desv=.9 * cl((t - o) / 1.1)); bustov(im, "anfitrion", 88, t, c.boca(9, t), gesto="pillo"); lapiz(im)
        if t > v: texto(im, 108, 40, "VÍDEO", 24, "cream", centro=True, sombra="wine"); texto(im, 108, 70, "COMPLETO", 24, "gold", centro=True, sombra="wine"); y = 316 + 5 * math.sin(t * 9); flecha(im, 40, y - 22, 40, y + 12, "gold", 6)
        elif t > o: texto(im, 108, 50, "¿?", 24, "gold", centro=True, sombra="ink")
        return im
    son(q(9, "nada"), "caida"); son(q(9, "está"), "brillo")
    c.monta([(0, 0, gancho), (1, 0, conde), (1, "y ofreció", oferta, 316), (2, 0, pezv, 300), (3, 0, otro), (3, "Lustig", yo), (4, 0, quejas), (7, 0, logica, 292), (8, 0, c.rec(8, E.s_pago, X0)), (9, 0, final)])
    return c, S, "tango"


# ============ 2. LA MÁQUINA ============
def maquina():
    c = Corto(M, ["Este hombre vendía una máquina de copiar billetes. Y el banco los aceptaba.", 46, 47, 48, 49, 50, 51, 52, "¿Y sabes qué más dicen que vendió? La Torre Eiffel. Dos veces."], {0: .3, 7: .35})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    def gancho(t):
        im = rayosv(t, "pine", "green", 150, 14); b = q(0, "banco"); bustov(im, "lustig", 48, t, y=60, gesto="pillo", parpado="guiño" if t > q(0, "aceptaba") + .3 else None)
        for k in range(10):
            u = (t * .75 + k / 10) % 1; an = -math.pi / 2 + ((k * 37) % 11 - 5) * .17; pega(im, gira(E.dolar(), (k * 47) % 60 - 30 + 60 * u), 88 + 210 * u * math.cos(an), 180 + 230 * u * math.sin(an) + 260 * u * u)
        base(im, 284); pega(im, caja(t * 8, luz_=True), 28 + (int(t * 14) % 2), 182); sella(im, "VÁLIDO", t, q(0, "aceptaba"), 108, 66, "green", 7, 24); return tiembla(im, t, q(0, "aceptaba") + .1)
    [son(.1 + k * .28, "papel", .7) for k in range(10)]; son(0.05, "engranaje"); son(q(0, "aceptaba") + .1, "sello", 1.5)
    XC, YC = 28, 152

    @lru_cache(None)
    def fondo(): im = luz(Image.new("RGBA", (VW, VH), C["dusk"]), 108, 180, 110, "ink", 100); return base(im, 252)

    def cajav(t):
        im = fondo().copy(); a47, dos, esp = c.ini(2), q(2, "y salían"), q(2, "esperabas"); trab = esp < t < dos; corte = q(3, "El otro") - .3; k = sale(t - corte, .5) if t > corte else 0; g = t * (9 if trab else 1.5 if q(1, "rodillos") < t < a47 else 0) if not k else t * 2; z = (t - a47 - .3) / .9
        if 0 < z < 1: pega(im, E.dolar().crop((0, 0, 40, int(22 * (1 - cl((z - .5) * 2))) or 1)), XC + 31, YC - 6 - 56 * (1 - cl(z * 2)) + 22 * cl((z - .5) * 2))
        if t > dos and k < .5:
            for j in (0, 1): v = sale(t - dos - .15 - j * .25, .4) if t > dos + .15 + j * .25 else 0; pega(im, E.dolar(), XC + 91 + v * (j * 34 - 6), YC - 4 - v * (54 - j * 20)) if v else None
        pega(im, caja(g, k, luz_=trab), XC + (1 if trab and int(t * 14) % 2 else 0), YC)
        if t < a47:
            for s, w, w2, tx, ty in (("DE MADERA", "madera", "rodillos", 108, 196), ("RODILLOS", "rodillos", "manivelas", 72, 166), ("MANIVELAS", "manivelas", None, 178, 204)):
                if q(1, w) < t < (q(1, w2) if w2 else a47): texto(im, 108, 66, s, 16, "gold", centro=True, sombra="ink"); flecha(im, 108, 88, tx, ty, "gold", 3)
        if trab: h = 6 * (t - esp) / (dos - esp); pega(im, reloj(30, h), 76, 50); texto(im, 108, 120, f"{int(h) + 1} H", 16, "white", centro=True)
        if q(3, "auténticos") < t < corte: sella(im, "AUTÉNTICOS", t, q(3, "auténticos"), 108, 60, "green", 4)
        if q(3, "Uno") < t < corte: texto(im, 57, 98, "EL TUYO", 16, "gold", centro=True, sombra="ink")
        if k > .9:
            u = q(3, "escondido"); pega(im, E.dolar(), XC + 34, YC + 64); pega(im, E.dolar(), XC + 88, YC + 64); texto(im, 60, 100, "EL TUYO", 16, "gold", centro=True, sombra="ink"); flecha(im, 50, 122, XC + 44, YC + 62)
            if t > u: sella(im, "ESCONDIDO", t, u, 118, 58, ang=5); flecha(im, 172, 80, 152, YC + 60)
        return im

    def cuanto(t):
        im = rayosv(t, "pine", "green", 190, 12); pega(im, amplia(persona("a", "senala", brazo=2), 2), -8, 142); pega(im, amplia(persona("lustig", izq=True), 2), 112, 142); base(im, 286)
        if t > q(4, "«"): dice(im, 10, 62, ["¿CUÁNTO PIDE", "POR LA", "MÁQUINA?"], 26, t=16)
        return im
    l51 = M.cuando(51, "«trabajaba»"); espera = c.rec(6, E.s_espera, lambda t: -13 + 181 * (sale(t - l51 + .1, .35) if t > l51 - .1 else 0)); son(q(6, "«trabajaba»") - .1, "zas")

    def ficha_(t):
        f, ll = q(7, "en 1929"), q(7, "y llevaba"); im = encuadra(E.pared_ficha(), 0); bustov(im, "lustig", 48, t, y=30, gesto="pena" if t < c.fin(7) - .5 else "pillo"); b = capa(170, 44); d = lapiz(b); d.rectangle((1, 1, 168, 42), fill=C["ink"], outline=C["cream"]); texto(b, 85, 6, "CHICAGO", 16, "white", None, True); texto(b, 85, 28, "5 JULIO 1929", 8, "gold", None, True); pega(im, contorno(b), 23, 138)
        if t > ll - .1: entra(im, caja(0), t, ll - .1, 28, 172, 200); entra(im, placa("PRUEBA 1", "ink", "gold", t=16), t, ll + .4, 38, 248, 0, 140)
        return Image.blend(im, Image.new("RGBA", im.size, C["white"]), 1 - (t - f) / .22) if 0 <= t - f < .22 else im

    def torre_(t):
        a, d_ = q(8, "La Torre"), q(8, "Dos"); im = parisv(t, y0=244 * (1 - rebote(t - a + .1, .7)) if t > a - .1 else 243); bustov(im, "lustig", 112 if t > a else 48, t, gesto="pillo", dy=10 if t > a else 0, parpado="guiño" if t > d_ + .3 else None); cae(im, cartel(), t, a + .35, 92, 96); sella(im, "DOS VECES", t, d_, 84, 172, ang=8); return tiembla(im, t, d_ + .1)
    son(q(8, "La Torre"), "zas"); son(q(8, "La Torre") + .55, "golpe"); son(q(8, "Dos") + .1, "sello", 1.6)
    c.monta([(0, 0, gancho, 306), (1, 0, cajav), (4, 0, c.rec(4, E.s_banco, 74)), (4, "y entonces", cuanto), (5, 0, c.rec(5, E.s_cuanto, X0, 16)), (6, 0, espera), (7, 0, c.rec(7, E.s_chicago, X0)), (7, "en 1929", ficha_, 304), (8, 0, torre_)])
    return c, S, "maquina"


# ============ 3. ¿Y SI NO LA VENDIÓ? ============
def pruebas():
    c = Corto(M, ["¿Y si el hombre que vendió la Torre Eiffel nunca la vendió?", (2, None, "Sale en"), "Pero busca las pruebas.", 76, 77, 78, 79, 80, 82, 83, 90, 91, 92, 93, (95, "¿tú", None)], {0: .35, 2: .35, 11: .35, 13: .4})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); E.ANO_X = 236

    def gancho(t):
        n = q(0, "nunca"); im = parisv(t, tx=66, desv=.0 if t < n else .75 * cl((t - n) / .5)); cae(im, cartel(), t + .35, 0, 84, 84); bustov(im, "lustig", 90, t, gesto="pillo" if t < n else "susto", mira=0 if t < n else -1); sella(im, "¿SEGURO?", t, n, 106, 164, ang=5, tam=24); return tiembla(im, t, n + .1)
    son(.05, "golpe", .8); son(q(0, "nunca") + .1, "sello", 1.6)

    def busca(t):
        im = rayosv(t, "navy", "dusk"); a = c.ini(2); x, y = 32 + 24 * math.sin((t - a) * 3.2), 112 + 14 * math.cos((t - a) * 2.3); texto(im, 108, 56, "PRUEBAS", 24, "cream", centro=True, sombra="wine"); pega(im, amplia(lupa(30), 2), x - 24, y - 4); texto(im, x + 40, y + 42, "?", 24, "gold", centro=True, sombra="ink"); return im
    son(c.ini(2), "zas")

    def policia(t):
        im = encuadra(E.comisaria(), 84); u = c.ep(4, t); a = c.ini(4) + .5; n = q(4, "tampoco"); pega(im, archivador(sale(t - a, .5) if t > a else 0, "TORRE"), -8, 128); bustov(im, "poli", 94, t, mira=-1, gesto="normal" if t < n else "susto"); base(im); entra(im, placa("INFORMES: 0", "white", "red", t=16), t, q(4, "ningún"), 11, 92, 0, -100); return im

    def cargos(t):
        im = encuadra(E.mesa(), 84); a = c.ini(5); j = q(5, "relacionado"); k_ = capa(206, 170); d = lapiz(k_); d.rectangle((1, 1, 204, 168), fill=C["cream"]); d.rectangle((1, 1, 204, 26), fill=C["wine"]); texto(k_, 103, 7, "CARGOS", 16, "white", None, True)
        for k, (s, tt) in enumerate((("FALSIFICAR", a + .3), ("FUGARSE", a + .7), ("LA TORRE", j))):
            y = 42 + k * 42; d.rectangle((10, y, 30, y + 20), outline=C["ink"], width=2); texto(k_, 40, y + 3, s, 16, "ink" if k < 2 or t < j else "red", None); d.line((8, y + 30, 197, y + 30), fill=C["sand"])
            if t > tt and k < 2: visto(k_, 21, y + 9, 10, 4)
        pega(im, contorno(k_), 4, 62 + 200 * (1 - sale(t - a + .1, .3))); sella(im, "NUNCA", t, j + .25, 160, 226, ang=10, tam=16); return tiembla(im, t, j + .35)

    def coartada(t):
        im = pizarrav().copy(); s = q(11, "coartada")
        for y, s1, s2, w1, w2 in ((52, "SIN DENUNCIA", "LE DABA VERGÜENZA", "No hay denuncia", "porque «le"), (118, "SIN PRUEBAS", "ERA SECRETO", "No hay pruebas", "porque «era")):
            if t > q(10, w1): texto(im, 108, y, s1, 16, "white", centro=True, sombra="wine")
            if t > q(10, w2): texto(im, 108, y + 26, "> " + s2, 8, "gold", centro=True)
        sella(im, "COARTADA", t, s, 104, 188, ang=6, tam=24); sella(im, "PERFECTA", t, q(11, "perfecta"), 112, 232, ang=6, tam=24); return tiembla(im, t, q(11, "perfecta") + .1)
    son(q(11, "perfecta") + .1, "sello", 1.5)

    def voto(t):
        im = rayosv(t, "wine", "mag", 170); g = q(14, "Te leo"); bustov(im, "anfitrion", 48, t, c.boca(14, t), y=166, mira=0, gesto="pillo"); base(im, 298); texto(im, 108, 34, "¿LA VENDIÓ?", 16, "cream", centro=True, sombra="ink"); v = .5 + .28 * math.sin(t * 2.4); d = lapiz(im)
        for k, (s, col, f) in enumerate((("SÍ", "mint", v), ("NO", "red", 1 - v))): y = 62 + k * 32; w = 144 * f; d.rectangle((54, y, 202, y + 22), fill=C["ink"]); d.rectangle((56, y + 2, 56 + w, y + 20), fill=C[col]); texto(im, 30, y + 4, s, 16, "white", centro=True)
        for k in range(3):
            if t > g + k * .2: pega(im, bocadillo(54, 16, 10), 12 + k * 68, 128 + 7 * (k % 2)); [lapiz(im).line((20 + k * 68, 135 + 7 * (k % 2) + 4 * j, 56 + k * 68 - 12 * j, 135 + 7 * (k % 2) + 4 * j), fill=C["grey"]) for j in (0, 1)]
        return im
    c.monta([(0, 0, gancho), (1, 0, c.rec(1, E.s_fama, X0)), (2, 0, busca), (3, 0, c.rec(3, E.s_prensa, X0)), (4, 0, policia), (5, 0, cargos), (6, 0, c.rec(6, E.s_linea, X0, 16, (M.cuando(79, "un libro") - .1, 1.2))), (7, 0, c.rec(7, E.s_linea, X0, 16)), (8, 0, c.rec(8, E.s_fantasma, X0, 16, (M.cuando(82, "rastro"), .5))), (9, 0, c.rec(9, E.s_fantasma, X0, 16)), (10, 0, coartada, 284), (12, 0, c.rec(12, E.s_decorado, X0, 16)), (13, 0, c.rec(13, E.s_decorado, X0, 16)), (14, 0, voto, 290)])
    return c, S, "misterio"


if __name__ == "__main__":
    c, S, pieza = dict(soborno=soborno, maquina=maquina, pruebas=pruebas)[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
