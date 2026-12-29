"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 9.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep09_portadas.py carpeta
"""
from ep09_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo", boca=0): return contorno(amplia(E.RET(quien)(boca, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "sky", "blue").copy(); pega(im, E.MONT, -286, 58); pega(im, contorno(amplia(bruta("rubi", 20, 1), 4), "cream"), 116, 128); pega(im, contorno(amplia(hormiga(1.0, 1, ojo=1), 2), "cream"), 12, 92); pega(im, busto2("kingc", gesto="susto", mira=-1), 176, -14)
    texto(im, 114, 10, "NO FUERON", 24, "cream", centro=True, sombra="ink"); texto(im, 106, 40, "LAS HORMIGAS", 16, "gold", centro=True, sombra="ink"); return im


def mini_b():
    im = rayos(3, "wine", "dusk").copy(); pega(im, busto2("tiffany", gesto="normal", mira=1), -34, -34); pega(im, busto2("arnold", True), 176, -30); s = contorno(amplia(gema("diamante", 40), 2), "ink"); pega(im, s, 192 - s.width // 2, 66); d = lapiz(im); d.rectangle((0, 150, W, H), fill=C["ink"]); d.rectangle((0, 148, W, 151), fill=C["gold"])
    texto(im, 192, 158, "ENGAÑÓ A", 16, "cream", centro=True, sombra="ink"); texto(im, 192, 180, "TIFFANY", 32, "gold", centro=True, sombra="ink"); return im


# ============ PORTADAS ============
def rubi_p():
    im = rayosv(3, "sky", "blue", 200); centra(im, busto2("kingc", gesto="susto", mira=-1), 72); pega(im, E.MONT, -270, 214); pega(im, contorno(amplia(bruta("rubi", 20, 1), 4), "cream"), 118, 270); pega(im, contorno(amplia(hormiga(1.0, 1, ojo=1), 2), "cream"), 6, 236); barra_(im); grande(im, 12, "5 PRUEBAS", 16, "cream"); grande(im, 36, "DE UNA", 16, "cream"); grande(im, 58, "TRAMPA", 24); return im


def rio_p():
    im = cielo9().copy(); d = lapiz(im); d.polygon([(0, 260), (50, 190), (92, 220), (150, 176), (216, 226), (216, 300), (0, 300)], fill=C["mint"], outline=C["ink"]); centra(im, contorno(gira(bolsa(3), -10), "cream"), 92); olasv(im, 1.0, 196); d = lapiz(im); [d.line((108 + m * 26, 200, 108 + m * 46, 154 + 8 * abs(m)), fill=C["white"], width=5) for m in (-2, -1, 1, 2)]; s = busto2("arnold", gesto="pena").crop((20, 0, 222, 200)); centra(im, s, 204); barra_(im); grande(im, 14, "1 MILLÓN", 24, "cream"); grande(im, 48, "AL RÍO", 32); return im


def experto_p():
    im = rayosv(3, "navy", "blue", 200); centra(im, busto2("janin", gesto="pena"), 116); vertical.base(im, 352); barra_(im); grande(im, 14, "600 MINAS", 16, "cream"); grande(im, 44, "0 FALLOS", 24); estampa(im, "1 FALLO", 108, 322, 24, -6); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/09-miniatura-{n}.png", optimize=True)
    for n, f in (("1-rubi", rubi_p), ("2-rio", rio_p), ("3-experto", experto_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/09-portada-short-{n}.png", optimize=True)
