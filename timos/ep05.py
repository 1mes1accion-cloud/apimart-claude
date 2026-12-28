"""Episodio 5: el hombre que imprimió billetes de verdad (Artur Alves dos Reis, Portugal, 1925).

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep05.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from lisboa import *
from lisboa import _gris

M = Montaje(f"{AQUI}/episodios/05-alves-reis.md", pausas={6: 4.0, 42: .5, 43: 1.4, 45: 1.0, 59: 1.0, 87: 1.7, 88: 1.4, 101: 1.2, 110: 1.0, 113: .8, 114: 1.6, 117: 2.2}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []; P = []
son = lambda t, n, g=1.0: FX.append((t, n, g))
giro = lambda t, a, b, v=8: rayos(int(t * v) % 24, a, b).copy()
JUEZ = lambda k, lor=False: (lambda b, p, m, g: juezp(k, p, lor, g, b, m))


def q5(v): return round(cl(v) * 5) / 5


def q20(v): return round(cl(v) * 24) / 24


def cara(im, quien, x, y, t, n=None, gesto="normal", mira=0, guino=False, ojos=None):
    f = quien if callable(quien) else lambda *a: retrato(quien, *a); d = 0 if callable(quien) else len(quien) * .3; pega(im, f(q5(boca(n, t)) if n is not None else 0, "guiño" if guino else parpadeo(t, d) if ojos is None else ojos, mira, gesto), x, y)


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False):
    pega(im, busto("anfitrion", boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


def anda(q, t, v=9, **k): return figura(q, "anda", int(t * v) % 4, **k)


def miles(v): return f"{int(v):,}".replace(",", ".")


def visera(im, x, y):
    """Visera verde de impresor para el busto que está en (x, y)."""
    d = lapiz(im); d.rectangle((x + 32, y + 26, x + 88, y + 34), fill=C["ink"]); d.polygon([(x + 30, y + 34), (x + 90, y + 34), (x + 100, y + 44), (x + 20, y + 44)], fill=C["green"], outline=C["ink"]); d.line((x + 32, y + 36, x + 80, y + 36), fill=C["mint"])


def rotulin(im, x, y, w, arriba, abajo, col="gold", t=16):
    """Marcador negro con título y cifra, centrado en x."""
    d = lapiz(im); d.rectangle((x - w // 2, y, x + w // 2, y + 24 + t), fill=C["ink"], outline=C["gold"], width=2); texto(im, x + 1, y + 7, arriba, 8, "white", centro=True); texto(im, x + 1, y + 19, abajo, t, col, centro=True)


def fallos(im, t, n, t0, x=262, y=8):
    """El contador de fallos: aparece con n-1 y se enciende el n en t0."""
    d = lapiz(im); q = t - t0; a = 3 * math.sin(q * 40) * math.exp(-q * 6) if q > 0 else 0; x += a; d.rectangle((x, y, x + 114, y + 36), fill=C["ink"], outline=C["red" if 0 < q < .5 and int(q * 10) % 2 == 0 else "gold"], width=2); texto(im, x + 58, y + 6, "FALLOS", 8, "white", centro=True)
    for k in range(4): xx = x + 16 + k * 22; on = k < n - (q < 0); lapiz(im).rectangle((xx, y + 17, xx + 15, y + 31), fill=C["wine" if on else "coal"], outline=C["slate"]); cruz(im, xx + 8, y + 24, 5, 2) if on else None
    return im


NOTA2 = lru_cache(None)(lambda: reduce(nota(), 94, 50))


def en_mesa(im, sp, t, t0, x, y, dx=0, dy=30, ang=0):
    if t < t0: return
    pega(im, gira(sp, ang) if ang else sp, x + dx * (1 - sale(t - t0, .3)), y + dy * (1 - sale(t - t0, .3)))


# ============ 1. EL GANCHO ============
def s_londres(t):
    b = cuando(0, "Un señor") - .1; c = b + 2.0; im = calle_w(t, c - .45 < t); k = cl((t - b) / 2.0)
    if t > b - .6: x = -50 + 340 * ((t - b + .6) / 2.6); pega(im, anda("marang", t, 9), min(x, 288), 116) if t < c + .25 else None
    entra(im, placa("LONDRES, 1924", "ink", "gold", t=16), t, .15, 10, 10, -240); return im


son(.15, "zas"); [son(cuando(0, "Un señor") - .6 + k * .24, "paso", 1.1) for k in range(11)]; son(cuando(0, "Un señor") + 1.5, "cerrojo", .8)


def s_encarga(t):
    a = cuando(0, "Y encarga") - .1; im = despacho_w().copy(); cara(im, "marang", 22, 54, t, None, "pillo", 1); cara(im, "waterlow", 240, 54, t, None, "normal", -1); mesa_w(im); en_mesa(im, nota(), t, a + .1, 116, 102, -120, 0, 3); dice(im, 118, 22, ["DE ESTOS.", "MUCHOS."], 12) if t > a + .7 else None; return im


son(cuando(0, "Y encarga"), "papel", 1.2); son(cuando(0, "Y encarga") + .6, "pop")


def s_buenos(t):
    a, b, c, e = ini(1), cuando(1, "De los") - .1, cuando(1, "las planchas") - .1, cuando(1, "y la imprenta") - .1
    if t < b: im = giro(t, "slate", "coal", 5); pega(im, gira(nota(k=2), 3 * math.sin(t * 2)), 36, 20); sella(im, "FALSOS", t, a + .1, 192, 66, "grey", 6, 32); cruz(im, 192, 84, 60, 12) if t > a + .45 else None; return tiembla(im, t, a + .5)
    im = taller5(t); [pega(im, NOTA2(), (k * 104 + (t - b) * 60) % 520 - 104, 134) for k in range(5)]; entra(im, placa("LAS MISMAS PLANCHAS", "ink", "mint"), t, c, 20, 58, -200); entra(im, placa("LA MISMA IMPRENTA", "ink", "gold"), t, e, 220, 58, 200); return im


son(ini(1) + .1, "sello", .9); son(ini(1) + .5, "tacha"); [son(cuando(1, "De los") + k * .45, "prensa", .6) for k in range(9)]; son(cuando(1, "las planchas"), "pop"); son(cuando(1, "y la imprenta"), "pop")


def tampon(im, t, t0, x, y, pinta=False, txt="PERMISO", n=9, paso=.5):
    """El sello baja una y otra vez sobre el papel; solo deja marca si pinta."""
    q = t - t0; f = (q % paso) / paso if 0 < q < n * paso else 1; h = 34 * abs(math.cos(f * math.pi)) ** .6 if 0 < q < n * paso else 34; s = sellador(); pega(im, s, x - s.width // 2, y - s.height + 6 - h); return f


def papel_sello(t, x=30, y=96): c = capa(186, 92); d = lapiz(c); d.rectangle((1, 1, 184, 90), fill=C["cream"], outline=C["ink"]); d.line((1, 90, 184, 90), fill=C["sand"]); texto(c, 93, 10, "PEDIDO DE BILLETES", 8, "ink", None, True); d.line((12, 22, 172, 22), fill=C["tan"]); return c


def s_problema(t):
    b = cuando(2, "El Banco") - .1
    if t < b:
        im = giro(t, "navy", "dusk", 5); p = papel_sello(t); pega(im, p, 18, 78); d = lapiz(im); d.rectangle((50, 112, 172, 154), outline=C["tan"], width=2); texto(im, 112, 128, "PERMISO", 16, "sand", None, True) if 0 else None; tampon(im, t, ini(2) + .1, 112, 142, n=4, paso=.42); presentador(im, 238, 82, t, 2, "pena" if t > ini(2) + 1.2 else "pillo", -1); visera(im, 238, 82); entra(im, placa("PERMISO", "white", "red"), t, ini(2), 80, 58, 0, -50); return im
    im = banco_pt().copy(); k = sale(t - b, .4); d = lapiz(im); pega(im, amplia(figura("goberna", "pie", 0, True), 1), 180, 112); pega(im, gira(periodico(["TODO", "BIEN"], 44, 40), 0), 168, 132) if t > b else None; dice(im, 214, 86, ["¿QUÉ BILLETES?"], 14) if t > b + .7 else None; [d.ellipse(q, fill=C["slate"]) for q in ()]; pajaros(im, t); return im


[son(ini(2) + .3 + k * .42, "golpe", .5) for k in range(4)]; son(cuando(2, "El Banco"), "zas", .7); son(cuando(2, "El Banco") + .65, "pop")


def s_reis(t):
    a, b = ini(3), cuando(3, "Artur") - .1; im = pared("green", "pine").copy(); pega(im, marco(retrato("reis", 0, parpadeo(t), 0, "pillo" if t > b else "normal"), 126, 112, "wine"), 122, 10 - 150 * (1 - rebote(t - a, .5))); entra(im, placa("28 AÑOS", "ink", "cream"), t, cuando(3, "veintiocho") - .1, 286, 60, 120); entra(im, placa("ARTUR ALVES DOS REIS", "ink", "gold"), t, b, 110, 146, 0, 70); [destello(im, x, y, t + x) for x, y in ((104, 30), (282, 40))] if t > b else None; return im


son(ini(3) + .2, "golpe", .8); son(cuando(3, "veintiocho"), "pop", .8); son(cuando(3, "Artur"), "pop")


def s_genio(t):
    a = ini(4); im = giro(t, "gold", "orange", 5); L = (libro(["EL GOLPE", "PERFECTO"], "wine", 84, 110), libro(["UN", "GENIO"], "navy", 84, 110), libro(["SIN UN", "FALLO"], "pine", 84, 110))
    for k, s in enumerate(L): cae(im, gira(s, (7, 0, -6)[k]), t, a + .15 + k * .55, 70 + k * 122, 28 + 3 * math.sin(t * 3 + k), .5)
    if t > cuando(4, "de un genio") - .1: pega(im, corona_(44), 169, 2 + 3 * math.sin(t * 6)); [destello(im, x, y, t + x) for x, y in ((130, 26), (252, 26), (192, 150))]
    return im


[son(ini(4) + .4 + k * .55, "golpe", .8) for k in range(3)]; son(cuando(4, "de un genio"), "brillo")


def s_pata(t):
    b = cuando(5, "Y el genio") - .1
    if t < b: im = tinte(estantes().crop((0, 0, W, H)), "ink", .35); [pega(im, carpeta(("JUICIO", "CARTAS", "LORES")[k], 118, 40), 30 + k * 6, 134 - k * 30 + 160 * (1 - sale(t - ini(5) - k * .12, .3))) for k in range(3)]; presentador(im, 214, 82, t, 5, "normal", -1); pega(im, amplia(lupa(15), 1), 190 + 6 * math.sin(t * 3), 118 + 4 * math.cos(t * 3)); return im
    im = lisboa(t, "dia", 120, False); T = [b + .25, cuando(5, "y otra") - .1, cuando(5, "y otra.") - .1 if "y otra." in M.TXT[5] else fin(5) - .6]; n = sum(t > a + .2 for a in T); x = 10 + 100 * (t - b); q = min([t - a for a in T if t > a] or [9]); v = q < .5
    s = figura("reis", "viva", 0, False, 0) if v else anda("reis", t, 9); s = gira(s, -28 * math.sin(cl(q / .5) * math.pi)) if v else s; pega(im, s, x - (s.width - 56) // 2, 116 - (12 * math.sin(cl(q / .5) * math.pi) if v else 0)); d = lapiz(im)
    for a in T: xx = 10 + 100 * (a + .15 - b) + 30; d.rectangle((xx, 178, xx + 14, 190), fill=C["slate"], outline=C["ink"]); d.ellipse((xx - 1, 174, xx + 15, 181), fill=C["grey"], outline=C["ink"])
    for k in range(3): xx = 128 + k * 44; lapiz(im).rectangle((xx, 18, xx + 36, 54), fill=C["ink"], outline=C["gold"], width=2); cruz(im, xx + 18, 36, 11, 5) if k < n else None
    if v: dice(im, x + 34, 84, ["¡UY!"], 10)
    return im


[son(ini(5) + k * .12, "papel") for k in range(3)]; [son(a, "caida", .8) for a in (cuando(5, "Y el genio") + .25, cuando(5, "y otra") - .05, fin(5) - .6)]


@lru_cache(None)
def cartel_plan(roto=True):
    c = capa(196, 86); d = lapiz(c); d.rectangle((1, 1, 194, 84), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((6, 6, 189, 79), outline=C["tan"]); texto(c, 98, 16, "EL PLAN", 24, "wine", None, True); [d.line((20, y, 158, y), fill=C["grey"]) for y in (52, 60, 68)]
    if roto: [d.line(q, fill=C["ink"], width=2) for q in ([(60, 0), (72, 22), (58, 44), (76, 66), (66, 85)], [(120, 85), (112, 60), (128, 40), (116, 20), (126, 0)], [(72, 22), (96, 30), (116, 20)])]
    return c


def tirita(w=40): c = capa(w + 2, 14); d = lapiz(c); d.rounded_rectangle((1, 1, w, 12), 5, fill=C["skin"]); d.rectangle((w // 2 - 7, 1, w // 2 + 7, 12), fill=C["peach"]); [d.point((x, y), fill=C["skin3"]) for x in (6, 10, w - 6, w - 10) for y in (4, 8)]; return contorno(c)


def s_arregla(t):
    a = ini(6); im = giro(t, "dusk", "navy", 4); pega(im, cartel_plan(), 94, 12); T = [a + .35, a + 1.0, a + 1.65]
    for k, (x, y, g) in enumerate(((144, 34, 40), (204, 52, -35), (176, 22, 12))): pega(im, gira(tirita(), g), x, y) if t > T[k] else None
    for k, (q, s) in enumerate((("waterlow", "LA IMPRENTA"), ("goberna", "EL BANCO"), ("consulc", "EL GOBIERNO"))):
        if t > T[k] - .25: x = 24 + k * 116; cara(im, q, x - 6, 84 + 140 * (1 - sale(t - T[k] + .25, .3)), t, None, "pillo", (1, 0, -1)[k]); entra(im, placa(s, "ink", "gold"), t, T[k], x + 54 - ancho(s) // 2, 168, 0, 40)
    return im


[son(ini(6) + a, "pop", 1.1) for a in (.35, 1.0, 1.65)]


def s_titulo(t):
    q = t - fin(6) - .4; im = giro(t, "navy", "dusk", 6); d = lapiz(im); d.rectangle((0, 0, W, 16), fill=C["ink"]); d.line((0, 17, W, 17), fill=C["gold"]); x = -260 * (1 - sale(q, .35)); texto(im, 22 + x, 44, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22 - x * 1.5, 76, "DE UN TIMO", 24, "gold", sombra="wine")
    pega(im, busto("anfitrion", 0, "guiño" if q > 2.3 else parpadeo(t), 0, "pillo"), 262, 184 - 132 * sale(q - .1, .4)); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"])
    if q > .8: entra(im, placa("EPISODIO 5", "ink", "gold"), t, fin(6) + 1.2, 22, 116, 0, 90); texto(im, 23, 140, "EL HOMBRE QUE IMPRIMIÓ"[:int((q - .8) * 30)], 8, "white"); texto(im, 23, 154, "BILLETES DE VERDAD"[:max(0, int((q - 1.4) * 30))], 8, "white")
    return im


son(fin(6) + .4, "zas", 1.3); son(fin(6) + 1.2, "moneda"); son(fin(6) + 2.7, "brillo")
P += [(0, 0, s_londres), (0, "Y encarga", s_encarga), (1, 0, s_buenos), (2, 0, s_problema), (3, 0, s_reis), (4, 0, s_genio), (5, 0, s_pata), (6, 0, s_arregla), (6, (.4,), s_titulo)]


# ============ 2. INGENIERO DE TODO ============
def s_nace(t):
    b = cuando(7, "De joven") - .1; c = cuando(7, "que entonces") - .1
    if t < b: im = lisboa(t, "dia", 60); entra(im, placa("LISBOA, 1896", "ink", "gold", t=16), t, cuando(7, "en Lisboa") - .05, 150, 34, 0, -60); return im
    im = mapa_africa().copy(); k = cl((t - b - .2) / 1.6); x, y = ruta(im, [AF(-9.3, 38.7), AF(-17, 30), AF(-21, 15), AF(-14, 2), AF(2, -6), AF(12.5, -9)], k); s = barco(70).resize((52, 22), Image.NEAREST) if 0 else reduce(barco(200), 60, 25); pega(im, s, x - 30, y - 22 + math.sin(t * 5)); texto(im, 108, 34, "LISBOA", 8, "wine", "cream"); texto(im, 232, 154, "ANGOLA", 8, "pine", "cream")
    if t > c: entra(im, placa("COLONIA PORTUGUESA", "white", "wine"), t, c, 18, 150, -180)
    return im


son(ini(7), "campana", .5); son(cuando(7, "en Lisboa"), "pop"); son(cuando(7, "De joven"), "zas", .7); son(cuando(7, "De joven") + .4, "ola", .8); son(cuando(7, "que entonces"), "pop", .8)


@lru_cache(None)
def diploma(n=0, w=180, h=150, firma=0):
    """El título inventado; n materias escritas."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"], outline=C["ink"]); d.rectangle((5, 5, w - 4, h - 4), outline=C["gold"], width=2); texto(c, w // 2 + 1, 14, "TÍTULO", 16, "wine", None, True); texto(c, w // 2 + 1, 38, "ESCUELA POLITÉCNICA", 8, "ink", None, True); texto(c, w // 2 + 1, 50, "DE INGENIERÍA", 8, "ink", None, True); texto(c, w // 2 + 1, 62, "DE OXFORD", 8, "ink", None, True); d.line((20, 76, w - 20, 76), fill=C["tan"])
    if n == 0: [d.line((24, y, w - 26 - y % 13, y), fill=C["grey"]) for y in (86, 94, 102, 110)]; pega(c, lacre(12), w - 46, 112); d = lapiz(c); d.line([(24 + 6 * k, 130 - (k * 7 % 11)) for k in range(12)][:max(2, firma + 2)], fill=C["navy"], width=2)
    return c


def s_sehizo(t):
    b = cuando(8, "Así que") - .1
    if t < b: im = taquilla("SE BUSCA INGENIERO", "tan", "brown", "choco", "wine").copy(); cara(im, "empleado", 132, 40, t, None, "firme", -1); mostrador(im); pega(im, amplia(figura("reis", "pie", 0), 1), 60, 106); [entra(im, placa("SIN TÍTULO", "white", "red", t=16), t, cuando(8, "título") - .1, 206, 90, 160)]; dice(im, 214, 40, ["¿Y EL TÍTULO?"], 14) if t > ini(8) + .1 and t < cuando(8, "título") + 3 else None; return im
    im = escritorio().copy(); llama(im, 28, 14, t); q = t - b; pega(im, diploma(0, firma=int(cl(q / 1.2) * 11)), 100, 14 + 180 * (1 - sale(q, .3))); k = cl((q - .1) / 1.2); x = 124 + 66 * k; pega(im, pluma_(), x, 84 + 4 * math.sin(t * 20) * (k < 1)); sella(im, "HECHO", t, fin(8) - .1, 304, 110, "green", 8, 16) if t > fin(8) - .1 else None; return im


son(ini(8) + .1, "pop"); son(cuando(8, "título") - .05, "sello"); [son(cuando(8, "Así que") + .1 + k * .13, "pluma", .8) for k in range(9)]; son(fin(8) - .1, "sello", .8)


@lru_cache(None)
def colegio():
    """Un colegio inglés de piedra que no existe."""
    c = capa(220, 140); d = lapiz(c); d.rectangle((10, 50, 208, 138), fill=C["sand"]); d.rectangle((86, 22, 134, 138), fill=C["cream"]); [d.polygon([(x, 22), (x + 5, 4), (x + 10, 22)], fill=C["tan"]) for x in (84, 126)]; [d.rectangle((x, 44, x + 8, 52), fill=C["sand"]) for x in range(10, 208, 16) if not 78 < x < 134]
    for x in (22, 52, 148, 178): d.pieslice((x, 62, x + 18, 84), 180, 360, fill=C["navy"]); d.rectangle((x, 73, x + 18, 104), fill=C["navy"]); d.line((x + 9, 64, x + 9, 104), fill=C["cream"]); d.line((x, 84, x + 18, 84), fill=C["cream"])
    d.ellipse((100, 34, 120, 54), fill=C["navy"], outline=C["gold"], width=2); d.pieslice((94, 94, 126, 126), 180, 360, fill=C["choco"]); d.rectangle((94, 110, 126, 138), fill=C["choco"]); d.line((110, 96, 110, 138), fill=C["ink"], width=2); return contorno(c)


def s_oxford(t):
    b = cuando(9, "Que no") - .1; im = cielo_dia().copy(); [pega(im, nube(k + 2, 100, "white"), (k * 150 + t * 6) % (W + 120) - 110, 8 + k * 14) for k in range(3)]; d = lapiz(im); d.rectangle((0, 168, W, H), fill=C["green"]); d.line((0, 168, W, 168), fill=C["mint"]); k = 1 - cl((t - b - .15) / .7) if t > b else 1; se_borra(im, colegio(), 82, 30, k); entra(im, placa("ESC. POLITÉCNICA DE OXFORD", "ink", "cream"), t, ini(9) + .1, 78, 172, 0, 50) if k == 1 else None
    if t > b + .6: entra(im, cartel("AQUÍ NO HAY NADA", 8), t, b + .6, 120, 112, 0, 90); pega(im, reduce(barril(), 26, 32), 40, 146); d = lapiz(im); x = (t * 60) % 460 - 40; [d.arc((x - r, 160 - r, x + r, 160 + r), a, a + 200, fill=C["tan"], width=2) for r, a in ((9, t * 200), (6, 90 + t * 200), (3, 200 + t * 200))]
    return im


son(ini(9) + .1, "pop"); son(cuando(9, "Que no") + .1, "burbujas"); son(cuando(9, "Que no") + .6, "golpe", .7)

MATERIAS = ("FÍSICA", "QUÍMICA", "GEOLOGÍA", "MATEMÁTICAS", "MATEM. PURAS", "MATEM. APLICADAS")


def s_materias(t):
    T = [cuando(10, "Física") - .08, cuando(10, "química") - .08, cuando(10, "geología") - .08, ini(11) - .05, cuando(11, "matemáticas puras") - .08, cuando(11, "matemáticas aplicadas") - .08]; n = sum(t > a for a in T); im = despacho_r(False).copy(); d = lapiz(im); u = [0] + T; j = n - 1; e = sale(t - T[j], .35) if n else 0; largo = 60 + 24 * (max(0, n - 1) + (e if n else 0)); y0 = 14 - max(0, largo - 138) * 1.0
    c = capa(190, 260); dc = lapiz(c); dc.rectangle((4, 4, 184, 14 + largo), fill=C["cream"], outline=C["ink"]); dc.rounded_rectangle((0, 0, 188, 12), 5, fill=C["sand"], outline=C["ink"]); texto(c, 94, 18, "TÍTULO DE INGENIERO", 8, "wine", None, True); dc.line((14, 32, 174, 32), fill=C["tan"])
    for k in range(n): yy = 40 + k * 24; texto(c, 18, yy + 4, MATERIAS[k], 8, "ink", None); visto(c, 166, yy + 7, 6, 3)
    dc = lapiz(c); dc.rounded_rectangle((0, 8 + largo, 188, 20 + largo), 5, fill=C["sand"], outline=C["ink"]); pega(im, c, 26, y0); cara(im, "reis", 238, 82 - 3 * abs(math.sin(t * 5)) * (n > 0), t, None, "pillo", -1); return im


[son(cuando(10, w) - .05, "pluma", 1.0) for w in ("Física", "química", "geología")]; [son(a, "papel") for a in (ini(11), cuando(11, "matemáticas puras"), cuando(11, "matemáticas aplicadas"))]


def s_notario(t):
    b, c = cuando(12, "Y en Angola") - .1, cuando(12, "Lo peor") - .1
    if t < b:
        im = estantes().crop((40, 0, 40 + W, H)).copy(); cara(im, "notario", 56, 40, t, None, "normal", 1); pega(im, periodico(["DEPORTES"], 84, 66), 226, 60 + 2 * math.sin(t * 2)); mostrador(im, 156); k = min(4, int((t - ini(12)) / .5)); [pega(im, sellito(j), 118 + j * 14, 150 - 6 * (j % 2)) for j in range(k)]; q = ((t - ini(12)) % .5) / .5; s = sellador(); pega(im, s, 104 + k * 14, 96 + 30 * abs(math.sin(q * math.pi))); entra(im, placa("NOTARIO", "ink", "gold"), t, ini(12) + .1, 82, 178, 0, 40); return im
    im = mapa_africa().copy() if t < c else giro(t, "mint", "green", 5)
    if t < c: pega(im, tinte(im, "ink", .3), 0, 0); pega(im, diploma(), 32, 18); sella(im, "VALE", t, b + .5, 262, 100, "green", 8, 24); dice(im, 226, 34, ["SIN PREGUNTAS"], 12) if t > cuando(12, "nadie") - .1 else None; return im
    cara(im, "reismono", 132, 82, t, None, "pillo", 0); d = lapiz(im); a = math.sin(t * 6) * 14; w = capa(60, 60); dw = lapiz(w); dw.line((14, 46, 42, 18), fill=C["grey"], width=8); dw.arc((34, 6, 54, 26), 300, 210, fill=C["grey"], width=6); pega(im, gira(contorno(w), a), 58, 86); pega(im, gira(contorno(w).transpose(Image.FLIP_LEFT_RIGHT), -a), 264, 86); [destello(im, x, y, t + x) for x, y in ((110, 40), (276, 44))]; entra(im, placa("SE LE DABA BIEN", "ink", "gold", t=16) if ancho("SE LE DABA BIEN", 16) < 300 else placa("SE LE DABA BIEN", "ink", "gold"), t, cuando(12, "se le") - .1, 70, 28, 0, -60); return im


[son(ini(12) + .25 + k * .5, "sello", .7) for k in range(4)]; son(cuando(12, "Y en Angola"), "zas", .7); son(cuando(12, "Y en Angola") + .5, "sello"); son(cuando(12, "nadie"), "pop"); son(cuando(12, "se le"), "brillo")


def s_loco(t):
    b, c = ini(13) + 1.9, cuando(13, "Con veintidós") - .1; viva = t > b; im = cielo_dia().copy(); pega(im, montes(7, "peach", None, (30, 60)), -60, 24); d = lapiz(im); d.rectangle((0, 160, W, H), fill=C["tan"]); [d.line((x, 166, x + 20, 166), fill=C["brown"]) for x in range(0, W, 31)]; d.rectangle((0, 172, W, 175), fill=C["slate"], outline=C["ink"]); q = max(0, t - b - .4); mx = 30 * q * q if t < c + .2 else 30 * (c + .2 - b - .4) ** 2 + 60 * (t - c - .2); [d.rectangle((x, 175, x + 14, 180), fill=C["choco"]) for x in range(-20, W, 24)]
    x = 70 + mx; pega(im, locomotora(int(q * 12) % 4 if viva else 0, viva), x, 62)
    if viva: humareda(im, x + 152, 58, t); [destello(im, x + 30, 80, t)]
    else: [telaranas(im, a, 66, 24, s, 1) for a, s in ((74, 1), (278, -1))]; dice(im, 236, 26, ["Q.E.P.D."], 14)
    if t < b + .3: pega(im, figura("reismono", "senala", 0, False, int(t * 6) % 3 * 4), 26, 108)
    else: pega(im, figura("reismono", "viva", 0, False, int(t * 5) % 2 * 3), x + 8, 20) if x < W else None
    if t > c: im = tinte(im, "ink", .25) if x > W else im; entra(im, placa("INGENIERO JEFE A LOS 22", "ink", "gold"), t, c + .1, 96, 24, 0, -50)
    return im


[son(ini(13) + .2 + k * .3, "engranaje", .7) for k in range(5)]; son(ini(13) + 1.9, "silbato", .8); son(ini(13) + 2.4, "tren", .9); son(cuando(13, "Con veintidós"), "pop")
P += [(7, 0, s_nace), (8, 0, s_sehizo), (9, 0, s_oxford), (10, 0, s_materias), (12, 0, s_notario), (13, 0, s_loco)]


# ============ 3. CINCUENTA Y CUATRO DÍAS ============
@lru_cache(None)
def cheque5(k=1, sello_=False):
    c = capa(150, 66); d = lapiz(c); d.rectangle((1, 1, 148, 64), fill=C["mint"], outline=C["ink"]); d.rectangle((4, 4, 145, 61), outline=C["green"]); texto(c, 75, 9, "CHEQUE", 8, "pine", None, True); texto(c, 10, 24, "NUEVA YORK", 8, "ink", None); d.line((10, 38, 90, 38), fill=C["green"]); texto(c, 100, 24, "$$$$", 8, "wine", None); d.line([(84 + k_ * 5, 54 - (k_ * 7 % 9)) for k_ in range(11)], fill=C["navy"]); return amplia(contorno(c), k) if k > 1 else contorno(c)


def s_compra(t):
    b = cuando(14, "con cheques") - .1; im = lisboa(t, "dia", 200, False)
    if t < b: d = lapiz(im); d.rectangle((0, 172, W, 175), fill=C["slate"], outline=C["ink"]); s = tren(); pega(im, s, -330 + (t - ini(14)) * 190, 114); humareda(im, -330 + (t - ini(14)) * 190 + 306, 110, t); entra(im, placa("SE VENDE", "white", "wine", t=16), t, ini(14) + 1.0, 126, 36, 0, -70); return im
    im = giro(t, "blue", "navy", 5); pega(im, gira(cheque5(2), 3 * math.sin(t * 2)), 42, 24); q = t - b; sella(im, "SIN FONDOS", t, cuando(14, "sin fondos") - .05, 192, 110, "red", 7, 24); d = lapiz(im); [(d.line((x, y, x - 5, y - 4 - 3 * math.sin(t * 25)), fill=C["cream"], width=2), d.line((x, y, x + 5, y - 4 - 3 * math.sin(t * 25)), fill=C["cream"], width=2)) for x, y in ((90 + 40 * math.sin(t * 1.7), 40 + 14 * math.cos(t * 2.3)), (300 + 30 * math.sin(t * 2.1 + 1), 50 + 20 * math.sin(t * 1.9)))]; return tiembla(im, t, cuando(14, "sin fondos") + .05)


son(ini(14), "tren", .8); son(ini(14) + 1.0, "pop"); son(cuando(14, "con cheques"), "papel", 1.2); son(cuando(14, "sin fondos") - .05, "sello", 1.5)

RUTA_NY = [(86, 40), (140, 58), (200, 66), (262, 72), (300, 100)]


def s_cheque_barco(t):
    im = mapa_atlantico().copy(); k = cl((t - ini(15)) / (fin(15) + .4 - ini(15))) * .8; x, y = ruta(im, RUTA_NY[::-1], k); s = reduce(barco(200), 64, 27); s = s.transpose(Image.FLIP_LEFT_RIGHT); pega(im, s, x - 32, y - 24 + math.sin(t * 5)); pega(im, reduce(cheque5(), 40, 18), x - 18, y - 42 + math.sin(t * 5)); texto(im, 36, 26, "NUEVA YORK", 8, "wine", "cream"); texto(im, 300, 108, "LISBOA", 8, "wine", "cream"); entra(im, placa("VELOCIDAD: BARCO", "ink", "gold"), t, cuando(15, "y viajaban") - .1, 120, 150, 0, 60); r = reloj(20, 6 + (t - ini(15)) * 3); pega(im, r, 324, 20); return im


son(ini(15), "papel"); son(ini(15) + .5, "ola", .7); son(cuando(15, "y viajaban"), "pop", .8); [son(ini(15) + k * .35, "tic", .9) for k in range(8)]


def s_circulo(t):
    a, b, c = ini(16), cuando(16, "y pagarla") - .1, cuando(16, "con el dinero") - .1; im = giro(t, "dusk", "navy", 3); s = edificio("palacio", "cream", "sand", "wine"); pega(im, s, 236, 60); texto(im, 298, 140, "LA EMPRESA", 8, "white", centro=True); cara(im, "reis", 24, 62, t, None, "pillo", 1); sella(im, "MÍA", t, cuando(16, "quedarse") - .05, 300, 40, "green", 6, 16)
    if t > b:
        d = lapiz(im)
        for j in range(8):
            q = (t * .33 + j / 8) % 1; an = q * 2 * math.pi; x, y = 192 - 74 * math.cos(an), 100 - 62 * math.sin(an); s = fajoe(2) if an < math.pi and 0 else notita(); pega(im, s, x - 17, y - 10)
        flecha(im, 176, 34, 214, 34, "gold", 5); flecha(im, 214, 166, 176, 166, "gold", 5)
        if t > c: entra(im, placa("CON SU PROPIO DINERO", "ink", "gold"), t, c, 112, 96, 0, 70)
    return im


son(cuando(16, "quedarse") - .05, "sello", 1.1); [son(cuando(16, "y pagarla") + k * .3, "moneda", .45) for k in range(9)]; son(cuando(16, "con el dinero"), "pop")


def palotes(im, x, y, n, col="cream"):
    d = lapiz(im)
    for k in range(n): g, r = divmod(k, 5); xx, yy = x + (g % 6) * 30 + r * 4, y + (g // 6) * 18; d.line((xx, yy, xx, yy + 12), fill=C[col], width=2) if r < 4 else d.line((xx - 19, yy + 10, xx + 1, yy + 2), fill=C[col], width=2)


def s_carcel(t):
    b = cuando(17, "Cincuenta") - .1; im = celda().copy(); cara(im, "reis", 150, 82, t, None, "pena" if t < b else "firme", 0); palotes(im, 16, 22, 54 if t > fin(17) else int(54 * cl((t - b) / max(.4, fin(17) - b))) if t > b else 1)
    if t > b: rotulin(im, 304, 78, 116, "DÍAS", str(max(1, int(54 * cl((t - b) / max(.4, fin(17) - b))))), "gold", 24)
    else: entra(im, placa("JULIO DE 1924", "ink", "gold"), t, ini(17) + .1, 262, 90, 150)
    rejas(im, rebote(t - cuando(17, "en la cárcel") + .4, .5) if t < b else 1, 44) if t > cuando(17, "acabó") - .1 else None
    if t > b: rotulin(im, 304, 78, 116, "DÍAS", str(max(1, int(54 * cl((t - b) / max(.4, fin(17) - b))))), "gold", 24)
    return im


son(cuando(17, "acabó") + .2, "cerrojo", 1.4); [son(cuando(17, "Cincuenta") + k * .1, "tic", 1.0) for k in range(12)]


def s_estudia(t):
    im = celda().copy(); q = t - ini(18); cara(im, "reis", 60, 82, t, None, "normal", 1 if int(t * 2) % 3 else 0); [pega(im, libro(l, c, 66, 84), 184 + k * 64, 76 + 5 * k + 140 * (1 - sale(q - k * .25, .35))) for k, (l, c) in enumerate(((["BANCO", "DE", "PORTUGAL"], "wine"), (["LEYES"], "navy"), (["CUENTAS"], "pine")))]; [pega(im, notita(("cream", "peach")[k % 2], 30, 16), 180 + (k * 47) % 180, 30 + (k * 23) % 40 + 2 * math.sin(t * 3 + k)) for k in range(0)]
    pega(im, amplia(bombilla(int(t * 9) % 11 != 0), 1), 108, 44); return luz(im, 200, 110, 200, "ink", 60)


[son(ini(18) + .1 + k * .25, "papel") for k in range(3)]; son(ini(18), "foco", .8)


def tiza(im, x, y, s, t=8, col="cream", centro=False): texto(im, x, y, s, t, col, None, centro)


def s_cien(t):
    a, b, c = cuando(19, "Una") - .1, cuando(19, "el doble") - .1, cuando(19, "y ya iba") - .1; im = pizarra().copy(); d = lapiz(im); k = cl((t - c - .1) / 1.6) if t > c else 0; z = 1 / (1 + 5 * sale(t - c - .2, 1.6)) if t > c else 1; h1 = max(3, 26 * z)
    tiza(im, 20, 12, "1. LO QUE PUEDE IMPRIMIR"); d.line((20, 24, 212, 24), fill=C["cream"])
    for i, (s, h, col, t0) in enumerate((("CAPITAL", h1, "sky", a + .2), ("LA LEY: x2", h1 * 2, "mint", b), ("YA IBA: x100", h1 * 100, "red", c))):
        if t < t0: continue
        g = sale(t - t0, .4) if i < 2 else cl((t - t0) / 2.2) ** 1.6; hh = min(200, h * g); x = 40 + i * 114; d.rectangle((x, 160 - hh, x + 62, 160), fill=C[col], outline=C["cream"]); tiza(im, x + 32, 166, s, 8, "cream", True)
    if t > c + .8: [pega(im, notita(), 268 + (j * 37) % 62 - 8, 150 - ((t * 90 + j * 41) % 160)) for j in range(6)]; tiza(im, 200, 60, "¡x100!", 16, "gold", True)
    d.line((12, 161, W - 14, 161), fill=C["cream"]); return im


son(ini(19), "tecla"); [son(cuando(19, w) - .05, "tecla", 1.6) for w in ("Una", "el doble")]; [son(cuando(19, "y ya iba") + .2 + k * .13, "bip", .4) for k in range(12)]


def s_mismonum(t):
    b = cuando(20, "dos billetes") - .1; im = pizarra().copy(); tiza(im, 20, 12, "2. ¿QUIÉN MIRA LOS NÚMEROS?"); q = t - b; [pega(im, gira(nota("1-B 04512"), (4, -4)[k]), (26, 204)[k] + (0 if t > b else 0), 34 + 200 * (1 - sale(q - k * .15, .3))) for k in range(2)] if t > b else None
    if t < b + .1: cara(im, "empleado", 132, 60, t, None, "normal", 0, ojos=True); texto(im, 246, 52 - 6 * ((t * 1.1) % 1), "Z", 16, "cream"); texto(im, 264, 36 - 6 * ((t * 1.1 + .4) % 1), "Z", 24, "cream"); return im
    if t > cuando(20, "con el") - .1: d = lapiz(im); [d.rounded_rectangle((x, y, x + 96, y + 20), 6, outline=C["red"], width=3) for x, y in ((76 + (int(t * 6) % 2), 91), (256 - (int(t * 6) % 2), 99))]; tiza(im, 193, 124, "=", 24, "gold", True)
    im2 = reduce(retrato("empleado", 0, True, 0), 60, 70); pega(im, im2, 162, 118); texto(im, 226, 118 - 5 * ((t * 1.1) % 1), "Z", 16, "cream"); return im


son(ini(20), "tecla", 1.6); [son(cuando(20, "dos billetes") + k * .15, "papel") for k in range(2)]; son(cuando(20, "con el"), "bip")


def s_pregunta(t):
    b = cuando(21, "Era cómo") - .1; c = cuando(21, "los de verdad") - .1
    if t < b: im = celda().copy(); im = tinte(im, "ink", .3); cara(im, "reis", 44, 82, t, None, "normal", 1); dice(im, 146, 22, ["¿CÓMO FALSIFICO", "UN BILLETE?"], 14, pensar=True); cruz(im, 214, 42, 22, 7) if t > cuando(21, "falsificar") + .4 else None; return im
    im = celda().copy() if t < c else taller5(t, 3)
    if t < c: im = tinte(im, "gold", .18); cara(im, "reis", 44, 82, t, None, "pillo", 1); s = capa(80, 100); d = lapiz(s); d.ellipse((6, 2, 74, 66), fill=C["gold"]); d.polygon([(22, 58), (58, 58), (52, 74), (28, 74)], fill=C["gold"]); pega(s, notita(w=44, h=24), 17, 22); d = lapiz(s); d.rectangle((28, 74, 52, 90), fill=C["slate"]); [d.line((28, y, 52, y), fill=C["grey"]) for y in (79, 84)]; pega(im, contorno(s), 200, 20 + 3 * math.sin(t * 4)); d = lapiz(im); [d.line((240 + 46 * math.cos(q), 54 + 46 * math.sin(q), 240 + (54 + 5 * math.sin(t * 9)) * math.cos(q), 54 + (54 + 5 * math.sin(t * 9)) * math.sin(q)), fill=C["gold"], width=3) for q in (-3.0, -2.5, -.64, -.1, .5, 2.6)]; return im
    [pega(im, NOTA2(), (k * 104 + (t - b) * 90) % 520 - 104, 134) for k in range(5)]; entra(im, placa("LOS DE VERDAD", "ink", "gold", t=16), t, c + .1, 82, 50, 0, -90); return im


son(ini(21), "burbujas", .7); son(cuando(21, "falsificar") + .4, "tacha"); son(cuando(21, "Era cómo"), "foco"); son(cuando(21, "Era cómo") + .1, "brillo", 1.2); [son(cuando(21, "los de verdad") + k * .4, "prensa", .7) for k in range(3)]
P += [(14, 0, s_compra), (15, 0, s_cheque_barco), (16, 0, s_circulo), (17, 0, s_carcel), (18, 0, s_estudia), (19, 0, s_cien), (20, 0, s_mismonum), (21, 0, s_pregunta)]


# ============ 4. EL CONTRATO ============
def s_agosto(t):
    b = cuando(22, "Y escribió") - .1
    if t < b: im = tinte(celda(), "ink", .3); d = lapiz(im); k = sale(t - ini(22) - .1, .6); w = int(110 * k); d.rectangle((192 - w // 2, 20, 192 + w // 2, 176), fill=C["cream"]); [d.polygon([(192, 176), (192 + s * w // 2, 176), (192 + s * (w // 2 + 40), H), (192, H)], fill=C["gold"]) for s in (-1, 1)] if w > 6 else None; pega(im, amplia(anda("reis", t, 7), 2), 192 - 50, 40) if k > .5 else None; entra(im, placa("AGOSTO DE 1924", "ink", "gold"), t, cuando(22, "en agosto") - .1, 262, 34, 140); return im
    im = despacho_r().copy(); lampara5(im, 58, 60, t); s = maquina_escribir(2); pega(im, s, 96, 26 + (int(t * 14) % 2)); d = lapiz(im); q = t - b; sella(im, "SECRETO", t, cuando(22, "secreto") - .05, 286, 140, "red", 7, 16); return im


def lampara5(im, x, y, t):
    d = lapiz(im); d.line((x, y + 20, x, y + 96), fill=C["gold"], width=4); d.ellipse((x - 20, y + 94, x + 20, y + 104), fill=C["gold"], outline=C["ink"]); d.pieslice((x - 26, y - 8, x + 26, y + 48), 180, 360, fill=C["green"], outline=C["ink"]); d.rectangle((x - 24, y + 20, x + 24, y + 23), fill=C["cream"])


son(ini(22) + .1, "cerrojo", 1.2); son(cuando(22, "en agosto"), "pop"); [son(cuando(22, "Y escribió") + k * .11, "tecla", .9) for k in range(12)]; son(cuando(22, "secreto") - .05, "sello")


def contratazo(n, w=200, h=168):
    """El contrato: 1 préstamo, 2 billetes."""
    return hoja_letras((None, ("PRESTAN A ANGOLA:", "slate") if n else None, ("1.000.000 £", "wine") if n else None, None, ("Y A CAMBIO:", "slate") if n > 1 else None, ("HACER BILLETES", "wine") if n > 1 else None, None, None), w, h)


def s_prestamo(t):
    b, c = cuando(23, "un millón") - .1, cuando(23, "que estaba") - .1; im = escritorio().copy(); llama(im, 28, 14, t); pega(im, contratazo(1 if t > b else 0), 60, 8 + 180 * (1 - sale(t - ini(23), .35)))
    if t > b: d = lapiz(im); d.rounded_rectangle((66, 69, 160, 84), 5, outline=C["red"], width=2); [pega(im, moneda(8, math.cos(t * 5 + k)), 190 + (k * 29) % 60, 60 + (k * 17) % 40) for k in range(0)]
    if t > c: im = tinte(im, "ink", .35); s = caja_fuerte(1); pega(im, s, 210, 40 + 170 * (1 - sale(t - c, .35))); telaranas(im, 228, 60, 34, 1, 1) if t > c + .3 else None; entra(im, placa("CAJA DE ANGOLA: 0", "white", "red"), t, c + .3, 208, 168, 0, 50)
    return im


son(ini(23), "papel"); son(cuando(23, "un millón"), "moneda"); son(cuando(23, "que estaba"), "golpe", .9); son(cuando(23, "que estaba") + .3, "pop", .8)


def s_cambio(t):
    b = cuando(24, "Lo de") - .1; im = escritorio().copy(); llama(im, 28, 14, t); pega(im, contratazo(2 if t > cuando(24, "les dejaba") - .1 else 1), 60, 8)
    if t > cuando(24, "les dejaba") - .1: d = lapiz(im); d.rounded_rectangle((66, 105, 192, 120), 5, outline=C["red"], width=2)
    if t < b: presentador(im, 262, 82, t, 24, "pillo", -1)
    else:
        q = t - b; d = lapiz(im); c = capa(130, 78); dc = lapiz(c); dc.rectangle((1, 1, 128, 76), fill=C["cream"], outline=C["ink"], width=2); texto(c, 65, 9, "¿VERDAD?", 8, "wine", None, True); [texto(c, 10, 26 + k * 16, s, 8, "ink", None) for k, s in enumerate(("PRÉSTAMO", "PERMISO", "RUINA"))]; cruz(c, 112, 30, 5, 3); cruz(c, 112, 46, 5, 3); visto(c, 112, 62, 6, 3) if t > cuando(24, "era verdad") - .1 else None; pega(im, c, 244, 30 - 130 * (1 - rebote(q, .4))); pega(im, reduce(busto("anfitrion", 0, parpadeo(t), 0, "pillo"), 60, 70), 280, 114)
    return im


son(cuando(24, "les dejaba"), "sello", .8); son(cuando(24, "Lo de"), "zas", .7); son(cuando(24, "era verdad") - .1, "brillo")
SELLAN = (("notario", "NOTARIO"), ("consula", "CÓNSUL"), ("consulb", "CÓNSUL"), ("consulc", "CÓNSUL"))


def s_sellan(t):
    b, c, e = cuando(25, "Llevó") - .1, cuando(25, "y a tres") - .1, cuando(25, "Todos") - .1; im = pared("dusk", "ink").copy()
    if t < b: s = hoja_letras((None,) * 4, 150, 150, "PAPEL"); im = giro(t, "navy", "dusk", 4); pega(im, s, 117, 14); [pega(im, amplia(sellito(k), 1), 150 + (k % 2) * 60, 90 + (k // 2) * 36) for k in range(4)] if t > ini(25) + .25 else None; return im
    T = [b + .4, c + .2, c + .5, c + .8]
    for k, (q, s) in enumerate(SELLAN):
        x = 4 + k * 95; pega(im, marco(retrato(q, 0, parpadeo(t, k), 0, "normal").crop((14, 0, 106, 108)), 80, 96, ("wine", "navy", "pine", "slate")[k]), x, 8 - 130 * (1 - rebote(t - T[k] + .3, .4))) if t > T[k] - .3 else None
        if t > T[k] - .3: r = ((t - e) % .5) / .5 if t > e else (t - T[k]) / .4; h = 26 * abs(math.cos(cl(r) * math.pi)) if t > e or 0 < r < 1 else 26; d = lapiz(im); d.rectangle((x + 14, 148, x + 80, 184), fill=C["cream"], outline=C["ink"]); pega(im, sellito(k), x + 30, 148) if t > T[k] + .2 else None; pega(im, reduce(sellador(), 36, 48), x + 30, 108 - h * .3)
    if t > e: entra(im, placa("TODOS SELLARON", "ink", "gold", t=16), t, e + .2, 74, 116, 0, 90)
    return im


son(ini(25) + .2, "sello", .8); [son(a, "sello") for a in (cuando(25, "Llevó") + .5, cuando(25, "y a tres") + .3, cuando(25, "y a tres") + .6, cuando(25, "y a tres") + .9)]; [son(cuando(25, "Todos") + k * .25, "sello", .8) for k in range(5)]


def s_separa(t):
    a, b, c, e = cuando(26, "separó") - .1, cuando(26, "y la unió") - .1, cuando(26, "Con cinta") - .1, cuando(26, "y con lacre") - .1; im = escritorio().copy(); llama(im, 28, 14, t); viejo = hoja_letras((None,) * 3, 112, 88, "PAPEL", "slate"); s = capa(114, 80); d = lapiz(s); d.rectangle((1, 1, 112, 78), fill=C["cream"]); d.line((1, 2, 112, 2), fill=C["tan"]); [pega(s, sellito(k), 2 + k * 24, 8 + (k % 2) * 30) for k in range(4)]; s = contorno(s); nuevo = hoja_letras((("BILLETES", "wine"), None, None), 112, 88, "CONTRATO", "wine", 8)
    k = sale(t - a, .5) if t > a else 0; u = sale(t - b, .5) if t > b else 0; pega(im, gira(viejo, 0), 50 - 160 * u, 6 + 60 * u); pega(im, nuevo, 236 + 160 * (1 - u) if t > b else 400, 6); pega(im, gira(s, 9 * math.sin(k * math.pi) * (1 - u)), 50 + 186 * u, 94 + 8 * k * (1 - u) - 50 * math.sin(u * math.pi))
    if t > c: d = lapiz(im); q = sale(t - c, .4); d.rectangle((228, 88, 228 + 128 * q, 100), fill=C["red"], outline=C["ink"]); d.line((230, 91, 226 + 126 * q, 91), fill=C["blush"])
    if t > e: pega(im, lacre(18), 272, 74 - 60 * (1 - rebote(t - e, .35))); humo(im, 292, 96, t - e - .2)
    return im


son(cuando(26, "separó"), "tacha", 1.0); son(cuando(26, "y la unió"), "zas"); son(cuando(26, "Con cinta"), "cuerda"); son(cuando(26, "y con lacre") + .1, "sello", 1.2)


def s_lacre(t): im = giro(t, "red", "wine", 4); z = 1 + .06 * math.sin(t * 5); s = amplia(lacre(18), 3); pega(im, gira(s, 0, z), 70 - s.width * (z - 1) / 2, 30 - s.height * (z - 1) / 2); [destello(im, x, y, t + x) for x, y in ((78, 44), (188, 60), (110, 142))]; presentador(im, 238, 82, t, 27, "pillo", -1, guino=t > fin(27) - .5); return im


son(ini(27), "brillo")


def s_calca(t):
    b, c = cuando(28, "Las calcó") - .1, cuando(28, "No tuvo") - .1; e = cuando(28, "Venían") - .1
    if t < b: im = giro(t, "slate", "coal", 4); s = hoja_letras((("BILLETES", "wine"), None, None), 180, 150); pega(im, s, 102, 12); d = lapiz(im); [(d.line((118 + k * 84, 148, 182 + k * 84, 148), fill=C["ink"]), texto(im, 150 + k * 84, 128 - 3 * abs(math.sin(t * 5 + k)), "?", 16, "red", None, True)) for k in range(2)]; return im
    if t < e:
        im = despacho_r(False).copy(); d = lapiz(im); d.rectangle((60, 10, 324, 176), fill=C["choco"], outline=C["ink"], width=2); d.rectangle((70, 20, 314, 166), fill=C["white"]); im = luz(im, 192, 92, 200, "gold", 60); d = lapiz(im); s = nota(k=1); pega(im, amplia(s, 1).resize((210, 112), Image.NEAREST), 87, 38); a = np.array(im); im = tinte(im, "cream", .25); k = cl((t - b - .1) / max(.5, e - b - .3)); Q = [(232, 134), (240, 121), (245, 137), (253, 124), (260, 135), (270, 121), (275, 133), (285, 128)]; d = lapiz(im); n = k * 7; m = int(n); W2 = Q[:m + 1]; W2 = W2 + ([(Q[m][0] + (Q[m + 1][0] - Q[m][0]) * (n - m), Q[m][1] + (Q[m + 1][1] - Q[m][1]) * (n - m))] if m < 7 else []); d.line(W2, fill=C["red"], width=3) if len(W2) > 1 else None; x, y = W2[-1]; d.line((x, y, x + 34, y - 44), fill=C["ink"], width=7); d.line((x + 2, y - 2, x + 34, y - 44), fill=C["gold"], width=4); d.polygon([(x, y), (x + 6, y - 5), (x + 2, y - 8)], fill=C["cream"]); return im
    im = giro(t, "navy", "dusk", 4); pega(im, nota(k=2), 40, 8); q = sale(t - e, .3); d = lapiz(im); s = capa(150, 46); ds = lapiz(s); ds.rectangle((1, 1, 148, 44), fill=C["cream"], outline=C["red"], width=3); ds.line([(16 + k * 13, 32 - (k * 11 % 21)) for k in range(10)], fill=C["navy"], width=3, joint="curve"); pega(im, s, 150, 108 + 70 * (1 - q)); entra(im, placa("LA FIRMA", "ink", "gold"), t, e + .2, 74, 128, -120); return im


son(ini(28), "pop", .8); [son(cuando(28, "Las calcó") + k * .17, "pluma", .9) for k in range(13)]; son(cuando(28, "Venían"), "zas"); son(cuando(28, "Venían") + .25, "brillo")
P += [(22, 0, s_agosto), (23, 0, s_prestamo), (24, 0, s_cambio), (25, 0, s_sellan), (26, 0, s_separa), (27, 0, s_lacre), (28, 0, s_calca)]


# ============ 5. ESE TAMBIÉN ME VALE ============
def fondo_ficha(t): im = estantes().crop((60, 0, 60 + W, H)).copy(); return tinte(im, "ink", .4)


@lru_cache(None)
def fondo_ficha_(): return tinte(estantes().crop((60, 0, 60 + W, H)), "ink", .4)


def socio(t, t0, quien, cab, lineas, titulo, gesto="normal", mira=0):
    """Ficha grande de un socio, con el retrato vivo dentro."""
    im = fondo_ficha_().copy(); y = 12 + 190 * (1 - sale(t - t0, .35)); s = ficha((), 344, 156, None, cab, titulo).copy(); d = lapiz(s); d.rectangle((1, 14, 344, 154), fill=C["cream"]); d.rectangle((10, 24, 130, 146), fill=C[cab], outline=C["ink"]); v = Image.new("RGBA", (119, 121), C[cab]); pega(v, retrato(quien, 0, parpadeo(t), mira, gesto), 0, -2 + (1 if int(t * 2) % 2 else 0)); s.paste(v, (11, 25)); s = contorno(s)
    for k, (l, col, tam, t1) in enumerate(lineas):
        if t > t1: texto(s, 142, 30 + k * 24, l, tam, col, None)
    pega(im, s, 19, y); return im


def s_bandeira(t):
    b = cuando(29, "José") - .1
    if t < b: im = giro(t, "green", "pine", 5); [pega(im, silueta(retrato(q, 0, False, 0), "ink"), 6 + k * 126, 82 - 5 * abs(math.sin(t * 4 + k))) for k, q in enumerate(("bandeira", "hennies", "marang"))]; [texto(im, 66 + k * 126, 118, "?", 24, "gold", centro=True) for k in range(3)]; entra(im, placa("SE BUSCAN 3 SOCIOS", "ink", "gold", t=16), t, ini(29) + .1, 42, 30, 0, -60); return im
    return socio(t, b, "bandeira", "pine", (("JOSÉ", "ink", 16, b), ("BANDEIRA", "ink", 16, b), ("HERMANO DEL", "slate", 8, cuando(29, "hermano") - .1), ("EMBAJADOR", "wine", 16, cuando(29, "embajador") - .1), ("EN HOLANDA", "slate", 8, cuando(29, "en Holanda") - .1)), "SOCIO 1", "pillo", 1)


def s_hennies(t):
    b = cuando(30, "que no") - .1; im = socio(t, ini(30) - .05, "hennies", "slate", (("ADOLPH", "ink", 16, 0), ("HENNIES", "ink", 16, 0), ("ALEMÁN", "slate", 8, cuando(30, "un alemán") - .1)), "SOCIO 2", "firme" if t < b else "susto", 0)
    if t > b + .1: d = lapiz(im); d.line((158, 74, 158 + 118 * sale(t - b - .1, .3), 74), fill=C["red"], width=4); sella(im, "NO SE LLAMA ASÍ", t, b + .5, 256, 116, "red", 6, 8); d = lapiz(im)
    return im


def s_marang(t):
    b = cuando(31, "con una tarjeta") - .1; im = socio(t, ini(31) - .05, "marang", "wine", (("KAREL MARANG", "ink", 16, 0), ("HOLANDÉS", "slate", 8, cuando(31, "un holandés") - .1)), "SOCIO 3", "pillo", 0)
    if t > b: s = capa(200, 84); d = lapiz(s); d.rectangle((1, 1, 198, 82), fill=C["white"], outline=C["ink"]); d.rectangle((5, 5, 194, 78), outline=C["gold"]); texto(s, 100, 18, "KAREL MARANG", 8, "ink", None, True); d.line((40, 32, 160, 32), fill=C["tan"]); texto(s, 100, 42, "CÓNSUL GENERAL", 8, "wine", None, True) if t > cuando(31, "«cónsul") - .1 else None; texto(s, 100, 58, "DE PERSIA", 8, "wine", None, True) if t > cuando(31, "de Persia") - .1 else None; pega(im, gira(s, -4), 152, 74 + 120 * (1 - sale(t - b, .3)))
    return im


son(ini(29) + .1, "pop"); son(cuando(29, "José"), "papel", 1.2); son(cuando(29, "embajador"), "pop"); son(ini(30), "papel", 1.2); son(cuando(30, "que no") + .1, "tacha"); son(cuando(30, "que no") + .55, "sello"); son(ini(31), "papel", 1.2); son(cuando(31, "con una tarjeta"), "papel"); son(cuando(31, "de Persia"), "brillo")


def s_senor(t): im = calle_w(t); x = 60 + 60 * (t - ini(32)); im = tinte(im, "ink", .2); pega(im, amplia(anda("marang", t, 7), 2), x, 36); im = luz(im, x + 56, 110, 96, "ink", 30); destello(im, x + 84, 60, t); return im


son(ini(32), "foco"); [son(ini(32) + .2 + k * .28, "paso", 1.1) for k in range(6)]


def s_william(t):
    b = cuando(33, "y lo recibió") - .1
    if t < b: im = taller5(t); entra(im, placa("WATERLOW E HIJOS", "ink", "gold", t=16), t, ini(33) + .4, 60, 46, 0, -80); return im
    im = despacho_w().copy(); cara(im, "marang", -14 - 60 * (1 - sale(t - b, .5)), 54, t, None, "pillo", 1); cara(im, "waterlow", 200, 54 - 2 * abs(math.sin(t * 5)), t, None, "pillo", -1); mesa_w(im); d = lapiz(im); k = 3 * math.sin(t * 12); d.line((92, 168, 146, 150 + k), fill=C["coal"], width=12); d.line((214, 168, 160, 150 + k), fill=C["brown"], width=12); d.rounded_rectangle((140, 142 + k, 166, 158 + k), 5, fill=C["skin"], outline=C["ink"]); entra(im, placa("SIR WILLIAM WATERLOW", "ink", "gold"), t, cuando(33, "sir William") - .1, 176, 34, 210); return im


son(ini(33), "prensa", .7); son(ini(33) + .4, "pop"); son(ini(33) + .9, "prensa", .7); son(cuando(33, "y lo recibió"), "zas", .7); son(cuando(33, "sir William"), "pop")


@lru_cache(None)
def otra_nota(k=1):
    """La muestra: un billete de otra imprenta."""
    c = capa(152, 80); d = lapiz(c); d.rectangle((1, 1, 150, 78), fill=C["mint"]); d.rectangle((4, 4, 147, 75), outline=C["pine"], width=2); [d.arc((x, 22, x + 30, 58), 0, 360, fill=C["green"]) for x in range(10, 112, 10)]; d.rectangle((94, 12, 138, 66), fill=C["cream"], outline=C["pine"], width=2); d.ellipse((104, 20, 128, 46), fill=C["green"]); d.rectangle((98, 46, 134, 64), fill=C["green"]); texto(c, 48, 14, "1000", 16, "pine", "cream", True); texto(c, 48, 60, "ESCUDOS", 8, "pine", "cream", True); return amplia(contorno(c), k) if k > 1 else contorno(c)


def s_fallo1(t):
    b, c = cuando(34, "Los billetes") - .1, cuando(34, "no eran") - .1; im = despacho_w().copy(); mw = (-1, 0, 1, 0)[int(t * 7) % 4] if t > c else -1; cara(im, "marang", 10, 54, t, None, "pillo" if t < c else "susto", 1); cara(im, "waterlow", 240 + (2 * math.sin(t * 14) if t > c else 0), 54, t, None, "normal" if t < c else "pena", mw); mesa_w(im); en_mesa(im, otra_nota(), t, b, 114, 98, -120, 0, 4); fallos(im, t, 1, cuando(34, "primer") - .05, 134, 8)
    if t > c: dice(im, 176, 62, ["NO ES NUESTRO"], 90)
    return im


son(cuando(34, "primer"), "tacha", 1.3); son(cuando(34, "Los billetes"), "papel"); son(cuando(34, "no eran"), "caida", .8)


def s_competencia(t): im = giro(t, "green", "pine", 4); pega(im, otra_nota(2), 40, 4); d = lapiz(im); s = amplia(lupa(30), 2); x = 96 + 14 * math.sin(t * 2); d.ellipse((x + 4, 64, x + 120, 182), fill=C["cream"]); texto(im, x + 62, 104, "HECHO POR", 8, "ink", None, True); texto(im, x + 62, 120, "LA COMPE-", 8, "wine", None, True); texto(im, x + 62, 132, "TENCIA", 8, "wine", None, True); pega(im, s, x, 60); return im


son(ini(35), "pop"); son(ini(35) + .6, "brillo", .6)


@lru_cache(None)
def catalogo():
    c = capa(300, 164); d = lapiz(c); d.rectangle((1, 1, 298, 162), fill=C["navy"], outline=C["ink"]); d.rectangle((7, 4, 148, 156), fill=C["cream"]); d.rectangle((152, 4, 292, 156), fill=C["cream"]); d.rectangle((147, 4, 153, 156), fill=C["sand"]); texto(c, 78, 12, "NUESTROS", 8, "ink", None, True); texto(c, 78, 24, "BILLETES", 8, "ink", None, True); [pega(c, amplia(notita(k, 28, 17), 2), 14 + (j % 2) * 66, 42 + (j // 2) * 40) for j, k in enumerate(("sky", "mint", "blush", "gold"))]; [lapiz(c).line((160, y, 280, y), fill=C["grey"]) for y in (18, 24, 130, 136, 142)]; return c


def s_vasco(t):
    a, b, c = ini(36), cuando(36, "El de") - .1, cuando(36, "con la cara") - .1; im = despacho_w().copy(); mesa_w(im) if t < b else None
    if t < b: cara(im, "marang", -18, 54, t, None, "normal", 1); cara(im, "waterlow", 282, 54, t, None, "pillo", -1); mesa_w(im); pega(im, catalogo(), 42, 12 + 190 * (1 - sale(t - a - .1, .35))); d = lapiz(im); d.rectangle((202, 46, 330, 116), outline=C["gold" if int(t * 5) % 2 else "tan"], width=2); pega(im, reduce(nota(), 120, 62), 206, 50) if t > a + .5 else None; return im
    im = giro(t, "gold", "orange", 5); pega(im, gira(nota(k=2), 2 * math.sin(t * 2)), 36, 8 + 170 * (1 - sale(t - b, .35))); [destello(im, x, y, t + x) for x, y in ((50, 24), (332, 40), (180, 150), (320, 140))]
    if t > c: d = lapiz(im); d.ellipse((50, 22, 156, 160), outline=C["red"], width=4) if 0 else None; entra(im, placa("VASCO DE GAMA", "white", "wine", t=16), t, c + .1, 22, 152, 0, 60)
    return im


son(ini(36) + .1, "papel", 1.2); son(cuando(36, "El de"), "zas"); son(cuando(36, "El de") + .2, "brillo", 1.2); son(cuando(36, "con la cara"), "pop")


def s_vale(t): im = despacho_w().copy(); q = t - ini(37); y = 54 - 6 * abs(math.sin(cl((q - .9) / .5) * math.pi)); cara(im, "marang", 40, y, t, None, "pillo", 1, guino=t > fin(37) - .4); cara(im, "waterlow", 246, 54, t, None, "pillo", -1); mesa_w(im); pega(im, gira(nota(), 2), 132, 104); dice(im, 134, 26, ["ESE TAMBIÉN", "ME VALE."], 14) if t > cuando(37, "ese") - .1 else None; return im


son(cuando(37, "ese") - .05, "pop", 1.2); son(fin(37) - .4, "brillo", .7)


def s_coche(t):
    b, c = cuando(38, "y se lleva") - .1, cuando(38, "porque") - .1; im = canal_calle(t); q = t - ini(38); x2 = 214 + (190 * cl((t - c) / 1.4) ** 2 * 1.4 if t > c else 0); pega(im, auto("slate", "grey"), 60, 126); d = lapiz(im); [d.line(p, fill=C["ink"]) for p in ([(72, 160), (66, 152), (70, 144)],)]; pega(im, auto("red", "blush"), x2, 126 - (int(t * 16) % 2) * (t > c)); [destello(im, x2 + x, y, t + x) for x, y in ((20, 134), (96, 148))]
    if t < c + .1: x = 6 + 66 * cl(q / 1.2) + (116 * cl((t - b + .4) / 1.1) if t > b - .4 else 0); s = anda("marang", t, 8) if (q < 1.2 or b - .4 < t < b + .7) else figura("marang", "pie", 0); pega(im, s, x, 106)
    else: humo(im, x2 - 6, 172, (t * 1.5) % .6)
    pega(im, placa("EL SUYO", "ink", "cream"), 86, 84); pega(im, placa("EL DE AL LADO", "ink", "gold"), x2 + 2, 84) if t < c + .3 else None; return im


@lru_cache(None)
def _calle38(): im = cielo_dia().copy(); pega(im, casas_canal(8, W, 150), 0, 26); d = lapiz(im); d.rectangle((0, 174, W, H), fill=C["slate"]); d.rectangle((0, 170, W, 175), fill=C["grey"], outline=C["ink"]); return tinte(im, "navy", .12)


def canal_calle(t): return _calle38().copy()


[son(ini(38) + k * .25, "paso") for k in range(5)]; [son(cuando(38, "y se lleva") - .4 + k * .25, "paso") for k in range(4)]; son(cuando(38, "porque"), "engranaje"); son(cuando(38, "porque") + .3, "zas"); son(cuando(38, "porque") + .9, "pito", .6)
P += [(29, 0, s_bandeira), (30, 0, s_hennies), (31, 0, s_marang), (32, 0, s_senor), (33, 0, s_william), (34, 0, s_fallo1), (35, 0, s_competencia), (36, 0, s_vasco), (37, 0, s_vale), (38, 0, s_coche)]


# ============ 6. LA CARTA ============
def s_olio(t):
    a, b, c = cuando(39, "se olió") - .1, cuando(39, "y mandó") - .1, cuando(39, "«El Banco") - .1
    if t < b: im = lisboa(t, "dia", 160, False); cara(im, "romer", 40, 82, t, None, "normal" if t < a else "firme", 1 if t > a else 0); entra(im, placa("EL HOMBRE DE WATERLOW", "ink", "gold"), t, ini(39) + .2, 176, 60, 210); entra(im, placa("EN LISBOA", "ink", "gold"), t, ini(39) + .4, 176, 78, 210); dice(im, 146, 100, ["ESTO HUELE RARO"], 14) if t > a else None; [lapiz(im).line([(110 + 9 * j, 150 - 3 * math.sin(t * 6 + j + q)) for j in range(0)], fill=C["mint"]) for q in range(0)]; return im
    if t < c: im = mapa_europa(("londres", "lisboa")).copy(); k = cl((t - b) / max(.4, c - b - .1)); x, y = ruta(im, [EUROPA["lisboa"], (60, 130), (100, 84), EUROPA["londres"]], k); texto(im, 80, 168, "LISBOA", 8, "wine", "cream"); texto(im, 158, 56, "LONDRES", 8, "wine", "cream"); pega(im, sobre(None, 26), x - 14, y - 20); return im
    im = tinte(taller5(t, 3), "ink", .4); L = ("EL BANCO DE PORTUGAL", "NO TIENE NADA QUE VER", "CON ESTE ASUNTO"); T = (c, cuando(39, "no tiene") - .08, cuando(39, "con este") - .08); pega(im, gira(telegrama5(tuple(l if t > q else " " for l, q in zip(L, T)), "LISBOA"), 2), 74, 26 + 150 * (1 - sale(t - c, .3))); return im


son(cuando(39, "se olió"), "pop"); son(cuando(39, "y mandó"), "zas", .7); [son(cuando(39, "y mandó") + k * .12, "bip", .5) for k in range(10)]; son(cuando(39, "«El Banco"), "papel", 1.2); [son(cuando(39, "«El Banco") + .2 + k * .16, "tecla", .7) for k in range(18)]


def s_nohaga(t):
    b = cuando(40, "«No haga") - .1; im = tinte(lisboa(t, "ocaso", 160, False), "ink", .15); cara(im, "romer", 252, 82, t, None, "susto" if t > cuando(40, "no diga") - .1 else "normal", -1)
    L = ("NO HAGA NADA", "NO DIGA NADA", "ESPERE LA VISITA", "DEL CABALLERO"); T = (b, cuando(40, "no diga") - .08, cuando(40, "espere") - .08, cuando(40, "del caballero") - .08); pega(im, telegrama5(tuple(l if t > q else " " for l, q in zip(L, T)), "LONDRES", 200, 114), 26, 20 - 140 * (1 - rebote(t - ini(40) - .1, .45)))
    if t > T[1]: d = lapiz(im); d.rounded_rectangle((292, 158, 332, 172), 4, fill=C["white"], outline=C["ink"]); [d.line((x, 158, x + 5, 172), fill=C["ice"]) for x in range(296, 330, 9)]
    return im


son(ini(40) + .1, "papel", 1.1); [son(cuando(40, w) - .05, "tecla", 1.8) for w in ("«No haga", "no diga", "espere", "del caballero")]; son(cuando(40, "no diga") + .05, "tacha", .6)


def s_asegura(t):
    b, c = cuando(41, "Escribió") - .1, cuando(41, "para pedirle") - .1
    if t < b: im = despacho_w().copy(); cara(im, "waterlow", 132, 54, t, None, "firme", (-1, 0, 1, 0)[int(t * 1.6) % 4]); mesa_w(im); texto(im, 268, 60 - 4 * abs(math.sin(t * 4)), "¿?", 24, "gold", sombra="wine"); return im
    im = escritorio(False).copy(); L = ["AL GOBERNADOR DEL", "BANCO DE PORTUGAL:", "", "¿NOS DAN", "PERMISO?"]; n = int((t - b) * 17); O = []
    for l in L: O.append((l[:max(0, n)] or " ", "navy" if len(O) < 3 else "wine")); n -= len(l)
    pega(im, gira(hoja_letras(tuple(O), 190, 150, "WATERLOW E HIJOS", "ink", 8), 2), 78, 10); q = (t * 3) % 1; pega(im, pluma_(), 150 + 60 * ((t - b) * .7 % 1), 60 + 14 * int((t - b) * 1.2) + 3 * math.sin(t * 20)); return im


son(ini(41), "pop", .7); [son(cuando(41, "Escribió") + k * .16, "pluma", .8) for k in range(int((fin(41) - cuando(41, "Escribió")) / .16))]


def s_bienhecho(t): im = giro(t, "green", "pine", 5); presentador(im, 200, 82, t, 42, "pillo", -1); pega(im, medalla(2), 98, 26 - 130 * (1 - rebote(t - ini(42), .4))); dice(im, 60, 142, ["10"], 60, False, t=16) if 0 else None; [destello(im, x, y, t + x) for x, y in ((90, 60), (170, 40), (150, 130))]; return im


son(ini(42) + .1, "brillo")


def s_dacarta(t):
    a, b = cuando(43, "a Marang") - .1, cuando(43, "Para que") - .1
    if t < b: im = despacho_w().copy(); cara(im, "waterlow", 246, 54, t, None, "normal", -1); cara(im, "marang", 16, 54, t, None, "normal" if t < a + .3 else "pillo", 1); mesa_w(im); k = sale(t - a, .6) if t > a else 0; pega(im, gira(carta5(), -6 + 10 * k), 206 - 130 * k, 96 - 14 * math.sin(k * math.pi)); return im
    q = t - b; im = tinte(despacho_w(), "ink", .5); z = 2; s = retrato("marang", 0, parpadeo(t), 0, "pillo"); pega(im, amplia(s, 2), 72, 4 + 60 * (1 - sale(q, .3)) - 2); pega(im, gira(carta5(), 5 + 2 * math.sin(t * 3)), 214, 122); im = luz(im, 200, 100, 210 - 80 * sale(q - .6, 1.4) if q > .6 else 210, "ink", 50); return im


son(cuando(43, "a Marang"), "papel", 1.2); son(cuando(43, "Para que") - .05, "golpe", 1.4); son(fin(43) + .3, "brillo", .7)


def s_respuesta(t):
    b = cuando(44, "El gobernador") - .1; c = cuando(44, "con mucho") - .1; im = giro(t, "gold", "orange", 5)
    if t < b: k = sale(t - ini(44) - .3, .5); pega(im, hoja_letras((None, None, None), 120, 100, "BANCO", "wine"), 132, 70 - 56 * k); pega(im, amplia(carta5("PARA SIR WILLIAM", 142, 74, True), 1), 121, 90); [destello(im, x, y, t + x) for x, y in ((110, 40), (276, 60), (196, 24))]; return im
    pega(im, hoja_letras((None, ("AUTORIZO EL PEDIDO", "ink"), ("CON MUCHO GUSTO.", "wine") if t > c else None, None, ("EL GOBERNADOR", "ink")), 176, 140, "SÍ", "green", 24), 18, 14); cara(im, "waterlow", 238, 82 - 5 * abs(math.sin(t * 6)), t, None, "pillo", -1); return im


son(ini(44) + .3, "papel", 1.1); son(ini(44) + .6, "brillo"); son(cuando(44, "El gobernador"), "pop"); son(cuando(44, "con mucho"), "sello", .8)


def s_escrita(t): im = despacho_r().copy(); q = t - ini(45); pega(im, hoja_letras((None, ("CON MUCHO GUSTO", "wine"), None), 150, 84, "SÍ", "green", 16), 20 - 200 * 0, 10); cara(im, "reis", 200, 50, t, None, "pillo", -1 if q < 1.2 else 0, guino=fin(45) - .5 < t < fin(45) + .3); d = lapiz(im); s = maquina_escribir(1); pega(im, s, 210, 110 + (int(t * 14) % 2)); return im


son(ini(45), "golpe", 1.2); [son(ini(45) + .15 + k * .12, "tecla", .9) for k in range(16)]


@lru_cache(None)
def calle_buzon(): im = degradado([(0, "slate"), (60, "grey"), (130, "ice"), (185, "cream")]).copy(); pega(im, sanpablo("grey", "ice", 130), 220, 46); pega(im, tejados(31, 460, 100, 0, "slate", "coal", "gold", alt=(24, 60)), -30, 88); suelo(im, 176, "coal", "ink"); return im


def libreta(ls, w=230, h=120, titulo="LIBRO DE SALIDAS"):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["wine"], outline=C["ink"]); d.rectangle((6, 4, w - 5, h - 5), fill=C["cream"]); texto(c, w // 2 + 1, 12, titulo, 8, "wine", None, True); d.line((12, 24, w - 12, 24), fill=C["wine"])
    for k in range(5): d.line((12, 44 + k * 16, w - 12, 44 + k * 16), fill=C["ice"])
    for k, (l, q) in enumerate(ls): texto(c, 14, 34 + k * 16, l, 8, q, None)
    return c


def s_buzon(t):
    b, c = cuando(46, "Esa, por") - .1, cuando(46, "Consta") - .1
    if t < c:
        im = calle_buzon().copy(); pega(im, buzon(), 214, 60); x = 60 + 92 * cl((t - ini(46)) / 1.6); s = anda("waterviaje", t, 8) if x < 151 else figura("waterviaje", "senala", 0, False, 6); pega(im, s, x, 108); u = cl((t - b) / .7) if t > b else 0; pega(im, sobre(None, 26), x + 40 + 34 * u, 126 - 34 * u) if u < 1 else None; humo(im, 246, 96, t - b - .75); entra(im, placa("ENERO DE 1925", "ink", "gold"), t, ini(46) + .1, 14, 22, -150); entra(im, placa("POR CORREO", "white", "red", t=16), t, b, 26, 44, -200); im = niebla(im, t, "ice", .3, 120); return im
    im = escritorio(False).copy(); pega(im, gira(libreta((("5 ENE  SOBRES", "slate"), ("6 ENE  FACTURA", "slate"), ("7 ENE  CARTA AL BANCO", "ink")), 230, 120), -2), 72, 18); d = lapiz(im); [visto(im, 326, 62 + 16 * 2, 10, 4)] if t > c + .5 else None; return im


son(ini(46), "zas", .6); [son(ini(46) + k * .25, "paso") for k in range(6)]; son(cuando(46, "Esa, por") + .7, "cajon", .8); son(cuando(46, "Consta"), "papel"); son(cuando(46, "Consta") + .55, "pluma", 1.3)


@lru_cache(None)
def casillero():
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); r = random.Random(4)
    for j in range(3):
        for k in range(4):
            x, y = 12 + k * 92, 8 + j * 58; d.rectangle((x, y, x + 84, y + 50), fill=C["brown"], outline=C["ink"]); d.rectangle((x + 4, y + 4, x + 80, y + 38), fill=C["ink"]); foco = (j, k) == (1, 2); d.rectangle((x + 10, y + 39, x + 74, y + 49), fill=C["gold" if foco else "cream"], outline=C["ink"])
            if foco: texto(im, x + 43, y + 41, "GOBERN.", 8, "ink", None, True)
            else: [pega(im, gira(sobre(None, 30), r.randint(-14, 14)), x + 8 + q * 14, y + 14 - q % 2 * 4) for q in range(r.randint(2, 4))]
    return im


def s_noaparecio(t):
    b = cuando(47, "Si alguien") - .1; c = cuando(47, "este vídeo") - .1
    if t < b: q = t - ini(47); im = luz(casillero(), 238, 90, 260 - 190 * sale(q - .2, 1.2) if q > .2 else 260, "ink", 50); telaranas(im, 200, 70, 26 * cl(q / 1.2), 1, 1); d = lapiz(im); y = 78 + 8 * math.sin(t * 2); d.line((262, 70, 262, y), fill=C["ice"]); d.ellipse((259, y, 265, y + 6), fill=C["slate"], outline=C["ink"]); return im
    im = giro(t, "navy", "dusk", 5); d = lapiz(im); d.rectangle((14, 14, 238, 148), fill=C["ink"], outline=C["gold"], width=2); v = nota(); pega(im, gira(carta5("¿PERMISO?", 132, 74, True), 3 * math.sin(t * 2)), 60, 30); d = lapiz(im); k = 1 if t > c + .5 else cl((t - b) / 2) * .3; d.rectangle((24, 124, 228, 128), fill=C["slate"]); d.rectangle((24, 124, 24 + 204 * k, 128), fill=C["red"]); d.ellipse((20 + 204 * k, 120, 30 + 204 * k, 132), fill=C["red"]); texto(im, 26, 134, "3:00 / 3:00" if t > c + .5 else "0:12 / 3:00", 8, "white")
    if t > c + .5: texto(im, 126, 60, "FIN", 32, "white", centro=True, sombra="wine")
    presentador(im, 256, 82, t, 47, "pillo" if t < c + .5 else "susto", -1); return im


son(ini(47), "apaga", .8); son(ini(47) + 1.2, "tic", 1.2); son(cuando(47, "Si alguien"), "papel"); son(cuando(47, "este vídeo") + .5, "campana", .6)
P += [(39, 0, s_olio), (40, 0, s_nohaga), (41, 0, s_asegura), (42, 0, s_bienhecho), (43, 0, s_dacarta), (44, 0, s_respuesta), (45, 0, s_escrita), (46, 0, s_buzon), (47, 0, s_noaparecio)]


# ============ 7. ¿QUIÉN FIRMA LOS BILLETES? ============
def s_precio(t):
    b, c = cuando(48, "A cambio") - .1, cuando(48, "que valían") - .1; im = giro(t, "dusk", "navy", 3); k = cl((t - b) / 2.2) if t > b else 0; bal = -.8 + 1.6 * k if t > cuando(48, "mil quinientas") - .1 else 0; d = lapiz(im); iz = (saca("£", k=1),) if t > cuando(48, "mil quinientas") - .1 else (); n = int(1 + 5 * k) if k > 0 else 0; balanza(im, 192, 44, bal, iz, tuple(fajoe(2) for _ in range(n)))
    if iz: rotulin(im, 66, 8, 116, "COSTE", "1.500 £", "mint")
    if k > 0: rotulin(im, 310, 8, 132, "BILLETES", miles(200000 * k), "gold")
    if t > c: entra(im, placa("UN MILLÓN DE LIBRAS", "ink", "gold"), t, c + .1, 116, 168, 0, 50)
    return im


son(ini(48), "papel"); son(cuando(48, "mil quinientas"), "moneda"); [son(cuando(48, "A cambio") + k * .28, "papel", .8) for k in range(8)]; son(cuando(48, "que valían"), "brillo")


def s_fallo2(t):
    a, b = cuando(49, "Cada") - .1, cuando(49, "Y no sabían") - .1; im = giro(t, "slate", "coal", 4)
    if t < b:
        s = nota("", firma=" ", k=2); pega(im, s, 40, 30 + 170 * (1 - sale(t - ini(49), .3))); d = lapiz(im)
        if t > cuando(49, "la firma") - .1: d.rounded_rectangle((152, 142, 332, 178), 6, outline=C["red"], width=4); texto(im, 242, 152, "¿¿¿???", 16, "red" if int(t * 5) % 2 else "wine", None, True)
    else: cara(im, "reis", 28, 82, t, None, "susto", 1); cara(im, "marang", 236, 82, t, None, "susto", -1); dice(im, 118, 40, ["¿CÓMO SE", "LLAMAN?"], 14); dice(im, 190, 88, ["NI IDEA"], 50) if t > b + .9 else None
    fallos(im, t, 2, ini(49) + .15, 262 if t < b else 262, 6); return im


son(ini(49) + .15, "tacha", 1.3); son(cuando(49, "la firma"), "bip"); son(cuando(49, "Y no sabían"), "zas", .7); son(cuando(49, "Y no sabían") + .1, "pop"); son(cuando(49, "Y no sabían") + .9, "pop", .8)


def s_lista(t):
    b = cuando(50, "Y la imprenta") - .1; im = despacho_w().copy(); cara(im, "marang", 12, 54, t, None, "normal" if t < b else "pillo", 1); cara(im, "waterlow", 248, 54, t, None, "normal" if t < b else "pillo", -1); mesa_w(im)
    if t < b: dice(im, 112, 20, ["OIGA, ¿Y QUIÉN", "FIRMA ESTO?"], 14) if t > ini(50) + .3 else None
    else: s = hoja_letras((("1. PEREIRA", "ink"), ("2. ...", "ink"), ("3. ...", "ink"), ("4. ...", "ink")), 112, 100, "DIRECTORES", "wine", 8); k = sale(t - b, .5); pega(im, gira(s, 4), 220 - 90 * k, 74); dice(im, 176, 30, ["AQUÍ TIENE."], 80) if t > b + .6 else None
    return im


son(ini(50) + .3, "pop"); son(cuando(50, "Y la imprenta"), "papel", 1.3); son(cuando(50, "Y la imprenta") + .6, "pop", .8)
RARAS = ("1-Ñ 00231", "9-W 11704", "4-Ç 08812", "7-Ñ 30056", "2-W 90110", "5-Ç 45001")


def s_fallo3(t):
    b, c = cuando(51, "Noventa") - .1, cuando(51, "unas letras") - .1; im = giro(t, "wine", "choco", 4)
    if t < b: [texto(im, 60 + k * 66, 66 + 8 * math.sin(t * 5 + k), str((int(t * 9) + k * 3) % 10), 48, "gold", sombra="ink") for k in range(5)]
    else:
        for k in range(6): x, y = 6 + (k % 3) * 126, 44 + (k // 3) * 68; q = t - b - k * .1; pega(im, reduce(nota(RARAS[k]), 122, 64), x, y + 190 * (1 - sale(q, .3))) if q > 0 else None
        if t > c: d = lapiz(im); [d.rounded_rectangle((52 + (k % 3) * 126, 88 + (k // 3) * 68, 124 + (k % 3) * 126, 104 + (k // 3) * 68), 4, outline=C["red" if int(t * 5 + k) % 2 else "gold"], width=2) for k in range(6)]
        entra(im, placa("90.000 BILLETES", "ink", "gold"), t, b + .6, 14, 8, 0, -40)
    fallos(im, t, 3, ini(51) + .15, 262, 4) if t < b + .6 or t > 0 else None; return im


son(ini(51) + .15, "tacha", 1.3); [son(cuando(51, "Noventa") + k * .1, "papel", .8) for k in range(6)]; [son(cuando(51, "unas letras") + k * .3, "bip", .7) for k in range(4)]


def s_noensenar(t): q = t - ini(52); im = pared("dusk", "ink").copy(); s = archivador(.6 + .4 * abs(math.sin(t * 4)), "BANCO"); pega(im, s, 26, 6); r = random.Random(3); [pega(im, gira(notita(), (k * 47 + int(t * 6 + k) * 15) % 360), 40 + 60 * abs(math.sin(k + t * 1.3)) + r.randint(-20, 30), 90 - (q * 90 + k * 19) % 110) for k in range(9)]; cara(im, "reis", 168, 82, t, None, "susto", -1 if int(t * 3) % 2 else 1); dice(im, 262, 72, ["¡CHIST!"], 10); return im


son(ini(52), "cajon"); [son(ini(52) + .2 + k * .25, "papel", .8) for k in range(5)]


def tendedero(im, t, tono, y=34, n=6):
    d = lapiz(im); d.line([(x, y + 10 * math.sin(x / W * math.pi)) for x in range(0, W + 8, 8)], fill=C["choco"], width=2)
    for k in range(n): x = 10 + k * 62; yy = y + 10 * math.sin((x + 26) / W * math.pi); s = reduce(nota(tono=tono(k)), 52, 28); pega(im, gira(s, 5 * math.sin(t * 2.4 + k)), x, yy + 1); d = lapiz(im); [d.rectangle((x + q, yy - 3, x + q + 3, yy + 5), fill=C["tan"], outline=C["ink"]) for q in (10, 40)]


def s_limon(t):
    b, c, e = cuando(53, "Cuentan") - .1, cuando(53, "con zumo") - .1, cuando(53, "y se pusieron") - .1
    if t < b:
        im = giro(t, "navy", "dusk", 4); pega(im, nota(k=1), 40, 84); d = lapiz(im); [d.line([(60 + j * 28 + 5 * math.sin(y * .16 + t * 6 + j), y) for y in range(80, 36, -4)], fill=C["mint"], width=3) for j in range(5)]; cara(im, "reis", 226, 82, t, None, "pena", -1); d = lapiz(im); d.rectangle((278, 142, 292, 158), fill=C["skin"], outline=C["ink"]); [d.line((278, y, 291, y), fill=C["skin3"]) for y in (147, 152)]; d.rectangle((281, 138, 284, 152), fill=C["tan"], outline=C["ink"]); d.rectangle((287, 138, 290, 152), fill=C["tan"], outline=C["ink"]); entra(im, placa("OLOR A TINTA", "ink", "mint"), t, ini(53) + .3, 60, 24, 0, -50); return im
    im = cocina5().copy(); k = cl((t - e) / 1.0) if t > e else 0; tendedero(im, t, lambda j: "blush" if j / 6 < k else "peach", 16); cara(im, "reis", 218, 62, t, None, "pillo" if t < e else "susto", -1); d = lapiz(im); d.rectangle((0, 180, W, H), fill=C["brown"]); d.rectangle((-1, 176, W, 182), fill=C["tan"], outline=C["ink"]); pega(im, barreno(), 78, 132)
    [pega(im, limon(1, j % 2 == 0), 10 + j * 20, 158 - (j % 2) * 4) for j in range(3)]
    if c < t < e: s = limon(2); pega(im, s, 110 + 3 * math.sin(t * 30), 72); d = lapiz(im); [d.rectangle((132, 114 + (t * 90 + j * 14) % 26, 134, 119 + (t * 90 + j * 14) % 26), fill=C["gold"]) for j in range(3)]
    if t > e: entra(im, placa("ROJIZOS", "white", "red"), t, e + .3, 104, 104, 0, 50)
    return im


son(ini(53), "burbujas", .6); son(ini(53) + .3, "pop"); [son(cuando(53, "con zumo") + k * .25, "burbujas", .7) for k in range(4)]; son(cuando(53, "y se pusieron") + .2, "caida", .8)


def s_encoge(t):
    b = cuando(54, "Y encogieron") - .1; im = cocina5().copy(); z = 1.7 - (1.42 * cl((t - b + .25) / 1.3)) if t > b - .25 else 1.7; z = max(.2, round(z * 6) / 6 if z > .34 else .22); s = nota(); w, h = int(s.width * z), int(s.height * z); pega(im, s.resize((max(24, w), max(13, h)), Image.NEAREST), 130 - max(24, w) // 2, 84 - max(13, h) // 2); cara(im, "reis", 248, 62, t, None, "susto" if t > b else "normal", -1); mesa = lapiz(im); mesa.rectangle((0, 180, W, H), fill=C["brown"]); mesa.rectangle((-1, 176, W, 182), fill=C["tan"], outline=C["ink"]); c = capa(34, 48); d = lapiz(c); d.rectangle((9, 1, 24, 10), fill=C["brown"]); d.rounded_rectangle((3, 10, 30, 46), 4, fill=C["ice"]); d.rectangle((5, 20, 28, 38), fill=C["white"]); d.line((8, 26, 25, 26), fill=C["slate"]); d.line((8, 31, 22, 31), fill=C["slate"]); pega(im, contorno(c), 30, 128)
    if t > b + .8: d = lapiz(im); d.ellipse((104, 58, 156, 110), outline=C["gold"], width=4); d.line((150, 104, 176, 132), fill=C["brown"], width=6)
    entra(im, placa("GLICERINA", "ink", "cream"), t, ini(54) + .1, 8, 112, -90); return im


son(ini(54) + .2, "burbujas"); [son(cuando(54, "Y encogieron") - .2 + k * .16, "pop", .9 - k * .08) for k in range(8)]
P += [(48, 0, s_precio), (49, 0, s_fallo2), (50, 0, s_lista), (51, 0, s_fallo3), (52, 0, s_noensenar), (53, 0, s_limon), (54, 0, s_encoge)]


# ============ 8. NO HAY BILLETES FALSOS ============
def corredor(im, x, y, t, k=0):
    """Un billete con piernas."""
    s = amplia(notita(), 1); a = t * 11 + k; d = lapiz(im); b = 2 * abs(math.sin(a)); [d.line([(x + 18 + q * 6, y + 18 - b), (x + 18 + q * 6 + 6 * math.sin(a + q * 1.57), y + 30)], fill=C["ink"], width=2) for q in (-1, 1)]; pega(im, s, x, y - b)


def s_corren(t):
    b = cuando(55, "Y los rumores") - .1; im = lisboa(t, "dia", int(40 + 20 * (t - ini(55))), False)
    if t < b: [corredor(im, (k * 58 + (t - ini(55)) * 110) % (W + 80) - 50, 150 + (k * 13) % 26, t, k) for k in range(8)]; entra(im, placa("PRIMAVERA DE 1925", "ink", "gold"), t, cuando(55, "En primavera") - .1, 130, 26, 0, -50); return im
    im = tinte(im, "ink", .2); pega(im, dama("vecina", 0, parpadeo(t), 1, "susto"), 20, 82); cara(im, "consula", 132, 82, t, None, "firme", -1); pega(im, dama("clienta", 0, parpadeo(t, 1), -1, "susto"), 246, 82); [dice(im, x, y, l, c) for k, (x, y, l, c) in enumerate(((24, 26, ["¿BUENOS?"], 30), (128, 44, ["PSST"], 30), (216, 20, ["¿SERÁN FALSOS?"], 70))) if t > b + k * .25]; return im


[son(ini(55) + .1 + k * .2, "paso", .8) for k in range(12)]; son(cuando(55, "En primavera"), "pop"); [son(cuando(55, "Y los rumores") + k * .25, "pop") for k in range(3)]


def s_examinan(t):
    b = cuando(56, "Lo miraron") - .1
    if t < b: im = taquilla("BANCO DE PORTUGAL").copy(); cara(im, "empleado", 132, 40, t, None, "normal", -1); mostrador(im); k = cl((t - ini(56)) / 1.6); pega(im, figura("m1", "anda" if k < 1 else "senala", int(t * 8) % 4), -40 + 100 * k, 106); pega(im, notita(), 0 + 112 * k - 10, 134) if k < 1 else pega(im, notita(), 114, 142); return im
    im = escritorio().copy(); llama(im, 28, 14, t); [pega(im, gira(nota(), (3, -2)[k]), (28, 200)[k], 46) for k in range(2)]; texto(im, 106, 134, "EL SUYO", 8, "white", centro=True); texto(im, 278, 134, "EL SOSPECHOSO", 8, "gold", centro=True); u = .5 + .5 * math.sin((t - b) * 4.2 - 1.5); pega(im, amplia(lupa(17), 2), 46 + 176 * u, 38 + 10 * math.sin(t * 5)); return im


[son(ini(56) + k * .25, "paso", .8) for k in range(6)]; son(cuando(56, "a una oficina") + .5, "papel"); son(cuando(56, "Lo miraron"), "zas", .7); [son(cuando(56, "Lo miraron") + .3 + k * .35, "tic", 1.2) for k in range(4)]


def s_igual(t): im = giro(t, "green", "pine", 5); q = sale(t - ini(57), .4); [pega(im, nota(), (24 - 150 * (1 - q), 210 + 150 * (1 - q))[k], 50) for k in range(2)]; texto(im, 193, 70, "=", 32, "gold", centro=True, sombra="wine"); visto(im, 192, 146, 20, 9) if t > cuando(57, "que los") else None; return im


son(ini(57) + .1, "zas"); son(cuando(57, "que los") + .05, "brillo", 1.2)


@lru_cache(None)
def diario5(w=292, h=168):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["cream"]); d.line((w, 1, w, h), fill=C["sand"]); texto(c, w // 2 + 1, 9, "DIARIO DE LISBOA" if 0 else "EL DIARIO", 16, "ink", None, True); d.line((8, 30, w - 8, 30), fill=C["ink"]); texto(c, 10, 34, "6 DE MAYO DE 1925", 8, "slate", None); d.line((8, 45, w - 8, 45), fill=C["ink"]); return c


def s_anuncio(t):
    b = cuando(58, "no circulan") - .1; q = t - ini(58); im = giro(t, "red", "wine", 6); s = diario5().copy(); d = lapiz(s); c = cuando(58, "falsos") - .05
    if t > cuando(58, "lo anunció") - .1:
        texto(s, 147, 54, "NOTA DEL BANCO", 8, "wine", None, True)
        if t > b: texto(s, 147, 70, "NO CIRCULAN", 16, "ink", None, True); texto(s, 147, 92, "BILLETES", 16, "ink", None, True)
        if t > c: d.rectangle((40, 110, 254, 142), fill=C["gold"]); texto(s, 147, 114, "FALSOS", 24, "red", None, True)
    r = random.Random(2); [d.line((x, y, x + 36 - r.randint(0, 10), y), fill=C["grey"]) for x in (12, 252 if 0 else 12) for y in range(58, 160, 6)] if t < b else None; [d.line((x, y, x + 60, y), fill=C["grey"]) for x in (12, 80, 148, 216) for y in (150, 156)]
    an = (1 - sale(q, .5)) * 540; z = .2 + .8 * sale(q, .5); s = contorno(s); s = gira(s, round(an / 15) * 15 - 2 if q > .5 else round(an / 15) * 15, z if z < 1 else 1.0); pega(im, s, 192 - s.width // 2, 94 - s.height // 2); return im


son(ini(58), "zas", 1.2); son(ini(58) + .45, "golpe"); son(cuando(58, "lo anunció"), "tecla", 1.6); son(cuando(58, "no circulan"), "papel"); son(cuando(58, "falsos") - .05, "sello", 1.4)


@lru_cache(None)
def cama():
    c = capa(200, 80); d = lapiz(c); d.rectangle((4, 8, 16, 78), fill=C["choco"]); d.rectangle((184, 28, 196, 78), fill=C["choco"]); d.rectangle((16, 44, 184, 64), fill=C["cream"]); d.rounded_rectangle((18, 24, 66, 46), 6, fill=C["white"]); d.polygon([(60, 34), (130, 28), (186, 40), (186, 66), (60, 66)], fill=C["blue"]); d.line([(60, 34), (130, 28), (186, 40)], fill=C["sky"], width=3); return contorno(c)


def s_suena(t):
    b = cuando(59, "Pero que") - .1; c = cuando(59, "un anuncio") - .1
    if t < b:
        im = pared("navy", "dusk").copy(); pega(im, cama(), 20, 110); s = reduce(retrato("reis", 0, True, 0, "pillo"), 60, 70).crop((8, 4, 52, 50)).rotate(70, Image.NEAREST, expand=True); pega(im, s, 32, 98); d = lapiz(im); y0 = 14 + 2 * math.sin(t * 2); [d.ellipse(q, fill=C["white"], outline=C["ink"]) for q in ((112, 96, 118, 102), (122, 86, 132, 95))]; d.rounded_rectangle((136, y0, 366, y0 + 82), 18, fill=C["white"], outline=C["ink"], width=2); k = int((t - ini(59)) / .8) % 3; [pega(im, s, x, y0 + y) for s, x, y in ((reduce(palacete(), 90, 51), 150, 16), (auto("red", "blush"), 242, 14))] if k != 1 else (pega(im, reduce(barco(200), 110, 46), 160, y0 + 18), montana(im, 316, y0 + 74, 3, 24)); return im
    im = banco_pt("noche").copy(); on = int(t * 6) % 5 != 0; q = t - b; d = lapiz(im); y = 84 - 100 * (1 - rebote(q, .5)); d.rectangle((60, y, 324, y + 62), fill=C["ink"], outline=C["gold" if on else "tan"], width=3); [d.ellipse((x, yy, x + 4, yy + 4), fill=C["cream" if (int(t * 6) + x // 12) % 2 else "orange"]) for x in range(66, 322, 12) for yy in (y + 5, y + 53)]; texto(im, 193, y + 16, "SUS BILLETES", 16, "gold" if on else "tan", centro=True); texto(im, 193, y + 36, "SON BUENOS", 16, "gold" if on else "tan", centro=True); s = figura("reis", "viva", 0, False, 0); pega(im, s, 24, 124 - 6 * abs(math.sin(t * 5))); return im


son(ini(59), "burbujas", .7); [son(ini(59) + .8 * k, "pop", .6) for k in range(1, 4)]; son(cuando(59, "Pero que") + .2, "golpe"); son(cuando(59, "un anuncio"), "brillo", 1.2)


def s_recorte(t):
    b = cuando(60, "le mandó") - .1; im = despacho_w().copy(); cara(im, "waterlow", 248, 54, t, None, "pillo", -1); mesa_w(im)
    if t < b: s = diario5().copy(); texto(s, 147, 70, "NO CIRCULAN", 16, "ink", None, True); texto(s, 147, 92, "BILLETES FALSOS", 16, "wine", None, True); s = reduce(contorno(s), 196, 113); pega(im, s, 24, 48); k = cl((t - ini(60)) / 1.8); d = lapiz(im); [d.line((36 + j * 8, 84, 40 + j * 8, 84), fill=C["red"], width=2) for j in range(int(21 * k))]; x = 34 + 168 * k; a = 6 * abs(math.sin(t * 14)); d.line((x, 84, x + 26, 84 + a + 6), fill=C["grey"], width=4); d.line((x, 84, x + 26, 84 - a + 2), fill=C["ice"], width=4); [d.ellipse((x + 24, 84 + s_ * (a + 4) - 6, x + 38, 84 + s_ * (a + 4) + 8), outline=C["red"], width=3) for s_ in (-1, 1)]; return im
    k = cl((t - b) / 1.6); pega(im, gira(carta5("SR. MARANG"), -8 * k), 110 - 220 * k ** 2, 90 - 60 * k ** 2); dice(im, 150, 28, ["POR SI LE", "INTERESA."], 90); return im


[son(ini(60) + .1 + k * .2, "tacha", .5) for k in range(9)]; son(cuando(60, "le mandó"), "papel", 1.1); son(cuando(60, "le mandó") + .3, "zas", .8)


@lru_cache(None)
def maleton(k=1):
    """Maleta a punto de reventar, con billetes asomando. 100x74."""
    c = capa(102, 78); d = lapiz(c); r = random.Random(5); [pega(c, gira(notita(), r.randint(-40, 40)), x, 14 + r.randint(-8, 4)) for x in range(4, 74, 11)]; d = lapiz(c); d.rounded_rectangle((6, 32, 96, 74), 6, fill=C["brown"]); d.polygon([(6, 34), (12, 24), (90, 20), (96, 34)], fill=C["tan"]) if k else None; d.line((6, 40, 96, 40), fill=C["choco"], width=2); [d.rectangle((x, 32, x + 6, 74), fill=C["choco"]) for x in (22, 74)]; d.rectangle((44, 36, 58, 46), fill=C["gold"], outline=C["ink"]); [d.rectangle((x, y, x + 6, y + 6), fill=C["gold"]) for x in (6, 90) for y in (68,)]; return contorno(c)


def s_treinta(t):
    b = cuando(61, "había llevado") - .1; im = vagon(t); y = 2 * math.sin(t * 9); cara(im, "marang", 60, 74 + y * .5, t, None, "pillo", 1 if int(t) % 2 else 0); d = lapiz(im); [pega(im, maleton(), 206 + k * 60, 108 - (k % 2) * 6 + y * (.5 + k * .3)) for k in range(2)]; [pega(im, maleta(), 60 + k * 90, 8) for k in range(0)]
    if t > b: rotulin(im, 306, 24, 124, "BILLETES", miles(30000 * cl((t - b) / 1.2)), "gold")
    entra(im, placa("MARZO DE 1925", "ink", "gold"), t, cuando(61, "en marzo") - .1, 14, 26, -160); return im


son(ini(61), "tren", .8); son(cuando(61, "en marzo"), "pop"); [son(cuando(61, "había llevado") + k * .13, "bip", .5) for k in range(9)]; son(ini(61) + 2.2, "tren", .6)


def s_medalla(t):
    b, c = cuando(62, "Y el Gobierno") - .1, cuando(62, "una medalla") - .1
    if t < b:
        im = museo("blue", "navy").copy(); d = lapiz(im); d.rectangle((52, 18, 332, 48), fill=C["white"], outline=C["ink"], width=2); texto(im, 193, 23, "CONGRESO DE LA", 8, "ink", None, True); texto(im, 193, 35, "CRUZ ROJA", 8, "red", None, True); pega(im, amplia(figura("marang", "viva", 0, False, int(t * 4) % 2 * 2), 1), 164, 84); d = lapiz(im); d.rectangle((160, 126, 224, 176), fill=C["brown"], outline=C["ink"]); d.rectangle((154, 122, 230, 130), fill=C["tan"], outline=C["ink"]); [pega(im, figura(q, "pie", 0, x > 192), x, 118 + (k % 2) * 6) for k, (q, x) in enumerate((("m1", 20), ("m3", 56), ("m2", 92), ("m5", 246), ("m4", 284), ("consulc" if 0 else "m2", 322)))]; pega(im, maleton(), 232, 116) if 0 else None; return im
    im = giro(t, "gold", "orange", 5); s = maleton(); q = t - c; w = 1 + .03 * math.sin(t * 18); s = s.resize((int(s.width * 2.2 * w), int(s.height * 2.2 / w)), Image.NEAREST); pega(im, s, 192 - s.width // 2, 178 - s.height); pega(im, medalla(2), 158, 72 - 160 * (1 - rebote(q, .45))) if q > 0 else None; [destello(im, x, y, t + x) for x, y in ((150, 90), (236, 76), (196, 150))] if q > .3 else None
    if t < c + .2: cara(im, "consulc", 250, 82, t, None, "normal", -1)
    else: presentador(im, 262, 82, t, 62, "pillo", -1)
    return im


son(ini(62), "viva", .5); son(cuando(62, "Y el Gobierno"), "zas", .7); son(cuando(62, "una medalla") + .15, "moneda", 1.2); son(cuando(62, "una medalla") + .35, "brillo", 1.2)
P += [(55, 0, s_corren), (56, 0, s_examinan), (57, 0, s_igual), (58, 0, s_anuncio), (59, 0, s_suena), (60, 0, s_recorte), (61, 0, s_treinta), (62, 0, s_medalla)]


# ============ 9. COMPRAR EL BANCO ============
@lru_cache(None)
def caracol(p=0):
    c = capa(86, 52); d = lapiz(c); w = p * 3; d.rounded_rectangle((4, 38, 76 + w, 49), 5, fill=C["tan"]); d.polygon([(58, 46), (64 + w, 20), (78 + w, 20), (78 + w, 46)], fill=C["tan"]); [d.line((66 + w + q, 22, 64 + w + q * 2, 6), fill=C["tan"], width=2) for q in (0, 9)]; [d.ellipse((61 + w + q * 2, 3, 67 + w + q * 2, 9), fill=C["ink"]) for q in (0, 9)]
    d.ellipse((12, 4, 58, 46), fill=C["wine"]); [d.arc((12 + q, 4 + q, 58 - q, 46 - q), 0, 300, fill=C["blush"], width=2) for q in (6, 12, 17)]; return contorno(c)


def s_lento(t):
    b = cuando(63, "Así que") - .1; c = cuando(63, "pidió permiso") - .1; q = t - ini(63)
    if t < b: im = lisboa(t, "dia", 230, False); x = 40 + 26 * q; pega(im, caracol(int(t * 3) % 2), x, 130); pega(im, gira(notita(w=44, h=24), 4 * math.sin(t * 3)), x + 14, 112); entra(im, placa("UNO A UNO", "ink", "gold", t=16), t, cuando(63, "uno a uno") - .1, 212, 60, 200); return im
    im = escritorio().copy(); llama(im, 28, 14, t); pega(im, hoja_letras((None, ("QUIERO ABRIR", "ink") if t > c else None, ("UN BANCO.", "wine") if t > cuando(63, "un banco") - .2 else None, None, ("ATENTAMENTE,", "slate"), ("A. REIS", "navy")), 164, 150, "SOLICITUD"), 60, 10 + 180 * (1 - sale(t - b, .35))); cara(im, "reis", 240, 82, t, None, "pillo", -1); return im


son(cuando(63, "uno a uno"), "pop"); [son(ini(63) + .3 + k * .5, "burbujas", .35) for k in range(4)]; son(cuando(63, "Así que"), "papel", 1.2); [son(cuando(63, "pidió permiso") + k * .16, "pluma", .8) for k in range(6)]


def s_comision(t):
    T = (cuando(64, "que no.") - .05, cuando(64, "que no hacía") - .05, fin(64) - .55); n = sum(t > a for a in T); im = pared("pine", "green").copy()
    for k, (q, g) in enumerate((("consula", "firme"), ("consulb", "normal"), ("consulc", "pena"))): cara(im, q, 6 + k * 126, 66, t, None, g if n > k else "normal", (1, 0, -1)[k])
    mostrador(im, 164); entra(im, placa("LA COMISIÓN", "ink", "cream"), t, ini(64), 144, 172, 0, 40)
    for k, (s, col, tam) in enumerate((("NO", "red", 24), ("NO HACE FALTA", "slate", 8), ("BUENO", "green", 16))):
        if t < T[k] - .5: continue
        x = 8 + k * 126; pega(im, hoja_letras((), 114, 58, f"INTENTO {k + 1}", "slate", 8), x, 8 - 80 * (1 - sale(t - T[k] + .5, .25))); sella(im, s, t, T[k], x + 58, 46, col, (6, 0, -5)[k], tam)
    return im


[son(a, "sello", 1.3) for a in (cuando(64, "que no.") - .05, cuando(64, "que no hacía") - .05, fin(64) - .55)]; [son(a - .5, "papel", .8) for a in (cuando(64, "que no.") - .05, cuando(64, "que no hacía") - .05, fin(64) - .55)]


def s_presidia(t):
    b = cuando(65, "El gobernador") - .1; im = giro(t, "navy" if t < b else "red", "dusk" if t < b else "wine", 5); f = retrato("goberna", 0, parpadeo(t), 0, "normal"); pega(im, silueta(f, "ink") if t < b else f, 132, 58 - (6 * abs(math.sin((t - b) * 9)) if b < t < b + .7 else 0))
    if t < b: texto(im, 193, 100, "?", 32, "gold", centro=True); return im
    entra(im, placa("EL GOBERNADOR", "ink", "gold", t=16), t, b, 84, 24, 0, -60); d = lapiz(im); [texto(im, x, 82 - 4 * abs(math.sin(t * 6 + x)), "!", 32, "gold", sombra="ink") for x in (76, 282)]; return im


son(ini(65), "bip", .8); son(cuando(65, "El gobernador"), "canon", .8); son(cuando(65, "El gobernador") + .1, "zas")


def serpentinas(im, t, n=26):
    d = lapiz(im)
    for k in range(n): x, y = (k * 61 + 9 * math.sin(t * 3 + k)) % W, (k * 37 + t * (50 + k % 5 * 12)) % (H - 40); d.rectangle((x, y, x + 4, y + 3), fill=C[("red", "gold", "mint", "blush", "white")[k % 5]])


def s_palacio(t):
    b, c = cuando(66, "En Angola") - .1, cuando(66, "Pero su") - .1
    if t < b: im = palacete().copy(); pega(im, amplia(anda("reis", t, 7), 1), 130 + 26 * (t - ini(66)), 122) if t < ini(66) + .9 else pega(im, figura("reis", "viva", 0, False, int(t * 5) % 2 * 2), 164, 122); sella(im, "COMPRADO", t, cuando(66, "un palacio") + .1, 192, 74, "red", 6, 24); return im
    if t < c:
        im = alta_mar(t, "dia", 150, 14); s = barco(200); pega(im, s, 168 - 24 * (t - b), 74 + math.sin(t * 2)); d = lapiz(im); d.rectangle((0, 166, W, H), fill=C["tan"], outline=C["ink"]); [d.line((x, 168, x, H), fill=C["brown"]) for x in range(0, W, 26)]; [d.rectangle((x, 44, x + 5, 168), fill=C["choco"], outline=C["ink"]) for x in (26, 352)]; d.polygon([(30, 48), (354, 48), (354, 76), (30, 76)], fill=C["red"], outline=C["ink"]); texto(im, 193, 54, "BIENVENIDO", 16, "cream", centro=True); [asta(im, x, 168, 60, t + x, 26) for x in ()]; pega(im, figura("reismono", "viva", 0, False, int(t * 5) % 2 * 3), 78, 104 - 3 * abs(math.sin(t * 5))); d = lapiz(im); y = 100 - 3 * abs(math.sin(t * 5)) + 2 * math.sin(t * 4); d.ellipse((94, y, 122, y + 8), outline=C["gold"], width=2); serpentinas(im, t)
        [pega(im, (canotier := reduce(sombrero_(k), 22, 12)), 170 + k * 44, 120 - 34 * abs(math.sin(t * 3.4 + k * 1.3))) for k in range(4)]; return im
    im = giro(t, "gold", "orange", 4); cara(im, "reis", 24, 82, t, None, "pillo", 1); k = rebote(t - c, .5); s = reduce(banco_pt().crop((30, 8, 354, 192)), 178, 101); d = lapiz(im); d.rectangle((178, 46 + 160 * (1 - k), 364, 155 + 160 * (1 - k)), fill=C["ink"], outline=C["gold"], width=3); pega(im, s, 182, 50 + 160 * (1 - k)); entra(im, placa("PLAN FINAL", "ink", "gold", t=16), t, c + .3, 192, 20, 0, -50); return im


@lru_cache(None)
def sombrero_(k): c = capa(44, 24); d = lapiz(c); q = ("sand", "cream", "wine", "blue")[k % 4]; d.ellipse((1, 14, 42, 22), fill=C[q]); d.rounded_rectangle((11, 2, 32, 18), 4, fill=C[q]); d.rectangle((11, 12, 32, 16), fill=C["ink"]); return contorno(c)


son(ini(66), "llaves"); son(cuando(66, "un palacio") + .1, "sello", 1.1); son(cuando(66, "En Angola"), "viva", .9); son(cuando(66, "En Angola") + .3, "sirena", .3); son(cuando(66, "Pero su"), "zas"); son(cuando(66, "Pero su") + .3, "brillo")


def s_denuncia(t):
    b, c = cuando(67, "Así que") - .1, cuando(67, "Acción") - .1; im = banco_pt().copy()
    if t < b:
        pega(im, figura("reis", "pie", 0, False), 262 + 2 * math.sin(t * 30) * (t > ini(67) + 1.2), 120); d = lapiz(im); a = ini(67) + .4
        if t > a: pega(im, amplia(mano(), 1), 24 + 40 * sale(t - a, .4), 92) if 0 else None; flecha(im, 190, 128, 190 + 62 * sale(t - a, .4), 140, "red", 7); dice(im, 118, 92, ["¡HA SIDO ÉL!"], 40)
        entra(im, placa("EL ÚNICO TESTIGO", "ink", "gold"), t, cuando(67, "era el Banco") - .1, 236, 20, 160); return im
    n = int(cl((t - b - .2) / (fin(67) - b)) * 26); r = random.Random(8); Q = [(x, y) for y in range(4) for x in range(8)]; r.shuffle(Q); im2 = tinte(im, "gold", .55); d2 = None
    for x, y in Q[:n]: X, Y = 52 + x * 35, 62 + y * 29; im.paste(im2.crop((X, Y, X + 35, Y + 29)), (X, Y)); d = lapiz(im); d.rectangle((X, Y, X + 34, Y + 28), outline=C["wine"])
    if n and n < 26: x, y = Q[n - 1]; X, Y = 52 + x * 35, 62 + y * 29; pega(im, mano(), X + 8, Y + 6)
    pega(im, figura("reis", "pie", 0, False), 4, 120); rotulin(im, 318, 8, 116, "ACCIONES", str(n), "gold"); return im


son(ini(67) + .5, "pop"); son(cuando(67, "era el Banco"), "golpe", .6); [son(cuando(67, "Así que") + .2 + k * .14, "moneda", .5) for k in range(22)]


@lru_cache(None)
def accion_(): c = capa(48, 34); d = lapiz(c); d.rectangle((1, 1, 46, 32), fill=C["cream"]); d.rectangle((4, 4, 43, 29), outline=C["pine"]); texto(c, 24, 9, "BANCO", 8, "pine", None, True); d.line((9, 21, 38, 21), fill=C["grey"]); d.ellipse((30, 20, 38, 28), fill=C["red"]); return contorno(c)


def s_colado(t):
    im = taquilla("ACCIONES DEL BANCO").copy(); cara(im, "empleado", 132, 40, t, None, "pillo", -1); mostrador(im); pega(im, figura("reis", "senala", 0, False, 5), 30, 106); q = t - ini(68)
    for k in range(5): u = (q * .9 + k / 5) % 1; pega(im, notita(), 78 + 80 * u, 132 - 30 * math.sin(u * math.pi)); u = (q * .9 + k / 5 + .5) % 1; pega(im, accion_(), 214 + 130 * u, 118 - 26 * math.sin(u * math.pi)) if k % 2 == 0 else None
    return im


[son(ini(68) + .1 + k * .24, "papel", .8) for k in range(7)]; son(fin(68) - .3, "caja" if False else "moneda", 1.2)


def s_acciones(t):
    a, b = cuando(69, "cuarenta") - .1, cuando(69, "Llegó") - .1; im = pizarra().copy(); d = lapiz(im); tiza(im, 192, 34, "PARA MANDAR EN EL BANCO", 8, "cream", True); k = cl((t - b) / 1.5) * 10000 / 45000 if t > b else 0; d.rectangle((38, 78, 346, 112), outline=C["cream"], width=3); w = 302 * k; d.rectangle((41, 81, 41 + w, 109), fill=C["gold"]) if w > 1 else None; [d.line((41 + 302 * j / 9, 112, 41 + 302 * j / 9, 118), fill=C["cream"], width=2) for j in range(10)]
    if t > a: tiza(im, 316, 58, "45.000", 16, "red", True) if ancho("45.000", 16) < 130 else None
    if t > b: tiza(im, 41 + w, 124, miles(45000 * k), 16, "gold", True); s = reduce(figura("reis", "pie", 0), 42, 56); pega(im, s, 24 + w, 26) if 0 else None
    if t > b + 1.6: tiza(im, 250, 88, f"{int(100 * k)} %", 16, "cream", True)
    else: tiza(im, 220, 88, "0 %" if t < b else f"{int(100 * k)} %", 16, "cream", True) if 0 else None
    pega(im, reduce(retrato("reis", 0, parpadeo(t), 0, "pillo" if t < b else "firme"), 60, 70), 300, 128); return im


son(ini(69), "tecla"); son(cuando(69, "cuarenta"), "tecla", 1.8); [son(cuando(69, "Llegó") + k * .1, "bip", .5) for k in range(14)]
P += [(63, 0, s_lento), (64, 0, s_comision), (65, 0, s_presidia), (66, 0, s_palacio), (67, 0, s_denuncia), (68, 0, s_colado), (69, 0, s_acciones)]


# ============ 10. DIECIOCHO PENIQUES ============
def s_segundo(t):
    b, c = cuando(70, "Segundo") - .1, cuando(70, "trescientos") - .1
    if t < b: im = giro(t, "dusk", "navy", 4); cara(im, "reis", 132, 82, t, None, "pena", 0); d = lapiz(im); [(d.polygon([(x, 150), (x + s * 30, 144 + 4 * math.sin(t * 5)), (x + s * 34, 172), (x, 176)], fill=C["cream"], outline=C["ink"])) for x, s in ((146, -1), (236, 1))]; [pega(im, gira(notita(), 30 * math.sin(t * 5 + k)), 60 + k * 130 + 30 * math.sin(t * 2 + k) + (k > 0) * 60, 20 + 14 * math.sin(t * 3 + k)) for k in range(2)]; return im
    im = taller5(t); s = hoja_letras((("PORTUGAL, OTRA VEZ", "slate"), None, None, None), 204, 132, "PEDIDO 2", "wine", 16); s = s.copy(); texto(s, 102, 64, miles(380000 * cl((t - c) / 1.0)) if t > c else "...", 24, "ink", None, True); texto(s, 102, 96, "BILLETES", 16, "ink", None, True); pega(im, gira(s, -2), 90, 14 + 190 * (1 - sale(t - b, .35))); return im


son(ini(70), "caida", .7); son(cuando(70, "Segundo"), "papel", 1.2); [son(cuando(70, "trescientos") + k * .11, "bip", .5) for k in range(9)]; [son(cuando(70, "Segundo") + .3 + k * .45, "prensa", .6) for k in range(6)]


def s_numeros(t):
    b = cuando(71, "Se los había") - .1; im = despacho_r(False).copy(); q = t - ini(71); L = ("1-B 04512", "1-B 04513", "1-B 04514", "1-B 04515", "1-B 04516"); s = libreta(tuple((l, "navy") for l in L), 210, 126, "NÚMEROS DEL BANCO").copy(); n = min(5, int((q - .3) / .32))
    [visto(s, 188, 38 + j * 16, 6, 3) for j in range(max(0, n))]; pega(im, gira(s, -2), 18, 12)
    if t < b: cara(im, "reis", 246, 82, t, None, "pillo", -1)
    else: cara(im, "waterlow", 246, 82 + 130 * (1 - sale(t - b, .3)), t, None, "pillo", -1); entra(im, placa("CORTESÍA DE LA IMPRENTA", "white", "wine"), t, b + .25, 30, 152, -240)
    return im


[son(ini(71) + .6 + k * .32, "bip", .8) for k in range(5)]; son(cuando(71, "Se los había"), "zas", .8); son(cuando(71, "Se los había") + .3, "pop")


def panel_firma(im, y, txt, t, t0, col="navy", ancho_=236):
    if t < t0: return
    k = sale(t - t0, .3); c = capa(ancho_, 52); d = lapiz(c); d.rectangle((1, 1, ancho_ - 2, 50), fill=C["cream"], outline=C["red"], width=3); texto(c, ancho_ // 2, 12, "FIRMA DEL DIRECTOR:", 8, "slate", None, True); texto(c, ancho_ // 2, 27, txt, 16, col, None, True) if txt else None; pega(im, c, 192 - ancho_ // 2, y + 90 * (1 - k)); return 192 - ancho_ // 2, y


def s_fallo4(t):
    b, c = cuando(72, "En una") - .1, cuando(72, "«Pereira") - .1; im = giro(t, "slate", "coal", 4); pega(im, nota("1-B 04512", k=2), 40, 14); panel_firma(im, 118, "PEREIRA LIMA" if t > c else "", t, b); fallos(im, t, 4, ini(72) + .15, 262, 4); return im


son(ini(72) + .15, "tacha", 1.4); son(cuando(72, "En una"), "zas", .7); son(cuando(72, "«Pereira"), "pluma", 1.2)


def s_junior(t):
    b, c = cuando(73, "preguntó") - .1, cuando(73, "Pues") - .1; j = cuando(73, "«Pereira") - .1; im = despacho_w().copy(); cara(im, "waterlow", 250, 54, t, None, "normal" if t < c else "pillo", -1); cara(im, "marang", 12, 54, t, None, "susto" if t < c else "pillo", 1 if t < c else 0); mesa_w(im); s = capa(214, 50); d = lapiz(s); d.rectangle((1, 1, 212, 48), fill=C["cream"], outline=C["ink"]); texto(s, 12, 10, "PEREIRA", 16, "navy", None); texto(s, 140, 10, "LIMA", 16, "navy", None)
    if t > j: k = sale(t - j, .3); d.line((136, 19, 136 + 70 * k, 15), fill=C["red"], width=4)
    if t > j + .35: texto(s, 110, 30, "JUNIOR", 16, "red", None)
    pega(im, gira(s, -2), 84, 122); dice(im, 156, 26, ["¿NO SERÁ", "JUNIOR?"], 80) if b < t < c else None; dice(im, 118, 26, ["PUES SÍ."] if t < cuando(73, "Sería") - .1 else ["PUES SÍ.", "SERÍA."], 12) if t > c else None; return im


son(cuando(73, "preguntó"), "pop"); son(cuando(73, "«Pereira") - .05, "tacha"); son(cuando(73, "«Pereira") + .3, "pluma", 1.2); son(cuando(73, "Pues"), "pop"); son(cuando(73, "Sería"), "brillo", .7)


def s_yaexisten(t):
    b, c = cuando(74, "Marang") - .1, cuando(74, "eran para") - .1; im = giro(t, "navy", "dusk", 4)
    if t < b:
        [pega(im, gira(nota("1-B 04512", tono=("peach", "gold")[k] if 0 else "peach"), (3, -3)[k]), (6, 128)[k], (16, 56)[k] + 180 * (1 - sale(t - ini(74) - k * .4, .3))) for k in range(2)]; cara(im, "waterlow", 262, 82, t, None, "susto", -1); d = lapiz(im)
        if t > cuando(74, "ya existían") - .1: sella(im, "REPETIDO", t, cuando(74, "ya existían") - .05, 142, 90, "red", 8, 24)
        return im
    cara(im, "marang", 28, 82, t, None, "pillo", 1 if t < c else 0, guino=t > fin(74) - .5); dice(im, 134, 112, ["NO PASA NADA."], 14) if t < c else dice(im, 134, 112, ["SON PARA ANGOLA."], 14)
    pega(im, reduce(mapa_africa().crop((112, 8, 364, 208)), 126, 100), 240, 6) if t > c else [pega(im, gira(NOTA2(), (4, -4)[k] + 2 * math.sin(t * 3)), 210 + k * 50, 12 + k * 40) for k in range(2)]; return im


son(ini(74), "papel"); son(ini(74) + .4, "papel"); son(cuando(74, "ya existían") - .05, "sello", 1.2); son(cuando(74, "Marang"), "zas", .7); son(cuando(74, "eran para"), "pop", 1.2)


def s_baules(t):
    b = cuando(75, "A veces") - .1; K = ("brown", "wine", "pine", "navy", "brown", "wine", "slate")
    if t < b:
        im = pared("wine", "mag").copy()
        for k in range(7): X = (66, 150, 234, 318, 108, 192, 276)[k]; Y = 118 if k < 4 else 62; cae(im, baul(K[k]), t, ini(75) + .1 + k * .22, X, Y, .45)
        if t > cuando(75, "con buenas") - .1: pega(im, amplia(candado(), 2), 316, 40 + 4 * math.sin(t * 5)); [destello(im, x, y, t + x) for x, y in ((66, 150), (234, 150), (340, 50))]
        entra(im, placa("7 BAÚLES", "ink", "gold", t=16), t, cuando(75, "siete") + .5, 128, 24, 0, -50); return im
    im = consigna().copy(); [pega(im, baul(K[k]), 6 + k * 74 + (k > 1) * 78, 90) for k in range(4)]; pega(im, reduce(retrato("revisor", 0, parpadeo(t), 0, "normal"), 84, 98), 150, 54); mostrador(im, 152); x = -60 + 150 * cl((t - b) / 1.4); pega(im, anda("marang", t, 8) if t < b + 1.4 else figura("marang", "senala", 0, False, 5), x, 106); pega(im, baul(K[4]), x + 46, 92 if t > b + 1.4 else 118); return im


[son(ini(75) + .35 + k * .22, "golpe", .7) for k in range(7)]; son(cuando(75, "con buenas"), "cerrojo", 1.2); [son(cuando(75, "A veces") + k * .25, "paso") for k in range(6)]; son(cuando(75, "A veces") + 1.4, "golpe", .7); son(cuando(75, "en la consigna") + .3, "campana", .5)


def s_ticket(t):
    b = cuando(76, "A él") - .1; im = giro(t, "green", "pine", 5); c = capa(190, 92); d = lapiz(c); d.rectangle((1, 1, 188, 90), fill=C["gold"], outline=C["ink"]); [d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=C["pine"]) for x in (0, 189) for y in (22, 46, 70)]; d.rectangle((12, 8, 177, 83), outline=C["brown"], width=2); texto(c, 95, 16, "CONSIGNA", 8, "brown", None, True); texto(c, 95, 32, "18", 24, "wine", None, True); texto(c, 95, 64, "PENIQUES", 16, "ink", None, True)
    if t < b: pega(im, baul("brown", True), 40, 100); pega(im, baul("wine", True), 156, 108); pega(im, baul("navy", True), 272, 102); cae(im, gira(c, -6), t, cuando(76, "por dieciocho") - .3, 192, 6, .45); entra(im, placa("UNA FORTUNA", "ink", "gold", t=16), t, ini(76), 104, 60, 0, -80) if t < cuando(76, "por dieciocho") - .3 else None; return im
    pega(im, gira(c, -4), 176, 30); a = 4 * abs(math.sin(t * 13)); cara(im, "marang", 34, 82 - a, t, 76 if 0 else None, "pillo", 0, ojos=True); [texto(im, 24 + k * 60, 54 + (k % 2) * 14 - 5 * abs(math.sin(t * 9 + k)), "JA", 16, "cream", sombra="ink") for k in range(3)]; return im


son(ini(76), "moneda", .8); son(cuando(76, "por dieciocho") + .1, "golpe"); son(cuando(76, "por dieciocho") + .3, "moneda"); [son(cuando(76, "A él") + k * .25, "pop", .8) for k in range(5)]


def s_factura(t):
    q = t - ini(77); k = cl(q / 2.2); im = pared("dusk", "ink").copy(); s = hoja_letras((("7 BAÚLES", "ink"), ("CON CERRADURA", "ink"), None, ("PENDIENTE", "wine"), None), 156, 150, "FACTURA", "ink"); s = tinte(s, "tan", round(k * 5) / 5 * .6); a = 6 * math.sin(t * 1.6) * (1 - k * .4); g = gira(s, a); pega(im, g, 192 - g.width // 2, 10 + 78 - g.height // 2 + 4); d = lapiz(im); d.ellipse((188, 8, 198, 18), fill=C["red"], outline=C["ink"]); telaranas(im, 116, 12, 60 * k, 1, 1); telaranas(im, 268, 12, 46 * k, -1, 1); sella(im, "SIN PAGAR", t, cuando(77, "sin pagar") - .05, 196, 120, "red", 10, 24); return im


son(ini(77), "papel"); [son(ini(77) + k * .3, "tic", .9) for k in range(6)]; son(cuando(77, "sin pagar") - .05, "sello", 1.4)
P += [(70, 0, s_segundo), (71, 0, s_numeros), (72, 0, s_fallo4), (73, 0, s_junior), (74, 0, s_yaexisten), (75, 0, s_baules), (76, 0, s_ticket), (77, 0, s_factura)]


# ============ 11. CUATRO PAREJAS ============
@lru_cache(None)
def divisa(k):
    c = capa(40, 24); d = lapiz(c); a, b, s = (("mint", "pine", "$"), ("ice", "navy", "£"), ("blush", "wine", "F"))[k % 3]; d.rectangle((1, 1, 38, 22), fill=C[a]); d.rectangle((4, 4, 35, 19), outline=C[b]); texto(c, 20, 8, s, 8, b, None, True); return contorno(c)


def s_oporto(t):
    b, c = cuando(78, "En Oporto") - .1, cuando(78, "Compra") - .1
    if t < b: im = oporto(t, "gris"); cae(im, amplia(calendario("DIC", "1925", 74), 1), t, ini(78) + .1, 154, 62, .5); return im
    im = taquilla("CASA DE CAMBIO", "sand", "tan", "choco", "pine").copy(); cara(im, "vecino", 132, 40, t, None, "pillo", (0, 1)[int(t * 2) % 2] if t > c else 0) if 0 else cara(im, "consulb", 132, 40, t, None, "pillo", (-1, 1)[int(t * 2) % 2] if t > c else 0); mostrador(im)
    if t < c: q = cl((t - b) / 1.4); [im := catalejo(im, 60 + 132 * sale(q, 1.0), 92, 66)]; return im
    q = t - c; n = min(18, int(q * 9)); [pega(im, divisa(k), 14 + (k % 3) * 28 + (k // 9) * 258 - (k // 9) * 0, 142 - (k % 9 // 3) * 0 - (k // 3 % 3) * 20) for k in range(n)]
    for k in range(4): u = (q * 1.1 + k / 4) % 1; pega(im, gira(divisa(k), int(u * 6) * 15), (k % 2) * W + (170 - (k % 2) * W) * u, 20 + 100 * u)
    entra(im, placa("COMPRA TODO", "white", "red"), t, c + .2, 146, 172, 0, 40); return im


son(ini(78) + .3, "golpe", .7); son(cuando(78, "En Oporto"), "zas", .6); son(cuando(78, "alguien"), "bip"); [son(cuando(78, "Compra") + k * .2, "papel", .8) for k in range(10)]; son(cuando(78, "Compra") + .2, "pop")


def s_nuevos(t): im = giro(t, "gold", "orange", 6); q = t - ini(79); [pega(im, gira(nota(f"1-B 0{4512 + k * 7}"), (-14, 0, 14)[k] * sale(q, .4)), (20, 116, 212)[k] - (0, 0, 0)[k], (34, 20, 34)[k] + 20) for k in (0, 2, 1)]; [destello(im, x, y, t * 1.4 + x) for x, y in ((40, 50), (124, 40), (260, 46), (340, 80), (196, 130), (88, 140))]; entra(im, placa("RECIÉN HECHOS", "ink", "gold"), t, cuando(79, "nuevos") - .1, 138, 150, 0, 60); return im


son(ini(79), "papel", 1.2); son(cuando(79, "nuevos"), "brillo", 1.2)


def s_registran(t):
    b = cuando(80, "registran") - .1; im = banco_pt("gris", "ANGOLA E METRÓPOLE").copy(); d = lapiz(im); ab = sale(t - b - .15, .25) if t > b else 0
    if ab: d.rectangle((173, 106, 211, 175), fill=C["ink"]); [d.polygon([(x, 104), (x + s * 14 * ab, 98), (x + s * 14 * ab, 182), (x, 176)], fill=C["choco"], outline=C["ink"]) for x, s in ((173, -1), (211, 1))]
    for k in range(3): x = -60 - k * 34 + 250 * cl((t - ini(80)) / 1.7) + k * 6; x = min(x, 150 - k * 36); pega(im, anda("policia5", t + k * .1, 10) if x < 150 - k * 36 else figura("policia5", "senala", 0, False, 6), x, 112)
    cae(im, calendario("DIC", "5", 60, 24), t, ini(80) + .1, 308, 84, .5); [pega(im, gira(notita(), (k * 50 + int((t - b) * 200)) % 360), 180 + (k - 3) * 40 * (t - b) * 1.2, 120 - 90 * (t - b) + 90 * (t - b) ** 2 + k * 4) for k in range(7)] if b + .2 < t else None; return tiembla(im, t, b + .15)


[son(ini(80) + k * .14, "paso", 1.0) for k in range(11)]; son(cuando(80, "registran") + .1, "golpe", 1.5); son(cuando(80, "registran") + .3, "papel"); son(ini(80) + .3, "silbato", .5)


@lru_cache(None)
def reguero(n):
    """n billetes tirados por la mesa, cada uno para un lado."""
    r = random.Random(21); im = escritorio(False).copy(); [pega(im, gira(reduce(nota(f"1-B 0{r.randint(1000, 9999)}"), 92, 48), r.randrange(0, 360, 15)), r.randint(-30, 320), r.randint(-20, 140)) for _ in range(n)]; return im


def s_desorden(t):
    b = cuando(81, "desordenados") - .1; im = reguero(min(46, int((t - ini(81)) * 20))).copy()
    if t < b: rotulin(im, 192, 78, 150, "BILLETES", miles(4000 * cl((t - ini(81)) / 1.4)), "gold", 24); return im
    cara(im, "reis", 236, 82, t, None, "pillo", -1); dice(im, 60, 52, ["ASÍ NO LLAMAN", "LA ATENCIÓN."], 150) if t > cuando(81, "para no") - .1 else None; [pega(im, gira(notita(), int(t * 9 + k) * 45), 130 + 50 * math.sin(t * 6 + k * 2), 130 + 20 * math.cos(t * 7 + k * 2)) for k in range(4)]; return im


[son(ini(81) + k * .1, "papel", .5) for k in range(18)]; son(cuando(81, "desordenados"), "zas", .7); son(cuando(81, "para no"), "pop")


def s_llama(t):
    q = t - ini(82); z = 1 + min(3, int(cl(q / 1.3) * 3.99)); im = giro(t, "ink", "wine", 5); s = retrato("inspector", 0, False if q > .4 else True, -1 if int(t * 2.4) % 2 else 1, "firme"); s = amplia(s, z); pega(im, s, 192 - 60 * z, 96 - int((58 if z > 1 else 40) * z) + 20); return im


son(ini(82), "bip"); [son(ini(82) + .35 * k, "golpe", .6 + .2 * k) for k in range(4)]


def s_experto(t):
    b, c = cuando(83, "Conclusión") - .1, cuando(83, "son buenos") - .1; im = despacho_r(False).copy(); cara(im, "notario", 30, 82, t, None, "normal" if t < c else "pillo", 1); pega(im, nota(), 188, 60); u = t - ini(83); x = 200 + 60 * (.5 + .5 * math.sin(u * 3.6)); pega(im, amplia(lupa(16), 2), x, 54 + 12 * math.sin(u * 5)) if t < c else sella(im, "BUENOS", t, c, 262, 100, "green", 8, 24); entra(im, placa("EL EXPERTO", "ink", "gold"), t, ini(83) + .1, 46, 60, -140); return tiembla(im, t, c + .1)


[son(ini(83) + .2 + k * .4, "tic", 1.1) for k in range(5)]; son(cuando(83, "son buenos") - .1, "sello", 1.5)


def s_delito(t):
    b = cuando(84, "y el delito") - .1; c = cuando(84, "tener") - .1
    if t < b: im = celda().copy(); [cara(im, q, 4 + k * 126, 82, t, None, ("susto", "firme", "pena")[k], (1, 0, -1)[k]) for k, q in enumerate(("consulb", "consula", "bandeira"))]; rejas(im, rebote(t - ini(84) - .2, .5), 40); return im
    im = pared("navy", "dusk").copy(); pega(im, hoja_letras((("DELITO:", "slate"), None, None, None), 200, 120, "ATESTADO", "ink"), 20, 22 + 160 * (1 - sale(t - b, .3))); cara(im, "policia5", 246, 82, t, None, "firme" if t < c else "normal", -1); sella(im, "TENER DINERO", t, c, 120, 102, "red", 0, 16); return im


son(ini(84) + .45, "cerrojo", 1.3); son(cuando(84, "y el delito"), "papel"); [son(cuando(84, "tener") + k * .12, "tecla") for k in range(2)]; son(cuando(84, "tener") - .1, "sello", 1.3)


def s_inspector(t):
    b, c = cuando(85, "Campos") - .1, cuando(85, "Ordenar") - .1
    if t < c: im = giro(t, "blue", "navy", 5); pega(im, silueta(retrato("inspector"), "ink") if t < b else retrato("inspector", 0, parpadeo(t), 1 if int(t) % 2 else 0, "firme"), 40, 82); entra(im, placa("CAMPOS E SÁ", "ink", "gold", t=16), t, b, 172, 90, 220); entra(im, placa("INSPECTOR", "ink", "cream"), t, b + .15, 172, 116, 220); dice(im, 160, 34, ["¿Y SI LOS", "ORDENO?"], 16) if t > cuando(85, "lo que no") - .1 else None; return im
    im = escritorio(False).copy(); r = random.Random(3); q = t - c
    for k in range(20): x, y = 8 + (k % 5) * 75, 8 + (k // 5) * 42; x0, y0, a = r.randint(-20, 320), r.randint(-20, 150), r.randrange(0, 360, 15); u = sale(q - .2 - k * .05, .35); s = reduce(nota(f"1-B 0{4501 + k}"), 70, 37); pega(im, gira(s, int(a * (1 - u) / 15) * 15) if u < 1 else s, x0 + (x - x0) * u, y0 + (y - y0) * u)
    return im


son(cuando(85, "Campos"), "zas"); son(cuando(85, "lo que no"), "pop"); [son(cuando(85, "Ordenar") + .1 + k * .07, "papel", .7) for k in range(20)]; son(fin(85) - .1, "brillo", .7)
NUMS = ("04512", "11087", "20933", "31406")


@lru_cache(None)
def naipe(n=None, w=86, h=74, marca_=False):
    """Carta de las parejas: dorso o billete con su número."""
    c = capa(w + 2, h + 2); d = lapiz(c)
    if n is None: d.rounded_rectangle((1, 1, w, h), 5, fill=C["navy"]); d.rounded_rectangle((5, 5, w - 4, h - 4), 3, outline=C["sky"], width=2); texto(c, w // 2 + 1, h // 2 - 7, "?", 16, "gold", None, True)
    else: d.rounded_rectangle((1, 1, w, h), 5, fill=C["cream"]); s = reduce(nota(), 74, 38); pega(c, s, 7, 6); d = lapiz(c); d.rectangle((6, 48, w - 5, h - 6), fill=C["gold" if marca_ else "ice"]); texto(c, w // 2 + 1, 54, NUMS[n], 16, "wine", None, True)
    return contorno(c)


def volteo(im, x, y, n, t, t0, marca_=False):
    q = (t - t0) / .28; k = abs(math.cos(cl(q) * math.pi)); s = naipe(n, marca_=marca_) if q > .5 else naipe(); w = max(3, int(s.width * k)); pega(im, s.resize((w, s.height), Image.NEAREST) if k < 1 else s, x + (s.width - w) // 2, y)


T86 = [cuando(86, "cuatro parejas") - .1 + k * .16 for k in range(4)]; T87 = [cuando(87, "cuatro") - .1 + k * .16 for k in range(4)]


def s_parejas(t):
    im = giro(t, "green", "pine", 3) if 0 else tinte(escritorio(False), "pine", .35); d = lapiz(im); e = ini(86); m = cuando(87, "con el mismo") - .1
    for k in range(4): x = 10 + k * 93; q = sale(t - e - k * .06, .3); volteo(im, x, 10 - 100 * (1 - q), k, t, T86[k], t > m + k * .12); volteo(im, x, 96 + 130 * (1 - q), k, t, T87[k], t > m + k * .12)
    if t > m: d = lapiz(im); [d.rounded_rectangle((7 + k * 93, 7, 100 + k * 93, 175), 7, outline=C["red" if t < fin(87) + .2 or int(t * 4) % 2 else "gold"], width=3) for k in range(4) if t > m + k * .12]
    return im


[son(ini(86) + k * .06, "papel") for k in range(5)]; [son(a + .1, "pop", 1.1) for a in T86]; [son(a + .1, "pop", 1.2) for a in T87]; [son(cuando(87, "con el mismo") - .1 + k * .12, "bip", 1.0) for k in range(4)]; son(fin(87) + .25, "canon", .9)


def s_malo(t):
    b = cuando(88, "Que ya") - .1; im = Image.new("RGBA", (W, H), C["ink"]); im = luz(tinte(escritorio(False), "ink", .3), 192, 90, 190, "ink", 60); q = t - ini(88)
    for k in range(2):
        x = (22, 212)[k] + (1, -1)[k] * 6 * sale(q - .4, .6); s = nota().copy(); d = lapiz(s); pega(im, gira(s, (2, -2)[k] * math.sin(t * 1.3)), x, 44 + 2 * math.sin(t * 1.6 + k * 2))
    if t > b: dice(im, 72, 14, ["¿...?"], 14); dice(im, 262, 14, ["¿...?"], 30) if t > b + .5 else None; d = lapiz(im); [d.rounded_rectangle((x, 102, x + 98, 122), 6, outline=C["gold"], width=2) for x in (74, 256)] if int(t * 3) % 2 else None
    return im


son(cuando(88, "Que ya"), "pop", .6); son(cuando(88, "Que ya") + .5, "pop", .6); [son(ini(88) + .4 + k * .7, "tic", 1.0) for k in range(5)]
P += [(78, 0, s_oporto), (79, 0, s_nuevos), (80, 0, s_registran), (81, 0, s_desorden), (82, 0, s_llama), (83, 0, s_experto), (84, 0, s_delito), (85, 0, s_inspector), (86, 0, s_parejas), (88, 0, s_malo)]


# ============ 12. SMITH, COOPER Y JONES ============
def s_todos(t):
    b = cuando(89, "Así que") - .1; c = cuando(89, "Había") - .1
    if t < b: im = escritorio(False).copy(); u = int(t * 5) % 2; [pega(im, nota(), (24, 208)[k], 40 + 4 * math.sin(t * 5 + k * 3)) for k in range(2)]; d = lapiz(im); [texto(im, 192, 60 - 5 * abs(math.sin(t * 5)), "?", 32, "gold", centro=True, sombra="wine")]; pega(im, reduce(retrato("goberna", 0, parpadeo(t), (-1, 1)[u], "susto"), 84, 98), 150, 118); return im
    if t < c:
        im = taquilla("SE CAMBIAN BILLETES", "sand", "tan", "choco", "wine").copy(); cara(im, "empleado", 132, 40, t, None, "susto", -1); mostrador(im); q = t - b
        for k in range(6): x = 96 - k * 30 - 0 * q; pega(im, figura(("m1", "m4", "m2", "m3", "m5", "m1")[k], "anda", int(t * 8 + k) % 4), x - 26 + (q * 30) % 30, 108)
        [pega(im, notita(tono=("peach", "mint")[k % 2]), 120 + 190 * ((q * .8 + k / 5) % 1), 134 - 24 * math.sin(((q * .8 + k / 5) % 1) * math.pi)) for k in range(5)]; return im
    im = giro(t, "green", "pine", 4); montana(im, 192, 176, 5); rotulin(im, 192, 14, 230, "EL BANCO HABÍA EMITIDO", miles(600000 * cl((t - c) / 1.0)), "mint", 24); return im


son(ini(89), "bip", .7); son(cuando(89, "Así que"), "campana", .5); [son(cuando(89, "Así que") + .1 + k * .22, "papel", .8) for k in range(8)]; [son(cuando(89, "Había") + k * .1, "bip", .5) for k in range(10)]


def s_devuelven(t):
    q = t - ini(90); im = giro(t, "red", "wine", 5); k = cl(q / 1.8); f = 5 + int(3 * k); montana(im, 192, 176, f if f < 8 else 7); [pega(im, gira(notita(), (k_ * 50 + int(q * 300)) % 360), (k_ * 67) % W, (k_ * 41 + q * 150) % 190 - 20) for k_ in range(12)]; rotulin(im, 192, 14, 230, "LE DEVOLVIERON", miles(600000 + 195556 * k), "red" if k == 1 and int(t * 6) % 2 else "gold", 24); return tiembla(im, t, ini(90) + 1.8)


[son(ini(90) + k * .09, "bip", .6) for k in range(20)]; son(ini(90) + 1.8, "canon", .8)


def s_triple(t):
    b, c = cuando(91, "eran de otro") - .1, cuando(91, "que no tenía") - .1; im = giro(t, "dusk", "navy", 4); q = t - ini(91)
    if t < b:
        for k in range(3): x = 6 + k * 126; pega(im, reduce(nota(mal=k == 2), 122, 64), x, 60 + 150 * (1 - sale(q - .1 - k * .35, .3)))
        rotulin(im, 192, 8, 150, "POR TRIPLICADO", "77", "gold", 16); d = lapiz(im); d.rounded_rectangle((254, 56, 380, 128), 6, outline=C["red"], width=3) if t > cuando(91, "por triplicado") and int(t * 5) % 2 else None; return im
    pega(im, gira(nota(mal=True, k=2), 3), 34, 6); cara(im, "vecino" if False else "consula", 236, 82, t, None, "pillo", -1); entra(im, placa("EL FALSIFICADOR NORMAL", "ink", "gold"), t, cuando(91, "uno normal") - .1, 22, 150, -220); dice(im, 150, 60, ["YO SOLO", "PASABA."], 90) if t > c else None; return im


[son(ini(91) + .1 + k * .35, "papel") for k in range(3)]; son(cuando(91, "por triplicado"), "bip", 1.1); son(cuando(91, "eran de otro"), "zas", .8); son(cuando(91, "uno normal"), "pop"); son(cuando(91, "que no tenía"), "pop")


def s_barco(t):
    b, c = cuando(92, "Le avisaron") - .1, cuando(92, "Dijo") - .1
    if t < b: im = mapa_africa().copy(); k = cl((t - ini(92)) / (b - ini(92))) * .8; x, y = ruta(im, [AF(12.5, -9), AF(2, -6), AF(-14, 2), AF(-21, 15), AF(-17, 30), AF(-9.3, 38.7)], k); pega(im, reduce(barco(200), 60, 25).transpose(Image.FLIP_LEFT_RIGHT) if 0 else reduce(barco(200), 60, 25), x - 30, y - 22 + math.sin(t * 5)); texto(im, 108, 34, "LISBOA", 8, "wine", "cream"); texto(im, 232, 154, "ANGOLA", 8, "pine", "cream"); return im
    im = cubierta(t, "ocaso"); y = 1.5 * math.sin(t * 1.3)
    if t < c:
        cara(im, "reis", 132, 82 + y, t, None, "susto" if t < b + .9 else "firme", -1 if t < b + .9 else 1); pega(im, telegrama5(("HUYA",), "AMIGO", 112, 62) if 0 else gira(hoja_letras((("¡HUYE!", "red"),), 88, 56, "AVISO", "ink", 8), -5), 26, 60 - 100 * (1 - rebote(t - b, .4))); u = sale(t - b - .6, .4) - sale(t - cuando(92, "huir") + .1, .35); pega(im, amplia(salvavidas(), 1), 390 - 118 * u, 66); cruz(im, 296, 92, 20, 7) if cuando(92, "no quiso") - .1 < t < cuando(92, "huir") - .05 else None; return im
    cara(im, "reis", 60, 82 + y, t, None, "pillo", 0); dice(im, 164, 62, ["ME LO ENCARGÓ", "EL BANCO."], 14, t=8); pega(im, gaviota_(int(t * 5) % 2), 300 - 14 * (t - c), 30 + 5 * math.sin(t * 2)); return im


@lru_cache(None)
def gaviota_(p): c = capa(34, 18); d = lapiz(c); d.line([(1, 12 - p * 6), (10, 5 + p * 4), (17, 10), (24, 5 + p * 4), (32, 12 - p * 6)], fill=C["white"], width=3); return contorno(c)


son(ini(92), "sirena", .3); son(ini(92) + .3, "ola", .8); son(cuando(92, "Le avisaron"), "papel"); son(cuando(92, "no quiso"), "tacha"); son(cuando(92, "huir"), "zas", .7); son(cuando(92, "huir") + .5, "chapuzon", .7); son(cuando(92, "Dijo"), "gaviota", .6); son(cuando(92, "que se lo"), "pop")


def s_gobernador(t):
    b, c = cuando(93, "que un juez") - .1, cuando(93, "Unas horas") - .1; im = pared("navy", "dusk").copy()
    if t < b: cara(im, "reis", 20, 82, t, None, "pillo", 1); pega(im, retrato("notario", 0, parpadeo(t), -1, "susto"), 240, 82 - 3 * abs(math.sin(t * 5))); dice(im, 100, 34, ["DE VERDAD", "SE LO DIGO."], 14); dice(im, 222, 50, ["¡CLARO!"], 40) if t > cuando(93, "tan bien") else None; return im
    if t < c: im = giro(t, "blue", "navy", 5); cara(im, "goberna", 132, 58, t, None, "susto", 0); [pega(im, retrato("policia5", 0, parpadeo(t, k), (1, -1)[k], "firme"), (4, 260)[k], 82) for k in range(2)]; s = esposas(); pega(im, s, 192 - s.width // 2, 152 + 70 * (1 - rebote(t - b - .2, .35))); return im
    im = celda().copy(); cara(im, "goberna", 60, 82, t, None, "pena", 1); rejas(im, 1, 40); s = reloj(38, 9 + (t - c) * 3.4); pega(im, s, 262, 46); return im


son(ini(93), "pop"); son(cuando(93, "tan bien"), "pop", .8); son(cuando(93, "que un juez"), "maza", 1.1); son(cuando(93, "que un juez") + .3, "cerrojo", 1.2); [son(cuando(93, "Unas horas") + k * .2, "tic", 1.2) for k in range(6)]


def s_explica(t):
    im = lisboa(t, "gris", 150); q = t - ini(94); x = -50 + 150 * cl(q / 1.4); pega(im, anda("waterviaje", t, 8) if q < 1.4 else figura("waterviaje", "pie", 0), x, 116); s = reduce(maleta(), 26, 22); pega(im, s, x + 34, 160); dice(im, 128, 72, ["VERÁN,", "TIENE GRACIA..."], 14) if t > cuando(94, "a dar") - .1 else None; [pega(im, figura(k, "pie", 0, True), x_, 116) for k, x_ in (("policia5", 270), ("inspector", 306))]; return lluvia(im, t, 50) or im


[son(ini(94) + k * .24, "paso") for k in range(6)]; son(cuando(94, "a dar"), "pop"); son(ini(94), "lluvia", .3)


@lru_cache(None)
def bigotazo(k):
    c = capa(60, 26); d = lapiz(c); q = ("ink", "orange", "white")[k]
    if k == 0: d.polygon([(30, 8), (14, 4), (2, 14), (16, 20), (30, 14), (44, 20), (58, 14), (46, 4)], fill=C[q])
    elif k == 1: d.rectangle((10, 6, 50, 18), fill=C[q]); [d.line((x, 6, x, 20), fill=C["brown"]) for x in range(12, 50, 5)]
    else: d.arc((2, -6, 30, 18), 20, 180, fill=C[q], width=6); d.arc((30, -6, 58, 18), 0, 160, fill=C[q], width=6)
    return contorno(c)


def s_smith(t):
    b = cuando(95, "Smith") - .1; T = (b, cuando(95, "Cooper") - .1, cuando(95, "Jones") - .1)
    if t < cuando(95, "que los de") - .1:
        im = lisboa(t, "gris", 150, False); [pega(im, figura(("m1", "m3", "m4", "m2")[k], "viva", 0, k > 1, int(t * 6 + k) % 2 * 3), 10 + k * 30 + (k > 1) * 230, 116) for k in range(4)]; [pega(im, figura(q, "pie", 0), 140 + k * 34, 116) for k, q in enumerate(("ing1", "waterviaje", "ing2"))]; [pega(im, reduce(gira(limon(1), int(t * 8 + k) * 45), 12, 10), 70 + ((t * 120 + k * 60) % 110), 90 - 24 * math.sin(((t * 120 + k * 60) % 110) / 110 * math.pi)) for k in range(3)]; dice(im, 20, 84, ["¡FUERA!"], 14); return im
    im = vagon(t); y = 1.5 * math.sin(t * 9)
    for k, q in enumerate(("consula", "waterlow", "consulb")):
        x = 6 + k * 126; cara(im, q, x, 72 + y * (1 + k * .2), t, None, "normal", (1, 0, -1)[k] if int(t * 2) % 2 else (0, 1, 0)[k]); s = bigotazo(k); c = 3 if t > fin(95) - .2 and k == 1 else 0; pega(im, gira(s, 8 * c), x + 32, 72 + 73 + y + c * 3); entra(im, placa(("SMITH", "COOPER", "JONES")[k], "ink", "gold", t=16), t, T[k], x + (20, 12, 20)[k], 28, 0, -70)
    return im


son(ini(95), "viva", .6); [son(ini(95) + .3 + k * .4, "golpe", .4) for k in range(4)]; son(cuando(95, "que los de"), "tren", .8); [son(cuando(95, w), "pop", 1.1) for w in ("Smith", "Cooper", "Jones")]


def s_autenticos(t):
    b = cuando(96, "Los nombres") - .1; im = giro(t, "slate", "coal", 4); pega(im, nota(), 20, 24); visto(im, 158, 100, 18, 8) if t > cuando(96, "auténticos") - .1 else None; texto(im, 96, 120, "BILLETES", 16, "white", centro=True, sombra="ink")
    if t > b: s = ficha((("JOHN SMITH", "ink", 8), ("JOHN COOPER", "ink", 8), ("JOHN JONES", "ink", 8)), 144, 78, None, "wine", "PASAJEROS") if 0 else hoja_letras((("SMITH", "ink"), ("COOPER", "ink"), ("JONES", "ink")), 140, 80, "PASAJEROS", "wine", 8); pega(im, s, 218, 24 - 110 * (1 - rebote(t - b, .4))); texto(im, 290, 120, "NOMBRES", 16, "white", centro=True, sombra="ink"); cruz(im, 336, 86, 17, 7) if t > cuando(96, "no.") - .1 else None
    return im


son(cuando(96, "auténticos"), "brillo"); son(cuando(96, "Los nombres"), "papel"); son(cuando(96, "no.") - .05, "tacha", 1.3)


def s_juicio(t):
    b, c = cuando(97, "Allí") - .1, cuando(97, "Le cayeron") - .1; im = tribunal().copy()
    [cara(im, JUEZ(k), 6 + k * 126, 8 if 0 else 22, t, None, "firme" if t < b + .8 or k != 1 else "susto", (1, 0, -1)[k]) for k in range(3)] if t < c else None
    if t < c:
        d = lapiz(im); d.rectangle((0, 116, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 112, W, 118), fill=C["tan"], outline=C["ink"]); cae(im, calendario("LISBOA", "1930", 74), t, ini(97) + .2, 330, 118, .4) if t < b else None; pega(im, amplia(figura("reis", "pie" if t < b else "viva", 0, False, 0), 1), 164, 122); dice(im, 206, 118, ["FUI YO. TODO."], 12) if t > cuando(97, "lo confesó") - .1 else None; return im
    im = celda().copy(); cara(im, "reis", 60, 82, t, None, "firme", 0); rejas(im, rebote(t - c, .45), 40); rotulin(im, 292, 60, 140, "CONDENA", "20 AÑOS", "gold", 16); return im


son(ini(97), "maza"); son(ini(97) + .4, "golpe", .6); son(cuando(97, "lo confesó"), "pop"); son(cuando(97, "por sorpresa"), "brillo", .5); son(cuando(97, "Le cayeron") + .25, "cerrojo", 1.5)


def s_murio(t):
    im = pared("navy", "ink").copy(); d = lapiz(im); q = t - ini(98); d.rectangle((96, 118, 288, 128), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 128, x + 8, 186), fill=C["choco"], outline=C["ink"]) for x in (106, 270)]; pega(im, calendario("LISBOA", "1955", 74), 118, 62); u = q - .7; g = max(0, 1 - u / 1.8)
    if u > 0: s = moneda(9, math.cos(u * 14) if g > 0 else .9); pega(im, s, 226 - s.width // 2, 118 - s.height - 26 * abs(math.sin(u * 5)) * g)
    im = luz(im, 192, 90, 150 - 30 * cl((q - 2) / 2), "ink", 60); return im


son(ini(98) + .8, "moneda", .9); son(ini(98) + 1.35, "moneda", .5); son(ini(98) + 2.0, "moneda", .3)


def s_solo(t):
    b, c = cuando(99, "El golpe") - .1, cuando(99, "es verdad") - .1
    if t < b: im = tinte(estantes().crop((180, 0, 180 + W, H)), "ink", .35); s = amplia(libro(["ÉL SOLO", "HUNDIÓ", "UN PAÍS"], "wine", 92, 82), 2); pega(im, s, 100, 8 + 190 * (1 - sale(t - ini(99) - .1, .35))); presentador(im, 270, 100, t, 99, "normal", -1) if t > cuando(99, "y trajo") - .1 else None; return im
    im = giro(t, "slate", "coal", 4); M6 = ("DIC", "ENE", "FEB", "MAR", "ABR", "MAY"); n = min(6, 1 + int((t - b) / .28))
    for k in range(n): pega(im, calendario(M6[k], "25" if k == 0 else "26", 56, 16), 8 + k * 63, 40)
    d = lapiz(im); k = cl((t - b) / 1.8); d.line((36, 112, 36 + 312 * k, 112), fill=C["gold"], width=4); [d.ellipse((x - 5, 107, x + 5, 117), fill=C["gold"], outline=C["ink"]) for x in (36,)]; texto(im, 8, 124, "LOS BILLETES", 8, "white") ; texto(im, 280, 124, "EL GOLPE", 8, "white") if k == 1 else None; visto(im, 192, 146, 15, 7) if t > c else None; return im


son(ini(99) + .1, "papel", 1.1); son(cuando(99, "y trajo"), "pop"); [son(cuando(99, "El golpe") + k * .28, "papel", .9) for k in range(6)]; son(cuando(99, "es verdad"), "bip")


def s_porciento(t):
    b, c = cuando(100, "al uno") - .1, cuando(100, "El escándalo") - .1; im = pizarra().copy(); d = lapiz(im); q = t - ini(100)
    if t < c:
        tiza(im, 100, 14, "LA ECONOMÍA", 8, "cream", True); tiza(im, 280, 14, "SUS BILLETES", 8, "gold", True); h = 126 * sale(q, .5); d.rectangle((50, 160 - h, 150, 160), fill=C["sky"], outline=C["cream"]); d.rectangle((230, 158, 330, 160), fill=C["gold"]); d.line((20, 161, 364, 161), fill=C["cream"], width=2)
        if t > b: tiza(im, 281, 108, "0,88 %", 16, "gold", True); flecha(im, 280, 130, 280, 150 + 3 * math.sin(t * 6), "gold", 4)
        return im
    im = giro(t, "red", "wine", 6); r = random.Random(7); [pega(im, gira(periodico([w], 100, 76), g), x, y + 150 * (1 - sale(t - c - k * .12, .3))) for k, (w, x, y, g) in enumerate((("ESCÁNDALO", 16, 30, 6), ("BILLETES", 262, 26, -7), ("ESCÁNDALO", 140, 60, 2)))]; return im


son(ini(100), "tecla", 1.5); son(cuando(100, "al uno"), "bip"); son(cuando(100, "al uno") + .1, "tecla", 1.5); [son(cuando(100, "El escándalo") + k * .12, "papel") for k in range(3)]


@lru_cache(None)
def templo():
    c = capa(170, 120); d = lapiz(c); d.polygon([(4, 40), (85, 4), (166, 40)], fill=C["cream"]); d.polygon([(26, 36), (85, 11), (144, 36)], fill=C["sand"]); d.rectangle((4, 40, 166, 54), fill=C["white"]); texto(c, 86, 43, "LA REPÚBLICA", 8, "wine", None, True)
    for k, x in enumerate((14, 50, 104, 140)):
        if k == 3: d.polygon([(x, 54), (x + 16, 54), (x + 13, 74), (x + 8, 70), (x + 2, 78)], fill=C["white"]); continue
        d.rectangle((x, 54, x + 16, 108), fill=C["white"]); [d.line((x + q, 56, x + q, 107), fill=C["sand"]) for q in (5, 10)]
    d.rectangle((2, 108, 168, 118), fill=C["sand"]); [d.line(p, fill=C["slate"], width=2) for p in ([(60, 40), (66, 48), (62, 54)], [(120, 26), (112, 32), (118, 40)])]; return contorno(c)


def s_coja(t):
    im = _gris().copy(); d = lapiz(im); d.rectangle((0, 164, W, H), fill=C["slate"], outline=C["ink"]); a = 2.5 * math.sin(t * 2.6); s = gira(templo(), -2 + a); pega(im, s, 192 - s.width // 2, 110 - s.height // 2); d = lapiz(im); x, y = 262, 92 + a * 1.2; d.line((x, y, x + 10, 166), fill=C["brown"], width=6); d.line((x - 10, y, x + 14, y - 3), fill=C["tan"], width=6); d.line((x - 4, y + 34, x + 14, y + 32), fill=C["tan"], width=4); humo(im, 262, 168, (t * .7) % .6); return im


son(ini(101), "golpe", .7); son(ini(101) + .5, "engranaje", .5); son(ini(101) + 1.2, "engranaje", .5)
P += [(89, 0, s_todos), (90, 0, s_devuelven), (91, 0, s_triple), (92, 0, s_barco), (93, 0, s_gobernador), (94, 0, s_explica), (95, 0, s_smith), (96, 0, s_autenticos), (97, 0, s_juicio), (98, 0, s_murio), (99, 0, s_solo), (100, 0, s_porciento), (101, 0, s_coja)]


# ============ 13. ¿CUÁNTO PIERDE UN BANCO? ============
def s_demanda(t):
    b = cuando(102, "El Banco") - .1; im = giro(t, "navy", "dusk", 5)
    if t < b: presentador(im, 132, 82, t, 102, "pillo", 0); [destello(im, x, y, t + x) for x, y in ((110, 60), (274, 70))]; return im
    q = sale(t - b, .4); d = lapiz(im); cara(im, "goberna", 20 - 160 * (1 - q), 82, t, None, "firme", 1); cara(im, "waterlow", 244 + 160 * (1 - q), 82, t, None, "susto", -1); entra(im, placa("EL BANCO", "ink", "gold"), t, b + .2, 42, 56, -160); entra(im, placa("LA IMPRENTA", "ink", "gold"), t, b + .2, 258, 56, 160); texto(im, 192, 66, "VS", 32, "red", centro=True, sombra="cream") if t > b + .35 else None; sella(im, "DEMANDA", t, cuando(102, "demandó") - .05, 192, 122, "red", 6, 16); return tiembla(im, t, cuando(102, "demandó"))


son(ini(102) + .1, "brillo", .8); son(cuando(102, "El Banco"), "zas"); son(cuando(102, "El Banco") + .35, "canon", .7); son(cuando(102, "demandó") - .05, "sello", 1.4)


def s_pide(t):
    b, c = cuando(103, "lo que valían") - .1, cuando(103, "que había tenido") - .1; im = tribunal().copy()
    if t < b: cara(im, "goberna", 30, 82, t, None, "firme", 1); rotulin(im, 262, 50, 206, "PIDE MÁS DE", miles(1000000 * cl((t - ini(103)) / 1.0)) + " £", "gold", 16); montana(im, 262, 180, 3); return im
    im = giro(t, "slate", "coal", 4); q = t - b; pega(im, NOTA2(), 60 - 200 * (1 - sale(q, .3)), 60); pega(im, NOTA2(), 230 + 200 * (1 - sale(t - c, .3)), 60) if t > c else None; texto(im, 107, 122, "ENTRA", 8, "white", centro=True); texto(im, 107, 136, "DE REIS", 8, "red", centro=True); (texto(im, 277, 122, "SALE", 8, "white", centro=True), texto(im, 277, 136, "DEL BANCO", 8, "mint", centro=True)) if t > c else None; flecha(im, 164, 86, 218 + 4 * math.sin(t * 7), 86, "gold", 6) if t > c else None; return im


son(ini(103), "maza", .8); [son(ini(103) + .2 + k * .1, "bip", .5) for k in range(10)]; son(cuando(103, "lo que valían"), "papel"); son(cuando(103, "que había tenido"), "papel"); son(cuando(103, "que había tenido") + .1, "moneda", .7)


@lru_cache(None)
def tintero():
    c = capa(60, 62); d = lapiz(c); d.rectangle((20, 2, 40, 14), fill=C["slate"]); d.polygon([(16, 14), (44, 14), (56, 30), (56, 60), (4, 60), (4, 30)], fill=C["navy"]); d.rectangle((10, 34, 50, 54), fill=C["cream"]); texto(c, 30, 40, "TINTA", 8, "ink", None, True); return contorno(c)


def s_tinta(t):
    b = cuando(104, "Papel") - .1; im = giro(t, "green", "pine", 4)
    if t < b: im = tribunal().copy(); cara(im, "waterlow", 34, 82, t, None, "pillo", 1); dice(im, 142, 42, ["¿Y A TI QUÉ TE CUESTA", "UN BILLETE?"], 14) if t > cuando(104, "¿pero") - .1 else None; pega(im, gira(NOTA2(), 8 * math.sin(t * 3)), 220, 100); return im
    s = capa(80, 100); d = lapiz(s); [d.rectangle((2 + k * 4, 14 - k * 5, 66 + k * 4, 92 - k * 5), fill=C["cream"], outline=C["ink"]) for k in range(3)]; pega(im, s, 66, 40 + 160 * (1 - rebote(t - b, .4))); texto(im, 110, 142, "PAPEL", 16, "white", centro=True)
    if t > cuando(104, "y tinta") - .1: pega(im, tintero(), 240, 66 - 140 * (1 - rebote(t - cuando(104, "y tinta") + .1, .4))); texto(im, 270, 142, "TINTA", 16, "white", centro=True); texto(im, 192, 78, "+", 32, "gold", centro=True, sombra="ink")
    return im


son(cuando(104, "¿pero"), "pop"); son(cuando(104, "Papel"), "papel", 1.2); son(cuando(104, "y tinta"), "golpe", .7); son(cuando(104, "y tinta") + .1, "burbujas", .5)


def s_perdido(t):
    a, b = ini(105), cuando(105, "ocho mil") - .1; im = giro(t, "slate", "coal", 4); k = cl((t - b) / 1.0); v = 1000000 * (1 - k) ** 3 + 8922 if t > b else 1000000; rotulin(im, 192, 56, 260, "HAS PERDIDO", miles(v) + " £", "mint" if k == 1 else "red", 24)
    if k == 1: pega(im, reduce(retrato("goberna", 0, parpadeo(t), 0, "susto"), 90, 105), 147, 111)
    return tiembla(im, t, b + 1.0)


son(ini(105), "zas", .7); [son(cuando(105, "ocho mil") + k * .09, "bip", .6) for k in range(11)]; son(cuando(105, "ocho mil") + 1.0, "caida", 1.0)


def s_piensalo(t):
    q = t - ini(106); im = tinte(taller5(t, 0), "ink", .3); im = luz(im, 192, 100, 190, "ink", 50); d = lapiz(im); d.rectangle((150, 146, W, 152), fill=C["slate"], outline=C["ink"]); [d.ellipse((x, 151, x + 10, 161), fill=C["grey"], outline=C["ink"]) for x in range(172, W, 30)]; [pega(im, NOTA2(), 100 + (q * 130 + k * 100) % 400, 97) for k in range(4)]; pega(im, reduce(prensa(int(t * 12) % 8), 168, 108), 22, 52); texto(im, 260, 34 + 5 * math.sin(t * 3), "?", 48, "gold", centro=True, sombra="wine") if t > cuando(106, "¿Cuánto") - .1 else None; return im


[son(ini(106) + k * .42, "prensa", .8) for k in range(8)]; son(cuando(106, "¿Cuánto"), "bip", .7)
CIFRAS = (("8.922", "mint"), ("300.000", "sky"), ("569.421", "gold"), ("610.392", "red"))


def banca(im, t, k, x, y, w=56, h=65, apaga=False, lor=False, gesto="firme"):
    s = juezp(k, parpadeo(t, k * .7), lor, gesto).crop((14, 20, 106, 124)); s = reduce(s, w, h); pega(im, tinte(s, "ink", .55) if apaga else s, x, y)


def s_nueve(t):
    b, c = cuando(107, "en tres") - .1, cuando(107, "dieron") - .1; im = tribunal().copy(); d = lapiz(im); G = ((0, 1), (1, 3), (4, 5)); X = [12, 84, 126, 168, 0, 0, 0, 0, 0]; q = t - ini(107)
    for k in range(9): x, y = 2 + k * 42, 30 + 0 * k; banca(im, t, k, x, y - 90 * (1 - sale(q - .05 * k, .25)), 44, 52)
    d = lapiz(im); d.rectangle((0, 82, W, 104), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 78, W, 84), fill=C["tan"], outline=C["ink"])
    if t > b:
        for i, (x0, x1, s) in enumerate(((2, 44, "1.º"), (45, 170, "2.º"), (171, 380, "3.º"))): xx = (x0 + x1) // 2; d = lapiz(im); d.rectangle((x0, 86, x1 - 3, 101), fill=C[("wine", "navy", "pine")[i]], outline=C["ink"]); texto(im, xx, 90, s, 8, "white", centro=True)
    if t > c:
        for k, (s, col) in enumerate(CIFRAS):
            a = c + .15 + k * .3
            if t > a: p = placa(s + " £", "ink", col); pega(im, p, 50 + k * 94 - p.width // 2, 128 - 50 * 0 + 60 * (1 - rebote(t - a, .35)) + (3 if k % 2 else -3) * math.sin(t * 4))
    return im


son(ini(107), "maza"); [son(ini(107) + .05 * k + .15, "pop", .5) for k in range(9)]; son(cuando(107, "en tres"), "maza", .7); [son(cuando(107, "dieron") + .05 + k * .3, "caja" if False else "moneda", .9) for k in range(4)]


def s_tresde(t):
    b = cuando(108, "le dieron") - .1; im = tinte(tribunal(), "ink", .35); q = t - ini(108); on = (2, 7, 8)
    for k in range(9): si = k in on and t > ini(108) + .15 + on.index(k) * .22; banca(im, t, k, 2 + k * 42, 40 - (8 * abs(math.sin(cl((q - .15) / .5) * math.pi)) if si else 0), 44, 52, not si, gesto="pillo" if si else "firme")
    d = lapiz(im); d.rectangle((0, 92, W, 100), fill=C["tan"], outline=C["ink"]); d.rectangle((0, 100, W, H), fill=C["brown"]); [flecha(im, 24 + k * 42, 26 + 3 * math.sin(t * 6) - 14, 24 + k * 42, 30 + 3 * math.sin(t * 6), "gold", 4) for k in on if q > 1.0]
    if t > b: pega(im, reduce(retrato("waterlow", 0, parpadeo(t), 0, "pillo"), 90, 105), 60, 111); dice(im, 156, 112, ["¡PAPEL Y TINTA!"], 14); entra(im, placa("3 DE 9", "ink", "gold", t=16), t, b, 240, 146, 160)
    return im


[son(ini(108) + .15 + k * .22, "bip", 1.0) for k in range(3)]; son(cuando(108, "le dieron"), "brillo")


def s_lores(t):
    b, c = cuando(109, "Tres votos") - .1, cuando(109, "Seiscientas") - .1; im = lores().copy(); q = t - ini(109); n = 5 if t > b + 1.2 else int(cl((t - b) / 1.2) * 5.99) if t > b else 0; V = (1, 1, 0, 1, 0)
    for k in range(5):
        x = 4 + k * 77; v = V[k]; s = reduce(juezp(k, parpadeo(t, k), True, "firme"), 72, 84); pega(im, s, x, 80 - (6 if k < n else 0)); d = lapiz(im)
        if k < n: d.rounded_rectangle((x + 20, 56, x + 54, 76), 5, fill=C["green" if v else "red"], outline=C["ink"], width=2); visto(im, x + 37, 66, 7, 3) if v and 0 else texto(im, x + 38, 62, "SÍ" if v else "NO", 8, "white", centro=True)
    d = lapiz(im); d.rectangle((0, 164, W, H), fill=C["wine"], outline=C["ink"])
    if t > c: rotulin(im, 192, 8, 244, "A PAGAR", miles(610392 * cl((t - c) / .9)) + " £", "gold", 24)
    elif t > b: rotulin(im, 192, 8, 150, "BANCO - IMPRENTA", f"{sum(V[:n])} - {n - sum(V[:n])}", "gold", 24)
    else: entra(im, placa("CÁMARA DE LOS LORES, 1932", "ink", "gold"), t, ini(109) + .2, 86, 26, 0, -60)
    return im


son(ini(109), "maza", 1.1); [son(cuando(109, "Tres votos") + .1 + k * .24, "pop") for k in range(5)]; [son(cuando(109, "Seiscientas") + k * .1, "bip", .6) for k in range(9)]; son(cuando(109, "Seiscientas") + 1.0, "maza", 1.3)


def s_noenterarse(t):
    b = cuando(110, "había muerto") - .1; im = pared("navy", "ink").copy(); q = t - ini(110); s = marco(retrato("waterlow", 0, False, 0, "normal"), 126, 112, "slate"); pega(im, s, 122, 18); d = lapiz(im); [d.polygon([(122 + s.width, 18 + 0), (122 + s.width, 58), (122 + s.width - 40, 18)], fill=C["ink"])]
    if t > b: entra(im, placa("1931", "ink", "grey", t=16), t, b + .1, 152, 150, 0, 60)
    im = luz(im, 188, 80, 200 - 60 * sale(q, 1.6), "ink", 60); d = lapiz(im); [d.rectangle(((k * 53 + 5 * math.sin(t + k)) % W, (k * 37 + t * 9) % 180, (k * 53 + 5 * math.sin(t + k)) % W + 1, (k * 37 + t * 9) % 180 + 1), fill=C["slate"]) for k in range(26)]; return im


son(ini(110), "apaga", .7); son(cuando(110, "había muerto"), "campana", .7)


def s_cuadran(t):
    q = t - ini(111); im = escritorio().copy(); llama(im, 28, 14, t); s = libreta((("DEBERÍA HABER", "slate"), ("600.000", "ink"), ("HAY", "slate"), ("795.556", "red")), 220, 124, "CUENTAS DE PORTUGAL").copy(); pega(im, gira(s, 1.5 * math.sin(t * 2)), 70, 26); d = lapiz(im); [texto(im, 232 + 34 * k, 78 - 5 * abs(math.sin(t * 5 + k)), "?", 32, "red", sombra="cream") for k in range(2)] if q > .8 else None; pega(im, pluma_(), 180 + 20 * math.sin(t * 2.4), 96 + 4 * math.sin(t * 9)); return im


son(ini(111), "papel", 1.1); son(ini(111) + .8, "bip"); [son(ini(111) + 1.1 + k * .2, "pluma", .8) for k in range(5)]


def s_decreto(t):
    b, c = cuando(112, "dejó") - .1, cuando(112, "cien") - .1; im = giro(t, "red", "wine", 4) if 0 else despacho_r(False).copy(); s = hoja_letras((("EL BANCO PUEDE", "ink") if t > b else None, ("IMPRIMIR", "ink") if t > b else None, None, None, None, ("EL GOBIERNO", "slate")), 224, 158, "DECRETO", "wine", 16).copy()
    if t > c: k = cl((t - c) / 1.2); d = lapiz(s); d.rectangle((8, 82, 216, 122), fill=C["cream"]); texto(s, 112, 84, miles(100000000 * k), 16, "red", None, True) if ancho("100.000.000", 16) < 210 else None; texto(s, 112, 106, "ESCUDOS MÁS", 8, "ink", None, True)
    pega(im, s, 14, 14 + 180 * (1 - sale(t - ini(112), .35))); pega(im, lacre(14), 190, 134) if t > c + 1.3 else None; pega(im, pluma_(), 120 + 60 * math.sin(t * 2.2), 50 + 6 * math.sin(t * 9)) if ini(112) + .3 < t < c else None; cara(im, "goberna", 252, 82, t, None, "normal" if t < c else "pillo", -1); entra(im, placa("JULIO DE 1926", "ink", "gold"), t, cuando(112, "En julio") - .05, 246, 24, 150); return im


son(ini(112), "papel", 1.2); son(cuando(112, "dejó"), "tecla", 1.5); [son(cuando(112, "cien") + k * .1, "bip", .5) for k in range(12)]; son(cuando(112, "cien") + 1.35, "sello", 1.2)


def s_casi(t):
    q = t - ini(113); im = pizarra().copy(); d = lapiz(im); a, b = 118 * sale(q, .4), 112 * sale(q - .5, .4); d.rectangle((70, 156 - a, 150, 156), fill=C["mint"], outline=C["cream"]); d.rectangle((234, 156 - b, 314, 156), fill=C["gold"], outline=C["cream"]) if q > .5 else None; d.line((30, 157, 354, 157), fill=C["cream"], width=2); tiza(im, 111, 164, "EL GOBIERNO", 8, "cream", True); tiza(im, 275, 164, "REIS", 8, "gold", True); texto(im, 193, 66, "=" if int(t * 4) % 2 or q < 1.4 else "≈" if False else "=", 32, "white", centro=True) if q > 1.1 else None; pega(im, reduce(retrato("reis", 0, parpadeo(t), 0, "pillo"), 60, 70), 244, 90) if q > 1.0 else None; return im


son(ini(113) + .1, "tecla", 1.4); son(ini(113) + .6, "tecla", 1.4); son(ini(113) + 1.1, "bip", 1.0)


def s_permiso(t):
    b, c = cuando(114, "Y al final") - .1, cuando(114, "el permiso") - .12; im = giro(t, "gold" if t > c else "navy", "orange" if t > c else "dusk", 5); s = capa(302, 158); pega(s, nota(k=2), 0, 0); pega(im, s, 42, 6); d = lapiz(im)
    if t < c:
        d.rounded_rectangle((66, 58, 318, 118), 8, outline=C["cream" if int(t * 3) % 2 else "gold"], width=3); q = t - ini(114); h = 60 + 8 * math.sin(t * 3) if t < b else 60 + 30 * cl((t - b) / max(.3, c - b - .1)); sp = sellador(2); pega(im, sp, 192 - sp.width // 2, 96 - sp.height - h + 40)
    else:
        sella(im, "PERMISO", t, c, 192, 88, "red", 6, 32); q = t - c
        if q > .25: sp = sellador(2); pega(im, sp, 192 - sp.width // 2 + 240 * sale(q - .25, .6), -30 - 100 * sale(q - .25, .6))
        [destello(im, x, y, t + x) for x, y in ((60, 30), (326, 40), (80, 150), (310, 144))] if q > .4 else None
    return tiembla(im, t, c + .08, 6)


son(cuando(114, "Y al final"), "engranaje", .5); son(cuando(114, "el permiso") - .12, "sello", 1.8); son(cuando(114, "el permiso") - .05, "canon", 1.0); son(cuando(114, "el permiso") + .5, "brillo", 1.1)
P += [(102, 0, s_demanda), (103, 0, s_pide), (104, 0, s_tinta), (105, 0, s_perdido), (106, 0, s_piensalo), (107, 0, s_nueve), (108, 0, s_tresde), (109, 0, s_lores), (110, 0, s_noenterarse), (111, 0, s_cuadran), (112, 0, s_decreto), (113, 0, s_casi), (114, 0, s_permiso)]


# ============ 14. EL CIERRE ============
def s_genio2(t):
    a, b, c = cuando(115, "¿Un genio") - .1, cuando(115, "¿O un") - .1, cuando(115, "Te leo") - .1; im = giro(t, "dusk", "navy", 5)
    if t < c:
        pega(im, marco(retrato("reis", 0, parpadeo(t), 0, "pillo"), 104, 108, "wine"), 134, 24)
        if t > a: pega(im, corona_(44), 166, 6 - 60 * (1 - rebote(t - a, .35))) if t < b else None; entra(im, placa("¿UN GENIO?", "ink", "gold", t=8), t, a, 22, 70, -130)
        if t > b: entra(im, placa("¿O MUCHA AYUDA?", "white", "wine"), t, b, 252, 70, 140); [pega(im, reduce(retrato(q, 0, parpadeo(t, k), (1, -1)[k % 2], "normal"), 60, 70), (14, 72, 252, 312)[k], 114 + 90 * (1 - sale(t - b - k * .15, .3))) for k, q in enumerate(("waterlow", "marang", "goberna", "consulc"))]
        return im
    pega(im, con_peluca(busto("anfitrion", boca(115, t), parpadeo(t), 0, "pillo")), 132, 82)
    for k, (s, l) in enumerate((("8.922 £", ["PAPEL Y TINTA"]), ("610.392 £", ["LOS LORES"]))): y = 40 + 70 * (1 - sale(t - c - k * .15, .3)); x = (6, 250)[k]; c_ = capa(126, 60); d = lapiz(c_); d.rectangle((1, 1, 124, 38), fill=C["cream"], outline=C["ink"], width=2); d.rectangle((59, 38, 65, 59), fill=C["brown"]); texto(c_, 63, 8, s, 8, "wine", None, True); texto(c_, 63, 22, l[0], 8, "ink", None, True); pega(im, gira(contorno(c_), (4, -4)[k] * math.sin(t * 5)), x, y + 24)
    dice(im, 150, 40, ["¿TÚ QUÉ DICES?"], 40); return im


son(ini(115), "zas"); son(cuando(115, "¿Un genio"), "brillo"); son(cuando(115, "¿O un"), "pop"); [son(cuando(115, "¿O un") + .1 + k * .15, "pop", .7) for k in range(4)]; son(cuando(115, "Te leo"), "maza"); son(cuando(115, "Te leo") + .2, "pop")


@lru_cache(None)
def salon_paris():
    im = Image.new("RGBA", (W, H), C["wine"]); d = lapiz(im); [d.rectangle((x, 14, x + 82, 140), outline=C["mag"], width=2) for x in range(6, W, 94)]; d.rectangle((0, 0, W, 8), fill=C["gold"]); d.rectangle((0, 150, W, 156), fill=C["gold"]); d.rectangle((0, 156, W, H), fill=C["choco"]); [d.line((192 + (x - 192) * .6, 157, x, H), fill=C["ink"]) for x in range(-60, 460, 40)]
    for x in (66, 318): d.rectangle((x - 2, 40, x + 2, 70), fill=C["gold"]); [d.line((x, 60, x + q, 50), fill=C["gold"], width=2) for q in (-16, 16)]; [d.rectangle((x + q - 2, 38, x + q + 2, 50), fill=C["cream"]) for q in (-16, 0, 16)]
    return im


def s_proximo(t):
    b = cuando(116, "Estaba") - .1; im = salon_paris().copy(); [luz_vela(im, x + q, 36, t + x + q) for x in (66, 318) for q in (-16, 0, 16)]; q = t - ini(116)
    if t < b:
        pega(im, silueta(dama("vecina", 0, False, 0) if 0 else dama("clienta", 0, False, 0), "ink"), 132, 82); texto(im, 193, 116, "?", 32, "gold", centro=True); entra(im, placa("PRÓXIMO TIMO", "ink", "gold", t=16), t, ini(116) + .1, 96, 18, 0, -50); n = int(20 * cl((t - cuando(116, "veinte") + .1) / 1.0)) if t > cuando(116, "veinte") - .1 else 0; rotulin(im, 318, 90, 110, "AÑOS", str(n), "gold", 24) if n else None; return im
    pega(im, amplia(caja_fuerte(0), 1), 192 - caja_fuerte(0).width // 2, 62); [destello(im, x, y, t + x) for x, y in ((146, 74), (240, 84))]; entra(im, placa("LA HERENCIA", "ink", "cream"), t, b + .2, 146, 40, 0, -70); return im


def luz_vela(im, x, y, t): d = lapiz(im); h = 6 + 2 * math.sin(t * 9); d.ellipse((x - 2, y - h, x + 2, y + 2), fill=C["gold"]); d.ellipse((x - 1, y - h / 2, x + 1, y + 1), fill=C["white"])


son(ini(116), "zas", .8); [son(cuando(116, "veinte") + k * .09, "tic", 1.0) for k in range(10)]; son(cuando(116, "Estaba"), "golpe", .8)


def s_abren(t):
    f = fin(117); q = t - ini(117); im = salon_paris().copy(); [luz_vela(im, x + q_, 36, t + x + q_) for x in (66, 318) for q_ in (-16, 0, 16)]; a = t > f - .1; g = int(q * 14) % 24 if not a else 0
    if not a: s = acorazada(g); pega(im, s, 192 - s.width // 2, 92 - s.height // 2); return im
    u = cl((t - f + .1) / .9); s = acorazada(0); d = lapiz(im); d.ellipse((192 - 66, 92 - 66, 192 + 66, 92 + 66), fill=C["gold"], outline=C["ink"], width=4); d.ellipse((192 - 58, 92 - 58, 192 + 58, 92 + 58), fill=C["cream"]); w = max(6, int(s.width * (1 - u * .85))); pega(im, s.resize((w, s.height), Image.NEAREST), 192 - s.width // 2 - int(20 * u), 92 - s.height // 2); im = luz(im, 192, 92, max(0, 260 * (1 - sale(t - f - .35, .55))), "ink", 1) if t > f + .35 else im
    if t > f + .95: im = giro(t, "navy", "dusk", 5); presentador(im, 132, 82, t, None, "pillo", 0, guino=t > f + 1.5); dice(im, 232, 46, ["OTRO DÍA."], 10) if t > f + 1.1 else None
    return im


[son(ini(117) + k * .16, "engranaje", .7) for k in range(9)]; son(fin(117) - .1, "cerrojo", 1.5); son(fin(117) + .1, "brillo", 1.2); son(fin(117) + .4, "zas"); son(fin(117) + 1.1, "pop")


def s_final(t):
    q = t - ini(118); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(118) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 118, guino=t > fin(118)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(118), "zas"); son(fin(118), "brillo"); son(fin(118) + .5, "zas")
P += [(115, 0, s_genio2), (116, 0, s_proximo), (117, 0, s_abren), (118, 0, s_final)]

# ============ MONTAJE ============
M.monta(P)
PARTES = [(M.PARTE[n], ini(n)) for n in range(7, len(M.TXT)) if M.PARTE[n] != M.PARTE[n - 1]]


def rotulo(im, t):
    """Título de cada parte en sus primeros segundos."""
    for k, (s, a) in enumerate(PARTES[:-1], 1):
        q = t - a + .1
        if 0 <= q < 2.3: p = placa(f"{k}. {s.upper()}", "gold", "ink", "gold"); pega(im, p, -p.width + (p.width + 8) * (sale(q, .3) if q < 2 else 1 - sale(q - 2, .3)), 8)
    return im


M.encima = rotulo


# ============ MÚSICA ============
PIEZA = dict(zip([p for p, _ in PARTES], ("maquina", "sigilo", "misterio", "vals", "tango", "maquina", "marcha", "vals", "tango", "noir", "paris", "corte", "vals")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion."""
    L = [("sigilo", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "noir": .8}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(cuando(43, "Para que") - .15, fin(43) + 1.2), (ini(45) - .15, fin(45) + .8), (ini(57) - .1, fin(57) + .2), (cuando(65, "El gobernador") - .1, fin(65) + .2), (cuando(82, "llama") - .1, fin(82) + .2), (cuando(87, "con el mismo") - .15, fin(88) + 1.2), (ini(98) - .1, fin(98) + .3), (ini(105) - .1, fin(105) + .2), (ini(110) - .1, fin(110) + .8), (cuando(114, "Y al final") - .1, fin(114) + 1.2), (fin(117) + .3, fin(117) + 1.6)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
