#!/usr/bin/env python3
"""Genera mascota/ancla/registro.md a partir de mascota/registro.jsonl."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [json.loads(l) for l in open(os.path.join(HERE, "registro.jsonl")) if l.strip()]
rows.sort(key=lambda r: (r["prompt_id"][:2], r["fecha"]))

out = ["# Registro de generación · anclas de MyMapache", "",
       "Modelo: `seedream-5-0-pro` · `resolution: 2K` · `output_format: png` · `watermark: false`.",
       "`01_master_frente.png` es la candidata 2 (`candidatas/01_master_c2.png`), elegida por el usuario. Los prompts `04b`, `05b` y `07b` son los originales con un único cambio en la frase de la cola. `07_retoque` es una edición del intento 2 de la 07 para dejar la cola con 2 anillos, a petición del usuario.",
       "Las rutas de referencia son relativas a la raíz del repositorio y van en el orden en que se enviaron.", "",
       "| Archivo | Prompt | Referencias | size | task_id | Fecha (UTC) | Coste ($) | Nota |",
       "|---|---|---|---|---|---|---|---|"]
for r in rows:
    out.append(f"| `{r['archivo']}` | {r['prompt_id']} | " + "<br>".join(f"`{x}`" for x in r["referencias"])
               + f" | {r['size']} | `{r['task_id']}` | {r['fecha']} | {r['coste']} | {r['nota']} |")
out += ["", f"**Total: {len(rows)} llamadas, {sum(r['coste'] or 0 for r in rows):.4f} $.**", "", "## Prompts enviados", ""]
for pid in sorted({r["prompt_id"] for r in rows}):
    text = open(os.path.join(HERE, "prompts", f"{pid}.txt")).read().strip()
    out += [f"### {pid}", "", "```text", text, "```", ""]
open(os.path.join(HERE, "ancla", "registro.md"), "w").write("\n".join(out))
print(f"{len(rows)} filas")
