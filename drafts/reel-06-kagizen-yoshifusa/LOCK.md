# Reel 06 · LOCK — Kagizen Yoshifusa, Kyoto (Shijo Honten) · "The Unhurried Hour"

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-23 10:20 KST** · **Status: BUILT for the owner-approved Thu 24 Dec 2026 slot (queue id `reel-07`, 19:30 KST) — nothing published, nothing scheduled.**
**Slot:** Thu 24 Dec 2026, 19:30 KST, same day as Post 06 (carousel first, `D-045` / `D-048`). Folder number **06** = the sixth Reel built; the Drowsy Suitcase #1–#3 batch is under `batch-drowsy-*`.
**Format:** moving-magazine Reel, 1080×1920 (9:16), 30 fps, **9.60 s**, silent (Muse adds the music from Meta Sound Collection), H.264 MP4 — **typography only** (`D-030`, 0 image quota).
**Locked rule `D-044` / `D-049`:** first frame 0.00–1.90 s, fully opaque from frame 0, **two lines only** — Line 1 the verified price `¥1,600 (~$10)`, Line 2 `Closed Mon · LO 17:30`. No kicker, no sub-line.
**Locked template `D-031`:** 0.8–1.2 s beat cuts, centred captions.
**Rules applied:** `D-006` English · `D-007` organic / accurate · `D-011` Muse publishes, Pickle never touches `@cavinpress` · `D-025` the hour, not luxury · `D-026` checked date · `D-034` 3-source · `D-040` `SOURCES VERIFIED · DEC 2026`, no internal agent name · `D-055` / `D-056` four caption-only notes (not on any frame).

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready | `reel-06-kagizen-yoshifusa.mp4` | 1080×1920, 30 fps, 9.60 s, H.264 High, **silent** — 317,336 bytes (310 KB) · sha256 `24f82f2a6bb2ae897398db9b8ce95bb30edb1882bc5b79b0f909b4ccf5ac0e2c` |
| The exact first frame | `first-frame-0.00s.png` | frame 0 pulled out of the encoded MP4: `¥1,600 (~$10)` / `Closed Mon · LO 17:30` · 78,206 bytes · sha256 `638c36d5…` |
| Cover image for upload — standard (`D-051`) | `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled out of the encoded MP4 · 1080×1920 JPEG q95 · 65,101 bytes · sha256 `e25067a98277992de6f96ef76e591d9fbe0b5f535ba04b9f8597f203206c7e09` |
| One-page review sheet | `preview-sheet.jpg` | seven beats, frames pulled back out of the encoded MP4 · 3197×962 · 253,833 bytes · sha256 `3ac0e21d…` |
| Source of truth for every word and figure | `build_reel.py` | re-run to re-render (also re-extracts `first-frame-0.00s.png` + `cover-frame1.jpg`) |
| Review-sheet builder | `make_preview.py` | re-extracts frames from the MP4 |
| Caption, verbatim (no-link) | `caption-nolink.md` | 1,555 characters · 5 hashtags · `Sources:` · zero URL/domain · sha256 `041668f4…` |
| Carousel companion | `../post-06-kagizen-yoshifusa/` | 11 slides, caption, `RECHECK.md`, `LOCK.md` with the full source table |

**Design:** pure white `#FFFFFF`; black EB Garamond display with Liberation Sans tracked labels; one oxblood accent for the kicker and the closing rule; the running head `CAVIN` / `REEL 06 · KAGIZEN` on every frame. No illustration plate — type only, centred, cut on the beat.

---

## 2 · File spec — as measured on the finished file

| | |
| --- | --- |
| Container / codec | MP4 · H.264 (`avc1`), High profile, level 4.0 |
| Picture | **1080 × 1920 (9:16)**, `yuv420p`, BT.709, TV range |
| Frame rate / duration | **30 fps** constant · **9.60 s** · 288 frames |
| Audio | **none — there is no audio stream in the file** (§4) |
| Size / bitrate | 317,336 bytes (310 KB) · ≈ 0.26 Mbps (CRF 16, `-preset slow`) |
| Fast start | yes (`+faststart`) |

Cuts sit at 1.90 s · 3.00 s · 4.10 s · 5.20 s · 6.30 s · 7.40 s. First frame (t = 0.00 s) shows both lines of the price beat at full opacity and holds them through 1.70 s (fade-out 1.70–1.90 s).

---

## 3 · Beat sheet

| From | To | On-screen type (centred) |
| --- | --- | --- |
| 0.00 s | 1.90 s | **FIRST FRAME — two lines only:** **¥1,600 (~$10)** · *Closed Mon · LO 17:30* — Line 1 the verified price (official Shijo Honten tea-room menu PDF, Kuzukiri ¥1,600, tax included, read 23 Dec 2026; USD at ECB 17 Dec 2026, USD 1 = ¥161.19 → $9.93), Line 2 the verified hours (official Shijo Honten page: tea room 10:00–18:00, last order 17:30, closed Mondays, next weekday if a holiday; read 23 Dec 2026). No kicker, no sub-line. |
| 1.90 s | 3.00 s | kicker GION, KYOTO · **1716–1736** · *sweets in Gion since the Kyōhō era* |
| 3.00 s | 4.10 s | kicker THE DISH · **Kuzukiri** · *kudzu noodles from Yoshino kuzu* |
| 4.10 s | 5.20 s | kicker THE KITCHEN · **To order** · *kuzu and water, cooked after you order* |
| 5.20 s | 6.30 s | kicker ON THE MENU · **¥1,530** · *seasonal sweet & matcha set* |
| 6.30 s | 7.40 s | kicker THE HOUSE · **1998** · *the building rebuilt · Gion, Kyoto* |
| 7.40 s | 9.60 s | closing card: **CAVIN** · rule · “**Send this to the friend you'd walk to Gion with.**” · accent rule · *Kagizen Yoshifusa, Kyoto* · “Not a trip we took.” · “Prices checked 23 Dec 2026” · **SOURCES VERIFIED · DEC 2026** |

Running head on every frame: `CAVIN` left, `REEL 06 · KAGIZEN` right, hairline under it.
**Safe zones:** top ≈ 250 px and bottom ≈ 450 px are left clear; all ink sits between y ≈ 660 and y ≈ 1230 with a 108 px side margin (the running head at y = 258 sits inside the safe top, as on Reels #1–#5).
**Cover frame:** the first frame — the two-line price hook. `cover-frame1.jpg` (1080×1920 JPEG, 65,101 bytes, extracted from the encoded MP4) is the standard cover file for upload (`D-051`).

---

## 4 · Audio — the file is silent on purpose (copyright gate, `D-007`)

**The MP4 has no audio track at all.** Muse adds the music **from Instagram's own Meta Sound Collection only** at upload — search “koto”, “shakuhachi”, “solo piano”, “quiet acoustic” or “traditional Japanese”, 60–85 BPM, instrumental, no vocals; low and unhurried. Never a track from another source; if the library refuses to load, publish silent and say so on issue #1.

---

## 5 · Caption, hashtags, alt text

- **Caption:** `caption-nolink.md` verbatim — **1,555 characters** (limit 2,200), carries the four locked caption-only notes, the send-to-a-friend close, ends with **five** hashtags `#kagizen #kyoto #gion #kuzukiri #cavinmiles`, and a `Sources:` section with no URLs or domains. No bio link, no free-card sentence.
- **Alt text:**
  > A white moving-magazine page of large black serif type: “¥1,600 (~$10)” over “Closed Mon · LO 17:30”; then “1716–1736 · sweets in Gion since the Kyōhō era”, “Kuzukiri · kudzu noodles from Yoshino kuzu”, “To order · kuzu and water, cooked after you order”, “¥1,530 · seasonal sweet & matcha set”, “1998 · the building rebuilt · Gion, Kyoto”, and the closing card “Send this to the friend you'd walk to Gion with.” · “Kagizen Yoshifusa, Kyoto” · “Prices checked 23 Dec 2026” · “SOURCES VERIFIED · DEC 2026”.
- **Do not** add hashtags to the video itself; the five live in the caption.

---

## 6 · The numbers on screen (all checked 2026-12-23 — full URLs in `../post-06-kagizen-yoshifusa/RECHECK.md`)

| On screen | Source | Note |
| --- | --- | --- |
| ¥1,600 (~$10) | official tea-room menu PDF (Kuzukiri ¥1,600) · kyoto-kankou · MUCHU JAPAN 2026-12-13 · TheBestJapan | tax included; ≈ $9.93 at ECB 17 Dec 2026 (USD 1 = ¥161.19) |
| Closed Mon · LO 17:30 | official Shijo Honten page (JA/EN) · kyoto-kankou · Tabelog · MUCHU JAPAN · TheBestJapan | tea room 10:00–18:00; closed Mondays (next weekday if a holiday); last order may come earlier when busy (caption only) |
| 1716–1736 (Kyōhō era) | official company profile + history · kyoto-kankou · MUCHU JAPAN · TheBestJapan | |
| Kuzukiri · Yoshino kuzu | official menu PDF (kuzukiri, specialty) · MUCHU JAPAN · co-trip · Roam Kyoto · amakara.jp | official source silent on kudzu origin — 3+ independent sources |
| To order · kuzu and water | MUCHU JAPAN · co-trip · Roam Kyoto · Hitorijikan report · amakara.jp | official source silent on method — 3+ independent sources |
| ¥1,530 | official menu PDF (Jo-namagashi & Drink Set) · kyoto-kankou · MUCHU JAPAN · TheBestJapan | matcha or iced matcha |
| 1998 | official Shijo Honten page · official history (Heisei 10 renovation) · MUCHU JAPAN · TheBestJapan | |
| Prices checked 23 Dec 2026 | read date | |
| SOURCES VERIFIED · DEC 2026 | `D-040` | no internal agent name |

**Not claimed anywhere:** no visit, no stay, no meal; no halal claim; no superlative the house does not print; none of the four caption-only notes appears on a frame.

---

## 7 · Publishing gate

- **Owner approval:** subject + price approved under `D-030` (2026-12-18 14:29 KST); batch-approved under `D-048` (2026-12-19 12:54 KST): Thu 24 Dec 2026 slot, 19:30 KST, with Post 06 the same day (carousel first), no-link default. **Pickle has not touched `@cavinpress`, has not uploaded, and will not** (`D-011`).
- **Muse publishes** on `@cavinpress` (`D-011`): upload the MP4, add a Meta Sound Collection track (§4), paste `caption-nolink.md` verbatim, alt text (§5), cover = `cover-frame1.jpg` (frame 1, extracted from the MP4; `D-051`).
- **Time:** built and delivered 2026-12-23 10:20 KST, ahead of the locked 16:00 KST checkpoint (issue #1 `7974159391` / `7974402210`).
