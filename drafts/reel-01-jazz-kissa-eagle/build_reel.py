#!/usr/bin/env python3
"""Cavin · Reel 01 — Jazz Kissa Eagle, Yotsuya, Tokyo
Moving-magazine Reel, 1080×1920 (9:16), 30 fps, 9.6 s, silent (music added by Muse from
Meta Sound Collection), H.264 MP4.

Every word and figure on screen comes from drafts/post-01-jazz-kissa-eagle/ (D-017) and the
research notes behind it (research/post-01-jazz-kissa-eagle-2026-12-18.md, checked 18 Dec 2026).
Art is the deck's own original line illustration — no photograph, no logo, no face (d002),
and the film never implies a visit (d003).

Run:  python3 build_reel.py          -> frames/ + reel-01-jazz-kissa-eagle.mp4
"""
import math
import os
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30

HERE = os.path.dirname(os.path.abspath(__file__))
POST = os.path.join(HERE, "..", "post-01-jazz-kissa-eagle")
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
TEXT_TOP = 1100
TEXT_BOTTOM = 1458

# lead = the fact in display type, tail = what it is, sub = the one line under it
SCENES = [
    dict(kicker="THE ADDRESS", art="01-stairway.png",
         lead=["1967"], tail="Yotsuya, Tokyo",
         sub="Down a staircase, under the noise.", dur=1.90,
         pan=(0.500, 0.530, 0.500, 0.465), zoom=(1.00, 1.14)),
    dict(kicker="THE ROOM", art="03-studio-monitor.png",
         lead=["45 seats"], tail="JBL 4344 monitors",
         sub="The room is the instrument.", dur=1.80,
         pan=(0.530, 0.450, 0.470, 0.432), zoom=(1.16, 1.02)),
    dict(kicker="THE RULE", art="02-listening-room.png",
         lead=["6 PM"], tail="No talking before this hour",
         sub="Records, then conversation. Refills ¥300.", dur=1.90,
         pan=(0.460, 0.500, 0.545, 0.500), zoom=(1.10, 1.10)),
    dict(kicker="WHAT IT COSTS", art="04-coffee-and-vinyl.png",
         lead=["¥750"], tail="A coffee, about $4.65",
         sub="No table charge. Checked 18 Dec 2026.", dur=1.70,
         pan=(0.430, 0.448, 0.462, 0.420), zoom=(1.02, 1.20)),
    dict(kicker="", art=None,
         lead=["Notes on", "the good life."], tail="", sub="", dur=2.30),
]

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


# ----------------------------------------------------------------------------- art plates
PLATE_W = PLATE[2] - PLATE[0]
PLATE_H = PLATE[3] - PLATE[1]
CANVAS_SCALE = 2.0                       # 1728 × 1496 source canvas -> downsampled per frame

_canvas = {}


def plate_canvas(name):
    if name in _canvas:
        return _canvas[name]
    im = Image.open(os.path.join(ART, name)).convert("RGB")
    cw, ch = int(PLATE_W * CANVAS_SCALE), int(PLATE_H * CANVAS_SCALE)
    s = max(cw / im.width, ch / im.height)
    im = im.resize((max(cw, int(math.ceil(im.width * s))),
                    max(ch, int(math.ceil(im.height * s)))), Image.LANCZOS)
    left = (im.width - cw) // 2
    top = (im.height - ch) // 2
    im = im.crop((left, top, left + cw, top + ch))
    im = im.filter(ImageFilter.UnsharpMask(radius=1.1, percent=55, threshold=2))
    _canvas[name] = im
    return im


def pan_bounds(scene):
    """Normalised centre range that is reachable at the tightest zoom of the scene."""
    zmax = max(scene["zoom"])
    lo, hi = 0.5 / zmax, 1 - 0.5 / zmax
    px0, py0, px1, py1 = scene["pan"]
    bad = [v for v in (px0, py0, px1, py1) if not (lo - 1e-9 <= v <= hi + 1e-9)]
    return lo, hi, bad


def plate_frame(scene, p):
    """Ken Burns crop at progress p in [0, 1]."""
    cv = plate_canvas(scene["art"])
    z0, z1 = scene["zoom"]
    px0, py0, px1, py1 = scene["pan"]
    z = z0 + (z1 - z0) * p
    px = px0 + (px1 - px0) * p
    py = py0 + (py1 - py0) * p
    cw, ch = cv.width / z, cv.height / z
    x = min(max(px * cv.width - cw / 2, 0), cv.width - cw)
    y = min(max(py * cv.height - ch / 2, 0), cv.height - ch)
    return cv.crop((int(round(x)), int(round(y)),
                    int(round(x + cw)), int(round(y + ch)))).resize((PLATE_W, PLATE_H), Image.LANCZOS)


# ----------------------------------------------------------------------------- frames
def header(layer):
    d = ImageDraw.Draw(layer)
    draw_line(d, (M, HEADER_Y), "CAVIN", serif(27), INK, tracking=7.5)
    draw_line(d, (W - M, HEADER_Y + 8), "REEL 01 · JAZZ KISSA EAGLE", sans(13, True), MUTED,
              tracking=2.4, anchor="ra")
    d.line([(M, RULE_Y), (W - M, RULE_Y)], fill=HAIR, width=1)


def scene_text(scene, t_local, dur):
    """Text layer for a scene at local time t_local, with editorial fade in / fade out."""
    a = 1.0
    if t_local < FADE_IN:
        a = min(a, t_local / FADE_IN)
    if dur - t_local < FADE_OUT:
        a = min(a, max(0.0, (dur - t_local) / FADE_OUT))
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
        draw_line(d, (W / 2, y + 46), "Prices checked 18 Dec 2026 · @cavinpress", sans(20), MUTED,
                  anchor="ma")
    else:
        maxw = W - 2 * M
        lead_size = fit_size(scene["lead"], maxw, 152, 92)
        tail_size = fit_size([scene["tail"]], maxw, 52, 36, style="Regular")
        sub_font = sans(23)
        sub_lines = wrap(scene["sub"], sub_font, maxw) if scene["sub"] else []

        lead_h = lead_size * 1.02 * len(scene["lead"])
        block = 30 + 22 + lead_h + 20 + tail_size * 1.2 + (24 + 31 * len(sub_lines) if sub_lines else 0)
        y = TEXT_TOP + max(0, (TEXT_BOTTOM - TEXT_TOP - block) / 2)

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
    # optional short cross-dissolve right at a cut (off by default: line art double-exposes)
    prev_i = i - 1 if CUT > 0 else -1
    if prev_i >= 0 and SCENES[prev_i]["art"] is not None and (t - starts[i]) < CUT / 2:
        w_prev = 0.5 - (t - starts[i]) / CUT          # 0.5 -> 0
        img_prev = plate_frame(SCENES[prev_i], 1.0)
        plate = img_prev if plate is None else Image.blend(img_prev, plate, 1 - w_prev)
    if CUT > 0 and i + 1 < len(SCENES) and SCENES[i + 1]["art"] is not None and (starts[i] + sc["dur"] - t) < CUT / 2:
        w_next = 0.5 - (starts[i] + sc["dur"] - t) / CUT   # 0.5 -> 0
        img_next = plate_frame(SCENES[i + 1], 0.0)
        if plate is not None:
            plate = Image.blend(img_next, plate, 1 - w_next)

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
        lo, hi, bad = pan_bounds(sc)
        flag = "" if not bad else f"  ⚠ outside [{lo:.3f}, {hi:.3f}]: {bad}"
        print(f"scene {k + 1}: pan allowed [{lo:.3f}, {hi:.3f}]{flag}")

    _, total = compose(0.0)
    n = int(round(total * FPS))
    print(f"{n} frames · {total:.2f} s · {W}×{H} @ {FPS} fps")

    for k in range(n):
        img, _ = compose(k / FPS)
        img.save(os.path.join(frames_dir, f"f{k:04d}.jpg"), quality=95, subsampling=0)

    out = os.path.join(HERE, "reel-01-jazz-kissa-eagle.mp4")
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
