#!/usr/bin/env python3
"""Cavin · Post 05 — CAFÉ SPERL, VIENNA  ·  "The Unhurried Hour" (1st of the template)
11-slide editorial magazine spotlight, 1080×1350 (4:5), #FFFFFF ground — typography only.

D-031 template (locked with Muse, owner's request 14:35 KST, from this first build):
  · white magazine tone, fewer words — one bold number + one line per slide
  · no AI illustrations (D-030: 0 image-generation quota for the 22–25 Dec batch)
D-040: the footer / endcard carry `Sources verified · Dec 2026` — no internal agent name.
D-034: every price, hour and fact comes from the house's own page/PDF, read 19 Dec 2026
       (official first; 3-source cross-check recorded in LOCK.md); USD at the ECB rate
       of 17 Dec 2026 (EUR/USD 1.0711).
D-028 guardrail 1: the house publishes no Christmas-week hours, so the deck prints the
       normal hours and `Christmas-week hours not published — call +43 1 586 41 58`.

Facts (checked 19 Dec 2026):
  · Café Sperl, Gumpendorfer Straße 11, 1060 Vienna · since 1880 (Gross & Jelinek)
  · Mon–Sat 07:00–22:00 · Sun 10:00–20:00 · closed Sundays in July and August
  · three carom billiard tables · day/week/month + international newspapers
  · Sunday piano from 15:30 · menus: kitchen 11:30–21:00 · breakfast all day
  · Melange €4.90 · Apfelstrudel / Sachertorte / Topfenstrudel / Sperl-Schnitte €5.80
  · Ofengemüse der Saison (VEGAN) €10.10 · oat/lactose-free milk +€0.70
  · Sperl Torte to take away: 16 cm / 6 portions €38 · 24 cm / 14 portions €48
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

HEADER_RIGHT = "POST 05 · CAFÉ SPERL, VIENNA"
FOOT_LEFT = "Sources verified · Dec 2026 · prices checked 19 Dec 2026"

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
    kicker(d, 150, "An unhurried hour · Café Sperl, Vienna")
    draw_text(d, (M - 4, 182), "Café Sperl", serif(150, "Medium"), INK, tracking=-2.4)
    draw_text(d, (M, 380), "Gumpendorfer Straße 11 · Mariahilf · since 1880",
              serif(30, "Medium"), SOFT)
    rule(d, M, W - M, 444)

    draw_text(d, (M - 4, 472), "€4.90", serif(190, "Medium"), INK, tracking=-3)
    draw_text(d, (M + 500, 560), "≈ $5.25", serif(44, "Medium"), ACCENT)
    draw_text(d, (M, 728), "A Melange, a marble table, the morning paper.",
              serif(42, "Medium"), SOFT)
    rule(d, M, W - M, 812, HAIR_LIGHT)
    para(d, (M, 840),
         "Mon–Sat 07:00–22:00 · Sun 10:00–20:00 · closed Sundays in July and August. "
         "Holidays follow the Sunday timetable (10:00–20:00); Christmas-week hours are "
         "not published by the house — call +43 1 586 41 58.",
         sans(21), W - 2 * M, MUTED, 1.42, max_lines=4)
    draw_text(d, (M, 1136), "THREE CAROM BILLIARD TABLES · THE PAPERS · PIANO ON SUNDAY",
              sans(13, bold=True), MUTED, tracking=1.6)
    footer(d, 1)
    save(im, "01-cover.jpg")


# ---------------------------------------------------------------- 02 the room
def slide_02():
    im = content(2, "01 · The room", "1880",
                 "Built to plans by Gross & Jelinek — a coffee house ever since.",
                 "Marble tables, Thonet chairs, Ringstraße arches — and the family Sperl "
                 "took it over the same year.")
    save(im, "02-the-room.jpg")


# ---------------------------------------------------------------- 03 the billiard
def slide_03():
    im = content(3, "02 · The billiard", "3",
                 "Carom billiard tables belong to the house — for a game and a pause between coffees.",
                 "There is a children's corner by the billiard tables.")
    save(im, "03-the-billiard.jpg")


# ---------------------------------------------------------------- 04 the newspaper
def slide_04():
    im = content(4, "03 · The newspaper", "Daily",
                 "Day, week and month newspapers — and the international press — on the table.",
                 "A cup of coffee and all the time you want to read it.",
                 big_start=300)
    save(im, "04-the-newspaper.jpg")


# ---------------------------------------------------------------- 05 the coffee
def slide_05():
    def extra(im, d):
        row_y = 1010
        rule(d, M, W - M, row_y, HAIR_LIGHT)
        draw_text(d, (M, row_y + 22), "EINSPÄNNER", sans(12, bold=True), MUTED, tracking=1.4)
        draw_text(d, (M, row_y + 44), "€6.30", serif(40, "Medium"), INK)
        draw_text(d, (360, row_y + 22), "KAFFEE, KOFFEINFREI", sans(12, bold=True), MUTED, tracking=1.4)
        draw_text(d, (360, row_y + 52), "also decaf", serif(28), SOFT)
        draw_text(d, (640, row_y + 22), "HAFERMILCH · LAKTOSEFREI", sans(12, bold=True), MUTED, tracking=1.4)
        draw_text(d, (640, row_y + 52), "+€0.70", serif(30, "Medium"), INK)

    im = content(5, "04 · The coffee", "€4.90",
                 "Melange — espresso, milk, a crown of milk foam.",
                 "An Einspänner, the espresso under whipped cream, is €6.30. "
                 "Oat or lactose-free milk +€0.70.",
                 big_start=330, extra_fn=extra)
    save(im, "05-the-coffee.jpg")


# ---------------------------------------------------------------- 06 the pastry
def slide_06():
    def extra(im, d):
        row_y = 1004
        rule(d, M, W - M, row_y, HAIR_LIGHT)
        items = [("APFELSTRUDEL", "apple strudel"), ("SACHERTORTE", "sacher cake"),
                 ("TOPFENSTRUDEL", "cheese strudel"), ("SPERL-SCHNITTE", "without flour")]
        for i, (name, sub) in enumerate(items):
            x = M + i * 228
            draw_text(d, (x, row_y + 20), name, sans(11, bold=True), ACCENT, tracking=1.3)
            draw_text(d, (x, row_y + 42), "€5.80", serif(34, "Medium"), INK)
            draw_text(d, (x, row_y + 86), sub, sans(13), MUTED)

    im = content(6, "05 · The pastry", "€5.80",
                 "Baked in the house every day — a slice of Apfelstrudel with the foam.",
                 "The pastry is made here daily; a slice of cake and a Melange is €10.70.",
                 big_start=330, extra_fn=extra)
    save(im, "06-the-pastry.jpg")


# ---------------------------------------------------------------- 07 the house cake
def slide_07():
    im = content(7, "06 · The house cake", "€38",
                 "A whole Sperl Torte to take away — 16 cm, 6 portions.",
                 "24 cm, 14 portions, €48. Milk chocolate, vanilla, cinnamon and almond paste; "
                 "the recipe is a secret. Whole cakes are for take-away only.")
    save(im, "07-the-house-cake.jpg")


# ---------------------------------------------------------------- 08 the kitchen
def slide_08():
    im = content(8, "07 · The kitchen", "€10.10",
                 "Ofengemüse der Saison — seasonal roast vegetables, lemon polenta.",
                 "The one dish the house menu prints VEGAN. Mains 11:30–21:00. Oat milk +€0.70. "
                 "The kitchen also serves pork and ham — no halal claim is made.",
                 big_start=330)
    save(im, "08-the-kitchen.jpg")


# ---------------------------------------------------------------- 09 Sunday
def slide_09():
    im = content(9, "08 · Sunday", "15:30",
                 "Piano on Sunday afternoons — and on Sunday, the doors open 10:00–20:00.",
                 "Mon–Sat 07:00–22:00 · Sun 10:00–20:00 · closed Sundays in July and August. "
                 "Kitchen 11:30–21:00 · breakfast served all day.")
    save(im, "09-sunday.jpg")


# ---------------------------------------------------------------- 10 what it actually costs
def slide_10():
    im, d = base()
    kicker(d, 168, "09 · What it actually costs")
    y = big_number(d, 236, "€10.70", start=330)
    rule(d, M, W - M, max(y + 26, 640))
    yy = max(y + 26, 640) + 40
    yy, _ = para(d, (M, yy), "A Melange and a slice of Apfelstrudel — the whole unhurried hour.",
                 serif(44, "Medium"), W - 2 * M, SOFT, 1.26, max_lines=2)

    rows = [
        ("Melange", "€4.90", "≈ $5.25"),
        ("Apfelstrudel, a slice", "€5.80", "≈ $6.21"),
        ("Melange + Apfelstrudel", "€10.70", "≈ $11.46"),
        ("Melange + the vegan plate", "€15.00", "≈ $16.07"),
        ("Whole Sperl Torte, 16 cm", "€38.00", "≈ $40.70"),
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
         "Euro prices from the house's own menu, tax included (read 19 Dec 2026). "
         "USD at the ECB reference rate of 17 Dec 2026: €1 = $1.0711.",
         sans(16), W - 2 * M, MUTED, 1.4, max_lines=2)
    footer(d, 10)
    save(im, "10-what-it-costs.jpg")


# ---------------------------------------------------------------- 11 the last page
def slide_11():
    im, d = base()
    kicker(d, 168, "10 · The last page")
    draw_text(d, (M - 3, 210), "The hour,", serif(120, "Medium"), INK, tracking=-2.2)
    draw_text(d, (M - 3, 340), "priced.", serif(120, "Medium"), INK, tracking=-2.2)
    rule(d, M, 640, 510)
    para(d, (M, 538),
         "Café Sperl, Gumpendorfer Straße 11, 1060 Vienna · U2 Museumsquartier · "
         "+43 1 586 41 58 · Mon–Sat 07:00–22:00 · Sun 10:00–20:00 · closed Sundays in "
         "July and August · kitchen 11:30–21:00 · breakfast all day.",
         serif(29, "Medium"), W - 2 * M, SOFT, 1.34, max_lines=4)
    para(d, (M, 740),
         "Christmas-week hours are not published by the house — call +43 1 586 41 58 "
         "before you go.",
         serif(27), W - 2 * M, INK, 1.32, max_lines=2)

    rule(d, M, W - M, 854, HAIR)
    draw_text(d, (M, 886), "SAVE THIS FOR YOUR NEXT VIENNA AFTERNOON.",
              sans(13, bold=True), MUTED, tracking=1.8)
    draw_text(d, (M, 922), "Send this to the friend you'd spend the hour with.",
              serif(44, "Medium"), INK)
    draw_text(d, (M, 1038), "Café Sperl · Vienna", serif(46, "Medium"), INK)
    draw_text(d, (M, 1106), "SOURCES VERIFIED · DEC 2026", sans(18, bold=True), INK, tracking=2.6)
    draw_text(d, (M, 1140), "Prices checked 19 Dec 2026", sans(16), MUTED)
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
