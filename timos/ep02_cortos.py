"""Shorts del episodio 2 (1080x1920): pais, colchon y opera.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep02_cortos.py pais --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep02 as E
from vertical import *
from epoca import *
import vertical

M = E.M; pone_piezas = E.piezas; E.piezas = lambda *a: None      # en vertical, el contador de piezas se dibuja aparte


# ============ DECORADOS VERTICALES ============
def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, dy=0.0, gesto="normal", mira=0, guino=False, sombrero=True):
    """Personaje de medio cuerpo apoyado en y+134."""
    sp = busto("anfitrion", boca, "guiño" if guino else parpadeo(t + .5), mira, gesto) if quien == "anfitrion" else retrato(quien, E.q5(boca), "guiño" if guino else parpadeo(t + .5), mira, gesto, sombrero)
    pega(im, sp.crop((0, 0, sp.width, max(1, int(134 - dy)))), x, y + dy)


@lru_cache(None)
def cielov(tipo):
    P = dict(dia=[(0, "blue"), (120, "sky"), (220, "ice"), (300, "cream")], ocaso=[(20, "navy"), (90, "dusk"), (165, "mag"), (225, "orange"), (285, "peach")], noche=[(0, "ink"), (110, "navy"), (290, "blue")])[tipo]; im = degradado(P, VW, VH); d = lapiz(im); r = random.Random(4)
    if tipo == "ocaso": d.ellipse((128, 170, 206, 248), fill=C["peach"]); d.ellipse((134, 176, 200, 242), fill=C["cream"])
    if tipo != "dia": [d.point((r.randrange(VW), r.randrange(130)), fill=C[r.choice(["cream", "sky", "white"])]) for _ in range(46)]
    return im


@lru_cache(None)
def paredv(a="wine", b="mag"):
    im = Image.new("RGBA", (VW, VH), C[a]); d = lapiz(im)
    for y in range(0, VH, 14):
        for x in range((y // 14 % 2) * 8, VW, 16): d.point([(x, y + 3), (x - 1, y + 4), (x + 1, y + 4), (x, y + 5)], fill=C[b])
    return im


@lru_cache(None)
def mesav(): return luz(encuadra(escritorio(False), 60), 108, 150, 150, "ink", 200)


def mapav(x=100, y=30, trozo=True):
    im = encuadra(mapa_costa(False, False), x, y)
    if trozo: pega(im, trozo_poyais(), 149 - x, 69 + y)
    return im


@lru_cache(None)
def recortablev(detras=False):
    """El país de cartón en dos filas, 208x190."""
    c = capa(208, 190); d = lapiz(c); asta(c, 92, 120, 116, .3, 50)
    for sp, x, y in ((fachada("OFICINA", 72, 104), 6, 14), (edificio("cupula"), 118, 8), (edificio("banco"), 64, 120), (figura("inglés"), 8, 114), (figura("inglés", izq=True), 148, 114)): pega(c, sp, x, y)
    if detras:
        c = c.transpose(Image.FLIP_LEFT_RIGHT); a = np.array(silueta(c, "tan")); m = a[..., 3] > 0; yy, xx = np.indices(m.shape); a[m & ((xx + yy) % 9 == 0)] = C["sand"]; a[m & (yy > 118) & ((xx + yy) % 9 != 0)] = C["brown"]; c = contorno(Image.fromarray(a)); d = lapiz(c)
        for x, y in ((166, 34), (50, 40), (106, 146), (34, 134), (174, 134)): d.line((x, y, x - 24, 186), fill=C["ink"], width=7); d.line((x, y, x - 24, 186), fill=C["choco"], width=4); d.rectangle((x - 7, y - 4, x + 7, y + 4), fill=C["cream"], outline=C["ink"])
    return c


# ============ 1. CÓMO SE FABRICA UN PAÍS ============
def pais():
    c = Corto(M, ["Este hombre vendió un país que no existía. Así lo fabricó, pieza a pieza.", 27, 28, 29, 30, 31, 32, 33, 34, 35, "Y cientos de personas lo pagaron. Lo que encontraron al llegar está en el vídeo completo."], {0: .25, 9: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    def gancho(t):
        v, a = q(0, "vendió") - .1, q(0, "Así") - .1; im = mapav(); n = q(0, "no existía") - .1
        if t > n: d = lapiz(im); d.polygon([(x - 100, y + 30) for x, y in POYAIS], fill=C["ink"], outline=C["wine"]); texto(im, 108, 126, "?", 24, "gold", centro=True, sombra="wine")
        cae(im, cartel(), t, v, 108, 60); bustov(im, "macgregor", 48, t, y=170, dy=14 * (1 - sale(t + .1, .3)), gesto="pillo", guino=t > a + .4); base(im, 304); return tiembla(sube(im, 30), t, v + .22)
    son(q(0, "vendió") + .1, "golpe"); son(q(0, "no existía") - .1, "caida", .8)

    def cuenta(im, t, n, t0): im = sube(im, 20); pone_piezas(im, t, n, t0, 18, 20); return im

    def bandera(t):
        im = cielov("dia").copy(); [pega(im, nube(k + 3, 100, "white"), VW - (k * 120 + t * 9) % (VW + 120), 90 + k * 46) for k in range(3)]; pega(im, follaje(4, 420, 130, "green", "mint", 14), -10, 268); asta(im, 24, 292, 208, t, 166, sale(t - c.ini(1), 1.0)); sella(im, "YA USADA", t, q(1, "usado") - .1, 108, 226, "red", 6, 24); return tiembla(cuenta(im, t, 0, q(1, "bandera")), t, q(1, "usado"))

    def ejercito(t):
        im = paredv("navy", "blue").copy(); d = lapiz(im); u = q(2, "pero"); d0 = q(2, "Uno")
        for y in (98, 198): d.rectangle((6, y, 210, y + 4), fill=C["tan"], outline=C["ink"])
        for k, (a, l, e) in enumerate((("green", "mint", "red"), ("red", "blush", "navy"), ("blue", "sky", "gold"), ("wine", "mag", "gold"))):
            t0 = u + k * .28
            if t > t0: pega(im, gira(E.uniforme(a, l, e), 7 * math.sin((t - t0) * 7) * math.exp(-(t - t0) * 1.6)), 22 + k % 2 * 92, 100 + k // 2 * 100 - 120 * (1 - sale(t - t0, .25)))
        if t < u: entra(im, placa("SOLDADOS: 0", "white", "red", t=16), t, q(2, "No tenía"), 15, 150, -200)
        return cuenta(im, t, 1, q(2, "ejército"))

    def oficinas(t):
        im = encuadra(londres(t, cupula=192), 84, 60)
        for s, col, l, x, y in (("Londres", "brown", "tan", 56, 116), ("Edimburgo", "slate", "grey", 160, 116), ("Glasgow", "wine", "mag", 108, 176)): cae(im, fachada(s.upper(), 100, 118, col, l), t, q(3, s) - .15, x, y, .45)
        base(im, 292, "slate", "coal", "grey"); return tiembla(cuenta(im, t, 2, q(3, "oficinas")), t, q(3, "Glasgow") + .05, 2)

    def prensa(t): im = encuadra(E.s_prensa(c.ep(4, t)), 40, 74); return cuenta(im, t, 3, q(4, "dinero"))

    def dolar(t):
        a, m, e = c.ini(5), q(5, "hechos") - .1, q(5, "Escocia") - .5; im = rayosv(t, "pine", "green"); pega(im, dolar_poyais(), 27, 66 - 200 * (1 - sale(t - a + .05, .35))); entra(im, dolar_poyais(1, "white", "BANCO DE ESCOCIA", "UNA LIBRA", True), t, e, 27, 190, 220)
        if t > m: p = placa("MISMO IMPRESOR", "ink", "gold", t=16) if ancho("MISMO IMPRESOR", 16) < 200 else placa("EL MISMO IMPRESOR", "ink", "gold"); entra(im, p, t, m, 108 - p.width // 2, 158, -220)
        pone_piezas(im, t, 4, 9e9, 18, 20); return im

    def guia(t):
        a, g, n = q(6, "el libro"), q(6, "Una guía"), q(6, "trescientas") - .2; im = mesav().copy(); pega(im, gira(libro(E.GUIA, "pine", 104, 134, "1822"), 4), 48, 84 - 240 * (1 - rebote(t - a, .5))) if t > a else None
        if t > n: v = int(355 * cl((t - n) / 1.3)); texto(im, 54, 238, str(v), 24, "gold", centro=True, sombra="ink"); texto(im, 150, 244, "PÁGINAS", 16, "white", centro=True, sombra="ink")
        return cuenta(im, t, 4, a + .1)

    def maiz(t):
        a = q(7, "tres") - .1; im = cielov("dia").copy(); pega(im, follaje(4, 420, 70, "green", "mint", 20), -10, 176); d = lapiz(im); d.rectangle((0, 214, VW, VH), fill=C["brown"]); [d.line((108 + (x - 108) * .3, 214, x, VH), fill=C["choco"], width=2) for x in range(-340, 560, 44)]
        for k in range(3): cae(im, E.mazorca(3), t, a + k * .25, 38 + k * 70, 130, .4)
        texto(im, 108, 60, "3 COSECHAS", 16, "cream", centro=True, sombra="ink"); texto(im, 108, 84, "AL AÑO", 24, "gold", centro=True, sombra="ink"); return im

    def truco(t):
        v = q(8, "Ninguna") - .1; z = (t - v) / .7; e = 1 if z < 0 or z > 1 else abs(math.cos(math.pi * z)); det = z > .5; im = Image.new("RGBA", (VW, VH), C["ink" if det else "wine"]); d = lapiz(im); [d.rectangle((x, 0, x + 15, VH), fill=C["coal" if det else "mag"]) for x in range(0, VW, 32)]; base(im, 262); s = recortablev(det); w = max(2, int(s.width * e)); pega(im, s.resize((w, s.height), Image.NEAREST), 108 - w // 2, 76)
        texto(im, 108, 36, "EL TRUCO", 24, "gold", centro=True, sombra="ink") if z < 0 else entra(im, placa("PRUEBAS: 0", "white", "red", t=16), t, q(8, "demuestra"), 23, 36, 0, -70); return im

    def tanto(t):
        n = q(9, "Nadie") - .1; im = rayosv(t, "blue", "navy")
        if t < n: pega(im, recortablev(), 4, 76); base(im, 262); return im
        bustov(im, "zapatero", 116, t + .7, mira=-1); bustov(im, "picken", -14, t, E.boca(35, c.ep(9, t)), mira=1); base(im); dice(im, 18, 46, ["¡NADIE SE", "INVENTARÍA", "TANTO!"], 34, t=16); return im
    son(q(9, "Nadie") - .1, "pop", 1.2)

    def final(t):
        l, v = q(10, "Lo que") - .1, q(10, "está") - .05; im = encuadra(selva(t, cam=-6 * (t - c.ini(10))), 84, 40)
        if t < l: im = rayosv(t, "navy", "blue"); a = c.ini(10); pega(im, amplia(bicornio_(), 1).transpose(Image.FLIP_TOP_BOTTOM).resize((174, 63), Image.NEAREST), 21, 190); [pega(im, moneda(8, math.cos(t * 9 + k)), 24 + (k * 53) % 160, 60 + ((t - a) * 190 + k * 47) % 140) for k in range(12)]; texto(im, 108, 34, "PAGARON", 24, "gold", centro=True, sombra="ink"); return im
        bustov(im, "anfitrion", 48, t, c.boca(10, t), gesto="pillo"); base(im); completo(im, t, 22, 252) if t > v else texto(im, 108, 50, "¿?", 24, "gold", centro=True, sombra="ink"); return im
    [son(c.ini(10) + k * .13, "moneda", .5) for k in range(9)]; son(q(10, "Lo que") - .1, "zas"); son(q(10, "está"), "brillo")
    c.monta([(0, 0, gancho, 288), (1, 0, bandera, 284), (2, 0, ejercito, 290), (3, 0, oficinas, 288), (4, 0, prensa, 280), (5, 0, dolar, 282), (6, 0, guia, 282), (7, 0, maiz, 282), (7, "Y que los", c.rec(7, E.s_maiz, X0), 278), (8, 0, truco, 284), (9, 0, tanto, 284), (10, 0, final, 284)])
    return c, S, "maquina"


# ============ 2. EL COLCHÓN ============
def colchon_():
    c = Corto(M, ["Cuentan que este general escapó saltando sobre un colchón.", 8, 9, 10, 11, 12, 13, 14, 15, 16, "Y eso no fue lo peor que hizo. Después, vendió un país que no existía. Está en el vídeo completo."], {0: .25, 9: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    @lru_cache(None)
    def casa():
        im = cielov("noche").copy(); d = lapiz(im); cie = im.copy(); d.ellipse((168, 60, 196, 88), fill=C["cream"]); mk = Image.new("L", im.size, 0); ImageDraw.Draw(mk).ellipse((161, 56, 187, 82), fill=255); im.paste(cie, (0, 0), mk); d = lapiz(im); d.rectangle((0, 60, 108, 300), fill=C["cream"]); d.rectangle((94, 60, 108, 300), fill=C["sand"]); d.rectangle((0, 48, 118, 62), fill=C["wine"], outline=C["ink"]); d.rectangle((22, 100, 82, 176), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((16, 176, 88, 183), fill=C["tan"], outline=C["ink"]); d.polygon([(22, 100), (4, 106), (4, 180), (22, 176)], fill=C["green"], outline=C["ink"]); d.polygon([(82, 100), (100, 106), (100, 180), (82, 176)], fill=C["green"], outline=C["ink"]); return base(im, 272)

    def gancho(t):
        s = q(0, "saltando") - .15; f = q(0, "colchón") - .1; im = casa().copy(); m = amplia(E.colchon(), 1).resize((111, 39), Image.NEAREST); z = cl((t - .15) / .5); pega(im, m, 40 + 58 * z, 120 + 114 * z - 60 * math.sin(math.pi * z)) if z > 0 else None
        if t < s: r = retrato("macgregor", 0, parpadeo(t), 1, "susto", False).crop((22, 6, 98, 84)); pega(im, r.resize((58, 60), Image.NEAREST), 24, 116); texto(im, 108, 26, "UN GENERAL", 16, "cream", centro=True, sombra="ink")
        else: u = cl((t - s) / max(.1, f - s)); g = amplia(figura("macgregor", "viva", brazo=9, sombrero=False), 2); y = 80 + 16 * u - 60 * math.sin(math.pi * u) if u < 1 else 96 - 22 * abs(math.sin((t - f) * 7)) * cl(1.3 - (t - f)); pega(im, gira(g, -20 * math.sin(u * math.pi)) if u < 1 else g, 20 + 78 * u, y); texto(im, 108, 26, "¡AL COLCHÓN!", 16, "gold", centro=True, sombra="ink")
        return im
    son(.15, "zas"); son(.65, "golpe", .7); son(q(0, "saltando") - .15, "caida", .8); son(q(0, "colchón") - .1, "golpe", .6)

    def general(t):
        g = q(1, "era general"); im = encuadra(E.tierras_altas(), 60, 100); bustov(im, "macgregor", 48, t, gesto="firme", dy=14 * (1 - sale(t - c.ini(1) + .1, .3))); base(im); texto(im, 108, 24, "GREGOR", 24, "cream", centro=True, sombra="ink"); texto(im, 108, 54, "MACGREGOR", 16, "gold", centro=True, sombra="ink"); entra(im, placa("GENERAL", "ink", "gold", t=16), t, g, 46, 74, -160); sella(im, "DE VERDAD", t, g + .45, 108, 116, "green", 5); return tiembla(im, t, g + .5, 2)

    def cruza(u):
        k = cl((u - ini9 - .1) / 2.0); k = k * k * (3 - 2 * k); L = [302, 270, 230, 180, 122]; i = min(3, int(k * 4)); f = k * 4 - i; return max(14, min(168, L[i] + (L[i + 1] - L[i]) * f - 108))
    ini9 = E.ini(9)

    def cama_x(u):
        e, p = E.cuando(12, "los esp"), E.cuando(12, "en la cama"); return 12 + 146 * sale(u - e + .1, .4) * (u > e - .1) - 146 * sale(u - p + .1, .3) * (u > p - .1)

    def costumbre(t):
        u = c.ep(4, t); k = u - E.cuando(11, "salir"); im = encuadra(E.valle(), X0)
        if k < 0: pega(im, figura("macgregor"), 80, 156); [pega(im, E.medalla(), 14 + j * 56, 56 + 3 * math.sin(t * 3 + j)) for j in range(4)]; return im
        x = 80 + (30 * k if k < .5 else 15 + (k - .5) * 260); pega(im, E.anda("macgregor", t, 18), x, 154 - 4 * abs(math.sin(t * 22))); d = lapiz(im)
        for j in range(5): r = 7 - j; px = x - 6 - j * 12 + 3 * math.sin(t * 14 + j); d.ellipse((px - r, 220 - r, px + r, 220 + r), fill=C["cream" if j % 2 else "sand"])
        texto(im, 108, 56, "SALIR", 24, "cream", centro=True, sombra="wine"); texto(im, 108, 90, "CORRIENDO", 16, "gold", centro=True, sombra="wine"); return im

    def inca(t):
        m = q(8, "Majestad") - .15; L = [("PROCLAMA", 8, "wine", c.ini(8)), ("SU MAJESTAD", 16, "ink", m), ("EL INCA DE", 8, "ink", q(8, "Inca") - .1), ("NUEVA", 16, "ink", q(8, "Nueva")), ("GRANADA", 16, "ink", q(8, "Granada"))]; im = mesav().copy(); p = pergamino([], 206, 122); y = 18
        for s, tt, col, t0 in L: texto(p, 104, y, s if t0 == c.ini(8) else s[:max(0, int((t - t0) * 26))], tt, col, None, True); y += tt + 7
        pega(im, p, 4, 16); bustov(im, "macgregor", 48, t, E.boca(15, c.ep(8, t)) if t > m else 0, y=146, gesto="pillo", sombrero=t < m); base(im, 280)
        if t > m: k = rebote(t - m, .5); pega(im, corona_(50), 83, 140 - 100 * (1 - k))
        return im

    def noinca(t):
        a, b = q(9, "inca") - .05, q(9, "tampoco"); z = t - b - .35; im = rayosv(t, "wine", "mag"); bustov(im, "macgregor", 48, t, y=134, gesto="pillo" if z < 0 else "pena", sombrero=False); base(im, 268); co = corona_(50); pega(im, co if z < 0 else gira(co, -80 * z), 83 + 70 * max(0, z), 128 + (-40 * z + 330 * z * z if z > 0 else 0))
        for s, t0, y in (("INCA", a, 26), ("MAJESTAD", b, 72)): d = lapiz(im); d.rectangle((14, y, 202, y + 36), fill=C["ink"], outline=C["gold"], width=2); texto(im, 26, y + 12, s, 16, "white", None); cruz(im, 182, y + 18, 10, 5) if t > t0 else None
        return im

    def final(t):
        d_, v = q(10, "Después") - .1, q(10, "Está") - .05; k = q(10, "vendió") - .1
        if t < d_: im = rayosv(t, "wine", "ink"); bustov(im, "macgregor", 48, t, gesto="pillo"); base(im); texto(im, 108, 40, "¿LO", 24, "cream", centro=True, sombra="ink"); texto(im, 108, 72, "PEOR?", 24, "gold", centro=True, sombra="ink"); return im
        if t < v: im = mapav(); cae(im, cartel(), t, k, 108, 84); bustov(im, "macgregor", 48, t, y=170, gesto="pillo", guino=t > k + .5); base(im, 304); return tiembla(sube(im, 30), t, k + .22)
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(10, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(10), "zas"); son(q(10, "vendió") + .1, "golpe"); son(q(10, "Está"), "brillo")
    c.monta([(0, 0, gancho, 288), (1, 0, general, 284), (2, 0, c.rec(2, E.s_oceano, cruza), 274), (3, 0, c.rec(3, E.s_asciende, lambda u: 60 + 62 * cl((u - E.ini(10)) / .7) if u < E.cuando(10, "se casó") else 90), 274), (4, 0, costumbre, 274), (5, 0, c.rec(5, E.s_cama, cama_x), 274), (6, 0, c.rec(6, E.s_colchon, lambda u: 80 * sale(u - E.cuando(13, "huyó"), 1.6) if u > E.cuando(13, "huyó") else 0), 274), (7, 0, c.rec(7, E.s_tierra, 86), 274), (8, 0, inca, 294), (9, 0, noinca, 284), (10, 0, final, 286)])
    return c, S, "marcha"


# ============ 3. LA ÓPERA QUE NUNCA ESTUVO ============
def opera():
    c = Corto(M, ["Este hombre vendió un país que no existía. Pero hay un detalle que no encaja.", 71, 72, 73, 74, 75, 76, 77, "¿Timador o iluso? El caso entero está en el vídeo completo."], {0: .25, 7: .3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g))

    def gancho(t):
        v, p = q(0, "vendió") - .1, q(0, "Pero") - .1
        if t < p:
            n = q(0, "no existía") - .1; im = paredv("pine", "green").copy(); d = lapiz(im); d.rectangle((40, 24, 176, 120), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((48, 32, 168, 112), fill=C["ice"], outline=C["ink"], width=2); m = trozo_poyais(); se_borra(im, m, 108 - m.width // 2, 72 - m.height // 2, 1 - max(0, t - n) / .6)
            if t > n + .5: texto(im, 108, 60, "?", 24, "wine", centro=True, sombra="cream")
            elif t > v: sella(im, "VENDIDO", t, v, 108, 72, "red", 6)
            bustov(im, "macgregor", 48, t, gesto="pillo", guino=t > n + .3); return tiembla(base(im), t, v + .1)
        im = rayosv(t, "dusk", "navy", 160); u = t - p - .1; g = 16 * abs(math.cos(u * 5.2)) * (1 if u < 1.2 else 1.5) if u > 0 else 40; r = 4 * math.sin(u * 40) if u > 0 and g < 6 else 0; a = E.pieza_puzle("gold", "cream", False); b = E.pieza_puzle("red", "blush", True); texto(a, 40, 54, "1822", 16, "ink", None, True); texto(b, 58, 54, "HOY", 16, "white", None, True); e = t > q(0, "no encaja") - .1
        pega(im, a, 22 - g, 134 + r); pega(im, b, 100 + g, 134 - r); [texto(im, 108, y, w, 24, k, centro=True, sombra="ink") for w, y, k in (("NO", 44, "cream"), ("ENCAJA", 76, "gold"))] if e else None; return im
    son(q(0, "vendió"), "sello", 1.3); son(q(0, "no existía") - .1, "caida", .8); [son(q(0, "Pero") + (math.pi / 2 + k * math.pi) / 5.2, "maza", .6) for k in range(4)]

    def prometida(t):
        im = cielov("ocaso").copy(); d = lapiz(im); o = q(1, "ópera"); base(im, 288, "wine", "choco", "mag")
        for s, w, x, y, r in (("cupula", "catedral", 162, 196, "CATEDRAL"), ("opera", "ópera", 54, 196, "ÓPERA"), ("palacio", "palacio", 108, 290, "PALACIO")):
            t0 = q(1, w) - .1; sp = edificio(s); E.brota(im, sp, t, t0, x, y); p = placa(r, "ink", "gold"); entra(im, p, t, t0 + .15, x - p.width // 2, y - sp.height - 20 if s != "palacio" else 212 - 12, 0, -30)
        if t < o + .1: k = sale(t - c.ini(1) + .1, .35); u = cl((t - o + .3) / .35); pega(im, libro(E.GUIA, "pine", 116, 146, "1822"), 49, 86 + 260 * (1 - k) - 260 * u * u)
        return sube(im, 22)

    def repiten(t):
        im = rayosv(t, "wine", "choco"); a, b, v = c.ini(2) + .12, q(2, "artículos") - .1, q(2, "vídeos") - .1
        for t0, sp, x, y in ((a, gira(libro(["EL PAÍS", "QUE NO", "EXISTÍA"], "blue", 84, 108), 6), 4, 44), (b, gira(E.hoja_prensa(), -4), 112, 52), (v, gira(E.reproductor(), 3), 50, 174)): pega(im, sp, x, y - 220 * (1 - rebote(t - t0, .4))) if t > t0 else None
        return im

    def noesta(t):
        im = encuadra(E.escritorio(False), 84); pega(im, E.abierto().crop((0, 0, 302, 152)), -42, 92); T = [("¿ÓPERA?", c.ini(4), q(4, "No está") - .1, "NO ESTÁ"), ("¿CATEDRAL?", q(4, "¿La cat") - .1, q(4, "¿El pal") - .75, "NO ESTÁ"), ("¿PALACIO?", q(4, "¿El pal") - .1, q(4, "Tampoco") - .1, "TAMPOCO")]
        for k, (s, a, b, e) in enumerate(T):
            y = 24 + k * 78
            if t > a: d = lapiz(im); d.rectangle((10, y, 206, y + 66), fill=C["white"], outline=C["ink"], width=2); texto(im, 108, y + 6, s, 16, "ink", None, True); sella(im, e, t, b, 108, y + 45, "red", 4 if k % 2 else -4)
        return tiembla(im, t, T[2][2], 3)

    def hastie(t):
        f = q(6, "con su familia") - .1
        if t > f: return encuadra(E.s_hastie(c.ep(6, t)), 98)
        im = encuadra(playa(t, "ocaso"), 84, 40); bustov(im, "hastie", 48, t); base(im); entra(im, placa("JAMES HASTIE", "ink", "gold", t=16), t, q(6, "James"), 7, 30, 220); entra(im, placa("ASERRADOR", "white", "wine", t=16), t, q(6, "aserrador"), 31, 60, 220); return im

    def pasajero(t):
        u = c.ep(7, t); return encuadra(E.s_pasajero(u), X0 if u > E.cuando(77, "Aquel") - .1 else 40 + 126 * sale(u - E.cuando(77, "la idea") + .1, .5) * (u > E.cuando(77, "la idea") - .1))

    def final(t):
        a, b, v = c.ini(8), q(8, "o iluso") - .1, q(8, "El caso") - .1; im = encuadra(tribunal(), 84, 40); bustov(im, "anfitrion", 48, t, c.boca(8, t), gesto="pillo", guino=t > c.fin(8) - .1); base(im); r = random.Random(int(t * 8))
        if t > v: completo(im, t, 22, 252); return im
        for s, y, t0, col in (("TIMADOR", 26, a, "red"), ("ILUSO", 78, b, "sky")): d = lapiz(im); d.rectangle((8, y, 208, y + 46), fill=C["ink"], outline=C["gold"] if t > t0 else C["slate"], width=3); texto(im, 16, y + 16, s, 16, col if t > t0 else "slate", None); texto(im, 176, y + 16, f"{r.randrange(1000):03d}" if t > t0 else "---", 16, "gold" if t > t0 else "slate", None, True)
        return im
    son(c.ini(8), "maza"); son(q(8, "o iluso") - .1, "maza"); son(q(8, "El caso") - .1, "zas"); son(q(8, "está"), "brillo")
    c.monta([(0, 0, gancho, 288), (1, 0, prometida, 286), (2, 0, repiten, 280), (3, 0, c.rec(3, E.s_buscado, X0), 274), (4, 0, noesta, 276), (5, 0, c.rec(5, E.s_teatro, X0), 274), (6, 0, hastie, 282), (7, 0, pasajero, 274), (8, 0, final, 284)])
    return c, S, "misterio"


CORTOS = dict(pais=pais, colchon=colchon_, opera=opera)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
