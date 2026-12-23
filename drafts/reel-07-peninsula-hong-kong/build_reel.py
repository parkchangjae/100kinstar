#!/usr/bin/env python3
"""Cavin · Reel 07 — THE LOBBY, THE PENINSULA HONG KONG  ·  "The Unhurried Hour"
Moving-magazine Reel, 1080×1920 (9:16), 30 fps, 9.6 s, silent (music added by Muse from
Meta Sound Collection), H.264 MP4 — typography only, #FFFFFF ground.

Queue ids: reel-08 (Fri 25 Dec 2026, 19:30 KST slot). Folder number 07 = seventh reel built.

Rules applied
  · D-044 first-frame two-line rule — 0.00–1.90 s, fully opaque from frame 0, two lines ONLY:
        Line 1  Festive tea HK$780 + 10% (~$110/person)
                verified price — official Festive Afternoon Tea page (HK$780 per person, +10%
                service charge; HK$858 ≈ $109.53), read 24 Dec 2026; USD at ECB 17 Dec 2026
                (USD 1 = HKD 7.8335)
        Line 2  Nov 21–Dec 30 only
                verified condition — official Festive Afternoon Tea page: available from
                21 November to 30 December 2026
    No kicker, no sub-line. Locked lines (D-049 / D-050), unchanged.
  · Dec 25 Christmas Day rule (Muse 8008564648, locked in ff56ca5): the hours beat prints the hotel's own
    festive booking-page seating for 25 Dec (`2:30–5` / "Dec 25: festive tea served 2:30–5 pm");
    the regular Lobby walk-in tea hours are NOT printed as Dec 25 hours.
  · D-031 app-template rhythm (locked from Reel #5): 0.8–1.2 s beat cuts, centred captions.
  · D-037 Reel #5 A+B close: send-to-a-friend closing card.
  · D-040 closing card `SOURCES VERIFIED · DEC 2026`, no internal agent name.
  · D-026 checked date on the closing card: `Prices checked 24 Dec 2026`.
  · D-030 typography-only — no AI illustration, 0 image-generation quota.
  · D-050 A+B pilot note: the one-page character sheet moved to January (status note), so this
    Reel is built price-first like the accepted Kagizen control (Reel #7); no meme frame.

Run:  python3 build_reel.py          -> frames/ + reel-07-peninsula-hong-kong.mp4
      (then first-frame-0.00s.png + cover-frame1.jpg are pulled from the encoded MP4)
"""
import os
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30
SLUG = "reel-07-peninsula-hong-kong"
LABEL = "REEL 07 · PENINSULA"

HERE = os.path.dirname(os.path.abspath(__file__))
POST = os.path.join(HERE, "..", "post-07-peninsula-hong-kong")
FONT_SERIF = os.path.join(POST, "slides", "fonts", "EBGaramond.ttf")
FONT_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

PAPER = (255, 255, 255)
INK = (10, 10, 10)
SOFT = (48, 46, 44)
MUTED = (108, 104, 99)
ACCENT = (122, 50, 38)
HAIR = (208, 204, 198)

M = 108
SAFE_TOP = 250
SAFE_BOTTOM = 1470
HEADER_Y = 258
RULE_Y = 306

# ----------------------------------------------------------------------------- scene table
# Every beat after the price beat is 1.10 s (D-031: 0.8–1.2 s cuts, centred captions).
# The first beat is the locked 1.90 s two-line price frame; the closing card holds 2.20 s.
SCENES = [
    dict(kicker="", lead=["Festive tea HK$780 + 10% (~$110/person)"], tail="Nov 21–Dec 30 only",
         dur=1.90, fadein=0.0, fadeout=0.20),
    dict(kicker="SALISBURY ROAD, HONG KONG", lead=["1928"], tail="opened 11 December · tea in The Lobby",
         dur=1.10),
    dict(kicker="THE TEA", lead=["HK$780"], tail="a person, + 10% service · festive set",
         dur=1.10),
    dict(kicker="THE CHOIR", lead=["19–26 Dec"], tail="live Christmas choir in The Lobby",
         dur=1.10),
    dict(kicker="THE MENU", lead=["HK$260"], tail="a glass of Champagne Brut by Deutz",
         dur=1.10),
    dict(kicker="CHRISTMAS DAY", lead=["2:30–5"], tail="Dec 25: festive tea served 2:30–5 pm",
         dur=1.10),
    dict(kicker="", lead=[], tail="", dur=2.20, closing=True),
]
# ----------------------------------------------------------------------------- end scene table

FADE_IN = 0.30
FADE_OUT = 0.18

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


def fit_size(lines, maxw, start, floor, style="Bold", tracking=0.0):
    size = start
    while size > floor and any(tw(ln, serif(size, style), tracking) > maxw for ln in lines):
        size -= 2
    return size


def header(layer):
    d = ImageDraw.Draw(layer)
    draw_line(d, (M, HEADER_Y), "CAVIN", serif(27), INK, tracking=7.5)
    draw_line(d, (W - M, HEADER_Y + 8), LABEL, sans(13, True), MUTED,
              tracking=2.4, anchor="ra")
    d.line([(M, RULE_Y), (W - M, RULE_Y)], fill=HAIR, width=1)


def scene_text(scene, t_local, dur):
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

    if scene.get("closing"):                       # closing card — centred, D-037 close + D-040 mark
        rise = int(16 * (1 - min(1.0, t_local / 0.9)))
        cy = 560 + rise
        draw_line(d, (W / 2, cy), "CAVIN", serif(46), INK, tracking=15, anchor="ma")
        d.line([(W / 2 - 96, cy + 108), (W / 2 + 96, cy + 108)], fill=HAIR, width=1)
        send = ["Send this to the friend", "you'd take to The Lobby."]
        size = fit_size(send, W - 2 * 120, 72, 48, style="Medium")
        y = cy + 190
        for ln in send:
            draw_line(d, (W / 2, y), ln, serif(size, "Medium"), INK, anchor="ma")
            y += size * 1.16
        y += 46
        d.line([(W / 2 - 60, y), (W / 2 + 60, y)], fill=ACCENT, width=2)
        y += 44
        draw_line(d, (W / 2, y), "The Lobby · The Peninsula Hong Kong", serif(52, "Medium"), INK, anchor="ma")
        y += 92
        draw_line(d, (W / 2, y), "Not a trip we took.", sans(23), MUTED, anchor="ma")
        draw_line(d, (W / 2, y + 44), "Prices checked 24 Dec 2026", sans(20), MUTED, anchor="ma")
        draw_line(d, (W / 2, y + 90), "SOURCES VERIFIED · DEC 2026", sans(20, True), INK,
                  tracking=2.6, anchor="ma")
    else:
        maxw = W - 2 * 80
        lead = scene["lead"]
        start = 132 if scene["kicker"] == "" else 168
        # floor 44 so the locked 39-character price line fits on one line inside the margins
        size = fit_size(lead, maxw, start, 44, style="Medium", tracking=-1.5)
        tail_font = serif(50, "Regular")
        tail_lines = wrap(scene["tail"], tail_font, maxw - 40) if scene["tail"] else []
        kick = 30 + 22 if scene["kicker"] else 0
        block = kick + size * 1.04 * len(lead) + 26 + 52 * 1.22 * len(tail_lines)
        y = max(SAFE_TOP + 60, min(SAFE_BOTTOM - block - 80, (SAFE_TOP + SAFE_BOTTOM) / 2 - block / 2))
        y = max(360, (H / 2 - block / 2) - 20)
        if scene["kicker"]:
            draw_line(d, (W / 2, y), scene["kicker"].upper(), sans(18, True), ACCENT,
                      tracking=3.2, anchor="ma")
            y += kick
        for ln in lead:
            draw_line(d, (W / 2, y), ln, serif(size, "Medium"), INK, anchor="ma")
            y += size * 1.04
        y += 26
        for ln in tail_lines:
            draw_line(d, (W / 2, y), ln, tail_font, SOFT, anchor="ma")
            y += 52 * 1.22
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

    page = Image.new("RGB", (W, H), PAPER)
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

    # pull frame 1 (t = 0.00 s) out of the encoded MP4 -> first-frame PNG + cover JPEG (D-051)
    png = os.path.join(HERE, "first-frame-0.00s.png")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", out,
        "-vf", "select=eq(n\\,0)", "-vframes", "1", png,
    ], check=True)
    f1 = Image.open(png).convert("RGB")
    assert f1.size == (W, H), f1.size
    cov = os.path.join(HERE, "cover-frame1.jpg")
    f1.save(cov, quality=95, subsampling=0, optimize=True)
    print("wrote cover-frame1.jpg", f1.size, os.path.getsize(cov) // 1024, "KB")


if __name__ == "__main__":
    main()
