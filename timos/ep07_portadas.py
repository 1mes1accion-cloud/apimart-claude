"""Miniaturas (1920x1080) y portadas de los Shorts (1080x1920) del episodio 7.

Uso: KOKORO_DIR=/ruta TIMOS_TMP=/ruta python ep07_portadas.py carpeta
"""
from ep07_cortos import *


def busto2(quien, guino=False, mira=0, gesto="pillo"):
    f = quien if callable(quien) else (lambda *a: (dama if quien in DAMAS else retrato)(quien, *a)); return contorno(amplia(f(0, "guiño" if guino else 0, mira, gesto), 2), "cream")


def barra_(im, h=92): d = lapiz(im); d.rectangle((0, 0, VW, h), fill=C["ink"]); d.rectangle((0, h - 2, VW, h + 2), fill=C["gold"])


def estampa(im, s, x, y, tam=24, ang=6, col="red"): g = sello(s, col, tam, ang); pega(im, g, x - g.width // 2, y - g.height // 2)


# ============ MINIATURAS ============
def mini_a():
    im = rayos(3, "red", "wine").copy(); [pega(im, amplia(frente("sold", k), 2), x, 74) for k, x in enumerate((-18, 58))]; pega(im, busto2(CAP, True), 156, -8)
    texto(im, 102, 10, "¿CAPITÁN?", 16, "cream", centro=True, sombra="ink"); texto(im, 102, 34, "ZAPATERO", 24, "gold", centro=True, sombra="ink"); return im


def mini_b():
    im = rayos(3, "blue", "navy").copy(); pega(im, busto2(CAP, gesto="firme", mira=1), -22, -10); pega(im, busto2("alcalde7", gesto="susto", mira=-1), 178, -10); estampa(im, "DETENIDO", 180, 190, 32, 4); return im


# ============ PORTADAS ============
def autorizacion_p():
    im = rayosv(3, "red", "wine", 200); [pega(im, contorno(amplia(frente("sold", k), 2), "ink"), x, 124) for k, x in ((0, -34), (1, 162))]; centra(im, busto2(CAP, gesto="firme"), 96); vertical.base(im, 352); estampa(im, "FALSO", 108, 326, 32); barra_(im); grande(im, 14, "10 SOLDADOS", 16, "cream"); grande(im, 42, "DE VERDAD", 16); return im


def bano_p():
    im = banera_(3); barra_(im); grande(im, 14, "PIDIÓ PERMISO", 16, "cream"); grande(im, 42, "AL LADRÓN", 16); return im


def banera_(t):
    im = Image.new("RGBA", (VW, VH), C["ice"]); d = lapiz(im); [d.rectangle((x, yy, x + 23, yy + 23), outline=C["white"]) for x in range(0, VW, 24) for yy in range(0, 324, 24)]; d.rectangle((0, 318, VW, VH), fill=C["blue"]); [d.line((x, 318, x - 20, VH), fill=C["navy"]) for x in range(10, VW + 60, 30)]
    s = busto2(JAE, True); centra(im, s.crop((0, 0, s.width, 176)), 100); b = banera(); pega(im, escala(b, 1.1), 108 - int(b.width * .55), 262); E.burbujas7(im, t, 20, 196, 270); pega(im, amplia(pato(), 2), 148, 212); return im


def pasaporte_p():
    im = encuadra(sala7(), X0, 60); centra(im, busto2(VOJ, gesto="pena"), 98, 88); vertical.base(im, 352); p = gira(contorno(pasaporte7(), "cream"), -8); pega(im, p, 166 - p.width // 2, 218); estampa(im, "¿O NO?", 84, 338, 24); barra_(im); grande(im, 14, "SOLO QUERÍA", 16, "cream"); grande(im, 42, "UN PASAPORTE", 16); return im


if __name__ == "__main__":
    for n, f in (("a", mini_a), ("b", mini_b)): f().convert("RGB").resize((1920, 1080), Image.NEAREST).save(f"{sys.argv[1]}/07-miniatura-{n}.png", optimize=True)
    for n, f in (("1-autorizacion", autorizacion_p), ("2-bano", bano_p), ("3-pasaporte", pasaporte_p)): f().convert("RGB").resize((1080, 1920), Image.NEAREST).save(f"{sys.argv[1]}/07-portada-short-{n}.png", optimize=True)
