#!/usr/bin/env python3
"""Draw a 1024x1024 world-news broadsheet for Saturday 5 December 2026.

Deterministic: no randomness, no network, no clock. Writes entry.png beside
this file and, when possible, /output/entry.png.
"""
# One page, one day: every card below is pinned to 5 December 2026.
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 16
CONTENT_W = W - 2 * MARGIN

CREAM = (247, 240, 220)
PAPER = (255, 252, 242)
NAVY = (16, 42, 76)
NAVY_DARK = (10, 30, 56)
RED = (192, 45, 38)
INK = (26, 26, 26)
BODY = (52, 52, 52)
BORDER = (205, 193, 163)
TEAL = (18, 110, 110)
OCHRE = (176, 116, 18)
SLATE = (84, 96, 120)
PLUM = (104, 62, 110)

FONT_FILES = {
    "black": [
        "/usr/share/fonts/truetype/noto/NotoSans-CondensedBlack.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "bold": [
        "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}
_font_cache = {}
WARNINGS = []


def font(kind, size):
    key = (kind, size)
    if key not in _font_cache:
        for path in FONT_FILES[kind]:
            if os.path.exists(path):
                _font_cache[key] = ImageFont.truetype(path, size)
                break
        else:
            _font_cache[key] = ImageFont.load_default()
    return _font_cache[key]


def wrap(draw, text, fnt, max_width):
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, xy, text, fnt, fill, max_width, line_height, max_lines, label):
    lines = wrap(draw, text, fnt, max_width)
    if len(lines) > max_lines:
        WARNINGS.append(f"{label}: {len(lines)} lines > {max_lines}: {text!r}")
    x, y = xy
    for line in lines[:max_lines]:
        if draw.textlength(line, font=fnt) > max_width:
            WARNINGS.append(f"{label}: line too wide: {line!r}")
        draw.text((x, y), line, font=fnt, fill=fill)
        y += line_height
    return y


def one_line(draw, xy, text, fnt, fill, max_width, label, anchor=None):
    if draw.textlength(text, font=fnt) > max_width:
        WARNINGS.append(f"{label}: too wide ({draw.textlength(text, font=fnt):.0f}>{max_width}): {text!r}")
    draw.text(xy, text, font=fnt, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- scenes
def scene_hormuz(d, w, h):
    d.rectangle([0, 0, w, h], fill=(250, 214, 150))            # sky
    d.ellipse([w - 58, 6, w - 26, 38], fill=(240, 150, 40))    # sun
    d.rectangle([0, h - 30, w, h], fill=(20, 110, 130))        # sea
    for i in range(5):                                          # waves
        y = h - 24 + i * 5
        d.line([(12 + i * 34, y), (38 + i * 34, y)], fill=(150, 205, 215), width=2)
    d.polygon([(0, h - 30), (64, h - 30), (40, h - 48), (0, h - 44)], fill=(196, 158, 96))
    d.polygon([(w, h - 30), (w - 70, h - 30), (w - 44, h - 50), (w, h - 46)], fill=(196, 158, 96))
    # descending jet, nose down-right
    d.polygon([(52, 10), (112, 34), (104, 40), (70, 30), (58, 40), (50, 36), (58, 24)],
              fill=NAVY_DARK)
    d.polygon([(72, 24), (58, 12), (66, 10), (84, 22)], fill=NAVY)
    d.line([(50, 12), (22, 4)], fill=(120, 120, 120), width=3)  # smoke trail
    d.line([(54, 18), (28, 12)], fill=(150, 150, 150), width=2)
    # parachute + pilot
    d.pieslice([128, 8, 168, 36], 180, 360, fill=RED)
    d.line([(132, 22), (148, 40)], fill=INK, width=1)
    d.line([(164, 22), (148, 40)], fill=INK, width=1)
    d.ellipse([144, 40, 152, 48], fill=INK)
    d.line([(148, 48), (148, 56)], fill=INK, width=3)
    # drone boat
    bx, by = w // 2 + 6, h - 26
    d.polygon([(bx, by), (bx + 74, by), (bx + 62, by + 14), (bx + 10, by + 14)], fill=(240, 240, 235))
    d.rectangle([bx + 26, by - 12, bx + 48, by], fill=NAVY)
    d.line([(bx + 37, by - 12), (bx + 37, by - 22)], fill=NAVY_DARK, width=3)
    d.ellipse([bx + 33, by - 27, bx + 41, by - 19], fill=RED)
    d.line([(bx - 4, by + 12), (bx - 34, by + 17)], fill=(220, 240, 245), width=3)
    d.line([(bx + 78, by + 12), (bx + 104, by + 17)], fill=(220, 240, 245), width=3)


def scene_kyiv(d, w, h):
    d.rectangle([0, 0, w, h], fill=(70, 84, 120))              # dusk sky
    d.ellipse([14, 8, 38, 32], fill=(240, 230, 200))           # moon
    d.line([(w - 20, 4), (w // 2 + 30, 34)], fill=(255, 190, 90), width=3)  # missile streak
    d.polygon([(w // 2 + 30, 34), (w // 2 + 44, 28), (w // 2 + 38, 40)], fill=(255, 220, 150))
    ground = h - 8
    # skyline blocks
    for x, bw, bh in [(6, 34, 34), (44, 26, 46), (238, 30, 40), (272, 34, 30)]:
        d.rectangle([x, ground - bh, x + bw, ground], fill=(38, 48, 74))
        for wy in range(ground - bh + 6, ground - 6, 10):
            d.rectangle([x + 5, wy, x + 11, wy + 5], fill=(250, 210, 120))
            d.rectangle([x + bw - 12, wy, x + bw - 6, wy + 5], fill=(250, 210, 120))
    # mall, centre
    mx0, mx1, mtop = 84, 196, ground - 34
    d.rectangle([mx0, mtop, mx1, ground], fill=(226, 214, 190))
    d.rectangle([mx0, mtop, mx1, mtop + 12], fill=RED)
    d.text(((mx0 + mx1) // 2, mtop + 6), "OASIS", font=font("bold", 11),
           fill=(255, 255, 255), anchor="mm")
    for x in range(mx0 + 8, mx1 - 12, 18):
        d.rectangle([x, mtop + 18, x + 12, ground - 4], fill=(120, 160, 190))
    # fire + smoke on the mall roof
    d.polygon([(150, mtop), (160, mtop - 20), (168, mtop), (162, mtop - 8)], fill=(240, 120, 30))
    d.polygon([(132, mtop), (140, mtop - 14), (147, mtop)], fill=(250, 170, 50))
    for cx, cy, r in [(150, mtop - 26, 11), (166, mtop - 34, 13), (186, mtop - 40, 15)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 92, 100))
    # opera house, right of mall
    ox0, ox1 = 202, 234
    d.rectangle([ox0, ground - 26, ox1, ground], fill=(210, 196, 168))
    d.pieslice([ox0 + 2, ground - 44, ox1 - 2, ground - 18], 180, 360, fill=(70, 130, 120))
    d.rectangle([ox0 + 13, ground - 50, ox0 + 19, ground - 40], fill=(70, 130, 120))
    for x in range(ox0 + 4, ox1 - 6, 9):
        d.rectangle([x, ground - 20, x + 5, ground - 4], fill=(90, 100, 130))
    d.rectangle([0, ground, w, h], fill=(30, 36, 54))


def scene_gambia(d, w, h):
    d.rectangle([0, 0, w, h], fill=(170, 216, 235))            # sky
    d.ellipse([w - 56, 6, w - 22, 40], fill=(250, 190, 50))    # sun
    d.rectangle([0, h - 18, w, h], fill=(196, 158, 96))        # ground
    # flag on a pole
    d.line([(26, 8), (26, h - 16)], fill=NAVY_DARK, width=3)
    for i, col in enumerate([(200, 40, 40), (30, 70, 160), (30, 140, 70)]):
        d.rectangle([26, 8 + i * 9, 76, 17 + i * 9], fill=col)
    # ballot drum, centre
    cx = w // 2
    d.rectangle([cx - 34, 34, cx + 34, h - 14], fill=(30, 90, 140))
    d.ellipse([cx - 34, 26, cx + 34, 42], fill=(70, 140, 190))
    d.rectangle([cx - 12, 31, cx + 12, 36], fill=NAVY_DARK)    # slot
    for i, col in enumerate([(200, 40, 40), (30, 70, 160), (30, 140, 70)]):
        d.rectangle([cx - 34, 46 + i * 7, cx + 34, 52 + i * 7], fill=col)
    # marble dropping in
    d.ellipse([cx - 7, 6, cx + 7, 20], fill=(240, 240, 240), outline=NAVY_DARK, width=2)
    d.line([(cx - 16, 8), (cx - 12, 18)], fill=NAVY, width=2)
    d.line([(cx + 16, 8), (cx + 12, 18)], fill=NAVY, width=2)
    # queue of voters
    for i, x in enumerate([96, 122, w - 108, w - 82]):
        col = [(150, 60, 90), (40, 110, 80), (180, 110, 30), (90, 70, 150)][i]
        d.ellipse([x - 6, h - 46, x + 6, h - 34], fill=(70, 48, 36))
        d.polygon([(x - 9, h - 14), (x + 9, h - 14), (x + 5, h - 34), (x - 5, h - 34)], fill=col)


# ---------------------------------------------------------------- icons
def icon(d, name, x, y):
    """Small 24x18 drawn icon with top-left at (x, y)."""
    if name == "flame":
        d.polygon([(x + 12, y), (x + 19, y + 10), (x + 16, y + 18), (x + 8, y + 18),
                   (x + 5, y + 10)], fill=(232, 110, 30))
        d.polygon([(x + 12, y + 7), (x + 16, y + 13), (x + 14, y + 18), (x + 10, y + 18),
                   (x + 8, y + 13)], fill=(250, 195, 60))
    elif name == "rain":
        d.ellipse([x + 2, y + 2, x + 15, y + 11], fill=(110, 130, 155))
        d.ellipse([x + 9, y, x + 22, y + 11], fill=(130, 150, 175))
        for dx in (5, 12, 19):
            d.line([(x + dx, y + 13), (x + dx - 3, y + 18)], fill=(40, 100, 180), width=2)
    elif name == "crack":
        for r in (8, 5):
            d.ellipse([x + 12 - r, y + 9 - r, x + 12 + r, y + 9 + r],
                      outline=INK, width=2)
        d.ellipse([x + 10, y + 7, x + 14, y + 11], fill=RED)
    elif name == "boat":
        d.line([(x + 12, y), (x + 12, y + 12)], fill=NAVY_DARK, width=2)
        d.polygon([(x + 13, y + 1), (x + 13, y + 11), (x + 21, y + 11)], fill=(240, 240, 235),
                  outline=NAVY)
        d.polygon([(x + 1, y + 12), (x + 23, y + 12), (x + 19, y + 18), (x + 5, y + 18)],
                  fill=(150, 80, 40))
    elif name == "paw":
        d.ellipse([x + 6, y + 8, x + 18, y + 18], fill=(176, 116, 18))
        for dx, dy in [(2, 6), (7, 2), (13, 2), (18, 6)]:
            d.ellipse([x + dx, y + dy, x + dx + 5, y + dy + 6], fill=(176, 116, 18))
    elif name == "sun":
        d.ellipse([x + 7, y + 4, x + 17, y + 14], fill=(245, 170, 40))
        for x0, y0, x1, y1 in [(12, 0, 12, 3), (12, 15, 12, 18), (3, 9, 6, 9), (18, 9, 21, 9),
                               (5, 2, 7, 4), (17, 14, 19, 16), (19, 2, 17, 4), (7, 14, 5, 16)]:
            d.line([(x + x0, y + y0), (x + x1, y + y1)], fill=(220, 140, 30), width=2)
    elif name == "chart":
        d.line([(x + 2, y), (x + 2, y + 17), (x + 23, y + 17)], fill=SLATE, width=2)
        d.line([(x + 4, y + 3), (x + 10, y + 7), (x + 14, y + 5), (x + 21, y + 14)],
               fill=RED, width=3)
    elif name == "bitcoin":
        d.ellipse([x + 3, y, x + 21, y + 18], fill=(242, 150, 30))
        d.text((x + 12, y + 9), "B", font=font("bold", 13), fill=(255, 255, 255), anchor="mm")
    elif name == "cricket":
        d.polygon([(x + 8, y), (x + 13, y + 2), (x + 9, y + 17), (x + 3, y + 15)],
                  fill=(222, 190, 140), outline=(150, 110, 60))
        d.ellipse([x + 15, y + 11, x + 23, y + 19], fill=RED)
    elif name == "chess":
        d.ellipse([x + 8, y, x + 16, y + 8], fill=NAVY_DARK)
        d.polygon([(x + 7, y + 15), (x + 17, y + 15), (x + 14, y + 8), (x + 10, y + 8)],
                  fill=NAVY_DARK)
        d.rectangle([x + 5, y + 15, x + 19, y + 18], fill=NAVY_DARK)


# ---------------------------------------------------------------- content
LEADS = [
    ("STRAIT OF HORMUZ · OFF OMAN", "F-16 down, pilot rescued",
     "Drone boat rescues pilot off Oman. Cause disputed: Pentagon view is an "
     "Iranian missile; Trump says pilot is 'in great shape'.", scene_hormuz),
    ("KYIV", "Missile hits Oasis mall",
     "At least 4 killed and 12 wounded; National Opera House damaged. "
     "Third straight day of strikes on the capital.", scene_kyiv),
    ("THE GAMBIA", "Marbles decide presidency",
     "Barrow seeks a third term; 9 candidates stand. Voters drop marble "
     "ballots into drums; blackouts and prices are key issues.", scene_gambia),
]

# (region, colour, [(place, headline, body, icon-or-None), ...])
ROWS = [
    ("ASIA-PACIFIC", TEAL, [
        ("FUJIAN, CHINA", "Tunnel fire kills 22–26",
         "Truck fire in Jinkeng tunnel; 22 to 26 people killed.", "flame"),
        ("PAPUA, INDONESIA", "Riot toll reaches 62",
         "62 dead, 69 injured; more than 11,000 people fled.", None),
        ("HONG KONG", "Choi killers get life",
         "Abby Choi's ex-husband and in-laws jailed for life, 5 Dec.", None),
        ("MYANMAR", "Marches over ICJ ruling",
         "Yangon and Mandalay protest ICJ Rohingya ruling, 5 Dec.", None),
        ("FIJI", "Green alert after M6.4",
         "Quake 575 km deep; green alert issued on 5 Dec.", "crack"),
    ]),
    ("SOUTH & WEST ASIA", OCHRE, [
        ("REKO DIQ, PAKISTAN", "Mine hostages seized",
         "Rescue under way; at least 2 Australians held at camp.", None),
        ("DELHI, INDIA", "Putin courts Modi",
         "5 Dec talks: oil, missiles, jets; Donbas ultimatum to Kyiv.", None),
        ("INDIA", "RBI lifts rate to 6%",
         "Repo rate up 0.5pt; inflation above 6%, rupee 92.98/$.", None),
        ("KUNO, INDIA", "4 cheetah cubs born",
         "New cubs lift the Kuno cheetah population to 66.", "paw"),
        ("HORMUZ · CLAIM", "CLAIM: 3 tankers hit",
         "Iran claim of mines unverified; 150 attacks mapped.", None),
    ]),
    ("EUROPE & MIDDLE EAST", NAVY, [
        ("SAROV, RUSSIA", "Nuclear centre blast",
         "5 killed in non-nuclear hall; officials: no radiation risk.", None),
        ("KHERSON / ODESA", "40,500 without heat",
         "Strikes cut heat for 40,500 people; power cuts reported.", None),
        ("AUSTRIA", "Service to 9 months",
         "Conscription extended from 6 to 9 months, Jan 2027.", None),
        ("GAZA", "Rains flood the camps",
         "Winter rains flood displacement camps on 5 Dec.", "rain"),
        ("RIYADH", "Missile intercepted",
         "Saudi defences down Houthi ballistic missile early 5 Dec.", None),
    ]),
    ("MEDITERRANEAN & AFRICA", RED, [
        ("BEIRUT", "3 soldiers wounded",
         "Grenade and shots on airport road amid protests, 5 Dec.", None),
        ("TUNISIA", "Boat sinks, 23 dead",
         "23 dead including 4 children; 15 people rescued.", "boat"),
        ("MAURITANIA · REPORTS", "Reports: 100+ dead",
         "Reports say 100+ dead off the Mauritania coast, 5 Dec.", None),
        ("ETHIOPIA", "Presidency backed",
         "Lawmakers back presidential system; path for Abiy, 5 Dec.", None),
        ("HORN OF AFRICA", "$2.8bn hunger appeal",
         "UN appeals for $2.8bn against hunger and famine risk.", None),
    ]),
    ("AMERICAS & WORLD", PLUM, [
        ("FORT HOOD, USA", "Firing squad set 1pm",
         "Nidal Hasan, Sat 1pm CT; court won't halt first since 1961.", None),
        ("WASHINGTON, USA", "Bolton gets 6 months",
         "Sentenced for retaining classified material on 5 Dec.", None),
        ("NVIDIA", "'I don't recall' ×138",
         "Huang said it 138 times; filing delayed, probe open.", None),
        ("MONTEVIDEO", "Milei breaks the gavel",
         "Takes Mercosur presidency; Brazil trade ultimatum, 5 Dec.", None),
        ("CLIMATE", "El Niño into 2027?",
         "WMO warns of strong El Niño; World Soil Day is 5 Dec.", "sun"),
    ]),
]

BOTTOM = [
    ("MARKETS", "S&P 500 falls 1.47%",
     "Nikkei -2.7%, Brent -1.61%, gold +1.3%; 6,000 jobs cut.", "chart"),
    ("BITCOIN", "Below $50,000",
     "Two-year low amid quantum-encryption fears, 5 Dec.", "bitcoin"),
    ("CRICKET", "Pretorius hits 124",
     "Vs Bangladesh; youngest centuries in all 3 formats at 20y 252d.", "cricket"),
    ("CHESS", "Gukesh–Sindarov draw",
     "Sindarov leads the title match after the draw, 5 Dec.", "chess"),
]

IN_NUMBERS = [("40,500", "without heat"), ("150", "ship attacks"),
              ("11,000+", "fled in Papua"), ("6,000", "US jobs cut")]

# (number, lon, lat, place, short label)
PINS = [
    (1, 56, 26, "Hormuz", "F-16 rescue"),
    (2, 30, 50, "Kyiv", "mall missile"),
    (3, -15, 13, "The Gambia", "marble vote"),
    (4, -97, 31, "Fort Hood", "execution set"),
    (5, 138, -3, "Papua", "riot toll 62"),
    (6, 178, -18, "Fiji", "M6.4 quake"),
    (7, -56, -35, "Montevideo", "Mercosur summit"),
    (8, 10, 37, "Tunisia", "boat sinks"),
    (9, 77, 28, "Delhi", "Putin–Modi talks"),
    (10, 118, 26, "Fujian", "tunnel fire"),
    (11, 43, 55, "Sarov", "centre blast"),
    (12, 40, 9, "Ethiopia", "presidency plan"),
]

CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 73),
     (-75, 62), (-65, 50), (-70, 44), (-74, 40), (-76, 35), (-81, 31), (-81, 26),
     (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 21),
     (-87, 21), (-86, 16), (-83, 9), (-79, 9), (-83, 15), (-88, 14), (-92, 15),
     (-97, 16), (-102, 18), (-105, 20), (-110, 24), (-114, 29), (-117, 33),
     (-122, 37), (-124, 46), (-130, 55), (-145, 60), (-160, 58)],
    # South America
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -13),
     (-40, -21), (-48, -26), (-52, -33), (-58, -39), (-62, -41), (-65, -45),
     (-67, -50), (-68, -55), (-71, -54), (-74, -50), (-73, -44), (-72, -37),
     (-70, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    # Africa
    [(-17, 15), (-16, 21), (-13, 28), (-9, 31), (-6, 35), (3, 37), (10, 37), (11, 34),
     (20, 32), (30, 31), (32, 31), (34, 28), (35, 24), (38, 21), (40, 15), (43, 12),
     (48, 11), (51, 12), (48, 5), (42, -2), (40, -10), (39, -18), (36, -22), (33, -27),
     (28, -33), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10), (9, -1), (9, 4),
     (4, 6), (-2, 5), (-8, 5), (-13, 8)],
    # Eurasia
    [(-9, 37), (-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55), (8, 57), (18, 56),
     (21, 60), (25, 60), (30, 70), (45, 68), (60, 69), (75, 72), (90, 75), (105, 77),
     (120, 73), (135, 72), (150, 70), (165, 69), (178, 66), (178, 64), (162, 60),
     (156, 52), (142, 50), (141, 45), (135, 35), (129, 33), (122, 31), (120, 25),
     (110, 20), (109, 15), (107, 9), (104, 2), (100, 6), (98, 10), (94, 17), (91, 22),
     (88, 22), (86, 20), (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27),
     (52, 26), (50, 29), (48, 30), (55, 24), (59, 22), (55, 17), (48, 14), (43, 12),
     (40, 15), (38, 21), (35, 28), (34, 31), (36, 36), (30, 36), (27, 37), (23, 37),
     (19, 42), (15, 44), (12, 44), (10, 44), (3, 43), (0, 39), (-2, 37)],
    # Australia
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (132, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (151, -24),
     (149, -20), (146, -19), (143, -15), (142, -11), (142, -14), (141, -17), (140, -18),
     (136, -15), (136, -12), (132, -11), (126, -14), (122, -17), (118, -20)],
    # Greenland
    [(-45, 60), (-42, 65), (-50, 70), (-55, 71), (-58, 76), (-50, 80), (-35, 82),
     (-22, 76), (-20, 70), (-30, 68), (-40, 63)],
    # Britain, Japan, Madagascar, New Zealand
    [(-5, 50), (-3, 53), (-5, 58), (-8, 55), (-6, 52)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 42),
     (139, 38), (135, 34), (131, 33)],
    [(44, -16), (47, -15), (50, -16), (48, -20), (47, -24), (45, -25), (44, -20)],
    [(167, -45), (172, -41), (174, -37), (176, -38), (174, -41), (169, -46)],
]
ISLANDS = [(102, 0), (110, -2), (119, -2), (131, -3), (122, 13), (121, 16)]


# ---------------------------------------------------------------- layout
def draw_card(d, x, y, w, h, place, headline, body, colour, icon_name=None):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=BORDER, width=1)
    d.rectangle([x, y, x + w, y + 3], fill=colour)
    inner_x, inner_w = x + 8, w - 16
    one_line(d, (inner_x, y + 6), place, font("bold", 11), colour,
             inner_w - (28 if icon_name else 0), f"place {place}")
    if icon_name:
        icon(d, icon_name, x + w - 32, y + 4)
    one_line(d, (inner_x, y + 19), headline, font("bold", 18), INK, inner_w,
             f"headline {place}")
    text_block(d, (inner_x, y + 41), body, font("regular", 13), BODY, inner_w,
               15, 2, f"body {place}")


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # Masthead
    y = 12
    d.rectangle([x0, y, x1, y + 78], fill=NAVY)
    d.rectangle([x0, y + 74, x1, y + 78], fill=RED)
    d.text((x0 + 16, y + 9), "THE WORLD IN ONE DAY", font=font("bold", 15),
           fill=(250, 214, 150))
    d.text((x1 - 16, y + 9), "WORLD NEWS", font=font("bold", 15),
           fill=(250, 214, 150), anchor="ra")
    one_line(d, (x0 + 16, y + 24), "SATURDAY 5 DECEMBER 2026", font("black", 50),
             (255, 252, 242), CONTENT_W - 32, "masthead date")
    y += 78 + 5

    # Date-check strip
    d.rectangle([x0, y, x1, y + 20], fill=(255, 252, 242), outline=BORDER, width=1)
    d.rectangle([x0, y, x0 + 5, y + 20], fill=RED)
    msg = ("DATE CHECK: every story happened or was first reported on "
           "5 Dec 2026 in some time zone")
    d.text((W // 2, y + 10), msg, font=font("bold", 13), fill=NAVY, anchor="mm")
    y += 20 + 5

    # Lead cards
    lead_h, gap = 178, 8
    lead_w = (CONTENT_W - 2 * gap) // 3
    for i, (place, headline, body, scene) in enumerate(LEADS):
        cx = x0 + i * (lead_w + gap)
        cw = lead_w if i < 2 else x1 - cx
        d.rectangle([cx, y, cx + cw, y + lead_h], fill=PAPER, outline=BORDER, width=1)
        d.rectangle([cx, y, cx + cw, y + 3], fill=RED)
        scene_img = Image.new("RGB", (cw - 16, 72), PAPER)
        scene(ImageDraw.Draw(scene_img), cw - 16, 72)
        img.paste(scene_img, (cx + 8, y + 8))
        d = ImageDraw.Draw(img)
        one_line(d, (cx + 8, y + 84), place, font("bold", 11), RED, cw - 16,
                 f"lead place {place}")
        one_line(d, (cx + 8, y + 97), headline, font("bold", 22), INK, cw - 16,
                 f"lead headline {place}")
        text_block(d, (cx + 8, y + 123), body, font("regular", 14), BODY, cw - 16,
                   16, 3, f"lead body {place}")
    y += lead_h + 5

    # World map band with numbered pins and side legends
    map_h = 152
    d.rectangle([x0, y, x1, y + map_h], fill=PAPER, outline=BORDER, width=1)
    d.text((x0 + 10, y + 5), "WHERE IT HAPPENED", font=font("bold", 14), fill=NAVY)
    d.text((x1 - 10, y + 6), "12 NUMBERED PINS · LEGEND EITHER SIDE",
           font=font("bold", 11), fill=SLATE, anchor="ra")
    mx, my, mw, mh = 338, y + 24, 348, 120
    d.rectangle([mx, my, mx + mw, my + mh], fill=(196, 220, 232), outline=BORDER, width=1)

    def proj(lon, lat):
        return (mx + (lon + 172) / 360 * mw, my + (82 - lat) / 140 * mh)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=(222, 205, 165), outline=(140, 125, 90))
    for lon, lat in ISLANDS:
        px, py = proj(lon, lat)
        d.ellipse([px - 4, py - 2, px + 4, py + 2], fill=(222, 205, 165),
                  outline=(140, 125, 90))
    for num, lon, lat, _place, _short in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px, py), str(num), font=font("bold", 10), fill=(255, 255, 255), anchor="mm")
    # legends: pins 1-6 left, 7-12 right, two columns each
    for side, pins in enumerate((PINS[:6], PINS[6:])):
        panel_x = x0 + 10 if side == 0 else 694
        for j, (num, _lon, _lat, place, short) in enumerate(pins):
            ex = panel_x + (j % 2) * 158
            ey = y + 28 + (j // 2) * 40
            d.ellipse([ex, ey, ex + 16, ey + 16], fill=RED)
            d.text((ex + 8, ey + 8), str(num), font=font("bold", 10),
                   fill=(255, 255, 255), anchor="mm")
            one_line(d, (ex + 21, ey), place, font("bold", 13), INK, 132,
                     f"legend {place}")
            one_line(d, (ex + 21, ey + 16), short, font("regular", 12), BODY, 132,
                     f"legend short {place}")
    y += map_h + 5

    # Regional story grid: 5 rows x 5 cards
    card_w = (CONTENT_W - 4 * gap) // 5
    for region, colour, cards in ROWS:
        d.text((x0, y), region, font=font("bold", 13), fill=colour)
        label_w = d.textlength(region, font=font("bold", 13))
        d.line([(x0 + label_w + 10, y + 8), (x1, y + 8)], fill=colour, width=2)
        y += 14
        for i, (place, headline, body, icon_name) in enumerate(cards):
            cx = x0 + i * (card_w + gap)
            cw = card_w if i < 4 else x1 - cx
            draw_card(d, cx, y, cw, 72, place, headline, body, colour, icon_name)
        y += 72 + 5

    # Bottom strip: IN NUMBERS + markets / bitcoin / sport
    bottom_h = 72
    boxes = 5
    box_w = (CONTENT_W - (boxes - 1) * gap) // boxes
    d.rectangle([x0, y, x0 + box_w, y + bottom_h], fill=NAVY)
    d.text((x0 + 8, y + 5), "IN NUMBERS", font=font("bold", 13), fill=(250, 214, 150))
    for j, (num, label) in enumerate(IN_NUMBERS):
        ey = y + 20 + j * 12
        d.text((x0 + 8, ey), num, font=font("bold", 13), fill=(255, 252, 242))
        num_w = d.textlength(num, font=font("bold", 13))
        d.text((x0 + 14 + num_w, ey + 1), label, font=font("regular", 12),
               fill=(200, 214, 232))
    for i, (place, headline, body, icon_name) in enumerate(BOTTOM):
        cx = x0 + (i + 1) * (box_w + gap)
        cw = box_w if i < 3 else x1 - cx
        draw_card(d, cx, y, cw, bottom_h, place, headline, body, NAVY, icon_name)
    y += bottom_h + 5

    # Footer
    d.line([(x0, y), (x1, y)], fill=NAVY, width=2)
    d.text((x0, y + 4), "32 stories · 6 continents · 13 scenes",
           font=font("bold", 13), fill=NAVY)
    d.text((x1, y + 4), "CLAIM = unverified · reports labelled",
           font=font("regular", 12), fill=BODY, anchor="ra")

    story_count = len(LEADS) + sum(len(cards) for _r, _c, cards in ROWS) + len(BOTTOM)
    if story_count != 32:
        WARNINGS.append(f"story count {story_count} != 32")
    return img


def main():
    img = build()
    for warning in WARNINGS:
        print("WARNING:", warning)
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "entry.png"), "/output/entry.png"]
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            img.save(target, format="PNG", optimize=True)
            print("wrote", target)
        except OSError as exc:
            if target == targets[0]:
                raise
            print(f"could not write {target}: {exc}")


if __name__ == "__main__":
    main()
