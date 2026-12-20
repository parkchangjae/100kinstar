#!/usr/bin/env python3
"""Cavin Press · Drowsy Suitcase painterly template — 5-slide 4:5 carousel.

Usage:
    python3 build_carousel.py ../batch-drowsy-01-moon-pillow

Reads <piece>/piece.json and <piece>/art/*.jpg, writes:
    <piece>/slides/01-cover.png          (1080x1350 PNG, pure #FFFFFF ground)
    <piece>/slides/02-character-1.png
    <piece>/slides/03-character-2.png
    <piece>/slides/04-takeaway.png
    <piece>/slides/05-close.png

Template (v1, Dec 2026):
    01 Cover      painting plate + visible "ILLUSTRATION / IMAGINARY SCENE" banner
                  + place kicker + <=6-word meme line + <=6-word contrast line
    02-03 Beats   painting plate (same banner) + kicker + calm low-energy reaction
    04 Takeaway   painting plate + one-line slow-travel packing tip + checklist card
    05 Close      vignette + send-to-a-friend line + fictional-illustration note
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drowsy_common import (  # noqa: E402
    ACCENT, HAIR, INK, MUTED, SOFT, WHITE, accent_of, crop_art, display, draw_label_chip,
    draw_line, fit_lines, fit_sans_lines, load_art, load_piece, sans, tw, wrap,
)

W, H = 1080, 1350
M = 72
HEADER_Y = 50
RULE_Y = 98
FOOT_RULE_Y = 1280
HEAD_TRACK = -1.2


def header(img, piece, accent):
    d = ImageDraw.Draw(img)
    draw_line(d, (M, HEADER_Y), "CAVIN", display(24, "ExtraBold"), INK, tracking=7.0)
    draw_line(d, (W - M, HEADER_Y + 10), piece["header_label"], sans(13.5, True), MUTED,
              tracking=2.2, anchor="ra")
    d.line([(M, RULE_Y), (W - M, RULE_Y)], fill=HAIR, width=1)


def footer(img, piece):
    d = ImageDraw.Draw(img)
    d.line([(M, FOOT_RULE_Y), (W - M, FOOT_RULE_Y)], fill=HAIR, width=1)
    draw_line(d, (M, FOOT_RULE_Y + 16), "CAVIN PRESS · " + piece["header_label"],
              sans(11.5, True), MUTED, tracking=2.0)
    draw_line(d, (W - M, FOOT_RULE_Y + 16), "FICTIONAL ILLUSTRATION · DEC 2026",
              sans(11.5, True), MUTED, tracking=2.0, anchor="ra")


def base_page(piece, accent):
    img = Image.new("RGB", (W, H), WHITE)
    header(img, piece, accent)
    footer(img, piece)
    return img.convert("RGBA")


def paste_plate(page, piece_dir, piece, art_key, box, accent, chip_scale=1.0):
    x, y, w, h = box
    art, fx, fy = load_art(piece_dir, piece, art_key)
    plate = crop_art(art, w, h, fx, fy)
    page.paste(plate, (x, y))
    # hairline frame around the plate
    d = ImageDraw.Draw(page)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=(12, 12, 12, 26), width=1)
    # visible fictional-artwork banner (accent two-line banner by default)
    return draw_label_chip(page, x + 20, y + 20, emphasis=piece.get("label_emphasis", True),
                           accent=accent, scale=chip_scale, label_sub=piece.get("label_sub"))


def print_metrics(tag, end_y):
    print(f"    {tag}: text ends at y={int(end_y)} (footer rule {FOOT_RULE_Y})")


def story_slide(piece_dir, piece, accent, art_key, txt, out_path):
    page = base_page(piece, accent)
    paste_plate(page, piece_dir, piece, art_key, (M, 126, W - 2 * M, 756), accent)
    d = ImageDraw.Draw(page)
    maxw = W - 2 * M
    draw_line(d, (W / 2, 918), txt["kicker"].upper(), sans(16, True), accent,
              tracking=3.4, anchor="ma")
    size, lines = fit_lines(txt["main"], "SemiBold", 68, 44, maxw, 2, tracking=HEAD_TRACK)
    y = 958
    for ln in lines:
        draw_line(d, (W / 2, y), ln, display(size, "SemiBold"), INK,
                  tracking=HEAD_TRACK, anchor="ma")
        y += size * 1.16
    y += 16
    ssize, slines = fit_lines(txt["sub"], "Regular", 34, 26, maxw - 40, 2)
    for ln in slines:
        draw_line(d, (W / 2, y), ln, display(ssize, "Regular"), SOFT, anchor="ma")
        y += ssize * 1.36
    print_metrics(os.path.basename(out_path), y)
    page.convert("RGB").save(out_path, optimize=True)
    return out_path


def takeaway_slide(piece_dir, piece, accent, txt, out_path):
    page = base_page(piece, accent)
    paste_plate(page, piece_dir, piece, "takeaway", (M, 126, W - 2 * M, 560), accent)
    d = ImageDraw.Draw(page)
    maxw = W - 2 * M
    draw_line(d, (W / 2, 722), txt["kicker"].upper(), sans(16, True), accent,
              tracking=3.4, anchor="ma")
    size, lines = fit_lines(txt["main"], "SemiBold", 66, 42, maxw, 2, tracking=HEAD_TRACK)
    y = 762
    for ln in lines:
        draw_line(d, (W / 2, y), ln, display(size, "SemiBold"), INK,
                  tracking=HEAD_TRACK, anchor="ma")
        y += size * 1.16
    # checklist card
    y += 28
    card_w, card_h = 840, 112
    cx0 = (W - card_w) / 2
    d.rounded_rectangle([cx0, y, cx0 + card_w, y + card_h], radius=18, fill=WHITE,
                        outline=INK, width=3)
    bx, by, bs = cx0 + 40, y + (card_h - 44) / 2, 44
    d.rounded_rectangle([bx, by, bx + bs, by + bs], radius=8, outline=INK, width=3)
    # tick mark: one small check inside the box = "pack this"
    d.line([(bx + 10, by + 23), (bx + 19, by + 32), (bx + 35, by + 12)], fill=accent,
           width=4, joint="curve")
    item_size = 40
    while tw(txt["item"], display(item_size, "SemiBold")) > card_w - 150 and item_size > 26:
        item_size -= 2
    draw_line(d, (bx + bs + 30, y + card_h / 2), txt["item"], display(item_size, "SemiBold"),
              INK, anchor="lm")
    y += card_h + 24
    note_size, note_lines = fit_sans_lines(txt["note"], 24, 18, card_w - 20, 2)
    for ln in note_lines:
        draw_line(d, (W / 2, y), ln, sans(note_size), SOFT, anchor="ma")
        y += note_size * 1.40
    print_metrics(os.path.basename(out_path), y)
    page.convert("RGB").save(out_path, optimize=True)
    return out_path


def close_slide(piece_dir, piece, accent, txt, out_path):
    page = base_page(piece, accent)
    # small vignette of the cover painting
    vw = 340
    vx, vy = (W - vw) / 2, 190
    art, fx, fy = load_art(piece_dir, piece, "cover")
    vg = crop_art(art, vw, vw, fx, fy)
    page.paste(vg, (int(vx), int(vy)))
    d = ImageDraw.Draw(page)
    d.rectangle([vx, vy, vx + vw - 1, vy + vw - 1], outline=(12, 12, 12, 30), width=1)

    draw_line(d, (W / 2, 578), piece["header_label"], sans(16, True), accent,
              tracking=3.4, anchor="ma")
    size, lines = fit_lines(txt["send"], "SemiBold", 52, 36, 900, 3, tracking=-1.0)
    y = 624
    for ln in lines:
        draw_line(d, (W / 2, y), ln, display(size, "SemiBold"), INK, tracking=-1.0, anchor="ma")
        y += size * 1.16
    y += 24
    d.line([(W / 2 - 48, y), (W / 2 + 48, y)], fill=accent, width=2)
    y += 28
    draw_line(d, (W / 2, y), txt["signature"], display(38, "SemiBold"), INK, anchor="ma")
    y += 70
    dsize, dlines = fit_sans_lines(txt["disclaimer"], 21, 16, 840, 2)
    for ln in dlines:
        draw_line(d, (W / 2, y), ln, sans(dsize), MUTED, anchor="ma")
        y += dsize * 1.42
    print_metrics(os.path.basename(out_path), y)
    page.convert("RGB").save(out_path, optimize=True)
    return out_path


def build(piece_dir):
    piece = load_piece(piece_dir)
    accent = accent_of(piece)
    out_dir = os.path.join(piece_dir, "slides")
    os.makedirs(out_dir, exist_ok=True)
    s = piece["slides"]
    outputs = []
    outputs.append(story_slide(piece_dir, piece, accent, "cover", s["cover"],
                               os.path.join(out_dir, "01-cover.png")))
    outputs.append(story_slide(piece_dir, piece, accent, "beat1", s["beat1"],
                               os.path.join(out_dir, "02-character-1.png")))
    outputs.append(story_slide(piece_dir, piece, accent, "beat2", s["beat2"],
                               os.path.join(out_dir, "03-character-2.png")))
    outputs.append(takeaway_slide(piece_dir, piece, accent, s["takeaway"],
                                  os.path.join(out_dir, "04-takeaway.png")))
    outputs.append(close_slide(piece_dir, piece, accent, s["close"],
                               os.path.join(out_dir, "05-close.png")))
    for p in outputs:
        im = Image.open(p)
        print(f"  {os.path.basename(p)}  {im.size[0]}x{im.size[1]} {im.mode}  "
              f"{os.path.getsize(p) // 1024} KB")
    return outputs


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    build(os.path.abspath(sys.argv[1]))
