#!/usr/bin/env python3
"""Cavin Press · Drowsy Suitcase painterly template — 9:16 pilot Reel (seamless loop).

Usage:
    python3 build_reel.py ../batch-drowsy-01-moon-pillow

Reads <piece>/piece.json, writes:
    <piece>/<reel_file>.mp4      1080x1920, 30 fps, 8.00 s, silent H.264 (yuv420p, BT.709)
    <piece>/cover-frame1.jpg     frame 1 (t = 0.00 s) pulled from the encoded MP4 (JPEG, 1080x1920)
    <piece>/first-frame-0.00s.png  the same frame as PNG

Beat sheet (8.00 s, loop):
    0.00-1.50  HOOK       frame-1 meme contrast + visible "ILLUSTRATION / IMAGINARY SCENE" banner
    1.50-3.60  CHARACTER  calm, low-energy reaction beat
    3.60-5.80  TAKEAWAY   one slow-travel packing tip
    5.80-7.65  SEND       send-to-a-friend line over the second character beat
    7.65-8.00  LOOP       crossfade back into the frame-1 hook (identical pan phase at t=8.0 and t=0.0)
All beats carry the painting plate, the fictional-artwork banner and the running head.
The MP4 is silent on purpose: music is added from Meta Sound Collection only.
"""
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drowsy_common import (  # noqa: E402
    ACCENT, HAIR, INK, MUTED, SOFT, WHITE, accent_of, crop_art, display, draw_label_chip,
    draw_line, fit_lines, load_art, load_piece, sans,
)

HEAD_TRACK = -1.5

W, H = 1080, 1920
FPS = 30
DUR = 8.0
HEADER_X0, HEADER_X1 = 108, 972
HEADER_Y, RULE_Y = 258, 306
PLATE = (72, 356, 936, 704)          # x, y, w, h
TEXT_X = W / 2
KICKER_Y = 1088
MAIN_Y = 1128

# beat boundaries (seconds): each beat dips to white for 0.15 s between beats
T_AB, T_BC, T_CD, T_DA = 1.50, 3.60, 5.80, 7.75
FADE = 0.15        # fade-out / fade-in over white between beats
FADE_LOOP_OUT = 0.20
FADE_LOOP_IN = 0.20


def header(page, piece):
    d = ImageDraw.Draw(page)
    draw_line(d, (HEADER_X0, HEADER_Y), "CAVIN", display(25, "ExtraBold"), INK, tracking=7.5)
    draw_line(d, (HEADER_X1, HEADER_Y + 8), piece["header_label"], sans(13, True), MUTED,
              tracking=2.4, anchor="ra")
    d.line([(HEADER_X0, RULE_Y), (HEADER_X1, RULE_Y)], fill=HAIR, width=1)


def plate_with_motion(art, zoom, cx, cy):
    """Crop a moving window out of the painting and resize to the plate."""
    sw, sh = art.size
    ratio = PLATE[2] / PLATE[3]
    base_h = min(sh, sw / ratio)
    base_w = base_h * ratio
    cw, ch = base_w / zoom, base_h / zoom
    x0 = cx * sw - cw / 2
    y0 = cy * sh - ch / 2
    x0 = max(0, min(sw - cw, x0))
    y0 = max(0, min(sh - ch, y0))
    box = (int(round(x0)), int(round(y0)), int(round(x0 + cw)), int(round(y0 + ch)))
    return art.crop(box).resize((PLATE[2], PLATE[3]), Image.LANCZOS)


def render_scene(piece, piece_dir, accent, key, texts, art_cache, zoom, cx, cy):
    """Render one beat (white ground + painting plate + chip + text). No running head:
    the running head is drawn once after the beat blend so it never blinks."""
    art = art_cache[key]
    page = Image.new("RGB", (W, H), WHITE).convert("RGBA")
    plate = plate_with_motion(art, zoom, cx, cy)
    page.paste(plate, (PLATE[0], PLATE[1]))
    d = ImageDraw.Draw(page)
    d.rectangle([PLATE[0], PLATE[1], PLATE[0] + PLATE[2] - 1, PLATE[1] + PLATE[3] - 1],
                outline=(12, 12, 12, 26), width=1)
    draw_label_chip(page, PLATE[0] + 20, PLATE[1] + 20,
                    emphasis=piece.get("label_emphasis", True), accent=accent, scale=1.08,
                    label_sub=piece.get("label_sub"))
    d = ImageDraw.Draw(page)
    draw_line(d, (TEXT_X, KICKER_Y), texts["kicker"].upper(), sans(16, True), accent,
              tracking=3.4, anchor="ma")
    size, lines = fit_lines(texts["main"], "SemiBold", 76, 44, W - 2 * 72, 3, tracking=HEAD_TRACK)
    y = MAIN_Y
    for ln in lines:
        draw_line(d, (TEXT_X, y), ln, display(size, "SemiBold"), INK,
                  tracking=HEAD_TRACK, anchor="ma")
        y += size * 1.16
    y += 16
    ssize, slines = fit_lines(texts["sub"], "Regular", 36, 28, W - 2 * 90, 2)
    for ln in slines:
        draw_line(d, (TEXT_X, y), ln, display(ssize, "Regular"), SOFT, anchor="ma")
        y += ssize * 1.36
    return page.convert("RGB"), int(y)


def motion(key, t):
    """Return (zoom, cx, cy) for a scene at absolute time t."""
    if key == "A":
        u = (t % DUR) / DUR
        zoom = 1.02 + 0.07 * (1 - np.cos(2 * np.pi * u)) / 2
        cx = 0.5 + 0.045 * np.sin(2 * np.pi * u)
        cy = 0.5 + 0.010 * np.sin(2 * np.pi * u)
        return float(zoom), float(cx), float(cy)
    spans = {"B": (T_AB, T_BC + FADE, 1), "C": (T_BC, T_CD + FADE, -1), "D": (T_CD, T_DA, -1)}
    start, end, direction = spans[key]
    p = max(0.0, min(1.0, (t - start) / (end - start)))
    e = 0.5 - 0.5 * np.cos(np.pi * p)
    zoom = 1.05 + 0.05 * e
    cx = 0.5 + direction * (e - 0.5) * 0.16
    cy = 0.5 + (e - 0.5) * 0.02 * direction
    return float(zoom), float(cx), float(cy)


def weights(t):
    """Opacity of the active beat over white (one beat at a time; dips to white)."""
    if t < T_AB:
        return [("A", 1.0)]
    if t < T_AB + FADE:
        return [("A", 1 - (t - T_AB) / FADE)]
    if t < T_AB + 2 * FADE:
        return [("B", (t - T_AB - FADE) / FADE)]
    if t < T_BC - FADE:
        return [("B", 1.0)]
    if t < T_BC:
        return [("B", 1 - (t - (T_BC - FADE)) / FADE)]
    if t < T_BC + FADE:
        return [("C", (t - T_BC) / FADE)]
    if t < T_CD - FADE:
        return [("C", 1.0)]
    if t < T_CD:
        return [("C", 1 - (t - (T_CD - FADE)) / FADE)]
    if t < T_CD + FADE:
        return [("D", (t - T_CD) / FADE)]
    if t < T_DA - FADE_LOOP_OUT:
        return [("D", 1.0)]
    if t < T_DA:
        return [("D", 1 - (t - (T_DA - FADE_LOOP_OUT)) / FADE_LOOP_OUT)]
    if t < T_DA + FADE_LOOP_IN:
        return [("A", (t - T_DA) / FADE_LOOP_IN)]
    return [("A", 1.0)]


def build(piece_dir, keep_frames=False):
    piece = load_piece(piece_dir)
    accent = accent_of(piece)
    s = piece["slides"]
    beat_texts = {
        "A": {"art": "cover", "kicker": s["cover"]["kicker"], "main": s["cover"]["main"],
              "sub": s["cover"]["sub"]},
        "B": {"art": "beat1", "kicker": s["beat1"]["kicker"], "main": s["beat1"]["main"],
              "sub": s["beat1"]["sub"]},
        "C": {"art": "takeaway", "kicker": s["takeaway"]["kicker"],
              "main": s["takeaway"]["main"], "sub": s["takeaway"]["reel_sub"]},
        "D": {"art": "beat2", "kicker": "DROWSY SUITCASE",
              "main": s["close"]["reel_send"], "sub": "Illustration / imaginary scene."},
    }
    art_cache = {}
    for k, txt in beat_texts.items():
        art, _, _ = load_art(piece_dir, piece, txt["art"])
        art_cache[k] = art

    # text-end audit (rendered once per beat at rest position)
    for k, txt in beat_texts.items():
        _, end_y = render_scene(piece, piece_dir, accent, k, txt, art_cache, 1.02, 0.5, 0.5)
        print(f"    beat {k}: text ends at y={end_y} (grid-crop bottom 1635, UI-safe floor ~1470)")

    frames_dir = tempfile.mkdtemp(prefix="drowsy-frames-")
    try:
        n = int(round(DUR * FPS))
        print(f"    rendering {n} frames · {DUR:.2f} s · {W}x{H} @ {FPS} fps")
        for k in range(n):
            t = k / FPS
            ws = weights(t)
            key, alpha = ws[0]
            zoom, cx, cy = motion(key, t)
            img, _ = render_scene(piece, piece_dir, accent, key, beat_texts[key],
                                  art_cache, zoom, cx, cy)
            if alpha < 0.9999:
                arr = np.asarray(img, dtype=np.float32)
                arr = arr * alpha + 255.0 * (1.0 - alpha)
                out = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
            else:
                out = img.convert("RGBA")
            header(out, piece)   # running head stays solid through every dip
            out.convert("RGB").save(os.path.join(frames_dir, f"f{k:04d}.jpg"), quality=95,
                                    subsampling=0)

        mp4 = os.path.join(piece_dir, piece["reel_file"])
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
            mp4,
        ]
        subprocess.run(cmd, check=True)
        print(f"    wrote {os.path.basename(mp4)}  {os.path.getsize(mp4) // 1024} KB")

        # pull frame 1 (t = 0.00 s) out of the encoded MP4 -> cover-frame1.jpg + PNG
        png = os.path.join(piece_dir, "first-frame-0.00s.png")
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-i", mp4,
            "-vf", "select=eq(n\\,0)", "-vframes", "1", png,
        ], check=True)
        f1 = Image.open(png).convert("RGB")
        assert f1.size == (W, H), f1.size
        cov = os.path.join(piece_dir, "cover-frame1.jpg")
        f1.save(cov, quality=95, subsampling=0, optimize=True)
        print(f"    wrote cover-frame1.jpg  {f1.size[0]}x{f1.size[1]}  "
              f"{os.path.getsize(cov) // 1024} KB")
    finally:
        if not keep_frames:
            shutil.rmtree(frames_dir, ignore_errors=True)
    return mp4


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    build(os.path.abspath(sys.argv[1]))
