#!/usr/bin/env python3
"""Cavin · Post 01 — Jazz Kissa Eagle, Yotsuya, Tokyo
10-slide editorial magazine spotlight, 1080×1350 (4:5), #FFFFFF ground.

Every fact and price lives in this file; the research notes and source URLs are in
research/post-01-jazz-kissa-eagle-2026-12-18.md (all checked 2026-12-18 KST).
Illustrations are original line art plates (no photographs, no logos, no people).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
TOTAL = 10
M = 84
CONTENT = W - 2 * M
HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "..", "art")
OUT = HERE

PAPER = (255, 255, 255)
INK = (10, 10, 10)
SOFT = (48, 46, 44)
MUTED = (108, 104, 99)
ACCENT = (122, 50, 38)
HAIR = (208, 204, 198)
HAIR_LIGHT = (229, 226, 221)
WHITE = (255, 255, 255)

SERIF = os.path.join(HERE, "fonts", "EBGaramond.ttf")
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_IT = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"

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


def para(d, xy, text, font, maxw, fill=SOFT, leading=1.36, tracking=0, max_lines=None):
    x, y = xy
    lh = font.size * leading
    lines = wrap(text, font, maxw, tracking)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw_text(d, (x, y), line, font, fill, tracking)
        y += lh
    return y


def rule(d, x0, x1, y, fill=HAIR, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(d, y, text, color=ACCENT, x=M):
    draw_text(d, (x, y), text.upper(), sans(15, bold=True), color, tracking=2.6)


def header(d, right="POST 01 · JAZZ KISSA EAGLE"):
    draw_text(d, (M, 55), "CAVIN", serif(25, "Bold"), INK, tracking=7)
    draw_text(d, (W - M, 64), right.upper(), sans(13, bold=True), MUTED, tracking=1.5, anchor="ra")
    rule(d, M, W - M, 104)


def footer(d, page, source=""):
    rule(d, M, W - M, 1246)
    if source:
        # shrink slightly if a long source line would collide with the page number
        size = 13
        f = sans(size)
        while tw(source, f) > 820 and size > 10:
            size -= 1
            f = sans(size)
        draw_text(d, (M, 1264), source, f, MUTED)
    draw_text(d, (W - M, 1263), f"{page:02d} / {TOTAL:02d}", sans(13, bold=True), MUTED, tracking=1.2, anchor="ra")


def base(right="POST 01 · JAZZ KISSA EAGLE"):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    header(d, right)
    return im, d


def plate(im, d, path, box, border=True):
    """Place an illustration as an inserted sheet: contain within box, pure white paper, 1 px hairline frame."""
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=WHITE)
    src = Image.open(path).convert("RGB")
    scale = min(w / src.width, h / src.height)
    nw, nh = max(1, int(src.width * scale)), max(1, int(src.height * scale))
    src = src.resize((nw, nh), Image.LANCZOS)
    px, py = x + (w - nw) // 2, y + (h - nh) // 2
    im.paste(src, (px, py))
    if border:
        d.rectangle([x, y, x + w - 1, y + h - 1], outline=HAIR, width=1)


def slide_01():
    im, d = base("TOKYO · YOTSUYA · 1967")
    kicker(d, 150, "A listening room · Tokyo")
    draw_text(d, (M - 4, 186), "Jazz Kissa", serif(112, "Medium"), INK, tracking=-1.5)
    draw_text(d, (M - 4, 294), "Eagle", serif(178, "Medium"), INK, tracking=-2)
    rule(d, M, 560, 524)
    para(d, (M, 550), "A basement in Yotsuya, forty-five seats, and a room built to listen.",
         serif(31, "Medium"), 450, SOFT, 1.28)
    plate(im, d, os.path.join(ART, "01-stairway.png"), (594, 160, 402, 718))
    draw_text(d, (790, 896), "The stair on Shinjuku-dori · illustration", sans(12, italic=True), MUTED, anchor="ma")

    rule(d, M, W - M, 960)
    kicker(d, 988, "The quiet hours")
    draw_text(d, (M, 1016), "Coffee ¥750. Silence until six.", serif(50, "Medium"), INK, tracking=-0.5)
    para(d, (M, 1092),
         "Since 1967, one Yotsuya basement has asked the same thing of every guest: order a cup, take a seat, and let the record finish.",
         serif(23), 830, SOFT, 1.36)
    footer(d, 1, "CAVIN · Notes on the good life. · sources and prices checked 18 Dec 2026")
    im.save(os.path.join(OUT, "01-cover.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_02():
    im, d = base()
    kicker(d, 144, "02 · The address")
    draw_text(d, (M, 178), "Down a staircase,", serif(84, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "under the noise.", serif(84, "Medium"), INK, tracking=-1.2)
    para(d, (M, 386),
         "One minute from Yotsuya Station, a doorway on Shinjuku-dori opens onto a stairway going down. At the bottom is a low, wood-lined room that has kept one ritual since 1967: you order a coffee, you take a seat, and you listen.",
         serif(29), 850, SOFT, 1.36)

    rule(d, M, W - M, 590)
    cols = [
        (M, "1967", "A student opens a jazz kissa", "Masahiro Goto, then at Keio University, opens Eagle with 200 records bought on credit and 200 borrowed from a friend."),
        (390, "1972", "The room moves to Yotsuya", "The shop takes its present basement on Shinjuku-dori. Sarai later notes that little here has changed except the audio set."),
        (696, "45", "Seats in the room", "A basement of light wood, one minute from the JR and subway platforms at Yotsuya."),
    ]
    for x, big, title, body in cols:
        draw_text(d, (x, 620), big, serif(74, "Medium"), INK, tracking=-1)
        draw_text(d, (x, 708), title.upper(), sans(13, bold=True), ACCENT, tracking=1.5)
        para(d, (x, 738), body, serif(21), 252 if x < 600 else 282, SOFT, 1.34, max_lines=6)

    rule(d, M, W - M, 968, HAIR_LIGHT)
    kicker(d, 998, "Find it")
    draw_text(d, (M, 1027), "Horinaka Building B1F · 1-8-6 Yotsuya", serif(35, "Medium"), INK)
    draw_text(d, (M, 1074), "Shinjuku-ku, Tokyo 160-0004 · 03-3357-9857", serif(27), SOFT)
    para(d, (M, 1124),
         "The shop's own page gives the address as Yotsuya 1-8; the full block and building number are from Audio-Technica's 2022 interview and DEEPTOKYO's 2025 guide.",
         sans(15), 840, MUTED, 1.35, max_lines=2)
    footer(d, 2, "Sources: jazz-eagle.com · Audio-Technica (2022) · Sarai (2017, 2023) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "02-address.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_03():
    im, d = base()
    kicker(d, 144, "03 · The sound")
    draw_text(d, (M, 178), "The room is", serif(78, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 254), "the instrument.", serif(78, "Medium"), INK, tracking=-1.2)
    para(d, (M, 384),
         "A pair of JBL 4344 Mark II studio monitors stands at the end of the room. Behind them: an Accuphase preamp, a Mark Levinson power amplifier, a Yamaha GT-2000 turntable, a Denon cartridge.",
         serif(24), 450, SOFT, 1.38)
    para(d, (M, 588),
         "The shop tunes the system so that a Blue Note record and an ECM album share one room without bias — and so that a CD does not sound like a different building. Close listening reveals the detail; casual listening never tires the ear.",
         serif(22), 450, SOFT, 1.38)
    para(d, (M, 772),
         "The walls are deliberately not parallel, and the floor steps down, breaking up flutter echo. Even the architecture is part of the tuning.",
         serif(22), 450, SOFT, 1.38)

    plate(im, d, os.path.join(ART, "03-studio-monitor.png"), (590, 150, 406, 566))
    draw_text(d, (793, 729), "JBL 4344 Mark II · illustration", sans(12, italic=True), MUTED, anchor="ma")

    rule(d, M, W - M, 874)
    equipment = [
        ("SPEAKERS", "JBL 4344 Mark II"),
        ("PREAMPLIFIER", "Accuphase C-280V"),
        ("POWER AMPLIFIER", "Mark Levinson 23.5L"),
        ("CD PLAYER", "Accuphase DP-570"),
        ("TURNTABLE", "Yamaha GT-2000"),
        ("CARTRIDGE", "Denon DL-103R"),
    ]
    colw = 438
    for i, (label, value) in enumerate(equipment):
        col, row = divmod(i, 3)
        x = M + col * (colw + 36)
        y = 895 + row * 106
        rule(d, x, x + colw, y, HAIR_LIGHT)
        draw_text(d, (x, y + 12), label, sans(12, bold=True), MUTED, tracking=1.8)
        draw_text(d, (x, y + 34), value, serif(27, "Medium"), INK)
    footer(d, 3, "Sources: jazz-eagle.com/audio.html · Audio-Technica (2022) · DEEPTOKYO (2025) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "03-the-room.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_04():
    im, d = base()
    kicker(d, 144, "04 · The collection")
    draw_text(d, (M, 178), "Four thousand records.", serif(79, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 254), "One sequence.", serif(79, "Medium"), INK, tracking=-1.2)
    para(d, (M, 360),
         "Nothing here is left to shuffle. Goto builds each program in two-hour arcs, pulling from roughly 4,000 LPs and 7,000 CDs, with a beginning, a middle and a finish.",
         serif(24), 670, SOFT, 1.34)

    # wide listening-room plate
    plate(im, d, os.path.join(ART, "02-listening-room.png"), (M, 480, 912, 380))
    draw_text(d, (W - M, 868), "The listening room · illustration", sans(12, italic=True), MUTED, anchor="ra")

    nums = [
        (M, "4,000", "vinyl records"),
        (392, "7,000", "compact discs"),
        (704, "~1,000", "two-hour set lists"),
    ]
    rule(d, M, W - M, 910)
    for x, big, label in nums:
        draw_text(d, (x, 928), big, serif(65, "Medium"), INK, tracking=-1)
        draw_text(d, (x, 1008), label.upper(), sans(12, bold=True), MUTED, tracking=1.5)
    para(d, (M, 1054),
         "Audio-Technica counted 954 sequences in 2022; by 2025 DEEPTOKYO found a notebook holding more than 1,000. The current program is displayed in the room, so you can see exactly what is playing.",
         serif(21), 900, SOFT, 1.34, max_lines=3)
    footer(d, 4, "Sources: Audio-Technica (2022) · DEEPTOKYO (2025) · Sarai (2023) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "04-the-sequence.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_05():
    im, d = base()
    kicker(d, 144, "05 · The house rule")
    draw_text(d, (M, 178), "Until six,", serif(92, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 264), "the room listens.", serif(92, "Medium"), INK, tracking=-1.2)
    para(d, (M, 398),
         "One line divides the day. Before 18:00, the room is for the record and nothing else. At 18:00, the same room becomes a jazz bar.",
         serif(26), 820, SOFT, 1.36)

    # two-column rule blocks
    rule(d, M, W - M, 522)
    # left: quiet hours
    draw_text(d, (M, 548), "11:30–18:00", serif(56, "Medium"), INK, tracking=-1)
    draw_text(d, (M, 616), "THE QUIET HOURS", sans(13, bold=True), ACCENT, tracking=1.8)
    para(d, (M, 650), "No conversation. No earphones. Just the record.", serif(32, "Medium"), 390, INK, 1.26, max_lines=3)
    para(d, (M, 778), "The shop asks guests to listen quietly, with earphones away, so the room can do what it was built for.",
         serif(20), 404, SOFT, 1.34, max_lines=4)

    # right: bar
    draw_text(d, (574, 548), "18:00–23:20", serif(56, "Medium"), INK, tracking=-1)
    draw_text(d, (574, 616), "THE JAZZ BAR", sans(13, bold=True), ACCENT, tracking=1.8)
    para(d, (574, 650), "Conversation welcome. A beer, a whisky, a glass of wine.", serif(32, "Medium"), 420, INK, 1.26, max_lines=3)
    para(d, (574, 778), "The music keeps playing. No bar-time charge is added, as the menu states; the drink is the price of the seat.",
         serif(20), 420, SOFT, 1.34, max_lines=5)

    # bottom practical strip
    rule(d, M, W - M, 958, HAIR_LIGHT)
    facts = [
        (M, "SATURDAY", "Doors open at 12:00"),
        (388, "CLOSED", "Sundays & public holidays"),
        (684, "THE EAGLE LECTURES", "Guests from the music world — dates vary"),
    ]
    for x, label, val in facts:
        draw_text(d, (x, 984), label, sans(12, bold=True), MUTED, tracking=1.6)
        para(d, (x, 1010), val, serif(22), 258 if x < 600 else 300, SOFT, 1.28, max_lines=2)
    para(d, (M, 1104),
         "The shop's own page sets the rule and the hours. It describes the lecture series as a weekend event; Sarai reported near-weekly gatherings in 2017 and roughly monthly ones in 2023, so check the diary before making a trip.",
         sans(15), 880, MUTED, 1.35, max_lines=3)
    footer(d, 5, "Sources: jazz-eagle.com · Sarai (2017, 2023) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "05-until-six.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_06():
    im, d = base()
    kicker(d, 144, "06 · The table")
    draw_text(d, (M, 178), "The order of", serif(82, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "an afternoon.", serif(82, "Medium"), INK, tracking=-1.2)
    para(d, (M, 372),
         "Eagle's coffee is made by drip-brewing beans meant for espresso — a house method the menu calls special. The cheesecake is house-made and has its own following. The list is short and unpretentious: pasta, chilli beans, quiche, a glass of wine when the bar opens.",
         serif(23), 430, SOFT, 1.36)
    para(d, (M, 592),
         "No cover charge. No clock at the table. Order a cup, and the afternoon begins.",
         serif(25, "Medium"), 430, INK, 1.32, max_lines=2)

    plate(im, d, os.path.join(ART, "04-coffee-and-vinyl.png"), (552, 154, 444, 382))
    draw_text(d, (774, 546), "Coffee and a record sleeve · illustration", sans(12, italic=True), MUTED, anchor="ma")

    rows = [
        ("¥750", "The coffee", "Espresso beans, drip-brewed. The cup that starts the afternoon."),
        ("¥300", "The refill", "Second cup onward. The quiet bargain of the house."),
        ("¥950", "The cheesecake set", "House-made cheesecake with coffee — the shop's best-known order."),
    ]
    rule(d, M, W - M, 686)
    for i, (price, title, desc) in enumerate(rows):
        y = 708 + i * 150
        draw_text(d, (M, y), price, serif(64, "Medium"), INK, tracking=-1)
        draw_text(d, (300, y + 8), title, serif(29, "Medium"), INK)
        para(d, (300, y + 52), desc, serif(21), 540, SOFT, 1.33, max_lines=2)
        rule(d, M, W - M, y + 126, HAIR_LIGHT)
    footer(d, 6, "Sources: jazz-eagle.com/menu.html · Sarai (2023) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "06-the-coffee.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_07():
    im, d = base()
    kicker(d, 144, "07 · What it actually costs")
    draw_text(d, (M, 180), "What it actually costs.", serif(72, "Medium"), INK, tracking=-1.2)
    para(d, (M, 270),
         "Every price below is the shop's own, tax included. The yen figure is the price; the dollar figure is our conversion at the ECB reference rate fixed 17 December 2026: USD 1 = ¥161.19.",
         serif(21), 880, SOFT, 1.34, max_lines=2)

    rule(d, M, W - M, 356)
    draw_text(d, (M - 4, 378), "¥750", serif(146, "Medium"), INK, tracking=-3)
    draw_text(d, (510, 430), "≈ $4.65", serif(52, "Medium"), ACCENT)
    draw_text(d, (516, 498), "ONE COFFEE · TAX INCLUDED", sans(13, bold=True), MUTED, tracking=1.6)
    draw_text(d, (516, 530), "Refills after that are ¥300.", serif(22), SOFT)

    rows = [
        ("Refill · second cup onward", "¥300", "≈ $1.86"),
        ("Cheesecake + coffee set", "¥950", "≈ $5.89"),
        ("Lunch pasta set · until 14:30, Sat 14:00", "from ¥980", "≈ $6.08"),
        ("Happy hour set · 17:00–19:00", "¥880", "≈ $5.46"),
        ("Beer, whisky or cocktail", "from ¥850", "≈ $5.27"),
        ("Bar-time charge", "none", "¥0"),
    ]
    rule(d, M, W - M, 598)
    for i, (label, yen, usd) in enumerate(rows):
        y = 614 + i * 82
        draw_text(d, (M, y + 8), label, serif(25), SOFT)
        draw_text(d, (704, y + 6), yen, serif(29, "Medium"), INK, anchor="ra")
        draw_text(d, (W - M, y + 7), usd, serif(29, "Medium"), INK if usd != "¥0" else ACCENT, anchor="ra")
        rule(d, M, W - M, y + 62, HAIR_LIGHT)
    para(d, (M, 1140),
         "The menu also lists bottled wine from ¥2,600 and bottled whisky from ¥5,000, with a ¥750 bottle charge. No bar-time charge, as printed on the menu.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 7, "Sources: jazz-eagle.com/menu.html · ECB reference rate 17 Dec 2026 · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "07-what-it-costs.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_08():
    im, d = base()
    kicker(d, 144, "08 · The afternoon, itemised")
    draw_text(d, (M, 180), "Two cups, one slice,", serif(78, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "no clock.", serif(78, "Medium"), INK, tracking=-1.2)

    rule(d, M, W - M, 392)
    draw_text(d, (M - 4, 416), "¥1,250", serif(142, "Medium"), INK, tracking=-3)
    draw_text(d, (560, 466), "≈ $7.75", serif(52, "Medium"), ACCENT)
    draw_text(d, (566, 534), "THE CLASSIC AFTERNOON · TAX INCLUDED", sans(13, bold=True), MUTED, tracking=1.5)

    items = [
        ("Cheesecake + coffee set", "¥950"),
        ("One refill", "¥300"),
        ("Music, silence, a seat", "¥0"),
    ]
    y = 672
    for label, val in items:
        draw_text(d, (M, y), label, serif(31), SOFT)
        draw_text(d, (W - M, y), val, serif(33, "Medium"), INK, anchor="ra")
        rule(d, M, W - M, y + 52, HAIR_LIGHT)
        y += 86
    draw_text(d, (M, y + 8), "Total", serif(36, "Medium"), INK)
    draw_text(d, (W - M, y + 2), "¥1,250  ·  ≈ $7.75", serif(38, "Medium"), INK, anchor="ra")
    rule(d, M, W - M, y + 70, INK, width=2)

    para(d, (M, 1030),
         "The shop says guests may stay as long as they like. No cover, no bar-time charge — just the price of what you order. Order the second cup when the first set ends; another two-hour sequence is already in the room.",
         serif(24), 850, SOFT, 1.36)
    footer(d, 8, "Sources: jazz-eagle.com/menu.html · Audio-Technica (2022) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "08-the-afternoon.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_09():
    im, d = base()
    kicker(d, 144, "09 · If you go")
    draw_text(d, (M, 180), "Hours, address,", serif(80, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "house rules.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 372),
         "It is a small room with a long memory. Go with time to spare, bring a little quiet, and do not plan the next stop too tightly.",
         serif(25), 800, SOFT, 1.34)

    rule(d, M, W - M, 478)
    # column 1 — address
    x1 = M
    draw_text(d, (x1, 502), "ADDRESS", sans(12, bold=True), ACCENT, tracking=1.8)
    draw_text(d, (x1, 534), "Horinaka Building B1F", serif(24, "Medium"), INK)
    draw_text(d, (x1, 568), "1-8-6 Yotsuya,", serif(24, "Medium"), INK)
    draw_text(d, (x1, 602), "Shinjuku-ku,", serif(24, "Medium"), INK)
    draw_text(d, (x1, 636), "Tokyo 160-0004", serif(24, "Medium"), INK)
    draw_text(d, (x1, 692), "03-3357-9857", serif(25), SOFT)
    para(d, (x1, 748), "One minute from Yotsuya Station — JR Chuo, Tokyo Metro Marunouchi and Namboku lines.",
         serif(20), 270, SOFT, 1.34, max_lines=4)

    # column 2 — hours
    x2 = 388
    draw_text(d, (x2, 502), "HOURS", sans(12, bold=True), ACCENT, tracking=1.8)
    hours = [("Monday–Friday", "11:30–23:20"), ("Saturday", "12:00–23:20"), ("Sunday & holidays", "Closed")]
    yy = 536
    for label, val in hours:
        draw_text(d, (x2, yy), label, serif(23), SOFT)
        draw_text(d, (x2 + 268, yy), val, serif(23, "Medium"), INK, anchor="ra")
        rule(d, x2, x2 + 268, yy + 40, HAIR_LIGHT)
        yy += 64
    para(d, (x2, 752), "Quiet listening daily until 18:00; bar service after. Check the shop's page before a holiday.",
         serif(20), 270, SOFT, 1.34, max_lines=4)

    # column 3 — house rules
    x3 = 704
    draw_text(d, (x3, 502), "HOUSE RULES", sans(12, bold=True), ACCENT, tracking=1.8)
    rules = [
        "No conversation before 18:00.",
        "No earphones inside.",
        "Order a drink; there is no bar-time charge.",
        "Weekend lectures happen, but dates vary — check the diary.",
        "DEEPTOKYO's 2025 listing says cash only; carry yen.",
    ]
    yy = 538
    for i, r in enumerate(rules):
        draw_text(d, (x3, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x3 + 34, yy - 2), r, serif(20), 224, SOFT, 1.32, max_lines=3)
        yy += 12
    para(d, (M, 1088),
         "Hours and rules are as published by the shop on 18 Dec 2026. Small rooms change; confirm before you travel. Nothing here is a booking.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 9, "Sources: jazz-eagle.com · Audio-Technica (2022) · DEEPTOKYO (2025) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "09-if-you-go.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_10():
    im, d = base()
    kicker(d, 144, "10 · The last page")
    draw_text(d, (M - 2, 214), "The city", serif(120, "Medium"), INK, tracking=-2)
    draw_text(d, (M - 2, 322), "can wait.", serif(120, "Medium"), INK, tracking=-2)
    rule(d, M, 640, 486)
    para(d, (M, 520),
         "Eagle is not a café with jazz playing in the background. It is a room built around a record collection, where the coffee costs ¥750 and the silence is part of the order.",
         serif(33, "Medium"), 790, INK, 1.34)
    para(d, (M, 700),
         "Go before six. Take the stairs. Say nothing. Let the set finish.",
         serif(31), 760, ACCENT, 1.34)

    # closing card
    rule(d, M, W - M, 890, HAIR)
    draw_text(d, (M, 924), "SAVE THIS FOR YOUR NEXT TOKYO AFTERNOON.", sans(13, bold=True), MUTED, tracking=1.8)
    draw_text(d, (M, 962), "Jazz Kissa Eagle", serif(56, "Medium"), INK, tracking=-0.5)
    draw_text(d, (M, 1030), "Notes on the good life.", serif(30), SOFT)
    draw_text(d, (M, 1114), "POST 01 · TOKYO — JAZZ KISSA EAGLE", sans(12, bold=True), MUTED, tracking=1.5)
    draw_text(d, (M, 1146), "NEXT · POST 02 — HOSHINOYA TOKYO", sans(12, bold=True), MUTED, tracking=1.5)
    footer(d, 10, "Illustrations, not photographs. No visit implied. · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "10-the-last-page.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def main():
    for fn in (slide_01, slide_02, slide_03, slide_04, slide_05, slide_06, slide_07, slide_08, slide_09, slide_10):
        fn()
    print("rendered", TOTAL, "slides to", OUT)


if __name__ == "__main__":
    main()
