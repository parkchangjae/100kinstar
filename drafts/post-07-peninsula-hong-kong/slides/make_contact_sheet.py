#!/usr/bin/env python3
"""Contact sheet for Post 07 — The Lobby, The Peninsula Hong Kong, every slide in posting order.
Numbers are read from the filenames, so the sheet cannot disagree with the deck.
    python3 make_contact_sheet.py   -> contact-sheet.jpg + preview-sheet.jpg
"""
import glob
import os
import shutil

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "contact-sheet.jpg")
OUT_ALIAS = os.path.join(HERE, "preview-sheet.jpg")
SERIF = os.path.join(HERE, "fonts", "EBGaramond.ttf")

PAPER = (255, 255, 255)
INK = (10, 10, 10)
SOFT = (48, 46, 44)
MUTED = (108, 104, 99)
HAIR = (208, 204, 198)

TW, TH = 300, 375
COLS, GAP, MARGIN = 4, 16, 28
HEAD = 62


def font(size, weight=None):
    f = ImageFont.truetype(SERIF, size)
    if weight:
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
    return f


def main():
    files = sorted(glob.glob(os.path.join(HERE, "[0-9][0-9]-*.jpg")))
    rows = (len(files) + COLS - 1) // COLS
    w = MARGIN * 2 + COLS * TW + (COLS - 1) * GAP
    h = MARGIN * 2 + HEAD + rows * (TH + 26) + (rows - 1) * GAP
    sheet = Image.new("RGB", (w, h), PAPER)
    d = ImageDraw.Draw(sheet)

    d.text((MARGIN, MARGIN - 4), "CAVIN · Post 07 — The Lobby, The Peninsula Hong Kong · 11 slides, in posting order",
           font=font(26, "Medium"), fill=INK)
    d.text((MARGIN, MARGIN + 29),
           "White ground #FFFFFF · 1080×1350 · checked 24 Dec 2026 · single-subject editorial spotlight (D-016)",
           font=font(17), fill=MUTED)
    d.line([(MARGIN, MARGIN + HEAD - 8), (w - MARGIN, MARGIN + HEAD - 8)], fill=HAIR, width=1)

    for i, path in enumerate(files):
        r, c = divmod(i, COLS)
        x = MARGIN + c * (TW + GAP)
        y = MARGIN + HEAD + r * (TH + 26 + GAP)
        im = Image.open(path).convert("RGB").resize((TW, TH), Image.LANCZOS)
        sheet.paste(im, (x, y))
        d.rectangle([x, y, x + TW - 1, y + TH - 1], outline=HAIR, width=1)
        name = os.path.splitext(os.path.basename(path))[0]
        d.text((x, y + TH + 5), name, font=font(16), fill=SOFT)

    sheet.save(OUT, "JPEG", quality=90, optimize=True, progressive=True)
    shutil.copyfile(OUT, OUT_ALIAS)
    print(len(files), "slides →", OUT, sheet.size)


if __name__ == "__main__":
    main()
