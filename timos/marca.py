"""Logo y cabecera de «Historia de un Timo». Uso: python marca.py"""
from pixel import *
import clip_fondos as F


def logo():
    n = 100                                     # 100 px x8 = 800
    im = rayos_bg(n, n, 50, 62, "wine", "mag", 8, .2, 130)
    b = busto("anfitrion", 0, "guiño", 0, "pillo")
    pega(im, b, 50 - 60, 7)
    return im.convert("RGB").resize((800, 800), Image.NEAREST)


def cabecera():
    w, h = 512, 288                             # x5 = 2560x1440; zona segura 309x84 en el centro
    im = degradado([(0, "ink"), (60, "navy"), (125, "dusk"), (175, "mag"), (215, "orange"), (250, "peach")], w, h)
    d = lapiz(im); r = F.random.Random(8)
    for _ in range(90): d.point((r.randrange(w), r.randrange(110)), fill=C[r.choice(["cream", "sky", "white"])])
    d.ellipse((330, 120, 440, 230), fill=C["peach"]); d.ellipse((336, 126, 434, 224), fill=C["cream"])
    for k, (x, y) in enumerate(((30, 60), (150, 40), (300, 62), (430, 48))): pega(im, F.nube(k, 90, ("mag", "orange")[k % 2]), x, y)
    pega(im, F.tejados(5, w + 20, 110, 0, "dusk", "navy", "peach", alt=(30, 66)), -10, 158)
    tw = F.torre_c(178); pega(im, tw, 52 - tw.width // 2, 56); s = cartel(t=8); pega(im, s, 52 - s.width // 2, 130)
    pega(im, F.tejados(11, w, 90, 0, "choco", "ink", "gold", alt=(20, 46)), 100, 176)
    d = lapiz(im); d.rectangle((0, 262, w, h), fill=C["choco"]); d.line((0, 262, w, 262), fill=C["brown"])
    pega(im, busto("anfitrion", 0, False, -1, "pillo"), 322, 94)
    d = lapiz(im); d.rectangle((0, 234, w, h), fill=C["ink"]); d.line((0, 234, w, 234), fill=C["gold"])
    texto(im, 104, 104, "HISTORIA", 24, "cream", sombra="wine"); texto(im, 104, 135, "DE UN TIMO", 24, "gold", sombra="wine")
    texto(im, 105, 168, "GRANDES ENGAÑOS EN PIXEL ART", 8, "white")
    return im


if __name__ == "__main__":
    logo().save(f"{AQUI}/marca/logo.png"); cabecera().convert("RGB").resize((2560, 1440), Image.NEAREST).save(f"{AQUI}/marca/cabecera.png", optimize=True)
