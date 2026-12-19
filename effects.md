# Effects for an existing performance

## Contact and separation

1. Sample evaluated weapon and target meshes around the proposed strike. Compare in world space with a BVH or nearest surface tests. Inspect the cutting edge separately from the handle. Confirm the first crossing visually. A voice cue may be several frames later than the physical crossing.
2. Save the original action and capture the contact pose. Define the split plane from the local anatomy and blade direction. Convert world plane points by the inverse object matrix and normals by the transpose of the object matrix's linear part. Never assume a global height or identical scale across layers.
3. Keep the source hidden only during the replacement. For a moving body, build a separate lower copy in rest space retaining vertex weights, modifier order, UVs and armature. A rigid detached piece can use a baked evaluated mesh at impact. Match corresponding boundaries by vertex identity when topology allows. For changing topology or shape keys, use a non-destructive mask or deformation-aware split. Avoid applying an armature twice.
4. On disposable copies bisect with opposite sides removed. Cap only new boundary loops with a stylized lining. Match normals and seams. Check separate mask, eyes, teeth, hair, suit collar and accessories. Parent moving pieces to one pivot while preserving world transforms. Retain a facial rig if the shot needs lip sync.
5. Compare the last intact frame and first separated frame superimposed at contact. Key matching render and viewport swaps. Prevent double geometry, gaps, sudden scale changes and floating accessories. Keep the original body fall and weapon action.

## Flight and acting

Carry the initial velocity from the strike. Use arc() between impact and the chosen landing point, then shorter hops with decreasing travel and rotation. At duration T seconds a gravity-based lift above the chord is g*T*T/8 in scene units. Adjust distance and tempo for the brief. Rotate about the part's center of mass. Subdivide quaternion turns so no intended interval exceeds 180 degrees. Check the lowest transformed vertex against the actual floor at each bounce. On slopes sample a collision surface. Preserve a short impact corner and ease into friction. Add a small settle and hold.

For a masked joke, establish both actors, lead the glance with the eyes if available, turn toward the partner, pause through the breath, add a restrained chuckle, then nod on the stressed syllable. Turn toward the viewer only when the delivery calls for it. A rigid mask can act through silhouette and timing. Describe that separately from lip sync.

## Reversible growth and replay

Use separate attachment roots for the two hypotheses. Parent a replacement torso beneath a detached head and a replacement skull above the original neck. Build links from anatomical landmarks in local coordinates. Place the pivot at each growth origin. Stagger spine links, ribs, shoulder girdle, pelvis and limb segments outward. For the skull expand the cranial vault, jaw, cheekbones, sockets and teeth in overlapping intervals. Use bevelled curves with animated end factors for branching nerves. Add tapered muscle bundles anchored across neighboring landmarks. Keep nerve and muscle silhouettes legible against reflective metal. Aim broad strip highlights along the curved metal.

On the negative answer, retract outer layers first, then collapse the structural links toward the attachment. Let the original fall continue. Remove lingering lights and render visibility after the last visible key. Do not scale the actor itself. If a parent is already shrinking, account for inherited scale before animating children.

For a slow-motion explanation, push the same camera toward the original body. Attach the internal spine and blade detail to the current pose. Reveal the mechanical detail with local masks and growth. Isolate replay timing on copies or an independent control inside the body. Never retime the source performance globally. Start a short directional burst at contact, taper intensity and let sparks fall away. Retract the detail and transition to the next actor before the new line.

## Example beat sheet

These are illustrative frames from a 60 fps short. Derive fresh values from the new audio and scene.

| Frame | Direction |
| --- | --- |
| 53 | First confirmed contact. Follow the released part to a distant landing. |
| 100–400 | Present two growth possibilities in sequence. Reverse both on the negative answer. |
| Before 936 | Finish the slow-motion detail and return to the main action. |
| 936 | Introduce the second performer in the same move. |
| 1005 | Second contact and sparks. Preserve the body fall. |
| 1048 | First bounce. Settle near the other performer. |
| 1458–1545 | Glance, paired composition, chuckle. |
| 1579–1763 | Greeting, punchline and final hold. |
