#!/usr/bin/env python3
"""Cavin · Post 01 — 'What $1,000 buys in 5-star Bangkok vs Dubai'
13-slide, 1080x1350 (4:5) editorial deck on white. Figures from
research/cost-card-bangkok-dubai-2026.md, all checked 2026-12-18.

No photoreal imagery (d002): the four art plates are stylized illustrations.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
TOTAL = 13  # v4: 10 + currency + halal/veg + verdict; the map card (drive times) still pending
HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "..", "art")
OUT = os.path.join(HERE, "..")

# v4.2 (owner, 06:20 KST): the cards are pure white with black type — the cream paper is gone.
# The inks below are re-tuned for #FFFFFF: a near-black, two greys far enough apart to still
# read as two levels on white, and a neutral hairline instead of a warm one.
PAPER = (255, 255, 255)
INK = (10, 10, 10)
SOFT = (52, 50, 48)
MUTED = (108, 104, 99)
ACCENT = (122, 50, 38)
HAIR = (211, 207, 201)
HAIR_LIGHT = (226, 223, 218)

SERIF = os.path.join(HERE, "fonts", "EBGaramond.ttf")
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

_font_cache = {}


def serif(size, weight=None):
    key = ("s", size, weight)
    if key in _font_cache:
        return _font_cache[key]
    f = ImageFont.truetype(SERIF, size)
    if weight:
        for name in (str(weight), "Bold", "SemiBold", "Medium"):
            try:
                f.set_variation_by_name(name)
                break
            except Exception:
                continue
    _font_cache[key] = f
    return f


def sans(size):
    key = ("n", size)
    if key in _font_cache:
        return _font_cache[key]
    f = ImageFont.truetype(SANS, size)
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


def para(d, xy, text, font, maxw, fill=SOFT, leading=1.36, tracking=0):
    x, y = xy
    lh = font.size * leading
    for line in wrap(text, font, maxw, tracking):
        draw_text(d, (x, y), line, font, fill, tracking)
        y += lh
    return y


def rule(d, x0, x1, y, fill=HAIR, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def header(d, right="No. 01 · Bangkok vs Dubai", page=None):
    draw_text(d, (84, 58), "CAVIN", serif(24, 700), INK, tracking=7)
    draw_text(d, (W - 84, 66), right.upper(), serif(17), MUTED, tracking=2.4, anchor="ra")
    rule(d, 84, W - 84, 106)
    if page:
        footer(d, page)


def footer(d, page):
    rule(d, 84, W - 84, 1246)
    # v4.1 (Muse, 06:04 KST): not every figure is operator-published — the Burj's rates come
    # from the MICHELIN Guide page and MO Downtown's from KAYAK — so the footer says what is true.
    draw_text(d, (84, 1264), "Operator or named-source figures · checked 18 Dec 2026",
              serif(18), MUTED, tracking=0.6)
    draw_text(d, (W - 84, 1264), page, serif(18), MUTED, tracking=1.2, anchor="ra")


def label(d, y, text, fill=ACCENT):
    """Tracked small-caps section label, one per card."""
    draw_text(d, (84, y), text.upper(), serif(20, 600), fill, tracking=4.2)
    return y


def _white_point(im):
    """Per-channel scale that lifts the plate's own paper to white, so a warm gouache sheet
    does not sit on the white card as a beige rectangle (v4.2)."""
    w, h = im.size
    px = im.load()
    pts = [(3, 3), (w - 4, 3), (3, h - 4), (w - 4, h - 4), (w // 2, 3), (w // 2, h - 4)]
    paper = [sorted(px[x, y][i] for x, y in pts)[len(pts) // 2] for i in range(3)]
    return [min(255.0 / max(c, 1), 1.22) for c in paper]


def plate(canvas, name, y, h, x=0, w=W):
    """Cover-crop an art plate into a box, lift its paper to white, and give it a hairline
    edge — the plate then reads as an inserted sheet rather than a tinted block."""
    im = Image.open(os.path.join(ART, name)).convert("RGB")
    sw, sh = im.size
    target = w / h
    if sw / sh > target:
        cw = int(sh * target)
        im = im.crop(((sw - cw) // 2, 0, (sw + cw) // 2, sh))
    else:
        ch = int(sw / target)
        im = im.crop((0, (sh - ch) // 2, sw, (sh + ch) // 2))
    im = im.resize((w, h), Image.LANCZOS)
    g = _white_point(im)
    ch = im.split()
    im = Image.merge("RGB", [c.point(lambda v, k=k: min(255, int(v * k))) for c, k in zip(ch, g)])
    canvas.paste(im, (x, y))
    d = ImageDraw.Draw(canvas)
    # hairline on the edges that are inside the page; full-bleed sides stay open
    if x > 0:
        d.line([(x, y), (x, y + h - 1)], fill=HAIR, width=1)
    if x + w < W:
        d.line([(x + w - 1, y), (x + w - 1, y + h - 1)], fill=HAIR, width=1)
    if y > 0:
        d.line([(x, y), (x + w - 1, y)], fill=HAIR, width=1)
    if y + h < H:
        d.line([(x, y + h - 1), (x + w - 1, y + h - 1)], fill=HAIR, width=1)


def new_slide():
    return Image.new("RGB", (W, H), PAPER)


def save(img, n, name=None):
    fn = f"{n:02d}-{name}.jpg" if name else f"{n:02d}.jpg"
    p = os.path.join(OUT, "slides", fn)
    img.save(p, "JPEG", quality=90, optimize=True, progressive=True)
    return p


# ─────────────────────────────────────────────────────────────── 01 · cover
def s01():
    c = new_slide()
    plate(c, "01-cover-two-cities.png", 0, 700)
    d = ImageDraw.Draw(c)
    draw_text(d, (84, 748), "CAVIN · POST 01", serif(19, 600), ACCENT, tracking=5)
    y = 792
    f = serif(88, 500)
    for line in ["What $1,000", "buys in five-star", "Bangkok vs Dubai"]:
        draw_text(d, (84, y), line, f, INK)
        y += 88 * 1.03
    # v2 (Muse, 01:24 KST): the $1,000 figure never stands alone — the two totals and
    # the catch on each sit on the cover, so no promise is broken on slide 02.
    draw_text(d, (84, 1092), "BANGKOK $1,021 — $21 OVER · DUBAI $597 — NO BED",
              serif(20, 600), ACCENT, tracking=3)
    rule(d, 84, W - 84, 1180)
    draw_text(d, (84, 1200), "The same three extras in both — the bed is the difference",
              serif(26), SOFT)
    draw_text(d, (84, 1240), "All prices checked 18 Dec 2026", serif(22), MUTED, tracking=1)
    draw_text(d, (W - 84, 1200), f"01 / {TOTAL}", serif(20), MUTED, tracking=1.6, anchor="ra")
    draw_text(d, (W - 84, 1240), "Slow luxury, priced honestly", serif(20), MUTED,
              tracking=1, anchor="ra")
    return save(c, 1, "cover")


# ─────────────────────────────────────────────────────── 02 · the answer
def s02():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"02 / {TOTAL}")
    draw_text(d, (84, 150), "THE ANSWER", serif(20, 600), ACCENT, tracking=4.2)
    y = 196
    draw_text(d, (84, y), "A full day, or a dinner.", serif(72, 500), INK)
    draw_text(d, (84, y + 92), "One $1,000 budget.", serif(72, 500), INK)
    # two columns
    colx = [84, 566]
    data = [
        ("BANGKOK", "$1,021", "A full 24 hours", "BED INCLUDED", False,
         ["One night at the Mandarin Oriental", "A one-star tasting menu", "A chauffeured E-Class", "Two hours in the lounge"], INK),
        ("DUBAI", "$597", "The same three extras", "NO BED", True,
         ["A three-star tasting menu", "The Burj's BMW transfer", "Two hours at marhaba", "The bed: from $1,600"], ACCENT),
    ]
    top = 420

    def tag(x, y, text, filled):
        f = serif(19, 600)
        w = tw(text, f, 4) + 34
        if filled:
            d.rectangle([x, y, x + w, y + 40], fill=ACCENT)
            draw_text(d, (x + 17, y + 9), text, f, PAPER, 4)
        else:
            d.rectangle([x, y, x + w, y + 40], outline=INK, width=2)
            draw_text(d, (x + 17, y + 9), text, f, INK, 4)

    for (name, big, sub, tg, filled, lines, col), x in zip(data, colx):
        draw_text(d, (x, top), name, serif(22, 600), MUTED, tracking=5)
        draw_text(d, (x, top + 34), big, serif(132, 600), col)
        rule(d, x, x + 430, top + 210)
        draw_text(d, (x, top + 230), sub, serif(30, 600), SOFT)
        # v2 (Muse, 01:24 KST): the bed is a feature carried by each column, not a footnote.
        tag(x, top + 282, tg, filled)
        yy = top + 356
        for ln in lines:
            draw_text(d, (x, yy), ln, serif(24), SOFT)
            yy += 44
    d.line([(524, 420), (524, 940)], fill=HAIR, width=1)
    rule(d, 84, W - 84, 1030)
    yy = 1056
    yy = para(d, (84, yy), "Dubai's $597 covers the same three extras and stops there: the Burj's rooms "
                           "start at $1,600 a night, more than two and a half times the whole Bangkok day.",
              serif(27), W - 168, SOFT, 1.32)
    para(d, (84, yy + 14), "Same three extras in both cities. The bed is the difference.",
         serif(27, 600), W - 168, INK, 1.32)
    return save(c, 2, "answer")


# ─────────────────────────────────────────────────── 03 · Bangkok, the room
def s03():
    c = new_slide()
    plate(c, "02-bangkok-suite.png", 140, 600)
    d = ImageDraw.Draw(c)
    header(d, page=f"03 / {TOTAL}")
    label(d, 776, "Bangkok · 01 the room")
    draw_text(d, (84, 812), "Mandarin Oriental Bangkok", serif(56, 500), INK)
    draw_text(d, (84, 872), "Deluxe Premier · 43 m²", serif(28), SOFT)
    draw_text(d, (84, 930), "THB 26,953.30", serif(84, 600), INK)
    draw_text(d, (84, 1022), "≈ $792 a night", serif(34), ACCENT)
    para(d, (84, 1070), "The hotel's own average rate per night, not a quote for a named date. "
                        "Quoted before 10% service charge and 7% VAT.", serif(24), W - 168, SOFT, 1.3)
    draw_text(d, (84, 1180), "mandarinoriental.com · checked 18 Dec 2026", serif(20), MUTED)
    return save(c, 3, "bangkok-room")


# ───────────────────────────────────────────────── 04 · Bangkok, the dinner
def s04():
    c = new_slide()
    plate(c, "03-bangkok-dinner.png", 140, 520)
    d = ImageDraw.Draw(c)
    header(d, page=f"04 / {TOTAL}")
    label(d, 700, "Bangkok · 02 the dinner")
    draw_text(d, (84, 736), "Le Du", serif(60, 500), INK)
    draw_text(d, (84, 800), "One MICHELIN star · modern Thai · Silom", serif(28), SOFT)
    draw_text(d, (84, 856), "THB 4,500++ → THB 5,297", serif(48, 600), INK)
    draw_text(d, (84, 916), "≈ $156 with 10% service and 7% VAT", serif(30), ACCENT)
    rule(d, 84, W - 84, 972)
    draw_text(d, (84, 992), "The \u201c++\u201d is 18%: service first, then VAT on top.", serif(26), SOFT)
    para(d, (84, 1044), "Halal & vegetarian: no separate menu is published — the restaurant takes "
                        "dietary restrictions at booking, at least 72 hours ahead.",
         serif(25), W - 168, SOFT, 1.3)
    draw_text(d, (84, 1180), "ledubkk.com · checked 18 Dec 2026", serif(20), MUTED)
    return save(c, 4, "bangkok-dinner")


# ──────────────────────────────────────── 05 · Bangkok, car and lounge
def s05():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"05 / {TOTAL}")
    label(d, 150, "Bangkok · 03–04 arrival & lounge")
    draw_text(d, (84, 188), "The two hours on either", serif(66, 500), INK)
    draw_text(d, (84, 264), "side of the flight.", serif(66, 500), INK)
    rule(d, 84, W - 84, 380)
    blocks = [
        ("AIRPORT → HOTEL", "AOT Limousine · Mercedes E350", "from THB 1,000", "≈ $29",
         "Suvarnabhumi's only official car service. Camry from THB 750 ≈ $22; electric EQS from THB 1,300 ≈ $38."),
        ("LOUNGE · 2 HOURS", "Miracle Business Class lounge", "THB 1,500 net", "≈ $44",
         "Net means the 10% service charge and 7% VAT are already inside that figure. First class THB 1,800."),
    ]
    y = 420
    for lab, name, price, usd, note in blocks:
        draw_text(d, (84, y), lab, serif(19, 600), MUTED, tracking=4)
        draw_text(d, (84, y + 32), name, serif(44, 500), INK)
        draw_text(d, (84, y + 92), price, serif(40, 600), INK)
        draw_text(d, (84 + tw(price, serif(40, 600)) + 24, y + 100), usd, serif(32), ACCENT)
        para(d, (84, y + 156), note, serif(24), W - 168, SOFT, 1.3)
        y += 340
    rule(d, 84, W - 84, 1120)
    para(d, (84, 1144), "Taxis run metered from the official rank; the limousine counter fixes the price "
                        "before you ride.", serif(24), W - 168, MUTED, 1.3)
    draw_text(d, (84, 1200), "suvarnabhumi.airportthai.co.th · checked 18 Dec 2026", serif(20), MUTED)
    return save(c, 5, "bangkok-arrival")


# ───────────────────────────────────────────────────── 06 · Bangkok, the total
def s06():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"06 / {TOTAL}")
    label(d, 150, "Bangkok · the day")
    draw_text(d, (84, 188), "Twenty-four hours,", serif(70, 500), INK)
    draw_text(d, (84, 268), "line by line.", serif(70, 500), INK)
    rows = [
        ("Room · Mandarin Oriental Bangkok, 1 night", "THB 26,953.30", "$792"),
        ("Dinner · Le Du, 4 courses, service + VAT", "THB 5,297", "$156"),
        ("Airport → hotel · AOT Limousine E350", "THB 1,000", "$29"),
        ("Lounge · Miracle Business, 2 hours net", "THB 1,500", "$44"),
    ]
    y = 400
    for name, thb, usd in rows:
        draw_text(d, (84, y + 10), name, serif(28), SOFT)
        draw_text(d, (W - 214, y + 10), thb, serif(24), MUTED, anchor="ra")
        draw_text(d, (W - 84, y), usd, serif(38, 600), INK, anchor="ra")
        y += 72
        rule(d, 84, W - 84, y - 8, HAIR_LIGHT)
    y += 24
    draw_text(d, (84, y), "Total", serif(46, 600), INK)
    draw_text(d, (W - 84, y - 22), "$1,021", serif(96, 600), ACCENT, anchor="ra")
    draw_text(d, (84, y + 76), "2% over budget — $21 past the thousand.", serif(28), SOFT)
    rule(d, 84, W - 84, 900)
    para(d, (84, 924), "Or $970: take the Camry at THB 750 ($22) and skip the lounge, and the same "
                       "night lands $30 under. Two card variants, both honest — the exact one reads better.",
         serif(26), W - 168, SOFT, 1.32)
    para(d, (84, 1030), "FX for the conversion only: USD 1 = THB 34.0518 (interbank, 17 Dec 2026). "
                        "The baht figures are the operators' own.", serif(22), W - 168, MUTED, 1.3)
    draw_text(d, (84, 1150), "mandarinoriental.com · ledubkk.com · suvarnabhumi.airportthai.co.th", serif(19), MUTED)
    return save(c, 6, "bangkok-total")


def s07():
    c = new_slide()
    plate(c, "04-dubai-dusk-drive.png", 140, 420)
    d = ImageDraw.Draw(c)
    header(d, page=f"07 / {TOTAL}")
    label(d, 592, "Dubai \u00b7 the same three extras")
    draw_text(d, (84, 626), "Dinner, a car, a lounge.", serif(52, 500), INK)
    draw_text(d, (84, 684), "And still no bed.", serif(52, 500), ACCENT)
    rows = [
        ("Tr\u00e8sind Studio \u00b7 degustation, 3 stars", "AED 1,500 \u2192 1,650", "$449"),
        ("Burj Al Arab transfer \u00b7 BMW, one way", "\u2014", "$95"),
        ("marhaba Lounge \u00b7 2 hours", "AED 195", "$53"),
    ]
    y = 772
    for name, aed, usd in rows:
        draw_text(d, (84, y), name, serif(25), SOFT)
        if aed != "\u2014":
            draw_text(d, (W - 200, y + 2), aed, serif(21), MUTED, anchor="ra")
        draw_text(d, (W - 84, y - 8), usd, serif(34, 600), INK, anchor="ra")
        y += 56
    rule(d, 84, W - 84, y + 4)
    draw_text(d, (84, y + 18), "Total", serif(34, 600), INK)
    draw_text(d, (W - 84, y), "$597", serif(60, 600), ACCENT, anchor="ra")
    para(d, (84, y + 78), "Vegetarian: a fully vegetarian menu is standard at Tr\u00e8sind Studio. Halal: no "
                          "certification is published and the restaurant serves alcohol \u2014 ask about the pairing.",
         serif(22), W - 168, SOFT, 1.28)
    para(d, (84, y + 146), "Three stars against Bangkok's one: a higher tier, labelled rather than hidden.",
         serif(21), W - 168, MUTED, 1.25)
    draw_text(d, (84, y + 196), "tresindstudio.com \u00b7 marhabaservices.com \u00b7 guide.michelin.com \u00b7 18 Dec 2026",
              serif(18), MUTED)
    return save(c, 7, "dubai-extras")


# ──────────────────────────────────────────── 08 · the fair room-for-room anchor
def s08():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"08 / {TOTAL}")
    label(d, 150, "The fair comparison · room for room")
    draw_text(d, (84, 188), "Same brand, same tier,", serif(62, 500), INK)
    draw_text(d, (84, 260), "one month apart.", serif(62, 500), INK)
    rule(d, 84, W - 84, 372)
    # column A
    draw_text(d, (84, 400), "BANGKOK", serif(20, 600), MUTED, tracking=4.4)
    draw_text(d, (84, 434), "Mandarin Oriental Bangkok", serif(38, 500), INK)
    draw_text(d, (84, 486), "Deluxe Premier · 43 m²", serif(24), SOFT)
    draw_text(d, (84, 530), "$792", serif(88, 600), INK)
    draw_text(d, (84, 630), "average per night", serif(24), SOFT)
    draw_text(d, (84, 664), "the hotel's own published average", serif(21), MUTED)
    # column B
    rule(d, 84, W - 84, 726)
    draw_text(d, (84, 754), "DUBAI", serif(20, 600), MUTED, tracking=4.4)
    draw_text(d, (84, 788), "Mandarin Oriental Downtown Dubai", serif(38, 500), INK)
    draw_text(d, (84, 840), "Deluxe Downtown View · 52 m²", serif(24), SOFT)
    draw_text(d, (84, 884), "$603", serif(88, 600), ACCENT)
    draw_text(d, (84, 984), "weeknight average · $639 weekend · $760 in December", serif(23), SOFT)
    draw_text(d, (84, 1018), "third-party tracker averages (KAYAK, HotelMonitor)", serif(21), MUTED)
    rule(d, 84, W - 84, 1074)
    para(d, (84, 1096), "In December the same brand's Dubai five-star prices about $190 below its Bangkok "
                        "flagship. Neither figure is a quote for a named night — both are averages, and the "
                        "Dubai one is a tracker, not the hotel's page.", serif(24), W - 168, SOFT, 1.3)
    return save(c, 8, "room-anchor")


def s09():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"09 / {TOTAL}")
    label(d, 150, "What the headline leaves out")
    draw_text(d, (84, 188), "The taxes and the extras.", serif(62, 500), INK)
    para(d, (84, 288), "The number on the website and the number on the bill are rarely the same number.",
         serif(30), W - 168, SOFT, 1.3)
    y = 396
    cols = [
        ("BANGKOK", [
            "Hotel rates are quoted before 10% service charge and 7% VAT.",
            "A menu \u201c++\u201d adds 18% \u2014 10% service, then 7% VAT on top.",
            "Wi-Fi at THB 642 per 24 hours is not in the room rate (MICHELIN booking terms).",
        ]),
        ("DUBAI", [
            "Hotel figures usually hold 10% service, 7% municipality fee and 5% VAT.",
            "The Tourism Dirham of AED 20 per room per night is collected at check-out.",
            "An extra bed at the Burj is AED 1,500 per person, per night.",
        ]),
    ]
    for i, (name, items) in enumerate(cols):
        x = 84 + i * 476
        draw_text(d, (x, y), name, serif(22, 600), ACCENT, tracking=4.4)
        yy = y + 48
        for it in items:
            d.rectangle([x, yy + 12, x + 10, yy + 22], fill=ACCENT)
            yy = para(d, (x + 26, yy), it, serif(24), 400, SOFT, 1.34) + 30
    d.line([(84, 772), (W - 84, 772)], fill=HAIR, width=1)
    draw_text(d, (84, 800), "The two numbers worth carrying:", serif(24, 600), MUTED, tracking=1)
    draw_text(d, (84, 840), "18% on a Bangkok menu.", serif(46, 500), ACCENT)
    draw_text(d, (84, 898), "AED 20 a night in Dubai.", serif(46, 500), ACCENT)
    d.line([(84, 968), (W - 84, 968)], fill=HAIR, width=1)
    para(d, (84, 992), "A \u201cfrom\u201d price with the exclusions left off the same post is a misleading claim \u2014 "
                        "so here they are. Rates move; the taxes don't.", serif(26), W - 168, INK, 1.3)
    draw_text(d, (84, 1130), "mandarinoriental.com \u00b7 guide.michelin.com \u00b7 kempinski.com T&C \u00b7 18 Dec 2026",
              serif(19), MUTED)
    return save(c, 9, "extras")


# ──────────────────────────────────────────────────── 12 · close (the send line)
# v4.1 (Muse, 06:04 KST): the close no longer sits at 10 and no longer ends the deck —
# it moved to 12, hands off to the verdict, and 13 is the only ending.
def s_close():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"12 / {TOTAL}")
    draw_text(d, (84, 210), "THE QUESTION", serif(20, 600), ACCENT, tracking=4.6)
    y = 256
    for line in ["It isn't which city", "is expensive."]:
        draw_text(d, (84, y), line, serif(74, 500), INK)
        y += 92
    y += 26
    for line in ["It's which city lets", "$1,000 buy a full day", "instead of a dinner."]:
        draw_text(d, (84, y), line, serif(74, 500), ACCENT)
        y += 92
    rule(d, 84, W - 84, y + 18)
    yy = para(d, (84, y + 44), "Same $1,000, same three extras — one city hands over the bed with them.",
              serif(32, 600), W - 168, INK, 1.3)
    yy = para(d, (84, yy + 18), "The last slide: three ways to spend the night.",
              serif(30), W - 168, ACCENT, 1.3)
    yy = para(d, (84, yy + 30), "Every figure is the operator's own published number, or a named third "
                                "party where the operator publishes none — checked 18 December 2026. "
                                "Nothing here is a quote for a named night, and no room was booked.",
              serif(23), W - 168, SOFT, 1.3)
    para(d, (84, yy + 24), "Sources: mandarinoriental.com · ledubkk.com · suvarnabhumi.airportthai.co.th · "
                           "tresindstudio.com · marhabaservices.com · guide.michelin.com · KAYAK",
         serif(19), W - 168, MUTED, 1.28)
    draw_text(d, (84, 1136), "CAVIN", serif(26, 700), INK, tracking=8)
    draw_text(d, (84, 1172), "Slow luxury, priced honestly.", serif(22), MUTED)
    return save(c, 12, "close")


# ─────────────────────────────────── 10 · same basket, your currency
def s_fx():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"10 / {TOTAL}")
    label(d, 150, "Same basket · your currency")
    draw_text(d, (84, 188), "Two numbers,", serif(68, 500), INK)
    draw_text(d, (84, 262), "four currencies.", serif(68, 500), INK)
    para(d, (84, 352), "The two totals and the January Tokyo day, converted for the readers who will ask: "
                       "India and Indonesia. Nothing in the basket changes — only the way it is written.",
         serif(25), W - 168, SOFT, 1.32)
    rule(d, 84, W - 84, 470)
    draw_text(d, (84, 492), "BASKET", serif(20, 600), MUTED, tracking=3)
    draw_text(d, (660, 492), "USD", serif(20, 600), MUTED, tracking=3, anchor="ra")
    draw_text(d, (816, 492), "INR", serif(20, 600), MUTED, tracking=3, anchor="ra")
    draw_text(d, (W - 84, 492), "IDR", serif(20, 600), MUTED, tracking=3, anchor="ra")
    rows = [
        ("Bangkok · a full 24 hours, bed included", "$1,021", "\u20b994,240", "Rp18,835,000", ACCENT),
        ("Dubai · the same extras, no bed", "$597", "\u20b955,104", "Rp11,013,000", INK),
        ("Tokyo · the same day, 17 Jan 2027", "$483", "\u20b944,582", "Rp8,910,000", INK),
    ]
    y = 550
    for name, usd, inr, idr, col in rows:
        draw_text(d, (84, y + 8), name, serif(26), SOFT)
        draw_text(d, (660, y), usd, serif(36, 600), col, anchor="ra")
        draw_text(d, (816, y + 10), inr, serif(24, 600), INK, anchor="ra")
        draw_text(d, (W - 84, y + 10), idr, serif(24, 600), INK, anchor="ra")
        y += 74
        rule(d, 84, W - 84, y - 18, HAIR_LIGHT)
    rule(d, 84, W - 84, 830)
    para(d, (84, 852), "Rates fixed by the European Central Bank on 17 Dec 2026: USD 1 = \u20b992.30 = "
                       "Rp18,447.55 (in won, the same three are \u20a91,372,800 · \u20a9802,700 · \u20a9649,400). "
                       "Conversion only — the prices themselves are quoted in baht, dirham and yen, and no "
                       "operator prices in rupees or rupiah.",
         serif(25), W - 168, INK, 1.32)
    para(d, (84, 990), "The rupee and rupiah columns are for the reader deciding tonight, not for the "
                       "booking: the answer does not change with the currency — one city includes the bed.",
         serif(23), W - 168, SOFT, 1.3)
    draw_text(d, (84, 1180), "ecb.europa.eu reference rates, 17 Dec 2026 · checked 18 Dec 2026", serif(20), MUTED)
    return save(c, 10, "currency")


# ───────────────────────────────────────────── 11 · eat halal / eat veg
def s11():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"11 / {TOTAL}")
    label(d, 150, "Both cities · the question people ask first")
    draw_text(d, (84, 188), "Eat halal?", serif(70, 500), INK)
    draw_text(d, (84, 268), "Eat veg?", serif(70, 500), INK)
    rule(d, 84, W - 84, 380)
    cols = [
        ("BANGKOK", "Le Du", "One MICHELIN star",
         "No separate vegetarian or halal menu is published. Dietary restrictions are taken "
         "at booking, at least 72 hours ahead.",
         "Veg: by arrangement.", "Halal: ask — uncertified."),
        ("DUBAI", "Tr\u00e8sind Studio", "Three MICHELIN stars",
         "A 60% vegetarian menu option, and a fully vegetarian menu as standard. The restaurant "
         "serves alcohol and publishes no halal certification.",
         "Veg: yes, as standard.", "Halal: no certification."),
    ]
    for i, (city, name, stars, body, veg, halal) in enumerate(cols):
        x = 84 + i * 476
        draw_text(d, (x, 420), city, serif(21, 600), MUTED, tracking=4.4)
        draw_text(d, (x, 456), name, serif(44, 500), INK)
        draw_text(d, (x, 512), stars, serif(23), SOFT)
        para(d, (x, 566), body, serif(24), 400, SOFT, 1.34)
        draw_text(d, (x, 800), veg, serif(30, 600), ACCENT)
        draw_text(d, (x, 844), halal, serif(30, 600), ACCENT)
    d.line([(84, 930), (W - 84, 930)], fill=HAIR, width=1)
    para(d, (84, 958), "Neither answer is a price. Both are the restaurant's own statement, checked today — "
                       "nothing here is a certification, and a reservation is the place to confirm it.",
         serif(26), W - 168, INK, 1.32)
    para(d, (84, 1080), "Why it is on the slide: it is the first comment under every price card, and it decides "
                        "the booking before the money does.",
         serif(23), W - 168, MUTED, 1.3)
    draw_text(d, (84, 1190), "ledubkk.com \u00b7 tresindstudio.com \u00b7 checked 18 Dec 2026", serif(20), MUTED)
    return save(c, 11, "halal-veg")


# ───────────────────────────────────────────── 13 · pick your city (verdict)
def s12():
    c = new_slide()
    d = ImageDraw.Draw(c)
    header(d, page=f"13 / {TOTAL}")
    label(d, 150, "Pick your city")
    draw_text(d, (84, 188), "Three ways to", serif(66, 500), INK)
    draw_text(d, (84, 262), "spend the night.", serif(66, 500), INK)
    rule(d, 84, W - 84, 372)
    rows = [
        ("If you have $1,000 and one night", "Bangkok.", "$1,021 — bed included, $21 over."),
        ("If you want the icon", "Dubai at 1.6\u00d7.", "$597 with no bed; the room starts at $1,600."),
        ("If you are not booking yet", "Save it.", "Every figure sourced, dated, and on the slides."),
    ]
    y = 420
    for head, big, sub in rows:
        draw_text(d, (84, y), head.upper(), serif(19, 600), MUTED, tracking=4)
        draw_text(d, (84, y + 34), big, serif(56, 500), ACCENT)
        draw_text(d, (84, y + 104), sub, serif(26), SOFT)
        y += 196
        rule(d, 84, W - 84, y - 30, HAIR_LIGHT)
    para(d, (84, y + 6), "City vs City \u00b7 01 \u2014 next: Tokyo vs Bangkok.", serif(26, 600), W - 168, INK, 1.3)
    para(d, (84, y + 56), "Illustrations, not a trip we took. No room was booked and nothing here is a quote "
                          "for a named night.", serif(22), W - 168, MUTED, 1.3)
    return save(c, 13, "verdict")


if __name__ == "__main__":
    # v4.1 order (Muse, 06:04 KST): close moved after halal/veg, so the verdict is the only ending.
    paths = [f() for f in (s01, s02, s03, s04, s05, s06, s07, s08, s09, s_fx, s11, s_close, s12)]
    for p in paths:
        print(os.path.getsize(p) // 1024, "KB", os.path.basename(p))
