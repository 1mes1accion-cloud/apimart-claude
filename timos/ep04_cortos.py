"""Shorts del episodio 4 (1080x1920): receta, prueba y dedicatoria.

KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep04_cortos.py receta --planos|--hoja|--video|--sonido|--une ... (ver montaje.principal)
"""
import ep04 as E
from vertical import *
from holanda import *
import vertical

M = E.M


def base(im, y=266, *a): return vertical.base(im, y, *a)


def bustov(im, quien, x, t, boca=0, y=132, dy=0.0, gesto="normal", mira=0, guino=False, ojos=None):
    """Personaje de medio cuerpo apoyado en y+134."""
    o = "guiño" if guino else parpadeo(t + .5) if ojos is None else ojos
    sp = busto("anfitrion", boca, o, mira, gesto) if quien == "anfitrion" else (E.ESPECIAL.get(quien) or (lambda *a: retrato(quien, *a)))(E.q5(boca), o, mira, gesto)
    pega(im, sp.crop((0, 0, sp.width, max(1, int(134 - dy)))), x, y + dy)


def grande(im, y, s, tam=24, col="gold", x=108): texto(im, x, y, s, tam, col, centro=True, sombra="ink")


def centra(im, sp, y, x=108): pega(im, sp, x - sp.width // 2, y)


def confeti(im, t, n=50, cols=("red", "gold", "white", "mint", "sky")):
    r = random.Random(5); d = lapiz(im)
    for _ in range(n): x, y, v, c = r.randrange(VW), r.randrange(280), r.randint(30, 80), r.choice(cols); yy = (y + t * v) % 280; d.rectangle((x, yy, x + 2, yy + 3), fill=C[c])


@lru_cache(None)
def cocinav():
    """Cocina de azulejos en vertical; la encimera empieza en y=262."""
    im = Image.new("RGBA", (VW, VH), C["green"]); d = lapiz(im); r = random.Random(3); [d.rectangle((x, y, x + 15, y + 15), fill=C[r.choice(("mint", "mint", "mint", "green"))], outline=C["pine"]) for x in range(-4, VW, 16) for y in range(0, 262, 16)]
    [(d.line((x, 0, x, 8), fill=C["ink"], width=2), d.polygon([(x - 14, 20), (x + 14, 20), (x + 7, 8), (x - 7, 8)], fill=C["ink"]), d.ellipse((x - 5, 18, x + 5, 25), fill=C["gold"])) for x in (34, 182)]; d.rectangle((0, 262, VW, VH), fill=C["cream"]); d.rectangle((0, 258, VW, 268), fill=C["brown"], outline=C["ink"]); [d.rectangle((x, 282, x + 58, 372), outline=C["sand"], width=2) for x in (10, 79, 148)]; return im


@lru_cache(None)
def olla():
    c = capa(156, 92); d = lapiz(c); d.rectangle((1, 26, 14, 40), fill=C["ink"]); d.rectangle((140, 26, 154, 40), fill=C["ink"]); d.rectangle((14, 14, 140, 88), fill=C["wine"]); d.rectangle((116, 14, 140, 88), fill=C["choco"]); d.rectangle((22, 24, 28, 78), fill=C["red"]); d.ellipse((12, 4, 142, 24), fill=C["grey"]); d.ellipse((18, 7, 136, 21), fill=C["ink"]); return contorno(c)


# ============ 1. LA RECETA ============
def receta():
    c = Corto(M, ["Cómo cocinar un cuadro del siglo diecisiete. Ingrediente secreto: un teléfono.", 17, 18, 19, 20, 21, 22, 23, "El mayor experto en Vermeer escribió que era su obra maestra.", 30, "Y otro de sus falsos acabó en manos del número dos de Hitler. Está en el vídeo completo."], {0: .75, 7: .45, 8: .35, 9: .6})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = lambda n, w: c.ini([o[0] if o else -1 for o in c.ORI].index(n)) + M.cuando(n, w) - M.ini(n)

    def gancho(t):
        a, b = q(0, "Ingrediente") - .1, q(0, "un teléfono") - .1; im = cocinav().copy(); z = t - b - .95; hun = 0 if z < 0 else 60 * sale(z, .5); s = emaus(); v = capa(VW, VH); centra(v, gira(s, 3 * math.sin(t * 4)), 104 + hun * .15 + 2 * math.sin(t * 7)); v.paste((0, 0, 0, 0), (0, 186, VW, VH)); im.alpha_composite(v)
        [humo(im, 24 + k * 168, 150, (t * .8 + k * .5) % 1, 1.0) for k in range(2)]
        if t > b: y = -110 + 186 * rebote(t - b, .35) + 100 * cl((t - b - .72) / .25) ** 2; g = gira(amplia(telefono40(1, True), 2), 20 * math.sin(t * 9)); v = capa(VW, VH); centra(v, g, y); v.paste((0, 0, 0, 0), (0, 186, VW, VH)); im.alpha_composite(v) if z < .1 else None
        pega(im, olla(), 30, 172); d = lapiz(im)
        if 0 < z < .6: [d.ellipse((x := 108 + (k - 4) * 13 * (1 + z * 2), y := 180 - 110 * z * (1 + k % 3 * .4) + 190 * z * z, x + 7, y + 7), fill=C["orange"], outline=C["ink"]) for k in range(9)]
        [d.line((x, 262, x + 2 * math.sin(t * 9 + x), 254 - 3 * abs(math.sin(t * 8 + x))), fill=C["gold"], width=3) for x in range(52, 170, 10)]
        if t < a: grande(im, 34, "CÓMO COCINAR", 16, "white"); grande(im, 60, "UN VERMEER", 16)
        else: grande(im, 34, "INGREDIENTE", 16, "white"); grande(im, 60, "SECRETO", 24, "gold" if z < 0 else "red")
        return tiembla(im, t, b + .95, 3)
    son(.1, "mecha", .8); son(.2, "burbujas"); son(q(0, "Ingrediente"), "pop"); son(q(0, "un teléfono") + .85, "chapuzon", 1.2); [son(q(0, "un teléfono") + .05 + j * .06, "bip", .6) for j in range(11)]

    def seca(t):
        b = q(1, "El óleo") - .1; u = t - b; im = encuadra(estudio(t < b), 40, 60); en_caballete(im, amplia(marcodo(mini(5, 50, 58)), 2), 108, 214, 176); centra(im, amplia(cartel("RECIÉN PINTADO", 8), 1), 200); k = cl(u / (c.fin(1) - b))
        if t < b: return im
        [telaranas(im, x, 0, 60 * cl(k * 1.5 - .1), s, 1) for x, s in ((0, 1), (VW - 1, -1))] if k > .1 else None; d = lapiz(im); d.rectangle((44, 14, 172, 58), fill=C["ink"], outline=C["gold"], width=2); texto(im, 108, 21, "SECÁNDOSE", 8, "white", centro=True); grande(im, 36, f"AÑO {int(1 + 49 * k)}", 16); pega(im, amplia(E.caracol(), 2), -40 + 190 * k, 228); return im

    def algodon(t):
        a, b = ep(18, "algodón") - .4, ep(18, "y se") - .05; im = rayosv(t, "mag", "dusk"); s = amplia(marcodo(mini(5, 74, 84)), 2).copy(); k = cl((t - a) / max(.1, b - a)); d = lapiz(s); r = random.Random(4)
        [d.line((56 + j * 6, 60 + j % 5 * 7, 56 + j * 6 + r.randint(10, 34) * k, 120 + r.randint(0, 40) * k), fill=C[r.choice(("gold", "skin", "tan", "blue", "sand"))], width=8) for j in range(int(15 * k))]; centra(im, s, 34); x, y = 100 + 26 * math.sin(t * 13) * (0 < k < 1), 90 + 60 * k; d = lapiz(im)
        d.line((x + 14, y + 6, x + 60, y + 50), fill=C["cream"], width=8); d.line((x + 44, y + 36, x + 84, y + 84), fill=C["skin"], width=28); d.line((x + 80, y + 78, x + 150, y + 170), fill=C["blue"], width=38); d.ellipse((x - 14, y - 14, x + 22, y + 18), fill=C["white" if k < .2 else "peach"], outline=C["ink"], width=2); sella(im, "¡ES NUEVO!", t, b, 108, 66, "red", 7, 16); return tiembla(im, t, b + .1)

    def baquelita(t):
        a, b = c.ini(3), ep(19, "mezclar") - .1
        if t < b:
            u = max(0, t - a); k = min(4, int(u / .62)); w = u % .62; im = encuadra(estudio(True), 40, 60); s = E.quemado(k) if w > .22 else marcodo(mini(k + 40, 44, 50)); en_caballete(im, amplia(s, 2), 108, 212, 176); humo(im, 108, 160, w - .18, .5); grande(im, 24, str(1932 + k), 32); texto(im, 108, 62, "PRUEBA " + str(k * 7 + 3), 8, "white", centro=True); return im
        u = t - b; im = rayosv(t, "orange", "tan"); [pega(im, E.pastilla(col), 12 + j * 50, 216) for j, col in enumerate(("red", "gold", "blue", "white"))]; k = cl(u / .6); g = gira(E.frasco(), 34 * k, 1); pega(im, g, 110 - g.width // 2 + 20, 42 + 120 * (1 - sale(u, .3))); d = lapiz(im)
        [d.ellipse((x := 70 - j * 6 + 30 * math.sin(j), y := 116 + (t * 110 + j * 21) % 96, x + 8, y + 10), fill=C["orange"], outline=C["ink"]) for j in range(6)] if k > .8 else None; return im

    def telefono(t): u = t - c.ini(4); im = rayosv(t, "tan", "brown"); on = u % 1 < .55; g = gira(amplia(telefono40(1, on), 3), (4 if int(t * 24) % 2 else -4) if on else 0); centra(im, g, 150 - g.height // 2 + 10); d = lapiz(im); [d.arc((108 - r, 84 - r, 108 + r, 84 + r), 200, 340, fill=C["white"], width=3) for r in (46, 62)] if on else None; return im

    def pasos(t):
        T = [ep(21, w) - .1 for w in ("Un lienzo", "Se le quita", "Se pinta")]; a, b, e = T; im = cocinav().copy(); entra(im, placa("LA RECETA", "ink", "gold", "wine", t=16), t, c.ini(5), 30, 34, 0, -60)
        if t > a:
            w, h = 126, 98; s = marcodo(mini(77, w - 14, h - 14)).copy() if t < e else marcodo(emaus(False).resize((w - 14, h - 14), Image.NEAREST)).copy(); p = np.array(s); yy, xx = np.mgrid[:p.shape[0], :p.shape[1]]; I = (xx > 7) & (xx < p.shape[1] - 9) & (yy > 7) & (yy < p.shape[0] - 9); W1, H1 = w - 14, h - 14; k = cl((t - b) / 1.0) if t < e else cl((t - e) / .9)
            m = I & (xx < 8 + W1 * k + 3 * np.sin(yy)) if t < e else I & (yy > 8 + H1 * k + 2 * np.sin(xx / 3)); p[m] = C["cream"]; x, y = 108 - s.width // 2, 66; pega(im, Image.fromarray(p), x, y - 120 * (1 - rebote(t - a, .4))); d = lapiz(im)
            if b < t < e: xx_, yy_ = x + 8 + W1 * k, y + 50 + 30 * math.sin(t * 16); d.rectangle((xx_ - 11, yy_ - 9, xx_ + 11, yy_ + 9), fill=C["grey"], outline=C["ink"])
            if t > e: yy_, xx_ = y + 8 + H1 * k, x + 62 + 46 * math.sin(t * 15); d.line((xx_, yy_, xx_ + 30, yy_ - 30), fill=C["tan"], width=6); d.rectangle((xx_ - 6, yy_ - 6, xx_ + 6, yy_ + 6), fill=C["blue"], outline=C["ink"])
        d = lapiz(im); d.rectangle((8, 182, 208, 258), fill=C["cream"], outline=C["ink"], width=2); [(texto(im, 16, 190 + k * 23, str(k + 1), 16, "red", None), texto(im, 38, 194 + k * 23, s, 8, "ink", None)) for k, s in enumerate(("LIENZO DE 1650", "QUITAR EL CUADRO", "PINTAR OTRO ENCIMA")) if t > T[k]]; return im

    def al_horno(t):
        a, b, p = c.ini(6), ep(22, "Hay quien") - .1, ep(22, "pizza") - .1; im = cocinav().copy(); s = horno().copy(); texto(s, 80, 8, f"{int(20 + 85 * cl((t - a - .3) / 1.0))}ºC", 8, "red", None, True); pega(s, emaus(False).resize((62, 34), Image.NEAREST), 30, 40 + (1 if int(t * 7) % 2 else 0))
        if t > p - .1: k = sale(t - p + .1, .3); pega(s, pizza(11), 15 - 30 * (1 - k), 64); pega(s, pizza(11), 80 + 30 * (1 - k), 64)
        d = lapiz(s); [d.line((x, 86, x + 2 * math.sin(t * 9 + x), 79), fill=C["gold"], width=2) for x in range(18, 106, 8)]; z = s.resize((int(s.width * 1.7), int(s.height * 1.7)), Image.NEAREST); centra(im, z, 90)
        if t > p + .3: grande(im, 44, "¡DING!", 24)
        elif t > b: entra(im, placa("SEGÚN CUENTAN", "white", "wine"), t, b, 54, 56, 160)
        else: grande(im, 46, "AL HORNO", 24, "white")
        return im

    def mugre(t):
        a, r_, b, e = c.ini(7), ep(23, "para que") - .1, ep(23, "Y en las") - .1, ep(23, "Que hace") - .1; im = cocinav().copy(); s = amplia(emaus(False), 1).resize((168, 153), Image.NEAREST)
        if t < r_:
            k = cl((t - a) / max(.4, r_ - a)); w = int(168 * (1 - .82 * k)); pega(im, s.crop((0, 0, w, 153)), 20, 74); d = lapiz(im); x = 20 + w; r = 15 + 6 * k; d.rectangle((x - 4, 60, x - 4 + 2 * r, 242), fill=C["tan"], outline=C["ink"]); d.rectangle((x - 1, 70, x - 7 + 2 * r, 232), fill=C["sand"], outline=C["brown"]); [d.line((x - 1, y, x - 7 + 2 * r, y - 8), fill=C["brown"]) for y in range(80 + int(t * 34) % 16, 232, 16)]; d.ellipse((x - 4, 54, x - 4 + 2 * r, 66), fill=C["cream"], outline=C["ink"]); return im
        k = E.q20(cl((t - r_) / .9)); pega(s, E.grietas(k, "choco" if t > b + .5 else "cream", 168, 153), 0, 0); pega(s, E.grietas(k, "choco" if t > b + .5 else "cream", 150, 140), 14, 10); z = marcodo(s); centra(im, z, 80)
        if t > b: g = gira(E.tintero(), 40 * sale(t - b, .3)); pega(im, g, 138, 24); d = lapiz(im); [d.rectangle((132 + j * 3, 80 + (t * 70 + j * 23) % 60, 135 + j * 3, 86 + (t * 70 + j * 23) % 60), fill=C["ink"]) for j in range(4)]; entra(im, placa("TINTA CHINA", "white", "ink", "gold"), t, b + .2, 20, 50, -130) if t < e else None
        if t > e: entra(im, placa("300 AÑOS", "ink", "gold", t=16), t, e, 34, 26, -190); entra(im, placa("DE MUGRE", "ink", "gold", t=16), t, e + .15, 34, 54, -190)
        return im

    def experto(t):
        o = q(8, "obra maestra") - .1; im = rayosv(t, "blush", "wine"); centra(im, emaus(), 18); bustov(im, "bredius", 48, t, gesto="pillo" if t > o else "normal", y=142); base(im, 276, "choco", "ink", "gold"); x, y = 40 + 60 * (.5 + .5 * math.sin(t * 2)), 40; pega(im, amplia(lupa(12), 2), x, y) if t < o else None
        [pega(im, E.corazon(1 + k % 2), 12 + (k * 47) % 180, 150 - ((t - o) * 50 + k * 31) % 150) for k in range(6)] if t > o else None; sella(im, "OBRA", t, o, 66, 92, "red", 6, 16); sella(im, "MAESTRA", t, o + .25, 124, 120, "red", 6, 16); return im
    son(c.ini(8), "zas", .8); son(q(8, "obra maestra") - .1, "sello", 1.4); son(q(8, "obra maestra") + .2, "burbujas", .6)

    def tarta_(t):
        b = ep(30, "tenía") - .1; im = encuadra(museo("green", "pine"), X0, 56); centra(im, emaus(), 74); entra(im, placa("SIGLO XVII", "ink", "gold", t=16), t, c.ini(9) + .15, 26, 200, 0, 90) if t < b else None
        if t > b: z = amplia(E.tarta(), 2); k = sale(t - b, .3); centra(im, z, 158 + 140 * (1 - k)); llama(im, 110, 166 + 140 * (1 - k), t); confeti(im, t); grande(im, 22, "1 AÑO", 32)
        return im

    def final(t):
        v = q(10, "Está") - .1
        if t < v: im = rayosv(t, "sky", "blue"); centra(im, adultera(), 18 - 130 * (1 - sale(t - c.ini(10), .35))); bustov(im, "goring", 34, t, y=138, gesto="pillo"); base(im, 272, "choco", "ink", "gold"); entra(im, placa("EL Nº 2", "white", "wine", t=16), t, q(10, "número") - .1, 48, 126, -190); return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(10, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(10), "zas"); son(q(10, "número"), "pop"); son(q(10, "Está"), "zas"); son(q(10, "Está") + .3, "brillo")
    c.monta([(0, 0, gancho, 298), (1, 0, seca, 296), (2, 0, algodon, 296), (3, 0, baquelita, 296), (4, 0, telefono, 292), (5, 0, pasos, 300), (6, 0, al_horno, 300), (7, 0, mugre, 300), (8, 0, experto, 300), (9, 0, tarta_, 302), (10, 0, final, 290)])
    return c, S, "maquina"


# ============ 2. LA PRUEBA ============
def prueba():
    c = Corto(M, ["Este pintor tuvo que demostrar que era culpable. Para salvarse.", "En 1945 lo detuvieron por venderle un Vermeer al número dos de Hitler.", 61, 63, 64, 66, 67, 68, 69, "¿Era un héroe? Hay un telegrama y un libro que dicen otra cosa. Está en el vídeo completo."], {0: .3, 3: .7, 8: .6})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = lambda n, w: c.ini([o[0] if o else -1 for o in c.ORI].index(n)) + M.cuando(n, w) - M.ini(n)

    def gancho(t):
        a, b = q(0, "culpable") - .1, q(0, "Para") - .05; im = rayosv(t, "red" if t < b else "gold", "wine" if t < b else "orange"); bustov(im, "han", 48, t, gesto="pena" if t < a else "pillo", guino=t > b + .5); base(im, 266); d = lapiz(im)
        if t > a:
            for x in (26, 190): y = 206 - 4 * abs(math.sin(t * 7)); d.rounded_rectangle((x - 15, y, x + 15, y + 34), 5, fill=C["skin"], outline=C["ink"]); [(d.line((x + s * 6, y + 4, x - s * 6, y - 26), fill=C["ink"], width=11), d.line((x + s * 6, y + 4, x - s * 6, y - 26), fill=C[f], width=7)) for s, f in ((1, "skin2"), (-1, "skin"))]
        sella(im, "CULPABLE", t, a, 108, 62, "red", 6, 24); grande(im, 104, "¡POR FAVOR!", 16, "white") if t > b else None; return tiembla(im, t, a + .1)
    son(.05, "zas"); son(q(0, "culpable") - .1, "sello", 1.6); son(q(0, "Para"), "brillo", 1.1)

    def detenido(t):
        b, e = q(1, "por venderle") - .1, q(1, "al número") - .1
        if t < b:
            im = encuadra(E.portal(), 168, 60); d = lapiz(im); d.rectangle((54, 84, 162, 238), fill=C["pine"], outline=C["ink"], width=2); [d.rectangle((66, y, 150, y + 56), outline=C["ink"], width=2) for y in (96, 168)]; u = t - c.ini(1); g = abs(math.sin((u % .16) / .16 * math.pi)) if u < .5 else 0; k = sale(u - .6, .4); bustov(im, "piller", 48, t, y=140 + round(1.5 * math.sin(t * 5)), gesto="firme", mira=1 if u > 1.1 else 0); base(im, 274, "tan", "brown", "sand"); d = lapiz(im)
            if k <= 0: d.rounded_rectangle((144, 150 - 12 * g, 172, 176 - 12 * g), 6, fill=C["skin"], outline=C["ink"], width=2); [d.line((144 + j * 7, 152 - 12 * g, 144 + j * 7, 162 - 12 * g), fill=C["ink"]) for j in (1, 2, 3)]
            else: s = gira(E.foto_han(), 8 + 2 * math.sin(t * 4)); s = s.resize((int(s.width * .8), int(s.height * .8)), Image.NEAREST); pega(im, s, 216 - 84 * k, 176 - s.height // 2 + round(2 * math.sin(t * 5)))
            grande(im, 26, "1945", 32); return tiembla(im, t, c.ini(1), 2)
        im = rayosv(t, "sky", "blue"); centra(im, adultera(), 18); bustov(im, "goring", 34, t, y=138, dy=134 * (1 - sale(t - e, .3)), gesto="pillo") if t > e else bustov(im, "han", 48, t, y=138, gesto="normal"); base(im, 272, "choco", "ink", "gold"); entra(im, placa("EL Nº 2", "white", "wine", t=16), t, e + .15, 48, 126, -190); return im
    [son(c.ini(1) + k * .16, "maza", .9) for k in range(3)]; son(q(1, "por venderle"), "zas"); son(q(1, "al número"), "pop")

    def cargo(t):
        b = ep(61, "Podía") - .1; im = mesav().copy(); s = E.acusacion(); g = gira(s.resize((196, 153), Image.NEAREST), -3); centra(im, g, 24 + 260 * (1 - sale(t - c.ini(2), .35)))
        if t > b: grande(im, 200, "AÑOS", 24, "red"); grande(im, 232, "Y AÑOS", 24, "red") if t > b + .5 else None
        return im

    def confiesa(t):
        b, e = ep(63, "Y lo que") - .1, ep(63, "«Ese") - .08; im = encuadra(E.celda4(), X0, 60); n = int(14 * cl((t - c.ini(3)) / max(.4, b - c.ini(3))))
        if t < e:
            im = tinte(im, "ink", .4); bustov(im, "han", 48, t, y=122, gesto="pena" if t < b else "firme", mira=-1 if int(t * 1.4) % 2 else 0); base(im, 256); im = luz(im, 108, 176, 96, "ink", 90); flexo(im, 40, 252); centra(im, calendario("MAYO" if n < 3 else "JUNIO", str(29 + n if n < 3 else n - 2)), 22); return im
        im = rayosv(t, "gold", "orange"); f = c.fin(3); bustov(im, "han", 48, t, c.boca(3, t) if t < f else 0, y=132, gesto="pillo", guino=t > f + .1); base(im, 266); [grande(im, 18 + k * 30, s, z, "white") for k, (s, z, w) in enumerate((("ESE CUADRO", 16, 0), ("LO PINTÉ", 24, .55), ("YO", 32, .85))) if t > e + w]; return tiembla(im, t, e + .85)

    def nocreen(t):
        b, e = ep(64, "El director") - .1, ep(64, "un fantasioso") - .1; im = encuadra(museo("navy", "ink"), X0, 50); r = t > b; bustov(im, "director" if r else "piller", 48, t, y=132 + (3 * abs(math.sin(t * 11)) if r else 0), gesto="pillo" if r else "firme", ojos=(int(t * 3) % 2 == 0) if r else None); base(im, 266)
        if not r: grande(im, 60, "NO TE CREO", 16, "white")
        else: pega(im, gira(E.foto_han(), 4), 60, 12); grande(im, 116, "JA JA JA", 16) if t < e else None; sella(im, "FANTASIOSO", t, e, 108, 92, "red", 7, 16)
        return tiembla(im, t, e + .1, 3)

    def otro(t):
        b = ep(66, "Que pintara") - .1; u = t - b
        if t < b: im = encuadra(tinte(estudio(True), "ink", .35), X0, 60); bustov(im, "piller", -14, t, gesto="normal", mira=1); bustov(im, "director", 106, t + .8, gesto="pena", mira=-1); base(im, 266); dice(im, 78, 62, ["MMM..."], 26, pensar=True, t=8) if t > c.ini(5) + .5 else None; return im
        im = encuadra(estudio(True), X0, 60); s = E.blanco(); y = 118 - 220 * (1 - rebote(u, .5)); en_caballete(im, s, 108, 142, 156) if u > .45 else centra(im, s, y - 78); bustov(im, "han", 48, t, y=140, gesto="susto" if u < .9 else "pillo"); im = luz(im, 108, 120, 130, "ink", 50); base(im, 274, "choco", "ink", "brown"); grande(im, 18, "¿OTRO?", 16) if u > .5 else None; return im

    def galeria_(t):
        b = ep(67, "y lo instalaron") - .1
        if t < b:
            im = rayosv(t, "mint", "green"); centra(im, E.blanco(), 24 + 200 * (1 - sale(t - c.ini(6), .3))); a = ep(67, "y pinturas") - .1; [pega(im, E.bote(col), 14 + (k % 3) * 66, 140 + (k // 3) * 64) for k, col in enumerate(("red", "gold", "blue", "white", "ink", "green")) if t > a + k * .08]; return im
        return encuadra(E.s_galeria(c.ep(6, t)), X0, 50)

    def testigos(im, t, y, barba=0):
        for k, w in enumerate(E.TES):
            x, yy = 2 + (k % 3) * 66 + (k // 3) * 14, y + (k // 3) * 44; s = figura(w, "pie", 0, k % 3 == 2); z = amplia(s.crop((0, 0, 56, 34)), 2); v = capa(VW, VH); pega(v, z, x - 20, yy + (2 if (int(t * 1.3) + k) % 6 == 0 else 0)); im.alpha_composite(v)

    def seis_(t):
        b, e = ep(68, "Meses") - .1, ep(68, "cómo") - .1; u = cl((t - b) / max(.5, c.fin(7) - b)); k = .2 + .15 * cl((t - c.ini(7)) / max(.1, b - c.ini(7))) if t < b else .35 + .65 * u; im = encuadra(galeria(.35), X0, 24); en_caballete(im, doctores(E.q20(k)), 82, 142, 146); pega(im, pinta(int(t * 5) % 4, True), 122, 98)
        E.seis(im, t, 10, 178, True, int(16 * u) if t > b else 0, 58); d = lapiz(im)
        if t < b: entra(im, placa("6 TESTIGOS", "ink", "gold", t=16), t, ep(68, "seis") - .1, 24, 12, 200)
        else: pega(im, calendario(("AGOSTO", "SEPT.", "OCTUBRE", "NOV.")[min(3, int(u * 4))], str(1 + int(u * 116) % 30)), 138, 14); [telaranas(im, x, y, 40 * u, sx, 1) for x, y, sx in ((0, 0, 1), (VW - 1, 120, -1), (0, 170, 1))]
        if t > e: entra(im, placa("PINTURA FRESCA", "white", "red"), t, e, 24, 150, -170)
        return im

    def salio(t):
        b, g = ep(69, "Nunca") - .1, ep(69, "que era culpable") - .1; u = t - c.ini(8)
        if t < b:
            im = encuadra(galeria(.35), X0, 24); en_caballete(im, doctores(), 108, 130, 140); [destello(im, x, y, t + x) for x, y in ((38, 30), (180, 50), (170, 126))]
            for k, w in enumerate(E.TES): x, y = 2 + (k % 3) * 66 + (k // 3) * 12, 158 + (k // 3) * 46; pega(im, E.nota10(), x + 30, y - 24 + 40 * (1 - sale(u - .15 - k * .07, .15))) if u > .15 + k * .07 else None; pega(im, figura(w, "pie", 0, k % 3 == 2), x, y)
            return im
        im = rayosv(t, "gold", "orange"); confeti(im, t, 50, ("red", "white", "mint", "sky")); bustov(im, "han", 48, t, y=132 - 4 * abs(math.sin(t * 7)), gesto="pillo", ojos=int(t * 2) % 3 == 0); base(im, 266); pega(im, E.medalla4(), 6, 150) if t > g + .3 else None
        if t < g: centra(im, doctores(), 14)
        sella(im, "CULPABLE", t, g + .15, 108, 66, "red", 5, 24); return tiembla(im, t, g + .25)

    def final(t):
        a, v = q(9, "Hay un") - .1, q(9, "Está") - .1
        if t < v:
            im = rayosv(t, "red", "wine"); s = E.cartelheroe().copy(); k = E.q20(cl((t - a) / 1.0)); pega(s, E.grietas(k, "ink", 124, 158), 6, 6) if t > a and k else None; centra(im, gira(s, -5 * sale(t - a - .9, .2) if t > a + .9 else 0), 26)
            [entra(im, placa(w, "ink", "cream", t=16), t, q(9, w0) - .1, x, y, dx) for w, w0, x, y, dx in (("TELEGRAMA", "telegrama", 10, 212, -200), ("LIBRO", "libro", 118, 242, 160))]; return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(9, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(9), "zas"); [son(q(9, "Hay un") + k * .15, "tic", 1.5) for k in range(6)]; son(q(9, "telegrama"), "pop"); son(q(9, "libro"), "pop"); son(q(9, "Está"), "zas"); son(q(9, "Está") + .3, "brillo")
    c.monta([(0, 0, gancho, 298), (1, 0, detenido, 298), (2, 0, cargo, 298), (3, 0, confiesa, 298), (4, 0, nocreen, 298), (5, 0, otro, 300), (6, 0, galeria_, 298), (7, 0, seis_, 304), (8, 0, salio, 298), (9, 0, final, 290)])
    return c, S, "corte"


# ============ 3. LA DEDICATORIA ============
@lru_cache(None)
def pagina(k=0.0, firma=0.0):
    """Portadilla del libro en grande; k escribe la dedicatoria y firma, la firma."""
    c = capa(192, 186); d = lapiz(c); d.rectangle((1, 5, 188, 184), fill=C["ink"]); d.rectangle((9, 1, 188, 178), fill=C["cream"]); d.rectangle((9, 1, 16, 178), fill=C["sand"]); L = ("A MI", "QUERIDO", "FÜHRER, EN", "AGRADECIDO", "HOMENAJE"); n = int(sum(map(len, L)) * k + .001)
    for j, l in enumerate(L):
        s = l[:max(0, n)]; n -= len(l); texto(c, 103 - ancho(l, 16) // 2, 14 + j * 23, s, 16, "slate", None) if s else None
    if firma: firma4(lapiz(c), 36, 144, firma, e=1.5, w=3)
    return contorno(c)


@lru_cache(None)
def denunciav():
    c = capa(196, 150); d = lapiz(c); d.rectangle((1, 1, 194, 148), fill=C["cream"], outline=C["sand"]); texto(c, 98, 10, "DENUNCIA", 24, "wine", None, True); d.line((10, 40, 186, 40), fill=C["tan"], width=2); texto(c, 98, 52, "ME HAN", 16, "ink", None, True); texto(c, 98, 74, "FALSIFICADO", 16, "ink", None, True); d.line((10, 98, 186, 98), fill=C["tan"]); texto(c, 98, 106, "PROFESIÓN:", 8, "ink", None, True); texto(c, 99, 122, "FALSIFICADOR", 8, "red", None, True); d.rectangle((22, 117, 174, 135), outline=C["red"], width=2); return contorno(c)


def dedicatoria():
    c = Corto(M, ["El falsificador más famoso del mundo se quejó de que lo habían falsificado.", "Han van Meegeren era un héroe: le había colado un Vermeer falso al número dos de Hitler.", 87, 88, 89, 91, 92, 93, 95, 96, "¿Héroe o timador? Decide tú, con el vídeo completo."], {0: .3, 3: .5, 8: .8, 9: 1.3})
    q = c.cuando; S = []; son = lambda t, n, g=1.0: S.append((t, n, g)); ep = lambda n, w: c.ini([o[0] if o else -1 for o in c.ORI].index(n)) + M.cuando(n, w) - M.ini(n)

    def gancho(t):
        a = q(0, "se quejó") - .1; im = rayosv(t, "gold" if t < a else "red", "orange" if t < a else "wine"); bustov(im, "han", 48, t, y=140, gesto="pillo" if t < a else "pena"); base(im, 274)
        if t < a: centra(im, E.medalla4(), 74); grande(im, 20, "EL MEJOR", 16, "white"); grande(im, 44, "FALSIFICADOR", 16)
        else: centra(im, gira(denunciav(), -3), 4 - 170 * (1 - sale(t - a, .3)))
        return im
    son(.05, "brillo"); son(q(0, "se quejó") - .05, "papel", 1.3); son(q(0, "falsificado."), "sello", 1.2)

    def heroe(t):
        b, e = q(1, "le había") - .1, q(1, "al número") - .1
        if t < b: im = rayosv(t, "red", "wine"); centra(im, E.cartelheroe(), 52 - 230 * (1 - rebote(t - c.ini(1), .45))); [destello(im, x, y, t + x) for x, y in ((30, 60), (186, 90), (176, 220))]; return im
        im = rayosv(t, "sky", "blue"); centra(im, adultera(), 18); bustov(im, "goring", 34, t, y=138, gesto="pillo"); base(im, 272, "choco", "ink", "gold"); entra(im, placa("EL Nº 2", "white", "wine", t=16), t, e, 48, 126, -190); return im
    son(c.ini(1) + .2, "golpe"); son(q(1, "le había"), "zas"); son(q(1, "al número"), "pop")

    def ruinas_(t):
        b, e = ep(87, "un periodista") - .1, ep(87, "en las ruinas") - .1
        if b <= t < e: im = rayosv(t, "slate", "coal"); centra(im, amplia(periodico(["LO QUE HE", "ENCONTRADO"], 92, 74), 2), 14); bustov(im, "periodista", 48, t, y=146); base(im, 280); return im
        im = encuadra(ruinas(), X0, 60); E.humo_lento(im, t); d = lapiz(im); [d.rectangle((x := (j * 47 + t * (9 + j % 5 * 4)) % 216, y := (j * 83 + t * (16 + j % 4 * 7)) % 270, x + 1 + j % 2, y + 1 + j % 2), fill=C["grey" if j % 3 else "orange"]) for j in range(34)]; entra(im, placa("BERLÍN", "ink", "gold", t=16), t, c.ini(2) + .1, 56, 30, -210) if t < b else None; grande(im, 62, "1945", 24, "cream") if t < b else None
        if t > e: u = t - e; x = -20 + 80 * cl(u / 1.8); pega(im, amplia(E.anda("periodista", t, 6) if u < 1.8 else figura("periodista", "senala", 0, False, -10), 2), x - 20, 118); pega(im, gira(E.librito(), 12), 126, 168); destello(im, 186, 164, t); im = luz(im, 120, 200, 120, "ink", 70)
        return im

    def dedica(t):
        a, b = ep(88, "Con una") - .1, ep(88, "«A mi") - .1; im = paredv("dusk", "ink").copy()
        if t < a: centra(im, gira(E.librito(2), -4), 50 + 240 * (1 - sale(t - c.ini(3), .4))); return im
        k = cl((t - b) / max(.6, c.fin(3) + .05 - b)) if t > b else 0; centra(im, pagina(E.q20(cl(k / .85)), E.q20(cl((k - .85) / .15))), 52); return luz(im, 108, 140, 150, "ink", 70)

    def firma_(t):
        a, b = ep(89, "la firma") - .1, ep(89, "lo demás") - .1; im = paredv("dusk", "ink").copy(); centra(im, pagina(1.0, 1.0), 6); bustov(im, "han", 48, t, y=166, gesto="normal" if t < b else "susto"); base(im, 300); d = lapiz(im)
        if t > a: d.rounded_rectangle((42, 138, 186, 182), 6, outline=C["green"], width=3); entra(im, placa("MÍA", "ink", "mint", t=16), t, a + .1, 4, 182, -90)
        if t > b: d.rounded_rectangle((28, 12, 202, 133), 6, outline=C["red"], width=3); sella(im, "DE OTRO", t, b + .1, 114, 76, "red", 8, 24)
        return im

    def perito(t):
        b, e = ep(91, "Según") - .1, ep(91, "todo era") - .1; im = mesav().copy()
        if t < b: pega(im, E.letra("h"), 12, 70); pega(im, E.letra("h", 1), 112, 70); [texto(im, x, 172, s, 8, "white", centro=True) for x, s in ((58, "DEDICATORIA"), (158, "SU LETRA"))]; pega(im, amplia(lupa(18), 2), 10 + 84 * (.5 + .5 * math.sin(t * 2.4)), 74 + 8 * math.sin(t * 3)); return im
        s = E.actas().copy()
        if t < e: lapiz(s).rectangle((12, 90, 152, 118), fill=C["cream"]); [lapiz(s).line((14, y, 130, y), fill=C["grey"]) for y in (94, 100, 106, 112)]
        centra(im, gira(s, -3), 24 + 260 * (1 - sale(t - b, .35))); entra(im, placa("LO LEYÓ EL HISTORIADOR", "ink", "cream"), t, ep(91, "el historiador") - .1, 16, 204, 220); entra(im, placa("JONATHAN LOPEZ", "ink", "gold"), t, ep(91, "Jonathan") - .1, 48, 224, 200); return im

    def noprobado(t):
        b, e = ep(92, "Y otros") - .1, ep(92, "no lo dan") - .1
        if t < b: im = encuadra(tinte(estantes().crop((0, 0, W, H)), "ink", .45), X0, 60); s = amplia(archivador(1 if t > c.ini(6) + .4 else 0, "INFORME"), 1); s = s.resize((int(s.width * 1.6), int(s.height * 1.6)), Image.NEAREST); centra(im, s, 40); sella(im, "NO APARECE", t, ep(92, "no aparece") - .05, 108, 90, "red", 7, 16); return im
        im = rayosv(t, "slate", "coal"); [(pega(im, silueta(retrato(w, 0, False, 0), "ink"), x, y), texto(im, x + 60, y - 30 - 3 * abs(math.sin(t * 4 + x)), "?", 24, "gold", centro=True, sombra="wine")) for w, x, y in (("experto", -18, 130), ("director", 110, 130))]; base(im, 264, "coal", "ink", "slate"); sella(im, "NO PROBADO", t, e, 108, 64, "red", -6, 16); return tiembla(im, t, e + .1)

    def libro51(t):
        if t < ep(93, "En parte") - .1: im = rayosv(t, "red", "wine"); s = E.cartelheroe().copy(); pega(s, E.grietas(1.0, "ink", 124, 158), 6, 6); centra(im, gira(s, -5), 76); grande(im, 26, "¿DE DÓNDE?", 16); return im
        return encuadra(E.s_1951(c.ep(7, t)), X0, 50)

    def primera(t):
        im = E.s_primera(min(c.ep(8, t), M.ini(96) - .06) if t < c.ini(9) - .02 else c.ep(9, t)); return encuadra(im, 157, 50, cielo=Image.fromarray(np.roll(np.array(im), 120, axis=1)))

    def final(t):
        v = q(10, "Decide") - .1; u = t - c.ini(10)
        if t < v: im = encuadra(museo("navy", "ink"), X0, 50); k = u > .55; centra(im, marco(retrato("han", 0, parpadeo(t), 0, "normal" if k else "pillo"), 126, 120, "green" if k else "red"), 60); s = "TIMADOR" if k else "HÉROE"; centra(im, placa(s, "white" if k else "ink", "red" if k else "gold", t=24), 196); return im
        im = rayosv(t, "navy", "dusk"); bustov(im, "anfitrion", 48, t, c.boca(10, t), gesto="pillo"); base(im); completo(im, t, 22, 252); return im
    son(c.ini(10), "zas"); son(c.ini(10) + .55, "pop"); son(q(10, "Decide"), "zas"); son(q(10, "Decide") + .3, "brillo")
    c.monta([(0, 0, gancho, 298), (1, 0, heroe, 298), (2, 0, ruinas_, 302), (3, 0, dedica, 290), (4, 0, firma_, 316), (5, 0, perito, 290), (6, 0, noprobado, 290), (7, 0, libro51, 290), (8, 0, primera, 290), (10, 0, final, 290)])
    return c, S, "noir"


CORTOS = dict(receta=receta, prueba=prueba, dedicatoria=dedicatoria)
if __name__ == "__main__":
    c, S, pieza = CORTOS[sys.argv.pop(1)]()
    principal(c, lambda: c.efectos(E.FX, S), lambda: ([(0, c.DUR, pieza, 1.05)], [], None))
