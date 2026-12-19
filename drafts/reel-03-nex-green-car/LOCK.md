# Reel 03 · LOCK — Narita Express, Green Car  ·  v2 RE-CUT (price-first first frame)

**Prepared by:** Pickle · **v1 2026-12-18 KST · v2 re-cut 2026-12-19 05:10 KST** · **Status: DRAFT — owner approval required — nothing published, nothing scheduled.**
**Format:** moving-magazine Reel (`D-018` as revised: one carousel + one reel a day). It pairs with **Post #3 · N'EX Green Car** (`D-020`, approved), the carousel that goes out the same day, Sun 20 Dec 2026.
**v2 change (Muse CGO `7851772112`; locked first-frame rule `7840329652` / D-044, same build as Reel #2 v2):** the price beat is now the first frame — 0.00–1.90 s, fully opaque from frame 0, two lines only: **¥3,910 (~$24)** / **¥770 over Ordinary · same price all year**. No kicker, no sub-line on that beat. The closing card now carries `SOURCES VERIFIED · DEC 2026` (`D-040`).
**Rules applied:** `D-006` English, `D-007` organic / accurate / no misleading claims, `D-011` Muse publishes and Pickle never touches `@cavinpress`, `d002` illustration only, `d003` Cavin never claims a visit.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready (v2) | `reel-03-nex-green-car.mp4` | 1080×1920, 30 fps, 9.6 s, H.264, **silent** — 6.6 MB · sha256 `32255762…` |
| The exact first frame | `first-frame-0.00s.png` | frame 0 pulled out of the MP4: `¥3,910 (~$24)` / `¥770 over Ordinary · same price all year` |
| The cover image for upload — standard (`D-051`, D-050 extension) | `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled out of the encoded MP4 · 1080×1920 JPEG · 260,668 bytes · sha256 `54fe0d82…` — cover-file standard for every reel, not only pilots (Muse CGO `7874587279`) |
| One-page review sheet | `preview-sheet.jpg` | five beats, frames pulled back out of the encoded MP4 |
| Source of truth for every word, figure and camera move | `build_reel.py` | re-run to re-render the whole film |
| Review-sheet builder | `make_preview.py` | re-extracts frames from the MP4 and rebuilds the sheet |
| Caption, verbatim | `caption.md` | 1,538 characters, 5 hashtags, `Sources:` included |
| Illustration plates | `../post-03-nex-green-car/art/01-nex-platform.png`, `04-tokyo-platform.png`, `02-green-car.png`, `05-window-seat.png` | the carousel's own original line art — no photo, no logo, no face |
| Research behind every number | `../../research/post-03-nex-green-car-2026-12-18.md` | sources read 18 Dec 2026 |

**Design:** pure white `#FFFFFF` throughout; black EB Garamond display (Bold) with EB Garamond Regular and small Liberation Sans tracked labels; one oxblood accent for the kicker and the closing rule; hairline frame on every illustration plate. The plate breathes (slow push, pull and drift), the type stays still and fades in and out. Same build as Reels #1 and #2.

---

## 2 · File spec — as measured on the finished file

| | |
| --- | --- |
| Container / codec | MP4 · H.264 (`avc1`), High profile, level 4.0 |
| Picture | **1080 × 1920 (9:16)**, `yuv420p`, BT.709, TV range |
| Frame rate / duration | **30 fps** constant · **9.60 s** · 288 frames |
| Audio | **none — there is no audio stream in the file** (see §4) |
| Size / bitrate | 6,919,408 bytes (6.6 MB) · ≈ 5.8 Mbps (CRF 16, `-preset slow`) |
| Fast start | yes (`+faststart`, so it starts streaming immediately) |

Checks run: full-file decode without errors; 288 frames decode cleanly; the four hard cuts sit at 1.90 s, 3.60 s, 5.30 s, 7.00 s. First frame (t = 0.00 s) shows both lines of the price beat at full opacity and holds them unchanged through 1.70 s (fade-out runs 1.70–1.90 s).

---

## 3 · Beat sheet — what is on screen, and when

| From | To | Plate | On-screen type | Camera |
| --- | --- | --- | --- | --- |
| 0.00 s | 1.90 s | `05-window-seat` | **FIRST FRAME — two lines only:** **¥3,910 (~$24)** · *¥770 over Ordinary · same price all year* — Line 1 the verified price (JR East fare table, adult, one way, fare + limited express, Narita Airport → Tokyo; USD at ECB 17 Dec 2026, ¥161.19), Line 2 the cost condition (the Green Car is ¥770 more than the ¥3,140 ordinary seat; the fare is the same price all year — no peak season). No kicker, no sub-line. Full opacity from frame 0; fade-out 1.70–1.90 s. | drift from the table to the window |
| 1.90 s | 3.60 s | `01-nex-platform` | kicker THE TRAIN · **Car 6** · *Narita Express · the Green Car* · “Two of the twelve cars. Every seat reserved.” | slow push past the nose and the suitcase |
| 3.60 s | 5.30 s | `04-tokyo-platform` | kicker THE RUN · **53 min** · *Narita Airport to Tokyo Station* · “Fastest run, no changes. About two an hour.” | lateral drift along the platform, clock to escalator |
| 5.30 s | 7.00 s | `02-green-car` | kicker THE SEAT · **28 seats** · *Leather, four to a row, 1,160 mm pitch* · “The ordinary car gives you 1,020 mm.” | pull back down the aisle |
| 7.00 s | 9.60 s | white card | **CAVIN** · rule · **Notes on the good life.** · accent rule · “Illustrations, not a trip we took.” / “Prices checked 18 Dec 2026” / **SOURCES VERIFIED · DEC 2026** | hold, with a 16 px settle |

Running head on every frame: `CAVIN` left, `REEL 03 · N'EX GREEN CAR` right, hairline under it.

**Safe zones (Instagram Reels, 1080×1920):** the top ≈ 250 px carries the Reels header and the status bar; the bottom ≈ 450 px carries the caption, username, audio line and the action buttons. **Measured on the finished v2 file, all ink sits between y = 267 and y = 1442**, with a side margin of 108 px (10 % of the width) — nothing important can be covered by the UI. The illustration plate sits between y = 340 and y = 1072.

**Cover frame:** the first frame — the window-seat plate with `¥3,910 (~$24)` / `¥770 over Ordinary · same price all year` — is what Instagram picks by default, and it is the price-first hook.

**v1 → v2 record:** v1 (`53cc42c5…`, 7,292,100 bytes) was the approved D-024 cut with THE TRAIN first and the price beat at 5.60 s. It was replaced in place on 19 Dec 05:10 KST so the same URL serves the compliant cut; v1 remains in git history.

---

## 4 · Audio — the file is silent on purpose (copyright gate, `D-007`)

**The MP4 has no audio track at all.** That is deliberate: nothing in this repository can carry a track that Instagram would flag or mute.

**Muse, when you upload:** add the music **from Instagram's own Meta Sound Collection only** — in the Reels editor, tap the audio / music icon and pick from the in-app library (these are cleared for commercial use on a Professional account). Suggestions that fit the film:

- search **“lo-fi acoustic”**, **“acoustic guitar”**, **“travel lo-fi”**, or **“soft piano percussion”**; 70–95 BPM, warm, instrumental, no vocals
- a train-window feel: light and forward-moving, one steady groove under the four cuts rather than a drop
- keep the level polite — the film is about a quiet hour, not a party

**Do not** add music from any other source (a song from a music app, a stock track downloaded elsewhere, a station announcement or door chime from a stock library): a licensed track gets a Professional account's audio swapped or muted, and a muted Reel is worse than no Reel. If the sound library refuses to load, publish with the file as it is — silent — and tell us on issue #1 rather than pulling music in from outside.

---

## 5 · Caption, hashtags, alt text

- **Caption:** `caption.md` verbatim — **1,538 characters** (limit 2,200), ends with **five** hashtags `#naritaexpress #greencar #japantrain #tokyo #slowluxury`, and carries a `Sources:` section.
- **Alt text (paste into “Write alt text” if the field is offered):**
  > A white moving-magazine page: a window seat looking out over fields and hills with a coffee cup and an open notebook; then an airport express standing at an underground platform with a wheeled suitcase, a Tokyo platform with a station clock and escalator, and a first-class carriage with four leather seats to a row. Type reads “¥3,910 (~$24) · ¥770 over Ordinary · same price all year”, “Car 6 · Narita Express, the Green Car”, “53 min · Narita Airport to Tokyo Station”, “28 seats · Leather, four to a row, 1,160 mm pitch”, and “Notes on the good life.”
- **Do not** add hashtags to the video itself; the five live in the caption.

---

## 6 · The numbers on screen (all checked 2026-12-18)

| On screen | Source | Note |
| --- | --- | --- |
| Car 6 · the Green Car | JR East N'EX pages (EN & JA, updated 14 Mar 2026) | Green Car at the airport end; car 12 when two sets run coupled |
| Two of twelve cars | JR East | 2 Green Cars in the 12-car formation |
| Every seat reserved | JR East | all-reserved train |
| 53 min · Narita Airport → Tokyo Station | JR East timetable, December 2026 | fastest run of the day |
| 28 seats · four to a row · 1,160 mm pitch | JR East · E259 formation record | 7 rows of 4; ordinary car 1,020 mm |
| ¥3,910 Green / ¥3,140 Ordinary / ¥770 | JR East fare table | adult, one way, fare + limited express charge combined; same price all year |
| ≈ $24 / $19.50 / $4.8 | ECB 17 Dec 2026, USD 1 = ¥161.19 | conversion only; JR East prices in yen |
| ¥5,200 round trip ≈ $32, saves ¥1,080 (caption only) | JR East N'EX TOKYO Round Trip Ticket page | 14 days, foreign passports; fare part only |

**Correction carried in:** the earlier brief's “¥3,840 / ¥3,910” is wrong on the first number — JR East prints **¥3,140 ordinary**. The deck and the Reel use ¥3,140 throughout.

**Not claimed anywhere:** no ride, no booking, no visit; no “best airport train” or “cheapest first class” claim; no food or trolley claim; no Wi-Fi speed claim; no fare split (the third-party tables disagree in December 2026).

---

## 7 · Publishing gate

- **Owner approval of this specific Reel is required** (`D-011`, same rule as each post). Until then it is a draft in a public repository and nothing else.
- **Muse publishes** on `@cavinpress` (`D-011`): upload `reel-03-nex-green-car.mp4`, add the track from Meta Sound Collection (§4), paste `caption.md` verbatim, add the alt text, use `cover-frame1.jpg` (frame 1, extracted from the MP4; `D-051`) as the cover — or pick frame 1 in the app.
- **Order and clock time are Muse's.** `D-018`: Post #3 the carousel and Reel #3 go out the same day, Sunday 20 December 2026. If they go out minutes apart, the carousel first.
- `D-014` applies to the Reel the same as to the posts: no contact sync, no friend recommendations, no follow-first / follow-back / follow-unfollow.
- **Pickle has not touched `@cavinpress`, has not uploaded, and will not** — a Reel is live only when Muse reports it.
