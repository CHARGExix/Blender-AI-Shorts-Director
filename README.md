# Blender AI Shorts Director

**Start with a voice-over. Get a short list of models and animation clips. Bring those assets and let your agent direct the Blender production.**

An Agent Skill for original, fast-paced 3D explainers inspired by the pacing of Zack D. Films. Works with character stories, machines, science, sports, nature, history, scale comparisons and other narrated topics. Independent project with no affiliation to Zack D. Films.

## Try it

Attach a voice-over and send this prompt to an audio-capable agent with Blender access.

> Use $blender-vo-director. Listen to this VO and tell me only which models and base animations I need to bring. Build everything else in Blender once you have the assets. Keep the camera continuous, fill the vertical guide, and deliver the saved scene and finished video.

When your assets are available, say **“Ready, I imported them”** or give the agent the folder. The agent checks what is there and resumes from the saved shot plan. If the scene can be built procedurally, the agent can proceed with no asset handoff.

| Example narration | What you might supply | What the agent handles |
| --- | --- | --- |
| How does a zipper work? | No models or clips | Teeth, slider, transparent cutaway and macro tracking |
| Why do athletes take a run-up? | Rigged athlete and running jump clip | Track, contact alignment, distance marks and comparison |
| What happens inside a heart? | Detailed heart model for an accurate close-up | Layer reveals, flow paths, lighting and camera |
| How big is a million? | No character or motion required | Instanced objects, counting and scale transitions |

## Install or upgrade

1. Extract the ZIP. Keep the folder named `blender-vo-director` with [SKILL.md](SKILL.md) directly inside. Rename the folder if using GitHub's source download.
2. For Codex, place that folder in `~/.codex/skills/` or `%USERPROFILE%\.codex\skills\` on Windows. A custom CODEX_HOME uses its own skills directory. Back up any customized older copy before replacing it. The invocation name stays the same.
3. Other Agent Skills hosts can use their own skills directory. Agents without an importer can read SKILL.md and its linked references. Start a fresh session.

## Requirements and limits

The agent interprets the recording, writes a plan, and performs scene-specific Blender work. It needs audio understanding or a transcription tool, access to files, and a working Blender Python or MCP connection for scene edits. A transcript can support provisional planning. This package contains no speech model, paid assets, Blender installation or MCP server. Complex assets and specialized motion may need to come from you. Final video delivery depends on available rendering and encoding resources.

## Inside the skill

- [VO planning](references/planning.md) and [subject-specific staging](references/subjects.md)
- [Example plans for an athlete](examples/jump.json) and [a machine](examples/zipper.json)
- [Production workflow and video export](references/production.md)
- [Camera and visibility](references/camera.md), [effects](references/effects.md), [Python helpers](references/toolkit.md) and [connection recovery](references/connection.md)

## Test the helpers

Run from the skill directory. The first command prints a sample asset brief. The Blender tests use disposable factory scenes. They check utilities, not the artistic quality of a generated film.

```sh
python scripts/plan.py examples/jump.json
blender --background --factory-startup --python-exit-code 1 --python scripts/test_production.py
blender --background --factory-startup --python-exit-code 1 --python scripts/test_director.py
```
