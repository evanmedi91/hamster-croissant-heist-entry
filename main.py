#!/usr/bin/env python3
"""The Great Croissant Heist - a tiny hamster dragging a giant croissant
across a kitchen counter, wordless, drawn procedurally with PIL.
Writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png), 1024x1024."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
random.seed(3827)
img = Image.new("RGB", (W, H), (246, 226, 196))
d = ImageDraw.Draw(img, "RGBA")

# cozy kitchen wall, window with morning light
for y in range(0, 640):
    t = y / 640
    d.line([(0, y), (W, y)], fill=(int(250 - 26 * t), int(232 - 30 * t), int(198 - 34 * t)))
d.rounded_rectangle([640, 84, 946, 420], 18, fill=(196, 226, 240))
d.rounded_rectangle([640, 84, 946, 420], 18, outline=(150, 104, 66), width=14)
d.line([(793, 84), (793, 420)], fill=(150, 104, 66), width=10)
d.line([(640, 252), (946, 252)], fill=(150, 104, 66), width=10)
d.ellipse([676, 116, 760, 200], fill=(255, 232, 150))
for (cx, cy) in [(850, 150), (900, 320), (716, 330)]:
    d.ellipse([cx - 52, cy - 22, cx + 52, cy + 22], fill=(255, 252, 246))
# hanging utensils and shelf jars on the left
d.rectangle([60, 300, 470, 316], fill=(150, 104, 66))
for i, jx in enumerate(range(88, 450, 92)):
    col = [(214, 140, 84), (140, 178, 150), (226, 190, 110), (190, 120, 130)][i % 4]
    d.rounded_rectangle([jx, 224, jx + 62, 300], 12, fill=col)
    d.rectangle([jx + 10, 210, jx + 52, 228], fill=(110, 76, 48))
for ux in (120, 210, 300):
    d.line([(ux, 430), (ux, 520)], fill=(140, 146, 154), width=10)
    d.ellipse([ux - 26, 516, ux + 26, 572], fill=(178, 184, 192))

# counter top and front
d.rectangle([0, 640, W, 700], fill=(196, 140, 92))
d.rectangle([0, 700, W, H], fill=(164, 108, 66))
for x in range(40, W, 150):
    d.line([(x, 700), (x - 30, H)], fill=(138, 88, 52), width=5)
# flour dust and crumb trail behind the croissant
for _ in range(90):
    fx = random.randint(60, 700)
    fy = random.randint(660, 740)
    r = random.randint(3, 12)
    d.ellipse([fx - r, fy - r // 2, fx + r, fy + r // 2], fill=(252, 248, 238, 170))
for i in range(14):
    cx = 640 - i * 34
    cy = 742 + (i % 3) * 12
    d.ellipse([cx, cy, cx + 16, cy + 10], fill=(214, 158, 88))

# ---- the giant croissant (right, being dragged leftwards) -----------------
# layered crescent: overlapping golden lobes tapering to both tips
lobes = [
    (838, 548, 118, 166), (758, 592, 138, 188), (666, 618, 128, 176),
    (582, 632, 104, 148), (512, 640, 76, 112), (460, 644, 48, 76),
]
for (cx, cy, rx, ry) in reversed(lobes):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(222, 152, 74))
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=(178, 108, 48), width=7)
    d.arc([cx - rx + 18, cy - ry + 22, cx + rx - 18, cy + ry - 40], 200, 330,
          fill=(246, 196, 118), width=14)
# baked ridges and flaky highlights
for (cx, cy, rx, ry) in lobes:
    d.arc([cx - rx + 34, cy - ry + 46, cx + rx - 34, cy + ry - 70], 205, 325,
          fill=(196, 124, 58), width=9)
for _ in range(46):
    fx = random.randint(480, 920)
    fy = random.randint(440, 700)
    d.line([(fx, fy), (fx + 22, fy - 8)], fill=(250, 214, 146), width=6)
# far tip curling up
d.ellipse([884, 452, 972, 560], fill=(214, 140, 66))
d.ellipse([884, 452, 972, 560], outline=(178, 108, 48), width=7)
d.arc([902, 472, 956, 542], 200, 340, fill=(246, 196, 118), width=11)
# drag shadow under croissant
d.ellipse([430, 742, 970, 800], fill=(120, 76, 44, 110))

# rope harness from hamster to croissant tip
d.line([(356, 690), (452, 664)], fill=(150, 110, 70), width=10)
d.line([(356, 716), (452, 692)], fill=(150, 110, 70), width=10)
for t in range(0, 101, 14):
    x = 356 + t * 0.96
    d.line([(x, 690 - t * 0.26), (x + 12, 716 - t * 0.24)], fill=(178, 138, 92), width=5)

# ---- the tiny hamster (left), leaning into the pull ------------------------
hx, hy = 268, 690
d.ellipse([hx - 120, hy + 66, hx + 130, hy + 104], fill=(120, 76, 44, 110))  # shadow
# body tilted forward, haunches braced
d.ellipse([hx - 118, hy - 96, hx + 96, hy + 84], fill=(238, 196, 150))
d.ellipse([hx - 118, hy - 96, hx + 30, hy + 84], fill=(250, 226, 192))  # pale belly side
d.ellipse([hx - 60, hy - 118, hx + 96, hy + 30], fill=(244, 206, 162))  # head mass
# back stripe
d.arc([hx - 112, hy - 100, hx + 92, hy + 80], 150, 300, fill=(206, 150, 96), width=26)
# ears, one flopped with effort
d.ellipse([hx - 36, hy - 152, hx + 22, hy - 96], fill=(238, 196, 150))
d.ellipse([hx - 24, hy - 140, hx + 10, hy - 106], fill=(248, 178, 168))
d.ellipse([hx + 44, hy - 138, hx + 98, hy - 88], fill=(232, 184, 138))
d.ellipse([hx + 56, hy - 126, hx + 86, hy - 98], fill=(248, 178, 168))
# determined face: squeezed-shut eye, gritted teeth, puffed cheek
d.arc([hx + 34, hy - 74, hx + 84, hy - 34], 200, 340, fill=(90, 60, 44), width=9)
d.line([(hx + 30, hy - 92), (hx + 82, hy - 78)], fill=(90, 60, 44), width=10)  # brow
d.ellipse([hx + 66, hy - 44, hx + 92, hy - 24], fill=(240, 150, 150))  # nose
d.rounded_rectangle([hx + 48, hy - 18, hx + 92, hy + 14], 8, fill=(255, 252, 246))
d.line([(hx + 48, hy - 2), (hx + 92, hy - 2)], fill=(190, 170, 150), width=4)
d.line([(hx + 70, hy - 18), (hx + 70, hy + 14)], fill=(190, 170, 150), width=4)
d.ellipse([hx - 6, hy - 40, hx + 58, hy + 26], fill=(250, 214, 176))  # stuffed cheek
# front paws gripping the rope, hind feet dug in with skid marks
d.line([(hx + 66, hy + 8), (hx + 96, hy - 2)], fill=(238, 196, 150), width=30)
d.ellipse([hx + 78, hy - 20, hx + 116, hy + 14], fill=(250, 226, 192))
d.line([(hx + 52, hy + 42), (hx + 92, hy + 34)], fill=(232, 184, 138), width=26)
d.ellipse([hx + 76, hy + 18, hx + 112, hy + 50], fill=(250, 226, 192))
for (fx, fy) in [(hx - 96, hy + 78), (hx - 30, hy + 88)]:
    d.ellipse([fx - 34, fy - 16, fx + 40, fy + 16], fill=(250, 226, 192))
    for toe in range(3):
        d.line([(fx + 30, fy - 8 + toe * 8), (fx + 48, fy - 10 + toe * 8)],
               fill=(220, 180, 140), width=5)
    d.line([(fx - 90, fy + 14), (fx - 34, fy + 10)], fill=(150, 104, 66), width=6)  # skid
# sweat drops and effort puffs
for (sx, sy) in [(hx - 70, hy - 130), (hx + 110, hy - 110), (hx - 120, hy - 60)]:
    d.polygon([(sx - 11, sy), (sx + 11, sy), (sx, sy - 30)], fill=(140, 200, 240))
    d.ellipse([sx - 12, sy - 4, sx + 12, sy + 18], fill=(140, 200, 240))
# little bandana knot (heist crew of one)
d.arc([hx - 58, hy - 122, hx + 100, hy + 6], 180, 320, fill=(196, 70, 66), width=20)
d.polygon([(hx - 52, hy - 84), (hx - 108, hy - 60), (hx - 60, hy - 40)], fill=(196, 70, 66))

# foreground props: jam jar and butter dish watching the crime
d.rounded_rectangle([86, 560, 176, 668], 16, fill=(196, 60, 70))
d.rectangle([96, 536, 166, 564], fill=(150, 104, 66))
d.ellipse([104, 596, 158, 646], fill=(224, 96, 104))
d.rounded_rectangle([842, 806, 986, 862], 14, fill=(240, 244, 248))
d.rounded_rectangle([876, 768, 952, 812], 10, fill=(252, 226, 140))

# soft vignette
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-220, -220, W + 220, H + 220], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(140))
img = Image.composite(img, Image.new("RGB", (W, H), (96, 62, 40)), vig)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
