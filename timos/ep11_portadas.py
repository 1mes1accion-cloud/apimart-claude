"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 11.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep11_portadas.py carpeta
"""
from ep11_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo", boca=0): return contorno(amplia((quien if callable(quien) else E.RET(quien))(boca, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


def monton(im, y, n=3, w=W, seed=2):
    """Montón de billetes al pie de la imagen."""
    r = random.Random(seed)
    for f in range(n):
        for x in range(-30, w, 34): pega(im, gira(contorno(dolar11(1), "ink"), r.randrange(-24, 25)), x + r.randrange(-8, 9), y + f * 16 + r.randrange(-5, 6))


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "gold", "orange").copy(); s = busto2(PZ, True); pega(im, s, 276 - s.width // 2, -46); monton(im, 170)
    texto(im, 92, 26, "HACÍAN", 24, "cream", centro=True, sombra="ink"); texto(im, 92, 62, "COLA", 40, "white", centro=True, sombra="ink"); estampa(im, "ERA UN TIMO", 100, 146, 16, 5); return im


def mini_b():
    im = rayos(3, "wine", "ink").copy(); s = busto2(PZ, gesto="susto"); pega(im, s, 282 - s.width // 2, -28)
    for x, t_, v, col in ((18, "ÉXITO", 1.0, "mint"), (112, "RUINA", 1.0, "red")):
        d = lapiz(im); d.rectangle((x, 48, x + 58, 196), fill=C["ink"], outline=C["gold"], width=3); d.rectangle((x + 7, 188 - 132 * v, x + 51, 189), fill=C[col]); texto(im, x + 30, 22, t_, 16, "white", centro=True, sombra="ink")
    return im


# ============ PORTADAS ============
def cuenta_p():
    im = rayosv(3, "gold", "orange", 230); s = busto2(PZ, True); centra(im, s, 130); monton(im, 336, 3, VW); barra_(im, 110); grande(im, 12, "FALTAN", 24, "cream"); grande(im, 53, "60 $", 48, "red"); return im


def quien_p():
    im = rayosv(3, "sky", "blue", 230); s = busto2("ponzic", gesto="susto", mira=1); centra(im, s, 104); vertical.base(im, 356, "navy", "ink", "gold"); k = G_(cremallera(1.0, 22), 4); centra(im, k, 242); barra_(im, 84); grande(im, 12, "SOLO TENÍA", 16, "cream"); grande(im, 40, "CALLARSE", 24); return im


def rapidos_p():
    im = supremov().copy(); s = busto2("meca11", gesto="pena"); centra(im, s, 100); vertical.base(im, 356); [pega(im, gira(amplia(fajo(3), 2), (-8, 5, -4)[k]), 4 + 70 * k, 316 + 4 * (k % 2)) for k in range(3)]; barra_(im, 84); grande(im, 12, "LOS MÁS", 24, "cream"); grande(im, 46, "RÁPIDOS", 24); estampa(im, "DEVUELVE", 108, 290, 24, 5); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/11-miniatura-{n}.png", optimize=True)
    for n, f in (("1-cuenta", cuenta_p), ("2-quien", quien_p), ("3-rapidos", rapidos_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/11-portada-short-{n}.png", optimize=True)
