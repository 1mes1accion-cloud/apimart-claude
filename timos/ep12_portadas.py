"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 12.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep12_portadas.py carpeta
"""
from ep12_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo", boca=0): return contorno(amplia((quien if callable(quien) else E.RET(quien))(boca, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "gold", "orange").copy(); pega(im, puente_lado(430, 132), -72, 100); s = busto2("peaj1", True); pega(im, s, 296 - s.width // 2, -14)
    texto(im, 104, 16, "VENDO", 32, "cream", centro=True, sombra="ink"); texto(im, 104, 56, "PUENTE", 32, "white", centro=True, sombra="ink"); estampa(im, "OTRA VEZ", 104, 122, 16, 5); return im


def mini_b():
    im = tinte(E.rio12(3, "noche"), "ink", .3); s = contorno(G_(cable12(.24), 1.12), "gold"); mira_(im, s, 286, 108); texto(im, 96, 34, "UN TIMO", 24, "cream", centro=True, sombra="ink"); texto(im, 96, 70, "DENTRO", 24, "red", "white", centro=True); estampa(im, "Y SIGUE AHÍ", 96, 144, 16, 5); return im


# ============ PORTADAS ============
def abrigo_p():
    im = rayosv(3, "gold", "orange", 230); s = busto2(GEA, True); centra(im, s, 108); vertical.base(im, 356); barra_(im, 84); grande(im, 12, "SE FUGÓ", 24, "cream"); grande(im, 46, "ASÍ", 32); estampa(im, "¡FELIZ AÑO!", 108, 330, 16, 5); return im


def alambre_p():
    im = tinte(torre(2, "dia", 110), "ink", .35); mira_(im, contorno(G_(cable12(.24), 1.24), "gold"), 108, 210); barra_(im, 84); grande(im, 12, "UN TIMO", 24, "cream"); grande(im, 46, "DENTRO", 24, "red"); estampa(im, "NO SALE", 108, 330, 24, 5); return im


def barbero_p():
    im = rayosv(3, "sky", "blue", 230); s = busto2("karl", gesto="pillo"); centra(im, s, 118); vertical.base(im, 356); barra_(im, 84); grande(im, 12, "COMPRÓ", 24, "cream"); grande(im, 48, "UN PUENTE", 16); estampa(im, "LE DURÓ 3 s", 108, 332, 16, 5); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/12-miniatura-{n}.png", optimize=True)
    for n, f in (("1-abrigo", abrigo_p), ("2-alambre", alambre_p), ("3-barbero", barbero_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/12-portada-short-{n}.png", optimize=True)
