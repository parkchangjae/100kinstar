#!/usr/bin/env python3
"""Cavin · Post 02 — HOSHINOYA Tokyo, Otemachi
11-slide editorial magazine spotlight, 1080×1350 (4:5), #FFFFFF ground.

Every fact and price lives in this file; the research notes and source URLs are in
research/post-02-hoshinoya-tokyo-2026-12-18.md (all checked 2026-12-18 KST).
Illustrations are original line-art plates (no photographs, no logos, no people).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
TOTAL = 11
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


def header(d, right="POST 02 · HOSHINOYA TOKYO"):
    draw_text(d, (M, 55), "CAVIN", serif(25, "Bold"), INK, tracking=7)
    draw_text(d, (W - M, 64), right.upper(), sans(13, bold=True), MUTED, tracking=1.5, anchor="ra")
    rule(d, M, W - M, 104)


def footer(d, page, source=""):
    rule(d, M, W - M, 1246)
    if source:
        size = 13
        f = sans(size)
        while tw(source, f) > 820 and size > 10:
            size -= 1
            f = sans(size)
        draw_text(d, (M, 1264), source, f, MUTED)
    draw_text(d, (W - M, 1263), f"{page:02d} / {TOTAL:02d}", sans(13, bold=True), MUTED, tracking=1.2, anchor="ra")


def base(right="POST 02 · HOSHINOYA TOKYO"):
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
    im, d = base("TOKYO · OTEMACHI · 2016")
    kicker(d, 150, "An urban ryokan · Tokyo")
    draw_text(d, (M - 4, 186), "Hoshinoya", serif(96, "Medium"), INK, tracking=-1.5)
    draw_text(d, (M - 4, 278), "Tokyo", serif(176, "Medium"), INK, tracking=-2)
    rule(d, M, 560, 500)
    para(d, (M, 526), "Seventeen floors above Otemachi, a ryokan stacked like a lacquer box.",
         serif(30, "Medium"), 445, SOFT, 1.28)
    plate(im, d, os.path.join(ART, "01-tower.png"), (594, 160, 402, 718))
    draw_text(d, (795, 896), "The tower in Otemachi · illustration", sans(12, italic=True), MUTED, anchor="ma")

    rule(d, M, W - M, 960)
    kicker(d, 988, "The house rule")
    draw_text(d, (M, 1016), "Shoes off. Tatami all the way up.", serif(48, "Medium"), INK, tracking=-0.5)
    para(d, (M, 1088),
         "Opened in 2016 in front of where Edo Castle's Otemon gate once stood, Hoshinoya Tokyo folds fourteen small ryokans into one tower: 84 rooms, one hot spring on the 17th floor, and a shared lounge on every floor.",
         serif(22), 850, SOFT, 1.36)
    footer(d, 1, "CAVIN · Notes on the good life. · sources and prices checked 18 Dec 2026")
    im.save(os.path.join(OUT, "01-cover.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_02():
    im, d = base()
    kicker(d, 144, "02 · The address")
    draw_text(d, (M, 178), "Otemachi, where", serif(80, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "the castle gate was.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 372),
         "Hoshinoya Tokyo stands in Otemachi, the financial district named for Edo Castle's former main gate, Otemon. The hotel opened on 20 July 2016 as the fifth HOSHINOYA property: a tower of 17 floors above ground and two below, ten minutes on foot from Tokyo Station's Marunouchi North Exit.",
         serif(25), 880, SOFT, 1.36)

    rule(d, M, W - M, 594)
    cols = [
        (M, "2016", "Opened in Otemachi", "Opened 20 July 2016 as the fifth HOSHINOYA. Designed by Rie Azuma around an Edo-komon lattice."),
        (390, "17", "Floors above ground", "Plus two basement floors. The hotel stands in front of where Edo Castle's Otemon gate once was."),
        (696, "84", "Rooms · 14 floors", "Six rooms on each guest floor, around one shared OCHANOMA lounge."),
    ]
    for x, big, title, body in cols:
        draw_text(d, (x, 624), big, serif(74, "Medium"), INK, tracking=-1)
        draw_text(d, (x, 712), title.upper(), sans(13, bold=True), ACCENT, tracking=1.5)
        para(d, (x, 742), body, serif(21), 252 if x < 600 else 282, SOFT, 1.34, max_lines=6)

    rule(d, M, W - M, 968, HAIR_LIGHT)
    kicker(d, 998, "Find it")
    draw_text(d, (M, 1027), "1-9-1 Otemachi, Chiyoda-ku", serif(37, "Medium"), INK)
    draw_text(d, (M, 1076), "Tokyo 100-0004 · +81-50-3134-8096", serif(27), SOFT)
    para(d, (M, 1126),
         "Ten-minute walk from the Marunouchi North Exit of Tokyo Station. Reservations line 9:30 AM–6:00 PM; night line +81-3-6214-5151, 6:00 PM–9:30 AM.",
         sans(15), 840, MUTED, 1.35, max_lines=2)
    footer(d, 2, "Sources: HOSHINOYA Tokyo official site · Hoshino Resorts Press Center (4 Jul 2023) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "02-address.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_03():
    im, d = base()
    kicker(d, 144, "03 · The tower")
    draw_text(d, (M, 178), "Shoes off at", serif(80, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "the entrance.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 384),
         "A ryokan begins with a small ritual: leave your shoes at the door. At Hoshinoya Tokyo there are no slippers — only tatami from the entrance to the elevator, along every corridor and into the room.",
         serif(23), 450, SOFT, 1.38)
    para(d, (M, 572),
         "The building is Rie Azuma's \u201cTower of Ryokan\u201d: fourteen guest floors, six rooms to a floor, each a self-contained small inn wrapped around its own shared lounge. Outside, an Edo-komon lattice veils the tower like a tiered lacquer box.",
         serif(23), 450, SOFT, 1.38)

    plate(im, d, os.path.join(ART, "06-tatami-corridor.png"), (590, 150, 406, 566))
    draw_text(d, (793, 729), "The tatami corridor and shoe cabinet · illustration", sans(12, italic=True), MUTED, anchor="ma")

    rule(d, M, W - M, 874)
    kicker(d, 898, "The rituals built in")
    facts = [
        ("SHOES", "Left at the door in a bamboo and chestnut cabinet."),
        ("NO SLIPPERS", "Feet meet the tatami all the way up — entrance, lift, corridor, room."),
        ("LOUNGEWEAR", "A kimono-style robe by Jotaro Saito, for indoors or a walk outside."),
        ("THE LATTICE", "Edo-komon over every window: plain from afar, fine up close."),
    ]
    colw = 210
    for i, (label, body) in enumerate(facts):
        x = M + i * 232
        rule(d, x, x + colw, 936, HAIR_LIGHT)
        draw_text(d, (x, 952), label, sans(12, bold=True), ACCENT, tracking=1.4)
        para(d, (x, 982), body, serif(20), colw, SOFT, 1.32, max_lines=5)

    para(d, (M, 1150),
         "The lobby sits behind a small garden and a cypress door; the building's corners curve like stacked lacquered boxes.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 3, "Sources: HOSHINOYA Tokyo official (stories 2 & 5; site) · Press Center (4 Jul 2023) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "03-the-tower.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_04():
    im, d = base()
    kicker(d, 144, "04 · The room")
    draw_text(d, (M, 178), "A room that asks", serif(76, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 254), "you to sit low.", serif(76, "Medium"), INK, tracking=-1.2)
    para(d, (M, 384),
         "There are three room types, all on tatami, with washi screens, bamboo and chestnut furniture and the hotel's own low bedding. Sakura and Yuri are about the same size; the difference is the bed. Kiku, one per floor in the south-facing corner, makes room for a third guest.",
         serif(22), 450, SOFT, 1.38)
    para(d, (M, 610),
         "Every room has a bathtub and a separate shower. The kimono-style room wear by Jotaro Saito is there for dinner, for the lounge, or for a barefoot walk in Otemachi.",
         serif(22), 450, SOFT, 1.38)

    plate(im, d, os.path.join(ART, "02-tatami-room.png"), (590, 150, 406, 314))
    draw_text(d, (793, 474), "Sakura, Deluxe Twin · illustration", sans(12, italic=True), MUTED, anchor="ma")

    rule(d, M, W - M, 784)
    rooms = [
        (M, "Sakura", "DELUXE TWIN", "41–47 m² · 1–2 guests", "Two 205 × 105 cm beds. Low tatami sofa; bathtub and separate shower."),
        (392, "Yuri", "DELUXE KING", "41–49 m² · 1–2 guests", "One 205 × 180 cm king bed. The same room, for couples."),
        (700, "Kiku", "EXECUTIVE TRIPLE", "83 m² · 1–3 guests", "Three beds; one per floor, south-facing corner. Dining table and walk-in closet."),
    ]
    for x, name, typ, size, desc in rooms:
        draw_text(d, (x, 806), name, serif(50, "Medium"), INK, tracking=-0.5)
        draw_text(d, (x, 872), typ, sans(12, bold=True), ACCENT, tracking=1.6)
        draw_text(d, (x, 902), size, serif(23, "Medium"), INK)
        para(d, (x, 940), desc, serif(20), 268 if x < 400 else 276, SOFT, 1.33, max_lines=4)

    para(d, (M, 1084),
         "Sizes and bed dimensions are as listed in the hotel's booking engine; the press sheet rounds Yuri and Sakura to about 45 m² and Kiku to about 80 m². A specific room cannot be chosen, only a room type.",
         sans(15), 880, MUTED, 1.35, max_lines=3)
    footer(d, 4, "Sources: HOSHINOYA Tokyo official site · Press Center (4 Jul 2023) · booking-engine room details · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "04-the-room.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_05():
    im, d = base()
    kicker(d, 144, "05 · The floor")
    draw_text(d, (M, 178), "Six rooms share", serif(78, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 256), "one living room.", serif(78, "Medium"), INK, tracking=-1.2)
    para(d, (M, 372),
         "Each floor's OCHANOMA Lounge is the ryokan's answer to a family living room: open 24 hours, free to guests on that floor, and a few barefoot steps from the door. An Ochanoma-san host looks after each floor — tea in the afternoon, a caffeine-free drink at night, letter paper in the morning.",
         serif(24), 880, SOFT, 1.36)

    plate(im, d, os.path.join(ART, "03-ochanoma.png"), (M, 520, 912, 410))
    draw_text(d, (W - M, 944), "The OCHANOMA Lounge · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 978)
    cols = [
        (M, "24 h", "ALWAYS OPEN", "Complimentary to guests staying on the floor."),
        (312, "3:00–4:30 PM", "SENCHA", "Green tea and a seasonal sweet with the Ochanoma-san."),
        (546, "8:30–10:00 PM", "EVENING", "A seasonal, caffeine-free drink after the bath."),
        (780, "8:00 AM–12:00", "LETTERS", "Write on Edo washi paper and seal it with a fragrant sachet."),
    ]
    for x, big, label, body in cols:
        w = 200 if x < 500 else 210
        draw_text(d, (x, 998), big, serif(30, "Medium"), INK, tracking=-0.5)
        draw_text(d, (x, 1046), label, sans(12, bold=True), ACCENT, tracking=1.5)
        para(d, (x, 1076), body, serif(20), w, SOFT, 1.32, max_lines=4)
    footer(d, 5, "Sources: HOSHINOYA Tokyo official (OCHANOMA Lounge; story 4) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "05-the-floor.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_06():
    im, d = base()
    kicker(d, 144, "06 · The onsen")
    draw_text(d, (M, 178), "The hot spring", serif(80, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "is on the roof.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 384),
         "On the 17th floor, the top of the tower, an indoor bath opens onto an open-air bath fed by the Otemachi Onsen. The water is drawn from 1,500 meters below ground — a strong sodium chloride spring carrying iodine, rich in the minerals of an ancient sea.",
         serif(23), 450, SOFT, 1.38)
    para(d, (M, 610),
         "The open-air bath is walled by lattice; look up and the city's sky is clipped to a patch above your head. The bath runs from 3:00 PM until 11:30 the next morning, so the water is there at dusk, at dawn and after dinner.",
         serif(23), 450, SOFT, 1.38)

    plate(im, d, os.path.join(ART, "04-onsen.png"), (590, 150, 406, 566))
    draw_text(d, (793, 729), "Otemachi Onsen, 17th floor · illustration", sans(12, italic=True), MUTED, anchor="ma")

    rule(d, M, W - M, 866)
    facts = [
        ("SOURCE", "1,500 m below ground"),
        ("WATER", "Strong sodium chloride spring with iodine"),
        ("BATHS", "Indoor and open-air, 17th floor"),
        ("HOURS", "3:00 PM – 11:30 AM next day"),
    ]
    colw = 210
    for i, (label, value) in enumerate(facts):
        x = M + i * 232
        rule(d, x, x + colw, 890, HAIR_LIGHT)
        draw_text(d, (x, 906), label, sans(12, bold=True), MUTED, tracking=1.8)
        para(d, (x, 930), value, serif(23, "Medium"), colw, INK, 1.28, max_lines=3)

    para(d, (M, 1060),
         "Spa treatment on the same floor: from ¥28,050 for 90 minutes, tax and service included. The hotel suggests warming the body in the bath first, then letting the treatment finish the work.",
         serif(21), 880, SOFT, 1.35, max_lines=2)
    para(d, (M, 1136),
         "The water quality is printed by the hotel as a strong sodium chloride spring containing iodine; it describes the slightly dark, viscous water as moisturizing and heat-retaining.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 6, "Sources: HOSHINOYA Tokyo official (Hot Spring & Spa; story 7) · Press Center (4 Jul 2023) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "06-the-onsen.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_07():
    im, d = base()
    kicker(d, 144, "07 · The table")
    draw_text(d, (M, 178), "Dinner in the", serif(80, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "basement.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 384),
         "The main dining room sits on B1, behind walls of layered earth and a stone wall inspired by Edo Castle's moat. Executive Chef Ryosuke Oka's course, Lost Flavors of Japanese Home Recipes, takes dishes that have faded from modern Japanese tables and reworks them with French technique.",
         serif(22), 450, SOFT, 1.38)
    para(d, (M, 616),
         "There are six secluded tatami rooms and four table seats, and guests come down from the bath or the lounge in their room wear. A full vegetarian course is available with three days' notice.",
         serif(22), 450, SOFT, 1.38)

    plate(im, d, os.path.join(ART, "05-breakfast.png"), (590, 150, 406, 314))
    draw_text(d, (793, 474), "Japanese breakfast in lacquerware · illustration", sans(12, italic=True), MUTED, anchor="ma")
    para(d, (596, 520),
         "Book dinner and breakfast by 8:00 PM the day before. Same-day meal cancellations are charged 100%. Only one dinner option may be ordered per party. Vegetarian: full plant-based course, three days' notice. Halal: not confirmed on the hotel's pages — ask the hotel.",
         sans(15), 400, MUTED, 1.38, max_lines=8)

    rule(d, M, W - M, 806)
    meals = [
        (M, "MAIN DINING · FROM 6:00 PM", "Lost Flavors of Japanese Home Recipes", "¥33,880", "≈ $210", "Per person, tax and service included (¥28,000 before tax)."),
        (392, "SUSHI OTOMEN · 8 SEATS", "Edomae and seasonal nigiri", "¥36,300", "≈ $225", "5:30 PM or 8:00 PM. Per person, tax and service included (¥30,000 before tax)."),
        (700, "BREAKFAST · 7:20–9:20 AM", "Japanese or Western", "¥6,050", "≈ $37.5", "Per person, tax and service included (¥5,000 before)."),
    ]
    for x, label, name, yen, usd, note in meals:
        draw_text(d, (x, 830), label, sans(12, bold=True), ACCENT, tracking=1.3)
        para(d, (x, 862), name, serif(27, "Medium"), 272, INK, 1.2, max_lines=2)
        draw_text(d, (x, 944), yen, serif(44, "Medium"), INK, tracking=-1)
        draw_text(d, (x + 272, 958), usd, serif(27, "Medium"), ACCENT, anchor="ra")
        para(d, (x, 1012), note, serif(18), 268, SOFT, 1.3, max_lines=3)

    para(d, (M, 1092),
         "In-room dining runs 6:00 AM to midnight; dinner in the room 5:00–9:00 PM, no reservation. $ conversions at the ECB rate fixed 17 Dec 2026: USD 1 = ¥161.19. The hotel's yen prices are the price; dollars are ours.",
         sans(15), 880, MUTED, 1.35, max_lines=3)
    footer(d, 7, "Sources: HOSHINOYA Tokyo Dining · Press Center (4 Jul 2023) · ECB rate 17 Dec 2026 · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "07-the-table.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_08():
    im, d = base()
    kicker(d, 144, "08 · The rhythm")
    draw_text(d, (M, 178), "The shape of", serif(80, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "a day here.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 372),
         "A ryokan keeps its own clock. Here the hours are set by the lounge, the bath and the kitchen: tea when you arrive, a soak before dinner, a nightcap when you come back up, and one more bath before breakfast.",
         serif(24), 880, SOFT, 1.36)

    rule(d, M, W - M, 492)
    rows = [
        ("3:00 PM", "Check-in", "Leave your shoes at the door and follow the tatami to your floor."),
        ("3:00–4:30", "Sencha in the lounge", "Green tea and a seasonal sweet, complimentary on your floor."),
        ("6:00 PM", "Dinner on B1", "Lost Flavors of Japanese Home Recipes, or the eight-seat Sushi Otemon counter."),
        ("8:30–10:00", "Evening drink", "A caffeine-free seasonal drink in the OCHANOMA Lounge."),
        ("ALL NIGHT", "The 17th-floor onsen", "Open through the night until 11:30 AM; the sky is best before breakfast."),
        ("7:20–9:20", "Breakfast", "Japanese or Western, in the dining room; book by the day before."),
        ("8:00–12:00", "Letters", "Write on Edo washi paper and seal it with a fragrant sachet."),
        ("12:00 PM", "Check-out", "One last look at the lattice; the city is already outside."),
    ]
    y = 518
    for i, (time, title, desc) in enumerate(rows):
        draw_text(d, (M, y), time, serif(27, "Medium"), INK, tracking=-0.5)
        draw_text(d, (346, y - 2), title, serif(26, "Medium"), INK)
        draw_text(d, (346, y + 32), desc, serif(19), SOFT)
        rule(d, M, W - M, y + 66, HAIR_LIGHT)
        y += 84

    para(d, (M, 1196),
         "Hours as published by the hotel on 18 Dec 2026. Meal times need a reservation by the day before; same-day meal cancellations are 100%.",
         sans(14), 880, MUTED, 1.35, max_lines=2)
    footer(d, 8, "Sources: HOSHINOYA Tokyo official (Dining; OCHANOMA Lounge; onsen) · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "08-the-rhythm.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_09():
    im, d = base()
    kicker(d, 144, "09 · What it actually costs")
    draw_text(d, (M, 178), "What it actually costs.", serif(70, "Medium"), INK, tracking=-1.2)
    para(d, (M, 266),
         "Sakura (Deluxe Twin), 41–47 m². One guest, one night, room only. The hotel's booking engine displays USD; the rates below are exactly what it showed on 18 Dec 2026. Consumption tax and service are included; the Tokyo accommodation tax (¥200 per person, per night) is collected at the hotel.",
         serif(20), 880, SOFT, 1.33, max_lines=3)

    rule(d, M, W - M, 360)
    # left date
    draw_text(d, (M, 382), "MON 21 DEC 2026", sans(13, bold=True), ACCENT, tracking=1.6)
    draw_text(d, (M - 4, 402), "$2,125", serif(104, "Medium"), INK, tracking=-2)
    draw_text(d, (M, 538), "Prepaid 15% off · $1,806", serif(24), SOFT)
    # right date
    d.line([(552, 386), (552, 564)], fill=HAIR, width=1)
    draw_text(d, (598, 382), "SUN 17 JAN 2027", sans(13, bold=True), ACCENT, tracking=1.6)
    draw_text(d, (594, 402), "$691", serif(104, "Medium"), INK, tracking=-2)
    draw_text(d, (598, 538), "Prepaid 15% off · $588", serif(24), SOFT)

    rule(d, M, W - M, 594)
    draw_text(d, (M - 2, 608), "3.1×", serif(90, "Medium"), ACCENT, tracking=-2)
    para(d, (334, 622),
         "The same room, 27 nights apart. 21 December costs $1,434 more a night than 17 January — the rate is a date, not a room.",
         serif(24), 570, SOFT, 1.32, max_lines=3)

    rule(d, M, W - M, 746)
    rows = [
        ("Breakfast · Japanese or Western · incl. tax & service", "¥6,050", "≈ $37.5"),
        ("Dinner · Lost Flavors course · incl. tax & service", "¥33,880", "≈ $210"),
        ("Dinner · Sushi Otemon · incl. tax & service", "¥36,300", "≈ $225"),
        ("Spa · 90-minute treatment from · incl. tax & service", "¥28,050", "≈ $174"),
        ("Tokyo accommodation tax · collected at the hotel", "¥200", "≈ $1.24"),
    ]
    for i, (label, yen, usd) in enumerate(rows):
        y = 762 + i * 61
        draw_text(d, (M, y + 8), label, serif(22), SOFT)
        draw_text(d, (702, y + 6), yen, serif(27, "Medium"), INK, anchor="ra")
        draw_text(d, (W - M, y + 7), usd, serif(27, "Medium"), INK, anchor="ra")
        rule(d, M, W - M, y + 52, HAIR_LIGHT)

    para(d, (M, 1088),
         "One night, all in: 17 Jan — room $691 + dinner ¥33,880 + breakfast ¥6,050 ≈ $939, before the ¥200 city tax. On 21 Dec the same night is ≈ $2,373.",
         serif(22, "Medium"), 880, INK, 1.34, max_lines=2)
    footer(d, 9, "Sources: HOSHINOYA Tokyo booking engine (18 Dec 2026) · official dining & spa pages · ECB USD 1 = ¥161.19 (17 Dec 2026)")
    im.save(os.path.join(OUT, "09-what-it-costs.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_10():
    im, d = base()
    kicker(d, 144, "10 · If you go")
    draw_text(d, (M, 178), "Address, hours,", serif(80, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 258), "house rules.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 372),
         "It is a city hotel that behaves like an inn: shoes off, room wear on, and a bath on the top floor. Bring time for the lounge; leave room for breakfast.",
         serif(24), 820, SOFT, 1.34)

    rule(d, M, W - M, 470)
    # column 1 — address
    x1 = M
    draw_text(d, (x1, 494), "ADDRESS", sans(12, bold=True), ACCENT, tracking=1.8)
    draw_text(d, (x1, 526), "1-9-1 Otemachi", serif(24, "Medium"), INK)
    draw_text(d, (x1, 560), "Chiyoda-ku,", serif(24, "Medium"), INK)
    draw_text(d, (x1, 594), "Tokyo 100-0004", serif(24, "Medium"), INK)
    draw_text(d, (x1, 642), "+81-50-3134-8096", serif(25), SOFT)
    para(d, (x1, 690), "+81-3-6214-5151 (night, 6:00 PM–9:30 AM)", serif(19), 268, SOFT, 1.32, max_lines=2)
    para(d, (x1, 764), "10-minute walk from the Marunouchi North Exit of Tokyo Station. Mapcode 677 214*12.", serif(20), 268, SOFT, 1.34, max_lines=4)

    # column 2 — hours
    x2 = 382
    draw_text(d, (x2, 494), "HOURS", sans(12, bold=True), ACCENT, tracking=1.8)
    hours = [
        ("Check-in", "3:00 PM"),
        ("Check-out", "12:00 PM"),
        ("Onsen", "3:00 PM–11:30 AM"),
        ("Breakfast", "7:20–9:20 AM"),
        ("Dinner", "from 6:00 PM"),
        ("Ochanoma", "24 hours"),
    ]
    yy = 528
    for label, val in hours:
        draw_text(d, (x2, yy), label, serif(21), SOFT)
        draw_text(d, (x2 + 286, yy), val, serif(21, "Medium"), INK, anchor="ra")
        rule(d, x2, x2 + 286, yy + 38, HAIR_LIGHT)
        yy += 56
    para(d, (x2, 882), "Sushi Otemon seatings 5:30 PM and 8:00 PM. Spa treatments on the 17th floor.", serif(19), 286, SOFT, 1.32, max_lines=4)

    # column 3 — house rules
    x3 = 700
    draw_text(d, (x3, 494), "HOUSE RULES", sans(12, bold=True), ACCENT, tracking=1.8)
    rules = [
        "Shoes off at the entrance — no slippers are provided.",
        "Kimono-style loungewear by Jotaro Saito is yours to wear, indoors or out.",
        "No pets; the whole property is smoke-free.",
        "Book dinner and breakfast by the day before; the vegetarian course needs three days.",
        "Standard Rate: advance payment, room only — 10% fee 21–4 days before, 100% within 3 days. The prepaid offer is non-refundable.",
    ]
    yy = 530
    for i, r in enumerate(rules):
        draw_text(d, (x3, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x3 + 34, yy - 2), r, serif(19), 260, SOFT, 1.32, max_lines=4)
        yy += 10

    para(d, (M, 1120),
         "Details as published by the hotel on 18 Dec 2026. Rates and hours change; confirm before you travel. Nothing here is a booking.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 10, "Sources: HOSHINOYA Tokyo official site, Contact, Dining & OCHANOMA pages · booking-engine terms · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "10-if-you-go.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def slide_11():
    im, d = base()
    kicker(d, 144, "11 · The last page")
    draw_text(d, (M - 2, 214), "The city", serif(120, "Medium"), INK, tracking=-2)
    draw_text(d, (M - 2, 322), "can wait.", serif(120, "Medium"), INK, tracking=-2)
    rule(d, M, 640, 486)
    para(d, (M, 520),
         "Hoshinoya Tokyo is not a hotel with a ryokan theme. It is a ryokan folded into a tower: tatami underfoot from the door, a shared room on every floor, and a hot spring drawn from 1,500 meters beneath the city.",
         serif(31, "Medium"), 800, INK, 1.34)
    para(d, (M, 710),
         "Take off your shoes. Leave the city at the door. Let the water warm you.",
         serif(30), 770, ACCENT, 1.34)

    rule(d, M, W - M, 890, HAIR)
    draw_text(d, (M, 924), "SAVE THIS FOR YOUR NEXT TOKYO NIGHT.", sans(13, bold=True), MUTED, tracking=1.8)
    draw_text(d, (M, 962), "Hoshinoya Tokyo", serif(56, "Medium"), INK, tracking=-0.5)
    draw_text(d, (M, 1030), "Notes on the good life.", serif(30), SOFT)
    draw_text(d, (M, 1114), "POST 02 · TOKYO — HOSHINOYA", sans(12, bold=True), MUTED, tracking=1.5)
    draw_text(d, (M, 1146), "NEXT · POST 03 — N'EX GREEN CAR", sans(12, bold=True), MUTED, tracking=1.5)
    footer(d, 11, "Illustrations, not photographs. No visit implied. · checked 18 Dec 2026")
    im.save(os.path.join(OUT, "11-the-last-page.jpg"), "JPEG", quality=92, optimize=True, progressive=True)


def main():
    for fn in (slide_01, slide_02, slide_03, slide_04, slide_05, slide_06, slide_07, slide_08, slide_09, slide_10, slide_11):
        fn()
    print("rendered", TOTAL, "slides to", OUT)


if __name__ == "__main__":
    main()
