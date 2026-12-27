"""Miniaturas del episodio 1 (1920x1080). Uso: python ep01_miniatura.py carpeta"""
import os, sys
from pixel import *
from fondos import *
from objetos import *


def fondo(tx, h=206, desv=0.0):
    im = degradado([(0, "navy"), (40, "dusk"), (95, "mag"), (140, "orange"), (190, "peach")]); d = lapiz(im); r = random.Random(3)
    for _ in range(30): d.point((r.randrange(W), r.randrange(60)), fill=C["cream"])
    d.ellipse((tx - 74, 66, tx + 74, 214), fill=C["peach"]); d.ellipse((tx - 66, 74, tx + 66, 206), fill=C["cream"]); pega(im, tejados(5, 420, 96, 0, "dusk", "navy", "peach", alt=(20, 44)), -10, 120)
    tw = np.array(torre_c(h))
    if desv: by = np.tile(BAYER, (tw.shape[0] // 4 + 1, tw.shape[1] // 4 + 1))[:tw.shape[0], :tw.shape[1]]; yy = np.linspace(1.35, .1, tw.shape[0])[:, None]; tw[by < desv * yy] = 0
    tw = Image.fromarray(tw); pega(im, tw, tx - tw.width // 2, 212 - h); d = lapiz(im); d.rectangle((0, 206, W, H), fill=C["choco"]); return im


def grande(quien, **k): return contorno(amplia(busto(quien, **k), 2), "cream")


def a():
    im = fondo(104); pega(im, grande("lustig", parpado="guiño", gesto="pillo"), 178, -2); s = cartel("SE VENDE", 24); pega(im, amplia(s, 1), 107 - s.width // 2, 62); pega(im, sello("OTRA VEZ", "red", 24, 6), 6, 134); return im


def b():
    im = fondo(92, desv=.62); pega(im, grande("lustig", gesto="pillo", mira=-1), 178, -2); texto(im, 92, 84, "¿LA", 40, "cream", centro=True, sombra="wine"); texto(im, 96, 146, "VENDIÓ?", 24, "gold", centro=True, sombra="wine"); return im


if __name__ == "__main__":
    for n, f in (("a", a), ("b", b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/miniatura-{n}.png", optimize=True)
