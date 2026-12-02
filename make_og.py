#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Chai Caafi demo host (t_d9d62a9d, 2026-12-02).
Lane painter pattern (ortaya/pho-mai-mai lineage): hard text column (measured lines
end <= TEXT_RIGHT), art geometry >= ART_LEFT, asserted before save."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 742
ART_LEFT = 780
fails = []

BASE_HI = (42, 24, 16)    # deep espresso
BASE_LO = (20, 10, 7)
CREAM = (245, 237, 224)
ROSE = (217, 122, 146)
ROSE_DEEP = (192, 86, 114)
ROSE_LIT = (232, 183, 196)
PIST = (157, 184, 127)
GOLD = (217, 183, 106)
MUTED = (186, 160, 142)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=(2 if bold else 0) if "Avenir" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size):
    for cand in (
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf" if size >= 40 else "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "/System/Library/Fonts/Times.ttc",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(BASE_HI[0] + (BASE_LO[0] - BASE_HI[0]) * t)
    g = int(BASE_HI[1] + (BASE_LO[1] - BASE_HI[1]) * t)
    b = int(BASE_HI[2] + (BASE_LO[2] - BASE_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# rose rules top + bottom
d.rectangle([0, 0, W, 10], fill=ROSE)
d.rectangle([0, H - 10, W, H], fill=ROSE_DEEP)

# art: tall glass of pink Kashmiri chai + cream malai top, steam, pistachios, a die, a samosa
gcx = 985
d.polygon([(gcx - 62, 110), (gcx + 62, 110), (gcx + 44, 440), (gcx - 44, 440)], fill=CREAM, outline=ROSE_DEEP)
d.polygon([(gcx - 55, 148), (gcx + 55, 148), (gcx + 41, 430), (gcx - 41, 430)], fill=ROSE_DEEP)
# malai cream band
d.polygon([(gcx - 55, 148), (gcx + 55, 148), (gcx + 52, 190), (gcx - 52, 190)], fill=ROSE_LIT)
d.arc([gcx - 50, 172, gcx + 50, 212], start=20, end=160, fill=CREAM, width=6)
# pistachio garnish
for (px, py) in [(gcx - 28, 168), (gcx + 4, 174), (gcx + 30, 163), (gcx - 8, 158)]:
    d.ellipse([px - 7, py - 5, px + 7, py + 5], fill=PIST)
# steam curves
for (sx, col, w) in [(gcx - 26, ROSE_LIT, 8), (gcx + 6, (120, 70, 60), 7), (gcx + 36, ROSE_LIT, 8)]:
    pts = []
    for i in range(6):
        pts.append((sx + (14 if i % 2 else -14), 98 - i * 12))
    d.line(pts, fill=col, width=w, joint="curve")
if 98 - 5 * 12 - 14 < 20: fails.append("steam clipped top")
# saucer shadow
d.ellipse([gcx - 105, 442, gcx + 105, 474], fill=(10, 5, 4))
# die bottom-right
dx0, dy0, ds = gcx + 78, 398, 74
d.rectangle([dx0, dy0, dx0 + ds, dy0 + ds], fill=CREAM, outline=(20, 10, 7), width=5)
for (ox, oy) in [(0.27, 0.27), (0.73, 0.27), (0.5, 0.5), (0.27, 0.73), (0.73, 0.73)]:
    d.ellipse([dx0 + ox * ds - 7, dy0 + oy * ds - 7, dx0 + ox * ds + 7, dy0 + oy * ds + 7], fill=(20, 10, 7))
if dx0 + ds > W - 20: fails.append("die clipped right")
# samosa left of glass
sx0, sy0 = gcx - 190, 380
d.polygon([(sx0, sy0 + 66), (sx0 + 78, sy0 - 14), (sx0 + 132, sy0 + 66)], fill=GOLD, outline=(120, 70, 30))
d.line([(sx0 + 26, sy0 + 18), (sx0 + 34, sy0 + 62)], fill=(120, 70, 30), width=4)
d.line([(sx0 + 66, sy0 + 4), (sx0 + 66, sy0 + 62)], fill=(120, 70, 30), width=4)
d.line([(sx0 + 104, sy0 + 18), (sx0 + 96, sy0 + 62)], fill=(120, 70, 30), width=4)
if sx0 < ART_LEFT: fails.append("samosa crosses ART_LEFT")
# cardamom pods bottom
for (px, py, s) in [(gcx - 150, 520, 14), (gcx - 118, 540, 11), (gcx - 172, 552, 10)]:
    d.ellipse([px - s, py - int(s * 0.62), px + s, py + int(s * 0.62)], fill=PIST, outline=(70, 90, 50), width=3)
# rose sparks
for (px, py, r) in [(820, 96, 6), (1120, 140, 5), (860, 560, 5), (1140, 520, 6), (830, 300, 4)]:
    d.ellipse([px - r, py - r, px + r, py + r], fill=ROSE, fill2=None) if False else d.ellipse([px - r, py - r, px + r, py + r], fill=ROSE)

# text column
x = 72
def line(y, font, text, col, max_right):
    bb = d.textbbox((x, y), text, font=font)
    if bb[2] > max_right: fails.append(f"line past TEXT_RIGHT: {text!r} ({bb[2]}px)")
    d.text((x, y), text, font=font, fill=col)
    return bb

line(64, F(24, True), "NOW OPEN  ·  BOARD GAMES  ·  HALAL", ROSE_LIT, TEXT_RIGHT)
line(112, SERIF(104), "Chai Caafi", CREAM, TEXT_RIGHT)
line(240, SERIF(40), "Brews & Bites & Board Games", ROSE_LIT, TEXT_RIGHT)
line(316, F(26, True), "Inside the Historic Ashburn Mill", GOLD, TEXT_RIGHT)
line(360, F(26, True), "Ashburn, Virginia", GOLD, TEXT_RIGHT)
line(440, F(23), "Pink Kashmiri chai · cardamom lattes", MUTED, TEXT_RIGHT)
line(478, F(23), "Fresh samosas, bakes & halal bites", MUTED, TEXT_RIGHT)
line(536, F(21), "20704 Ashburn Road, Ashburn, VA 20147", MUTED, TEXT_RIGHT)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "B")
if fails:
    print("FAILS:"); [print(" -", f) for f in fails]; sys.exit(1)
print("paint asserts OK")
