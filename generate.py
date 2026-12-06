#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Self-contained: uses only the Python standard library plus Pillow, and
fonts bundled in fonts/ next to this file (DejaVu, freely licensed).
No network, no clock, no randomness: the same input always produces
the same bytes.

News facts (as reported on 5 December 2026):
- US November payrolls fell 6,000 (vs +90,000 expected); jobless rate 4.0%.
  Wall Street fell: Dow -0.77%, S&P 500 -1.47%, Nasdaq -2.37%.
  Nvidia fell 7-8% on its delayed 10-Q filing and its CEO's testimony.
- Gunmen attacked the Reko Diq copper-gold mine in Pakistan: at least five
  killed, about 20 taken hostage, including two Australians.
- China extended unilateral visa-free entry to 31 December 2028 for
  49 countries, including Australia.
- A truck fire in a Fujian expressway tunnel killed 26 people.
- The UN weather agency called this year's El Nino the strongest on record.
- US-Iran clashes at sea intensified around the Strait of Hormuz: a US
  F-16 went down near Oman (pilot rescued) and two tankers caught fire
  off the UAE.
- Russian missiles hit a Kyiv shopping mall: 4 dead, 12 injured.
- Floods swamped 12 displaced-persons camps in Gaza.
- Markets: Brent $91.63 (-1.4%), WTI $83.15 (-1.4%), gold ~$3,800 (+1.2%),
  AUD/USD 0.6584. Australia's RBA meets Tuesday 8 December, expected
  to hold the cash rate at 4.85%.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (20, 20, 20)
RED = (163, 22, 33)
NAVY = (20, 33, 61)
GREY = (110, 108, 100)
LIGHT_RULE = (180, 175, 160)

_HERE = os.path.dirname(os.path.abspath(__file__))


def _font(name, size):
    """Load a bundled font, falling back to system DejaVu, then default."""
    candidates = [
        os.path.join(_HERE, "fonts", name),
        os.path.join("/usr/share/fonts/truetype/dejavu", name),
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


SERIF_B = lambda s: _font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: _font("DejaVuSerif.ttf", s)
SANS = lambda s: _font("DejaVuSans.ttf", s)
SANS_B = lambda s: _font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns a list of lines fitting max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, font, max_w, fill=INK, leading=1.28):
    """Draw a wrapped paragraph; returns the y just below it."""
    for line in wrap(draw, text, font, max_w):
        draw.text((x, y), line, font=font, fill=fill)
        y += int(font.size * leading)
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_page(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 36  # side margin
    RX = W - MX

    # ---------- Masthead ----------
    mast = SERIF_B(96)
    title = "THE WORLD"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 22), title, font=mast, fill=INK)
    rule(d, MX, 138, RX, 3)
    # date bar
    d.rectangle([MX, 148, RX, 184], fill=INK)
    date_font = SANS_B(25)
    date_txt = "SATURDAY,  5 DECEMBER 2026"
    dw = d.textlength(date_txt, font=date_font)
    d.text(((W - dw) / 2, 153), date_txt, font=date_font, fill=PAPER)
    d.text((MX, 192), "THE DAY IN ONE PAGE", font=SANS_B(17), fill=GREY)
    d.text((RX - d.textlength("WORLD NEWS", font=SANS_B(17)), 192),
           "WORLD NEWS", font=SANS_B(17), fill=GREY)
    rule(d, MX, 216, RX, 2)

    # ---------- Lead story: US jobs shock ----------
    y = 232
    d.text((MX, y), "UNITED STATES  •  ECONOMY", font=SANS_B(19), fill=RED)
    y += 30
    d.text((MX, y), "US JOBS SHOCK", font=SERIF_B(60), fill=INK)
    y += 74
    y = para(d, MX, y,
             "Employers cut 6,000 jobs in November, far below the 90,000 "
             "expected \u2014 stoking recession fears as Wall Street tumbles.",
             SERIF(29), 640)
    y += 8
    y = para(d, MX, y,
             "The jobless rate eased to 4.0%, but the fall sent the Dow down "
             "0.8%, the S&P 500 down 1.5% and the Nasdaq down 2.4%.",
             SANS(20), 640)

    # mini bar chart: Friday's falls (right of lead text)
    cx, cy = 700, 262
    d.text((cx, cy), "FRIDAY ON WALL ST", font=SANS_B(17), fill=GREY)
    cy += 30
    for label, val in [("DOW", 0.77), ("S&P 500", 1.47), ("NASDAQ", 2.37)]:
        d.text((cx, cy + 2), label, font=SANS_B(17), fill=INK)
        bx = cx + 92
        bw = int(val / 2.4 * 130)
        d.rectangle([bx, cy + 3, bx + bw, cy + 21], fill=RED)
        d.text((bx + bw + 8, cy + 2), f"-{val:.1f}%",
               font=SANS_B(17), fill=RED)
        cy += 34
    d.text((cx, cy + 6), "Nvidia  -7 to -8%", font=SANS_B(17), fill=INK)

    y += 14
    rule(d, MX, y, RX, 2)
    y += 18

    # ---------- Second row: two columns ----------
    row_top = y
    col_w = 452
    ends = []
    # left: Pakistan
    x = MX
    d.text((x, row_top), "PAKISTAN", font=SANS_B(19), fill=RED)
    y2 = para(d, x, row_top + 30, "Mine attack: two Australians seized",
              SERIF_B(30), col_w)
    y2 = para(d, x, y2 + 4,
              "Gunmen stormed the Reko Diq copper-gold mine: at least five "
              "killed and about 20 taken hostage, including two Australians.",
              SANS(20), col_w)
    ends.append(y2)
    # right: China
    x = MX + 500
    d.text((x, row_top), "CHINA", font=SANS_B(19), fill=RED)
    y2 = para(d, x, row_top + 30, "Visa-free entry extended to 2028",
              SERIF_B(30), col_w)
    y2 = para(d, x, y2 + 4,
              "Beijing extends unilateral visa-free entry to 31 December "
              "2028 for 49 countries, including Australia.",
              SANS(20), col_w)
    ends.append(y2)

    y = max(ends) + 14
    rule(d, MX, y, RX, 2)
    y += 18

    # ---------- Third row: three short items ----------
    row_top = y
    items = [
        ("FUJIAN TUNNEL FIRE",
         "A truck blaze in an expressway tunnel kills 26 people."),
        ("STRONGEST EL NI\u00d1O",
         "The UN weather agency calls this year\u2019s event the "
         "strongest on record; Australia braces for a hotter, drier summer."),
        ("HORMUZ IN FLAMES",
         "US\u2013Iran clashes at sea intensify; an F-16 goes down and "
         "two tankers catch fire off the UAE."),
    ]
    col_w = 296
    ends = []
    for i, (kick, text) in enumerate(items):
        x = MX + i * (col_w + 16)
        d.text((x, row_top), kick, font=SANS_B(18), fill=RED)
        ends.append(para(d, x, row_top + 28, text, SANS(19), col_w))
    y = max(ends) + 12
    rule(d, MX, y, RX, 1, fill=LIGHT_RULE)
    y += 10
    y = para(d, MX, y,
             "ALSO:  Kyiv mall strike kills 4  •  Floods swamp 12 camps in "
             "Gaza  •  Saudi intercepts a Houthi missile",
             SANS(17), RX - MX)
    y += 8

    # ---------- Markets strip ----------
    d.rectangle([MX, y, RX, y + 54], fill=NAVY)
    mkt = SANS_B(18)
    mtxt = ("MARKETS   Brent $91.63 \u25bc1.4%    WTI $83.15 \u25bc1.4%    "
            "Gold $3,800 \u25b21.2%    AUD/USD 0.6584")
    mw = d.textlength(mtxt, font=mkt)
    d.text(((W - mw) / 2, y + 15), mtxt, font=mkt, fill=(255, 255, 255))
    y += 54 + 8

    # ---------- Footer ----------
    rule(d, MX, y, RX, 1, fill=LIGHT_RULE)
    foot = SANS(15)
    ftxt = "THE WORLD IN ONE PAGE  \u2014  5 DECEMBER 2026"
    fw = d.textlength(ftxt, font=foot)
    d.text(((W - fw) / 2, y + 9), ftxt, font=foot, fill=GREY)

    img.save(path, format="PNG", optimize=True)
    return path


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    draw_page(out)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
