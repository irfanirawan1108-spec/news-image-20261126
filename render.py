#!/usr/bin/env python3
"""Render the front page for Thursday 26 November 2026.

Draws a 1024x1024 newspaper front page with PIL only. Deterministic:
no network, no randomness, no timestamps. Run `python3 render.py`
and it writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (163, 18, 18)
BLUE = (29, 78, 137)
GREY = (110, 108, 100)
LIGHT_GREY = (226, 220, 205)
DARK_BLUE = (16, 28, 52)
ORANGE = (232, 116, 24)
YELLOW = (245, 196, 66)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)               # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def flame(draw, cx, base, w, h):
    """A jagged flame centred on cx, sitting on base, h tall."""
    pts = [
        (cx - w * 0.42, base),
        (cx - w * 0.30, base - h * 0.45),
        (cx - w * 0.12, base - h * 0.30),
        (cx - w * 0.05, base - h * 0.75),
        (cx + w * 0.10, base - h * 0.55),
        (cx + w * 0.28, base - h * 0.95),
        (cx + w * 0.34, base - h * 0.55),
        (cx + w * 0.46, base - h * 0.30),
        (cx + w * 0.42, base),
    ]
    draw.polygon(pts, fill=ORANGE)
    inner = [
        (cx - w * 0.20, base),
        (cx - w * 0.12, base - h * 0.35),
        (cx, base - h * 0.62),
        (cx + w * 0.14, base - h * 0.32),
        (cx + w * 0.20, base),
    ]
    draw.polygon(inner, fill=YELLOW)


def draw_lead_art(draw, x0, y0, x1, y1):
    """Night scene: tanker fire on a ring road under a dark sky."""
    draw.rectangle([x0, y0, x1, y1], fill=DARK_BLUE)
    # stars
    for sx, sy in [(0.12, 0.10), (0.30, 0.06), (0.55, 0.12), (0.78, 0.07),
                   (0.90, 0.16), (0.42, 0.18), (0.66, 0.05)]:
        px, py = x0 + int(sx * (x1 - x0)), y0 + int(sy * (y1 - y0))
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(240, 240, 220))
    # glow
    cx = (x0 + x1) // 2
    draw.ellipse([cx - 150, y1 - 190, cx + 150, y1 - 10], fill=(64, 40, 20))
    # smoke (kept inside the panel: top edge is y0, base is y1 - 60)
    for ox, oy, r in [(-90, -120, 30), (-40, -140, 32), (30, -135, 30),
                      (80, -115, 26), (0, -150, 24)]:
        draw.ellipse([cx + ox - r, y1 - 60 + oy - r, cx + ox + r,
                      y1 - 60 + oy + r], fill=(52, 52, 58))
    # road
    draw.rectangle([x0, y1 - 62, x1, y1], fill=(38, 38, 40))
    draw.line([(x0, y1 - 31), (x1, y1 - 31)], fill=(210, 190, 90), width=3)
    # tanker silhouette
    draw.rectangle([x0 + 28, y1 - 118, x0 + 190, y1 - 62], fill=(12, 12, 14))
    draw.ellipse([x0 + 40, y1 - 132, x0 + 178, y1 - 104], fill=(12, 12, 14))
    # car silhouette
    draw.rectangle([x1 - 170, y1 - 100, x1 - 40, y1 - 62], fill=(12, 12, 14))
    draw.polygon([(x1 - 150, y1 - 100), (x1 - 130, y1 - 118),
                  (x1 - 80, y1 - 118), (x1 - 60, y1 - 100)], fill=(12, 12, 14))
    # flames (tallest flame top stays inside the panel)
    flame(draw, cx - 60, y1 - 62, 90, 140)
    flame(draw, cx + 45, y1 - 62, 110, 170)
    flame(draw, cx + 130, y1 - 62, 70, 105)


def icon_refinery(draw, x, y, s):
    draw.rectangle([x, y + s * 0.55, x + s, y + s], fill=LIGHT_GREY)
    draw.rectangle([x + s * 0.12, y + s * 0.25, x + s * 0.30, y + s * 0.55],
                   fill=INK)
    draw.rectangle([x + s * 0.42, y + s * 0.10, x + s * 0.58, y + s * 0.55],
                   fill=INK)
    draw.rectangle([x + s * 0.68, y + s * 0.35, x + s * 0.86, y + s * 0.55],
                   fill=INK)
    flame(draw, x + int(s * 0.50), y + int(s * 0.32), int(s * 0.34),
          int(s * 0.42))


def icon_euro(draw, x, y, s):
    draw.ellipse([x, y, x + s, y + s], fill=YELLOW, outline=INK, width=3)
    draw.text((x + s * 0.30, y + s * 0.14), "\u20ac",
              font=SANS_B(int(s * 0.62)), fill=INK)


def icon_storm(draw, x, y, s):
    draw.ellipse([x, y + s * 0.10, x + int(s * 0.55), y + int(s * 0.45)],
                 fill=GREY)
    draw.ellipse([x + int(s * 0.35), y, x + s, y + int(s * 0.40)],
                 fill=(90, 90, 95))
    draw.ellipse([x + int(s * 0.15), y + int(s * 0.28), x + int(s * 0.75),
                  y + int(s * 0.55)], fill=(70, 70, 75))
    for rx in [0.18, 0.42, 0.66]:
        draw.line([(x + s * rx, y + s * 0.62), (x + s * rx - 6, y + s * 0.85)],
                  fill=BLUE, width=4)
    # parade balloon drifting low in the storm
    draw.ellipse([x + int(s * 0.58), y + int(s * 0.60), x + s,
                  y + int(s * 0.92)], fill=RED)
    draw.line([(x + int(s * 0.79), y + int(s * 0.92)),
               (x + int(s * 0.79), y + s)], fill=INK, width=2)


def icon_mine(draw, x, y, s):
    draw.pieslice([x, y + s * 0.05, x + s, y + int(s * 0.80)], 180, 360,
                  fill=INK)
    draw.rectangle([x + int(s * 0.02), y + int(s * 0.62), x + int(s * 0.98),
                    y + int(s * 0.72)], fill=INK)
    draw.ellipse([x + int(s * 0.42), y + int(s * 0.30), x + int(s * 0.58),
                  y + int(s * 0.46)], fill=YELLOW, outline=INK, width=2)


def icon_chart(draw, x, y, s):
    draw.line([(x, y + s), (x + s, y + s)], fill=INK, width=3)
    draw.line([(x, y + s), (x, y)], fill=INK, width=3)
    bars = [(0.12, 0.75), (0.34, 0.55), (0.56, 0.38), (0.78, 0.22)]
    for bx, bh in bars:
        draw.rectangle([x + s * bx, y + s * (1 - bh), x + s * (bx + 0.14),
                        y + s], fill=BLUE)
    draw.line([(x, y + s * 0.30), (x + s, y + s * 0.82)], fill=RED, width=4)


def icon_ballot(draw, x, y, s):
    draw.rectangle([x + int(s * 0.08), y + int(s * 0.45), x + int(s * 0.92),
                    y + s], fill=LIGHT_GREY, outline=INK, width=3)
    draw.polygon([(x + int(s * 0.30), y + int(s * 0.45)),
                  (x + int(s * 0.42), y), (x + int(s * 0.62), y),
                  (x + int(s * 0.50), y + int(s * 0.45))], fill=(255, 255, 255),
                 outline=INK)
    draw.line([(x + int(s * 0.42), y + int(s * 0.12)),
               (x + int(s * 0.50), y + int(s * 0.24)),
               (x + int(s * 0.66), y + int(s * 0.02))], fill=RED, width=4)


STORIES = [
    ("MIDDLE EAST", "Houthis hit Saudi refinery",
     "A projectile struck Aramco's Jazan refinery, killing one Nepali "
     "worker and halting some operations.", icon_refinery),
    ("EUROPE", "ECB picks Spain's de Cos",
     "Eurozone leaders chose ex-central bank chief Pablo Hernandez de Cos "
     "to succeed Christine Lagarde, the first Spaniard in the job.",
     icon_euro),
    ("UNITED STATES", "Storm grounds Thanksgiving",
     "Macy's 100th Thanksgiving Day Parade was postponed to Saturday, "
     "a first in its history, as a storm lashed the East Coast.",
     icon_storm),
    ("ASIA", "13 dead in Indonesia mine flood",
     "Rescuers resumed the search for 13 workers trapped in a flooded "
     "illegal gold mine in Bogor, West Java, after 13 bodies were found.",
     icon_mine),
    ("BRITAIN", "UK migration falls to 77,000",
     "Net migration to Britain fell to 77,000 in the year to June 2026, "
     "its lowest since 1997 outside the pandemic.", icon_chart),
    ("AFRICA", "Guinea-Bissau vote put off to 2028",
     "The military government delayed elections by two years, stretching "
     "its promised transition to civilian rule.", icon_ballot),
]


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin

    # ---- Masthead ----
    d.text((W // 2, 20), "THE DAILY GLOBE", font=SERIF_B(84), fill=INK,
           anchor="ma")
    rule(d, mx, 124, W - mx, 4)
    rule(d, mx, 130, W - mx, 1)
    d.text((mx, 138), "THURSDAY, 26 NOVEMBER 2026",
           font=SANS_B(21), fill=RED)
    d.text((W - mx, 138), "WORLD NEWS IN ONE PAGE",
           font=SANS_B(21), fill=INK, anchor="ra")
    rule(d, mx, 168, W - mx, 2)

    # ---- Lead story ----
    ly = 182
    d.text((mx, ly), "LEAD  \u2022  EGYPT", font=SANS_B(20), fill=RED)
    head = "31 killed as fuel tanker explodes on Cairo ring road"
    y = para(d, mx, ly + 30, head, SERIF_B(38), 560, 44)
    deck = ("A car clipped a petroleum tanker on the capital's ring road "
            "overnight. It overturned and caught fire, setting 27 vehicles "
            "ablaze; 21 people were hurt.")
    para(d, mx, y + 6, deck, SERIF(20), 560, 26)
    draw_lead_art(d, 620, ly + 30, W - mx, ly + 246)
    d.text((620, ly + 252), "Fire crews at the scene in Giza after the "
           "overnight blast.", font=SANS(14), fill=GREY)
    rule(d, mx, ly + 276, W - mx, 2)

    # ---- Story grid: 2 columns x 3 rows ----
    gy = ly + 290
    col_w = (W - 2 * mx - 24) // 2
    row_h = 150
    for i, (kicker, title, body, icon) in enumerate(STORIES):
        cx = mx + (i % 2) * (col_w + 24)
        cy = gy + (i // 2) * row_h
        icon(d, cx, cy + 8, 84)
        tx = cx + 100
        d.text((tx, cy), kicker, font=SANS_B(15), fill=RED)
        ty = para(d, tx, cy + 22, title, SERIF_B(22), col_w - 100, 26)
        para(d, tx, ty + 2, body, SANS(15), col_w - 100, 19)
        if i % 2 == 0:
            d.line([(cx + col_w + 12, cy), (cx + col_w + 12, cy + row_h - 14)],
                   fill=LIGHT_GREY, width=1)

    # ---- Footer strip ----
    fy = gy + 3 * row_h + 8
    rule(d, mx, fy, W - mx, 2)
    d.text((mx, fy + 8), "ALSO IN THE NEWS", font=SANS_B(16), fill=RED)
    also = ("Russia's overnight strikes kill at least three in Ukraine  \u2022  "
            "Myanmar rejects parts of the ICJ genocide ruling  \u2022  NATO "
            "sends AWACS radar over Poland  \u2022  Spain heads to a snap "
            "election on Sunday")
    para(d, mx, fy + 32, also, SANS(15), W - 2 * mx, 20)
    d.text((mx, H - 24), "Sources: Reuters, CNN, AP, BBC, Al Jazeera \u2014 "
           "see SOURCES.md", font=SANS(13), fill=GREY)
    d.text((W - mx, H - 24), "THE DAILY GLOBE \u2022 26 NOV 2026",
           font=SANS_B(13), fill=GREY, anchor="ra")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    return out


if __name__ == "__main__":
    print(render())
