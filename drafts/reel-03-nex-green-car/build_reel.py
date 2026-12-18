#!/usr/bin/env python3
"""Cavin · Reel 03 — Narita Express, Green Car  ·  v2 RE-CUT (price-first first frame)
Moving-magazine Reel, 1080×1920 (9:16), 30 fps, 9.6 s, silent (music added by Muse from
Meta Sound Collection), H.264 MP4.

v2 (re-cut 2026-12-19 KST after Muse CGO comment `7851772112` and the locked first-frame rule
`7840329652` / D-044; same build as Reel #2 v2): the price beat is now FIRST — 0.00–1.90 s,
fully opaque from frame 0, two lines only:
    Line 1  ¥3,910 (~$24)                          verified price — JR East fare table, adult,
                                                   one way, fare + limited express, Narita Airport
                                                   → Tokyo; USD at ECB 17 Dec 2026 (¥161.19)
    Line 2  ¥770 over Ordinary · same price all year  the cost condition — the Green Car is
                                                   ¥770 more than the ordinary seat (¥3,140),
                                                   and the fare is the same price all year
No kicker, no sub-line on that beat. Then THE TRAIN → THE RUN → THE SEAT, and the closing card
carries `SOURCES VERIFIED · DEC 2026` (D-040) with `Prices checked 18 Dec 2026`.

Every word and figure on screen comes from drafts/post-03-nex-green-car/ (D-016) and the
research notes behind it (research/post-03-nex-green-car-2026-12-18.md, checked 18 Dec 2026).
Art is the deck's own original line illustration — no photograph, no logo, no face (d002),
and the film never implies a visit (d003).

Run:  python3 build_reel.py          -> frames/ + reel-03-nex-green-car.mp4
"""
import math
import os
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30

REEL = "03"
LABEL = "REEL 03 · N'EX GREEN CAR"
SLUG = "reel-03-nex-green-car"

HERE = os.path.dirname(os.path.abspath(__file__))
POST = os.path.join(HERE, "..", "post-03-nex-green-car")
ART = os.path.join(POST, "art")
FONT_SERIF = os.path.join(POST, "slides", "fonts", "EBGaramond.ttf")
FONT_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

PAPER = (255, 255, 255)
INK = (10, 10, 10)
SOFT = (48, 46, 44)
MUTED = (108, 104, 99)
ACCENT = (122, 50, 38)
HAIR = (208, 204, 198)

# ----------------------------------------------------------------------------- layout
M = 108                     # side margin: 10 % of the width — inside Instagram's side UI
SAFE_TOP = 250              # Instagram Reels: top overlay ends around here
SAFE_BOTTOM = 1470          # caption / buttons / audio live below this line
HEADER_Y = 258
RULE_Y = 306
PLATE = (M, 340, W - M, 1072)          # left, top, right, bottom  ->  864 × 732
TEXT_TOP = 1096
TEXT_BOTTOM = 1456

# --- scene table (one dict per beat; replaced wholesale when this build is reused) ---
# v2 RE-CUT (2026-12-19): the price beat is FIRST and is the only beat with a two-line,
# no-kicker frame — Line 1 verified price, Line 2 the cost condition, fully opaque from
# frame 0 and held through 1.5 s. `fadein` / `fadeout` optional per scene.
SCENES = [
    dict(kicker="", art="05-window-seat.png",
         lead=["¥3,910 (~$24)"], tail="¥770 over Ordinary · same price all year",
         sub="", dur=1.90, fadein=0.0, fadeout=0.20,
         pan=(0.460, 0.480, 0.540, 0.492), zoom=(1.06, 1.14)),
    dict(kicker="THE TRAIN", art="01-nex-platform.png",
         lead=["Car 6"], tail="Narita Express · the Green Car",
         sub="Two of the twelve cars. Every seat reserved.", dur=1.70,
         pan=(0.440, 0.500, 0.460, 0.480), zoom=(1.04, 1.10)),
    dict(kicker="THE RUN", art="04-tokyo-platform.png",
         lead=["53 min"], tail="Narita Airport to Tokyo Station",
         sub="Fastest run, no changes. About two an hour.", dur=1.70,
         pan=(0.400, 0.500, 0.500, 0.500), zoom=(1.00, 1.08)),
    dict(kicker="THE SEAT", art="02-green-car.png",
         lead=["28 seats"], tail="Leather, four to a row, 1,160 mm pitch",
         sub="The ordinary car gives you 1,020 mm.", dur=1.70,
         pan=(0.500, 0.480, 0.500, 0.505), zoom=(1.14, 1.02)),
    dict(kicker="", art=None,
         lead=["Notes on", "the good life."], tail="", sub="", dur=2.60),
]
# --- end scene table ---

FADE_IN = 0.34
FADE_OUT = 0.22
CUT = 0.0           # 0 = hard cut on the plate, the magazine page-turn; text fades around it


# ----------------------------------------------------------------------------- type
_fc = {}


def serif(size, style="Bold"):
    key = ("s", size, style)
    if key not in _fc:
        f = ImageFont.truetype(FONT_SERIF, size)
        if style:
            try:
                f.set_variation_by_name(style)
            except Exception:
                pass
        _fc[key] = f
    return _fc[key]


def sans(size, bold=False):
    key = ("n", size, bold)
    if key not in _fc:
        _fc[key] = ImageFont.truetype(FONT_SANS_B if bold else FONT_SANS, size)
    return _fc[key]


def tw(text, font, tracking=0.0):
    if not text:
        return 0.0
    return sum(font.getlength(ch) for ch in text) + tracking * (len(text) - 1)


def draw_line(d, xy, text, font, fill=INK, tracking=0.0, anchor="la"):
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


def wrap(text, font, maxw, tracking=0.0):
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


def fit_size(lines, maxw, start, floor, style="Bold"):
    """Largest size at which every line fits the width."""
    size = start
    while size > floor and any(tw(ln, serif(size, style), 0) > maxw for ln in lines):
        size -= 2
    return size


def fit_block(scene, maxw, avail):
    """Display size that fits both the column width and the height left for the type block."""
    sub_font = sans(23)
    kick = 30 + 22 if scene["kicker"] else 0
    size = 152 if scene["kicker"] else 188     # two-line price beat: one big number, no label
    while True:
        tail = fit_size([scene["tail"]], maxw, 52, 36, style="Regular")
        sub_lines = wrap(scene["sub"], sub_font, maxw) if scene["sub"] else []
        block = (kick + size * 1.02 * len(scene["lead"]) + 20 + tail * 1.2
                 + (24 + 31 * len(sub_lines) if sub_lines else 0))
        wide = any(tw(ln, serif(size), 0) > maxw for ln in scene["lead"])
        if (not wide and block <= avail) or size <= 76:
            return size, tail, sub_lines, block
        size -= 2


# ----------------------------------------------------------------------------- art plates
PLATE_W = PLATE[2] - PLATE[0]
PLATE_H = PLATE[3] - PLATE[1]
CANVAS_SCALE = 2.0                       # source canvas at 2× the plate, downsampled per frame
ZMAX = 1.22                              # no scene may zoom in further than this

_canvas = {}


def plate_canvas(name):
    """Scale the whole illustration so a window of (plate × ZMAX) always fits inside it.

    The full picture is kept, not a centre crop: a tall plate subject can then be followed
    from roof to street, a wide one from left wing to right.
    """
    if name in _canvas:
        return _canvas[name]
    im = Image.open(os.path.join(ART, name)).convert("RGB")
    cw, ch = PLATE_W * CANVAS_SCALE, PLATE_H * CANVAS_SCALE
    s = max(cw * ZMAX / im.width, ch * ZMAX / im.height)
    im = im.resize((max(cw, int(round(im.width * s))), max(ch, int(round(im.height * s)))),
                   Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.1, percent=55, threshold=2))
    _canvas[name] = im
    return im


def pan_bounds(scene):
    """Normalised centre range that is reachable at the tightest zoom of the scene."""
    cv = plate_canvas(scene["art"])
    zmax = max(scene["zoom"])
    hx = (PLATE_W * CANVAS_SCALE * zmax / 2) / cv.width
    hy = (PLATE_H * CANVAS_SCALE * zmax / 2) / cv.height
    px0, py0, px1, py1 = scene["pan"]
    bad = [v for v, half in ((px0, hx), (py0, hy), (px1, hx), (py1, hy))
           if not (half - 1e-9 <= v <= 1 - half + 1e-9)]
    return hx, hy, bad


def plate_frame(scene, p):
    """Ken Burns crop at progress p in [0, 1]."""
    cv = plate_canvas(scene["art"])
    z0, z1 = scene["zoom"]
    px0, py0, px1, py1 = scene["pan"]
    z = z0 + (z1 - z0) * p
    px = px0 + (px1 - px0) * p
    py = py0 + (py1 - py0) * p
    w = min(PLATE_W * CANVAS_SCALE * z, cv.width)
    h = min(PLATE_H * CANVAS_SCALE * z, cv.height)
    x = min(max(px * cv.width - w / 2, 0), max(0, cv.width - w))
    y = min(max(py * cv.height - h / 2, 0), max(0, cv.height - h))
    return cv.crop((int(round(x)), int(round(y)),
                    int(round(x + w)), int(round(y + h)))).resize((PLATE_W, PLATE_H), Image.LANCZOS)


# ----------------------------------------------------------------------------- frames
def header(layer):
    d = ImageDraw.Draw(layer)
    draw_line(d, (M, HEADER_Y), "CAVIN", serif(27), INK, tracking=7.5)
    draw_line(d, (W - M, HEADER_Y + 8), LABEL, sans(13, True), MUTED,
              tracking=2.4, anchor="ra")
    d.line([(M, RULE_Y), (W - M, RULE_Y)], fill=HAIR, width=1)


def scene_text(scene, t_local, dur):
    """Text layer for a scene at local time t_local, with editorial fade in / fade out."""
    a = 1.0
    fi = scene.get("fadein", FADE_IN)
    fo = scene.get("fadeout", FADE_OUT)
    if fi > 0 and t_local < fi:
        a = min(a, t_local / fi)
    if fo > 0 and dur - t_local < fo:
        a = min(a, max(0.0, (dur - t_local) / fo))
    a = max(0.0, min(1.0, a))
    if a <= 0.001:
        return None
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    if scene["art"] is None:                     # closing card
        rise = int(16 * (1 - min(1.0, t_local / 0.9)))
        cy = 706 + rise
        draw_line(d, (W / 2, cy), "CAVIN", serif(46), INK, tracking=15, anchor="ma")
        d.line([(W / 2 - 96, cy + 108), (W / 2 + 96, cy + 108)], fill=HAIR, width=1)
        size = fit_size(scene["lead"], W - 2 * 150, 108, 76)
        y = cy + 200
        for ln in scene["lead"]:
            draw_line(d, (W / 2, y), ln, serif(size), INK, anchor="ma")
            y += size * 1.16
        y += 58
        d.line([(W / 2 - 60, y), (W / 2 + 60, y)], fill=ACCENT, width=2)
        y += 50
        draw_line(d, (W / 2, y), "Illustrations, not a trip we took.", sans(23), MUTED, anchor="ma")
        draw_line(d, (W / 2, y + 46), "Prices checked 18 Dec 2026", sans(20), MUTED, anchor="ma")
        draw_line(d, (W / 2, y + 90), "SOURCES VERIFIED · DEC 2026", sans(20, True), INK,
                  tracking=2.6, anchor="ma")
    else:
        maxw = W - 2 * M
        lead_size, tail_size, sub_lines, block = fit_block(scene, maxw, TEXT_BOTTOM - TEXT_TOP)
        sub_font = sans(23)

        y = TEXT_TOP + max(0, (TEXT_BOTTOM - TEXT_TOP - block) / 2)

        if scene["kicker"]:
            draw_line(d, (M, y), scene["kicker"].upper(), sans(15, True), ACCENT, tracking=3.0)
            y += 30 + 22
        for ln in scene["lead"]:
            draw_line(d, (M, y), ln, serif(lead_size), INK)
            y += lead_size * 1.02
        y += 20
        draw_line(d, (M, y), scene["tail"], serif(tail_size, "Regular"), SOFT)
        y += tail_size * 1.2
        if sub_lines:
            y += 24
            for ln in sub_lines:
                draw_line(d, (M, y), ln, sub_font, MUTED)
                y += 31
    layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
    return layer


def compose(t):
    starts, acc = [], 0.0
    for s in SCENES:
        starts.append(acc)
        acc += s["dur"]
    total = acc
    t = min(max(t, 0.0), total - 1e-6)

    i = max(j for j, st in enumerate(starts) if st <= t)
    sc = SCENES[i]

    plate = None
    if sc["art"] is not None:
        p = (t - starts[i]) / sc["dur"]
        plate = plate_frame(sc, min(max(p, 0.0), 1.0))

    page = Image.new("RGB", (W, H), PAPER)
    if plate is not None:
        page.paste(plate, (PLATE[0], PLATE[1]))
        d = ImageDraw.Draw(page)
        d.rectangle([PLATE[0] - 1, PLATE[1] - 1, PLATE[2], PLATE[3]], outline=HAIR, width=1)

    header_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    header(header_layer)
    page = Image.alpha_composite(page.convert("RGBA"), header_layer)

    txt = scene_text(sc, t - starts[i], sc["dur"])
    if txt is not None:
        page = Image.alpha_composite(page, txt)
    return page.convert("RGB"), total


def main():
    frames_dir = os.path.join(HERE, "frames")
    if os.path.isdir(frames_dir):
        shutil.rmtree(frames_dir)
    os.makedirs(frames_dir)

    for k, sc in enumerate(SCENES):
        if sc["art"] is None:
            continue
        hx, hy, bad = pan_bounds(sc)
        flag = "" if not bad else f"  ⚠ outside ±({hx:.3f}, {hy:.3f}): {bad}"
        print(f"scene {k + 1}: pan allowed x 0.5±{hx:.3f}, y 0.5±{hy:.3f}{flag}")

    _, total = compose(0.0)
    n = int(round(total * FPS))
    print(f"{n} frames · {total:.2f} s · {W}×{H} @ {FPS} fps")

    for k in range(n):
        img, _ = compose(k / FPS)
        img.save(os.path.join(frames_dir, f"f{k:04d}.jpg"), quality=95, subsampling=0)

    out = os.path.join(HERE, f"{SLUG}.mp4")
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-framerate", str(FPS), "-i", os.path.join(frames_dir, "f%04d.jpg"),
        "-an",
        "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16",
        "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-color_range", "tv",
        "-r", str(FPS), "-movflags", "+faststart",
        out,
    ]
    subprocess.run(cmd, check=True)
    print("wrote", out, os.path.getsize(out) // 1024, "KB")


if __name__ == "__main__":
    main()
