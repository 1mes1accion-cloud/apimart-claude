"""Voz (Kokoro, Apache 2.0), música y efectos sintetizados. Todo original y sin coste."""
import os
from functools import lru_cache
import numpy as np

SR = 24000
rng = np.random.default_rng(7)


def voces(frases, dir_modelo, voz="em_santa", vel=1.0):
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{dir_modelo}/m.onnx", f"{dir_modelo}/voices.bin")
    # voz: un nombre ("em_alex") o una mezcla ("em_alex:0.55+bm_george:0.45")
    partes = [(p.split(":") + ["1"])[:2] for p in voz.split("+")]
    estilo = sum(float(w) * k.get_voice_style(n) for n, w in partes).astype(np.float32)
    out = {}
    for i, t, f, _ in frases:
        x, r = k.create(f or t, voice=estilo, lang="es", speed=vel)
        assert r == SR
        n = np.where(np.abs(x) > 0.006)[0]
        x = x[max(0, n[0] - int(.08 * r)): n[-1] + int(.12 * r)]
        if t.startswith("«"):  # Lustig habla algo más grave que el narrador
            g = 0.92
            x = np.interp(np.arange(0, len(x) - 1, g), np.arange(len(x)), x)
        out[i] = (x / np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) * .13).astype(np.float32)
    return out


def env(n, a=.005, r=.05):
    e = np.ones(n); na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[n - nr:] *= np.linspace(1, 0, nr)
    return e


def pulso(f, d, duty=.25, vib=0):
    n = int(d * SR); t = np.arange(n) / SR
    ph = f * t + (vib * np.sin(2 * np.pi * 5.5 * t) * np.clip(t * 4, 0, 1)) * .06
    return np.where(ph % 1 < duty, 1., -1.) * env(n)


def tri(f, d):
    n = int(d * SR); t = np.arange(n) / SR
    return (4 * np.abs((f * t) % 1 - .5) - 1) * env(n)


def ruido(d, paso=1):
    n = int(d * SR)
    return np.repeat(rng.uniform(-1, 1, n // paso + 1), paso)[:n]


def filtro(x, a):  # paso bajo sencillo
    from scipy.signal import lfilter
    return lfilter([a], [1, a - 1], x)


def dec(n, k):
    return np.exp(-np.arange(n) / SR * k)


def fx(nombre):
    if nombre == "golpe":
        n = int(.4 * SR); t = np.arange(n) / SR
        return .8 * np.sin(2 * np.pi * (90 * t + 8 * (1 - np.exp(-t * 20)))) * dec(n, 11) + .35 * filtro(ruido(.4, 3), .3) * dec(n, 25)
    if nombre == "sello":
        n = int(.25 * SR)
        return .9 * filtro(ruido(.25, 2), .25) * dec(n, 22) + .5 * np.sin(2 * np.pi * 120 * np.arange(n) / SR) * dec(n, 18)
    if nombre == "moneda":
        return .28 * np.concatenate([pulso(988, .07, .5), pulso(1319, .3, .5) * dec(int(.3 * SR), 9)])
    if nombre == "tecla":
        n = int(.03 * SR); return .35 * ruido(.03, 2) * dec(n, 120)
    if nombre == "zas":
        n = int(.25 * SR); return .3 * filtro(ruido(.25, 1), .35) * np.sin(np.linspace(0, np.pi, n)) ** 2
    if nombre == "papel":
        n = int(.16 * SR); return .3 * ruido(.16, 2) * np.sin(np.linspace(0, np.pi, n)) * (rng.uniform(.3, 1, n))
    if nombre == "pop":
        n = int(.09 * SR); t = np.arange(n) / SR; return .3 * np.sign(np.sin(2 * np.pi * (500 * t + 3500 * t * t))) * dec(n, 25)
    if nombre == "tacha":
        n = int(.28 * SR); return .3 * filtro(ruido(.28, 4), .5) * np.linspace(1, .2, n)
    if nombre == "tren":
        p = []
        for i in range(8):
            n = int(.21 * SR); p.append((.5 if i % 2 == 0 else .3) * filtro(ruido(.21, 3), .3)[:n] * dec(n, 14))
        return np.concatenate(p)
    if nombre == "silbato":
        return .10 * (pulso(740, .5, .5) + pulso(932, .5, .5)) * env(int(.5 * SR), .05, .2)
    if nombre == "burbujas":
        return np.concatenate([.5 * fx("pop"), np.zeros(1500), .4 * fx("pop"), np.zeros(900), .5 * fx("pop")])
    if nombre == "brillo":
        return .16 * np.concatenate([pulso(f, .06, .125) for f in (1568, 1976, 2349, 3136)])
    if nombre == "paso":
        n = int(.05 * SR); return .25 * filtro(ruido(.05, 4), .3) * dec(n, 60)
    if nombre in ("humo", "ola"):
        d = .5 if nombre == "humo" else 2.2; n = int(d * SR); return (.5 if nombre == "humo" else .3) * filtro(ruido(d, 2), .12) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
    if nombre == "bip":
        return .16 * pulso(880, .07, .5)
    if nombre == "tic":
        n = int(.04 * SR); t = np.arange(n) / SR; return .3 * (np.sin(2 * np.pi * 2300 * t) + .5 * np.sin(2 * np.pi * 3700 * t)) * dec(n, 130)
    if nombre == "telon":
        n = int(.9 * SR); return .35 * filtro(ruido(.9, 2), .2) * np.sin(np.linspace(0, np.pi, n)) * (1 + .3 * np.sin(np.arange(n) / SR * 60))
    if nombre == "mecha":
        n = int(1.1 * SR); return .16 * (ruido(1.1) - filtro(ruido(1.1), .3)) * np.linspace(.4, 1, n)
    if nombre == "explosion":
        n = int(1.3 * SR); t = np.arange(n) / SR; return .9 * filtro(ruido(1.3, 6), .22) * dec(n, 3.2) + .7 * np.sin(2 * np.pi * (45 * t + 10 * (1 - np.exp(-t * 9)))) * dec(n, 4)
    if nombre == "caida":
        n = int(.6 * SR); f = np.geomspace(880, 130, n); return .2 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR + .5 * np.sin(np.arange(n) / SR * 45))) * env(n, .005, .15)
    if nombre == "pito":
        n = int(.65 * SR); t = np.arange(n) / SR; return .16 * np.sin(2 * np.pi * 2250 * t + 5 * np.sin(2 * np.pi * 32 * t)) * (.7 + .3 * np.sin(2 * np.pi * 32 * t)) * env(n, .02, .12)
    if nombre == "sirena":
        n = int(1.5 * SR); return .3 * filtro(pulso(98, 1.5, .4) + pulso(123.5, 1.5, .4), .12) * env(n, .12, .5)
    if nombre == "engranaje":
        return np.concatenate([.22 * filtro(ruido(.075, 3), .6) * dec(int(.075 * SR), 70) * (1 if k % 2 else .6) for k in range(6)])
    if nombre in ("cerrojo", "foco"):
        y = np.zeros(int(.34 * SR))
        for a, f, g in (((0, 420, .5), (.11, 260, .8)) if nombre == "cerrojo" else ((0, 190, .9),)):
            n = int(.2 * SR); t = np.arange(n) / SR; i = int(a * SR); y[i:i + n] += g * (.5 * np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 2.76 * t) + .5 * filtro(ruido(.2, 2), .5)) * dec(n, 32)
        return y
    if nombre == "flash":
        n = int(.5 * SR); return .5 * ruido(.5) * dec(n, 16) + .06 * np.sin(2 * np.pi * np.cumsum(np.linspace(3000, 7000, n)) / SR) * np.linspace(0, 1, n)
    if nombre == "cajon":
        n = int(.4 * SR); y = .4 * filtro(ruido(.4, 4), .25) * np.linspace(.3, 1, n); g = fx("cerrojo"); return np.concatenate([y, .8 * g])
    if nombre == "llaves":
        y = np.zeros(int(.5 * SR))
        for k in range(6): n = int(.18 * SR); i = int(rng.uniform(0, .3) * SR); t = np.arange(n) / SR; y[i:i + n] += .09 * (np.sin(2 * np.pi * rng.uniform(2600, 5200) * t) + .5 * np.sin(2 * np.pi * rng.uniform(5200, 8000) * t)) * dec(n, 26)
        return y
    if nombre == "cuerda":
        n = int(.22 * SR); return .35 * filtro(ruido(.22, 9), .35) * np.sin(np.linspace(0, np.pi, n)) ** 2
    if nombre == "canon":
        n = int(.9 * SR); t = np.arange(n) / SR; return .8 * filtro(ruido(.9, 4), .18) * dec(n, 6) + .8 * np.sin(2 * np.pi * (48 * t + 7 * (1 - np.exp(-t * 14)))) * dec(n, 7)
    if nombre == "maza":
        n = int(.22 * SR); t = np.arange(n) / SR; return 1.0 * np.sin(2 * np.pi * (170 * t + 2 * (1 - np.exp(-t * 60)))) * dec(n, 26) + .5 * np.sin(2 * np.pi * 610 * t) * dec(n, 60) + .3 * ruido(.22, 2) * dec(n, 140)
    if nombre == "lluvia":
        n = int(15 * SR); x = ruido(15); return .16 * (filtro(x, .5) - filtro(x, .12)) * np.interp(np.arange(n) / SR, [0, 1.2, 12, 15], [0, 1, 1, 0])
    if nombre == "trueno":
        n = int(2.6 * SR); return 1.1 * filtro(ruido(2.6, 8), .07) * np.interp(np.arange(n) / SR, [0, .08, .5, .7, 2.6], [0, 1, .4, .7, 0])
    if nombre == "campana":
        n = int(2.4 * SR); t = np.arange(n) / SR; return .13 * sum(g * np.sin(2 * np.pi * 294 * k * t) * np.exp(-t * q) for k, g, q in ((.5, .8, 1.2), (1, 1, 1.6), (1.19, .7, 2.2), (1.5, .4, 2.6), (2, .6, 3), (2.74, .3, 5))) * env(n, .003, .3)
    if nombre == "gaviota":
        y = np.zeros(int(.9 * SR))
        for k in range(3): n = int(.2 * SR); f = np.linspace(1500, 900, n) + 90 * np.sin(np.arange(n) / SR * 160); i = int(k * .27 * SR); y[i:i + n] += .07 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.linspace(0, np.pi, n))
        return filtro(y, .5)
    if nombre == "galope":
        y = np.zeros(int(1.3 * SR)); g = fx("paso")
        for k in range(4):
            for a, v in ((0, 1), (.09, .7), (.18, 1.1)): i = int((k * .31 + a) * SR); y[i:i + len(g)] += 1.8 * v * g
        return y
    if nombre == "viva":
        n = int(.75 * SR); t = np.arange(n) / SR; y = np.zeros(n)
        for f in (150, 171, 196, 224, 262, 305): y += filtro(pulso(f * rng.uniform(.98, 1.03), .75, .3, 3), .22)[:n]
        return .10 * (y + 1.4 * filtro(ruido(.75, 2), .3)) * np.interp(t, [0, .08, .35, .75], [0, 1, .8, 0])
    if nombre == "chapuzon":
        n = int(.8 * SR); return .55 * filtro(ruido(.8, 2), .28) * dec(n, 6) * env(n, .01) + .3 * np.pad(fx("pop"), (0, n - len(fx("pop"))))
    if nombre == "apaga":
        n = int(.12 * SR); t = np.arange(n) / SR; return .16 * np.sin(2 * np.pi * (420 * t - 900 * t * t)) * dec(n, 30)
    if nombre == "prensa":
        g = fx("engranaje"); c = fx("sello"); y = np.zeros(len(g) + len(c)); y[:len(g)] += .8 * g; y[len(g) - 1500:len(g) - 1500 + len(c)] += .7 * c; return y
    if nombre == "pluma":
        y = np.zeros(int(1.0 * SR))
        for k in range(8): n = int(.1 * SR); i = int(k * .11 * SR); x = ruido(.1); y[i:i + n] += .13 * (filtro(x, .6) - filtro(x, .25)) * np.sin(np.linspace(0, np.pi, n)) * (1 if k % 2 else .6)
        return y
    raise KeyError(nombre)


N = dict(zip("C C# D D# E F F# G G# A A# B".split(), range(12)))


def hz(s):
    return 440 * 2 ** ((N[s[:-1]] + 12 * (int(s[-1]) + 1) - 69) / 12)


def acorde(c):
    """Notas MIDI (graves) de un acorde: Dm, A7, Bb, F#m7b5, Cdim..."""
    r = c[:2] if len(c) > 1 and c[1] in "#b" else c[:1]; q = c[len(r):]; k = N[r] if r in N else (N[r[0]] - 1) % 12
    return k, {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "dim": (0, 3, 6, 9), "m6": (0, 3, 7, 9), "6": (0, 4, 7, 9)}[q]


@lru_cache(4000)
def nota(ins, m, d):
    f = 440 * 2 ** ((m - 69) / 12); n = int(d * SR); t = np.arange(n) / SR
    if ins == "bajo": return .55 * tri(f, d)
    if ins == "pizz": return .22 * filtro(pulso(f, d, .5), .35) * dec(n, 11)
    if ins == "acorde": return .055 * pulso(f, d, .5)
    if ins == "pulso": return .13 * pulso(f, d, .25, 1)
    if ins == "clarin": return .20 * filtro(pulso(f, d, .5, 1.3), .3)
    if ins == "acordeon": return .085 * filtro(pulso(f * 1.004, d, .3) + pulso(f * .996, d, .3), .5) * env(n, .03, .06)
    if ins == "piano": return .15 * filtro(pulso(f, d, .4) + .5 * pulso(f * 2.003, d, .5), .45) * dec(n, 5.5) * env(n, .002)
    if ins == "caja": return .16 * (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 3 * t)) * dec(n, 5) * env(n, .002)
    if ins == "platillo": return .12 * filtro(ruido(.04, 1), .8) * dec(int(.04 * SR), 90)
    if ins == "escobilla": return .09 * (ruido(.14) - filtro(ruido(.14), .4)) * dec(int(.14 * SR), 20)
    if ins == "bombo": k = int(.16 * SR); return .5 * np.sin(2 * np.pi * (52 * np.arange(k) / SR + 3 * (1 - np.exp(-np.arange(k) / SR * 40)))) * dec(k, 20)
    if ins == "redoble": return .13 * ruido(.09, 2) * dec(int(.09 * SR), 40)
    raise KeyError(ins)


# Cada pieza: tempo, tiempos por compás, acompañamiento, instrumento de la melodía, acordes por compás y melodía (nota:tiempos). Composiciones propias.
PIEZAS = {
    "vals": (152, 3, "vals", "pulso", "Dm Dm A7 A7 A7 A7 Dm Dm Gm Gm Dm Dm E7 E7 A7 A7 Dm Dm A7 A7 Gm A7 Dm Dm Bb Bb Dm Dm E7 A7 Dm Dm",
             "A4:1.5 G#4:.5 A4:1|D5:2 A4:1|G4:1.5 F#4:.5 G4:1|C#5:2 -:1|E5:1 D5:1 C#5:1|A#4:1 A4:1 G4:1|F4:2 A4:1|D4:2 -:1|G4:1.5 F#4:.5 G4:1|A#4:2 D5:1|A4:1.5 G#4:.5 A4:1|F5:2 -:1|E5:1 D5:1 B4:1|G#4:2 B4:1|A4:1 A#4:1 A4:1|G4:1 F4:1 E4:1|D5:1 A4:1 F4:1|F5:2 E5:1|C#5:1.5 D5:.5 E5:1|G4:2 -:1|D5:1 A#4:1 G4:1|E5:1 C#5:1 A4:1|D5:2 F5:1|D5:2 -:1|F5:1 D5:1 A#4:1|F4:1 A#4:1 D5:1|A4:2 F4:1|D5:3|G#4:1 B4:1 D5:1|C#5:1 E5:1 G5:1|F5:1 D5:1 A4:1|D4:2 -:1"),
    "paris": (164, 3, "vals", "acordeon", "F F F D7 Gm Gm Gm C7 C7 C7 Gm C7 F F Gm C7 Bb Bb F F D7 D7 Gm C7",
              "C5:2 A4:1|F5:2 E5:1|D5:1 C5:1 A4:1|F#4:2 A4:1|G4:1 A#4:1 D5:1|G5:2 F5:1|D5:3|-:1 C5:1 D5:1|E5:2 D5:1|C5:1 A#4:1 G4:1|A#4:2 D5:1|G4:1 A4:1 A#4:1|A4:2 C5:1|F4:3|A#4:1 A4:1 G4:1|E4:1 G4:1 C5:1|D5:2 A#4:1|F4:1 A#4:1 D5:1|C5:2 A4:1|F4:1 A4:1 C5:1|F#5:2 D5:1|C5:1 A4:1 F#4:1|G4:1 A4:1 A#4:1|E4:1 G4:1 E5:1"),
    "sigilo": (116, 4, "sigilo", "pizz", "Cm Cm Cm Cm Fm Fm G7 G7 Cm Cm Ab Ab D7 G7 Cm G7",
               "-:1 G4:.5 F#4:.5 G4:1 D#4:1|-:1 C4:.5 D4:.5 D#4:1 C4:1|-:1 G4:.5 F#4:.5 G4:1 A#4:1|G4:2 -:2|-:1 C5:.5 B4:.5 C5:1 G#4:1|-:1 F4:.5 G4:.5 G#4:1 F4:1|D5:1 B4:.5 G4:.5 F4:1 D4:1|B3:2 -:2|D#5:.5 -:.5 D5:.5 -:.5 C5:1 G4:1|D#4:1 G4:1 C5:2|C5:.5 -:.5 A#4:.5 -:.5 G#4:1 D#4:1|C4:1 D#4:1 G#4:2|F#4:.5 A4:.5 C5:1 A4:1 F#4:1|G4:.5 B4:.5 D5:1 B4:1 G4:1|C5:1 G4:1 D#4:1 C4:1|G4:1 -:3"),
    "tango": (112, 4, "tango", "acordeon", "Am Am E7 E7 E7 E7 Am Am Dm Dm Am Am B7 E7 Am E7",
              "E5:1.5 D#5:.5 E5:1 C5:1|A4:3 -:1|D5:1.5 C5:.5 B4:1 G#4:1|E4:3 -:1|F5:1.5 E5:.5 D5:1 B4:1|G#4:1 B4:1 D5:1 F5:1|E5:1 D5:.5 C5:.5 B4:1 C5:1|A4:3 -:1|F5:1.5 E5:.5 F5:1 D5:1|A4:2 D5:2|E5:1.5 D#5:.5 E5:1 C5:1|A4:3 -:1|D#5:1.5 E5:.5 F#5:1 D#5:1|E5:1 D5:1 B4:1 G#4:1|A4:1 C5:1 E5:1 A5:1|G#5:1 E5:1 -:2"),
    "silencio": (92, 4, "suelto", "clarin", "Em Em C C Am Am B7 B7 Em Em G G F#m B7 Em Em",
                 "-:1 B4:1 E5:1.5 D#5:.5|E5:3 -:1|-:1 G4:1 C5:1.5 B4:.5|C5:3 -:1|-:1 A4:1 C5:1 B4:1|A4:1 G4:1 F#4:1 E4:1|D#4:2 F#4:2|B4:3 -:1|E5:1 D#5:.5 E5:.5 G5:2|B4:3 -:1|D5:1 C5:.5 D5:.5 B4:2|G4:3 -:1|A4:1 C#5:1 F#5:1 C#5:1|D#5:1 B4:1 A4:1 F#4:1|G4:2 B4:2|E4:3 -:1"),
    "maquina": (138, 4, "maquina", "pulso", "C C A7 A7 D7 G7 C G7 C C A7 A7 D7 G7 C C F F C A7 D7 D7 G7 G7",
                "E4:.5 G4:1 E4:.5 C5:1 G4:1|E5:.5 D#5:.5 E5:.5 C5:1 A4:.5 G4:1|C#5:.5 E5:1 C#5:.5 A4:1 G4:1|E4:1 A4:1 C#5:2|F#4:.5 A4:1 C5:.5 D5:1 C5:1|B4:.5 D5:1 B4:.5 G4:1 F4:1|E4:.5 G4:.5 C5:1 E5:1 C5:1|D5:1 B4:1 G4:2|G4:.5 C5:1 G4:.5 E5:1 C5:1|G5:.5 E5:.5 C5:1 G4:2|A4:.5 C#5:1 E5:.5 G5:1 E5:1|C#5:.5 A4:.5 C#5:1 E5:2|D5:.5 F#5:1 D5:.5 C5:1 A4:1|G4:.5 B4:.5 D5:1 F5:1 D5:1|C5:1 E5:1 C5:2|-:4|F5:.5 C5:1 A4:.5 C5:1 F5:1|A5:1 F5:1 C5:2|E5:.5 C5:1 G4:.5 C5:1 E5:1|G5:1 E5:1 C#5:2|F#5:.5 D5:1 A4:.5 F#5:1 D5:1|C5:1 D5:1 A4:2|B4:.5 D5:.5 F5:1 D5:1 B4:1|G4:2 -:2"),
    "rag": (152, 4, "rag", "piano", "F F D7 D7 G7 C7 F C7 F F7 Bb Bbm F D7 G7 C7",
            "C5:.5 F5:1 C5:.5 A4:1 C5:1|A4:.5 C5:.5 F5:.5 A5:1 F5:.5 C5:1|D5:.5 F#5:1 D5:.5 C5:1 A4:1|F#4:.5 A4:.5 C5:.5 D5:1.5 -:1|B4:.5 D5:1 B4:.5 F5:1 D5:1|E5:.5 G5:1 E5:.5 A#4:1 G4:1|A4:.5 C5:.5 F5:1 E5:.5 D#5:.5 D5:1|C5:1 G4:.5 A4:.5 A#4:1 B4:1|C5:.5 F5:1 C5:.5 A5:1 F5:1|D#5:.5 F5:1 D#5:.5 C5:1 A4:1|D5:.5 F5:1 D5:.5 A#5:1 F5:1|C#5:.5 F5:1 C#5:.5 A#4:2|A4:.5 C5:.5 F5:.5 A5:1 F5:.5 C5:1|D5:.5 F#5:.5 A5:1 F#5:1 D5:1|F5:.5 D5:.5 B4:.5 G4:1 B4:.5 D5:1|E5:.5 C5:.5 A#4:1 -:2"),
    "noir": (88, 4, "noir", "clarin", "Dm6 Dm6 Gm7 Gm7 Dm6 Bb7 E7 A7 Dm6 Dm6 Gm7 C7 F6 Bb7 A7 A7",
             "-:1 A4:.67 G#4:.33 A4:1 D5:1|F5:2.67 E5:.33 D5:1|A#4:.67 A4:.33 A#4:1 D5:2|G4:3 -:1|A4:.67 G#4:.33 A4:1 F5:1 E5:1|D5:.67 C5:.33 G#4:1 F4:2|G#4:1 B4:1 D5:1.67 C#5:.33|C#5:2 -:2|-:1 D5:.67 C#5:.33 D5:1 F5:1|A5:2.67 G#5:.33 A5:1|G5:.67 F5:.33 D5:1 A#4:2|E5:.67 D5:.33 C5:1 A#4:1 G4:1|A4:1 C5:1 F5:1.67 D5:.33|G#4:.67 A#4:.33 D5:1 F5:2|E5:1 C#5:1 A4:1 G4:1|A4:2 -:2"),
    "fuga": (150, 4, "fuga", "pulso", "Gm Gm Gm Gm Eb Eb D7 D7 Gm Gm Cm Cm A7 D7 Gm D7",
             "G4:1 -:.5 G4:.5 A#4:1 D5:1|C#5:.5 D5:.5 -:1 A#4:1 G4:1|G4:1 -:.5 G4:.5 A#4:1 G5:1|F5:.5 D5:.5 -:3|D#5:1 -:.5 D#5:.5 D5:1 A#4:1|G4:1 A#4:1 D#5:2|D5:.5 C#5:.5 D5:.5 C5:.5 A4:1 F#4:1|D4:2 -:2|G5:1 F5:.5 D5:.5 A#4:1 D5:1|G4:2 -:2|D#5:1 D5:.5 C5:.5 G4:1 C5:1|D#5:2 -:2|C#5:.5 E5:.5 G5:1 E5:1 C#5:1|D5:.5 F#5:.5 A5:1 F#5:1 D5:1|G5:1 D5:1 A#4:1 G4:1|A4:1 F#4:1 -:2"),
    "misterio": (80, 4, "misterio", "caja", "Am Am F F Dm Dm E7 E7 Am Am C C Fm Fm E7 E7",
                 "E5:1 -:1 A5:1 G#5:1|E5:2 -:2|C5:1 -:1 A5:1 G5:1|F5:2 -:2|D5:1 F5:1 A5:1 G#5:1|F5:2 -:2|E5:1 D5:1 B4:1 G#4:1|E4:2 -:2|C5:1 -:1 E5:1 A5:1|C6:2 -:2|E5:1 -:1 G5:1 C6:1|G5:2 -:2|G#5:1 -:1 F5:1 C5:1|F5:2 -:2|E5:1 G#5:1 B5:1 D6:1|G#5:2 -:2"),
    "marcha": (124, 4, "marcha", "clarin", "G G D7 G G Em A7 D7 G G C G Am G D7 G",
               "D5:.75 D5:.25 D5:1 B4:1 G4:1|B4:1 D5:1 G5:2|F#5:.75 E5:.25 D5:1 C5:1 A4:1|B4:2 -:2|D5:.75 D5:.25 D5:1 B4:1 G4:1|E5:1 G5:1 B4:2|C#5:.75 D5:.25 E5:1 C#5:1 A4:1|D5:3 -:1|G5:1.5 F#5:.5 E5:1 D5:1|B4:1 D5:1 G5:2|E5:.75 F5:.25 G5:1 E5:1 C5:1|D5:1 B4:1 G4:2|A4:.75 B4:.25 C5:1 E5:1 D5:1|B4:1 G4:1 D5:2|F#5:.75 E5:.25 D5:1 C5:1 A4:1|G4:2 -:2"),
    "marinera": (340, 6, "marinera", "acordeon", "Dm Dm C C Dm Dm Am Am F F C C Dm C Dm Dm",
                 "A4:2 A4:1 D5:2 E5:1|F5:2 E5:1 D5:3|E5:2 C5:1 G4:2 C5:1|E5:3 -:3|A4:2 A4:1 D5:2 E5:1|F5:2 G5:1 A5:3|G5:2 E5:1 C5:2 E5:1|A4:3 -:3|A5:3 A5:2 G5:1|F5:2 G5:1 A5:3|G5:2 E5:1 C5:2 D5:1|E5:3 -:3|F5:2 E5:1 D5:2 F5:1|E5:2 D5:1 C5:2 G4:1|A4:2 D5:1 C5:2 E5:1|D5:3 -:3"),
    "lamento": (54, 4, "lamento", "caja", "Am Am F F Dm Dm E E", "-:1 E5:3|-:4|-:1 C5:2 B4:1|A4:2 -:2|-:1 F5:3|E5:1 D5:1 -:2|-:1 B4:3|-:4"),
    "corte": (108, 4, "corte", "pizz", "Gm D7 Gm Cm F7 Bb D7 Gm Gm Cm F7 Bb Eb Cm D7 Gm",
              "G4:1 A#4:.5 A4:.5 G4:1 D5:1|C5:.5 A#4:.5 A4:1 F#4:1 D4:1|G4:.5 A4:.5 A#4:.5 C5:.5 D5:1 G5:1|F5:.5 D#5:.5 D5:.5 C5:.5 G4:1 C5:1|A4:.5 C5:.5 F5:1 D#5:1 C5:1|D5:1 A#4:.5 C5:.5 D5:2|F#5:.5 D5:.5 C5:1 A4:1 F#4:1|G4:2 -:2|D5:1 G5:.5 F5:.5 D#5:1 D5:1|D#5:.5 D5:.5 C5:1 G4:1 C5:1|C5:1 F5:.5 D#5:.5 D5:1 C5:1|A#4:1 D5:1 F5:2|G5:.5 F5:.5 D#5:1 A#4:1 G4:1|G5:.5 F5:.5 D#5:.5 D5:.5 C5:1 D#5:1|D5:.5 C5:.5 A#4:.5 A4:.5 F#4:1 A4:1|G4:2 -:2"),
}


def musica(dur, pieza="vals", bpm=None):
    """Música de consola de 8 bits. Las vueltas alternan con y sin melodía para que la pieza respire."""
    tempo, comp, est, ins, prog, mel = PIEZAS[pieza]; b = 60 / (bpm or tempo); prog = prog.split(); mel = mel.split("|"); y = np.zeros(int((dur + 4) * SR)); bar = 0; t = 0.0

    def mete(i, m, d, at, g=1.0):
        x = nota(i, m, round(d, 4)); k = int(at * SR)
        if k < len(y): y[k:k + len(x)] += g * x[:len(y) - k]
    while t < dur:
        r, q = acorde(prog[bar % len(prog)]); R = 36 + r if r >= 4 else 48 + r; R -= 12 if R > 47 else 0; V = sorted(55 + (r + i - 55) % 12 for i in q); alt = bar % 2
        if est == "vals":
            mete("bajo", R if not alt else R + 7, b * .9, t)
            for k in (1, 2): [mete("acorde", m, b * .32, t + k * b) for m in V[:3]]; mete("platillo", 0, 0, t + k * b)
        elif est == "sigilo":
            for k, m in enumerate((R, R + 7, R + 12, R + 7) if not alt else (R, R + 3 if 3 in q else R + 4, R + 7, R + 11)): mete("bajo", m, b * .4, t + k * b, .8)
            for k in (1.5, 3.5): [mete("pizz", m, b * .4, t + k * b, .4) for m in V[:3]]
            for k in (1, 3): mete("platillo", 0, 0, t + k * b, .8)
        elif est == "tango":
            for k, m in ((0, R), (1.5, R), (2, R + 7), (3, R + 7)): mete("bajo", m, b * .5, t + k * b, .9)
            for k in (0, 1.5, 2, 3): [mete("acorde", m, b * .22, t + k * b, .9) for m in V[:3]]
            for k in (3, 3.5): mete("redoble", 0, 0, t + k * b, .5)
        elif est == "suelto":
            mete("bajo", R, b * 1.8, t, .8); mete("bajo", R + 7, b * 1.4, t + 2 * b, .6); [mete("pizz", m, b * .9, t + (k + 1) * b, .7) for k, m in enumerate(V[:3])]
        elif est == "maquina":
            for k in range(4): mete("bajo", R if k % 2 == 0 else R + 7, b * .45, t + k * b, .9); [mete("acorde", m, b * .2, t + (k + .5) * b, .9) for m in V[:3]]; mete("platillo", 0, 0, t + (k + .5) * b)
            mete("bombo", 0, 0, t, .6); mete("redoble", 0, 0, t + 3 * b, .5)
        elif est == "rag":
            for k, m in ((0, R), (2, R + 7 if not alt else R + 12)): mete("bajo", m, b * .6, t + k * b, .9); mete("piano", m + 12, b * .8, t + k * b, .35)
            for k in (1, 3): [mete("piano", m, b * .5, t + k * b, .42) for m in V[:3]]; mete("escobilla", 0, 0, t + k * b, .6)
        elif est == "noir":
            for k, m in enumerate((R, R + q[1], R + 7, R + (q[3] if len(q) > 3 else 12))): mete("bajo", m + (12 if R < 40 else 0) - 0, b * .8, t + k * b, .8); mete("escobilla", 0, 0, t + k * b, .7 if k % 2 == 0 else 1.2)
            for k in (1.67, 3.67): mete("escobilla", 0, 0, t + k * b, .6); [mete("acorde", m, b * .25, t + k * b, .8) for m in V]
        elif est == "fuga":
            for k in range(8): mete("bajo", R + (12 if k % 2 else 0), b * .4, t + k * b / 2, .75); mete("platillo", 0, 0, t + k * b / 2, .8)
            for k in (0, 2): mete("bombo", 0, 0, t + k * b, .7); mete("redoble", 0, 0, t + (k + 1) * b, .7)
            for k in (.5, 1.5, 2.5, 3.5): [mete("acorde", m, b * .2, t + k * b, .7) for m in V[:3]]
        elif est == "marcha":
            for k in range(4): mete("bajo", R if k % 2 == 0 else R + 7, b * .45, t + k * b); [mete("acorde", m, b * .22, t + (k + .5) * b, .8) for m in V[:3]]
            for k, g in ((0, .8), (.5, .4), (.75, .4), (1, .8), (2, .8), (2.5, .4), (2.75, .4), (3, .8), (3.25, .4), (3.5, .5), (3.75, .4)): mete("redoble", 0, 0, t + k * b, g * .8)
            for k in (0, 2): mete("bombo", 0, 0, t + k * b, .6)
        elif est == "marinera":
            mete("bajo", R, b * 1.3, t, .9); mete("bajo", R + 7, b * 1.3, t + 3 * b, .8); mete("bombo", 0, 0, t, .5)
            for k in (2, 5): [mete("acorde", m, b * .4, t + k * b, .8) for m in V[:3]]; mete("platillo", 0, 0, t + k * b, .7)
        elif est == "lamento":
            mete("bajo", R, b * 3.8, t, .5)
            for k, m in enumerate((V[0], V[1], V[2])): mete("caja", m, b * 2.6, t + (k + .5) * b, .5) if not alt else None
        elif est == "corte":
            for k, m in enumerate((R + 12, R + 7, R + 12 + (3 if 3 in q else 4), R + 7) if not alt else (R + 12, R + 11, R + 9, R + 7)): mete("bajo", m, b * .6, t + k * b, .8)
            for k in (1, 3): [mete("pizz", m, b * .5, t + k * b, .55) for m in V[:3]]
        elif est == "misterio":
            mete("bajo", R, b * 3.6, t, .55)
            for k in range(8): mete("caja", V[(0, 1, 2, 1, 0, 2, 1, 2)[k]] + 12 * (k in (3, 7)), b * .9, t + k * b / 2, .45)
        vuelta = bar // len(mel); p = t
        if vuelta % 3 != 2:
            for s in mel[bar % len(mel)].split():
                nn, d = s.split(":"); d = float(d) * b
                if nn != "-": mete(ins, N[nn[:-1]] + 12 * (int(nn[-1]) + 1), d * .92, p, 1.5 if ins == "pizz" else 1)
                p += d
        t += comp * b; bar += 1
    return y[:int(dur * SR)]


def mezcla(voz_t, efectos, dur, silencios=(), final=None):
    """voz_t=[(inicio, onda)], efectos=[(inicio, nombre, ganancia)]"""
    n = int(dur * SR); v = np.zeros(n); e = np.zeros(n)
    for t, x in voz_t:
        i = int(t * SR); v[i:i + len(x)] += x[:n - i]
    for t, nom, g in efectos:
        x = fx(nom); i = int(t * SR)
        if 0 <= i < n: e[i:i + len(x)] += g * x[:n - i]
    m = musica(dur)
    act = np.convolve((np.abs(v) > .01).astype(float), np.ones(4800) / 4800, "same")
    m *= .30 * (1 - .55 * np.clip(act * 2, 0, 1))
    for a, b in silencios:
        t = np.arange(n) / SR
        m *= 1 - .92 * np.clip((t - a) / .15, 0, 1) * np.clip((b - t) / .15, 0, 1)
    if final:
        m *= np.clip((final - np.arange(n) / SR) / .25, 0, 1)
        i = int(final * SR)
        for q, (a, b_) in enumerate((("A4", "A2"), ("D4", "D2"))):
            x = .10 * pulso(hz(a), .22, .25) + .3 * tri(hz(b_), .22); j = i + int(q * .2 * SR); m[j:j + len(x)] += x[:n - j]
    y = 1.15 * v + .42 * e + m
    y = np.tanh(y * 1.5) / 1.5
    return (y / max(1e-6, np.abs(y).max()) * .89).astype(np.float32)


def mezcla_larga(voz_t, efectos, tramos, silencios, final, dur):
    """Episodio entero. tramos=[(inicio, fin, pieza, volumen)], silencios=[(a, b)] donde la música calla, final=instante del acorde de cierre."""
    from scipy.ndimage import uniform_filter1d
    n = int(dur * SR); v = np.zeros(n); e = np.zeros(n); m = np.zeros(n)
    for t, x in voz_t: i = int(t * SR); v[i:i + len(x)] += x[:n - i]
    for t, nom, g in efectos:
        i = int(t * SR)
        if 0 <= i < n: x = fx(nom); e[i:i + len(x)] += g * x[:n - i]
    for a, b, pieza, g in tramos:
        x = musica(b - a + .5, pieza); f = int(.5 * SR); x[-f:] *= np.linspace(1, 0, f); x *= g * .1 / max(1e-6, np.sqrt(np.mean(x ** 2))); i = max(0, int(a * SR)); x = x[:n - i]; m[i:i + len(x)] += x
    k = SR // 100; act = uniform_filter1d((np.abs(v[:n // k * k]).reshape(-1, k).max(1) > .01).astype(float), 40); act = np.clip(act * 2, 0, 1); T = np.arange(n) / SR
    m *= .52 * (1 - .58 * np.interp(T, np.arange(len(act)) / 100, act))
    for a, b in silencios:
        i, j = int((a - .1) * SR), min(n, int((b + .15) * SR)); q = T[i:j]; m[i:j] *= 1 - .96 * np.clip((q - a + .1) / .12, 0, 1) * np.clip((b + .15 - q) / .15, 0, 1)
    if final:
        m *= np.clip((final - T) / .3, 0, 1); i = int(final * SR)
        for q, (a, b_) in enumerate((("A4", "A2"), ("D4", "D2"))): x = .08 * pulso(hz(a), .24, .25) + .22 * tri(hz(b_), .24); j = i + int(q * .24 * SR); x = x[:max(0, n - j)]; m[j:j + len(x)] += x
    y = np.tanh((1.15 * v + .42 * e + m) * 1.5) / 1.5
    return (y / max(1e-6, np.abs(y).max()) * .89).astype(np.float32)
