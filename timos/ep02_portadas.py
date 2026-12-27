"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 2.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep02_portadas.py carpeta
"""
from ep02_cortos import *


def grande(quien, boca=0, guino=False, mira=0, gesto="normal", sombrero=True): return contorno(amplia(retrato(quien, boca, "guiño" if guino else 0, mira, gesto, sombrero), 2), "cream")


def rotulo(im, a, b, ta=24, tb=24, y=26):
    texto(im, 108, y, a, ta, "cream", centro=True, sombra="ink"); texto(im, 108, y + ta + 12, b, tb, "gold", centro=True, sombra="ink")


# ============ MINIATURAS ============
def ciudad(borra=1.0):
    """La capital prometida sobre la selva, al atardecer; con borra < 1 se deshace."""
    im = degradado([(0, "navy"), (40, "dusk"), (95, "mag"), (140, "orange"), (190, "peach")]); d = lapiz(im); r = random.Random(3)
    for _ in range(30): d.point((r.randrange(W), r.randrange(60)), fill=C["cream"])
    d.ellipse((30, 60, 178, 208), fill=C["peach"]); d.ellipse((38, 68, 170, 200), fill=C["cream"]); pega(im, follaje(4, 420, 60, "pine", "green", 14), -10, 150)
    for s, x in (("opera", 46), ("cupula", 128)): sp = edificio(s); se_borra(im, sp, x - sp.width // 2, 208 - sp.height, borra)
    d = lapiz(im); d.rectangle((0, 206, W, H), fill=C["pine"]); return im


def mini_a():
    im = mapa_costa(False, False).copy(); pega(im, amplia(trozo_poyais(), 2), -8, 62); pega(im, grande("macgregor", guino=True, gesto="pillo"), 166, -16)
    s = cartel("SE VENDE", 24); pega(im, s, 104 - s.width // 2, 6); pega(im, sello("NO EXISTE", "red", 24, 6), 4, 144); return im


def mini_b():
    im = ciudad(.55); pega(im, grande("macgregor", gesto="pillo", mira=-1), 166, -16); texto(im, 92, 22, "¿DÓNDE", 24, "cream", centro=True, sombra="wine"); texto(im, 92, 54, "ESTÁ?", 32, "gold", centro=True, sombra="wine"); return im


# ============ PORTADAS ============
def pais_():
    im = rayosv(0, "pine", "green", 180); pega(im, grande("macgregor", guino=True, gesto="pillo"), -32, 78); vertical.base(im, 346)
    for sp, x, y, g in ((bandera_(), 2, 100, 0), (gira(E.uniforme("red", "blush"), 8), 146, 86, 0), (gira(dolar_poyais().resize((79, 38), Image.NEAREST), -8), -4, 236, 0), (gira(libro(["1822"], "blue", 50, 64), 7), 160, 226, 0)): pega(im, sp, x, y)
    rotulo(im, "FABRICÓ", "UN PAÍS"); return im


def bandera_():
    c = capa(70, 84); asta(c, 6, 82, 78, .4, 58); return contorno(c)


def colchon_p():
    im = cielov("noche").copy(); d = lapiz(im); d.ellipse((164, 100, 196, 132), fill=C["cream"]); pega(im, grande("macgregor", .8, gesto="susto", sombrero=False), -32, 66); vertical.base(im, 346)
    pega(im, gira(amplia(E.colchon(), 3).resize((206, 72), Image.NEAREST), 5), -2, 254); rotulo(im, "SALTÓ AL", "COLCHÓN", y=22); return im


def opera_p():
    im = cielov("ocaso").copy(); pega(im, grande("macgregor", gesto="pillo", mira=-1), -32, 62); sp = contorno(amplia(edificio("opera"), 2), "cream"); pega(im, sp, 108 - sp.width // 2, 226); pega(im, sello("NO ESTÁ", "red", 24, 7), 14, 282); rotulo(im, "¿Y LA", "ÓPERA?", y=20); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/02-miniatura-{n}.png", optimize=True)
    for n, f in (("1-pais", pais_), ("2-colchon", colchon_p), ("3-opera", opera_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/02-portada-short-{n}.png", optimize=True)
