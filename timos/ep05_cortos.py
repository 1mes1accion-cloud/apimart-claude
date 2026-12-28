"""Shorts del episodio 5 (1080x1920): carta, parejas y jueces.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep05_cortos.py carta --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep05 as E
from vertical import *
from lisboa import *
import vertical

M = E.M


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; dy lo baja sin pasarse de ahí."""
    o = "guiño" if guino else parpadeo(t + len(quien) * .3) if ojos is None else ojos
    sp = busto("anfitrion", boca, o, mira, gesto) if quien == "anfitrion" else retrato(quien, E.q5(boca), o, mira, gesto)
    pega(im, sp.crop((0, 0, sp.width, max(1, int(134 - dy)))), x, y + dy)


def grande(im, y, s, tam=24, col="gold", x=108): texto(im, x, y, s, tam, col, centro=True, sombra="ink")


def centra(im, sp, y, x=108): pega(im, sp, x - sp.width // 2, y)


def escala(sp, z): return sp.resize((int(sp.width * z), int(sp.height * z)), Image.NEAREST)


def tramo(c):
    """Instante del Short en que se dice la palabra w de la frase n del episodio."""
    def f(n, w):
        k = [o[0] if o else -1 for o in c.ORI].index(n); return c.ini(k) + M.cuando(n, w) - c.ORI[k][1]
    return f


@lru_cache(None)
def despachov():
    """El despacho de la imprenta en vertical; la mesa va en y=262."""
    im = Image.new("RGBA", (VW, VH), C["pine"]); d = lapiz(im); [d.line((x, 0, x, 262), fill=C["green"]) for x in range(4, VW, 10)]; d.rectangle((0, 0, VW, 6), fill=C["gold"])
    for k, (x, y) in enumerate(((12, 22), (136, 22), (12, 78), (136, 78))): pega(im, marco(amplia(notita(("mint", "blush", "sky", "gold")[k]), 1), 54, 32, "wine"), x, y)
    return im


def mesav_(im, y=262): d = lapiz(im); d.rectangle((0, y, VW, VH), fill=C["choco"]); d.rectangle((0, y, VW, y + 6), fill=C["brown"], outline=C["ink"]); d.line((0, y + 1, VW, y + 1), fill=C["tan"]); return im


def telegramav(ls, de, T, t, h=112): return telegrama5(tuple(l if t > q else " " for l, q in zip(ls, T)), de, 202, h)


# ============ 1. LA CARTA ============
def carta():
    c = Corto(M, ["Londres, 1924. Una imprenta está a punto de parar una estafa enorme. Solo tiene que mandar una carta.", "Un tal Marang le ha encargado billetes de verdad. Dice que tiene permiso del Banco de Portugal. El banco no sabe nada.", 39, 40, 41, 42, 43, 44, 45, "Y así salieron de la imprenta doscientos mil billetes auténticos. Está en el vídeo completo."], {0: .35, 1: .3, 5: .3, 6: 1.0, 8: .7})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b = q(0, "una estafa") - .1, q(0, "Solo") - .1
        if t < b:
            im = encuadra(E.calle_w(t), 150, 70); entra(im, placa("LONDRES, 1924", "ink", "gold", t=8), t, .05, 54, 22, -180)
            if t > q(0, "Una") - .1: x = 16 + 46 * (t - q(0, "Una")); pega(im, E.anda("marang", t, 9), min(150, x), 186)
            sella(im, "¡ESTAFA!", t, a, 108, 120, "red", 7, 24); return tiembla(im, t, a + .1)
        u = t - q(0, "una carta") + .1; im = (tinte(despachov(), "ink", .5) if u > 0 else despachov()).copy(); bustov(im, "waterlow", 48, t, y=128, gesto="pillo"); mesav_(im); centra(im, gira(carta5("AL BANCO"), 4 * math.sin(t * 4)), 198 + 150 * (1 - sale(u, .3))) if u > 0 else None; k = sale(u, .3); grande(im, 20, "SOLO UNA", 16, "white") if k > .5 and t > q(0, "una carta") - .1 else None; grande(im, 44, "CARTA", 32) if t > q(0, "una carta") - .1 else None; return im
    son(.05, "zas"); son(q(0, "una estafa") - .1, "sello", 1.6); son(q(0, "Solo"), "zas", .7); son(q(0, "una carta"), "papel", 1.3)

    def encargo(t):
        b, e = q(1, "Dice") - .1, q(1, "El banco no") - .1
        if t < e:
            im = despachov().copy(); bustov(im, "marang", 48, t, y=128, gesto="pillo", guino=b - .45 < t < b); mesav_(im); u = sale(t - q(1, "billetes") + .1, .3) if t > q(1, "billetes") - .1 else 0; centra(im, gira(reduce(nota(), 118, 68), 3 * math.sin(t * 3)), 202 + 160 * (1 - u)) if u else None; entra(im, placa("KAREL MARANG", "ink", "gold"), t, c.ini(1) + .1, 54, 106, -180) if t < b else None
            if t > b: dice(im, 14, 58, ["TENGO PERMISO", "DEL BANCO."], 90)
            return im
        im = encuadra(banco_pt(), X0, 46); pega(im, amplia(figura("goberna", "pie", 0, True), 1), 92, 160); d = lapiz(im); d.rectangle((-1, 104, VW, 126), fill=C["cream"], outline=C["ink"]); texto(im, 108, 111, "BANCO DE PORTUGAL", 8, "wine", centro=True); dice(im, 40, 136, ["¿QUÉ BILLETES?"], 66) if t > e + .35 else None; pajaros(im, t); grande(im, 20, "EL BANCO", 16, "white"); return im
    son(c.ini(1), "zas", .7); son(q(1, "billetes"), "papel", 1.2); son(q(1, "Dice"), "pop"); son(q(1, "El banco no"), "zas", .7); son(q(1, "El banco no") + .4, "pop", 1.2)

    def huele(t):
        a, b, e = ep(39, "se olió") - .1, ep(39, "y mandó") - .1, ep(39, "«El Banco") - .1
        if t < b: im = encuadra(lisboa(t, "dia", 90, False), X0, 60); bustov(im, "romer", 48, t, gesto="normal" if t < a else "firme", y=142); base(im, 276, "slate", "coal", "grey"); entra(im, placa("EL HOMBRE DE LISBOA", "ink", "gold"), t, c.ini(2) + .2, 30, 32, 0, -60); dice(im, 34, 106, ["ESTO HUELE RARO"], 74) if t > a else None; return im
        if t < e: im = mapa_europa(("londres", "lisboa")).copy(); k = cl((t - b) / max(.4, e - b - .1)); x, y = ruta(im, [EUROPA["lisboa"], (60, 130), (100, 84), EUROPA["londres"]], k); texto(im, 84, 168, "LISBOA", 8, "wine", "cream"); texto(im, 150, 56, "LONDRES", 8, "wine", "cream"); pega(im, sobre(None, 26), x - 14, y - 20); return encuadra(im, 14, 46)
        im = encuadra(tinte(taller5(t, 3), "ink", .4), X0, 50); T = (e, ep(39, "no tiene") - .08, ep(39, "con este") - .08); centra(im, gira(telegramav(("EL BANCO DE PORTUGAL", "NO TIENE NADA QUE VER", "CON ESTE ASUNTO"), "LISBOA", T, t), 2), 90 + 190 * (1 - sale(t - e, .3))); return im

    def nohaga(t):
        T = (ep(40, "«No haga") - .1, ep(40, "no diga") - .08, ep(40, "espere") - .08, ep(40, "del caballero") - .08); im = encuadra(tinte(lisboa(t, "ocaso", 90, False), "ink", .2), X0, 60); bustov(im, "romer", 48, t, y=142, gesto="susto" if t > T[1] else "normal"); d = lapiz(im)
        if t > T[1]: d.rounded_rectangle((88, 218, 128, 232), 4, fill=C["white"], outline=C["ink"]); [d.line((x, 218, x + 5, 232), fill=C["ice"]) for x in range(92, 126, 9)]
        base(im, 276, "slate", "coal", "grey"); centra(im, telegramav(("NO HAGA NADA", "NO DIGA NADA", "ESPERE LA VISITA", "DEL CABALLERO"), "LONDRES", T, t, 114), 20 - 150 * (1 - rebote(t - c.ini(3) - .1, .45))); return im

    def asegura(t):
        b = ep(41, "Escribió") - .1
        if t < b: im = despachov().copy(); bustov(im, "waterlow", 48, t, y=128, gesto="firme", mira=(-1, 0, 1, 0)[int(t * 1.6) % 4]); mesav_(im); grande(im, 60 - 5 * abs(math.sin(t * 4)), "¿?", 48); return im
        im = mesav().copy(); L = ["AL GOBERNADOR DEL", "BANCO DE PORTUGAL:", "", "¿NOS DAN", "PERMISO?"]; n = int((t - b) * 17); O = []
        for l in L: O.append((l[:max(0, n)] or " ", "navy" if len(O) < 3 else "wine")); n -= len(l)
        centra(im, gira(hoja_letras(tuple(O), 180, 170, "WATERLOW E HIJOS", "ink", 8), 2), 46); pega(im, pluma_(), 80 + 60 * ((t - b) * .7 % 1), 90 + 14 * int((t - b) * 1.2) + 3 * math.sin(t * 20)); return im

    def bien(t): im = rayosv(t, "green", "pine"); bustov(im, "anfitrion", 48, t, c.boca(5, t), gesto="pillo"); base(im); centra(im, medalla(2), 22 - 130 * (1 - rebote(t - c.ini(5), .4))); [destello(im, x, y, t + x) for x, y in ((46, 50), (168, 40), (150, 100))]; return im

    def dacarta(t):
        a, b = ep(43, "a Marang") - .1, ep(43, "Para que") - .1
        if t < b: im = despachov().copy(); bustov(im, "waterlow", 112, t, y=128, mira=-1); bustov(im, "marang", -16, t, y=128, gesto="normal" if t < a + .3 else "pillo", mira=1); mesav_(im); k = sale(t - a, .6) if t > a else 0; pega(im, gira(escala(carta5(), .8), -6 + 10 * k), 104 - 96 * k, 210 - 16 * math.sin(k * math.pi)); return im
        u = t - b; im = tinte(despachov(), "ink", .5); centra(im, amplia(retrato("marang", 0, parpadeo(t), 0, "pillo"), 2), 40 + 60 * (1 - sale(u, .3))); base(im, 292, "choco", "ink", "brown"); centra(im, gira(escala(carta5(), 1.1), 5 + 2 * math.sin(t * 3)), 204); return luz(im, 108, 160, 230 - 60 * sale(u - .6, 1.4) if u > .6 else 230, "ink", 60)

    def respuesta(t):
        b, e = ep(44, "El gobernador") - .1, ep(44, "con mucho") - .1; im = rayosv(t, "gold", "orange")
        if t < b: k = sale(t - c.ini(7) - .3, .5); centra(im, hoja_letras((None, None, None), 120, 100, "BANCO", "wine"), 116 - 60 * k); centra(im, carta5("PARA SIR WILLIAM", 142, 74, True), 140); [destello(im, x, y, t + x) for x, y in ((30, 60), (186, 80), (108, 34))]; return im
        bustov(im, "waterlow", 48, t, y=136 - 5 * abs(math.sin(t * 6)), gesto="pillo"); base(im, 270); centra(im, hoja_letras((None, ("AUTORIZO EL PEDIDO", "ink"), ("CON MUCHO GUSTO.", "wine") if t > e else None, None), 180, 112, "SÍ", "green", 24), 20); return im

    def escrita(t): u = t - c.ini(8); im = encuadra(despacho_r(), 168, 70); centra(im, hoja_letras((None, ("CON MUCHO GUSTO", "wine"), None), 156, 78, "SÍ", "green", 16), 20); bustov(im, "reis", 48, t, y=112, gesto="pillo", guino=c.fin(8) - .5 < t < c.fin(8) + .3); s = escala(maquina_escribir(1), 1.3); centra(im, s, 178 + (int(t * 14) % 2)); d = lapiz(im); return im

    def final(t):
        v = q(9, "Está") - .1
        if t < v: im = encuadra(taller5(t), 20, 60); [pega(im, E.NOTA2(), (k * 104 + t * 90) % 416 - 104, y) for k in range(4) for y in (196,)]; k = cl((t - q(9, "doscientos") + .1) / .9); rot = t > q(9, "doscientos") - .1; E.rotulin(im, 108, 30, 186, "BILLETES AUTÉNTICOS", miles_(200000 * k), "gold", 24) if rot else None; return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(9, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    [son(c.ini(9) + k * .4, "prensa", .8) for k in range(8)]; [son(q(9, "doscientos") + k * .1, "bip", .5) for k in range(9)]; son(q(9, "Está"), "zas"); son(q(9, "Está") + .3, "brillo")
    c.monta([(0, 0, gancho, 298), (1, 0, encargo, 298), (2, 0, huele, 300), (3, 0, nohaga, 304), (4, 0, asegura, 300), (5, 0, bien, 296), (6, 0, dacarta, 306), (7, 0, respuesta, 300), (8, 0, escrita, 304), (9, 0, final, 290)])
    return c, S, "misterio"


miles_ = E.miles


# ============ 2. CUATRO PAREJAS ============
def parejas():
    c = Corto(M, ["Estos dos billetes son auténticos. Y uno de los dos es una estafa.", "En 1925, un timador engañó a la imprenta del Banco de Portugal. Y le hizo billetes a él.", 56, 57, 58, 59, "En diciembre, la policía registró su banco. Porque ya tenía banco.", 81, 82, 85, 86, 87, "Lo ayudaron la imprenta, el banco y hasta el Gobierno. Está en el vídeo completo."], {0: .35, 1: .3, 5: .4, 11: 1.1})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b = q(0, "auténticos") - .1, q(0, "Y uno") - .05; im = rayosv(t, "green" if t < b else "red", "pine" if t < b else "wine")
        for k, y in enumerate((26, 146)): z = escala(nota(), 1.25); centra(im, gira(z, (2, -2)[k] * math.sin(t * 2)), y + (4 * math.sin(t * 9 + k * 3) if t > b else 0)); sella(im, "AUTÉNTICO", t, a + k * .16, 108, y + 78, "green", (6, -5)[k], 16)
        if t > q(0, "una estafa") - .1: grande(im, 116, "¿CUÁL?", 32)
        return tiembla(im, t, q(0, "una estafa"))
    son(.05, "papel", 1.3); son(q(0, "auténticos") - .1, "sello", 1.4); son(q(0, "auténticos") + .06, "sello", 1.2); son(q(0, "una estafa") - .1, "canon", .8)

    def imprenta(t):
        b = q(1, "Y le hizo") - .1; im = encuadra(taller5(t), 20, 60)
        if t < b: bustov(im, "reis", 48, t, y=136, gesto="pillo"); base(im, 270); entra(im, placa("ALVES DOS REIS", "ink", "gold", t=8), t, q(1, "un timador") - .1, 48, 112, -190); return im
        u = t - b; bustov(im, "reis", 48, t, y=136, gesto="pillo", guino=u > 1.2); base(im, 270); [pega(im, gira(notita(w=44, h=24), int(u * 9 + k) * 45), (k * 47) % 190, -30 + ((u * 130 + k * 41) % 250)) for k in range(9)]; grande(im, 40, "¡PARA MÍ!", 24); return im
    son(q(1, "un timador"), "pop"); [son(c.ini(1) + k * .42, "prensa", .6) for k in range(12)]; son(q(1, "Y le hizo"), "zas"); [son(q(1, "Y le hizo") + .1 + k * .2, "papel", .8) for k in range(6)]

    def examinan(t):
        b = ep(56, "Lo miraron") - .1
        if t < b: s = taquilla("BANCO DE PORTUGAL").copy(); E.cara(s, "empleado", 132, 40, t, None, "normal", -1); mostrador(s); k = cl((t - c.ini(2)) / 1.6); pega(s, figura("m1", "anda" if k < 1 else "senala", int(t * 8) % 4), 40 + 44 * k, 106); pega(s, notita(), 74 + 58 * k, 134 + 8 * k); return encuadra(s, X0, 64)
        im = mesav().copy(); [centra(im, gira(escala(nota(), 1.1), (3, -2)[k]), (38, 156)[k]) for k in range(2)]; u = .5 + .5 * math.sin((t - b) * 4.2 - 1.5); pega(im, amplia(lupa(17), 2), 70 + 14 * math.sin(t * 5), 40 + 116 * u); [centra(im, placa(s, "ink", ("cream", "gold")[k]), (24, 142)[k]) for k, s in enumerate(("EL SUYO", "EL SOSPECHOSO"))]; return im

    def igual(t): im = rayosv(t, "green", "pine"); k = sale(t - c.ini(3), .4); [centra(im, escala(nota(), 1.1), (30 - 150 * (1 - k), 152 + 190 * (1 - k))[j]) for j in range(2)]; grande(im, 116, "=", 32); visto(im, 176, 140, 20, 9) if t > ep(57, "que los") else None; return im

    def anuncio(t):
        b, e = ep(58, "no circulan") - .1, ep(58, "falsos") - .05; u = t - c.ini(4); im = rayosv(t, "red", "wine"); s = E.diario5(204, 214).copy(); d = lapiz(s)
        if t > ep(58, "lo anunció") - .1:
            texto(s, 103, 54, "NOTA DEL BANCO", 8, "wine", None, True)
            if t > b: texto(s, 103, 74, "NO CIRCULAN", 16, "ink", None, True); texto(s, 103, 98, "BILLETES", 16, "ink", None, True)
            if t > e: d.rectangle((16, 122, 190, 158), fill=C["gold"]); texto(s, 103, 128, "FALSOS", 24, "red", None, True)
        [d.line((x, y, x + 54, y), fill=C["grey"]) for x in (14, 76, 138) for y in range(170, 208, 6)]; [d.line((14, y, 190, y), fill=C["grey"]) for y in range(56, 166, 8)] if t < ep(58, "lo anunció") - .1 else None
        a = (1 - sale(u, .5)) * 540; g = gira(contorno(s), round(a / 15) * 15 - 2, .2 + .76 * sale(u, .5)); centra(im, g, 136 - g.height // 2); return im

    def suena(t):
        b = ep(59, "Pero que") - .1
        if t < b:
            im = paredv("navy", "dusk").copy(); d = lapiz(im); d.rectangle((0, 262, VW, VH), fill=C["choco"]); d.line((0, 262, VW, 262), fill=C["gold"]); pega(im, E.cama(), 8, 186); s = reduce(retrato("reis", 0, True, 0, "pillo"), 60, 70).crop((8, 4, 52, 50)).rotate(70, Image.NEAREST, expand=True); pega(im, s, 20, 174); d = lapiz(im); y0 = 30 + 2 * math.sin(t * 2); [d.ellipse(e, fill=C["white"], outline=C["ink"]) for e in ((84, 164, 91, 171), (94, 146, 106, 157))]; d.rounded_rectangle((20, y0, 196, y0 + 106), 20, fill=C["white"], outline=C["ink"], width=2)
            k = int((t - c.ini(5)) / .8) % 3; centra(im, *((reduce(palacete(), 130, 74), y0 + 16) if k == 0 else (escala(barco(200), .75), y0 + 24) if k == 1 else (auto("red", "blush"), y0 + 24))); return im
        im = encuadra(banco_pt("noche"), X0, 70); on = int(t * 6) % 5 != 0; d = lapiz(im); y = 128 - 150 * (1 - rebote(t - b, .5)); d.rectangle((5, y, 211, y + 62), fill=C["ink"], outline=C["gold" if on else "tan"], width=3); [d.ellipse((x, yy, x + 4, yy + 4), fill=C["cream" if (int(t * 6) + x // 12) % 2 else "orange"]) for x in range(11, 206, 12) for yy in (y + 5, y + 53)]; texto(im, 109, y + 16, "SUS BILLETES", 16, "gold" if on else "tan", centro=True); texto(im, 109, y + 36, "SON BUENOS", 16, "gold" if on else "tan", centro=True); pega(im, amplia(figura("reis", "viva", 0, False, 0), 1), 82, 194 - 6 * abs(math.sin(t * 5))); return im

    def registro(t):
        b = q(6, "Porque") - .1; r = q(6, "registró") - .1; im = E.s_registran(M.cuando(80, "registran") - .1 + (t - r) if t > r else M.ini(80) + (t - c.ini(6)) * .9); im = encuadra(im, 60, 70); entra(im, placa("DICIEMBRE, 1925", "ink", "gold"), t, c.ini(6) + .1, 46, 30, 0, -60) if t < b else None
        if t > b: grande(im, 24, "SU BANCO", 24); flecha(im, 132, 54 + 4 * math.sin(t * 7), 132, 92 + 4 * math.sin(t * 7), "red", 7)
        return im
    [son(c.ini(6) + k * .14, "paso", .9) for k in range(8)]; son(q(6, "registró"), "golpe", 1.5); son(q(6, "registró") + .2, "papel"); son(q(6, "Porque"), "pop", 1.2)

    def desorden(t):
        b, u = ep(81, "desordenados") - .1, t - c.ini(7); im = encuadra(E.reguero(min(46, int(u * 20))), X0, 50)
        if t < b: E.rotulin(im, 108, 116, 150, "BILLETES", miles_(4000 * cl(u / 1.4)), "gold", 24); return im
        bustov(im, "reis", 48, t, y=136, gesto="pillo", mira=0); base(im, 270); dice(im, 40, 84, ["ASÍ NO LLAMAN", "LA ATENCIÓN."], 60) if t > ep(81, "para no") - .1 else None; return im

    def llama_(t): u = t - c.ini(8); z = 1 + min(2, int(cl(u / 1.3) * 2.99)); im = rayosv(t, "ink", "wine"); s = amplia(retrato("inspector", 0, u < .4, -1 if int(t * 2.4) % 2 else 1, "firme"), z); pega(im, s, 108 - 60 * z, 150 - 58 * z); return im

    def inspector(t):
        a, b = ep(85, "Campos") - .1, ep(85, "Ordenar") - .1
        if t < b: im = rayosv(t, "blue", "navy"); pega(im, silueta(retrato("inspector"), "ink"), 48, 136) if t < a else bustov(im, "inspector", 48, t, y=136, gesto="firme"); base(im, 270); entra(im, placa("CAMPOS E SÁ", "ink", "gold", t=16), t, a, 20, 28, 220); entra(im, placa("INSPECTOR", "ink", "cream"), t, a + .15, 68, 54, 220); dice(im, 62, 90, ["¿Y SI LOS ORDENO?"], 50) if t > ep(85, "lo que no") - .1 else None; return im
        im = mesav().copy(); r = random.Random(3); u = t - b
        for k in range(18): x, y = 6 + (k % 3) * 69, 22 + (k // 3) * 42; x0, y0, an = r.randint(-20, 170), r.randint(10, 240), r.randrange(0, 360, 15); w = sale(u - .2 - k * .05, .35); s = reduce(nota(f"1-B 0{4501 + k}"), 66, 36); pega(im, gira(s, int(an * (1 - w) / 15) * 15) if w < 1 else s, x0 + (x - x0) * w, y0 + (y - y0) * w)
        return im

    def cartas(t):
        im = tinte(mesav(), "pine", .35); T1 = [ep(86, "cuatro parejas") - .1 + k * .16 for k in range(4)]; T2 = [ep(87, "cuatro") - .1 + k * .16 for k in range(4)]; m = ep(87, "con el mismo") - .1
        for k in range(4):
            for j, T in enumerate((T1, T2)):
                g = sale(t - c.ini(10) - k * .06, .3); u = (t - T[k]) / .28; w = abs(math.cos(cl(u) * math.pi)); s = E.naipe(k, marca_=t > m + k * .12) if u > .5 else E.naipe(); s = reduce(s, 78, 64); s = s.resize((max(3, int(78 * w)), 64), Image.NEAREST); pega(im, s, (22, 116)[j] + (78 - s.width) // 2 + (-130, 130)[j] * (1 - g), 12 + k * 66)
        if t > m: d = lapiz(im); [d.rounded_rectangle((18, 9 + k * 66, 198, 9 + k * 66 + 66), 7, outline=C["red" if t < c.fin(11) + .2 or int(t * 4) % 2 else "gold"], width=3) for k in range(4) if t > m + k * .12]
        return im

    def final(t):
        v = q(12, "Está") - .1; im = rayosv(t, "navy", "dusk")
        if t < v:
            for k, (w, n, s) in enumerate((("la imprenta", "waterlow", "LA IMPRENTA"), ("el banco", "goberna", "EL BANCO"), ("hasta", "consulc", "EL GOBIERNO"))):
                a = q(12, w) - .1
                if t > a: x, y = (4, 118, 60)[k], (12, 12, 142)[k]; pega(im, marco(retrato(n, 0, parpadeo(t, k), 0, "pillo").crop((14, 0, 106, 100)), 94, 88, ("wine", "navy", "pine")[k]), x - 4, y - 130 * (1 - rebote(t - a, .35)) + 2); centra(im, placa(s, "ink", "gold"), y + 96, x + 47) if t > a + .25 else None
            return im
        bustov(im, "anfitrion", 48, t, c.boca(12, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    [son(q(12, w), "golpe", .7) for w in ("la imprenta", "el banco", "hasta")]; son(q(12, "Está"), "zas"); son(q(12, "Está") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, imprenta, 300), (2, 0, examinan, 304), (3, 0, igual, 300), (4, 0, anuncio, 304), (5, 0, suena, 304), (6, 0, registro, 300), (7, 0, desorden, 300), (8, 0, llama_, 304), (9, 0, inspector, 306), (10, 0, cartas, 310), (12, 0, final, 300)])
    return c, S, "tango"


# ============ 3. NUEVE JUECES ============
FILAS = [(108, 14)] + [(66 + 42 * k, 78) for k in range(3)] + [(24 + 42 * k, 142) for k in range(5)]      # centro y arriba de cada juez: 1, 3 y 5


def jueces():
    c = Corto(M, ["¿Cuánto dinero pierde alguien que puede imprimir dinero? Esto llegó a juicio.", "En 1925, un timador coló billetes auténticos en Portugal. Se los había hecho la imprenta del banco. Y el banco tuvo que cambiarlos todos.", (102, "El Banco", None), 103, 104, 105, 107, 108, 109, "¿Tú a quién le das la razón? El caso entero está en el vídeo completo."], {0: .35, 1: .4, 5: .7, 8: .6})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        b = q(0, "Esto") - .1
        if t < b: im = encuadra(tinte(taller5(t, 0), "ink", .3), X0, 60); d = lapiz(im); d.rectangle((90, 210, VW, 216), fill=C["slate"], outline=C["ink"]); [d.ellipse((x, 215, x + 10, 225), fill=C["grey"], outline=C["ink"]) for x in range(110, VW, 30)]; [pega(im, E.NOTA2(), 40 + (t * 130 + k * 100) % 300, 161) for k in range(3)]; pega(im, reduce(prensa(int(t * 12) % 8), 150, 96), -20, 124); grande(im, 24, "¿CUÁNTO", 24, "white"); grande(im, 54, "PIERDE?", 24); return im
        im = encuadra(tribunal(), X0, 60); [pega(im, reduce(juezp(k, parpadeo(t, k)), 92, 107), -8 + k * 70, 76 + (k != 1) * 12) for k in (0, 2, 1)]; base(im, 180); sella(im, "A JUICIO", t, b + .1, 108, 222, "red", 6, 24); return tiembla(im, t, b + .2)
    [son(.05 + k * .42, "prensa", .9) for k in range(8)]; son(q(0, "Esto") + .05, "maza", 1.5)

    def contexto(t):
        a, b, e = q(1, "Se los") - .1, q(1, "Y el banco") - .1, 0
        if t < a: im = encuadra(lisboa(t, "dia", 90, False), X0, 60); [E.corredor(im, (k * 58 + t * 90) % (VW + 60) - 40, 150 + (k * 13) % 20, t, k) for k in range(4)]; bustov(im, "reis", 48, t, y=150, gesto="pillo"); base(im, 284, "slate", "coal", "grey"); entra(im, placa("PORTUGAL, 1925", "ink", "gold"), t, c.ini(1) + .1, 48, 28, 0, -60); return im
        if t < b: im = encuadra(taller5(t), 20, 60); bustov(im, "waterlow", 48, t, y=136, gesto="pillo"); base(im, 270); centra(im, gira(nota(), 3 * math.sin(t * 3)), 24); return im
        s = taquilla("SE CAMBIAN BILLETES", "sand", "tan", "choco", "wine").copy(); E.cara(s, "goberna", 132, 40, t, None, "susto", -1); mostrador(s); [pega(s, figura(("m1", "m4", "m2")[k], "anda", int(t * 8 + k) % 4), 92 - k * 28 + (t * 30) % 28 - 20, 108) for k in range(3)]; [pega(s, notita(tono=("peach", "mint")[k % 2]), 120 + 170 * ((t * .8 + k / 5) % 1), 134 - 24 * math.sin(((t * .8 + k / 5) % 1) * math.pi)) for k in range(5)]; return encuadra(s, X0, 64)
    son(c.ini(1), "zas", .7); son(q(1, "Se los"), "zas", .7); [son(q(1, "Se los") + k * .42, "prensa", .6) for k in range(4)]; son(q(1, "Y el banco"), "campana", .6); [son(q(1, "Y el banco") + .1 + k * .24, "papel", .8) for k in range(7)]

    def demanda(t): im = rayosv(t, "navy", "dusk"); k = sale(t - c.ini(2), .35); bustov(im, "goberna", -16 - 130 * (1 - k), t, mira=1, gesto="firme"); bustov(im, "waterlow", 112 + 130 * (1 - k), t, mira=-1, gesto="susto"); base(im); entra(im, placa("EL BANCO", "ink", "gold"), t, c.ini(2) + .2, 8, 112, -120); entra(im, placa("LA IMPRENTA", "ink", "gold"), t, c.ini(2) + .2, 116, 112, 120); grande(im, 24, "VS", 48, "red") if t > c.ini(2) + .3 else None; sella(im, "DEMANDA", t, ep(102, "demandó") - .05, 108, 226, "red", 6, 24); return tiembla(im, t, ep(102, "demandó"))

    def pide(t):
        b, e = ep(103, "lo que valían") - .1, ep(103, "que había tenido") - .1
        if t < b: im = encuadra(tribunal(), X0, 60); bustov(im, "goberna", 48, t, gesto="firme"); base(im); E.rotulin(im, 108, 60, 204, "PIDE MÁS DE", miles_(1000000 * cl((t - c.ini(3)) / 1.0)) + " £", "gold", 16); return im
        im = rayosv(t, "slate", "coal"); z = escala(nota(), .95); centra(im, z, 40 - 160 * (1 - sale(t - b, .3))); centra(im, placa("COGE UNO DE REIS", "white", "red"), 18)
        if t > e: flecha(im, 108, 120, 108, 148 + 4 * math.sin(t * 7), "gold", 7); centra(im, z, 164 + 200 * (1 - sale(t - e, .3))); centra(im, placa("Y DA UNO LEGAL", "ink", "mint"), 250)
        return im

    def tinta(t):
        b, e = ep(104, "Papel") - .1, ep(104, "y tinta") - .1
        if t < b: im = encuadra(tribunal(), X0, 60); bustov(im, "waterlow", 48, t, gesto="pillo"); base(im); dice(im, 20, 76, ["¿Y A TI QUÉ TE", "CUESTA UN BILLETE?"], 80) if t > ep(104, "¿pero") - .1 else None; return im
        im = rayosv(t, "green", "pine"); s = capa(80, 100); d = lapiz(s); [d.rectangle((2 + k * 4, 14 - k * 5, 66 + k * 4, 92 - k * 5), fill=C["cream"], outline=C["ink"]) for k in range(3)]; pega(im, s, 18, 90 - 200 * (1 - rebote(t - b, .4))); texto(im, 56, 194, "PAPEL", 16, "white", centro=True)
        if t > e: pega(im, escala(E.tintero(), 1.3), 124, 104 - 200 * (1 - rebote(t - e, .4))); texto(im, 164, 194, "TINTA", 16, "white", centro=True); grande(im, 130, "+", 32)
        return im

    def perdido(t):
        b = ep(105, "ocho mil") - .1; im = rayosv(t, "slate", "coal"); k = cl((t - b) / 1.0); v = 1000000 * (1 - k) ** 3 + 8922 if t > b else 1000000; bustov(im, "goberna", 48, t, gesto="susto" if k == 1 else "firme"); base(im); E.rotulin(im, 108, 56, 204, "HAS PERDIDO", miles_(v) + " £", "mint" if k == 1 else "red", 24 if k == 1 else 16); return tiembla(im, t, b + 1.0)

    def banco_(im, t, k, apaga=False, gesto="firme", sube_=0): x, y = FILAS[k]; E.banca(im, t, k, x - 22, y - sube_, 44, 52, apaga, gesto=gesto)

    def tribunas(im):
        d = lapiz(im)
        for (x0, x1, y, col, s) in ((80, 136, 64, "wine", "1.º"), (40, 176, 128, "navy", "2.º"), (0, 215, 192, "pine", "3.º")): d.rectangle((x0, y, x1, y + 12), fill=C[col], outline=C["ink"]); texto(im, 108, y + 3, s, 8, "white", centro=True)

    def nueve(t):
        b, e = ep(107, "en tres") - .1, ep(107, "dieron") - .1; im = encuadra(tinte(tribunal(), "ink", .3), X0, 60); [banco_(im, t, k, sube_=130 * (1 - sale(t - c.ini(6) - .05 * k, .25))) for k in range(9)]; tribunas(im) if t > b else None
        for k, (s, col) in enumerate(E.CIFRAS if t > e else ()): a = e + .05 + k * .3; p = placa(s + " £", "ink", col, t=8); pega(im, p, 56 + (k % 2) * 104 - p.width // 2, 214 + (k // 2) * 24 + 60 * (1 - rebote(t - a, .35)) + (2 if k % 2 else -2) * math.sin(t * 4)) if t > a else None
        return im

    def tresde(t):
        b = ep(108, "le dieron") - .1; on = (2, 7, 8); im = encuadra(tinte(tribunal(), "ink", .5), X0, 60); u = t - c.ini(7)
        for k in range(9): si = k in on and u > .15 + on.index(k) * .22; banco_(im, t, k, not si, "pillo" if si else "firme", 5 * abs(math.sin(cl((u - .15) / .5) * math.pi)) if si else 0)
        tribunas(im); d = lapiz(im); [d.rounded_rectangle((FILAS[k][0] - 23, FILAS[k][1] - 4, FILAS[k][0] + 22, FILAS[k][1] + 50), 5, outline=C["gold"], width=3) for k in on if u > 1.0 and int(t * 5) % 4]; entra(im, placa("3 DE 9: PAPEL Y TINTA", "ink", "gold"), t, b, 20, 220, -220); return im

    def lores_(t):
        b, e = ep(109, "Tres votos") - .1, ep(109, "Seiscientas") - .1; im = encuadra(lores(), X0, 60); n = 5 if t > b + 1.2 else int(cl((t - b) / 1.2) * 5.99) if t > b else 0; V = (1, 1, 0, 1, 0)
        for k in (0, 1, 2, 3, 4):
            x, y = (4, 74, 144, 39, 109)[k], (82, 82, 82, 180, 180)[k]; pega(im, reduce(juezp(k, parpadeo(t, k), True, "firme"), 68, 80), x, y - (4 if k < n else 0)); d = lapiz(im)
            if k < n: d.rounded_rectangle((x + 18, y - 24, x + 50, y - 6), 5, fill=C["green" if V[k] else "red"], outline=C["ink"], width=2); texto(im, x + 35, y - 19, "SÍ" if V[k] else "NO", 8, "white", centro=True)
        base(im, 258, "wine", "choco", "gold")
        if t > e: E.rotulin(im, 108, 10, 204, "A PAGAR", miles_(610392 * cl((t - e) / .9)) + " £", "gold", 16)
        elif t > b: E.rotulin(im, 108, 10, 150, "BANCO - IMPRENTA", f"{sum(V[:n])} - {n - sum(V[:n])}", "gold", 16)
        else: entra(im, placa("LOS LORES, 1932", "ink", "gold", t=8), t, c.ini(8) + .2, 46, 26, 0, -60)
        return im

    def final(t):
        v = q(9, "El caso") - .1; im = rayosv(t, "navy", "dusk")
        if t < v:
            pega(im, con_peluca(busto("anfitrion", c.boca(9, t), parpadeo(t), 0, "pillo")).crop((0, 0, 120, 134)), 48, 132); base(im)
            for k, (s, l) in enumerate((("8.922 £", "LA IMPRENTA"), ("610.392 £", "EL BANCO"))): y = 34 - 120 * (1 - rebote(t - c.ini(9) - k * .2, .35)); p = capa(100, 66); d = lapiz(p); d.rectangle((1, 1, 98, 40), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((46, 40, 53, 65), fill=C["brown"]); texto(p, 50, 9, s, 8, "wine", None, True); texto(p, 50, 24, l, 8, "ink", None, True); pega(im, gira(contorno(p), (5, -5)[k] * math.sin(t * 4)), (4, 110)[k], y)
            return im
        bustov(im, "anfitrion", 48, t, c.boca(9, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(9), "zas"); son(c.ini(9) + .3, "pop"); son(c.ini(9) + .5, "pop"); son(q(9, "El caso"), "zas"); son(q(9, "El caso") + .3, "brillo")
    c.monta([(0, 0, gancho, 300), (1, 0, contexto, 306), (2, 0, demanda, 298), (3, 0, pide, 298), (4, 0, tinta, 298), (5, 0, perdido, 298), (6, 0, nueve, 296), (7, 0, tresde, 290), (8, 0, lores_, 300), (9, 0, final, 298)])
    return c, S, "corte"


CORTOS = dict(carta=carta, parejas=parejas, jueces=jueces)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
