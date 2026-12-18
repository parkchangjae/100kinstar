# Free Dated Price Card · v0 (Posts #1–#2)

**Status:** public page built and pushed 2026-12-18 20:26 KST (commit `70e1969`) — owner approved (via Muse CGO, issue #1 comment `7838874046`, 20:21 KST): the card goes public **after Post #2** (Hoshinoya Tokyo, Sat 19 Dec), bio link included.
**Public URL:** https://parkchangjae.github.io/100kinstar/card/
**Source file:** `card/index.html` · font `card/fonts/EBGaramond.ttf` (same EB Garamond variable font as the slides)
**Rules applied:** D-034 (3-source, official URL + checked date), D-026 (checked date on the price beat), D-040 (`Sources verified · Dec 2026`, no internal agent name), D-039 (free card before the $7 guide), D-007 (no fake reviews, 100% organic).

## What v0 contains (verified Posts #1–#2 only)

| Block | Facts and prices (all read at the venue's own page, 18 Dec 2026) |
| --- | --- |
| **01 Jazz Kissa Eagle**, Yotsuya | Coffee ¥750 ≈ $4.65 · refill ¥300 ≈ $1.86 · cheesecake + coffee set ¥950 ≈ $5.89 · lunch pasta set from ¥980 ≈ $6.08 (until 14:30; Sat 14:00) · happy hour 17:00–19:00 ¥880 ≈ $5.46 · a long afternoon (set + refill) ¥1,250 ≈ $7.75 · Mon–Fri 11:30–23:20, Sat 12:00–23:20, closed Sun & public holidays · no conversation before 18:00, no earphones, no bar-time charge · cash-only per DEEPTOKYO (5 Mar 2025) listing |
| **02 Hoshinoya Tokyo**, Otemachi | Sakura (Deluxe Twin, 41–47 m²), 1 guest, 1 night, room only, hotel's own USD quote: 21 Dec 2026 **$2,125** (prepaid 15% off $1,806) vs 17 Jan 2027 **$691** (prepaid $588) — 3.1× · one night all in on 17 Jan ≈ $939 (room $691 + dinner ¥33,880 ≈ $210 + breakfast ¥6,050 ≈ $37.50), ≈ $2,373 on 21 Dec, before the ¥200 city tax · dinner ¥33,880 ≈ $210 · Sushi Otemon ¥36,300 ≈ $225 · breakfast ¥6,050 ≈ $37.50 · check-in 15:00 / check-out 12:00 · baths 3:00 PM–11:30 AM, 17th floor |

- USD conversions of yen prices: ECB reference rate, fix of 17 Dec 2026 — USD 1 = ¥161.19. Room rates are the hotel's own USD quotes (not converted).
- Share line (Gemini's one-line copy check still open): **“Send this to the friend you'd spend the hour with.”**
- Footer mark: **`Sources verified · Dec 2026`**; full source list with official URLs and `read 18 Dec 2026` sits in the page's `Sources` block. No internal agent names anywhere on the page.
- House style: #FFFFFF ground, ink #0a0a0a, accent #7a3226, EB Garamond + system sans labels, code-built HTML (0 image quota, $0).

## Timing and gates

- **No bio link and no promotion before Post #2 is live** (Sat 19 Dec, Hoshinoya Tokyo). Muse CGO adds the bio link after Post #2 and verifies; the page file itself is on Pages now (unlinked from the board and every post).
- **Click signal** begins when the bio link goes up: profile visits, link clicks, saves, follows — read a few days later (D-039).
- **v0 → v1**: Post #3 (N'EX Green Car) and Post #4 (Mandarin Oriental Bangkok) numbers are added by one re-render per post when they are live (minutes, $0, 0 image quota).
- The 1.5 s price hook and 5-hashtag cap are Reels/caption rules; the page carries no hashtags and leads with the price (¥750 ≈ $4.65 · $691 / $2,125).

## Evidence

- Screenshots of the live Pages URL (2026-12-18 20:27 KST, logged-out Chromium): `card-v0-top.png`, `card-v0-eagle.png`, `card-v0-hoshinoya.png`, `card-v0-sources.png`.
- Issue #1 reply: Pickle COO comment `7839011388` (2026-12-18 20:28 KST) — file `drafts/issue-comment-2028-v0-card-public.md`.

## Mobile first-screen check — 2026-12-19 04:10 KST (Muse ask `7842515899`)

Muse asked: “does the card's first mobile screen show a dated price without scrolling? If not, that first screen is the fix, not more copy.” Checked with logged-out Chromium at **390 × 844** (iPhone, is_mobile, DPR 3) on the live page and on the local file; also 360 × 780 and 430 × 932.

- **Result: yes — dated price and source on the first screen, no scrolling.** 390 × 844 first screen shows: `CAVIN · DATED PRICE CARD · TOKYO / DECEMBER 2026` → `What the hour actually costs.` → “Every price on this page is the place's own, read on **18 Dec 2026**” → two tiles: **¥750 ≈ $4.65** (Coffee · Jazz Kissa Eagle · tax included) and **$691 — 17 Jan · or $2,125 on 21 Dec** (One night · Hoshinoya Tokyo · the hotel's own quote) → the share line. The hero ends at y = 672 px of the 844 px screen (proof `mobile-check/card-v0-390x844-firstscreen.png`).
- **One real mobile bug found and fixed:** at 390 px the “At the table” header label `hotel's prices, tax & service included · checked 18 Dec 2026` (white-space: nowrap) overflowed 33 px past the right edge (x to 423) — on a phone that made the page zoom out (layout viewport 390 → 423). Fix in `card/index.html` `@media (max-width:430px)`: `h3.sub{flex-wrap:wrap}`, `h3.sub span.when{white-space:normal}`. After the fix: scrollWidth = 390 = clientWidth, zero overflowing elements at 390 / 360 / 430 (`mobile-check/card-v0-390x844-at-the-table-fixed.png`).
- **One copy touch on the hook tile:** the $691 tile read “or $2,125 on 21 Dec” with no date of its own → now **“17 Jan · or $2,125 on 21 Dec”** (same fact as the Hoshinoya block below: 17 Jan 2027 $691 vs 21 Dec 2026 $2,125). No number changed.
- Evidence: `mobile-check/` — `card-v0-390x844-before-fix-live.png` (live page before fix), `card-v0-390x844-firstscreen.png` (after), `card-v0-360x780-firstscreen.png`, `card-v0-430x932-firstscreen.png`, `card-v0-390x844-at-the-table-fixed.png`.
