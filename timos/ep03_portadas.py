"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 3.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep03_portadas.py carpeta
"""
from ep03_cortos import *
from ep03_cortos import _REJAS


def busto2(quien="baldomera", guino=False, mira=0, gesto="pillo"): return contorno(amplia((dama if quien in DAMAS else retrato)(quien, 0, "guiño" if guino else 0, mira, gesto), 2), "cream")


def titular(im, a, b, ta=24, tb=24, y=24): grande(im, y, a, ta, "cream"); grande(im, y + ta + 12, b, tb)


def fila(im, x, y, n, paso=30, alto=1, izq=False):
    for k in range(n - 1, -1, -1): sp = cliente(k, izq=izq); pega(im, amplia(sp, alto) if alto > 1 else sp, x + k * paso, y)


def treinta(im, x, y): texto(im, x - 34, y, "30", 48, "gold", centro=True, sombra="ink"); texto(im, x + 50, y, "%", 48, "gold", centro=True, sombra="ink")


@lru_cache(None)
def portadilla():
    """Periódico con el titular grande."""
    c = capa(166, 132); d = lapiz(c); d.rectangle((1, 1, 164, 130), fill=C["cream"]); d.rectangle((8, 8, 157, 13), fill=C["ink"]); d.line((8, 17, 157, 17), fill=C["wine"]); texto(c, 82, 26, "ES UNA", 16, "ink", None, True); texto(c, 82, 50, "TRAMPA", 24, "red", None, True); [d.line((x, y, x + 40 - (x + y) % 9, y), fill=C["grey"]) for x in (12, 62, 112) for y in range(84, 126, 5)]; return contorno(c)


# ============ MINIATURAS ============
def mini_a():
    im = plaza(0, "ocaso", 72).copy(); im = tinte(im, "ink", .25); fila(im, -14, 122, 7, 32); pega(im, busto2(guino=True), 156, -12)
    treinta(im, 88, 14); s = sello("AL MES", "red", 24, 5); pega(im, s, 88 - s.width // 2, 66); return im


def mini_b():
    im = rayos(0, "wine", "ink").copy(); pega(im, gira(portadilla(), 5), 0, -2); fila(im, -14, 122, 7, 32); pega(im, busto2(mira=-1), 156, -12); return im


# ============ PORTADAS ============
def cuenta_p():
    im = rayosv(0, "wine", "choco", 180); pega(im, b := busto2(guino=True), 108 - b.width // 2, 92); vertical.base(im, 330); r = random.Random(4)
    for f in range(4):
        for k in range(9): m = amplia(E.monigote(*E.COL[(f + k) % 6]), 2); pega(im, gira(m, r.randrange(-60, 60)), 2 + k * 24 + r.randrange(-6, 6), 270 + f * 26 + r.randrange(-8, 8))
    treinta(im, 108, 18); s = sello("AL MES", "red", 24, 5); pega(im, s, 108 - s.width // 2, 70); return im


def palco_p():
    im = Image.new("RGBA", (VW, VH), C["ink"]); im = tinte(rayosv(0, "wine", "ink", 190), "ink", .2); pega(im, b := busto2(), 108 - b.width // 2, 84); d = lapiz(im)
    for x0, x1, s in ((0, 34, 1), (182, VW, -1)):
        d.rectangle((x0, 0, x1, VH), fill=C["red"]); [d.rectangle((x, 0, x + 4, VH), fill=C["wine"]) for x in range(x0 + 6, x1, 12)]; d.rectangle((x0 if s > 0 else x0, 210, x1, 218), fill=C["gold"], outline=C["ink"])
    d.rectangle((0, 296, VW, VH), fill=C["wine"], outline=C["ink"]); d.rectangle((0, 296, VW, 308), fill=C["gold"], outline=C["ink"]); [d.ellipse((x, 322, x + 22, 344), outline=C["gold"], width=3) for x in range(8, VW, 44)]
    d = lapiz(im); d.rectangle((0, 0, VW, 88), fill=C["ink"]); d.rectangle((0, 86, VW, 90), fill=C["gold"]); titular(im, "SE FUGÓ", "DEL TEATRO", 24, 16, 20); pega(im, s := sello("SIN PAGAR", "red", 16, 6), 108 - s.width // 2, 262); return im


def permiso_p():
    im = celdav(); pega(im, b := busto2(), 108 - b.width // 2, 100); pega(im, _REJAS, 0, -150); vertical.base(im, 356, "coal", "ink", "slate"); d = lapiz(im); d.rectangle((0, 0, VW, 92), fill=C["ink"]); d.rectangle((0, 90, VW, 94), fill=C["gold"])
    titular(im, "LIBRE POR", "CASADA", 16, 32, 16); pega(im, gira(amplia(E.anillo(1.0), 2).resize((105, 126), Image.NEAREST), -10), 98, 240); [destello(im, x, y, .3) for x, y in ((206, 262), (204, 300), (96, 352))]; return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/03-miniatura-{n}.png", optimize=True)
    for n, f in (("1-cuenta", cuenta_p), ("2-palco", palco_p), ("3-permiso", permiso_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/03-portada-short-{n}.png", optimize=True)
