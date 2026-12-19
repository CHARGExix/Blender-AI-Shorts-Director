---
name: blender-vo-director
description: Turn a voice-over alone into an asset request and a finished Blender explainer. Use for narrated 3D shorts, Zack D. Films-inspired pacing, model or base motion selection, automatic production after assets arrive, Blender MCP, continuous vertical camera work, effects, QA and video export across subjects.
---

# Blender AI Shorts Director

Start with whatever the user supplies, even a single audio file. For a full production request own the planning and Blender work. A request for advice or a list alone ends with that deliverable. Never require a script, storyboard, hero character or technical settings when the recording supplies enough direction.

## 1 · Listen and decide what is needed

Read [VO planning](references/planning.md). Listen through once for meaning, then locate stressed words, actions, breaths and reversals. Choose an original visual demonstration of each idea. Follow the mechanism or subject that explains the line. Do not reuse the sample plots or timings. Read the relevant rows in [shot design](references/subjects.md).

If Blender is accessible, inventory the intended file and available assets before requesting anything. Do planning even if Blender is offline. Write a project-local vo-plan.json and generate the brief using [production helpers](references/production.md) when file access is available. Otherwise keep the same fields in conversation.

Lead the response with these three short sections in order.

1. **Models to bring** — exact count, identifying features, moving parts, rig needs, useful search phrase and accepted format. Say “None” if appropriate.
2. **Base animations to bring** — actor, searchable movement, duration, key pose and timing, direction, contact, root travel and rig match. Say “None” for procedural motion.
3. **I’ll build in Blender** — key scenes and effects with times. Distinguish existing and optional assets. Give one simple handoff instruction if anything is missing.

If external assets are genuinely needed, prepare independent work within scope, then wait for those items. Do not ask the user to animate props, design cameras, arrange shots or provide the same information twice. If nothing is missing and production is requested, continue immediately.

## 2 · Resume when assets arrive

Treat “ready”, “imported”, a folder, or a newly populated scene as a cue to resume. Recover the plan, compare the actual assets to their IDs, inspect scale, bones, orientation, materials, action slots, contact landmarks and source frame rates. Match by geometry and performance as well as names. Import supplied files when needed. Retarget or adapt reasonable mismatches yourself. Request a replacement only for a specific unresolvable gap.

Follow [connection and recovery](references/connection.md). Confirm active file and scene. Preserve a version before editing. Keep existing actions, user timing, NLA strips and cameras recoverable. Use a dedicated collection and separate effect controls. Work sequentially, in small checkpoints. Never run simultaneous writes to Blender.

## 3 · Produce the short

Follow [production](references/production.md) through delivery. Use Blender tools to execute the scene-specific work. Helpers are building blocks. Creating a plan, markers or an empty camera alone is insufficient. Construct missing simple assets, environments and materials. Animate performances, interactions, procedural motion and explanatory layers. Light the subject, stage the camera and sync the audio. Use [effect recipes](references/effects.md) only where relevant.

Default to a continuous, readable 9:16 shot with purposeful scale changes. Keep an explanatory subject visible throughout. Apply [camera checks](references/camera.md), including the top guide, captions and foreground blockers. Protect the user's original performance. Prioritize the user's references and settings over defaults.

Finish with the saved scene and checked preview. For a requested finished video render, mux and verify the video too. Distinguish actual work, estimates, proxies, preview and final output. If a capability is missing, name the blocker and deliver any usable work already completed.
