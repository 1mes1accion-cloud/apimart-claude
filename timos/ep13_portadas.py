"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 13.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep13_portadas.py carpeta
"""
from ep13_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo", boca=0): return contorno(amplia((quien if callable(quien) else E.RET(quien))(boca, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "gold", "orange").copy(); s = busto2(HA(4), True); pega(im, s, 300 - s.width // 2, 216 - s.height + 40)
    texto(im, 107, 22, "HERENCIA", 24, "cream", centro=True, sombra="ink"); texto(im, 107, 56, "PIRATA", 32, "white", centro=True, sombra="ink"); estampa(im, "YA CASI", 104, 134, 24, 5); return im


def mini_b():
    im = buckland13(3, "noche", True).copy(); im = im.crop((60, 34, 348, 196)).resize((W, H), Image.NEAREST).convert("RGBA"); im = tinte(im, "ink", .15); s = contorno(G_(cofre9(), 1.5), "gold"); mira_(im, s, 306, 156)
    texto(im, 108, 22, "¿DÓNDE", 32, "cream", centro=True, sombra="ink"); texto(im, 108, 64, "ESTÁ?", 32, "gold", centro=True, sombra="ink"); estampa(im, "NO LO SABE", 104, 146, 16, 5); return im


# ============ PORTADAS ============
def pregunta_p():
    im = rayosv(3, "wine", "red", 230); s = busto2(HA(4), gesto="susto"); centra(im, s, 366 - s.height); vertical.base(im, 356); barra_(im, 92); grande(im, 10, "¿DÓNDE", 32, "cream"); grande(im, 50, "ESTÁ?", 32); estampa(im, "NO LO SABE", 108, 330, 16, 5); return im


def jurado_p():
    im = tribu(276); s = busto2("jurx", gesto="firme"); centra(im, s, 372 - s.height); vertical.base(im, 356); mira_(im, G_(micro13(), 1.7), 108, 372); barra_(im, 84); grande(im, 12, "TERMINA", 24, "cream"); grande(im, 46, "LA FRASE", 24); estampa(im, "UN MALDITO", 108, 330, 16, 5); return im


def casa_p():
    im = doble(jardin13(), 150, 40, True); s = busto2("lady13", gesto="pillo"); centra(im, s, 372 - s.height); vertical.base(im, 356); barra_(im, 92); grande(im, 10, "VIVÍA", 32, "cream"); grande(im, 50, "AQUÍ", 32); estampa(im, "ERA SU CASA", 108, 332, 16, 5); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/13-miniatura-{n}.png", optimize=True)
    for n, f in (("1-pregunta", pregunta_p), ("2-jurado", jurado_p), ("3-casa", casa_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/13-portada-short-{n}.png", optimize=True)
