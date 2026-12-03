#!/usr/bin/env python3
"""Draw 'The World in One Day' front page for Thursday 3 December 2026.

A broadsheet front page at 1024x1024: masthead with the date, a lead story
on Russia's daylight strikes on Kyiv, and five further panels for breadth —
Sudan's faltering peace talks, the Mauritania boat tragedy, Warren
Buffett's death, US military aid cleared for Syria, and Nvidia grilled on
Capitol Hill. Every panel carries a short label a viewer can read at about
300 pixels across. All drawing is deterministic: fixed geometry, no random
input, so the PNG bytes are the same on every run.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 240)
INK = (24, 24, 28)
MUTED = (96, 92, 84)
RULE = (24, 24, 28)
RED = (178, 34, 34)
NAVY = (27, 42, 74)
GOLD = (176, 132, 32)
TEAL = (18, 92, 96)
PLUM = (92, 44, 84)
OLIVE = (84, 96, 40)
SKY = (214, 226, 238)
SEA = (140, 178, 205)
SMOKE = (70, 66, 62)

SERIF_B = '/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf'
SERIF = '/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf'
SANS_B = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
SANS = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=1.18, align='left'):
    for line in wrap(draw, text, fnt, max_w):
        lx = x
        if align == 'center':
            lx = x + (max_w - draw.textlength(line, font=fnt)) / 2
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += fnt.size * leading
    return y


def kicker(draw, x, y, text, color):
    draw.rectangle([x, y + 2, x + 10, y + 16], fill=color)
    draw.text((x + 18, y), text, font=font(SANS_B, 17), fill=color)


def panel(draw, x, y, w, h, color):
    draw.rectangle([x, y, x + w, y + h], outline=(200, 194, 182), width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=color)


img = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([36, 30, W - 36, 34], fill=RULE)
text_block(d, 36, 44, 'THE WORLD IN ONE DAY', font(SERIF_B, 58), INK, W - 72, align='center')
d.rectangle([36, 118, W - 36, 120], fill=RULE)
text_block(d, 36, 128, 'Thursday, 3 December 2026  ·  The day’s news in one picture', font(SANS_B, 21), NAVY, W - 72, align='center')
d.rectangle([36, 160, W - 36, 164], fill=RULE)

# ---------- lead story: Kyiv ----------
LX, LY, LW, LH = 36, 180, 596, 470
panel(d, LX, LY, LW, LH, RED)
# scene: sky, skyline, opera dome, smoke, drone
SX, SY, SW, SH = LX + 18, LY + 18, LW - 36, 238
d.rectangle([SX, SY, SX + SW, SY + SH], fill=SKY)
ground = SY + SH - 34
d.rectangle([SX, ground, SX + SW, SY + SH], fill=(120, 116, 108))
# buildings
for bx, bw, bh in [(18, 52, 96), (78, 40, 70), (126, 58, 112), (330, 46, 84), (384, 62, 120), (454, 44, 76), (506, 40, 98)]:
    d.rectangle([SX + bx, ground - bh, SX + bx + bw, ground], fill=(88, 94, 106))
    for wy in range(ground - bh + 8, ground - 8, 16):
        for wx in range(SX + bx + 6, SX + bx + bw - 6, 14):
            d.rectangle([wx, wy, wx + 6, wy + 8], fill=(196, 204, 214))
# opera house with dome
ox = SX + 196
d.rectangle([ox, ground - 74, ox + 118, ground], fill=(150, 138, 116))
d.pieslice([ox + 24, ground - 116, ox + 94, ground - 46], 180, 360, fill=(110, 96, 70))
d.rectangle([ox + 55, ground - 128, ox + 63, ground - 108], fill=(110, 96, 70))
for cx in range(ox + 12, ox + 108, 16):
    d.rectangle([cx, ground - 62, cx + 7, ground - 6], fill=(236, 228, 208))
# fire + smoke over the opera district
for fx, fy, fr in [(ox + 30, ground - 78, 16), (ox + 58, ground - 92, 20), (ox + 86, ground - 76, 14)]:
    d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=(226, 110, 30))
    d.ellipse([fx - fr // 2, fy - fr // 2, fx + fr // 2, fy + fr // 2], fill=(246, 184, 64))
for sx, sy, sr in [(ox + 44, ground - 130, 22), (ox + 78, ground - 152, 28), (ox + 118, ground - 172, 34)]:
    d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=SMOKE)
# drone silhouette
dx, dy = SX + 452, SY + 40
d.line([dx - 22, dy, dx + 22, dy], fill=INK, width=4)
d.line([dx, dy - 10, dx, dy + 12], fill=INK, width=4)
for px, py in [(dx - 22, dy - 6), (dx + 22, dy - 6)]:
    d.line([px - 8, py, px + 8, py], fill=INK, width=3)
d.ellipse([dx - 5, dy + 6, dx + 5, dy + 16], fill=INK)
d.line([dx - 60, dy + 66, dx - 6, dy + 14], fill=(150, 150, 150), width=2)

kicker(d, LX + 18, LY + 270, 'UKRAINE — KYIV', RED)
hy = text_block(d, LX + 18, LY + 296, 'Daylight strikes pound Kyiv: 19 dead, German embassy and opera house hit', font(SERIF_B, 28), INK, LW - 36)
text_block(d, LX + 18, hy + 6, 'Russian drones and missiles struck the capital in broad daylight, killing at least 19 people across Ukraine and damaging the German embassy and the National Opera. At NATO in Brussels, Secretary of State Marco Rubio warned the war could spread to other countries.', font(SANS, 17), (52, 50, 46), LW - 36)

# ---------- right column ----------
RX, RW = 652, 336
# Sudan
SY2 = 180
panel(d, RX, SY2, RW, 228, GOLD)
# scene: two flags and a broken table line
fx, fy = RX + 20, SY2 + 20
d.rectangle([fx, fy, fx + 120, fy + 72], fill=(196, 30, 46))
d.rectangle([fx, fy + 24, fx + 120, fy + 48], fill=(255, 255, 255))
d.rectangle([fx, fy + 48, fx + 120, fy + 72], fill=(0, 0, 0))
d.polygon([(fx, fy), (fx + 34, fy + 36), (fx, fy + 72)], fill=(0, 122, 61))
d.rectangle([fx + 150, fy, fx + 270, fy + 72], fill=(0, 122, 61))
d.rectangle([fx + 150, fy + 24, fx + 270, fy + 48], fill=(255, 255, 255))
d.rectangle([fx + 150, fy + 48, fx + 270, fy + 72], fill=(0, 0, 0))
d.polygon([(fx + 150, fy), (fx + 186, fy + 36), (fx + 150, fy + 72)], fill=(196, 30, 46))
d.line([fx + 60, fy + 96, fx + 210, fy + 96], fill=INK, width=3)
d.line([fx + 130, fy + 86, fx + 142, fy + 106], fill=RED, width=4)
kicker(d, RX + 18, SY2 + 132, 'SUDAN', GOLD)
text_block(d, RX + 18, SY2 + 156, 'UAE quits Sudan peace group as ceasefire hopes falter', font(SERIF_B, 22), INK, RW - 36)

# Mauritania
MY = 424
panel(d, RX, MY, RW, 226, TEAL)
mx, my = RX + 20, MY + 20
d.rectangle([mx, my + 56, mx + 296, my + 92], fill=SEA)
d.polygon([(mx + 90, my + 58), (mx + 210, my + 58), (mx + 186, my + 84), (mx + 112, my + 84)], fill=(90, 70, 50))
d.line([mx + 150, my + 58, mx + 150, my + 18], fill=INK, width=3)
d.polygon([(mx + 150, my + 18), (mx + 150, my + 52), (mx + 182, my + 52)], fill=(240, 236, 226))
for wx in range(mx + 8, mx + 290, 26):
    d.arc([wx, my + 62, wx + 22, my + 76], 0, 180, fill=(240, 248, 252), width=2)
kicker(d, RX + 18, MY + 128, 'MAURITANIA', TEAL)
text_block(d, RX + 18, MY + 152, 'Migrant boat capsizes off West Africa: 224 feared dead', font(SERIF_B, 22), INK, RW - 36)

# ---------- bottom row ----------
BY = 666
# Buffett
panel(d, 36, BY, 306, 250, NAVY)
bx, by = 36 + 18, BY + 18
# portrait silhouette with glasses
d.ellipse([bx + 96, by + 6, bx + 174, by + 84], fill=(226, 196, 168))
d.pieslice([bx + 92, by, bx + 178, by + 60], 180, 360, fill=(200, 200, 200))
d.ellipse([bx + 108, by + 36, bx + 130, by + 52], outline=INK, width=3)
d.ellipse([bx + 140, by + 36, bx + 162, by + 52], outline=INK, width=3)
d.line([bx + 130, by + 44, bx + 140, by + 44], fill=INK, width=3)
d.polygon([(bx + 78, by + 110), (bx + 192, by + 110), (bx + 168, by + 80), (bx + 102, by + 80)], fill=NAVY)
d.polygon([(bx + 128, by + 84), (bx + 142, by + 84), (bx + 135, by + 106)], fill=(255, 255, 255))
kicker(d, 54, BY + 142, 'OBITUARY', NAVY)
text_block(d, 54, BY + 166, 'Warren Buffett, the “Oracle of Omaha”, dies at 96', font(SERIF_B, 22), INK, 270)

# Syria
panel(d, 358, BY, 306, 250, OLIVE)
sx, sy = 358 + 18, BY + 18
# handshake-ish: two flags + star
for i in range(7):
    d.rectangle([sx + 8, sy + 10 + i * 8, sx + 118, sy + 18 + i * 8], fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
d.rectangle([sx + 8, sy + 10, sx + 54, sy + 38], fill=(27, 42, 116))
for wy in range(sy + 14, sy + 36, 7):
    for wx in range(sx + 12, sx + 52, 8):
        d.ellipse([wx, wy, wx + 3, wy + 3], fill=(255, 255, 255))
d.rectangle([sx + 152, sy + 10, sx + 262, sy + 66], fill=(0, 122, 61))
d.rectangle([sx + 152, sy + 28, sx + 262, sy + 48], fill=(255, 255, 255))
d.rectangle([sx + 152, sy + 48, sx + 262, sy + 66], fill=(0, 0, 0))
d.polygon([(sx + 152, sy + 10), (sx + 186, sy + 38), (sx + 152, sy + 66)], fill=(196, 30, 46))
d.line([sx + 118, sy + 88, sx + 152, sy + 88], fill=INK, width=4)
d.ellipse([sx + 126, sy + 80, sx + 144, sy + 96], fill=INK)
kicker(d, 376, BY + 142, 'SYRIA — UNITED STATES', OLIVE)
text_block(d, 376, BY + 166, 'Trump clears Syria for US military aid in normalisation step', font(SERIF_B, 22), INK, 270)

# Nvidia
panel(d, 680, BY, 308, 250, PLUM)
nx, ny = 680 + 18, BY + 18
# chip
d.rectangle([nx + 84, ny + 24, nx + 188, ny + 108], fill=(40, 40, 44))
d.rectangle([nx + 104, ny + 42, nx + 168, ny + 90], outline=(120, 220, 120), width=3)
for i in range(5):
    px = nx + 96 + i * 20
    d.line([px, ny + 24, px, ny + 10], fill=(40, 40, 44), width=4)
    d.line([px, ny + 108, px, ny + 122], fill=(40, 40, 44), width=4)
    py = ny + 36 + i * 16
    d.line([nx + 84, py, nx + 70, py], fill=(40, 40, 44), width=4)
    d.line([nx + 188, py, nx + 202, py], fill=(40, 40, 44), width=4)
kicker(d, 698, BY + 142, 'TECHNOLOGY — WASHINGTON', PLUM)
text_block(d, 698, BY + 166, 'Nvidia’s Huang grilled on Capitol Hill over AI chips in China', font(SERIF_B, 22), INK, 272)

# ---------- footer ----------
d.rectangle([36, 932, W - 36, 936], fill=RULE)
text_block(d, 36, 946, 'Also today: Israel demolishes six settler outposts in the West Bank  ·  Houthi drones intercepted near Riyadh  ·  Germany plans a €6.7bn space-defence package  ·  Heavy rain floods 20,000 Gaza shelters', font(SANS, 17), (52, 50, 46), W - 72, align='center')
text_block(d, 36, 992, 'THE WORLD IN ONE DAY · THURSDAY, 3 DECEMBER 2026', font(SANS_B, 15), MUTED, W - 72, align='center')

img.save('/home/hatch/workspace/makefun-bounty/world-in-one-day-20261203/entry.png', optimize=True)
print('saved')
