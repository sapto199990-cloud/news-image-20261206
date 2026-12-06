"""Draw the entry image: the world news of Sunday 6 December 2026.

The picture is a one-page news board. A masthead names the day, eight
panels carry the day's most consequential stories across regions and
fields, and a footer strip adds three shorter items. Each panel pairs
a simple pictogram with a headline and two or three lines of fact, so
a viewer who missed the day can tell what happened from the image
alone.

Stories were chosen from reports published on 6 December 2026
(Reuters, AP, AFP, Al Jazeera, CNN and regional outlets). Wording
keeps claims attributed where the day's reporting did: Israel says,
Iran says, Meta says, partial results.

Run:  python3 build_image.py   (writes entry.png beside this file)
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W = H = 1024
BG = (13, 21, 38)
PANEL = (22, 34, 56)
PANEL_EDGE = (52, 71, 105)
INK = (240, 244, 250)
MUTED = (168, 182, 205)
FAINT = (120, 138, 168)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")
REGULAR = str(FONT_DIR / "DejaVuSans.ttf")
# The build machine ships no condensed DejaVu cut, so the small
# all-caps labels reuse the bold face at a smaller size.
CONDENSED_BOLD = BOLD


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_text_block(draw, x, y, text, fnt, fill, max_width,
                    line_gap=4, max_lines=None):
    """Draw wrapped text; return the y just below the block."""
    lines = wrap(draw, text, fnt, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    ascent, descent = fnt.getmetrics()
    step = ascent + descent + line_gap
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


# --- pictograms: one small drawing per panel, in a 76x76 box ---

def icon_gaza(d, x, y, c):
    d.rectangle([x + 8, y + 22, x + 46, y + 72], fill=c)
    for r in range(3):
        for col in range(2):
            wx = x + 14 + col * 16
            wy = y + 28 + r * 14
            d.rectangle([wx, wy, wx + 8, wy + 8], fill=BG)
    d.polygon([(x + 58, y + 8), (x + 64, y + 24), (x + 78, y + 22),
               (x + 67, y + 32), (x + 72, y + 46), (x + 60, y + 38),
               (x + 48, y + 46), (x + 53, y + 32), (x + 42, y + 22),
               (x + 56, y + 24)], fill=(255, 209, 102))


def icon_ukraine(d, x, y, c):
    d.rectangle([x + 6, y + 30, x + 70, y + 44], fill=c)
    for i in range(4):
        bx = x + 12 + i * 15
        d.rectangle([bx, y + 44, bx + 7, y + 56], fill=c)
    for i in range(3):
        wy = y + 60 + i * 6
        d.arc([x + 4, wy - 4, x + 34, wy + 6], 0, 180, fill=(110, 168, 254), width=3)
        d.arc([x + 40, wy - 4, x + 70, wy + 6], 0, 180, fill=(110, 168, 254), width=3)
    d.polygon([(x + 54, y + 2), (x + 66, y + 24), (x + 50, y + 24)], fill=(255, 209, 102))
    d.rectangle([x + 55, y + 24, x + 61, y + 30], fill=(255, 120, 60))


def icon_pakistan(d, x, y, c):
    d.polygon([(x + 4, y + 70), (x + 30, y + 24), (x + 48, y + 50),
               (x + 58, y + 34), (x + 74, y + 70)], fill=c)
    d.polygon([(x + 24, y + 34), (x + 30, y + 24), (x + 36, y + 34),
               (x + 30, y + 30)], fill=INK)
    d.line([(x + 52, y + 58), (x + 68, y + 42)], fill=(255, 209, 102), width=4)
    d.arc([x + 60, y + 30, x + 80, y + 50], 200, 340, fill=(255, 209, 102), width=4)


def icon_hormuz(d, x, y, c):
    d.polygon([(x + 4, y + 52), (x + 72, y + 52), (x + 64, y + 66),
               (x + 12, y + 66)], fill=c)
    d.rectangle([x + 16, y + 42, x + 60, y + 52], fill=c)
    d.rectangle([x + 56, y + 30, x + 66, y + 42], fill=c)
    d.polygon([(x + 34, y + 12), (x + 44, y + 26), (x + 40, y + 40),
               (x + 30, y + 40), (x + 26, y + 26)], fill=(255, 120, 60))
    d.polygon([(x + 36, y + 24), (x + 41, y + 32), (x + 38, y + 39),
               (x + 32, y + 39), (x + 30, y + 32)], fill=(255, 209, 102))
    d.arc([x + 2, y + 66, x + 30, y + 76], 0, 180, fill=(110, 168, 254), width=3)
    d.arc([x + 44, y + 66, x + 72, y + 76], 0, 180, fill=(110, 168, 254), width=3)


def icon_usa(d, x, y, c):
    d.polygon([(x + 38, y + 6), (x + 72, y + 24), (x + 4, y + 24)], fill=c)
    for i in range(4):
        cx = x + 10 + i * 16
        d.rectangle([cx, y + 28, cx + 7, y + 62], fill=c)
    d.rectangle([x + 4, y + 66, x + 72, y + 72], fill=c)
    d.ellipse([x + 33, y + 13, x + 43, y + 23], fill=BG)


def icon_gambia(d, x, y, c):
    d.rectangle([x + 16, y + 30, x + 60, y + 72], fill=c)
    d.ellipse([x + 16, y + 22, x + 60, y + 38], fill=c)
    d.ellipse([x + 24, y + 26, x + 52, y + 34], fill=BG)
    d.ellipse([x + 52, y + 6, x + 66, y + 20], fill=(255, 209, 102))
    d.arc([x + 48, y + 2, x + 70, y + 24], 300, 60, fill=(255, 209, 102), width=2)
    d.rectangle([x + 16, y + 46, x + 60, y + 52], fill=BG)
    d.rectangle([x + 16, y + 58, x + 60, y + 63], fill=BG)


def icon_australia(d, x, y, c):
    d.rounded_rectangle([x + 22, y + 6, x + 54, y + 72], radius=7,
                        outline=c, width=4)
    d.line([(x + 34, y + 64), (x + 42, y + 64)], fill=c, width=3)
    d.text((x + 27, y + 22), "16+", font=font(BOLD, 19), fill=INK)
    d.line([(x + 14, y + 62), (x + 62, y + 14)], fill=(239, 71, 111), width=5)


def icon_china(d, x, y, c):
    d.pieslice([x + 4, y + 14, x + 72, y + 82], 180, 360, fill=c)
    d.rectangle([x + 4, y + 48, x + 72, y + 72], fill=c)
    d.pieslice([x + 16, y + 28, x + 60, y + 72], 180, 360, fill=BG)
    d.rectangle([x + 16, y + 50, x + 60, y + 72], fill=BG)
    d.polygon([(x + 38, y + 34), (x + 47, y + 48), (x + 43, y + 60),
               (x + 33, y + 60), (x + 30, y + 48)], fill=(255, 120, 60))
    d.polygon([(x + 39, y + 46), (x + 43, y + 53), (x + 40, y + 59),
               (x + 35, y + 59), (x + 33, y + 53)], fill=(255, 209, 102))


PANELS = [
    ("GAZA · MIDDLE EAST", (228, 87, 46), icon_gaza,
     "Hamas military chief killed",
     "Israel says an overnight strike killed Nafez Sabih, 5th "
     "Qassam chief since 2023. Hospital: 6 dead, incl. 2 children."),
    ("UKRAINE · EUROPE", (242, 193, 78), icon_ukraine,
     "12 killed; Dnipro dam hit",
     "Russian missiles and drones hit Kyiv and the Kaniv dam; "
     "its road closed. 25 cruise missiles, 123 drones launched."),
    ("PAKISTAN · ASIA", (123, 196, 127), icon_pakistan,
     "8 hostages killed at mine",
     "Militants seized Barrick's Reko Diq copper-gold camp; "
     "8 hostages died, incl. 3 foreigners. Work halted."),
    ("HORMUZ · ENERGY", (255, 140, 66), icon_hormuz,
     "Iran: 5 tankers burn",
     "Tehran says 5 oil tankers exploded during ship-to-ship "
     "transfers. UKMTO reports vessels struck off the UAE."),
    ("UNITED STATES · JUSTICE", (110, 168, 254), icon_usa,
     "First military execution since 1961",
     "A firing squad executed Nidal Hasan at Fort Hood, Texas, "
     "for the 2009 shooting that killed 13."),
    ("THE GAMBIA · AFRICA", (255, 209, 102), icon_gambia,
     "Marble vote: Barrow leads",
     "Voters drop marbles into candidate drums. Partial "
     "count: Barrow ~50%, Darboe ~28%."),
    ("AUSTRALIA · TECH", (78, 205, 196), icon_australia,
     "1.5M teen accounts barred",
     "Meta blocked 1,536,000 under-16 Facebook and Instagram "
     "accounts in year one of the world-first ban."),
    ("CHINA · DISASTER", (239, 71, 111), icon_china,
     "Tunnel fire kills 26",
     "A truck fire in Fujian's Jikeng tunnel trapped a bus; "
     "26 died. Beijing ordered a State Council probe."),
]

FOOTER = [
    ("INDONESIA", "Papua unrest toll reaches 62; 11,111 displaced, "
                  "police reinforcements sent."),
    ("SPORT · ABU DHABI", "F1 finale: Isack Hadjar takes his maiden "
                          "pole; Antonelli already champion."),
    ("GAZA WINTER", "Storms flood 103,630 tents; 220,000 displaced "
                    "affected, another storm due."),
]


def draw_masthead(d):
    d.text((24, 18), "SUNDAY · WORLD NEWS IN ONE PICTURE",
           font=font(CONDENSED_BOLD, 17), fill=(255, 209, 102))
    d.text((24, 40), "THE WORLD ON 6 DECEMBER 2026",
           font=font(BOLD, 41), fill=INK)
    d.text((24, 92), "Eight stories that defined the day — war, energy, "
                     "justice, elections, tech and disaster",
           font=font(REGULAR, 17), fill=MUTED)
    d.line([(24, 122), (1000, 122)], fill=(255, 209, 102), width=3)
    # dotted globe hint at top right
    for row in range(4):
        for col in range(9):
            cx = 836 + col * 18 + (9 if row % 2 else 0)
            cy = 30 + row * 18
            if (cx - 900) ** 2 + (cy - 58) ** 2 < 52 ** 2:
                d.ellipse([cx, cy, cx + 5, cy + 5], fill=(70, 95, 140))


def draw_panel(d, x, y, w, h, region, accent, icon, headline, body):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12,
                        fill=PANEL, outline=PANEL_EDGE, width=1)
    d.rounded_rectangle([x, y, x + w, y + 10], radius=5, fill=accent)
    d.rectangle([x, y + 6, x + w, y + 10], fill=accent)
    d.text((x + 16, y + 17), region, font=font(CONDENSED_BOLD, 17),
           fill=accent)
    icon(d, x + 14, y + 52, accent)
    text_x = x + 104
    text_w = w - 104 - 16
    next_y = draw_text_block(d, text_x, y + 40, headline,
                             font(BOLD, 27), INK, text_w,
                             line_gap=2, max_lines=2)
    draw_text_block(d, text_x, next_y + 5, body, font(REGULAR, 15),
                    MUTED, text_w, line_gap=2, max_lines=3)


def draw_footer(d, y):
    col_w = (1000 - 24 - 24) / 3
    for i, (label, text) in enumerate(FOOTER):
        x = 24 + i * (col_w + 12)
        d.rounded_rectangle([x, y, x + col_w, y + 84], radius=10,
                            fill=(18, 27, 46), outline=PANEL_EDGE, width=1)
        d.text((x + 12, y + 9), label, font=font(CONDENSED_BOLD, 15),
               fill=(255, 209, 102))
        draw_text_block(d, x + 12, y + 32, text, font(REGULAR, 14),
                        MUTED, col_w - 24, line_gap=2, max_lines=3)
    d.text((24, y + 92),
           "As reported on 6 December 2026 · Reuters · AP · AFP · "
           "Al Jazeera · CNN · UKMTO · Meta",
           font=font(REGULAR, 12), fill=FAINT)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    margin = 24
    gutter = 10
    panel_w = (W - 2 * margin - gutter) // 2
    top = 130
    footer_y = H - margin - 84 - 22
    panel_h = (footer_y - gutter - top - 3 * gutter) // 4
    for i, panel in enumerate(PANELS):
        col = i % 2
        row = i // 2
        x = margin + col * (panel_w + gutter)
        y = top + row * (panel_h + gutter)
        draw_panel(d, x, y, panel_w, panel_h, *panel)
    draw_footer(d, footer_y)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote %s (%d bytes)" % (OUT, OUT.stat().st_size))


if __name__ == "__main__":
    main()
