---
name: blender-vo-director
description: Direct narrated Blender character shorts using existing rigs and voice-over. Use for Blender MCP connection checks, contact timing, detachable parts, reversible skeletal growth, slow-motion sparks, masked dialogue, continuous vertical cameras, guide matching and occlusion fixes. Supports shot planning when no scene is available.
---

# Blender VO Director

Work from the user's scene, audio, framing guide and motion reference. Match the requested shot. Apply these defaults for a narrated vertical short unless the brief says otherwise.

## Establish the scene

1. Use the host's Blender integration, a trusted local Blender Python session, or an authorized working copy in background mode. If a connection fails, follow [connection and recovery](references/connection.md). A planning question needs no scene edits.
2. Confirm the file, scene, active camera, playback state, frame range, FPS divided by FPS base, pixel aspect, resolution, VO offset and retiming. Identify rigs, mesh children, constraints, shared actions, existing visibility curves, camera markers and focus drivers. Verify which objects actually render. Do not infer the target from a file name alone.
3. Preserve a recoverable version before changes. Keep original actions, NLA timing, shape keys and parents intact. Use independent effect roots, evaluated copies, additive controls or copied actions with matching slots. Work in one small batch at a time, especially after a crash. Never run competing edits against the same Blender process.

## Direct the beats

- Listen to the supplied track. Scrub short windows around the words, breaths and punchline. Read sequence strip trims and speed. Use [the toolkit](references/toolkit.md) for cue conversion. When audio is unavailable, label estimates and avoid claiming sync.
- Make a short cue sheet with source seconds, scene frame, actor, action, camera target and completion deadline. Honor explicit contact frames. Inspect actual blade or prop contact on the evaluated rig. Keep both times if the narration describes an action already underway.
- If asked which base animation to import, specify body acting, stance, prop grip, contact side, recovery or fall, eyeline, root motion, rig compatibility and required duration. Leave detachable and procedural effects for separate layers.
- For stylized separation, flight, regrowth, slow motion, sparks and comedy acting use [effect recipes](references/effects.md). Fit the sequence to the supplied assets. Finish each effect before the next narrative beat when requested.

## Frame, validate and deliver

- Follow [camera and visibility](references/camera.md) for every shot change. Preserve continuous motion when requested. Fill the user's actual guide with the active subject and protect captions. A centered ray alone cannot measure headroom.
- Inspect low-cost previews at transitions and extremes. Audit the affected range and neighboring frames. Check the original animation at unchanged landmarks, attachment continuity, contacts, ground clearance, timing, unwanted blockers, camera switches and disappearing meshes.
- Save only the intended edit to the agreed file or a clearly named version. Confirm the save result and backup. Report changed ranges, assumptions, checks and remaining limitations. Distinguish geometric checks, viewport checks and final renders.

The Python helpers implement timing, projection, ray sampling, trajectories, growth keys and spark generation. Rig mapping, mesh separation, acting and camera key placement require scene-specific agent decisions.
