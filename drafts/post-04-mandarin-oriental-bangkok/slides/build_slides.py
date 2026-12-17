#!/usr/bin/env python3
"""Cavin · Post 04 — MANDARIN ORIENTAL, BANGKOK
11-slide editorial magazine spotlight, 1080×1350 (4:5), #FFFFFF ground.

Every fact and price lives in this file; the research notes and source URLs are in
research/post-04-mandarin-oriental-bangkok-2026-12-18.md (all checked 2026-12-18 KST).
Illustrations are original line-art plates (no photographs, no logos, no people).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
TOTAL = 11
M = 84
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


def header(d, right="BANGKOK · CHAO PHRAYA · 1876"):
    draw_text(d, (M, 55), "CAVIN", serif(25, "Bold"), INK, tracking=7)
    draw_text(d, (W - M, 64), right.upper(), sans(13, bold=True), MUTED, tracking=1.5, anchor="ra")
    rule(d, M, W - M, 104)


def footer(d, page, source=""):
    rule(d, M, W - M, 1246)
    if source:
        size = 13
        f = sans(size)
        while tw(source, f) > 830 and size > 10:
            size -= 1
            f = sans(size)
        draw_text(d, (M, 1264), source, f, MUTED)
    draw_text(d, (W - M, 1263), f"{page:02d} / {TOTAL:02d}", sans(13, bold=True), MUTED, tracking=1.2, anchor="ra")


def base(right="BANGKOK · CHAO PHRAYA · 1876"):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    header(d, right)
    return im, d


def plate(im, d, path, box, border=True):
    """Place an illustration as an inserted sheet: contain within box, white paper, 1 px hairline frame."""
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


def save(im, name):
    im.save(os.path.join(OUT, name), "JPEG", quality=92, optimize=True, progressive=True)


# ---------------------------------------------------------------- 01 cover
def slide_01():
    im, d = base()
    kicker(d, 148, "A hotel on the river · Bangkok · since 1876")
    draw_text(d, (M - 4, 180), "Mandarin", serif(104, "Medium"), INK, tracking=-1.8)
    draw_text(d, (M - 4, 276), "Oriental", serif(168, "Medium"), INK, tracking=-3)
    draw_text(d, (M, 512), "BANGKOK · THE AUTHORS' WING · 150 YEARS IN 2026", sans(14, bold=True), ACCENT, tracking=2.2)
    rule(d, M, W - M, 548)
    para(d, (M, 566),
         "Afternoon tea in a room built in 1876, a teak boat across the Chao Phraya, and a room rate that changes by 51% between two dates five weeks apart.",
         serif(29, "Medium"), 830, SOFT, 1.3, max_lines=3)

    plate(im, d, os.path.join(ART, "01-hotel-facade.png"), (200, 700, 680, 390))
    draw_text(d, (W - M, 1106), "The Oriental, from the river · illustration", sans(12, italic=True), MUTED, anchor="ra")

    para(d, (M, 1114),
         "THB 40,018 on 21 December. THB 26,482.50 on 17 January. Same room, same plan.",
         serif(20), 620, MUTED, 1.3, max_lines=2)
    footer(d, 1, "CAVIN · Notes on the good life. · sources and rates checked 18 Dec 2026")
    save(im, "01-cover.jpg")


# ---------------------------------------------------------------- 02 the hotel
def slide_02():
    im, d = base()
    kicker(d, 144, "02 · The hotel")
    draw_text(d, (M, 178), "One hundred", serif(76, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 254), "and fifty years.", serif(76, "Medium"), INK, tracking=-1.2)
    para(d, (M, 366),
         "The Oriental opened in 1876 as the first luxury hotel in the kingdom of Siam — a rest house for foreign seafarers on the Menam, burnt in 1865, rebuilt by a Danish sailor named H.N. Andersen and designed by the Italian firm Cardu and Rossi.",
         serif(23), 880, SOFT, 1.36)
    para(d, (M, 500),
         "King Chulalongkorn came to inspect it on 17 December 1890 and sent the Crown Prince of Russia the following April. In 1976 Queen Sirikit opened the River Wing; in 2019 it reopened after the largest renovation in the hotel's history.",
         serif(23), 880, SOFT, 1.36)

    rule(d, M, W - M, 640)
    cols = [
        (M, "1876", "OPENED", "The Authors' Wing is that building — the original Oriental Hotel, still in use."),
        (368, "331", "ROOMS", "Sixty of them suites, across the Authors', Garden and River wings."),
        (676, "150", "YEARS", "Marked through 2026 with a fragrance, a celadon capsule, a jewel collection."),
    ]
    for x, big, label, body in cols:
        draw_text(d, (x, 664), big, serif(66, "Medium"), INK, tracking=-1.4)
        draw_text(d, (x, 750), label, sans(12, bold=True), ACCENT, tracking=1.6)
        para(d, (x, 780), body, serif(20), 268, SOFT, 1.32, max_lines=5)

    rule(d, M, W - M, 940, HAIR_LIGHT)
    kicker(d, 964, "What the hotel prints about itself, 2026")
    para(d, (M, 994),
         "Three MICHELIN Keys · No. 10 in The World's 50 Best Hotels 2026 · a Forbes Travel Guide Five-Star award · No. 1 in LA LISTE's World's Best Hotels. The rankings are the hotel's own, with their year attached.",
         serif(22), 880, INK, 1.34, max_lines=3)
    para(d, (M, 1108),
         "Twelve restaurants and bars, eighteen spa treatment rooms, two outdoor pools — on 48 Oriental Avenue, in Bang Rak.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 2, "Sources: Mandarin Oriental Bangkok — About, 150th Anniversary, hotel FAQ · checked 18 Dec 2026")
    save(im, "02-the-hotel.jpg")


# ---------------------------------------------------------------- 03 the authors' wing
def slide_03():
    im, d = base()
    kicker(d, 144, "03 · The Authors' Wing")
    draw_text(d, (M, 178), "The writers' wing.", serif(72, "Medium"), INK, tracking=-1.2)
    para(d, (M, 290),
         "The Authors' Wing is the 1876 building itself, and its ground floor is the Authors' Lounge. The walls carry photographs of the writers who have stayed since the late nineteenth century; four private salons are named for them.",
         serif(23), 880, SOFT, 1.36)
    para(d, (M, 424),
         "Joseph Conrad was a frequent visitor to the bar. Somerset Maugham wrote about his malaria in The Gentleman in the Parlour. Noël Coward said he was fonder of the place than ever. John le Carré wrote The Honourable Schoolboy in a room here.",
         serif(23), 880, SOFT, 1.36)

    rule(d, M, W - M, 590)
    items = [
        ("S.E.A. WRITE AWARD", "Hosted at the hotel every year since 1979 — one of the region's most established literary prizes."),
        ("KHUN ANKANA", "Joined in 1947 and worked here more than sixty years; her study is part of the lounge."),
        ("THE ORIENTAL JOURNEY", "A permanent exhibition of the hotel's memorabilia since 1876, first floor of the Garden Wing."),
    ]
    y = 604
    for label, body in items:
        draw_text(d, (M, y), label, sans(11, bold=True), ACCENT, tracking=1.6)
        y = para(d, (M + 230, y - 3), body, serif(21), 650, SOFT, 1.3, max_lines=3) + 16

    rule(d, M, W - M, 848, HAIR_LIGHT)
    kicker(d, 872, "Why a hotel keeps a library of writers")
    para(d, (M, 902),
         "Because they wrote it into the furniture. The lounge is the one room in Bangkok where the tea is served under framed portraits of the people who drank it — Conrad, Maugham, Coward, Michener, and a wall of laureates from the prize the hotel has hosted for nearly fifty years.",
         serif(24), 880, INK, 1.34, max_lines=4)
    para(d, (M, 1044),
         "The Authors' Lounge, ground floor of the original Oriental Hotel. Wicker furniture, hand-painted fabrics, ceiling fans — the room the hotel calls \"old world charm reminiscent of the early 1900s\".",
         serif(20), 880, MUTED, 1.34, max_lines=3)
    para(d, (M, 1118),
         "History as the hotel tells it in its own afternoon-tea menu (18 pages, read 18 Dec 2026).",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 3, "Sources: The Authors' Lounge Afternoon Tea Menu, 18 pp. (history pp. 2–6) · hotel About page · checked 18 Dec 2026")
    save(im, "03-the-writers-wing.jpg")


# ---------------------------------------------------------------- 04 afternoon tea
def slide_04():
    im, d = base()
    kicker(d, 144, "04 · Afternoon tea")
    draw_text(d, (M, 178), "Tea, at", serif(72, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 250), "four o'clock.", serif(72, "Medium"), INK, tracking=-1.2)
    para(d, (M, 356),
         "Daily from noon to six, in the original building. Finger sandwiches, warm scones, home-made jam, and a tea stand that is, by the hotel's own account, one of the most photographed things in Thailand.",
         serif(21), 452, SOFT, 1.36)
    para(d, (M, 492),
         "Three sets are printed: the Thai set, a vegan set, and — this month — a festive one. Champagne is an extra glass, not a different afternoon.",
         serif(21), 452, SOFT, 1.36)

    plate(im, d, os.path.join(ART, "02-authors-lounge.png"), (588, 150, 406, 300))
    draw_text(d, (W - M, 464), "The Authors' Lounge · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 616)
    hdr = [("SET, THB ++ PER PERSON", M), ("TEA", 600), ("CHAMPAGNE", 800)]
    for label, x in hdr:
        draw_text(d, (x, 636), label, sans(11, bold=True), MUTED, tracking=1.4)
    rows = [
        ("The Oriental Afternoon Tea Set", "1,980", "2,680"),
        ("Vegan Afternoon Tea Set", "1,800", "2,550"),
        ("Festive Season Afternoon Tea Set", "3,200", "3,850"),
    ]
    y = 666
    for name, tea, champ in rows:
        draw_text(d, (M, y + 4), name, serif(23, "Medium"), INK)
        draw_text(d, (640, y + 2), tea, serif(26), SOFT, anchor="ra")
        draw_text(d, (860, y + 2), champ, serif(26), SOFT, anchor="ra")
        rule(d, M, W - M, y + 44, HAIR_LIGHT)
        y += 58

    para(d, (M, 852),
         "The menu's ++ is 10% service and government tax — about 17.7%, or THB 350 on the 1,980 set. The Oriental set is ≈ $68 a person all in; the vegan set ≈ $62.",
         serif(20), 880, SOFT, 1.34, max_lines=3)

    rule(d, M, W - M, 952, HAIR_LIGHT)
    kicker(d, 976, "Vegetarian, vegan, halal")
    para(d, (M, 1006),
         "Vegetarian and vegan: confirmed on the hotel's own pages — a printed Vegan Afternoon Tea Set, and a dining policy that takes vegetarian, vegan and allergen requests with advance notice. Halal: not confirmed on the official page — inquire with the hotel.",
         serif(21), 880, INK, 1.34, max_lines=4)
    para(d, (M, 1112),
         "Smart dress code, children included: no sleeveless shirts for gentlemen, at any hour.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 4, "Sources: The Authors' Lounge page and Afternoon Tea Menu PDF (pp. 7–9) · dining FAQ · checked 18 Dec 2026")
    save(im, "04-afternoon-tea.jpg")


# ---------------------------------------------------------------- 05 the river
def slide_05():
    im, d = base()
    kicker(d, 144, "05 · The river")
    draw_text(d, (M, 178), "The boat is", serif(74, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 252), "the front door.", serif(74, "Medium"), INK, tracking=-1.2)
    para(d, (M, 360),
         "The hotel sits on the east bank at Bang Rak and runs its own boat: complimentary, to ICONSIAM on the far bank, every thirty minutes — a five-minute crossing.",
         serif(21), 452, SOFT, 1.36)
    para(d, (M, 500),
         "A one-way run to Sathorn Pier, where the Skytrain starts, is arranged on request. The Grand Palace and Wat Arun are a short ride upriver; Sala Rim Naam is across the water by the same boat.",
         serif(21), 452, SOFT, 1.36)

    plate(im, d, os.path.join(ART, "03-shuttle-boat.png"), (588, 150, 406, 300))
    draw_text(d, (W - M, 464), "The shuttle boat · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 646)
    rows = [
        ("ICONSIAM", "Every 30 minutes · free · five minutes across"),
        ("SATHORN PIER", "One way, on request — where the Skytrain starts"),
        ("SALA RIM NAAM", "The Thai pavilion, opposite bank, by the hotel's boat"),
        ("SUVARNABHUMI", "Car transfer through the concierge · up to an hour"),
    ]
    y = 670
    for label, body in rows:
        draw_text(d, (M, y), label, sans(11, bold=True), MUTED, tracking=1.5)
        draw_text(d, (300, y - 4), body, serif(22), SOFT)
        rule(d, M, W - M, y + 42, HAIR_LIGHT)
        y += 58

    para(d, (M, 928),
         "The address is 48 Oriental Avenue — Bang Rak, on the river. Everything worth seeing in old Bangkok is either a boat ride or a short walk from the landing.",
         serif(22), 880, INK, 1.34, max_lines=3)

    rule(d, M, W - M, 1040, HAIR_LIGHT)
    kicker(d, 1064, "Why the boat matters")
    para(d, (M, 1094),
         "Bangkok's traffic is where every itinerary loses an hour. The hotel's answer is a wooden boat with a canvas roof, and it costs nothing.",
         serif(21), 880, SOFT, 1.34, max_lines=2)
    para(d, (M, 1168),
         "Boat times and routes as the hotel's FAQ and contact page print them; the airport time is the hotel's \"up to approximately one hour\" by road.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 5, "Sources: Mandarin Oriental Bangkok — hotel FAQ, contact page, Sala Rim Naam page · checked 18 Dec 2026")
    save(im, "05-the-river.jpg")

# ---------------------------------------------------------------- 06 dinner
def slide_06():
    im, d = base()
    kicker(d, 144, "06 · Dinner")
    draw_text(d, (M, 178), "Two tables,", serif(74, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 252), "both banks.", serif(74, "Medium"), INK, tracking=-1.2)
    para(d, (M, 356),
         "One is across the river in a Thai pavilion with a dance floor; the other is in the hotel, French, two Michelin stars deep. The lunch is the bargain of the two.",
         serif(22), 880, SOFT, 1.34, max_lines=2)

    rule(d, M, W - M, 452)
    draw_text(d, (M, 474), "SALA RIM NAAM · ACROSS THE WATER, BY THE HOTEL'S BOAT", sans(12, bold=True), ACCENT, tracking=1.6)
    draw_text(d, (M - 2, 496), "THB 2,800", serif(40, "Medium"), INK, tracking=-1)
    draw_text(d, (M + 236, 508), "four courses", serif(22), SOFT)
    draw_text(d, (M - 2, 544), "THB 3,400", serif(40, "Medium"), INK, tracking=-1)
    draw_text(d, (M + 236, 556), "five courses", serif(22), SOFT)
    para(d, (M, 602),
         "Wednesday to Sunday, dinner from 7pm, Thai classical dance at 7:30 and again at 9:30 — about $97 and $118 all in, a person. A vegetarian menu is printed on the hotel's own page for it.",
         serif(21), 880, SOFT, 1.34, max_lines=3)

    rule(d, M, W - M, 700, HAIR_LIGHT)
    draw_text(d, (M, 722), "ANNE-SOPHIE PIC AT LE NORMANDIE · IN THE HOTEL", sans(12, bold=True), ACCENT, tracking=1.6)
    draw_text(d, (M - 2, 744), "THB 4,500", serif(40, "Medium"), INK, tracking=-1)
    draw_text(d, (M + 236, 756), "business lunch", serif(22), SOFT)
    para(d, (M, 804),
         "Three courses in under an hour and a quarter, Wednesday to Friday — ≈ $156 all in. Dinner Wednesday to Sunday; jacket compulsory for gentlemen, last orders 9pm. Thailand's first French restaurant, opened 1958, now with two MICHELIN stars.",
         serif(21), 880, SOFT, 1.34, max_lines=3)

    rule(d, M, W - M, 916)
    kicker(d, 940, "What to ask before you choose")
    para(d, (M, 970),
         "Neither room serves on Monday or Tuesday. Le Normandie wants dietary requests 48 hours ahead; Sala Rim Naam is a boat ride away, so leave time for the crossing.",
         serif(21), 880, SOFT, 1.34, max_lines=2)

    rule(d, M, W - M, 1054, HAIR_LIGHT)
    para(d, (M, 1076),
         "Vegetarian: confirmed at both — a printed Vegetarian Menu at Sala Rim Naam, advance notice at Le Normandie. Halal: not confirmed on the official page — inquire with the hotel.",
         serif(21), 880, INK, 1.34, max_lines=3)
    para(d, (M, 1162),
         "Prices as printed, subject to 10% service and government tax; the dollar lines are ours at the ECB rate of 17 Dec 2026.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 6, "Sources: Sala Rim Naam page · Anne-Sophie Pic at Le Normandie page · ECB 17 Dec 2026 · checked 18 Dec 2026")
    save(im, "06-dinner.jpg")

# ---------------------------------------------------------------- 07 the room
def slide_07():
    im, d = base()
    kicker(d, 144, "07 · The room")
    draw_text(d, (M, 178), "Forty-three", serif(72, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 250), "square metres.", serif(72, "Medium"), INK, tracking=-1.2)
    para(d, (M, 356),
         "The room this post prices is the Deluxe Premier, the River Wing's entry room, redesigned with the wing in 2019 by Jeffrey Wilkes: teak, Thai silk, artwork from the hotel's own collection.",
         serif(21), 452, SOFT, 1.36)
    para(d, (M, 478),
         "Floor-to-ceiling windows, a sofa at the glass, a bath and a rainforest shower. King or twin, up to three guests, a butler on call around the clock.",
         serif(21), 452, SOFT, 1.32)

    plate(im, d, os.path.join(ART, "04-river-view-room.png"), (588, 150, 406, 300))
    draw_text(d, (W - M, 464), "Deluxe Premier, river view · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 610)
    facts = [
        ("SIZE", "43 sqm", "463 sq ft, river or city view, in the River Wing."),
        ("BED", "King / twin", "Maximum three guests in the room."),
        ("BUTLER", "24 hours", "Butler service printed as an amenity, not an upgrade."),
        ("IN ROOM", "Nespresso", "Bose speaker, HD smart TV, rain shower and bath."),
    ]
    for i, (label, value, body) in enumerate(facts):
        x = M + (i % 2) * 460
        y = 632 + (i // 2) * 128
        draw_text(d, (x, y), label, sans(11, bold=True), ACCENT, tracking=1.6)
        draw_text(d, (x, y + 20), value, serif(36, "Medium"), INK, tracking=-0.6)
        para(d, (x, y + 72), body, serif(19), 410, SOFT, 1.3, max_lines=2)

    rule(d, M, W - M, 896, HAIR_LIGHT)
    para(d, (M, 918),
         "The hotel's accessible rooms are this room type and a Deluxe Suite, both in the River Wing: roll-in shower, shower chair, handrails, adapted toilet, lowered rails, accessible switches.",
         serif(21), 880, INK, 1.34, max_lines=3)
    para(d, (M, 1004),
         "The wing was opened by Queen Sirikit in 1976 and reopened in 2019 after the largest renovation in the hotel's history.",
         serif(21), 880, MUTED, 1.34, max_lines=2)
    para(d, (M, 1090),
         "Room specification from the hotel's Deluxe Premier page and About page, checked 18 Dec 2026.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 7, "Sources: Deluxe Premier Room page · hotel About page (accessibility FAQ) · checked 18 Dec 2026")
    save(im, "07-the-room.jpg")


# ---------------------------------------------------------------- 08 after dark
def slide_08():
    im, d = base()
    kicker(d, 144, "08 · After dark")
    draw_text(d, (M, 178), "The bar that", serif(70, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 248), "never moved.", serif(70, "Medium"), INK, tracking=-1.2)
    para(d, (M, 348),
         "The Bamboo Bar opened in 1947 and calls itself Bangkok's first jazz bar. The 1950s room is still there, with the bamboo, the tall stools and a live band — a vocalist Monday to Thursday from 8pm, until 12:45 on Friday and Saturday, a pianist on Sunday.",
         serif(21), 452, SOFT, 1.36)
    para(d, (M, 500),
         "No reservations: you walk in, or you wait. Under-20s are admitted only before 7:30pm, and after 6:30 the dress is elegant.",
         serif(21), 452, SOFT, 1.36)

    plate(im, d, os.path.join(ART, "05-jazz-bar.png"), (588, 150, 406, 300))
    draw_text(d, (W - M, 464), "The Bamboo Bar · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 604)
    rows = [
        ("THE BAR", "5pm – 1am Sunday to Thursday, 5pm – 2am Friday and Saturday"),
        ("THE BAND", "Live from 8pm; 12:45 on Friday and Saturday; pianist Sunday"),
        ("THE ROOM", "1950s interior, bamboo, a cocktail list built on the classics"),
    ]
    y = 628
    for label, body in rows:
        draw_text(d, (M, y), label, sans(11, bold=True), MUTED, tracking=1.5)
        draw_text(d, (300, y - 4), body, serif(22), SOFT)
        rule(d, M, W - M, y + 42, HAIR_LIGHT)
        y += 58

    kicker(d, 826, "The rest of the evening")
    para(d, (M, 856),
         "Eighteen treatment rooms, two outdoor pools, a Muay Thai studio, a yoga house, tennis courts and a recovery studio with a cold plunge and an infrared sauna — the hotel's wellness list, verbatim.",
         serif(21), 880, SOFT, 1.34, max_lines=3)

    rule(d, M, W - M, 964, HAIR_LIGHT)
    para(d, (M, 986),
         "A jazz bar that has not changed its room in seventy-nine years is the opposite of a rooftop. It is also why the hotel's own anniversary programme still lists it first among the bars.",
         serif(23), 880, INK, 1.34, max_lines=3)
    para(d, (M, 1078),
         "Hours and rules from The Bamboo Bar page and the hotel's wellness list, checked 18 Dec 2026.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 8, "Sources: The Bamboo Bar page · hotel About page (wellness) · checked 18 Dec 2026")
    save(im, "08-after-dark.jpg")


# ---------------------------------------------------------------- 09 what it costs
def slide_09():
    im, d = base()
    kicker(d, 144, "09 · What it actually costs")
    draw_text(d, (M, 178), "What it actually costs.", serif(62, "Medium"), INK, tracking=-1.2)
    para(d, (M, 266),
         "One room — Deluxe Premier, 43 sqm — one guest, one night, read on the hotel's own engine in baht. The rate is per room, not per person. The 17.7% is the hotel's arithmetic: 10% service, then 7% tax on room and service.",
         serif(18), 880, SOFT, 1.32, max_lines=3)

    rule(d, M, W - M, 370)
    draw_text(d, (M, 390), "21 DEC 2026 · MON · BEST AVAILABLE", sans(12, bold=True), ACCENT, tracking=1.5)
    draw_text(d, (M - 3, 410), "THB 40,018", serif(64, "Medium"), INK, tracking=-1.6)
    draw_text(d, (M, 486), "≈ $1,176", serif(26, "Medium"), ACCENT)
    draw_text(d, (M, 520), "room 34,000 + 3,400 + 2,618", serif(17), SOFT)

    draw_text(d, (500, 390), "17 JAN 2027 · SUN · BEST AVAILABLE", sans(12, bold=True), SOFT, tracking=1.5)
    draw_text(d, (497, 410), "THB 26,482.50", serif(64, "Medium"), INK, tracking=-1.6)
    draw_text(d, (500, 486), "≈ $778", serif(26, "Medium"), SOFT)
    draw_text(d, (500, 520), "the same room, the same plan", serif(17), SOFT)

    rule(d, M, W - M, 556)
    draw_text(d, (M, 576), "PLAN AHEAD · 17 JAN · PREPAID, NON-REFUNDABLE", sans(11, bold=True), MUTED, tracking=1.4)
    draw_text(d, (M - 2, 596), "THB 22,510", serif(42, "Medium"), INK, tracking=-1)
    draw_text(d, (M + 280, 612), "≈ $661 — the rate for planning three weeks out", serif(21), SOFT)

    rule(d, M, W - M, 668)
    draw_text(d, (M - 2, 684), "+51%", serif(80, "Medium"), ACCENT, tracking=-2)
    draw_text(d, (M + 240, 712), "≈ $398", serif(30, "Medium"), ACCENT)
    para(d, (M + 380, 698),
         "for the same 43 sqm, on the same plan, five weeks apart. December is the difference, not the room.",
         serif(22), 520, SOFT, 1.3, max_lines=3)

    rule(d, M, W - M, 820)
    rows = [
        ("THE PRINTED AVERAGE", "The room page's own \"Avg. Rate Per Night\" is THB 26,953.30 — before service and tax, and below every December night on the hotel's own calendar."),
        ("FESTIVE TERMS", "Arrivals from 22 Dec 2026 to 2 Jan 2027 carry festive conditions; 21 December still sits inside the standard ones."),
        ("WHAT IS NOT IN IT", "Breakfast, tea and dinner are separate. This is a room-only rate, refundable to 24 hours before arrival."),
    ]
    y = 842
    for label, body in rows:
        draw_text(d, (M, y), label, sans(11, bold=True), ACCENT, tracking=1.5)
        y = para(d, (M + 230, y - 3), body, serif(19), 650, SOFT, 1.3, max_lines=3) + 12

    rule(d, M, W - M, 1010, HAIR_LIGHT)
    kicker(d, 1034, "The festive week, as the calendar prints it")
    para(d, (M, 1064),
         "21–27 Dec THB 34,000 · 28 Dec 53,000 · 29–30 Dec 57,500 · 31 Dec sold out · 1–2 Jan 57,500 · 3 Jan 52,500 · 9–19 Jan 19,125 — room only, before tax.",
         serif(20), 880, INK, 1.34, max_lines=3)
    para(d, (M, 1148),
         "Baht figures are the hotel's, read 18 Dec 2026. Dollars are ours, at the ECB fix of 17 Dec 2026: USD 1 = THB 34.036.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 9, "Sources: Mandarin Oriental Bangkok booking engine, Deluxe Premier, 21 Dec 2026 and 17 Jan 2027 · ECB 17 Dec 2026")
    save(im, "09-what-it-costs.jpg")

# ---------------------------------------------------------------- 10 if you go
def slide_10():
    im, d = base()
    kicker(d, 144, "10 · If you go")
    draw_text(d, (M, 178), "The date,", serif(74, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 252), "the table, the ask.", serif(66, "Medium"), INK, tracking=-1.2)
    para(d, (M, 346),
         "Nothing here needs a trick — the hotel publishes all of it. What it needs is a date chosen on purpose.",
         serif(22), 840, SOFT, 1.34)

    rule(d, M, W - M, 430)
    x1, x2, x3 = M, 402, 720
    draw_text(d, (x1, 454), "THE DATE", sans(12, bold=True), ACCENT, tracking=1.8)
    dates = [
        "December runs about 1.5× January for the same room.",
        "Festive conditions start 22 Dec and run to 2 Jan.",
        "31 December showed no availability on the calendar.",
        "Plan Ahead prepaid saves ≈ THB 4,000 on 17 Jan.",
    ]
    yy = 488
    for i, r in enumerate(dates):
        draw_text(d, (x1, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x1 + 34, yy - 2), r, serif(19), 258, SOFT, 1.32, max_lines=4) + 12

    draw_text(d, (x2, 454), "THE TABLE", sans(12, bold=True), ACCENT, tracking=1.8)
    tables = [
        "Tea noon–6pm daily; the lounge stays open to 7pm.",
        "Le Normandie: Wednesday to Sunday, jacket at dinner.",
        "Sala Rim Naam: Wednesday to Sunday, 7pm, across the river.",
        "Bamboo Bar: no bookings, under-20s before 7:30pm.",
    ]
    yy = 488
    for i, r in enumerate(tables):
        draw_text(d, (x2, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x2 + 34, yy - 2), r, serif(19), 248, SOFT, 1.32, max_lines=4) + 12

    draw_text(d, (x3, 454), "THE ASK", sans(12, bold=True), ACCENT, tracking=1.8)
    asks = [
        "Vegan tea set, printed: THB 1,800 ++.",
        "Halal: not confirmed on the official page — ask the hotel.",
        "Dietary needs 48 hours ahead at Le Normandie.",
        "Accessible rooms: Deluxe Premier or Deluxe Suite.",
    ]
    yy = 488
    for i, r in enumerate(asks):
        draw_text(d, (x3, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x3 + 34, yy - 2), r, serif(19), 236, SOFT, 1.32, max_lines=4) + 12

    rule(d, M, W - M, 800, HAIR_LIGHT)
    kicker(d, 824, "Getting there")
    ends = [
        (M, "ON THE RIVER", "48 Oriental Avenue, Bang Rak. Free boat to ICONSIAM every 30 minutes; Sathorn Pier one way on request."),
        (500, "FROM THE AIR", "Suvarnabhumi or Don Mueang, transfer through the concierge — the hotel says up to about an hour."),
    ]
    for x, label, body in ends:
        draw_text(d, (x, 856), label, sans(11, bold=True), MUTED, tracking=1.6)
        para(d, (x, 880), body, serif(19), 400, SOFT, 1.32, max_lines=4)

    rule(d, M, W - M, 960, HAIR_LIGHT)
    para(d, (M, 982),
         "One more thing: the tea and the room are separate businesses. The lounge takes no booking through the room, and the rate includes no breakfast.",
         serif(21), 880, INK, 1.34, max_lines=3)
    para(d, (M, 1064),
         "Details as the hotel publishes them, checked 18 Dec 2026. Nothing here is a booking, a reservation or a table held.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 10, "Sources: hotel FAQ and contact page · restaurant pages · booking engine calendar · checked 18 Dec 2026")
    save(im, "10-if-you-go.jpg")


# ---------------------------------------------------------------- 11 last page
def slide_11():
    im, d = base()
    kicker(d, 144, "11 · The last page")
    draw_text(d, (M - 2, 214), "Tea, since", serif(112, "Medium"), INK, tracking=-2)
    draw_text(d, (M - 2, 316), "1876.", serif(112, "Medium"), INK, tracking=-2)
    rule(d, M, 640, 470)
    para(d, (M, 504),
         "A forty-three-square-metre room on the Chao Phraya costs THB 40,018 on 21 December and THB 26,482.50 on 17 January. The hotel is the same. The date is not.",
         serif(29, "Medium"), 820, INK, 1.34)
    para(d, (M, 680),
         "The tea, at least, is steady: THB 1,980 ++ a person, every afternoon from noon to six.",
         serif(29), 780, ACCENT, 1.34)

    rule(d, M, W - M, 790, HAIR)
    draw_text(d, (M, 824), "SAVE THIS FOR YOUR NEXT BANGKOK NIGHT.", sans(13, bold=True), MUTED, tracking=1.8)
    draw_text(d, (M, 862), "Mandarin Oriental, Bangkok", serif(50, "Medium"), INK, tracking=-0.5)
    draw_text(d, (M, 930), "Notes on the good life.", serif(30), SOFT)
    draw_text(d, (M, 1036), "POST 04 · BANGKOK — MANDARIN ORIENTAL", sans(12, bold=True), MUTED, tracking=1.5)
    draw_text(d, (M, 1068), "THE FOURTH OF FOUR · THE D-018 LAUNCH WEEK ENDS HERE", sans(12, bold=True), MUTED, tracking=1.5)
    para(d, (M, 1120),
         "The hotel publishes every figure; the dollars are ours. Illustrations, not photographs — no visit implied.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 11, "Illustrations, not photographs. No visit implied. · checked 18 Dec 2026")
    save(im, "11-the-last-page.jpg")


def main():
    for fn in (slide_01, slide_02, slide_03, slide_04, slide_05, slide_06,
               slide_07, slide_08, slide_09, slide_10, slide_11):
        fn()
    print("rendered", TOTAL, "slides to", OUT)


if __name__ == "__main__":
    main()
