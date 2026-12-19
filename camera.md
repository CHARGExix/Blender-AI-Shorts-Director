# Fill the guide through motion

## Measure the delivered image

Separate the picture rectangle from the application chrome. Convert screenshot coordinates using x = (pixelX - left)/width and y = 1 - (pixelY - top)/height. Use the inside edges of the drawn box. Reserve extra room for captions and icons only where needed. A typical example is left .10, bottom .24, right .88, top .87. With .015 padding the target crown is .855. Replace these numbers when the guide differs.

Measure the evaluated helmet, skull and jaw, or mask silhouette. Exclude floor, helper geometry, arms, distant weapons and tiny sparks from a head close-up. Include the chin and raised tips. For a standing shot keep the crown near the top guide while allowing lower legs outside the caption area. For a two-shot choose the union of both faces. During growth, avoid tracking tiny early geometry with huge zoom. Hold a stable target until it becomes readable.

## Shape the move

Use one camera, a dolly and an independent look target when appropriate. Check marker-bound camera switches. Move the target along the action arc, anticipate takeoff and ease into the landing. Pull wider to establish a second actor, then push in on the reaction. Preserve depth of field by updating focus distance or focus object separately. Inspect the camera path from above for collisions and sudden roll. Sample the reference video for changes in subject scale, lead room and speed.

Use fit() from the toolkit for a starting estimate. If the subject is the right size, shift the image up instead of increasing the lens. Key only the affected channels on a private camera action. Add unchanged guard keys on either side and compare adjacent interpolation. Use smooth clamped handles for the lens and target. Avoid a key on every frame that chases every bounce. Check the resulting projected bounds after easing.

## Diagnose blockers

Compare projected bounds with first-hit names. A face can project perfectly while another actor fills the lens. Scan a coarse grid through the range, then use a denser grid around failures. Check the viewport with overlays off. Ray casts can hit transparent or render-hidden geometry. Inspect transparency, holdouts, instances, viewport modifiers and motion blur separately.

Prefer a small continuous dolly correction if it preserves the composition. If a background actor must temporarily disappear, choose entry and exit when already out of view. Inspect mesh descendants, props, shadows, mirrors and existing visibility keys. Preserve separate original viewport and render states. Insert constant visibility keys with guards immediately outside the interval. Never blindly enable all children or flatten existing curves. Check the next appearance and later swaps.

Review every affected frame for subject presence, guide overlap, near clipping, blockers and movement discontinuities. Use short batches and restore frame and subframe. If a required shot fails, correct and recheck. Report sampling limits.
