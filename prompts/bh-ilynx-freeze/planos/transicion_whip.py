#!/usr/bin/env python3
"""Sustituye un tramo del montaje por un barrido rápido (whip pan) con desenfoque direccional.

Se quedan los fotogramas hasta CORTE_A (incluido) y desde CORTE_B (incluido). Los N últimos
de antes del corte ganan desenfoque de movimiento y un leve zoom, y los N primeros de después
lo pierden, así que el salto queda oculto dentro del barrido. El audio sigue sin cortes y se
recorta por el final con un fundido.

Uso: python3 transicion_whip.py ENTRADA.mp4 SALIDA.mp4 CORTE_A CORTE_B [N=4] [ANGULO=90]
ANGULO en grados: 90 es un barrido vertical.
"""
import subprocess
import sys

import cv2
import numpy as np


def motion_blur(img, length, angle_deg):
    if length < 2:
        return img
    k = np.zeros((length, length), np.float32)
    c = (length - 1) / 2
    a = np.deg2rad(angle_deg)
    dx, dy = np.cos(a) * c, np.sin(a) * c
    cv2.line(k, (int(round(c - dx)), int(round(c - dy))), (int(round(c + dx)), int(round(c + dy))), 1.0, 1, cv2.LINE_AA)
    k /= k.sum()
    return cv2.filter2D(img, -1, k, borderType=cv2.BORDER_REFLECT)


def zoom(img, s, shift_y=0.0):
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), 0, s)
    M[1, 2] += shift_y
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def main():
    src, dst, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    n = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    ang = float(sys.argv[6]) if len(sys.argv) > 6 else 90.0
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS)
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    kept = total - (b - a - 1)
    dur = kept / fps

    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", f"{fps}",
         "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", f"atrim=0:{dur},afade=t=out:st={dur - 0.6}:d=0.6",
         "-t", f"{dur}", "-movflags", "+faststart", dst],
        stdin=subprocess.PIPE)
    maxlen = int(h * 0.14)  # desenfoque máximo: un 14 % de la altura
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if a < i < b:
            i += 1
            continue
        if a - n < i <= a:  # entrada al barrido: el desenfoque y el zoom crecen
            p = (i - (a - n)) / n
            f = zoom(f, 1 + 0.06 * p * p, 0.05 * h * p * p)  # la cámara sube: la imagen baja
            f = motion_blur(f, int(maxlen * p * p), ang)
        elif b <= i < b + n:  # salida del barrido: decrecen
            p = 1 - (i - b) / n
            f = zoom(f, 1 + 0.06 * p * p, -0.05 * h * p * p)
            f = motion_blur(f, int(maxlen * p * p), ang)
        enc.stdin.write(f.tobytes())
        i += 1
    enc.stdin.close()
    enc.wait()
    print(f"{dst}: {kept} fotogramas, {dur:.2f} s")


if __name__ == "__main__":
    main()
