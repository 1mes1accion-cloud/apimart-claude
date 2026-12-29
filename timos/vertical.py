"""Decorados comunes de los Shorts (216x384, que salen a 1080x1920)."""
from montaje import *
from objetos import *
from epoca import escritorio

VW, VH = 216, 384; X0 = 84      # X0: columna que centra las escenas apaisadas


@lru_cache(None)
def _rayos(k, a, b, cy): return rayos_bg(VW, VH, 108, cy, a, b, 12, k * math.pi / 144, 330)


def rayosv(t, a, b, cy=190, v=8): return _rayos(int(t * v) % 24, a, b, cy).copy()


def base(im, y=288, a="brown", b="choco", l="tan"):
    d = lapiz(im); d.rectangle((0, y, VW, VH), fill=C[a]); d.rectangle((0, y, VW, y + 4), fill=C[l], outline=C["ink"])
    for x in range(12, VW, 48): d.rectangle((x, y + 16, x + 36, VH - 12), outline=C[b])
    return im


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


@lru_cache(None)
def pizarrav():
    im = Image.new("RGBA", (VW, VH), C["pine"]); d = lapiz(im); r = random.Random(2)
    for _ in range(280): x, y = r.randrange(VW), r.randrange(VH); d.line((x, y, x + r.randint(2, 9), y - 1), fill=C["green"])
    im = luz(im, 108, 150, 170, "ink", 200); d = lapiz(im); d.rectangle((0, 0, VW, 5), fill=C["tan"]); d.rectangle((0, 0, 4, VH), fill=C["tan"]); d.rectangle((VW - 5, 0, VW, VH), fill=C["tan"]); d.rectangle((0, 306, VW, VH), fill=C["brown"]); d.line((0, 306, VW, 306), fill=C["sand"]); return im


def grande(im, y, s, tam=24, col="gold", x=108): texto(im, x, y, s, tam, col, centro=True, sombra="ink")


def centra(im, sp, y, x=108): pega(im, sp, x - sp.width // 2, y)


def rotulo_(im, s, t, t0, y, fondo="gold", col="ink", dx=0, dy=-60, x=108, tam=8): p = placa(s, col, fondo, t=tam); entra(im, p, t, t0, x - p.width // 2, y, dx, dy)


def tramo(c):
    """Instante del Short en que se dice la palabra w de la frase n del episodio."""
    def f(n, w):
        k = [o[0] if o else -1 for o in c.ORI].index(n); return c.ini(k) + c.EP.cuando(n, w) - c.ORI[k][1]
    return f


def habla(t, a, b, v=9): return .65 * abs(math.sin(t * v)) if a < t < b else 0


def completo(im, t, x=40, y=328):
    """Llamada al vídeo largo: rótulo y flecha hacia el enlace."""
    texto(im, 108, 40, "VÍDEO", 24, "cream", centro=True, sombra="wine"); texto(im, 108, 70, "COMPLETO", 24, "gold", centro=True, sombra="wine"); y += 5 * math.sin(t * 9); flecha(im, x, y - 34, x, y, "gold", 6)


def sube(im, n):
    """Sube la imagen n filas y rellena abajo con su reflejo: deja libre la franja donde YouTube pone el título."""
    a = np.array(im); return Image.fromarray(np.concatenate([a[n:], a[-n:][::-1]]))
