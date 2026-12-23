# Post 06 · LOCK — Kagizen Yoshifusa, Kyoto (Shijo Honten) · "The Unhurried Hour"

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-23 10:15 KST** · **Status: BUILT — owner-approved under D-030 / D-048 (Thu 24 Dec 2026 slot); nothing published, nothing scheduled.**
**Queue ids:** `post-07` carousel (Thu 24 Dec 2026, 12:30 KST slot) · `reel-07` Reel (19:30 KST). Folder number **06** = the sixth carousel built (after post-05 Café Sperl); the Drowsy #1–#3 batch lives in `batch-drowsy-*` and does not use this numbering.
**Slot:** Thu 24 Dec 2026 — a normal Thursday; the house's 12 Dec 2026 notice says all three shops are open through 31 Dec with hours unchanged (the only special day near the slot is Mon 28 Dec, after our slot).
**Format:** single-subject editorial magazine spotlight (`D-016`) — **typography only, 11 slides, 1080×1350 (4:5), pure `#FFFFFF`**, built to the locked `D-031` template and the approved 22–25 Dec batch (`D-030`: 0 image-generation quota, no AI illustrations; `D-048`; `D-049`).
**Rules applied:** `D-006` English · `D-007` organic, accurate, no misleading claims · `D-011` Muse publishes, Pickle never touches `@cavinpress` · `D-016` single subject · `D-025` an unhurried hour, not luxury · `D-026` checked date from #5 · `D-028` day-before holiday-hours re-check · `D-034` 3-source cross-verification, official first, URL + checked date · `D-040` footer `Sources verified · Dec 2026`, no internal agent name · `D-044` / `D-049` locked Reel first-frame two lines · `D-045` one post + one reel a day · `D-055` / `D-056` four caption-only notes.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| 11 slides, 1080×1350 (4:5), JPEG q92 | `slides/01-cover.jpg` … `slides/11-the-last-page.jpg` | upload in this order |
| One-page review sheet | `slides/contact-sheet.jpg` (byte-identical copy: `slides/preview-sheet.jpg`) | 11-up, filenames read from disk · 1304×1353 |
| Source of truth for every word and figure | `slides/build_slides.py` | re-run to re-render; needs Pillow + EB Garamond (in `slides/fonts/`) |
| Caption, verbatim (no-link) | `caption-nolink.md` | **1,942 characters** (limit 2,200) · 5 hashtags · `Sources:` · zero URL/domain · zero Korean |
| Official-first 3-source re-check (2026-12-23) | `RECHECK.md` | official URL + checked date per fact, independent sources, official-silence notes, no mismatch |
| This sheet | `LOCK.md` | alt text, numbers, sources, gate |

**Design:** pure white `#FFFFFF`; black EB Garamond display and text with small Liberation Sans tracked labels; one oxblood accent; hairline rules. **Typography only — no illustration, no photo, no logo, no face** (`D-030`: 0 image-generation quota for the 22–25 Dec batch; the visual model is `drafts/post-05-cafe-sperl-vienna/`).

---

## 2 · Slide order and alt text

| # | File | Alt text (paste with the image) |
| --- | --- | --- |
| 01 | `slides/01-cover.jpg` | White typographic cover: “Kagizen Yoshifusa”, “Shijo Honten · Gion, Kyoto · since the Kyōhō era (1716–1736)”, a large “¥1,600” with “≈ $9.93”, the line “Kuzukiri — kudzu noodles, made to order.”, and hours Mon closed · tea room 10:00–18:00 with the 12 Dec 2026 house notice |
| 02 | `slides/02-the-house.jpg` | White typographic card “01 · The house”: a large “1716–1736”, the line “The Kyōhō era — Kagizen Yoshifusa has been making sweets in Gion since the mid-Edo period.” and a note that the building was rebuilt in 1998 |
| 03 | `slides/03-the-dish.jpg` | White typographic card “02 · The dish”: a large “¥1,600”, the line “Kuzukiri — silky, translucent kudzu noodles, served chilled in iced water.” and a note on Yoshino kudzu from Nara |
| 04 | `slides/04-the-method.jpg` | White typographic card “03 · The method”: a large “To order”, the line “Every bowl is made after you order — kuzu and water, cooked, cooled and cut into strips.” and a note that only kudzu and water go into the noodle |
| 05 | `slides/05-the-menu.jpg` | White typographic card “04 · The menu”: a large “¥1,530”, the line “Jo-namagashi & drink set — a seasonal fresh sweet with matcha or iced matcha.” and a row for warabi mochi ¥1,400, matcha ¥850, iced matcha ¥850, and Oct–Mar kibi mochi zenzai · oshiruko ¥1,400 |
| 06 | `slides/06-the-room.jpg` | White typographic card “05 · The room”: a large “1998”, the line “The building was rebuilt in 1998 — a Gion shop since the Kyōhō era (1716–1736).” and a note on the sweets counter at the front and the tea room at the back |
| 07 | `slides/07-the-warabi-mochi.jpg` | White typographic card “06 · The warabi mochi”: a large “¥1,400”, the line “Warabi mochi — bracken-starch jelly dusted with soybean flour, with brown sugar syrup.” and a note that tea-room items cannot be taken out (house FAQ) |
| 08 | `slides/08-winter.jpg` | White typographic card “07 · Winter”: a large “Oct–Mar”, the line “Kibi mochi zenzai and oshiruko — two warm azuki soups, October to March only.” and a note that both are ¥1,400 |
| 09 | `slides/09-the-hours.jpg` | White typographic card “08 · The hours”: a large “17:30”, the line “Tea room 10:00–18:00, last order 17:30 — closed Mondays (next weekday if a holiday).” and a note on the sweets counter 9:30–18:00 and the 12 Dec 2026 house notice |
| 10 | `slides/10-what-it-costs.jpg` | White typographic card “09 · What it actually costs”: a large “¥2,450” for a kuzukiri and a bowl of matcha, then rows Kuzukiri ¥1,600 ≈ $9.93, Jo-namagashi & drink set ¥1,530 ≈ $9.49, Warabi mochi ¥1,400 ≈ $8.69, Matcha hot or iced ¥850 ≈ $5.27, Kuzukiri + matcha ¥2,450 ≈ $15.20, with the ECB rate line |
| 11 | `slides/11-the-last-page.jpg` | Closing card “The bowl, priced.” with the Kagizen Yoshifusa Shijo Honten address, Gion-Shijo Station Exit 7, phone 075-561-1818, tea room hours, closed day, the 12 Dec 2026 house notice, “Send this to the friend you'd walk to Gion with.”, “Kagizen Yoshifusa · Kyoto”, “SOURCES VERIFIED · DEC 2026” and “Prices checked 23 Dec 2026” |

---

## 3 · The numbers on the deck (all checked 2026-12-23 — full URLs in `RECHECK.md`)

### Prices — Kagizen Shijo Honten official tea-room menu PDF (all yen, tax included)

| On the deck | JPY | ≈ USD (ECB 17 Dec 2026, USD 1 = ¥161.19) | Cross-check (read 23 Dec 2026) |
| --- | ---: | ---: | --- |
| Kuzukiri | ¥1,600 | $9.93 | official menu PDF (EN + JA) · kyoto-kankou ¥1,600 tax incl. · MUCHU JAPAN 2026-12-13 (1,600 yen) · TheBestJapan (¥1,600) · Tabelog budget band ¥1,000–1,999 |
| Jo-namagashi & drink set | ¥1,530 | $9.49 | official menu PDF · kyoto-kankou (¥1,530 tax incl.) · MUCHU JAPAN · TheBestJapan |
| Warabi mochi | ¥1,400 | $8.69 | official menu PDF · MUCHU JAPAN · TheBestJapan |
| Matcha / iced matcha | ¥850 | $5.27 | official menu PDF · MUCHU JAPAN (Matcha 850) · TheBestJapan (Matcha ¥850) |
| Kibi mochi zenzai (millet zenzai) | ¥1,400 | $8.69 | official menu PDF ("Available from October to March") · MUCHU JAPAN · TheBestJapan · official FAQ (Oct–Mar) |
| Oshiruko (shiruko) | ¥1,400 | $8.69 | official menu PDF · MUCHU JAPAN · TheBestJapan |
| Kuzukiri + matcha | ¥2,450 | $15.20 | arithmetic 1,600 + 850 (both official menu PDF) |

### Hours, house rules and history

| On the deck | Source | Note |
| --- | --- | --- |
| Founded in the Kyōhō era (1716–1736) | official company profile + history page · kyoto-kankou · MUCHU JAPAN · TheBestJapan · Roam Kyoto | 15th-generation head and 1726 sweets box are official + MUCHU only → kept off the slides |
| Building rebuilt in 1998 | official Shijo Honten page (JA/EN) · official history (Heisei 10 full renovation) · MUCHU JAPAN · TheBestJapan | |
| Kuzukiri — silky, translucent kudzu noodles, served chilled in iced water | official menu PDF ("silky, translucent arrowroot noodles") · MUCHU JAPAN · co-trip · Roam Kyoto · Hitorijikan report | |
| Made to order; Yoshino kuzu; kuzu and water only | official source silent · MUCHU JAPAN · co-trip · Roam Kyoto · Hitorijikan report · amakara.jp | marked official-silent in `RECHECK.md` §5 |
| Tea room 10:00–18:00, last order 17:30, may be earlier when busy | official Shijo Honten page (JA/EN) · kyoto-kankou · Tabelog · MUCHU JAPAN · TheBestJapan | last-order caveat is caption-only (D-055) |
| Closed Mondays (next weekday if a holiday) | official Shijo Honten page (JA/EN) · kyoto-kankou · Tabelog · MUCHU JAPAN · TheBestJapan · Roam Kyoto | |
| Sweets counter 9:30–18:00 | official Shijo Honten page · MUCHU JAPAN · Tabelog · TheBestJapan | |
| Tea-room items cannot be taken out | official FAQ · MUCHU JAPAN · co-trip (eat-in only) | |
| Open through 31 Dec with regular hours; Thu 24 Dec normal business day | official year-end notice, published 2026-12-12 · official news list (no newer hours notice; 17 Dec item is fresh sweets only) · Tabelog Tue–Sun schedule | only special day: Mon 28 Dec (after our slot) — not mentioned on the deck |
| 264 Gionmachi Kitagawa, Higashiyama-ku, Kyoto · 075-561-1818 | official Shijo Honten page · official company profile · kyoto-kankou · Tabelog · MUCHU JAPAN · TheBestJapan | |
| Gion-Shijo Station (Keihan), Exit 7 | Tabelog · MUCHU JAPAN · kyoto-kankou (Gion-Shijo station) | walking minutes conflict (3 vs 4–5) → not printed |
| Minimum one order per person | official menu PDF · coco-stores.jp · Khau Gully | **caption only — never on a slide or frame (D-055)** |
| Two syrups — brown sugar (popular) or clear sweet | official menu PDF · MUCHU JAPAN · 和樂web | **caption only** |
| Garden-view seats at the back of the tea room (not every seat) | MUCHU JAPAN · co-trip · amakara.jp · Tabelog visit reports | **caption only** |

### What is deliberately NOT on the cards

- The four caption-only notes (D-055 / D-056): minimum one order per person, last order may be earlier when busy, garden-view seats at the back of the tea room, two syrups.
- No reservations — caption only (D-049).
- No visit claim — “Not a trip we took — every figure is from the house's own pages.”
- No halal claim; no superlative the house does not print; no seasonal sweets prices or seasonal fresh-sweet list.
- No 15th-generation / 1726 box / 62 seats / hammered copper pan details (single- or two-source details; left off).
- No illustration — typography only (`D-030`).

---

## 4 · Caption and hashtags

The exact caption is in `caption-nolink.md`: **1,942 characters** (limit 2,200), **no bio link, no free-card sentence, no URL or domain anywhere**, includes all four locked caption-only notes, the send-to-a-friend close **“Send this to the friend you'd walk to Gion with.”**, ends with **five** hashtags — `#kagizen #kyoto #gion #kuzukiri #cavinmiles` — and carries a `Sources:` section with no domains. SHA-256 `557bd3e141ef…`.

---

## 5 · Publishing gate

- **Owner approval:** subject + price approved under `D-030` (2026-12-18 14:29 KST); batch-approved under `D-048` (2026-12-19 12:54 KST): Thu 24 Dec 2026 slot, carousel 12:30 KST + Reel 19:30 KST (carousel first), no-link default. **Pickle has not touched `@cavinpress`, has not uploaded, and will not** (`D-011`).
- **Muse publishes:** 11 slides in order, `caption-nolink.md` verbatim, alt text from §2, cover = slide 01. Reel at 19:30 KST with `../reel-06-kagizen-yoshifusa/cover-frame1.jpg`.
- **Day-of re-check (D-028 guardrail 1):** official year-end notice of 12 Dec 2026 is current (news list checked 2026-12-23 — no newer hours notice). If a fresh notice appears before the 12:25 KST publish job, re-read the Shijo Honten page first.
- **Time:** built and delivered 2026-12-23 10:15 KST, ahead of the locked 16:00 KST checkpoint (issue #1 `7974159391` / `7974402210`).
