"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 6.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep06_portadas.py carpeta
"""
from ep06_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo"):
    f = quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)); return contorno(amplia(f(0, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "red", "wine").copy(); pega(im, contorno(escala(gran_caja(), .92), "ink"), 24, 72); pega(im, busto2(teresa, True), 150, -8)
    texto(im, 100, 8, "¿Y SI LA", 24, "cream", centro=True, sombra="ink"); texto(im, 90, 38, "ABRE?", 32, "gold", centro=True, sombra="ink"); return im


def mini_b():
    im = rayos(3, "gold", "orange").copy(); pega(im, contorno(escala(gran_caja(2), 1.1), "ink"), 2, 70); pega(im, busto2("jf0", gesto="susto", mira=-1), 172, 0); texto(im, 108, 8, "100 MILLONES", 16, "cream", centro=True, sombra="ink"); texto(im, 108, 34, "¿DÓNDE?", 24, "white", centro=True, sombra="ink"); return im


# ============ PORTADAS ============
def caja_p():
    im = rayosv(3, "red", "wine", 200); centra(im, busto2(teresa), 92); vertical.base(im, 352); centra(im, contorno(escala(gran_caja(), .56), "cream"), 268); barra_(im); grande(im, 14, "100 MILLONES", 16, "cream"); grande(im, 42, "NO SE ABRE", 16); return im


def pleito_p():
    a, b = rayosv(3, "navy", "blue", 200).copy(), rayosv(3, "red", "wine", 200).copy()
    for im, q in ((a, "frederic"), (b, "fredericb")): centra(im, busto2(q, gesto="firme"), 104)
    a.paste(b.crop((108, 0, VW, VH)), (108, 0)); vertical.base(a, 352); d = lapiz(a); d.rectangle((106, 92, 109, 351), fill=C["gold"], outline=C["ink"])
    barra_(a); grande(a, 14, "SE DEMANDÓ", 16, "cream"); grande(a, 42, "A SÍ MISMO", 16); return a


def anonimo_p():
    im = encuadra(E.muro6(), X0, 60); centra(im, contorno(cartel6().crop((0, 0, 170, 156)), "ink"), 96); vertical.base(im, 352); barra_(im)
    b = contorno(cotarelo_(), "cream"); centra(im, b.crop((0, 0, b.width, 112)), 240); centra(im, placa("25.000 F", "ink", "gold", t=24), 330); grande(im, 14, "LA DENUNCIÓ Y", 16, "cream"); grande(im, 42, "FUE A COBRAR", 16); return im


def cotarelo_(): return retrato("cotarelob", 0, 0, 0, "pillo")


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/06-miniatura-{n}.png", optimize=True)
    for n, f in (("1-caja", caja_p), ("2-pleito", pleito_p), ("3-anonimo", anonimo_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/06-portada-short-{n}.png", optimize=True)
