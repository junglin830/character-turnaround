#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""margin_check.py - measure the safe margins of a cut-out character image instead of eyeballing them.

For every PNG it finds the bounding box of all pixels with alpha >= 8 (hair strands, fingers, shoes,
accessories included) and reports the distance to each canvas edge. Reference canvas 1024x1536:
hard minimum 80 px top/bottom and 48 px left/right; other canvas sizes are scaled proportionally.

    python margin_check.py front.png right.png back.png left.png
    python margin_check.py *.png --json
    python margin_check.py pose.png --min-tb 60 --min-lr 40

Exit code 1 if any image fails. Needs Pillow.
"""
from __future__ import annotations

import argparse
import glob
import json
import sys

from PIL import Image

REF_W, REF_H = 1024, 1536


def measure(path, alpha_min=8, min_tb=80, min_lr=48):
    im = Image.open(path)
    w, h = im.size
    out = {"file": path, "canvas": [w, h], "ok": False, "problems": []}
    if im.mode not in ("RGBA", "LA", "PA") and "transparency" not in im.info:
        out["problems"].append("no alpha channel - not a transparent PNG")
        return out
    a = im.convert("RGBA").getchannel("A")
    box = a.point(lambda v: 255 if v >= alpha_min else 0).getbbox()
    if box is None:
        out["problems"].append("image is fully transparent")
        return out
    x0, y0, x1, y1 = box
    m = {"top": y0, "bottom": h - y1, "left": x0, "right": w - x1}
    need_tb = int(round(min_tb * h / float(REF_H)))
    need_lr = int(round(min_lr * w / float(REF_W)))
    out.update(bbox=[x0, y0, x1, y1], margins=m, required={"top_bottom": need_tb, "left_right": need_lr},
               figure_height_pct=round(100.0 * (y1 - y0) / h, 1))
    if (x0, y0, x1, y1) == (0, 0, w, h) and a.getextrema()[0] >= alpha_min:
        out["problems"].append("fully opaque - the background was not removed")
    for side in ("top", "bottom"):
        if m[side] < need_tb:
            out["problems"].append("%s margin %d px < %d px" % (side, m[side], need_tb))
    for side in ("left", "right"):
        if m[side] < need_lr:
            out["problems"].append("%s margin %d px < %d px" % (side, m[side], need_lr))
    out["ok"] = not out["problems"]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Measure alpha bounding-box margins of cut-out character images.")
    ap.add_argument("images", nargs="+")
    ap.add_argument("--alpha", type=int, default=8, help="alpha value that counts as foreground (default 8)")
    ap.add_argument("--min-tb", type=float, default=80, help="minimum top/bottom margin on a 1536 px tall canvas (default 80)")
    ap.add_argument("--min-lr", type=float, default=48, help="minimum left/right margin on a 1024 px wide canvas (default 48)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    files = []
    for pat in a.images:
        files += sorted(glob.glob(pat)) or [pat]
    results = []
    for f in files:
        try:
            results.append(measure(f, a.alpha, a.min_tb, a.min_lr))
        except Exception as e:
            results.append({"file": f, "ok": False, "problems": ["cannot read: %s" % e]})
    if a.json:
        print(json.dumps(results, indent=1))
    else:
        for r in results:
            if "margins" in r:
                m = r["margins"]
                print("%s  %s  %dx%d  top %d  bottom %d  left %d  right %d  figure %.1f%% of height" % (
                    "PASS" if r["ok"] else "FAIL", r["file"], r["canvas"][0], r["canvas"][1],
                    m["top"], m["bottom"], m["left"], m["right"], r["figure_height_pct"]))
            else:
                print("FAIL  %s" % r["file"])
            for p in r["problems"]:
                print("      - " + p)
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
