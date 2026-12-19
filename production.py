"""Run inside Blender via runpy. No edit occurs at import."""
from pathlib import Path
import math
import runpy
import bpy
from mathutils import Vector

plans = runpy.run_path(str(Path(__file__).with_name("plan.py")))


def inventory():
    s = bpy.context.scene
    return dict(scene=s.name, file=bpy.data.filepath, fps=s.render.fps/s.render.fps_base,
                camera=s.camera.name if s.camera else None,
                objects={o.name:o.type for o in s.objects},
                actions={a.name:list(a.frame_range) for a in bpy.data.actions},
                strips=[b.name for b in s.sequence_editor.strips_all] if s.sequence_editor else [])


def setup(plan_path, audio=None, origin=None, vertical=False):
    """Place cue markers and optionally a fresh untrimmed VO in a working copy."""
    p = plans["read"](plan_path)
    if p["timing"] != "verified":
        raise ValueError("Verify VO timing first")
    s = bpy.context.scene
    fps = s.render.fps/s.render.fps_base
    if origin is None:
        origin = s.frame_start
    frames = [origin+math.floor(b["start"]*fps+.5) for b in p["beats"]]
    end = origin+math.ceil(p["duration"]*fps)-1
    if len(set(frames)) != len(frames) or frames[-1] > end:
        raise ValueError("Beats shorter than scene frame resolution")
    if audio:
        path = Path(audio).resolve(strict=True)
        ed = s.sequence_editor_create()
        sounds = [q for q in ed.strips_all if q.type=="SOUND"]
        matches = [q for q in sounds if Path(bpy.path.abspath(q.sound.filepath)).resolve()==path]
        if sounds and (len(matches)!=1 or matches[0].frame_final_start != origin or
                       matches[0].name != "VO Director track"):
            raise ValueError("Inspect existing sound strips. Reuse and pass audio=None.")
        if not sounds:
            channel = max((q.channel for q in ed.strips_all), default=0)+1
            ed.strips.new_sound("VO Director track", str(path), channel, origin)
    if vertical:
        r = s.render
        r.resolution_x, r.resolution_y, r.resolution_percentage = 1080,1920,100
        r.pixel_aspect_x = r.pixel_aspect_y = 1
        s.frame_start, s.frame_end = origin, end
    for i, (b,f) in enumerate(zip(p["beats"],frames),1):
        label = f"VO Director {i:03d}"
        marker = s.timeline_markers.get(label)
        if marker is None:
            marker = s.timeline_markers.new(label, frame=f)
        marker.frame = f
    return dict(starts=frames, end=end, fps=fps)


def camera(keys, activate=False):
    """New continuous camera. Keys are (frame, world position, world target, mm)."""
    s = bpy.context.scene
    if len(keys)<2 or any(a[0]>=b[0] for a,b in zip(keys,keys[1:])):
        raise ValueError("Provide ordered camera keys")
    for _,pos,aim,lens in keys:
        if (Vector(aim)-Vector(pos)).length<.001 or not 1<=lens<=5000:
            raise ValueError("Invalid camera key")
    data = bpy.data.cameras.new("VO Director lens")
    cam = bpy.data.objects.new("VO Director camera",data)
    s.collection.objects.link(cam)
    cam.rotation_mode = "QUATERNION"
    last = None
    for f,pos,aim,lens in keys:
        q = (Vector(aim)-Vector(pos)).to_track_quat("-Z","Y")
        if last is not None and last.dot(q)<0:
            q.negate()
        last = q
        cam.location = pos
        cam.rotation_quaternion = q
        data.lens = lens
        cam.keyframe_insert(data_path="location",frame=f)
        cam.keyframe_insert(data_path="rotation_quaternion",frame=f)
        data.keyframe_insert(data_path="lens",frame=f)
    if activate:
        s.camera = cam
    s.frame_set(s.frame_current, subframe=s.frame_subframe)
    return cam
