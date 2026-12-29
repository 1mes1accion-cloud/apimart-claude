"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 8.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep08_portadas.py carpeta
"""
from ep08_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo", boca=0):
    f = quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)); return contorno(amplia(f(boca, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "wine", "dusk").copy(); pega(im, busto2(CAS, True), 146, -24); pega(im, gira(contorno(sobre8(150, 92), "cream"), 5), 14, 104)
    texto(im, 98, 10, "¿HIJA", 24, "cream", centro=True, sombra="ink"); texto(im, 98, 40, "SECRETA?", 24, "gold", centro=True, sombra="ink"); return im


def mini_b():
    im = rayos(3, "gold", "orange").copy(); pega(im, busto2(CAR, gesto="firme", mira=1), -34, -34); pega(im, busto2(REY, True), 178, -10); dice(im, 128, 12, ["NO LA", "CONOZCO."], 16, t=16); estampa(im, "¡VERDAD!", 272, 190, 24, -4, "green"); return im


# ============ PORTADAS ============
def recibo_p():
    im = rayosv(3, "navy", "blue", 200); centra(im, busto2(CAS, True), 82); vertical.base(im, 352); pega(im, gira(contorno(recibo8(1, 1), "ink"), -4), 4, 246); estampa(im, "AUTÉNTICO", 108, 356, 16, -4, "green"); barra_(im); grande(im, 14, "EL PAPEL FALSO", 8, "cream"); grande(im, 30, "Y EL RECIBO", 16, "cream"); grande(im, 56, "VERDADERO", 16); return im


def negacion_p():
    im = rayosv(3, "red", "wine", 200); centra(im, busto2(CAR, gesto="firme"), 124); vertical.base(im, 352); dice(im, 36, 104, ["NO LA", "CONOZCO."], 60, t=16); estampa(im, "¡VERDAD!", 108, 328, 24, -5, "green"); barra_(im); grande(im, 14, "LO NEGÓ. ESO", 16, "cream"); grande(im, 42, "LO PROBABA", 16); return im


def cheque_p():
    im = rayosv(3, "gold", "orange", 200); centra(im, busto2(CAR, gesto="pillo"), 74); vertical.base(im, 352); s = cheque8().resize((206, 98), Image.NEAREST); centra(im, gira(contorno(s, "ink"), -4), 262); barra_(im); grande(im, 12, "FUE TESTIGO:", 16, "cream"); grande(im, 40, "64,40 $", 24); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/08-miniatura-{n}.png", optimize=True)
    for n, f in (("1-recibo", recibo_p), ("2-negacion", negacion_p), ("3-cheque", cheque_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/08-portada-short-{n}.png", optimize=True)
