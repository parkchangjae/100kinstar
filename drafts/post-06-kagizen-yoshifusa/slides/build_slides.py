#!/usr/bin/env python3
"""Cavin · Post 06 — KAGIZEN YOSHIFUSA, KYOTO (Shijo Honten)  ·  "The Unhurried Hour"
11-slide editorial magazine spotlight, 1080×1350 (4:5), #FFFFFF ground — typography only.

Queue ids: post-07 (Thu 24 Dec 2026, 12:30 KST slot). Folder number 06 = sixth carousel built.

D-031 template: white magazine tone, fewer words — one bold number + one line per slide;
       typography only (no AI illustration, 0 image-generation quota for the 22–25 Dec batch, D-030).
D-040: the footer / endcard carry `Sources verified · Dec 2026` — no internal agent name.
D-034: every price, hour and fact is re-read from official sources 2026-12-23 and cross-checked
       with independent sources (full table in ../RECHECK.md and ../LOCK.md); USD at the deck's
       standard ECB rate of 17 Dec 2026 (USD 1 = JPY 161.19).
D-044 / D-049: locked Reel first-frame lines stay `¥1,600 (~$10)` / `Closed Mon · LO 17:30`.
D-055 / D-056: the four caption-only notes (one order per person, last order may be earlier when
       busy, garden-view seats at the back of the tea room, two syrups) live in the caption only
       and are NOT printed on any slide or frame.

Facts (checked 23 Dec 2026):
  · Kagizen Yoshifusa, Shijo Honten · 264 Gionmachi Kitagawa, Higashiyama-ku, Kyoto
  · founded in the Kyōhō era (1716–1736) · building rebuilt in 1998
  · tea room 10:00–18:00, last order 17:30 · closed Mondays (next weekday if a holiday)
  · sweets counter 9:30–18:00 · open through 31 Dec with regular hours (house notice 12 Dec 2026)
  · Kuzukiri ¥1,600 · Jo-namagashi & drink set ¥1,530 · Warabi mochi ¥1,400
  · Matcha ¥850 · Iced matcha ¥850 · Kibi mochi zenzai / oshiruko ¥1,400 each (Oct–Mar)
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

HEADER_RIGHT = "POST 06 · KAGIZEN YOSHIFUSA"
FOOT_LEFT = "Sources verified · Dec 2026 · prices checked 23 Dec 2026"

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
    kicker(d, 150, "An unhurried hour · Kagizen Yoshifusa, Kyoto")
    title_size = fit_big(["Kagizen Yoshifusa"], W - 2 * M, start=150, floor=88, tracking=-2.4)
    draw_text(d, (M - 4, 182), "Kagizen Yoshifusa", serif(title_size, "Medium"), INK, tracking=-2.4)
    draw_text(d, (M, 380), "Shijo Honten · Gion, Kyoto · since the Kyōhō era (1716–1736)",
              serif(30, "Medium"), SOFT)
    rule(d, M, W - M, 444)

    draw_text(d, (M - 4, 472), "¥1,600", serif(190, "Medium"), INK, tracking=-3)
    draw_text(d, (632, 560), "≈ $9.93", serif(44, "Medium"), ACCENT)
    draw_text(d, (M, 728), "Kuzukiri — kudzu noodles, made to order.",
              serif(42, "Medium"), SOFT)
    rule(d, M, W - M, 812, HAIR_LIGHT)
    para(d, (M, 840),
         "Tea room 10:00–18:00 · closed Mondays (next weekday if a holiday) · "
         "open through 31 Dec with regular hours (house notice, 12 Dec 2026).",
         sans(21), W - 2 * M, MUTED, 1.42, max_lines=4)
    draw_text(d, (M, 1136), "KYŌHŌ ERA · YOSHINO KUZU · GION, KYOTO",
              sans(13, bold=True), MUTED, tracking=1.6)
    footer(d, 1)
    save(im, "01-cover.jpg")


# ---------------------------------------------------------------- 02 the house
def slide_02():
    im = content(2, "01 · The house", "1716–1736",
                 "The Kyōhō era — Kagizen Yoshifusa has been making sweets in Gion since the mid-Edo period.",
                 "The building was rebuilt in 1998; the house's history here runs back nearly three centuries.",
                 big_start=360)
    save(im, "02-the-house.jpg")


# ---------------------------------------------------------------- 03 the dish
def slide_03():
    im = content(3, "02 · The dish", "¥1,600",
                 "Kuzukiri — silky, translucent kudzu noodles, served chilled in iced water.",
                 "Kudzu from Yoshino, Nara — the Shijo Honten tea room's specialty, made fresh for each order.",
                 big_start=330)
    save(im, "03-the-dish.jpg")


# ---------------------------------------------------------------- 04 the method
def slide_04():
    im = content(4, "03 · The method", "To order",
                 "Every bowl is made after you order — kuzu and water, cooked, cooled and cut into strips.",
                 "Only kudzu and water go into the noodle — nothing is prepared ahead.",
                 big_start=330)
    save(im, "04-the-method.jpg")


# ---------------------------------------------------------------- 05 the menu
def slide_05():
    def extra(im, d):
        row_y = 1004
        rule(d, M, W - M, row_y, HAIR_LIGHT)
        items = [("WARABI MOCHI", "¥1,400", "bracken-starch mochi"),
                 ("MATCHA", "¥850", "hot, powdered green tea"),
                 ("ICED MATCHA", "¥850", "syrup on the side"),
                 ("OCT–MAR", "¥1,400", "kibi mochi zenzai · oshiruko")]
        for i, (name, price, sub) in enumerate(items):
            x = M + i * 228
            draw_text(d, (x, row_y + 20), name, sans(11, bold=True), ACCENT, tracking=1.3)
            draw_text(d, (x, row_y + 42), price, serif(34, "Medium"), INK)
            draw_text(d, (x, row_y + 86), sub, sans(12), MUTED)

    im = content(5, "04 · The menu", "¥1,530",
                 "Jo-namagashi & drink set — a seasonal fresh sweet with matcha or iced matcha.",
                 "The tea-room menu is short: kuzukiri is the specialty; add a sweet, a matcha or a winter soup.",
                 big_start=330, extra_fn=extra)
    save(im, "05-the-menu.jpg")


# ---------------------------------------------------------------- 06 the room
def slide_06():
    im = content(6, "05 · The room", "1998",
                 "The building was rebuilt in 1998 — a Gion shop since the Kyōhō era (1716–1736).",
                 "Sweets counter at the front, tea room at the back, on Shijo-dori in Gion, Kyoto.",
                 big_start=360)
    save(im, "06-the-room.jpg")


# ---------------------------------------------------------------- 07 the warabi mochi
def slide_07():
    im = content(7, "06 · The warabi mochi", "¥1,400",
                 "Warabi mochi — bracken-starch jelly dusted with soybean flour, with brown sugar syrup.",
                 "On the tea-room menu at ¥1,400; tea-room items cannot be taken out (house FAQ).",
                 big_start=330)
    save(im, "07-the-warabi-mochi.jpg")


# ---------------------------------------------------------------- 08 winter
def slide_08():
    im = content(8, "07 · Winter", "Oct–Mar",
                 "Kibi mochi zenzai and oshiruko — two warm azuki soups, October to March only.",
                 "Both ¥1,400: kibi mochi zenzai with millet cake, oshiruko with rice cake.",
                 big_start=330)
    save(im, "08-winter.jpg")


# ---------------------------------------------------------------- 09 the hours
def slide_09():
    im = content(9, "08 · The hours", "17:30",
                 "Tea room 10:00–18:00, last order 17:30 — closed Mondays (next weekday if a holiday).",
                 "Sweets counter 9:30–18:00 · open through 31 Dec with regular hours (house notice, 12 Dec 2026).",
                 big_start=330)
    save(im, "09-the-hours.jpg")


# ---------------------------------------------------------------- 10 what it actually costs
def slide_10():
    im, d = base()
    kicker(d, 168, "09 · What it actually costs")
    y = big_number(d, 236, "¥2,450", start=330)
    rule(d, M, W - M, max(y + 26, 640))
    yy = max(y + 26, 640) + 40
    yy, _ = para(d, (M, yy), "A kuzukiri and a bowl of matcha — the whole unhurried hour.",
                 serif(44, "Medium"), W - 2 * M, SOFT, 1.26, max_lines=2)

    rows = [
        ("Kuzukiri", "¥1,600", "≈ $9.93"),
        ("Jo-namagashi & drink set", "¥1,530", "≈ $9.49"),
        ("Warabi mochi", "¥1,400", "≈ $8.69"),
        ("Matcha, hot or iced", "¥850", "≈ $5.27"),
        ("Kuzukiri + matcha", "¥2,450", "≈ $15.20"),
    ]
    y0 = 886
    rule(d, M, W - M, y0, HAIR)
    for i, (label, eur, usd) in enumerate(rows):
        ry = y0 + 20 + i * 54
        draw_text(d, (M, ry + 7), label, serif(25), SOFT)
        draw_text(d, (760, ry), eur, serif(30, "Medium"), INK, anchor="ra")
        draw_text(d, (W - M, ry + 2), usd, serif(30, "Medium"), INK, anchor="ra")
        rule(d, M, W - M, ry + 42, HAIR_LIGHT)
    para(d, (M, 1166),
         "Yen prices from the house's own tea-room menu, tax included (read 23 Dec 2026). "
         "USD at the ECB reference rate of 17 Dec 2026: USD 1 = ¥161.19.",
         sans(16), W - 2 * M, MUTED, 1.4, max_lines=2)
    footer(d, 10)
    save(im, "10-what-it-costs.jpg")


# ---------------------------------------------------------------- 11 the last page
def slide_11():
    im, d = base()
    kicker(d, 168, "10 · The last page")
    draw_text(d, (M - 3, 210), "The bowl,", serif(120, "Medium"), INK, tracking=-2.2)
    draw_text(d, (M - 3, 340), "priced.", serif(120, "Medium"), INK, tracking=-2.2)
    rule(d, M, 640, 510)
    para(d, (M, 538),
         "Kagizen Yoshifusa, Shijo Honten · 264 Gionmachi Kitagawa, Higashiyama-ku, Kyoto · "
         "Gion-Shijo Station (Keihan), Exit 7 · 075-561-1818 · Tea room 10:00–18:00, "
         "last order 17:30 · closed Mondays (next weekday if a holiday) · sweets counter 9:30–18:00.",
         serif(28, "Medium"), W - 2 * M, SOFT, 1.34, max_lines=5)
    para(d, (M, 752),
         "Open through 31 Dec with regular hours (house notice of 12 Dec 2026); "
         "Thu 24 Dec is a normal business day.",
         serif(27), W - 2 * M, INK, 1.32, max_lines=2)

    rule(d, M, W - M, 854, HAIR)
    draw_text(d, (M, 886), "SAVE THIS FOR YOUR NEXT KYOTO AFTERNOON.",
              sans(13, bold=True), MUTED, tracking=1.8)
    draw_text(d, (M, 922), "Send this to the friend you'd walk to Gion with.",
              serif(42, "Medium"), INK)
    draw_text(d, (M, 1038), "Kagizen Yoshifusa · Kyoto", serif(46, "Medium"), INK)
    draw_text(d, (M, 1106), "SOURCES VERIFIED · DEC 2026", sans(18, bold=True), INK, tracking=2.6)
    draw_text(d, (M, 1140), "Prices checked 23 Dec 2026", sans(16), MUTED)
    draw_text(d, (M, 1168), "Not a trip we took — every figure is from the house's own pages.",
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
