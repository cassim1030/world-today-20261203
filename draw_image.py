#!/usr/bin/env python3
"""Draw the news-image-20261203 entry: one 1024x1024 PNG summing up the
world news of Thursday 3 December 2026.

Everything is drawn in code with Pillow (no external images, no photos,
no network, no AI-generated pixels). Pictograms are simple shapes;
words are set in system fonts, so nothing can come out garbled.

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

# --- canvas and palette -----------------------------------------------------
CANVAS_W, CANVAS_H = 1024, 1024
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (22, 22, 26)
INK_SOFT = (88, 84, 78)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
GOLD = (233, 196, 106)
BLUE = (31, 78, 121)
PURPLE = (109, 64, 150)
TEAL = (15, 118, 110)
BROWN = (124, 45, 18)
WHITE = (255, 255, 255)
MIST = (200, 205, 220)

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap; returns the lines that fit inside max_width."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, lines, x, y, font, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def draw_centred(draw, text, cx, y, font, fill):
    draw.text((cx - draw.textlength(text, font=font) / 2, y), text,
              font=font, fill=fill)


def star_points(cx, cy, outer_r, inner_r, spikes=8):
    """Vertices of a starburst, alternating outer and inner radius."""
    points = []
    for i in range(spikes * 2):
        angle = math.pi * i / spikes
        r = outer_r if i % 2 == 0 else inner_r
        points.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    return points


def tile_bg(draw, x, y, size, bg):
    draw.rounded_rectangle([x, y, x + size, y + size], radius=10, fill=bg)


# --- pictograms -------------------------------------------------------------
def paint_mine(draw, x, y, s, fg, bg):
    """Spiky sea mine on a rounded tile."""
    tile_bg(draw, x, y, s, bg)
    cx, cy = x + s * 0.5, y + s * 0.52
    for i in range(8):
        ang = math.pi * i / 4
        draw.line([
            (cx + s * 0.22 * math.cos(ang), cy + s * 0.22 * math.sin(ang)),
            (cx + s * 0.36 * math.cos(ang), cy + s * 0.36 * math.sin(ang)),
        ], fill=fg, width=5)
    draw.ellipse([cx - s * 0.22, cy - s * 0.22,
                  cx + s * 0.22, cy + s * 0.22], fill=fg)
    draw.ellipse([cx - s * 0.08, cy - s * 0.08,
                  cx + s * 0.08, cy + s * 0.08], fill=bg)


def paint_tanker(draw, x, y, s, fg, bg):
    """Tanker hull on waves, with a blast star above it."""
    tile_bg(draw, x, y, s, bg)
    cx, cy = x + s * 0.68, y + s * 0.26
    draw.polygon(star_points(cx, cy, s * 0.20, s * 0.09), fill=fg)
    draw.polygon([(x + s * 0.10, y + s * 0.52), (x + s * 0.88, y + s * 0.52),
                  (x + s * 0.78, y + s * 0.72), (x + s * 0.20, y + s * 0.72)],
                 fill=fg)
    draw.rectangle([x + s * 0.62, y + s * 0.34,
                    x + s * 0.78, y + s * 0.52], fill=fg)
    for wy in (0.78, 0.88):
        draw.arc([x + s * 0.08, y + s * wy,
                  x + s * 0.92, y + s * wy + 22],
                 180, 360, fill=fg, width=5)


def paint_mall(draw, x, y, s, fg, bg):
    """Shopping-centre block with a blast star on its roof."""
    tile_bg(draw, x, y, s, bg)
    cx, cy = x + s * 0.5, y + s * 0.30
    draw.polygon(star_points(cx, cy, s * 0.20, s * 0.09), fill=fg)
    draw.rectangle([x + s * 0.18, y + s * 0.48,
                    x + s * 0.82, y + s * 0.86], fill=fg)
    for wx in (0.26, 0.44, 0.62):
        draw.rectangle([x + s * wx, y + s * 0.56,
                        x + s * (wx + 0.12), y + s * 0.68], fill=bg)
    draw.rectangle([x + s * 0.44, y + s * 0.72,
                    x + s * 0.56, y + s * 0.86], fill=bg)


def paint_parliament(draw, x, y, s, fg, bg):
    """Parliament building: pediment roof on four columns."""
    tile_bg(draw, x, y, s, bg)
    draw.polygon([(x + s * 0.10, y + s * 0.44), (x + s * 0.50, y + s * 0.16),
                  (x + s * 0.90, y + s * 0.44)], fill=fg)
    draw.rectangle([x + s * 0.14, y + s * 0.44,
                    x + s * 0.86, y + s * 0.50], fill=fg)
    for cx in (0.22, 0.41, 0.59, 0.78):
        draw.rectangle([x + s * (cx - 0.05), y + s * 0.52,
                        x + s * (cx + 0.05), y + s * 0.80], fill=fg)
    draw.rectangle([x + s * 0.14, y + s * 0.80,
                    x + s * 0.86, y + s * 0.86], fill=fg)


def paint_flood(draw, x, y, s, fg, bg):
    """House roof half-submerged in waves."""
    tile_bg(draw, x, y, s, bg)
    draw.polygon([(x + s * 0.14, y + s * 0.52), (x + s * 0.50, y + s * 0.24),
                  (x + s * 0.86, y + s * 0.52)], fill=fg)
    draw.rectangle([x + s * 0.22, y + s * 0.52,
                    x + s * 0.78, y + s * 0.70], fill=fg)
    draw.rectangle([x + s * 0.44, y + s * 0.58,
                    x + s * 0.56, y + s * 0.70], fill=bg)
    for wy in (0.72, 0.84):
        draw.arc([x + s * 0.06, y + s * wy,
                  x + s * 0.94, y + s * wy + 20],
                 180, 360, fill=fg, width=5)


def paint_blast(draw, x, y, s, fg, bg):
    """Explosion star on a rounded tile."""
    tile_bg(draw, x, y, s, bg)
    cx, cy = x + s * 0.5, y + s * 0.52
    draw.polygon(star_points(cx, cy, s * 0.34, s * 0.15), fill=fg)
    draw.ellipse([cx - s * 0.07, cy - s * 0.07,
                  cx + s * 0.07, cy + s * 0.07], fill=bg)


# --- page sections ----------------------------------------------------------
def paint_masthead(draw):
    draw.rectangle([0, 0, CANVAS_W, 148], fill=NAVY)
    draw.rectangle([0, 148, CANVAS_W, 154], fill=RED)
    draw_centred(draw, "THE WORLD TODAY", CANVAS_W // 2, 22,
                 load_font(SERIF_BOLD, 58), WHITE)
    draw_centred(draw, "THURSDAY, 3 DECEMBER 2026", CANVAS_W // 2, 96,
                 load_font(SANS_BOLD, 28), GOLD)
    draw_centred(draw, "World news in one image", CANVAS_W // 2, 128,
                 load_font(SANS, 17), MIST)


def paint_lead(draw):
    px, py, pw, ph = 24, 168, 976, 300
    draw.rounded_rectangle([px, py, px + pw, py + ph], radius=12,
                           fill=CARD, outline=INK, width=2)
    paint_tanker(draw, px + 18, py + 16, 96, WHITE, RED)
    paint_mine(draw, px + 18, py + 128, 64, WHITE, NAVY)
    tx = px + 132
    draw.text((tx, py + 20), "STRAIT OF HORMUZ  \u2022  IRAN WAR",
              font=load_font(SANS_BOLD, 18), fill=RED)
    draw.text((tx, py + 46), "Tanker explodes after hitting a sea mine",
              font=load_font(SERIF_BOLD, 34), fill=INK)
    note = load_font(SANS, 18)
    draw.text((tx, py + 94),
              "IRGC navy says it was leaving by a route Tehran calls",
              font=note, fill=INK)
    draw.text((tx, py + 118),
              "unauthorised; the vessel was not identified.",
              font=note, fill=INK)
    draw.text((tx, py + 146), "Third tanker blast in three days",
              font=load_font(SANS_BOLD, 18), fill=INK)
    draw.text((tx, py + 170),
              "Two more tankers hit mines on Tuesday night.",
              font=note, fill=INK_SOFT)
    # source pill, pinned to the panel bottom
    lab_font = load_font(SANS_BOLD, 17)
    label = "Source: Reuters"
    lw = draw.textlength(label, font=lab_font) + 28
    ly = py + ph - 44
    draw.rounded_rectangle([tx, ly, tx + lw, ly + 32], radius=16, fill=NAVY)
    draw.text((tx + 14, ly + 6), label, font=lab_font, fill=WHITE)
    draw.text((tx + lw + 16, ly + 8),
              "IRGC navy statement, Thursday 3 December",
              font=load_font(SANS, 15), fill=INK_SOFT)


def paint_grid(draw):
    gx, gy = 24, 484
    tw2, th2 = (CANVAS_W - 48 - 16) // 2, 176
    # Each tile: kicker, headline, fact line, icon painter, colour, source.
    # Sources are the 3 Dec wires (see work/SOURCES.md): every fact below
    # is from the named wire's 3 Dec report, and claims stay attributed
    # in the text ("mayor says", "officials say", "IRGC says").
    tiles = [
        ("UKRAINE  \u2022  KYIV STRIKE",
         "Russian strike hits a Kyiv shopping centre",
         "Four killed in Obolon; 26 hurt, city officials say",
         paint_mall, BLUE, "Reuters"),
        ("ISRAEL  \u2022  COALITION TALKS",
         "Six MPs break with Bennett, back Eisenkot",
         "Prime minister-elect's coalition bid back on track",
         paint_parliament, PURPLE, "Reuters"),
        ("NEPAL  \u2022  FLOOD TOLL",
         "Nearly 4,000 missing in August floods declared dead",
         "Death certificates can now be issued",
         paint_flood, TEAL, "AP"),
        ("SAUDI ARABIA  \u2022  HOUTHI STRIKE",
         "Houthi strike kills 4 Syrian officers",
         "Navy commander among the dead, officials say",
         paint_blast, BROWN, "AP"),
    ]
    kick_font = load_font(SANS_BOLD, 16)
    head_font = load_font(SANS_BOLD, 24)
    fact_font = load_font(SANS, 17)
    src_font = load_font(SANS, 13)
    for i, (kick, head, fact, painter, colour, src) in enumerate(tiles):
        x0 = gx + (i % 2) * (tw2 + 16)
        y0 = gy + (i // 2) * (th2 + 14)
        draw.rounded_rectangle([x0, y0, x0 + tw2, y0 + th2], radius=12,
                               fill=CARD, outline=INK, width=2)
        painter(draw, x0 + 14, y0 + 14, 84, WHITE, colour)
        tx = x0 + 112
        text_w = tw2 - 126
        draw.text((tx, y0 + 14), kick, font=kick_font, fill=colour)
        head_lines = wrap_text(draw, head, head_font, text_w)
        yy = draw_wrapped(draw, head_lines, tx, y0 + 38, head_font, INK, 30)
        fact_lines = wrap_text(draw, fact, fact_font, text_w)
        draw_wrapped(draw, fact_lines, tx, yy + 4, fact_font, INK_SOFT, 23)
        # per-item source, pinned to the card bottom
        draw.text((tx, y0 + th2 - 26), "Source: " + src,
                  font=src_font, fill=INK_SOFT)


def paint_also_today(draw):
    ay = 484 + 2 * 176 + 14 + 16
    draw.line([(24, ay), (CANVAS_W - 24, ay)], fill=INK, width=2)
    draw.text((24, ay + 10), "ALSO TODAY",
              font=load_font(SANS_BOLD, 19), fill=RED)
    item_font = load_font(SANS, 18)
    items = ("Gaza: US general says 500 troops could deploy within 60 days"
             "  \u2022  "
             "Venezuela: Gonzalez returns from exile after 2 years"
             "  \u2022  "
             "Denmark & France sign a nuclear-deterrence pact"
             "  \u2022  "
             "US: Epstein files bill sent to Trump")
    lines = wrap_text(draw, items, item_font, CANVAS_W - 48)
    draw_wrapped(draw, lines, 24, ay + 40, item_font, INK, 24)


def paint_footer(draw):
    draw.line([(24, CANVAS_H - 44), (CANVAS_W - 24, CANVAS_H - 44)],
              fill=INK_SOFT, width=1)
    foot = ("Sources: Reuters, AP, Al Jazeera  \u2022  "
            "All events of 3 December 2026  \u2022  "
            "Drawn in code \u2014 no photographs")
    draw_centred(draw, foot, CANVAS_W // 2, CANVAS_H - 34,
                 load_font(SANS, 14), INK_SOFT)


def main():
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
    draw = ImageDraw.Draw(img)
    paint_masthead(draw)
    paint_lead(draw)
    paint_grid(draw)
    paint_also_today(draw)
    paint_footer(draw)
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)
    print("bytes:", os.path.getsize("entry.png"))


if __name__ == "__main__":
    main()
