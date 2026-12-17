#!/usr/bin/env python3
"""Cavin · Post 03 — NARITA EXPRESS (N'EX) GREEN CAR
11-slide editorial magazine spotlight, 1080×1350 (4:5), #FFFFFF ground.

Every fact and price lives in this file; the research notes and source URLs are in
research/post-03-nex-green-car-2026-12-18.md (all checked 2026-12-18 KST).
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


def header(d, right="POST 03 · N'EX GREEN CAR"):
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


def base(right="POST 03 · N'EX GREEN CAR"):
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
    im, d = base("NARITA · CHIBA · SINCE 2009")
    kicker(d, 148, "An airport train · Narita to Tokyo")
    draw_text(d, (M - 4, 180), "Narita", serif(104, "Medium"), INK, tracking=-1.8)
    draw_text(d, (M - 4, 276), "Express", serif(168, "Medium"), INK, tracking=-3)
    draw_text(d, (M, 516), "THE GREEN CAR · CAR 6 · 28 SEATS", sans(14, bold=True), ACCENT, tracking=2.4)
    rule(d, M, W - M, 554)
    para(d, (M, 574),
         "The first-class car at the front of JR East's airport train: leather, 1,160 mm of legroom, and a fare that never changes with the season.",
         serif(30, "Medium"), 820, SOFT, 1.3, max_lines=3)

    plate(im, d, os.path.join(ART, "01-nex-platform.png"), (230, 668, 620, 465))
    draw_text(d, (W - M, 1147), "Narita Airport Station · illustration", sans(12, italic=True), MUTED, anchor="ra")

    para(d, (M, 1150),
         "An hour into Tokyo, and the only thing the ¥3,910 buys that the ¥3,140 does not is the seat.",
         serif(19), 570, MUTED, 1.3, max_lines=2)
    footer(d, 1, "CAVIN · Notes on the good life. · sources and fares checked 18 Dec 2026")
    save(im, "01-cover.jpg")


# ---------------------------------------------------------------- 02 the train
def slide_02():
    im, d = base()
    kicker(d, 144, "02 · The train")
    draw_text(d, (M, 178), "An airport train,", serif(76, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 254), "no changes.", serif(76, "Medium"), INK, tracking=-1.2)
    para(d, (M, 372),
         "N'EX is JR East's limited express between Narita International Airport and Tokyo, Shinagawa, Shibuya, Shinjuku and Yokohama — without a change of train. Every seat is reserved; there is no unreserved car to queue for.",
         serif(24), 880, SOFT, 1.36)
    para(d, (M, 528),
         "Since 1 October 2009 the train has been the E259 series: six-car sets, coupled into twelve for the airport–Tokyo stretch. The Green Car is car 6 at the airport end, and in a twelve-car train it has a twin in car 12.",
         serif(24), 880, SOFT, 1.36)

    rule(d, M, W - M, 664)
    cols = [
        (M, "53", "MINUTES", "Fastest run, Narita Airport Station to Tokyo Station, as JR East prints it."),
        (368, "6 + 6", "CARS", "Two six-car sets coupled between the airport and Tokyo, then split."),
        (676, "2", "GREEN CARS", "Cars 6 and 12 of the twelve — the airport end of each set."),
    ]
    for x, big, label, body in cols:
        draw_text(d, (x, 692), big, serif(72, "Medium"), INK, tracking=-1.5)
        draw_text(d, (x, 782), label, sans(12, bold=True), ACCENT, tracking=1.6)
        para(d, (x, 812), body, serif(20), 268, SOFT, 1.32, max_lines=5)

    draw_text(d, (M, 920),
              "About two trains an hour through the day, and every seat on every one of them is reserved.",
              serif(21), SOFT)
    rule(d, M, W - M, 966, HAIR_LIGHT)
    kicker(d, 990, "What the Green Car is not")
    para(d, (M, 1020),
         "A separate train, a separate platform, a faster timetable. It is one car of the same train, and the difference is measured in millimetres and yen — 1,160 mm of seat pitch and ¥770.",
         serif(24), 880, INK, 1.34, max_lines=3)
    footer(d, 2, "Sources: JR East N'EX page (updated 14 Mar 2026) · JR East timetable, Dec 2026 · JR East Tickets page")
    save(im, "02-the-train.jpg")


# ---------------------------------------------------------------- 03 the stations
def slide_03():
    im, d = base()
    kicker(d, 144, "03 · The stations")
    draw_text(d, (M, 178), "Two stations,", serif(74, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 252), "three walks.", serif(74, "Medium"), INK, tracking=-1.2)
    para(d, (M, 360),
         "The airport has one rail station for Terminal 1 and one for Terminals 2 and 3. Narita's own signs give the walk from the ticket gates: 5 minutes at Terminal 1, 5 at Terminal 2, 10 at Terminal 3.",
         serif(22), 452, SOFT, 1.36)
    para(d, (M, 520),
         "Terminals 2 and 3 are also joined by a covered corridor — about 13 minutes from the T2·3 station gates to the Terminal 3 information counter, with a free shuttle bus for the same trip.",
         serif(22), 452, SOFT, 1.36)

    plate(im, d, os.path.join(ART, "04-tokyo-platform.png"), (588, 150, 406, 228))
    draw_text(d, (W - M, 396), "The platform, an hour later · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 700)
    kicker(d, 724, "Today's first up trains · weekday, December 2026 timetable")
    rows = [
        ("07:37", "08:52", "09:18", "75 min"),
        ("08:12", "09:20", "09:45", "68 min"),
        ("08:49", "09:54", "10:20", "65 min"),
    ]
    hdr = [("DEPART T1", M), ("TOKYO", 440), ("SHINJUKU", 640), ("RIDE", 850)]
    for label, x in hdr:
        draw_text(d, (x, 762), label, sans(11, bold=True), MUTED, tracking=1.4)
    y = 790
    for dep, tok, shj, dur in rows:
        draw_text(d, (M, y), dep, serif(30, "Medium"), INK)
        draw_text(d, (440, y + 2), tok, serif(30, "Medium"), INK)
        draw_text(d, (640, y + 2), shj, serif(30, "Medium"), INK)
        draw_text(d, (850, y + 2), dur, serif(30), ACCENT)
        rule(d, M, W - M, y + 46, HAIR_LIGHT)
        y += 62
    para(d, (M, 984),
         "Terminal 2·3 station is three minutes behind Terminal 1 on the same train. About two trains an hour; the fastest run in the timetable is 53 minutes, the slow ones 65–75 because they also stop at Chiba. At Tokyo Station the up trains arrive on platform 1 or 2, the underground platforms; the return to the airport leaves from platform 4.",
         serif(20), 880, SOFT, 1.34, max_lines=4)

    para(d, (M, 1114),
         "Times are the printed December 2026 timetable (JR East timetable pages); walks are Narita International Airport's own figures.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 3, "Sources: JR East timetable (Dec 2026) · Narita International Airport access pages · checked 18 Dec 2026")
    save(im, "03-the-stations.jpg")


# ---------------------------------------------------------------- 04 the seat
def slide_04():
    im, d = base()
    kicker(d, 144, "04 · The seat")
    draw_text(d, (M, 178), "The seat is", serif(76, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 254), "the whole point.", serif(76, "Medium"), INK, tracking=-1.2)
    para(d, (M, 366),
         "Twenty-eight seats, four to a row, seven rows: that is the entire Green Car. The seat is leather, with a movable pillow, a footrest and a table that slides toward you.",
         serif(22), 452, SOFT, 1.36)
    para(d, (M, 520),
         "The pitch — the space from one seat back to the next — is 1,160 mm; in the ordinary car it is 1,020 mm. The extra 140 mm is the whole product.",
         serif(22), 452, SOFT, 1.36)

    plate(im, d, os.path.join(ART, "02-green-car.png"), (588, 150, 406, 330))
    draw_text(d, (W - M, 494), "The Green Car, seven rows · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 706)
    facts = [
        ("SEAT PITCH", "1,160 mm", "Ordinary car: 1,020 mm. The Green Car adds 140 mm."),
        ("TABLE", "Slides", "A large table on the seat in front, moving toward you."),
        ("POWER", "Each seat", "A socket at the front end of the armrest, in both classes."),
        ("FOOTREST", "T-shaped", "A flip-up footrest, which the ordinary car does not have."),
    ]
    for i, (label, value, body) in enumerate(facts):
        x = M + (i % 2) * 460
        y = 726 + (i // 2) * 132
        draw_text(d, (x, y), label, sans(11, bold=True), ACCENT, tracking=1.6)
        draw_text(d, (x, y + 20), value, serif(38, "Medium"), INK, tracking=-0.6)
        para(d, (x, y + 74), body, serif(19), 410, SOFT, 1.3, max_lines=2)

    rule(d, M, W - M, 1000, HAIR_LIGHT)
    para(d, (M, 1022),
         "Under the seat there is 250 mm of clear height for a cabin bag, in both classes. The Green Car's advantage is not storage — it is the distance to the seat in front of you.",
         serif(23), 880, INK, 1.34, max_lines=2)
    para(d, (M, 1108),
         "Specifications as printed by JR East on its N'EX pages in English and Japanese, last updated 14 March 2026.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 4, "Sources: JR East N'EX pages (EN/JA), updated 14 Mar 2026 · E259 formation records · checked 18 Dec 2026")
    save(im, "04-the-seat.jpg")


# ---------------------------------------------------------------- 05 the luggage
def slide_05():
    im, d = base()
    kicker(d, 144, "05 · The luggage end")
    draw_text(d, (M, 178), "Where the bags go.", serif(72, "Medium"), INK, tracking=-1.2)
    para(d, (M, 290),
         "An airport train is judged by its suitcases. Each car has a luggage area by the door — no reservation, no fee, no queue for a slot — and the Green Car has a large one at its own end.",
         serif(22), 470, SOFT, 1.36, max_lines=5)
    para(d, (M, 440),
         "No reservation. No fee. A dial lock you set yourself.",
         serif(26, "Medium"), 460, ACCENT, 1.3, max_lines=2)
    para(d, (M, 536),
         "JR East's oversized-luggage rules belong to the rest of the network; on N'EX the space is part of the car, not a service you book.",
         serif(20), 462, SOFT, 1.34, max_lines=4)

    plate(im, d, os.path.join(ART, "03-luggage-bay.png"), (620, 230, 360, 480))
    draw_text(d, (W - M, 728), "The luggage bay and its dial lock · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 762)
    items = [
        ("NO RESERVATION", "The luggage area is first come, first served; JR East prints “no reservation required” on the page."),
        ("DIAL LOCK", "Each car's luggage area has a dial-type combination lock you set yourself."),
        ("CAMERAS", "Security cameras cover the doorways and the luggage areas of every car."),
        ("OVERHEAD", "A low luggage rack runs the length of the car, set lower than a commuter train's."),
        ("250 MM", "Clear height under every seat for a bag at your feet, in both classes."),
    ]
    y = 784
    for label, body in items:
        draw_text(d, (M, y), label, sans(11, bold=True), ACCENT, tracking=1.6)
        para(d, (M + 170, y - 3), body, serif(21), 700, SOFT, 1.3, max_lines=2)
        rule(d, M, W - M, y + 48, HAIR_LIGHT)
        y += 60

    para(d, (M, 1096),
         "None of this is a photograph of your suitcase — it is what JR East publishes about the car, checked on 18 December 2026.",
         serif(19), 880, INK, 1.34, max_lines=2)
    footer(d, 5, "Sources: JR East N'EX page (EN/JA), updated 14 Mar 2026 · checked 18 Dec 2026")
    save(im, "05-the-luggage.jpg")


# ---------------------------------------------------------------- 06 the car
def slide_06():
    im, d = base()
    kicker(d, 144, "06 · The car")
    draw_text(d, (M, 178), "Car six of six.", serif(80, "Medium"), INK, tracking=-1.2)
    para(d, (M, 290),
         "The Green Car sits at the airport end of the set: car 6 of a six-car train, and car 12 when two sets run coupled. One door per side, seven rows of four, and the multipurpose room at that end.",
         serif(23), 880, SOFT, 1.36)

    # formation diagram
    y0 = 470
    n = 6
    gap = 10
    cw = (W - 2 * M - gap * (n - 1)) // n
    for i in range(n):
        car = 6 - i
        x = M + i * (cw + gap)
        green = car == 6
        d.rectangle([x, y0, x + cw - 1, y0 + 96], fill=(PAPER if not green else (250, 246, 244)),
                    outline=(ACCENT if green else HAIR), width=2 if green else 1)
        draw_text(d, (x + cw / 2, y0 + 24), str(car), serif(34, "Medium"), (ACCENT if green else INK), anchor="ma")
        draw_text(d, (x + cw // 2, y0 + 68), "GREEN" if green else "ORDINARY", sans(9, bold=True),
                  (ACCENT if green else MUTED), tracking=1, anchor="ma")
    draw_text(d, (M, y0 + 112), "← AIRPORT END", sans(11, bold=True), MUTED, tracking=1.4)
    draw_text(d, (W - M, y0 + 112), "TOKYO →", sans(11, bold=True), MUTED, tracking=1.4, anchor="ra")

    rule(d, M, W - M, 620)
    cols = [
        (M, "28", "SEATS", "Seven rows of four, one door per side, one aisle."),
        (368, "1 OF 6", "CAR 6", "At the airport end of the set — the first car you reach on arrival."),
        (676, "2 OF 12", "COUPLED", "Between the airport and Tokyo the train runs as two sets: cars 6 and 12."),
    ]
    for x, big, label, body in cols:
        draw_text(d, (x, 646), big, serif(64, "Medium"), INK, tracking=-1.2)
        draw_text(d, (x, 730), label, sans(12, bold=True), ACCENT, tracking=1.6)
        para(d, (x, 760), body, serif(20), 268, SOFT, 1.32, max_lines=5)

    rule(d, M, W - M, 906, HAIR_LIGHT)
    kicker(d, 930, "In that car")
    para(d, (M, 960),
         "A multipurpose room and a large accessible toilet with a baby bed and baby chair sit at the Green Car end of the train — the reason a family with a small child tends to end up here.",
         serif(22), 880, SOFT, 1.34, max_lines=3)
    para(d, (M, 1056),
         "Formation and seating are JR East's and the E259 series' published records; the car number is stable, the seat you get is not — reservations do not let you pick a specific seat number on every channel.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 6, "Sources: JR East N'EX pages (EN/JA) · E259 series formation record · checked 18 Dec 2026")
    save(im, "06-the-car.jpg")


# ---------------------------------------------------------------- 07 the ride
def slide_07():
    im, d = base()
    kicker(d, 144, "07 · The ride")
    draw_text(d, (M, 178), "An hour, a window,", serif(64, "Medium"), INK, tracking=-1)
    draw_text(d, (M, 246), "a socket.", serif(64, "Medium"), INK, tracking=-1)
    para(d, (M, 340),
         "Fifty-five to sixty-five minutes from the airport to Tokyo Station on most trains, and the same hour in either class. What the Green Car changes is the room you spend it in.",
         serif(21), 452, SOFT, 1.36)
    para(d, (M, 482),
         "Every seat has power; the whole train has free Wi-Fi. Screens over the doors carry the destination, the service status and — inbound — your flight information, in four languages.",
         serif(21), 452, SOFT, 1.36)

    plate(im, d, os.path.join(ART, "05-window-seat.png"), (588, 150, 406, 228))
    draw_text(d, (W - M, 396), "Window side, the table down · illustration", sans(12, italic=True), MUTED, anchor="ra")

    rule(d, M, W - M, 636)
    rows = [
        ("Wi-Fi", "Free on board, JR-EAST FREE Wi-Fi"),
        ("Power", "A socket at every seat, both classes"),
        ("Screens", "Four languages: EN · ZH · KO · JA"),
        ("Seats", "All reserved — no unreserved car"),
        ("Transfers", "None to Tokyo, Shinagawa, Shibuya, Shinjuku"),
    ]
    y = 660
    for label, body in rows:
        draw_text(d, (M, y), label.upper(), sans(11, bold=True), MUTED, tracking=1.5)
        draw_text(d, (320, y - 4), body, serif(23), SOFT)
        rule(d, M, W - M, y + 44, HAIR_LIGHT)
        y += 60

    para(d, (M, 980),
         "The view out of the left-hand window between Chiba and Tokyo is the one to take: low houses, small fields, a river, and then the city closing in.",
         serif(23), 880, INK, 1.34, max_lines=2)
    para(d, (M, 1080),
         "JR East publishes no meal or trolley service for N'EX; the deck does not promise one. Bring your own coffee — the table is wide enough.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 7, "Sources: JR East N'EX pages (EN/JA) · JR East timetable, Dec 2026 · checked 18 Dec 2026")
    save(im, "07-the-ride.jpg")


# ---------------------------------------------------------------- 08 tickets
def slide_08():
    im, d = base()
    kicker(d, 144, "08 · Tickets")
    draw_text(d, (M, 178), "Two tickets,", serif(76, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 254), "one seat.", serif(76, "Medium"), INK, tracking=-1.2)
    para(d, (M, 366),
         "A ride is a basic fare ticket plus a limited express reserved-seat ticket — or a Suica for the fare and the limited express ticket on top. The Green Car is not a third ticket: it is the reserved-seat ticket at the Green rate.",
         serif(23), 880, SOFT, 1.36)

    rule(d, M, W - M, 520)
    hdr = [("ADULT, ONE WAY", M), ("ORDINARY", 470), ("GREEN CAR", 690), ("MORE", 880)]
    for label, x in hdr:
        draw_text(d, (x, 542), label, sans(11, bold=True), MUTED, tracking=1.4)
    y = 574
    for name, ordinary, green, more in [
        ("Tokyo", "¥3,140", "¥3,910", "+¥770"),
        ("Shinagawa · Shibuya · Shinjuku", "¥3,330", "¥4,100", "+¥770"),
        ("Yokohama", "¥4,480", "¥6,750", "+¥2,270"),
        ("Ōfuna", "¥4,810", "¥7,080", "+¥2,270"),
    ]:
        draw_text(d, (M, y), name, serif(24, "Medium"), INK)
        draw_text(d, (470, y + 2), ordinary, serif(26), SOFT)
        draw_text(d, (690, y + 2), green, serif(26, "Medium"), INK)
        draw_text(d, (880, y + 2), more, serif(26), ACCENT)
        rule(d, M, W - M, y + 40, HAIR_LIGHT)
        y += 60

    rule(d, M, W - M, 830)
    notes = [
        ("SAME PRICE ALL YEAR", "JR East prints it plainly: no peak season, no advance discount on the fare."),
        ("CHILDREN 6–11", "Half price for the fare and the reserved seat — but the Green part costs the same as an adult's."),
        ("TICKETLESS", "Since 1 Oct 2026 the ¥100 ticketless discount is gone: an Eki-net ticket costs what a paper ticket costs."),
        ("ONE MONTH AHEAD", "Reservations open a month before boarding, online or at a JR ticket office."),
    ]
    yy = 854
    for label, body in notes:
        draw_text(d, (M, yy), label, sans(11, bold=True), ACCENT, tracking=1.5)
        yy = para(d, (M + 210, yy - 3), body, serif(20), 670, SOFT, 1.3, max_lines=2) + 14

    para(d, (M, 1096),
         "Fares are JR East's combined totals for fare plus limited express charge, from Narita Airport Terminal 1 or Terminal 2·3. The Green Car is not a different ticket — it is the same ticket at a different seat rate.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 8, "Sources: JR East Tickets page (updated 14 Mar 2026) · JR East press release 7 Aug 2026 (ticketless) · checked 18 Dec 2026")
    save(im, "08-tickets.jpg")


# ---------------------------------------------------------------- 09 what it costs
def slide_09():
    im, d = base()
    kicker(d, 144, "09 · What it actually costs")
    draw_text(d, (M, 178), "What it actually costs.", serif(66, "Medium"), INK, tracking=-1.2)
    para(d, (M, 276),
         "Narita Airport to Tokyo Station, one adult, one way. JR East's fare does not change with the date, the season or how early you book — so unlike a hotel, there is no date to quote. The dollars are ours.",
         serif(19), 880, SOFT, 1.33, max_lines=3)

    rule(d, M, W - M, 368)
    draw_text(d, (M, 388), "GREEN CAR · NARITA → TOKYO", sans(13, bold=True), ACCENT, tracking=1.6)
    draw_text(d, (M - 4, 410), "¥3,910", serif(104, "Medium"), INK, tracking=-2)
    draw_text(d, (M, 544), "≈ $24", serif(30, "Medium"), ACCENT)
    d.line([(470, 392), (470, 574)], fill=HAIR, width=1)
    draw_text(d, (510, 388), "ORDINARY CAR · SAME TRAIN", sans(13, bold=True), MUTED, tracking=1.6)
    draw_text(d, (506, 410), "¥3,140", serif(104, "Medium"), INK, tracking=-2)
    draw_text(d, (510, 544), "≈ $19.5", serif(30), SOFT)

    rule(d, M, W - M, 600)
    draw_text(d, (M - 2, 616), "¥770", serif(88, "Medium"), ACCENT, tracking=-2)
    draw_text(d, (M + 300, 648), "≈ $4.8", serif(34, "Medium"), ACCENT)
    para(d, (M + 450, 636),
         "is the whole difference — 24.5% on top of the ordinary fare, for an hour in the front car.",
         serif(24), 470, SOFT, 1.3, max_lines=3)

    rule(d, M, W - M, 790)
    rows = [
        ("N'EX TOKYO Round Trip Ticket · adult · 14 days", "¥5,200", "≈ $32"),
        ("Two ordinary one-way tickets, bought separately", "¥6,280", "≈ $39"),
        ("What the round-trip ticket saves to Tokyo", "¥1,080", "≈ $6.7"),
    ]
    for i, (label, yen, usd) in enumerate(rows):
        y = 806 + i * 62
        draw_text(d, (M, y + 8), label, serif(21), SOFT)
        draw_text(d, (760, y + 6), yen, serif(25, "Medium"), INK, anchor="ra")
        draw_text(d, (W - M, y + 7), usd, serif(25, "Medium"), INK, anchor="ra")
        rule(d, M, W - M, y + 52, HAIR_LIGHT)

    kicker(d, 1002, "The round-trip ticket and the Green Car")
    para(d, (M, 1032),
         "The pass covers the fare part of the journey only. To sit in the Green Car you pay the whole Green charge each way — not the difference from an ordinary seat — and JR East's FAQ warns to tick “limited express ticket only” when booking, or the fare is charged twice.",
         serif(20), 880, INK, 1.34, max_lines=3)

    para(d, (M, 1150),
         "Sold to holders of a passport issued outside Japan. USD conversions at the ECB rate fixed 17 Dec 2026: USD 1 = ¥161.19.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 9, "Sources: JR East Tickets page (14 Mar 2026) · N'EX TOKYO Round Trip Ticket page · ECB 17 Dec 2026 · checked 18 Dec 2026")
    save(im, "09-what-it-costs.jpg")


# ---------------------------------------------------------------- 10 if you go
def slide_10():
    im, d = base()
    kicker(d, 144, "10 · If you go")
    draw_text(d, (M, 178), "Where to sit,", serif(74, "Medium"), INK, tracking=-1.2)
    draw_text(d, (M, 252), "what to book.", serif(74, "Medium"), INK, tracking=-1.2)
    para(d, (M, 360),
         "There is no trick to the Green Car beyond knowing that it exists, that it is car 6, and that ¥770 is all it asks.",
         serif(23), 840, SOFT, 1.34)

    rule(d, M, W - M, 466)
    x1, x2, x3 = M, 402, 720
    draw_text(d, (x1, 490), "THE SEAT", sans(12, bold=True), ACCENT, tracking=1.8)
    seat = [
        "Ask for car 6 — the airport end of the set.",
        "The window side is the view; the aisle side is the legroom.",
        "Rows are four across; there is no single seat.",
        "The luggage bay is at the same end of the car.",
    ]
    yy = 524
    for i, r in enumerate(seat):
        draw_text(d, (x1, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x1 + 34, yy - 2), r, serif(19), 258, SOFT, 1.32, max_lines=4) + 12

    draw_text(d, (x2, 490), "THE BOOKING", sans(12, bold=True), ACCENT, tracking=1.8)
    book = [
        "Reservations open one month before boarding.",
        "JR-EAST Train Reservation online, or a JR ticket office / reserved-seat machine.",
        "N'EX TOKYO Round Trip Ticket: ¥5,200, 14 days, passport checked.",
        "Want the Green Car on the pass? Pay the full Green charge each way, not the difference.",
    ]
    yy = 524
    for i, r in enumerate(book):
        draw_text(d, (x2, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x2 + 34, yy - 2), r, serif(19), 248, SOFT, 1.32, max_lines=4) + 12

    draw_text(d, (x3, 490), "THE HOUR", sans(12, bold=True), ACCENT, tracking=1.8)
    hour = [
        "Fastest airport → Tokyo: 53 minutes.",
        "Most trains: 55–65 minutes.",
        "About two trains an hour.",
        "Arrives at Tokyo platform 1 or 2; returns from 4.",
        "Free Wi-Fi; power at every seat.",
    ]
    yy = 524
    for i, r in enumerate(hour):
        draw_text(d, (x3, yy), f"0{i+1}", sans(11, bold=True), MUTED, tracking=1)
        yy = para(d, (x3 + 34, yy - 2), r, serif(19), 236, SOFT, 1.32, max_lines=4) + 12

    rule(d, M, W - M, 838, HAIR_LIGHT)
    kicker(d, 862, "The two ends of the ride")
    ends = [
        (M, "AT NARITA", "Terminal 1: 5 min to the platform. Terminal 2: 5 min. Terminal 3: 10 min, or about 13 min by the covered corridor."),
        (500, "AT TOKYO", "Arrive on platform 1 or 2. The return leaves from platform 4. The Green Car is at the airport end — walk forward at Narita."),
    ]
    for x, label, body in ends:
        draw_text(d, (x, 894), label, sans(11, bold=True), MUTED, tracking=1.6)
        para(d, (x, 918), body, serif(19), 400, SOFT, 1.32, max_lines=4)

    rule(d, M, W - M, 1010, HAIR_LIGHT)
    para(d, (M, 1030),
         "One more thing: the Green Car is a seat, not a lounge. There is no trolley service on N'EX that JR East publishes, and no platform of its own — you board with everyone else.",
         serif(21), 880, INK, 1.34, max_lines=2)
    para(d, (M, 1112),
         "Details as published by JR East and Narita International Airport, checked 18 Dec 2026. Nothing here is a booking.",
         sans(15), 880, MUTED, 1.35, max_lines=2)
    footer(d, 10, "Sources: JR East N'EX & Round Trip Ticket pages · JR East timetable, Dec 2026 · checked 18 Dec 2026")
    save(im, "10-if-you-go.jpg")


# ---------------------------------------------------------------- 11 last page
def slide_11():
    im, d = base()
    kicker(d, 144, "11 · The last page")
    draw_text(d, (M - 2, 214), "First class,", serif(112, "Medium"), INK, tracking=-2)
    draw_text(d, (M - 2, 316), "one hour.", serif(112, "Medium"), INK, tracking=-2)
    rule(d, M, 640, 470)
    para(d, (M, 504),
         "On the way into Tokyo, the Green Car costs ¥770 more than the seat behind it — about $4.8 for an hour of 1,160 mm, leather, a footrest and the quiet end of the train.",
         serif(30, "Medium"), 820, INK, 1.34)
    para(d, (M, 690),
         "The train is the same. The hour is not.",
         serif(30), 780, ACCENT, 1.34)

    rule(d, M, W - M, 790, HAIR)
    draw_text(d, (M, 824), "SAVE THIS FOR YOUR NEXT LANDING IN TOKYO.", sans(13, bold=True), MUTED, tracking=1.8)
    draw_text(d, (M, 862), "N'EX Green Car", serif(58, "Medium"), INK, tracking=-0.5)
    draw_text(d, (M, 936), "Notes on the good life.", serif(30), SOFT)
    draw_text(d, (M, 1036), "POST 03 · TOKYO — N'EX GREEN CAR", sans(12, bold=True), MUTED, tracking=1.5)
    draw_text(d, (M, 1068), "NEXT · POST 04 — MANDARIN ORIENTAL BANGKOK", sans(12, bold=True), MUTED, tracking=1.5)
    para(d, (M, 1120),
         "JR East publishes the fare; the dollars are ours. Illustrations, not photographs — no visit implied.",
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
