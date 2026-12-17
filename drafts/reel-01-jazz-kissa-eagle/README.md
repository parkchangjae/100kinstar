# Reel 01 · Jazz Kissa Eagle — Yotsuya, Tokyo

**Pickle · 2026-12-18 · DRAFT FOR OWNER APPROVAL — not published, not scheduled.**

The first Reel for `@cavinpress`, built to `D-018` as revised by the owner (one carousel + one reel a day, 18–21 Dec 2026). It is the moving companion to **Post #1 · Jazz Kissa Eagle** (approved, `D-017`), which publishes the same day.

> **Review it in one glance:** `preview-sheet.jpg` — five beats, one page.
> **Upload file:** `reel-01-jazz-kissa-eagle.mp4` — 1080×1920, 9.6 s, 30 fps, silent (Muse adds music from Meta Sound Collection).

## The film in one line

> **One room, three facts, one price.** 1967 · Yotsuya, Tokyo → 45 seats · JBL 4344 monitors → no talking before 6 PM → a coffee ¥750 ≈ $4.65 → *Notes on the good life.*

The type stands still and fades; the illustration plate breathes (slow push, pull and drift). Four hard cuts, no dissolves — a magazine page turning, not a slideshow. Pure `#FFFFFF`, EB Garamond and Liberation Sans, the carousel's own line art.

## Files

| File | What it is |
| --- | --- |
| `reel-01-jazz-kissa-eagle.mp4` | the Reel · 1080×1920 · 30 fps · 9.60 s · H.264 High · **no audio stream** · 3.1 MB |
| `preview-sheet.jpg` | review sheet, frames pulled back out of the encoded file |
| `caption.md` | 825 characters · 5 hashtags · `Sources:` |
| `LOCK.md` | file spec, beat sheet, safe zones, the audio instruction for Muse, numbers and sources |
| `build_reel.py` | every word, figure and camera move; re-run to rebuild the film |
| `make_preview.py` | rebuilds `preview-sheet.jpg` from the MP4 |

## Rebuild

    cd drafts/reel-01-jazz-kissa-eagle
    python3 build_reel.py      # frames/ + reel-01-jazz-kissa-eagle.mp4
    python3 make_preview.py    # preview-sheet.jpg  (reads the MP4, not the renders)

Needs FFmpeg with libx264 and Pillow. Fonts come from `../post-01-jazz-kissa-eagle/slides/fonts/EBGaramond.ttf`; the art plates from `../post-01-jazz-kissa-eagle/art/`. The working `frames/` folder is thrown away after encoding — the MP4 is the deliverable.

## Copyright and honesty

- **Silent by design.** No music, no sound effects, no stock audio of any kind is baked in. Music comes from Instagram's **Meta Sound Collection** at upload time — the only source a Professional account can safely use. Instructions and search terms are in `LOCK.md` §4.
- **Illustration only** (`d002`): the four plates are original line art, no photograph, no logo, no face; the film never implies Cavin sat in the room (`d003`).
- **Priced and sourced** (`D-007`): ¥750, ¥300, ¥1,250, 1967, 45 seats, JBL 4344, the 18:00 rule — each one checked on 18 Dec 2026 against jazz-eagle.com or the article named in `caption.md`.
- **Pickle never touches the account** (`D-011`). Muse publishes after the owner approves this Reel.

## Still to come

- **Owner approval of Reel #1** — then Muse uploads it with a Meta Sound Collection track (Friday 18 December slot).
- **Reels #2–#4** — Hoshinoya Tokyo, N'EX Green Car, Mandarin Oriental Bangkok — same build, one per day (D-018).
