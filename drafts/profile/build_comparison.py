#!/usr/bin/env python3
"""Avatar comparison sheet: espresso (white) vs yacht (white), as Instagram would show them.

Rows: the 1024 original, a 160px circle on IG white, a 44px circle on IG white,
and a 44px circle on IG dark (#121212). Columns are the two candidates in the
order Muse asked for a comparison.
"""
from PIL import Image, ImageDraw, ImageFont
import os

BASE = os.path.dirname(os.path.abspath(__file__))
ESPRESSO = os.path.join(BASE, "cavin-avatar-wallstreet-white.png")
YACHT = os.path.join(BASE, "cavin-avatar-yacht-white.png")
GREEN = os.path.join(BASE, "cavin-avatar-green.png")
OUT = os.path.join(BASE, "avatar-comparison-2026-12-18.jpg")

PANEL = 1240
PAD = 40
CANDIDATES = 3
COL_W = (PANEL - PAD * (CANDIDATES + 1)) // CANDIDATES
ROW_ORIG_H = 560
ROW_C160_H = 220
ROW_C44_H = 110


def circle(img, size):
    img = img.copy()
    w, h = img.size
    side = min(w, h)
    img = img.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))
    img = img.resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(img.convert("RGBA"), (0, 0), mask)
    return out


def ring_luma(img, size):
    """Average luminance of the outer ring of the circular crop — the palette that
    meets Instagram's white background at thumbnail size."""
    c = circle(img, 128)
    px = c.load()
    tot, n = 0, 0
    for y in range(128):
        for x in range(128):
            r, g, b, a = px[x, y]
            if a < 32:
                continue
            dx, dy = x - 63.5, y - 63.5
            d = (dx * dx + dy * dy) ** 0.5
            if d > 50:
                tot += 0.2126 * r + 0.7152 * g + 0.0722 * b
                n += 1
    return tot / max(n, 1)


esp = Image.open(ESPRESSO).convert("RGB")
yac = Image.open(YACHT).convert("RGB")
grn = Image.open(GREEN).convert("RGB")

rows = ROW_ORIG_H + ROW_C160_H + ROW_C44_H + PAD * 4
sheet = Image.new("RGB", (PANEL, rows), (255, 255, 255))
d = ImageDraw.Draw(sheet)


def font(sz, bold=False):
    for name in (("DejaVuSans-Bold.ttf", "DejaVuSans.ttf") if bold else ("DejaVuSans.ttf",)):
        for root in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/dejavu/"):
            p = os.path.join(root, name)
            if os.path.exists(p):
                try:
                    return ImageFont.truetype(p, sz)
                except Exception:
                    pass
    return ImageFont.load_default()


f_head = font(26, True)
f_lab = font(20, True)
f_small = font(17)

y = PAD // 2
d.text((PAD, y), "Cavin avatar · three candidates at Instagram sizes", font=f_head, fill=(20, 20, 20))
y += 46

# column headers
for i, (img, name) in enumerate(((esp, "A · Espresso, white"), (yac, "B · Yacht, white"), (grn, "C · Espresso, deep green"))):
    x = PAD + i * (COL_W + PAD)
    d.text((x, y), name, font=f_lab, fill=(120, 20, 30))
y += 30

# row 1: originals
for i, img in enumerate((esp, yac, grn)):
    x = PAD + i * (COL_W + PAD)
    th = ROW_ORIG_H - 20
    s = img.resize((th, th), Image.LANCZOS)
    sheet.paste(s, (x + (COL_W - th) // 2, y))
y += ROW_ORIG_H

# row 2: 160px circles on white
d.line((PAD, y, PANEL - PAD, y), fill=(220, 220, 220), width=1)
y += 18
d.text((PAD, y), "160px circle on Instagram white", font=f_small, fill=(90, 90, 90))
y += 28
for i, img in enumerate((esp, yac, grn)):
    x = PAD + i * (COL_W + PAD)
    c = circle(img, 160)
    sheet.paste(c, (x + 10, y), c)
    sheet.paste(circle(img, 64), (x + 190, y + 48), circle(img, 64))
y += ROW_C160_H

# row 3: 44px (feed/profile list scale) on white and dark
d.line((PAD, y, PANEL - PAD, y), fill=(220, 220, 220), width=1)
y += 18
d.text((PAD, y), "44px circle on white  ·  on dark #121212", font=f_small, fill=(90, 90, 90))
y += 28
y += 20
for i, img in enumerate((esp, yac, grn)):
    x = PAD + i * (COL_W + PAD)
    c44 = circle(img, 44)
    sheet.paste(c44, (x + 10, y), c44)
    dark = Image.new("RGB", (72, 72), (18, 18, 18))
    sheet.paste(dark, (x + 80, y - 14))
    sheet.paste(c44, (x + 94, y), c44)

sheet.save(OUT, quality=92, subsampling=1)
print("saved", OUT)
print("ring luminance A (espresso):", round(ring_luma(esp, 128), 1))
print("ring luminance B (yacht):   ", round(ring_luma(yac, 128), 1))
print("ring luminance C (green):   ", round(ring_luma(grn, 128), 1))

# upload-ready files
for name, img in (("cavin-avatar-yacht-white", yac), ("cavin-avatar-wallstreet-white", esp), ("cavin-avatar-green", grn)):
    img.resize((320, 320), Image.LANCZOS).save(os.path.join(BASE, name + "-320.jpg"), quality=90)
    img.save(os.path.join(BASE, name + "-upload.jpg"), quality=90)
print("wrote 320px circular-crop previews and 1024 jpg upload twins")
