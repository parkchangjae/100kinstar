#!/usr/bin/env python3
"""Cavin Press · Drowsy Suitcase painterly template — shared drawing helpers.

Used by build_carousel.py, build_reel.py and make_preview.py.

Brand rules baked in here:
  · pure white #FFFFFF ground, Plus Jakarta Sans (SIL OFL, in fonts/) for every
    line — headlines, sublines, tracked labels, body and checklist cards
  · one oxblood accent, hairline rules, tracked labels
  · every artwork plate carries the accent-filled two-line fictional banner
    "ILLUSTRATION / IMAGINARY SCENE" / "FICTIONAL ARTWORK · NOT A REAL HOTEL"
    (template default — piece.json "label_emphasis" defaults to true; an optional
    piece.json "label_sub" replaces the second line, e.g. NOT A REAL TRAIN on #03)
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DISPLAY = os.path.join(HERE, "fonts", "PlusJakartaSans.ttf")
FONT_WEIGHTS = ("ExtraLight", "Light", "Regular", "Medium", "SemiBold",
                "Bold", "ExtraBold")

WHITE = (255, 255, 255)
INK = (12, 12, 12)
SOFT = (50, 46, 42)
MUTED = (112, 106, 99)
HAIR = (212, 208, 200)
ACCENT = (122, 50, 38)

LABEL = "ILLUSTRATION / IMAGINARY SCENE"
LABEL_WARN = "FICTIONAL ARTWORK · NOT A REAL HOTEL"

_fc = {}


def hex_to_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def load_piece(piece_dir):
    with open(os.path.join(piece_dir, "piece.json"), encoding="utf-8") as f:
        return json.load(f)


def accent_of(piece):
    return hex_to_rgb(piece.get("accent", "#7A3226"))


def display(size, weight="Medium"):
    """Plus Jakarta Sans (variable, SIL OFL) at the named weight."""
    if weight not in FONT_WEIGHTS:
        weight = "Regular"
    key = ("d", size, weight)
    if key not in _fc:
        f = ImageFont.truetype(FONT_DISPLAY, size)
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
        _fc[key] = f
    return _fc[key]


def sans(size, bold=False):
    """Small tracked labels — same family, Bold / Regular."""
    return display(size, "Bold" if bold else "Regular")


def tw(text, font, tracking=0.0):
    if not text:
        return 0.0
    return sum(font.getlength(ch) for ch in text) + tracking * (len(text) - 1)


def draw_line(d, xy, text, font, fill=INK, tracking=0.0, anchor="la"):
    """Draw tracked text. anchor[0] l/m/r, anchor[1] a/m/b (same as reel-05)."""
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


def fit_lines(text, weight, start, floor, maxw, max_lines, tracking=0.0):
    """Largest display size whose wrapped text fits maxw in <= max_lines lines.

    text may also be a list of lines: they are kept as written (manual line
    breaks for balanced headlines) and only the size is fitted.
    """
    if isinstance(text, (list, tuple)):
        size = start
        while size > floor and (
            len(text) > max_lines
            or any(tw(ln, display(size, weight), tracking) > maxw for ln in text)
        ):
            size -= 2
        return size, list(text)
    size = start
    while size > floor:
        lines = wrap(text, display(size, weight), maxw, tracking)
        if len(lines) <= max_lines and all(
            tw(ln, display(size, weight), tracking) <= maxw for ln in lines
        ):
            return size, lines
        size -= 2
    return floor, wrap(text, display(floor, weight), maxw, tracking)


def fit_sans_lines(text, start, floor, maxw, max_lines, bold=False, tracking=0.0):
    size = start
    while size > floor:
        lines = wrap(text, sans(size, bold), maxw, tracking)
        if len(lines) <= max_lines and all(
            tw(ln, sans(size, bold), tracking) <= maxw for ln in lines
        ):
            return size, lines
        size -= 1
    return floor, wrap(text, sans(floor, bold), maxw, tracking)


def crop_art(img, out_w, out_h, focus_x=0.5, focus_y=0.5):
    """Crop a source painting to out_w:out_h around a focal point, then resize."""
    sw, sh = img.size
    target = out_w / out_h
    src = sw / sh
    if src > target:
        cw, ch = int(round(sh * target)), sh
        x0 = int(round((sw - cw) * focus_x))
        y0 = 0
    else:
        cw, ch = sw, int(round(sw / target))
        x0 = 0
        y0 = int(round((sh - ch) * focus_y))
    box = (x0, y0, x0 + cw, y0 + ch)
    return img.crop(box).resize((out_w, out_h), Image.LANCZOS)


def load_art(piece_dir, piece, key):
    spec = piece["art"][key]
    path = os.path.join(piece_dir, spec["src"])
    return Image.open(path).convert("RGB"), spec.get("focus_x", 0.5), spec.get("focus_y", 0.5)


def draw_label_chip(page_rgba, x, y, emphasis=True, accent=ACCENT, scale=1.0, label_sub=None):
    """Paint the visible fictional-artwork banner on an RGBA page.

    Template standard (emphasis=True, the default on every piece): accent-filled
    two-line banner, white text — 'ILLUSTRATION / IMAGINARY SCENE' and the second
    line label_sub, or 'FICTIONAL ARTWORK · NOT A REAL HOTEL' when label_sub is
    not set. emphasis=False keeps the older cream-white single-line chip.
    Returns the chip's bounding box (x0, y0, x1, y1).
    """
    s = scale
    if emphasis:
        f1 = sans(int(round(15 * s)), True)
        f2 = sans(int(round(12 * s)), True)
        t1, t2 = LABEL, label_sub or LABEL_WARN
        tr1, tr2 = 2.0, 1.7
        pad_x, pad_y, gap = int(round(16 * s)), int(round(11 * s)), int(round(5 * s))
        w1, w2 = tw(t1, f1, tr1), tw(t2, f2, tr2)
        bw = int(max(w1, w2) + 2 * pad_x)
        a1, d1 = f1.getmetrics()
        a2, d2 = f2.getmetrics()
        bh = int(pad_y * 2 + (a1 + d1) + gap + (a2 + d2))
        layer = Image.new("RGBA", page_rgba.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        d.rounded_rectangle([x, y, x + bw, y + bh], radius=int(10 * s), fill=accent + (247,))
        ty = y + pad_y
        draw_line(d, (x + pad_x, ty), t1, f1, WHITE, tracking=tr1)
        ty += a1 + d1 + gap
        draw_line(d, (x + pad_x, ty), t2, f2, WHITE, tracking=tr2)
        page_rgba.alpha_composite(layer)
        return (x, y, x + bw, y + bh)
    f = sans(int(round(13 * s)), True)
    tr = 2.0
    t = LABEL
    pad_x, pad_y = int(round(14 * s)), int(round(9 * s))
    w = tw(t, f, tr)
    a, dsc = f.getmetrics()
    bw = int(w + 2 * pad_x)
    bh = int(pad_y * 2 + a + dsc)
    layer = Image.new("RGBA", page_rgba.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([x, y, x + bw, y + bh], radius=int(8 * s), fill=(255, 255, 255, 238),
                        outline=(12, 12, 12, 70), width=1)
    draw_line(d, (x + pad_x, y + pad_y), t, f, INK, tracking=tr)
    page_rgba.alpha_composite(layer)
    return (x, y, x + bw, y + bh)
