"""Sube un episodio y sus Shorts a YouTube, siempre como privados. Solo biblioteca estándar.

  python3 timos/subir.py 01 --ver        enseña lo que se subiría, sin conectar
  python3 timos/subir.py 01              sube lo que falte y pone la miniatura

Los datos salen de episodios/NN-publicacion.md. El permiso (scope youtube.upload) lo inyecta el proxy de la
sesión; en local se lee de YT_TOKEN. Nunca se escribe en archivos. Lo ya subido se apunta en outputs/subidas-NN.json."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

CANAL = "UCFoL-5OB4S3OnviOH7FfJdA"      # Historia de un Timo
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = os.environ.get("YT_API", "https://youtube.googleapis.com")
TROZO = 8 << 20                         # múltiplo de 256 KiB, como pide la API


class SinRedireccion(urllib.request.HTTPRedirectHandler):       # el 308 de Google significa «sigue enviando»
    def redirect_request(self, *a): return None


ABRE = urllib.request.build_opener(SinRedireccion).open


def pide(metodo, url, datos=None, **cab):
    """Devuelve (código, cabeceras, texto). Los 4xx y 5xx no lanzan excepción."""
    c = {"Authorization": "Bearer " + os.environ.get("YT_TOKEN", "lo-pone-el-proxy"), **{k.replace("_", "-"): v for k, v in cab.items()}}
    try:
        with ABRE(urllib.request.Request(url, data=datos, method=metodo, headers=c), timeout=180) as r: return r.status, r.headers, r.read().decode()
    except urllib.error.HTTPError as e: return e.code, e.headers, e.read().decode(errors="replace")


def falla(que, cod, txt):
    try: e = json.loads(txt)["error"]; txt = f"{e.get('message')} ({', '.join(x.get('reason', '') for x in e.get('errors', []))})"
    except (ValueError, KeyError, TypeError): txt = txt[:400]
    sys.exit(f"{que}: HTTP {cod}. {txt}")


def sube(ruta, titulo, descripcion, etiquetas):
    n = os.path.getsize(ruta)
    cuerpo = {"snippet": {"title": titulo, "description": descripcion, "tags": etiquetas, "categoryId": "27", "defaultLanguage": "es", "defaultAudioLanguage": "es"},
              "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}}
    cod, cab, txt = pide("POST", f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json.dumps(cuerpo).encode(),
                         Content_Type="application/json; charset=UTF-8", X_Upload_Content_Type="video/mp4", X_Upload_Content_Length=str(n))
    if cod != 200 or not cab.get("Location"): falla("No se pudo iniciar la subida", cod, txt)
    p = urllib.parse.urlsplit(cab["Location"]); url = API + p.path + "?" + p.query      # mismo host: es el que lleva el permiso
    a, fallos = 0, 0
    with open(ruta, "rb") as f:
        while True:
            f.seek(a); b = f.read(TROZO)
            try: cod, cab, txt = pide("PUT", url, b, Content_Type="video/mp4", Content_Range=f"bytes {a}-{a + len(b) - 1}/{n}" if b else f"bytes */{n}")
            except OSError as e: cod, txt = 599, str(e)
            if cod in (200, 201): return json.loads(txt)
            if cod == 308: a = siguiente(cab); fallos = 0; print(f"  {100 * a // n} %", flush=True); continue
            fallos += 1
            if cod < 500 or fallos > 6: falla("Se cortó la subida", cod, txt)
            time.sleep(2 ** fallos)
            try: cod, cab, txt = pide("PUT", url, b"", Content_Range=f"bytes */{n}")     # ¿hasta dónde llegó?
            except OSError: continue
            if cod in (200, 201): return json.loads(txt)
            if cod == 308: a = siguiente(cab)


def siguiente(cab): return int(cab["Range"].split("-")[1]) + 1 if cab.get("Range") else 0


def lee(ep):
    s = open(f"{RAIZ}/timos/episodios/{ep}-publicacion.md", encoding="utf-8").read()
    uno = lambda r: re.search(r, s, re.S | re.M).group(1).strip()
    et = [x.strip() for x in uno(r"^- \*\*Etiquetas:\*\* ([^\n]+)").split(",")]
    largo = dict(ruta=uno(r"^- \*\*Archivo:\*\* `([^`]+)`"), titulo=uno(r"^- \*\*Título:\*\* ([^\n]+)"), descripcion=uno(r"^### Descripción\n```\n(.*?)\n```"), etiquetas=et,
                 mini=f"timos/episodios/{uno(r'^- [*][*]Miniatura:[*][*] `([^`]+)`')}")
    cortos = [dict(ruta=r, titulo=t.strip(), descripcion=d.strip(), etiquetas=et, mini=None) for r, t, d in re.findall(r"^\| \d+ \| `([^`]+)` \| ([^|]+) \| ([^|]+) \|$", s, re.M)]
    for v in [largo] + cortos:
        assert len(v["titulo"]) <= 100 and len(v["descripcion"]) <= 5000 and not re.search("[<>]", v["titulo"] + v["descripcion"]), v["titulo"]
        for k in filter(None, (v["ruta"], v["mini"])): assert os.path.isfile(f"{RAIZ}/{k}"), k
    assert not largo["mini"] or os.path.getsize(f"{RAIZ}/{largo['mini']}") < 2 << 20
    return cortos[:1] + [largo] + cortos[1:]        # primero un Short: pesa poco y confirma que el canal es el bueno


def main(ep, ver=False):
    nota = os.environ.get("YT_NOTA", f"{RAIZ}/outputs/subidas-{ep}.json"); hecho = json.load(open(nota)) if os.path.exists(nota) else {}
    guarda = lambda: json.dump(hecho, open(nota, "w"), ensure_ascii=False, indent=1)
    for v in lee(ep):
        k = v["ruta"]; print(f"{k} · {os.path.getsize(f'{RAIZ}/{k}') / 1e6:.1f} MB · {v['titulo']}", flush=True)
        if ver: print(v["descripcion"], "\n  etiquetas:", ", ".join(v["etiquetas"]), "\n  miniatura:", v["mini"], "\n"); continue
        if k not in hecho:
            r = sube(f"{RAIZ}/{k}", v["titulo"], v["descripcion"], v["etiquetas"]); hecho[k] = {"id": r["id"], "canal": r["snippet"]["channelId"], "privacidad": r["status"]["privacyStatus"]}; guarda()
        h = hecho[k]; print(f"  https://youtu.be/{h['id']} · {h['privacidad']}", flush=True)
        if h["canal"] != CANAL: sys.exit(f"Este vídeo ha ido a otro canal ({h['canal']}). No subo nada más: hay que borrarlo y repetir el permiso con el canal correcto.")
        if h["privacidad"] != "private": sys.exit("YouTube no lo ha dejado como privado. No subo nada más.")
        if v["mini"] and not h.get("mini"):
            cod, _, txt = pide("POST", f"{API}/upload/youtube/v3/thumbnails/set?uploadType=media&videoId={h['id']}", open(f"{RAIZ}/{v['mini']}", "rb").read(), Content_Type="image/png")
            if cod == 200: h["mini"] = True; guarda(); print("  miniatura puesta")
            else: print(f"  la miniatura no ha entrado (HTTP {cod}): {txt[:300]}")


if __name__ == "__main__": main(sys.argv[1], "--ver" in sys.argv)
