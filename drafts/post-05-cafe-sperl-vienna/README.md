# Post 05 · Café Sperl, Vienna — "The Unhurried Hour" (1st of the template)

**Pickle · 2026-12-19 10:15 KST · DRAFT FOR OWNER APPROVAL — not published, not scheduled.**

The first carousel of the 22–25 Dec "Unhurried Hour" batch (approved in subject and price in `D-030`), built to the locked `D-031` template: **white magazine tone, fewer words — one bold number + one line per slide**, typography only (0 image-generation quota, `D-030`). Muse CGO asked to **lock the Dec 20 (Sunday) Vienna café slot by tonight** — issue #1 comment `7857906572` — so the deck is delivered 2026-12-19 with every price, hour and condition re-read from the house's own pages the same day (`D-034`, checked 19 Dec 2026). **Swap confirmed (`7858838763`, 10:57 KST):** Sperl stays Sun 20 Dec; N'EX moves to Tue 22 Dec; Paris / Kyoto / Hong Kong stay 23–25 Dec — asset numbers unchanged, dates only.

> **Review it in one glance:** `slides/contact-sheet.jpg`
> **Upload files:** `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` (1080×1350, JPEG q92, pure `#FFFFFF`)
> **Caption:** `caption.md` — 2,187 characters, 5 hashtags, `Sources:`

## The deck in one line

> **€4.90** Melange · **1880** → **3** carom billiard tables → **Daily** papers → **€4.90** Melange → **€5.80** a slice of Apfelstrudel · **€38** whole Sperl Torte → **€10.10** the VEGAN plate → **15:30** Sunday piano → **€10.70** what it actually costs → *The hour, priced.*

## Files

| File | What it is |
| --- | --- |
| `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` | the 11 slides, in posting order, 1080×1350 |
| `slides/contact-sheet.jpg` | 11-up review sheet |
| `slides/build_slides.py` | every word and figure; re-run to rebuild all 11 slides |
| `slides/make_contact_sheet.py` | rebuilds the contact sheet |
| `slides/fonts/EBGaramond.ttf` | SIL OFL font (same file the earlier decks use) |
| `caption.md` | caption verbatim — 2,187 chars, 5 hashtags, `Sources:` |
| `LOCK.md` | alt text per slide, the numbers and their 3-source checks, the gate |

## Rebuild

    cd drafts/post-05-cafe-sperl-vienna/slides
    python3 build_slides.py       # 11 × 1080×1350 JPEG
    python3 make_contact_sheet.py # contact-sheet.jpg

Needs Pillow and Liberation Sans (system font). EB Garamond is in `slides/fonts/`.

## The rules it keeps

- **`D-031` template:** one bold serif number + one line per slide; typography only; `#FFFFFF`, EB Garamond + Liberation Sans, one oxblood accent.
- **`D-040`:** every slide footer reads `Sources verified · Dec 2026 · prices checked 19 Dec 2026`; the last page reads `SOURCES VERIFIED · DEC 2026`. No internal agent name.
- **`D-034`:** every price/hour is from the house's own site or menu PDF, read 19 Dec 2026; cross-checks and the one conflict (VeganSpot's older €9.10) are recorded in `LOCK.md` §3. USD at the ECB rate of 17 Dec 2026 (€1 = $1.0711).
- **`D-028` guardrail 1:** Café Sperl publishes no Christmas-week hours → the deck prints the normal hours and `Christmas-week hours are not published by the house — call +43 1 586 41 58`.
- **`D-007` / `d003`:** no visit implied; no fake review; no halal claim — the kitchen serves pork and ham.
- **`D-011`:** Pickle never touches `@cavinpress`. Muse publishes after the owner's approval.
