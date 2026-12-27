"""Piezas de fondo compartidas entre episodios."""
import random
from functools import lru_cache
from pixel import *


@lru_cache(None)
def tejados(seed, w, h, base, cara, techo, luces, alt=(30, 60)):
    r = random.Random(seed); im = capa(w, h); d = lapiz(im); x = -10
    while x < w:
        aw, ah = r.randint(26, 44), r.randint(*alt); y = h - ah
        d.rectangle((x, y, x + aw, h), fill=C[cara])
        d.polygon([(x - 1, y), (x + 4, y - 12), (x + aw - 4, y - 12), (x + aw + 1, y)], fill=C[techo])
        for cx in range(x + 8, x + aw - 5, 13):
            d.rectangle((cx, y - 18, cx + 3, y - 12), fill=C[techo])
        for wy in range(y + 5, h - 4, 11):
            for wx in range(x + 5, x + aw - 5, 9):
                if r.random() < .55: d.rectangle((wx, wy, wx + 3, wy + 5), fill=C[luces if r.random() < .5 else techo])
        x += aw + r.randint(-2, 2)
    return im


@lru_cache(None)
def nube(seed, w, col):
    r = random.Random(seed); im = capa(w, 26); d = lapiz(im)
    for _ in range(9):
        x, rw = r.randint(0, w - 34), r.randint(16, 34); y = r.randint(4, 14)
        d.ellipse((x, y, x + rw, y + 11), fill=C[col])
    d.rectangle((0, 20, w, 26), fill=(0, 0, 0, 0)); a = np.array(im); a[19:] = 0
    return Image.fromarray(a)


@lru_cache(None)
def torre_c(h, claro="tan", medio="brown", osc="choco"): return contorno(ampl(torre(h, claro, medio, osc)))


def ampl(im):
    c = capa(im.width + 4, im.height + 4); c.alpha_composite(im, (2, 2)); return c
