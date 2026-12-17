#!/usr/bin/env python3
"""CLI mínimo para APIMart (https://api.apimart.ai), pensado para usarse desde Claude Code.

Clave:
  - En la nube de Claude Code, el proxy inyecta la clave guardada; no hace falta nada.
  - En tu ordenador: export APIMART_API_KEY="sk-..."

Ejemplos:
  python3 apimart.py models
  python3 apimart.py chat "Escribe un eslogan" --model gpt-4o-mini
  python3 apimart.py image "un gato astronauta, estilo acuarela" --size 1:1
  python3 apimart.py video "olas al atardecer" --model sora-2 --duration 10
  python3 apimart.py task <task_id> --wait
  python3 apimart.py upload foto.jpg clip.mp4
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_URL = os.environ.get("APIMART_BASE_URL", "https://api.apimart.ai/v1").rstrip("/")
API_KEY = os.environ.get("APIMART_API_KEY", "proxy-injected")
OUT_DIR = os.environ.get("APIMART_OUT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs"))
MEDIA_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".webm", ".mov", ".mp3", ".wav")


def request(method, path, body=None):
    url = path if path.startswith("http") else f"{BASE_URL}{path}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            text = r.read().decode()
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')}")
    if text.lstrip().startswith("data:"):  # respuesta en streaming (SSE)
        content = ""
        for line in text.splitlines():
            line = line.strip()
            if line.startswith("data:") and line[5:].strip() not in ("", "[DONE]"):
                chunk = json.loads(line[5:])
                for ch in chunk.get("choices", []):
                    content += (ch.get("delta") or {}).get("content") or ""
        return {"choices": [{"message": {"role": "assistant", "content": content}}]}
    try:
        return json.loads(text or "{}")
    except json.JSONDecodeError:
        sys.exit(f"Respuesta no JSON: {text[:1000]}")
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')}")


def upload(path, kind=None):
    """Sube un archivo local a /uploads/{images|videos|audios} y devuelve la respuesta (con `url`)."""
    import mimetypes
    import uuid
    ext = os.path.splitext(path)[1].lower()
    kind = kind or ("videos" if ext in (".mp4", ".mov", ".webm") else
                    "audios" if ext in (".mp3", ".wav", ".m4a") else "images")
    boundary = uuid.uuid4().hex
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        payload = f.read()
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; "
            f"filename=\"{os.path.basename(path)}\"\r\nContent-Type: {mime}\r\n\r\n").encode() \
        + payload + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(f"{BASE_URL}/uploads/{kind}", data=body, method="POST", headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": f"multipart/form-data; boundary={boundary}",
    })
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')}")


def find_key(obj, names):
    """Busca recursivamente el primer valor cuyo nombre esté en `names`."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in names and isinstance(v, (str, int)):
                return v
        for v in obj.values():
            found = find_key(v, names)
            if found is not None:
                return found
    elif isinstance(obj, list):
        for v in obj:
            found = find_key(v, names)
            if found is not None:
                return found
    return None


def find_urls(obj, acc=None):
    acc = [] if acc is None else acc
    if isinstance(obj, dict):
        for v in obj.values():
            find_urls(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            find_urls(v, acc)
    elif isinstance(obj, str) and obj.startswith("http"):
        if obj not in acc:
            acc.append(obj)
    return acc


def download(urls, prefix):
    os.makedirs(OUT_DIR, exist_ok=True)
    saved = []
    for i, u in enumerate(urls):
        ext = os.path.splitext(u.split("?")[0])[1].lower()
        if ext not in MEDIA_EXT:
            continue
        path = os.path.join(OUT_DIR, f"{prefix}_{i}{ext}")
        try:
            urllib.request.urlretrieve(u, path)
            saved.append(path)
        except Exception as e:  # el host del CDN puede no estar permitido
            print(f"No se pudo descargar {u}: {e}", file=sys.stderr)
    return saved


def wait_task(task_id, interval=5, timeout=900):
    start = time.time()
    while True:
        res = request("GET", f"/tasks/{task_id}")
        status = str(find_key(res, {"status"}) or "").lower()
        progress = find_key(res, {"progress"})
        print(f"[{int(time.time() - start)}s] estado={status or '?'} progreso={progress}", file=sys.stderr)
        if status in {"completed", "succeeded", "success", "finished", "failed", "error", "cancelled"}:
            return res
        if time.time() - start > timeout:
            print("Tiempo de espera agotado; consulta luego con: task <id> --wait", file=sys.stderr)
            return res
        time.sleep(interval)


def finish_async(res, wait, prefix):
    task_id = find_key(res, {"task_id", "id"})
    print(json.dumps(res, indent=2, ensure_ascii=False))
    if not wait or not task_id:
        return
    final = wait_task(task_id)
    print(json.dumps(final, indent=2, ensure_ascii=False))
    saved = download(find_urls(final), f"{prefix}_{task_id}")
    for p in saved:
        print(f"Guardado: {p}")


def main():
    p = argparse.ArgumentParser(description="Cliente de APIMart")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("models", help="Lista los modelos disponibles")

    c = sub.add_parser("chat", help="Generar texto")
    c.add_argument("prompt")
    c.add_argument("--model", default="gpt-4o-mini")
    c.add_argument("--system")

    i = sub.add_parser("image", help="Generar imagen (asíncrono)")
    i.add_argument("prompt")
    i.add_argument("--model", default="gpt-image-2")
    i.add_argument("--size", default="1:1", help="p.ej. 1:1, 16:9, 9:16, 1024x1024")
    i.add_argument("--n", type=int, default=1)
    i.add_argument("--image-url", action="append", help="Imagen de referencia (repetible)")
    i.add_argument("--extra", help="JSON con campos adicionales para el cuerpo")
    i.add_argument("--no-wait", action="store_true")

    v = sub.add_parser("video", help="Generar vídeo (asíncrono)")
    v.add_argument("prompt")
    v.add_argument("--model", default="sora-2")
    v.add_argument("--duration", type=int)
    v.add_argument("--aspect-ratio", default="16:9")
    v.add_argument("--image-url", action="append", help="Imagen inicial (repetible)")
    v.add_argument("--extra", help="JSON con campos adicionales para el cuerpo")
    v.add_argument("--no-wait", action="store_true")

    up = sub.add_parser("upload", help="Subir imagen/vídeo/audio local y obtener una URL pública")
    up.add_argument("files", nargs="+")

    t = sub.add_parser("task", help="Consultar una tarea")
    t.add_argument("task_id")
    t.add_argument("--wait", action="store_true")

    r = sub.add_parser("raw", help="Petición libre: raw POST /ruta '{json}'")
    r.add_argument("method")
    r.add_argument("path")
    r.add_argument("body", nargs="?")

    a = p.parse_args()

    if a.cmd == "models":
        res = request("GET", "/models")
        for m in res.get("data", []):
            print(m.get("id"))
    elif a.cmd == "chat":
        msgs = ([{"role": "system", "content": a.system}] if a.system else []) + [{"role": "user", "content": a.prompt}]
        res = request("POST", "/chat/completions", {"model": a.model, "messages": msgs, "stream": False})
        try:
            print(res["choices"][0]["message"]["content"])
        except (KeyError, IndexError):
            print(json.dumps(res, indent=2, ensure_ascii=False))
    elif a.cmd == "image":
        body = {"model": a.model, "prompt": a.prompt, "size": a.size, "n": a.n}
        if a.image_url:
            body["image_urls"] = a.image_url
        body.update(json.loads(a.extra) if a.extra else {})
        finish_async(request("POST", "/images/generations", body), not a.no_wait, "img")
    elif a.cmd == "video":
        body = {"model": a.model, "prompt": a.prompt, "aspect_ratio": a.aspect_ratio}
        if a.duration:
            body["duration"] = a.duration
        if a.image_url:
            body["image_urls"] = a.image_url
        body.update(json.loads(a.extra) if a.extra else {})
        finish_async(request("POST", "/videos/generations", body), not a.no_wait, "vid")
    elif a.cmd == "upload":
        for f in a.files:
            print(f"{f}\t{upload(f).get('url')}")
    elif a.cmd == "task":
        res = wait_task(a.task_id) if a.wait else request("GET", f"/tasks/{a.task_id}")
        print(json.dumps(res, indent=2, ensure_ascii=False))
        if a.wait:
            for path in download(find_urls(res), f"task_{a.task_id}"):
                print(f"Guardado: {path}")
    elif a.cmd == "raw":
        res = request(a.method.upper(), a.path, json.loads(a.body) if a.body else None)
        print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
