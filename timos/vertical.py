"""Decorados comunes de los Shorts (216x384, que salen a 1080x1920)."""
from montaje import *
from objetos import *

VW, VH = 216, 384; X0 = 84      # X0: columna que centra las escenas apaisadas


@lru_cache(None)
def _rayos(k, a, b, cy): return rayos_bg(VW, VH, 108, cy, a, b, 12, k * math.pi / 144, 330)


def rayosv(t, a, b, cy=190, v=8): return _rayos(int(t * v) % 24, a, b, cy).copy()


def base(im, y=288, a="brown", b="choco", l="tan"):
    d = lapiz(im); d.rectangle((0, y, VW, VH), fill=C[a]); d.rectangle((0, y, VW, y + 4), fill=C[l], outline=C["ink"])
    for x in range(12, VW, 48): d.rectangle((x, y + 16, x + 36, VH - 12), outline=C[b])
    return im


def completo(im, t, x=40, y=328):
    """Llamada al vídeo largo: rótulo y flecha hacia el enlace."""
    texto(im, 108, 40, "VÍDEO", 24, "cream", centro=True, sombra="wine"); texto(im, 108, 70, "COMPLETO", 24, "gold", centro=True, sombra="wine"); y += 5 * math.sin(t * 9); flecha(im, x, y - 34, x, y, "gold", 6)


def sube(im, n):
    """Sube la imagen n filas y rellena abajo con su reflejo: deja libre la franja donde YouTube pone el título."""
    a = np.array(im); return Image.fromarray(np.concatenate([a[n:], a[-n:][::-1]]))
