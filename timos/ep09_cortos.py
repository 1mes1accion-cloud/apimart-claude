"""Shorts del episodio 9 (1080x1920): rubi, rio y experto.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep09_cortos.py rubi --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep09 as E
from vertical import *
from colorado import *
from lisboa import vagon
from colorado import _desierto, _sol9
import vertical

M = E.M; PIEDRAS = ("diamante", "rubi", "esmeralda", "zafiro", "amatista")


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, gesto="normal", mira=0, guino=False, ojos=None, dy=0):
    """Personaje de medio cuerpo apoyado en y+134; los sombreros asoman por arriba y por los lados."""
    o = "guiño" if guino else parpadeo(t + x * .013) if ojos is None else ojos
    if quien == "anfitrion": sp = busto("anfitrion", boca, o, mira, gesto)
    else: sp = E.RET(quien)(E.q5(boca), o, mira, gesto)
    e = max(0, sp.height - 140); pega(im, sp.crop((0, 0, sp.width, max(1, int(134 + e - dy)))), x - (sp.width - 120) // 2, y - e + dy)


def final_(c, k, t):
    im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(k, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im


# ============ DECORADOS ============
@lru_cache(None)
def desiertov(tipo="nieve", x=100, y=24): return amplia(_desierto(tipo), 2).crop((x, y, x + VW, y + VH))


def nievev(im, t, n=46, vel=34):
    d = lapiz(im); r = random.Random(5)
    for k in range(n): x, y, v = r.randrange(VW), r.randrange(VH), r.uniform(.6, 1.3); xx, yy = (x + 9 * math.sin(t * 1.1 + k) - t * 6 * v) % VW, (y + t * vel * v) % VH; d.rectangle((xx, yy, xx + 1 + (v > 1), yy + 1 + (v > 1)), fill=C["white"])
    return im


def tierra(im, y=276, nev=True):
    """Primer plano de tierra oscura, con su capa de nieve: ahí van los subtítulos."""
    d = lapiz(im); P = [(x, y + 4 * math.sin(x / 31 + 1)) for x in range(-4, VW + 9, 8)]; d.polygon(P + [(VW + 4, VH), (-4, VH)], fill=C["brown"]); r = random.Random(6)
    for _ in range(90): x, z = r.randrange(VW), r.randrange(y + 10, VH); w = r.randrange(1, 5); d.ellipse((x, z, x + w, z + w * .7), fill=C[r.choice(("tan", "choco", "choco", "slate"))])
    d.line(P, fill=C["white" if nev else "sand"], width=5); return im


def nevado(t, x=100): return nievev(desiertov("nieve", x).copy(), t)


@lru_cache(None)
def laminav(n, titulo):
    """Hoja del cuaderno de campo con el número de la prueba; abajo queda la mesa para los subtítulos."""
    im = vertical.base(Image.new("RGBA", (VW, VH), C["brown"]), 0, "brown", "choco", "tan"); d = lapiz(im); d.rectangle((8, 10, 212, 290), fill=C["ink"]); d.rectangle((5, 7, 209, 287), fill=C["cream"]); [d.line((7, y, 207, y), fill=C["ice"]) for y in range(56, 286, 13)]; d.ellipse((12, 12, 52, 52), fill=C["wine"], outline=C["ink"], width=2)
    texto(im, 33, 21, str(n), 24, "white", None, True); texto(im, 62, 24, "PRUEBA", 16, "wine", None); texto(im, 108, 62, titulo, 16, "ink", None, True); w = ancho(titulo, 16) // 2; d.line((108 - w, 82, 108 + w, 82), fill=C["wine"], width=3); return im


def olasv(im, t, y=210):
    """Río de tela en tres capas; la última es oscura."""
    for z, col, bo, f in ((0, "blue", "sky", 3), (26, "navy", "blue", -2.4), (58, "navy", "sky", 3.4)): P = [(x, y + z + 5 * math.sin(x / 13 + t * f)) for x in range(-4, VW + 6, 4)]; d = lapiz(im); d.polygon(P + [(VW + 6, VH), (-4, VH)], fill=C[col]); d.line(P, fill=C[bo], width=2)
    return im


def salpica(im, x, y, z, k=1.0):
    """Gotas que saltan en abanico; z son los segundos desde el chapuzón."""
    d = lapiz(im)
    for m in range(-5, 6):
        if m: xx = x + k * m * (9 + 26 * z); yy = y - k * ((230 - 14 * abs(m)) * z - 330 * z * z); r = 2 + abs(m) % 3; yy < y and d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=C["white"], outline=C["sky"])


@lru_cache(None)
def cielo9(): return degradado([(0, "sky"), (240, "ice")], VW, VH)


@lru_cache(None)
def telones9(k=0.0):
    """Marco del teatrillo; k 0 abierto, 1 cerrado."""
    c = capa(VW, VH); d = lapiz(c); w = 16 + 94 * k
    for x0, s in ((0, 1), (VW - 1, -1)): d.polygon([(x0, 10), (x0 + s * (w + 10), 10), (x0 + s * w, 90), (x0 + s * max(8, w - 10 + 10 * k), 180), (x0 + s * w, 276), (x0, 276)], fill=C["red"], outline=C["ink"]); [d.line((x0 + s * q, 12, x0 + s * q, 274), fill=C["wine"], width=2) for q in range(5, int(w) - 4, 11)]
    [d.pieslice((x, 6, x + 27, 32), 0, 180, fill=C["red"], outline=C["gold"]) for x in range(0, VW, 27)]; d.rectangle((0, 0, VW, 14), fill=C["gold"], outline=C["ink"]); d.rectangle((0, 276, VW, VH), fill=C["choco"]); d.rectangle((0, 274, VW, 282), fill=C["tan"], outline=C["ink"]); return c


def teatrov(t, bal=0.0, hunde=0.0, abre=1.0):
    """El teatrillo de la balsa en vertical. bal la inclina; hunde 0-1 baja la bolsa que cuelga del hilo."""
    im = cielo9().copy(); d = lapiz(im); pega(im, contorno(_sol9()), 30, 40 + 2 * math.sin(t)); d.line((140, 0, 140, 62), fill=C["grey"]); pega(im, nube(2, 60, "white"), 104, 56); d.polygon([(0, 220), (44, 140), (86, 176), (132, 128), (180, 172), (216, 146), (216, 230), (0, 230)], fill=C["mint"], outline=C["ink"])
    def ola(y, col, bo, f): P = [(x, y + 5 * math.sin(x / 13 + t * f) + 2 * math.sin(t * 2)) for x in range(-4, VW + 6, 4)]; d = lapiz(im); d.polygon(P + [(VW + 6, VH), (-4, VH)], fill=C[col]); d.line(P, fill=C[bo], width=2)
    ola(206, "blue", "sky", 3); b = capa(150, 120); e = lapiz(b)
    for k, w in enumerate(("arnold", "slack")): e.line((50 + 44 * k, 90, 50 + 44 * k, 119), fill=C["sand"], width=2); pega(b, figura(w, "viva" if bal and k == 0 else "pie"), 24 + 44 * k, 20)
    [e.rectangle((18 + k * 19, 90, 35 + k * 19, 100), fill=C["tan" if k % 2 else "sand"], outline=C["ink"]) for k in range(6)]; pega(b, bolsa(), 4, 52); b = b.rotate(bal * 16 * math.sin(t * 4), Image.NEAREST, center=(75, 96)); pega(im, b, 8 + 5 * math.sin(t), 118 + 3 * math.sin(t * 2.2))
    if hunde < 1: y = 84 + 150 * hunde; d = lapiz(im); d.line((174, 0, 174, y + 4), fill=C["ink"]); pega(im, bolsa(), 154 + 3 * math.sin(t * 1.7), y)
    ola(228, "navy", "blue", -2.4); ola(252, "blue", "sky", 3.4); pega(im, telones9(round(1 - abre, 2)), 0, 0); return im


def nodo(im, x, y, quien, col, r=33):
    """Medallón redondo con una cara, o con lo que se le pegue después."""
    d = lapiz(im); d.ellipse((x - r, y - r, x + r, y + r), fill=C[col], outline=C["gold"], width=2)
    if quien: pega(im, retrato(quien).crop((14, 0, 106, 100)).resize((56, 60), Image.NEAREST), x - 28, y - 32)


def sembrador(t, t0, tipo="alba"):
    """Alguien, a contraluz, tirando piedras por el desierto."""
    im = desiertov(tipo).copy(); u = t - t0; x = -30 + 34 * u; f = silueta(amplia(figura("arnold", "anda", int(t * 6) % 4), 2), "ink"); r = random.Random(3); tierra(im, 282, False); [pega(im, bruta(PIEDRAS[k % 4], 13, k), x0, 268 + (k * 5) % 9) for k, x0 in enumerate(range(8, VW, 19)) if x0 < x + 44]
    for k in range(6): q = (u * 1.6 + k / 6) % 1; pega(im, gema(PIEDRAS[k % 4], 14), x + 84 + 34 * q, 176 - 26 * math.sin(q * 3) + 90 * q * q)
    pega(im, f, x, 138); return im


@lru_cache(None)
def bahia(x=150):
    """San Francisco al atardecer desde la columna x; el cielo de arriba sale de una franja sin estrellas."""
    a = np.array(sanfran("ocaso"))
    for y in range(4):
        for k in range(4): f = a[y, k::4]; v, n = np.unique(f, axis=0, return_counts=True); f[:] = v[n.argmax()]
    return base(encuadra(sanfran("ocaso"), x, 84, cielo=Image.fromarray(a)), 288)


# ============ 1. EL RUBÍ DEL HORMIGUERO ============
def rubi_():
    c = Corto(M, ["Este geólogo ha encontrado un rubí en la puerta de un hormiguero. Y tiene cinco pruebas de que es una trampa.", "Colorado, 1872. Una empresa de diez millones de dólares dice que aquí las piedras preciosas se recogen del suelo. Y Clarence King ha ido a mirarlo de cerca.", 97, 98, 99, 100, 101, 102, 103, "Alguien había sembrado el desierto. Quién, y a cuántos ricos engañó, está en el vídeo completo."], {0: .4, 1: .3, 8: .7, 9: .9})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def monte(t, cam=270, y=66): im = nievev(vertical.cielov("dia").copy(), t); pega(im, E.MONT, -cam, y); return im

    def gancho(t):
        a, b, e = q(0, "en la puerta") - .1, q(0, "Y tiene") - .1, q(0, "de que es") - .1
        if t < a: im = nevado(t, 190); bustov(im, "kingc", 48, t, y=146, gesto="normal" if t < .5 else "susto"); tierra(im); k = rebote(t + .05, .4); s = amplia(bruta("rubi", 20, 1), 4); centra(im, s, 34 - 130 * (1 - k)); [destello(im, x, y, t * 1.4 + x) for x, y in ((76, 46), (146, 60), (110, 100))]; return im
        if t < b: im = monte(t); pega(im, amplia(bruta("rubi", 13, 1), 3), 122, 214); pega(im, hormiga(1.0, int(t * 8), ojo=1), 56 + 26 * math.sin(t * 1.6), 148); [destello(im, x, y, t * 1.4 + x) for x, y in ((130, 210), (156, 224), (136, 240))]; return im
        im = rayosv(t, "wine", "dusk"); bustov(im, "kingc", 48, t, y=142, gesto="firme"); base(im, 274); d = lapiz(im)
        for k in range(5):
            g = b + .25 + k * .14
            if t > g: x, y, r = 24 + k * 42, 92 - (20, 44, 54, 44, 20)[k], int(17 * min(1.15, rebote(t - g, .3))); d.ellipse((x - r, y - r, x + r, y + r), fill=C["gold"], outline=C["ink"], width=2); texto(im, x + 1, y - 7, str(k + 1), 16, "ink", None, True)
        sella(im, "TRAMPA", t, q(0, "trampa") - .05, 108, 116, "red", -6, 32); return tiembla(im, t, q(0, "trampa") + .05, 4)
    son(.02, "brillo", 1.1); son(q(0, "en la puerta"), "zas", .7); [son(q(0, "Y tiene") + .15 + k * .14, "pop", .8) for k in range(5)]; son(q(0, "trampa"), "sello", 1.4)

    def presenta(t):
        a, b, e = q(1, "Una empresa") - .1, q(1, "dice que") - .1, q(1, "Y Clarence") - .1
        if t < a: im = nevado(t); x = E.ve(t, c.ini(1) - .2, a - .3, -90, 74); pega(im, amplia(figura("kingc", "anda" if x < 74 else "pie", int(t * 6) % 4), 2), x, 134); tierra(im); rotulo_(im, "COLORADO", t, c.ini(1) + .05, 26, tam=24); rotulo_(im, "1872", t, q(1, "1872") - .1, 62, "cream", tam=24); return im
        if t < b: im = rayosv(t, "sky", "blue"); s = sede9(4); centra(im, s, 274 - s.height * sale(t - a, .5)); base(im, 268); E.rotulin(im, 108, 26, 198, "CAPITAL", E.miles(1e7 * cl((t - q(1, "de diez")) / .8)) + " $"); return im
        if t < e:
            im = desiertov("verano").copy(); r = random.Random(4); [(pega(im, bruta(PIEDRAS[k % 4], 16, k), x, y), destello(im, x + 8, y + 5, t + k)) for k, (x, y) in enumerate((r.randrange(6, 196), r.randrange(214, 262)) for _ in range(16))]
            [pega(im, amplia(figura(w, "sentado" if (int(t * 3 + k) % 3) else "senala"), 2), x, 128 + 8 * (int(t * 3 + k) % 3 > 0)) for k, (w, x) in enumerate((("geo1", -8), ("dir1", 104)))]; return tierra(im, 280, False)
        im = nevado(t, 180); bustov(im, "kingc", 48, t, y=146, gesto="firme"); tierra(im); s = amplia(lupa(16), 2); pega(im, s, 96 + 8 * math.sin(t * 2), 176 + 130 * (1 - sale(t - e - .3, .4))); rotulo_(im, "CLARENCE KING", t, e + .1, 30); rotulo_(im, "GEÓLOGO", t, e + .4, 54, "cream", tam=16); return im
    son(c.ini(1) + .05, "pop"); son(q(1, "1872") - .1, "pop", .7); [son(q(1, "de diez") + k * .12, "moneda", .5) for k in range(6)]; son(q(1, "se recogen"), "brillo", .7); son(q(1, "Y Clarence"), "zas", .7)

    def uno(t):
        a, b, e = ep(97, "Por cada") - .1, ep(97, "salían") - .1, ep(97, "La naturaleza") - .1
        if t < e:
            im = laminav(1, "DOCE POR UNO").copy(); t > a and E.salta(im, gema("diamante", 60), t, a, 108, 124); n = int(cl((t - b) / .9) * 12); [pega(im, bruta("rubi", 26, k), 24 + (k % 4) * 46, 164 + (k // 4) * 38) for k in range(n)]; return im
        im = rayosv(t, "sky", "blue"); centra(im, amplia(E._hoja_arbol(), 2), 22 + 4 * math.sin(t * 3)); base(im, 266); centra(im, reduce(E.abaco9(int(t * 6)), 150, 105), 190); return im

    def dos(t):
        b = ep(98, "no había") - .1; im = laminav(2, "SIN TOCAR").copy(); d = lapiz(im); d.rectangle((18, 98, 196, 170), fill=C["brown"], outline=C["ink"]); d.line((18, 98, 196, 98), fill=C["green"], width=4); [E._mata9(d, x, 98) for x in (40, 104, 170)]; texto(im, 108, 180, "REMOVIDA", 16, "wine", None, True); d.rectangle((18, 202, 196, 276), fill=C["tan"], outline=C["ink"]); [d.arc((x, y, x + 26, y + 12), 180, 330, fill=C["brown"], width=2) for x, y in ((28, 208), (74, 216), (128, 206), (160, 222), (40, 240), (96, 246), (146, 250))]; [pega(im, bruta(PIEDRAS[k % 2], 17, k), 26 + (k * 37) % 152, 210 + (k * 19) % 46) for k in range(11)]
        if t > b: s = placa("0", "white", "ink", t=32); centra(im, s, 112 - 130 * (1 - rebote(t - b, .35)))
        return im

    def tres(t):
        b = ep(99, "Un par") - .1; im = laminav(3, "EN LA ROCA").copy(); d = lapiz(im); d.polygon([(14, 278), (24, 206), (58, 180), (156, 180), (190, 208), (202, 278)], fill=C["grey"], outline=C["ink"]); d.polygon([(156, 180), (190, 208), (202, 278), (166, 278)], fill=C["slate"]); [d.line(z, fill=C["slate"], width=2) for z in ([(46, 224), (96, 212)], [(100, 256), (150, 242)])]; u = max(0, t - b - .3)
        [pega(im, bruta("rubi", 24, k), 48 + k * 24 + 260 * max(0, u - (4 - k) * .1) ** 1.6, 160 - 60 * max(0, u - (4 - k) * .1) + (5 if k % 2 else 0)) for k in range(5)]
        if t > b: d = lapiz(im); [d.arc((-50 + ((t * 230 + k * 97) % 260), 96 + k * 26, 10 + ((t * 230 + k * 97) % 260), 116 + k * 26), 180, 350, fill=C["blue"], width=3) for k in range(6)]; [d.rectangle((x, y, x + 3, y + 3), fill=C["white"], outline=C["blue"]) for x, y in (((k * 67 + t * 240) % 196 + 8, 92 + (k * 31) % 176) for k in range(20))]
        return im

    def cuatro(t):
        T = [ep(100, s) - .08 for s in ("Diamantes", "rubíes", "esmeraldas", "zafiros", "amatistas")]; b, e = ep(100, "Eso no") - .1, ep(100, "Es un escaparate") - .1
        if t < b:
            im = laminav(4, "TODO JUNTO").copy(); [E.salta(im, gema(z, 64), t, t0, x, y, .3) for z, t0, (x, y) in zip(PIEDRAS, T, ((56, 128), (160, 128), (108, 182), (56, 236), (160, 236)))]
            if t > ep(100, "Todo") - .1: d = lapiz(im); d.rounded_rectangle((14, 90, 201, 274), 10, outline=C["wine"], width=4)
            return im
        if t < e: im = encuadra(mina9(), 84, 60); lapiz(im).rectangle((0, 282, VW, VH), fill=C["choco"]); cruz(im, 108, 188, 56, 18); return im
        im = nevado(t); tierra(im); centra(im, escaparate9(), 96 - 240 * (1 - rebote(t - e, .5))); [destello(im, 42 + j * 34, 176, t * 1.3 + j * .3) for j in range(5)]; pisa(im, figura("kingc"), 40, 288); return im

    def cinco(t):
        a, b = ep(101, "Unos") - .1, ep(101, "y otros") - .1; im = laminav(5, "HORMIGUEROS").copy(); z = (160, 77)
        for s, y, t0, w, f, k in ((hormiguero(False, True, False), 108, a, "CON RUBÍ", "wine", "white"), (hormiguero(False, False, False), 206, b, "SIN RUBÍ", "cream", "ink")): t > c.ini(6) + .35 and pega(im, s.resize(z, Image.NEAREST), 28, y); rotulo_(im, w, t, t0, y - 23, f, k, 0, 20, tam=16) if t > t0 else None
        pega(im, hormiga(.6, int(t * 8)), 92 + 40 * math.sin(t), 262); return im

    def agujero(t):
        a, b, e = ep(102, "tenían un segundo") - .1, ep(102, "con la piedra") - .1, ep(102, "Y alrededor") - .1
        if t < e:
            x = int(14 + 146 * sale(t - a, .6)) if t > a else 14; im = encuadra(corte(t, True, True), x, 66)
            if t > a + .4: r = 34 + 4 * math.sin(t * 6); d = lapiz(im); z = 140 if t < b else 196; d.ellipse((309 - x - r, z - r * .8, 309 - x + r, z + r * .8), outline=C["gold"], width=3)
            pega(im, hormiga(1.0, int(t * 5), ojo=1), 196 - x, 100); return im
        im = Image.new("RGBA", (VW, VH), C["white"]); d = lapiz(im); r = random.Random(3); [d.line((x, y, x + 12, y), fill=C["ice"], width=2) for x, y in ((r.randrange(VW), r.randrange(VH)) for _ in range(60))]; pega(im, hormiguero(True, False, False).resize((116, 56), Image.NEAREST), 50, 112); n = int(cl((t - e) / 1.5) * 14)
        for k in range(n): g = math.pi * (.62 + k * 1.76 / 13); x, y = 108 + 82 * math.cos(g), 144 + 108 * math.sin(g); s = gira(pisada(k % 2, "slate"), -math.degrees(g) - 180); pega(im, s, x - s.width // 2, y - s.height // 2)
        return tierra(im, 288)

    def hombre(t):
        im = Image.new("RGBA", (VW, VH), C["white"]); d = lapiz(im); r = random.Random(8); [d.line((x, y, x + 12, y), fill=C["ice"], width=2) for x, y in ((r.randrange(VW), r.randrange(VH)) for _ in range(60))]; k = rebote(t - c.ini(8) + .06, .25); s = pisada(0, "slate", 7); g = pisada(0, "grey", 7); pega(im, g, 40, 24); pega(im, s, 44, 28); im = tierra(im, 288); pega(im, hormiga(1.0, int(t * 5), True, -1, 1), 146, 236); return tiembla(im, t, c.ini(8), 4)

    def acaba(t):
        a, b, v = q(9, "Quién") - .1, q(9, "cuántos") - .1, q(9, "está en") - .1
        if t > v: return final_(c, 9, t)
        if t < b: im = sembrador(t, c.ini(9)); t > a and centra(im, placa("¿QUIÉN?", "ink", "gold", t=24), 60 - 120 * (1 - rebote(t - a, .35))); return im
        im = rayosv(t, "green", "pine"); [bustov(im, w, x, t, y=y, gesto="susto", mira=m) for w, x, y, m in (("dir0", -26, 100, 1), ("dir1", 122, 100, -1), ("dir2", 48, 138, 0))]; base(im, 272); grande(im, 40, "¿CUÁNTOS?", 16); return im
    [son(c.ini(9) + k * .27, "caida", .4) for k in range(6)]; son(q(9, "Quién"), "pop"); son(q(9, "y a cuántos"), "zas", .6); son(q(9, "está en"), "zas"); son(q(9, "está en") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, presenta, 306), (2, 0, uno, 312), (3, 0, dos, 312), (4, 0, tres, 312), (5, 0, cuatro, 312), (6, 0, cinco, 312), (7, 0, agujero, 312), (8, 0, hombre, 316), (9, 0, acaba, 308)])
    return c, S, "misterio"


# ============ 2. LA BOLSA QUE SE CAYÓ AL RÍO ============
def rio_():
    c = Corto(M, ["Esta bolsa de diamantes se cayó a un río. Valía un millón de dólares. Y no existió nunca.", "San Francisco, 1871. Dos primos dicen que han encontrado un campo de diamantes. Unos inversores les pagan cincuenta mil dólares por adelantado, y ellos se van a por más.", 29, (30, "Eligen", None), (31, "Unos veinte", None), 32, 34, (35, None, "Slack"), (36, "Y traen", None), 37, 38, 39, 40, "Y les creyeron. Lo que pasó cuando llevaron las piedras a Tiffany está en el vídeo completo."], {0: .4, 1: .3, 5: .5, 7: .15, 12: .35, 13: .9})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c)

    def rio(t): return olasv(cielo9().copy(), t, 186)

    def gancho(t):
        a, b, e = q(0, "se cayó") + .15, q(0, "Valía") - .1, q(0, "Y no") - .1
        if t < e:
            im = cielo9().copy(); d = lapiz(im); d.polygon([(0, 200), (50, 118), (92, 150), (140, 104), (216, 160), (216, 220), (0, 220)], fill=C["mint"], outline=C["ink"]); pega(im, nube(2, 70, "white"), 8, 74); pega(im, nube(5, 60, "white"), 150, 92); u = cl((t - a) / .45); y = 24 + 5 * math.sin(t * 3) + 122 * u * u if u < 1 else 146 + 24 * (1 - math.exp(-(t - a - .45) * 1.2)) + 4 * math.sin(t * 2.4); s = gira(bolsa(3), 5 * math.sin(t * 2.4) if u < 1 else 12 * math.sin(t * 1.7)); centra(im, s, y); olasv(im, t, 226)
            if a + .4 < t < a + 1.2: salpica(im, 108, 226, t - a - .4, 1.5)
            if t > b: E.rotulin(im, 108, 26, 198, "DENTRO, DICEN", E.miles(1e6 * cl((t - q(0, "un millón") + .1) / .7)) + " $")
            return im
        im = rayosv(t, "navy", "ink"); k = int(t * 12) % 2 if t < e + .35 else 0; centra(im, amplia(bolsa(), 4) if k else silueta(amplia(bolsa(), 4), "slate"), 82); olasv(im, t, 272); sella(im, "NUNCA", t, q(0, "nunca") - .05, 108, 170, "red", -7, 32); return tiembla(im, t, q(0, "nunca") + .05, 4)
    son(.02, "brillo", .9); son(q(0, "se cayó") + .55, "chapuzon", 1.3); [son(q(0, "un millón") - .1 + k * .12, "moneda", .5) for k in range(6)]; son(q(0, "nunca"), "sello", 1.3)

    def presenta(t):
        a, b, e, g = q(1, "Dos primos") - .1, q(1, "dicen que") - .1, q(1, "Unos inversores") - .1, q(1, "y ellos") - .1
        if t < a: im = bahia(min(168, int(100 + 24 * (t - c.ini(1))))).copy(); rotulo_(im, "SAN FRANCISCO", t, c.ini(1) + .05, 26); rotulo_(im, "1871", t, c.ini(1) + .35, 50, "cream", tam=24); return im
        if t < e:
            im = desiertov("verano", 180).copy(); t > b and [(E.salta(im, gema(PIEDRAS[k % 4], 30), t, q(1, "un campo") - .1 + k * .07, 22 + (k % 5) * 43, 72 + (k // 5) * 44 + 4 * math.sin(t * 4 + k))) for k in range(10)]
            bustov(im, "slack", 104, t, y=142, mira=-1 if t > b else 0, dy=0); bustov(im, "arnold", -8, t, habla(t, b, e), y=142, gesto="pillo" if t > b else "normal"); tierra(im, 272, False)
            if t < b + .3: rotulo_(im, "ARNOLD", t, a + .05, 110, x=54, tam=16); rotulo_(im, "SLACK", t, a + .3, 110, "cream", x=164, tam=16)
            return im
        if t < g: im = encuadra(E.pared("green", "pine"), 84, 60); bustov(im, "ralston", 48, t, y=140, gesto="pillo"); base(im, 270); E.rotulin(im, 108, 26, 190, "POR ADELANTADO", E.miles(5e4 * cl((t - q(1, "cincuenta") + .1) / .7)) + " $"); vuelan(im, amplia(billete(), 2), t, q(1, "les pagan"), (108, 236), (216, 160), 9, .22, 40, .7, 30); return im
        im = encuadra(vagon(t), 84, 60); [bustov(im, w, x, t, y=132, gesto="pillo", mira=m) for w, x, m in (("arnold", -12, 1), ("slack", 108, -1))]; base(im, 262, "choco", "ink", "wine"); return im
    son(c.ini(1), "gaviota", .5); son(c.ini(1) + .35, "pop"); son(q(1, "Dos primos"), "zas", .6); [son(q(1, "un campo") - .1 + k * .07, "pop", .5) for k in range(10)]; [son(q(1, "les pagan") + k * .22, "papel", .5) for k in range(7)]; son(q(1, "y ellos"), "tren", .7)

    def londres_(t):
        a, b = ep(29, "Con nombres") - .1, ep(29, "A una") - .1
        if t < a: k = sale(t - c.ini(2) + .1, a - c.ini(2)); im = mapa_usa(("sf", "londres")).copy(); x, y = ruta(im, [CIUDAD["sf"], (150, 60), (262, 90), (310, 96), CIUDAD["londres"]], k); im = encuadra(im, cl(x - 108, 0, 163), 60); return base(im, 284)
        if t < b:
            im = rayosv(t, "slate", "coal"); z = sale(t - a - .3, .25) if t > a + .3 else 0
            for w, x, s, n in (("slack", 104, "SLACK", "SEÑOR Y"), ("arnold", -8, "ARNOLD", "SEÑOR X")): bustov(im, w, x, t, y=140, gesto="pillo"); p = placa(s, "ink", "cream", t=16); u = x + 60 - p.width // 2; pega(im, p, u, 88); d = lapiz(im); z and d.line((u - 2, 99, u - 2 + (p.width + 4) * z, 99), fill=C["red"], width=4); z >= .99 and pega(im, placa(n, "ink", "gold"), x + 60 - ancho(n) // 2 - 5, 62)
            return base(im, 270)
        im = tienda(t); bustov(im, "keller", 48, t, y=134); return mostrador(im)

    def tienda(t): im = encuadra(tienda9(t), 160, 26); lapiz(im).rectangle((0, 162, VW, VH), fill=C["ink"]); return im

    def mostrador(im, y=266):
        base(im, y, "brown", "choco", "tan"); [puno(im, x, y + 2, 26, 0, 32, (8, 10, 12), k + 2, z) for k, (x, z) in enumerate(((36, ("diamante",)), (108, ("rubi",)), (180, ("esmeralda", "zafiro", "amatista"))))]; return im

    def eligen(t):
        u = t - c.ini(3); im = tienda(t); bustov(im, "keller", 48, t, y=76); [bustov(im, w, x, t, y=134, gesto=g, mira=m) for w, x, g, m in (("arnold", -26, "pillo", 1), ("slack", 122, "normal", -1))]; mostrador(im); z = (u * 1.1) % 1; pega(im, pala9(), 66 + 34 * math.sin(z * 6.28), 222 - 26 * abs(math.sin(z * 3.14))); return im

    def veinte(t):
        b, e = ep(31, "El vendedor") - .1, ep(31, "a tallar") - .2
        if t < b:
            im = rayosv(t, "tan", "brown"); base(im, 272); [(puno(im, x, 272, 40, 0, 44, (12, 16, 19), 4, (z,)), pega(im, etiqueta8("BARATO"), x - 38, 150 + 4 * math.sin(t * 3 + x))) for z, x in (("diamante", 56), ("rubi", 160))]; E.rotulin(im, 108, 50, 190, "LA CUENTA", E.miles(2e4 * cl((t - c.ini(4)) / .9)) + " $"); return im
        im = tienda(t); bustov(im, "keller", 48, t, habla(t, b, c.fin(4) - .2, 11), y=86); k = t > e; [bustov(im, w, x, t, y=134, gesto="susto" if k else "normal", mira=m) for w, x, m in (("arnold", -26, 1), ("slack", 122, -1))]; mostrador(im); dice(im, 14, 10, ["¿DÓNDE LOS", "TALLAN?"], 80, t=16); return im
    son(ep(31, "El vendedor"), "pop")

    def plantar(t):
        b = ep(32, "Los iban") - .1
        if t < b: im = rayosv(t, "navy", "blue"); centra(im, amplia(gema("diamante", 40), 4), 92); base(im, 284); t > c.ini(5) + .5 and cruz(im, 108, 160, 60, 18); return im
        im = desiertov("verano").copy(); d = lapiz(im); u = E.ve(t, b, b + 1.2, -40, 120)
        for k in range(5):
            x = 24 + k * 42; z = sale(t - b - .18 * k, .5) if t > b + .18 * k else 0
            if z: y = 280; d = lapiz(im); d.line((x, y, x, y - 52 * z), fill=C["pine"], width=4); [d.ellipse((x + m * 13 - 9, y - 26 * z - 5, x + m * 13 + 9, y - 26 * z + 5), fill=C["mint"], outline=C["pine"]) for m in (-1, 1)]; g = gema(PIEDRAS[(0, 1, 3, 2, 0)[k]], 34); pega(im, g, x - 17, y - 52 * z - 26)
        tierra(im, 276, False); pega(im, amplia(regadera(), 2), u - 60, 70); d = lapiz(im); r = random.Random(int(t * 14)); [d.line((u + 92 + r.randrange(-12, 14), y, u + 94 + r.randrange(-12, 14), y + 8), fill=C["blue"], width=2) for y in range(124, 214, 13)]; return im

    def vuelta(t):
        im = rayosv(t, "navy", "ink"); O = [(42, 150), (108, 60), (174, 150), (108, 240), (42, 150)]; d = lapiz(im); [flecha(im, *(p[0] + (z[0] - p[0]) * .42, p[1] + (z[1] - p[1]) * .42), *(p[0] + (z[0] - p[0]) * .66, p[1] + (z[1] - p[1]) * .66), "gold", 4) for p, z in zip(O, O[1:])]; [nodo(im, *p, w, k) for p, w, k in zip(O, ("ralston", "arnold", "keller", None), ("blue", "brown", "pine", "sky"))]; puno(im, 108, 256, 16, 0, 18, (11, 14), 3); [pega(im, placa(s, "ink", "cream"), x - ancho(s) // 2 - 5, y) for s, x, y in (("INVERSORES", 48, 172), ("LONDRES", 172, 172))]
        f = ((t - c.ini(6)) * .9) % 4; k = int(f); p, z = O[k], O[k + 1]; f -= k; s = amplia(gema("diamante", 16) if k >= 2 else billete(), 2); pega(im, s, p[0] + (z[0] - p[0]) * f - s.width // 2, p[1] + (z[1] - p[1]) * f - s.height // 2); return base(im, 288)

    def entren(t):
        im = encuadra(vagon(t), 84, 60); bustov(im, "slack", 108, t, y=132 + 3 * math.sin(t * 1.6), ojos=True); bustov(im, "arnold", -12, t, y=132, mira=1); base(im, 262, "choco", "ink", "wine"); [texto(im, 160 + 14 * k + 4 * math.sin(t * 2 + k), 96 - k * 26, "Z", 8 + 8 * k, "white", sombra="ink") for k in range(3)]; return im

    def historia(t): return teatrov(t, abre=sale(t - c.ini(8), .8))

    def bolsas(t):
        b = ep(37, "Un millón") - .1; im = teatrov(t)
        if t < b: rotulo_(im, "DOS BOLSAS", t, c.ini(9), 40, "cream", tam=16)
        else: [pega(im, placa("1.000.000 $", "ink", "gold"), x, y) for x, y in ((12, 222), (108, 66))]
        return im

    def alrio(t):
        a, b, e = ep(38, "la balsa") - .1, ep(38, "y una") - .1, ep(38, "Qué desgracia") - .1; im = teatrov(t, 1.2 * cl((t - a) / .5) * (1 if t < b + .4 else max(.15, 1 - (t - b - .4))), min(1, cl((t - b) / .6) ** 1.6))
        if b + .5 < t < b + 1.3: salpica(im, 174, 232, t - b - .5, .8)
        if t > e: rotulo_(im, "QUÉ", t, e, 44, "wine", "white", tam=16); rotulo_(im, "DESGRACIA", t, e + .1, 70, "wine", "white", tam=16)
        return im

    def laotra(t):
        g = ep(39, "les") - .1; im = rayosv(t, "gold", "tan"); bustov(im, "arnold", 48, t, y=146, gesto="pena" if t < g + .5 else "pillo"); base(im, 280); k = rebote(t - g, .4) if t > g else 0; centra(im, bolsa(3), 10 - 150 * (1 - k)); k > .9 and [destello(im, x, y, t + x) for x, y in ((62, 40), (154, 34), (120, 96))]; return im

    def pesame(t):
        b, e = ep(40, "Nadie") - .1, ep(40, "cuando te") - .1
        if t < b: im = rayosv(t, "orange", "wine"); bustov(im, "anfitrion", 48, t, c.boca(12, t), gesto="pillo"); return base(im)
        im = encuadra(E.pared("coal", "ink"), 84, 60); d = lapiz(im); d.rectangle((42, 22, 174, 146), fill=C["ink"], outline=C["gold"], width=4); pega(im, silueta(bolsa(2), "slate"), 68, 30); d.rectangle((52, 122, 164, 138), fill=C["gold"]); texto(im, 108, 126, "LA QUE FALTA", 8, "ink", None, True); [bustov(im, w, x, t, y=138, gesto="pena", mira=m) for w, x, m in (("roberts", -18, 1), ("harp", 114, -1))]; base(im, 272, "choco", "ink", "brown"); d = lapiz(im)
        if t > e: pega(im, E._corona9(), 69, 88)
        return im

    def acaba(t):
        a, v = q(13, "Lo que pasó") - .1, q(13, "está en") - .1
        if t > v: return final_(c, 13, t)
        if t < a: im = rayosv(t, "green", "pine"); E.lluvia_gemas(im, t, 14, 110, 260, tam=(16, 20, 24), x1=VW); [bustov(im, w, x, t, y=138, gesto="pillo") for w, x in (("ralston", -14), ("roberts", 110))]; return base(im, 272)
        im = encuadra(museo(), 84, 60); bustov(im, "tiffany", 48, t, y=138, gesto="normal"); base(im, 272); s = amplia(gema("diamante", 40), 2); centra(im, s, 52 - 160 * (1 - rebote(t - q(13, "las piedras") + .1, .4))); [destello(im, x, y, t + x) for x, y in ((74, 60), (146, 70))]; rotulo_(im, "TIFFANY", t, q(13, "Tiffany") - .1, 18, "sky", tam=16); return im
    son(c.ini(13), "zas", .6); [son(c.ini(13) + k * .12, "moneda", .4) for k in range(6)]; son(q(13, "las piedras"), "papel", .7); son(q(13, "Tiffany"), "brillo", .9); son(q(13, "está en"), "zas"); son(q(13, "está en") + .3, "brillo")
    c.monta([(0, 0, gancho, 306), (1, 0, presenta, 310), (2, 0, londres_, 310), (3, 0, eligen, 308), (4, 0, veinte, 308), (5, 0, plantar, 312), (6, 0, vuelta, 314), (7, 0, entren, 304), (8, 0, historia, 312), (9, 0, bolsas, 312), (10, 0, alrio, 312), (11, 0, laotra, 312), (12, 0, pesame, 308), (13, 0, acaba, 308)])
    return c, S, "marinera"


# ============ 3. EL EXPERTO QUE NO FALLABA NUNCA ============
@lru_cache(None)
def terreno9(): return E.plano9().crop((100, 20, 316, 404))


def casillasv(im, a, b):
    """El encargo de Janin: dos casillas para marcar."""
    d = lapiz(im); d.rectangle((4, 14, 212, 146), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((4, 14, 212, 32), fill=C["wine"], outline=C["ink"]); texto(im, 108, 19, "EL ENCARGO", 8, "gold", None, True)
    for y, L, on in ((44, ("¿HAY", "DIAMANTES?"), a), (112, ("¿CUÁNTOS?",), b)):
        d.rectangle((11, y, 33, y + 22), fill=C["white"], outline=C["ink"], width=2); [texto(im, 42, y + 4 + k * 19, s, 16, "ink", None) for k, s in enumerate(L)]
        if on == 1: visto(im, 24, y + 6, 14, 6)
        elif on == 2: texto(im, 42, y + 44, "SE DA POR HECHO", 8, "red", None)


def experto_():
    c = Corto(M, ["Este ingeniero ha visto seiscientas minas, y no ha fallado nunca. Acaba de dar por bueno un desierto sembrado a mano.", "Estados Unidos, 1872. Unos inversores quieren comprar un campo de diamantes. Y mandan a Henry Janin a comprobarlo.", 57, 71, 72, 73, "Cinco meses después, un geólogo descubre que las piedras las había puesto alguien.", 122, 123, 124, "¿Y quién sembró el desierto? Está en el vídeo completo."], {0: .4, 1: .3, 5: .4, 6: .35, 9: .4, 10: .9})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = tramo(c); azul = lambda: encuadra(E.pared("navy", "blue"), 84, 60)

    def gancho(t):
        a, b, e = q(0, "y no ha") - .1, q(0, "Acaba") - .1, q(0, "un desierto") - .1
        if t < b: im = rayosv(t, "navy", "blue"); bustov(im, "janinc", 48, t, y=140, gesto="normal" if t < a else "pillo"); base(im, 274); E.rotulin(im, 108, 18, 190, "MINAS VISTAS", str(int(600 * cl((t + .1) / 1.5))), t=24); t > a and E.rotulin(im, 108, 72, 190, "FALLOS", "0", "mint", t=24); return im
        if t < e: im = rayosv(t, "green", "pine"); bustov(im, "janin", 48, t, y=140, gesto="pillo"); base(im, 274); centra(im, hoja8("INFORME", ("H. JANIN",), 150, 92), 24); d = lapiz(im); [d.line((44, y, 172, y), fill=C["slate"], width=2) for y in (64, 74, 84, 94)]; sella(im, "BUENO", t, q(0, "por bueno") + .1, 108, 78, "green", -7, 24); return im
        im = desiertov("verano").copy(); u = t - e; r = random.Random(4); g = 10 * math.sin(t * 12)
        for k in range(26): z = (u * 1.5 + r.random()) % 1; pega(im, gema(PIEDRAS[k % 4], r.choice((10, 14, 18))), 99 + (r.random() - .5) * 100 * z + g * .3, 150 + 116 * z)
        s = salero(180, 2); centra(im, s, -150 + g + 128 * sale(u, .3)); [pega(im, bruta(PIEDRAS[k % 4], 14, k), 6 + k * 14, 266 - (k * 7) % 9) for k in range(int(cl(u / 1.4) * 15))]; return tierra(im, 278, False)
    [son(k * .11, "tic", .8) for k in range(14)]; son(q(0, "y no ha"), "bip", 1.0); son(q(0, "por bueno") + .1, "sello", 1.2); [son(q(0, "un desierto") + k * .16, "caida", .4) for k in range(9)]

    def presenta(t):
        a, b = q(1, "Unos") - .1, q(1, "Y mandan") - .1
        if t < a: im = encuadra(mapa_usa(("campo",)), 14 * cl((t - c.ini(1)) / 2.2), 70); base(im, 288); rotulo_(im, "ESTADOS", t, c.ini(1) + .05, 20, tam=16); rotulo_(im, "UNIDOS", t, c.ini(1) + .15, 44, tam=16); rotulo_(im, "1872", t, q(1, "1872") - .1, 246, "cream", tam=24, dy=60); return im
        if t < b: im = rayosv(t, "green", "pine"); g = q(1, "un campo") - .1; [bustov(im, w, x, t, y=y, gesto="pillo", mira=m) for w, x, y, m in (("dir0", -26, 104, 1), ("dir1", 122, 104, -1), ("ralston", 48, 138, 0))]; base(im, 272); t > g and [E.salta(im, gema(PIEDRAS[k % 4], 34), t, g + k * .08, 24 + k * 42, 44 + 10 * math.sin(t * 4 + k)) for k in range(5)]; return im
        im = azul(); bustov(im, "janin", 48, t, y=138, gesto="normal", mira=1 if t > q(1, "a comprobarlo") - .1 else 0); base(im, 272); s = amplia(lupa(16), 2); pega(im, s, 100 + 8 * math.sin(t * 2), 160 + 150 * (1 - sale(t - q(1, "a comprobarlo") + .1, .35))); rotulo_(im, "HENRY JANIN", t, b + .1, 30, "cream", tam=16); rotulo_(im, "EL EXPERTO", t, b + .5, 56, tam=16); return im
    son(c.ini(1) + .05, "pop"); son(c.ini(1) + .8, "pop", .7); son(q(1, "Unos"), "zas", .6); [son(q(1, "un campo") + k * .08, "pop", .5) for k in range(5)]; son(q(1, "Y mandan"), "zas", .7)

    def sueldo(t):
        b, e = ep(57, "y el derecho") - .1, ep(57, "a precio") - .1; im = rayosv(t, "slate", "navy"); bustov(im, "janin", 48, t, y=152, gesto="normal" if t < b else "pillo")
        E.rotulin(im, 108, 14, 180, "SUELDO", E.miles(2500 * cl((t - c.ini(2) - .2) / .8)) + " $"); base(im, 286)
        if t > b: [pega(im, accion9(), 12 + k * 18, 62 + k * 5 + 240 * (1 - sale(t - b - k * .1, .3))) for k in range(6) if t > b + k * .1]; t > ep(57, "mil acciones") - .1 and centra(im, placa("1.000 ACCIONES", "ink", "gold"), 152)
        if t > e: s = gira(etiqueta8("10 $"), 6 * math.sin(t * 4)); pega(im, amplia(s, 2), 100, 100)
        return im

    def grava(t):
        b = ep(71, "y salieron") - .1; im = desiertov("verano").copy(); d = lapiz(im); d.polygon([(96, 290), (128, 182), (170, 160), (204, 176), (232, 290)], fill=C["tan"], outline=C["ink"]); r = random.Random(4); [d.ellipse((x, y, x + 6, y + 5), fill=C[r.choice(("sand", "grey", "brown"))]) for x, y in ((r.randrange(130, 212), r.randrange(186, 260)) for _ in range(34))]
        bustov(im, "janinc", 28, t, y=108, ojos=True); o = 5 * math.sin(t * 9); tierra(im, 268, False); pega(im, amplia(E.batea9(), 2), 2 + o, 200); n = int(cl((t - c.ini(3) - .8) / 3) * 14); [pega(im, bruta("diamante", 16, k), 34 + (k * 23) % 112 + o, 204 + (k * 7) % 9) for k in range(n)]
        if t < b: t > ep(71, "tonelada") - .1 and [centra(im, placa(s, "ink", "cream", t=16), y) for s, y in (("1.500 KILOS", 30), ("DE GRAVA", 54))]
        else: E.rotulin(im, 108, 26, 190, "QUILATES", "+ " + str(int(800 * cl((t - b) / 1.2))), t=24)
        return im

    def preguntas(t):
        b = ep(72, "Se puso") - .1; im = rayosv(t, "slate", "navy"); bustov(im, "janin", 48, t, y=146, ojos=True if t > b else None)
        if t < b: base(im, 280); dice(im, 18, 34, ["¿QUÉ HACEN", "AQUÍ?"], 80, pensar=True, t=16); t > ep(72, "qué hacían") + .4 and cruz(im, 108, 62, 44, 12); return im
        base(im, 280); centra(im, E.abaco9(int(t * 7)), 14 - 150 * (1 - sale(t - b, .3))); return im

    def estacas(t):
        b = ep(73, "Lo sembrado") - .1; im = terreno9().copy(); d = lapiz(im); P = [(x, 30) for x in range(20, 200, 24)] + [(196, y) for y in range(54, 264, 24)] + [(x, 270) for x in range(196, 16, -24)] + [(20, y) for y in range(246, 40, -24)]
        for x, y in P[:int(cl((t - c.ini(5)) / 2.2) * len(P))]: d.rectangle((x - 2, y - 14, x + 2, y + 3), fill=C["wine"], outline=C["ink"]); d.polygon([(x + 2, y - 14), (x + 12, y - 10), (x + 2, y - 6)], fill=C["red"])
        base(im, 286)
        if t < b: E.rotulin(im, 108, 118, 150, "RECLAMADO", "12 KM ", t=16); texto(im, 146, 134, "2", 8, "gold"); return im
        z = sale(t - b, .8); d = lapiz(im); d.rectangle((106, 100, 111, 103), fill=C["gold"], outline=C["red"]); r = 74 - 58 * z; d.ellipse((108 - r, 102 - r, 108 + r, 102 + r), outline=C["red"], width=3)
        if t > b + .7: k = sale(t - b - .7, .3); d = lapiz(im); d.line((108, 118, 108, 166), fill=C["red"], width=3); s = E.campo9(); pega(im, s, 108 - s.width // 2, 166 + 220 * (1 - k)); base(im, 286); k > .9 and centra(im, placa("LO SEMBRADO", "white", "wine", t=16), 140)
        return im

    def geologo(t):
        a, b = q(6, "un geólogo") - .1, q(6, "las había") - .1
        if t < b: im = nevado(t, 190); bustov(im, "kingc", 48, t, y=146, gesto="firme" if t > a + .5 else "normal"); tierra(im); rotulo_(im, "CINCO MESES", t, c.ini(6) + .05, 40, tam=16); rotulo_(im, "DESPUÉS", t, c.ini(6) + .15, 66, "cream", tam=16); return im
        k = sale(t - b - .15, .45) if t > b + .15 else 0; im = encuadra(corte(t, False, k > .9, k), 160, 66, cielo=corte(t, False)); pega(im, hormiga(1.0, int(t * 5), brazo=1), 24, 102); return im
    son(c.ini(6) + .05, "pop"); son(q(6, "un geólogo"), "zas", .6); son(q(6, "las había") + .3, "golpe", 1.1)

    def escrito(t):
        a, b = ep(122, "Lo explicó") - .1, ep(122, "Él no había") - .1
        if t < a: im = rayosv(t, "slate", "navy"); bustov(im, "janin", 48, t, y=140, gesto="pena"); base(im, 274); rotulo_(im, "600 MINAS", t, c.ini(7) + .05, 34, "cream", tam=16); t > c.ini(7) + .9 and sella(im, "1 FALLO", t, c.ini(7) + .9, 108, 92, "red", -6, 24); return im
        im = azul(); bustov(im, "janin", 48, t, y=148, gesto="pena"); base(im, 282); casillasv(im, 0, 0); return im

    def cuantos(t): im = azul(); bustov(im, "janin", 48, t, y=148, gesto="pena", ojos=True if t > c.fin(8) - .4 else None); base(im, 282); casillasv(im, 2 if t > c.ini(8) + .5 else 0, 1 if t > ep(123, "a calcular") else 0); return im

    def cadena(t):
        a, b, e = c.ini(9), ep(124, "Los ricos") - .1, ep(124, "Y todos") - .1
        if t < e:
            im = rayosv(t, "wine", "mag"); N = (("tiffany", 52, "sky", "TIFFANY", a), ("janin", 142, "navy", "JANIN", a), ("dir0", 232, "green", "RICOS", b))
            for w, y, k, s, t0 in N:
                if t >= t0: nodo(im, 46, y, w, k, 36); pega(im, placa(s, "ink", "cream", t=16), 90, y - 12)
            t > a + .4 and flecha(im, 150, 124, 150, 76, "gold", 6); t > b + .4 and flecha(im, 150, 214, 150, 166, "gold", 6); return base(im, 286)
        im = nevado(t, 60); n = 5; k = int(cl((t - e) / 1.8) * n); L = ("dir0", "dir1", "ralston", "dir2", "janinc"); [pisa(im, figura(w, "senala" if j < k else "pie"), 20 + j * 34, 208 + j * 12) for j, w in enumerate(L)]; pega(im, hormiguero(True, False).resize((90, 43), Image.NEAREST), 124, 236); tierra(im, 280); t > e + 1.9 and pega(im, hormiga(.7, int(t * 6), True, 0, 1), 168, 206); return im

    def acaba(t):
        v = q(10, "Está en") - .1
        if t > v: return final_(c, 10, t)
        im = sembrador(t, c.ini(10)); centra(im, placa("¿QUIÉN?", "ink", "gold", t=24), 50 - 120 * (1 - rebote(t - c.ini(10) - .05, .35))); return im
    son(c.ini(10) + .05, "pop"); [son(c.ini(10) + k * .27, "caida", .4) for k in range(6)]; son(q(10, "Está en"), "zas"); son(q(10, "Está en") + .3, "brillo")
    c.monta([(0, 0, gancho, 308), (1, 0, presenta, 308), (2, 0, sueldo, 312), (3, 0, grava, 310), (4, 0, preguntas, 312), (5, 0, estacas, 312), (6, 0, geologo, 308), (7, 0, escrito, 310), (8, 0, cuantos, 312), (9, 0, cadena, 314), (10, 0, acaba, 312)])
    return c, S, "maquina"


CORTOS = dict(rubi=rubi_, rio=rio_, experto=experto_)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
