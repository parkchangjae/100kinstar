#!/usr/bin/env python3
"""Review sheet for Reel 07 — The Lobby, The Peninsula Hong Kong — frames pulled back out of the
encoded MP4, not from the in-memory renders, so what the sheet shows is what the file contains.

Run: python3 make_preview.py   -> preview-sheet.jpg
"""
import os
import shutil
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
MP4 = os.path.join(HERE, "reel-07-peninsula-hong-kong.mp4")

OUT = os.path.join(HERE, "preview-sheet.jpg")

FONT_SERIF = os.path.join(HERE, "..", "post-07-peninsula-hong-kong", "slides", "fonts", "EBGaramond.ttf")
FONT_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

INK = (10, 10, 10)
MUTED = (108, 104, 99)
ACCENT = (122, 50, 38)
HAIR = (208, 204, 198)

# (seconds, label)
SHOTS = [
    (0.95, "0.9 s · PRICE FIRST — TWO LINES ONLY"),
    (2.50, "2.5 s · 1928"),
    (3.60, "3.6 s · THE TEA"),
    (4.70, "4.7 s · THE CHOIR"),
    (5.80, "5.8 s · THE MENU"),
    (6.90, "6.9 s · CHRISTMAS DAY"),
    (8.90, "8.9 s · THE CLOSING CARD"),
]

THUMB_H = 760
THUMB_W = int(THUMB_H * 1080 / 1920)


def frame_at(t, tmpdir):
    out = os.path.join(tmpdir, f"t{t:.2f}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", MP4,
                    "-frames:v", "1", out], check=True)
    return Image.open(out).convert("RGB")


def main():
    tmpdir = tempfile.mkdtemp(prefix="reel-preview-")
    try:
        thumbs = [frame_at(t, tmpdir).resize((THUMB_W, THUMB_H), Image.LANCZOS) for t, _ in SHOTS]
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

    pad = 26
    top = 128
    bottom = 74
    sheet_w = pad + len(thumbs) * (THUMB_W + pad)
    sheet_h = top + THUMB_H + bottom
    sheet = Image.new("RGB", (sheet_w, sheet_h), (255, 255, 255))
    d = ImageDraw.Draw(sheet)

    serif = ImageFont.truetype(FONT_SERIF, 40)
    serif.set_variation_by_name("Bold")
    sans13 = ImageFont.truetype(FONT_SANS_B, 15)
    sans11 = ImageFont.truetype(FONT_SANS, 14)

    d.text((pad, 30), "REEL 07 · THE LOBBY, THE PENINSULA HONG KONG · first-frame two-line price hook (D-044)",
           font=serif, fill=INK)
    d.text((pad, 80), "9.6 s · 1080×1920 (9:16) · 30 fps · H.264 · SILENT — first frame 0.00–1.90 s: "
                      "Festive tea HK$780 + 10% (~$110/person) / Nov 21–Dec 30 only · Muse adds the track from Meta Sound Collection",
           font=sans11, fill=MUTED)
    d.text((sheet_w - pad, 84), "preview only · not published", font=sans11, fill=ACCENT, anchor="ra")

    x = pad
    for img, (t, label) in zip(thumbs, SHOTS):
        sheet.paste(img, (x, top))
        d.rectangle([x, top, x + THUMB_W - 1, top + THUMB_H - 1], outline=HAIR, width=1)
        d.text((x, top + THUMB_H + 16), label, font=sans13, fill=MUTED)
        x += THUMB_W + pad

    sheet.save(OUT, quality=92, subsampling=0)
    print("wrote", OUT, sheet.size)


if __name__ == "__main__":
    main()
