"""World's Worst Guard Dog: the snack heist, told without a single word.

A capped guard dog has stretched itself into a living ramp from the
kitchen floor up to the counter, grinning with dopey pride, while a
masked squirrel struts up its back hoisting an oversized cookie out of
the open jar.  Deterministic PIL drawing; the whole joke is the poses:
ramp dog, proud face, tiny thief, huge cookie.
"""

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw

W, H = 1200, 900
INK = (42, 34, 40)
WALL = (250, 228, 196)
WALL_SHADE = (240, 206, 164)
FLOOR = (176, 124, 84)
FLOOR_DARK = (150, 102, 66)
COUNTER = (96, 140, 150)
COUNTER_TOP = (226, 238, 240)
CABINET = (74, 112, 122)
DOG = (222, 168, 104)
DOG_DARK = (178, 122, 70)
CREAM = (255, 240, 214)
PINK = (246, 150, 160)
CAP = (52, 92, 168)
CAP_DARK = (36, 64, 124)
GOLD = (252, 200, 64)
SQUIRREL = (156, 96, 58)
SQUIRREL_DARK = (118, 68, 40)
COOKIE = (216, 154, 84)
CHOC = (92, 52, 32)
GLASS = (190, 224, 232)


def ellipse(d, box, fill, outline=INK, width=7):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rrect(d, box, radius, fill, outline=INK, width=7):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def thick(d, pts, fill, width, outline_width=None):
    """Thick stroke with an ink outline, for limbs, tails and the ramp body."""
    if outline_width:
        d.line(pts, fill=INK, width=outline_width, joint="curve")
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):  # round caps
        r = width / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
        if outline_width:
            ro = outline_width / 2
            d.arc([x - ro, y - ro, x + ro, y + ro], 0, 360, fill=INK, width=6)


def star(d, cx, cy, r, fill=GOLD):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill, outline=INK)


def cookie(d, cx, cy, r):
    ellipse(d, [cx - r, cy - r, cx + r, cy + r], COOKIE, width=8)
    chips = [(-0.45, -0.3), (0.1, -0.55), (0.5, -0.1), (-0.15, 0.05),
             (0.35, 0.42), (-0.5, 0.45), (0.02, 0.68)]
    for dx, dy in chips:
        x, y, cr = cx + dx * r, cy + dy * r, r * 0.13
        ellipse(d, [x - cr, y - cr, x + cr, y + cr], CHOC, outline=None, width=1)
    # One bite taken out of the top edge.
    ellipse(d, [cx + r * 0.55, cy - r * 1.18, cx + r * 1.22, cy - r * 0.52],
            WALL, outline=None, width=1)


def draw_kitchen(d):
    d.rectangle([0, 0, W, H], fill=WALL)
    for x in range(0, W, 150):  # tile lines on the back wall
        d.line([(x, 0), (x, 740)], fill=WALL_SHADE, width=5)
    d.line([(0, 250), (W, 250)], fill=WALL_SHADE, width=5)
    # Round window, upper left, moon outside: it is a night raid.
    ellipse(d, [70, 60, 300, 290], (36, 52, 96), width=12)
    ellipse(d, [196, 96, 258, 158], (252, 238, 180), outline=None, width=1)
    for x, y in [(120, 120), (150, 210), (240, 220), (110, 170)]:
        star(d, x, y, 11, fill=(255, 246, 200))
    d.line([(185, 60), (185, 290)], fill=INK, width=8)
    d.line([(70, 175), (300, 175)], fill=INK, width=8)
    # Floor boards.
    d.rectangle([0, 740, W, H], fill=FLOOR)
    d.line([(0, 740), (W, 740)], fill=INK, width=8)
    for y in (790, 845):
        d.line([(0, y), (W, y)], fill=FLOOR_DARK, width=5)
    # Counter on the right with cabinets below.
    rrect(d, [748, 448, 1200, 492], 10, COUNTER_TOP, width=8)
    d.rectangle([768, 492, 1200, 900], fill=CABINET)
    d.rectangle([768, 492, 1200, 900], outline=INK, width=8)
    for x in (900, 1040):
        d.line([(x, 520), (x, 860)], fill=INK, width=6)
    for cx in (834, 970, 1110):
        ellipse(d, [cx - 13, 540, cx + 13, 566], GOLD, width=5)
    # Hanging pans for kitchen readability, kept clear of the action.
    for cx, cy, r in [(430, 120, 46), (545, 105, 36)]:
        d.line([(cx, 0), (cx, cy - r)], fill=INK, width=7)
        ellipse(d, [cx - r, cy - r, cx + r, cy + r], (150, 160, 172), width=7)
        ellipse(d, [cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6],
                (186, 196, 206), outline=None, width=1)


def draw_jar(d):
    # Open cookie jar on the counter, lid tipped beside it, cookies inside.
    rrect(d, [1006, 300, 1156, 452], 26, GLASS, width=9)
    cookie(d, 1052, 330, 40)
    cookie(d, 1112, 322, 36)
    d.rectangle([1006, 356, 1156, 452], fill=(170, 210, 222))
    d.rectangle([1006, 356, 1156, 452], outline=INK, width=7)
    ellipse(d, [1006, 282, 1156, 330], (214, 238, 244), width=8)  # open mouth
    # Lid tipped off in front of the jar, clear of the dog's head.
    ellipse(d, [1052, 402, 1150, 458], CAP, width=8)
    ellipse(d, [1089, 388, 1113, 412], GOLD, width=5)
    # Crumbs trailing across the counter toward the dog.
    for x, y, r in [(960, 470, 8), (900, 478, 6), (845, 468, 7), (1080, 474, 6)]:
        ellipse(d, [x - r, y - r, x + r, y + r], COOKIE, outline=None, width=1)


def draw_dog(d):
    # Wagging tail, motion arcs behind it.
    for r in (70, 104):
        d.arc([118 - r, 470 - r, 118 + r, 470 + r], start=115, end=215,
              fill=DOG_DARK, width=11)
    thick(d, [(268, 640), (170, 560), (128, 468)], DOG, 52, 64)
    # Hind legs planted on the floor, body stretched into the ramp.
    thick(d, [(330, 660), (318, 800)], DOG, 66, 78)
    thick(d, [(420, 640), (452, 800)], DOG, 66, 78)
    ellipse(d, [262, 786, 372, 838], CREAM, width=8)   # hind paws
    ellipse(d, [402, 786, 512, 838], CREAM, width=8)
    # The ramp itself: one long diagonal body, floor to counter.
    thick(d, [(320, 640), (560, 545), (800, 452)], DOG, 196, 212)
    thick(d, [(380, 672), (590, 588), (768, 516)], CREAM, 58)  # belly stripe
    for x, y in [(430, 560), (545, 512), (660, 470)]:  # back spots
        ellipse(d, [x - 34, y - 22, x + 34, y + 22], DOG_DARK, outline=None, width=1)
    # Front legs braced on the counter edge.
    thick(d, [(782, 500), (806, 452)], DOG, 58, 70)
    ellipse(d, [758, 420, 862, 468], CREAM, width=8)
    # Guard badge pinned proudly on the chest.
    star(d, 712, 540, 40)
    ellipse(d, [700, 528, 724, 552], CAP, width=4)


def draw_dog_head(d):
    # Floppy ear behind the head.
    ellipse(d, [716, 300, 806, 500], DOG_DARK, width=9)
    ellipse(d, [790, 272, 1010, 492], DOG, width=10)          # head
    ellipse(d, [900, 366, 1046, 472], CREAM, width=8)         # snout
    ellipse(d, [990, 378, 1046, 428], INK, outline=None, width=1)  # nose
    ellipse(d, [1002, 386, 1022, 402], (255, 255, 255), outline=None, width=1)
    # Huge proud grin with tongue lolling out.
    d.arc([872, 392, 1006, 500], start=8, end=128, fill=INK, width=10)
    rrect(d, [918, 452, 972, 540], 24, PINK, width=7)
    d.line([(945, 470), (945, 522)], fill=(214, 104, 124), width=6)
    # Blissfully closed eye and raised brow: zero suspicion.
    d.arc([838, 330, 908, 392], start=195, end=345, fill=INK, width=11)
    d.arc([838, 300, 908, 348], start=200, end=340, fill=DOG_DARK, width=10)
    ellipse(d, [824, 402, 892, 444], (250, 186, 160), outline=None, width=1)
    # Guard cap, worn at a jaunty angle.
    d.pieslice([796, 196, 1004, 356], start=180, end=360, fill=CAP, outline=INK, width=8)
    rrect(d, [922, 268, 1052, 302], 16, CAP_DARK, width=7)    # brim
    star(d, 900, 252, 30)                                     # cap badge
    ellipse(d, [888, 196, 912, 220], GOLD, width=5)           # cap button


def draw_squirrel(d):
    # Big curled tail sweeping behind, up the slope.
    thick(d, [(512, 470), (420, 440), (398, 330), (462, 262)], SQUIRREL, 74, 88)
    thick(d, [(462, 262), (520, 300)], SQUIRREL_DARK, 40)
    # Strutting legs: one planted on the dog's back, one kicked forward.
    thick(d, [(566, 452), (548, 512)], SQUIRREL, 34, 44)
    thick(d, [(596, 448), (656, 486)], SQUIRREL, 34, 44)
    ellipse(d, [512, 500, 584, 534], SQUIRREL_DARK, width=6)
    ellipse(d, [640, 468, 712, 502], SQUIRREL_DARK, width=6)
    # Body leaning into the climb, belly out.
    ellipse(d, [512, 330, 648, 486], SQUIRREL, width=9)
    ellipse(d, [548, 386, 632, 482], CREAM, width=5)
    # Arms hoisting the cookie overhead.
    thick(d, [(560, 366), (520, 292)], SQUIRREL, 30, 40)
    thick(d, [(616, 362), (632, 288)], SQUIRREL, 30, 40)
    cookie(d, 576, 216, 86)
    ellipse(d, [496, 272, 544, 312], SQUIRREL_DARK, width=6)  # gripping paws
    ellipse(d, [612, 268, 660, 308], SQUIRREL_DARK, width=6)
    # Head with ear tufts and the burglar mask.
    d.polygon([(548, 300), (536, 238), (584, 278)], fill=SQUIRREL, outline=INK)
    d.polygon([(622, 298), (640, 238), (596, 276)], fill=SQUIRREL, outline=INK)
    ellipse(d, [522, 272, 652, 392], SQUIRREL, width=9)
    ellipse(d, [556, 336, 636, 392], CREAM, width=5)          # muzzle
    rrect(d, [522, 302, 652, 346], 20, INK, outline=None, width=1)  # mask
    for cx in (562, 612):                                     # smug eyes
        ellipse(d, [cx - 15, 310, cx + 15, 340], (255, 255, 255), outline=None, width=1)
        ellipse(d, [cx - 6, 318, cx + 8, 336], INK, outline=None, width=1)
    ellipse(d, [588, 344, 610, 364], PINK, width=4)           # nose
    d.arc([566, 348, 626, 392], start=15, end=140, fill=INK, width=7)  # grin
    rrect(d, [588, 374, 606, 398], 5, (255, 255, 255), width=4)  # buck tooth


def main():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")
    draw_kitchen(d)
    draw_dog(d)
    draw_jar(d)
    draw_dog_head(d)
    draw_squirrel(d)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    img.save(out_dir / "entry.png")


if __name__ == "__main__":
    main()
