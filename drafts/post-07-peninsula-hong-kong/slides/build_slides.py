#!/usr/bin/env python3
"""Cavin · Post 07 — THE LOBBY, THE PENINSULA HONG KONG  ·  "The Unhurried Hour"
11-slide editorial magazine spotlight, 1080×1350 (4:5), #FFFFFF ground — typography only.

Queue ids: post-08 (Fri 25 Dec 2026, 12:30 KST slot). Folder number 07 = seventh carousel built.

D-031 template: white magazine tone, fewer words — one bold number + one line per slide;
       typography only (no AI illustration, 0 image-generation quota for the 22–25 Dec batch, D-030).
D-040: the footer / endcard carry `Sources verified · Dec 2026` — no internal agent name.
D-034: every price, hour and fact is re-read from official sources 2026-12-24 and cross-checked
       with independent sources (full table in ../RECHECK.md and ../LOCK.md); USD at the deck's
       standard ECB rate of 17 Dec 2026 (USD 1 = HKD 7.8335).
D-044 / D-049: locked Reel first-frame lines stay
       `Festive tea HK$780 + 10% (~$110/person)` / `Nov 21–Dec 30 only`.
Dec 25 Christmas Day rule (Muse 8008564648, locked in ff56ca5): Dec 25 holiday hours and seating are checked separately
       from the regular Lobby hours. Dec 25 festive seating (2:30–5 pm) is from the hotel's own
       Festive Afternoon Tea booking page; the regular walk-in Lobby tea hours are labelled as a
       separate service and are never printed as Dec 25 hours.

Facts (checked 24 Dec 2026):
  · The Lobby, The Peninsula Hong Kong · G/F, Salisbury Road, Tsim Sha Tsui, Kowloon
  · The Peninsula Hong Kong opened 11 December 1928; afternoon tea in The Lobby
  · Festive Afternoon Tea · HK$780 per person + 10% service = HK$858 (~$109.53)
  · 21 Nov – 30 Dec 2026 only · live Christmas choir 19–26 Dec 2026
  · Official booking page seating: 19–23 & 26 Dec 2:30–4 pm or 4:30–6 pm; 24–25 Dec 2:30–5 pm;
    1.5-hour seating limit; minimum one festive tea set per guest
  · Five savouries, three pastries, raisin and plain scones, The Peninsula Tea Collection
  · Champagne Brut by Deutz: glass +HK$260 · free flow +HK$630
  · US$5 per tea to Make-A-Wish International · advance reservation, full prepayment, non-amendable
  · The Lobby Strings quartet daily · 1928 opening · "The Meeting Point of Hong Kong Society"
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
TOTAL = 11
M = 84
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = HERE

PAPER = (255, 255, 255)
INK = (10, 10, 10)
SOFT = (48, 46, 44)
MUTED = (108, 104, 99)
ACCENT = (122, 50, 38)
HAIR = (208, 204, 198)
HAIR_LIGHT = (229, 226, 221)

SERIF = os.path.join(HERE, "fonts", "EBGaramond.ttf")
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_IT = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

HEADER_RIGHT = "POST 07 · THE PENINSULA HONG KONG"
FOOT_LEFT = "Sources verified · Dec 2026 · prices checked 24 Dec 2026"

_font_cache = {}


def serif(size, weight=None):
    key = ("serif", size, weight)
    if key in _font_cache:
        return _font_cache[key]
    f = ImageFont.truetype(SERIF, size)
    if weight:
        try:
            f.set_variation_by_name(str(weight))
        except Exception:
            pass
    _font_cache[key] = f
    return f


def sans(size, bold=False, italic=False):
    path = SANS_BOLD if bold else (SANS_IT if italic else SANS)
    key = ("sans", size, bold, italic)
    if key in _font_cache:
        return _font_cache[key]
    f = ImageFont.truetype(path, size)
    _font_cache[key] = f
    return f


def tw(text, font, tracking=0):
    if not text:
        return 0
    return sum(font.getlength(ch) for ch in text) + tracking * (len(text) - 1)


def draw_text(d, xy, text, font, fill=INK, tracking=0, anchor="la"):
    x, y = xy
    w = tw(text, font, tracking)
    if anchor[0] == "m":
        x -= w / 2
    elif anchor[0] == "r":
        x -= w
    asc, desc = font.getmetrics()
    if anchor[1] == "m":
        y -= (asc + desc) / 2
    elif anchor[1] == "b":
        y -= asc + desc
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + tracking
    return w


def wrap(text, font, maxw, tracking=0):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if tw(trial, font, tracking) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(d, xy, text, font, maxw, fill=SOFT, leading=1.3, tracking=0, max_lines=None, anchor="la"):
    x, y = xy
    lh = font.size * leading
    lines = wrap(text, font, maxw, tracking)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        if anchor[0] == "m":
            draw_text(d, (W / 2, y), line, font, fill, tracking, anchor="ma")
        elif anchor[0] == "r":
            draw_text(d, (x, y), line, font, fill, tracking, anchor="ra")
        else:
            draw_text(d, (x, y), line, font, fill, tracking)
        y += lh
    return y, len(lines)


def rule(d, x0, x1, y, fill=HAIR, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(d, y, text, color=ACCENT, x=M):
    draw_text(d, (x, y), text.upper(), sans(15, bold=True), color, tracking=2.6)


def header(d):
    draw_text(d, (M, 55), "CAVIN", serif(25, "Bold"), INK, tracking=7)
    draw_text(d, (W - M, 64), HEADER_RIGHT, sans(13, bold=True), MUTED, tracking=1.5, anchor="ra")
    rule(d, M, W - M, 104)


def footer(d, page):
    rule(d, M, W - M, 1246)
    draw_text(d, (M, 1264), FOOT_LEFT, sans(13), MUTED)
    draw_text(d, (W - M, 1263), f"{page:02d} / {TOTAL:02d}", sans(13, bold=True), MUTED,
              tracking=1.2, anchor="ra")


def base():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    header(d)
    return im, d


def save(im, name):
    im.save(os.path.join(OUT, name), "JPEG", quality=92, optimize=True, progressive=True)


def fit_big(texts, maxw, start=360, floor=110, weight="Medium", tracking=-2.0):
    size = start
    while size > floor and any(tw(t, serif(size, weight), tracking) > maxw for t in texts):
        size -= 2
    return size


def big_number(d, y, text, maxw=None, start=360, color=INK, tracking=-2.0):
    """Largest serif numeral/word that fits the column; returns the baseline y it ends at."""
    maxw = maxw or (W - 2 * M)
    size = fit_big([text], maxw, start=start, weight="Medium", tracking=tracking)
    f = serif(size, "Medium")
    draw_text(d, (M - 4, y), text, f, color, tracking=tracking)
    asc, desc = f.getmetrics()
    return y + asc + desc * 0.2


def content(page, kick, big, line, note="", big_start=360, line_size=46, note_size=21,
            big_color=INK, line_color=SOFT, extra_fn=None):
    """One kicker · one big number/word · one line · one small note — the locked template."""
    im, d = base()
    kicker(d, 168, kick)
    y = big_number(d, 236, big, start=big_start, color=big_color)
    rule(d, M, W - M, max(y + 26, 640))
    yy = max(y + 26, 640) + 44
    f = serif(line_size, "Medium")
    yy, _ = para(d, (M, yy), line, f, W - 2 * M, line_color, 1.26, max_lines=3)
    if note:
        yy = max(yy + 30, yy + 30)
        para(d, (M, yy), note, sans(note_size), W - 2 * M, MUTED, 1.42, max_lines=4)
    if extra_fn:
        extra_fn(im, d)
    footer(d, page)
    return im


# ---------------------------------------------------------------- 01 cover
def slide_01():
    im, d = base()
    kicker(d, 150, "An unhurried hour · The Peninsula Hong Kong")
    title_size = fit_big(["The Lobby"], W - 2 * M, start=170, floor=96, tracking=-2.4)
    draw_text(d, (M - 4, 178), "The Lobby", serif(title_size, "Medium"), INK, tracking=-2.4)
    draw_text(d, (M, 394), "The Peninsula Hong Kong · Salisbury Road, Tsim Sha Tsui · since 1928",
              serif(30, "Medium"), SOFT)
    rule(d, M, W - M, 450)

    draw_text(d, (M - 4, 474), "HK$780", serif(190, "Medium"), INK, tracking=-3)
    draw_text(d, (752, 520), "+ 10% service", sans(20), MUTED)
    draw_text(d, (752, 548), "= HK$858", sans(20), MUTED)
    draw_text(d, (752, 592), "≈ $99.57", serif(44, "Medium"), ACCENT)
    draw_text(d, (M, 728), "Festive Afternoon Tea — served 21 Nov–30 Dec 2026 only.",
              serif(38, "Medium"), SOFT)
    rule(d, M, W - M, 812, HAIR_LIGHT)
    para(d, (M, 840),
         "Christmas Day, 25 Dec: festive tea served 2:30–5 pm only (hotel booking page). "
         "Live Christmas choir 19–26 Dec. Advance reservation with full payment. "
         "The Lobby, ground floor · The Peninsula Hong Kong.",
         sans(21), W - 2 * M, MUTED, 1.42, max_lines=4)
    draw_text(d, (M, 1136), "SALISBURY ROAD · TSIM SHA TSUI · SINCE 1928",
              sans(13, bold=True), MUTED, tracking=1.6)
    footer(d, 1)
    save(im, "01-cover.jpg")


# ---------------------------------------------------------------- 02 the house
def slide_02():
    im = content(2, "01 · The house", "1928",
                 "The Peninsula Hong Kong opened on 11 December 1928; afternoon tea in The Lobby began with it.",
                 "Tea was served on fine china while guests danced — the hotel calls itself “The Meeting "
                 "Point of Hong Kong Society.” Today The Lobby Strings play from the mezzanine gallery.",
                 big_start=360)
    save(im, "02-the-house.jpg")


# ---------------------------------------------------------------- 03 the tea
def slide_03():
    im = content(3, "02 · The tea", "HK$780",
                 "The Festive Afternoon Tea — HK$780 a person, plus 10% service; served "
                 "21 Nov–30 Dec 2026 only.",
                 "A seasonal set of festive sweet and savoury creations by the hotel's culinary team. "
                 "US$5 from every tea sold goes to Make-A-Wish International.",
                 big_start=330)
    save(im, "03-the-tea.jpg")


# ---------------------------------------------------------------- 04 the menu
def slide_04():
    def extra(im, d):
        row_y = 1004
        rule(d, M, W - M, row_y, HAIR_LIGHT)
        items = [("SAVOURY", "Five bites", "turkey, lobster, foie gras, salmon, cucumber"),
                 ("PASTRIES", "Three", "chocolate, clementine, chestnut"),
                 ("SCONES", "Raisin & plain", "clotted cream, strawberry jam"),
                 ("TEA", "One pot", "The Peninsula Tea Collection")]
        for i, (name, head, sub) in enumerate(items):
            x = M + i * 228
            draw_text(d, (x, row_y + 20), name, sans(11, bold=True), ACCENT, tracking=1.3)
            draw_text(d, (x, row_y + 40), head, serif(30, "Medium"), INK)
            para(d, (x, row_y + 84), sub, sans(12), 210, MUTED, 1.34, max_lines=2)

    im = content(5, "03 · The menu", "HK$260",
                 "Add a glass of The Peninsula Champagne Brut by Deutz — HK$260; free-flow "
                 "Champagne HK$630.",
                 "From the Festive Afternoon Tea menu: five savoury bites, three festive pastries and "
                 "raisin and plain scones, with one tea from The Peninsula Tea Collection; coffee on request.",
                 big_start=330, extra_fn=extra)
    save(im, "04-the-menu.jpg")


# ---------------------------------------------------------------- 05 the choir
def slide_05():
    im = content(6, "04 · The choir", "19–26 Dec",
                 "A live Christmas choir performs in The Lobby with the Festive Afternoon Tea, "
                 "19 to 26 December 2026.",
                 "Christmas Day, 25 December, sits inside the choir run — the same afternoon the "
                 "festive tea is served 2:30–5 pm.",
                 big_start=330)
    save(im, "05-the-choir.jpg")


# ---------------------------------------------------------------- 06 the room
def slide_06():
    im = content(7, "05 · The room", "Strings",
                 "The Lobby Strings quartet plays daily from the mezzanine gallery, behind golden "
                 "balustrades above the room.",
                 "The Lobby: stately colonnades and gilded ceilings on the ground floor, live jazz at "
                 "tea — and the hotel's Christmas tree through the festive season.",
                 big_start=330)
    save(im, "06-the-room.jpg")


# ---------------------------------------------------------------- 07 the hours
def slide_07():
    im = content(8, "06 · The hours", "2:30–5",
                 "Christmas Day, 25 December: the Festive Afternoon Tea is served from 2:30 to 5 pm only.",
                 "Festive seating (hotel booking page): 19–23 & 26 Dec 2:30–4 pm or 4:30–6 pm · "
                 "24–25 Dec 2:30–5 pm · 1.5-hour seating limit. Regular walk-in Lobby tea "
                 "(2:00–5:30 pm, last order 5:00 pm) is a separate service, not the festive set.",
                 big_start=330)
    save(im, "07-the-hours.jpg")


# ---------------------------------------------------------------- 08 the booking
def slide_08():
    im = content(9, "07 · The booking", "HK$858",
                 "With 10% service, the Festive Afternoon Tea is HK$858 a person (≈ $109.53) — "
                 "paid in full when you book.",
                 "Advance reservation with full payment is required; the booking cannot be amended or "
                 "cancelled once confirmed. Minimum charge: one festive tea set per guest. Dietary "
                 "restrictions: tell the hotel at least 7 days ahead — the menu is pre-ordered.",
                 big_start=330)
    save(im, "08-the-booking.jpg")


# ---------------------------------------------------------------- 09 the gift
def slide_09():
    im = content(10, "08 · The gift", "US$5",
                 "For every Festive Afternoon Tea sold, US$5 goes to Make-A-Wish International — "
                 "children with critical illnesses in Hong Kong and Macau.",
                 "The hotel makes the donation on every festive tea sold (about HK$39), "
                 "from 21 Nov to 30 Dec 2026.",
                 big_start=330)
    save(im, "09-the-gift.jpg")


# ---------------------------------------------------------------- 10 what it actually costs
def slide_10():
    im, d = base()
    kicker(d, 168, "09 · What it actually costs")
    y = big_number(d, 236, "HK$858", start=330)
    rule(d, M, W - M, max(y + 26, 640))
    yy = max(y + 26, 640) + 40
    yy, _ = para(d, (M, yy), "The Festive Afternoon Tea with service — what one seat actually costs.",
                 serif(44, "Medium"), W - 2 * M, SOFT, 1.26, max_lines=2)

    rows = [
        ("Festive Afternoon Tea, per person", "HK$780", "≈ $99.57"),
        ("10% service charge", "HK$78", "≈ $9.96"),
        ("With service, per person", "HK$858", "≈ $109.53"),
        ("Glass of Champagne Brut by Deutz", "+HK$260", "≈ $33.19"),
        ("Free-flow Champagne", "+HK$630", "≈ $80.42"),
    ]
    y0 = 856
    rule(d, M, W - M, y0, HAIR)
    for i, (label, eur, usd) in enumerate(rows):
        ry = y0 + 20 + i * 54
        draw_text(d, (M, ry + 7), label, serif(25), SOFT)
        draw_text(d, (760, ry), eur, serif(30, "Medium"), INK, anchor="ra")
        draw_text(d, (W - M, ry + 2), usd, serif(30, "Medium"), INK, anchor="ra")
        rule(d, M, W - M, ry + 42, HAIR_LIGHT)
    para(d, (M, 1154),
         "Tea + one glass of Champagne: HK$1,118 (≈ $142.72) · tea for two, with service: HK$1,716 "
         "(≈ $219.06). Prices in Hong Kong dollars; USD at the ECB reference rate of 17 Dec 2026: "
         "USD 1 = HK$7.8335.",
         sans(16), W - 2 * M, MUTED, 1.4, max_lines=2)
    footer(d, 10)
    save(im, "10-what-it-costs.jpg")


# ---------------------------------------------------------------- 11 the last page
def slide_11():
    im, d = base()
    kicker(d, 168, "10 · The last page")
    draw_text(d, (M - 3, 210), "The tea,", serif(120, "Medium"), INK, tracking=-2.2)
    draw_text(d, (M - 3, 340), "priced.", serif(120, "Medium"), INK, tracking=-2.2)
    rule(d, M, 640, 510)
    para(d, (M, 538),
         "The Lobby, The Peninsula Hong Kong · G/F, Salisbury Road, Tsim Sha Tsui, Kowloon · "
         "+852 2696 6772 · thelobbyphk@peninsula.com · Festive Afternoon Tea 21 Nov–30 Dec 2026 · "
         "HK$780 + 10% service (HK$858) · advance reservation with full payment · minimum one set per guest.",
         serif(28, "Medium"), W - 2 * M, SOFT, 1.34, max_lines=5)
    para(d, (M, 752),
         "Festive seating: 19–23 & 26 Dec 2:30–4 pm or 4:30–6 pm · 24–25 Dec 2:30–5 pm · "
         "Christmas Day, 25 Dec, is served 2:30–5 pm (hotel booking page, read 24 Dec 2026).",
         serif(27), W - 2 * M, INK, 1.32, max_lines=3)

    rule(d, M, W - M, 854, HAIR)
    draw_text(d, (M, 886), "SAVE THIS FOR YOUR NEXT HONG KONG AFTERNOON.",
              sans(13, bold=True), MUTED, tracking=1.8)
    draw_text(d, (M, 922), "Send this to the friend you'd take to The Lobby.",
              serif(42, "Medium"), INK)
    draw_text(d, (M, 1038), "The Lobby · The Peninsula Hong Kong", serif(46, "Medium"), INK)
    draw_text(d, (M, 1106), "SOURCES VERIFIED · DEC 2026", sans(18, bold=True), INK, tracking=2.6)
    draw_text(d, (M, 1140), "Prices checked 24 Dec 2026", sans(16), MUTED)
    draw_text(d, (M, 1168), "Not a trip we took — every figure is from the hotel's own pages.",
              sans(15), MUTED)
    footer(d, 11)
    save(im, "11-the-last-page.jpg")


def main():
    for fn in (slide_01, slide_02, slide_03, slide_04, slide_05, slide_06,
               slide_07, slide_08, slide_09, slide_10, slide_11):
        fn()
    print("rendered", TOTAL, "slides to", OUT)


if __name__ == "__main__":
    main()
