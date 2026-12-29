"""Shorts del episodio 8 (1080x1920): recibo, negacion y cheque.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep08_cortos.py recibo --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep08 as E
from vertical import *
from cleveland import *
from paris import *
import vertical

M = E.M; REY = lambda *a: retrato("reynolds", *a); CAR = lambda *a: retrato("carnegie", *a)


def base(im, y=266, *a): return vertical.base(im, y, *a)


def mesab(im, y): return base(im, y, "choco", "ink", "brown")


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; sombreros y plumas asoman por arriba y por los lados."""
    o = "guiño" if guino else parpadeo(t + x * .013) if ojos is None else ojos
    if quien == "anfitrion": sp = busto("anfitrion", boca, o, mira, gesto)
    else: sp = (quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)))(E.q5(boca), o, mira, gesto)
    e = max(0, sp.height - 140); pega(im, sp.crop((0, 0, sp.width, max(1, int(134 + e - dy)))), x - (sp.width - 120) // 2, y - e + dy)


def grande(im, y, s, tam=24, col="gold", x=108): texto(im, x, y, s, tam, col, centro=True, sombra="ink")


def centra(im, sp, y, x=108): pega(im, sp, x - sp.width // 2, y)


def rotulo_(im, s, t, t0, y, fondo="gold", col="ink", dx=0, dy=-60, x=108, tam=8): p = placa(s, col, fondo, t=tam); entra(im, p, t, t0, x - p.width // 2, y, dx, dy)


def tramo(c):
    """Instante del Short en que se dice la palabra w de la frase n del episodio."""
    def f(n, w):
        k = [o[0] if o else -1 for o in c.ORI].index(n); return c.ini(k) + M.cuando(n, w) - c.ORI[k][1]
    return f


def habla(t, a, b, v=9): return .65 * abs(math.sin(t * v)) if a < t < b else 0


@lru_cache(None)
def bancov(): return encuadra(despacho8("banco"), 84, 60)


@lru_cache(None)
def salonv(): return encuadra(salon8(1), 84, 60)


@lru_cache(None)
def juiciov(): return encuadra(sala8(), 84, 60)


@lru_cache(None)
def acerov(): return encuadra(fabrica8(), 84, 60)


def pagare(w=168, h=90): return pagare8().resize((w, h), Image.NEAREST)


def recibo(w=196, h=128): return recibo8(1, 1).resize((w, h), Image.NEAREST)


@lru_cache(None)
def espalda(q):
    """Silueta de alguien visto por detrás."""
    a = np.array(retrato(q))[:78]; a[a[..., 3] > 0, :3] = Image.new("RGB", (1, 1), C["coal"]).getpixel((0, 0)); s = Image.fromarray(a); d = lapiz(s); d.rectangle((31, 37, 89, 40), fill=C["slate"]); return contorno(s, "slate")


def ja(im, x, y, t, n=3): [texto(im, x + (k % 2) * 26 - 5 * math.sin(t * 8 + k), y + k * 22 - ((t * 24) % 22), "JA", 16, "gold", centro=True, sombra="ink") for k in range(n)]


def risa(im, t, x=48, y=134): v = abs(math.sin(t * 13)); bustov(im, CAR, x, t, .6 + .4 * v, y=y, gesto="pillo", ojos=True, dy=5 * v)


def quien_es(c, k, t, a, b, e, cartel, son=None):
    """Presentación: el sitio, ella diciendo de quién es hija y el rey del acero. a, b, e: cuándo empieza cada cosa."""
    if t < a: im = encuadra(euclid(t, "tarde", 150 + 12 * (t - c.ini(k))), 60, 60); rotulo_(im, cartel[0], t, c.ini(k) + .05, 26, tam=16); rotulo_(im, cartel[1], t, c.ini(k) + .5, 58, "cream", tam=16); return im
    if t < b: im = salonv().copy(); bustov(im, CAS, 48, t, habla(t, a, b), y=134, gesto="pillo"); base(im, 268); rotulo_(im, "CASSIE CHADWICK", t, a + .1, 20); dice(im, 48, 50, ["SOY SU HIJA", "SECRETA."], 60, col="wine"); return im
    im = acerov().copy(); [humareda(im, x, y, t + x, 7, ("slate", "grey")) for x, y in ((22, 128), (196, 120))]; bustov(im, CAR, 48, t, y=134 + 0, gesto="firme", dy=90 * (1 - sale(t - b, .3))); base(im, 268); rotulo_(im, "ANDREW CARNEGIE", t, b + .1, 24); rotulo_(im, "EL REY", t, b + .5, 46, "cream", tam=16); rotulo_(im, "DEL ACERO", t, b + .6, 72, "cream", tam=16); return im


def final_(c, k, t):
    im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(k, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im


# ============ 1. EL RECIBO ============
def recibo_():
    c = Corto(M, ["Un banquero firmó este recibo. Dice que guarda cinco millones en un sobre. El recibo era auténtico. Los millones, no.", "Cleveland, 1902. Cassie Chadwick dice que es la hija secreta de Andrew Carnegie, el rey del acero. Y enseña pagarés con su firma.", 46, 47, 48, 49, 50, 51, 52, 54, (58, None, "Y si"), "Así sacó más de un millón de dólares, según casi todos. Cómo acabó está en el vídeo completo."], {0: .4, 1: .3, 10: .35, 11: .9})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        a, b, e = q(0, "Dice") - .1, q(0, "El recibo") - .1, q(0, "Los millones") - .1
        if t < a: im = rayosv(t, "navy", "blue"); bustov(im, REY, 48, t, y=136, gesto="firme"); base(im, 270); centra(im, gira(recibo8(1, round(cl((t - .5) / .7), 2)), -3), 10 - 150 * (1 - sale(t + .1, .25))); return im
        if t < b: im = rayosv(t, "wine", "dusk"); bustov(im, REY, 48, t, y=150, gesto="normal"); base(im, 284); centra(im, sobre8(), 58 - 170 * (1 - sale(t - a, .3))); E.rotulin(im, 108, 10, 196, "GUARDA", E.miles(5e6 * sale(t - a - .3, .9)) + " $"); [destello(im, x, y, t + x) for x, y in ((38, 66), (180, 80), (170, 140))]; return im
        im = rayosv(t, "navy", "ink"); centra(im, gira(recibo(), -3), 24); sella(im, "AUTÉNTICO", t, q(0, "era auténtico") + .05, 108, 128, "green", -6, 16)
        if t > e: k = sale(t - e, .25); centra(im, gira(pagare(190, 101), 3), 172 + 210 * (1 - k)); sella(im, "FALSO", t, q(0, "no.") - .05, 108, 246, "red", 7, 32)
        return tiembla(im, t, q(0, "no.") + .05, 4)
    son(.05, "papel", 1.0); son(.5, "pluma"); son(q(0, "Dice"), "zas", .7); [son(q(0, "Dice") + .3 + k * .12, "tecla", .5) for k in range(7)]; son(q(0, "era auténtico") + .1, "sello", 1.1); son(q(0, "Los millones"), "papel"); son(q(0, "no."), "sello", 1.4)

    def presenta(t):
        a, b, e = q(1, "Cassie") - .1, q(1, "de Andrew") - .1, q(1, "Y enseña") - .1
        if t < e: return quien_es(c, 1, t, a, b, e, ("CLEVELAND", "1902"))
        im = rayosv(t, "green", "pine"); bustov(im, CAS, 48, t, y=136, gesto="pillo"); base(im, 270); [entra(im, gira(pagare(126, 68), an), t, e + k * .18, x, y, 0, -120, .25) for k, (x, y, an) in enumerate(((2, 34, 12), (84, 30, -12), (42, 10, 0)))]; return im
    son(c.ini(1) + .05, "pop"); son(c.ini(1) + .5, "pop", .7); son(q(1, "Cassie"), "zas", .6); son(q(1, "de Andrew"), "golpe", .8); son(q(1, "de Andrew") + .6, "humo", .5); [son(q(1, "Y enseña") + k * .18, "papel", .8) for k in range(3)]

    def problema(t):
        a, b, e = ep(46, "Y un pagaré") - .1, ep(46, "Si intentas") - .1, ep(46, "te pillan") - .1
        if t < b: im = rayosv(t, "green", "pine"); pega(im, gira(pagare(204, 109), -4), 2, 74 + 200 * (1 - sale(t - c.ini(2), .3))); sella(im, "FALSO", t, c.ini(2) + 1.1, 150, 74, "red", 10, 24); sella(im, "PROBLEMA", t, a + .6, 108, 220, "red", -6, 24) if t > a else None; return im
        im = encuadra(taquilla("COBROS"), 84, 60); bustov(im, CAS, 48, t, y=134, gesto="normal" if t < e else "susto", mira=1 if t < e else 0); base(im, 268)
        if t < e: pega(im, pagare(96, 52), 10 + 70 * sale(t - b - .2, .5), 224); return im
        im = Image.blend(im, Image.new("RGBA", (VW, VH), C["red"]), .28 if int(t * 7) % 2 else .06); centra(im, amplia(esposas(), 2), 212 - 230 * (1 - rebote(t - e, .4))); sella(im, "PILLADA", t, e + .15, 108, 60, "red", -7, 24); return im

    def nocobro(t):
        b = ep(47, "Los guardó") - .1
        if t < b: im = rayosv(t, "gold", "orange"); bustov(im, CAS, 48, t, y=134, gesto="pillo"); base(im, 268); centra(im, amplia(bombilla(True), 2), 32 - 130 * (1 - rebote(t - c.ini(3) - .1, .4))); return im
        im = cielov("dia").copy(); d = lapiz(im); d.rectangle((0, 262, VW, VH), fill=C["tan"]); d.line((0, 262, VW, 262), fill=C["ink"]); u = t - b - .1; f = banquito8().resize((194, 180), Image.NEAREST); pega(im, f, 11, 86 + 4 * math.sin((u - .7) * 24) * (0 < u - .7 < .3)); z = cl(u / .7); s = pagare(max(8, int(150 * (1 - .7 * z))), max(6, int(80 * (1 - .7 * z)))); centra(im, s, -20 + 210 * z * z) if z < 1 else None; return im

    def llamo(t):
        b, e = ep(48, "banquero") - .1, ep(48, "y amigo") - .1; im = Image.new("RGBA", (VW, VH), C["ink"]); A = salon8(1).crop((84, 20, 300, 176)).copy(); B = encuadra(despacho8("banco"), 84, 0, 216, 226)
        E.cara(A, CAS, 20, 20, t, None, "pillo", 1, b=habla(t, 0, b)); pega(A, reduce(telefono06(), 42, 66), 152, 88); E.cara(B, "reynolds", 72, 14, t, None, "normal" if t < e else "pillo", -1, b=habla(t, e, c.fin(4), 8)); pega(B, reduce(telefono06(), 42, 66), 18, 78); d = lapiz(B); d.rectangle((0, 142, 216, 226), fill=C["ink"]); im.paste(A, (0, 0)); im.paste(B, (0, 160)); d = lapiz(im); d.rectangle((0, 154, VW, 161), fill=C["gold"], outline=C["ink"]); entra(im, placa("IRI REYNOLDS", "ink", "gold"), t, ep(48, "Iri") - .1, 104, 166, 130); return im

    def guarda(t):
        a, b, e = ep(49, "lo metió") - .1, ep(49, "y le pidió") - .1, ep(49, "que se lo") - .1; im = bancov().copy(); bustov(im, REY, -18, t, y=66, gesto="susto" if t < a else "normal", mira=1); bustov(im, CAS, 114, t, y=66, gesto="pillo", mira=-1); mesab(im, 200)
        if t < a: pega(im, gira(pagare(160, 85), -2), 26 + 200 * (1 - sale(t - c.ini(5), .3)), 186); return im
        z = cl((t - a) / .7); s = sobre8(150, 86, z >= 1); centra(im, s, 196) if z < 1 else None
        if z < 1: p = pagare(130, 70); centra(im, p.crop((0, 0, 130, max(1, int(70 * (1 - z))))), 140 + 70 * z)
        else: k = sale(t - e, .5) if t > e else 0; pega(im, s, 32 - 30 * k, 196); destello(im, 108 - 30 * k, 238, t) if t < b + .4 else None
        return im

    def lapizv(t):
        b = ep(50, "¿Le importaría") - .1; im = bancov().copy(); bustov(im, CAS, 104, t, c.boca(6, t) if t > b else 0, y=14, gesto="pillo", mira=-1); mesab(im, 148); entra(im, recibo8(0), t, c.ini(6), 10, 158, 0, 150); pega(im, lapiz8(), 122 + 5 * math.sin(t * 5), 214)
        if t > b: dice(im, 4, 40, ["¿ME LO PASA", "A TINTA?"] if t < ep(50, "y firmarlo") - .1 else ["¿Y ME LO", "FIRMA?"], 80)
        return im

    def copio(t):
        a, b = ep(51, "Lo copió") - .1, ep(51, "y lo firmó") - .1; im = mesav().copy(); k = cl((t - a) / (b - a)); f = cl((t - b) / .6); pega(im, recibo8(round(k, 2), round(f, 2)), 10, 100); x, y = (22 + 150 * ((k * 4) % 1), 122 + 14 * min(3, int(k * 4))) if f <= 0 else (104 + 92 * f, 206); pega(im, pluma_(), x, y - 56) if f < 1 else sella(im, "FIRMADO", t, b + .6, 108, 60, "navy", 8, 24); return im

    def entero(t):
        a, b, e, g = ep(52, "El papel") - .1, ep(52, "era falso") - .1, ep(52, "Pero el") - .1, ep(52, "era auténtico") - .1; im = rayosv(t, "wine", "dusk")
        if t < a: centra(im, sobre8(190, 116), 108 + 3 * math.sin(t * 5)); rotulo_(im, "EL TIMO", t, c.ini(8) + .1, 34, tam=24); rotulo_(im, "ENTERO", t, c.ini(8) + .3, 66, tam=24); return im
        centra(im, gira(pagare(190, 101), 3), 26); sella(im, "FALSO", t, b, 108, 126, "red", 8, 24)
        if t > e: k = sale(t - e, .3); centra(im, gira(recibo(176, 115), -3), 154 + 220 * (1 - k))
        sella(im, "AUTÉNTICO", t, g, 108, 262, "green", -5, 16); return im

    def pedian(t):
        b = ep(54, "Pedían") - .1; im = bancov().copy()
        if t < b:
            mesab(im, 224); pega(im, sobre8(), 32, 140); d = lapiz(im); [d.line(z, fill=C["ice"]) for z in ((33, 142, 75, 122), (33, 142, 15, 182), (33, 142, 11, 154), (65, 128, 19, 170), (49, 134, 25, 162))]; y = 90 + 14 * math.sin(t * 2); d.line((184, 0, 184, y), fill=C["grey"]); d.ellipse((180, y, 188, y + 7), fill=C["ink"]); [d.line((184, y + 3, 184 + s * 8, y + 3 + z), fill=C["ink"]) for s in (-1, 1) for z in (-4, 0, 4)]; rotulo_(im, "VISITAS: 0", t, c.ini(9) + .8, 60, "cream", tam=16); return im
        centra(im, recibo(), 14); [bustov(im, w, x, t, y=138, gesto="susto", mira=m) for w, x, m in (("bq0", -34, 1), ("bq1", 130, -1), ("bq2", 48, 0))]; base(im, 272); pega(im, lupa(24), 84 + 60 * math.sin(t * 2.4), 62 + 8 * math.sin(t * 5)); return im

    def dudaba(t):
        a = ep(58, "sacaba el recibo") - .1; im = bancov().copy(); bustov(im, "bq1", -18, t, y=76, gesto="firme" if t < a + .3 else "normal", mira=1); bustov(im, CAS, 114, t, y=76, gesto="normal" if t < a else "pillo", mira=-1); mesab(im, 210)
        if t < a: grande(im, 40, "?", 24, x=42)
        else: centra(im, gira(recibo(160, 100), -2), 184 + 170 * (1 - sale(t - a, .25)))
        return im

    def acaba(t):
        v = q(11, "Cómo") - .1
        if t > v: return final_(c, 11, t)
        im = rayosv(t, "gold", "orange"); bustov(im, CAS, 48, t, y=120, gesto="pillo"); base(im, 254); [pega(im, fajo(3), x, 236 - (k % 2) * 6) for k, x in enumerate((2, 44, 130, 172)) if t > c.ini(11) + .1 + k * .12]; vuelan(im, moneda(9), t, c.ini(11), (20, 40), (190, 260), 14, .11, 20, .5, 0); E.rotulin(im, 108, 14, 198, "SACÓ MÁS DE", E.miles(1e6 * sale(t - c.ini(11), .9)) + " $"); return im
    son(c.ini(11), "zas", .7); [son(c.ini(11) + .1 + k * .13, "moneda", .5) for k in range(12)]; son(q(11, "Cómo"), "zas"); son(q(11, "Cómo") + .3, "brillo")
    c.monta([(0, 0, gancho, 308), (1, 0, presenta, 306), (2, 0, problema, 304), (3, 0, nocobro, 304), (4, 0, llamo, 312), (5, 0, guarda, 308), (6, 0, lapizv, 310), (7, 0, copio, 304), (8, 0, entero, 310), (9, 0, pedian, 308), (10, 0, dudaba, 308), (11, 0, acaba, 300)])
    return c, S, "rag"


# ============ 2. LO NEGÓ ============
def cartav(t, L, k):
    """Primera persona: la carta que no vas a mandar."""
    im = mesav().copy(); d = lapiz(im); d.polygon([(10, 54), (204, 48), (212, 276), (4, 276)], fill=C["cream"], outline=C["ink"]); [d.line((22, y, 194, y - 1), fill=C["ice"]) for y in range(88, 270, 18)]; n = int(k * sum(map(len, L))); g = (22, 70)
    for j, l in enumerate(L): f = l[:max(0, n)]; n -= len(l); texto(im, 22, 70 + j * 28, f, 16, "navy", None) if f else None; g = (22 + ancho(f, 16), 86 + j * 28) if f else g
    pega(im, pluma_(), min(178, g[0] + 2), g[1] - 60 + 2 * math.sin(t * 20) * (k < 1)); return im


def negacion():
    c = Corto(M, ["Este millonario dice que no conoce a esta mujer. Y un banquero piensa: entonces es verdad.", "Cleveland, 1904. Cassie Chadwick dice que es la hija secreta de Andrew Carnegie, el rey del acero. Y un banquero, Reynolds, le guarda cinco millones en un sobre.", 5, 59, 60, 61, 62, 90, 93, 94, 95, "Luego se abrió el sobre. Lo que había dentro está en el vídeo completo."], {0: .4, 1: .3, 6: .4, 10: .35, 11: .9})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def gancho(t):
        b, e, g = q(0, "a esta") - .1, q(0, "Y un") - .1, q(0, "entonces") - .1
        if t < b: im = rayosv(t, "slate", "coal"); m = int(round(math.sin(t * 8))) if t > .6 else 0; bustov(im, CAR, 48 + 4 * m, t, y=134, gesto="firme", mira=m); base(im, 268); dice(im, 34, 40, ["NO LA", "CONOZCO."], 60, t=16) if t > .3 else None; return im
        if t < e: im = rayosv(t, "mag", "dusk"); bustov(im, CAS, 48, t, y=134, gesto="pillo", guino=t > e - .35); return base(im, 268)
        im = bancov().copy() if t < g else rayosv(t, "gold", "orange"); bustov(im, REY, 48, t, y=134, gesto="normal" if t < g else "pillo", guino=t > g + .4); base(im, 268)
        if t < g: [E.engrana(im, 108 + a, 78 + z, r, t * v) for a, z, r, v in ((-26, 0, 17, 2.4), (6, 10, 12, -3.2), (32, -6, 15, 2.8))]; return im
        sella(im, "¡VERDAD!", t, g + .1, 108, 76, "green", -5, 24); return tiembla(im, t, g + .12, 4)
    son(.05, "zas"); son(.3, "pop", 1.1); son(q(0, "a esta"), "zas", .7); son(q(0, "Y un"), "engranaje", .8); son(q(0, "entonces") + .05, "sello", 1.4)

    def presenta(t):
        a, b, e = q(1, "Cassie") - .1, q(1, "de Andrew") - .1, q(1, "Y un banquero") - .1
        if t < e: return quien_es(c, 1, t, a, b, e, ("CLEVELAND", "1904"))
        z = q(1, "le guarda") - .1; im = bancov().copy(); bustov(im, REY, 48, t, y=100, gesto="normal" if t < z else "firme"); mesab(im, 234); rotulo_(im, "REYNOLDS, BANQUERO", t, e + .15, 32)
        if t > z: centra(im, sobre8(), 184 + 130 * (1 - sale(t - z, .3))); E.rotulin(im, 108, 56, 196, "DENTRO DICEN QUE HAY", E.miles(5e6 * sale(t - z - .1, .9)) + " $")
        return im
    son(c.ini(1) + .05, "pop"); son(c.ini(1) + .5, "pop", .7); son(q(1, "Cassie"), "zas", .6); son(q(1, "de Andrew"), "golpe", .8); son(q(1, "Y un banquero"), "zas", .6); son(q(1, "le guarda"), "papel"); [son(q(1, "le guarda") + .1 + k * .12, "tecla", .5) for k in range(7)]

    def facil(t):
        a, b, e = ep(5, "Bastaba") - .1, ep(5, "Que sepamos") - .1, ep(5, "ningún") - .1
        if t < a: im = rayosv(t, "blue", "navy"); entra(im, E.sobre5("MR. CARNEGIE"), t, c.ini(2), 23, 100, -240); rotulo_(im, "SELLO: 2 CENTAVOS", t, c.ini(2) + .5, 216, dy=90); return im
        if t < b:
            u = t - a; im = encuadra(quinta8(), 124, 60); pisa(im, figura("abog8b", "anda" if u < .8 else "senala", int(t * 7) % 4), 36 + 90 * cl(u / .8), 246)
            if u > .8: dice(im, 30, 146, ["¿ES SU HIJA?"], 70)
            return im
        im = bancov().copy(); m = -1 if int(t * .9) % 2 else 1; [bustov(im, f"bq{k}", x, t, .2 if t > e and int(t * 3 + k) % 2 else 0, y=y, mira=m if t > e else 0) for k, x, y in ((0, -26, 96), (1, 122, 96), (2, 48, 134))]; base(im, 268)
        if t > e: [texto(im, x, 70 - ((t * 20 + k * 13) % 22), "~", 16, "gold", centro=True) for k, x in enumerate((34, 108, 182))]; sella(im, "NINGUNO", t, ep(5, "lo hizo") - .05, 108, 72, "red", 8, 24)
        return im

    def sitio(t):
        b, e, g = ep(59, "Eres") - .1, ep(59, "¿Qué haces") - .1, ep(59, "Muy señor") - .1
        if t < b: im = rayosv(t, "red", "wine"); bustov(im, "anfitrion", 48, t, c.boca(3, t), gesto="pillo"); return base(im)
        if t < e: im = bancov().copy(); d = lapiz(im); d.rounded_rectangle((38, 112, 178, 280), 16, fill=C["wine"], outline=C["ink"]); [d.ellipse((x, y, x + 4, y + 4), fill=C["gold"]) for x in range(54, 172, 22) for y in (130, 156, 182)]; mesab(im, 214); rotulo_(im, "BANQUERO:", t, b + .1, 40, tam=16); rotulo_(im, "TÚ", t, b + .35, 72, "cream", tam=24); return im
        return cartav(t, ("MUY SEÑOR", "MÍO:"), cl((t - g) / .9) if t > g else 0)

    def hija(t): return cartav(t, ("MUY SEÑOR", "MÍO:", "¿TIENE", "USTED UNA", "HIJA POR", "AHÍ?"), .325 + .675 * cl((t - c.ini(4)) / (c.fin(4) - c.ini(4))))

    def callas(t):
        a, b, e = ep(61, "Te callas") - .1, ep(61, "Por educación") - .1, ep(61, "Y porque") - .1
        if t < a: im = mesav().copy(); z = cl((t - c.ini(5)) / .35); r_ = int(84 - 50 * z); d = lapiz(im); R = random.Random(4); P0 = [(108 + (r_ + R.randint(-8, 8)) * math.cos(j * .52), 170 + (r_ + R.randint(-8, 8)) * math.sin(j * .52)) for j in range(12)]; d.polygon(P0, fill=C["cream"], outline=C["ink"]); [d.line((P0[j], P0[(j + 5) % 12]), fill=C["sand"], width=2) for j in range(6)]; sella(im, "NO", t, c.ini(5) + .15, 108, 74, "red", 8, 32); return im
        im = bancov().copy(); bustov(im, "bq2", 48, t, y=134, gesto="firme" if t < e else "pillo"); centra(im, amplia(candado(), 2), 204 - 230 * (1 - rebote(t - a, .35))); base(im, 268); [rotulo_(im, z, t, b, y, "cream", tam=16) for z, y in (("POR", 34), ("EDUCACIÓN", 60))] if t > b else None
        if t > e: [pega(im, moneda(8), 6 + (j * 53) % 196, (j * 47 + (t - e) * 210) % 290 - 24) for j in range(12) if not 50 < 6 + (j * 53) % 196 < 150]
        return im

    def unica(t):
        b, e = ep(62, "era justo") - .1, ep(62, "no podía") - .1; im = rayosv(t, "dusk", "ink"); d = lapiz(im); E.tapada(im, 108, 266, 0, t)
        if t > b: y = 228 - 30 * sale(t - b, .3); d = lapiz(im); d.line((22, y, 194, y), fill=C["red"], width=5); [(d.line((x, y - 8, x, 274), fill=C["gold"], width=4), d.ellipse((x - 5, y - 14, x + 5, y - 5), fill=C["gold"], outline=C["ink"])) for x in (22, 194)]
        base(im, 272); grande(im, 40, "LA PREGUNTA", 16, "cream"); sella(im, "MALA EDUCACIÓN", t, e, 108, 104, "red", 4, 8); return im

    def hicieron(t):
        a, b, e = ep(90, "hicieron") - .1, ep(90, "Carnegie contestó") - .1, ep(90, "No conocía") - .1; im = encuadra(pared("green", "pine"), 84, 60)
        if t < b: [bustov(im, w, x, t, .5 * abs(math.sin(t * 10 + x)), y=y, mira=m) for w, x, y, m in (("m81", -26, 100, 1), ("gacet9", 122, 100, -1), ("gacet8", 48, 134, 0))]; base(im, 268); dice(im, 8, 36, ["¿ES SU HIJA?"], 90, t=16) if t > a + .2 else None; return im
        bustov(im, CAR, 48, t, habla(t, e, c.fin(7)), y=134, gesto="normal" if t < e else "firme"); base(im, 268); dice(im, 34, 40, ["NO LA", "CONOZCO."], 60, t=16) if t > e else None
        return Image.blend(im, Image.new("RGBA", (VW, VH), C["white"]), .5) if int(t * 7) % 5 == 0 and t < e else im

    @lru_cache(None)
    def tablon():
        im = Image.new("RGBA", (VW, VH), C["brown"]); d = lapiz(im); d.rectangle((6, 8, 209, 340), fill=C["tan"], outline=C["ink"]); r = random.Random(3); [d.point((r.randrange(8, 208), r.randrange(10, 338)), fill=C[r.choice(("brown", "sand"))]) for _ in range(1100)]
        for x, y, f in ((14, 22, foto8("carnegie", 48, 48)), (154, 22, foto8("reynolds", 48, 48)), (84, 14, foto8(cassie, 48, 48))): d = lapiz(im); d.rectangle((x - 3, y - 3, x + 51, y + 58), fill=C["white"], outline=C["ink"]); im.alpha_composite(f, (x, y))
        return im

    def cabos(t):
        b, e, g = ep(93, "Pues no") - .1, ep(93, "Porque") - .1, ep(93, "Están") - .1
        if t < e: im = rayosv(t, "navy", "blue"); bustov(im, "anfitrion", 48, t, c.boca(8, t), gesto="normal" if t < b else "pillo"); base(im); rotulo_(im, "FIN", t, c.ini(8) + .2, 60, tam=24) if t < b else sella(im, "NO", t, b + .1, 108, 80, "red", 7, 32); return im
        im = tablon().copy(); pega(im, gira(reduce(sobre8(), 64, 40), 5), 74, 96); hilo(im, [(38, 24), (108, 18), (178, 24), (108, 116), (38, 24)], cl((t - e) / 1.8), "red"); bustov(im, REY, 48, t, y=148, gesto="normal" if t < g else "pillo"); base(im, 282); dice(im, 26, 90, ["¡DISIMULAN", "LOS DOS!"], 80, t=16) if t > g else None; return im

    def logica(t):
        b = ep(94, "Eso es") - .1; im = pizarrav().copy()
        for k, (s_, z, a) in enumerate((("ÉL: NO", "white", c.ini(9)), ("+ ELLA: NO", "white", c.ini(9) + .7), ("= SÍ", "gold", b))): texto(im, 26, 26 + k * 30, s_, 16 if k < 2 else 32, z, None) if t > a else None
        d = lapiz(im); d.line((24, 80, 190, 80), fill=C["white"], width=2) if t > b - .2 else None; bustov(im, REY, 84, t, y=140, gesto="pillo", mira=-1); base(im, 274); entra(im, fajo(5), t, b + .5, 20, 226, 0, 60); return im

    def noeschiste(t):
        b = ep(95, "Lo contó") - .1; im = rayosv(t, "slate", "ink")
        if t < b: bustov(im, "anfitrion", 48, t, c.boca(10, t), gesto="normal"); return base(im)
        pega(im, gira(prensa8(("REYNOLDS:", "«ES UN TRUCO", "PARA GUARDAR", "EL SECRETO»"), 200, 190), 2), 4, 60 + 260 * (1 - sale(t - b, .3))); return im

    def acaba(t):
        v = q(11, "Lo que") - .1
        if t > v: return final_(c, 11, t)
        im = rayosv(t, "wine", "dusk"); z = q(11, "abrió"); centra(im, sobre8(190, 116, t < z), 116 + 3 * math.sin(t * 5)); [destello(im, x, y, t + x) for x, y in ((40, 110), (170, 104), (108, 92))] if t > z else None; return tiembla(im, t, z, 3)
    son(c.ini(11), "zas", .7); son(q(11, "abrió"), "papel", 1.2); son(q(11, "Lo que"), "zas"); son(q(11, "Lo que") + .3, "brillo")
    c.monta([(0, 0, gancho, 304), (1, 0, presenta, 306), (2, 0, facil, 306), (3, 0, sitio, 306), (4, 0, hija, 312), (5, 0, callas, 304), (6, 0, unica, 308), (7, 0, hicieron, 306), (8, 0, cabos, 312), (9, 0, logica, 308), (10, 0, noeschiste, 306), (11, 0, acaba, 300)])
    return c, S, "sigilo"


# ============ 3. EL CHEQUE ============
def cheque_():
    c = Corto(M, ["A uno de los hombres más ricos del mundo le dieron este cheque. Sesenta y cuatro dólares, por ir a un juicio y no declarar.", "Cleveland, 1904. Cassie Chadwick debe una fortuna a los bancos. Dice que es la hija secreta de Andrew Carnegie, el rey del acero.", 96, 97, 98, 115, 117, (119, None, "A ella"), (120, "Le dieron", None), 121, "¿Y la denunció? Lo que contestó está en el vídeo completo."], {0: .4, 1: .3, 4: .35, 8: .3, 9: .4, 10: .9})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def lluvia(im, t, t0): [pega(im, moneda(7, math.cos(t * 5 + j)), 4 + (j * 53) % 200, (j * 47 + (t - t0) * 130) % 300 - 24) for j in range(12) if not 46 < 4 + (j * 53) % 200 < 152]

    def cheq(im, y, k=1.0): s = cheque8().resize((210, 100), Image.NEAREST); centra(im, gira(s, -3), y - 200 * (1 - k))

    def gancho(t):
        a, b, e = q(0, "le dieron") - .1, q(0, "Sesenta") - .1, q(0, "y no") - .1
        if t < a: im = rayosv(t, "gold", "orange"); lluvia(im, t, 0); bustov(im, CAR, 48, t, y=134, gesto="firme"); centra(im, corona_(64), 96 - 90 * (1 - rebote(t - .2, .5))); base(im, 268); return im
        if t < q(0, "por ir") - .1: im = rayosv(t, "navy", "blue"); bustov(im, CAR, 48, t, y=134, gesto="normal" if t < b else "susto"); base(im, 268); cheq(im, 18, rebote(t - a, .4)); return im
        im = juiciov().copy(); bustov(im, CAR, 48, t, y=76, gesto="normal"); d = lapiz(im); d.rectangle((40, 206, 176, 300), fill=C["brown"], outline=C["ink"]); d.rectangle((32, 200, 184, 211), fill=C["tan"], outline=C["ink"]); centra(im, placa("TESTIGO", "ink", "gold", t=16), 226); d.rectangle((0, 270, VW, VH), fill=C["ink"])
        if t > e: centra(im, amplia(candado(), 2), 144 - 200 * (1 - rebote(t - e, .35)))
        return im
    son(.05, "zas"); son(.3, "brillo", .8); son(q(0, "le dieron"), "papel", 1.1); son(q(0, "Sesenta"), "golpe", .9); son(q(0, "por ir"), "maza", .8); son(q(0, "y no") + .12, "cerrojo", 1.2)

    def presenta(t):
        a, b, e = q(1, "debe") - .1, q(1, "Dice que") - .1, q(1, "de Andrew") - .1
        if t < q(1, "Cassie") - .1: return quien_es(c, 1, t, 1e9, 1e9, 1e9, ("CLEVELAND", "1904"))
        if t < b: im = rayosv(t, "green", "pine"); bustov(im, CAS, 48, t, y=126, gesto="pillo"); base(im, 260); rotulo_(im, "CASSIE CHADWICK", t, q(1, "Cassie"), 30); vuelan(im, saco8(), t, a, (0, 60), (170, 262), 8, .16, 40, .6, 0) if t > a else None; return im
        return quien_es(c, 1, t, b, e, 1e9, ("", ""))
    son(c.ini(1) + .05, "pop"); son(c.ini(1) + .5, "pop", .7); son(q(1, "Cassie"), "zas", .6); [son(q(1, "debe") + .3 + k * .17, "golpe", .5) for k in range(7)]; son(q(1, "Dice que"), "pop"); son(q(1, "de Andrew"), "golpe", .8)

    def siete(t):
        a, b = ep(96, "en la cama") - .1, ep(96, "con siete") - .1
        if t < a: im = encuadra(broadway(262), 150, 60); rotulo_(im, "NUEVA YORK", t, ep(96, "Nueva York") - .1, 40, tam=16); return im
        im = encuadra(alcoba8(), 84, 40); n = 0; Q = ((-34, 58), (130, 58), (12, 22), (84, 22)); O = (2, 3, 0, 1)
        for j in O:
            g = b + .05 + j * .13; n += t > g
            if t > g: bustov(im, f"ag{j}", Q[j][0], t, y=Q[j][1], gesto="firme", mira=1 if Q[j][0] < 48 else -1, dy=60 * (1 - sale(t - g, .2)))
        bustov(im, CASD, 48, t, y=100, gesto="normal" if t < b + .6 else "firme"); s = capa(384, 216); colcha8(s); s = s.crop((84, 0, 300, 216)); z = s.getbbox(); pega(im, s.crop((0, z[1], 216, z[3])), 0, 190); d = lapiz(im); d.rectangle((0, 190 + z[3] - z[1], VW, VH), fill=C["ink"])
        for j, x in ((4, -34), (5, 130), (6, 48)):
            g = b + .05 + j * .13; n += t > g
            if t > g: pega(im, espalda(f"ag{j}"), x, 222 + 70 * (1 - sale(t - g, .2)))
        d = lapiz(im); d.rectangle((0, 298, VW, VH), fill=C["ink"]); centra(im, placa(f"AGENTES: {n}", "ink", "cream", t=16), 8) if n else None; return im

    def oficina(t, abre, g="normal", b=0, gA="normal"):
        im = encuadra(despacho8("agentes"), 84, 60); centra(im, gran_caja(abre), 8, 118); bustov(im, CAS, -14, t, b, y=140, gesto=g, mira=1); bustov(im, "ag0", 112, t, y=144, gesto=gA, mira=-1); return base(im, 276)

    def consejo(t):
        b, z = ep(97, "Y les dio") - .1, ep(97, "caja fuerte"); im = oficina(t, 2, "normal" if t < b else "pillo"); flecha(im, 24, 60, 56, 76, "gold", 5) if 0 < t - z < 1.8 and int(t * 5) % 2 else None; return im

    def nodeberian(t): z = (t - c.ini(4)) / (c.fin(4) - c.ini(4)); return oficina(t, 2 if z < .72 else 1 if z < .92 else 0, "pillo", c.boca(4, t), "normal" if z < .5 else "susto")

    def juicio(t):
        a, b, e = ep(115, "Carnegie se") - .1, ep(115, "y la mira") - .1, ep(115, "Es la primera") - .1; im = juiciov().copy(); z = ep(115, "El juicio")
        if t < a: bustov(im, "juez8", 48, t, y=100, gesto="firme"); base(im, 234); pega(im, maza(int(26 * abs(math.sin((t - z) * 7))) if z < t < z + .5 else 0), 134, 190); rotulo_(im, "MARZO", t, c.ini(5) + .1, 30, tam=16); rotulo_(im, "1905", t, c.ini(5) + .3, 56, "cream", tam=16); return im
        bustov(im, CAR, -14, t, y=134, mira=1 if t > b else 0, dy=40 * (1 - sale(t - a, .3))); bustov(im, CAS, 112, t, y=134, mira=1); base(im, 268)
        if t > b: d = lapiz(im); [d.rectangle((78 + j * 10, 188, 83 + j * 10, 190), fill=C["gold"]) for j in range(int(6 * sale(t - b, .5)))]
        rotulo_(im, "PRIMERA VEZ", t, e, 60, tam=16); return im

    def faltas(t):
        b, e = ep(117, "Se rio") - .1, ep(117, "Estaban") - .1; im = encuadra(pared("pine", "green"), 84, 60)
        if t < b: bustov(im, CAR, 48, t, y=134, gesto="normal" if t < b - .5 else "susto"); base(im, 268); [entra(im, gira(pagare(150, 80), an), t, c.ini(6) + .3 + k * .3, x, y, 0, -130, .25) for k, (x, y, an) in enumerate(((4, 40, 8), (58, 36, -8), (32, 22, 0)))]; return im
        if t < e: risa(im, t); base(im, 268); ja(im, 24, 60, t); ja(im, 164, 60, t + .3); return im
        k = sale(t - e, .3); centra(im, pagare8("5.000.000 $", 1.0, 206, 150, True), 74 + 220 * (1 - k)); rotulo_(im, "FALTAS", t, e + .3, 30, "red", "white", tam=24); return im

    def nodeclara(t):
        im = juiciov().copy(); z = sale(t - c.ini(7) - .3, .6); bustov(im, "carnegieb", int(48 + 190 * z), t, y=76, mira=0 if z < .02 else 1); d = lapiz(im); d.rectangle((40, 206, 176, 300), fill=C["brown"], outline=C["ink"]); d.rectangle((32, 200, 184, 211), fill=C["tan"], outline=C["ink"]); centra(im, placa("TESTIGO", "ink", "gold", t=16), 226); d = lapiz(im); d.rectangle((0, 270, VW, VH), fill=C["ink"]); return im

    def molestias(t):
        im = encuadra(pared("navy", "blue"), 84, 60); bustov(im, CAR, 48, t, y=134, gesto="normal" if t < c.ini(8) + .8 else "pillo"); base(im, 268); s = cheque8("?", 180, 76); centra(im, gira(s, 3), 34 - 160 * (1 - rebote(t - c.ini(8) - .1, .4))); return im
    son(c.ini(8) + .1, "papel", 1.0)

    def valor(t):
        b = ep(121, "Fue de") - .1; im = rayosv(t, "gold", "tan"); k = rebote(t - c.ini(9) + .05, .4); cheq(im, 96, k); grande(im, 44, "64,40 $", 24, "cream"); [destello(im, x, y, t + x) for x, y in ((20, 96), (196, 90), (190, 200))]; sella(im, "¡BUENO!", t, ep(121, "buenos") - .1, 108, 236, "green", -6, 24); return im

    def acaba(t):
        v = q(10, "Lo que") - .1
        if t > v: return final_(c, 10, t)
        im = encuadra(pared("green", "pine"), 84, 60); bustov(im, "gacet9", -30, t, y=100, mira=1); bustov(im, "gacet8", 126, t, y=100, mira=-1); bustov(im, CAR, 48, t, y=134); base(im, 268); dice(im, 34, 40, ["¿LA VA A", "DENUNCIAR?"], 30, t=16); return im
    son(c.ini(10), "pop", 1.0); son(q(10, "Lo que"), "zas"); son(q(10, "Lo que") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, presenta, 306), (2, 0, siete, 326), (3, 0, consejo, 312), (4, 0, nodeberian, 312), (5, 0, juicio, 306), (6, 0, faltas, 306), (7, 0, nodeclara, 304), (8, 0, molestias, 304), (9, 0, valor, 312), (10, 0, acaba, 300)])
    return c, S, "tango"


CORTOS = dict(recibo=recibo_, negacion=negacion, cheque=cheque_)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
