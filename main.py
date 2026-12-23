#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Pure-stdlib procedural flat illustration, 1024x1024 PNG.
Rendered at 2x and box-downsampled for smooth edges.
"""
import math
import os
import struct
import zlib

OUT_SIZE = 1024
SS = 2
W = H = OUT_SIZE * SS
buf = bytearray(W * H * 3)


def blend(x, y, color, alpha=1.0):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        if alpha >= 1.0:
            buf[i], buf[i + 1], buf[i + 2] = color
        else:
            buf[i] = int(buf[i] * (1 - alpha) + color[0] * alpha)
            buf[i + 1] = int(buf[i + 1] * (1 - alpha) + color[1] * alpha)
            buf[i + 2] = int(buf[i + 2] * (1 - alpha) + color[2] * alpha)


def rect(x0, y0, x1, y1, color, alpha=1.0):
    x0, y0, x1, y1 = int(x0 * SS), int(y0 * SS), int(x1 * SS), int(y1 * SS)
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            blend(x, y, color, alpha)


def ellipse(cx, cy, rx, ry, color, alpha=1.0):
    cx, cy, rx, ry = cx * SS, cy * SS, rx * SS, ry * SS
    y0, y1 = int(cy - ry), int(cy + ry) + 1
    for y in range(max(0, y0), min(H, y1)):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = rx * math.sqrt(1 - t * t)
        for x in range(max(0, int(cx - dx)), min(W, int(cx + dx) + 1)):
            blend(x, y, color, alpha)


def circle(cx, cy, r, color, alpha=1.0):
    ellipse(cx, cy, r, r, color, alpha)


def poly(points, color, alpha=1.0):
    pts = [(x * SS, y * SS) for x, y in points]
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H, int(max(ys)) + 1)):
        nodes = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(max(0, int(nodes[i])), min(W, int(nodes[i + 1]) + 1)):
                blend(x, y, color, alpha)


def line(x1, y1, x2, y2, width, color, alpha=1.0):
    dist = math.hypot(x2 - x1, y2 - y1)
    steps = max(1, int(dist * 2))
    for i in range(steps + 1):
        t = i / steps
        circle(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, width / 2, color, alpha)


def arc(cx, cy, rx, ry, a0, a1, width, color, alpha=1.0):
    steps = 120
    prev = None
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        p = (cx + rx * math.cos(a), cy + ry * math.sin(a))
        if prev:
            line(prev[0], prev[1], p[0], p[1], width, color, alpha)
        prev = p


def paw_print(cx, cy, scale, angle_deg, color):
    a = math.radians(angle_deg)
    ca, sa = math.cos(a), math.sin(a)

    def place(dx, dy, rx, ry):
        ellipse(cx + (dx * ca - dy * sa) * scale,
                cy + (dx * sa + dy * ca) * scale,
                rx * scale, ry * scale, color, 0.85)

    place(0, 6, 13, 10)
    place(-16, -8, 6, 8)
    place(0, -13, 6, 8)
    place(16, -8, 6, 8)


# ---- palette ----
WALL_TOP = (250, 231, 193)
WALL_BOT = (243, 205, 155)
FLOOR = (176, 118, 70)
FLOOR_D = (146, 94, 52)
TEAL = (43, 122, 120)
TEAL_D = (32, 95, 95)
CREAM = (255, 243, 219)
ORANGE = (233, 143, 56)
ORANGE_D = (196, 104, 34)
ORANGE_L = (247, 178, 102)
INK = (43, 32, 28)
PINK = (244, 139, 150)
RED = (205, 52, 48)
RED_D = (158, 36, 36)
COFFEE = (94, 55, 27)
COFFEE_D = (66, 38, 19)
COFFEE_L = (133, 84, 44)
GOLD = (246, 190, 60)
WHITE = (255, 252, 245)

# ---- background: kitchen wall ----
for y in range(720):
    t = y / 720
    c = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t) for i in range(3))
    rect(0, y, 1024, y + 1, c)
# subtle wall tiles
for gx in range(0, 1025, 128):
    rect(gx, 0, gx + 3, 720, (235, 196, 148))
for gy in range(0, 721, 128):
    rect(0, gy, 1024, gy + 3, (235, 196, 148))

# window, top-left
rect(56, 64, 300, 330, (120, 84, 52))
rect(74, 82, 282, 312, (174, 216, 228))
circle(228, 138, 34, (255, 224, 130))
ellipse(140, 150, 52, 24, WHITE)
ellipse(180, 138, 40, 26, WHITE)
ellipse(140, 286, 66, 26, (132, 186, 140))
ellipse(238, 292, 48, 20, (108, 170, 120))
rect(170, 82, 184, 312, (120, 84, 52))
rect(74, 188, 282, 202, (120, 84, 52))
rect(44, 330, 312, 350, (140, 98, 58))
# little plant on sill
poly([(238, 330), (282, 330), (274, 298), (246, 298)], RED)
for dx, dy in [(-18, -34), (0, -46), (18, -34), (-8, -24), (10, -26)]:
    ellipse(260 + dx, 298 + dy, 10, 18, (76, 150, 84))

# shelf with jars, top-right
rect(700, 196, 972, 216, (140, 98, 58))
rect(724, 216, 740, 252, (120, 84, 52))
rect(928, 216, 944, 252, (120, 84, 52))
for jx, jc, jh in [(736, TEAL, 78), (812, RED, 96), (892, GOLD, 70)]:
    rect(jx, 196 - jh, jx + 56, 196, jc)
    rect(jx - 4, 196 - jh - 14, jx + 60, 196 - jh, INK)
    ellipse(jx + 28, 196 - jh / 2, 16, 16, CREAM)
# hanging pan
line(806, 252, 806, 300, 10, INK)
circle(806, 344, 46, (90, 96, 104))
circle(806, 344, 34, (120, 128, 138))

# ---- floor ----
rect(0, 720, 1024, 1024, FLOOR)
for gy in (776, 844, 922):
    rect(0, gy, 1024, gy + 5, FLOOR_D)
for gx, gy in [(180, 720), (560, 776), (880, 720), (330, 844), (740, 922), (90, 922)]:
    rect(gx, gy, gx + 5, gy + 60, FLOOR_D)
rect(0, 712, 1024, 724, (150, 102, 60))

# rug
ellipse(512, 884, 462, 122, TEAL_D)
ellipse(512, 880, 446, 112, TEAL)
ellipse(512, 880, 392, 88, (56, 140, 136))
for i in range(28):
    a = math.radians(i * 360 / 28)
    circle(512 + 418 * math.cos(a), 880 + 100 * math.sin(a), 7, CREAM)

# soft shadows
ellipse(430, 902, 230, 42, (0, 0, 0), 0.16)
ellipse(812, 806, 150, 30, (0, 0, 0), 0.16)

# ---- coffee puddle (under mug, spilling left) ----
for cx, cy, rx, ry in [(700, 800, 150, 44), (612, 826, 112, 38),
                       (540, 806, 66, 26), (756, 842, 96, 32),
                       (660, 862, 84, 28)]:
    ellipse(cx, cy, rx, ry, COFFEE)
ellipse(668, 812, 108, 30, COFFEE_L, 0.55)
ellipse(600, 834, 56, 16, COFFEE_L, 0.5)
# splashes
for sx, sy, sr in [(492, 780, 10), (522, 756, 7), (470, 818, 8), (880, 872, 9),
                   (918, 836, 6), (846, 902, 7), (574, 724, 6), (640, 906, 8)]:
    circle(sx, sy, sr, COFFEE)
    circle(sx - sr * 0.3, sy - sr * 0.3, sr * 0.35, COFFEE_L)
# incriminating paw-print trail: puddle -> cat
paw_print(648, 918, 1.05, -38, COFFEE_D)
paw_print(556, 950, 1.0, -30, COFFEE_D)
paw_print(468, 928, 0.95, -42, COFFEE_D)

# ---- tipped mug (right, mouth facing the puddle) ----
# handle behind body, up in the air
arc(902, 676, 58, 52, -95, 130, 24, RED_D)
arc(902, 676, 58, 52, -95, 130, 15, RED)
# body: tapered cylinder lying on its side
poly([(724, 624), (912, 648), (912, 764), (724, 792)], RED)
poly([(724, 624), (912, 648), (912, 690), (724, 668)], (222, 84, 76))
poly([(724, 752), (912, 730), (912, 764), (724, 792)], RED_D)
# base disc at right end
ellipse(912, 706, 26, 60, RED_D)
ellipse(912, 706, 15, 44, (178, 44, 42))
# white band + heart-ish dot pattern
for bx in (780, 830, 878):
    circle(bx, 708, 15, CREAM)
    circle(bx, 708, 7, RED)
# rim + dark coffee inside the mouth
ellipse(724, 708, 34, 86, CREAM)
ellipse(724, 708, 25, 74, COFFEE_D)
ellipse(716, 680, 12, 30, COFFEE_L, 0.7)
# coffee still pouring out of the mouth
poly([(706, 742), (734, 750), (742, 812), (700, 812)], COFFEE)
ellipse(720, 810, 34, 14, COFFEE)

# ================= THE CAT (totally innocent) =================
CAT_X = 420
# tail curling around the left, tip up with stripes
arc(258, 800, 120, 96, 60, 300, 52, ORANGE)
arc(258, 800, 120, 96, 60, 300, 52, ORANGE)
for ta in (95, 140, 185, 230):
    a = math.radians(ta)
    circle(258 + 120 * math.cos(a), 800 + 96 * math.sin(a), 27, ORANGE_D, 0.0)
# tail stripes as short bands
for ta in (110, 160, 210):
    a = math.radians(ta)
    x, y = 258 + 120 * math.cos(a), 800 + 96 * math.sin(a)
    line(x - 20 * math.cos(a), y - 20 * math.sin(a),
         x + 20 * math.cos(a), y + 20 * math.sin(a), 16, ORANGE_D)
circle(196, 716, 30, ORANGE_L)  # tail tip

# haunches + body sitting upright
ellipse(292, 806, 96, 104, ORANGE)
ellipse(548, 806, 96, 104, ORANGE)
ellipse(CAT_X, 664, 196, 238, ORANGE)
ellipse(CAT_X, 706, 126, 176, CREAM)          # belly
# body side stripes
for sy in (600, 664, 728):
    line(238, sy, 292, sy + 14, 16, ORANGE_D)
    line(602, sy, 548, sy + 14, 16, ORANGE_D)

# front leg planted neatly (left of viewer)
line(356, 742, 352, 864, 64, ORANGE)
ellipse(352, 884, 52, 30, CREAM)
for tx in (328, 352, 376):
    line(tx, 868, tx, 890, 6, ORANGE_D)

# raised paw, held up primly — with coffee on the pad
line(500, 712, 616, 590, 74, ORANGE_D)
line(500, 712, 616, 590, 60, ORANGE)
circle(640, 560, 56, ORANGE_D)
circle(640, 560, 52, CREAM)
circle(640, 568, 24, PINK)                    # main pad
for px, py in [(604, 528), (640, 516), (676, 528)]:
    circle(px, py, 13, PINK)
circle(652, 560, 15, COFFEE, 0.85)            # ...coffee stain. Coincidence.
circle(622, 584, 8, COFFEE, 0.8)
circle(668, 586, 6, COFFEE, 0.8)

# ears
poly([(268, 300), (252, 142), (392, 224)], ORANGE)
poly([(572, 300), (588, 142), (448, 224)], ORANGE)
poly([(282, 272), (274, 182), (356, 230)], PINK)
poly([(558, 272), (566, 182), (484, 230)], PINK)

# head
circle(CAT_X, 392, 196, ORANGE)
ellipse(CAT_X, 470, 118, 82, CREAM)           # muzzle / chin
# forehead stripes
for sx, ln in [(356, 52), (420, 64), (484, 52)]:
    line(sx, 216, sx, 216 + ln, 17, ORANGE_D)
# cheek stripes
for sy in (428, 470):
    line(238, sy, 292, sy + 10, 13, ORANGE_D)
    line(602, sy, 548, sy + 10, 13, ORANGE_D)
# blush
ellipse(288, 478, 34, 20, PINK, 0.55)
ellipse(552, 478, 34, 20, PINK, 0.55)

# huge innocent eyes, staring straight at the viewer
for ex in (348, 492):
    ellipse(ex, 392, 60, 76, WHITE)
    ellipse(ex, 398, 40, 56, (52, 120, 74))   # green iris
    ellipse(ex, 400, 21, 38, INK)             # pupil
    circle(ex - 14, 368, 13, WHITE)           # sparkle
    circle(ex + 12, 424, 7, WHITE)
    arc(ex, 392, 60, 76, 195, 345, 9, INK)    # upper lid line
# raised, pleading brows
arc(348, 330, 52, 30, 205, 335, 11, ORANGE_D)
arc(492, 330, 52, 30, 205, 335, 11, ORANGE_D)

# tiny nose + small "o" of surprise
poly([(402, 462), (438, 462), (420, 484)], PINK)
ellipse(420, 516, 17, 21, (120, 52, 48))
ellipse(420, 522, 9, 11, (196, 102, 96))
# whiskers
for wy, dy in [(462, -14), (488, 2), (514, 18)]:
    line(316, wy, 196, wy + dy, 6, WHITE)
    line(524, wy, 612, wy + dy, 6, WHITE)

# halo of innocence (slightly tilted, of course)
arc(CAT_X, 140, 104, 30, 0, 360, 17, GOLD)
arc(CAT_X, 140, 104, 30, 180, 360, 17, (255, 216, 110))
for sx, sy in [(300, 84), (576, 96), (420, 58)]:
    line(sx - 16, sy, sx + 16, sy, 7, GOLD)
    line(sx, sy - 16, sx, sy + 16, 7, GOLD)

# ---- downsample 2x -> 1024 and write PNG (zlib + struct) ----
raw = bytearray()
for y in range(OUT_SIZE):
    raw.append(0)
    row0 = (2 * y) * W * 3
    row1 = (2 * y + 1) * W * 3
    for x in range(OUT_SIZE):
        i0 = row0 + 6 * x
        i1 = row1 + 6 * x
        raw.append((buf[i0] + buf[i0 + 3] + buf[i1] + buf[i1 + 3]) >> 2)
        raw.append((buf[i0 + 1] + buf[i0 + 4] + buf[i1 + 1] + buf[i1 + 4]) >> 2)
        raw.append((buf[i0 + 2] + buf[i0 + 5] + buf[i1 + 2] + buf[i1 + 5]) >> 2)


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", OUT_SIZE, OUT_SIZE, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
       + chunk(b"IEND", b""))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "out")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.png")
with open(out_path, "wb") as f:
    f.write(png)
print(f"wrote {out_path} ({OUT_SIZE}x{OUT_SIZE}, {len(png)} bytes)")
