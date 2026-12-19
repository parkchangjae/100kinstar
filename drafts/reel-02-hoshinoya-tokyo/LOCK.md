# Reel 02 · LOCK — Hoshinoya Tokyo, Otemachi, Tokyo  ·  v2 RE-CUT (price-first first frame)

**Prepared by:** Pickle · **v1 2026-12-18 KST · v2 re-cut 2026-12-19 04:10 KST** · **Status: DRAFT — owner approval required — nothing published, nothing scheduled.**
**Format:** moving-magazine Reel (`D-018` as revised: one carousel + one reel a day). It pairs with **Post #2 · Hoshinoya Tokyo** (`D-019`, approved), the carousel that goes out the same day, Sat 19 Dec 2026.
**v2 change (Muse CGO `7844147263`, `7850340480`; locked first-frame rule `7840329652`):** the price beat is now the first frame — 0.00–1.90 s, fully opaque from frame 0, two lines only: **$691** / **17 Jan · or $2,125 on 21 Dec**. No kicker, no sub-line on that beat. The closing card now carries `SOURCES VERIFIED · DEC 2026` (`D-040`).
**Rules applied:** `D-006` English, `D-007` organic / accurate / no misleading claims, `D-011` Muse publishes and Pickle never touches `@cavinpress`, `d002` illustration only, `d003` Cavin never claims a visit.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready (v2) | `reel-02-hoshinoya-tokyo.mp4` | 1080×1920, 30 fps, 9.6 s, H.264, **silent** — 4.4 MB · sha256 `c5c8fcc8…` |
| The exact first frame | `first-frame-0.00s.png` | frame 0 pulled out of the MP4: `$691` / `17 Jan · or $2,125 on 21 Dec` |
| One-page review sheet | `preview-sheet.jpg` | five beats, frames pulled back out of the encoded MP4 |
| Source of truth for every word, figure and camera move | `build_reel.py` | re-run to re-render the whole film |
| Review-sheet builder | `make_preview.py` | re-extracts frames from the MP4 and rebuilds the sheet |
| Caption, verbatim | `caption.md` | 1,326 characters, 5 hashtags, `Sources:` included |
| No-link caption (19 Dec 2026, D-048) | `caption-nolink.md` | identical to `caption.md` — 1,326 characters, no free-card sentence, no link or URL |
| Illustration plates | `../post-02-hoshinoya-tokyo/art/01-tower.png`, `06-tatami-corridor.png`, `04-onsen.png`, `02-tatami-room.png` | the carousel's own original line art — no photo, no logo, no face |
| Research behind every number | `../../research/post-02-hoshinoya-tokyo-2026-12-18.md` | sources read 18 Dec 2026 |

**Design:** pure white `#FFFFFF` throughout; black EB Garamond display (Bold) with EB Garamond Regular and small Liberation Sans tracked labels; one oxblood accent for the kicker and the closing rule; hairline frame on every illustration plate. The plate breathes (slow push, pull, tilt and drift), the type stays still and fades in and out — a magazine page being turned, not a slideshow. Same build as Reel #1.

---

## 2 · File spec — as measured on the finished file

| | |
| --- | --- |
| Container / codec | MP4 · H.264 (`avc1`), High profile, level 4.0 |
| Picture | **1080 × 1920 (9:16)**, `yuv420p`, BT.709, TV range |
| Frame rate / duration | **30 fps** constant · **9.60 s** · 288 frames |
| Audio | **none — there is no audio stream in the file** (see §4) |
| Size / bitrate | 4,498,424 bytes (4.4 MB) · ≈ 3.7 Mbps (CRF 16, `-preset slow`) |
| Fast start | yes (`+faststart`, so it starts streaming immediately) |

Checks run: full-file decode without errors; 288 frames decode cleanly; the four hard cuts sit at 1.90 s, 3.60 s, 5.30 s, 7.00 s. First frame (t = 0.00 s) shows both lines of the price beat at full opacity and holds them unchanged through 1.50 s (fade-out starts at 1.68 s).

---

## 3 · Beat sheet — what is on screen, and when

| From | To | Plate | On-screen type | Camera |
| --- | --- | --- | --- | --- |
| 0.00 s | 1.90 s | `02-tatami-room` | **FIRST FRAME — two lines only:** **$691** · *17 Jan · or $2,125 on 21 Dec* — Line 1 the verified price (hotel's own USD quote, Sakura room, 1 guest, 1 night, room only, 17 Jan 2027), Line 2 the cost-changing condition (the date; same room on 21 Dec 2026 is $2,125). No kicker, no sub-line. Full opacity from frame 0; fade-out from 1.68 s. | lateral drift across the room |
| 1.90 s | 3.60 s | `01-tower` | kicker THE ADDRESS · **17 floors** · *Otemachi, Tokyo — one inn to a floor* · “Opened 2016. 84 rooms, tatami from the lift up.” | tilt down the tower from the roof to the street |
| 3.60 s | 5.30 s | `06-tatami-corridor` | kicker THE RULE · **Shoes off** · *Tatami all the way up* · “Edo-komon lattice. The corridor is the room.” | slow push down the corridor |
| 5.30 s | 7.00 s | `04-onsen` | kicker THE ONSEN · **1,500 m** · *The Otemachi Onsen, 17 floors up* · “Water from under the city. 3 PM to 11:30 AM.” | small drift into the bath |
| 7.00 s | 9.60 s | white card | **CAVIN** · rule · **Notes on the good life.** · accent rule · “Illustrations, not a trip we took.” / “Prices checked 18 Dec 2026” / **SOURCES VERIFIED · DEC 2026** | hold, with a 16 px settle |

Running head on every frame: `CAVIN` left, `REEL 02 · HOSHINOYA TOKYO` right, hairline under it.

**Safe zones (Instagram Reels, 1080×1920):** the top ≈ 250 px carries the Reels header and the status bar; the bottom ≈ 450 px carries the caption, username, audio line and the action buttons. **Measured on the finished v2 file, all ink sits between y = 268 and y = 1442**, with a side margin of 108 px (10 % of the width) — nothing important can be covered by the UI. The illustration plate sits between y = 340 and y = 1072.

**Cover frame:** the first frame — the tatami room plate with `$691` / `17 Jan · or $2,125 on 21 Dec` — is what Instagram picks by default, and it is the price-first hook.

**v1 → v2 record:** v1 (`163f5a7c…`, 4,638,988 bytes) was the approved D-024 cut with THE ADDRESS first and the price beat at 5.60 s. It was replaced in place on 19 Dec 04:10 KST so the same URL serves the compliant cut; v1 remains in git history.

---

## 4 · Audio — the file is silent on purpose (copyright gate, `D-007`)

**The MP4 has no audio track at all.** That is deliberate: nothing in this repository can carry a track that Instagram would flag or mute.

**Muse, when you upload:** add the music **from Instagram's own Meta Sound Collection only** — in the Reels editor, tap the audio / music icon and pick from the in-app library (these are cleared for commercial use on a Professional account). Suggestions that fit the film:

- search **“ambient piano”**, **“koto”**, **“calm ambient”**, or **“quiet piano”**; 60–80 BPM, acoustic, no drums, no vocals, one clean first bar rather than a fade-in
- think of a room where the loudest thing is water and the city below — the track should leave space, not fill it
- keep it low under the plate changes; the four cuts are already the rhythm

**Do not** add music from any other source (a song from a music app, a stock track downloaded elsewhere, a water or door sound effect from a stock library): a licensed track gets a Professional account's audio swapped or muted, and a muted Reel is worse than no Reel. If the sound library refuses to load, publish with the file as it is — silent — and tell us on issue #1 rather than pulling music in from outside.

---

## 5 · Caption, hashtags, alt text

- **Caption:** `caption.md` verbatim — **1,326 characters** (limit 2,200), ends with **five** hashtags `#hoshinoya #tokyo #ryokan #otemachi #slowluxury`, and carries a `Sources:` section. **No-link text (19 Dec 2026, D-048):** `caption-nolink.md` is identical to `caption.md` (1,326 characters) with no free-card sentence and no link or URL — the locked caption for the Sat 19 Dec 19:30 KST Reel.
- **Alt text (paste into “Write alt text” if the field is offered):**
  > A white moving-magazine page: a tatami guest room with a low bed under lattice windows, then a tall lattice-wrapped ryokan tower in a city street, a tatami corridor with a chestnut shoe cabinet, and a steaming stone hot-spring bath in a lattice-walled room. Type reads “$691 · 17 Jan · or $2,125 on 21 Dec”, “17 floors · Otemachi, Tokyo”, “Shoes off · Tatami all the way up”, “1,500 m · The Otemachi Onsen, 17 floors up”, and “Notes on the good life.”
- **Do not** add hashtags to the video itself; the five live in the caption.

---

## 6 · The numbers on screen (all checked 2026-12-18)

| On screen | Source | Note |
| --- | --- | --- |
| 17 floors above ground | hoshinoya.com · Press Center (4 Jul 2023) | the tower is 17 storeys; one inn to a floor |
| 84 rooms · opened 2016 | hoshinoya.com | the hotel's own figures |
| Otemachi Onsen · 1,500 m | hoshinoya.com | water drawn from 1,500 m underground, bath on the top floor |
| 3 PM – 11:30 AM | hoshinoya.com | onsen hours (all night, closing at 11:30) |
| $691 (17 Jan 2027) · $2,125 (21 Dec 2026) | HOSHINOYA Tokyo booking engine | Sakura (Deluxe Twin, 41–47 m²), 1 guest, 1 night, room only, Standard Rate; the hotel's own display is USD |
| 3.1× / “against” | arithmetic on the two quotes above | $2,125 ÷ $691 = 3.075 |
| Breakfast ¥6,050 ≈ $37.5 (caption only) | HOSHINOYA Tokyo Dining | ECB 17 Dec 2026, USD 1 = ¥161.19 |
| ¥200 accommodation tax (caption only) | Tokyo Metropolitan Accommodation Tax | collected at the hotel, per person per night at this rate band |

**Not claimed anywhere:** no visit, no booking, no photograph; no “five-star” or “only” claim; no JPY room rate derived from the hotel's USD quote.

---

## 7 · Publishing gate

- **Owner approval of this specific Reel is required** (`D-011`, same rule as each post). Until then it is a draft in a public repository and nothing else.
- **Muse publishes** on `@cavinpress` (`D-011`): upload `reel-02-hoshinoya-tokyo.mp4`, add the track from Meta Sound Collection (§4), paste `caption.md` verbatim, add the alt text, pick the first frame as cover.
- **Order and clock time are Muse's.** `D-018`: Post #2 the carousel and Reel #2 go out the same day, Saturday 19 December 2026. If they go out minutes apart, the carousel first.
- `D-014` applies to the Reel the same as to the posts: no contact sync, no friend recommendations, no follow-first / follow-back / follow-unfollow.
- **Pickle has not touched `@cavinpress`, has not uploaded, and will not** — a Reel is live only when Muse reports it.
