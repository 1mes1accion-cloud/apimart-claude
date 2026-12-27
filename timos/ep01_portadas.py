"""Portadas de los Shorts del episodio 1 (1080x1920). Lo importante queda entre y=20 e y=320: abajo YouTube pone las visitas.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep01_portadas.py carpeta
"""
import sys
from ep01_cortos import *


def grande(quien, **k): return contorno(amplia(busto(quien, **k), 2), "cream")


def rotulo(im, a, b, ta=24, tb=24, y=26):
    texto(im, 108, y, a, ta, "cream", centro=True, sombra="ink"); texto(im, 108, y + ta + 12, b, tb, "gold", centro=True, sombra="ink")


def soborno_():
    im = parisv(3, h=214, tx=36); pega(im, grande("lustig", parpado="guiño", gesto="pillo"), 0, 84); base(im, 350); pega(im, gira(sobre_grande("SOBORNO"), 7), -6, 253)
    rotulo(im, "VENDIÓ", "LA TORRE", 32, y=22); return im


def maquina_():
    im = rayosv(0, "pine", "green", 180); pega(im, grande("lustig", gesto="pillo"), -13, 80)
    for x, y, g in ((-8, 112, 24), (178, 104, -20), (-10, 166, -14), (182, 160, 30), (6, 214, 20), (164, 212, -18)): pega(im, gira(E.dolar(), g), x, y)
    base(im, 346); pega(im, caja(.6, luz_=True), 28, 246); rotulo(im, "¿COPIA", "DINERO?"); return im


def pruebas_():
    im = parisv(3, h=214, tx=36, tipo="noche", desv=.42); pega(im, grande("lustig", gesto="susto", mira=-1), 0, 88); base(im, 350, "navy", "ink", "dusk"); rotulo(im, "¿Y SI ES", "MENTIRA?"); pega(im, sello("SIN PRUEBAS", "red", 16, 7), 5, 268); return im


if __name__ == "__main__":
    for n, f in (("1-soborno", soborno_), ("2-maquina", maquina_), ("3-pruebas", pruebas_)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/portada-{n}.png", optimize=True)
