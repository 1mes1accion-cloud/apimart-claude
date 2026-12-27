"""Episodio 1: El hombre que vendió la Torre Eiffel.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep01.py --hoja|--planos|--video|--sonido|--une ... (ver montaje.principal)
"""
from montaje import *
from objetos import *

M = Montaje(f"{AQUI}/episodios/01-torre-eiffel.md", pausas={4: 3.7, 21: .75, 93: 1.9}, cola=8.6)
ini, fin, en, cuando, boca = M.ini, M.fin, M.en, M.cuando, M.boca
FX = []
son = lambda t, n, g=1.0: FX.append((t, n, g))


def presentador(im, x, y, t, n=None, gesto="pillo", mira=0, guino=False):
    pega(im, busto("anfitrion", boca(n, t) if n is not None else 0, "guiño" if guino else parpadeo(t), mira, gesto), x, y)


def paso(im, t, n, s, k=0, y=10):
    entra(im, placa(f"PASO {n}: {s}", "ink", "gold"), t, ini(k) + .1, 10, y, -190)


# ============ 1. EL GANCHO ============
def s_gancho(t):
    im = paris(t, cam=70 * (1 - sale(t, 1.9))); tc = cuando(0, "Torre"); cae(im, cartel(), t, tc, 192, 92)
    if t > cuando(0, "no era"):
        q = t - cuando(0, "no era"); g = q > .75; pega(im, busto("lustig", 0, "guiño" if g else False, 0 if g else -1, "pillo"), 262, H - 134 * sale(q, .35))
        if g and q < 1.2: destello(im, 336, H - 82, t)
    return tiembla(im, t, tc + .22)


son(cuando(0, "Torre") + .2, "golpe"); son(cuando(0, "Torre") + .42, "golpe", .4); son(cuando(0, "no era"), "zas"); son(cuando(0, "no era") + .75, "brillo")


def s_huida(t):
    im = paris(t, "alba", h=168, tx=262); a, b, c = cuando(1, "Cobró"), cuando(1, "desap"), cuando(1, "volvió")
    if t < c:
        for k in range(8):
            q = (t - a - k * .09) / .45
            if 0 < q < 1: pega(im, billete(), -20 + 130 * q, 90 - 50 * math.sin(math.pi * q) + 50 * q)
        if t < b + .1: pega(im, persona("lustig", "pie"), 96, 116); pega(im, maleta(), 118, 158)
        humo(im, 124, 146, t - b)
        entra(im, placa("DENUNCIAS: 0", "ink", "cream"), t, cuando(1, "nadie") - .1, 70, 96, 0, -110)
    else:
        x = max(120, 410 - 260 * (t - c)); anda = x > 120; pega(im, persona("lustig", "anda" if anda else "senala", int(t * 11), izq=anda), x, 116); pega(im, maleta(), x - 14 if anda else x - 6, 158)
    tc = cuando(1, "venderla"); cae(im, cartel(), t, tc, 262, 78); sella(im, "OTRA VEZ", t, cuando(1, "otra vez") + .1, 272, 154, ang=10)
    return tiembla(tiembla(im, t, tc + .22), t, cuando(1, "otra vez") + .2)


son(cuando(1, "Cobró"), "moneda"); son(cuando(1, "desap"), "humo"); son(cuando(1, "venderla") + .2, "golpe"); son(cuando(1, "otra vez") + .2, "sello", 1.5)


@lru_cache(None)
def miniatura(k):
    im = cielo(("ocaso", "alba", "noche")[k % 3]).crop((40 + k * 13, 60, 96 + k * 13, 92)); im = im.copy(); d = lapiz(im); tw = torre(26 + k % 3 * 3, *(("gold", "tan", "brown") if k % 3 == 2 else ("tan", "brown", "choco"))); pega(im, tw, 8 + k * 7 % 30, 32 - tw.height)
    d.ellipse((21, 8, 35, 22), fill=C["red"]); d.polygon([(26, 11), (26, 19), (32, 15)], fill=C["white"]); return contorno(ampl(im))


def s_fama(t):
    im = rayos(int(t * 8) % 24, "navy", "blue").copy(); f = cuando(2, "libros") - .1; dx = 420 * (sale(t - f, .5) if t > f else 0); d = lapiz(im); a = cuando(2, "famosos")
    if dx < 420:
        d.rectangle((126 - dx, 22, 258 - dx, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((132 - dx, 28, 252 - dx, 148), fill=C["wine"], outline=C["brown"]); v = capa(119, 119); v.paste(C["wine"], (0, 0, 119, 119)); pega(v, busto("lustig", 0, parpadeo(t), 0, "pillo"), 0, 0); pega(im, v, 133 - dx, 29)
        for k in range(5):
            if t > ini(2) + .3 + k * .12: x, y = 142 + k * 25 - dx, 12; e = lapiz(im); e.polygon([(x + rr * math.sin(j * math.pi / 5), y - rr * math.cos(j * math.pi / 5)) for j in range(10) for rr in ((8 if j % 2 == 0 else 4),)], fill=C["gold"], outline=C["ink"])
        if t > a: pega(im, placa("TIMO MÁS FAMOSO", "ink", "gold"), 128 - dx, 158)
    L = libro(["EL", "HOMBRE", "QUE", "VENDIÓ..."], "wine", 78, 104)
    entra(im, gira(L, 6), t, cuando(2, "libros"), 20, 36, 0, 170)
    q = cuando(2, "documentales")
    if t > q:
        c = capa(96, 84); d = lapiz(c); d.rectangle((1, 1, 94, 82), fill=C["ink"])
        for y in range(4, 80, 9): d.rectangle((4, y, 9, y + 4), fill=C["cream"]); d.rectangle((86, y, 91, y + 4), fill=C["cream"])
        c.paste(cielo("ocaso").crop((180, 70, 250, 140)), (13, 6)); pega(c, torre_c(62), 32, 14); entra(im, gira(contorno(c, "grey"), -4), t, q, 122, 40, 0, -150)
    q = cuando(2, "montón")
    for k in range(9):
        if t > q + k * .1: e = sale(t - q - k * .1, .18); m = miniatura(k); m = m.resize((max(1, int(m.width * e)), max(1, int(m.height * e))), Image.NEAREST); pega(im, m, 256 - m.width // 2 + k % 3 * 30 + 6 * (k // 3), 52 + k // 3 * 40 - m.height // 2)
    return im


[son(ini(2) + .3 + k * .12, "pop", .7) for k in range(5)]; son(cuando(2, "famosos"), "brillo"); son(cuando(2, "libros"), "zas"); son(cuando(2, "documentales"), "zas"); [son(cuando(2, "montón") + k * .1, "pop", .6) for k in range(9)]


def s_falta(t):
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im)
    for y in range(0, H, 18): d.line((0, y, W, y), fill=C["brown"])
    c = paris(3, h=140, tx=112, base=150).crop((0, 8, 232, 168)); x0, y0 = 76, 14; pega(im, c, x0, y0); d = lapiz(im); q = t - cuando(3, "detalle"); fx, fy = x0 + 87, y0 + 64
    for x in range(x0, x0 + 233, 29):
        d.line((x, y0, x, y0 + 159), fill=C["ink"])
        for y in range(y0 + 12, y0 + 150, 32): d.ellipse((x - 3, y - 1, x + 3, y + 5), fill=C["ink"])
    for y in range(y0, y0 + 161, 32): d.line((x0, y, x0 + 231, y), fill=C["ink"])
    k = sale(q, .5) if q > 0 else 0
    if q > 0:
        d.rectangle((fx + 1, fy + 1, fx + 28, fy + 31), fill=C["ink"]); u = sale(t - cuando(3, "Uno"), .5) if t > cuando(3, "Uno") else 0; p = capa(31, 34); e = lapiz(p); e.rectangle((1, 1, 29, 32), fill=C["gold"]); texto(p, 16, 9, "?", 16, "wine", None, True)
        p = amplia(contorno(p), 2 if u > .5 else 1); pega(im, p, fx + 15 - p.width // 2 + 130 * u, fy + 16 - p.height // 2 + 10 * k - 26 * u + 2 * math.sin(t * 5))
        if u >= 1: destello(im, fx + 178, fy - 26, t); destello(im, fx + 112, fy + 24, t + .3)
    else: pega(im, lupa(), 110 + 60 * math.sin(t * 1.7), 60 + 26 * math.cos(t * 2.3))
    return im


son(cuando(3, "detalle"), "pop"); son(cuando(3, "Uno") + .2, "brillo")


def s_aviso(t):
    im = rayos(int(t * 8) % 24, "wine", "mag").copy(); p = cuando(4, "picado"); q = t - cuando(4, "Y te")
    presentador(im, 56, H - 138 + 60 * (1 - sale(t - ini(4) + .1, .35)), t, 4, mira=1 if q > 0 and t < p else 0, guino=t > p + .25)
    if q > 0:
        v = capa(48, 34); d = lapiz(v); d.rounded_rectangle((1, 1, 46, 32), 6, fill=C["red"]); d.polygon([(18, 8), (18, 26), (34, 17)], fill=C["white"]); tir = 34 * sale(t - p, .3) if t > p else 0
        anzuelo(im, 268 + 2 * math.sin(t * 2), 92 * rebote(q, .7) - tir + 3 * math.sin(t * 3), contorno(v))
        if t > p: texto(im, 300, 62, "¡TÚ!", 16, "gold")
    if t > p + .25: destello(im, 56 + 74, H - 86, t)
    return im


son(cuando(4, "Y te"), "zas"); son(cuando(4, "picado"), "pop", 1.3); son(cuando(4, "picado") + .25, "brillo")


def s_titulo(t):
    q = t - fin(4) - .3; im = rayos(int(t * 6) % 24, "navy", "dusk").copy(); d = lapiz(im); d.rectangle((0, 0, W, 16), fill=C["ink"]); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 17, W, 17), fill=C["gold"]); d.line((0, 183, W, 183), fill=C["gold"])
    x = -260 * (1 - sale(q, .35)); texto(im, 22 + x, 44, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22 - x * 1.5, 76, "DE UN TIMO", 24, "gold", sombra="wine")
    pega(im, busto("anfitrion", 0, "guiño" if q > 2.3 else parpadeo(t), 0, "pillo"), 262, 184 - 132 * sale(q - .1, .4)); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"])
    if q > .8: entra(im, placa("EPISODIO 1", "ink", "gold"), t, fin(4) + 1.1, 22, 116, 0, 90); texto(im, 23, 140, "EL HOMBRE QUE VENDIÓ"[:int((q - .8) * 34)], 8, "white"); texto(im, 23, 154, "LA TORRE EIFFEL"[:max(0, int((q - 1.4) * 34))], 8, "white")
    return im


son(fin(4) + .3, "zas", 1.3); son(fin(4) + 1.1, "moneda"); son(fin(4) + 2.6, "brillo")


# ============ 2. PARÍS, 1925 ============
def publico(im, t, movil):
    for k in range(9):
        p = silueta(persona("abcepa"[k % 6], izq=k % 2 == 1) if k % 6 != 4 else persona("poisson"), "ink"); x = k * 45 - 14; y = 148 + (k * 7) % 11; pega(im, p, x, y)
        if movil:
            d = lapiz(im); hx = x + 27 + (k % 3 - 1) * 4; d.line((hx, y + 30, hx, y - 5), fill=C["ink"], width=4); d.rectangle((hx - 5, y - 13, hx + 5, y - 5), fill=C["sky"], outline=C["ink"])
            if (t * 1.3 + k * .37) % 1 < .07: d.ellipse((hx - 11, y - 20, hx + 11, y + 2), fill=C["white"])


def s_intocable(t):
    a = paris(t, "noche", h=182, tx=192); a = luz(a, 192, 90, 150, "ink", 120)
    for k in range(7): destello(a, 192 + int(40 * math.sin(k * 5.1 + int(t * 3))), 30 + (k * 23 + int(t * 3) * 17) % 140, t + k * .1)
    publico(a, t, True); c = cuando(5, "Entonces"); e = cuando(5, "intocable"); texto(a, 318, 20, "HOY", 16, "gold", centro=True)
    if t > e: pega(a, candado(), 308, 46 + 2 * math.sin(t * 5))
    if t > c - .1:
        x = int(W * sale(t - c + .1, .5)); b = paris(t, h=182, tx=192); pega(b, persona("b", "pie"), 78, 116); dice(b, 96, 74, ["¿ESO?", "BAH..."]); texto(b, 318, 20, "1925", 16, "cream", centro=True); a.paste(b.crop((0, 0, x, H)), (0, 0)); d = lapiz(a); d.line((x, 0, x, H), fill=C["white"], width=2)
    return a


son(cuando(5, "intocable"), "cerrojo"); son(cuando(5, "Entonces") - .1, "zas", 1.2)


def s_obra(t):
    im = paris(t, "alba", h=0, tx=170, base=188); a, b = ini(6), cuando(6, "con un"); k = cl((t - a) / (b - a + .2)); al = 168; tw = torre_c(al); v = int(tw.height * k); d = lapiz(im); x0 = 170 - tw.width // 2; y0 = 190 - v
    if k < 1:
        for x in range(x0 - 8, x0 + tw.width + 9, 14): d.line((x, y0 - 10, x, 188), fill=C["sand"])
        for y in range(188, y0 - 10, -14): d.line((x0 - 8, y, x0 + tw.width + 8, y), fill=C["sand"])
    pega(im, tw.crop((0, tw.height - v, tw.width, tw.height)), x0, y0); d = lapiz(im)
    if k < 1:
        d.line((60, 188, 60, 18), fill=C["ink"], width=4); d.line((40, 22, 190, 22), fill=C["ink"], width=3); d.line((60, 8, 186, 22), fill=C["ink"]); gx = 170 + 10 * math.sin(t * 3); d.line((gx, 22, gx, y0 - 14), fill=C["ink"]); d.rectangle((gx - 9, y0 - 16, gx + 9, y0 - 11), fill=C["brown"], outline=C["ink"])
    else:
        for j in range(5):
            q = ((t - b) * .9 + j * .37) % 1.2
            for w in range(10): r = 26 * sale(q, .6); an = w * math.pi / 5; x, y = (60, 118, 226, 286, 336)[j], (46, 24, 30, 58, 26)[j]; d.point([(x + r * math.cos(an), y + r * math.sin(an) + 6 * q), (x + r * math.cos(an) + 1, y + r * math.sin(an) + 6 * q)], fill=C[("red", "gold", "white", "blush", "blue")[j]]) if q < .9 else None
    pega(im, calendario("EXPO", str(1887 + min(2, int(k * 2.9))), 78), 286, 16); q = cuando(6, "con un")
    if t > q:
        f = ficha([("TORRE DE HIERRO", "ink"), ("VÁLIDO POR", "grey")], 136, 78, titulo="PERMISO", cab="blue"); entra(im, f, t, q, 236, 96, 160); sella(im, "20 AÑOS", t, cuando(6, "veinte"), 306, 154, ang=5)
    return im


[son(ini(6) + k * .33, "paso", 1.6) for k in range(9)]; son(cuando(6, "con un"), "papel", 1.4); son(cuando(6, "veinte") + .1, "sello", 1.4)


def s_desmontar(t):
    im = paris(t, h=0, tx=150); q = t - ini(7); k = cl((q - .9) / .9); tw = torre_c(168); n = 5; h = tw.height // n + 1
    for j in range(n): pega(im, tw.crop((0, j * h, tw.width, min(tw.height, (j + 1) * h))), 150 - tw.width // 2 + (9, -8, 7, -5, 0)[j] * k + (1 if int(t * 12) % 2 and 0 < k < 1 else 0), 22 + j * h - (n - 1 - j) * 5 * k)
    a = min(1909, 1889 + int(20 * cl((q + .1) / 1.1))); pega(im, calendario("AÑO", str(a), 78), 276, 40 + (int(t * 16) % 2 if a < 1909 else 0))
    if a == 1909: cruz(im, 316, 76, 24, 5)
    return im


[son(ini(7) + k * .1, "papel", .6) for k in range(10)]; son(ini(7) + 1.1, "tacha", 1.2)


def s_radio(t):
    im = paris(t, "noche", h=170, tx=130); d = lapiz(im); cx, cy = 130, 20
    for k in range(5):
        r = ((t * 34 + k * 34) % 170); f = r / 170
        for a in range(0, 360, 5 if f < .5 else 9):
            if (a // 5 + k) % 2: x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)); d.rectangle((x, y, x + 1, y + 1), fill=C["gold" if f < .4 else "sand" if f < .75 else "tan"])
    d.ellipse((cx - 3, cy - 3, cx + 3, cy + 3), fill=C["white" if int(t * 6) % 2 else "red"]); q = cuando(8, "ejército")
    entra(im, persona("poli", "pie", izq=True), t, cuando(8, "era una"), 268, 116, 140)
    if t > cuando(8, "era una") + .35:
        d = lapiz(im); d.arc((286, 113, 304, 133), 180, 360, fill=C["ink"], width=3); d.rectangle((299, 126, 304, 134), fill=C["red"], outline=C["ink"]); s = ".- .-. - .  ... "; n = int(t * 5) % len(s); b = bocadillo(84, 26, 60); e = lapiz(b); x = 8
        for ch in (s + s)[n:n + 9]: w = 9 if ch == "-" else 3 if ch == "." else 4; e.rectangle((x, 11, x + w, 14), fill=C["ink"]) if ch != " " else None; x += w + 3
        if t < cuando(8, "renovaron"): pega(im, b, 236, 70)
    p = cuando(8, "1910"); r = cuando(8, "renovaron"); entra(im, placa("1910", "ink", "gold", t=16), t, p, 290, 12, 110); sella(im, "RENOVADO", t, r, 250, 60 if t > r else 60, col="green", ang=6)
    return tiembla(im, t, r + .1)


[son(ini(8) + .8 + k * .16, "bip", .5 if k % 3 else .8) for k in range(22) if k % 5]; son(cuando(8, "renovaron") + .1, "sello", 1.5)


@lru_cache(None)
def celosia(oxido=0):
    im = degradado([(0, "sky"), (120, "ice"), (200, "cream")]); d = lapiz(im); r = random.Random(5); pega(im, tejados(31, 420, 60, 0, "sky", "blue", "cream", (12, 26)), -10, 160)
    V = (24, 150, 276, 402)
    for a, b in zip(V, V[1:]):
        for y in range(-60, 260, 104):
            for p in ((a, y, b, y + 104), (b, y, a, y + 104)): d.line(p, fill=C["ink"], width=15); d.line(p, fill=C["brown"], width=11); d.line((p[0], p[1] - 3, p[2], p[3] - 3), fill=C["tan"], width=2)
            d.rectangle((a, y - 7, b, y + 7), fill=C["brown"], outline=C["ink"]); d.line((a, y - 5, b, y - 5), fill=C["tan"], width=2)
    for x in V:
        d.rectangle((x - 13, 0, x + 13, H), fill=C["brown"], outline=C["ink"]); d.rectangle((x - 11, 0, x - 7, H), fill=C["tan"])
        for y in range(6, H, 13): d.point([(x - 4, y), (x + 8, y), (x - 3, y), (x + 9, y)], fill=C["choco"])
    if oxido:
        a = np.array(im); b = np.array(degradado([(0, "orange"), (H, "orange")])); hierro = np.isin(a[..., 0], [C["brown"][0], C["tan"][0]]); yy, xx = np.mgrid[:H, :W]; m = np.zeros((H, W), bool)
        for k in range(30): x, y = r.choice([24, 150, 276, 60, 100, 200, 240, 320]) + r.randint(-14, 14), r.randrange(H); R = oxido * r.randint(3, 9); m |= np.hypot(xx - x, (yy - y) * .7) < R * (1 + .3 * np.sin(xx * 1.7 + yy))
        a[m & hierro] = C["orange"]; m2 = m & hierro & ((xx + yy) % 3 == 0); a[m2] = C["sand"]; im = Image.fromarray(a)
    return im


def s_pintores(t):
    ox = cuando(10, "óxido"); im = celosia(0 if t < ox else 1 + min(3, int((t - ox) * 5))).copy(); d = lapiz(im)
    for k, (x, y, v) in enumerate(((66, 88, 1.1), (222, 60, .8))):
        yy = y + 8 * math.sin(t * v + k); d = lapiz(im)
        for dx in (0, 78): d.line((x + dx, 0, x + dx, yy + 72), fill=C["cream"])
        d.rectangle((x - 5, yy + 72, x + 83, yy + 76), fill=C["sand"], outline=C["ink"]); pega(im, persona("obrero", "senala", brazo=int(5 * math.sin(t * 7 + k)), izq=k == 1), x + 14, yy)
        bx = x + (8 if k == 1 else 62); d = lapiz(im); d.rectangle((x + (60 if k == 1 else 6), yy + 62, x + (70 if k == 1 else 16), yy + 71), fill=C["grey"], outline=C["ink"]); hy = yy + 25 - int(5 * math.sin(t * 7 + k)); d.rectangle((bx - 3, hy - 6, bx + 3, hy), fill=C["cream"], outline=C["ink"])
    q = t - cuando(9, "siete")
    if q > 0 and t < ox: n = int(7000 * sale(q, .9)); texto(im, 192, 22, f"{n:,}".replace(",", ".") + " TONELADAS", 16, "gold", centro=True, sombra="ink")
    if t > ox: texto(im, 192, 22, "ÓXIDO", 24, "orange", centro=True, sombra="ink")
    return im


son(cuando(9, "siete") + .8, "golpe"); [son(cuando(9, "que había") + k * .45, "papel", .7) for k in range(6)]; son(cuando(10, "óxido"), "tacha", 1.3)


def s_diario(t):
    im = cafe().copy(); b = cuando(13, "otra cosa") if t > ini(13) - .3 else 1e9; baja = sale(t - b, .4) if t > b else 0; h = cuando(13, "«")
    pega(im, busto("lustig", 0, parpadeo(t), 0, "pillo" if t > h else "normal"), 132, 30 + 40 * (1 - sale(t - ini(11) + .1, .4))); y = 56 + 92 * baja + (1 if int(t * 3) % 5 == 0 else 0)
    pega(im, diario_grande(), 85, y); pega(im, mano(), 76, y + 34); pega(im, mano(True), 288, y + 34)
    if t > h: dice(im, 226, 6, ["¿Y SI ES", "MAÑANA?"], 16, pensar=True); destello(im, 212, 88, t); destello(im, 172, 88, t + .1)
    return im


son(ini(11) - .1, "papel", 1.3); son(cuando(13, "otra cosa"), "papel", 1.4); son(cuando(13, "«"), "brillo")


def s_opinion(t):
    im = paris(t, h=150, tx=310); pega(im, persona("c", "senala"), 66, 116); pega(im, persona("b", "pie", izq=True), 170, 116); q = cuando(12, "«")
    if t > q:
        b = bocadillo(60, 62, 14); pega(b, torre(50), 31 - torre(50).width // 2, 8); k = cuando(12, "quitarán")
        if t > k: cruz(b, 31, 34, 20, 4)
        pega(im, b, 92, 40)
    return im


son(cuando(12, "«"), "pop"); son(cuando(12, "quitarán"), "tacha", 1.2)


# ============ 3. EL CONDE ============
NOMBRES = [("VICTOR", "LUSTIG"), ("ROBERT", "DUVAL"), ("ROBERT", "MILLER"), ("CONDE", "LUSTIG")]


def s_conde(t):
    im = rayos(int(t * 10) % 24, "wine", "mag").copy(); q = t - ini(14); f = cuando(14, "muchos"); mal = t > ini(15); ts = cuando(15, "No era") + .75
    pega(im, busto("lustig", 0, parpadeo(t) or ("guiño" if t > ts + .3 and mal else False), -1 if mal and t < ts else 0, "pillo" if t > f else "normal"), 240 + 60 * (1 - sale(q + .1, .4)), H - 134); x = 24 - 150 * (1 - sale(q, .4))
    n = NOMBRES[int((t - f) * 4) % 3] if f < t < ini(15) - .2 else NOMBRES[0]; texto(im, x, 28, "CONDE", 16, "gold", sombra="ink"); texto(im, x, 50, n[0], 24, "cream", sombra="ink"); texto(im, x, 80, n[1], 24, "cream", sombra="ink")
    for k, (s, tt, v, col) in enumerate((("TRAJE", cuando(14, "Traje"), 10, "mint"), ("MODALES", cuando(14, "modales"), 10, "mint"), ("NOMBRES", f, 14, "gold"), ("TÍTULO", ini(15) + .1, 0, "red"))):
        if t > tt: barra(im, 24, 118 + k * 15, s, int(v * cl((t - tt) / .5)), col, max(10, v), 68)
    if mal:
        k = cl((t - ini(15) - .2) / .2); d = lapiz(im); d.line((20, 40, 20 + 88 * k, 34), fill=C["red"], width=4) if k > 0 else None; sella(im, "ESTAFADOR", t, ts, 120, 92)
    return tiembla(im, t, ts + .1)


son(ini(14), "zas"); [son(cuando(14, w), "brillo", .8) for w in ("Traje", "modales", "muchos")]; son(ini(15) + .2, "tacha", 1.2); son(cuando(15, "No era") + .85, "sello", 1.5)


def s_iman(t):
    im = paris(t, h=150, tx=70); q = t - cuando(15, "conseguir")
    for k, w in enumerate("acb"):
        pega(im, persona(w, "pie"), 40 + k * 56, 116)
        if q > .9 + k * .2: texto(im, 62 + k * 56, 100, "?", 8, "white")
    for k in range(16):
        u = (q - .3 - k * .16) / .7
        if 0 < u < 1: x0 = 62 + (k % 3) * 56; pega(im, gira(billete(), k * 50 + int(t * 8) * 30), x0 + (296 - x0) * u, 140 - 74 * math.sin(math.pi * u) - 10 * u)
    pega(im, persona("lustig", "senala", izq=True, brazo=3), 284, 116); n = sum(q > 1 + k * .16 for k in range(16))
    for k in range(min(n, 15)): pega(im, billete(), 336 + k % 2 * 3, 178 - k * 4)
    return im


[son(cuando(15, "conseguir") + .3 + k * .16, "papel", .7) for k in range(16)]


# ============ 4. LA TRAMPA ============
def s_telon(t):
    im = paris(t, h=150, tx=192, base=188); telon(im, 1 - sale(t - ini(16) - .5, 1.1), t); pega(im, persona("anfitrion", "senala" if t > ini(16) + .4 else "pie"), 62, 132)
    entra(im, placa("SEGÚN LA HISTORIA...", "ink", "cream"), t, ini(16) + .1, 111, 30, 0, -60)
    return im


son(ini(16) + .5, "telon", 1.2)
LINEAS = [("REPÚBLICA FRANCESA", 14, "wine"), ("MINISTERIO DE CORREOS", 28, "ink"), ("Y TELÉGRAFOS", 40, "ink"), ("ASUNTO:", 66, "grey"), ("LA TORRE EIFFEL", 78, "ink"), ("CARÁCTER:", 98, "grey"), ("CONFIDENCIAL", 110, "red")]


def s_papel(t):
    im = mesa().copy(); a, b = ini(17), fin(17); q = t - a + .1; c = capa(206, 176); d = lapiz(c); d.rectangle((3, 3, 204, 175), fill=C["tan"]); d.rectangle((1, 1, 202, 173), fill=C["white"]); d.rectangle((6, 6, 197, 168), outline=C["sand"])
    n = int(cl((q - .5) / ((b - a) * .7)) * sum(len(l[0]) for l in LINEAS))
    for s, y, col in LINEAS:
        v = s[:max(0, n)]; n -= len(s); x = 101 - ancho(s) // 2 if y < 60 else 18
        if v: texto(c, x, y, v, 8, col, None)
        if v and len(v) < len(s): lapiz(c).rectangle((x + ancho(v) + 2, y + 2, x + ancho(v) + 8, y + 9), fill=C["ink"])
    ts = b - .25
    if t > ts: d = lapiz(c); d.ellipse((132, 108, 190, 166), outline=C["red"], width=3); d.ellipse((139, 115, 183, 159), outline=C["red"]); c.alpha_composite(torre(34, "red", "red", "red"), (161 - torre(34).width // 2, 120))
    pega(im, contorno(c), 89, 24 + 180 * (1 - sale(q + .1, .35)))
    if ts - .25 < t < ts + .3:
        k = sale(t - ts + .25, .25) if t < ts else 1 - sale(t - ts, .3) * 1.4; s = capa(44, 70); e = lapiz(s); e.ellipse((14, 1, 30, 18), fill=C["wine"]); e.rectangle((18, 16, 26, 44), fill=C["red"]); e.rectangle((4, 44, 40, 56), fill=C["tan"]); e.rectangle((2, 56, 42, 62), fill=C["choco"]); pega(im, contorno(s), 228, -70 + 160 * k)
    paso(im, t, 1, "EL PAPEL", 17); return tiembla(im, t, ts, 5)


[son(ini(17) + .4 + k * .078, "tecla", .8 + .4 * (k % 3 == 0)) for k in range(46)]; son(fin(17) - .25, "sello", 1.5)


def s_cargo(t):
    im = salon(False).copy(); lampara(im, 192, t); c = cuando(18, "Subdirector"); pega(im, busto("lustig", 0, parpadeo(t), 0, "pillo" if t > c else "normal"), 132, H - 150)
    a, b = cuando(19, "Lo bastante alto"), cuando(19, "aburrido")
    if t > a: aguja(im, 58, 112, .08 + .82 * rebote(t - a, .8) + .015 * math.sin(t * 9), "POCO", "MUCHO", 32, "IMPRESIONA")
    if t > cuando(19, "y lo"):
        aguja(im, 326, 112, .08 + .87 * rebote(t - b + .2, .8) * (t > b - .2) + .015 * math.sin(t * 9), "POCO", "MUCHO", 32, "ABURRE")
        for k in range(3):
            z = (t * .5 + k / 3) % 1
            if t > b: texto(im, 346 + 12 * z + k * 4, 62 - 34 * z, "Z", 16 if k == 0 else 8, "ice")
    if t > c: entra(im, placa("SUBDIRECTOR GENERAL", "ink", "gold"), t, c, 111, 168, 0, 60)
    paso(im, t, 2, "EL CARGO", 18); return im


son(cuando(18, "Subdirector"), "sello"); son(cuando(19, "Lo bastante alto"), "zas"); son(cuando(19, "aburrido"), "zas")
PUNTOS = [(58, 88), (120, 132), (262, 40), (322, 92), (286, 146)]


def s_mapa(t):
    im = mapa().copy(); d = lapiz(im); a = cuando(20, "Citó"); o = (196, 78)
    for k, (x, y) in enumerate(PUNTOS):
        q = cl((t - a - k * .2) / .7); q = q * q * (3 - 2 * q); px, py = lambda u: o[0] + (x - o[0]) * u, lambda u: o[1] + (y - o[1]) * u - 26 * math.sin(math.pi * u)
        for u in np.arange(0, q, .05): d.rectangle((px(u), py(u), px(u) + 1, py(u) + 1), fill=C["wine"])
        if q >= 1: pega(im, contorno(persona("abcea"[k] if k < 4 else "poisson").crop((8, 0, 44, 28))), x - 18, y - 30 - 4 * abs(math.sin(cl((t - a - .7 - k * .2) / .3) * math.pi))); pega(im, sobre(), x - 13, y - 4)
        elif q > 0: pega(im, sobre(), px(q) - 13, py(q) - 9)
    d.ellipse((o[0] - 5, o[1] - 5, o[0] + 5, o[1] + 5), fill=C["red"], outline=C["ink"]); paso(im, t, 3, "EL ESCENARIO", 20, 36); return im


[son(cuando(20, "Citó") + k * .2, "zas", .6) for k in range(5)]; [son(cuando(20, "Citó") + .7 + k * .2, "pop", .8) for k in range(5)]


@lru_cache(None)
def hotel():
    im = cielo("noche").copy(); pega(im, tejados(41, 420, 96, 0, "navy", "ink", "gold", (30, 60)), -10, 96); d = lapiz(im); d.rectangle((70, 34, 314, 188), fill=C["sand"]); d.rectangle((70, 34, 314, 40), fill=C["cream"]); d.polygon([(66, 34), (80, 14), (304, 14), (318, 34)], fill=C["slate"]); d.line((80, 14, 304, 14), fill=C["grey"])
    for x in range(84, 304, 28):
        d.rectangle((x, 20, x + 12, 34), fill=C["cream"], outline=C["ink"])
        for y in (48, 82): d.rectangle((x, y, x + 14, y + 22), fill=C["gold"], outline=C["brown"]); d.line((x + 7, y, x + 7, y + 22), fill=C["brown"]); d.rectangle((x - 2, y + 23, x + 16, y + 25), fill=C["tan"])
        if not 150 < x < 222: d.rectangle((x, 128, x + 14, 176), fill=C["gold"], outline=C["brown"]); d.line((x, 144, x + 14, 144), fill=C["brown"])
    d.rectangle((166, 128, 218, 188), fill=C["gold"], outline=C["brown"]); d.line((192, 128, 192, 188), fill=C["brown"], width=2)
    for x in range(156, 228, 12): d.rectangle((x, 114, x + 6, 126), fill=C["red"]); d.rectangle((x + 6, 114, x + 12, 126), fill=C["cream"])
    suelo(im, 188, "slate"); d = lapiz(im); d.polygon([(172, 188), (212, 188), (226, H), (158, H)], fill=C["red"]); im = contorno(im); return luz(im, 192, 120, 190, "ink", 130)


def s_hotel(t):
    im = hotel().copy(); q = t - cuando(20, "hoteles"); texto(im, 192, 96 + 0, "GRAND HOTEL", 16, "gold" if int(t * 5) % 9 else "sand", centro=True, sombra="wine")
    pega(im, persona("poli", "pie"), 222, 116)
    for k, w in enumerate(("a", "b", "c", "poisson")):
        x = -50 - k * 44 + 92 * (q + .3)
        if x < 172: pega(im, persona(w, "anda", int(t * 8) + k), x, 118)
    return im


[son(cuando(20, "hoteles") + k * .16, "paso", 1) for k in range(12)]


def s_bomba(t):
    im = salon(False).copy(); d = lapiz(im); d.rectangle((60, 150, 324, 162), fill=C["tan"], outline=C["ink"]); d.rectangle((74, 162, 84, H), fill=C["brown"], outline=C["ink"]); d.rectangle((300, 162, 310, H), fill=C["brown"], outline=C["ink"]); b = cuando(21, "bomba"); q = t - ini(21)
    y = -70 + 156 * rebote(q, .7); c = capa(80, 90); e = lapiz(c); e.ellipse((8, 22, 72, 86), fill=C["coal"]); e.arc((14, 28, 60, 74), 190, 260, fill=C["grey"], width=3); e.rectangle((32, 16, 48, 26), fill=C["slate"]); e.line([(40, 16), (46, 8), (58, 6)], fill=C["sand"], width=2); pega(c, torre(44, "gold", "sand", "tan"), 28, 36); pega(im, contorno(c), 152, y - 0)
    fx, fy = 152 + 59, y + 6
    for k in range(6): a = k + int(t * 20); lapiz(im).line((fx, fy, fx + 9 * math.cos(a), fy + 9 * math.sin(a)), fill=C["gold" if k % 2 else "white"])
    if t > fin(21) + .15:
        k = cl((t - fin(21) - .15) / .4); r = 30 + 330 * k; e = lapiz(im)
        for rr, col in ((r, "orange"), (r * .8, "gold"), (r * .6, "white")): e.ellipse((192 - rr, 110 - rr, 192 + rr, 110 + rr), fill=C[col])
    return tiembla(im, t, ini(21) + .3)


son(ini(21) + .28, "golpe"); son(ini(21) + .4, "mecha", 1); son(fin(21) + .15, "explosion", 1.2)


def s_oferta(t):
    im = salon().copy(); lampara(im, 292, t); d = lapiz(im); d.line((142, 60, 128, 186), fill=C["tan"], width=3); d.line((196, 60, 210, 186), fill=C["tan"], width=3); d.rectangle((126, 48, 212, 142), fill=C["tan"]); d.rectangle((129, 51, 209, 139), fill=C["blue"])
    for x in range(133, 209, 8): d.line((x, 51, x, 139), fill=C["navy"])
    for y in range(55, 139, 8): d.line((129, y, 209, y), fill=C["navy"])
    tw = torre(80, "white", "ice", "sky"); k = cl((t - cuando(22, "desmontar")) / .5)
    for j in range(4): pega(im, tw.crop((0, j * 20, tw.width, j * 20 + 20 + (j == 3))), 169 - tw.width // 2 + (0, 7, -6, 4)[j] * k, 55 + j * 20)
    if t > ini(23): texto(im, 170, 36, f"{int(7000 * sale(t - ini(23), .8)):,}".replace(",", ".") + " T", 16, "gold", centro=True, sombra="ink")
    pega(im, persona("lustig", "senala", brazo=3 if int(t * 4) % 3 == 0 else 0), 74, 116)
    for j, w in enumerate(("poisson", "b", "a", "c")):
        x = 222 + j * 38; q = t - cuando(23, "mejor") - j * .1; salto = 7 * math.sin(q / .3 * math.pi) if 0 < q < .3 else 0
        d.rectangle((x + 32, 146, x + 35, 186), fill=C["gold"]); d.rectangle((x + 12, 170, x + 35, 173), fill=C["gold"]); d.rectangle((x + 13, 173, x + 15, 186), fill=C["tan"]); pega(im, persona(w, "sentado", izq=True), x, 116 - salto)
        if q > 0: texto(im, x + 20, 100 - 4 * sale(q, .2), "!", 8, "gold")
    return im


son(cuando(22, "desmontar"), "golpe", .8); son(ini(23) + .8, "moneda", .8); [son(cuando(23, "mejor") + k * .1, "pop") for k in range(4)]


def s_cuentas(t):
    im = capa(); d = lapiz(im); c = cuando(24, "todos")
    for k, (w, bg) in enumerate((("poisson", "pine"), ("b", "wine"), ("a", "navy"), ("c", "dusk"))):
        d.rectangle((k * 96, 0, k * 96 + 95, H), fill=C[bg]); p = amplia(persona(w).crop((8, 0, 46, 54)), 2); pega(im, p, k * 96 + 10, 98 + (2 if int(t * 6 + k) % 6 == 0 and t > c else 0)); d = lapiz(im)
        if t > c + k * .15:
            r = random.Random(int(t * 10) * 7 + k); n = r.randint(11, 99) * 10 ** min(4, int((t - c) * 1.8)); b = bocadillo(84, 46, 40, pensar=True)
            for j, s in enumerate(("7.000 T", ("X PRECIO", "- GASTOS", "X KILO", "+ TIPO")[k], f"= {n}"[:9])): texto(b, 6, 6 + j * 13, s, 8, ("ink", "grey", "green")[j], None)
            pega(im, b, k * 96 + 5, 34)
    for k in (96, 192, 288): d.rectangle((k - 2, 0, k + 1, H), fill=C["ink"])
    if t < c:
        for k in range(4): texto(im, k * 96 + 48, 62, "...", 16, "white", centro=True)
    return im


[son(cuando(24, "todos") + k * .11, "tecla", .9) for k in range(16)]; son(fin(24) - .1, "moneda")


def s_silencio(t):
    im = luz(Image.new("RGBA", (W, H), C["dusk"]), 192, 100, 62, "ink", 60); d = lapiz(im); a = ini(25)
    for k, (x, y) in enumerate(((30, 60), (72, 118), (48, 160), (326, 52), (300, 110), (340, 150))):
        if parpadeo(t, k * .43) or t < a + k * .07: continue
        m = 1 if x < 192 else -1
        for e in (0, 13): d.rectangle((x + e, y, x + e + 8, y + 5), fill=C["white"]); d.rectangle((x + e + 3 + m * 2, y + 1, x + e + 5 + m * 2, y + 4), fill=C["ink"])
    n = 25 if t < ini(26) else 26 if t < ini(27) else 27; pega(im, busto("lustig", boca(n, t) * .8, parpadeo(t), [-1, 1][int((t - a) * 1.6) % 2], "pillo"), 132, H - 138); s = ini(26)
    if t > s and t < ini(27):
        h = capa(34, 60); e = lapiz(h); e.rectangle((13, 2, 19, 30), fill=C["skin"]); e.line((19, 4, 19, 30), fill=C["skin2"]); e.rectangle((14, 3, 17, 6), fill=C["cream"]); e.rectangle((7, 26, 28, 42), fill=C["skin"]); e.rectangle((8, 42, 27, 46), fill=C["white"]); e.rectangle((6, 46, 29, 58), fill=C["slate"]); pega(im, contorno(h), 176, H - 64 + 60 * (1 - sale(t - s - .05, .3)))
        for k in range(3): texto(im, 246 + k * 17, 66 - k * 11 + 2 * math.sin(t * 6 + k), "SHH"[k], 16, "cream")
    p = cuando(27, "prensa")
    if t > p: x = gira(periodico(["¡ESCÁNDALO!", "VENDEN LA", "TORRE"], 104, 84), -8); entra(im, x, t, p, 258, 46, 140); 
    if t > cuando(27, "escándalo"): cruz(im, 316, 96, 30, 6)
    return im


son(ini(26) + .1, "zas", .8); son(cuando(27, "prensa"), "papel", 1.5); son(cuando(27, "escándalo"), "tacha", 1.2)


def s_jugada(t):
    im = pizarra().copy(); pega(im, persona("anfitrion", "senala", brazo=2 * int(math.sin(t * 4) > 0)), 14, 114); d = lapiz(im); a, b = cuando(28, "no prot"), cuando(28, "Protegía")
    entra(im, amplia(candado(), 2), t, cuando(28, "El secreto"), 170, 50, 0, -110); texto(im, 193, 108, "SECRETO", 8, "white", centro=True) if t > cuando(28, "El secreto") else None
    if t > a:
        d.polygon([(82, 74), (108, 58), (134, 74)], fill=C["cream"]); d.rectangle((84, 76, 132, 80), fill=C["cream"]); d.rectangle((82, 104, 134, 108), fill=C["cream"]); [d.rectangle((x, 81, x + 5, 103), fill=C["sand"]) for x in (87, 98, 112, 123)]; texto(im, 108, 114, "GOBIERNO", 8, "white", centro=True)
        flecha(im, 164, 82, 140, 82, "grey"); cruz(im, 108, 84, 20, 5) if t > a + .6 else None
    if t > b: flecha(im, 222, 82, 262, 82); r = 38 + 2 * math.sin(t * 6); d = lapiz(im); d.ellipse((312 - r, 84 - r, 312 + r, 84 + r), outline=C["gold"], width=3); sella(im, "TIMO", t, b + .2, 312, 84, ang=6)
    return im


son(cuando(28, "El secreto"), "cerrojo"); son(cuando(28, "no prot") + .6, "tacha", 1.2); son(cuando(28, "Protegía") + .3, "sello", 1.4)


def s_mudos(t):
    im = pizarra().copy(); a, b = cuando(29, "nadie puede hablar"), cuando(29, "nadie puede preg")
    for k, w in enumerate(("a", "poisson", "b", "c")):
        x = 34 + k * 84; p = amplia(persona(w).crop((8, 0, 46, 44)), 2); pega(im, p, x, 100); entra(im, candado(), t, a + k * .1, x + 34, 128, 0, -140, .25)
        z = 52 - 6 * math.sin(t * 3 + k); 
        if t > ini(29) + .1 and t < b + .2 + k * .12: pega(im, bocadillo(30, 26, 14), x + 32, z); texto(im, x + 48, z + 6, "?", 16, "wine", None, True)
        else: humo(im, x + 48, z + 14, t - b - .2 - k * .12, .4) if t > b else None
    return im


[son(cuando(29, "nadie puede hablar") + .2 + k * .1, "cerrojo", .8) for k in range(4)]; [son(cuando(29, "nadie puede preg") + .2 + k * .12, "pop", .8) for k in range(4)]


# ============ 5. LA VÍCTIMA ============
def s_foco(t):
    im = Image.new("RGBA", (W, H), C["dusk"]); suelo(im, 178, "brown"); q = cl((t - cuando(30, "Buscaba al") + .1) / .5); q = q * q * (3 - 2 * q); fx = 92 + 178 * q
    for k, w in enumerate(("c", "a", "poisson", "b")): pega(im, persona(w, "pie"), 64 + k * 89 - (22 if k == 0 else 0) * 0, 108)
    for k in range(4): pega(im, moneda(), 108 + k % 2 * 3, 170 - k * 5)
    im = luz(im, fx, 130, 44, "ink", 26); d = lapiz(im)
    if q == 0: texto(im, 92, 74, "RICO", 8, "gold", centro=True); cruz(im, 92, 60, 7, 3) if t > cuando(30, "más rico") + .4 else None
    if q == 1:
        texto(im, 270, 74, "INSEGURO", 8, "blush", centro=True)
        for k in range(3): z = (t * 1.2 + k / 3) % 1; d.line((256 + (k % 2) * 28, 118 + 16 * z, 256 + (k % 2) * 28, 121 + 16 * z), fill=C["ice"], width=2)
    return im


son(cuando(30, "más rico") + .4, "tacha"); son(cuando(30, "Buscaba al"), "zas", 1.2)


def s_poisson(t):
    im = rayos(int(t * 8) % 24, "pine", "green").copy(); q = t - ini(31); pega(im, busto("poisson", 0, parpadeo(t), 0, "normal"), 246 + 60 * (1 - sale(q + .1, .4)), H - 134); a = cuando(31, "André"); x = 22 - 170 * (1 - sale(t - a, .4)) if t > a else -300
    texto(im, x, 30, "ANDRÉ", 16, "gold", sombra="ink"); texto(im, x, 52, "POISSON", 24, "cream", sombra="ink"); c = cuando(31, "un chatarrero"); g = cuando(31, "ganas")
    if t > c: texto(im, 23, 88, "CHATARRERO", 8, "ice"); barra(im, 23, 112, "DINERO", int(8 * cl((t - c) / .4)), "mint", 10, 84)
    if t > g: barra(im, 23, 128, "GANAS", int(10 * cl((t - g) / .4)), "gold", 10, 84)
    if t > cuando(31, "grandes"): barra(im, 23, 144, "CONTACTOS", 1, "red", 10, 84)
    return im


son(cuando(31, "André"), "zas"); [son(cuando(31, w), "brillo", .7) for w in ("un chatarrero", "ganas")]; son(cuando(31, "grandes"), "pop")


def fondo_mar(t):
    im = mar().copy(); d = lapiz(im)
    for k in range(5): x = 40 + k * 80 + 10 * math.sin(t + k); d.polygon([(x, 0), (x + 16, 0), (x - 14, 130), (x - 40, 130)], fill=C["blue"])
    for k in range(16): y = (H + 10 - (t * (28 + k % 4 * 9) + k * 37) % (H + 20)); x = (k * 53) % W + 3 * math.sin(t * 3 + k); r = 1 + k % 3; d.ellipse((x - r, y - r, x + r, y + r), outline=C["ice"])
    return im


def s_pez(t):
    im = fondo_mar(t); p = cuando(32, "significa"); duda = t > ini(33) + .1; a = [cuando(33, w) for w in ("algo no", "¿Tanta", "¿Tanto")]; m = cuando(33, "mirar")
    if t < p: pega(im, busto("poisson", 0, parpadeo(t), 1), 92, H - 134 + 60 * (1 - sale(t - ini(32) + .1, .3))); texto(im, 300, 60, "POISSON", 16, "cream", centro=True) if t > cuando(32, "«poisson") else None
    else:
        atras = 34 * sale(t - m, .8) if t > m else 0; f = amplia(pez(ojo=-2 if t > m else 0), 2); pega(im, f, 70 - atras + 3 * math.sin(t * 2), 78 + 4 * math.sin(t * 2.6)); humo(im, 130, 116, t - p, .5)
        if not duda: texto(im, 300, 60, "PEZ", 24, "gold", centro=True, sombra="ink")
    if duda: anzuelo(im, 276, 96 * rebote(t - ini(33) - .1, .8) + 3 * math.sin(t * 3), torre_c(58))
    for k, tt in enumerate(a):
        if t > tt: texto(im, 92 + k * 34 - (34 * sale(t - m, .8) if t > m else 0), 50 - 8 * (k % 2) - 3 * sale(t - tt, .2) + 2 * math.sin(t * 4 + k), "?", 16, "gold")
    return im


son(cuando(32, "significa"), "burbujas", 1.2); son(ini(33) + .1, "zas"); [son(cuando(33, w), "pop") for w in ("algo no", "¿Tanta", "¿Tanto")]


def halo(im, x, y, t): d = lapiz(im); d.ellipse((x - 26, y - 6, x + 26, y + 6), outline=C["ink"], width=5); d.ellipse((x - 25, y - 5, x + 25, y + 5), outline=C["gold"], width=3)


def s_contraste(t):
    im = capa(); d = lapiz(im); d.rectangle((0, 0, 191, H), fill=C["blue"]); d.rectangle((192, 0, W, H), fill=C["wine"]); o, l, c = cuando(34, "Otro"), cuando(34, "Lustig"), cuando(34, "justo")
    if t > o:
        pega(im, silueta(busto("lustig"), "slate", "ink"), 36, H - 134 + 70 * (1 - sale(t - o, .3))); texto(im, 96, 108, "?", 24, "ice", centro=True)
        if t > cuando(34, "honrado"): halo(im, 96, 74 + 2 * math.sin(t * 4), t); entra(im, placa("SOY HONRADO", "ink", "white"), t, cuando(34, "honrado"), 50, 40, 0, -60)
    texto(im, 96, 14, "OTRO TIMADOR", 8, "white", centro=True)
    if t > l:
        pega(im, busto("lustig", 0, parpadeo(t), 0, "pillo" if t > c else "normal"), 228, H - 134 + 70 * (1 - sale(t - l, .3))); texto(im, 288, 14, "LUSTIG", 8, "gold", centro=True); y = 74 + 2 * math.sin(t * 4) + (400 * max(0, t - c - .35) ** 2 if t > c else 0); halo(im, 288 + 40 * max(0, t - c - .35), y, t)
        if t > c + .5: entra(im, placa("PIDO SOBORNOS", "white", "red"), t, c + .5, 234, 40, 0, -60)
    d = lapiz(im); d.rectangle((190, 0, 193, H), fill=C["ink"]); return im


son(cuando(34, "Otro"), "zas"); son(cuando(34, "honrado"), "brillo"); son(cuando(34, "Lustig"), "zas"); son(cuando(34, "justo") + .4, "caida"); son(cuando(34, "justo") + .6, "golpe", .6)


def s_quejas(t):
    im = cafe().copy(); n = 35 if t < ini(36) else 36; ap = cuando(36, "apariencias"); so = cuando(37, "soborno"); tr = cuando(37, "respiró")
    pega(im, busto("lustig", 0, parpadeo(t), 1, "pena" if t < so else "pillo"), 4, H - 134); pega(im, busto("poisson", 0, parpadeo(t, .7) or t > tr + .3 and t < tr + 1.4, -1, "normal" if t < so else "susto" if t < so + .5 else "normal"), 260, H - 134)
    q, f = cuando(35, "quejarse"), cuando(35, "Que si")
    if q < t < f - .1: dice(im, 66, 40, ["¡AY, SEÑOR!"], 18)
    elif t < ini(36) and t > f - .1: dice(im, 66, 18, ["EL ESTADO", "PAGA TAN", "POCO..."], 18); pega(im, moneda(7, math.cos(t * 4)), 176, 38)
    elif ini(36) < t < ini(37): dice(im, 66, 18, ["Y HAY QUE", "VESTIR BIEN,", "CENAR BIEN..."], 18)
    if t > cuando(37, "lo entendió"): entra(im, bombilla(t > cuando(37, "instante")), t, cuando(37, "lo entendió"), 308, 48, 0, 30, .2)
    if t > so: b = dice(im, 214, 14, ["¡UN SOBORNO!"], 84)
    v = .82 + .02 * math.sin(t * 8) if t < tr else .82 - .72 * sale(t - tr, .9)
    if t > ini(35) + .3: aguja(im, 192, 150, v, "", "", 28, "SOSPECHA")
    return im


son(cuando(35, "quejarse"), "pop"); son(cuando(35, "Que si"), "pop"); son(ini(36), "pop"); son(cuando(37, "instante"), "brillo", 1.2); son(cuando(37, "soborno"), "pop", 1.2); son(cuando(37, "respiró"), "caida", .8)


def s_logica(t):
    im = pizarra().copy(); a, b, c, d_ = ini(38), cuando(38, "no te pide"), cuando(38, "Eso solo"), cuando(38, "de verdad"); texto(im, 192, 14, "¿QUIÉN PIDE UN SOBORNO?", 8, "cream", centro=True); d = lapiz(im); d.line((30, 30, 354, 30), fill=C["mint"])
    pega(im, amplia(persona("e").crop((8, 0, 46, 32)), 2) if 0 else persona("e"), 60, 34); texto(im, 118, 62, "UN TIMADOR", 16, "white"); 
    if t > b: cruz(im, 320, 70, 16, 6)
    if t > c: d.line((30, 108, 354, 108), fill=C["mint"]); pega(im, persona("lustig"), 60, 112); texto(im, 118, 136, "FUNCIONARIO", 16, "gold")
    if t > d_: visto(im, 326, 146, 16, 6)
    return im


son(cuando(38, "no te pide"), "tacha", 1.2); son(cuando(38, "Eso solo"), "zas", .7); son(cuando(38, "de verdad"), "brillo", 1.2)


def s_pago(t):
    a = ini(39); im = salon(False).copy(); lampara(im, 192, t); d = lapiz(im); d.rectangle((160, 44, 224, 186), fill=C["gold"]); d.rectangle((164, 48, 220, 186), fill=C["brown"])
    for x in (170, 196): d.rectangle((x, 56, x + 18, 110), outline=C["choco"], width=2); d.rectangle((x, 120, x + 18, 176), outline=C["choco"], width=2)
    d.line((192, 48, 192, 186), fill=C["choco"]); d.rectangle((194, 116, 196, 120), fill=C["gold"]); pega(im, persona("lustig", "senala"), 78, 116); pega(im, persona("poisson", "senala", izq=True, brazo=4 if int(t * 6) % 2 else 0), 250, 116)
    for k in range(8):
        q = (t - a - .1 - k * .13) / .5
        if 0 < q < 1: pega(im, gira(billete(), (k * 40 + t * 200) // 30 * 30), 246 - 130 * q, 128 - 48 * math.sin(math.pi * q) + (k % 3) * 5)
    for k in range(sum(t > a + .6 + k * .13 for k in range(8))): pega(im, billete(), 52 + (k % 2) * 3, 172 - k * 4)
    ts = cuando(39, "también")
    if t > ts: q = sale(t - ts, .6); pega(im, sobre("SOBORNO", 66), 236 - 110 * q, 118 - 60 * math.sin(math.pi * q * .5))
    return im


[son(ini(39) + .1 + k * .13, "papel", .7) for k in range(8)]; son(cuando(39, "también"), "zas"); son(cuando(39, "también") + .6, "moneda")
CIFRAS = ["70.000 FRANCOS", "20.000 $", "50.000 $", "OTRA CIFRA", "???"]


def pistas(im, t, t0, nota, y=112):
    """La carpeta de pistas: guarda las dudas que se resuelven al final."""
    if t < t0: return
    c = carpeta(); k = sale(t - t0, .3); x = 133
    if t > t0 + .3: q = sale(t - t0 - .3, .5); n = placa(nota, "ink", "white"); pega(im, n, 192 - n.width // 2, y - 60 + 74 * q)
    pega(im, c, x, y + 100 * (1 - k)) if t < t0 + .3 or sale(t - t0 - .3, .5) > .35 else (pega(im, c, x, y))


def s_cifra(t):
    im = rayos(int(t * 8) % 24, "navy", "dusk").copy(); d = lapiz(im); a, g = cuando(39, "¿Cuánto?"), cuando(39, "Guárdate"); y = 66 if t < g else 66 - 32 * sale(t - g, .3); d.rounded_rectangle((60, y - 28, 324, y + 28), 8, fill=C["red"], outline=C["ink"]); d.rectangle((72, y - 18, 312, y + 18), fill=C["cream"], outline=C["ink"]); f = (t - a) * (7 if t < g else 0) + (0 if t < g else 4); k = int(f) % 5; u = f % 1
    c = Image.new("RGBA", (239, 35), C["cream"])
    for j in (0, 1): texto(c, 120, 11 + 35 * (j - u), CIFRAS[(k + j) % 5], 16, "wine", None, True)
    im.paste(c, (73, int(y) - 17)); d = lapiz(im); d.rectangle((330, y - 24, 334, y + 8), fill=C["grey"]); d.ellipse((325, y - 34, 339, y - 20), fill=C["gold"], outline=C["ink"]); pistas(im, t, g, "¿CUÁNTO PAGÓ?"); return im


[son(cuando(39, "¿Cuánto?") + k * .143, "tecla", 1.2) for k in range(int((cuando(39, "Guárdate") - cuando(39, "¿Cuánto?")) / .143))]; son(cuando(39, "Guárdate"), "zas"); son(cuando(39, "Guárdate") + .6, "papel", 1.4)


# ============ 6. EL SILENCIO ============
def s_tren(t):
    q = t - ini(40) + .2; im = cielo("noche").copy(); d = lapiz(im); d.ellipse((286, 22, 320, 56), fill=C["cream"]); d.ellipse((300, 30, 306, 36), fill=C["sand"]); d.ellipse((294, 42, 298, 46), fill=C["sand"])
    pega(im, montes(2, "blue", "ice", (60, 105)), -20 - q * 14, 40); pega(im, montes(5, "navy", None, (34, 60)), -60 - q * 40, 48); suelo(im, 178, "coal"); d = lapiz(im); d.line((0, 176, W, 176), fill=C["grey"])
    for x in range(-20, W + 20, 12): xx = x - (q * 170) % 12; d.rectangle((xx, 178, xx + 6, 180), fill=C["brown"])
    x = -210 + 130 * q; y = 118 + (int(q * 9) % 2)
    for k in range(12): r = 4 + k; px = x + 306 - k * 13 - (q * 60) % 13; py = 112 - k * 4 + 2 * math.sin(k + q * 5); d.ellipse((px - r, py - r, px + r, py + r), fill=C["grey" if k % 2 else "slate"])
    pega(im, tren(), x, y)
    for k in range(5): xx = (k * 97 - q * 420) % (W + 60) - 30; d.rectangle((xx, 100, xx + 3, 186), fill=C["ink"]); d.rectangle((xx - 9, 104, xx + 12, 106), fill=C["ink"])
    pega(im, placa("PARÍS > VIENA", "white", "blue", "white"), 14, 34); return im


son(ini(40) - .05, "tren", .8); son(ini(40) + .1, "silbato", .8)
TITULARES = [["HOY:", "NADA"], ["ÓPERA:", "GRAN ÉXITO"], ["MAÑANA:", "LLUVIA"], ["SIGUE SIN", "PASAR NADA"]]
T_DIARIOS = [cuando(40, "Cada") + .1 + k * (cuando(40, "Nada") - cuando(40, "Cada")) / 3.4 for k in range(4)]


def s_diarios(t):
    im = mesa().copy()
    for k, tt in enumerate(T_DIARIOS):
        if t < tt: continue
        p = gira(periodico(TITULARES[k], 124, 118), (-7, 5, -3, 4)[k]); pega(im, p, 192 - p.width // 2 + (-46, 40, -12, 8)[k], 92 - p.height // 2 + (0, 4, -4, 2)[k] - 130 * (1 - sale(t - tt, .2)))
    sella(im, "NADA", t, cuando(40, "Nada"), 196, 126, ang=9, tam=24); return tiembla(im, t, cuando(40, "Nada") + .1)


[son(x, "papel", 1.4) for x in T_DIARIOS]; son(cuando(40, "Nada") + .1, "sello", 1.4)


@lru_cache(None)
def comisaria():
    im = Image.new("RGBA", (W, H), C["navy"]); d = lapiz(im)
    for x in range(0, W, 20): d.line((x, 0, x, 150), fill=C["ink"])
    d.rectangle((0, 100, W, 150), fill=C["choco"]); d.line((0, 100, W, 100), fill=C["tan"]); d.rectangle((146, 16, 238, 40), fill=C["cream"], outline=C["ink"]); texto(im, 193, 24, "POLICÍA", 8, "blue", None, True)
    d.rectangle((40, 20, 104, 74), fill=C["tan"]); d.rectangle((44, 24, 100, 70), fill=C["cream"])
    for k in range(4): d.rectangle((48 + k % 2 * 26, 28 + k // 2 * 21, 70 + k % 2 * 26, 45 + k // 2 * 21), fill=C["ice"], outline=C["grey"]); pega(im, silueta(persona("abce"[k]).crop((14, 0, 42, 18)), "slate"), 46 + k % 2 * 26, 28 + k // 2 * 21)
    r = reloj(17, 9.4); pega(im, r, 296, 24); return im


def mostrador(im):
    d = lapiz(im); d.rectangle((0, 166, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 166, W, 172), fill=C["tan"], outline=C["ink"])
    for x in range(20, W, 60): d.rectangle((x, 180, x + 44, 210), outline=C["choco"])


def s_denuncia(t):
    im = comisaria().copy(); c = cuando(41, "Pero"); q1, q2 = cuando(41, "«Buenos"), cuando(41, "He comprado"); r = fin(41) - .1; b = boca(41, t)
    pega(im, busto("poli", .7 * (int(t * 8) % 2) if t > r else 0, parpadeo(t) or t > r, -1, "susto" if q2 + .8 < t < r else "normal"), 236, 46 - (2 if t > r and int(t * 8) % 2 else 0)); mostrador(im)
    pega(im, busto("poisson", b if t > q1 and t < r else 0, parpadeo(t, .5), 1 if t > c else 0, "pena", t > q2), 40, H - 132 + 40 * (1 - sale(t - ini(41) + .1, .3)))
    if q1 < t < q2 - .05: dice(im, 116, 58, ["BUENOS DÍAS."], 14)
    elif q2 - .05 <= t < r: dice(im, 104, 44, ["HE COMPRADO LA", "TORRE EIFFEL"], 20)
    if t > r: dice(im, 150, 50, ["¡JA, JA, JA!"], 84)
    if t < q1: x = "?" if t > c else "..."; dice(im, 116, 50, [f" {x} "], 14, pensar=True, t=16)
    return im


son(cuando(41, "«Buenos"), "pop"); son(cuando(41, "He comprado"), "pop"); [son(fin(41) - .1 + k * .13, "bip", .5) for k in range(4)]


def s_reputacion(t):
    im = alcoba().copy(); y = H - 142; p, a = cuando(42, "perder"), cuando(42, "antes"); pega(im, busto("poisson", 0, parpadeo(t, .6), -1 if int(t * 1.4) % 2 else 1, "pena", t > a), 118, y + 6)
    for k in range(2):
        z = (t * .9 + k * .5) % 1; d = lapiz(im); xx, yy = 118 + (30, 92)[k], y + 52 + 34 * z; d.line((xx, yy, xx, yy + 3), fill=C["ice"], width=2)
    c = capa(96, 62); d = lapiz(c); d.rectangle((1, 1, 94, 60), fill=C["cream"]); d.rectangle((4, 4, 91, 57), outline=C["sand"]); texto(c, 48, 7, "RECIBO", 8, "wine", None, True); d.line((10, 20, 85, 20), fill=C["tan"]); texto(c, 9, 25, "1 TORRE", 8, "ink", None); texto(c, 9, 40, "(USADA)", 8, "grey", None)
    e = 90 * (1 - sale(t - ini(42) + .1, .35)); pega(im, gira(contorno(c), -5), 212, 104 + e); pega(im, mano(True), 290, 126 + e)
    for s, tt, col, dy in (("DINERO", p, "red", 1), ("REPUTACIÓN", cuando(42, "reputación"), "green", 0)):
        if t > tt: k = min(1, (t - tt) / 1.2) if dy else 0; pega(im, placa(s, "white", col), 22, (44 if dy else 24) + 96 * k * k); flecha(im, 90 if dy else 122, (48 if dy else 34) + 96 * k * k, 90 if dy else 122, (66 if dy else 20) + 96 * k * k, "red" if dy else "mint", 3)
    return im


son(cuando(42, "perder"), "caida"); son(cuando(42, "reputación"), "brillo", .7)


def s_regalo(t):
    im = rayos(int(t * 10) % 24, "wine", "mag").copy(); a = cuando(42, "Y ese"); r = cuando(42, "segundo"); pega(im, busto("lustig", 0, parpadeo(t) or ("guiño" if t > r + 1.3 else False), 1 if t < r + .8 else 0, "pillo"), 36, H - 134); ab = sale(t - r - .5, .3) if t > r + .5 else 0
    c = capa(100, 120); d = lapiz(c); d.rectangle((8, 48, 92, 112), fill=C["blue"]); d.rectangle((44, 48, 56, 112), fill=C["gold"]); texto(c, 50, 74, "SILENCIO", 8, "white", "ink", True); pega(im, contorno(c), 212, 64 + 110 * (1 - sale(t - a, .4))); tapa = capa(108, 44); d = lapiz(tapa); d.rectangle((6, 28, 102, 42), fill=C["sky"]); d.rectangle((48, 28, 60, 42), fill=C["gold"]); d.ellipse((30, 10, 54, 30), outline=C["gold"], width=5); d.ellipse((54, 10, 78, 30), outline=C["gold"], width=5)
    pega(im, gira(contorno(tapa), 24 * ab), 208 + 34 * ab, 70 - 46 * ab + 110 * (1 - sale(t - a, .4)))
    if ab:
        for k in range(22): q = t - r - .5; an = -math.pi * (k + .5) / 22; v = 90 + (k * 37) % 60; x, y = 262 + v * q * math.cos(an), 112 + v * q * math.sin(an) + 90 * q * q; lapiz(im).rectangle((x, y, x + 2, y + 2), fill=C[("gold", "red", "mint", "sky", "white")[k % 5]])
    entra(im, placa("REGALO N.º 2" if 0 else "2.º REGALO", "ink", "gold"), t, r, 216, 20, 0, -50); return im


son(cuando(42, "Y ese"), "zas"); son(cuando(42, "segundo") + .5, "brillo", 1.2); son(cuando(42, "segundo") + .5, "pop")


def s_vuelta(t):
    im = paris(t, "alba", h=168, tx=262); q = t - ini(43) + .1; o, c, m = cuando(43, "Otros"), cuando(43, "Las mismas"), cuando(43, "La misma"); x = min(150, -40 + 62 * q); anda = x < 150
    for k, w in enumerate("bace"):
        if t > o + k * .12: pega(im, persona(w), 6 + k * 34, 116 - 8 * abs(math.sin(cl((t - o - k * .12) / .3) * math.pi)))
        if t > c + k * .1: pega(im, sobre(), 18 + k * 34, 96 - 40 * (1 - rebote(t - c - k * .1, .4)))
    pega(im, maleta(), x + 24, 157 + (int(t * 8) % 2 if anda else 0)); pega(im, persona("lustig", "anda" if anda else "senala", int(t * 8), brazo=6), x, 116); cae(im, cartel(), t, m, 262, 74); return tiembla(im, t, m + .22)


[son(ini(43) + k * .25, "paso", 1) for k in range(12)]; [son(cuando(43, "Otros") + k * .12, "pop", .8) for k in range(4)]; [son(cuando(43, "Las mismas") + k * .1, "papel", .8) for k in range(4)]; son(cuando(43, "La misma") + .2, "golpe"); son(cuando(43, "La misma") + .42, "golpe", .4)


def s_segunda(t):
    im = comisaria().copy(); c = cuando(44, "la víctima"); mostrador(im) if 0 else None; pega(im, busto("poli", 0, parpadeo(t), -1, "normal" if t < cuando(44, "sí fue") else "susto"), 220, 46); mostrador(im); pega(im, amplia(persona("c", "senala" if t > cuando(44, "sí fue") else "pie", brazo=3), 2), 70, 54); mostrador(im) if 0 else None
    d = lapiz(im); d.rectangle((0, 188, W, H), fill=C["brown"])
    if t > cuando(44, "sí fue"): dice(im, 136, 48, ["¡ME HAN", "TIMADO!"], 8)
    return im


def s_persecucion(t):
    q = t - cuando(44, "Y el conde"); im = cielo("noche").copy(); d = lapiz(im); d.ellipse((300, 18, 334, 52), fill=C["cream"]); pega(im, tejados(51, 900, 96, 0, "navy", "ink", "gold", (28, 60)), -10 - q * 60, 92); f = capa(); e = lapiz(f)
    ang = .35 * math.sin(t * 3); e.polygon([(60, 150), (384, 150 + 300 * (ang - .12)), (384, 150 + 300 * (ang + .12))], fill=C["gold"]); a = np.array(f); yy, xx = np.mgrid[:H, :W]; a[(xx + yy) % 2 == 0] = 0; im.alpha_composite(Image.fromarray(a)); suelo(im, 188, "slate"); d = lapiz(im)
    for k in range(5): xx = (k * 110 - q * 190) % 550 - 60; d.rectangle((xx, 96, xx + 3, 188), fill=C["ink"]); d.rectangle((xx - 4, 84, xx + 7, 96), fill=C["gold"], outline=C["ink"])
    x = 214 + 60 * q; pega(im, persona("lustig", "anda", int(t * 14)), x, 116 - 2 * (int(t * 14) % 2)); pega(im, maleta(), x - 10, 146 + 3 * (int(t * 14) % 2))
    for k in range(2): pega(im, persona("poli", "anda", int(t * 12) + k), 20 + k * 52 + 10 * q, 116 - 2 * (int(t * 12 + k) % 2))
    if int(t * 4) % 2: texto(im, 74, 98, "¡ALTO!", 8, "white")
    for k in range(4): z = (t * 3 + k / 4) % 1; px = x - 4 - 24 * z; r = 5 * (1 - z); d.ellipse((px - r, 184 - r, px + r, 184 + r), fill=C["grey"])
    return im


son(cuando(44, "sí fue"), "pop"); son(cuando(44, "Y el conde") - .1, "pito", 1); son(cuando(44, "Y el conde") + 1.1, "pito", .7); [son(cuando(44, "Y el conde") + k * .14, "paso", 1.2) for k in range(24)]


# ============ 7. LA MÁQUINA DE HACER DINERO ============
def s_america(t):
    q = t - ini(45); im = cielo("ocaso").copy(); m = cuando(45, "la máquina"); pega(im, rascacielos(3, 300, 130, "navy", "gold"), 210 - 6 * q, 40); d = lapiz(im); x = 176 - 4 * q
    d.rectangle((x - 12, 136, x + 12, 172), fill=C["brown"], outline=C["ink"]); d.polygon([(x - 9, 136), (x - 6, 96), (x + 6, 96), (x + 9, 136)], fill=C["green"], outline=C["ink"]); d.ellipse((x - 5, 86, x + 5, 97), fill=C["mint"], outline=C["ink"]); [d.line((x + a, 88, x + a * 1.7, 81), fill=C["mint"]) for a in (-5, -2, 1, 4)]; d.line((x + 5, 100, x + 13, 74), fill=C["green"], width=4); d.rectangle((x + 10, 66, x + 16, 73), fill=C["gold"], outline=C["ink"])
    olas(im, 168, t); pega(im, barco(180), -150 + 46 * q, 106 + 2 * math.sin(t * 2)); d = lapiz(im); texto(im, 192, 26, "AMÉRICA", 24, "cream", centro=True, sombra="wine") if t > cuando(45, "Lustig") else None
    for k in range(7): r = 3 + k * 1.3; px, py = -150 + 46 * q + 70 - k * 9, 104 - k * 6 + 2 * math.sin(t * 2 + k); d.ellipse((px - r, py - r, px + r, py + r), fill=C["grey"])
    return im


son(ini(45), "sirena", 1)
XC, YC = 112, 56


def mesa_caja():
    im = Image.new("RGBA", (W, H), C["dusk"]); im = luz(im, 192, 96, 96, "ink", 80); d = lapiz(im); d.rectangle((40, 156, 344, 166), fill=C["tan"], outline=C["ink"]); d.rectangle((54, 166, 66, H), fill=C["brown"], outline=C["ink"]); d.rectangle((318, 166, 330, H), fill=C["brown"], outline=C["ink"]); return im


mesa_caja = lru_cache(None)(mesa_caja)


def dolar(txt="100", w=40):
    c = capa(w, 22); d = lapiz(c); d.rectangle((1, 1, w - 2, 20), fill=C["mint"]); d.rectangle((3, 3, w - 4, 18), outline=C["green"]); texto(c, w // 2, 7, txt, 8, "pine", None, True); return contorno(c)


def s_caja(t):
    im = mesa_caja().copy(); a47, dos = ini(47), cuando(47, "y salían"); esp = cuando(47, "esperabas"); trab = esp < t < dos; corte = cuando(48, "El otro") - .3; k = sale(t - corte, .5) if t > corte else 0; y = YC + 104 * 0 - 0; g = t * (9 if trab else 1.5 if t > cuando(46, "rodillos") and t < a47 else 0) if not k else t * 2
    q = (t - a47 - .3) / .9
    if 0 < q: pega(im, dolar().crop((0, 0, 40, int(22 * (1 - cl((q - .5) * 2))) or 1)), XC + 31, YC - 6 - 46 * (1 - cl(q * 2)) + 22 * cl((q - .5) * 2)) if q < 1 else None
    if t > dos and k < .5:
        u = sale(t - dos, .5); 
        for j in (0, 1): v = sale(t - dos - .15 - j * .25, .4) if t > dos + .15 + j * .25 else 0; pega(im, dolar(), XC + 91 + v * (26 + j * 34), YC - 4 - v * (34 - j * 14)) if v else None
    pega(im, caja(g, k, luz_=trab), XC + (1 if trab and int(t * 14) % 2 else 0), YC)
    if t < a47:
        for s, w, x, y2, tx, ty in (("MADERA", "madera", 60, 140, 128, 138), ("RODILLOS", "rodillos", 60, 40, 146, 62), ("MANIVELAS", "manivelas", 310, 60, 256, 106)):
            if t > cuando(46, w): texto(im, x, y2, s, 8, "gold", centro=True); lapiz(im).line((x + (20 if x < 192 else -8), y2 + 10, tx, ty), fill=C["gold"])
    if trab: h = 6 * (t - esp) / (dos - esp); pega(im, reloj(22, h), 34, 40); texto(im, 58, 92, f"{int(h) + 1} H", 8, "white", centro=True)
    if k > .9:
        d = lapiz(im); pega(im, dolar(), XC + 34, YC + 64); pega(im, dolar(), XC + 88, YC + 64); u = cuando(48, "escondido")
        if t > u: sella(im, "ESCONDIDO", t, u, 290, 34, ang=5); flecha(im, 286, 52, 232, YC + 60)
    if cuando(48, "auténticos") < t < corte: sella(im, "AUTÉNTICOS", t, cuando(48, "auténticos"), 92, 62, "green", 4)
    if t > cuando(48, "Uno") and t < corte: flecha(im, 200, 24, 224, 28); texto(im, 168, 18, "EL TUYO", 8, "gold", centro=True)
    if k > .9: texto(im, 62, 34, "EL TUYO", 8, "gold", centro=True); flecha(im, 72, 48, XC + 44, YC + 62)
    return im


son(ini(46), "zas"); son(cuando(46, "rodillos"), "engranaje"); son(ini(47) + .5, "papel", 1.2); [son(cuando(47, "esperabas") + k * .2, "tic", 1) for k in range(int((cuando(47, "y salían") - cuando(47, "esperabas")) / .2))]; son(cuando(47, "esperabas"), "engranaje"); son(cuando(47, "y salían") + .2, "moneda"); son(cuando(47, "y salían") + .45, "moneda"); son(cuando(48, "auténticos") + .1, "sello", 1.2); son(cuando(48, "El otro") - .3, "zas"); son(cuando(48, "escondido") + .1, "sello", 1.4)


@lru_cache(None)
def banco():
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im)
    for x in (10, 338): d.rectangle((x, 20, x + 34, 188), fill=C["cream"], outline=C["ink"]); [d.line((x + k, 28, x + k, 180), fill=C["sand"]) for k in (8, 17, 26)]; d.rectangle((x - 4, 14, x + 38, 24), fill=C["cream"], outline=C["ink"])
    d.rectangle((0, 0, W, 13), fill=C["cream"], outline=C["ink"]); d.rectangle((110, 40, 274, 156), fill=C["brown"], outline=C["ink"]); d.rectangle((118, 60, 266, 148), fill=C["coal"]); texto(im, 193, 46, "BANCO", 8, "gold", None, True); d.rectangle((60, 148, 326, 158), fill=C["tan"], outline=C["ink"]); d.rectangle((60, 158, 326, 190), fill=C["brown"], outline=C["ink"]); return suelo(im, 190, "choco") if 0 else im


def s_banco(t):
    im = banco().copy(); e, ac = cuando(49, "el banco los"), cuando(49, "aceptaba"); p = persona("e", "pie", izq=True); pega(im, p.crop((0, 0, 56, 50)), 166, 98); d = lapiz(im)
    for x in range(126, 266, 14): d.line((x, 60, x, 134), fill=C["gold"])
    d.line((118, 134, 266, 134), fill=C["gold"]); c = capa(); q = sale(t - ini(49) - .3, .6); pega(im, persona("a", "senala"), 62 + 0 * q, 120 - 4)
    for k in (0, 1): u = cl((t - ini(49) - .8 - k * .3) / .5); pega(im, dolar(), 118 + 50 * u + k * 14, 130 - k * 5) if u > 0 else None
    sella(im, "VÁLIDO", t, ac, 240, 92, "green", 7); return tiembla(im, t, ac + .1)


son(ini(49) + .8, "papel"); son(ini(49) + 1.1, "papel"); son(cuando(49, "aceptaba") + .1, "sello", 1.4)


def s_cuanto(t):
    im = rayos(int(t * 12) % 24, "pine", "green").copy(); a = cuando(49, "«"); p = ini(50)
    if t < p:
        pega(im, amplia(persona("a", "senala", brazo=2), 2), 40, 62); pega(im, amplia(persona("lustig", izq=True), 2), 250, 62)
        if t > a: dice(im, 84, 8, ["¿CUÁNTO PIDE", "POR LA MÁQUINA?"], 20)
        return im
    k = cl((t - p) / (fin(50) - p)); v = int(1000 * 30 ** k) // 100 * 100; pega(im, caja(t * 3, 0, luz_=True), 112, 88); texto(im, 192, 34, f"{v:,} $".replace(",", "."), 24, "gold", centro=True, sombra="ink")
    for j in range(14): z = (t * .8 + j / 14) % 1; pega(im, moneda(6, math.cos(t * 6 + j)), (j * 71) % 370, -16 + 230 * z)
    return im


son(cuando(49, "«"), "pop", 1.2); [son(ini(50) + k * .12, "moneda", .5) for k in range(20)]


def s_espera(t):
    q = t - ini(51); im = capa(); d = lapiz(im); d.rectangle((0, 0, 191, H), fill=C["brown"]); [d.line((x, 0, x, 160), fill=C["choco"]) for x in range(0, 190, 14)]; d.rectangle((0, 160, 191, H), fill=C["choco"]); g = cuando(51, "Mientras"); h = 6 * cl(q / 5); pega(im, reloj(24, h), 66 if 0 else 70, 14)
    pega(im, caja(t * 8, luz_=True).resize((120, 78), Image.NEAREST) if 0 else caja(t * 8, luz_=True), 34 + (int(t * 12) % 2), 78); pega(im, persona("a", "sentado"), -8, 112); texto(im, 96, 66, "", 8)
    b = cielo("noche").copy(); e = lapiz(b); e.ellipse((250, 16, 280, 46), fill=C["cream"]); pega(b, montes(5, "navy", None, (34, 60)), -60, 48); suelo(b, 186, "coal"); e = lapiz(b); e.polygon([(256, 120), (264, 120), (384, H), (150, H)], fill=C["slate"]); [e.line((262 + (k - 1) * .0, 126 + k * 22, 262, 134 + k * 22), fill=C["cream"]) for k in range(4)]
    esc = 1; u = cl((t - g) / 3) if t > g else 0; pega(b, persona("lustig", "anda" if u and u < 1 else "pie", int(t * 9)), 214 + 120 * u + (200 if t > fin(51) else 0), 118); pega(b, maleta(), 236 + 120 * u, 158); texto(b, 290, 60 if 0 else 62, "ADIÓS" if u > .3 else "", 16, "cream", centro=True) if u > .3 else None; im.paste(b.crop((194, 0, W, H)), (194, 0)); lapiz(im).rectangle((190, 0, 194, H), fill=C["ink"])
    texto(im, 58, 180 if 0 else 28, "", 8); return im


[son(ini(51) + k * .25, "tic", .9) for k in range(20)]; [son(cuando(51, "Mientras") + k * .22, "paso", 1) for k in range(12)]


@lru_cache(None)
def pared_ficha():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im)
    for k, y in enumerate(range(14, 200, 22)): d.line((0, y, W, y), fill=C["grey"] if k % 2 == 0 else C["sky"]); texto(im, 6, y - 9, str(200 - k * 10), 8, "slate", None)
    return tinte(im, "slate", .12)


def s_chicago(t):
    im = pared_ficha().copy(); f = cuando(52, "en 1929"); pega(im, busto("lustig", 0, parpadeo(t) or (f + .1 < t < f + .3), 0, "pena" if t < fin(52) - .5 else "pillo"), 70, 44); c = capa(110, 34); d = lapiz(c); d.rectangle((1, 1, 108, 32), fill=C["ink"], outline=C["cream"]); texto(c, 54, 6, "CHICAGO", 8, "white", None, True); texto(c, 54, 18, "5 JULIO 1929", 8, "white", None, True); pega(im, contorno(c), 75, 146)
    ll = cuando(52, "y llevaba")
    if t < f - .05:
        im = mesa_caja().copy(); pega(im, caja(t * 2, luz_=True), XC, YC); sella(im, "EXISTIÓ", t, cuando(52, "existió"), 192, 40, "green", 6); return im
    if t > ll - .1: entra(im, caja(0), t, ll - .1, 216, 66, 180); entra(im, placa("PRUEBA N. 1" if 0 else "PRUEBA 1", "ink", "gold"), t, ll + .4, 262, 48, 0, -70)
    q = t - f
    if 0 <= q < .22: im = Image.blend(im, Image.new("RGBA", im.size, C["white"]), 1 - q / .22)
    return im


son(cuando(52, "existió") + .1, "sello", 1.3); son(cuando(52, "en 1929"), "flash", 1.2); son(cuando(52, "y llevaba"), "zas")


@lru_cache(None)
def desierto():
    im = degradado([(0, "sky"), (70, "ice"), (120, "cream"), (170, "peach")]); d = lapiz(im); d.ellipse((300, 18, 336, 54), fill=C["white"])
    for x, w, h in ((20, 90, 46), (150, 60, 30), (250, 110, 56)): d.polygon([(x, 160), (x + 10, 160 - h), (x + w - 10, 160 - h), (x + w, 160)], fill=C["tan"]); d.line((x + 10, 160 - h, x + w - 10, 160 - h), fill=C["sand"], width=2); [d.line((x + 14 + k * 12, 164 - h, x + 12 + k * 12, 158), fill=C["brown"]) for k in range((w - 20) // 12)]
    d.rectangle((0, 158, W, H), fill=C["sand"]); r = random.Random(3); [d.line((x, y, x + r.randint(3, 12), y), fill=C["tan"]) for x, y in ((r.randrange(W), r.randint(164, H)) for _ in range(50))]
    c = capa(40, 74); e = lapiz(c); e.rectangle((16, 4, 25, 72), fill=C["green"]); e.rectangle((4, 24, 10, 44), fill=C["green"]); e.rectangle((4, 38, 18, 44), fill=C["green"]); e.rectangle((30, 16, 36, 38), fill=C["green"]); e.rectangle((22, 32, 36, 38), fill=C["green"]); e.line((18, 6, 18, 70), fill=C["mint"]); pega(im, contorno(c), 336, 100); return im


def s_sheriff(t):
    im = desierto().copy(); u = ini(54); m = cuando(54, "Lustig lo"); v = cuando(54, "usando"); d = lapiz(im); d.rectangle((128, 166, 272, 190), fill=C["brown"], outline=C["ink"]); [d.line((x, 166, x, 190), fill=C["choco"]) for x in range(146, 270, 18)]
    pega(im, caja(t * (5 if t < u else 0)), 120, 70); sx = 66; pega(im, persona("sheriff", "senala", brazo=int(4 * math.sin(t * 10)) if t < u else 0), sx, 118)
    entra(im, placa("DICEN QUE...", "ink", "cream"), t, cuando(53, "Dicen"), 142, 12, 0, -40)
    if t > cuando(53, "Dicen") + 1 and t < m: texto(im, 96, 98 + 2 * math.sin(t * 6), "?", 16, "wine", "white", centro=True); z = (t * .8) % 1; texto(im, 226, 62 - 16 * z, "..." , 8, "white", centro=True)
    if t > m: entra(im, persona("lustig", "senala", izq=True, brazo=2), t, m, 274, 118, 130)
    if t > v: dice(im, 196, 34, ["LA ESTÁS", "USANDO MAL"], 84)
    if t > fin(54) - .3: texto(im, 96, 98, "!", 16, "gold", centro=True)
    return im


son(cuando(53, "Dicen"), "engranaje"); son(cuando(53, "Dicen") + 1, "engranaje"); son(cuando(54, "Lustig lo"), "zas"); son(cuando(54, "usando"), "pop", 1.2)


# ============ 8. EL FAVOR DE AL CAPONE ============
@lru_cache(None)
def despacho():
    im = Image.new("RGBA", (W, H), C["coal"]); d = lapiz(im); d.rectangle((250, 12, 356, 112), fill=C["gold"]); [d.rectangle((250, y, 356, y + 5), fill=C["choco"]) for y in range(12, 112, 9)]
    a = np.array(im); yy, xx = np.mgrid[:H, :W]; ray = ((yy + xx * .45) % 22 < 8) & (xx < 250) & (yy > 20) & ((xx + yy) % 2 == 0); a[ray] = C["slate"]; im = Image.fromarray(a); d = lapiz(im)
    d.rectangle((22, 34, 78, 104), fill=C["choco"], outline=C["ink"]); [d.rectangle((26, 38 + k * 22, 74, 56 + k * 22), fill=C["ink"]) for k in range(3)]; r = random.Random(7)
    for k in range(3):
        x = 28
        while x < 70: w = r.randint(3, 6); d.rectangle((x, 42 + k * 22, x + w - 1, 56 + k * 22), fill=C[r.choice(["wine", "brown", "pine", "tan"])]); x += w
    return im


def humo_puro(im, x, y, t):
    d = lapiz(im)
    for k in range(9): z = (t * .35 + k / 9) % 1; r = 1 + 5 * z; px = x + 10 * math.sin(z * 7 + 1) * z; d.ellipse((px - r, y - 80 * z - r, px + r, y - 80 * z + r), outline=C["grey"])


def tablero(im, y=170): d = lapiz(im); d.rectangle((0, y, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, y, W, y + 5), fill=C["tan"])


def s_capone(t):
    im = despacho().copy(); a = cuando(55, "Al Capone"); b = busto("capone", 0, parpadeo(t), 0, "normal"); pega(im, silueta(b, "ink") if t < a else b, 132, H - 138 - 0); tablero(im, 184)
    if t > a: humo_puro(im, 132 + 82, H - 48, t); texto(im, 26, 118, "AL", 16, "gold", sombra="ink"); texto(im, 26, 138, "CAPONE", 16, "cream", sombra="ink")
    return luz(im, 192, 110, 40 if t < a else 150, "ink", 120)


son(ini(55), "zas", .7); son(cuando(55, "Al Capone"), "golpe", 1)


def s_prestamo(t):
    im = despacho().copy(); g = cuando(56, "Los guardó"); q = sale(t - cuando(56, "cincuenta"), 1.0) if t > cuando(56, "cincuenta") else 0
    if t < g:
        pega(im, busto("lustig", 0, parpadeo(t), 1, "normal"), 6, H - 146); pega(im, busto("capone", 0, parpadeo(t, .8), -1, "normal"), 258, H - 146); humo_puro(im, 340, H - 60, t); tablero(im); pega(im, maletin(True), 250 - 134 * q, 132)
        if q: texto(im, 192, 30, "50.000 $", 24, "gold", centro=True, sombra="ink")
        return im
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["coal"]) for y in range(0, H, 24)]; d.rectangle((70, 24, 214, 168), fill=C["grey"], outline=C["ink"]); d.rectangle((82, 36, 202, 156), fill=C["ink"]); u = sale(t - g - .1, .5); pega(im, maletin(), 105, 92 - 60 * (1 - u)); c = cuando(56, "sin tocarlos")
    if t > c - .5: k = sale(t - c + .5, .4); d = lapiz(im); w = int(120 * k); d.rectangle((82, 36, 82 + w, 156), fill=C["slate"], outline=C["ink"]); (d.ellipse((120, 74, 164, 118), fill=C["grey"], outline=C["ink"]), [d.line((142, 96, 142 + 20 * math.cos(a + t), 96 + 20 * math.sin(a + t)), fill=C["ink"], width=2) for a in (0, 2.1, 4.2)]) if k >= 1 else None
    n = 1 + int((t - g) * 9); pega(im, calendario("DÍA", str(min(60, n * 2)), 78), 260, 60); return im


son(cuando(56, "cincuenta"), "moneda"); son(cuando(56, "cincuenta") + .3, "zas"); [son(cuando(56, "Los guardó") + k * .16, "papel", .22) for k in range(15)]; son(cuando(56, "sin tocarlos"), "cerrojo", 1.4)


def s_devuelve(t):
    im = despacho().copy(); q = sale(t - ini(57) - .2, .8) if t > ini(57) + .2 else 0; h = cuando(57, "«"); pega(im, busto("lustig", 0, parpadeo(t), 1, "pena"), 6, H - 146); s = 58; sur = t > cuando(58, "se encontró"); pega(im, busto("capone", 0, parpadeo(t, .8), -1, "susto" if sur else "normal"), 258, H - 146); humo_puro(im, 340, H - 60, t) if not sur else None; tablero(im); pega(im, maletin(True), 104 + 60 * q, 132)
    if h < t < ini(58): dice(im, 74, 20, ["HA SALIDO MAL.", "LO SIENTO."], 18)
    if t > ini(58): aguja(im, 192, 84, .85 if t < cuando(58, "se encontró") else .85 - .75 * sale(t - cuando(58, "se encontró"), .8), "NO", "SÍ", 30, "¿MIENTE?")
    if t > cuando(58, "hombre honrado"): halo(im, 66, 66 + 2 * math.sin(t * 4), t)
    return im


son(ini(57) + .2, "zas"); son(cuando(57, "«"), "pop"); son(cuando(58, "se encontró"), "caida", .8); son(cuando(58, "hombre honrado"), "brillo")


def s_cincomil(t):
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["choco"], width=2) for y in range(0, H, 27)]; im = luz(im, 192, 100, 110 if t < ini(60) else 78, "ink", 70); e = cuando(60, "timo") if t > ini(60) else 1e9
    for k in range(5): tt = ini(59) + .3 + k * .22; pega(im, fajo(3), 92 + k * 42 - (k % 2) * 3, 96 - 160 * (1 - rebote(t - tt, .4))) if t > tt else None
    texto(im, 192, 42, "5.000 $", 24, "gold", centro=True, sombra="ink") if t > cuando(59, "cinco") else None; sella(im, "EL TIMO", t, e, 192, 142, ang=6); return tiembla(im, t, e + .1)


[son(ini(59) + .45 + k * .22, "golpe", .5) for k in range(5)]; son(cuando(60, "timo") + .1, "sello", 1.6)


def s_sinpapeles(t):
    im = Image.new("RGBA", (W, H), C["pine"]); d = lapiz(im); [d.rectangle((x, 0, x + 10, 188), fill=C["coal"]) for x in range(0, W, 28)]; suelo(im, 188, "choco"); g = ini(62); q = t - cuando(61, "No hay")
    pega(im, archivador(sale(q + .3, .5) if q > -.3 else 0, "CAPONE"), 60, 30)
    if q > 0: x, y = 112 + 50 * q + 14 * math.sin(t * 6), 100 - 36 * q + 10 * math.sin(t * 9); al = 5 if int(t * 14) % 2 else 2; d = lapiz(im); d.polygon([(x, y), (x - 6, y - al), (x - 5, y + 3)], fill=C["cream"], outline=C["ink"]); d.polygon([(x, y), (x + 6, y - al), (x + 5, y + 3)], fill=C["cream"], outline=C["ink"])
    if t < g:
        entra(im, placa("PAPELES: 0", "white", "red"), t, cuando(61, "papel"), 220, 60, 170) if q > 0 else None; texto(im, 268, 100, "¿?", 24, "gold", centro=True, sombra="ink") if t < cuando(61, "No hay") else None
        return im
    im = rayos(int(t * 8) % 24, "navy", "dusk").copy(); pistas(im, t, g, "CAPONE: ¿?", 96); return im


son(cuando(61, "No hay") - .3, "cajon", 1.2); son(cuando(61, "papel"), "pop"); son(ini(62), "zas"); son(ini(62) + .6, "papel", 1.3)


# ============ 9. LA CAÍDA ============
def s_documentado(t):
    im = mesa().copy(); pega(im, amplia(carpeta("LUSTIG", 118, 80), 2) if 0 else carpeta("CASO LUSTIG", 190, 118), 97, 40 + 150 * (1 - sale(t - ini(63) + .1, .3))); s = cuando(63, "documentado"); sella(im, "DOCUMENTADO", t, s, 192, 128, "green", 7); return tiembla(im, t, s + .1)


son(ini(63), "papel", 1.4); son(cuando(63, "documentado") + .1, "sello", 1.6)


def s_imprenta(t):
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im)
    for y in range(0, 170, 12): [d.rectangle((x + (y // 12 % 2) * 12, y, x + 22 + (y // 12 % 2) * 12, y + 10), outline=C["ink"]) for x in range(-12, W, 24)]
    im = luz(im, 200, 100, 150, "ink", 120); suelo(im, 186, "coal"); d = lapiz(im); d.line((192, 0, 192, 18), fill=C["gold"]); d.polygon([(176, 26), (208, 26), (198, 16), (186, 16)], fill=C["gold"], outline=C["ink"]); g = t * 5
    d.rectangle((120, 62, 262, 186), fill=C["slate"], outline=C["ink"]); d.rectangle((126, 68, 256, 78), fill=C["grey"])
    for cx, cy, r in ((158, 106, 22), (214, 106, 22), (186, 146, 16)):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C["grey"], outline=C["ink"]); d.ellipse((cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6), fill=C["coal"]); [d.line((cx, cy, cx + (r - 3) * math.cos(g * (1 if cx != 214 else -1) + a), cy + (r - 3) * math.sin(g * (1 if cx != 214 else -1) + a)), fill=C["ice"], width=2) for a in (0, 2.09, 4.19)]
    d.rectangle((258, 150, 384, 156), fill=C["tan"], outline=C["ink"]); [d.ellipse((x, 156, x + 8, 164), fill=C["grey"], outline=C["ink"]) for x in range(264, 384, 18)]
    for k in range(5): x = 250 + ((t * 46 + k * 34) % 170); pega(im, dolar(), x, 134) if x < 400 else None
    d = lapiz(im); d.rectangle((236, 118, 262, 160), fill=C["slate"], outline=C["ink"]); pega(im, persona("lustig", "senala", brazo=2 if int(t * 5) % 2 else 0), 58, 116); texto(im, 192, 34, "FALSOS", 16, "red", centro=True, sombra="ink") if t > cuando(64, "falsificación") else None; return im


[son(ini(64) + k * .4, "engranaje", .8) for k in range(9)]; son(cuando(64, "falsificación"), "sello")
EEUU = [(20, 20), (28, 14), (60, 18), (110, 20), (150, 22), (165, 18), (172, 28), (190, 30), (200, 40), (206, 30), (222, 34), (236, 26), (250, 24), (262, 12), (270, 16), (264, 30), (256, 38), (254, 50), (246, 60), (240, 74), (244, 84), (232, 98), (222, 106), (226, 120), (232, 136), (226, 140), (216, 124), (210, 112), (196, 112), (184, 116), (176, 112), (160, 118), (150, 128), (152, 142), (142, 138), (132, 122), (122, 118), (112, 122), (100, 108), (84, 104), (66, 106), (52, 100), (40, 96), (30, 80), (20, 60), (16, 40)]


@lru_cache(None)
def mapa_eeuu():
    im = Image.new("RGBA", (W, H), C["navy"]); [lapiz(im).line((0, y, W, y), fill=C["blue"]) for y in range(8, H, 12)]; c = capa(); P = [(50 + x * 1.02, 16 + y * 1.06) for x, y in EEUU]; d = lapiz(c); d.polygon(P, fill=C["sand"]); m = np.array(c)[..., 3] > 0
    for a in ((130, 20, 130, 150), (176, 30, 176, 140), (220, 40, 220, 130), (90, 20, 90, 120), (50, 66, 300, 66), (50, 96, 300, 96)): d.line([a[:2], a[2:]], fill=C["tan"])
    a = np.array(c); a[~m] = 0; im.alpha_composite(contorno(contorno(Image.fromarray(a), "cream"))); return im


def s_eeuu(t):
    im = mapa_eeuu().copy(); o = (188, 80); a = cuando(65, "pasó"); r = random.Random(9); n = 34
    for k in range(n):
        an, rr = r.uniform(0, 6.28), r.uniform(20, 105); x, y = o[0] + rr * 1.2 * math.cos(an), o[1] + rr * .55 * math.sin(an); q = cl((t - a - k * .07) / .5); x, y = max(70, min(300, x)), max(34, min(136, y))
        if q > 0: pega(im, billete(), o[0] + (x - o[0]) * q - 10, o[1] + (y - o[1]) * q - 6 - 20 * math.sin(math.pi * q))
    pega(im, pin(), o[0] - 8, o[1] - 24 - 60 * (1 - rebote(t - ini(65), .5))); texto(im, o[0], o[1] + 6, "NEBRASKA", 8, "wine", "cream", centro=True) if t < a + .5 else None; an = min(1935, 1930 + int((t - a) * 2.2)) if t > a else 1930; pega(im, placa(str(an), "ink", "gold", t=16), 296, 156 if 0 else 148); return im


son(ini(65) + .2, "pop", 1.2); [son(cuando(65, "pasó") + k * .14, "papel", .6) for k in range(17)]


def s_detencion(t):
    im = cielo("noche").copy(); pega(im, rascacielos(8, 420, 150, "ink", "gold", (60, 140)), 0, 38); suelo(im, 186, "slate"); s = cuando(66, "lo detuvo"); k = cuando(66, "Llevaba"); d = lapiz(im)
    if t < k:
        entra(im, placa("NUEVA YORK, MAYO DE 1935", "ink", "cream"), t, ini(66) + .1, 84, 12, 0, -40)
        if t > s:
            for x in (20, 364): d.polygon([(x, 150), (172, 96), (212, 96), (212, 186), (172, 186)], fill=C["cream"]) if 0 else None
            im = luz(im, 192, 146, 60, "ink", 60)
        x = 164; pega(im, persona("lustig", "anda" if t < s else "pie", int(t * 8)), x - max(0, (s - t)) * 40, 116); lapiz(im)
        for j, (xx, iz) in enumerate(((84, False), (44, False), (244, True), (284, True))): entra(im, persona("agente", "senala", izq=iz), t, s - .15 + j * .08, xx, 116, 140 if iz else -140)
        if t > s + .1: texto(im, 192, 84, "¡QUIETO!", 16, "white", centro=True, sombra="ink")
        return im
    im = rayos(int(t * 10) % 24, "navy", "blue").copy(); pega(im, gira(llave(4), 14 * math.sin(t * 3)), 96, 46 - 130 * (1 - rebote(t - k, .7))); destello(im, 132 + int(t * 5) % 3 * 50, 78, t); return im


son(cuando(66, "lo detuvo") - .1, "pito", 1); [son(cuando(66, "Llevaba") + .15 + k * .3, "llaves", .9) for k in range(3)]


@lru_cache(None)
def metro():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im)
    for y in range(0, 190, 9): [d.rectangle((x + (y // 9 % 2) * 9, y, x + 16 + (y // 9 % 2) * 9, y + 7), fill=C["white" if (x + y) % 5 else "cream"]) for x in range(-18, W, 18)]
    d.rectangle((84, 12, 300, 42), fill=C["navy"], outline=C["gold"], width=3); texto(im, 193, 23, "TIMES SQUARE", 16, "white", None, True); [d.rectangle((x, 48, x + 5, 53), fill=C[("red", "blue")[x // 8 % 2]]) for x in range(0, W, 8)]
    for c in range(7):
        for r in range(2): x, y = 26 + c * 48, 64 + r * 60; d.rectangle((x, y, x + 44, y + 56), fill=C["green"], outline=C["ink"]); d.rectangle((x + 4, y + 4, x + 40, y + 8), fill=C["pine"]); d.rectangle((x + 4, y + 11, x + 40, y + 14), fill=C["pine"]); d.ellipse((x + 34, y + 28, x + 39, y + 33), fill=C["gold"], outline=C["ink"]); texto(im, x + 8, y + 40, str(301 + c + r * 7), 8, "cream", None)
    return suelo(im, 188, "slate")


def s_metro(t):
    im = metro().copy(); a, b = cuando(67, "taquilla"), ini(68); q = sale(t - ini(67) - .1, 1.4); x, y = 26 + 3 * 48, 64; d = lapiz(im); gx = -60 + (x + 34 + 60) * q; ab = t > b - .25
    if t < b - .25: pega(im, llave(), gx - 4, y + 20 + 30 * (1 - q)); d = lapiz(im); d.rectangle((x - 1, y - 1, x + 45, y + 57), outline=C["red"], width=2) if t > a else None; return im
    c = capa(); d = lapiz(c); d.rectangle((0, 0, W, H), fill=C["green"]); d.rectangle((52, 14, 332, 176), fill=C["ink"], outline=C["gold"]); d.rectangle((52, 160, 332, 176), fill=C["pine"]); f, p = cuando(68, "cincuenta"), cuando(68, "planchas")
    for k in range(18):
        if t > f - .2 + k * .05: col, fil = k % 5, k // 5; pega(c, fajo(3), 62 + col * 33 + (fil % 2) * 4, 140 - fil * 21 - 0)
    if t > f + .5: texto(c, 142, 32, "50.000 $", 16, "gold", centro=True, sombra="ink")
    if t > p:
        for k in (0, 1): z = capa(64, 38); e = lapiz(z); e.rectangle((1, 1, 62, 36), fill=C["grey"]); e.rectangle((5, 5, 58, 32), outline=C["ice"]); texto(z, 32, 15, "001", 8, "ice", None, True); entra(c, contorno(z), t, p + k * .15, 256 - k * 6, 120 - k * 30, 140); destello(c, 300, 100, t)
    q = sale(t - b + .25, .4); c = c.crop((192 - int(192 * q) or 0, 0, 192 + int(192 * q) or 1, H)) if q < 1 else c; pega(im, c, 192 - c.width // 2, 0); return im


son(ini(67) + .1, "zas"); [son(ini(67) + k * .33, "paso", .8) for k in range(5)]; son(cuando(67, "taquilla"), "llaves"); son(ini(68) - .3, "cerrojo", 1.4); [son(cuando(68, "cincuenta") - .2 + k * .1, "papel", .6) for k in range(9)]; son(cuando(68, "planchas") + .1, "golpe"); son(cuando(68, "planchas") + .25, "golpe", .8)


@lru_cache(None)
def celda():
    im = Image.new("RGBA", (W, H), C["slate"]); d = lapiz(im)
    for y in range(0, 190, 16): [d.rectangle((x + (y // 16 % 2) * 16, y, x + 30 + (y // 16 % 2) * 16, y + 14), outline=C["coal"]) for x in range(-16, W, 32)]
    d.rectangle((270, 24, 334, 78), fill=C["ink"]); im.paste(cielo("noche").crop((40, 10, 100, 60)), (272, 26)); [d.rectangle((x, 24, x + 3, 78), fill=C["grey"]) for x in range(280, 334, 13)]; suelo(im, 186, "coal"); return im


def s_celda(t):
    im = celda().copy(); d = lapiz(im); e = cuando(69, "fingió"); entra(im, calendario("SEPT.", "1", 62), t, ini(69), 16, 16, 0, -80); j = cuando(69, "un día antes"); entra(im, placa("JUICIO: MAÑANA", "white", "red"), t, j, 100, 10, 0, -70)
    en_ = cuando(69, "enfermo"); g = t > en_ + .5; tos = e < t < en_ + .4 and int(t * 6) % 3 == 0; d.rectangle((74, 96, 82, 188), fill=C["grey"], outline=C["ink"]); d.rectangle((74, 104, 160, 110), fill=C["grey"], outline=C["ink"]); d.rounded_rectangle((84, 88, 186, 160), 8, fill=C["white"], outline=C["ink"])
    pega(im, busto("lustig", .7 if tos else 0, "guiño" if g else True if t > e else parpadeo(t), 0, "pillo" if g else "pena", rubor=t > e), 78, 34 + (2 if tos else 0)); d = lapiz(im); d.polygon([(76, 150), (100, 134), (176, 134), (300, 146), (300, 178), (76, 178)], fill=C["tan"], outline=C["ink"]); [d.line((x, 138, x + 6, 177), fill=C["brown"]) for x in range(96, 300, 22)]; d.rectangle((300, 128, 307, 188), fill=C["grey"], outline=C["ink"])
    if t > e: d.line((146, 111, 162, 104), fill=C["ink"], width=4); d.line((146, 111, 161, 104), fill=C["white"], width=2); d.rectangle((160, 102, 163, 105), fill=C["red"]); pega(im, persona("poli", "pie", izq=True), 316, 114); (dice(im, 178, 62, ["COF, COF..."], 6) if not g else destello(im, 164, 86, t))
    return im


son(ini(69), "papel"); son(cuando(69, "un día antes"), "pop"); son(cuando(69, "fingió"), "pop"); son(cuando(69, "enfermo") + .5, "brillo")


@lru_cache(None)
def fachada():
    im = capa(200, 460); d = lapiz(im); d.rectangle((0, 0, 200, 460), fill=C["brown"]); r = random.Random(6)
    for y in range(0, 460, 8): [d.line((x + (y // 8 % 2) * 8, y, x + 11 + (y // 8 % 2) * 8, y), fill=C["choco"]) for x in range(-8, 200, 16)]
    for y in range(24, 440, 50):
        for x in (18, 74, 130): d.rectangle((x, y, x + 34, y + 32), fill=C["gold" if r.random() < .4 else "ink"], outline=C["choco"]); [d.line((x + k, y, x + k, y + 32), fill=C["grey"]) for k in (8, 17, 26)]; d.rectangle((x - 3, y + 33, x + 37, y + 36), fill=C["sand"])
    d.rectangle((0, 0, 200, 6), fill=C["sand"]); return im


def s_fuga(t):
    a = ini(70); q = cl((t - a) / (fin(70) - a + .3)); im = cielo("noche").copy(); d = lapiz(im); d.ellipse((30, 20, 72, 62), fill=C["cream"]); pega(im, rascacielos(12, 420, 180, "navy", "gold", (60, 160)), 0, 60 - 30 * q); cam = 230 * q; pega(im, fachada(), 150, 8 - cam); d = lapiz(im); y = 34 + 96 * q; sx = 262 + 5 * math.sin(t * 2.4)
    d.line([(262, max(0, 60 - cam)), (sx, y + 24), (sx - 3, H)], fill=C["cream"], width=2); [d.rectangle((sx - 3, yy, sx + 1, yy + 3), fill=C["ice"]) for yy in range(int(y + 40), H, 26)]
    p = persona("lustig", "senala", brazo=10 + (3 if int(t * 5) % 2 else 0)); pega(im, p, sx - 46, y + 8 + (2 if int(t * 5) % 2 else 0)); suelo(im, 420 - cam + 8, "slate") if 420 - cam + 8 < H else None
    if q > .8:
        for k, w in enumerate("ab"): pega(im, persona(w, "pie"), 40 + k * 44, 420 - cam + 8 - 72); texto(im, 62 + k * 44, 420 - cam - 78, "?", 8, "white")
    entra(im, placa("MANHATTAN", "ink", "cream"), t, cuando(70, "Manhattan"), 16, 84, -110); return im


son(ini(70), "zas"); [son(ini(70) + .3 + k * .4, "cuerda", .8) for k in range(10)]


def s_pittsburgh(t):
    im = cielo("alba").copy(); pega(im, rascacielos(21, 420, 110, "blue", "cream", (30, 80)), 0, 60); d = lapiz(im); olas(im, 166, t, "blue", "sky"); d = lapiz(im); d.rectangle((0, 146, W, 153), fill=C["gold"], outline=C["ink"])
    for x0 in (0, 192): [d.line((x0 + 96 + 96 * math.cos(math.pi * k / 12), 146 - 46 * math.sin(math.pi * k / 12), x0 + 96 + 96 * math.cos(math.pi * (k + 1) / 12), 146 - 46 * math.sin(math.pi * (k + 1) / 12)), fill=C["gold"], width=4) for k in range(12)]; [d.line((x0 + x, 146, x0 + x, 146 - 46 * math.sqrt(max(0, 1 - ((x - 96) / 96) ** 2))), fill=C["gold"]) for x in range(12, 190, 14)]
    c = cuando(71, "Lo cazaron"); n = min(27, 1 + int(27 * cl((t - ini(71)) / (c - ini(71) - .1)))); pega(im, calendario("DÍA", str(n), 70), 24, 14); x = 160 + 20 * (t - ini(71)); pega(im, persona("lustig", "anda" if t < c else "pie", int(t * 9)), x if t < c else 160 + 20 * (c - ini(71)), 76)
    entra(im, placa("PITTSBURGH", "ink", "cream"), t, cuando(71, "Pittsburgh"), 252, 20, 130); sella(im, "CAZADO", t, c + .5, 216, 60, ang=7); pega(im, esposas(), 190, 154 if 0 else 118) if t > c + .5 else None; return tiembla(im, t, c + .6)


[son(ini(71) + k * .06, "tic", .7) for k in range(22)]; son(cuando(71, "Lo cazaron") + .6, "sello", 1.5); son(cuando(71, "Lo cazaron") + .75, "cerrojo", 1.2)


def s_alcatraz(t):
    im = cielo("noche").copy(); m = cuando(72, "Murió"); f = capa(); e = lapiz(f); a0 = t * 1.1; fx, fy = 120, 54
    for s in (0, math.pi): e.polygon([(fx, fy), (fx + 420 * math.cos(a0 + s - .12), fy + 90 * math.sin(a0 + s - .12)), (fx + 420 * math.cos(a0 + s + .12), fy + 90 * math.sin(a0 + s + .12))], fill=C["gold"])
    a = np.array(f); yy, xx = np.mgrid[:H, :W]; a[(xx + yy) % 2 == 0] = 0; im.alpha_composite(Image.fromarray(a)); c = capa(300, 110); d = lapiz(c); d.polygon([(0, 109), (24, 74), (60, 62), (240, 60), (276, 78), (299, 109)], fill=C["choco"]); d.polygon([(24, 74), (60, 62), (240, 60), (250, 66), (60, 70)], fill=C["pine"]); d.rectangle((92, 24, 236, 62), fill=C["cream"]); d.rectangle((92, 24, 236, 28), fill=C["sand"]); [d.rectangle((x, y, x + 4, y + 7), fill=C["ink" if (x + y) % 5 else "gold"]) for x in range(98, 232, 10) for y in (33, 47)]; d.rectangle((72, 10, 82, 64), fill=C["white"]); d.rectangle((70, 4, 84, 11), fill=C["gold"]); d.rectangle((72, 0, 82, 4), fill=C["red"]); pega(im, contorno(c), 42, 48)
    olas(im, 154, t, "navy", "blue", 12)
    if t > cuando(72, "Alcatraz"): texto(im, 192, 14, "ALCATRAZ", 16, "cream", centro=True, sombra="ink")
    if t < cuando(72, "Alcatraz"): texto(im, 192, 14, "20 AÑOS", 24, "gold", centro=True, sombra="ink")
    if t > m: rejas(im, rebote(t - m, .5)); entra(im, placa("1890 - 1947" if 0 else "1947", "ink", "cream", t=16), t, cuando(72, "1947"), 154, 84, 0, -120)
    return tiembla(im, t, m + .2)


son(ini(72) + .2, "golpe"); son(cuando(72, "Alcatraz"), "ola", 1); son(cuando(72, "Murió") + .2, "golpe", 1.4); son(cuando(72, "Murió") + .25, "cerrojo", 1.4)


def s_certificado(t):
    a = ini(73); im = mesa().copy(); c = capa(250, 150); d = lapiz(c); d.rectangle((1, 1, 248, 148), fill=C["cream"]); d.rectangle((5, 5, 244, 144), outline=C["sand"]); texto(c, 125, 12, "CERTIFICADO DE DEFUNCIÓN", 8, "ink", None, True); d.line((12, 25, 238, 25), fill=C["tan"]); o = cuando(73, "oficio"); v = cuando(73, "«"); f = cuando(73, "y falsificador")
    for k, (l, s) in enumerate((("NOMBRE", "ROBERT V. MILLER"), ("FECHA", "11 MARZO 1947"))): texto(c, 14, 34 + k * 24, l, 8, "grey", None); texto(c, 90, 34 + k * 24, s, 8, "ink", None); d.line((88, 46 + k * 24, 236, 46 + k * 24), fill=C["sand"])
    texto(c, 14, 84, "OFICIO", 8, "wine" if t > o else "grey", None); s1 = "APRENDIZ DE VENDEDOR"[:max(0, int((t - v) * 16))]; s2 = "...Y FALSIFICADOR"[:max(0, int((t - f + .2) * 18))]; texto(c, 74 if 0 else 78, 84, s1, 8, "ink", None) if s1 else None; texto(c, 78, 104, s2, 8, "red", None) if s2 else None; d.line((76, 96, 240, 96), fill=C["sand"]); d.line((76, 116, 240, 116), fill=C["sand"])
    if t > o: d.rectangle((8, 78, 243, 122), outline=C["red"], width=2)
    pega(im, contorno(c), 67, 18 + 180 * (1 - sale(t - a + .1, .4)) - 4 * cl((t - a) / 6)); return im


son(ini(73), "papel", 1.4); son(cuando(73, "oficio"), "tacha"); [son(cuando(73, "«") + k * .075, "tecla", 1) for k in range(20)]; [son(cuando(73, "y falsificador") - .2 + k * .07, "tecla", 1.1) for k in range(16)]


# ============ 10. EL DETALLE ============
def s_telon2(t):
    im = paris(t, h=150, tx=192); telon(im, 1, t); im = luz(im, 192, 130, 62, "ink", 50); pega(im, amplia(persona("anfitrion", "senala" if t > cuando(74, "prometí") else "pie", brazo=8), 2) if 0 else persona("anfitrion", "senala" if t > cuando(74, "prometí") else "pie", brazo=9), 166, 124); texto(im, 192, 78, "EL DETALLE", 16, "gold", centro=True, sombra="ink"); return im


son(ini(74), "foco", 1.2)


def s_quien(t):
    im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); im = luz(im, 192, 100, 150, "ink", 120)
    for k, s in enumerate((periodico(["1925"], 60, 66), busto("poli").crop((14, 0, 106, 92)), libro(["¿?"], "wine", 50, 66), persona("agente"))): z = 36 if k != 1 else 20; x = 30 + k * 88 - (8 if k == 1 else 0); q = ini(75) + .2 + k * .25; entra(im, silueta(s, "ink", "grey"), t, q, x, 70 + (66 - min(92, s.height)) // 2, 0, 160); texto(im, x + s.width // 2, 44 + 3 * math.sin(t * 3 + k), "?", 24, "gold", centro=True, sombra="ink") if t > q + .3 else None
    texto(im, 192, 14, "¿QUIÉN LO CONTÓ PRIMERO?", 8, "white", centro=True); return im


[son(ini(75) + .2 + k * .25, "zas", .7) for k in range(4)]


def s_prensa(t):
    im = mesa().copy(); a = ini(76); T4 = (["LE JOURNAL", "1925"], ["LE PETIT", "PARIS 1925"], ["LA GAZETTE", "1925"], ["LE SOIR", "1925"], ["LE MATIN", "1925"], ["L'HEURE", "1925"])
    for k in range(6):
        tt = a + k * .42
        if t > tt: p = gira(periodico(T4[k], 110, 100), (-8, 6, -4, 9, -11, 3)[k]); pega(im, p, (30, 214, 122, 40, 220, 128)[k] - 10, (24, 14, 40, 60, 62, 34)[k] - 160 * (1 - sale(t - tt, .2)))
    pega(im, lupa(24), 150 + 90 * math.sin(t * 2.3), 60 + 30 * math.cos(t * 1.7)) if t < cuando(76, "nadie") else None; sella(im, "NI UNO", t, cuando(76, "ninguno"), 192, 100, ang=8, tam=24); return tiembla(im, t, cuando(76, "ninguno") + .1)


[son(ini(76) + k * .42, "papel", 1.3) for k in range(6)]; son(cuando(76, "ninguno") + .1, "sello", 1.6)


def s_policia(t):
    im = comisaria().copy(); n = cuando(77, "tampoco"); pega(im, archivador(sale(t - ini(77) - .5, .5) if t > ini(77) + .5 else 0, "TORRE"), 30, 30); pega(im, busto("poli", 0, parpadeo(t), -1, "normal" if t < n else "susto"), 210, H - 138); entra(im, placa("INFORMES: 0", "white", "red"), t, cuando(77, "ningún"), 146, 52, 0, -70); lapiz(im); return im


son(ini(77) + .5, "cajon", 1.2); son(cuando(77, "ningún"), "pop", 1.2)


def s_cargos(t):
    im = mesa().copy(); a = ini(78); j = cuando(78, "relacionado"); c = capa(270, 142); d = lapiz(c); d.rectangle((1, 1, 268, 140), fill=C["cream"]); d.rectangle((1, 1, 268, 18), fill=C["wine"]); texto(c, 135, 7, "CARGOS CONTRA LUSTIG", 8, "white", None, True)
    for k, (s, tt) in enumerate((("FALSIFICACIÓN", a + .3), ("FUGA", a + .7), ("LA TORRE", j))):
        y = 32 + k * 36; d.rectangle((14, y, 34, y + 20), outline=C["ink"], width=2); texto(c, 46, y + 3, s, 16, "ink" if k < 2 or t < j else "red", None); d.line((12, y + 28, 256, y + 28), fill=C["sand"])
        if t > tt and k < 2: visto(c, 25, y + 9, 10, 4)
    pega(im, contorno(c), 57, 22 + 170 * (1 - sale(t - a + .1, .3))); sella(im, "NUNCA", t, j + .25, 282, 116, ang=8); return tiembla(im, t, j + .35)


son(ini(78) + .3, "tacha", .8); son(ini(78) + .7, "tacha", .8); son(cuando(78, "relacionado") + .35, "sello", 1.5)


def s_linea(t):
    a, l, tr, m = ini(79), cuando(79, "un libro"), cuando(79, "Treinta"), ini(80); X = lambda y: 60 + (y - 1925) * 15; P = [(a, 1925), (a + .9, 1926), (l - .1, 1959), (tr, 1959), (tr + 2.4, 1941), (m, 1941), (m + .4, 1947), (fin(80) + 9, 1947)]; ce = interp(t, P); im = degradado([(0, "ink"), (90, "navy"), (170, "dusk")]); ox = W // 2 - X(ce); z = 1; d = lapiz(im)
    d.rectangle((0, 130, W, 134), fill=C["gold"]); [((d.rectangle((X(y) + ox, 124 if y % 5 == 0 else 128, X(y) + ox + 1, 140 if y % 5 == 0 else 136), fill=C["cream"])), texto(im, X(y) + ox, 142, str(y), 8, "cream", centro=True) if y % 5 == 0 else None) for y in range(1915, 1976)]; pega(im, torre_c(80), X(1925) + ox - 18, 48); texto(im, X(1925) + ox, 156, "¿LA VENTA?", 8, "gold", centro=True)
    pega(im, esposas(), X(1935) + ox - 26, 96); texto(im, X(1935) + ox, 156, "DETENIDO", 8, "ice", centro=True); g = capa(40, 46); e = lapiz(g); e.rounded_rectangle((3, 2, 36, 44), 12, fill=C["grey"]); e.rectangle((3, 24, 36, 45), fill=C["grey"]); texto(g, 20, 14, "D.E.P"[:3] if 0 else "+", 16, "coal", None, True); pega(im, contorno(g), X(1947) + ox - 20, 84); texto(im, X(1947) + ox, 156, "MUERE", 8, "ice", centro=True)
    if t > l - .1: b = libro(["EL HOMBRE", "QUE", "VENDIÓ LA", "TORRE"], "wine", 88, 100, "1961"); pega(im, b, X(1961) + ox - 44, 26 - 150 * (1 - rebote(t - l + .1, .6)))
    if tr < t < m + .2: k = sale(t - tr, 1.8); x0, x1 = X(1925) + ox, X(1925) + ox + (X(1961) - X(1925)) * k; d = lapiz(im); d.line((max(-5, x0), 34, x1, 34), fill=C["red"], width=4); d.rectangle((x1 - 2, 26, x1 + 2, 42), fill=C["red"]); d.rectangle((x0 - 2, 26, x0 + 2, 42), fill=C["red"]); texto(im, 192, 12, f"{int(36 * k)} AÑOS", 16, "gold", centro=True, sombra="ink")
    return tiembla(im, t, l + .15)


son(ini(79) + .9, "zas"); son(cuando(79, "un libro") + .15, "golpe", 1.3); [son(cuando(79, "Treinta") + k * .06, "tic", .8) for k in range(28)]; son(ini(80) + .1, "golpe", .8)


def s_agente(t):
    im = cielo("noche").copy(); pega(im, rascacielos(30, 420, 120, "ink", "gold", (40, 100)), 0, 40); im = tinte(im, "ink", .3); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["brown"], outline=C["ink"]); d.rectangle((0, 150, W, 155), fill=C["tan"]); n, v = cuando(81, "Nueva York"), cuando(81, "pero que")
    pega(im, amplia(persona("agente", "senala", brazo=-4 + (2 if int(t * 7) % 2 else 0)), 2), 0, 38); d = lapiz(im); d.rectangle((0, 156, W, H), fill=C["brown"]); d.polygon([(80, 156), (90, 128), (150, 128), (160, 156)], fill=C["coal"], outline=C["ink"]); d.rectangle((96, 96, 144, 130), fill=C["white"], outline=C["ink"]); [d.line((100, 101 + k * 4, 100 + (38 * cl((t - ini(81)) * 1.3 - k)), 101 + k * 4), fill=C["grey"]) for k in range(7) if t - ini(81) > k / 1.3]; [d.ellipse((94 + k * 10, 142, 100 + k * 10, 147), fill=C["cream"]) for k in range(6)]
    b = bocadillo(180, 104, 10, True, True); c = paris(t, h=88, tx=90, base=100).crop((0, 0, 168, 92)) if t > v else None; o = lapiz(b)
    if c is None:
        c = Image.new("RGBA", (168, 92), C["navy"]); pega(c, rascacielos(8, 200, 60, "ink", "gold", (20, 54)), 0, 32); pega(c, persona("lustig", izq=True), 72, 20); pega(c, persona("agente", "senala"), 18, 20); texto(c, 126, 8, "1935", 8, "white", centro=True)
    else:
        k = sale(t - v - .3, .8) if t > v + .3 else 0; c = tinte(c, "grey", .85 * k); texto(c, 134, 8, "1925", 8, "white", centro=True); texto(c, 84, 34, "???", 24, "white", centro=True, sombra="ink") if k > .8 else None
    b.paste(c, (7, 7)); pega(im, b, 176, 10); return im


[son(ini(81) + k * .15, "tecla", .7) for k in range(34)]; son(cuando(81, "pero que") + .3, "caida")


def s_fantasma(t):
    a = cuando(82, "Nadie"); f = ini(83); im = rayos(int(t * 8) % 24, "pine", "green").copy(); im = tinte(im, "ink", .5 * cl((t - a) / 2)) if t > a else im; b = busto("poisson", 0, parpadeo(t), 0, "normal"); k = cl((t - a) / 2.2) if t > a else 0
    if t < f:
        if k: x = np.array(b); by = np.tile(BAYER, (36, 31))[:140, :120]; x[(by < k * 1.05) & (x[..., 3] > 0)] = 0; s = np.array(silueta(b, "ink", "white")); m = (s[..., :3] == C["white"][:3]).all(-1) & (((np.indices(m0 := s.shape[:2])[0] + np.indices(m0)[1] + int(t * 8)) // 3 % 2) == 0); x[m] = C["white"]; b = Image.fromarray(x)
        pega(im, b, 132, H - 144); texto(im, 192, 16, "ANDRÉ POISSON", 16, "cream", centro=True, sombra="ink"); entra(im, placa("PRUEBAS DE QUE EXISTIÓ: 0", "white", "red"), t, cuando(82, "rastro"), 88, 40, 0, -60); return im
    im = fondo_mar(t); q = t - f; pega(im, amplia(pez(ojo=0), 2), 132 + 3 * math.sin(t * 2), 72 + 4 * math.sin(t * 2.4)); humo(im, 192, 110, q, .5); texto(im, 192, 36, "SEÑOR PEZ", 16, "gold", centro=True, sombra="ink") if t > cuando(83, "llamaba") else None; return im


son(cuando(82, "Nadie"), "caida"); son(cuando(82, "rastro"), "pop"); son(ini(83), "burbujas", 1.2)


def s_origen(t):
    im = Image.new("RGBA", (W, H), C["cream"]); d = lapiz(im); r = random.Random(3); d.polygon([(40, 60), (90, 26), (170, 34), (236, 30), (292, 64), (252, 104), (180, 118), (96, 108)], fill=C["peach"], outline=C["tan"]); d.polygon([(96, 108), (180, 118), (252, 104), (292, 64), (384, 80), (384, 190), (60, 190), (40, 140)], fill=C["mint"], outline=C["tan"])
    [pega(im, montes(k, "tan", "cream", (8, 14)).crop((0, 100, 60, 140)), x, y) for k, x, y in ((1, 200, 8), (4, 60, 148), (6, 120, 150))]; d.line([(0, 170), (90, 160), (190, 156), (260, 162), (384, 150)], fill=C["blue"], width=5, joint="curve"); d.ellipse((128, 70, 134, 76), fill=C["ink"]); texto(im, 131, 80, "PRAGA", 8, "ink", None, True); d.rectangle((0, 0, W - 1, H - 1), outline=C["tan"], width=5); h, v = cuando(85, "Hostinné"), cuando(86, "Viena") if t > ini(86) - .2 else 1e9
    if t > h: pega(im, pin("red"), 204, 36 - 80 * (1 - rebote(t - h, .5))); texto(im, 212, 62, "HOSTINNÉ", 8, "wine", "white", centro=True)
    if t > v: pega(im, pin("blue"), 248, 128 - 120 * (1 - rebote(t - v, .5))); texto(im, 256, 154, "VIENA", 8, "blue", "white", centro=True)
    if t < h: k = sale(t - ini(84) + .1, .3); pega(im, silueta(busto("lustig"), "ink", "white"), 250, H - 134 * k); texto(im, 311, H - 90, "?", 24, "white", centro=True)
    if ini(85) + .2 < t: entra(im, ficha([("DICE:", "grey"), "HOSTINNÉ"], 100, 52, titulo="CÁRCEL"), t, ini(85) + .2, 16, 118 if 0 else 96, -130)
    if t > ini(86) - .1: entra(im, ficha([("DICE:", "grey"), ("VIENA", "blue")], 90, 52, titulo="1931", cab="blue"), t, ini(86) - .1, 282, 70, 120)
    return im


son(ini(84), "zas"); son(ini(85) + .2, "papel", 1.2); son(cuando(85, "Hostinné") + .15, "pop", 1.2); son(ini(86) - .1, "papel", 1.2); son(cuando(86, "Viena") + .15, "pop", 1.2)


def s_biografia(t):
    im = pizarra().copy(); a = cuando(86, "Hay una"); n = ini(87); entra(im, libro(["LA VIDA", "DE", "LUSTIG"], "blue", 84, 104), t, a, 40, 40, 0, 170)
    for k, (s, tt) in enumerate((("SU CASA", a + .5), ("SU PADRE", a + .9), ("SU ESCUELA", a + 1.3))):
        if t > tt: visto(im, 160, 50 + k * 22, 6, 3); texto(im, 174, 46 + k * 22, s, 8, "white")
    if t > n: entra(im, archivador(sale(t - n - .5, .5) if t > n + .5 else 0, "L"), t, n, 266, 26, 130); entra(im, placa("LUSTIG: 0", "white", "red"), t, cuando(87, "no encontró"), 164, 130, 0, 90)
    return im


son(cuando(86, "Hay una"), "zas"); [son(cuando(86, "Hay una") + .5 + k * .4, "pop", .8) for k in range(3)]; son(ini(87) + .5, "cajon", 1.2); son(cuando(87, "no encontró"), "pop", 1.2)


def s_puertas(t):
    im = Image.new("RGBA", (W, H), C["dusk"]); d = lapiz(im); [d.line((x, 0, x, 180), fill=C["navy"]) for x in range(0, W, 18)]; suelo(im, 180, "choco"); TT = (ini(88), cuando(88, "Puede que ocurriera a"), cuando(89, "se lo inventara")); d = lapiz(im)
    for k, (s, tt) in enumerate(zip((("OCURRIÓ",), ("A MEDIAS",), ("SE LO", "INVENTÓ")), TT)):
        x = 34 + k * 114; d.rectangle((x - 5, 40, x + 93, 180), fill=C["gold"], outline=C["ink"]); on = t > tt; d.rectangle((x, 45, x + 88, 180), fill=C["ink"] if k == 2 and on else C["brown"], outline=C["ink"])
        if k == 2 and on: v = capa(88, 135); v.paste(C["wine"], (0, 0, 88, 135)); pega(v, busto("lustig", 0, "guiño" if t > tt + .7 else parpadeo(t), 0, "pillo"), -16, 10 + 40 * (1 - sale(t - tt, .4))); im.paste(v, (x, 45)); d = lapiz(im); destello(im, x + 58, 110, t) if t > tt + .7 else None
        else: d.rectangle((x + 12, 58, x + 76, 104), outline=C["choco"], width=2); d.rectangle((x + 12, 116, x + 76, 170), outline=C["choco"], width=2); d.ellipse((x + 76, 108, x + 83, 115), fill=C["gold"], outline=C["ink"]); texto(im, x + 44, 70, str(k + 1), 24, "sand" if not on else "gold", centro=True)
        if on: [entra(im, placa(q, "ink", "cream"), t, tt, x + 44 - (ancho(q) + 10) // 2, 8 + 15 * j if len(s) > 1 else 18, 0, -40) for j, q in enumerate(s)]
    return im


son(ini(88), "pop"); son(cuando(88, "Puede que ocurriera a"), "pop"); son(cuando(89, "se lo inventara"), "cerrojo", 1.2); son(cuando(89, "se lo inventara") + .7, "brillo")


def s_coartada(t):
    im = pizarra().copy(); a, b, c, e = cuando(90, "No hay denuncia"), cuando(90, "porque «le"), cuando(90, "No hay pruebas"), cuando(90, "porque «era"); s = cuando(91, "coartada"); pega(im, persona("anfitrion", "senala", brazo=3 if t > c else 8), 12, 114)
    for x, y, s1, s2, t1, t2 in ((78, 40, "SIN DENUNCIA", "LE DABA VERGÜENZA", a, b), (78, 92, "SIN PRUEBAS", "ERA SECRETO", c, e)):
        if t > t1: cruz(im, x + 6, y + 6, 6, 3); texto(im, x + 20, y, s1, 16, "white")
        if t > t2: texto(im, x + 20, y + 22, "> " + s2, 8, "gold")
    sella(im, "COARTADA PERFECTA", t, s, 218, 150, ang=4); return tiembla(im, t, s + .1)


son(cuando(90, "No hay denuncia"), "tacha"); son(cuando(90, "porque «le"), "pop"); son(cuando(90, "No hay pruebas"), "tacha"); son(cuando(90, "porque «era"), "pop"); son(cuando(91, "coartada") + .1, "sello", 1.6)


@lru_cache(None)
def torre_carton():
    im = capa(110, 160); d = lapiz(im); d.line((56, 40, 96, 158), fill=C["tan"], width=4); d.line((56, 100, 84, 158), fill=C["tan"], width=3); tw = torre(150); pega(im, contorno(ampl(tw), "cream"), 55 - tw.width // 2 - 2, 4); return contorno(im)


ANO_X = 270


def s_decorado(t):
    a = ini(92); c = cuando(92, "no vendió"); h = cuando(92, "vendernos"); s = cuando(93, "más de"); im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im); [d.line((0, y, W, y), fill=C["ink"]) for y in range(6, 190, 14)]; [d.line((x, 0, x, 188), fill=C["ink"]) for x in range(20, W, 60)]; sube = sale(t - c - .2, .9) if t > c + .2 else 0; f = paris(t, h=0, tx=192).crop((30, 0, 354, 188)); pega(im, f, 30, -196 * sube); d = lapiz(im)
    [d.line((x, 0, x, 188 - 196 * sube - 188 + 2), fill=C["cream"]) for x in (60, 324)] if sube < 1 else None
    q = t - c - .5; ang = 0 if q < 0 else min(84, 60 * q * q * 2.2); tw = torre_carton(); 
    if ang < 84: g = tw.rotate(-ang, Image.NEAREST, expand=False, center=(55, 158)); g2 = capa(320, 170); g2.alpha_composite(tw, (105, 8)); g2 = g2.rotate(-ang, Image.NEAREST, center=(160, 166)); pega(im, g2, 32, 22)
    else: g2 = capa(320, 170); g2.alpha_composite(tw, (105, 8)); g2 = g2.rotate(-90, Image.NEAREST, center=(160, 166)); pega(im, g2.crop((150, 100, 320, 170)), 182, 112 - 0)
    telon(im, 0, t); L = t > h - .4
    if L: im = luz(im, 150, 130, 70, "ink", 60); entra(im, persona("lustig", "senala" if t < s else "pie", brazo=4), t, h - .4, 122, 118, -150); cae(im, cartel("SE VENDE", 16), t, h, 192, 26)
    if L and t > h + .3: texto(im, 193, 88, "ESTA HISTORIA", 16, "gold", centro=True, sombra="ink")
    if t > s: an = min(2026, 1961 + int((t - s) * 40)); texto(im, ANO_X, 116, str(an), 24, "cream", centro=True, sombra="wine"); [pega(im, moneda(6, math.cos(t * 6 + j)), 200 + (j * 37) % 150, 110 + 70 * ((t * .9 + j / 7) % 1)) for j in range(7)]
    return tiembla(im, t, c + 1.3, 6)


son(cuando(92, "no vendió") + .2, "telon"); son(cuando(92, "no vendió") + 1.3, "golpe", 1.6); son(cuando(92, "vendernos") + .2, "golpe"); son(cuando(92, "vendernos") + .3, "brillo"); [son(cuando(93, "más de") + k * .12, "moneda", .5) for k in range(14)]


# ============ 11. EL CIERRE ============
def s_pregunta(t):
    im = fondo_mar(t); p = cuando(94, "pregunta"); x = 70 + 24 * sale(t - ini(94), 2) - (30 * sale(t - p, .5) if t > p else 0); pega(im, amplia(pez("orange", "peach", bigote=False, ojo=0), 2), x, 84 + 4 * math.sin(t * 2.4)); anzuelo(im, 290, 100 + 3 * math.sin(t * 3), libro(["¡QUÉ", "BUENA!"], "wine", 56, 44))
    if t > p: dice(im, x + 70, 26, ["¿Y LAS PRUEBAS?"], 20)
    return im


son(ini(94), "burbujas"); son(cuando(94, "pregunta"), "pop", 1.3)


def s_encuesta(t):
    im = rayos(int(t * 8) % 24, "wine", "mag").copy(); p = cuando(95, "¿tú"); c = cuando(95, "Te leo"); presentador(im, 20, H - 138, t, 95, mira=1 if t > c else 0); entra(im, placa("TU TURNO", "ink", "gold", t=16), t, ini(95) + .3, 206, 70, 0, -110) if t < p else None
    if t > p:
        d = lapiz(im); texto(im, 256, 24, "¿LA VENDIÓ?", 16, "cream", centro=True, sombra="ink"); v = .5 + .28 * math.sin(t * 1.9)
        for k, (s, col, f) in enumerate((("SÍ", "mint", v), ("NO", "red", 1 - v))): y = 54 + k * 30; w = 150 * f * sale(t - p, .5); d.rectangle((190, y, 344, y + 20), fill=C["ink"]); d.rectangle((192, y + 2, 192 + w, y + 18), fill=C[col]); texto(im, 168, y + 3, s, 16, "white", centro=True)
    if t > c:
        for k in range(3): e = sale(t - c - k * .22, .2) if t > c + k * .22 else 0; pega(im, bocadillo(54, 16, 10), 176 + k * 62, 122 + 8 * (k % 2)) if e else None; [lapiz(im).line((184 + k * 62, 129 + 8 * (k % 2) + 4 * j, 184 + k * 62 + (36, 24)[j], 129 + 8 * (k % 2) + 4 * j), fill=C["grey"]) for j in (0, 1)] if e else None
    return im


son(cuando(95, "¿tú"), "pop"); [son(cuando(95, "Te leo") + k * .22, "pop", .9) for k in range(3)]


def s_pais(t):
    im = Image.new("RGBA", (W, H), C["sky"]); olas(im, 0, t, "blue", "sky", 10); d = lapiz(im); a = cuando(96, "un timo"); v, n = cuando(96, "el hombre"), cuando(96, "que no existía"); isla = capa(210, 130); e = lapiz(isla); P = [(10, 70), (34, 30), (80, 14), (120, 24), (160, 16), (198, 52), (190, 92), (150, 116), (104, 108), (60, 120), (24, 104)]; e.polygon(P, fill=C["mint"]); e.polygon([(x * .84 + 16, y * .84 + 8) for x, y in P], fill=C["green"]); [pega(isla, montes(k, "tan", "cream", (14, 22)).crop((0, 80, 70, 140)), x, y) for k, x, y in ((2, 60, 4), (5, 104, 14))]; e.rectangle((120, 84, 142, 98), fill=C["cream"], outline=C["ink"]); e.polygon([(118, 84), (131, 74), (144, 84)], fill=C["red"]); isla = contorno(contorno(isla, "cream"))
    if t > n: x = np.array(isla); by = np.tile(BAYER, (33, 53))[:130, :210]; x[(by < cl((t - n) / .9) * 1.05)] = 0; isla = Image.fromarray(x)
    pega(im, isla, 87, 30); pega(im, barco(120).resize((120, 84), Image.NEAREST), -110 + 34 * (t - ini(96)), 116); texto(im, 192, 12, "PRÓXIMO TIMO", 8, "white", centro=True)
    for k in range(6): q = t - cuando(96, "billetes") - k * .1; pega(im, billete(), 300 + (k * 29) % 70, -20 + 90 * q + 10 * math.sin(t * 3 + k)) if q > 0 else None
    cae(im, cartel(), t, cuando(96, "vendió"), 192, 58)
    if t > n + .8: texto(im, 192, 113, "???", 24, "cream", centro=True, sombra="ink")
    return im


son(ini(96), "sirena", .8); son(cuando(96, "billetes"), "papel"); son(cuando(96, "vendió") + .2, "golpe"); son(cuando(96, "que no existía"), "caida")


def s_final(t):
    q = t - ini(97); im = rayos(int(t * 5) % 24, "navy", "dusk").copy(); f = fin(97) + .5
    if t < f: texto(im, 22, 54, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 22, 86, "DE UN TIMO", 24, "gold", sombra="wine"); presentador(im, 262, H - 132, t, 97, guino=t > fin(97)); return im
    k = sale(t - f, .5); d = lapiz(im); x0 = 176 + 230 * (1 - k); d.rectangle((x0 - 3, 41, x0 + 195, 154), fill=C["gold"], outline=C["ink"]); d.rectangle((x0, 44, x0 + 192, 151), fill=C["ink"]); texto(im, x0 + 96, 22, "SIGUIENTE TIMO", 8, "white", centro=True); texto(im, x0 + 96, 90, "...", 16, "slate", centro=True)
    presentador(im, 26 - 150 * (1 - k), 48, t, mira=1 if int(t * .7) % 2 else 0, guino=(t - f) % 3 > 2.6); d = lapiz(im); d.rectangle((0, 184, W, H), fill=C["ink"]); d.line((0, 183, W, 183), fill=C["gold"]); texto(im, 86, 26, "SUSCRÍBETE", 8, "gold", centro=True); texto(im, 192, 196, "LOS DIÁLOGOS Y DOCUMENTOS ESTÁN RECREADOS", 8, "grey", centro=True)
    s = M.DUR - .9
    if t > s: im = luz(im, 86, 104, max(0, 320 * (1 - sale(t - s, .7))), "ink", 1)
    return im


son(ini(97), "zas"); son(fin(97), "brillo"); son(fin(97) + .5, "zas")


# ============ MONTAJE ============
PLANOS = [(0, 0, s_gancho), (1, 0, s_huida), (2, 0, s_fama), (3, 0, s_falta), (4, 0, s_aviso), (4, (.3,), s_titulo), (5, 0, s_intocable), (6, 0, s_obra), (7, 0, s_desmontar), (8, 0, s_radio), (9, 0, s_pintores), (11, 0, s_diario), (12, 0, s_opinion), (13, 0, s_diario),
          (14, 0, s_conde), (15, "conseguir", s_iman), (16, 0, s_telon), (17, 0, s_papel), (18, 0, s_cargo), (20, 0, s_mapa), (20, "uno de los hot", s_hotel), (21, 0, s_bomba), (22, 0, s_oferta), (24, 0, s_cuentas), (25, 0, s_silencio), (28, 0, s_jugada), (29, 0, s_mudos),
          (30, 0, s_foco), (31, 0, s_poisson), (32, 0, s_pez), (34, 0, s_contraste), (35, 0, s_quejas), (38, 0, s_logica), (39, 0, s_pago), (39, "¿Cuánto?", s_cifra),
          (40, 0, s_tren), (40, "Cada", s_diarios), (41, 0, s_denuncia), (42, 0, s_reputacion), (42, "Y ese", s_regalo), (43, 0, s_vuelta), (44, 0, s_segunda), (44, "Y el conde", s_persecucion),
          (45, 0, s_america), (46, 0, s_caja), (49, 0, s_banco), (49, "y entonces", s_cuanto), (51, 0, s_espera), (52, 0, s_chicago), (53, 0, s_sheriff), (55, 0, s_capone), (56, 0, s_prestamo), (57, 0, s_devuelve), (59, 0, s_cincomil), (61, 0, s_sinpapeles),
          (63, 0, s_documentado), (64, 0, s_imprenta), (65, 0, s_eeuu), (66, 0, s_detencion), (67, 0, s_metro), (69, 0, s_celda), (70, 0, s_fuga), (71, 0, s_pittsburgh), (72, 0, s_alcatraz), (73, 0, s_certificado),
          (74, 0, s_telon2), (75, 0, s_quien), (76, 0, s_prensa), (77, 0, s_policia), (78, 0, s_cargos), (79, 0, s_linea), (81, 0, s_agente), (82, 0, s_fantasma), (84, 0, s_origen), (86, "Hay una", s_biografia), (88, 0, s_puertas), (90, 0, s_coartada), (92, 0, s_decorado),
          (94, 0, s_pregunta), (95, 0, s_encuesta), (96, 0, s_pais), (97, 0, s_final)]
M.monta(PLANOS)
PARTES = [(M.PARTE[n], ini(n)) for n in range(5, len(M.TXT)) if M.PARTE[n] != M.PARTE[n - 1]]


def rotulo(im, t):
    """Título de cada parte durante sus primeros segundos."""
    for k, (s, a) in enumerate(PARTES[:-1], 1):
        q = t - a + .1
        if 0 <= q < 2.3 and k != 3: p = placa(f"{k}. {s.upper()}", "gold", "ink", "gold"); pega(im, p, -p.width + (p.width + 8) * (sale(q, .3) if q < 2 else 1 - sale(q - 2, .3)), 8)
    return im


M.encima = rotulo

# ============ MÚSICA ============
PIEZA = dict(zip([p for p, _ in PARTES], ("paris", "sigilo", "sigilo", "tango", "silencio", "maquina", "noir", "fuga", "misterio", "vals")))


def musica():
    """Una pieza por parte. Calla en los golpes de guion."""
    L = [("vals", 0.0, 1.0)]
    for p, a in PARTES:
        if L[-1][0] != PIEZA[p]: L.append((PIEZA[p], a - .35, {"misterio": .8, "silencio": .85, "fuga": 1.05}.get(PIEZA[p], 1.0)))
    F = [a for _, a, _ in L[1:]] + [M.DUR]; tramos = [(a, b, p, g) for (p, a, g), b in zip(L, F)]
    callar = [(ini(60) - .1, cuando(60, "Los cinco") - .1), (ini(83) - .15, fin(83) + .2), (ini(91) - .1, cuando(91, "coartada")), (fin(93) + .1, ini(94) - .3), (cuando(95, "¿tú") - .1, cuando(95, "Te leo") - .1)]
    return tramos, callar, M.DUR - 1.15


if __name__ == "__main__": principal(M, lambda: FX, musica)
