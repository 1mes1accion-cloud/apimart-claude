"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 10.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep10_portadas.py carpeta
"""
from ep10_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo", boca=0): return contorno(amplia((quien if callable(quien) else E.RET(quien))(boca, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


def barrotes(im, x0, x1, y0, y1, paso=44):
    d = lapiz(im)
    for x in range(x0, x1, paso): d.rectangle((x, y0, x + 9, y1), fill=C["slate"], outline=C["ink"], width=2); d.line((x + 3, y0 + 2, x + 3, y1 - 2), fill=C["grey"], width=2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "wine", "dusk").copy(); s = busto2(BLA, gesto="normal", mira=0); pega(im, s, 288 - s.width // 2, -30); barrotes(im, 196, 384, -4, 220, 46); d = lapiz(im)
    for k in range(9): pega(im, gira(contorno(carta5("AL SEÑOR", 84, 50), "ink"), (k * 37) % 30 - 15), -12 + (k * 47) % 124, 188 - (k // 3) * 24)
    texto(im, 100, 14, "50.000", 32, "gold", centro=True, sombra="ink"); texto(im, 100, 54, "CARTAS", 32, "cream", centro=True, sombra="ink"); estampa(im, "NO EXISTE", 262, 178, 24, 5); return im


def mini_b():
    im = rayos(3, "navy", "blue").copy(); s = busto2(NEM(2), True); pega(im, s, 96 - s.width // 2, -44)
    texto(im, 284, 36, "NO HAY", 32, "cream", centro=True, sombra="ink"); texto(im, 284, 90, "NIÑA", 48, "gold", centro=True, sombra="ink"); return im


# ============ PORTADAS ============
def nemo_p():
    im = rayosv(3, "navy", "blue", 230); s = busto2(NEM(2), True); centra(im, s, 116); vertical.base(im, 356); barra_(im, 110); grande(im, 12, "NO HAY", 24, "cream"); grande(im, 53, "NIÑA", 48); return im


def sobrina_p():
    im = cocinav(1).copy(); s = busto2("moza", gesto="firme"); centra(im, s, 122); tabla(im, 344); d = lapiz(im); [d.ellipse((4 + k * 36, 326 - k % 2 * 5, 38 + k * 36, 356 - k % 2 * 5), fill=C["white"], outline=C["mag"], width=2) for k in range(6)]; k = capa(64, 34); e = lapiz(k); e.polygon([(2, 30), (2, 8), (16, 20), (32, 2), (48, 20), (62, 8), (62, 30)], fill=C["gold"], outline=C["ink"]); [e.ellipse((a - 3, 21, a + 3, 27), fill=C[b]) for a, b in ((14, "red"), (32, "blue"), (50, "red"))]; centra(im, contorno(amplia(k, 2), "ink"), 92); barra_(im, 84); grande(im, 12, "LA RICA", 24, "cream"); grande(im, 46, "HEREDERA", 24); return im


def filtro_p():
    im = rayosv(3, "wine", "dusk", 230); pega(im, gira(cartav(), 4), 0, 82); s = busto2(NEM(3), True); centra(im, s, 176); vertical.base(im, 354); barra_(im, 84); grande(im, 12, "ABSURDO", 24, "cream"); grande(im, 46, "A POSTA", 24); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/10-miniatura-{n}.png", optimize=True)
    for n, f in (("1-nemo", nemo_p), ("2-sobrina", sobrina_p), ("3-filtro", filtro_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/10-portada-short-{n}.png", optimize=True)
