# Fixed prompts

Use them as written: fill the bracketed fields, do not rewrite per attempt. One prompt = one direction = one image.
Each generation is: **shared lock paragraph** + **one direction block** + (optional) this view's visibility notes.

## Shared lock paragraph (fill once per outfit)

> Character: [name]. Identity source: [file/version], controlling identity and facial features only. Approved front clothing anchor: [file/version, after front approval], controlling this exact outfit only. Fixed look hairstyle: [part, length, volume, tie, anatomical side of each accessory]. Style/material/light: [locked style]. Outfit contract: [neckline, shoulder construction, waist/closure, skirt/layers, lining, hosiery, footwear, asymmetric details]. Anatomical-side visibility matrix: [paste the completed table; never mirror]. Same character, body proportions, outfit construction, hairstyle, material rendering, palette, camera height, lens impression, orthographic/weak-perspective appearance and neutral stance in every view. Canvas 1024x1536, one full-body figure, transparent PNG RGBA; target silhouette height 75-80% of canvas and margins top/bottom >= 150px, left/right >= 96px. Include all hair strands, hands, garment hem and shoes within the silhouette. No crop, zoom-to-fill, camera roll, collage, contact sheet, text, watermark, floor, shadow plate or extra person/view. Generate exactly the single direction specified below.

When generating the **front** view, leave the clothing-anchor field empty (there is no anchor yet) and rely on
the outfit contract. The three other views reference the approved front image for the outfit.

## Front, 0 degrees

> Generate exactly ONE separate full-body straight front view of [character], using [identity reference] for identity and [outfit brief + fixed look hairstyle] for clothing and hair. Face and chest point directly at the camera; head upright, level eye line, nose, lips and chin on one vertical axis, direct gaze; shoulders and pelvis level; neutral balanced stance, equal weight on both feet, feet uncrossed on one baseline, arms relaxed. No head tilt, no turned head with eyes looking back, no contrapposto. Preserve [single-sided identity markers] on the character's anatomical sides. Show the exact complete outfit from head to shoes. Transparent PNG RGBA, 1024x1536; margins at least 150px top/bottom and 96px left/right. No checkerboard, floor, shadow plate, text, watermark, tilt, turn, mirror, crop, collage, extra person or extra view.

## Right profile, 90 degrees (faces the right edge of the image)

> Generate exactly ONE separate full-body exact 90-degree RIGHT PROFILE of [character], facing the right edge of the image. Use [identity reference] for identity, the approved front outfit anchor only for garment design, and an accepted RIGHT PROFILE pose reference for body orientation if available; that pose reference controls angle/stance only, never identity or clothing. Head, chest, pelvis, knees and toes face right. Only the near anatomical RIGHT eye/brow is visible; far eye and brow fully occluded; gaze horizontal right. The near and far shoulder outlines overlap; show the lateral edge of the bodice, not a broad view of the chest panel. If the front of the bodice is broadly visible, the torso is 3/4 and the image fails. Preserve [single-sided items] on their anatomical sides. Every LEFT-side item marked HIDDEN in the matrix must be fully occluded by head/hair/body, with no recognisable shape at the silhouette. Do not mirror, relocate, or rotate the character to expose it. Match garment details exactly. Level shoulders, neutral upright spine, no forward head, complete hair and shoes. Transparent PNG RGBA, 1024x1536; silhouette height 75-80%, margins >= 150px top/bottom, >= 96px left/right; no 3/4 torso, camera gaze, tilt, twist, crop, mirror, checkerboard, floor, text, collage, extra person or extra view.

## Back, 180 degrees

> Generate exactly ONE separate full-body exact straight BACK VIEW of [character], facing 180 degrees away from camera. Use the approved front image as exact outfit and fixed-hairstyle anchor and [identity reference]; any back reference is for orientation/stance only. Show the back of the head only, no face or profile. The character's anatomical LEFT side maps to the LEFT side of the image in a straight rear view; preserve each asymmetric garment detail and hair accessory on the correct anatomical side, never mirror. Keep the back neckline, shoulder seams, waist closure, skirt layers, cuffs and footwear coherent with the front. Occiput, nape, spine, pelvis and heel midpoint on one vertical axis; shoulders level; equal weight on both feet. Keep the same hairstyle, volume and length. If the fixed hairstyle is long, let its existing side sections fall naturally to either side of the rear centreline, leaving a narrow window that shows the nape, the spine line and the upper-back seams. For short hair, braids or updos, do not invent long sections or change the hairstyle. Full head, hands and shoes. Transparent PNG RGBA, 1024x1536; silhouette height 75-80%, margins >= 150px top/bottom, >= 96px left/right; no turn, tilt, shoulder hike, hip shift, crop, checkerboard, floor, text, collage, extra person or extra view.

## Left profile, 270 degrees (faces the left edge of the image)

> Generate exactly ONE separate full-body exact 90-degree LEFT PROFILE of [character], facing the left edge of the image. Use [identity reference] for identity, the approved front outfit anchor only for garment design, and an accepted LEFT PROFILE pose reference for body orientation if available; that pose reference controls angle/stance only, never identity or clothing. Head, chest, pelvis, knees and toes face left. Only the near anatomical LEFT eye/brow is visible; far eye/brow fully occluded; gaze horizontal left. The near and far shoulder outlines overlap; show the lateral edge of the bodice, not a broad view of the chest panel. If the front of the bodice is broadly visible, the torso is 3/4 and the image fails. The character's own LEFT-side [near-side marker] remains visible in its specified position; do not mirror or move it. Every RIGHT-side item marked HIDDEN in the matrix must be fully occluded by head/hair/body, with no recognisable shape at the silhouette. Match garment construction exactly. Level shoulders, neutral upright spine, no forward head, full hair and shoes. Transparent PNG RGBA, 1024x1536; silhouette height 75-80%, margins >= 150px top/bottom, >= 96px left/right; no 3/4 torso, camera gaze, tilt, twist, crop, mirror, checkerboard, floor, text, collage, extra person or extra view.

## Head-straight sentence (add to any front portrait, headshot or reference face)

> Head perfectly upright: the line through both eyes is horizontal, the face points straight at the camera without turning, the chin is centred, head, neck and spine share one vertical axis, shoulders level. No head tilt, no lean, no posing.

## Repair sentence (when a finished image has a tilted head)

> Edit this image directly. The head is tilted about [N] degrees toward the [left/right] side of the image. Straighten the head only so it is upright and front-facing. Keep the face, hairstyle, clothing and composition exactly the same.

Say which way and by how much. "Make the head straight" without a direction is often ignored.
