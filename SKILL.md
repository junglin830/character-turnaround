---
name: character-turnaround
description: Produce, repair and review a character turnaround - separate front, right-profile, back and left-profile full-body images of the same character in the same outfit - with AI image generators. Use for character sheets, three-view / four-view reference sets, outfit changes that must stay consistent across angles, building an identity reference for later image or video generation, and QA of such sets (angle, left/right correctness, head and shoulder alignment, cropping, transparency). Not for deliberately tilted story illustrations or animation frames.
---

# character-turnaround

A turnaround is only useful if all views are **the same person in the same clothes, seen from exactly the stated
direction**. Image models fail at this in predictable ways: profiles that are really 3/4 views, mirrored
accessories, tilted heads, cropped shoes, hair that changes length from the back. This skill is the order of work,
the fixed prompts and the checks that catch those failures.

Files: fixed prompts in [references/prompts.md](references/prompts.md), brief + acceptance record in
[references/brief.md](references/brief.md), margin measurement in `scripts/margin_check.py`.

## 1. Lock one person and one outfit first

- Read the character's identity source. Face, hairstyle, body proportions come from it; a pose candidate never
  becomes a new identity source.
- Fill in the one-page brief **once** ([references/brief.md](references/brief.md)): identity source, outfit
  contract, hairstyle of this look, every single-sided detail with its visibility per view.
- All views share art style, light, lens impression and an orthographic / weak-perspective look. No wide angle,
  no high or low camera, no camera roll, no scaling one view to make proportions "fit".
- One outfit at a time. A set with a missing view or one hard failure does not pass; an average score never
  hides a failed view. Views that already passed are kept - only the failed one is redone.

## 2. Character left/right is not image left/right

Write the mapping down before generating anything:

| view | character's LEFT side appears | character's RIGHT side appears |
|---|---|---|
| front (faces camera) | image right | image left |
| right profile (faces image-right) | far side, hidden | near side, visible |
| back (faces away) | image left | image right |
| left profile (faces image-left) | near side, visible | far side, hidden |

Quick self-check for an item on the character's **left**: front = image right, back = image left, left profile =
near, right profile = far. If the picture disagrees, the angle or a mirror flip is wrong - do not move the item.

Every asymmetric detail (hair clip, earring, sleeve trim, bag strap, uneven hem) gets a row in the visibility
matrix: `VISIBLE` or `HIDDEN` for each view. `HIDDEN` and still recognisable at the silhouette = fail.
`VISIBLE` = at its real anatomical position, never relocated to make it show.

## 3. The four directions

Each view is its own full-body image. Do not ask for a four-panel sheet: angles contaminate each other.

| | front 0 | right profile 90 | back 180 | left profile 270 |
|---|---|---|---|---|
| head, gaze | upright; face to camera; eye line horizontal; nose-lips-chin vertical; looks at camera. A turned head with only the eyes looking back is wrong | head, chest, pelvis all face image-right; true 90; only the near (right) eye and brow visible; gaze horizontal | back of the head only; no eye, nose, mouth or cheek line; no look-back | head, chest, pelvis all face image-left; true 90; only the near (left) eye and brow visible |
| shoulders, torso | shoulder points level; no side bend or twist | near and far shoulder overlap in depth; **a broad view of the chest panel means the torso is 3/4 = hard fail**; no forward head, no S-curve | shoulders level; nape, spine, pelvis midpoint, heel midpoint on one vertical | same as right profile, mirrored direction |
| stance | neutral, equal weight, pelvis level, arms relaxed, feet uncrossed | upright, both feet pointing the same way on one ground line | equal weight, no hip shift, wrists at equal height | as right profile |
| hair | parting, volume, ends as the identity source; no overall sideways sweep that fakes a tilt | same length and tie structure | same style, volume, length; long hair may part naturally to show the nape and upper-back seams; never invent or cut hair to show them | same length and tie structure |

Keep the character's real side parting, curls and single-sided accessories - do not mirror the hairstyle into
symmetry. The anatomical axis, shoulder line and overall hair flow still have to be straight.

## 4. Order of work

1. **Brief** - once.
2. **Front view first.** Identity reference + outfit contract. Check identity, direct gaze, upright head,
   complete outfit, head and shoes inside the canvas. When it passes it becomes the **outfit anchor**.
   Fix a wrong front before anything else; errors here are copied into every other view.
3. **Right profile -> back -> left profile**, one image per generation. Reference roles are strict:
   identity image = who; approved front = what they wear; pose-only image = which way they face.
   Accept each view before starting the next.
4. **Review the four together**: identity, hairstyle, garment construction, scale, head-top and sole baselines,
   left/right per the matrix, transparency.
5. Only then make pose / lookbook images, each as a separate full-body image with the same checks.

Prompts: shared lock paragraph + one direction block from [references/prompts.md](references/prompts.md).
Use them as written; change only the bracketed fields.

## 5. Checks that are measured, not judged

**Safe margins.** On 1024x1536 the bounding box of all pixels with alpha >= 8 (hair strands, fingers, shoes
included) must keep at least 80 px top and bottom and 48 px left and right. Prompts aim for 150 / 96 px and a
figure height of 75-80% so that generation scatter still lands inside.

```bash
python scripts/margin_check.py front.png right-side.png back.png left-side.png
```

A failed edge means regenerate with a smaller figure - never crop or pad the canvas to pass, and never lower the
limit. Record the four numbers. Run the same check on any pose-only reference before using it.

**Real transparency.** A "transparent background" in the prompt proves nothing. Check the alpha channel
(`margin_check.py` fails opaque files) and look at the image composited on black and on white: halos, leftover
background and holes inside clothing show up on one of the two.

**Head straight.** Models tilt heads a few degrees by default. Add the head-straight sentence to every front
view and portrait. To check, draw a horizontal line through both pupils and a vertical line through nose and
chin at full zoom. If you automate this with face landmarks, measure your detector's noise first (rotate one
image by known angles and compare): a 5-point detector we tried was off by several degrees on the same face,
which is useless against a 1-2 degree limit.

## 6. When a view fails

- **Profile check, torso first.** A face with one eye is not enough. If the front of the bodice is broadly
  visible or the two shoulders do not overlap, it is a 3/4 view: reject immediately, do not score details.
- **Same error twice -> stop re-rolling.** Repeating the same prompt and references is not progress. Usual
  cause: the front reference pulls the head or chest back toward 3/4. Switch to a pose-only reference that
  already faces the wanted direction (identity still from the identity image, outfit still from the front anchor).
- **Tilted head.** Do not rotate the whole image to level shoulders or head - feet, floor line and everything
  else tilt with it. Use the repair sentence in `references/prompts.md` and state the direction and the degrees.
  Repair one panel at a time; asking for several corrections at once usually fails.
- **Far-side item showing.** Fail if the matrix says `HIDDEN`. Do not accept "only a little".
- **Hidden areas.** If long hair covers the back seam, record `unverified`. Do not pass by inference.
- **Rejected images are deleted**, with a one-line written reason. A rejected image left in the folder gets
  reused as a reference sooner or later.

## 7. Using the set as an identity reference later

For feeding a model that should reproduce the character, do **not** hand over a sheet crowded with small faces -
several slightly different small faces compete with each other. Compose one image, plain light-grey background,
no text:

- left: **one large, sharp front face** (about 40% of the width);
- centre: front full body **with the face covered by a solid disc** - body shape, outfit, proportions only;
- right: back full body - hair length and back of the outfit.

This can be assembled from approved images; nothing needs to be regenerated. In our own use this layout held
eye colour, face shape and accessories far better than a classic multi-face sheet - test it on your model.

## 8. What "done" means

Four separate files (`<character>-<look>-front-v01.png`, `right-side`, `back`, `left-side`), each with prompt,
references, tool, date, size, alpha check, SHA-256 and an acceptance record
([references/brief.md](references/brief.md)). New versions get a new number; never overwrite a reviewed file,
never carry a score over to a regenerated image. Hard failures - wrong identity, wrong angle, wrong anatomical
side, inconsistent garment construction, cropped head or shoes, fake transparency, margin below the limit -
cannot be offset by a good overall impression. Small differences a viewer cannot notice are not a reason to
regenerate a set that passes.
