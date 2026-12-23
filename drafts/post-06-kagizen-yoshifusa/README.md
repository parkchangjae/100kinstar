# Post 06 · Kagizen Yoshifusa, Kyoto (Shijo Honten) — "The Unhurried Hour"

**Pickle · 2026-12-23 10:15 KST · BUILT for the owner-approved Thu 24 Dec 2026 slot — not published, not scheduled.**

Queue ids `post-07` (carousel) + `reel-07` (Reel) for **Thu 24 Dec 2026** — 12:30 KST carousel, 19:30 KST Reel (carousel first, `D-045` / `D-048`). Folder number **06** is the sixth carousel built; the Drowsy Suitcase #1–#3 batch is under `batch-drowsy-*`. Built to the locked `D-031` template (white magazine tone, one bold number + one line per slide, typography only — `D-030`: 0 image-generation quota for the 22–25 Dec batch). Every price, hour and fact was checked official-first with 3 sources on **2026-12-23** (`D-034`) — full table in `RECHECK.md`.

> **Review it in one glance:** `slides/contact-sheet.jpg` (copy: `slides/preview-sheet.jpg`)
> **Upload files:** `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` (1080×1350, JPEG q92, pure `#FFFFFF`)
> **Caption:** `caption-nolink.md` — 1,942 characters, 5 hashtags, `Sources:`, no link, no URL
> **Reel:** `../reel-06-kagizen-yoshifusa/reel-06-kagizen-yoshifusa.mp4` — 1080×1920, 30 fps, 9.60 s, silent

## The deck in one line

> **¥1,600** Kuzukiri · **1716–1736** the house → **¥1,600** the dish → **To order** the method → **¥1,530** the menu → **1998** the room → **¥1,400** warabi mochi → **Oct–Mar** winter soups → **17:30** the hours → **¥2,450** what it actually costs → *The bowl, priced.*

## Files

| File | What it is |
| --- | --- |
| `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` | the 11 slides, in posting order, 1080×1350 |
| `slides/contact-sheet.jpg` · `slides/preview-sheet.jpg` | 11-up review sheet (same bytes) |
| `slides/build_slides.py` | every word and figure; re-run to rebuild all 11 slides |
| `slides/make_contact_sheet.py` | rebuilds the contact sheet (both filenames) |
| `slides/fonts/EBGaramond.ttf` | SIL OFL font (same file the earlier decks use) |
| `caption-nolink.md` | caption verbatim — 1,942 chars, 5 hashtags, `Sources:` |
| `RECHECK.md` | official-first 3-source re-check, checked 2026-12-23, URL per fact |
| `LOCK.md` | alt text per slide, the numbers and their sources, the gate |

## Rebuild

    cd drafts/post-06-kagizen-yoshifusa/slides
    python3 build_slides.py        # 11 × 1080×1350 JPEG
    python3 make_contact_sheet.py  # contact-sheet.jpg + preview-sheet.jpg

Needs Pillow and Liberation Sans (system font). EB Garamond is in `slides/fonts/`.

## The rules it keeps

- **`D-031` template:** one bold serif number + one line per slide; typography only; `#FFFFFF`, EB Garamond + Liberation Sans, one oxblood accent.
- **`D-040`:** every slide footer reads `Sources verified · Dec 2026 · prices checked 23 Dec 2026`; the last page reads `SOURCES VERIFIED · DEC 2026`. No internal agent name.
- **`D-034`:** every price/hour is from the house's own site or tea-room menu PDF, read 2026-12-23; independent cross-checks and official-silence notes are recorded in `RECHECK.md`.
- **`D-049` / `D-044`:** Reel first-frame lines stay `¥1,600 (~$10)` / `Closed Mon · LO 17:30`.
- **`D-055` / `D-056`:** the four caption-only notes live in the caption only — not on any slide or frame.
- **`D-048` / no-link:** no bio link, no free-card sentence, no URL or domain in the caption; no link in the deck.
- **`D-007` / `d003`:** no visit implied; no fake review; no halal claim.
- **`D-011`:** Pickle never touches `@cavinpress`. Muse publishes after the owner's approval.
