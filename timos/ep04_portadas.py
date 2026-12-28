"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 4.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep04_portadas.py carpeta
"""
from ep04_cortos import *


def busto2(quien="han", guino=False, mira=0, gesto="pillo"): return contorno(amplia((E.ESPECIAL.get(quien) or (lambda *a: retrato(quien, *a)))(0, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "red", "wine").copy(); s = adultera(); s = s.resize((int(s.width * 1.35), int(s.height * 1.35)), Image.NEAREST); pega(im, gira(s, 5), 8, 76); pega(im, busto2(guino=True), 158, -8)
    texto(im, 104, 10, "LO PINTÉ", 24, "cream", centro=True, sombra="ink"); texto(im, 104, 38, "YO", 48, "gold", centro=True, sombra="ink"); return im


def mini_b():
    im = rayos(3, "sky", "blue").copy(); s = adultera(); s = s.resize((int(s.width * 1.5), int(s.height * 1.5)), Image.NEAREST); pega(im, gira(s, 4), 6, 22); pega(im, busto2("goring", mira=-1), 128, 0); estampa(im, "FALSO", 106, 172, 40, 7); return im


# ============ PORTADAS ============
def receta_p():
    im = cocinav().copy(); s = emaus(); s = s.resize((int(s.width * 1.4), int(s.height * 1.4)), Image.NEAREST); centra(im, gira(s, -5), 104); g = gira(amplia(telefono40(1, True), 2), 14); o = olla(); o = o.resize((int(o.width * 1.25), int(o.height * 1.25)), Image.NEAREST); centra(im, o, 230)
    d = lapiz(im); [d.polygon([(x, 356), (x + 7, 336 - (x % 3) * 5), (x + 14, 356)], fill=C["gold"], outline=C["orange"]) for x in range(34, 180, 15)]; pega(im, contorno(g, "cream"), 56, 168); barra_(im); grande(im, 14, "COCINA UN", 16, "cream"); grande(im, 42, "VERMEER", 24); return im


def prueba_p():
    im = rayosv(3, "gold", "orange", 200); centra(im, busto2(guino=True), 102); vertical.base(im, 352); barra_(im); grande(im, 12, "DEMUESTRO", 16, "cream"); grande(im, 40, "QUE SOY", 24, "cream"); estampa(im, "CULPABLE", 108, 316, 24, 6); return im


def dedicatoria_p():
    im = rayosv(3, "red", "wine", 200); centra(im, busto2(gesto="pena"), 100); vertical.base(im, 352); barra_(im); grande(im, 12, "ME HAN", 32, "cream"); grande(im, 60, "FALSIFICADO", 16); d = lapiz(im); d.rectangle((6, 296, 210, 346), fill=C["cream"], outline=C["ink"], width=2); texto(im, 108, 302, "DIJO EL", 8, "ink", None, True); texto(im, 109, 318, "FALSIFICADOR", 16, "red", None, True); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/04-miniatura-{n}.png", optimize=True)
    for n, f in (("1-receta", receta_p), ("2-prueba", prueba_p), ("3-dedicatoria", dedicatoria_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/04-portada-short-{n}.png", optimize=True)
