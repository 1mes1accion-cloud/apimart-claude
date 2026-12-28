"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 5.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep05_portadas.py carpeta
"""
from ep05_cortos import *


def busto2(quien="reis", guino=False, mira=0, gesto="pillo", peluca=False): s = retrato(quien, 0, "guiño" if guino else 0, mira, gesto); return contorno(amplia(con_peluca(s) if peluca else s, 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "green", "pine").copy(); pega(im, gira(contorno(escala(nota(), 1.45), "ink"), 6), 2, 84); pega(im, busto2(guino=True), 158, -8)
    texto(im, 104, 10, "NO SON", 24, "cream", centro=True, sombra="ink"); texto(im, 104, 38, "FALSOS", 32, "gold", centro=True, sombra="ink"); return im


def mini_b():
    im = rayos(3, "red", "wine").copy(); s = contorno(escala(nota(), 1.35), "ink"); pega(im, gira(s, 4), 6, 4); pega(im, gira(s, -4), 6, 108); d = lapiz(im); d.rectangle((-2, 82, 214, 132), fill=C["ink"], outline=C["gold"], width=2); pega(im, busto2("inspector", gesto="firme", mira=-1), 160, 0); texto(im, 98, 92, "¿CUÁL?", 32, "gold", centro=True); return im


# ============ PORTADAS ============
def carta_p():
    im = rayosv(3, "green", "pine", 200); centra(im, busto2("marang"), 98); vertical.base(im, 352); centra(im, gira(contorno(escala(carta5("AL BANCO"), 1.35), "ink"), 5), 258); barra_(im); grande(im, 14, "DIO LA CARTA", 16, "cream"); grande(im, 42, "AL TIMADOR", 16); return im


def parejas_p():
    im = rayosv(3, "red", "wine", 200); z = contorno(escala(nota(), 1.3), "ink"); [centra(im, gira(z, (3, -3)[k]), (106, 238)[k]) for k in range(2)]; estampa(im, "AUTÉNTICO", 108, 178, 16, 6, "green"); estampa(im, "AUTÉNTICO", 108, 318, 16, -5, "green"); barra_(im); grande(im, 14, "UNO ES UNA", 16, "cream"); grande(im, 42, "ESTAFA", 32); return im


def jueces_p():
    im = rayosv(3, "navy", "dusk", 200); centra(im, contorno(amplia(juezp(1, 0, True, "firme"), 2), "cream"), 100); vertical.base(im, 352); barra_(im); grande(im, 14, "¿CUÁNTO VALE", 16, "cream"); grande(im, 42, "UN BILLETE?", 16); d = lapiz(im); d.rectangle((4, 286, 212, 346), fill=C["ink"]); [(d.rectangle((6, y, 210, y + 26), fill=C["cream"], outline=C["ink"], width=2), texto(im, 108, y + 5, s, 16, col, None, True)) for y, s, col in ((288, "8.922 £", "green"), (317, "610.392 £", "red"))]; return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/05-miniatura-{n}.png", optimize=True)
    for n, f in (("1-carta", carta_p), ("2-parejas", parejas_p), ("3-jueces", jueces_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/05-portada-short-{n}.png", optimize=True)
