#!/usr/bin/env python3
"""Draw 'The World in One Day' front page for Thursday 3 December 2026.

Final refreshed edition, rebuilt on 4 December from the full day's news.
A broadsheet front page at 1024x1024: masthead with the date, a lead story
on the third straight day of Russian strikes on Kyiv (the Obolon shopping
centre hit and 88 drones overnight), and five further panels for breadth —
Iran's Hormuz mine claim, the Gaza stabilisation force and flooded tents,
Nepal declaring 3,915 flood missing dead, November as the first month
above 2C warming, and Nvidia's chief grilled by US senators. Every panel
carries a short label a viewer can read at about 300 pixels across. All
drawing is deterministic: fixed geometry, no random input, so the PNG
bytes are the same on every run.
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
FLAME = (226, 110, 30)
EMBER = (246, 184, 64)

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


def drone(draw, cx, cy, scale=1.0):
    a = int(22 * scale)
    draw.line([cx - a, cy, cx + a, cy], fill=INK, width=4)
    draw.line([cx, cy - int(10 * scale), cx, cy + int(12 * scale)], fill=INK, width=4)
    for px in (cx - a, cx + a):
        draw.line([px - 8, cy - 6, px + 8, cy - 6], fill=INK, width=3)
    draw.ellipse([cx - 5, cy + 6, cx + 5, cy + 16], fill=INK)


img = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([36, 30, W - 36, 34], fill=RULE)
text_block(d, 36, 44, 'THE WORLD IN ONE DAY', font(SERIF_B, 58), INK, W - 72, align='center')
d.rectangle([36, 118, W - 36, 120], fill=RULE)
text_block(d, 36, 128, 'Thursday, 3 December 2026  ·  The day’s news in one picture', font(SANS_B, 21), NAVY, W - 72, align='center')
d.rectangle([36, 160, W - 36, 164], fill=RULE)

# ---------- lead story: Kyiv, third day ----------
LX, LY, LW, LH = 36, 180, 596, 470
panel(d, LX, LY, LW, LH, RED)
# scene: sky, skyline, shopping centre with roof fire, drones
SX, SY, SW, SH = LX + 18, LY + 18, LW - 36, 196
d.rectangle([SX, SY, SX + SW, SY + SH], fill=SKY)
ground = SY + SH - 30
d.rectangle([SX, ground, SX + SW, SY + SH], fill=(120, 116, 108))
for bx, bw, bh in [(10, 46, 82), (64, 36, 60), (108, 50, 96), (404, 42, 72), (454, 54, 104), (516, 38, 66)]:
    d.rectangle([SX + bx, ground - bh, SX + bx + bw, ground], fill=(88, 94, 106))
    for wy in range(ground - bh + 8, ground - 8, 16):
        for wx in range(SX + bx + 6, SX + bx + bw - 6, 14):
            d.rectangle([wx, wy, wx + 6, wy + 8], fill=(196, 204, 214))
# shopping centre: wide low block with a sign band and glass front
mx0, mx1 = SX + 170, SX + 392
mtop = ground - 86
d.rectangle([mx0, mtop, mx1, ground], fill=(214, 206, 188))
d.rectangle([mx0, mtop, mx1, mtop + 22], fill=NAVY)
text_block(d, mx0, mtop + 2, 'SHOPPING CENTRE', font(SANS_B, 17), (255, 255, 255), mx1 - mx0, align='center')
for gx in range(mx0 + 10, mx1 - 24, 28):
    d.rectangle([gx, mtop + 32, gx + 18, ground - 8], fill=(150, 176, 198))
# roof fire and smoke
for fx, fy, fr in [(mx0 + 52, mtop - 8, 15), (mx0 + 104, mtop - 20, 19), (mx0 + 156, mtop - 6, 13)]:
    d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=FLAME)
    d.ellipse([fx - fr // 2, fy - fr // 2, fx + fr // 2, fy + fr // 2], fill=EMBER)
for sx, sy, sr in [(mx0 + 84, mtop - 44, 20), (mx0 + 126, mtop - 62, 26), (mx0 + 172, mtop - 78, 30)]:
    d.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2], fill=SMOKE)
drone(d, SX + 452, SY + 34)
drone(d, SX + 88, SY + 26, scale=0.7)
d.line([SX + 396, SY + 78, SX + 448, SY + 44], fill=(150, 150, 150), width=2)

kicker(d, LX + 18, LY + 226, 'UKRAINE — KYIV, THIRD DAY OF STRIKES', RED)
hy = text_block(d, LX + 18, LY + 252, 'Third day of strikes: 6 dead around Kyiv as drone hits Obolon mall', font(SERIF_B, 26), INK, LW - 36)
text_block(d, LX + 18, hy + 4, 'Russia launched 88 drones overnight; Ukraine said 76 were downed or jammed. A morning strike on an Obolon shopping centre killed at least four people, and officials later put the Kyiv-area toll at six dead and 53 injured. Berlin summoned Russia’s ambassador over Wednesday’s embassy damage, as NATO allies stayed split over intercepting Russian missiles over Ukraine.', font(SANS, 16), (52, 50, 46), LW - 36)

# ---------- right column ----------
RX, RW = 652, 336
# Hormuz
HY2 = 180
panel(d, RX, HY2, RW, 228, NAVY)
hx, hyy = RX + 20, HY2 + 18
# sea, tanker, mine, blast
d.rectangle([hx, hyy + 62, hx + 296, hyy + 104], fill=SEA)
d.polygon([(hx + 36, hyy + 62), (hx + 210, hyy + 62), (hx + 192, hyy + 84), (hx + 56, hyy + 84)], fill=(52, 56, 64))
d.rectangle([hx + 168, hyy + 34, hx + 196, hyy + 62], fill=(240, 236, 226))
d.rectangle([hx + 62, hyy + 44, hx + 160, hyy + 62], fill=(150, 60, 44))
for wx in range(hx + 8, hx + 290, 26):
    d.arc([wx, hyy + 88, wx + 22, hyy + 100], 0, 180, fill=(240, 248, 252), width=2)
# spiked mine with explosion star beside the hull
cxm, cym = hx + 238, hyy + 66
for ang in range(0, 360, 45):
    import math
    ex = cxm + int(20 * math.cos(math.radians(ang)))
    ey = cym + int(20 * math.sin(math.radians(ang)))
    d.line([cxm, cym, ex, ey], fill=INK, width=3)
d.ellipse([cxm - 11, cym - 11, cxm + 11, cym + 11], fill=INK)
d.ellipse([cxm - 30, cym - 18, cxm - 10, cym + 2], fill=FLAME)
d.ellipse([cxm - 24, cym - 12, cxm - 16, cym - 4], fill=EMBER)
kicker(d, RX + 18, HY2 + 128, 'IRAN — STRAIT OF HORMUZ', NAVY)
ty = text_block(d, RX + 18, HY2 + 150, 'Iran says tanker hit mine in Strait of Hormuz', font(SERIF_B, 20), INK, RW - 36)
text_block(d, RX + 18, ty + 2, 'Fifth such claim in two days; unconfirmed', font(SANS, 14), (52, 50, 46), RW - 36)

# Gaza
GY = 424
panel(d, RX, GY, RW, 226, OLIVE)
gx, gy = RX + 20, GY + 18
# flooded tents under rain
d.rectangle([gx, gy + 66, gx + 296, gy + 104], fill=(120, 164, 196))
for tx, tw, th in [(16, 72, 44), (104, 84, 52), (204, 72, 44)]:
    d.polygon([(gx + tx, gy + 70), (gx + tx + tw // 2, gy + 70 - th), (gx + tx + tw, gy + 70)], fill=(232, 226, 210))
    d.polygon([(gx + tx + tw // 2 - 10, gy + 70), (gx + tx + tw // 2, gy + 70 - th + 18), (gx + tx + tw // 2 + 10, gy + 70)], fill=(90, 86, 76))
for rx in range(gx + 10, gx + 292, 22):
    d.line([rx, gy + 2, rx - 6, gy + 16], fill=(90, 130, 170), width=2)
for wx in range(gx + 8, gx + 290, 26):
    d.arc([wx, gy + 78, wx + 22, gy + 90], 0, 180, fill=(240, 248, 252), width=2)
kicker(d, RX + 18, GY + 126, 'GAZA', OLIVE)
ty = text_block(d, RX + 18, GY + 148, '500 troops to deploy to Rafah within 60 days', font(SERIF_B, 20), INK, RW - 36)
text_block(d, RX + 18, ty + 2, 'Rain floods tents; boy, 5, drowned — UN', font(SANS, 14), (52, 50, 46), RW - 36)

# ---------- bottom row ----------
BY = 666
# Nepal
panel(d, 36, BY, 306, 250, TEAL)
nx0, ny0 = 36 + 18, BY + 18
# Himalaya peaks over a flooded valley
d.rectangle([nx0, ny0 + 78, nx0 + 270, ny0 + 110], fill=(120, 164, 196))
d.polygon([(nx0 + 6, ny0 + 82), (nx0 + 66, ny0 + 8), (nx0 + 126, ny0 + 82)], fill=(104, 116, 132))
d.polygon([(nx0 + 48, ny0 + 30), (nx0 + 66, ny0 + 8), (nx0 + 84, ny0 + 30), (nx0 + 74, ny0 + 24), (nx0 + 66, ny0 + 34), (nx0 + 58, ny0 + 24)], fill=(255, 255, 255))
d.polygon([(nx0 + 96, ny0 + 82), (nx0 + 164, ny0 + 18), (nx0 + 232, ny0 + 82)], fill=(88, 100, 118))
d.polygon([(nx0 + 148, ny0 + 38), (nx0 + 164, ny0 + 18), (nx0 + 180, ny0 + 38), (nx0 + 171, ny0 + 32), (nx0 + 164, ny0 + 42), (nx0 + 157, ny0 + 32)], fill=(255, 255, 255))
d.polygon([(nx0 + 196, ny0 + 82), (nx0 + 238, ny0 + 36), (nx0 + 268, ny0 + 82)], fill=(104, 116, 132))
for wx in range(nx0 + 8, nx0 + 262, 26):
    d.arc([wx, ny0 + 88, wx + 22, ny0 + 100], 0, 180, fill=(240, 248, 252), width=2)
kicker(d, 54, BY + 142, 'NEPAL', TEAL)
ty = text_block(d, 54, BY + 166, 'Nepal declares 3,915 flood missing dead', font(SERIF_B, 21), INK, 270)
text_block(d, 54, ty + 2, 'August glacier-flood toll passes 5,000', font(SANS, 14), (52, 50, 46), 270)

# Climate
panel(d, 358, BY, 306, 250, RED)
cx0, cy0 = 358 + 18, BY + 18
# thermometer beside a hot globe disc
d.ellipse([cx0 + 128, cy0 + 6, cx0 + 238, cy0 + 116], fill=(214, 120, 60))
d.ellipse([cx0 + 128, cy0 + 6, cx0 + 238, cy0 + 116], outline=(160, 70, 30), width=3)
d.arc([cx0 + 148, cy0 + 10, cx0 + 218, cy0 + 112], 90, 270, fill=(160, 70, 30), width=2)
d.line([cx0 + 133, cy0 + 40, cx0 + 233, cy0 + 40], fill=(160, 70, 30), width=2)
d.line([cx0 + 133, cy0 + 82, cx0 + 233, cy0 + 82], fill=(160, 70, 30), width=2)
d.rectangle([cx0 + 52, cy0 + 6, cx0 + 66, cy0 + 92], outline=INK, width=3)
d.rectangle([cx0 + 55, cy0 + 26, cx0 + 63, cy0 + 92], fill=RED)
d.ellipse([cx0 + 42, cy0 + 86, cx0 + 76, cy0 + 120], fill=RED)
d.ellipse([cx0 + 42, cy0 + 86, cx0 + 76, cy0 + 120], outline=INK, width=3)
for tyv in (18, 38, 58, 78):
    d.line([cx0 + 66, cy0 + tyv, cx0 + 78, cy0 + tyv], fill=INK, width=2)
text_block(d, cx0 + 128, cy0 + 44, '+2.05°C', font(SANS_B, 24), (255, 255, 255), 110, align='center')
kicker(d, 376, BY + 142, 'CLIMATE — WMO', RED)
ty = text_block(d, 376, BY + 166, 'November first month above 2°C warming', font(SERIF_B, 21), INK, 270)
text_block(d, 376, ty + 2, 'Record heat as super El Niño peaks', font(SANS, 14), (52, 50, 46), 270)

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
kicker(d, 698, BY + 140, 'TECHNOLOGY — WASHINGTON', PLUM)
ty = text_block(d, 698, BY + 162, 'Senators grill Nvidia chief over China chips', font(SERIF_B, 20), INK, 272)
text_block(d, 698, ty + 2, 'Admits computers smuggled in with its chips', font(SANS, 14), (52, 50, 46), 272)

# ---------- footer ----------
d.rectangle([36, 932, W - 36, 936], fill=RULE)
text_block(d, 36, 946, 'Also today: Suspected Boko Haram ambush kills nine travellers in Borno  ·  Eisenkot back on track to unseat Netanyahu  ·  Denmark signs French nuclear-deterrence declaration  ·  Houthi missile debris injures four in Riyadh', font(SANS, 17), (52, 50, 46), W - 72, align='center')
text_block(d, 36, 992, 'THE WORLD IN ONE DAY · THURSDAY, 3 DECEMBER 2026', font(SANS_B, 15), MUTED, W - 72, align='center')

img.save('/home/hatch/workspace/makefun-bounty/world-in-one-day-20261203/entry.png', optimize=True)
print('saved')
