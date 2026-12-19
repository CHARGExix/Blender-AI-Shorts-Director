"""Load with runpy.run_path inside Blender. No work happens on import."""
import math
import random
import bpy
import numpy as np
from mathutils import Vector


def cues(seconds, origin=1, source_in=0.0, speed=1.0, mark=False):
    """Map label -> source seconds to timeline frames. Optional owned markers."""
    scene = bpy.context.scene
    fps = scene.render.fps / scene.render.fps_base
    if speed <= 0:
        raise ValueError("Use positive playback speed")
    frames = {label: origin + math.floor((t-source_in)*fps/speed + .5)
              for label, t in seconds.items()}
    if mark:
        for label, frame in frames.items():
            name = "VO | " + label
            marker = scene.timeline_markers.get(name)
            if marker is None:
                marker = scene.timeline_markers.new(name, frame=frame)
            marker.frame = frame
    return frames


def fit(box, guide=(.10, .24, .88, .87), pad=.015):
    """Relative focal multiplier and normalized screen translation after zoom."""
    x, y, X, Y = box
    l, b, r, t = guide
    if min(X-x, Y-y, r-l-2*pad, t-b-2*pad) <= 0:
        raise ValueError("Check bounds and guide")
    z = min((r-l-2*pad)/(X-x), (t-b-2*pad)/(Y-y))
    return (z, (l+r)/2-.5-z*((x+X)/2-.5), t-pad-.5-z*(Y-.5))


def audit(names, frames, grid=5):
    """Evaluated geometry bounds plus first visible hits. Run on the main thread."""
    scene = bpy.context.scene
    before = scene.frame_current, scene.frame_subframe
    objects = [scene.objects[n] for n in names]
    if not objects or grid < 1 or grid % 2 == 0:
        raise ValueError("Supply mesh/curve names and a positive odd grid size")
    rows = {}
    try:
        for f in frames:
            scene.frame_set(f)
            dg = bpy.context.evaluated_depsgraph_get()
            cam = scene.camera.evaluated_get(dg)
            if cam.data.type != 'PERSP':
                raise ValueError("Perspective camera required")
            r = scene.render
            P = cam.calc_matrix_camera(dg, x=r.resolution_x, y=r.resolution_y,
                                       scale_x=r.pixel_aspect_x, scale_y=r.pixel_aspect_y)
            world = cam.matrix_world.normalized()
            projected, clipped = [], []
            for src in objects:
                if src.hide_render or not src.visible_get():
                    continue
                obj = src.evaluated_get(dg)
                mesh = obj.to_mesh()
                try:
                    if not mesh or not mesh.vertices:
                        continue
                    v = np.empty(len(mesh.vertices)*3, dtype=np.float32)
                    mesh.vertices.foreach_get("co", v)
                    M = np.array(P @ world.inverted() @ obj.matrix_world)
                    a = v.reshape(-1, 3) @ M[:, :3].T + M[:, 3]
                    ok = (a[:, 3] > cam.data.clip_start) & (a[:, 3] < cam.data.clip_end)
                    if not ok.all():
                        clipped.append(src.name)
                    if ok.any():
                        projected.append(.5 + .5*a[ok, :2]/a[ok, 3:4])
                finally:
                    obj.to_mesh_clear()
            box = None
            if projected:
                xy = np.vstack(projected)
                box = np.r_[xy.min(0), xy.max(0)].round(5).tolist()
            hits = {}
            inverse = P.inverted()
            for i in range(grid):
                for j in range(grid):
                    p = inverse @ Vector(((2*i+1)/grid-1, (2*j+1)/grid-1, -1, 1))
                    near = p.xyz / p.w
                    direction = world.to_3x3() @ near.normalized()
                    limit = near.length*(cam.data.clip_end/cam.data.clip_start-1)
                    hit, _, _, _, obj, _ = scene.ray_cast(
                        dg, world @ near, direction, distance=limit)
                    name = obj.name if hit else "(empty)"
                    hits[name] = hits.get(name, 0)+1
                    if i == j == grid//2:
                        center = name
            rows[f] = dict(box=box, clipped=clipped, center=center, hits=hits)
    finally:
        scene.frame_set(before[0], subframe=before[1])
    return rows


def arc(start, end, first, last, lift):
    """Ballistic samples with lift above the chord at its midpoint."""
    if last <= first or lift < 0:
        raise ValueError("Check flight interval and lift")
    for f in range(first, last+1):
        u = (f-first)/(last-first)
        yield f, Vector(start).lerp(Vector(end), u) + Vector((0, 0, 4*lift*u*(1-u)))


def grow(root, first, full, hold, gone, scale=(1, 1, 1)):
    """Key a fresh local effect pivot only. Times are absolute frames."""
    if not first < full <= hold < gone:
        raise ValueError("Check growth timing")
    for f, amount in [(first, 0), (full, 1), (hold, 1), (gone, 0)]:
        root.scale = Vector(scale)*amount
        root.keyframe_insert(data_path="scale", frame=f)


def sparks(collection, material, point, frame, count=18, size=1., seed=7):
    """Create a small one-shot burst. Unit scale assumes meters. Call once per burst."""
    rng = random.Random(seed)
    r = bpy.context.scene.render
    fps = r.fps/r.fps_base
    mesh = bpy.data.meshes.new("VO | Spark")
    mesh.from_pydata([(0,0,-1),(.028,0,0),(-.014,.024,0),(-.014,-.024,0),(0,0,.15)],
                     [], [(a,j,j%3+1) if a else (a,j%3+1,j)
                          for a in (0,4) for j in (1,2,3)])
    mesh.materials.append(material)
    names = []
    for _ in range(count):
        obj = bpy.data.objects.new("VO | Glint", mesh)
        collection.objects.link(obj)
        names.append(obj.name)
        velocity = Vector((rng.uniform(-2,2), rng.uniform(-2,2), rng.uniform(-1,3)))
        start = frame + rng.randrange(max(1, round(fps*.05)))
        life = max(4, round(fps*rng.uniform(.12,.25)))
        obj.rotation_mode = 'QUATERNION'
        length = size*rng.uniform(.025,.075)
        for j in (0, 1, life//2, life):
            t = j/fps
            obj.location = Vector(point)+size*(velocity*t+Vector((0,0,-4.905*t*t)))
            obj.rotation_quaternion = (velocity+Vector((0,0,-9.81*t))).to_track_quat('Z','Y')
            obj.scale = (length*(1-j/life) if j else 0,)*3
            for k in ('location','rotation_quaternion','scale'):
                obj.keyframe_insert(data_path=k, frame=start+j)
    return names
