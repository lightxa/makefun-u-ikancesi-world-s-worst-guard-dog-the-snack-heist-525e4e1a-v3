"""Wordless picture: guard dog helps a squirrel raid the cookie jar.

Scene candidates considered:
1. Dog handing a string of sausages to a raccoon, hearts overhead.
2. Raccoon dropping cookies into a sack the dog proudly holds open.
3. Dog stretched into a living ramp from the floor to the kitchen counter
   while a masked squirrel walks up its back carrying an oversized cookie,
   the open jar spilling on the counter behind them.

Judge simulation: candidate 3 wins because the dog literally becoming the
ladder is the clearest wordless statement of a guard helping the intruder,
the squirrel's pleased strut and the dog's dopey grin sell both characters
in one glance, and the night window plus spilled jar set the heist scene
without any lettering.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024
INK = (42, 34, 40)
img = Image.new("RGB", (W * S, W * S), (252, 226, 184))
d = ImageDraw.Draw(img, "RGBA")

def sc(v):
    return [x * S for x in v]

def ell(box, fill, w=0):
    d.ellipse(sc(box), fill=fill, outline=INK if w else None, width=w * S)

def rr(box, rad, fill, w=0):
    d.rounded_rectangle(sc(box), radius=rad * S, fill=fill,
                        outline=INK if w else None, width=w * S)

def poly(pts, fill, w=0):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    if w:
        d.line([(x * S, y * S) for x, y in pts + pts[:1]], fill=INK,
               width=w * S, joint="curve")

def line(pts, fill, w):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S,
           joint="curve")

# kitchen wall, cabinets, night window
d.rectangle(sc([0, 0, 1024, 700]), fill=(250, 214, 166))
for x in (560, 760):
    rr([x, 36, x + 180, 210], 12, (196, 128, 84), 7)
    ell([x + 78, 196, x + 102, 220], (120, 72, 44), 4)
rr([56, 48, 316, 320], 16, (30, 44, 84), 10)
line([(186, 48), (186, 320)], INK, 8)
line([(56, 184), (316, 184)], INK, 8)
ell([228, 84, 296, 152], (250, 238, 190), 5)
ell([252, 76, 308, 140], (30, 44, 84))
for cx, cy in [(104, 104), (140, 252), (262, 262), (96, 160)]:
    ell([cx - 6, cy - 6, cx + 6, cy + 6], (255, 246, 200))
# floor
d.rectangle(sc([0, 700, 1024, 1024]), fill=(214, 158, 104))
for y in (780, 862, 944):
    line([(0, y), (1024, y)], (186, 128, 78), 6)
ell([120, 880, 700, 1006], (196, 92, 84), 7)
ell([170, 902, 650, 984], (226, 130, 108))

# counter on the right
rr([640, 470, 1024, 536], 10, (150, 96, 60), 8)
d.rectangle(sc([672, 536, 1024, 880]), fill=(176, 116, 72))
for x in (760, 896):
    rr([x, 574, x + 104, 760], 10, (196, 138, 88), 6)
    ell([x + 40, 652, x + 64, 676], (110, 66, 40), 4)

# open cookie jar on the counter, lid off, cookies spilling
ell([796, 318, 968, 392], (170, 216, 232), 8)
rr([806, 356, 958, 492], 26, (196, 232, 244), 8)
for cx, cy in [(856, 420), (912, 448), (862, 466)]:
    ell([cx - 34, cy - 34, cx + 34, cy + 34], (196, 128, 62), 6)
    for dx, dy in [(-12, -8), (10, 4), (-2, 14)]:
        ell([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6],
            (90, 52, 30))
ell([700, 452, 800, 496], (120, 160, 190), 7)   # lid beside jar
for cx, cy in [(742, 508), (700, 522)]:
    ell([cx - 26, cy - 26, cx + 26, cy + 26], (196, 128, 62), 6)
    ell([cx - 6, cy - 6, cx + 6, cy + 6], (90, 52, 30))

# dog stretched as a ramp: hind legs on floor left, front paws on counter
FUR = (222, 164, 92)
CREAM = (255, 240, 214)
# tail wagging, motion arcs
line([(238, 700), (150, 612)], FUR, 44)
ell([112, 566, 188, 642], FUR, 7)
for r in (66, 100):
    d.arc(sc([150 - r, 604 - r, 150 + r, 604 + r]), 190, 300,
          fill=(196, 128, 62), width=8 * S)
# hind legs planted on the rug, front leg braced toward the counter
line([(318, 760), (300, 918)], FUR, 78)
line([(420, 800), (452, 918)], FUR, 78)
ell([232, 900, 366, 958], CREAM, 7)
ell([392, 900, 526, 958], CREAM, 7)
# long ramp body: thick rounded stroke so it reads as a dog, not a wedge
line([(300, 724), (690, 522)], INK, 216)
line([(300, 724), (690, 522)], FUR, 196)
line([(356, 782), (664, 592)], CREAM, 74)
for cx, cy in [(300, 724), (690, 522)]:
    ell([cx - 108, cy - 108, cx + 108, cy + 108], INK)
    ell([cx - 98, cy - 98, cx + 98, cy + 98], FUR)
line([(356, 782), (664, 592)], CREAM, 74)
for cx, cy in [(356, 782), (664, 592)]:
    ell([cx - 37, cy - 37, cx + 37, cy + 37], CREAM)
# back spots
ell([520, 560, 596, 622], (196, 128, 62))
ell([408, 640, 466, 690], (196, 128, 62))
# front leg reaching up to brace on the counter edge
line([(640, 580), (706, 506)], INK, 84)
line([(640, 580), (706, 506)], FUR, 68)
ell([664, 462, 778, 532], CREAM, 7)
for tx in (706, 738):
    line([(tx, 484), (tx, 514)], INK, 6)
# collar with star badge (guard, no lettering)
line([(316, 622), (398, 742)], (206, 64, 64), 42)
cx, cy, r = 384, 730, 32
pts = []
import math
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5
    rad = r if i % 2 == 0 else r * 0.45
    pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
poly(pts, (250, 205, 70), 5)

# dog head low left, dopey proud grin, tongue out
ell([96, 560, 392, 856], FUR, 10)
poly([(150, 600), (96, 452), (238, 540)], (176, 116, 62), 8)   # floppy ear
poly([(330, 566), (392, 440), (420, 596)], (176, 116, 62), 8)
# guard cap
d.pieslice(sc([150, 470, 356, 640]), 180, 360, fill=(52, 84, 140),
           outline=INK, width=7 * S)
rr([128, 548, 378, 590], 18, (40, 66, 112), 7)
ell([228, 500, 278, 550], (250, 205, 70), 5)
# happy closed eyes (arcs), raised brows
d.arc(sc([156, 624, 226, 684]), 200, 340, fill=INK, width=11 * S)
d.arc(sc([268, 624, 338, 684]), 200, 340, fill=INK, width=11 * S)
# snout, nose, grin, tongue
ell([176, 688, 348, 816], CREAM, 7)
ell([226, 690, 300, 742], INK)
d.arc(sc([196, 716, 336, 816]), 15, 165, fill=INK, width=10 * S)
poly([(252, 782), (300, 782), (296, 856), (258, 856)], (244, 130, 150), 6)
line([(277, 792), (277, 842)], (206, 90, 110), 5)
ell([128, 700, 196, 752], (248, 170, 140, 160))
ell([330, 700, 392, 750], (248, 170, 140, 160))

# masked squirrel strutting up the dog's back with an oversized cookie
SQ = (150, 104, 74)
# big tail curling behind
d.arc(sc([292, 196, 540, 540]), 96, 306, fill=INK, width=96 * S)
d.arc(sc([292, 196, 540, 540]), 96, 306, fill=SQ, width=78 * S)
ell([356, 196, 478, 318], SQ, 8)
ell([388, 230, 446, 288], (196, 150, 104))
# legs mid-strut on the ramp
line([(492, 520), (470, 592)], SQ, 34)
line([(548, 506), (580, 566)], SQ, 34)
ell([430, 578, 498, 612], SQ, 6)
ell([552, 552, 620, 586], SQ, 6)
# body leaning uphill
ell([446, 382, 612, 556], SQ, 9)
ell([492, 446, 588, 548], CREAM)
# arms hoisting the cookie overhead
ell([614, 176, 806, 362], (206, 140, 70), 9)
for dx, dy in [(-52, -30), (28, -52), (58, 26), (-30, 44), (6, 2)]:
    ell([710 + dx - 13, 269 + dy - 13, 710 + dx + 13, 269 + dy + 13],
        (90, 52, 30))
line([(574, 438), (652, 348)], INK, 48)
line([(574, 438), (652, 348)], SQ, 34)
line([(536, 428), (626, 322)], INK, 48)
line([(536, 428), (626, 322)], SQ, 34)
ell([626, 318, 682, 368], SQ, 6)
ell([600, 292, 656, 342], SQ, 6)
# head with bandit mask and pleased grin
poly([(470, 330), (462, 244), (524, 292)], SQ, 7)
poly([(566, 316), (596, 236), (624, 318)], SQ, 7)
ell([448, 282, 640, 452], SQ, 9)
rr([456, 330, 632, 388], 26, (52, 46, 60))       # mask band
for cx in (510, 578):
    ell([cx - 22, 336, cx + 22, 384], (255, 255, 255), 5)
    ell([cx - 9, 348, cx + 9, 376], INK)
    ell([cx - 14, 344, cx - 4, 356], (255, 255, 255))
ell([520, 396, 616, 452], CREAM)
ell([552, 398, 586, 426], INK)
d.arc(sc([522, 404, 614, 466]), 20, 160, fill=INK, width=8 * S)
poly([(556, 438), (580, 438), (568, 464)], (255, 255, 255), 4)  # buck tooth
ell([466, 398, 522, 438], (248, 170, 140, 160))

# crumbs trail down the ramp and pride sparkles
for cx, cy, r in [(640, 884, 10), (560, 918, 8), (700, 850, 7)]:
    ell([cx - r, cy - r, cx + r, cy + r], (196, 128, 62), 4)
for cx, cy in [(404, 420), (128, 380)]:
    poly([(cx, cy - 26), (cx + 8, cy - 8), (cx + 26, cy), (cx + 8, cy + 8),
          (cx, cy + 26), (cx - 8, cy + 8), (cx - 26, cy), (cx - 8, cy - 8)],
         (250, 205, 70), 4)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
img.resize((W, W), Image.LANCZOS).save(
    os.path.join(out_dir, "entry.png"), optimize=True)
