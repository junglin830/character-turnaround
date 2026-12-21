# character-turnaround

**An agent skill for making consistent character turnarounds with AI image generators** - front, right profile,
back, left profile: same person, same outfit, the stated angle - plus the checks that catch what models get wrong.
用 AI 生圖做「同一個人、同一套衣服」的正面／右側／背面／左側四視圖：固定提示詞、製作順序、左右側別對照，以及用數字量的驗收。

## Why / 為什麼

Ask an image model for a character sheet and you get the same handful of failures every time:

- the "side view" is a 3/4 view with one eye hidden;
- the hair clip that sits on the character's left shows up on both profiles (mirrored);
- the head leans a few degrees, and every image generated from that reference leans too;
- shoes or hair tips are cut off, and the "transparent" PNG has an opaque background;
- the back view has different hair length and a different dress.

This skill fixes the **order of work** (brief once -> front as the outfit anchor -> right -> back -> left, one
direction per image), gives **fixed prompts** for each direction, makes **character-left vs image-left** explicit
with a visibility matrix, and replaces "looks fine" with measurements where measuring is possible.

## What is here

| file | what it is |
|---|---|
| [`SKILL.md`](SKILL.md) | the skill: direction spec, left/right mapping, workflow, failure handling, identity-reference layout |
| [`references/prompts.md`](references/prompts.md) | shared lock paragraph + one fixed prompt per direction + head-straight and repair sentences |
| [`references/brief.md`](references/brief.md) | one-page brief, visibility matrix, reference roles, acceptance record |
| [`scripts/margin_check.py`](scripts/margin_check.py) | measures safe margins from the alpha channel; fails cropped or non-transparent images |

## Install / 安裝

```bash
git clone https://github.com/junglin830/character-turnaround ~/.claude/skills/character-turnaround
pip install pillow        # only for scripts/margin_check.py
```

Works with any agent that reads `SKILL.md` folders (Claude Code, Claude apps, Codex-style agents) and with any
image model that accepts reference images. The prompts are plain text - you can also use them by hand.

## The margin check / 留白量測

```bash
python scripts/margin_check.py front.png right-side.png back.png left-side.png
```

```
PASS  front.png       1024x1536  top 160  bottom 156  left 200  right 200  figure 79.4% of height
FAIL  left-side.png   1024x1536  top 152  bottom 35   left 210  right 96   figure 87.8% of height
      - bottom margin 35 px < 80 px
```

Foreground = every pixel with alpha >= 8, so a single hair strand or shoe tip counts. Limits are 80 px top/bottom
and 48 px left/right on 1024x1536 and scale with the canvas (`--min-tb`, `--min-lr`, `--alpha`, `--json`).

## Scope / 範圍

Neutral standing reference views of one character. Not for story illustrations with deliberate tilt, action
poses or animation frames. The skill contains no character art and no model - bring your own identity image.

## Test

```bash
python tests/test_scripts.py
```

## Related / 同系列

[image-slice](https://github.com/junglin830/image-slice) (cut multi-cell sheets without slicing anything in half) ·
[video-reader](https://github.com/junglin830/video-reader) (make an agent actually look at video frames)

## License

MIT
