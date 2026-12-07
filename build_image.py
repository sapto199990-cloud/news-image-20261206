"""Render entry.png: the world news of Sunday 6 December 2026.

Layout: a masthead naming the day, a two-column grid of eight story
panels, and a three-item footer strip. Every panel combines a small
pictogram, a bold headline and a short factual summary, so the day
can be read from the picture alone.

The eight lead stories cover Gaza, Ukraine, Pakistan, the Strait of
Hormuz, the United States, The Gambia, Australia and China. The
footer adds Papua in Indonesia, the Formula 1 season finale in Abu
Dhabi, and Gaza's winter floods. Selection follows reports published
on 6 December 2026; claims stay attributed where the reporting was
attributed (Israel says, Iran says), and results that were declared
final that day are given as final.

Usage: python3 build_image.py  ->  writes entry.png beside this file.
Pillow is needed to build the picture; the submitted program
(main.py) only copies the finished PNG and needs no third-party code.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
TARGET = BASE / "entry.png"

SIZE = 1024
BACKGROUND = (13, 21, 38)
CARD = (22, 34, 56)
CARD_LINE = (52, 71, 105)
FOOTER_CARD = (18, 27, 46)
WHITE = (240, 244, 250)
BODY_TEXT = (168, 182, 205)
SMALL_TEXT = (120, 138, 168)
GOLD = (255, 209, 102)
FLAME = (255, 120, 60)
WATER = (110, 168, 254)

DEJAVU = Path("/usr/share/fonts/truetype/dejavu")
BOLD_PATH = str(DEJAVU / "DejaVuSans-Bold.ttf")
PLAIN_PATH = str(DEJAVU / "DejaVuSans.ttf")


def typeface(path, points):
    return ImageFont.truetype(path, points)


def lines_for(draw, text, face, limit):
    """Greedy word wrap: lines of text no wider than limit pixels."""
    wrapped = []
    line = ""
    for word in text.split():
        candidate = word if line == "" else line + " " + word
        if draw.textlength(candidate, font=face) <= limit:
            line = candidate
        else:
            if line:
                wrapped.append(line)
            line = word
    if line:
        wrapped.append(line)
    return wrapped


def paint_lines(draw, x, y, text, face, colour, limit, gap=2, cap=None):
    """Draw wrapped text starting at (x, y); return the next free y."""
    rows = lines_for(draw, text, face, limit)
    if cap is not None:
        rows = rows[:cap]
    rise, drop = face.getmetrics()
    for row in rows:
        draw.text((x, y), row, font=face, fill=colour)
        y += rise + drop + gap
    return y


# Pictograms. Each draws inside a 76 by 76 box whose top-left corner
# is (x, y), using the panel accent colour plus shared highlights.

def mark_gaza(d, x, y, accent):
    d.rectangle([x + 8, y + 22, x + 46, y + 72], fill=accent)
    for row in range(3):
        for col in range(2):
            left = x + 14 + col * 16
            top = y + 28 + row * 14
            d.rectangle([left, top, left + 8, top + 8], fill=BACKGROUND)
    burst = [(58, 8), (64, 24), (78, 22), (67, 32), (72, 46), (60, 38),
             (48, 46), (53, 32), (42, 22), (56, 24)]
    d.polygon([(x + px, y + py) for px, py in burst], fill=GOLD)


def mark_ukraine(d, x, y, accent):
    d.polygon([(x + 54, y + 2), (x + 66, y + 24), (x + 50, y + 24)],
              fill=GOLD)
    d.rectangle([x + 55, y + 24, x + 61, y + 30], fill=FLAME)
    d.rectangle([x + 6, y + 30, x + 70, y + 44], fill=accent)
    for i in range(4):
        pier = x + 12 + i * 15
        d.rectangle([pier, y + 44, pier + 7, y + 56], fill=accent)
    for i in range(3):
        wave_y = y + 60 + i * 6
        d.arc([x + 4, wave_y - 4, x + 34, wave_y + 6], 0, 180,
              fill=WATER, width=3)
        d.arc([x + 40, wave_y - 4, x + 70, wave_y + 6], 0, 180,
              fill=WATER, width=3)


def mark_pakistan(d, x, y, accent):
    ridge = [(4, 70), (30, 24), (48, 50), (58, 34), (74, 70)]
    d.polygon([(x + px, y + py) for px, py in ridge], fill=accent)
    cap = [(24, 34), (30, 24), (36, 34), (30, 30)]
    d.polygon([(x + px, y + py) for px, py in cap], fill=WHITE)
    d.line([(x + 52, y + 58), (x + 68, y + 42)], fill=GOLD, width=4)
    d.arc([x + 60, y + 30, x + 80, y + 50], 200, 340, fill=GOLD, width=4)


def mark_hormuz(d, x, y, accent):
    hull = [(4, 52), (72, 52), (64, 66), (12, 66)]
    d.polygon([(x + px, y + py) for px, py in hull], fill=accent)
    d.rectangle([x + 16, y + 42, x + 60, y + 52], fill=accent)
    d.rectangle([x + 56, y + 30, x + 66, y + 42], fill=accent)
    outer = [(34, 12), (44, 26), (40, 40), (30, 40), (26, 26)]
    d.polygon([(x + px, y + py) for px, py in outer], fill=FLAME)
    inner = [(36, 24), (41, 32), (38, 39), (32, 39), (30, 32)]
    d.polygon([(x + px, y + py) for px, py in inner], fill=GOLD)
    d.arc([x + 2, y + 66, x + 30, y + 76], 0, 180, fill=WATER, width=3)
    d.arc([x + 44, y + 66, x + 72, y + 76], 0, 180, fill=WATER, width=3)


def mark_usa(d, x, y, accent):
    d.polygon([(x + 38, y + 6), (x + 72, y + 24), (x + 4, y + 24)],
              fill=accent)
    for i in range(4):
        column = x + 10 + i * 16
        d.rectangle([column, y + 28, column + 7, y + 62], fill=accent)
    d.rectangle([x + 4, y + 66, x + 72, y + 72], fill=accent)
    d.ellipse([x + 33, y + 13, x + 43, y + 23], fill=BACKGROUND)


def mark_gambia(d, x, y, accent):
    d.rectangle([x + 16, y + 30, x + 60, y + 72], fill=accent)
    d.ellipse([x + 16, y + 22, x + 60, y + 38], fill=accent)
    d.ellipse([x + 24, y + 26, x + 52, y + 34], fill=BACKGROUND)
    d.ellipse([x + 52, y + 6, x + 66, y + 20], fill=GOLD)
    d.arc([x + 48, y + 2, x + 70, y + 24], 300, 60, fill=GOLD, width=2)
    d.rectangle([x + 16, y + 46, x + 60, y + 52], fill=BACKGROUND)
    d.rectangle([x + 16, y + 58, x + 60, y + 63], fill=BACKGROUND)


def mark_australia(d, x, y, accent):
    d.rounded_rectangle([x + 22, y + 6, x + 54, y + 72], radius=7,
                        outline=accent, width=4)
    d.line([(x + 34, y + 64), (x + 42, y + 64)], fill=accent, width=3)
    d.text((x + 27, y + 22), "16+", font=typeface(BOLD_PATH, 19),
           fill=WHITE)
    d.line([(x + 14, y + 62), (x + 62, y + 14)], fill=(239, 71, 111),
           width=5)


def mark_china(d, x, y, accent):
    d.pieslice([x + 4, y + 14, x + 72, y + 82], 180, 360, fill=accent)
    d.rectangle([x + 4, y + 48, x + 72, y + 72], fill=accent)
    d.pieslice([x + 16, y + 28, x + 60, y + 72], 180, 360,
               fill=BACKGROUND)
    d.rectangle([x + 16, y + 50, x + 60, y + 72], fill=BACKGROUND)
    outer = [(38, 34), (47, 48), (43, 60), (33, 60), (30, 48)]
    d.polygon([(x + px, y + py) for px, py in outer], fill=FLAME)
    inner = [(39, 46), (43, 53), (40, 59), (35, 59), (33, 53)]
    d.polygon([(x + px, y + py) for px, py in inner], fill=GOLD)


STORIES = [
    ("GAZA · MIDDLE EAST", (228, 87, 46), mark_gaza,
     "Hamas military chief killed",
     "Israel says an overnight strike killed Nafez Sabih, 5th "
     "Qassam chief since 2023. Hospital: 6 dead, incl. 2 children."),
    ("UKRAINE · EUROPE", (242, 193, 78), mark_ukraine,
     "12 killed; Dnipro dam hit",
     "Russian missiles and drones hit Kyiv and the Kaniv dam; "
     "its road closed. 25 cruise missiles, 123 drones launched."),
    ("PAKISTAN · ASIA", (123, 196, 127), mark_pakistan,
     "8 hostages killed at mine",
     "Militants seized Barrick's Reko Diq copper-gold camp; "
     "8 hostages died, incl. 3 foreigners. Work halted."),
    ("HORMUZ · ENERGY", (255, 140, 66), mark_hormuz,
     "Iran: 5 tankers burn",
     "Tehran says 5 oil tankers exploded during ship-to-ship "
     "transfers. UKMTO reports vessels struck off the UAE."),
    ("UNITED STATES · JUSTICE", (110, 168, 254), mark_usa,
     "First military execution since 1961",
     "A firing squad executed Nidal Hasan at Fort Hood, Texas, "
     "for the 2009 shooting that killed 13."),
    ("THE GAMBIA · AFRICA", (255, 209, 102), mark_gambia,
     "Barrow wins third term",
     "Marble vote final: Barrow 39.25% (309,774) beats "
     "Darboe 34.50% (272,222)."),
    ("AUSTRALIA · TECH", (78, 205, 196), mark_australia,
     "1.5M teen accounts barred",
     "Meta blocked 1,536,000 under-16 Facebook and Instagram "
     "accounts in year one of the world-first ban."),
    ("CHINA · DISASTER", (239, 71, 111), mark_china,
     "Tunnel fire kills 26",
     "A truck fire in Fujian's Jikeng tunnel trapped a bus; "
     "26 died. Beijing ordered a State Council probe."),
]

BRIEFS = [
    ("INDONESIA", "Papua unrest toll reaches 62; 11,111 displaced, "
                  "police reinforcements sent."),
    ("SPORT · ABU DHABI", "Verstappen wins Abu Dhabi finale from "
                          "Piastri and Antonelli; Hadjar P8."),
    ("GAZA WINTER", "Storms flood 103,630 tents; 220,000 displaced "
                    "affected, another storm due."),
]

SOURCE_LINE = ("As reported on 6 December 2026 · Reuters · AP · AFP · "
               "Al Jazeera · CNN · UKMTO · Meta · F1.com")


def masthead(d):
    d.text((24, 18), "SUNDAY · WORLD NEWS IN ONE PICTURE",
           font=typeface(BOLD_PATH, 17), fill=GOLD)
    d.text((24, 40), "THE WORLD ON 6 DECEMBER 2026",
           font=typeface(BOLD_PATH, 41), fill=WHITE)
    d.text((24, 92),
           "Eight stories that defined the day — war, energy, "
           "justice, elections, tech and disaster",
           font=typeface(PLAIN_PATH, 17), fill=BODY_TEXT)
    d.line([(24, 122), (1000, 122)], fill=GOLD, width=3)
    for row in range(4):
        for col in range(9):
            cx = 836 + col * 18 + (9 if row % 2 else 0)
            cy = 30 + row * 18
            if (cx - 900) ** 2 + (cy - 58) ** 2 < 52 ** 2:
                d.ellipse([cx, cy, cx + 5, cy + 5], fill=(70, 95, 140))


def story_card(d, x, y, w, h, region, accent, mark, headline, body):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12,
                        fill=CARD, outline=CARD_LINE, width=1)
    d.rounded_rectangle([x, y, x + w, y + 10], radius=5, fill=accent)
    d.rectangle([x, y + 6, x + w, y + 10], fill=accent)
    d.text((x + 16, y + 17), region, font=typeface(BOLD_PATH, 17),
           fill=accent)
    mark(d, x + 14, y + 52, accent)
    text_left = x + 104
    text_span = w - 104 - 16
    below = paint_lines(d, text_left, y + 40, headline,
                        typeface(BOLD_PATH, 27), WHITE, text_span,
                        gap=2, cap=2)
    paint_lines(d, text_left, below + 5, body,
                typeface(PLAIN_PATH, 15), BODY_TEXT, text_span,
                gap=2, cap=3)


def footer_strip(d, top_y):
    column_span = (1000 - 24 - 24) / 3
    for index, (label, text) in enumerate(BRIEFS):
        left = 24 + index * (column_span + 12)
        d.rounded_rectangle([left, top_y, left + column_span, top_y + 84],
                            radius=10, fill=FOOTER_CARD,
                            outline=CARD_LINE, width=1)
        d.text((left + 12, top_y + 9), label,
               font=typeface(BOLD_PATH, 15), fill=GOLD)
        paint_lines(d, left + 12, top_y + 32, text,
                    typeface(PLAIN_PATH, 14), BODY_TEXT,
                    column_span - 24, gap=2, cap=3)
    d.text((24, top_y + 92), SOURCE_LINE,
           font=typeface(PLAIN_PATH, 12), fill=SMALL_TEXT)


def render():
    canvas = Image.new("RGB", (SIZE, SIZE), BACKGROUND)
    brush = ImageDraw.Draw(canvas)
    masthead(brush)
    edge = 24
    gap = 10
    card_w = (SIZE - 2 * edge - gap) // 2
    grid_top = 130
    strip_top = SIZE - edge - 84 - 22
    card_h = (strip_top - gap - grid_top - 3 * gap) // 4
    for index, story in enumerate(STORIES):
        column = index % 2
        row = index // 2
        left = edge + column * (card_w + gap)
        top = grid_top + row * (card_h + gap)
        story_card(brush, left, top, card_w, card_h, *story)
    footer_strip(brush, strip_top)
    canvas.save(TARGET, format="PNG", optimize=True)
    print("wrote %s (%d bytes)" % (TARGET, TARGET.stat().st_size))


if __name__ == "__main__":
    render()
