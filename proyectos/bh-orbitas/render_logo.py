"""Render de un logo inflado en 3D con Blender (Cycles), visto desde una cámara en órbita.

Se ejecuta con un Python que tenga el módulo `bpy` (pip install bpy scipy, Python 3.13):
    python render_logo.py trabajo.json

trabajo.json:
  mascara   .npy con la silueta del logo (float 0..1), ya recortada
  color     "blanco" | "negro"
  lugar     "arriba" (la cámara lo ve desde abajo) | "abajo" | "centro"
  angulos   ángulo de órbita de cada fotograma: 0 = de frente a la bici (logo de canto),
            90 = perfil (logo de cara), 180 = trasera (logo de canto otra vez)
  ancho_px  ancho del logo en pantalla cuando se ve de cara
  salida    carpeta donde se escriben f0000.png, f0001.png... (RGBA, fondo transparente)
  entorno   imagen de la escena para los reflejos (opcional)
  muestras  muestras de Cycles

El logo es un objeto fijo en el mundo, alineado con la bici: su texto corre de la trasera (izquierda)
a la delantera (derecha) vista desde el lado de transmisión. La cámara gira alrededor igual que en el
clip, así que el logo pasa de canto a de cara y otra vez a de canto, como la bici.
"""
import json
import math
import sys

import bpy
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage, sparse
from scipy.sparse.linalg import spsolve

REJILLA = 1100      # resolución de la malla a lo ancho del logo
DIST = 2.3          # distancia de cámara en anchos de logo (gran angular cercano, como en el clip)
ELEV = 13.0         # grados: la cámara está a la altura del buje


def inflar(mascara, ancho, engordar=0.0):
    """Altura de un logo inflado: sqrt(2u) con ∇²u = -1 dentro y u = 0 en el borde.

    Para un trazo de grosor constante da una sección circular (un tubo), y las zonas anchas se
    abomban como un globo."""
    h0, w0 = mascara.shape
    alto = max(8, int(round(ancho * h0 / w0)))
    m = Image.fromarray((mascara * 255).astype(np.uint8)).resize((ancho, alto), Image.LANCZOS)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255 > 0.5
    if engordar:  # trazos finos: se ensanchan con bordes redondos para que el volumen se note
        r = engordar * ancho
        m = np.pad(m, int(r) + 2)
        m = ndimage.distance_transform_edt(~m) <= r
    m = np.pad(m, 2)
    idx = -np.ones(m.shape, np.int64)
    n = int(m.sum())
    idx[m] = np.arange(n)
    filas, cols = np.nonzero(m)
    r, c, v = [np.arange(n)], [np.arange(n)], [np.full(n, 4.0)]
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        vec = idx[filas + dy, cols + dx]
        ok = vec >= 0
        r.append(np.arange(n)[ok]); c.append(vec[ok]); v.append(-np.ones(ok.sum()))
    A = sparse.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(n, n))
    u = spsolve(A.tocsc(), np.ones(n))
    h = np.zeros(m.shape, np.float32)
    h[m] = np.sqrt(2 * np.maximum(u, 0))
    return m, h


def malla(m, h, nombre):
    """Malla cerrada: cara delantera (+h) y trasera (-h) que se unen en el contorno (h = 0)."""
    Hg, Wg = m.shape
    V = ndimage.binary_dilation(m, np.ones((3, 3), bool))
    nV = int(V.sum())
    fr = -np.ones(m.shape, np.int64); fr[V] = np.arange(nV)
    tr = fr.copy()
    nM = int(m.sum())
    tr[m] = nV + np.arange(nM)
    ys, xs = np.nonzero(V)
    escala = 1.0 / Wg
    x = (xs - Wg / 2) * escala
    z = -(ys - Hg / 2) * escala
    co_f = np.stack([x, -h[ys, xs] * escala, z], 1)
    ym, xm = np.nonzero(m)
    co_t = np.stack([(xm - Wg / 2) * escala, h[ym, xm] * escala, -(ym - Hg / 2) * escala], 1)
    co = np.concatenate([co_f, co_t]).astype(np.float32)
    a, b = V[:-1, :-1] & V[:-1, 1:] & V[1:, 1:] & V[1:, :-1], \
        m[:-1, :-1] | m[:-1, 1:] | m[1:, 1:] | m[1:, :-1]
    cy, cx = np.nonzero(a & b)
    esq = [(cy, cx), (cy + 1, cx), (cy + 1, cx + 1), (cy, cx + 1)]
    caras_f = np.stack([fr[e] for e in esq], 1)
    caras_t = np.stack([tr[e] for e in reversed(esq)], 1)
    caras = np.concatenate([caras_f, caras_t])
    me = bpy.data.meshes.new(nombre)
    me.vertices.add(len(co)); me.vertices.foreach_set("co", co.ravel())
    me.loops.add(caras.size); me.loops.foreach_set("vertex_index", caras.ravel().astype(np.int32))
    me.polygons.add(len(caras))
    me.polygons.foreach_set("loop_start", (np.arange(len(caras)) * 4).astype(np.int32))
    me.update(calc_edges=True)
    me.validate()
    me.shade_smooth()
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob, Hg / Wg


def material(color):
    mat = bpy.data.materials.new("logo")
    mat.use_nodes = True
    p = mat.node_tree.nodes["Principled BSDF"]
    if color == "blanco":
        p.inputs["Base Color"].default_value = (0.62, 0.62, 0.62, 1)
        p.inputs["Roughness"].default_value = 0.3
        p.inputs["Subsurface Weight"].default_value = 0.15
        p.inputs["Subsurface Radius"].default_value = (0.02, 0.02, 0.02)
    else:
        p.inputs["Base Color"].default_value = (0.012, 0.012, 0.013, 1)
        p.inputs["Roughness"].default_value = 0.22
    p.inputs["Coat Weight"].default_value = 1.0
    p.inputs["Coat Roughness"].default_value = 0.04
    return mat


def entorno(scene, ruta, fuerza):
    w = scene.world = bpy.data.worlds.new("mundo")
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes["Background"]
    if ruta:
        tex = nt.nodes.new("ShaderNodeTexEnvironment")
        tex.image = bpy.data.images.load(ruta)
        nt.links.new(tex.outputs["Color"], bg.inputs["Color"])
    else:  # estudio oscuro: el volumen lo dan las luces de área
        bg.inputs["Color"].default_value = (0.02, 0.02, 0.022, 1)
    bg.inputs["Strength"].default_value = fuerza


def luz(nombre, pos, energia, tam):
    li = bpy.data.lights.new(nombre, "AREA")
    li.energy, li.size = energia, tam
    ob = bpy.data.objects.new(nombre, li)
    ob.location = pos
    bpy.context.scene.collection.objects.link(ob)
    c = ob.constraints.new("TRACK_TO"); c.target = bpy.data.objects["logo"]
    return ob


def main(trabajo):
    t = json.load(open(trabajo))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    m, h = inflar(np.load(t["mascara"]), REJILLA, t.get("engordar", 0.0))
    logo, alto_rel = malla(m, h, "logo")
    logo.data.materials.append(material(t["color"]))
    entorno(scene, t.get("entorno"), t.get("fuerza_entorno", 1.0))
    # Luz principal arriba, del lado de la transmisión; recorte por detrás para separar del fondo.
    k = t.get("luces", 1.0)
    luz("clave", (0.9, -1.8, 1.9), 110 * k, 1.4)
    luz("relleno", (-1.6, -1.2, 0.3), 18 * k, 2.0)
    luz("recorte", (-0.6, 1.6, 1.4), 90 * k, 1.0)

    cam_data = bpy.data.cameras.new("cam")
    cam = bpy.data.objects.new("cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    c = cam.constraints.new("TRACK_TO"); c.target = logo
    elev = {"arriba": -ELEV, "abajo": ELEV}.get(t.get("lugar"), 0.0)
    z = DIST * math.tan(math.radians(elev))
    margen = 1.28
    cam_data.sensor_fit = "HORIZONTAL"
    cam_data.angle = 2 * math.atan(0.5 * margen / math.hypot(DIST, z))
    ancho = int(round(t["ancho_px"] * margen))
    alto = int(round(t["ancho_px"] * (alto_rel + 0.32)))
    scene.render.resolution_x, scene.render.resolution_y = ancho + ancho % 2, alto + alto % 2
    scene.render.resolution_percentage = 100

    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    for i, ang in enumerate(t["angulos"]):  # cámara en órbita: 0 = delante (+X), 90 = lado (-Y)
        a = math.radians(ang)
        cam.location = (DIST * math.cos(a), -DIST * math.sin(a), z)
        cam.keyframe_insert("location", frame=i + 1)
    scene.frame_start, scene.frame_end = 1, len(t["angulos"])

    r = scene.render
    r.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = t.get("muestras", 48)
    scene.cycles.use_denoising = True
    r.film_transparent = True
    r.use_motion_blur = t.get("motion_blur", True)
    r.motion_blur_shutter = 0.5
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.exposure = t.get("exposicion", 0.0)
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGBA"
    r.filepath = t["salida"].rstrip("/") + "/f"
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    main(sys.argv[-1])
