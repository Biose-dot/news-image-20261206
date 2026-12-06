#!/usr/bin/env python3
"""Generate the front-page image for news-image-20261206.

Deterministic: fixed layout, fixed strings, no randomness, no clock.
Python 3 standard library + Pillow only. Writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 32
COL_W = 460

INK = (20, 20, 20)
BODY_GREY = (60, 60, 60)
RULE = (40, 40, 40)
PAPER = (255, 255, 255)

SKY = (176, 216, 240)
SEA = (31, 111, 168)
SUN = (255, 205, 60)
CLOUD = (255, 255, 255)
JET = (45, 55, 70)
HULL = (30, 35, 45)
DECK = (200, 205, 210)
SMOKE = (120, 120, 120)
SMOKE_LIGHT = (175, 175, 175)
FLAME = (255, 140, 30)
WAVE = (220, 240, 250)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except Exception:
        return ImageFont.load_default()


def serif_bold(size):
    return load("DejaVuSerif-Bold.ttf", size)


def sans(size):
    return load("DejaVuSans.ttf", size)


def sans_bold(size):
    return load("DejaVuSans-Bold.ttf", size)


def wrap(text, fnt, max_w):
    lines = []
    cur = ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def trunc(text, fnt, max_w):
    if fnt.getlength(text) <= max_w:
        return text
    while text and fnt.getlength(text + "...") > max_w:
        text = text[:-1]
    return text + "..."


# ---------------------------------------------------------------- page setup
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=3)


def centered(y, text, fnt, fill=INK):
    x = (W - d.textlength(text, font=fnt)) / 2
    d.text((x, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- masthead
centered(22, "THE SUNDAY EDITION", serif_bold(58))
centered(88, "Sunday, 6 December 2026", sans(26))
d.line([(MARGIN, 122), (W - MARGIN, 122)], fill=RULE, width=3)
d.line([(MARGIN, 128), (W - MARGIN, 128)], fill=RULE, width=1)

# ---------------------------------------------------------------- lead headline
y = 138
for line in wrap("F-16 CRASHES NEAR THE STRAIT OF HORMUZ",
                 sans_bold(46), W - 2 * MARGIN):
    centered(y, line, sans_bold(46))
    y += 54

y = 250
for line in ("Pilot rescued by an uncrewed drone boat - as five oil",
             "tankers catch fire in the strait, Iran says."):
    centered(y, line, sans(21))
    y += 27

# ---------------------------------------------------------------- illustration
IX0, IY0, IX1, IY1 = MARGIN, 306, W - MARGIN, 522
d.rectangle([IX0, IY0, IX1, 420], fill=SKY)
d.rectangle([IX0, 420, IX1, IY1], fill=SEA)
d.rectangle([IX0, IY0, IX1, IY1], outline=INK, width=2)

# sun and clouds
d.ellipse([880 - 26, 330 - 26, 880 + 26, 330 + 26], fill=SUN,
          outline=(230, 170, 20), width=2)
for (cx, cy, rx, ry) in [(150, 338, 55, 12), (330, 326, 48, 10),
                         (660, 352, 52, 11)]:
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=CLOUD)

# jet flying over the strait (flat shapes, no text)
d.polygon([(110, 376), (215, 360), (255, 370), (215, 382), (110, 386)],
          fill=JET)
d.polygon([(120, 376), (140, 352), (155, 374)], fill=JET)
d.polygon([(165, 380), (140, 404), (185, 382)], fill=JET)
d.polygon([(108, 374), (122, 358), (130, 374)], fill=JET)
d.ellipse([222, 364, 240, 374], fill=(180, 210, 225))
# thin contrail trailing the jet
d.line([(96, 372), (110, 376)], fill=(235, 245, 250), width=2)
d.line([(96, 384), (110, 384)], fill=(235, 245, 250), width=2)

# tanker 1 (left), smoking
d.rectangle([90, 448, 360, 478], fill=HULL)
d.rectangle([120, 432, 200, 448], fill=DECK)
d.rectangle([300, 428, 320, 448], fill=(90, 90, 90))
d.polygon([(150, 432), (160, 414), (172, 432)], fill=FLAME)
d.polygon([(180, 432), (188, 418), (198, 432)], fill=(255, 190, 60))
for (cx, cy, r, col) in [(310, 416, 12, SMOKE), (322, 398, 15, SMOKE_LIGHT),
                         (338, 380, 18, SMOKE)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

# tanker 2 (right), smoking
d.rectangle([560, 455, 880, 482], fill=HULL)
d.rectangle([600, 440, 680, 455], fill=DECK)
d.rectangle([800, 432, 820, 455], fill=(90, 90, 90))
d.polygon([(640, 440), (650, 424), (662, 440)], fill=FLAME)
for (cx, cy, r, col) in [(810, 420, 12, SMOKE), (822, 402, 15, SMOKE_LIGHT),
                         (838, 384, 18, SMOKE)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

# waves
for (wx, wy) in [(120, 495), (300, 502), (480, 494), (660, 502), (830, 496)]:
    d.arc([wx, wy, wx + 60, wy + 14], start=200, end=340, fill=WAVE, width=2)
for (wx, wy) in [(420, 430), (700, 428), (940, 430)]:
    d.arc([wx, wy, wx + 40, wy + 10], start=200, end=340, fill=WAVE, width=2)

# ---------------------------------------------------------------- briefs grid
WORLD = [
    ("Militants storm Pakistan mine camp",
     "Eight workers dead, including two South Africans."),
    ("Tunnel tyre fire kills 26 in China",
     "Blaze in the Jikeng tunnel in Fujian province."),
    ("Gambia votes with marbles",
     "Barrow seeks third term; results due today."),
    ("First US military execution in 65 years",
     "Nidal Hasan executed, the first in 65 years."),
    ("Floods swamp tent camps in Gaza",
     "Tents inundated as floodwater sweeps through camps."),
    ("MI6 chief urges AI hotlines with China",
     "Head of MI6 urges crisis hotlines with Beijing."),
    ("Riots rock Papua New Guinea",
     "Deaths, injuries and mass displacement in riots."),
    ("Raids on villages in Plateau state",
     "Dozens killed in Nigeria attacks; buildings destroyed."),
]

BUSINESS = [
    ("US payrolls fall by 6,000 in November",
     "Jobs dip in November, payrolls data show."),
    ("India quota Bill clears Parliament",
     "Bill now goes to the states for approval."),
    ("US launches audit of H-1B and PERM",
     "Visa and labour programmes audited to weed out fraud."),
    ("Huang grilling a 'preview' for big tech",
     "Senate grilling of Jensen Huang may foreshadow more."),
]

SPORT = [
    ("Barcelona beat Celta Vigo 4-1",
     "Raphinha scores a brace as Barca widen La Liga lead."),
    ("Man United fans block team bus",
     "Coventry match delayed after fans block the bus."),
]

SCIENCE = [
    ("India's mehndi joins UNESCO list",
     "Henna art added to the UNESCO heritage list."),
    ("Europa Clipper buzzes Earth",
     "NASA probe flies past Earth on its way to Jupiter."),
]


def draw_section(x, y, title, items):
    d.text((x, y), title, font=sans_bold(18), fill=INK)
    d.line([(x, y + 24), (x + COL_W, y + 24)], fill=RULE, width=2)
    y += 32
    for title_text, body_text in items:
        d.text((x, y), trunc(title_text, sans_bold(19), COL_W),
               font=sans_bold(19), fill=INK)
        d.text((x, y + 22), trunc(body_text, sans(16), COL_W),
               font=sans(16), fill=BODY_GREY)
        y += 44
    return y


BY = 534
draw_section(MARGIN, BY, "WORLD", WORLD)
ry = BY
for title, items in (("BUSINESS", BUSINESS), ("SPORT", SPORT),
                     ("SCIENCE", SCIENCE)):
    ry = draw_section(W - MARGIN - COL_W, ry, title, items)
    ry += 8

d.line([(W // 2, BY), (W // 2, 976)], fill=(180, 180, 180), width=1)


img.save(OUT, "PNG", optimize=True)
print("wrote", OUT)
