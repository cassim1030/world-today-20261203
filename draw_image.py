#!/usr/bin/env python3
"""Draw the news-image-20261203 entry: one 1024x1024 PNG summing up the
world news of Thursday 3 December 2026.

Everything is drawn in code with Pillow (no external images, no photos,
no network, no AI-generated pixels). Every pictogram is a few rectangles,
circles and polygons; every word is set in a system font, so nothing can
come out garbled.

Facts (all from 3 December 2026 reporting; see work/SOURCES.md):
- Lead: an oil tanker exploded and caught fire after hitting a sea mine
  while leaving the Strait of Hormuz by a southern route Tehran calls
  unauthorised, the IRGC navy said on Thursday (Reuters, Dubai, Dec 3).
  The vessel was not identified and no casualty details were given.
  Two more tankers hit mines on Tuesday night, so this is the third
  tanker blast in three days.
- Kyiv: a Russian strike on a shopping centre in Obolon killed four
  people on Thursday, Mayor Vitali Klitschko said; a missile hit the
  roof and set the building on fire (Reuters, Dec 3). The Kyiv City
  Military Administration put the injured at 26 in the district.
- Israel: six lawmakers from Naftali Bennett's faction broke with him
  and said they would negotiate directly with prime minister-elect
  Gadi Eisenkot, putting his coalition bid back on track (Reuters,
  Dec 3).
- Nepal: nearly 4,000 people missing since the August floods were
  declared dead, clearing the way for death certificates (AP, Dec 3).
- Saudi Arabia: four Syrian military officers, including the navy
  commander, were killed on Thursday in a Houthi strike on a Saudi
  military base, officials said (AP, Dec 3).
- Also today: a US general said about 500 troops could deploy to Gaza
  within 60 days (AP); Venezuela's Edmundo Gonzalez returns from exile
  after two years (AP); Denmark and France sign a nuclear-deterrence
  declaration of intent (Reuters via Just Security); Congress sent
  President Trump a second Epstein files bill (AP).

Layout (1024 x 1024):
  navy masthead + date -> Hormuz lead panel (full width)
  -> 2x2 grid: Ukraine / Israel / Nepal / Saudi Arabia
  -> ALSO TODAY strip -> sources footer
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (22, 22, 26)
INK_SOFT = (88, 84, 78)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
GOLD = (233, 196, 106)
BLUE = (31, 78, 121)
GREEN = (30, 122, 52)
PURPLE = (109, 64, 150)
TEAL = (15, 118, 110)
BROWN = (124, 45, 18)
AMBER = (180, 83, 9)
GREY = (120, 120, 124)

F_SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def centred(d, text, cx, y, f, fill):
    d.text((cx - d.textlength(text, font=f) / 2, y), text, font=f, fill=fill)


# ---------------------------------------------------------------- icons
def icon_mine(d, x, y, s, fg, bg):
    """A spiky sea mine on a rounded tile."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=bg)
    cx, cy = x + s * 0.5, y + s * 0.52
    for i in range(8):
        ang = math.pi * i / 4
        x1 = cx + s * 0.22 * math.cos(ang)
        y1 = cy + s * 0.22 * math.sin(ang)
        x2 = cx + s * 0.36 * math.cos(ang)
        y2 = cy + s * 0.36 * math.sin(ang)
        d.line([(x1, y1), (x2, y2)], fill=fg, width=5)
    d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22],
              fill=fg)
    d.ellipse([cx - s * 0.08, cy - s * 0.08, cx + s * 0.08, cy + s * 0.08],
              fill=bg)


def icon_tanker(d, x, y, s, fg, bg):
    """A tanker hull on waves, with a blast star above it."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=bg)
    # blast star above the ship
    cx, cy = x + s * 0.68, y + s * 0.26
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        r = s * 0.20 if i % 2 == 0 else s * 0.09
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=fg)
    # hull
    d.polygon([(x + s * 0.10, y + s * 0.52), (x + s * 0.88, y + s * 0.52),
               (x + s * 0.78, y + s * 0.72), (x + s * 0.20, y + s * 0.72)],
              fill=fg)
    # bridge tower
    d.rectangle([x + s * 0.62, y + s * 0.34, x + s * 0.78, y + s * 0.52],
                fill=fg)
    # waves
    for wy in (0.78, 0.88):
        d.arc([x + s * 0.08, y + s * wy, x + s * 0.92, y + s * wy + 22],
              180, 360, fill=fg, width=5)


def icon_mall(d, x, y, s, fg, bg):
    """A shopping-centre block with a blast star on its roof."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=bg)
    cx, cy = x + s * 0.5, y + s * 0.30
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        r = s * 0.20 if i % 2 == 0 else s * 0.09
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=fg)
    d.rectangle([x + s * 0.18, y + s * 0.48, x + s * 0.82, y + s * 0.86],
                fill=fg)
    d.rectangle([x + s * 0.26, y + s * 0.56, x + s * 0.38, y + s * 0.68],
                fill=bg)
    d.rectangle([x + s * 0.44, y + s * 0.56, x + s * 0.56, y + s * 0.68],
                fill=bg)
    d.rectangle([x + s * 0.62, y + s * 0.56, x + s * 0.74, y + s * 0.68],
                fill=bg)
    d.rectangle([x + s * 0.44, y + s * 0.72, x + s * 0.56, y + s * 0.86],
                fill=bg)


def icon_parliament(d, x, y, s, fg, bg):
    """A parliament building: pediment roof on four columns."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=bg)
    d.polygon([(x + s * 0.10, y + s * 0.44), (x + s * 0.50, y + s * 0.16),
               (x + s * 0.90, y + s * 0.44)], fill=fg)
    d.rectangle([x + s * 0.14, y + s * 0.44, x + s * 0.86, y + s * 0.50],
                fill=fg)
    for cx in (0.22, 0.41, 0.59, 0.78):
        d.rectangle([x + s * (cx - 0.05), y + s * 0.52,
                     x + s * (cx + 0.05), y + s * 0.80], fill=fg)
    d.rectangle([x + s * 0.14, y + s * 0.80, x + s * 0.86, y + s * 0.86],
                fill=fg)


def icon_flood(d, x, y, s, fg, bg):
    """A house roof half-submerged in waves."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=bg)
    d.polygon([(x + s * 0.14, y + s * 0.52), (x + s * 0.50, y + s * 0.24),
               (x + s * 0.86, y + s * 0.52)], fill=fg)
    d.rectangle([x + s * 0.22, y + s * 0.52, x + s * 0.78, y + s * 0.70],
                fill=fg)
    d.rectangle([x + s * 0.44, y + s * 0.58, x + s * 0.56, y + s * 0.70],
                fill=bg)
    for wy in (0.72, 0.84):
        d.arc([x + s * 0.06, y + s * wy, x + s * 0.94, y + s * wy + 20],
              180, 360, fill=fg, width=5)


def icon_blast(d, x, y, s, fg, bg):
    """An explosion star on a rounded tile."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=10, fill=bg)
    cx, cy = x + s * 0.5, y + s * 0.52
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        r = s * 0.34 if i % 2 == 0 else s * 0.15
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=fg)
    d.ellipse([cx - s * 0.07, cy - s * 0.07, cx + s * 0.07, cy + s * 0.07],
              fill=bg)


# ---------------------------------------------------------------- page
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead (navy band)
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 154], fill=RED)
f_mast = font(F_SERIF_B, 58)
centred(d, "THE WORLD TODAY", W // 2, 22, f_mast, (255, 255, 255))
f_date = font(F_SANS_B, 28)
centred(d, "THURSDAY, 3 DECEMBER 2026", W // 2, 96, f_date, GOLD)
f_sub = font(F_SANS, 17)
centred(d, "World news in one image", W // 2, 128, f_sub, (200, 205, 220))

# ---- Hormuz lead panel (full width card)
PX0, PY0, PW, PH = 24, 168, 976, 300
d.rounded_rectangle([PX0, PY0, PX0 + PW, PY0 + PH], radius=12,
                    fill=CARD, outline=INK, width=2)
icon_tanker(d, PX0 + 18, PY0 + 16, 96, (255, 255, 255), RED)
icon_mine(d, PX0 + 18, PY0 + 128, 64, (255, 255, 255), NAVY)
f_kick = font(F_SANS_B, 18)
d.text((PX0 + 132, PY0 + 20), "STRAIT OF HORMUZ  •  IRAN WAR",
       font=f_kick, fill=RED)
f_head = font(F_SERIF_B, 34)
d.text((PX0 + 132, PY0 + 46),
       "Tanker explodes after hitting a sea mine",
       font=f_head, fill=INK)
f_note = font(F_SANS, 18)
d.text((PX0 + 132, PY0 + 94),
       "IRGC navy says it was leaving by a route Tehran calls",
       font=f_note, fill=INK)
d.text((PX0 + 132, PY0 + 118),
       "unauthorised; the vessel was not identified.",
       font=f_note, fill=INK)
f_note2 = font(F_SANS_B, 18)
d.text((PX0 + 132, PY0 + 146),
       "Third tanker blast in three days",
       font=f_note2, fill=INK)
d.text((PX0 + 132, PY0 + 170),
       "Two more tankers hit mines on Tuesday night.",
       font=f_note, fill=INK_SOFT)
# source pill, pinned to the panel bottom
f_lab = font(F_SANS_B, 17)
label = "Source: Reuters"
lw = d.textlength(label, font=f_lab) + 28
ly = PY0 + PH - 44
d.rounded_rectangle([PX0 + 132, ly, PX0 + 132 + lw, ly + 32], radius=16,
                    fill=NAVY)
d.text((PX0 + 146, ly + 6), label, font=f_lab, fill=(255, 255, 255))
f_src = font(F_SANS, 15)
d.text((PX0 + 132 + lw + 16, ly + 8),
       "IRGC navy statement, Thursday 3 December",
       font=f_src, fill=INK_SOFT)

# ---- 2x2 story grid
GX, GY = 24, 484
TW2, TH2 = (W - 48 - 16) // 2, 176
# Each tile: kicker, headline, fact line, icon, colour, named source.
# Sources are the 3 Dec wires (see work/SOURCES.md): every fact below
# is from the named wire's 3 Dec report, and claims stay attributed
# in the text ("mayor says", "officials say", "IRGC says").
tiles = [
    ("UKRAINE  •  KYIV STRIKE", "Russian strike hits a Kyiv shopping centre",
     "Four killed in Obolon; 26 hurt, city officials say",
     icon_mall, BLUE, "Reuters"),
    ("ISRAEL  •  COALITION TALKS", "Six MPs break with Bennett, back Eisenkot",
     "Prime minister-elect's coalition bid back on track",
     icon_parliament, PURPLE, "Reuters"),
    ("NEPAL  •  FLOOD TOLL", "Nearly 4,000 missing in August floods declared dead",
     "Death certificates can now be issued",
     icon_flood, TEAL, "AP"),
    ("SAUDI ARABIA  •  HOUTHI STRIKE", "Houthi strike kills 4 Syrian officers",
     "Navy commander among the dead, officials say",
     icon_blast, BROWN, "AP"),
]
f_tkick = font(F_SANS_B, 16)
f_thead = font(F_SANS_B, 24)
f_tfact = font(F_SANS, 17)
f_tsrc = font(F_SANS, 13)
for i, (kick, head, fact, icon, col, src) in enumerate(tiles):
    x0 = GX + (i % 2) * (TW2 + 16)
    y0 = GY + (i // 2) * (TH2 + 14)
    d.rounded_rectangle([x0, y0, x0 + TW2, y0 + TH2], radius=12,
                        fill=CARD, outline=INK, width=2)
    icon(d, x0 + 14, y0 + 14, 84, (255, 255, 255), col)
    tx = x0 + 112
    tw = TW2 - 126
    d.text((tx, y0 + 14), kick, font=f_tkick, fill=col)
    hl = wrap(d, head, f_thead, tw)
    yy = draw_lines(d, hl, tx, y0 + 38, f_thead, INK, 30)
    fl = wrap(d, fact, f_tfact, tw)
    draw_lines(d, fl, tx, yy + 4, f_tfact, INK_SOFT, 23)
    # per-item source, pinned to the card bottom
    d.text((tx, y0 + TH2 - 26), "Source: " + src, font=f_tsrc, fill=INK_SOFT)

# ---- also today strip
AY = GY + 2 * TH2 + 14 + 16
d.line([(24, AY), (W - 24, AY)], fill=INK, width=2)
f_also = font(F_SANS_B, 19)
d.text((24, AY + 10), "ALSO TODAY", font=f_also, fill=RED)
f_item = font(F_SANS, 18)
items = ("Gaza: US general says 500 troops could deploy within 60 days  •  "
         "Venezuela: Gonzalez returns from exile after 2 years  •  "
         "Denmark & France sign a nuclear-deterrence pact  •  "
         "US: Epstein files bill sent to Trump")
ilines = wrap(d, items, f_item, W - 48)
draw_lines(d, ilines, 24, AY + 40, f_item, INK, 24)

# ---- footer
d.line([(24, H - 44), (W - 24, H - 44)], fill=INK_SOFT, width=1)
f_foot = font(F_SANS, 14)
ft = "Sources: Reuters, AP, Al Jazeera  •  All events of 3 December 2026  •  Drawn in code — no photographs"
centred(d, ft, W // 2, H - 34, f_foot, INK_SOFT)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
print("bytes:", os.path.getsize("entry.png"))
