# Execute the full production

## Keep one plan across sessions

Write vo-plan.json beside the project's working copy or in the authorized project directory. Keep private paths and the actual recording in that project. Do not modify the installed skill. Start from [a performance example](../examples/jump.json) or [an object example](../examples/zipper.json) and replace the contents. Use stable IDs and the following fields.

- title, duration in seconds, timing ("estimated" or "verified"), assets, beats.
- Each asset needs id, name, kind (model, motion, effect, set, audio), source (bring, present, build, optional) and spec. Motion adds rig (model ID) and seconds. Store matched object/action names and file locations in additional fields when known.
- Each beat needs start, end, cue, action, camera, focus and uses. Use adjacent intervals with shared boundaries from zero to duration. Focus is one asset ID in uses. Include the actor alongside every motion. Record exact contacts, transition intent, effect deadlines and exceptions as extra fields.
- Keep a small project progress note with the latest saved version, current stage, asset mapping and unresolved issues. On resume verify the scene against that note. Refresh mismatched entries instead of repeating completed work.

Run from the skill folder with standard Python. The agent writes the plan from audio. The script checks the structure and generates the request.

```sh
python scripts/plan.py examples/jump.json
```

## Prepare Blender

Use the configured integration or authorized Blender Python. Resolve the installed folder on the machine running Blender. Keep scripts/plan.py beside scripts/production.py. For a remote bridge, transfer the reviewed helper files only to an authorized project folder. If tools are unavailable, prepare the plan and scene-specific script, explain what remains unexecuted and avoid claiming a render.

```python
import runpy
from pathlib import Path
tools = Path(skill_directory) / "scripts"
prod = runpy.run_path(str(tools / "production.py"))
fx = runpy.run_path(str(tools / "director.py"))
result = prod["inventory"]()
```

Inspect inventory before edits. On a verified new project choose 1080×1920 square pixels at 60 fps unless the brief suggests otherwise. Set FPS before adding audio. Preserve established timing in existing scenes. Make a recoverable working version. Ensure external audio, textures and caches resolve. Do not clear the user's scene to start a new short.

```python
# Working copy with no existing audio and approved vertical format.
result = prod["setup"](plan_path, audio=vo_path, origin=1, vertical=True)
```

setup uses the scene FPS and places numbered markers. Vertical mode also sets output dimensions and the frame range. Existing projects default to vertical=False. With an existing VO pass audio=None and align plan seconds with the actual playback start. Inspect trims and nonlinear retiming first. Remove obsolete owned markers if a plan becomes shorter. Check that the sound strip is audible and sequence settings still show the intended camera output. For an existing edit with visual strips, preserve the edit and composite in its intended scene.

## Build the shots

1. Create a dedicated collection for the project with nested sets, performers, effects and controls. Import each supplied model once. Append required objects from native files. Keep linked assets and originals intact. Inspect bounding dimensions, forward axes, unit scale, texture links and rest pose. Fix placement through parent controls when applying transforms would break a rig.
2. Assign or retarget clips using copied actions and correct slots. Match hips, foot plants, wrists and prop contacts. Choose either root movement or a travel control for a displacement, avoiding doubled travel. Blend handles in NLA where useful. Inspect intersections at the exact impact and adjacent frames.
3. Build the scenery from the camera outward. Use simple geometry for distant context and detail where the camera lingers. Assign readable materials. Start with a broad key, soft fill and rim separation where appropriate. Keep the background quieter than the demonstration. Make a quick lighting test.
4. Animate one beat at a time. Block anticipation, trigger, result and hold. Use constraints for attachment, release with preserved world transforms and separately key effects. Apply the [toolkit](toolkit.md) or write task-specific Blender Python. Replace rough placeholders before delivery unless approved.
5. Stage a continuous view. To create a new perspective camera call prod["camera"](keys, activate=True) once. Each key is (frame, world_position_xyz, world_aim_xyz, lens_mm). Supply measured scene coordinates and add in-between keys at turns. It interpolates rotations between keys and does not live-track an actor. Check marker-bound cameras, roll and focus. Adapt the existing rig when requested. Recheck the [guide and visibility](camera.md) after easing.
6. Add short labels or captions if requested. Use actual speech timings and inspect line breaks at phone size. Keep captions away from action and interface areas. Keep the original VO clean. Avoid unrequested music or outside assets.

## Review and finish

- Check every cue against playback with sound. Audit the appropriate active meshes per beat in short sequential batches. Inspect representative viewport frames and a small rendered sample for materials, shadows, transparent layers and motion blur. Repair gaps, occlusions and mistimed effects. Recheck each repair.
- Save a versioned .blend with valid dependencies. Create a low-cost review movie in a separate folder. If a complete video is requested, render the full approved range to a fresh numbered image sequence for resumability. Avoid concurrent writes, unapproved paid render services or overwriting unrelated files.
- Mix down the actual timeline audio over that range to WAV. If FFmpeg is available, encode H.264/AAC using the exact effective frame rate and first frame number. Example for a 60 fps sequence starting at 1, named 000001.png onward, with a synchronized mix. Adapt filenames and rates to the project.

```sh
ffmpeg -n -framerate 60 -start_number 1 -i "frames/%06d.png" -i "mix.wav" -map 0:v:0 -map 1:a:0 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "short.mp4"
```

- Blender's video encoder is an alternative when available. Verify dimensions, frame count, audio stream, intelligibility, start, final word and end hold. Check actual playback. If rendering is interrupted, report the last confirmed frame, saved scene, available preview and precise remaining work. Never present a test render as the completed video.
