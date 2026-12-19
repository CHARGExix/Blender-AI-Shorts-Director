# Using the Blender helpers

Load the trusted script inside Blender Python. Resolve the path on the Blender machine. If a bridge cannot access the skill directory, send the reviewed script through its authorized Python tool. The module needs Blender's bpy, mathutils and NumPy. It has no startup side effects.

```python
import runpy
api = runpy.run_path("/absolute/path/to/blender-vo-director/scripts/director.py")
frames = api["cues"]({"arrival": 2.4, "reaction": 3.1}, origin=1)
# Supply the current scene's exact visible mesh and curve names.
rows = api["audit"](["Helmet", "Visor"], range(60, 91), grid=5)
result = {"frames": frames, "example": rows[78]}
```

- cues maps source seconds to frames. origin is the timeline frame corresponding to source_in seconds. speed is source seconds per playback second. For nonlinear retiming, convert each segment separately. Set mark=True only to create or update markers prefixed VO | . Use unique short labels. This function does not transcribe audio.
- audit returns box in left, bottom, right, top order or None, a list of depth-clipped objects, center hit and a first-hit histogram. It uses the active perspective camera, evaluated meshes and curves common to viewport and render. It assumes full-frame output. Disable border cropping for comparison or map the crop separately. Geometry bounds include hidden surfaces. Rays sample the entire picture, so inspect whether the intended subject was hit. Start with small frame batches. The function restores the frame, but frame-change handlers still run.
- fit(box, guide, pad) returns zoom, dx, dy. Ignore empty or depth-clipped boxes. For an ordinary perspective camera let A be displayed width divided by displayed height including pixel aspect. For vertical sensor fit use sx=A, sy=1. For horizontal fit use sx=1, sy=1/A. AUTO uses vertical when A is less than one. A candidate is lens_new = lens_old * zoom, shift_x_new = zoom * shift_x_old - dx * sx, shift_y_new = zoom * shift_y_old - dy * sy. Re-evaluate after applying. Use the original measurements at each key to prevent cumulative zoom.
- arc(start, end, first, last, lift) yields frame and world position pairs, inclusive. Convert world positions to parent space when needed. This helper does not change objects.
- grow(root, first, full, hold, gone, scale=(1,1,1)) writes four local scale keys to a dedicated effect pivot. Use independent roots for staggered layers.
- sparks(collection, material, point, frame, count=18, size=1, seed=7) creates linked streak geometry and animation in the provided collection. Supply an emission material, world-space impact point and scene units per meter. Adjust the velocity distribution in a working copy to align with the blade. Track returned names to avoid duplicate bursts. After writing animation re-evaluate the scene frame and inspect interpolation.

Use the included test only in a separate factory-startup Blender process. It changes a disposable cube, camera, render settings and timeline.
