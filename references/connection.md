# Connection and crash recovery

Start with a read-only scene query. For a Blender Python tool that expects a result dictionary, use

```python
import bpy
s = bpy.context.scene
result = dict(version=bpy.app.version_string, file=bpy.data.filepath,
              scene=s.name, camera=s.camera.name if s.camera else None,
              frame=s.frame_current, fps=s.render.fps/s.render.fps_base,
              dirty=bpy.data.is_dirty)
```

If the wrong instance answers, stop edits and match the file with the user. A recovered temporary file may contain newer animation than the last saved project.

For a local Blender MCP bridge, inspect the agent's configured server and the installed Blender add-on panel. Port 9876 is one common add-on setting. Match the actual host and port on both sides. The agent's MCP transport may be stdio while the add-on uses a separate local socket. A listening port alone does not identify the scene. Keep the bridge on loopback. Avoid arbitrary socket commands, firewall changes and killing unrelated processes.

If authorized, use the Blender UI to enable the trusted add-on, start its listener once and reconnect the client. Repeat the scene query. For missing software use trusted installation instructions for that host. Never assume that installing this skill installs the bridge.

After a crash, compare autosave, recovery and last saved versions by file, timestamp and visible action. Save recovery under a fresh name before overwriting anything. Recheck the current frame, rig slots and camera. Inspect what survived before retrying a timed-out operation. Avoid duplicate effects. Keep heavy render previews off during edits, restore UI state and checkpoint between stages. A background Blender session cannot see unsaved changes in another process.
