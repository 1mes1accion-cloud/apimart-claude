"""Montador de episodios: guion narrado + escenas -> vídeo 1080p.

Un episodio crea Montaje(guion) y le da una lista de planos [(frase, inicio, escena)].
La escena es una función f(t) que devuelve un lienzo de 384x216; t es el tiempo absoluto en segundos.
"""
import bisect, math, os, re, subprocess, sys
from multiprocessing import Pool, get_context
import numpy as np
from PIL import Image
from pixel import *
from fondos import FPS
import narracion, sonido

TMP = os.environ.get("TIMOS_TMP", "/tmp/timos"); os.makedirs(TMP, exist_ok=True)
SR = sonido.SR; _VIVO = [None]


def _cuadro(i): return _VIVO[0].cuadro(i)


def _lineas(txt, tope):
    """Reparte un texto en líneas de tope caracteres como mucho."""
    L = [""]
    for w in txt.split(" "): L = L + [w] if L[-1] and len(L[-1]) + 1 + len(w) > tope else L[:-1] + [(L[-1] + " " + w).strip()]
    return L


class Montaje:
    w, h = W, H

    def __init__(s, guion, pausas=None, arranque=.12, cola=0.0):
        T = narracion.trozos(open(guion).read())
        for n, p in (pausas or {}).items(): T[n][2] = p
        with Pool(os.cpu_count(), narracion.un_nucleo) as p: s.VOZ = p.map(narracion.di, [(n, x[1], x[3]) for n, x in enumerate(T)], chunksize=1)
        s.TXT = [x[1] for x in T]; s.HABLA = [x[3] for x in T]; s.PARTE = [x[0] for x in T]; s.T = []; t = arranque
        for x, v in zip(T, s.VOZ): s.T.append((t, t + len(v) / SR)); t += len(v) / SR + x[2]
        s.DUR = t + cola; s._anc = {}; s.SUB = s._subtitulos(); s.PLANOS = []

    # ---------- tiempos ----------
    def ini(s, n): return s.T[n][0]
    def fin(s, n): return s.T[n][1]
    def en(s, n, f): return s.T[n][0] + (s.T[n][1] - s.T[n][0]) * f

    def _anclas(s, n):
        """Empareja la puntuación con los silencios reales de la voz."""
        if n in s._anc: return s._anc[n]
        f = narracion.fon(s.TXT[n]); d = len(s.VOZ[n]) / SR; pun = [m.start() for m in re.finditer(r"[,.;:?!](?=\s)", f)]
        x = s.VOZ[n]; k = SR // 100; e = np.sqrt(np.mean(x[:len(x) // k * k].reshape(-1, k) ** 2, 1)) < .01
        tr, a = [], None
        for i, q in enumerate(list(e) + [False]):
            if q and a is None: a = i
            elif not q and a is not None:
                if i - a >= 5 and a > 5 and i / 100 < d - .06: tr.append((a / 100, i / 100))
                a = None
        # emparejado monótono: cada signo puede caer en un silencio cercano a donde se le espera, o quedarse sin pareja
        voz = d - sum(b - a for a, b in tr); G = np.zeros((len(pun) + 1, len(tr) + 1)); E = {}
        for i, p in enumerate(pun, 1):
            for j, (a, b) in enumerate(tr, 1):
                e = voz * p / len(f) + sum(y - x for x, y in tr[:j - 1]); g = .25 + 1.5 * min(b - a, .4) + (.35 if f[p] in ".:?!;" else 0) - 1.1 * abs(a - e)
                G[i, j], E[i, j] = max((G[i - 1, j], 0), (G[i, j - 1], 1), (G[i - 1, j - 1] + g, 2))
        i, j, par = len(pun), len(tr), []
        while i and j:
            if E[i, j] == 2: par.append((pun[i - 1], tr[j - 1])); i -= 1; j -= 1
            elif E[i, j] == 0: i -= 1
            else: j -= 1
        P = [(0, 0.0)]
        for q, (a, b) in reversed(par): P += [(q, a), (q + 2, b)]
        P.append((len(f), d)); s._anc[n] = P
        return P

    def car(s, n, c):
        """Instante en que se dice el carácter c de la frase n."""
        return s.T[n][0] + interp(len(narracion.fon(s.TXT[n][:c])), s._anclas(n))

    def cuando(s, n, palabra):
        c = s.TXT[n].find(palabra); assert c >= 0, (n, palabra, s.TXT[n])
        return s.car(n, c)

    def boca(s, n, t):
        a, b = s.T[n]
        if not a <= t < b: return 0
        x = s.VOZ[n]; p = int((int(t * 12) / 12 - a) * SR); q = x[max(0, p):p + 2000]
        return cl(float(np.sqrt(np.mean(q ** 2))) * 6) if len(q) else 0

    # ---------- subtítulos ----------
    def _subtitulos(s):
        out = []
        for n, t in enumerate(s.TXT):
            tro = [m for m in re.finditer(r"\S.*?(?:[.?!…:]»?(?=\s|$)|$)", t)]; pag = []
            for m in tro:
                a, b = m.span()
                if pag and b - pag[-1][0] <= 44: pag[-1][1] = b
                elif b - a <= 80: pag.append([a, b])
                else:
                    med = (a + b) // 2; cor = [i + 1 for i in range(a + 20, b - 20) if t[i] == ","] or [i for i in range(a, b) if t[i] == " "]
                    c = min(cor, key=lambda i: abs(i - med)); pag += [[a, c], [c + (t[c] == " "), b]]
            for k, (a, b) in enumerate(pag):
                txt = t[a:b].strip(); tope = 44 if len(txt) <= 44 else max(24, min(44, len(txt) // 2 + 5)); lin = [[]]; c = a + (len(t[a:b]) - len(t[a:b].lstrip()))
                while len(_lineas(txt, tope)) > 2 and tope < 47: tope += 1
                for w in txt.split(" "):
                    if sum(len(x[0]) + 1 for x in lin[-1]) + len(w) > tope and lin[-1]: lin.append([])
                    lin[-1].append((w, s.car(n, c) - .06)); c += len(w) + 1
                t1 = s.car(n, pag[k + 1][0]) - .06 if k + 1 < len(pag) else s.T[n][1] + .14
                out.append((s.car(n, a) - .06, t1, lin, s.HABLA[n]))
        return out

    def subtitulo(s, im, t):
        for a, b, lin, habla in s.SUB:
            if a <= t < b:
                y = 197 - 7 * (len(lin) - 1)
                for l in lin:
                    v = " ".join(w for w, tw in l if tw <= t + .04)
                    if v:
                        c = Image.new("RGBA", (ancho(v) + 8, 13), C["ink"]); lapiz(c).text((4, 3), v, font=fuente(8), fill=C["gold" if habla else "white"])
                        pega(im, c, W // 2 - ancho(" ".join(w for w, _ in l)) // 2 - 4, y - 2)
                    y += 13

    # ---------- imagen ----------
    def monta(s, planos):
        """planos = [(frase, inicio 0-1 | palabra | (segundos tras el final,), escena)]"""
        for n, f, fn in planos:
            t = s.ini(n) - .12 if f == 0 else s.cuando(n, f) - .08 if isinstance(f, str) else s.fin(n) + f[0] if isinstance(f, tuple) else s.en(n, f)
            s.PLANOS.append((max(0, t), fn))
        assert all(a[0] < b[0] for a, b in zip(s.PLANOS, s.PLANOS[1:])), [(round(a[0], 2), a[1].__name__) for a, b in zip(s.PLANOS, s.PLANOS[1:]) if a[0] >= b[0]]
        s.PLANOS[0] = (0, s.PLANOS[0][1]); s._ini = [a for a, _ in s.PLANOS]

    def cuadro(s, i):
        t = i / FPS; k = bisect.bisect_right(s._ini, t) - 1; im = s.PLANOS[k][1](t); q = (t - s._ini[k]) / .2
        if k and q < 1 and s.PLANOS[k][1] is not s.PLANOS[k - 1][1]:
            ant = np.array(s.PLANOS[k - 1][1](t)); a = np.array(im); by = np.tile(np.kron(BAYER, np.ones((4, 4))), (s.h // 16 + 1, s.w // 16 + 1))[:s.h, :s.w]; m = by >= q; a[m] = ant[m]; im = Image.fromarray(a)
        im = s.encima(im, t) if hasattr(s, "encima") else im
        s.subtitulo(im, t)
        return im.convert("RGB")

    def tramo(s, a):
        """Codifica los fotogramas [i, j) en un trozo de vídeo."""
        i, j, sal = a
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{s.w}x{s.h}", "-r", str(FPS), "-i", "-", "-vf", f"scale={s.w * ESC}:{s.h * ESC}:flags=neighbor", "-c:v", "libx264",
                               "-preset", "veryfast", "-crf", "19", "-threads", "1", "-pix_fmt", "yuv420p", "-g", "48", sal], stdin=subprocess.PIPE)
        for n in range(i, j): ff.stdin.write(s.cuadro(n).tobytes())
        ff.stdin.close(); assert ff.wait() == 0
        return sal

    def hoja(s, sal, tiempos, col=4, esc=1):
        _VIVO[0] = s        # los procesos heredan el montaje al bifurcarse
        with get_context("fork").Pool() as p: ims = p.map(_cuadro, [int(t * FPS) for t in tiempos])
        a, b = s.w * esc, s.h * esc; h = Image.new("RGB", (col * (a + 4), math.ceil(len(ims) / col) * (b + 4)))
        for k, im in enumerate(ims): h.paste(im.resize((a, b), Image.NEAREST), ((k % col) * (a + 4), k // col * (b + 4)))
        h.save(sal)


def encuadra(im, x, y=40, w=216, h=384, cielo=None):
    """Recorta w columnas de una escena apaisada y la extiende en vertical repitiendo la trama de sus bordes.
    cielo: imagen de la que sale el borde superior cuando en esta hay algo entrando por arriba."""
    a = np.array(im); H0, W0 = a.shape[:2]; c = np.clip(np.arange(int(x), int(x) + w), 0, W0 - 1); f = np.arange(h) - y
    f = np.where(f < 0, f % 4, np.where(f >= H0, H0 - 4 + (f - H0) % 4, f)); b = np.array(cielo or im)[f % H0][:, c]; a = a[f][:, c]; a[:int(y)] = b[:int(y)]
    by = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w]; yy = np.arange(h)[:, None]; k = np.maximum(np.clip((y - yy) / y, 0, 1) * .8, np.clip((yy - y - H0) / 70, 0, 1) * .9); a[k > by] = C["ink"]
    return Image.fromarray(a)


class Corto(Montaje):
    """Short vertical: frases del episodio (n o (n, desde, hasta)) mezcladas con frases nuevas (texto)."""
    w, h = 216, 384

    def __init__(s, ep, piezas, pausas=None, cola=.45):
        s.EP = ep; s.TXT, s.VOZ, s.ORI, s.T = [], [], [], []; t = .06; s._anc = {}; s.PLANOS = []; n_ = None
        for k, p in enumerate(piezas):
            if isinstance(p, str): v = narracion.di((0, p, False)); s.TXT.append(p); s.ORI.append(None); gap = .2
            else:
                n, a, b = p if isinstance(p, tuple) else (p, None, None); x = ep.VOZ[n]; i = int((ep.cuando(n, a) - ep.ini(n) - .04) * SR) if a else 0; j = int((ep.cuando(n, b) - ep.ini(n)) * SR) if b else len(x)
                on = np.where(np.abs(x[i:j]) > .012)[0]; j = min(j, i + on[-1] + int(.1 * SR)); v = x[i:j]; tx = ep.TXT[n]; s.TXT.append(tx[tx.find(a) if a else 0:tx.find(b) if b else None].strip()); s.ORI.append((n, ep.ini(n) + i / SR))
                gap = .2 if b or n + 1 >= len(ep.T) else min(.32, ep.ini(n + 1) - ep.fin(n))
            s.VOZ.append(v); s.T.append((t, t + len(v) / SR)); t += len(v) / SR + (pausas or {}).get(k, gap)
        s.HABLA = [False] * len(s.TXT); s.DUR = s.T[-1][1] + cola; s.SUB = s._subtitulos()

    def ep(s, k, t): return t - s.ini(k) + s.ORI[k][1]

    def rec(s, k, fn, x, y=40, entra=None):
        """Plano hecho con la escena fn del episodio, recortada desde la columna x (número o función del tiempo del episodio).
        entra: (segundo del episodio, duración) en que algo cae desde arriba; mientras, el borde superior sale del fotograma anterior."""
        def f(t):
            u = s.ep(k, t); cae = entra and entra[0] <= u < entra[0] + entra[1]
            return encuadra(fn(u), x(u) if callable(x) else x, y, cielo=fn(entra[0] - .02) if cae else None)
        return f

    def efectos(s, FX, propios=()):
        out = list(propios)
        for k, o in enumerate(s.ORI):
            if o: a, b = o[1] - .12, o[1] + s.fin(k) - s.ini(k) + .1; out += [(t - o[1] + s.ini(k), n, g) for t, n, g in FX if a <= t < b]
        return out

    def _subtitulos(s, tope=13):
        def reparte(ws):          # dos líneas como mucho; None si no cabe
            L = [[]]
            for w in ws:
                if L[-1] and sum(len(x[0]) + 1 for x in L[-1]) + len(w[0]) > tope: L.append([])
                L[-1].append(w)
            return L if len(L) < 3 else None
        out = []
        for n, t in enumerate(s.TXT):
            P = [(m[0], s.car(n, m.start()) - .05) for m in re.finditer(r"\S+", t)]; fr = [[]]; pag = []
            for w in P: fr[-1].append(w); fr.append([]) if w[0].rstrip("»")[-1] in ".?!:…" else None
            for f in filter(None, fr):      # páginas parejas dentro de cada frase
                B = [(0, None)]
                for b in range(1, len(f) + 1): B.append(min((B[a][0] + 20 + (sum(len(x[0]) + 1 for x in f[a:b]) - 22) ** 2 - (40 if f[b - 1][0][-1] == "," else 0), a) for a in range(b) if reparte(f[a:b])))
                b = len(f); q = []
                while b: a = B[b][1]; q.append(reparte(f[a:b])); b = a
                pag += q[::-1]
            for k, p in enumerate(pag): out.append((p[0][0][1], pag[k + 1][0][0][1] if k + 1 < len(pag) else s.fin(n) + .12, p))
        return out

    def subtitulo(s, im, t):
        y0 = s.SUBY[bisect.bisect_right(s._ini, t) - 1]
        for a, b, lin in s.SUB:
            if a <= t < b:
                W_ = [x for l in lin for x in l]; act = max([k for k, x in enumerate(W_) if x[1] <= t + .03] or [0]); i = 0; y = y0 - 10 * (len(lin) - 1)
                for l in lin:
                    x = s.w // 2 - ancho(" ".join(w for w, _ in l), 16) // 2
                    for w, _ in l: texto(im, x, y, w, 16, "gold" if i == act else "white", sombra="ink"); x += ancho(w + " ", 16); i += 1
                    y += 21

    def monta(s, planos):
        super().monta([p[:3] for p in planos]); s.SUBY = [p[3] if len(p) > 3 else 270 for p in planos]


def principal(m, efectos, musica):
    """--hoja sal.png t0 t1 n | --planos sal.png a b (3 fotogramas por plano) | --video dir k/n | --srt sal.srt | --une dir sonido.wav sal.mp4"""
    op = sys.argv[1]
    if op == "--hoja":
        a, b, n = float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); m.hoja(sys.argv[2], [a + (b - a) * k / max(1, n - 1) for k in range(n)], (8 if m.w < m.h else 4) if n > 6 else 4 if m.w < m.h else 2, 1 if n > 6 or m.w < m.h else 2)
    elif op == "--planos":
        a, b = int(sys.argv[3]), int(sys.argv[4]); L = m._ini + [m.DUR]; m.hoja(sys.argv[2], [L[k] + (L[k + 1] - L[k]) * f for k in range(a, min(b, len(L) - 1)) for f in (.3, .62, .96)], 9 if m.w < m.h else 3)
        print(" ".join(f"{k}:{m.PLANOS[k][1].__name__}@{L[k]:.1f}" for k in range(a, min(b, len(L) - 1))))
    elif op == "--video":        # reparte los fotogramas en n trozos y codifica solo el k
        d = sys.argv[2]; k, n = map(int, sys.argv[3].split("/")); os.makedirs(d, exist_ok=True); N = int(m.DUR * FPS); m.tramo((N * k // n, N * (k + 1) // n, f"{d}/{k:03}.mp4"))
    elif op == "--sonido":
        import soundfile as sf
        sf.write(sys.argv[2], sonido.mezcla_larga([(a, v) for (a, _), v in zip(m.T, m.VOZ)], efectos(), *musica(), m.DUR), SR)
    elif op == "--srt":          # subtítulos para subir a YouTube
        h = lambda t: f"{int(t // 3600):02}:{int(t // 60) % 60:02}:{int(t) % 60:02},{int(t % 1 * 1000):03}"; S = [(a, b, "\n".join(" ".join(w for w, *_ in l) for l in x[0])) for a, b, *x in m.SUB]
        open(sys.argv[2], "w").write("".join(f"{k}\n{h(max(0, a))} --> {h(min(b, S[k][0] if k < len(S) else b))}\n{t}\n\n" for k, (a, b, t) in enumerate(S, 1)))
    elif op == "--une":
        d = sys.argv[2]; open(f"{d}/l.txt", "w").write("".join(f"file '{os.path.abspath(d)}/{f}'\n" for f in sorted(os.listdir(d)) if f.endswith(".mp4") and f[:3].isdigit()))
        import soundfile as sf, pyloudnorm
        x, r = sf.read(sys.argv[3]); g = -14.5 - pyloudnorm.Meter(r).integrated_loudness(x)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{d}/l.txt", "-i", sys.argv[3], "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", f"volume={g:.2f}dB,alimiter=limit=0.7:level=disabled", "-movflags", "+faststart", "-shortest", sys.argv[4]], check=True)
    print(f"{int(m.DUR // 60)}:{m.DUR % 60:04.1f}, {len(m.PLANOS)} planos")
