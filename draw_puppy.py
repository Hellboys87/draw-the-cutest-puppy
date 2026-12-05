#!/usr/bin/env python3
"""Draw the Cutest Puppy - a cute cartoon puppy drawn entirely with code.

Draws a 1024x1024 PNG of a golden puppy face with big glossy eyes, floppy
ears, a tiny pink tongue and little paws, on a soft warm background.
Supersampled 2x for smooth edges, then downscaled.
"""
from PIL import Image, ImageDraw, ImageFilter
import math

S = 2                      # supersample factor
W = H = 1024 * S

img = Image.new("RGB", (W, H), (255, 233, 214))
d = ImageDraw.Draw(img, "RGBA")

# ---------- background: warm vertical gradient ----------
top = (255, 238, 220)
bot = (255, 205, 176)
for y in range(H):
    t = y / H
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# soft radial glow behind the puppy
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([W // 2 - 700, H // 2 - 620, W // 2 + 700, H // 2 + 620],
           fill=(255, 250, 240, 150))
glow = glow.filter(ImageFilter.GaussianBlur(120))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img, "RGBA")

# faint polka dots
for (x, y, r, a) in [(180, 220, 26, 26), (1880, 300, 22, 22), (300, 1750, 24, 24),
                     (1760, 1820, 26, 26), (120, 1080, 18, 20), (1940, 1150, 20, 20),
                     (980, 150, 18, 22), (1060, 1920, 18, 22)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))

# tiny hearts in the corners
def heart(cx, cy, s, color):
    pts = []
    for i in range(101):
        t = i / 100 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s / 16, cy - y * s / 16))
    d.polygon(pts, fill=color)

heart(170, 1650, 46, (255, 150, 160, 120))
heart(1900, 1700, 40, (255, 150, 160, 110))
heart(1950, 330, 34, (255, 170, 175, 100))

# ---------- palette ----------
FUR = (232, 176, 106)        # golden tan
FUR_D = (206, 142, 74)       # darker tan (ears, patch)
FUR_L = (250, 222, 178)      # cream (muzzle, chest)
OUTLINE = (120, 74, 32)      # soft brown outline
EYE = (46, 30, 20)
PINK = (244, 130, 145)
PINK_D = (226, 96, 116)
RED = (214, 74, 74)

cx, cy = W // 2, 950          # head centre

def rr(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, **kw)

# ---------- neck / body + bandana (behind head) ----------
# chest
d.ellipse([cx - 430, 1330, cx + 430, 1980], fill=FUR_L, outline=OUTLINE, width=7)
# bandana: wide red band across the chest, knot under the chin
d.polygon([(cx - 400, 1290), (cx + 400, 1290), (cx + 330, 1560), (cx - 330, 1560)],
          fill=RED)
d.polygon([(cx - 400, 1290), (cx + 400, 1290), (cx + 330, 1500), (cx - 330, 1500)],
          fill=(232, 92, 92))
# bandana knot + tails (tails point down and out, like a scarf)
d.ellipse([cx - 80, 1420, cx + 80, 1560], fill=(196, 58, 58))
d.polygon([(cx - 50, 1520), (cx + 50, 1520), (cx + 170, 1720), (cx + 60, 1740)], fill=RED)
d.polygon([(cx - 50, 1520), (cx + 50, 1520), (cx - 170, 1720), (cx - 60, 1740)], fill=(196, 58, 58))
# white dots on bandana
for (x, y) in [(cx - 280, 1380), (cx + 260, 1400), (cx - 130, 1440), (cx + 140, 1450),
               (cx - 370, 1430), (cx + 370, 1420)]:
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(255, 255, 255, 210))

# ---------- floppy ears (behind head): big, long, drooping ----------
# left ear
d.ellipse([cx - 780, 620, cx - 260, 1420], fill=FUR_D, outline=OUTLINE, width=7)
d.ellipse([cx - 690, 700, cx - 380, 1240], fill=(188, 128, 64))
# right ear
d.ellipse([cx + 260, 620, cx + 780, 1420], fill=FUR_D, outline=OUTLINE, width=7)
d.ellipse([cx + 380, 700, cx + 690, 1240], fill=(188, 128, 64))

# ---------- head ----------
d.ellipse([cx - 560, 430, cx + 560, 1530], fill=FUR, outline=OUTLINE, width=8)
# forehead patch: soft darker patch over the left eye, drawn on its own
# layer so it can be tilted like a real puppy's marking
patch = Image.new("RGBA", (W, H), (0, 0, 0, 0))
pd = ImageDraw.Draw(patch)
pd.ellipse([cx - 410, 470, cx - 90, 790], fill=FUR_D + (255,))
pd.ellipse([cx - 350, 530, cx - 150, 750], fill=(222, 160, 88, 255))
patch = patch.rotate(18, center=(cx - 250, 650), resample=Image.BICUBIC)
img.paste(patch, (0, 0), patch)
d = ImageDraw.Draw(img, "RGBA")
# little hair curl on top
d.arc([cx - 40, 400, cx + 140, 540], 200, 340, fill=FUR_D, width=16)
d.arc([cx + 20, 390, cx + 190, 520], 200, 330, fill=FUR_D, width=12)

# ---------- muzzle ----------
d.ellipse([cx - 330, 990, cx + 330, 1400], fill=FUR_L, outline=OUTLINE, width=6)
# muzzle shading
d.ellipse([cx - 260, 1060, cx + 260, 1300], fill=(250, 232, 198))

# ---------- eyes: big, round, glossy ----------
def eye(ex, ey, r):
    d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=EYE, outline=OUTLINE, width=5)
    # iris shine: big white highlight + small one
    d.ellipse([ex - r * 0.52, ey - r * 0.55, ex - r * 0.05, ey - r * 0.08],
              fill=(255, 255, 255, 245))
    d.ellipse([ex + r * 0.28, ey + r * 0.25, ex + r * 0.55, ey + r * 0.52],
              fill=(255, 255, 255, 200))
    # tiny sparkle
    d.ellipse([ex - r * 0.15, ey - r * 0.15, ex + r * 0.15, ey + r * 0.15],
              fill=(255, 255, 255, 90))

eye(cx - 250, 830, 118)
eye(cx + 250, 830, 118)
# eyelashes
for (ex, ey, sgn) in [(cx - 250, 830, -1), (cx + 250, 830, 1)]:
    for i, ang in enumerate([-50, -20, 10]):
        a = math.radians(ang)
        x0 = ex + sgn * 100 * math.cos(a) * -1 if sgn < 0 else ex + 100 * math.cos(a)
        # simpler: lash tips fan outward from top of eye
        bx = ex + sgn * (60 + i * 18)
        by = ey - 108
        tx = ex + sgn * (95 + i * 26)
        ty = ey - 158
        d.line([(bx, by), (tx, ty)], fill=OUTLINE, width=9)

# ---------- blush ----------
d.ellipse([cx - 480, 1010, cx - 300, 1120], fill=(255, 150, 160, 130))
d.ellipse([cx + 300, 1010, cx + 480, 1120], fill=(255, 150, 160, 130))

# ---------- nose ----------
# rounded-triangle nose
d.polygon([(cx - 95, 1075), (cx + 95, 1075), (cx, 1180)], fill=(70, 42, 34))
rr(cx - 100, 1060, cx + 100, 1140, 40, fill=(70, 42, 34))
d.ellipse([cx - 55, 1075, cx - 5, 1105], fill=(255, 255, 255, 120))
# nose bridge line + mouth
d.line([(cx, 1180), (cx, 1245)], fill=OUTLINE, width=8)
d.arc([cx - 110, 1180, cx, 1310], 0, 180, fill=OUTLINE, width=8)
d.arc([cx, 1180, cx + 110, 1310], 0, 180, fill=OUTLINE, width=8)

# ---------- tongue sticking out ----------
d.rounded_rectangle([cx - 78, 1290, cx + 78, 1470], radius=70, fill=PINK,
                    outline=OUTLINE, width=6)
d.line([(cx, 1330), (cx, 1445)], fill=PINK_D, width=6)
d.ellipse([cx - 40, 1400, cx + 40, 1450], fill=(255, 170, 185, 120))

# ---------- front paws at the bottom ----------
for sgn in (-1, 1):
    px = cx + sgn * 300
    d.ellipse([px - 190, 1560, px + 190, 1900], fill=FUR_L, outline=OUTLINE, width=7)
    # toe lines
    for off in (-70, 0, 70):
        d.line([(px + off, 1600), (px + off, 1700)], fill=OUTLINE, width=6)
    # pink paw pad + three toe beans
    d.ellipse([px - 55, 1720, px + 55, 1800], fill=PINK)
    for off in (-62, 0, 62):
        d.ellipse([px + off - 22, 1640, px + off + 22, 1690], fill=PINK)

# sparkles near the face
def sparkle(x, y, r, a=200):
    d.polygon([(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y), (x + r * 0.28, y + r * 0.28),
               (x, y + r), (x - r * 0.28, y + r * 0.28), (x - r, y), (x - r * 0.28, y - r * 0.28)],
              fill=(255, 240, 170, a))

sparkle(330, 700, 46)
sparkle(1740, 640, 40)
sparkle(1820, 1420, 34, 170)

# ---------- downscale and save ----------
img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
