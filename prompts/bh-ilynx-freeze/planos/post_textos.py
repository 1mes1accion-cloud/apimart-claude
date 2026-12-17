#!/usr/bin/env python3
"""Corrige en postproducción los textos del display y de la placa del motor.

Sigue con flujo óptico (Lucas-Kanade + homografía) el display y la tapa del motor
del montaje final, y pega encima:
  - la pantalla real (foto BH-iLYNX+DL-38),
  - el logo "iLYNX+ dL" (fotograma del render Display_Pantalla.mp4), tras borrar el falso,
  - la placa "M2S" (foto BH-iLYNX+DL-68).

Uso: python3 post_textos.py ENTRADA.mp4 SALIDA.mp4 FOTO_DISPLAY FOTO_MOTOR RENDER_DISPLAY_PNG [--debug]
"""
import subprocess
import sys

import cv2
import numpy as np

W, H, FPS = 1920, 1080, 25

# ---------------------------------------------------------------- geometría
# Fotograma de referencia y coordenadas medidas a mano en el montaje (1920x1080).
DISPLAY = dict(
    ref=146, start=127, end=162,
    roi=(850, 200, 1090, 560),  # zona rígida para el seguimiento: display, tubo y logo
    screen_dst=[(923, 275), (1016, 275), (1016, 423), (923, 423)],
    screen_src=[(1022, 392), (1191, 432), (1133, 714), (939, 671)],
    logo_box=(893, 499, 1037, 551),  # zona del logo falso a borrar
    logo_dst=[(901, 506.6), (1034, 507.6), (1033, 526.4), (899, 525.4)],
    logo_src=[(1643, 1602), (2239, 1572), (2239, 1633), (1641, 1663)],
)
MOTOR = dict(
    ref=200, start=186, end=214,
    roi=(820, 330, 1070, 600),
    badge_dst=dict(c=(1027.5, 497.5), ang=25.5, L=40.0, S=15.5),
    badge_src=dict(c=(1102, 768.5), ang=23.7, L=76.0, S=29.5),
)


def rect_quad(c, ang, L, S):
    a = np.deg2rad(ang)
    u = np.array([np.cos(a), np.sin(a)]) * L / 2
    v = np.array([-np.sin(a), np.cos(a)]) * S / 2
    c = np.array(c)
    return np.float32([c - u - v, c + u - v, c + u + v, c - u + v])


def quad_mask(quad, shape, feather, inset=0.0):
    q = np.float32(quad)
    if inset:
        q = q + (q.mean(0) - q) * inset
    m = np.zeros(shape[:2], np.float32)
    cv2.fillConvexPoly(m, np.round(q * 8).astype(np.int32), 1.0, lineType=cv2.LINE_AA, shift=3)
    if feather:
        m = cv2.GaussianBlur(m, (0, 0), feather)
    return m


# ---------------------------------------------------------------- vídeo
def read_frames(path, wanted):
    cap = cv2.VideoCapture(path)
    out, i = {}, 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if i in wanted:
            out[i] = f
        i += 1
    cap.release()
    return out, i


def track(frames, ref, start, end, roi):
    """Homografías ref -> t para t en [start, end], encadenando fotograma a fotograma."""
    x0, y0, x1, y1 = roi
    roi_quad = np.float32([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    Hs = {ref: np.eye(3)}
    for direction in (1, -1):
        t, Hc = ref, np.eye(3)
        while start <= t + direction <= end:
            a = cv2.cvtColor(frames[t], cv2.COLOR_BGR2GRAY)
            b = cv2.cvtColor(frames[t + direction], cv2.COLOR_BGR2GRAY)
            q = cv2.perspectiveTransform(roi_quad[None], Hc)[0]
            mask = np.zeros_like(a)
            cv2.fillConvexPoly(mask, q.astype(np.int32), 255)
            p0 = cv2.goodFeaturesToTrack(a, 400, 0.005, 5, mask=mask, blockSize=7)
            if p0 is None or len(p0) < 8:
                Hstep = np.eye(3)
            else:
                p1, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p0, None, winSize=(31, 31), maxLevel=4)
                back, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, p1, None, winSize=(31, 31), maxLevel=4)
                good = (st.ravel() == 1) & (st2.ravel() == 1) & (np.linalg.norm(back - p0, axis=2).ravel() < 1.0)
                g0, g1 = p0[good], p1[good]
                Hstep = None
                if len(g0) >= 12:
                    Hstep, _ = cv2.findHomography(g0, g1, cv2.RANSAC, 2.0)
                if Hstep is None and len(g0) >= 4:
                    A, _ = cv2.estimateAffinePartial2D(g0, g1, method=cv2.RANSAC)
                    Hstep = np.vstack([A, [0, 0, 1]]) if A is not None else None
                if Hstep is None:
                    Hstep = np.eye(3)
            Hc = Hstep @ Hc
            t += direction
            Hs[t] = Hc
    return Hs


def fade(t, start, end, n=3):
    return float(np.clip(min(t - start + 1, end - t + 1) / n, 0, 1))


def color_transfer(patch, target, mask, gain=(0.5, 2.0)):
    """Iguala media y desviación por canal (LAB) del parche a la zona de destino."""
    m = mask > 0.5
    P = cv2.cvtColor(patch, cv2.COLOR_BGR2LAB).astype(np.float32)
    T = cv2.cvtColor(target, cv2.COLOR_BGR2LAB).astype(np.float32)
    out = P.copy()
    for c in range(3):
        ps, ts = P[..., c][m], T[..., c][m]
        g = np.clip(ts.std() / (ps.std() + 1e-6), *gain)
        out[..., c] = (P[..., c] - ps.mean()) * g + ts.mean()
    return cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)


def blend(base, patch, alpha):
    a = alpha[..., None]
    return (base.astype(np.float32) * (1 - a) + patch.astype(np.float32) * a).astype(np.uint8)


# ---------------------------------------------------------------- composición
def fix_display(frames, Hs, photo, render, debug=False):
    d = DISPLAY
    ref = frames[d["ref"]]
    H_scr = cv2.getPerspectiveTransform(np.float32(d["screen_src"]), np.float32(d["screen_dst"]))
    H_logo = cv2.getPerspectiveTransform(np.float32(d["logo_src"]), np.float32(d["logo_dst"]))

    # Pantalla: igualada de color una sola vez, en el fotograma de referencia.
    scr_ref = cv2.warpPerspective(photo, H_scr, (W, H), flags=cv2.INTER_AREA)
    scr_mask_ref = quad_mask(d["screen_dst"], ref.shape, 1.2, inset=0.03)
    scr_matched = color_transfer(scr_ref, ref, scr_mask_ref, gain=(0.8, 1.3))
    # parche ya igualado, devuelto a coordenadas de la foto para poder deformarlo por fotograma
    scr_src_matched = cv2.warpPerspective(scr_matched, np.linalg.inv(H_scr), (photo.shape[1], photo.shape[0]))

    # Logo: alfa = blancura del render (G alto sobre rojo).
    g = render[..., 1].astype(np.float32)
    logo_alpha_src = np.clip((g - 90) / 110, 0, 1)
    keep = np.zeros_like(logo_alpha_src)
    keep[1560:1725, 1625:2255] = 1  # solo el logo del render, no el resto de textos
    logo_alpha_src *= keep
    lx0, ly0, lx1, ly1 = d["logo_box"]
    box = ref[ly0:ly1, lx0:lx1]
    white = box.reshape(-1, 3)[np.argsort(box[..., 1].ravel())[-40:]].mean(0)  # blanco del texto original

    for t, Ht in Hs.items():
        f = frames[t].copy()
        k = fade(t, d["start"], d["end"])
        # 1) borrar el logo falso: inpainting de los píxeles claros dentro de la caja seguida
        bq = cv2.perspectiveTransform(np.float32([[(lx0, ly0), (lx1, ly0), (lx1, ly1), (lx0, ly1)]]), Ht)[0]
        boxm = quad_mask(bq, f.shape, 0) > 0.5
        bright = (f[..., 1] > 80) & (f[..., 2].astype(np.int16) - f[..., 1].astype(np.int16) < 110)
        ip = (boxm & bright).astype(np.uint8) * 255
        ip = cv2.dilate(ip, np.ones((3, 3), np.uint8), iterations=2)
        cleaned = cv2.inpaint(f, ip, 4, cv2.INPAINT_TELEA)
        f = blend(f, cleaned, quad_mask(bq, f.shape, 1.5) * k)
        # 2) logo correcto
        Hl = Ht @ H_logo
        a = cv2.warpPerspective(logo_alpha_src, Hl, (W, H), flags=cv2.INTER_AREA)
        a = cv2.GaussianBlur(a, (0, 0), 0.6) * k
        f = blend(f, np.broadcast_to(white.astype(np.uint8), f.shape), a)
        # 3) pantalla
        Hs_ = Ht @ H_scr
        p = cv2.warpPerspective(scr_src_matched, Hs_, (W, H), flags=cv2.INTER_AREA)
        p = cv2.GaussianBlur(p, (0, 0), 0.6)
        m = cv2.warpPerspective(scr_mask_ref, Ht, (W, H)) * k
        f = blend(f, p, m)
        if debug:
            for q in (cv2.perspectiveTransform(np.float32([d["screen_dst"]]), Ht)[0], bq):
                cv2.polylines(f, [q.astype(np.int32)], True, (0, 255, 0), 1)
        frames[t] = f


def fix_badge(frames, Hs, photo, debug=False):
    d = MOTOR
    ref = frames[d["ref"]]
    src_q = rect_quad(**d["badge_src"])
    dst_q = rect_quad(**d["badge_dst"])
    Hb = cv2.getPerspectiveTransform(src_q, dst_q)
    p_ref = cv2.warpPerspective(photo, Hb, (W, H), flags=cv2.INTER_AREA)
    m_ref = quad_mask(dst_q, ref.shape, 1.0)
    # el rojo de la placa original guía el color; se compara solo dentro de la placa
    inner = quad_mask(rect_quad(d["badge_dst"]["c"], d["badge_dst"]["ang"], 30, 10), ref.shape, 0)
    matched = color_transfer(p_ref, ref, inner, gain=(0.6, 1.4))
    hsv = cv2.cvtColor(matched, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.35, 0, 255)  # el rojo de la placa queda algo lavado sin esto
    matched = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    src_matched = cv2.warpPerspective(matched, np.linalg.inv(Hb), (photo.shape[1], photo.shape[0]))
    for t, Ht in Hs.items():
        f = frames[t]
        k = fade(t, d["start"], d["end"])
        p = cv2.warpPerspective(src_matched, Ht @ Hb, (W, H), flags=cv2.INTER_AREA)
        p = cv2.GaussianBlur(p, (0, 0), 0.7)
        m = cv2.warpPerspective(m_ref, Ht, (W, H)) * k
        f = blend(f, p, m)
        if debug:
            cv2.polylines(f, [cv2.perspectiveTransform(dst_q[None], Ht)[0].astype(np.int32)], True, (0, 255, 0), 1)
        frames[t] = f


def main():
    src, dst, photo_disp, photo_motor, render_disp = sys.argv[1:6]
    debug = "--debug" in sys.argv
    wanted = set(range(DISPLAY["start"], DISPLAY["end"] + 1)) | set(range(MOTOR["start"], MOTOR["end"] + 1))
    frames, n = read_frames(src, wanted)
    photo = cv2.imread(photo_disp)
    render = cv2.imread(render_disp)
    motor = cv2.imread(photo_motor)

    Hd = track(frames, DISPLAY["ref"], DISPLAY["start"], DISPLAY["end"], DISPLAY["roi"])
    Hm = track(frames, MOTOR["ref"], MOTOR["start"], MOTOR["end"], MOTOR["roi"])
    fix_display(frames, Hd, photo, render, debug)
    fix_badge(frames, Hm, motor, debug)

    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst],
        stdin=subprocess.PIPE)
    cap = cv2.VideoCapture(src)
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        enc.stdin.write(frames.get(i, f).tobytes())
        i += 1
    enc.stdin.close()
    enc.wait()
    print(f"{dst}: {i} fotogramas")


if __name__ == "__main__":
    main()
