#!/usr/bin/env python3
"""Draws the 6 December 2026 world-news front page (1024x1024 PNG).

Every story below happened or was first reported on Sunday
6 December 2026. The page is drawn with flat vector-style shapes and
crisp type so it stays legible when shrunk: a masthead naming the
day, a lead row, a grid of regional cards, and an "also today" index.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 46)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GOLD = (180, 83, 9)
TEAL = (15, 118, 110)
GREY = (90, 90, 105)
CARD = (255, 253, 248)
LINE = (200, 192, 172)

F = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)
serif = lambda s: ImageFont.truetype(F + "DejaVuSerif.ttf", s)
sans_b = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, font, fill, width, leading, max_lines=99):
    for i, ln in enumerate(wrap(text, font, width)[:max_lines]):
        d.text((x, y + i * leading), ln, font=font, fill=fill)
    return y + min(len(wrap(text, font, width)), max_lines) * leading


def centered(y, text, font, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)


# ---- masthead ----
d.rectangle([0, 0, W, 10], fill=RED)
centered(18, "THE WORLD IN ONE DAY", serif_b(52), INK)
centered(78, "S U N D A Y  ·  6  D E C E M B E R  2 0 2 6", sans_b(25), RED)
centered(108, "34 stories · 6 continents · politics, war, science, sport & markets — one front page", sans(14.5), GREY)
d.line([24, 132, W - 24, 132], fill=INK, width=3)
d.line([24, 138, W - 24, 138], fill=LINE, width=1)


def tag(x, y, label, color):
    w = d.textlength(label, font=sans_b(11)) + 12
    d.rounded_rectangle([x, y, x + w, y + 17], 3, fill=color)
    d.text((x + 6, y + 2.5), label, font=sans_b(11), fill=(255, 255, 255))
    return x + w


def card(x, y, w, h, region, color, headline, summary, icon=None):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=CARD, outline=LINE, width=1)
    tag(x + 10, y + 9, region, color)
    hy = text_block(x + 10, y + 31, headline, serif_b(16.5), INK, w - 56, 19, 2)
    text_block(x + 10, hy + 2, summary, sans(12), GREY, w - 88, 14.5, 3)
    if icon:
        sx, sy = x + w - 76, y + h - 52
        d.rounded_rectangle([sx, sy, sx + 66, sy + 42], 5, fill=(238, 232, 216), outline=LINE)
        icon(sx + 16, sy + 5)


# ---- little flat icons ----
def icon_globe(x, y):
    d.ellipse([x, y, x + 34, y + 34], outline=NAVY, width=2)
    d.arc([x + 8, y, x + 26, y + 34], 90, 270, fill=NAVY, width=1)
    d.arc([x + 8, y, x + 26, y + 34], 270, 90, fill=NAVY, width=1)
    d.line([x, y + 17, x + 34, y + 17], fill=NAVY, width=1)


def icon_ballot(x, y):
    d.rounded_rectangle([x + 4, y + 10, x + 30, y + 32], 3, outline=GOLD, width=2)
    d.line([x + 4, y + 16, x + 30, y + 16], fill=GOLD, width=2)
    d.ellipse([x + 12, y, x + 22, y + 10], fill=RED)


def icon_wave(x, y):
    for i in range(3):
        d.arc([x, y + i * 9, x + 34, y + 16 + i * 9], 0, 180, fill=TEAL, width=2)
    d.polygon([(x + 20, y - 6), (x + 28, y + 6), (x + 14, y + 6)], fill=NAVY)


def icon_stars(x, y):
    for dx, dy, r in [(6, 8, 2), (16, 4, 3), (26, 12, 2), (10, 20, 3), (22, 24, 2), (30, 28, 2), (4, 28, 2)]:
        d.ellipse([x + dx, y + dy, x + dx + r * 2, y + dy + r * 2], fill=GOLD)
    d.line([x + 6, y + 28, x + 28, y + 6], fill=GOLD, width=1)


def icon_lock(x, y):
    d.rounded_rectangle([x + 6, y + 14, x + 28, y + 32], 3, fill=NAVY)
    d.arc([x + 10, y + 2, x + 24, y + 20], 180, 360, fill=NAVY, width=3)
    d.ellipse([x + 15, y + 20, x + 19, y + 24], fill=(255, 255, 255))


def icon_flag(x, y):
    d.line([x + 6, y, x + 6, y + 32], fill=INK, width=2)
    for r in range(2):
        for c in range(3):
            col = INK if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([x + 6 + c * 8, y + r * 7, x + 14 + c * 8, y + 7 + r * 7], fill=col, outline=INK)


def icon_chart(x, y):
    d.line([x + 2, y + 2, x + 2, y + 30], fill=GREY, width=1)
    d.line([x + 2, y + 30, x + 32, y + 30], fill=GREY, width=1)
    d.line([x + 4, y + 6, x + 14, y + 12, x + 20, y + 10, x + 30, y + 24], fill=RED, width=3)
    d.polygon([(x + 30, y + 24), (x + 24, y + 22), (x + 28, y + 16)], fill=RED)


def icon_flame(x, y):
    d.polygon([(x + 17, y), (x + 26, y + 16), (x + 22, y + 30), (x + 12, y + 30), (x + 8, y + 16)], fill=RED)
    d.polygon([(x + 17, y + 12), (x + 21, y + 20), (x + 18, y + 28), (x + 14, y + 20)], fill=GOLD)


def icon_clock(x, y):
    d.ellipse([x + 2, y + 2, x + 32, y + 32], outline=INK, width=2)
    d.line([x + 17, y + 17, x + 17, y + 7], fill=RED, width=3)
    d.line([x + 17, y + 17, x + 24, y + 17], fill=INK, width=2)


def icon_ball(x, y):
    d.ellipse([x + 4, y + 4, x + 30, y + 30], outline=INK, width=2)
    d.polygon([(x + 17, y + 11), (x + 22, y + 16), (x + 19, y + 22), (x + 14, y + 22), (x + 12, y + 16)], fill=INK)


def icon_dam(x, y):
    d.rectangle([x + 2, y + 8, x + 32, y + 16], fill=GREY)
    for i in range(3):
        d.rectangle([x + 5 + i * 10, y + 16, x + 9 + i * 10, y + 24], fill=GREY)
    for i in range(2):
        d.arc([x, y + 20 + i * 7, x + 34, y + 32 + i * 7], 0, 180, fill=TEAL, width=2)
    d.polygon([(x + 26, y), (x + 30, y + 8), (x + 22, y + 8)], fill=RED)


def icon_mountain(x, y):
    d.polygon([(x, y + 30), (x + 12, y + 8), (x + 22, y + 30)], fill=TEAL)
    d.polygon([(x + 12, y + 30), (x + 24, y + 14), (x + 34, y + 30)], fill=NAVY)
    d.polygon([(x + 9, y + 13), (x + 12, y + 8), (x + 15, y + 13)], fill=(255, 255, 255))
    d.polygon([(x + 4, y + 30), (x + 8, y + 23), (x + 12, y + 30)], fill=GOLD)


def icon_tanker(x, y):
    d.polygon([(x + 2, y + 22), (x + 32, y + 22), (x + 27, y + 30), (x + 7, y + 30)], fill=INK)
    d.rectangle([x + 8, y + 16, x + 24, y + 22], fill=GREY)
    d.polygon([(x + 16, y + 2), (x + 21, y + 10), (x + 18, y + 16), (x + 13, y + 16), (x + 11, y + 10)], fill=RED)
    d.arc([x, y + 28, x + 34, y + 38], 0, 180, fill=TEAL, width=2)


def icon_f1(x, y):
    d.rectangle([x + 4, y + 20, x + 30, y + 25], fill=RED)
    d.polygon([(x + 12, y + 20), (x + 17, y + 12), (x + 23, y + 20)], fill=RED)
    d.rectangle([x + 27, y + 10, x + 31, y + 20], fill=INK)
    d.ellipse([x + 6, y + 23, x + 13, y + 30], fill=INK)
    d.ellipse([x + 22, y + 23, x + 29, y + 30], fill=INK)
    d.line([x, y + 31, x + 34, y + 31], fill=GREY, width=1)


def icon_mine(x, y):
    d.polygon([(x, y + 30), (x + 14, y + 10), (x + 34, y + 30)], fill=GOLD)
    d.polygon([(x + 13, y + 30), (x + 17, y + 21), (x + 21, y + 30)], fill=INK)
    d.line([x + 24, y + 4, x + 30, y + 12], fill=INK, width=2)
    d.line([x + 20, y + 8, x + 28, y + 6], fill=INK, width=2)


# ---- lead row ----
ly = 148
# lead card: Eisenkot deadline, with a drawn parliament + midnight clock
d.rounded_rectangle([24, ly, 540, ly + 186], 8, fill=(30, 58, 95), outline=LINE)
# parliament silhouette
bx, by = 56, ly + 122
d.rectangle([bx, by, bx + 176, by + 50], fill=(240, 234, 214))
for i in range(6):
    d.rectangle([bx + 12 + i * 27, by + 13, bx + 20 + i * 27, by + 50], fill=NAVY)
d.polygon([(bx - 8, by), (bx + 88, by - 32), (bx + 184, by)], fill=(240, 234, 214))
d.ellipse([bx + 128, by - 74, bx + 164, by - 38], fill=(30, 58, 95), outline=(240, 234, 214), width=3)
d.line([bx + 146, by - 56, bx + 146, by - 68], fill=RED, width=3)
d.line([bx + 146, by - 56, bx + 155, by - 56], fill=(240, 234, 214), width=2)
d.text((264, ly + 14), "LEAD STORY · ISRAEL", font=sans_b(12), fill=(250, 204, 21))
text_block(264, ly + 34, "Eisenkot's midnight deadline to form a government", serif_b(22), (255, 255, 255), 258, 25, 4)
text_block(264, ly + 122, "Gadi Eisenkot must tell President Herzog by midnight Sunday that he has a government to replace Netanyahu's — or ask for 14 more days.", sans(12.5), (219, 234, 254), 258, 15.5, 4)

card(552, ly, 448, 89, "GAZA · WAR", RED, "Israel says Hamas military chief killed in Gaza",
     "The IDF announced the killing amid continued strikes.", icon_flame)
card(552, ly + 97, 448, 89, "PAKISTAN · ASIA", GOLD, "Eight hostages killed in Reko Diq mine attack",
     "Insurgents stormed the Balochistan mining project.", icon_mine)

# ---- middle grid: 3 x 3 ----
gy = ly + 198
cw, chh, gap = 325, 106, 10
stories = [
    ("UKRAINE · EUROPE", NAVY, "12 dead as Russian strikes hit Kaniv dam", "CIA chief: Putin unlikely to seek peace before spring 2027.", icon_dam),
    ("PAPUA · INDONESIA", TEAL, "Papua unrest toll rises to 62; 12,000 displaced", "Komnas HAM monitors shelters in Jayapura; police name hoax suspects.", icon_mountain),
    ("GAMBIA · AFRICA", GOLD, "Gambia votes with marbles as Barrow seeks 3rd term", "The world's most analog ballot — marbles dropped into drums — faces replacement.", icon_ballot),
    ("TEXAS · USA", RED, "Fort Hood shooter executed by firing squad", "Nidal Hasan's execution was the first U.S. military execution since 1961.", icon_clock),
    ("HORMUZ · MIDDLE EAST", RED, "Five tankers ablaze in Hormuz, Iran says", "A U.S. F-16 went down near the strait; friendly fire is being investigated.", icon_tanker),
    ("AUSTRALIA · OCEANIA", TEAL, "Surfer killed by shark off New South Wales", "Handkerchief Beach attack; under-16 social ban hits 1.5M accounts.", icon_wave),
    ("SCIENCE · SPACE", NAVY, "Gaia releases map of 2 billion stars", "ESA publishes half of Gaia's 11-year dataset and a trove of discoveries.", icon_stars),
    ("TECH · AI", NAVY, "AI models find cracks in internet encryption", "OpenAI and Anthropic say unreleased models found flaws; no immediate threat.", icon_lock),
    ("SPORT · F1", RED, "Hadjar takes maiden F1 pole at Abu Dhabi finale", "The rookie beat Verstappen to pole for Sunday's season decider.", icon_f1),
]
for i, (region, color, head, summ, icon) in enumerate(stories):
    x = 24 + (i % 3) * (cw + gap)
    y = gy + (i // 3) * (chh + gap)
    card(x, y, cw, chh, region, color, head, summ, icon)

# ---- by the numbers strip ----
ny = gy + 3 * (chh + gap) + 2
d.rounded_rectangle([24, ny, W - 24, ny + 30], 6, fill=INK)
centered(ny + 7, "BY THE NUMBERS   ·   62 dead in Papua   ·   $44,341 Bitcoin   ·   2 billion stars mapped   ·   1.5M accounts   ·   12 dead in Ukraine", sans_b(13), (250, 204, 21))

# ---- also today index ----
ay = ny + 40
d.line([24, ay, W - 24, ay], fill=INK, width=2)
d.text((24, ay + 7), "ALSO TODAY — 6 DECEMBER 2026", font=sans_b(15), fill=INK)
also = [
    ("USA", "Schumer to retire in 2028 after nearly 50 years"),
    ("USA", "6,000 jobs lost in November; Fed still set to raise"),
    ("MARKETS", "Bitcoin sinks to $44,341, down 25.6% in 5 days"),
    ("CONGO", "Ebola deaths pass 6,000"),
    ("VENEZUELA", "Nobel laureate Machado's convoy stoned"),
    ("BRAZIL", "President Lula undergoes successful surgery"),
    ("CHINA", "Tunnel blaze kills 26; water cannon at PH ship"),
    ("IRAN", "Nuclear doctrine shift hinted; women get bike licences"),
    ("SENEGAL", "President visits families after Bargny tragedy"),
    ("CHANNEL", "Three migrants dead in two days of crossings"),
    ("INDONESIA", "Persib beat Persebaya 3–1; coach Tavares sacked"),
    ("INDONESIA", "Wage subsidy set at Rp600k; Menag wins ASEAN award"),
    ("CULTURE", "Billie Holiday pardoned; Buffett laid to rest"),
    ("CLIMATE", "El Niño weakens a key defence against warming"),
    ("TECH", "Congress grills Nvidia's Huang over China laws"),
    ("PHILIPPINES", "Witness: Duterte controlled Davao police (ICC)"),
    ("SPORT", "Celtics beat Pistons, reach NBA Cup semi-finals"),
    ("YEMEN", "Houthis threaten Riyadh towers and Aramco HQ"),
    ("LEBANON", "Hezbollah campaigns to defend its existence"),
    ("FRANCE", "Tourist visas for Russians halved"),
    ("BRITAIN", "Spy chief: global conflicts are merging"),
    ("CYBER", "122 ransomware claims recorded in 48 hours"),
]
col_w = (W - 48 - 16) // 2
for i, (region, text) in enumerate(also):
    x = 24 + (i // 11) * (col_w + 16)
    y = ay + 32 + (i % 11) * 19
    d.text((x, y), region, font=sans_b(10.5), fill=RED)
    rw = d.textlength(region, font=sans_b(10.5)) + 8
    text_block(x + rw, y - 1, text, sans(11.5), INK, col_w - rw, 13, 1)

# ---- footer ----
fy = H - 44
d.line([24, fy, W - 24, fy], fill=LINE, width=1)
centered(fy + 8, "Every story happened or was first reported on Sunday 6 December 2026 · Compiled from NYT, Reuters & wire reports", sans(11), GREY)
centered(fy + 24, "Drawn for make.fun's daily news-image contest — the picture of this day", sans_b(11), NAVY)

img.save("entry.png", optimize=True)
print("saved entry.png")
