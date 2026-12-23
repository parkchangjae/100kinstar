# Post 07 · LOCK — The Lobby, The Peninsula Hong Kong · "The Unhurried Hour"

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-24 07:58 KST** · **Status: BUILT — owner-approved under D-030 / D-048 (Fri 25 Dec 2026 slot); nothing published, nothing scheduled.**
**Queue ids:** `post-08` carousel (Fri 25 Dec 2026, 12:30 KST slot) · `reel-08` Reel (19:30 KST). Folder number **07** = the seventh carousel built (after post-06 Kagizen Yoshifusa); the Drowsy #1–#3 batch lives in `batch-drowsy-*` and does not use this numbering.
**Slot:** Fri 25 Dec 2026 — **Christmas Day**. Festive Afternoon Tea on the day: **served 2:30–5 pm** (the hotel's own Festive Afternoon Tea booking page, read 24 Dec 2026); 1.5-hour seating limit; advance reservation with full payment. The regular walk-in Lobby tea (2:00–5:30 pm, LO 5:00 pm) is a separate service and is never printed as Dec 25 hours (Muse `8008564648` / `D-057`).
**Format:** single-subject editorial magazine spotlight (`D-016`) — **typography only, 11 slides, 1080×1350 (4:5), pure `#FFFFFF`**, built to the locked `D-031` template and the approved 22–25 Dec batch (`D-030`: 0 image-generation quota, no AI illustrations; `D-048`; `D-049`).
**Rules applied:** `D-006` English · `D-007` organic, accurate, no misleading claims · `D-011` Muse publishes, Pickle never touches `@cavinpress` · `D-016` single subject · `D-025` an unhurried hour, not luxury · `D-026` checked date from #5 · `D-028` day-before holiday-hours re-check · `D-034` 3-source cross-verification, official first, URL + checked date · `D-040` footer `Sources verified · Dec 2026`, no internal agent name · `D-044` / `D-049` locked Reel first-frame two lines · `D-045` one post + one reel a day · `D-057` owner exception · **Dec 25 Christmas Day hours/seating rule (Muse `8008564648`, locked in `ff56ca5`)**.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| 11 slides, 1080×1350 (4:5), JPEG q92 | `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` | upload in this order |
| One-page review sheet | `slides/contact-sheet.jpg` (byte-identical copy: `slides/preview-sheet.jpg`) | 11-up, filenames read from disk · 1304×1353 · 229,099 bytes |
| Source of truth for every word and figure | `slides/build_slides.py` | re-run to re-render; needs Pillow + EB Garamond (in `slides/fonts/`) |
| Caption, verbatim (no-link) | `caption-nolink.md` | **2,169 characters** (limit 2,200) · 5 hashtags · `Sources:` · zero URL/domain · zero Korean · sha256 `c8388e77…` |
| Official-first 3-source re-check (2026-12-24) | `RECHECK.md` | official URL + checked date per fact, Dec 25 holiday-hours & seating check (§3), `unverified` item (Dec 25 availability), conflicts |
| This sheet | `LOCK.md` | alt text, numbers, sources, gate |

**Design:** pure white `#FFFFFF`; black EB Garamond display and text with small Liberation Sans tracked labels; one oxblood accent; hairline rules. **Typography only — no illustration, no photo, no logo, no face** (`D-030`: 0 image-generation quota for the 22–25 Dec batch; the visual model is `drafts/post-06-kagizen-yoshifusa/`).

**Slide hashes (sha256):**

| Slide | sha256 (short) | Bytes |
| --- | --- | --- |
| 01-cover.jpg | `5969f02b8a1c…` | 118,877 |
| 02-the-house.jpg | `8a326283823b…` | 89,638 |
| 03-the-tea.jpg | `605a633bd77c…` | 91,206 |
| 04-the-menu.jpg | `55c935a7bf0d…` | 115,732 |
| 05-the-choir.jpg | `51fb74233cec…` | 82,190 |
| 06-the-room.jpg | `6d4e9189ee03…` | 95,112 |
| 07-the-hours.jpg | `c21d51ecbc61…` | 91,461 |
| 08-the-booking.jpg | `6fe10549f497…` | 105,594 |
| 09-the-gift.jpg | `71406427b5ad…` | 91,937 |
| 10-what-it-costs.jpg | `78fcbdde27e2…` | 127,620 |
| 11-the-last-page.jpg | `36550853349a…` | 142,434 |
| contact-sheet.jpg = preview-sheet.jpg | `a2d00d46a2ad…` | 229,099 |

---

## 2 · Slide order and alt text

| # | File | Alt text (paste with the image) |
| --- | --- | --- |
| 01 | `slides/01-cover.jpg` | White typographic cover: "The Lobby", "The Peninsula Hong Kong · Salisbury Road, Tsim Sha Tsui · since 1928", a large "HK$780" with "+ 10% service = HK$858" and "≈ $99.57", the line "Festive Afternoon Tea — served 21 Nov–30 Dec 2026 only.", and a note: Christmas Day 25 Dec festive tea served 2:30–5 pm only (hotel booking page), live Christmas choir 19–26 Dec, advance reservation with full payment |
| 02 | `slides/02-the-house.jpg` | White typographic card "01 · The house": a large "1928", the line "The Peninsula Hong Kong opened on 11 December 1928; afternoon tea in The Lobby began with it." and a note that tea was served on fine china while guests danced, the hotel calls itself "The Meeting Point of Hong Kong Society", and The Lobby Strings play from the mezzanine gallery |
| 03 | `slides/03-the-tea.jpg` | White typographic card "02 · The tea": a large "HK$780", the line "The Festive Afternoon Tea — HK$780 a person, plus 10% service; served 21 Nov–30 Dec 2026 only." and a note on the seasonal set and the US$5 per tea to Make-A-Wish International |
| 04 | `slides/04-the-menu.jpg` | White typographic card "03 · The menu": a large "HK$260", the line "Add a glass of The Peninsula Champagne Brut by Deutz — HK$260; free-flow Champagne HK$630." and a row: five savoury bites, three pastries, raisin and plain scones, one pot of The Peninsula Tea Collection |
| 05 | `slides/05-the-choir.jpg` | White typographic card "04 · The choir": a large "19–26 Dec", the line "A live Christmas choir performs in The Lobby with the Festive Afternoon Tea, 19 to 26 December 2026." and a note that Christmas Day, 25 December, sits inside the choir run and the festive tea is served 2:30–5 pm |
| 06 | `slides/06-the-room.jpg` | White typographic card "05 · The room": a large "Strings", the line "The Lobby Strings quartet plays daily from the mezzanine gallery, behind golden balustrades above the room." and a note on the colonnades, gilded ceilings, live jazz and the Christmas tree |
| 07 | `slides/07-the-hours.jpg` | White typographic card "06 · The hours": a large "2:30–5", the line "Christmas Day, 25 December: the Festive Afternoon Tea is served from 2:30 to 5 pm only." and a note: festive seating (hotel booking page) 19–23 & 26 Dec 2:30–4 pm or 4:30–6 pm · 24–25 Dec 2:30–5 pm · 1.5-hour limit; regular walk-in Lobby tea 2:00–5:30 pm (last order 5:00 pm) is a separate service, not the festive set |
| 08 | `slides/08-the-booking.jpg` | White typographic card "07 · The booking": a large "HK$858", the line "With 10% service, the Festive Afternoon Tea is HK$858 a person (≈ $109.53) — paid in full when you book." and a note: advance reservation with full payment; no amendment or cancellation once confirmed; minimum one festive tea set per guest; dietary restrictions at least 7 days ahead |
| 09 | `slides/09-the-gift.jpg` | White typographic card "08 · The gift": a large "US$5", the line "For every Festive Afternoon Tea sold, US$5 goes to Make-A-Wish International — children with critical illnesses in Hong Kong and Macau." and a note that the hotel makes the donation on every festive tea sold (about HK$39) |
| 10 | `slides/10-what-it-costs.jpg` | White typographic card "09 · What it actually costs": a large "HK$858" for the Festive Afternoon Tea with service, then rows Festive Afternoon Tea per person HK$780 ≈ $99.57, 10% service charge HK$78 ≈ $9.96, with service per person HK$858 ≈ $109.53, glass of Champagne Brut by Deutz +HK$260 ≈ $33.19, free-flow Champagne +HK$630 ≈ $80.42, with the note tea + one glass of Champagne HK$1,118 (≈ $142.72) · tea for two with service HK$1,716 (≈ $219.06) and the ECB rate line |
| 11 | `slides/11-the-last-page.jpg` | Closing card "The tea, priced." with The Lobby, The Peninsula Hong Kong G/F Salisbury Road, Tsim Sha Tsui, Kowloon, phone +852 2696 6772, email thelobbyphk@peninsula.com, Festive Afternoon Tea 21 Nov–30 Dec 2026, HK$780 + 10% service (HK$858), advance reservation with full payment, minimum one set per guest, festive seating 19–23 & 26 Dec 2:30–4 pm or 4:30–6 pm, 24–25 Dec 2:30–5 pm, Christmas Day 25 Dec served 2:30–5 pm (hotel booking page, read 24 Dec 2026), "Send this to the friend you'd take to The Lobby.", "The Lobby · The Peninsula Hong Kong", "SOURCES VERIFIED · DEC 2026" and "Prices checked 24 Dec 2026" |

---

## 3 · The numbers on the deck (all checked 2026-12-24 — full URLs in `RECHECK.md`)

### Prices — The Peninsula Hong Kong official Festive Afternoon Tea page, menu PDF and booking page (HKD)

| On the deck | HKD | ≈ USD (ECB 17 Dec 2026, USD 1 = HK$7.8335) | Cross-check (read 24 Dec 2026) |
| --- | ---: | ---: | --- |
| Festive Afternoon Tea, per person | HK$780 | $99.57 | official page O1 · menu PDF O2 · booking page O4 · brochure O5 · Time for Tea HK · Staycation HK · Little Steps Asia · u4get · Away In Style · That Backpacker |
| 10% service charge | HK$78 | $9.96 | official page O1 (10% service charge) · Staycation HK (HK$858 each) |
| With service, per person | HK$858 | $109.53 | official terms + Staycation HK · Little Steps Asia · That Backpacker |
| Glass of Champagne Brut by Deutz | +HK$260 | $33.19 | official menu PDF O2 · Staycation HK |
| Free-flow Champagne | +HK$630 | $80.42 | official menu PDF O2 · Staycation HK |
| Tea + one glass of Champagne | HK$1,118 | $142.72 | arithmetic 858 + 260 (both official) |
| Festive tea for two, with service | HK$1,716 | $219.06 | arithmetic 858 × 2 · Staycation HK (HK$1,716 for two) |
| Donation per tea | US$5 (about HK$39) | — | official page O1 · booking page O4 · Time for Tea HK · Staycation HK · Little Steps Asia · u4get · HKTOYCAR |

### Hours, seating, booking and house facts

| On the deck | Source | Note |
| --- | --- | --- |
| **Christmas Day, 25 Dec: festive tea served 2:30–5 pm** | official Festive Afternoon Tea booking page O4 ("24 – 25 December: served from 2:30 – 5 pm") | VERIFIED official; independent I4 lists the 25 Dec festive tea; no independent outlet prints the exact window (Time for Tea HK 15 Dec: "Not yet published") |
| Festive seating 19–23 & 26 Dec 2:30–4 pm or 4:30–6 pm; 24–25 Dec 2:30–5 pm | official booking page O4 | official only (Staycation HK saw half-hour slots 2:30–4:30 pm on an early-Dec weekday) |
| 1.5-hour seating limit | official booking page O4 | caption + notes |
| Regular walk-in Lobby tea 2:00–5:30 pm, last order 5:00 pm, first come first served; HK$500 min charge | official Lobby page O3 · That Backpacker · Happy Hour HK · The Suite Report | **labelled regular / separate service — never Dec 25 hours** |
| Advance reservation with full payment; cannot be amended or cancelled once confirmed | official page O1 · booking page O4 · Time for Tea HK · Staycation HK · That Backpacker | |
| Minimum one festive afternoon tea set per guest | official booking page O4 | |
| Dietary restrictions at least 7 days ahead; menu pre-ordered | official booking page O4 · menu PDF O2 | caption only; not vegetarian by default; no halal line |
| Live Christmas choir 19–26 Dec 2026 | official page O1 · booking page O4 · brochure O5 · Time for Tea HK · Staycation HK · Little Steps Asia · u4get · HKTOYCAR | |
| Five savoury bites, three pastries, raisin and plain scones, The Peninsula Tea Collection | official menu PDF O2 · Staycation HK | coffee on request (O2, Staycation HK) |
| The Lobby Strings quartet plays daily from the mezzanine gallery | official classic afternoon tea page O8 · Tatler Asia · The Suite Report | live jazz at tea (O3) |
| Opened 11 December 1928 · "The Meeting Point of Hong Kong Society" | O10 (opening date) · O3 / O8 (phrase) · Staycation HK · Wikipedia · HK Brand Museum · Ultimate HK City Guide | |
| G/F, Salisbury Road, Tsim Sha Tsui, Kowloon · +852 2696 6772 · thelobbyphk@peninsula.com | O1 · O3 · O4 · Time for Tea HK · Staycation HK · That Backpacker | |
| Smart casual | O3 · O4 · Staycation HK | full dress-code detail is caption only (the two official pages differ — RECHECK §6) |

### What is deliberately NOT on the cards

- **No regular Lobby tea hours printed as Dec 25 hours** — the Dec 25 line is the festive window from the hotel's own booking page; the regular 2:00–5:30 pm line appears only as a labelled separate service in the note.
- No Dec 25 seat availability / sold-out claim (`unverified` — RECHECK §3).
- No visit claim — "Not a trip we took — every figure is from the hotel's own pages."
- No halal claim; no superlative the hotel does not print; no 76 gargoyles, scone-recipe, chinaware or "first hotel in Hong Kong to serve afternoon tea" lines (official-only or two sources; left off).
- No Christmas Day dinner / brunch prices (out of scope).
- No illustration — typography only (`D-030`).

---

## 4 · Caption and hashtags

The exact caption is in `caption-nolink.md`: **2,169 characters** (limit 2,200), **no bio link, no free-card sentence, no URL or domain anywhere**, includes the Dec 25 festive seating line, the regular-tea distinction, booking notes, dress-code note, the send-to-a-friend close **"Send this to the friend you'd take to The Lobby."**, ends with **five** hashtags — `#thepeninsula #hongkong #thelobby #afternoontea #cavinmiles` — and carries a `Sources:` section with no domains. SHA-256 `c8388e77aaac…`.

---

## 5 · Publishing gate

- **Owner approval:** subject + price approved under `D-030` (2026-12-18 14:29 KST); batch-approved under `D-048` (2026-12-19 12:54 KST): Fri 25 Dec 2026 slot, carousel 12:30 KST + Reel 19:30 KST (carousel first), no-link default; **owner exception under `D-057`** (2026-12-23: Peninsula Dec 25 publishes as the last prepared-queue piece before the Mystery pivot; the no-text Mystery rule does not apply). **Pickle has not touched `@cavinpress`, has not uploaded, and will not** (`D-011`).
- **Muse publishes:** 11 slides in order, `caption-nolink.md` verbatim, alt text from §2, cover = slide 01. Reel at 19:30 KST with `../reel-07-peninsula-hong-kong/cover-frame1.jpg`.
- **Day-of re-check (D-028 guardrail 1):** before the 12:25 KST publish job, re-read the Festive Afternoon Tea page (O1) and the booking page (O4) for any change to the Dec 25 2:30–5 pm window or a closure notice on the Lobby page (O3). If a fresh notice appears, flag it on issue #1 before publishing.
- **Time:** built and delivered 2026-12-24 morning KST, ahead of the locked 20:00 KST deadline (`D-057`).
