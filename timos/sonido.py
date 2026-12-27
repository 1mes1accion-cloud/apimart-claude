"""Voz (Kokoro, Apache 2.0), música y efectos sintetizados. Todo original y sin coste."""
import os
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
    raise KeyError(nombre)


N = dict(zip("C C# D D# E F F# G G# A A# B".split(), range(12)))


def hz(s):
    return 440 * 2 ** ((N[s[:-1]] + 12 * (int(s[-1]) + 1) - 69) / 12)


def musica(dur, bpm=152):
    """Vals canalla en re menor, estilo consola de 8 bits (composición propia)."""
    b = 60 / bpm
    ac = {"Dm": ("D2", "A3", "D4", "F4"), "A7": ("A2", "G3", "C#4", "E4"), "Gm": ("G2", "A#3", "D4", "G4"), "Bb": ("A#2", "A#3", "D4", "F4"), "E7": ("E2", "G#3", "D4", "E4")}
    prog = "Dm Dm A7 A7 A7 A7 Dm Dm Gm Gm Dm Dm E7 E7 A7 A7 Dm Dm A7 A7 Gm A7 Dm Dm Bb Bb Dm Dm E7 A7 Dm Dm".split()
    mel = ["A4:1.5 G#4:.5 A4:1", "D5:2 A4:1", "G4:1.5 F#4:.5 G4:1", "C#5:2 -:1", "E5:1 D5:1 C#5:1", "A#4:1 A4:1 G4:1", "F4:2 A4:1", "D4:2 -:1",
           "G4:1.5 F#4:.5 G4:1", "A#4:2 D5:1", "A4:1.5 G#4:.5 A4:1", "F5:2 -:1", "E5:1 D5:1 B4:1", "G#4:2 B4:1", "A4:1 A#4:1 A4:1", "G4:1 F4:1 E4:1"]
    y = np.zeros(int((dur + 2) * SR)); bar = 0; t = 0.0

    def mete(x, at, g):
        i = int(at * SR)
        if i < len(y): y[i:i + len(x)] += g * x[:len(y) - i]
    while t < dur:
        r = ac[prog[bar % len(prog)]]
        mete(tri(hz(r[0]) if bar % 2 == 0 else hz(r[0]) * 1.5, b * .9), t, .55)
        for k in (1, 2):
            for nn in r[1:]: mete(pulso(hz(nn), b * .32, .5), t + k * b, .055)
            mete(filtro(ruido(.04, 1), .8) * dec(int(.04 * SR), 90), t + k * b, .12)
        p = t
        for s in mel[bar % len(mel)].split():
            nn, d = s.split(":"); d = float(d) * b
            if nn != "-": mete(pulso(hz(nn), d * .92, .25, 1), p, .13)
            p += d
        t += 3 * b; bar += 1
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
