# Reel 07 · LOCK — The Lobby, The Peninsula Hong Kong · "The Unhurried Hour"

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-24 07:58 KST** · **Status: BUILT for the owner-approved Fri 25 Dec 2026 slot (queue id `reel-08`, 19:30 KST) — nothing published, nothing scheduled.**
**Slot:** Fri 25 Dec 2026, 19:30 KST, same day as Post 07 (carousel first, `D-045` / `D-048`). Folder number **07** = the seventh Reel built; the Drowsy Suitcase #1–#3 batch is under `batch-drowsy-*`.
**Format:** moving-magazine Reel, 1080×1920 (9:16), 30 fps, **9.60 s**, silent (Muse adds the music from Meta Sound Collection), H.264 MP4 — **typography only** (`D-030`, 0 image quota).
**Locked rule `D-044` / `D-049`:** first frame 0.00–1.90 s, fully opaque from frame 0, **two lines only** — Line 1 the verified price `Festive tea HK$780 + 10% (~$110/person)`, Line 2 `Nov 21–Dec 30 only`. No kicker, no sub-line.
**Locked template `D-031`:** 0.8–1.2 s beat cuts, centred captions.
**Dec 25 Christmas Day rule (Muse `8008564648`, locked in `ff56ca5`):** the hours beat prints the hotel's own booking-page seating for 25 Dec (`2:30–5` / "Dec 25: festive tea served 2:30–5 pm"); the regular Lobby walk-in tea hours are never printed as Dec 25 hours.
**A+B pilot note (`D-050`):** the one-page character sheet moved to January (status note "character sheet moves to January"), so this Reel is built **price-first** like the accepted Kagizen control (Reel #7) — no meme frame, no `cover-frame2.jpg`.

**Rules applied:** `D-006` English · `D-007` organic / accurate · `D-011` Muse publishes, Pickle never touches `@cavinpress` · `D-025` the hour, not luxury · `D-026` checked date · `D-034` 3-source · `D-040` `SOURCES VERIFIED · DEC 2026`, no internal agent name · `D-049` locked first-frame lines · `D-057` owner exception.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready | `reel-07-peninsula-hong-kong.mp4` | 1080×1920, 30 fps, 9.60 s, H.264 High, **silent** — 342,729 bytes (335 KB) · sha256 `b94c29a88eb7bceeecba651a92eee7dc200920f30f2a0150f1c842da3f208aea` |
| The exact first frame | `first-frame-0.00s.png` | frame 0 pulled out of the encoded MP4: `Festive tea HK$780 + 10% (~$110/person)` / `Nov 21–Dec 30 only` · 70,290 bytes · sha256 `14b4a981…` |
| Cover image for upload — standard (`D-051`) | `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled out of the encoded MP4 · 1080×1920 JPEG q95 · 63,678 bytes · sha256 `8f6b0e7ec1815c0ede3c8c222c3e02d567e2e9cea790421118384788d7bf0bdd` |
| One-page review sheet | `preview-sheet.jpg` | seven beats, frames pulled back out of the encoded MP4 · 3197×962 · 263,635 bytes · sha256 `eb55cf92…` |
| Source of truth for every word and figure | `build_reel.py` | re-run to re-render (also re-extracts `first-frame-0.00s.png` + `cover-frame1.jpg`) |
| Review-sheet builder | `make_preview.py` | re-extracts frames from the MP4 |
| Caption, verbatim (no-link) | `caption-nolink.md` | 2,007 characters · 5 hashtags · `Sources:` · zero URL/domain · sha256 `1c6fa4a9…` |
| Carousel companion | `../post-07-peninsula-hong-kong/` | 11 slides, caption, `RECHECK.md`, `LOCK.md` with the full source table |

**Design:** pure white `#FFFFFF`; black EB Garamond display with Liberation Sans tracked labels; one oxblood accent for the kicker and the closing rule; the running head `CAVIN` / `REEL 07 · PENINSULA` on every frame. No illustration plate — type only, centred, cut on the beat. The first-frame price line is auto-fitted to one line (56 px) because the locked line is 39 characters long; both lines stay inside the 80 px side margins.

---

## 2 · File spec — as measured on the finished file

| | |
| --- | --- |
| Container / codec | MP4 · H.264 (`avc1`), High profile, level 4.0 |
| Picture | **1080 × 1920 (9:16)**, `yuv420p`, BT.709, TV range |
| Frame rate / duration | **30 fps** constant · **9.60 s** · 288 frames |
| Audio | **none — there is no audio stream in the file** (§4) |
| Size / bitrate | 342,729 bytes (335 KB) · ≈ 0.29 Mbps (CRF 16, `-preset slow`) |
| Fast start | yes (`+faststart`) |

Cuts sit at 1.90 s · 3.00 s · 4.10 s · 5.20 s · 6.30 s · 7.40 s. First frame (t = 0.00 s) shows both lines of the price beat at full opacity and holds them through 1.70 s (fade-out 1.70–1.90 s).

---

## 3 · Beat sheet

| From | To | On-screen type (centred) |
| --- | --- | --- |
| 0.00 s | 1.90 s | **FIRST FRAME — two lines only:** **Festive tea HK$780 + 10% (~$110/person)** · *Nov 21–Dec 30 only* — Line 1 the verified price (official Festive Afternoon Tea page: HK$780 per person, +10% service, HK$858 ≈ $109.53; read 24 Dec 2026; USD at ECB 17 Dec 2026, USD 1 = HK$7.8335), Line 2 the verified date condition (official page: available from 21 November to 30 December 2026). No kicker, no sub-line. |
| 1.90 s | 3.00 s | kicker SALISBURY ROAD, HONG KONG · **1928** · *opened 11 December · tea in The Lobby* |
| 3.00 s | 4.10 s | kicker THE TEA · **HK$780** · *a person, + 10% service · festive set* |
| 4.10 s | 5.20 s | kicker THE CHOIR · **19–26 Dec** · *live Christmas choir in The Lobby* |
| 5.20 s | 6.30 s | kicker THE MENU · **HK$260** · *a glass of Champagne Brut by Deutz* |
| 6.30 s | 7.40 s | kicker CHRISTMAS DAY · **2:30–5** · *Dec 25: festive tea served 2:30–5 pm* |
| 7.40 s | 9.60 s | closing card: **CAVIN** · rule · “**Send this to the friend you'd take to The Lobby.**” · accent rule · *The Lobby · The Peninsula Hong Kong* · “Not a trip we took.” · “Prices checked 24 Dec 2026” · **SOURCES VERIFIED · DEC 2026** |

Running head on every frame: `CAVIN` left, `REEL 07 · PENINSULA` right, hairline under it.
**Safe zones:** top ≈ 250 px and bottom ≈ 450 px are left clear; all ink sits between y ≈ 660 and y ≈ 1230 with an 80–108 px side margin (the running head at y = 258 sits inside the safe top, as on Reels #1–#6).
**Cover frame:** the first frame — the two-line price hook. `cover-frame1.jpg` (1080×1920 JPEG, 63,678 bytes, extracted from the encoded MP4) is the standard cover file for upload (`D-051`).

---

## 4 · Audio — the file is silent on purpose (copyright gate, `D-007`)

**The MP4 has no audio track at all.** Muse adds the music **from Instagram's own Meta Sound Collection only** at upload — search "Christmas jazz", "solo piano", "quiet strings" or "warm acoustic", 60–85 BPM, instrumental, no vocals; low and unhurried. Never a track from another source; if the library refuses to load, publish silent and say so on issue #1.

---

## 5 · Caption, hashtags, alt text

- **Caption:** `caption-nolink.md` verbatim — **2,007 characters** (limit 2,200), carries the Dec 25 seating window, the regular-tea distinction, booking and dress-code notes, the send-to-a-friend close, ends with **five** hashtags `#thepeninsula #hongkong #thelobby #afternoontea #cavinmiles`, and a `Sources:` section with no URLs or domains. No bio link, no free-card sentence.
- **Alt text:**
  > A white moving-magazine page of large black serif type: “Festive tea HK$780 + 10% (~$110/person)” over “Nov 21–Dec 30 only”; then “1928 · opened 11 December · tea in The Lobby”, “HK$780 · a person, + 10% service · festive set”, “19–26 Dec · live Christmas choir in The Lobby”, “HK$260 · a glass of Champagne Brut by Deutz”, “2:30–5 · Dec 25: festive tea served 2:30–5 pm”, and the closing card “Send this to the friend you'd take to The Lobby.” · “The Lobby · The Peninsula Hong Kong” · “Prices checked 24 Dec 2026” · “SOURCES VERIFIED · DEC 2026”.
- **Do not** add hashtags to the video itself; the five live in the caption.

---

## 6 · The numbers on screen (all checked 2026-12-24 — full URLs in `../post-07-peninsula-hong-kong/RECHECK.md`)

| On screen | Source | Note |
| --- | --- | --- |
| Festive tea HK$780 + 10% (~$110/person) | official Festive Afternoon Tea page O1 · menu PDF O2 · booking page O4 · independent Time for Tea HK · Staycation HK · Little Steps Asia · u4get | HK$858 ≈ $109.53 at ECB 17 Dec 2026 (USD 1 = HK$7.8335) |
| Nov 21–Dec 30 only | official page O1 · brochure O5 · independent I1–I7 | booking page header "2027" is a typo (RECHECK §6) |
| 1928 · opened 11 December · tea in The Lobby | official O10 (11 Dec 1928) · O3 / O8 · Wikipedia · HK Brand Museum · Staycation HK · Ultimate HK City Guide | |
| HK$780 · a person, + 10% service | same as line 1 | |
| 19–26 Dec · live Christmas choir in The Lobby | official O1 · O4 · O5 · independent I1, I2, I3, I4, I5 | |
| HK$260 · a glass of Champagne Brut by Deutz | official menu PDF O2 · Staycation HK | free-flow HK$630 |
| 2:30–5 · Dec 25: festive tea served 2:30–5 pm | **official Festive Afternoon Tea booking page O4** ("24 – 25 December: served from 2:30 – 5 pm") | independent I4 lists the 25 Dec festive tea; exact window is official-only; regular 2:00–5:30 pm hours NOT printed as Dec 25 hours |
| Prices checked 24 Dec 2026 | read date | |
| SOURCES VERIFIED · DEC 2026 | `D-040` | no internal agent name |

**Not claimed anywhere:** no visit, no stay, no meal; no halal claim; no superlative the hotel does not print; no Dec 25 availability claim; no regular Lobby hours as Dec 25 hours.

---

## 7 · Publishing gate

- **Owner approval:** subject + price approved under `D-030` (2026-12-18 14:29 KST); batch-approved under `D-048` (2026-12-19 12:54 KST): Fri 25 Dec 2026 slot, 19:30 KST, with Post 07 the same day (carousel first), no-link default; owner exception under `D-057` (2026-12-23). **Pickle has not touched `@cavinpress`, has not uploaded, and will not** (`D-011`).
- **Muse publishes** on `@cavinpress` (`D-011`): upload the MP4, add a Meta Sound Collection track (§4), paste `caption-nolink.md` verbatim, alt text (§5), cover = `cover-frame1.jpg` (frame 1, extracted from the MP4; `D-051`).
- **Day-of re-check:** before the 19:25 KST upload, re-read the Festive Afternoon Tea page (O1) and booking page (O4) for any change to the Dec 25 2:30–5 pm window.
- **Time:** built 2026-12-24 morning KST, ahead of the locked 20:00 KST deadline (`D-057`).
