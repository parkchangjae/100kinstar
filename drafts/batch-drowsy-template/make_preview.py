#!/usr/bin/env python3
"""Cavin Press · Drowsy Suitcase painterly template — review sheets.

Usage:
    python3 make_preview.py ../batch-drowsy-01-moon-pillow

Writes:
    <piece>/slides/contact-sheet.jpg   5 slides side by side (review only)
    <piece>/preview-sheet.jpg          5 frames pulled back out of the encoded MP4
                                       at t = 0.40 / 2.50 / 4.70 / 6.60 / 7.90 s
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drowsy_common import load_piece  # noqa: E402

REEL_TIMES = [0.40, 2.50, 4.70, 6.60, 7.90]
GAP = 12
BG = (255, 255, 255)


def contact_sheet(piece_dir):
    names = ["01-cover.png", "02-character-1.png", "03-character-2.png",
             "04-takeaway.png", "05-close.png"]
    tw_, th_ = 400, 500
    sheet = Image.new("RGB", (5 * tw_ + 6 * GAP, th_ + 2 * GAP), BG)
    for i, n in enumerate(names):
        im = Image.open(os.path.join(piece_dir, "slides", n)).convert("RGB")
        im = im.resize((tw_, th_), Image.LANCZOS)
        sheet.paste(im, (GAP + i * (tw_ + GAP), GAP))
    out = os.path.join(piece_dir, "slides", "contact-sheet.jpg")
    sheet.save(out, quality=88, optimize=True)
    print(f"  wrote slides/contact-sheet.jpg  {sheet.size[0]}x{sheet.size[1]}  "
          f"{os.path.getsize(out) // 1024} KB")


def reel_sheet(piece_dir, piece):
    mp4 = os.path.join(piece_dir, piece["reel_file"])
    tw_, th_ = 360, 640
    sheet = Image.new("RGB", (5 * tw_ + 6 * GAP, th_ + 2 * GAP), BG)
    tmp = tempfile.mkdtemp(prefix="drowsy-preview-")
    for i, t in enumerate(REEL_TIMES):
        p = os.path.join(tmp, f"t{i}.png")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", mp4,
                        "-vframes", "1", p], check=True)
        im = Image.open(p).convert("RGB").resize((tw_, th_), Image.LANCZOS)
        sheet.paste(im, (GAP + i * (tw_ + GAP), GAP))
        os.remove(p)
    os.rmdir(tmp)
    out = os.path.join(piece_dir, "preview-sheet.jpg")
    sheet.save(out, quality=90, optimize=True)
    print(f"  wrote preview-sheet.jpg  {sheet.size[0]}x{sheet.size[1]}  "
          f"{os.path.getsize(out) // 1024} KB  (t = {REEL_TIMES})")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    d = os.path.abspath(sys.argv[1])
    piece = load_piece(d)
    contact_sheet(d)
    reel_sheet(d, piece)
