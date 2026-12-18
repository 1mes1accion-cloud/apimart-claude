#!/usr/bin/env python3
"""Órbitas de 180º alrededor de bicis BH con seedance-2.5 (APIMart) y montaje con speed ramping.

Flujo:
  python3 orbitas.py prompt ilynx-dl             # ver el prompt y el cuerpo JSON sin gastar nada
  python3 orbitas.py generar apertura ilynx-dl ilynx-nx      # borradores 480p (baratos)
  python3 orbitas.py montar                       # montaje de prueba con los borradores
  python3 orbitas.py generar apertura ilynx-dl ilynx-nx --final   # 1080p a partir de los borradores
  python3 orbitas.py montar --final               # vídeo definitivo 1080x1920

Claves de clip: "apertura" y el id de cada bici de bicis.json. Con --ref-video se usa además el
vídeo de referencia de cámara y el clip se guarda como "<id>+ref".
"""
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, RAIZ)
import apimart  # noqa: E402
import logos  # noqa: E402

SALIDA = os.path.join(RAIZ, "outputs", "bh-orbitas")
ESTADO = os.path.join(SALIDA, "estado.json")
URL_VALIDEZ = 2.5 * 86400  # las subidas gratuitas duran 3 días


def cargar(path, defecto):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return defecto


def guardar_estado(estado):
    os.makedirs(SALIDA, exist_ok=True)
    with open(ESTADO, "w") as f:
        json.dump(estado, f, indent=2, ensure_ascii=False)


def config():
    return cargar(os.path.join(AQUI, "bicis.json"), None)


def bici(cfg, bid):
    for b in cfg["bicis"]:
        if b["id"] == bid:
            return b
    sys.exit(f"No existe la bici '{bid}' en bicis.json")


def url_publica(estado, ruta_rel, subir=True):
    """Sube el archivo (si no está subido o la URL va a caducar) y devuelve su URL pública."""
    ruta = ruta_rel if os.path.isabs(ruta_rel) else os.path.join(AQUI, ruta_rel)
    if not os.path.exists(ruta):
        ruta = os.path.join(RAIZ, ruta_rel)
    cache = estado.setdefault("urls", {}).get(ruta_rel)
    if cache and time.time() - cache["ts"] < URL_VALIDEZ:
        return cache["url"]
    if not subir:
        return f"<{ruta_rel}>"
    url = apimart.upload(ruta).get("url")
    if not url:
        sys.exit(f"No se pudo subir {ruta}")
    estado["urls"][ruta_rel] = {"url": url, "ts": time.time()}
    guardar_estado(estado)
    return url


def construir(cfg, clave, estado, subir=True):
    """Devuelve (prompt, cuerpo) para un clip."""
    com = cfg["comun"]
    con_ref = clave.endswith("+ref")
    bid = clave[:-4] if con_ref else clave
    if bid == "apertura":
        ap = cfg["apertura"]
        b = bici(cfg, ap["bici"])
        plantilla = open(os.path.join(AQUI, "plantillas", "apertura.txt")).read()
        prompt = plantilla.format(bike_name=b["nombre"], bike_description=b["descripcion"],
                                  location=b["localizacion"], light=b["luz"], duration=ap["duracion"])
        cuerpo = {
            "model": com["modelo"], "prompt": prompt, "duration": ap["duracion"],
            "size": "adaptive",  # obligatorio con first_frame; se recorta a 9:16 en el montaje
            "image_with_roles": [{"url": url_publica(estado, ap["foto"], subir), "role": "first_frame"}],
            "generate_audio": com["audio"],
        }
        return prompt, cuerpo

    b = bici(cfg, bid)
    fotos = b["fotos"]
    refs = ", ".join(f"@图片{i}" for i in range(1, len(fotos) + 1))
    usar_ref = con_ref or com.get("usar_video_ref")
    linea_video = ("@视频1 is a CAMERA-MOVEMENT reference only: copy its low, wide-angle orbit around the "
                   "subject and nothing else; ignore its person, clothes, street and buildings.\n") if usar_ref else ""
    dur = b.get("duracion", com["duracion"])
    plantilla = open(os.path.join(AQUI, "plantillas", "orbita.txt")).read()
    prompt = plantilla.format(image_refs=refs, bike_name=b["nombre"], video_ref_line=linea_video,
                              bike_description=b["descripcion"], location=b["localizacion"],
                              position=b.get("posicion", "on its own in the middle of the trail"),
                              duration=dur, mid=f"{dur / 2:g}", hero_ref="@图片1", light=b["luz"])
    cuerpo = {
        "model": com["modelo"], "prompt": prompt, "duration": dur, "size": com["aspecto"],
        "image_urls": [url_publica(estado, f, subir) for f in fotos],
        "generate_audio": com["audio"], "omni_reference_task_type": "reference",
    }
    if usar_ref:
        cuerpo["video_urls"] = [url_publica(estado, com["video_ref"], subir)]
    return prompt, cuerpo


def task_id_de(res):
    return apimart.find_key(res, {"task_id"}) or apimart.find_key(res, {"id"})


def enviar(cuerpo):
    try:
        return task_id_de(apimart.request("POST", "/videos/generations", cuerpo)), None
    except SystemExit as e:  # apimart.request sale con el mensaje de error HTTP
        return None, str(e)


def cmd_prompt(a):
    cfg, estado = config(), cargar(ESTADO, {})
    prompt, cuerpo = construir(cfg, a.clave, estado, subir=False)
    print(prompt)
    print("\n----- cuerpo JSON (POST /v1/videos/generations) -----")
    print(json.dumps(dict(cuerpo, prompt="<prompt de arriba>", draft=True), indent=2, ensure_ascii=False))


def cmd_generar(a):
    cfg, estado = config(), cargar(ESTADO, {})
    tareas = estado.setdefault("tareas", {})
    calidad = "final" if a.final else "borrador"
    claves = [c + "+ref" if a.ref_video and c != "apertura" else c for c in a.claves]
    for clave in claves:
        nombre = f"{clave}_{calidad}"
        if a.final:
            borr = tareas.get(f"{clave}_borrador")
            if not borr or borr.get("estado") != "completed":
                print(f"[{nombre}] falta un borrador completado; genera antes el borrador", file=sys.stderr)
                continue
            cuerpo = {"model": cfg["comun"]["modelo"], "draft_task_id": borr["task_id"],
                      "resolution": a.resolucion, "watermark": False}
        else:
            _, cuerpo = construir(cfg, clave, estado)
            cuerpo.update({"draft": True, "resolution": "480p"})
            if a.seed is not None:
                cuerpo["seed"] = a.seed
        tid, err = enviar(cuerpo)
        if not tid:
            print(f"[{nombre}] rechazado: {err}", file=sys.stderr)
            continue
        print(f"[{nombre}] enviado: {tid}")
        tareas[nombre] = {"task_id": tid, "estado": "pending", "enviado": time.time()}
        guardar_estado(estado)
    if not a.no_wait:
        esperar(estado)


def esperar(estado, intervalo=10, limite=1800):
    tareas = estado.get("tareas", {})
    os.makedirs(os.path.join(SALIDA, "clips"), exist_ok=True)
    inicio = time.time()
    while True:
        pendientes = [n for n, t in tareas.items() if t["estado"] not in ("completed", "failed", "error")]
        if not pendientes:
            break
        for n in pendientes:
            t = tareas[n]
            try:
                res = apimart.request("GET", f"/tasks/{t['task_id']}")
            except SystemExit as e:
                print(f"[{n}] error al consultar: {e}", file=sys.stderr)
                continue
            st = str(apimart.find_key(res, {"status"}) or "").lower()
            if st in ("completed", "succeeded", "success"):
                urls = [u for u in apimart.find_urls(res) if ".mp4" in u or ".mov" in u]
                destino = os.path.join(SALIDA, "clips", f"{n}.mp4")
                try:
                    apimart.urllib.request.urlretrieve(urls[0], destino)
                    t.update(estado="completed", archivo=destino, url=urls[0])
                    print(f"[{n}] listo -> {destino} ({int(time.time() - t['enviado'])} s)")
                except Exception as e:  # noqa: BLE001
                    print(f"[{n}] completado pero no se pudo descargar: {e}", file=sys.stderr)
            elif st in ("failed", "error", "cancelled"):
                t.update(estado="failed", error=json.dumps(res, ensure_ascii=False)[:800])
                print(f"[{n}] FALLÓ: {t['error']}", file=sys.stderr)
            guardar_estado(estado)
        if time.time() - inicio > limite:
            print("Tiempo agotado; vuelve a lanzar: orbitas.py esperar", file=sys.stderr)
            break
        time.sleep(intervalo)


def cmd_esperar(_a):
    esperar(cargar(ESTADO, {}))


# ---------------------------------------------------------------- montaje

def duracion(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def expr_rampa(curva, dur, centro=0.5):
    """Expresión de setpts para una curva de velocidad [[fracción_origen, velocidad], ...].

    Entre nodos la velocidad varía linealmente con el tiempo de origen; el tiempo de salida es la
    integral de 1/velocidad. `centro` desplaza el punto 0.5 de la curva (el plano de perfil)."""
    def remap(x):
        return x * centro / 0.5 if x <= 0.5 else centro + (x - 0.5) * (1 - centro) / 0.5
    nodos = [(remap(x) * dur, s) for x, s in curva]
    tramos, acumulado = [], 0.0
    for (t0, s0), (t1, s1) in zip(nodos, nodos[1:]):
        k = (s1 - s0) / (t1 - t0) if t1 > t0 else 0.0
        if abs(k) < 1e-9:
            e = f"{acumulado:.6f}+(T-{t0:.6f})/{s0:.6f}"
            acumulado += (t1 - t0) / s0
        else:
            e = f"{acumulado:.6f}+log(({s0:.6f}+({k:.6f})*(T-{t0:.6f}))/{s0:.6f})/({k:.6f})"
            acumulado += math.log(s1 / s0) / k
        tramos.append((t1, e))
    expr = tramos[-1][1]
    for t1, e in reversed(tramos[:-1]):
        expr = f"if(lt(T,{t1:.6f}),{e},{expr})"
    return f"({expr})/TB", acumulado


def mapa_origen(curva, dur, centro=0.5, n=4000):
    """Función t_salida -> fracción del clip generado, inversa de la rampa de expr_rampa."""
    def remap(x):
        return x * centro / 0.5 if x <= 0.5 else centro + (x - 0.5) * (1 - centro) / 0.5
    xs = [remap(x) * dur for x, _ in curva]
    vs = [v for _, v in curva]
    T = [dur * i / n for i in range(n + 1)]
    salida = [0.0]
    for a, b in zip(T, T[1:]):
        v = sum(_interp(t, xs, vs) for t in (a, (a + b) / 2, b)) / 3
        salida.append(salida[-1] + (b - a) / v)
    return lambda t: _interp(t, salida, T) / dur


def _interp(x, xs, ys):
    if x <= xs[0]:
        return ys[0]
    for (x0, y0), (x1, y1) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0) if x1 > x0 else y1
    return ys[-1]


def codificar(entrada_args, vf, destino):
    cmd = ["ffmpeg", "-v", "error", "-y", *entrada_args, "-an", "-vf", vf, "-r", "30",
           "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", destino]
    subprocess.run(cmd, check=True)


def cmd_montar(a):
    cfg, estado = config(), cargar(ESTADO, {})
    calidad = "final" if a.final else "borrador"
    W, H = (1080, 1920) if a.final else (540, 960)
    encuadre = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"
    tareas = estado.get("tareas", {})
    orden = a.orden or cfg["comun"].get("orden_montaje") or ([] if cfg.get("apertura", {}).get("omitir") else ["apertura"]) + [b["id"] for b in cfg["bicis"]]
    tmp = tempfile.mkdtemp(prefix="montaje_", dir=SALIDA)
    piezas = []
    for clave in orden:
        t = tareas.get(f"{clave}_{calidad}")
        if not t or t.get("estado") != "completed":
            print(f"Aviso: no hay clip {calidad} de '{clave}', se omite", file=sys.stderr)
            continue
        src = t["archivo"]
        dur = duracion(src)
        if clave == "apertura":
            ap = cfg["apertura"]
            foto = os.path.join(AQUI, ap["foto"])
            p = os.path.join(tmp, f"{len(piezas):02d}_foto.mp4")
            codificar(["-loop", "1", "-t", str(ap["congelado"]), "-i", foto], f"{encuadre},fps=30", p)
            piezas.append(p)
            curva, centro = ap["curva"], 0.5
        else:
            b = bici(cfg, clave.replace("+ref", ""))
            curva = b.get("curva", cfg["comun"]["curva_orbita"])
            centro = b.get("centro", 0.5)
        setpts, dur_salida = expr_rampa(curva, dur, centro)
        vf = (f"minterpolate=fps=60:mi_mode=mci,setpts='{setpts}',fps=120,tmix=frames=4,"
              f"{encuadre},fps=30")
        p = os.path.join(tmp, f"{len(piezas):02d}_{clave}.mp4")
        codificar(["-i", src], vf, p)
        print(f"{clave}: {dur:.2f} s generados -> {dur_salida:.2f} s con rampa")
        if clave != "apertura" and b.get("logo") and not a.sin_logos:
            conf = dict(b["logo"], centro=centro)
            con_logo = p.replace(".mp4", "_logo.mp4")
            logos.logo_en_pieza(p, con_logo, W, H, 30, os.path.join(AQUI, conf["archivo"]), conf,
                                mapa_origen(curva, dur, centro), final=a.final)
            p = con_logo
        piezas.append(p)
    if not piezas:
        sys.exit("No hay clips que montar")
    fin = cfg["comun"].get("cierre")
    if fin and not a.sin_logos:
        p = os.path.join(tmp, f"{len(piezas):02d}_cierre.mp4")
        logos.cierre(p, W, H, 30, os.path.join(AQUI, fin["archivo"]), dur=fin.get("duracion", 3.2),
                     ancho=fin.get("ancho", 0.52), final=a.final)
        print(f"cierre: pantalla negra + {fin['archivo']} ({fin.get('duracion', 3.2)} s)")
        piezas.append(p)
    lista = os.path.join(tmp, "lista.txt")
    with open(lista, "w") as f:
        f.writelines(f"file '{p}'\n" for p in piezas)
    destino = a.salida or os.path.join(SALIDA, f"bh_orbitas_{calidad}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista,
                    "-c", "copy", "-movflags", "+faststart", destino], check=True)
    print(f"Vídeo montado: {destino} ({duracion(destino):.2f} s, {W}x{H})")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("prompt", help="Mostrar el prompt y el cuerpo JSON de un clip (no gasta)")
    pr.add_argument("clave")
    g = sub.add_parser("generar", help="Generar clips (borrador 480p por defecto)")
    g.add_argument("claves", nargs="+")
    g.add_argument("--final", action="store_true", help="1080p/4k a partir del borrador ya generado")
    g.add_argument("--resolucion", default="1080p", choices=["1080p", "4k"])
    g.add_argument("--ref-video", action="store_true", help="Añadir el vídeo de referencia de cámara")
    g.add_argument("--seed", type=int)
    g.add_argument("--no-wait", action="store_true")
    sub.add_parser("esperar", help="Esperar y descargar las tareas pendientes")
    m = sub.add_parser("montar", help="Montar los clips con speed ramping")
    m.add_argument("--final", action="store_true")
    m.add_argument("--orden", nargs="+", help="Claves en orden; por defecto apertura + bicis.json")
    m.add_argument("--salida")
    m.add_argument("--sin-logos", action="store_true", help="Montar sin logos ni cierre de marca")
    a = p.parse_args()
    {"prompt": cmd_prompt, "generar": cmd_generar, "esperar": cmd_esperar, "montar": cmd_montar}[a.cmd](a)


if __name__ == "__main__":
    main()
