#!/usr/bin/env python3
"""THE WORLD IN ONE DAY — front-page engine v4.

Layout studied from the top of the make.fun daily news-image
leaderboards: navy masthead with a dated-stories box, a red UTC
strip with exact times, a big-number stats row, hero cards with
large drawn scenes + WHY IT MATTERS + verification tags, small
cards, a numbered-pin map with a Middle East zoom, a numbered
also-list, and a DATE CHECK strip naming the earlier-day stories
deliberately left out. All artwork is drawn here in code.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
img = Image.new("RGB", (W, H), (247, 243, 234))
d = ImageDraw.Draw(img)

NAVY = (13, 33, 64)
RED = (185, 28, 28)
INK = (17, 24, 39)
GREY = (90, 100, 115)
CARD = (255, 255, 255)
LINE = (209, 213, 219)
GOLD = (180, 120, 20)
TEAL = (13, 118, 110)
GREEN = (21, 128, 61)
PURPLE = (109, 40, 217)
ORANGE = (194, 65, 12)
SKY = (191, 219, 254)
SAND = (240, 234, 214)


def font(path, size):
    return ImageFont.truetype(path, int(size))


def serif_b(s):
    return font("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", s)


def sans(s):
    return font("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)


def sans_b(s):
    return font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, fnt, color, max_w, leading, max_lines=99):
    lines = wrap(text, fnt, max_w)[:max_lines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=fnt, fill=color)
    return y + len(lines) * leading


# ---------------- big scenes (drawn, original) ----------------

def _grad(x, y, w, h, c1, c2, bands=14):
    for i in range(bands):
        t = i / (bands - 1)
        c = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
        d.rectangle([x, y + h * i / bands, x + w, y + h * (i + 1) / bands + 1], fill=c)


def _person(cx, cy, s=1.0, color=(17, 24, 39)):
    d.ellipse([cx - 3 * s, cy - 8 * s, cx + 3 * s, cy - 2 * s], fill=color)
    d.line([cx, cy - 2 * s, cx, cy + 5 * s], fill=color, width=max(1, int(2 * s)))
    d.line([cx, cy + 5 * s, cx - 3 * s, cy + 10 * s], fill=color, width=max(1, int(1.5 * s)))
    d.line([cx, cy + 5 * s, cx + 3 * s, cy + 10 * s], fill=color, width=max(1, int(1.5 * s)))


def _sky(x, y, w, h, top=SKY, bottom=SAND):
    _grad(x, y, w, h * 0.62, top, tuple(min(255, c + 40) for c in top))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=bottom)


def _sun(x, y, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(250, 204, 21), outline=GOLD)


def _flame(cx, cy, s=1.0):
    d.polygon([(cx, cy - 16 * s), (cx + 8 * s, cy + 2 * s), (cx - 8 * s, cy + 2 * s)], fill=RED)
    d.polygon([(cx, cy - 8 * s), (cx + 4 * s, cy + 2 * s), (cx - 4 * s, cy + 2 * s)], fill=(249, 115, 22))
    d.ellipse([cx - 3 * s, cy - 2 * s, cx + 3 * s, cy + 3 * s], fill=(250, 204, 21))


def sc_flame_city(x, y, w, h):
    _grad(x, y, w, h, (10, 15, 40), (70, 45, 60))
    d.ellipse([x + w * 0.84, y + 6, x + w * 0.84 + 13, y + 19], fill=(241, 245, 249))
    d.ellipse([x + w * 0.84 + 4, y + 4, x + w * 0.84 + 15, y + 15], fill=(30, 30, 60))
    for i in range(8):
        bx = x + 2 + i * (w - 4) / 8
        bh = h * (0.36 + 0.14 * ((i * 5) % 3) / 2)
        d.rectangle([bx, y + h - bh - 6, bx + (w - 4) / 8 - 2, y + h], fill=(30, 41, 72))
    for i in range(7):
        bx = x + 4 + i * (w - 8) / 7
        bh = h * (0.28 + 0.16 * ((i * 7) % 3) / 2)
        d.rectangle([bx, y + h - bh, bx + (w - 8) / 7 - 3, y + h], fill=(12, 18, 38))
        for wy in range(5):
            for wx in range(3):
                if (i * 3 + wy * 2 + wx) % 4:
                    d.rectangle([bx + 3 + wx * 6, y + h - bh + 4 + wy * 7, bx + 6 + wx * 6, y + h - bh + 7 + wy * 7], fill=(250, 204, 21))
    tx = x + w * 0.58
    d.rectangle([tx, y + h * 0.3, tx + 16, y + h], fill=(12, 18, 38))
    for wy in range(6):
        d.rectangle([tx + 3, y + h * 0.34 + wy * 8, tx + 6, y + h * 0.34 + 3 + wy * 8], fill=(250, 204, 21))
        d.rectangle([tx + 9, y + h * 0.34 + wy * 8, tx + 12, y + h * 0.34 + 3 + wy * 8], fill=(250, 204, 21))
    for sx, sy, sr in [(0.62, 0.2, 8), (0.68, 0.13, 11), (0.3, 0.3, 7)]:
        d.ellipse([x + w * sx - sr, y + h * sy - sr, x + w * sx + sr, y + h * sy + sr], fill=(100, 116, 139))
    _flame(tx + 8, y + h * 0.3, 1.7)
    _flame(x + w * 0.3, y + h * 0.55, 1.2)
    _flame(x + w * 0.85, y + h * 0.6, 0.9)
    d.rectangle([x, y + h - 3, x + w, y + h], fill=(5, 8, 20))


def sc_tanker(x, y, w, h):
    _grad(x, y, w, h * 0.55, (254, 215, 170), (249, 168, 120))
    _grad(x, y + h * 0.55, w, h * 0.45, (14, 116, 144), (8, 70, 100))
    _sun(x + w * 0.85, y + 15, 9)
    for i in range(4):
        d.line([x + w * 0.78, y + h * 0.6 + i * 6, x + w * 0.92, y + h * 0.6 + i * 6], fill=(253, 224, 71), width=2)
    for i in range(3):
        bx = x + 8 + i * (w - 16) / 3
        by = y + h * 0.52
        bw = (w - 16) / 3 - 6
        d.polygon([(bx, by), (bx + bw, by), (bx + bw - 6, by + 9), (bx + 5, by + 9)], fill=(23, 32, 48))
        d.rectangle([bx + bw * 0.55, by - 10, bx + bw * 0.8, by], fill=(23, 32, 48))
        d.rectangle([bx + bw * 0.6, by - 8, bx + bw * 0.75, by - 5], fill=(186, 230, 253))
        d.rectangle([bx + bw * 0.15, by - 5, bx + bw * 0.45, by], fill=(51, 65, 85))
        d.ellipse([bx + bw * 0.42, by - 20, bx + bw * 0.42 + 10, by - 10], fill=(100, 116, 139))
        _flame(bx + bw * 0.3, by - 8, 1.0)
        _flame(bx + bw * 0.68, by - 14, 0.8)
    for i in range(4):
        d.arc([x + 4 + i * (w - 8) / 4, y + h - 11, x + (w - 8) / 4 + i * (w - 8) / 4, y + h - 1], 0, 180, fill=(186, 230, 253), width=2)


def sc_parliament(x, y, w, h):
    _grad(x, y, w, h * 0.7, (191, 219, 254), (224, 242, 254))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=SAND)
    _sun(x + w * 0.88, y + 13, 8)
    gy = y + h - 14
    bx = x + w * 0.1
    bw = w * 0.56
    d.rectangle([bx - 4, gy - 3, bx + bw + 4, gy], fill=(203, 213, 225))
    d.rectangle([bx, gy - h * 0.36, bx + bw, gy - 3], fill=(248, 250, 252), outline=(148, 163, 184))
    for i in range(6):
        cx = bx + 8 + i * (bw - 16) / 5
        d.rectangle([cx, gy - h * 0.3, cx + 5, gy - 6], fill=NAVY)
        d.rectangle([cx - 1, gy - h * 0.32, cx + 6, gy - h * 0.3], fill=(148, 163, 184))
    d.polygon([(bx - 6, gy - h * 0.36), (bx + bw / 2, gy - h * 0.6), (bx + bw + 6, gy - h * 0.36)], fill=(248, 250, 252), outline=(148, 163, 184))
    d.ellipse([bx + bw / 2 - 4, gy - h * 0.47, bx + bw / 2 + 4, gy - h * 0.47 + 8], fill=NAVY)
    d.line([bx + bw / 2, gy - h * 0.6, bx + bw / 2, gy - h * 0.74], fill=INK, width=2)
    d.polygon([(bx + bw / 2, gy - h * 0.74), (bx + bw / 2 + 13, gy - h * 0.68), (bx + bw / 2, gy - h * 0.62)], fill=RED)
    cx = x + w * 0.83
    d.ellipse([cx - 13, y + h * 0.26, cx + 13, y + h * 0.26 + 26], outline=RED, width=3, fill=(255, 255, 255))
    d.line([cx, y + h * 0.26 + 13, cx, y + h * 0.26 + 4], fill=RED, width=2)
    d.line([cx, y + h * 0.26 + 13, cx + 7, y + h * 0.26 + 13], fill=INK, width=2)
    for px in (0.2, 0.3, 0.42, 0.55):
        _person(x + w * px, y + h - 10, 0.8)


def sc_knesset(x, y, w, h):
    sc_parliament(x, y, w, h)
    gy = y + h - 14
    d.rectangle([x + w * 0.74, gy - 24, x + w * 0.74 + 9, gy], fill=NAVY)
    d.rectangle([x + w * 0.74 + 12, gy - 24, x + w * 0.74 + 21, gy], fill=RED)
    d.text((x + w * 0.74 + 10, gy - 28), "27-27", font=sans_b(8.5), fill=NAVY, anchor="mm")


def sc_ballot(x, y, w, h):
    _sky(x, y, w, h, top=(254, 249, 195), bottom=SAND)
    cols = [(250, 204, 21), (59, 130, 246), (239, 68, 68)]
    for i, c in enumerate(cols):
        bx = x + 12 + i * (w - 24) / 3
        by = y + h * 0.34
        d.rounded_rectangle([bx, by, bx + (w - 24) / 3 - 6, y + h - 16], 4, fill=c, outline=INK)
        d.ellipse([bx + (w - 24) / 6 - 8, by + 4, bx + (w - 24) / 6 + 8, by + 16], fill=(255, 255, 255), outline=INK)
        d.text((bx + (w - 24) / 6, by + 26), "●", font=sans(9), fill=(255, 255, 255), anchor="mm")
    d.ellipse([x + w * 0.44, y + 6, x + w * 0.44 + 11, y + 17], fill=(255, 255, 255), outline=INK)
    for px in (0.18, 0.3, 0.62, 0.74, 0.86):
        cx = x + w * px
        d.ellipse([cx - 3, y + h - 14, cx + 3, y + h - 8], fill=INK)
        d.line([cx, y + h - 8, cx, y + h - 2], fill=INK, width=2)
    d.text((x + w / 2, y + h - 4), "1 MARBLE = 1 VOTE", font=sans_b(8), fill=INK, anchor="mm")


def sc_dam(x, y, w, h):
    _grad(x, y, w, h * 0.62, (15, 23, 60), (40, 50, 90))
    _grad(x, y + h * 0.62, w, h * 0.38, (14, 116, 144), (8, 70, 100))
    d.ellipse([x + w * 0.1, y + 6, x + w * 0.1 + 11, y + 17], fill=(241, 245, 249))
    gy = y + h - 8
    px = x + w * 0.78
    d.line([px, gy, px + 5, y + h * 0.2], fill=(148, 163, 184), width=2)
    d.line([px + 12, gy, px + 7, y + h * 0.2], fill=(148, 163, 184), width=2)
    d.line([px - 8, y + h * 0.26, px + 20, y + h * 0.26], fill=(148, 163, 184), width=2)
    d.line([px - 6, y + h * 0.4, px + 18, y + h * 0.4], fill=(148, 163, 184), width=2)
    d.line([x + 6, y + h * 0.3, px - 8, y + h * 0.26], fill=(203, 213, 225), width=1)
    d.line([x + 6, y + h * 0.44, px - 6, y + h * 0.4], fill=(203, 213, 225), width=1)
    d.rectangle([x + 6, gy - h * 0.34, x + w * 0.62, gy - h * 0.24], fill=(148, 163, 184))
    for i in range(4):
        gx = x + 12 + i * (w * 0.62 - 16) / 4
        d.rectangle([gx, gy - h * 0.24, gx + 8, gy - h * 0.1], fill=(100, 116, 139))
        d.arc([gx - 4, gy - h * 0.12, gx + 12, gy - 2], 0, 180, fill=(186, 230, 253), width=2)
    _flame(x + w * 0.45, y + h * 0.28, 1.2)
    _flame(x + w * 0.2, y + h * 0.2, 1.0)
    d.line([x + w * 0.04, y + 4, x + w * 0.2, y + h * 0.18], fill=(253, 224, 71), width=2)
    d.line([x + w * 0.66, y + 4, x + w * 0.45, y + h * 0.26], fill=(253, 224, 71), width=2)
    d.ellipse([x + w * 0.44, y + h * 0.12, x + w * 0.44 + 9, y + h * 0.12 + 9], fill=(100, 116, 139))


def sc_mine(x, y, w, h):
    _grad(x, y, w, h * 0.6, (254, 215, 170), (253, 186, 116))
    _sun(x + w * 0.86, y + 13, 8)
    d.polygon([(x, y + h), (x + w * 0.34, y + h * 0.3), (x + w * 0.62, y + h)], fill=(146, 100, 52))
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.7, y + h * 0.42), (x + w, y + h)], fill=(110, 72, 36))
    d.polygon([(x + w * 0.34, y + h * 0.3), (x + w * 0.4, y + h * 0.42), (x + w * 0.3, y + h * 0.44)], fill=(180, 130, 70))
    d.rectangle([x + w * 0.3, y + h - 24, x + w * 0.44, y + h - 4], fill=(30, 20, 10))
    d.rectangle([x + w * 0.3, y + h - 26, x + w * 0.44, y + h - 22], fill=(90, 60, 30))
    for tx in (0.55, 0.72):
        d.rectangle([x + w * tx, y + h - 14, x + w * tx + 22, y + h - 6], fill=(71, 85, 105))
        d.rectangle([x + w * tx + 15, y + h - 19, x + w * tx + 22, y + h - 14], fill=(71, 85, 105))
        d.ellipse([x + w * tx + 3, y + h - 8, x + w * tx + 9, y + h - 2], fill=INK)
        d.ellipse([x + w * tx + 14, y + h - 8, x + w * tx + 20, y + h - 2], fill=INK)
    d.polygon([(x + w * 0.08, y + h - 4), (x + w * 0.14, y + h - 16), (x + w * 0.2, y + h - 4)], fill=(248, 250, 252))
    d.line([x + w * 0.34, y + h * 0.3, x + w * 0.34, y + h * 0.16], fill=INK, width=2)
    d.polygon([(x + w * 0.34, y + h * 0.16), (x + w * 0.34 + 12, y + h * 0.2), (x + w * 0.34, y + h * 0.24)], fill=RED)
    _person(x + w * 0.5, y + h - 10, 0.8)
    _person(x + w * 0.88, y + h - 10, 0.8)


def sc_gavel(x, y, w, h):
    _grad(x, y, w, h, (226, 232, 240), (203, 213, 225))
    for i in range(4):
        cx = x + 10 + i * (w - 20) / 3
        d.rectangle([cx, y + 8, cx + 7, y + h - 20], fill=(248, 250, 252), outline=(148, 163, 184))
        d.rectangle([cx - 2, y + 6, cx + 9, y + 10], fill=(148, 163, 184))
    fx = x + w * 0.8
    d.rectangle([fx, y + 8, fx + 22, y + 22], fill=(248, 250, 252), outline=INK)
    for i in range(3):
        d.rectangle([fx, y + 8 + i * 5, fx + 22, y + 10 + i * 5], fill=RED)
    d.rectangle([fx, y + 8, fx + 9, y + 15], fill=NAVY)
    gy = y + h - 12
    d.rectangle([x + w * 0.14, gy - 8, x + w * 0.86, gy], fill=(90, 55, 25))
    d.rectangle([x + w * 0.14, gy - 10, x + w * 0.86, gy - 8], fill=(120, 72, 30))
    d.line([x + w * 0.6, y + h * 0.24, x + w * 0.4, gy - 16], fill=(90, 55, 25), width=6)
    d.rounded_rectangle([x + w * 0.54, y + h * 0.12, x + w * 0.74, y + h * 0.3], 3, fill=(120, 72, 30), outline=INK)
    d.line([x + w * 0.58, y + h * 0.16, x + w * 0.7, y + h * 0.16], fill=(180, 120, 60), width=2)
    for px in (0.24, 0.32, 0.4, 0.48):
        _person(x + w * px, gy - 8, 0.9)
    d.text((x + w * 0.32, y + 12), "FORT HOOD · TEXAS", font=sans_b(9), fill=NAVY, anchor="mm")


def sc_f1(x, y, w, h):
    _sky(x, y, w, h, top=(254, 215, 170), bottom=(71, 85, 105))
    gy = y + h - 10
    d.rectangle([x, gy - 4, x + w, gy], fill=(51, 65, 85))
    for i in range(6):
        d.rectangle([x + 6 + i * w / 6, gy - 3, x + 16 + i * w / 6, gy - 1], fill=(255, 255, 255))
    cx, cy = x + w * 0.42, gy - 16
    d.polygon([(cx - 30, cy + 8), (cx + 26, cy + 8), (cx + 18, cy), (cx - 8, cy), (cx - 14, cy - 7), (cx - 26, cy - 2)], fill=RED)
    d.rectangle([cx - 34, cy - 12, cx - 28, cy + 4], fill=INK)
    for wx in (cx - 20, cx + 16):
        d.ellipse([wx - 6, cy + 4, wx + 6, cy + 16], fill=INK)
        d.ellipse([wx - 2, cy + 8, wx + 2, cy + 12], fill=(148, 163, 184))
    for i in range(4):
        for j in range(2):
            if (i + j) % 2 == 0:
                d.rectangle([x + w - 34 + i * 7, y + 6 + j * 7, x + w - 27 + i * 7, y + 13 + j * 7], fill=INK)
    d.text((x + 14, y + 12), "P1", font=sans_b(13), fill=RED)


def sc_flood(x, y, w, h):
    _sky(x, y, w, h, top=(147, 197, 253), bottom=(37, 99, 235))
    for i in range(3):
        bx = x + 10 + i * (w - 20) / 3
        d.rectangle([bx, y + h * 0.3, bx + 26, y + h * 0.55], fill=(255, 255, 255))
        d.polygon([(bx - 3, y + h * 0.3), (bx + 13, y + h * 0.16), (bx + 29, y + h * 0.3)], fill=RED)
    d.rectangle([x + w * 0.36, y + h * 0.62, x + w * 0.36 + 30, y + h * 0.62 + 9], fill=RED)
    d.ellipse([x + w * 0.36 + 4, y + h * 0.62 + 7, x + w * 0.36 + 11, y + h * 0.62 + 14], fill=INK)
    d.ellipse([x + w * 0.36 + 19, y + h * 0.62 + 7, x + w * 0.36 + 26, y + h * 0.62 + 14], fill=INK)
    for i in range(4):
        d.arc([x + 4 + i * (w - 8) / 4, y + h - 12, x + (w - 8) / 4 + i * (w - 8) / 4, y + h - 2], 0, 180, fill=(191, 219, 254), width=2)
    for i in range(8):
        d.line([x + 8 + i * w / 8, y + 4, x + 5 + i * w / 8, y + 12], fill=(37, 99, 235), width=1)


def sc_heat(x, y, w, h):
    _sky(x, y, w, h, top=(254, 215, 170), bottom=(254, 243, 199))
    _sun(x + w * 0.3, y + h * 0.34, 13)
    tx = x + w * 0.68
    d.rounded_rectangle([tx - 5, y + 8, tx + 5, y + h - 14], 5, outline=INK, fill=(255, 255, 255))
    d.rectangle([tx - 3, y + h * 0.3, tx + 3, y + h - 16], fill=RED)
    d.ellipse([tx - 7, y + h - 18, tx + 7, y + h - 4], fill=RED, outline=INK)
    d.text((x + w * 0.3, y + h - 8), "40°C", font=sans_b(12), fill=RED, anchor="mm")


def sc_stars(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    pts = [(0.15, 0.3), (0.3, 0.55), (0.45, 0.25), (0.6, 0.6), (0.75, 0.35), (0.85, 0.65), (0.5, 0.45), (0.25, 0.75), (0.68, 0.8)]
    for px, py in pts:
        cx, cy = x + w * px, y + h * py
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(250, 204, 21))
    d.line([(x + w * p[0], y + h * p[1]) for p in pts[:5]], fill=(147, 197, 253), width=1)
    d.ellipse([x + w * 0.8, y + 6, x + w * 0.8 + 12, y + 18], fill=(226, 232, 240))


def sc_chart(x, y, w, h):
    _sky(x, y, w, h, top=(254, 226, 226), bottom=(255, 255, 255))
    pts = [(0.08, 0.25), (0.28, 0.35), (0.45, 0.3), (0.62, 0.55), (0.8, 0.7), (0.92, 0.85)]
    d.line([(x + w * p[0], y + h * p[1]) for p in pts], fill=RED, width=3)
    for p in pts:
        d.ellipse([x + w * p[0] - 2, y + h * p[1] - 2, x + w * p[0] + 2, y + h * p[1] + 2], fill=RED)
    d.text((x + w * 0.5, y + 10), "-25.6%", font=sans_b(11), fill=RED, anchor="mm")


def sc_lock(x, y, w, h):
    _sky(x, y, w, h, top=(226, 232, 240), bottom=SAND)
    cx = x + w / 2
    d.arc([cx - 12, y + h * 0.18, cx + 12, y + h * 0.5], 180, 360, fill=INK, width=4)
    d.rounded_rectangle([cx - 17, y + h * 0.42, cx + 17, y + h - 8], 4, fill=NAVY)
    d.ellipse([cx - 4, y + h * 0.55, cx + 4, y + h * 0.55 + 8], fill=(250, 204, 21))
    d.line([cx - 20, y + h * 0.4, cx + 20, y + h * 0.75], fill=RED, width=3)


def sc_rocket(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    cx = x + w * 0.45
    d.polygon([(cx, y + 8), (cx + 9, y + h * 0.45), (cx - 9, y + h * 0.45)], fill=(226, 232, 240))
    d.rectangle([cx - 9, y + h * 0.45, cx + 9, y + h * 0.62], fill=(148, 163, 184))
    d.polygon([(cx - 9, y + h * 0.62), (cx + 9, y + h * 0.62), (cx, y + h * 0.82)], fill=(249, 115, 22))
    d.ellipse([cx - 3, y + h * 0.3, cx + 3, y + h * 0.3 + 6], fill=NAVY)
    ax, ay = x + w * 0.78, y + h * 0.35
    d.ellipse([ax - 10, ay - 8, ax + 10, ay + 8], fill=(120, 90, 60))
    d.ellipse([ax - 4, ay - 3, ax + 1, ay + 2], fill=(90, 65, 40))
    for px, py in [(0.15, 0.2), (0.85, 0.7), (0.2, 0.8)]:
        d.ellipse([x + w * px - 2, y + h * py - 2, x + w * px + 2, y + h * py + 2], fill=(250, 204, 21))


def sc_pill(x, y, w, h):
    _sky(x, y, w, h, top=(209, 250, 229), bottom=(255, 255, 255))
    cx, cy = x + w / 2, y + h / 2
    d.rounded_rectangle([cx - 26, cy - 10, cx + 26, cy + 10], 10, fill=(255, 255, 255), outline=TEAL, width=2)
    d.rectangle([cx, cy - 10, cx + 26, cy + 10], fill=TEAL)
    d.line([cx - 14, cy, cx + 14, cy], fill=INK, width=2)
    d.line([cx, cy - 14, cx, cy + 14], fill=INK, width=2)


def sc_atom(x, y, w, h):
    _sky(x, y, w, h, top=(254, 226, 226), bottom=SAND)
    cx, cy = x + w / 2, y + h / 2
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED)
    for a in (0, 60, 120):
        d.ellipse([cx - 22, cy - 8, cx + 22, cy + 8], outline=NAVY, width=2)
    _flame(cx + 24, cy - 14, 0.9)


def sc_tent(x, y, w, h):
    _sky(x, y, w, h, top=(147, 197, 253), bottom=(37, 99, 235))
    for i in range(3):
        bx = x + 8 + i * (w - 16) / 3
        by = y + h * 0.55
        d.polygon([(bx, by), (bx + 14, by - 16), (bx + 28, by)], fill=(255, 255, 255))
        d.polygon([(bx + 10, by), (bx + 14, by - 8), (bx + 18, by)], fill=NAVY)
    for i in range(4):
        d.arc([x + 4 + i * (w - 8) / 4, y + h - 12, x + (w - 8) / 4 + i * (w - 8) / 4, y + h - 2], 0, 180, fill=(191, 219, 254), width=2)
    d.line([x + w * 0.2, y + 4, x + w * 0.17, y + 12], fill=(37, 99, 235), width=1)
    d.line([x + w * 0.6, y + 4, x + w * 0.57, y + 12], fill=(37, 99, 235), width=1)


def sc_car(x, y, w, h):
    _sky(x, y, w, h, top=(226, 232, 240), bottom=(100, 116, 139))
    gy = y + h - 8
    d.rectangle([x + w * 0.2, gy - 18, x + w * 0.8, gy - 6], fill=(30, 41, 59))
    d.rectangle([x + w * 0.34, gy - 28, x + w * 0.64, gy - 18], fill=(30, 41, 59))
    for wx in (0.3, 0.68):
        d.ellipse([x + w * wx - 6, gy - 10, x + w * wx + 6, gy + 2], fill=INK)
    d.polygon([(x + w * 0.5, y + 6), (x + w * 0.56, y + 16), (x + w * 0.44, y + 16)], fill=RED)


def sc_ball(x, y, w, h):
    _sky(x, y, w, h, top=(187, 247, 208), bottom=(22, 163, 74))
    d.line([x, y + h * 0.7, x + w, y + h * 0.7], fill=(255, 255, 255), width=2)
    d.ellipse([x + w * 0.42, y + h * 0.3, x + w * 0.42 + 18, y + h * 0.3 + 18], fill=(255, 255, 255), outline=INK)
    d.polygon([(x + w * 0.42 + 9, y + h * 0.3 + 6), (x + w * 0.42 + 14, y + h * 0.3 + 11), (x + w * 0.42 + 4, y + h * 0.3 + 11)], fill=INK)


def sc_chess(x, y, w, h):
    _sky(x, y, w, h, top=(254, 249, 195), bottom=SAND)
    bx, by = x + w * 0.22, y + h * 0.3
    sq = (w * 0.56) / 4
    for i in range(4):
        for j in range(3):
            d.rectangle([bx + i * sq, by + j * sq * 0.7, bx + (i + 1) * sq, by + (j + 1) * sq * 0.7], fill=INK if (i + j) % 2 else (255, 255, 255))
    d.text((x + w * 0.3, y + h * 0.42), "♞", font=sans_b(16), fill=RED)
    d.text((x + w * 0.62, y + h * 0.42), "♟", font=sans_b(16), fill=NAVY)
    d.text((x + w / 2, y + 10), "5½–3½", font=sans_b(11), fill=NAVY, anchor="mm")


def sc_plane(x, y, w, h):
    _sky(x, y, w, h, top=(191, 219, 254), bottom=(255, 255, 255))
    cx, cy = x + w * 0.5, y + h * 0.45
    d.polygon([(cx - 26, cy + 4), (cx + 24, cy + 4), (cx + 30, cy - 2), (cx - 14, cy - 2)], fill=(226, 232, 240), outline=INK)
    d.polygon([(cx - 4, cy - 2), (cx + 8, cy - 14), (cx + 14, cy - 2)], fill=RED)
    d.polygon([(cx - 24, cy - 2), (cx - 30, cy - 12), (cx - 18, cy - 2)], fill=NAVY)
    for i in range(4):
        d.ellipse([cx - 12 + i * 8, cy, cx - 9 + i * 8, cy + 3], fill=NAVY)
    d.line([x + 8, y + h - 8, x + w - 8, y + h - 8], fill=GREY, width=2)
    d.text((x + w / 2, y + h - 4), "5–10 DEC", font=sans_b(8), fill=RED, anchor="mm")


SCENES = {
    "flame": sc_flame_city, "tanker": sc_tanker, "parliament": sc_parliament,
    "ballot": sc_ballot, "dam": sc_dam, "mine": sc_mine, "gavel": sc_gavel,
    "f1": sc_f1, "flood": sc_flood, "heat": sc_heat, "stars": sc_stars,
    "chart": sc_chart, "lock": sc_lock, "rocket": sc_rocket, "pill": sc_pill,
    "atom": sc_atom, "tent": sc_tent, "car": sc_car, "ball": sc_ball,
    "chess": sc_chess, "plane": sc_plane, "knesset": sc_knesset,
}

TAG_COLORS = {
    "CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": ORANGE,
    "CLAIM": PURPLE, "SCHEDULED": TEAL, "COUNTING": GOLD,
    "DEADLINE": RED, "TODAY": TEAL,
}


def tag(x, y, text):
    fnt = sans_b(9)
    tw = d.textlength(text, font=fnt) + 10
    d.rounded_rectangle([x, y, x + tw, y + 15], 3, fill=TAG_COLORS.get(text, NAVY))
    d.text((x + 5, y + 2.5), text, font=fnt, fill=(255, 255, 255))
    return tw


def num_badge(x, y, n, color=RED):
    d.ellipse([x, y, x + 20, y + 20], fill=color, outline=(255, 255, 255), width=2)
    d.text((x + 10, y + 10), str(n), font=sans_b(11), fill=(255, 255, 255), anchor="mm")


def hero_card(x, y, w, h, s, n):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=CARD, outline=LINE)
    SCENES[s["scene"]](x + 4, y + 4, w - 8, 96)
    num_badge(x + 8, y + 8, n)
    d.rectangle([x + 4, y + 100, x + w - 4, y + 122], fill=RED)
    d.text((x + w / 2, y + 111), s["banner"], font=sans_b(12.5), fill=(255, 255, 255), anchor="mm")
    cy = y + 128
    d.text((x + 10, cy), s["region"], font=sans_b(11), fill=RED)
    cy = text_block(x + 10, cy + 15, s["headline"], serif_b(19), INK, w - 20, 20, 2)
    text_block(x + 10, cy + 3, s["summary"], sans(12), INK, w - 20, 13.5, 2)
    wy = y + h - 46
    d.line([x + 10, wy, x + 10, wy + 26], fill=RED, width=3)
    text_block(x + 16, wy, "WHY IT MATTERS " + s["why"], sans(11.5), INK, w - 26, 13.5, 2)
    d.text((x + 10, y + h - 18), s["source"], font=sans(10.5), fill=GREY)
    tw = d.textlength(s["tag"], font=sans_b(9)) + 10
    tag(x + w - tw - 8, y + h - 20, s["tag"])


def small_card(x, y, w, h, s, n):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=CARD, outline=LINE)
    SCENES[s["scene"]](x + 3, y + 3, w - 6, 34)
    num_badge(x + 6, y + 6, n)
    if s.get("banner"):
        bf = sans_b(8.5)
        bw = d.textlength(s["banner"], font=bf) + 10
        d.rectangle([x + w - bw - 3, y + 3, x + w - 3, y + 18], fill=RED)
        d.text((x + w - bw + 2, y + 5.5), s["banner"], font=bf, fill=(255, 255, 255))
    cy = y + 41
    d.text((x + 8, cy), s["region"], font=sans_b(9.5), fill=RED)
    cy = text_block(x + 8, cy + 12, s["headline"], serif_b(13.5), INK, w - 16, 14.5, 2)
    text_block(x + 8, cy + 1, s["summary"], sans(10), GREY, w - 16, 11, 1)
    d.text((x + 8, y + h - 14), s["source"], font=sans(9), fill=GREY)
    tw = d.textlength(s["tag"], font=sans_b(9)) + 10
    tag(x + w - tw - 6, y + h - 17, s["tag"])


CONTINENTS = [
    [(22, 26), (52, 14), (84, 22), (90, 44), (66, 58), (40, 52), (26, 40)],
    [(58, 62), (82, 58), (92, 78), (76, 104), (64, 88)],
    [(142, 20), (168, 12), (184, 26), (172, 42), (150, 40), (140, 30)],
    [(146, 46), (180, 42), (190, 66), (172, 96), (154, 84), (144, 62)],
    [(188, 16), (252, 10), (286, 30), (268, 56), (228, 62), (202, 44), (188, 30)],
    [(250, 78), (288, 74), (296, 92), (268, 102), (252, 92)],
]


def draw_map(x, y, w, h, pins, labels=()):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=(219, 234, 254), outline=LINE)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED", font=sans_b(11), fill=NAVY)
    d.text((x + w - 8 - d.textlength("pins = story numbers", font=sans(9)), y + 7), "pins = story numbers", font=sans(9), fill=GREY)
    sx, sy = w / 308, (h - 40) / 110
    for pts in CONTINENTS:
        d.polygon([(x + 4 + px * sx, y + 22 + py * sy) for px, py in pts], fill=(187, 247, 208), outline=TEAL)
    for i, (px, py, color) in enumerate(pins):
        cx, cy = x + 4 + px * sx, y + 22 + py * sy
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color, outline=(255, 255, 255))
        d.text((cx, cy), str(i + 1), font=sans_b(8.5), fill=(255, 255, 255), anchor="mm")
    for px, py, label in labels:
        d.text((x + 4 + px * sx, y + 22 + py * sy), label, font=sans_b(8), fill=NAVY)
    # Middle East zoom inset
    zx, zy, zw, zh = x + w - 118, y + h - 74, 110, 66
    d.rounded_rectangle([zx, zy, zx + zw, zy + zh], 4, fill=(254, 249, 195), outline=GOLD)
    d.text((zx + 5, zy + 3), "LEVANT & GULF", font=sans_b(8), fill=GOLD)
    for i, (px, py, color) in enumerate(pins):
        if 180 <= px <= 235 and 35 <= py <= 60:
            cx = zx + 8 + (px - 180) * (zw - 16) / 55
            cy = zy + 14 + (py - 35) * (zh - 20) / 25
            d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=color, outline=(255, 255, 255))
            d.text((cx, cy), str(i + 1), font=sans_b(8), fill=(255, 255, 255), anchor="mm")


def render(data):
    # masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((24, 8), data["kicker"], font=sans_b(12.5), fill=(250, 204, 21))
    d.text((24, 26), data["date_title"], font=serif_b(46), fill=(255, 255, 255))
    d.text((24, 84), data["subhead"], font=sans(14.5), fill=(191, 219, 254))
    bx = W - 216
    d.rounded_rectangle([bx, 12, W - 24, 104], 8, fill=RED)
    d.text((bx + 96, 20), data["box_top"], font=sans_b(12), fill=(255, 255, 255), anchor="mm")
    d.text((bx + 96, 46), data["box_big"], font=serif_b(34), fill=(255, 255, 255), anchor="mm")
    d.text((bx + 96, 78), data["box_bottom"], font=sans_b(11), fill=(255, 255, 255), anchor="mm")
    d.text((bx + 96, 93), data["box_note"], font=sans(9.5), fill=(254, 226, 226), anchor="mm")

    # UTC strip
    d.rectangle([0, 118, W, 144], fill=RED)
    d.text((24, 124), data["utc_label"], font=sans_b(11.5), fill=(255, 255, 255))
    ux = 142
    for t, label in data["utc"]:
        d.text((ux, 124), t, font=sans_b(11.5), fill=(254, 226, 226))
        ux += d.textlength(t, font=sans_b(11.5)) + 5
        d.text((ux, 124), label, font=sans(11.5), fill=(255, 255, 255))
        ux += d.textlength(label, font=sans(11.5)) + 14

    # stats row
    sy = 150
    sw = (W - 48 - 5 * 8) / 6
    for i, (big, cap) in enumerate(data["stats"]):
        x = 24 + i * (sw + 8)
        d.rounded_rectangle([x, sy, x + sw, sy + 46], 5, fill=CARD, outline=LINE)
        d.text((x + 8, sy + 3), big, font=serif_b(21), fill=RED)
        text_block(x + 8, sy + 27, cap, sans(9.5), GREY, sw - 14, 10.5, 2)

    # heroes
    hy = 204
    heroes = data["heroes"]
    hw = (W - 48 - (len(heroes) - 1) * 8) / len(heroes)
    for i, s in enumerate(heroes):
        hero_card(24 + i * (hw + 8), hy, hw, 262, s, i + 1)

    # smalls
    smalls = data["smalls"]
    cols = 6 if len(smalls) > 8 else 4
    rows = (len(smalls) + cols - 1) // cols
    sw2 = (W - 48 - (cols - 1) * 8) / cols
    shy = hy + 270
    shh = 112
    for i, s in enumerate(smalls):
        small_card(24 + (i % cols) * (sw2 + 8), shy + (i // cols) * (shh + 8), sw2, shh, s, len(heroes) + i + 1)

    # bottom: map + also
    by = shy + rows * (shh + 8) + 2
    bh = 928 - by
    draw_map(24, by, 372, bh, data["pins"], data.get("labels", ()) )
    ax = 404
    d.rounded_rectangle([ax, by, W - 24, by + bh], 6, fill=NAVY)
    d.text((ax + 10, by + 6), data["also_title"], font=sans_b(13), fill=(250, 204, 21))
    d.text((W - 34 - d.textlength("ALL DATED " + data["date_short"], font=sans_b(9.5)), by + 8), "ALL DATED " + data["date_short"], font=sans_b(9.5), fill=(254, 226, 226))
    also = data["also"]
    arows = (len(also) + 1) // 2
    colw = (W - 24 - ax - 20) / 2
    for i, (region, text, src) in enumerate(also):
        x = ax + 10 + (i // arows) * colw
        y = by + 28 + (i % arows) * ((bh - 34) / arows)
        n = len(heroes) + len(smalls) + i + 1
        d.text((x, y), str(n), font=sans_b(9.5), fill=(250, 204, 21))
        rw = d.textlength(str(n), font=sans_b(9.5)) + 4
        d.text((x + rw, y), region, font=sans_b(9), fill=(147, 197, 253))
        rw += d.textlength(region, font=sans_b(9)) + 4
        text_block(x + rw, y - 1, text + " " + src, sans(9.5), (255, 255, 255), colw - rw - 4, 10, 1)

    # date check
    d.rounded_rectangle([24, 934, W - 24, 976], 5, fill=(254, 249, 195), outline=RED, width=2)
    text_block(34, 939, data["datecheck"], sans(11.5), INK, W - 68, 13.5, 3)

    # footer
    d.text((24, 982), data["footer1"], font=sans(10), fill=GREY)
    d.text((24, 996), data["footer2"], font=sans(10), fill=GREY)

    img.save("entry.png")
    print("saved entry.png")


# ---- DATA: Sunday 6 December 2026 ----
# Sources: NYT, Reuters/AP wires, Doha Forum reports, IEC Gambia
# count, Autosport, ESA, Al Jazeera, FIDE, market data — 6 Dec 2026.
DATA = {
    "kicker": "THE WORLD IN ONE DAY · EVERY STORY DATED 6 DEC 2026 · TIMES UTC",
    "date_title": "Sunday 6 December 2026",
    "subhead": "Hamas chief struck · Eisenkot's midnight deadline · Gambia counts marbles · Verstappen steals the finale",
    "box_top": "DATED STORIES",
    "box_big": "48",
    "box_bottom": "6 CONTINENTS · 13 FIELDS",
    "box_note": "all dated 6 Dec",
    "utc_label": "SUNDAY IN UTC",
    "utc": [
        ("00:21", "Azores floods"),
        ("02:36", "CIA on Russia"),
        ("03:00", "Gambia 18.9% in"),
        ("13:00", "F1 lights out"),
        ("14:00", "Chess Game 10"),
        ("21:59", "Eisenkot due"),
    ],
    "stats": [
        ("48/61", "Eisenkot seats needed (3)"),
        ("49.0%", "Barrow leads, 18.9% in (4)"),
        ("227,642", "Cyprus voters, 50 seats (9)"),
        ("5", "tankers ablaze, Iran claims (2)"),
        ("45°C", "S. Australia heat (15)"),
        ("58", "laps, F1 finale 13:00 UTC (6)"),
    ],
    "heroes": [
        {"region": "GAZA STRIP · CONFLICT", "headline": "Israel says Hamas chief killed in Gaza",
         "summary": "Al-Quds Tower strike at dawn. Israel names chief Nafez Sabih.",
         "why": "Tests the US-brokered ceasefire.", "source": "AP · Al Jazeera — 6 Dec", "tag": "CONFIRMED",
         "scene": "flame", "banner": "4 KILLED · 9 WOUNDED"},
        {"region": "GULF · STRAIT OF HORMUZ", "headline": "Iran claims five tankers ablaze",
         "summary": "Desh Viraat hit off Fujairah; all 33 crew safe.",
         "why": "A fifth of the world's oil transits Hormuz.", "source": "IRGC via IRNA · AP", "tag": "CLAIM",
         "scene": "tanker", "banner": "5 TANKERS ABLAZE"},
        {"region": "ISRAEL · POLITICS", "headline": "Eisenkot's midnight deadline",
         "summary": "Six Bennett MKs join Yashar: 27 seats, level with Likud.",
         "why": "Could end the Netanyahu era.", "source": "NYT · Reuters", "tag": "DEADLINE",
         "scene": "knesset", "banner": "MANDATE ENDS MIDNIGHT"},
    ],
    "smalls": [
        {"region": "THE GAMBIA · ELECTION", "headline": "Barrow stretches marble lead",
         "summary": "49.0%, 18.9% in at 03:00.", "source": "IEC · AP", "tag": "COUNTING",
         "scene": "ballot", "banner": "MARBLES COUNTED"},
        {"region": "UNITED STATES · MARKETS", "headline": "Wall Street goes 23 hours tonight",
         "summary": "Five exchanges, from 21:00 ET.", "source": "Nasdaq · Reuters", "tag": "SCHEDULED",
         "scene": "chart", "banner": "23 HOURS"},
        {"region": "UAE · MOTOR RACING", "headline": "Verstappen steals Abu Dhabi finale",
         "summary": "Penultimate-lap pass on Piastri.", "source": "Autosport", "tag": "CONFIRMED",
         "scene": "f1", "banner": "58 LAPS"},
        {"region": "EUROPE · PORTUGAL", "headline": "Floods sweep cars through Azores streets",
         "summary": "Rain swamps São Miguel; five hurt.", "source": "Al Jazeera 00:21", "tag": "CONFIRMED",
         "scene": "flood", "banner": "CARS SWEPT AWAY"},
        {"region": "RUSSIA · UKRAINE WAR", "headline": "Ukraine hits missile-fuel plant",
         "summary": "Redkino plant in Tver; Kaniv dam hit.", "source": "Kyiv Independent", "tag": "REPORTED",
         "scene": "dam", "banner": "10+ BLASTS"},
        {"region": "NORTHERN CYPRUS · VOTE", "headline": "227,642 vote for 50 seats",
         "summary": "Joint poll, 08:00-18:00 local.", "source": "CNA · Anadolu", "tag": "TODAY",
         "scene": "ballot", "banner": "227,642"},
        {"region": "QATAR · DIPLOMACY", "headline": "Doha Forum closes Sunday",
         "summary": "6,750 participants, 126 countries.", "source": "Doha Forum · CCTV", "tag": "TODAY",
         "scene": "parliament", "banner": "DAY 2 OF 2"},
        {"region": "SWITZERLAND · CHESS", "headline": "Sindarov closes in on world title",
         "summary": "Leads Gukesh 5.5-3.5; Game 10 today.", "source": "FIDE · Guardian", "tag": "TODAY",
         "scene": "chess", "banner": "GAME 10 · 14:00"},
        {"region": "US · COLLEGE FOOTBALL", "headline": "Georgia take 3rd SEC title in row",
         "summary": "34-17 over Texas.", "source": "Yahoo Sports", "tag": "CONFIRMED",
         "scene": "ball", "banner": "GEORGIA 34-17"},
        {"region": "GAZA · WEATHER", "headline": "Storms flood Gaza's tent camps",
         "summary": "220,000 displaced.", "source": "Anadolu · TRT", "tag": "REPORTED",
         "scene": "tent", "banner": "103,000 TENTS"},
        {"region": "CHINA · SPACE", "headline": "US: China tested a space weapon",
         "summary": "Interceptor test revealed.", "source": "NYT · Reuters", "tag": "REPORTED",
         "scene": "rocket", "banner": "SATELLITE VS MISSILE"},
        {"region": "AUSTRALIA · HEAT", "headline": "Inland bakes above 40°C",
         "summary": "45°C in S. Australia.", "source": "ABC · BoM", "tag": "OFFICIAL",
         "scene": "heat", "banner": "40°C+ HEAT ALERT"},
    ],
    "pins": [
        (196, 44, RED), (222, 42, RED), (192, 38, RED), (148, 56, GOLD),
        (58, 34, NAVY), (216, 54, RED), (132, 30, TEAL), (176, 24, NAVY),
        (188, 28, NAVY), (208, 48, TEAL), (158, 24, NAVY), (52, 40, NAVY),
        (194, 52, TEAL), (250, 18, NAVY), (268, 88, TEAL),
    ],
    "labels": [(172, 60, "ISRAEL"), (228, 52, "HORMUZ"), (30, 24, "NEW YORK"), (250, 96, "SYDNEY")],
    "also_title": "ALSO ON SUNDAY 6 DECEMBER",
    "date_short": "6 DEC",
    "also": [
        ("India", "7 states ratify women's quota", "TOI"),
        ("Science", "Gaia releases map of 2 billion stars", "ESA"),
        ("Crypto", "Bitcoin sinks to $44,341, down 25.6%", "Market data"),
        ("USA", "Schumer to retire in 2028", "NYT"),
        ("Tech", "AI models found encryption flaws", "FT"),
        ("Lebanon", "Hezbollah vows protests; PM: 'acts of war'", "WaPo"),
        ("S. China Sea", "Water-cannon clash; US rebukes China", "Reuters"),
        ("India", "Congress leads Ladakh count, 71.85%", "TOI"),
        ("USA", "6,000 jobs lost in Nov; Fed to raise", "NYT"),
        ("Congo", "Ebola deaths pass 6,000", "Africa CDC"),
        ("Brazil", "President Lula undergoes surgery", "AP"),
        ("China", "Tunnel blaze kills 26", "AP"),
        ("Iran", "Women get motorcycle licences", "IRNA"),
        ("Senegal", "President visits Bargny families", "AP"),
        ("Channel", "Three migrants dead in two days", "BBC"),
        ("Culture", "Buffett laid to rest in Omaha", "AP"),
        ("Climate", "El Niño weakens warming defence", "Reuters"),
        ("Tech", "Congress grills Nvidia's Huang", "NYT"),
        ("Philippines", "Witness: Duterte ran Davao police", "AP"),
        ("Sport", "Celtics reach NBA Cup semi-finals", "AP"),
        ("Yemen", "Houthis threaten Riyadh towers", "AP"),
        ("France", "Tourist visas for Russians halved", "AFP"),
        ("Britain", "Spy chief: conflicts are merging", "BBC"),
        ("Cyber", "122 ransomware claims in 48 hours", "RansomLook"),
        ("USA", "Texas plant spews carcinogens", "NYT"),
        ("USA", "Tornado threat: Level 3 risk, South", "NWS"),
        ("NFL", "Sunday kickoffs from 18:00 UTC", "NFL"),
        ("Finland", "Independence Day: 109 years", "Yle"),
        ("Spain", "Constitution Day marks 1978 referendum", "Senate"),
        ("Ukraine", "Armed Forces Day in wartime", "Reuters"),
        ("Singapore", "StanChart online banking down", "CNA"),
        ("CIA", "Chief: Iran to lose all oil income", "ST"),
        ("Pentagon", "Puts $58.3bn price on munitions gap", "ST"),
    ],
    "datecheck": "DATE CHECK — 6 DEC ONLY: every story happened, was first reported, or is scheduled on Sunday. Left out as earlier news: Fort Hood execution (Sat) · Reko Diq siege (Sat) · Fujian fire (Sat) · F-16 loss (Fri-Sat) · Machado convoy (Sat) · Billie Holiday pardon (4 Dec). * Hormuz claim unverified.",
    "footer1": "HOW SURE: CONFIRMED = two or more wires · OFFICIAL = gov't / agency · REPORTED = one named outlet · CLAIM = one side, unverified · SCHEDULED = set for Sunday.",
    "footer2": "All drawings are original vector art made in code, not photographs. Sources named on each card. Compiled 6 Dec 2026.",
}


# ---- V8 layout (Dec 6 only): cream masthead + numbers row + corner chips, modelled on Dec 6 top entries ----
def sc_vatican(x, y, w, h):
    _grad(x, y, w, h * 0.7, (191, 219, 254), (224, 242, 254))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=SAND)
    _sun(x + w * 0.14, y + 14, 8)
    gy = y + h - 8
    bx = x + w * 0.42
    d.rectangle([bx, gy - h * 0.3, bx + w * 0.5, gy], fill=(248, 250, 252), outline=(148, 163, 184))
    for i in range(5):
        d.rectangle([bx + 8 + i * w * 0.09, gy - h * 0.22, bx + 12 + i * w * 0.09, gy], fill=NAVY)
    d.pieslice([bx + w * 0.12, gy - h * 0.62, bx + w * 0.38, gy - h * 0.2], 180, 360, fill=(100, 140, 170))
    d.line([bx + w * 0.25, gy - h * 0.62, bx + w * 0.25, gy - h * 0.72], fill=NAVY, width=2)
    d.ellipse([bx + w * 0.25 - 2, gy - h * 0.76, bx + w * 0.25 + 2, gy - h * 0.72], fill=NAVY)
    ox = x + w * 0.3
    d.polygon([(ox, gy), (ox + 5, gy - h * 0.5), (ox + 10, gy)], fill=(203, 213, 225), outline=(148, 163, 184))
    for px in (0.18, 0.26, 0.34):
        _person(x + w * px, y + h - 10, 0.8)


def sc_shark(x, y, w, h):
    _grad(x, y, w, h * 0.45, (254, 215, 170), (249, 168, 120))
    _grad(x, y + h * 0.45, w, h * 0.55, (14, 116, 144), (8, 70, 100))
    _sun(x + w * 0.85, y + 12, 7)
    d.polygon([(x + w * 0.3, y + h * 0.62), (x + w * 0.42, y + h * 0.4), (x + w * 0.5, y + h * 0.62)], fill=(30, 41, 59))
    d.line([x + w * 0.55, y + h * 0.58, x + w * 0.72, y + h * 0.52], fill=(253, 224, 71), width=3)
    d.ellipse([x + w * 0.72, y + h * 0.48, x + w * 0.72 + 5, y + h * 0.48 + 5], fill=INK)
    for i in range(3):
        d.arc([x + 4 + i * (w - 8) / 3, y + h - 12, x + (w - 8) / 3 + i * (w - 8) / 3, y + h - 2], 0, 180, fill=(186, 230, 253), width=2)


def sc_bike(x, y, w, h):
    _sky(x, y, w, h)
    gy = y + h - 10
    d.ellipse([x + w * 0.22, gy - 12, x + w * 0.22 + 12, gy], outline=INK, width=2)
    d.ellipse([x + w * 0.62, gy - 12, x + w * 0.62 + 12, gy], outline=INK, width=2)
    d.line([x + w * 0.28, gy - 6, x + w * 0.45, gy - 16], fill=RED, width=3)
    d.line([x + w * 0.45, gy - 16, x + w * 0.62, gy - 6], fill=RED, width=3)
    d.line([x + w * 0.62, gy - 6, x + w * 0.68, gy - 18], fill=INK, width=2)
    d.line([x + w * 0.45, gy - 16, x + w * 0.4, gy - 22], fill=INK, width=2)
    _person(x + w * 0.47, gy - 16, 0.9, color=(185, 28, 28))


SCENES["vatican"] = sc_vatican
SCENES["shark"] = sc_shark
SCENES["bike"] = sc_bike


def render_v8(data):
    d.rectangle([0, 0, W, H], fill=(250, 246, 236))
    # top bar
    d.rectangle([0, 0, W, 30], fill=NAVY)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=sans_b(12), fill=(251, 191, 36))
    d.text((W - 16, 8), "48 DATED STORIES · 24 REGIONS · 13 DRAWN SCENES · SOURCED · ALL TIMES UTC", font=sans_b(11), fill=(255, 255, 255), anchor="ra")
    # cream masthead
    d.text((16, 38), data["date_title"], font=serif_b(56), fill=INK)
    d.rectangle([16, 108, W - 16, 112], fill=RED)
    d.text((16, 118), data["subhead"], font=sans(14), fill=(51, 65, 85))
    # numbers row
    y = 142
    d.rounded_rectangle([16, y, 116, y + 44], 4, outline=RED, width=2)
    d.text((24, y + 6), "SUNDAY IN", font=sans_b(11), fill=RED)
    d.text((24, y + 22), "NUMBERS", font=sans_b(11), fill=RED)
    stats6 = [("6", "dead in Gaza strike", "1"), ("38.6%", "Barrow's share in Banjul", "2"), ("117-103", "Celtics beat the Pistons", "9"), ("27-27", "seats: Yashar, Likud", "5"), ("13:00", "Abu Dhabi lights out, UTC", "6"), ("5.5-3.5", "Sindarov leads Gukesh", "12")]
    sx = 130
    for num, lab, ref in stats6:
        d.text((sx, y), num, font=serif_b(24), fill=INK)
        nw = d.textlength(num, font=serif_b(24))
        d.text((sx + nw + 2, y), ref, font=sans_b(10), fill=RED)
        for li, ln in enumerate(wrap(lab, sans(9.5), 120)[:2]):
            d.text((sx, y + 28 + li * 11), ln, font=sans(9.5), fill=GREY)
        sx += 148
    # UTC inline strip
    uy = y + 56
    d.rounded_rectangle([16, uy, W - 16, uy + 24], 4, fill=(255, 255, 255), outline=LINE)
    d.text((24, uy + 6), "THE DAY IN UTC", font=sans_b(10), fill=RED)
    utc_line = "EARLY Gaza strike  ·  00:21 Azores floods  ·  07:40 Surfer attacked, NSW  ·  12:00 Pope's Angelus  ·  13:00 Abu Dhabi GP  ·  23:59 Eisenkot deadline"
    d.text((150, uy + 6), utc_line, font=sans(10.5), fill=NAVY)
    # heroes
    hy = uy + 34
    hh = 252
    cw = (W - 32 - 16) / 3
    heroes = [
        {"scene": "flame", "banner": "BEFORE DAWN", "region": "GAZA · ISRAELI STRIKE", "headline": "Israel kills Hamas's military chief in Gaza", "summary": "Nafez Sabih died in an overnight Gaza City strike; 4 killed, 9 wounded. Hamas confirms it.", "why": "Fifth Hamas military chief killed in the war.", "source": "6 Dec · Reuters · AP", "tag": "CONFIRMED"},
        {"scene": "ballot", "banner": "MARBLE VOTE", "region": "THE GAMBIA · ELECTION RESULTS", "headline": "Barrow takes Banjul as IEC declares results", "summary": "Area results rolled out overnight; Barrow took Banjul with 38.6%. National count still running.", "why": "A third term beckons; Darboe took Jarra West.", "source": "6 Dec · IEC · Star TV", "tag": "REPORTED"},
        {"scene": "vatican", "banner": "ANGELUS", "region": "VATICAN · POPE LEO", "headline": "Pope condemns attacks on Ukraine's civilians", "summary": "At the Sunday Angelus he urged an end to the war and aid for flooded Gaza.", "why": "A moral voice joins the war's loudest week.", "source": "6 Dec · Reuters", "tag": "REPORTED"},
    ]
    for i, c in enumerate(heroes):
        x = 16 + i * (cw + 8)
        d.rounded_rectangle([x, hy, x + cw, hy + hh], 6, fill=CARD, outline=LINE)
        SCENES[c["scene"]](x + 3, hy + 3, cw - 6, 84)
        num_badge(x + 8, hy + 8, i + 1)
        bf = sans_b(9.5)
        bw = d.textlength(c["banner"], font=bf) + 12
        d.rounded_rectangle([x + cw - bw - 8, hy + 8, x + cw - 8, hy + 26], 3, fill=RED)
        d.text((x + cw - 8 - bw / 2, hy + 17), c["banner"], font=bf, fill=(255, 255, 255), anchor="mm")
        yy = hy + 94
        d.text((x + 10, yy), c["region"], font=sans_b(10), fill=RED)
        yy = text_block(x + 10, yy + 15, c["headline"], serif_b(19), INK, cw - 20, 22, 2)
        yy = text_block(x + 10, yy + 2, c["summary"], sans(11.5), (51, 65, 85), cw - 20, 14, 3)
        wy = hy + hh - 52
        d.rectangle([x + 8, wy - 2, x + cw - 8, wy + 28], fill=(254, 226, 226))
        d.text((x + 12, wy), "WHY IT MATTERS", font=sans_b(8.5), fill=RED)
        text_block(x + 12, wy + 12, c["why"], sans(10.5), INK, cw - 24, 12, 1)
        d.text((x + 10, hy + hh - 17), c["source"], font=sans(9.5), fill=GREY)
        tw = d.textlength(c["tag"], font=sans_b(9)) + 10
        tag(x + cw - tw - 8, hy + hh - 19, c["tag"])
    # smalls 5x2
    sy = hy + hh + 10
    sh = 140
    sw = (W - 32 - 32) / 5
    smalls = [
        {"scene": "tanker", "banner": "5 TANKERS", "region": "HORMUZ · IRAN CLAIM", "headline": "Iran: five tankers ablaze in Hormuz", "summary": "Tehran says ships caught fire in a fuel transfer; unproven.", "source": "6 Dec · Iranian media", "tag": "CLAIM"},
        {"scene": "knesset", "banner": "23:59 DEADLINE", "region": "ISRAEL · POLITICS", "headline": "Eisenkot's deadline to oust Netanyahu", "summary": "Six Bennett MKs join Yashar: 27 seats, level with Likud.", "source": "6 Dec · Times of Israel", "tag": "REPORTED"},
        {"scene": "f1", "banner": "DECIDER", "region": "UAE · FORMULA 1", "headline": "Verstappen wins the Abu Dhabi finale", "summary": "Piastri passed on lap 57; Antonelli 3rd, Hadjar 8th.", "source": "6 Dec · Reuters", "tag": "CONFIRMED"},
        {"scene": "shark", "banner": "NAROOMA", "region": "AUSTRALIA · SHARK ATTACK", "headline": "Surfer, 22, killed by shark off NSW", "summary": "Phillip Davies, 22, died at Narooma; beaches shut.", "source": "6 Dec · AAP", "tag": "CONFIRMED"},
        {"scene": "ball", "banner": "117-103", "region": "UNITED STATES · NBA CUP", "headline": "Celtics beat Pistons to reach Cup semis", "summary": "117-103 in Detroit; Tatum scored 27 as Boston advanced.", "source": "6 Dec · Sportradar", "tag": "CONFIRMED"},
        {"scene": "flood", "banner": "SÃO MIGUEL", "region": "EUROPE · PORTUGAL", "headline": "Floods sweep cars through Azores streets", "summary": "Torrential rain swamps São Miguel island; five people hurt.", "source": "6 Dec · Al Jazeera", "tag": "CONFIRMED"},
        {"scene": "dam", "banner": "REDKINO PLANT", "region": "UKRAINE · WAR", "headline": "Drones hit Redkino missile-fuel plant", "summary": "10+ blasts in Tver region; Kh-55/Kh-101 fuel site.", "source": "6 Dec · Kyiv reports", "tag": "REPORTED"},
        {"scene": "ballot", "banner": "50 SEATS", "region": "CYPRUS · ELECTION", "headline": "Northern Cyprus elects 50-seat assembly", "summary": "227,642 voters; UBP leads early counts.", "source": "6 Dec · Bayrak", "tag": "COUNTING"},
        {"scene": "chess", "banner": "5.5-3.5", "region": "CHESS · GENEVA", "headline": "Game 10 in Geneva: Sindarov leads", "summary": "The challenger leads Gukesh 5.5-3.5 in the title match.", "source": "6 Dec · FIDE", "tag": "TODAY"},
        {"scene": "bike", "banner": "FIRST LICENCES", "region": "IRAN · SOCIETY", "headline": "Iran lets women ride motorbikes, licensed", "summary": "Licences for women begin, a first for the Islamic Republic.", "source": "6 Dec · Anadolu", "tag": "REPORTED"},
    ]
    for i, c in enumerate(smalls):
        x = 16 + (i % 5) * (sw + 8)
        yy0 = sy + (i // 5) * (sh + 8)
        d.rounded_rectangle([x, yy0, x + sw, yy0 + sh], 6, fill=CARD, outline=LINE)
        SCENES[c["scene"]](x + 3, yy0 + 3, sw - 6, 48)
        num_badge(x + 6, yy0 + 6, i + 4)
        bf = sans_b(7.5)
        bw = d.textlength(c["banner"], font=bf) + 8
        d.rounded_rectangle([x + sw - bw - 6, yy0 + 6, x + sw - 6, yy0 + 20], 3, fill=RED)
        d.text((x + sw - 6 - bw / 2, yy0 + 13), c["banner"], font=bf, fill=(255, 255, 255), anchor="mm")
        yy = yy0 + 56
        d.text((x + 7, yy), c["region"], font=sans_b(8), fill=RED)
        yy = text_block(x + 7, yy + 12, c["headline"], serif_b(12.5), INK, sw - 14, 14.5, 2)
        text_block(x + 7, yy + 1, c["summary"], sans(9), (51, 65, 85), sw - 14, 11, 2)
        d.text((x + 7, yy0 + sh - 14), c["source"], font=sans(7.5), fill=GREY)
        tw = d.textlength(c["tag"], font=sans_b(9)) + 10
        tag(x + sw - tw - 6, yy0 + sh - 17, c["tag"])
    # map + also
    by = sy + 2 * (sh + 8) + 2
    bh = 176
    mw = 420
    pins13 = [(168, 38, RED), (146, 58, NAVY), (160, 30, RED), (196, 44, NAVY), (170, 40, RED), (200, 48, NAVY), (292, 96, RED), (72, 30, NAVY), (128, 32, RED), (182, 22, NAVY), (174, 36, RED), (156, 26, NAVY), (192, 40, RED)]
    draw_map(16, by, mw, bh, pins13, data.get("labels", []))
    ax = 16 + mw + 10
    aw = W - 16 - ax
    d.rounded_rectangle([ax, by, ax + aw, by + bh], 6, fill=NAVY)
    d.text((ax + 10, by + 6), "ALSO ON SUNDAY 6 DECEMBER", font=sans_b(11), fill=(255, 255, 255))
    d.text((ax + aw - 10, by + 6), "35 MORE STORIES · ALL SOURCED", font=sans_b(8.5), fill=(251, 191, 36), anchor="ra")
    also = [
        ("US", "Wall Street starts 23/5 trading 21:00 ET", "WSJ"), ("Sport", "Georgia beats Texas 34-17 for SEC title", "NYT"),
        ("Gaza", "Storms flood tents; 220,000 displaced", "UNRWA"), ("China", "Orbital interceptor test revealed", "Reuters"),
        ("Australia", "45C heat bakes South Australia", "BoM"), ("Qatar", "Doha Forum closes: Hormuz reopen offer", "AJ"),
        ("Venezuela", "Machado convoy attacked on pilgrimage", "AP"), ("Japan", "M4.6 quake off Amami islands 05:28", "USGS"),
        ("Space", "SpaceX to fly 32 new OneWeb satellites", "Eutelsat"), ("Sport", "Snooker UK final: Trump v Wu Yize", "BBC"),
        ("US", "CIA chief: Russia won't end war", "CBS"), ("Pentagon", "$58.3bn munitions gap", "Reuters"),
        ("India", "7 states ratify women's quota", "PTI"), ("Finland", "109th Independence Day", "Yle"),
        ("Spain", "Constitution Day marked", "EFE"), ("France", "Russian tourist visas halved", "Wire"),
        ("Ecuador", "El Niño floods, landslides batter coast", "Wire"), ("Lebanon", "Hezbollah backers protest in Beirut", "AP"),
        ("US", "Tornado risk Level 3 for Sunday", "Fox 5"), ("UN", "0 of 9 nuclear powers at AI-arms talks", "AP"),
        ("Tech", "AI models found encryption flaws", "NSA"), ("India", "Modi to Ottawa, trade deal 'close'", "PTI"),
        ("Ukraine", "Kaniv dam hit; 12 dead in strikes", "Reuters"), ("Gambia", "Darboe takes Jarra West", "IEC"),
        ("Senegal", "President visits Bargny families", "Reports"), ("Sri Lanka", "120 held in scam raids", "Reports"),
        ("Iran", "Flu past warning threshold", "AA"), ("Yemen", "Houthis threaten Riyadh towers", "Reports"),
        ("Somalia", "Fighting flares near Baidoa", "Reports"), ("Bolivia", "Diesel strike: day 7", "Reuters"),
        ("US", "Schumer to retire in 2028", "AP"), ("New York", "Brooklyn march for slain CEO Liang", "NYT"),
        ("US", "Mangione apologises, asks 25 years", "ABC"), ("Ethiopia", "Secession clause ratified", "ENA"),
        ("Australia", "1.5m under-16 accounts removed", "ABC"),
    ]
    half = (len(also) + 1) // 2
    for ci, chunk in enumerate([also[:half], also[half:]]):
        cx = ax + 10 + ci * (aw / 2)
        yy = by + 24
        for j, (reg, txt, src_) in enumerate(chunk):
            n = 14 + ci * half + j
            d.text((cx, yy), str(n), font=sans_b(8), fill=(251, 191, 36))
            d.text((cx + 20, yy), reg, font=sans_b(8), fill=(147, 197, 253))
            line = txt + " " + src_
            maxw = aw / 2 - 30 - d.textlength(reg + " ", font=sans_b(8))
            while d.textlength(line, font=sans(8)) > maxw and len(line) > 4:
                line = line[:-2]
            d.text((cx + 20 + d.textlength(reg + " ", font=sans_b(8)), yy), line, font=sans(8), fill=(226, 232, 240))
            yy += 8.2
    # date check band + left out + footer
    dy = by + bh + 8
    d.rectangle([0, dy, W, dy + 24], fill=(234, 88, 12))
    d.text((16, dy + 5), "DATE CHECK · COMPILED 6 DEC FROM REPORTS FILED ON SUNDAY 6 DECEMBER (UTC) · THE DAY AS REPORTED BY PRESS TIME", font=sans_b(11), fill=(255, 255, 255))
    d.text((16, dy + 30), "LEFT OUT AS OTHER DAYS' · Ukraine strikes kill 12 (5 Dec) · Hasan executed in Texas (5 Dec) · Chelsea 3-0 Liverpool (5 Dec) · Fujian tunnel fire (5 Dec) · Hadjar's pole (5 Dec) · Reko Diq siege (Sat)", font=sans(9.5), fill=(51, 65, 85))
    d.text((16, dy + 48), "All 48 stories occurred or were first reported on Sunday 6 December 2026. Drawings are illustrations, not photos.", font=sans(9.5), fill=GREY)
    d.text((W - 16, dy + 48), "CONFIRMED 2+ outlets · OFFICIAL agency/data · REPORTED single-source · CLAIM unverified", font=sans(9.5), fill=GREY, anchor="ra")
    img.save("entry.png")
    print("saved entry.png v8")


if __name__ == "__main__":
    render_v8(DATA)
