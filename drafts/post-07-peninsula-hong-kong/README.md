# Post 07 · The Lobby, The Peninsula Hong Kong — "The Unhurried Hour"

**Pickle · 2026-12-24 07:58 KST · BUILT for the owner-approved Fri 25 Dec 2026 slot — not published, not scheduled.**

Queue ids `post-08` (carousel) + `reel-08` (Reel) for **Fri 25 Dec 2026** — 12:30 KST carousel, 19:30 KST Reel (carousel first, `D-045` / `D-048`). Folder number **07** is the seventh carousel built; the Drowsy Suitcase #1–#3 batch is under `batch-drowsy-*`. Built to the locked `D-031` template (white magazine tone, one bold number + one line per slide, typography only — `D-030`: 0 image-generation quota for the 22–25 Dec batch). Every price, hour and fact was checked official-first with independent sources on **2026-12-24** (`D-034`) — full table in `RECHECK.md`, including the separate **Dec 25 Christmas Day holiday-hours & seating check** (Muse `8008564648`).

> **Review it in one glance:** `slides/contact-sheet.jpg` (copy: `slides/preview-sheet.jpg`)
> **Upload files:** `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` (1080×1350, JPEG q92, pure `#FFFFFF`)
> **Caption:** `caption-nolink.md` — 2,169 characters, 5 hashtags, `Sources:`, no link, no URL
> **Reel:** `../reel-07-peninsula-hong-kong/reel-07-peninsula-hong-kong.mp4` — 1080×1920, 30 fps, 9.60 s, silent

## The deck in one line

> **1928** the house → **HK$780** the tea → **HK$260** the menu → **19–26 Dec** the choir → **Strings** the room → **2:30–5** the hours on Christmas Day → **HK$858** the booking → **US$5** the gift → **HK$858** what it actually costs → *The tea, priced.*

## The Dec 25 line

**Christmas Day, 25 December: the Festive Afternoon Tea is served 2:30–5 pm only** — from the hotel's own Festive Afternoon Tea booking page (read 24 Dec 2026), which also gives 1.5-hour seating, one set per guest minimum, and 19–23 & 26 Dec as 2:30–4 pm or 4:30–6 pm. The regular walk-in Lobby tea (2:00–5:30 pm, last order 5:00 pm) is a separate service and is **never** printed as Dec 25 hours. Dec 25 seat availability is `unverified` and kept off the creative.

## Files

| File | What it is |
| --- | --- |
| `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` | the 11 slides, in posting order, 1080×1350 |
| `slides/contact-sheet.jpg` · `slides/preview-sheet.jpg` | 11-up review sheet (same bytes) |
| `slides/build_slides.py` | every word and figure; re-run to rebuild all 11 slides |
| `slides/make_contact_sheet.py` | rebuilds the contact sheet (both filenames) |
| `slides/fonts/EBGaramond.ttf` | SIL OFL font (same file the earlier decks use) |
| `caption-nolink.md` | caption verbatim — 2,169 chars, 5 hashtags, `Sources:` |
| `RECHECK.md` | official-first 3-source re-check, checked 2026-12-24, URL per fact + Dec 25 holiday-hours check |
| `LOCK.md` | alt text per slide, the numbers and their sources, the gate |

## Rebuild

    cd drafts/post-07-peninsula-hong-kong/slides
    python3 build_slides.py        # 11 × 1080×1350 JPEG
    python3 make_contact_sheet.py  # contact-sheet.jpg + preview-sheet.jpg

Needs Pillow and Liberation Sans (system font). EB Garamond is in `slides/fonts/`.

## The rules it keeps

- **`D-031` template:** one bold serif number + one line per slide; typography only; `#FFFFFF`, EB Garamond + Liberation Sans, one oxblood accent.
- **`D-040`:** every slide footer reads `Sources verified · Dec 2026 · prices checked 24 Dec 2026`; the last page reads `SOURCES VERIFIED · DEC 2026`. No internal agent name.
- **`D-034`:** every price/hour is from the hotel's own pages, its menu PDF or its own Festive Afternoon Tea booking page, read 2026-12-24; independent cross-checks and official-silence notes are recorded in `RECHECK.md`.
- **Dec 25 rule (Muse `8008564648`):** holiday hours/seating verified separately from normal hours; official first; normal hours never printed as Dec 25 hours; anything unpublished marked `unverified`.
- **`D-049` / `D-044`:** Reel first-frame lines stay `Festive tea HK$780 + 10% (~$110/person)` / `Nov 21–Dec 30 only`.
- **`D-048` / no-link:** no bio link, no free-card sentence, no URL or domain in the caption; no link in the deck.
- **`D-007`:** no visit implied; no fake review; no halal claim.
- **`D-011`:** Pickle never touches `@cavinpress`. Muse publishes after the owner's approval.
