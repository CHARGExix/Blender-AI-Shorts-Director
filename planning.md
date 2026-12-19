# From a recording to a shopping list

## Read the recording

Use the agent's audio input or available local transcription tools. Check duration, source offset, trims, speed and effective scene FPS. Replay short windows to verify word boundaries. Time major events to source seconds, preserving pauses. If unable to hear or transcribe, request a transcript or accessible audio. Label transcript-only times estimated and keep the provisional list useful. Do not send recordings to outside services without authorization.

Split on changes of idea, action, scale and point of view. Identify the question, mistaken expectation, demonstration, causal explanation, consequence and payoff where present. Record what must be visible when the word lands. Combine phrases that share a demonstration. Give each pause a reason such as a held pose or a reveal. Cover the last syllable and end hold. Distinguish the actual recording from supplied notes and examples.

Plan a visual path from the previous subject to the next. A character can hand attention to a moving prop, then to an interior detail. Use a match in direction or scale to connect distant views. Choose a single legible event per beat. Avoid unnecessary actors and unrelated effects.

## Decide who supplies each asset

Check the scene and available project folders first. Reuse an asset across shots, close-ups and variants whenever fidelity permits. Group repeated objects as one instanced asset. For each item decide whether it is present, agent-built, required from the user, or optional. Avoid paid downloads or external uploads without authorization.

| Need | Decision |
| --- | --- |
| Recognizable hero product, exact vehicle, articulated animal, detailed landmark or accurate anatomy close-up | Request one suitable model if absent and too complex to build faithfully. Specify visible sides, separable pieces and level of detail. |
| Stylized set, terrain, tubes, cutaway shells, graphs, arrows, repeated mechanisms, simple organisms | Build with primitives, curves, modifiers, instances or geometry nodes when feasible. |
| Athletic performance, fighting, expressive dialogue, climbing, animal gait | Ask for the minimum reusable clips if complex motion is missing. Give natural search terms and a fallback combination. |
| Rigid gears, camera motion, rolling, shaking, pointing, simple head turns, impacts, trails, growth, orbits | Animate procedurally. No motion clip needed. |
| Narration without people | Use an object, diagram or process as the lead. Never add a host by default. |

For each clip specify stance, direction, handedness, contact surface and prop grip where meaningful. Include pre-roll, actual movement, recovery and handles. State full clip duration and usable seconds. Match skeleton/rest pose, root motion versus in-place, loopability, and whether to include skin. Prefer one skinned model and compatible animation-only clips. Give one acceptable alternative if the exact clip is uncommon. Rigged FBX, GLB or native Blender files are practical choices. Static OBJ cannot carry a skeletal performance.

Use source seconds until project FPS is known. Include the movement's start and contact landmarks. If a requested contact frame differs from the voice, preserve the frame and stage the explanation around it. Avoid stretching the entire performance for one gesture.

## Handoff example

**Models to bring** — One rigged runner with shoes, full legs and a stable hip root. FBX or native Blender. Search “rigged track athlete”.

**Base animations to bring** — One compatible running long jump with a two-foot landing, about three seconds. Forward root travel, takeoff around 1.2 seconds, then recovery. A short sprint and separate jump on the same rig also work.

**I’ll build in Blender** — Track, distance marks, takeoff timing, a side tracking camera and the landing comparison. Drop the files into the project or import them and say “ready”.

For a mechanical example see [zipper](../examples/zipper.json). Both lists are empty. Proceed directly to construction when authorized.
