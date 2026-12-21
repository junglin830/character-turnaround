#!/usr/bin/env python3
"""Run: python tests/test_scripts.py   (needs Pillow)"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import margin_check  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

tmp = tempfile.mkdtemp(prefix="turnaround_test_")
n = 0


def figure(name, size, box, mode="RGBA", alpha=255):
    im = Image.new(mode, size, (0, 0, 0, 0) if mode == "RGBA" else (255, 255, 255))
    ImageDraw.Draw(im).rectangle(box, fill=(200, 120, 90, alpha) if mode == "RGBA" else (200, 120, 90))
    p = os.path.join(tmp, name)
    im.save(p)
    return p


def ok(cond, name, detail=""):
    global n
    assert cond, name + " " + str(detail)
    n += 1
    print("  ok  " + name)


r = margin_check.measure(figure("good.png", (1024, 1536), (200, 160, 823, 1379)))
ok(r["ok"] and r["margins"] == {"top": 160, "bottom": 156, "left": 200, "right": 200}, "margins measured from the alpha bounding box", r)
r = margin_check.measure(figure("cropped_feet.png", (1024, 1536), (200, 160, 823, 1500)))
ok(not r["ok"] and any("bottom margin 35 px < 80 px" in p for p in r["problems"]), "shoes too close to the edge -> FAIL with the measured value", r)
r = margin_check.measure(figure("hair_strand.png", (1024, 1536), (200, 160, 823, 1379)))
im = Image.open(os.path.join(tmp, "hair_strand.png")); im.putpixel((500, 20), (20, 20, 20, 9)); im.save(os.path.join(tmp, "hair_strand.png"))
r = margin_check.measure(os.path.join(tmp, "hair_strand.png"))
ok(not r["ok"] and r["margins"]["top"] == 20, "a single faint hair pixel (alpha 9) counts as foreground", r)
im.putpixel((500, 20), (20, 20, 20, 7)); im.save(os.path.join(tmp, "hair_strand.png"))
ok(margin_check.measure(os.path.join(tmp, "hair_strand.png"))["ok"], "alpha below 8 is ignored")
r = margin_check.measure(figure("half.png", (512, 768), (100, 80, 411, 689)))
ok(r["ok"] and r["required"] == {"top_bottom": 40, "left_right": 24}, "thresholds scale with the canvas", r)
r = margin_check.measure(figure("opaque.png", (1024, 1536), (200, 160, 823, 1379), mode="RGB"))
ok(not r["ok"] and "no alpha channel" in r["problems"][0], "image without alpha -> FAIL", r)
r = margin_check.measure(figure("fake.png", (1024, 1536), (0, 0, 1023, 1535)))
ok(not r["ok"] and any("fully opaque" in p for p in r["problems"]), "RGBA file with an opaque background -> FAIL", r)
ok(margin_check.main([os.path.join(tmp, "good.png")]) == 0 and margin_check.main([os.path.join(tmp, "good.png"), os.path.join(tmp, "fake.png")]) == 1, "exit code 1 when any image fails")

print("%d passed" % n)
