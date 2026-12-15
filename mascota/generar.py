#!/usr/bin/env python3
"""Genera una imagen ancla de MyMapache con seedream-5-0-pro en APIMart.

Uso:
  python3 mascota/generar.py <n.º de prompt> <salida.png> --size 3:4 --ref ruta1.png [--ref ruta2.png]

Envía el prompt de mascota/prompts/<n.º>.txt tal cual, con las referencias en base64
en el orden dado. Consulta la tarea cada 6 s (máx. 5 min), descarga la imagen y anota
la llamada en mascota/registro.jsonl.
"""
import argparse
import base64
import datetime
import json
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apimart import request  # noqa: E402  (la clave la inyecta el proxy o APIMART_API_KEY)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def data_uri(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("prompt_id")
    p.add_argument("out")
    p.add_argument("--size", required=True)
    p.add_argument("--ref", action="append", default=[])
    p.add_argument("--nota", default="")
    a = p.parse_args()

    prompt = open(os.path.join(HERE, "prompts", f"{a.prompt_id}.txt")).read().strip()
    body = {
        "model": "seedream-5-0-pro",
        "prompt": prompt,
        "size": a.size,
        "resolution": "2K",
        "output_format": "png",
        "watermark": False,
        "image_urls": [data_uri(r) for r in a.ref],
    }
    res = request("POST", "/images/generations", body)
    try:
        task_id = res["data"][0]["task_id"]
    except (KeyError, IndexError, TypeError):
        sys.exit(f"Respuesta inesperada: {json.dumps(res)[:1000]}")
    print(f"task_id={task_id}", flush=True)

    start = time.time()
    while True:
        time.sleep(6)
        t = request("GET", f"/tasks/{task_id}")
        d = t.get("data", t)
        status = str(d.get("status", "")).lower()
        if status in {"completed", "succeeded", "success", "failed", "error", "cancelled"}:
            break
        if time.time() - start > 300:
            sys.exit(f"Tiempo agotado; tarea {task_id} en estado {status}")

    if status not in {"completed", "succeeded", "success"}:
        sys.exit(f"Tarea {task_id} falló: {json.dumps(d)[:1000]}")
    url = d["result"]["images"][0]["url"][0]
    out = os.path.join(ROOT, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    urllib.request.urlretrieve(url, out)
    cost = d.get("cost")
    print(f"Guardado: {a.out}  ({int(time.time() - start)} s, coste={cost})")

    with open(os.path.join(HERE, "registro.jsonl"), "a") as f:
        f.write(json.dumps({
            "fecha": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            "archivo": a.out,
            "prompt_id": a.prompt_id,
            "referencias": [os.path.relpath(r, ROOT) for r in a.ref],
            "size": a.size,
            "task_id": task_id,
            "coste": cost,
            "nota": a.nota,
        }, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
