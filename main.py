#!/usr/bin/env python3
# The Great Croissant Heist: a bandana hamster drags off a giant croissant.
# Rebuilt entry program; draws one wordless 1024x1024 picture with PIL.
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw

SIZE = 1024
WALL = (214, 232, 222)
TILE = (196, 220, 208)
COUNTER = (222, 190, 150)
COUNTER_EDGE = (188, 150, 108)
FUR = (240, 178, 106)
FUR_DARK = (214, 140, 78)
BELLY = (255, 240, 216)
PINK = (246, 164, 164)
BANDANA = (70, 110, 170)
CRUST = (216, 144, 64)
CRUST_DARK = (182, 108, 42)
CRUST_LIGHT = (244, 188, 104)


def blob(draw, box, fill):
    draw.ellipse(box, fill=fill)


def croissant(draw, cx, cy, angle=-0.32):
    # a fat crescent built from overlapping golden segments
    segments = [(-300, 70, 74), (-218, 8, 104), (-118, -34, 128),
                (0, -48, 142), (118, -34, 128), (218, 8, 104),
                (300, 70, 74)]
    for (dx, dy, r) in segments:
        x = cx + dx * math.cos(angle) - dy * math.sin(angle)
        y = cy + dx * math.sin(angle) + dy * math.cos(angle)
        blob(draw, [x - r, y - r * 0.82, x + r, y + r * 0.82], CRUST)
    for (dx, dy, r) in segments:
        x = cx + dx * math.cos(angle) - dy * math.sin(angle)
        y = cy + dx * math.sin(angle) + dy * math.cos(angle)
        blob(draw, [x - r * 0.72, y - r * 0.72, x + r * 0.55, y + r * 0.4],
             CRUST_LIGHT)
        draw.arc([x - r * 0.8, y - r * 0.66, x + r * 0.8, y + r * 0.66],
                 start=200, end=340, fill=CRUST_DARK, width=9)
    # flaky score marks
    for (dx, dy) in [(-160, -52), (-40, -84), (84, -70), (196, -26)]:
        x = cx + dx * math.cos(angle) - dy * math.sin(angle)
        y = cy + dx * math.sin(angle) + dy * math.cos(angle)
        draw.line([(x - 34, y + 16), (x + 34, y - 16)], fill=CRUST_DARK,
                  width=10)


def hamster(draw, cx, cy):
    # tail
    blob(draw, [cx - 196, cy + 58, cx - 128, cy + 126], BELLY)
    # hind foot braced on the counter
    blob(draw, [cx - 150, cy + 128, cx - 36, cy + 178], FUR_DARK)
    blob(draw, [cx + 52, cy + 132, cx + 168, cy + 180], FUR_DARK)
    # round body leaning into the pull
    blob(draw, [cx - 178, cy - 150, cx + 178, cy + 168], FUR)
    blob(draw, [cx - 104, cy - 34, cx + 122, cy + 158], BELLY)
    # ears with pink middles
    for ex in (-118, 104):
        blob(draw, [cx + ex - 52, cy - 196, cx + ex + 52, cy - 92], FUR)
        blob(draw, [cx + ex - 28, cy - 172, cx + ex + 28, cy - 116], PINK)
    # bandana across the forehead, knot flying behind
    draw.polygon([(cx - 168, cy - 128), (cx + 168, cy - 128),
                  (cx + 150, cy - 62), (cx - 150, cy - 62)], fill=BANDANA)
    draw.polygon([(cx - 160, cy - 120), (cx - 268, cy - 168),
                  (cx - 226, cy - 74)], fill=BANDANA)
    draw.polygon([(cx - 158, cy - 96), (cx - 252, cy - 92),
                  (cx - 196, cy - 30)], fill=(92, 134, 196))
    for (dx, dy) in [(-96, -104), (-20, -92), (58, -106), (122, -90)]:
        blob(draw, [cx + dx - 10, cy + dy - 10, cx + dx + 10, cy + dy + 10],
             (255, 255, 255))
    # determined face
    for ex in (-64, 64):
        blob(draw, [cx + ex - 30, cy - 44, cx + ex + 30, cy + 16],
             (255, 255, 255))
        blob(draw, [cx + ex - 14, cy - 26, cx + ex + 14, cy + 2],
             (42, 34, 30))
        blob(draw, [cx + ex - 5, cy - 22, cx + ex + 5, cy - 12],
             (255, 255, 255))
    draw.line([(cx - 98, cy - 58), (cx - 34, cy - 44)], fill=(120, 78, 44),
              width=10)
    draw.line([(cx + 98, cy - 58), (cx + 34, cy - 44)], fill=(120, 78, 44),
              width=10)
    blob(draw, [cx - 122, cy + 34, cx - 70, cy + 72], PINK)
    blob(draw, [cx + 70, cy + 34, cx + 122, cy + 72], PINK)
    blob(draw, [cx - 15, cy + 22, cx + 15, cy + 46], (214, 110, 110))
    draw.arc([cx - 34, cy + 30, cx + 34, cy + 84], start=20, end=160,
             fill=(120, 78, 44), width=8)
    # whiskers
    for side in (-1, 1):
        for wy in (30, 48, 66):
            draw.line([(cx + side * 92, cy + wy),
                       (cx + side * 196, cy + wy - 14)],
                      fill=(150, 128, 104), width=5)
    # front paws gripping a rope
    draw.line([(cx - 96, cy + 66), (cx - 216, cy + 6)], fill=FUR,
              width=44, joint="curve")
    draw.line([(cx - 84, cy + 108), (cx - 208, cy + 48)], fill=FUR_DARK,
              width=40, joint="curve")
    blob(draw, [cx - 244, cy - 18, cx - 192, cy + 34], FUR)
    blob(draw, [cx - 234, cy + 28, cx - 184, cy + 76], FUR_DARK)


def draw_scene():
    img = Image.new("RGB", (SIZE, SIZE), WALL)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, SIZE, 128):
        d.line([(x, 0), (x, 660)], fill=TILE, width=5)
    for y in range(0, 660, 128):
        d.line([(0, y), (SIZE, y)], fill=TILE, width=5)
    # window with a moon, the heist happens at night
    d.rounded_rectangle([688, 64, 960, 336], 22, fill=(52, 74, 116))
    blob(d, [842, 104, 924, 186], (250, 240, 196))
    blob(d, [818, 96, 892, 172], (52, 74, 116))
    for (sx, sy) in [(730, 120), (790, 210), (730, 280), (900, 262)]:
        d.line([(sx - 12, sy), (sx + 12, sy)], fill=(255, 244, 196), width=5)
        d.line([(sx, sy - 12), (sx, sy + 12)], fill=(255, 244, 196), width=5)
    d.rounded_rectangle([688, 64, 960, 336], 22, outline=(150, 118, 84),
                        width=14)
    d.line([(824, 64), (824, 336)], fill=(150, 118, 84), width=10)
    # shelf with a jam jar and a mug
    d.rectangle([56, 300, 430, 326], fill=(170, 130, 90))
    d.rounded_rectangle([96, 196, 176, 300], 14, fill=(206, 84, 96))
    d.rectangle([104, 178, 168, 198], fill=(120, 78, 44))
    d.rounded_rectangle([250, 222, 348, 300], 12, fill=(96, 150, 190))
    d.arc([330, 232, 392, 292], start=270, end=90, fill=(96, 150, 190),
          width=14)
    # counter top and front
    d.rectangle([0, 660, SIZE, 712], fill=COUNTER)
    d.rectangle([0, 712, SIZE, SIZE], fill=COUNTER_EDGE)
    for x in range(64, SIZE, 170):
        d.line([(x, 724), (x, SIZE)], fill=(166, 126, 84), width=5)
    # crumb trail behind the prize
    for (px, py, pr) in [(120, 742, 13), (206, 726, 10), (300, 748, 15),
                         (402, 730, 9), (492, 752, 12)]:
        blob(d, [px - pr, py - pr, px + pr, py + pr], CRUST_LIGHT)
    # soft shadows
    blob(d, [96, 800, 560, 884], (196, 158, 112))
    blob(d, [560, 806, 952, 880], (196, 158, 112))
    # the giant croissant, then the rope, then the thief
    croissant(d, 330, 690)
    d.line([(560, 640), (742, 612)], fill=(150, 112, 70), width=13)
    d.line([(560, 664), (736, 652)], fill=(176, 136, 88), width=11)
    hamster(d, 756, 646)
    # motion swooshes
    for (mx, my) in [(596, 470), (640, 530), (600, 590)]:
        d.arc([mx, my, mx + 150, my + 56], start=100, end=250,
              fill=(150, 180, 168), width=9)
    return img


def main():
    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    draw_scene().save(out_dir / "entry.png", format="PNG")


if __name__ == "__main__":
    main()
