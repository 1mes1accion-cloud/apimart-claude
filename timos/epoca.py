"""Personajes, barcos y decorados de principios del siglo XIX, reutilizables entre episodios."""
from objetos import *

_CLARA = ("skin", "skin2", "skin3")
GENTE = {      # piel, pelo, traje, saco (base, sombra, luz), sombrero, rasgos
    "macgregor": dict(pelo="orange", pelo2="tan", traje="general", saco=("green", "pine", "mint"), cuello="red", sombrero="bicornio", patillas=1),
    "rey": dict(piel=("tan", "brown", "choco"), pelo="ink", pelo2="coal", traje="general", saco=("red", "wine", "blush"), cuello="navy", sombrero="corona"),
    "hastie": dict(pelo="brown", pelo2="tan", traje="obrero", saco=("slate", "coal", "grey"), sombrero="gorra", barba=1),
    "picken": dict(pelo="sand", pelo2="gold", traje="caballero", saco=("mag", "dusk", "blush"), sombrero="chistera", corbata="gold"),
    "banquero": dict(pelo="grey", pelo2="ice", traje="caballero", saco=("coal", "ink", "slate"), sombrero="chistera", patillas=1, gafas=1, corbata="white"),
    "zapatero": dict(pelo="choco", pelo2="brown", traje="obrero", saco=("wine", "choco", "mag"), sombrero=None, barba=1),
    "frances": dict(pelo="choco", pelo2="brown", traje="caballero", saco=("blue", "navy", "sky"), sombrero="calvo", gafas=1, bigote=1, corbata="red"),
    "socio": dict(pelo="ink", pelo2="slate", traje="caballero", saco=("tan", "brown", "sand"), sombrero="chistera", patillas=1, corbata="wine"),
}


@lru_cache(3000)
def retrato(quien, boca=0.0, parpado=False, mira=0, gesto="normal", sombrero=True):
    """Medio cuerpo de 120x140, con las mismas medidas que busto(). boca se redondea a 0-5."""
    G = GENTE[quien]; pi, p2, p3 = G.get("piel", _CLARA); sa, s2, sl = G["saco"]; pe, pe2 = G["pelo"], G["pelo2"]
    im = capa(120, 140); d = lapiz(im); p = lambda pts, c: d.polygon(pts, fill=C[c])
    # hombros
    p([(4, 140), (9, 112), (20, 103), (44, 94), (76, 94), (100, 103), (111, 112), (116, 140)], sa); p([(78, 96), (100, 103), (111, 112), (116, 140), (92, 140)], s2); d.line([(9, 113), (20, 104), (42, 96)], fill=C[sl])
    d.rectangle((49, 80, 71, 98), fill=C[p2]); p([(49, 86), (71, 82), (71, 90), (49, 96)], p3)
    t = G["traje"]
    if t == "general":
        p([(44, 98), (76, 98), (82, 140), (38, 140)], "cream"); p([(62, 98), (76, 98), (82, 140), (62, 140)], "sand"); d.line((60, 100, 60, 140), fill=C["ink"])
        for y in (106, 117, 128, 138): d.rectangle((47, y, 50, y + 3), fill=C["gold"]); d.rectangle((70, y, 73, y + 3), fill=C["gold"])
        p([(42, 88), (54, 92), (60, 100), (57, 103), (40, 99)], G["cuello"]); p([(78, 88), (66, 92), (60, 100), (63, 103), (80, 99)], G["cuello"]); d.line([(42, 88), (54, 92), (60, 100)], fill=C["gold"]); d.line([(78, 88), (66, 92), (60, 100)], fill=C["gold"])
        for x, m in ((6, 1), (92, -1)):
            d.ellipse((x, 98, x + 22, 110), fill=C["gold"]); d.arc((x, 98, x + 22, 110), 180, 360, fill=C["cream"])
            for k in range(x + 1, x + 22, 3): d.line((k, 107, k - m, 118), fill=C["sand" if (k - x) % 2 else "gold"], width=2)
        if quien == "macgregor":
            p([(84, 140), (102, 104), (107, 107), (92, 140)], "red")
            d.rectangle((26, 119, 30, 131), fill=C["mint"]); d.rectangle((22, 123, 34, 127), fill=C["mint"]); d.rectangle((25, 113, 31, 118), fill=C["red"])
        else: d.arc((38, 90, 82, 128), 20, 160, fill=C["gold"], width=2); d.ellipse((55, 122, 65, 132), fill=C["gold"]); d.ellipse((58, 125, 62, 129), fill=C["red"])
    elif t == "toga":
        p([(46, 96), (74, 96), (64, 122), (56, 122)], "white"); p([(52, 98), (68, 98), (64, 116), (56, 116)], "ice"); [d.line((x, 112, x - 5 + (x > 60) * 10, 140), fill=C[s2 if x > 60 else sl]) for x in (30, 40, 80, 90)]
        p([(44, 94), (38, 106), (54, 140), (60, 140), (60, 124)], sl); p([(76, 94), (82, 106), (66, 140), (60, 140), (60, 124)], s2); d.line([(40, 98), (60, 128), (80, 98)], fill=C["gold"], width=2); d.ellipse((54, 122, 66, 134), fill=C["gold"]); d.ellipse((57, 125, 63, 131), fill=C["red"])
    elif t == "militar":
        p([(44, 92), (60, 104), (76, 92), (72, 122), (48, 122)], "cream" if sa != "ice" else "white"); p([(57, 100), (63, 100), (65, 122), (60, 126), (55, 122)], "ink"); p([(43, 92), (34, 104), (46, 112), (58, 126), (58, 140), (30, 140), (24, 104)], sa); p([(77, 92), (86, 104), (74, 112), (62, 126), (62, 140), (92, 140), (96, 104)], s2)
        d.line([(43, 92), (34, 104), (46, 112), (60, 126), (74, 112), (86, 104), (77, 92)], fill=C["ink"]); d.line((60, 126, 60, 140), fill=C["ink"]); [d.rectangle((62, y, 65, y + 3), fill=C["gold"]) for y in (129, 137)]
        for x in (20, 82): d.rectangle((x, 120, x + 18, 138), outline=C["ink"]); d.rectangle((x, 120, x + 18, 125), fill=C[sl], outline=C["ink"]); d.point((x + 9, 127), fill=C["gold"])
        for x in (12, 86): d.polygon([(x, 106), (x + 20, 99), (x + 22, 104), (x + 2, 111)], fill=C[G.get("hombro", sl)], outline=C["ink"])
    elif t == "caballero":
        p([(45, 96), (75, 96), (68, 140), (52, 140)], "cream"); p([(44, 86), (54, 90), (60, 98), (48, 104), (42, 98)], "white"); p([(76, 86), (66, 90), (60, 98), (72, 104), (78, 98)], "ice"); c = G["corbata"]
        p([(50, 96), (70, 96), (66, 106), (60, 110), (54, 106)], c); p([(58, 106), (63, 106), (66, 120), (56, 122)], c); d.line((58, 98, 56, 105), fill=C["ink"])
        p([(43, 94), (32, 104), (42, 114), (40, 120), (54, 140), (58, 140)], sl); p([(77, 94), (88, 104), (78, 114), (80, 120), (66, 140), (62, 140)], s2)
        d.line([(43, 94), (32, 104), (42, 114), (40, 120), (54, 140)], fill=C["ink"]); d.line([(77, 94), (88, 104), (78, 114), (80, 120), (66, 140)], fill=C["ink"])
    else:
        p([(44, 94), (76, 94), (68, 140), (52, 140)], "cream"); p([(62, 98), (76, 94), (68, 140), (62, 140)], "sand"); p([(44, 92), (60, 100), (76, 92), (78, 100), (62, 110), (56, 110), (42, 100)], "red"); p([(60, 100), (76, 92), (78, 100), (62, 110)], "wine")
        d.line([(44, 94), (52, 140)], fill=C["ink"], width=2); d.line([(76, 94), (68, 140)], fill=C["ink"], width=2)
    # cabeza
    d.ellipse((27, 56, 33, 69), fill=C[pi]); d.ellipse((87, 56, 93, 69), fill=C[p2]); d.point([(30, 62), (30, 64)], fill=C[p3])
    p([(36, 34), (84, 34), (87, 58), (85, 74), (76, 88), (66, 94), (54, 94), (44, 88), (35, 74), (33, 58)], pi); p([(76, 34), (84, 34), (87, 58), (85, 74), (76, 88), (66, 94), (58, 94), (73, 82), (79, 64)], p2)
    # pelo
    so = G["sombrero"] if sombrero else None
    if so == "calvo" or (so is None and quien == "frances"):
        d.pieslice((36, 14, 84, 58), 180, 360, fill=C[pi]); d.pieslice((62, 15, 84, 58), 270, 360, fill=C[p2]); d.arc((44, 18, 66, 40), 200, 260, fill=C["cream"])
        for x in (29, 81): d.ellipse((x, 38, x + 11, 58), fill=C[pe]); d.ellipse((x + 2, 40, x + 7, 47), fill=C[pe2])
    else:
        d.pieslice((33, 12, 87, 66), 180, 360, fill=C[pe]); p([(33, 38), (33, 58), (38, 52), (42, 40)], pe); p([(87, 38), (87, 58), (82, 52), (78, 40)], pe)
        for k, x in enumerate(range(38, 80, 7)): d.ellipse((x, 32 + k % 2 * 2, x + 9, 42 + k % 2 * 2), fill=C[pe])
        d.arc((40, 16, 70, 50), 190, 260, fill=C[pe2], width=2)
        if G.get("tupe") and not so:       # pelo largo echado hacia atrás
            p([(34, 40), (30, 26), (40, 12), (60, 5), (80, 10), (92, 24), (90, 46), (84, 50), (82, 34), (70, 26), (54, 36), (40, 34)], pe); d.line([(42, 32), (52, 18), (72, 12)], fill=C[pe2], width=2); d.line([(56, 32), (66, 20), (84, 20)], fill=C[pe2], width=2); d.line([(74, 26), (86, 34), (87, 44)], fill=C["slate" if pe == "grey" else "choco"], width=2)
        if quien == "macgregor" and not sombrero: p([(44, 20), (56, 8), (72, 12), (82, 24), (70, 34), (50, 32)], pe); d.line([(48, 20), (58, 12), (70, 15)], fill=C[pe2], width=2)
    if G.get("patillas"): p([(33, 50), (39, 50), (42, 74), (37, 77), (33, 68)], pe); p([(87, 50), (81, 50), (78, 74), (83, 77), (87, 68)], pe); d.line((35, 54, 37, 72), fill=C[pe2])
    if G.get("barba"): p([(33, 58), (38, 60), (42, 74), (52, 77), (60, 75), (68, 77), (78, 74), (82, 60), (87, 58), (85, 76), (76, 91), (66, 98), (54, 98), (44, 91), (35, 76)], pe); p([(60, 76), (68, 77), (78, 74), (82, 60), (87, 58), (85, 76), (76, 91), (66, 98), (62, 98)], {"ice": "grey", "grey": "slate", "choco": "ink"}.get(pe, "choco")); d.line([(40, 72), (46, 84), (54, 91)], fill=C[pe2])
    if G.get("perilla"): p([(52, 86), (68, 86), (66, 96), (60, 101), (54, 96)], pe); p([(60, 76), (50, 79), (46, 77), (54, 74)], pe); p([(60, 76), (70, 79), (74, 77), (66, 74)], pe)
    if so and so != "calvo": d.rectangle((39, 38, 81, 43), fill=C[p3])
    # ojos
    ey = 58; ce = pe if pe not in ("sand", "grey", "orange") else {"sand": "tan", "grey": "slate", "orange": "tan"}[pe]
    for s, ex in ((-1, 50), (1, 70)):
        if parpado is True or (parpado == "guiño" and s == 1): d.line((ex - 4, ey + 1, ex + 4, ey + 1), fill=C["ink"]); d.line((ex - 3, ey + 2, ex + 3, ey + 2), fill=C[p3])
        else:
            hh = 4 if gesto == "susto" else 2; d.rectangle((ex - 4, ey - hh + 1, ex + 4, ey + 2 + (hh > 2)), fill=C["white"]); d.line((ex - 4, ey - hh, ex + 4, ey - hh), fill=C["ink"]); px = ex + mira * 2; d.rectangle((px - 1, ey - 1, px + 1, ey + 2), fill=C["ink"]); d.point((px - 1, ey - 1), fill=C["white"])
        by = ey - 7 - (3 if gesto == "susto" else 0) - (2 if parpado == "guiño" and s < 0 else 0); a, b = {"normal": (0, 0), "pillo": (-1, 1), "susto": (1, -1), "pena": (2, -2), "firme": (-1, 1)}[gesto]; a, b = (a, b) if s < 0 else (b, a)
        d.line((ex - 6, by + a, ex + 5, by + b), fill=C[ce], width=3)
    if G.get("gafas"):
        for ex in (50, 70): d.ellipse((ex - 7, ey - 6, ex + 7, ey + 7), outline=C["gold"])
        d.line((57, ey, 63, ey), fill=C["gold"])
    p([(59, 57), (62, 57), (67, 70), (60, 73), (55, 70)], p2); p([(59, 57), (61, 57), (61, 70), (56, 70)], pi); d.line((56, 72, 65, 72), fill=C[p3])
    if quien != "rey":
        for ex in (43, 77): d.line((ex - 3, 71, ex + 2, 71), fill=C["blush"])
    ab = int(round(cl(boca) * 5)); my = 82
    if G.get("bigote"): p([(60, 75), (49, 78), (45, 75), (54, 73)], pe); p([(60, 75), (71, 78), (75, 75), (66, 73)], pe)
    if ab >= 1: d.ellipse((54 + (ab > 3), my - 1, 66 - (ab > 3), my + ab), fill=C["wine"]); d.line((56, my, 64, my), fill=C["white"])
    elif gesto == "pillo": d.line([(51, my - 1), (55, my + 1), (64, my + 1), (70, my - 3)], fill=C["wine"]); d.point((71, my - 4), fill=C[p3])
    elif gesto == "pena": d.line([(53, my + 3), (57, my + 1), (63, my + 1), (67, my + 3)], fill=C["wine"])
    else: d.line((54, my, 66, my), fill=C["wine"])
    # sombrero
    if so == "bicornio":
        p([(4, 38), (16, 22), (36, 8), (60, 2), (84, 8), (104, 22), (116, 38), (92, 37), (60, 33), (28, 37)], "ink"); p([(28, 37), (60, 33), (92, 37), (80, 26), (60, 22), (40, 26)], "coal"); d.line([(5, 37), (17, 22), (37, 9), (60, 3), (83, 9), (103, 22), (115, 37)], fill=C["gold"], width=2)
        d.ellipse((52, 9, 68, 25), fill=C["cream"]); d.ellipse((55, 12, 65, 22), fill=C["green"]); d.rectangle((59, 20, 61, 32), fill=C["gold"])
    elif so == "corona":
        p([(36, 36), (33, 12), (44, 24), (52, 8), (60, 22), (68, 8), (76, 24), (87, 12), (84, 36)], "gold"); p([(70, 12), (76, 24), (87, 12), (84, 36), (68, 36)], "sand"); d.rectangle((35, 31, 85, 37), fill=C["gold"]); d.line((36, 32, 84, 32), fill=C["cream"])
        for x, c in ((46, "red"), (60, "sky"), (74, "red")): d.rectangle((x - 2, 33, x + 1, 36), fill=C[c])
        for x, y in ((33, 11), (52, 7), (68, 7), (87, 11)): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C["cream"])
    elif so == "chistera":
        p([(38, 36), (36, 3), (84, 3), (82, 36)], "coal"); p([(70, 3), (84, 3), (82, 36), (69, 36)], "ink"); d.ellipse((36, 0, 84, 7), fill=C["slate"]); d.line((40, 8, 41, 30), fill=C["slate"], width=2); d.rectangle((38, 28, 82, 35), fill=C[G.get("corbata", "wine") if G.get("corbata") != "white" else "wine"]); p([(22, 38), (30, 34), (90, 34), (98, 38), (88, 42), (32, 42)], "coal"); d.line((26, 37, 74, 37), fill=C["slate"])
    elif so == "birrete":
        p([(33, 37), (35, 16), (48, 10), (72, 10), (85, 16), (87, 37)], sa); p([(72, 10), (85, 16), (87, 37), (74, 37)], s2); [d.line((x, 12, x + (x - 60) // 8, 36), fill=C[sl]) for x in (47, 73)]; d.line((36, 17, 47, 12), fill=C[sl]); d.line((34, 36, 86, 36), fill=C[sl]); [d.line((60, 9, x, y), fill=C["blue"], width=2) for x, y in ((50, 5), (54, 1), (60, 0), (66, 1), (70, 5), (48, 10), (72, 10))]
    elif so == "canotier":
        p([(38, 34), (39, 16), (81, 16), (82, 34)], "sand"); p([(72, 16), (81, 16), (82, 34), (73, 34)], "tan"); d.line((40, 17, 71, 17), fill=C["cream"]); d.rectangle((38, 25, 82, 33), fill=C["wine"]); p([(16, 38), (24, 34), (96, 34), (104, 38), (96, 42), (24, 42)], "sand"); d.line((20, 37, 78, 37), fill=C["cream"])
    elif so == "bombin":
        d.pieslice((36, 5, 84, 65), 180, 360, fill=C["choco"]); d.pieslice((60, 6, 84, 64), 270, 360, fill=C["ink"]); d.arc((41, 9, 70, 50), 195, 265, fill=C["tan"]); d.rectangle((36, 29, 84, 35), fill=C["wine"]); p([(22, 38), (28, 34), (92, 34), (98, 38), (90, 42), (30, 42)], "choco"); d.line((26, 37, 74, 37), fill=C["brown"])
    elif so == "plato":
        c = G.get("gorra", sa); p([(24, 22), (34, 8), (60, 3), (86, 8), (96, 22), (84, 30), (36, 30)], c); p([(74, 5), (86, 8), (96, 22), (84, 30), (72, 30)], G.get("gorra2", s2)); d.line([(27, 20), (36, 9), (60, 4)], fill=C["white" if c == "white" else sl]); d.rectangle((35, 27, 85, 35), fill=C[G.get("banda", "ink")]); d.ellipse((55, 12, 65, 22), fill=C["gold"]); d.ellipse((58, 15, 62, 19), fill=C[G.get("banda", "ink")])
        p([(32, 40), (37, 34), (83, 34), (88, 40), (60, 46)], "ink"); d.line((40, 36, 70, 36), fill=C["slate"])
    elif so == "fieltro":
        c, c2, c3 = G.get("gorra", "slate"), G.get("gorra2", "coal"), G.get("gorra3", "grey"); p([(37, 36), (40, 13), (48, 7), (59, 12), (72, 6), (81, 13), (84, 36)], c); p([(71, 7), (81, 13), (84, 36), (74, 36)], c2); d.line([(41, 14), (49, 8), (58, 12)], fill=C[c3]); d.line([(58, 12), (61, 22)], fill=C[c2]); p([(37, 27), (83, 27), (84, 36), (36, 36)], "ink")
        p([(16, 40), (25, 34), (95, 34), (105, 38), (97, 42), (60, 45), (22, 43)], c); p([(80, 34), (95, 34), (105, 38), (97, 42), (76, 44)], c2); d.line([(18, 39), (26, 35), (75, 35)], fill=C[c3])
    elif so == "boina":
        c, c2 = G.get("gorra", "wine"), G.get("gorra2", "choco"); p([(28, 34), (22, 24), (30, 12), (54, 6), (84, 10), (92, 22), (88, 32), (60, 30)], c); p([(70, 8), (84, 10), (92, 22), (88, 32), (74, 31)], c2); d.line((58, 7, 60, 1), fill=C[c], width=3); d.line([(31, 14), (54, 8)], fill=C["mag"]); d.line([(34, 35), (60, 32), (86, 34)], fill=C["ink"], width=3)
    elif so == "gorra":
        t1, t2, t3 = G.get("visera", ("tan", "brown", "sand")); p([(33, 34), (34, 20), (46, 11), (72, 10), (86, 20), (88, 34)], t1); p([(70, 10), (86, 20), (88, 34), (72, 34)], t2); d.line([(37, 20), (47, 13), (66, 12)], fill=C[t3]); p([(28, 40), (34, 33), (88, 33), (92, 37), (60, 43)], t2); d.line((34, 35, 78, 35), fill=C[t1])
    return contorno(im)


FIGURAS = {    # saco, luz, pantalón, pelo, sombrero, color del sombrero
    "macgregor": ("green", "mint", "cream", "orange", "bicornio", "ink"), "rey": ("red", "blush", "cream", "ink", "corona", "gold"), "hastie": ("slate", "grey", "brown", "brown", "gorra", "tan"),
    "picken": ("mag", "blush", "cream", "sand", "chistera", "coal"), "banquero": ("coal", "slate", "slate", "grey", "chistera", "ink"), "zapatero": ("wine", "mag", "brown", "choco", None, None), "frances": ("blue", "sky", "slate", "choco", "chistera", "navy"),
    "socio": ("tan", "sand", "choco", "ink", "chistera", "brown"), "c1": ("brown", "tan", "choco", "brown", "gorra", "slate"), "c2": ("blue", "sky", "brown", "ink", "chistera", "ink"), "c3": ("pine", "green", "tan", "sand", "gorra", "brown"), "c4": ("dusk", "mag", "slate", "choco", None, None),
    "inglés": ("red", "blush", "cream", "brown", "chaco", "ink"), "español": ("cream", "white", "cream", "ink", "chaco", "red"), "agente": ("navy", "blue", "ink", "ink", "bicornio", "navy"),
}


@lru_cache(3000)
def figura(quien, pose="pie", paso=0, izq=False, brazo=0, sombrero=True):
    """Cuerpo entero de 56x74. pose: pie | anda | senala | viva (brazo arriba) | sentado."""
    sa, lu, pa, pe, so, cs = FIGURAS[quien]; oscura = quien == "rey"; pi, p2 = ("tan", "brown") if oscura else ("skin", "skin2"); im = capa(56, 74); d = lapiz(im); cx = 26; y = 1 if pose == "anda" and paso % 2 else 0; mil = so in ("bicornio", "chaco", "corona")
    if pose == "sentado": d.rectangle((cx - 6, 50, cx + 12, 56), fill=C[pa]); d.rectangle((cx + 8, 54, cx + 12, 66), fill=C[pa]); d.rectangle((cx + 8, 62, cx + 13, 71), fill=C["ink"]); d.rectangle((cx + 8, 68, cx + 17, 71), fill=C["ink"])
    else:
        a = (0, 5, 0, -5)[paso % 4] if pose == "anda" else 0
        for s in (-1, 1):
            x = cx + s * 4 + s * a; d.polygon([(cx + s * 3 - 3, 48), (cx + s * 3 + 3, 48), (x + 3, 68), (x - 2, 68)], fill=C[pa]); d.line((cx + s * 3 + 3, 49, x + 3, 67), fill=C["sand" if pa == "cream" else "ink"])
            if mil: d.polygon([(x - 2, 59), (x + 3, 59), (x + 3, 70), (x - 2, 70)], fill=C["ink"])
            d.rectangle((x - 2, 68, x + 6, 71), fill=C["ink"])
    d.polygon([(cx - 9, 27 + y), (cx + 9, 27 + y), (cx + 9, 50 + y), (cx - 9, 50 + y)], fill=C[sa]); d.line((cx - 9, 28 + y, cx - 9, 49 + y), fill=C[lu]); d.polygon([(cx - 10, 44 + y), (cx - 1, 44 + y), (cx - 6, 60 + y), (cx - 12, 60 + y)], fill=C[sa])
    if mil:
        d.rectangle((cx + 1, 27 + y, cx + 8, 48 + y), fill=C["cream"]); [d.point((cx + 4, yy + y), fill=C["gold"]) for yy in (30, 34, 38, 42)]; d.rectangle((cx - 9, 46 + y, cx + 9, 48 + y), fill=C["ink"]); d.rectangle((cx + 3, 46 + y, cx + 5, 48 + y), fill=C["gold"]); d.rectangle((cx - 1, 24 + y, cx + 7, 27 + y), fill=C["red" if sa != "red" else "navy"])
        if quien == "macgregor": d.line((cx + 9, 28 + y, cx - 3, 46 + y), fill=C["red"], width=2)
    else: d.polygon([(cx, 26 + y), (cx + 7, 26 + y), (cx + 4, 40 + y)], fill=C["white"]); d.rectangle((cx, 24 + y, cx + 7, 27 + y), fill=C["white" if so == "chistera" else "red"])
    d.rectangle((cx - 1, 21 + y, cx + 5, 24 + y), fill=C[p2]); d.rectangle((cx - 6, 9 + y, cx + 8, 21 + y), fill=C[pi]); d.rectangle((cx - 6, 20 + y, cx + 8, 22 + y), fill=C[p2]); d.rectangle((cx + 9, 15 + y, cx + 10, 18 + y), fill=C[pi])
    d.rectangle((cx - 7, 7 + y, cx - 4, 18 + y), fill=C[pe]); d.rectangle((cx - 6, 7 + y, cx + 8, 10 + y), fill=C[pe]); d.rectangle((cx + 5, 13 + y, cx + 6, 15 + y), fill=C["ink"]); d.point((cx + 1, 14 + y), fill=C["ink"])
    if quien in ("macgregor", "banquero", "socio"): d.rectangle((cx - 3, 13 + y, cx - 1, 19 + y), fill=C[pe])
    if quien in ("hastie", "zapatero", "c3"): d.rectangle((cx - 4, 18 + y, cx + 8, 22 + y), fill=C[pe]); d.line((cx + 4, 19 + y, cx + 8, 19 + y), fill=C["wine"])
    if so and sombrero:
        if so == "bicornio": d.polygon([(cx - 14, 10 + y), (cx - 7, 3 + y), (cx + 1, y), (cx + 9, 3 + y), (cx + 16, 10 + y), (cx + 1, 8 + y)], fill=C[cs]); d.line([(cx - 13, 9 + y), (cx - 7, 3 + y), (cx + 1, y), (cx + 9, 3 + y), (cx + 15, 9 + y)], fill=C["gold"]); d.rectangle((cx, 3 + y, cx + 3, 6 + y), fill=C["mint" if quien == "macgregor" else "red"])
        elif so == "corona": d.polygon([(cx - 6, 9 + y), (cx - 7, 1 + y), (cx - 2, 5 + y), (cx + 1, y), (cx + 4, 5 + y), (cx + 9, 1 + y), (cx + 8, 9 + y)], fill=C["gold"]); d.line((cx - 6, 9 + y, cx + 8, 9 + y), fill=C["sand"])
        elif so == "chistera": d.rectangle((cx - 5, y, cx + 7, 8 + y), fill=C[cs]); d.line((cx - 5, 6 + y, cx + 7, 6 + y), fill=C["wine" if cs != "wine" else "gold"]); d.line((cx - 9, 9 + y, cx + 12, 9 + y), fill=C[cs], width=2)
        elif so == "chaco": d.polygon([(cx - 5, 9 + y), (cx - 7, 0 + y), (cx + 9, 0 + y), (cx + 8, 9 + y)], fill=C[cs]); d.line((cx - 7, y, cx + 9, y), fill=C["gold"]); d.rectangle((cx + 2, 3 + y, cx + 5, 6 + y), fill=C["gold"]); d.line((cx + 3, 9 + y, cx + 13, 10 + y), fill=C["ink"], width=2)
        elif so == "bombin": d.pieslice((cx - 6, 1 + y, cx + 8, 17 + y), 180, 360, fill=C[cs]); d.line((cx - 6, 7 + y, cx + 8, 7 + y), fill=C["wine" if cs != "wine" else "gold"]); d.line((cx - 9, 9 + y, cx + 12, 9 + y), fill=C[cs], width=2)
        elif so == "birrete": d.polygon([(cx - 6, 9 + y), (cx - 6, 4 + y), (cx + 1, 2 + y), (cx + 8, 4 + y), (cx + 8, 9 + y)], fill=C[cs]); d.rectangle((cx - 1, y, cx + 3, 3 + y), fill=C["blue"])
        elif so == "plato": d.polygon([(cx - 10, 5 + y), (cx - 5, y), (cx + 8, y), (cx + 13, 5 + y), (cx + 8, 8 + y), (cx - 6, 8 + y)], fill=C[cs]); d.line((cx - 6, 8 + y, cx + 8, 8 + y), fill=C["ink"], width=2); d.line((cx + 5, 10 + y, cx + 13, 11 + y), fill=C["ink"], width=2); d.point((cx + 4, 4 + y), fill=C["gold"])
        elif so == "fieltro": d.polygon([(cx - 6, 9 + y), (cx - 5, 2 + y), (cx + 1, 1 + y), (cx + 3, 3 + y), (cx + 7, 1 + y), (cx + 8, 9 + y)], fill=C[cs]); d.rectangle((cx - 6, 6 + y, cx + 8, 8 + y), fill=C["ink"]); d.line((cx - 10, 9 + y, cx + 13, 9 + y), fill=C[cs], width=2)
        elif so == "boina": d.polygon([(cx - 10, 7 + y), (cx - 6, 2 + y), (cx + 6, 1 + y), (cx + 11, 6 + y), (cx + 8, 9 + y), (cx - 6, 9 + y)], fill=C[cs])
        elif so == "gorra": d.polygon([(cx - 8, 9 + y), (cx - 6, 3 + y), (cx + 5, 2 + y), (cx + 13, 9 + y)], fill=C[cs])
    sx, sy = cx - 2, 31 + y
    if pose == "senala": ex, ey = sx + 20, sy - 4 - brazo; d.line((sx, sy, ex, ey), fill=C[lu], width=5); d.rectangle((ex, ey - 2, ex + 4, ey + 2), fill=C[pi])
    elif pose == "viva": ex, ey = sx + 9 + brazo, 9 + y; d.line((sx, sy, ex, ey + 6), fill=C[lu], width=5); d.rectangle((ex - 2, ey, ex + 3, ey + 5), fill=C[pi])
    elif pose == "sentado": d.line((sx, sy, sx + 6, sy + 12), fill=C[lu], width=5); d.line((sx + 6, sy + 12, sx + 16, sy + 8), fill=C[lu], width=4); d.rectangle((sx + 15, sy + 6, sx + 19, sy + 10), fill=C[pi])
    else: k = (0, -4, 0, 4)[paso % 4] if pose == "anda" else 0; d.line((sx, sy, sx + k, sy + 15), fill=C[lu], width=5); d.rectangle((sx + k - 2, sy + 15, sx + k + 2, sy + 19), fill=C[pi])
    im = contorno(im); return im.transpose(Image.FLIP_LEFT_RIGHT) if izq else im


@lru_cache(None)
def mujer(col="wine", luz_="mag", capo="cream", paso=0, izq=False, saluda=False):
    im = capa(56, 74); d = lapiz(im); cx = 26; y = paso % 2
    d.polygon([(cx - 6, 34 + y), (cx + 7, 34 + y), (cx + 15, 71), (cx - 14, 71)], fill=C[col]); d.line((cx - 6, 36 + y, cx - 13, 70), fill=C[luz_], width=2); [d.line((cx + k, 44 + y, cx + k * 2, 70), fill=C["ink"]) for k in (-2, 4)]
    d.rectangle((cx - 7, 26 + y, cx + 7, 36 + y), fill=C[col]); d.polygon([(cx - 8, 26 + y), (cx + 8, 26 + y), (cx + 5, 36 + y), (cx - 2, 36 + y)], fill=C["cream"]); d.rectangle((cx - 1, 21 + y, cx + 4, 26 + y), fill=C["skin2"])
    d.rectangle((cx - 4, 9 + y, cx + 8, 21 + y), fill=C["skin"]); d.rectangle((cx + 5, 13 + y, cx + 6, 15 + y), fill=C["ink"]); d.point((cx + 1, 14 + y), fill=C["ink"]); d.line((cx + 4, 18 + y, cx + 7, 18 + y), fill=C["wine"])
    d.polygon([(cx - 9, 10 + y), (cx - 5, 3 + y), (cx + 5, 2 + y), (cx + 12, 7 + y), (cx + 11, 10 + y), (cx, 9 + y), (cx - 2, 20 + y), (cx - 7, 21 + y)], fill=C[capo]); d.line([(cx - 2, 20 + y), (cx + 2, 24 + y)], fill=C["red"])
    if saluda: d.line((cx - 2, 31 + y, cx + 8, 16 + y), fill=C[luz_], width=4); d.rectangle((cx + 6, 9 + y, cx + 11, 15 + y), fill=C["skin"])
    else: d.line((cx - 2, 30 + y, cx + 3, 42 + y), fill=C[luz_], width=4); d.rectangle((cx + 2, 41 + y, cx + 6, 45 + y), fill=C["skin"])
    im = contorno(im); return im.transpose(Image.FLIP_LEFT_RIGHT) if izq else im


@lru_cache(None)
def crio(col="blue", pelo="orange", paso=0, izq=False):
    im = capa(34, 48); d = lapiz(im); y = paso % 2; d.rectangle((12, 34, 15, 44), fill=C["cream"]); d.rectangle((18, 34, 21, 44), fill=C["cream"]); d.rectangle((11, 43, 16, 45), fill=C["ink"]); d.rectangle((18, 43, 23, 45), fill=C["ink"]); d.rectangle((10, 20 + y, 23, 35), fill=C[col])
    d.rectangle((10, 6 + y, 22, 19 + y), fill=C["skin"]); d.rectangle((8, 4 + y, 22, 9 + y), fill=C[pelo]); d.rectangle((8, 6 + y, 11, 14 + y), fill=C[pelo]); d.rectangle((19, 12 + y, 20, 14 + y), fill=C["ink"]); d.point((15, 13 + y), fill=C["ink"]); d.line((13, 23 + y, 15, 32 + y), fill=C["cream"], width=3)
    im = contorno(im); return im.transpose(Image.FLIP_LEFT_RIGHT) if izq else im


def con_peluca(sp):
    """Convierte al presentador en juez: rizos blancos a los lados."""
    c = sp.copy(); d = lapiz(c)
    for x0, s in ((27, 1), (83, -1)):
        for k in range(6): y = 42 + k * 10; x = x0 - (k > 3) * 2 * s; d.ellipse((x, y, x + 13, y + 11), fill=C["white"], outline=C["grey"]); d.arc((x + 3, y + 3, x + 10, y + 9), 30, 250, fill=C["ice"])
    return c


# ============ BARCOS Y MAR ============
@lru_cache(None)
def velero(col="brown", vela="cream", sombra="sand", bandera=True):
    """Fragata de tres palos con la proa a la derecha, 190x140."""
    c = capa(190, 140); d = lapiz(c); P = [(48, 14), (90, 4), (130, 16)]
    for x, y in P: d.line((x, y, x, 112), fill=C["choco"], width=3)
    d.line((156, 100, 186, 82), fill=C["choco"], width=3); [d.line(l, fill=C["slate"]) for l in ((186, 82, 130, 16), (130, 16, 90, 4), (90, 4, 48, 14), (48, 14, 14, 98), (170, 92, 130, 44))]
    for (x, y), W_ in zip(P, (28, 34, 28)):
        yy = y + 8; w = W_ // 2 - 4
        for h in (16, 22, 28):
            if yy + h > 100: h = 100 - yy
            d.polygon([(x - w, yy), (x + w, yy), (x + w + 7, yy + h // 2), (x + w + 2, yy + h - 2), (x - w - 3, yy + h - 2), (x - w + 3, yy + h // 2)], fill=C[vela], outline=C["ink"]); d.polygon([(x + w - 4, yy + 1), (x + w, yy + 1), (x + w + 6, yy + h // 2), (x + w + 1, yy + h - 3), (x + w - 5, yy + h - 3), (x + w, yy + h // 2)], fill=C[sombra]); yy += h + 1; w += 3
    d.polygon([(133, 24), (176, 86), (134, 80)], fill=C[vela], outline=C["ink"]); d.polygon([(2, 92), (30, 94), (34, 102), (150, 102), (172, 94), (160, 124), (148, 134), (26, 134), (12, 122)], fill=C[col]); d.polygon([(13, 122), (160, 122), (148, 134), (26, 134)], fill=C["choco"]); d.line([(8, 107), (164, 107)], fill=C["cream"], width=4); d.line([(2, 92), (30, 94), (34, 102), (150, 102), (172, 94)], fill=C["tan"], width=2)
    for x in range(34, 152, 18): d.rectangle((x, 104, x + 6, 110), fill=C["ink"])
    for x in (7, 15): d.rectangle((x, 97, x + 4, 102), fill=C["gold"])
    if bandera: pega(c, ensena(0, 22, 14, False), 8, 62); d = lapiz(c); d.line((8, 60, 8, 92), fill=C["choco"], width=2)
    return contorno(c)


@lru_cache(None)
def goleta(col="coal", vela="cream"):
    c = capa(104, 84); d = lapiz(c)
    for x, y in ((34, 6), (62, 4)): d.line((x, y, x + 2, 66), fill=C["choco"], width=2); d.polygon([(x - 1, y + 12), (x - 1, 58), (x - 26, 60), (x - 14, y + 4)], fill=C[vela], outline=C["ink"]); d.line((x - 2, y + 14, x - 2, 57), fill=C["sand"], width=2)
    d.polygon([(66, 12), (98, 58), (66, 56)], fill=C[vela], outline=C["ink"]); d.line((82, 64, 102, 54), fill=C["choco"], width=2); d.polygon([(4, 60), (22, 64), (78, 64), (92, 58), (82, 80), (16, 80)], fill=C[col]); d.line([(4, 60), (22, 64), (78, 64), (92, 58)], fill=C["sand"], width=2); d.line((12, 74, 86, 74), fill=C["wine"], width=2); return contorno(c)


@lru_cache(400)
def ensena(k=0, w=60, h=38, borde=True):
    """Bandera blanca con cruz verde ondeando; k 0-11 es la fase."""
    c = capa(w + 2, h + 10); d = lapiz(c)
    for x in range(w):
        o = int(round(2.6 * math.sin(x / w * 6 - k * math.pi / 6) * min(1, x / 12 + .2))) + 4; cz = abs(x - w // 2) < w // 9 + 1; sh = math.cos(x / w * 6 - k * math.pi / 6) > .45
        d.line((x + 1, o, x + 1, o + h), fill=C["pine" if cz and sh else "green" if cz else "ice" if sh else "white"]); d.line((x + 1, o + h // 2 - h // 9, x + 1, o + h // 2 + h // 9), fill=C["pine" if sh else "green"])
    return contorno(c) if borde else c


def asta(im, x, y, h, t, w=60, sube=1.0):
    """Mástil con la bandera de la cruz verde; (x, y) es el pie."""
    d = lapiz(im); d.rectangle((x - 1, y - h, x + 2, y), fill=C["tan"], outline=C["ink"]); d.ellipse((x - 3, y - h - 6, x + 4, y - h + 1), fill=C["gold"], outline=C["ink"]); f = w * 5 // 8; pega(im, ensena(int(t * 10) % 12, w, f), x + 3, y - h + (1 - sube) * (h - f - 14))


@lru_cache(None)
def fondo_mar(tipo):
    P = dict(dia=[(0, "blue"), (60, "sky"), (112, "ice"), (128, "cream")], ocaso=[(0, "navy"), (45, "dusk"), (85, "mag"), (115, "orange"), (132, "peach")], noche=[(0, "ink"), (60, "navy"), (130, "blue")], gris=[(0, "slate"), (70, "grey"), (130, "ice")], tormenta=[(0, "ink"), (70, "coal"), (130, "slate")])[tipo]; im = degradado(P); d = lapiz(im); r = random.Random(8)
    if tipo == "ocaso": d.ellipse((160, 92, 224, 156), fill=C["peach"]); d.ellipse((165, 97, 219, 151), fill=C["cream"])
    if tipo in ("noche", "ocaso"): [d.point((r.randrange(W), r.randrange(80)), fill=C[r.choice(["cream", "white", "sky"])]) for _ in range(50 if tipo == "noche" else 20)]
    if tipo == "noche": d.ellipse((300, 20, 326, 46), fill=C["cream"]); d.ellipse((294, 16, 318, 40), fill=C["ink"])
    return im


def alta_mar(t, tipo="dia", y=134, vel=18):
    im = fondo_mar(tipo).copy(); cn = dict(dia=("white", "ice"), ocaso=("mag", "orange"), noche=("navy", "dusk"), gris=("grey", "slate"), tormenta=("coal", "slate"))[tipo]
    for k in range(5): pega(im, nube(k + 3, 100, cn[k % 2]), W + 10 - (k * 110 + t * (5 + 2 * k)) % (W + 120), 14 + k * 17)
    a, b = dict(dia=("blue", "sky"), ocaso=("dusk", "orange"), noche=("navy", "blue"), gris=("slate", "grey"), tormenta=("navy", "slate"))[tipo]; olas(im, y, t, a, b, -vel); return im


def espuma(im, x, y, t, w=150):
    d = lapiz(im)
    for k in range(9): xx = x + (k * 23 + t * -40) % w; r = 2 + k % 3; d.ellipse((xx - r * 2, y - r + math.sin(t * 5 + k), xx + r * 2, y + r), fill=C["white" if k % 2 else "ice"])


# ============ LONDRES ============
@lru_cache(None)
def sanpablo(col="slate", luz_="grey", h=120):
    c = capa(120, h); d = lapiz(c); b = h - 1; d.rectangle((8, b - 34, 112, b), fill=C[col]); [d.rectangle((x, b - 30, x + 3, b - 4), fill=C[luz_]) for x in range(14, 110, 11)]; d.polygon([(34, b - 34), (60, b - 48), (86, b - 34)], fill=C[col])
    d.rectangle((38, b - 58, 82, b - 38), fill=C[col]); [d.rectangle((x, b - 56, x + 2, b - 42), fill=C[luz_]) for x in range(42, 80, 7)]; d.pieslice((36, b - 90, 84, b - 34), 180, 360, fill=C[col]); d.arc((40, b - 86, 74, b - 40), 190, 260, fill=C[luz_], width=2); d.rectangle((55, b - 102, 65, b - 88), fill=C[col]); d.line((60, b - 114, 60, b - 100), fill=C["gold"], width=2); d.line((57, b - 110, 63, b - 110), fill=C["gold"])
    for x in (12, 92): d.rectangle((x, b - 56, x + 16, b - 30), fill=C[col]); d.polygon([(x - 1, b - 56), (x + 8, b - 72), (x + 17, b - 56)], fill=C[col]); d.rectangle((x + 6, b - 52, x + 10, b - 44), fill=C[luz_])
    return c


def londres(t, cam=0.0, base=188, tipo="dia", cupula=250):
    im = degradado([(0, "slate"), (60, "grey"), (130, "ice"), (185, "cream")] if tipo == "dia" else [(0, "ink"), (70, "navy"), (150, "dusk"), (188, "mag")]).copy(); L = tipo == "dia"
    pega(im, sanpablo("grey" if L else "navy", "ice" if L else "dusk", 130), cupula - 60 + cam * .3, base - 140); pega(im, tejados(31, 460, 100, 0, *(("grey", "slate", "cream") if L else ("navy", "ink", "gold")), alt=(24, 52)), -30 + cam * .5, base - 98)
    for k in range(5):      # humo de las chimeneas
        x0 = 30 + k * 84 + cam * .5; d = lapiz(im)
        for j in range(6): q = (t * .35 + j / 6 + k * .13) % 1; r = 2 + 8 * q; x = x0 + 26 * q + 3 * math.sin(q * 9 + k); y = base - 70 - 70 * q; d.ellipse((x - r, y - r * .7, x + r, y + r * .7), fill=C[("ice" if L else "dusk") if j % 2 else ("grey" if L else "navy")])
    pega(im, tejados(37, 500, 90, 0, *(("slate", "coal", "gold") if L else ("ink", "coal", "gold")), alt=(18, 38)), -50 + cam, base - 84); suelo(im, base, "coal", "ink"); return im


@lru_cache(None)
def fachada(nombre, w=96, h=118, col="brown", luz_="tan"):
    """Oficina georgiana con rótulo y puerta."""
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 12, w, h), fill=C[col])
    for y in range(18, h, 6): d.line((1, y, w, y), fill=C["choco"]); [d.point((x, y + 3), fill=C["choco"]) for x in range((y // 6 % 2) * 6 + 3, w, 12)]
    d.rectangle((1, 6, w, 12), fill=C["cream"]); d.rectangle((1, 11, w, 13), fill=C["sand"])
    for x in range(9, w - 14, (w - 22) // 3 + 1): d.rectangle((x, 20, x + 14, 42), fill=C["cream"]); d.rectangle((x + 2, 22, x + 12, 40), fill=C["navy"]); d.line((x + 7, 22, x + 7, 40), fill=C["cream"]); d.line((x + 2, 31, x + 12, 31), fill=C["cream"])
    d.rectangle((4, 48, w - 3, 62), fill=C["pine"], outline=C["gold"]); texto(c, w // 2 + 1, 52, nombre, 8, "gold", None, True)
    m = w // 2; d.rectangle((m - 13, 70, m + 13, h), fill=C["cream"]); d.rectangle((m - 10, 74, m + 10, h), fill=C["green"]); d.rectangle((m - 7, 78, m + 7, 90), outline=C["pine"]); d.rectangle((m - 7, 94, m + 7, h - 4), outline=C["pine"]); d.point((m + 6, 96), fill=C["gold"])
    for x in (10, w - 28): d.rectangle((x, 74, x + 17, 100), fill=C["cream"]); d.rectangle((x + 2, 76, x + 15, 98), fill=C["gold"]); d.line((x + 8, 76, x + 8, 98), fill=C["cream"]); d.line((x + 2, 87, x + 15, 87), fill=C["cream"])
    return contorno(c)


# ============ SELVA ============
@lru_cache(None)
def palmera(h=110, col="green", col2="mint", tr="brown", seed=0):
    r = random.Random(seed); c = capa(110, h + 34); d = lapiz(c); cx = 55; cur = r.choice([-1, 1]) * r.randint(6, 14)
    P = [(cx + cur * (1 - (k / 10)) ** 2 * -1 + cur, 30 + h * k / 10) for k in range(11)]; d.line(P, fill=C["ink"], width=9); d.line(P, fill=C[tr], width=7); [d.line((x - 3, y, x + 2, y + 1), fill=C["choco"]) for x, y in ((P[k][0], P[k][1] + j * 5) for k in range(10) for j in (0, 1))]; tx, ty = P[0]
    for k in range(9):
        a = math.radians(200 + k * 17.5 + r.randint(-6, 6)); L = r.randint(38, 50); pts = [(tx + L * q / 6 * math.cos(a), ty + L * q / 6 * math.sin(a) + 1.05 * q * q) for q in range(7)]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            d.line((x0, y0, x1, y1), fill=C[col2 if k % 3 == 0 else col], width=3)
            for q in (0, .5): x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q; d.line((x, y, x - 3, y + 9), fill=C[col]); d.line((x, y, x + 3, y + 8), fill=C[col2 if k % 3 == 0 else col])
    for a in (-4, 1, 5): d.ellipse((tx + a - 3, ty + 1, tx + a + 2, ty + 6), fill=C["tan"])
    return contorno(c)


@lru_cache(None)
def follaje(seed, w, h, col, col2, alto=40):
    r = random.Random(seed); c = capa(w, h); d = lapiz(c); d.rectangle((0, alto, w, h), fill=C[col])
    for x in range(-10, w + 10, 9): y = r.randint(4, alto); R = r.randint(14, 26); d.ellipse((x - R, y, x + R, y + 2 * R), fill=C[col])
    for _ in range(w * h // 220):
        x, y = r.randrange(w), r.randrange(6, h); a = np.array(c.getpixel((x, y)))
        if a[3]: k = r.choice((-1, 1)); d.line((x, y, x + 6 * k, y - 3), fill=C[col2]); d.line((x + 1, y + 1, x + 6 * k, y - 1), fill=C[col2])
    return c


def selva(t, noche=False, base=182, cam=0.0, suelo_=True):
    im = (degradado([(0, "ink"), (90, "navy"), (180, "pine")]) if noche else degradado([(0, "sky"), (50, "ice"), (100, "mint"), (180, "green")])).copy()
    pega(im, follaje(1, 460, 170, *(("navy", "blue") if noche else ("mint", "green")), 46), -30 + cam * .3, 34)
    for k in range(5): pega(im, palmera(96 + k % 3 * 12, *(("coal", "navy", "ink") if noche else ("green", "mint", "brown")), seed=k), -40 + k * 92 + cam * .6, 26 + k % 2 * 12)
    pega(im, follaje(2, 480, 130, *(("coal", "slate") if noche else ("green", "mint")), 40), -40 + cam * .6, 84); pega(im, follaje(3, 500, 100, *(("ink", "coal") if noche else ("pine", "green")), 34), -50 + cam, 128)
    if suelo_: d = lapiz(im); d.rectangle((0, base, W, H), fill=C["ink" if noche else "choco"]); d.line((0, base, W, base), fill=C["coal" if noche else "brown"])
    return im


def lianas(im, t, noche=False):
    """Marco de hojas en primer plano."""
    d = lapiz(im); c = "ink" if noche else "pine"
    for k, x in enumerate((8, 30, 352, 374)):
        L = 60 + k * 37 % 50; s = 3 * math.sin(t * .9 + k); d.line([(x, 0), (x + s, L // 2), (x + s * 2, L)], fill=C[c], width=3)
        for q in range(12, L, 14): d.polygon([(x + s, q), (x + s + 9 * (1 if q % 28 < 14 else -1), q + 4), (x + s, q + 8)], fill=C[c])
    return im


@lru_cache(None)
def _playa(tipo):
    im = fondo_mar(tipo).copy(); d = lapiz(im); c = dict(dia=("sky", "mint", "green", "pine"), ocaso=("dusk", "wine", "choco", "ink"), gris=("grey", "slate", "pine", "coal"), noche=("navy", "coal", "ink", "ink"), tormenta=("slate", "coal", "ink", "ink"))[tipo]
    d.polygon([(196, 134), (232, 96), (262, 66), (278, 58), (294, 66), (322, 98), (384, 128), (384, 134)], fill=C[c[0]]); pega(im, follaje(11, 430, 60, c[1], c[2], 22), -20, 97); pega(im, follaje(12, 430, 50, c[2], c[3], 18), -20, 107); return im


def playa(t, tipo="dia", arena=True):
    """Costa vista desde el mar, con el cerro Pan de Azúcar; la arena ocupa el primer plano."""
    im = _playa(tipo).copy(); a, b = dict(dia=("blue", "sky"), ocaso=("dusk", "orange"), gris=("slate", "grey"), noche=("navy", "blue"), tormenta=("navy", "slate"))[tipo]; olas(im, 136, t, a, b, -8)
    if arena:
        d = lapiz(im); s1, s2 = dict(dia=("sand", "cream"), ocaso=("brown", "orange"), gris=("tan", "sand"), noche=("coal", "slate"), tormenta=("coal", "slate"))[tipo]; q = 3 * math.sin(t * 1.1); d.polygon([(0, 168 + q), (110, 160 + q), (230, 164 + q), (W, 156 + q), (W, H), (0, H)], fill=C["ice" if tipo == "dia" else b]); d.polygon([(0, 172 + q), (110, 164 + q), (230, 168 + q), (W, 160 + q), (W, H), (0, H)], fill=C[s1])
        r = random.Random(3); [d.point((r.randrange(W), r.randrange(178, H)), fill=C[s2]) for _ in range(120)]
    return im


@lru_cache(None)
def tienda(luz_=True, w=74, h=48):
    c = capa(w + 2, h + 2); d = lapiz(c); m = w // 2; d.polygon([(1, h), (m, 1), (w, h)], fill=C["cream"]); d.polygon([(m, 1), (w, h), (m + 12, h)], fill=C["sand"]); d.polygon([(m, 12), (m - 9, h), (m + 9, h)], fill=C["gold" if luz_ else "ink"]); d.line((m, 1, m, 12), fill=C["tan"]); d.line((8, h - 10, m - 10, h - 10), fill=C["sand"]); return contorno(c)


@lru_cache(None)
def choza(luz_=True, w=84, h=62):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((12, 28, w - 11, h), fill=C["tan"]); [d.line((x, 28, x, h), fill=C["brown"]) for x in range(14, w - 10, 5)]; d.rectangle((w // 2 - 8, 38, w // 2 + 8, h), fill=C["gold" if luz_ else "ink"]); d.polygon([(1, 34), (16, 4), (w - 16, 4), (w, 34)], fill=C["sand"])
    for x in range(4, w - 2, 5): d.line((x, 34, 16 + (x / w) * (w - 32), 5), fill=C["tan"]); d.line((x, 30, x - 1, 38), fill=C["sand"], width=2)
    return contorno(c)


def lluvia(im, t, n=90, col="sky"):
    d = lapiz(im)
    for k in range(n): x = (k * 97 + 31 - t * 60) % (W + 40) - 20; y = (k * 61 + t * (260 + k % 5 * 40)) % (H + 30) - 20; d.line((x, y, x - 3, y + 9), fill=C[col])


# ============ MAPAS ============
POYAIS = [(152, 88), (176, 80), (204, 78), (236, 72), (264, 74), (258, 98), (262, 122), (236, 142), (204, 138), (178, 148), (160, 126), (164, 106)]


@lru_cache(None)
def mapa_costa(marca_=False, rotulos=True):
    """Honduras y Nicaragua sobre pergamino; el territorio de Poyais queda hacia el centro."""
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(6)
    for _ in range(60): x, y = r.randrange(W), r.randrange(H); d.arc((x, y, x + 14, y + 6), 190, 350, fill=C["sky"])
    T = [(0, 104), (30, 98), (52, 104), (88, 92), (120, 94), (152, 88), (176, 80), (204, 78), (236, 72), (264, 74), (290, 78), (316, 92), (322, 102), (306, 114), (298, 138), (290, 164), (284, 190), (288, 216), (0, 216)]
    for k, c in ((4, "sky"), (2, "sand")): d.line(T, fill=C[c], width=k * 2 + 1, joint="curve")
    d.polygon(T, fill=C["cream"]); d.line(T, fill=C["brown"], width=2)
    for x, y in ((40, 150), (62, 160), (96, 142), (120, 158), (76, 184), (150, 176), (186, 170), (214, 188), (236, 168), (20, 176)): d.polygon([(x - 9, y + 8), (x, y - 8), (x + 9, y + 8)], fill=C["sand"], outline=C["tan"]); d.line((x, y - 8, x + 3, y + 6), fill=C["tan"])
    d.line([(208, 80), (200, 100), (206, 122), (190, 150), (184, 168)], fill=C["sky"], width=3); d.line([(318, 100), (280, 120), (246, 150), (216, 164), (170, 170)], fill=C["sky"], width=3)
    if marca_: d.polygon(POYAIS, fill=C["mint"], outline=C["green"]); d.line([(208, 80), (200, 100), (206, 122), (198, 138)], fill=C["sky"], width=3)
    if rotulos: texto(im, 66, 122, "HONDURAS", 8, "brown", None, True); texto(im, 238, 196, "NICARAGUA", 8, "brown", None, True); texto(im, 222, 30, "MAR CARIBE", 16, "blue", None, True)
    d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=6); d.rectangle((7, 7, W - 8, H - 8), outline=C["tan"]); return im


@lru_cache(None)
def trozo_poyais(col="mint", k=1.0):
    """El territorio recortado; su esquina superior izquierda en el mapa es (150, 70)."""
    c = capa(int(118 * k) + 2, int(82 * k) + 2); d = lapiz(c); q = [((x - 150) * k + 1, (y - 70) * k + 1) for x, y in POYAIS]; d.polygon(q, fill=C[col], outline=C["green"]); d.line([((x - 150) * k + 1, (y - 70) * k + 1) for x, y in ((208, 80), (200, 100), (206, 122), (198, 138))], fill=C["sky"], width=int(3 * k)); return contorno(c)


@lru_cache(None)
def mapa_atlantico():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(9); tierra = lambda P: (d.line(P + P[:1], fill=C["sky"], width=7, joint="curve"), d.polygon(P, fill=C["cream"]), d.line(P + P[:1], fill=C["brown"], width=2))
    for _ in range(70): x, y = r.randrange(W), r.randrange(H); d.arc((x, y, x + 14, y + 6), 190, 350, fill=C["sky"])
    tierra([(-9, -9), (120, -9), (110, 20), (92, 30), (78, 52), (60, 66), (52, 88), (46, 104), (40, 92), (24, 98), (18, 116), (30, 128), (44, 138), (58, 152), (78, 158), (96, 152), (124, 156), (150, 172), (166, 196), (160, 230), (-9, 230)]); tierra([(290, 28), (300, 22), (304, 34), (312, 44), (318, 60), (306, 66), (294, 64), (300, 52), (292, 42)]); tierra([(276, 46), (286, 44), (286, 58), (276, 60)])
    tierra([(396, 26), (350, 40), (336, 58), (320, 72), (324, 82), (300, 88), (298, 108), (316, 112), (336, 98), (396, 92)]); tierra([(396, 118), (330, 120), (304, 138), (284, 172), (296, 206), (330, 230), (396, 230)]); tierra([(62, 116), (84, 112), (98, 120), (80, 122)])
    d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=6); d.rectangle((7, 7, W - 8, H - 8), outline=C["tan"]); return im


@lru_cache(None)
def mapa_britania():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(5)
    for _ in range(70): x, y = r.randrange(W), r.randrange(H); d.arc((x, y, x + 14, y + 6), 190, 350, fill=C["sky"])
    P = [(178, 14), (204, 10), (214, 22), (204, 34), (232, 36), (238, 48), (222, 62), (212, 70), (226, 80), (236, 98), (246, 116), (270, 124), (274, 140), (258, 152), (268, 164), (246, 176), (216, 178), (186, 186), (166, 192), (180, 174), (198, 166), (174, 162), (164, 150), (182, 140), (184, 124), (196, 112), (190, 94), (176, 88), (168, 72), (176, 58), (162, 48), (168, 30)]
    d.line(P + P[:1], fill=C["sky"], width=9, joint="curve"); d.polygon(P, fill=C["cream"]); d.line(P + P[:1], fill=C["brown"], width=2); I = [(96, 96), (126, 88), (142, 104), (138, 130), (120, 152), (92, 152), (84, 126)]; d.line(I + I[:1], fill=C["sky"], width=9, joint="curve"); d.polygon(I, fill=C["cream"]); d.line(I + I[:1], fill=C["brown"], width=2)
    for x, y in ((190, 42), (200, 52), (184, 60)): d.polygon([(x - 7, y + 6), (x, y - 6), (x + 7, y + 6)], fill=C["sand"], outline=C["tan"])
    d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=6); d.rectangle((7, 7, W - 8, H - 8), outline=C["tan"]); return im


@lru_cache(None)
def mapa_america():
    im = Image.new("RGBA", (W, H), C["ice"]); d = lapiz(im); r = random.Random(7)
    for _ in range(70): x, y = r.randrange(W), r.randrange(H); d.arc((x, y, x + 14, y + 6), 190, 350, fill=C["sky"])
    P = [(70, -9), (90, 10), (112, 14), (106, 30), (124, 40), (134, 56), (150, 60), (172, 44), (206, 46), (240, 60), (262, 84), (304, 98), (310, 118), (288, 140), (276, 166), (246, 180), (232, 206), (222, 226), (172, 226), (168, 176), (170, 140), (148, 116), (138, 92), (146, 74), (128, 66), (112, 54), (92, 48), (60, 30), (30, 10), (24, -9)]
    d.line(P, fill=C["sky"], width=9, joint="curve"); d.polygon(P, fill=C["cream"]); d.line(P, fill=C["brown"], width=2); [d.line([(152 + k, 78 + k * 6), (164 + k // 2, 100 + k * 6)], fill=C["sand"], width=3) for k in range(0, 18, 2)]
    d.rectangle((0, 0, W - 1, H - 1), outline=C["brown"], width=6); d.rectangle((7, 7, W - 8, H - 8), outline=C["tan"]); return im


def ruta(im, P, k, col="red", paso=7):
    """Línea de puntos por los puntos P, dibujada hasta la fracción k; devuelve la punta."""
    d = lapiz(im); L = [0]; [L.append(L[-1] + math.dist(a, b)) for a, b in zip(P, P[1:])]; tot = L[-1] * cl(k); s = 0; q = P[0]
    while s <= tot: j = max(i for i, l in enumerate(L) if l <= s); j = min(j, len(P) - 2); f = (s - L[j]) / max(1e-6, L[j + 1] - L[j]); q = (P[j][0] + (P[j + 1][0] - P[j][0]) * f, P[j][1] + (P[j + 1][1] - P[j][1]) * f); d.rectangle((q[0] - 1, q[1] - 1, q[0] + 1, q[1] + 1), fill=C[col]); s += paso
    return q


# ============ PAPELES Y ATREZO ============
@lru_cache(None)
def escritorio(vela=True):
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im); r = random.Random(4)
    for y in range(0, H, 36): d.line((0, y, W, y), fill=C["choco"], width=2); d.line((0, y + 2, W, y + 2), fill=C["tan"]); [d.line((x, y + q, x + r.randint(14, 60), y + q), fill=C["choco"]) for q in (10, 19, 28) for x in (r.randrange(W), r.randrange(W), r.randrange(W))]
    im = luz(im, 180, 90, 130, "choco", 130); d = lapiz(im)
    d.ellipse((328, 18, 362, 40), fill=C["ink"]); d.ellipse((332, 10, 358, 30), fill=C["navy"]); d.ellipse((336, 13, 354, 25), fill=C["ink"]); d.line((348, 18, 374, -8), fill=C["white"], width=4); d.line((345, 21, 374, -6), fill=C["grey"])
    if vela: d.ellipse((8, 26, 48, 50), fill=C["gold"]); d.ellipse((12, 28, 44, 44), fill=C["sand"]); d.rectangle((21, 14, 34, 38), fill=C["cream"]); d.rectangle((30, 14, 34, 38), fill=C["sand"])
    return im


def llama(im, x, y, t):
    d = lapiz(im); s = math.sin(t * 9) * 1.5; d.ellipse((x - 4, y - 9, x + 4, y + 1), fill=C["orange"]); d.polygon([(x - 3, y - 6), (x + s, y - 15), (x + 3, y - 6)], fill=C["orange"]); d.ellipse((x - 2, y - 6, x + 2, y), fill=C["cream"])


@lru_cache(None)
def concesion(firma=0, sello_=False):
    """El documento del rey: título, renglones, firma (0-10) y lacre."""
    c = capa(214, 150); d = lapiz(c); d.rectangle((1, 1, 212, 148), fill=C["cream"]); d.rectangle((1, 1, 212, 148), outline=C["tan"], width=2); [d.polygon([(x, 148), (x + 3, 144), (x + 6, 148)], fill=C["sand"]) for x in range(4, 208, 9)]
    texto(c, 107, 11, "CONCESIÓN", 16, "wine", None, True); d.line((20, 32, 194, 32), fill=C["tan"]); r = random.Random(2)
    for y in range(40, 92, 7):
        x = 16
        while x < 190: w = r.randint(6, 22); d.line((x, y, min(196, x + w), y), fill=C["slate"]); x += w + 4
    [d.line((x, 98 + k * 4, x + r.randint(4, 10), 98 + k * 4), fill=C["grey"]) for k in range(3) for x in range(16, 190, 12)]
    P = [(24, 132), (32, 118), (36, 130), (44, 122), (48, 131), (56, 120), (60, 131), (72, 124), (80, 131), (96, 121), (104, 128)]
    if firma: d.line(P[:firma + 1], fill=C["navy"], width=2)
    d.line((20, 136, 110, 136), fill=C["tan"])
    if sello_: d.ellipse((158, 112, 192, 146), fill=C["red"]); d.ellipse((163, 117, 187, 141), outline=C["wine"], width=2); d.polygon([(168, 133), (167, 123), (171, 127), (175, 121), (179, 127), (183, 123), (182, 133)], fill=C["wine"])
    return contorno(c)


@lru_cache(None)
def dolar_poyais(k=1, col="cream", titulo="BANCO DE POYAIS", valor="UN DÓLAR", aspa=False):
    """Billete del Banco de Poyais; k amplía el dibujo entero. Con otro título y aspa=True sirve para el de Escocia."""
    c = capa(160, 78); d = lapiz(c); d.rectangle((1, 1, 158, 76), fill=C[col]); d.rectangle((4, 4, 155, 73), outline=C["slate"]); d.rectangle((6, 6, 153, 71), outline=C["grey"]); texto(c, 80, 11, titulo, 8, "ink", None, True)
    d.ellipse((62, 23, 98, 55), fill=C["blue" if aspa else "ice"], outline=C["slate"])
    if aspa: d.line((68, 28, 92, 50), fill=C["white"], width=4); d.line((92, 28, 68, 50), fill=C["white"], width=4)
    else: d.rectangle((77, 27, 82, 51), fill=C["green"]); d.rectangle((67, 36, 93, 41), fill=C["green"])
    for x in (12, 130): d.ellipse((x, 28, x + 18, 46), fill=C["slate"]); texto(c, x + 10, 33, "1", 8, "cream", None, True)
    [d.line((x, y, x + 20, y), fill=C["grey"]) for x in (36, 104) for y in (30, 36, 42, 48)]; texto(c, 80, 60, valor, 8, "wine", None, True); c = contorno(c); return amplia(c, k) if k > 1 else c


@lru_cache(None)
def billetito():
    c = capa(38, 22); d = lapiz(c); d.rectangle((1, 1, 36, 20), fill=C["cream"]); d.rectangle((3, 3, 34, 18), outline=C["slate"]); d.rectangle((17, 5, 19, 16), fill=C["green"]); d.rectangle((12, 9, 24, 11), fill=C["green"]); d.line((6, 7, 9, 7), fill=C["grey"]); d.line((27, 14, 31, 14), fill=C["grey"]); return contorno(c)


def corona_(w=44):
    c = capa(w + 2, 30); d = lapiz(c); m = w / 44; q = lambda P: [(x * m, y) for x, y in P]; d.polygon(q([(3, 28), (1, 6), (11, 16), (18, 2), (23, 15), (28, 2), (35, 16), (44, 6), (42, 28)]), fill=C["gold"]); d.polygon(q([(30, 8), (35, 16), (44, 6), (42, 28), (30, 28)]), fill=C["sand"]); d.rectangle((3 * m, 22, 42 * m, 28), fill=C["gold"]); [d.rectangle((x * m, 23, x * m + 3, 26), fill=C[k]) for x, k in ((9, "red"), (21, "sky"), (33, "red"))]; return contorno(c)


def bicornio_(k=1):
    c = capa(116, 42); d = lapiz(c); d.polygon([(2, 38), (14, 22), (34, 8), (58, 2), (82, 8), (102, 22), (114, 38), (90, 37), (58, 33), (26, 37)], fill=C["ink"]); d.line([(3, 37), (15, 22), (35, 9), (58, 3), (81, 9), (101, 22), (113, 37)], fill=C["gold"], width=2); d.ellipse((50, 9, 66, 25), fill=C["cream"]); d.ellipse((53, 12, 63, 22), fill=C["green"]); c = contorno(c); return amplia(c, k) if k > 1 else c


def pergamino(lineas, w=170, h=100, t=8, col="ink"):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((6, 1, w - 5, h), fill=C["cream"]); [(d.rounded_rectangle((1, y, w, y + 9), 4, fill=C["sand"]), d.line((4, y + 7, w - 3, y + 7), fill=C["tan"])) for y in (1, h - 9)]
    for k, l in enumerate(lineas): l, cc = l if isinstance(l, tuple) else (l, col); texto(c, w // 2 + 1, 18 + k * (t + 5), l, t, cc, None, True)
    return contorno(c)


def maza(ang=0):
    c = capa(90, 90); d = lapiz(c); d.rectangle((40, 40, 84, 47), fill=C["tan"], outline=C["ink"]); d.line((42, 41, 82, 41), fill=C["sand"]); d.rectangle((14, 24, 40, 62), fill=C["brown"], outline=C["ink"]); d.rectangle((12, 24, 42, 31), fill=C["gold"], outline=C["ink"]); d.rectangle((12, 55, 42, 62), fill=C["gold"], outline=C["ink"]); d.line((17, 33, 17, 53), fill=C["tan"], width=2); return c.rotate(ang, Image.NEAREST, center=(82, 44)) if ang else c


def balanza(im, x, y, k, izq=(), der=(), esc=1.0):
    """Balanza con el fiel en (x, y). k de -1 (cae la izquierda) a 1. izq y der son listas de objetos ya dibujados."""
    d = lapiz(im); a = k * .30; L = 92 * esc; pts = []
    d.rectangle((x - 3, y - 6, x + 3, y + 116), fill=C["gold"], outline=C["ink"]); d.line((x - 1, y, x - 1, y + 112), fill=C["cream"]); d.polygon([(x - 32, y + 126), (x - 18, y + 114), (x + 18, y + 114), (x + 32, y + 126)], fill=C["sand"], outline=C["ink"])
    for s in (-1, 1): px, py = x + s * L * math.cos(a), y + s * L * math.sin(a); d.line((x, y, px, py), fill=C["ink"], width=7); pts.append((px, py))
    for (px, py) in pts: d.line((x, y, px, py), fill=C["gold"], width=4)
    d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=C["gold"], outline=C["ink"])
    for (px, py), obj in zip(pts, (izq, der)):
        yy = py + 52; d = lapiz(im); d.line((px, py, px - 36, yy), fill=C["sand"]); d.line((px, py, px + 36, yy), fill=C["sand"]); h = 0
        for o in obj: pega(im, o, px - o.width // 2, yy - h - o.height + 2); h += o.height - 3
        d = lapiz(im); d.pieslice((px - 40, yy - 14, px + 40, yy + 16), 0, 180, fill=C["gold"], outline=C["ink"]); d.line((px - 38, yy + 1, px + 38, yy + 1), fill=C["cream"])


@lru_cache(None)
def catedral(luz_="gold", col="cream", som="sand"):
    """Catedral de Caracas, con su torre a la izquierda. 150x150."""
    c = capa(152, 152); d = lapiz(c); d.rectangle((46, 74, 146, 150), fill=C[col]); d.polygon([(46, 74), (62, 56), (76, 58), (96, 40), (116, 58), (130, 56), (146, 74)], fill=C[col]); d.rectangle((122, 74, 146, 150), fill=C[som]); d.line([(46, 74), (62, 56), (76, 58), (96, 40), (116, 58), (130, 56), (146, 74)], fill=C["tan"], width=2)
    d.rectangle((8, 34, 44, 150), fill=C[col]); d.rectangle((33, 34, 44, 150), fill=C[som]); d.polygon([(6, 34), (26, 8), (46, 34)], fill=C["wine"]); d.line((26, 0, 26, 9), fill=C["gold"], width=2); d.line((23, 3, 29, 3), fill=C["gold"])
    for y in (40, 70, 100): d.line((6, y + 26, 46, y + 26), fill=C["tan"], width=2); d.rectangle((14, y + 4, 21, y + 19), fill=C[luz_]); d.rectangle((26, y + 4, 33, y + 19), fill=C[luz_])
    d.pieslice((82, 96, 110, 126), 180, 360, fill=C["choco"]); d.rectangle((82, 111, 110, 150), fill=C["choco"]); d.rectangle((86, 113, 106, 150), fill=C[luz_]); d.line((96, 98, 96, 150), fill=C["choco"], width=2)
    for x in (56, 126): d.pieslice((x - 1, 108, x + 13, 124), 180, 360, fill=C["choco"]); d.rectangle((x - 1, 116, x + 13, 150), fill=C["choco"])
    for x in (52, 74, 116, 138): d.line((x, 78, x, 150), fill=C["tan"])
    d.ellipse((87, 62, 105, 80), fill=C[luz_], outline=C["tan"]); d.line((96, 28, 96, 42), fill=C["gold"], width=2); d.line((92, 32, 100, 32), fill=C["gold"], width=2); return contorno(c)


@lru_cache(None)
def edificio(tipo, col="cream", som="sand", tej="gold"):
    """Edificios de la ciudad inventada: opera, cupula, palacio, banco."""
    if tipo == "opera": w, h = 96, 84
    elif tipo == "cupula": w, h = 84, 112
    elif tipo == "palacio": w, h = 124, 74
    else: w, h = 78, 66
    c = capa(w + 2, h + 2); d = lapiz(c)
    if tipo in ("opera", "banco"):
        t0 = 30 if tipo == "opera" else 24; d.rectangle((3, t0, w - 3, h), fill=C[col]); d.polygon([(1, t0), (w // 2, 6), (w, t0)], fill=C[tej]); d.polygon([(10, t0 - 3), (w // 2, 12), (w - 10, t0 - 3)], fill=C[som]); d.rectangle((1, t0, w, t0 + 5), fill=C[tej])
        for x in range(9, w - 8, 13): d.rectangle((x, t0 + 8, x + 5, h - 6), fill=C["white"]); d.line((x + 5, t0 + 8, x + 5, h - 6), fill=C[som])
        d.rectangle((0, h - 5, w, h), fill=C[som]); d.rectangle((w // 2 - 6, h - 28, w // 2 + 7, h - 5), fill=C["wine"])
        if tipo == "opera": d.ellipse((w // 2 - 9, 13, w // 2 - 1, 23), fill=C["white"]); d.ellipse((w // 2 + 1, 15, w // 2 + 9, 25), fill=C["wine"])
        else: texto(c, w // 2 + 1, 14, "$", 8, "wine", None, True)
    elif tipo == "cupula":
        d.rectangle((6, 66, w - 6, h), fill=C[col]); d.rectangle((w - 24, 66, w - 6, h), fill=C[som]); d.rectangle((20, 50, 64, 68), fill=C[col]); d.pieslice((16, 18, 68, 84), 180, 360, fill=C[tej]); d.arc((22, 24, 56, 74), 190, 260, fill=C["cream"], width=2); d.rectangle((36, 8, 48, 22), fill=C[col]); d.line((42, 0, 42, 9), fill=C["gold"], width=2); d.line((39, 3, 45, 3), fill=C["gold"]); [d.rectangle((x, 54, x + 4, 66), fill=C["blue"]) for x in range(24, 62, 8)]; d.pieslice((32, 80, 52, 100), 180, 360, fill=C["wine"]); d.rectangle((32, 90, 52, h), fill=C["wine"]); [d.rectangle((x, 78, x + 6, 92), fill=C["blue"]) for x in (14, 64)]
    else:
        d.rectangle((2, 22, w - 2, h), fill=C[col]); d.rectangle((w // 2 - 20, 10, w // 2 + 20, h), fill=C["white"]); d.polygon([(w // 2 - 24, 12), (w // 2, 1), (w // 2 + 24, 12)], fill=C[tej]); d.rectangle((2, 18, w - 2, 23), fill=C[tej]); [d.rectangle((x, y, x + 5, y + 10), fill=C["blue"]) for x in range(8, w - 8, 12) if abs(x + 2 - w // 2) > 22 for y in (29, 50)]; d.rectangle((w // 2 - 7, 46, w // 2 + 7, h), fill=C["wine"]); [d.rectangle((x, 24, x + 5, 36), fill=C["blue"]) for x in (w // 2 - 13, w // 2 + 8)]
    return contorno(c)


@lru_cache(None)
def tribunal():
    im = Image.new("RGBA", (W, H), C["choco"]); d = lapiz(im)
    for x in range(0, W, 48): d.rectangle((x + 4, 12, x + 43, 128), fill=C["brown"]); d.rectangle((x + 8, 18, x + 39, 122), outline=C["choco"], width=2); d.line((x + 5, 13, x + 42, 13), fill=C["tan"])
    d.rectangle((0, 0, W, 8), fill=C["gold"]); d.rectangle((0, 9, W, 11), fill=C["tan"]); d.rectangle((0, 136, W, H), fill=C["ink"]); return im


def estrado(im, x=192, w=170, y=128):
    d = lapiz(im); d.rectangle((x - w // 2, y, x + w // 2, H), fill=C["brown"], outline=C["ink"]); d.rectangle((x - w // 2 - 6, y - 6, x + w // 2 + 6, y + 2), fill=C["tan"], outline=C["ink"]); d.line((x - w // 2 - 5, y - 5, x + w // 2 + 5, y - 5), fill=C["sand"]); d.rectangle((x - w // 2 + 10, y + 12, x + w // 2 - 10, H + 4), outline=C["choco"], width=2)


def catalejo(im, x, y, r=78):
    """Deja ver solo un círculo, como por un catalejo."""
    a = np.array(im); yy, xx = np.mgrid[:im.height, :im.width]; q = np.hypot(xx - x, yy - y); a[q > r] = C["ink"]; a[(q > r) & (q < r + 5)] = C["gold"]; a[(q > r + 5) & (q < r + 8)] = C["tan"]; return Image.fromarray(a)


# ============ PUERTO, A BORDO Y CAMPAMENTO ============
@lru_cache(None)
def camarote():
    """Interior de un barco de madera."""
    im = Image.new("RGBA", (W, H), C["brown"]); d = lapiz(im)
    for y in range(0, 160, 20): d.line((0, y, W, y), fill=C["choco"], width=2); d.line((0, y + 2, W, y + 2), fill=C["tan"]); [d.point([(x, y + 8), (x, y + 14)], fill=C["choco"]) for x in range((y // 20 % 2) * 40 + 10, W, 80)]
    for x in (0, 126, 252, 376): d.rectangle((x, 0, x + 12, 162), fill=C["choco"], outline=C["ink"]); d.line((x + 2, 0, x + 2, 162), fill=C["tan"])
    d.rectangle((0, 0, W, 14), fill=C["choco"], outline=C["ink"]); d.rectangle((0, 160, W, H), fill=C["choco"]); [d.line((192 + (x - 192) * .7, 160, x, H), fill=C["ink"]) for x in range(-60, 460, 34)]; return im


def ojo_buey(im, x, y, r, t, tipo="dia"):
    c = fondo_mar(tipo).crop((0, 100, 2 * r, 100 + 2 * r)).copy(); d = lapiz(c); a = 5 * math.sin(t * 1.5); d.polygon([(0, r + 2 + a), (2 * r, r + 2 - a), (2 * r, 2 * r), (0, 2 * r)], fill=C["blue" if tipo == "dia" else "navy"]); d.line((0, r + 2 + a, 2 * r, r + 2 - a), fill=C["ice"]); m = Image.new("L", c.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255); im.paste(c, (int(x - r), int(y - r)), m); d = lapiz(im); d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), outline=C["ink"], width=6); d.ellipse((x - r - 3, y - r - 3, x + r + 3, y + r + 3), outline=C["gold"], width=4)


def farol(im, x, t, y=14, amp=10):
    a = math.radians(amp) * math.sin(t * 1.5); px, py = x + 34 * math.sin(a), y + 34 * math.cos(a); d = lapiz(im); d.line((x, y, px, py), fill=C["ink"], width=2); d.rectangle((px - 6, py, px + 6, py + 16), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((px - 2, py + 5, px + 2, py + 11), fill=C["white"]); d.rectangle((px - 4, py - 3, px + 4, py), fill=C["ink"])


def cajon_(w=34, h=26, s=None):
    c = capa(w + 2, h + 2); d = lapiz(c); d.rectangle((1, 1, w, h), fill=C["tan"]); d.rectangle((1, 1, w, h), outline=C["brown"], width=3); d.line((3, 3, w - 2, h - 2), fill=C["brown"], width=2)
    if s: d.rectangle((3, h // 2 - 5, w - 2, h // 2 + 5), fill=C["cream"]); texto(c, w // 2 + 1, h // 2 - 3, s, 8, "ink", None, True)
    return contorno(c)


def barril():
    c = capa(26, 32); d = lapiz(c); d.polygon([(4, 1), (21, 1), (24, 15), (21, 30), (4, 30), (1, 15)], fill=C["brown"]); [d.line((x, 2, x, 29), fill=C["choco"]) for x in (8, 13, 18)]; [d.rectangle((2, y, 23, y + 2), fill=C["grey"]) for y in (6, 22)]; d.line((5, 3, 4, 28), fill=C["tan"]); return contorno(c)


def muelle(t, tipo="dia", nave=True, vacio=False):
    im = fondo_mar(tipo).copy(); N = tipo in ("noche", "tormenta"); pega(im, tejados(31, 460, 80, 0, *(("ink", "coal", "gold") if N else ("grey", "slate", "cream")), alt=(16, 40)), -20, 60); olas(im, 136, t, *(("navy", "blue") if tipo == "noche" else ("navy", "slate") if N else ("blue", "sky")), 6)
    if nave: pega(im, _nave(), 116, -88 + 2 * math.sin(t * 1.4))
    d = lapiz(im); d.rectangle((0, 178, W, H), fill=C["choco" if N else "brown"]); d.rectangle((0, 178, W, 181), fill=C["brown" if N else "tan"]); [d.line((x, 182, x - 8, H), fill=C["ink" if N else "choco"], width=2) for x in range(0, W + 20, 30)]
    for x in (22, 204, 356): d.rectangle((x, 164, x + 12, 184), fill=C["coal" if N else "choco"], outline=C["ink"]); d.rectangle((x - 2, 162, x + 14, 167), fill=C["slate" if N else "tan"], outline=C["ink"])
    return im


_nave = lru_cache(None)(lambda: amplia(velero(), 2))


def claro(t, noche=False, luces=4, cam=0.0):
    """El campamento de los colonos en un claro de la selva; luces es el número de tiendas encendidas."""
    im = selva(t, noche, cam=cam); d = lapiz(im); d.rectangle((0, 158, W, H), fill=C["coal" if noche else "brown"]); r = random.Random(3); [d.line((x, y, x + 5, y), fill=C["ink" if noche else "tan"]) for x, y in ((r.randrange(W), r.randrange(162, H)) for _ in range(50))]
    for k, (f, x, y) in enumerate(((choza, 22, 104), (tienda, 122, 120), (tienda, 208, 116), (choza, 290, 106))):
        on = k < luces; s = f(on)
        if noche: s = _apagada(f, on)
        pega(im, s, x + cam, y)
        if noche and on: d = lapiz(im); m = x + s.width // 2; [d.point((m + dx + cam, y + s.height + dy), fill=C["gold"]) for dx, dy in ((k2 * 7 % 30 - 15, k2 * 3 % 9) for k2 in range(16))]
    return im


@lru_cache(None)
def _apagada(f, on):
    a = np.array(f(on)); q = {tuple(C["cream"]): "slate", tuple(C["sand"]): "coal", tuple(C["tan"]): "slate", tuple(C["brown"]): "ink"}
    for k, v in q.items(): a[(a == np.array(k, dtype=a.dtype)).all(-1)] = C[v]
    return Image.fromarray(a)


def se_borra(im, sp, x, y, k):
    """Pega sp con trama; k=1 entero, k=0 nada."""
    if k <= 0: return
    if k < 1: a = np.array(sp); yy, xx = np.indices(a.shape[:2]); n = BAYER.shape[0]; b = BAYER[yy % n, xx % n]; b = (b - b.min()) / (b.max() - b.min() + 1e-9); a[b >= k] = 0; sp = Image.fromarray(a)
    pega(im, sp, x, y)


@lru_cache(None)
def ruina():
    """Muro de ladrillo comido por la maleza."""
    c = capa(200, 110); d = lapiz(c); r = random.Random(12)
    for f, y in enumerate(range(104, 8, -9)):
        for x in range(4 + (f % 2) * 9, 190, 18):
            alto = 14 + 70 * abs(math.sin(x / 47 + .6)) * (1 if x < 130 else .55)
            if 108 - y < alto and r.random() < .96: d.rectangle((x, y - 8, x + 16, y - 1), fill=C[r.choice(("wine", "brown", "brown", "wine", "tan"))], outline=C["ink"])
    for x in range(6, 194, 9): L = r.randint(8, 46); y0 = 104 - r.randint(0, 40); d.line([(x, 106), (x + r.randint(-4, 4), y0 + 20), (x + r.randint(-6, 6), y0 + 20 - L // 2)], fill=C["green"], width=2); [d.polygon([(x, yy), (x + 6 * s, yy - 4), (x + 3 * s, yy + 3)], fill=C["mint" if yy % 2 else "green"]) for yy, s in ((y0 + 24, 1), (y0 + 30, -1), (y0 + 40, 1))]
    return c


@lru_cache(None)
def camino():
    im = fondo_mar("noche").copy(); pega(im, montes(21, "navy", None, (40, 76)), -60, 66); pega(im, montes(14, "ink", None, (24, 44)), -30, 94); d = lapiz(im); d.rectangle((0, 158, W, H), fill=C["coal"]); d.rectangle((0, 158, W, 160), fill=C["slate"]); return im


@lru_cache(None)
def caballo(p=0):
    c = capa(74, 56); d = lapiz(c); d.ellipse((8, 14, 54, 36), fill=C["brown"]); d.polygon([(44, 18), (58, 2), (66, 6), (54, 28)], fill=C["brown"]); d.polygon([(58, 2), (72, 10), (70, 15), (60, 12)], fill=C["brown"]); d.line([(46, 14), (57, 1)], fill=C["ink"], width=4); d.polygon([(10, 18), (0, 26), (2, 36), (8, 28)], fill=C["ink"]); d.point((64, 8), fill=C["ink"])
    A = ((-8, 6), (4, -6), (10, -10), (-4, 10))[p % 4]
    for x, a in ((16, A[0]), (22, A[1]), (42, -A[0]), (48, -A[1])): d.line([(x, 32), (x + a // 2, 42), (x + a, 52)], fill=C["choco"], width=4); d.rectangle((x + a - 2, 51, x + a + 2, 54), fill=C["ink"])
    return contorno(c)


@lru_cache(None)
def diligencia(p=0):
    c = capa(120, 86); d = lapiz(c); d.polygon([(14, 16), (98, 16), (104, 26), (98, 58), (84, 66), (26, 66), (12, 56)], fill=C["wine"]); d.rectangle((14, 12, 98, 18), fill=C["ink"]); d.rectangle((42, 24, 70, 48), fill=C["gold"], outline=C["ink"], width=2); d.rectangle((42, 50, 70, 64), outline=C["gold"]); d.line((14, 50, 100, 50), fill=C["gold"]); d.rectangle((20, 24, 34, 42), fill=C["ink"]); d.rectangle((78, 24, 92, 42), fill=C["ink"]); d.rectangle((100, 26, 107, 38), fill=C["gold"], outline=C["ink"])
    for x, r in ((28, 17), (88, 14)):
        y = 82 - r; d.ellipse((x - r, y - r, x + r, y + r), outline=C["ink"], width=5); d.ellipse((x - r + 1, y - r + 1, x + r - 1, y + r - 1), outline=C["tan"], width=3); [d.line((x, y, x + (r - 2) * math.cos(a + p * .26), y + (r - 2) * math.sin(a + p * .26)), fill=C["tan"]) for a in [k * math.pi / 3 for k in range(6)]]; d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=C["ink"])
    return contorno(c)


@lru_cache(None)
def ventanilla():
    """Oficina de pasaportes: mostrador con hueco para el busto del funcionario."""
    im = Image.new("RGBA", (W, H), C["sand"]); d = lapiz(im); [d.line((x, 0, x, 160), fill=C["tan"]) for x in range(0, W, 24)]; d.rectangle((0, 150, W, H), fill=C["brown"]); d.rectangle((0, 146, W, 152), fill=C["tan"], outline=C["ink"]); [d.rectangle((x, 160, x + 50, 212), outline=C["choco"], width=2) for x in range(4, W, 62)]
    d.rectangle((196, 24, 344, 150), fill=C["choco"], outline=C["ink"], width=2); d.rectangle((206, 34, 334, 146), fill=C["navy"], outline=C["ink"]); d.rectangle((190, 6, 350, 26), fill=C["blue"], outline=C["ink"]); texto(im, 270, 13, "PASAPORTES", 8, "white", centro=True); return im


@lru_cache(None)
def pasaporte(k=1):
    c = capa(46, 58); d = lapiz(c); d.rectangle((1, 1, 44, 56), fill=C["navy"]); d.rectangle((4, 4, 41, 53), outline=C["gold"]); d.ellipse((14, 14, 31, 31), outline=C["gold"], width=2); texto(c, 23, 40, "PASE", 8, "gold", None, True); return amplia(contorno(c), k)


# ============ MUEBLES Y MARCOS ============
def marco(sp, w, h, fondo="wine", col="gold"):
    c = capa(w + 14, h + 14); d = lapiz(c); d.rectangle((1, 1, w + 12, h + 12), fill=C[col]); d.rectangle((4, 4, w + 9, h + 9), outline=C["sand"]); v = Image.new("RGBA", (w, h), C[fondo]); pega(v, sp, (w - sp.width) // 2, h - sp.height if sp.height <= h else 3); c.paste(v, (7, 7)); return contorno(c)


def casilla(im, x, y, sp, s, t, t0, w=60, h=46):
    """Hueco de inventario que se llena en t0."""
    d = lapiz(im); d.rectangle((x, y, x + w, y + h), fill=C["ink"], outline=C["gold" if t > t0 else "slate"], width=2)
    if t > t0: e = sale(t - t0, .2); v = sp if e >= 1 else sp.resize((max(1, int(sp.width * e)), max(1, int(sp.height * e))), Image.NEAREST); pega(im, v, x + w // 2 + 1 - v.width // 2, y + h // 2 - 5 - v.height // 2); texto(im, x + w // 2 + 1, y + h - 11, s, 8, "white", None, True)


@lru_cache(None)
def pared(a="wine", b="mag"):
    im = Image.new("RGBA", (W, H), C[a]); d = lapiz(im)
    for y in range(0, 150, 14):
        for x in range((y // 14 % 2) * 8, W, 16): d.point([(x, y + 3), (x - 1, y + 4), (x + 1, y + 4), (x, y + 5)], fill=C[b])
    d.rectangle((0, 150, W, H), fill=C["choco"]); d.line((0, 150, W, 150), fill=C["gold"]); d.line((0, 153, W, 153), fill=C["tan"]); [d.rectangle((x, 160, x + 44, 212), outline=C["brown"]) for x in range(6, W, 54)]; return im


@lru_cache(None)
def estantes():
    im = Image.new("RGBA", (760, H), C["ink"]); d = lapiz(im); r = random.Random(5)
    for x in range(0, 760, 96):
        d.rectangle((x, 0, x + 6, 190), fill=C["brown"]); d.line((x + 1, 0, x + 1, 190), fill=C["tan"])
        for y in (44, 90, 136, 182):
            d.rectangle((x, y, x + 96, y + 5), fill=C["brown"]); d.line((x, y, x + 96, y), fill=C["tan"]); xx = x + 9
            while xx < x + 84:
                w = r.choice((8, 10, 24, 30)); h = r.randint(26, 36); w = min(w, x + 92 - xx); c = r.choice(("wine", "pine", "navy", "sand", "tan", "slate")); d.rectangle((xx, y - h, xx + w - 2, y - 1), fill=C[c]); d.line((xx, y - h, xx, y - 1), fill=C["cream" if c in ("sand", "tan") else "grey"])
                if w > 20: d.rectangle((xx + 5, y - h + 8, xx + w - 8, y - h + 15), fill=C["cream"])
                else: d.line((xx + 2, y - h + 5, xx + w - 4, y - h + 5), fill=C["gold"])
                xx += w
    d.rectangle((0, 188, 760, H), fill=C["choco"]); d.line((0, 188, 760, 188), fill=C["brown"]); return im


@lru_cache(None)
def pluma_(): c = capa(44, 62); d = lapiz(c); d.polygon([(4, 60), (18, 30), (40, 2), (34, 26), (20, 44)], fill=C["white"]); d.line((4, 60, 38, 4), fill=C["grey"]); d.polygon([(2, 61), (6, 52), (10, 56)], fill=C["ink"]); return contorno(c)
