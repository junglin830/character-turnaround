# One-page brief

Fill this in **once per outfit**. All four views (and any later pose images) are generated from the same brief.
Write "unknown" instead of guessing; never invent a precise number you did not measure.

```text
Character / look name / version:
Identity source (controls face + body only):            <file + version>
Front outfit anchor (controls this outfit only):        <filled in after the front view is approved>
Style / material rendering / light:
Fixed hairstyle for this look (parting, volume, length, ties, accessory sides):
Outfit contract (neckline, shoulder construction, sleeves, waist / closure,
                 skirt or trouser layers, lining, hosiery, footwear):
Single-sided details + visibility matrix (see below):
Camera / projection / canvas / figure scale / stance:   eye-level, orthographic look, 1024x1536, figure 75-80% of height, neutral stand
Output folder and file names:                           <character>-<look>-front-v01.png, right-side, back, left-side
```

## Visibility matrix for single-sided details

Every asymmetric item gets one row. Sides are always the **character's own** left / right.

| detail | character's side | front (0) | right profile (faces image-right) | back (180) | left profile (faces image-left) |
|---|---|---|---|---|---|
| star hair clip | right | VISIBLE, image-left | VISIBLE, near side | VISIBLE, image-right | HIDDEN, far side |
| shoulder strap bag | left | VISIBLE, image-right | HIDDEN, far side | VISIBLE, image-left | VISIBLE, near side |
| sleeve embroidery | both | symmetric | near sleeve | symmetric | near sleeve |

Rules:
- `HIDDEN` means fully occluded by head, hair or body. If a recognisable piece of it peeks around the
  silhouette, the view fails - "partly visible" is not a compromise.
- `VISIBLE` means shown at its real anatomical position. Never mirror, move or rotate the character to show it.
- Symmetric items are written as symmetric, so a model does not quietly flip a pattern onto one side.

## Reference roles

| reference | controls | must not control |
|---|---|---|
| identity image | face, body proportions | clothing, pose, framing |
| approved front view of this outfit | garment design, hairstyle of this look | identity, angle |
| pose-only image of the wanted direction | body orientation, stance | identity, clothing, framing |

A pose-only reference must itself pass the margin check - a tightly cropped reference gets its framing copied.

## Acceptance record (per view)

```text
file / SHA-256 / tool / date / full prompt / references used:
direction correct (head, chest, pelvis, feet):      pass | fail | unverified
head upright, gaze as specified:                    pass | fail | unverified
shoulders, spine, pelvis level, even stance:        pass | fail | unverified
hair: same style, volume, length; flow on axis:     pass | fail | unverified
identity + single-sided details per matrix:         pass | fail | unverified
outfit construction matches the front anchor:       pass | fail | unverified
complete head, hands, hem, shoes; margins (4 values from margin_check.py):
real transparency, checked on black AND white:      pass | fail | unverified
```

`unverified` is a legitimate result (for example a back seam covered by long hair). It is never upgraded to
`pass` by inference.
