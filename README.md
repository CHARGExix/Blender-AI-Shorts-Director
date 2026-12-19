# Blender AI Shorts Director

**Turn a voice-over and a rigged Blender scene into a tightly framed 9:16 short.**

Blender AI Shorts Director is an installable AI agent skill for narrated 3D explainers. It helps an agent time action to speech, layer effects over your existing animation, and keep the subject in frame through a continuous camera move.

The installed skill name is **`blender-vo-director`**. Its Python helpers have been tested in Blender 5.2 and 5.3.

## Try it on a shot

> Use $blender-vo-director on the open Blender scene. Keep my base animation and the impact at frame 53. Follow the helmet as it flies off, bounces, and settles. Use one continuous camera move. Keep the helmet just below the top of my red guide and leave room for captions. Check frames 70–90 for anyone blocking the lens.

## What you can do

| Goal | How the skill helps |
| --- | --- |
| Sync action to narration | Map spoken cues to frames using scene FPS, audio offset, and playback speed. Compare the spoken beat with the actual prop contact. |
| Preserve a performance | Keep the original rig and fall intact while a separate piece tumbles, bounces, and settles. |
| Build a reveal | Grow a skeleton, trace nerves, add muscle layers, then retract them in reverse order on cue. |
| Show an impact in slow motion | Follow the detail on the original body, time a burst of sparks, and ease back into the shot. |
| Frame a vertical video | Measure the visible subject against a screenshot guide and adjust the lens and framing for captions and interface overlays. |
| Catch blocked frames | Sample what the camera sees across a frame range and identify foreground objects that cross the lens. |

## Installation

You need an agent that can read skill files. To edit a scene, the agent also needs access to Blender Python or a configured Blender MCP bridge. The bridge, character models, and voice-over are supplied separately.

### Codex · all projects

1. Download the ZIP and extract it. If you used GitHub’s **Code → Download ZIP**, rename the extracted folder to `blender-vo-director`.
2. Copy that folder into the skills directory below. Check that `SKILL.md` sits directly inside `blender-vo-director`.
3. Start a new Codex session and invoke `$blender-vo-director`.

| System | Destination folder |
| --- | --- |
| Windows | `%USERPROFILE%\.codex\skills\blender-vo-director\` |
| macOS / Linux | `~/.codex/skills/blender-vo-director/` |

If you set a custom `CODEX_HOME`, use its `skills` directory instead.

### Other agents

For hosts that support Agent Skills, install the folder in the host’s user-level skills directory. For other agents, provide the folder and ask the agent to read [SKILL.md](SKILL.md) and the relevant references. Invocation syntax varies by host.

## First session

1. **Open a working copy** of your scene. Provide the voice-over or a timestamped transcript, plus a screenshot of your framing guide if you have one.
2. **Confirm the connection.** Ask the agent to report the active file, scene, FPS, camera, and current frame before editing. If the file is wrong or the bridge is offline, see [connection and recovery](references/connection.md).
3. **Set the timing.** Name any fixed contact frames, the line that triggers each effect, and when the effect should disappear.
4. **Review the shot.** Ask for previews at contact, landing, and the final pose. Check the frames between them for clipping, excess headroom, and obstructions.

## More example prompts

**Plan before importing animation**

> Listen to the narration from the second character’s introduction. Give me a cue sheet and tell me which base motions to import, including stance, prop grip, fall direction, and duration. Leave the scene unchanged.

**Time a reversible effect**

> On “would it grow back?”, build the skeletal structure outward from the attachment point. Follow with nerves and muscle. On “neither,” retract those layers while the original body keeps falling. Finish before the next line.

**Fix the camera without changing the acting**

> At frame 265, the skull sits too low inside my guide. Bring the crown just below the top line, keep the chin above the captions, and ease the change into the surrounding frames. Check the whole move for cropping.

## Python helpers

[The toolkit](references/toolkit.md) explains how to call the functions in [director.py](scripts/director.py) from Blender.

| Function | Output or change |
| --- | --- |
| `cues()` | Converts timestamps to scene frames and optionally adds timeline markers. |
| `audit()` | Reports projected bounds, depth clipping, center hit, and sampled foreground objects. |
| `fit()` | Suggests zoom and screen offsets for a target rectangle. |
| `arc()` | Returns positions along a flight or bounce arc. |
| `grow()` | Keys growth, hold, and retraction on an effect pivot. |
| `sparks()` | Creates an animated burst using a supplied material. |

Audio interpretation depends on your agent. The helpers take timestamps as input. Rig mapping, mesh separation, and camera key placement depend on the scene. A visibility sample can miss thin geometry or transparency, so check a preview before the final render.

## Test the installation

From the skill folder, run this command with Blender available on your PATH. It starts a separate background process with the factory scene.

```sh
blender --background --factory-startup --python-exit-code 1 --python scripts/test_director.py
```

A successful run prints `VO Director tests passed`.

## Workflow guides

- [Effect recipes and example beat sheet](references/effects.md)
- [Camera framing and obstruction checks](references/camera.md)
- [Blender connection and crash recovery](references/connection.md)
- [Python helper examples](references/toolkit.md)

