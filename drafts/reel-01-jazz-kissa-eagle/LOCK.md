# Reel 01 · LOCK — Jazz Kissa Eagle, Yotsuya, Tokyo

**Prepared by:** Pickle · **2026-12-18 08:45 KST** · **Status: DRAFT — owner approval required — nothing published, nothing scheduled.**
**Format:** moving-magazine Reel (`D-018` as revised: one carousel + one reel a day). It pairs with **Post #1 · Jazz Kissa Eagle** (`D-017`), the carousel that goes out the same day, Fri 18 Dec 2026.
**Rules applied:** `D-006` English, `D-007` organic / accurate / no misleading claims, `D-011` Muse publishes and Pickle never touches `@cavinpress`, `d002` illustration only, `d003` Cavin never claims a visit.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready | `reel-01-jazz-kissa-eagle.mp4` | 1080×1920, 30 fps, 9.6 s, H.264, **silent** — 3.0 MB |
| One-page review sheet | `preview-sheet.jpg` | five beats, frames pulled back out of the encoded MP4 |
| Source of truth for every word, figure and camera move | `build_reel.py` | re-run to re-render the whole film |
| Review-sheet builder | `make_preview.py` | re-extracts frames from the MP4 and rebuilds the sheet |
| Caption, verbatim | `caption.md` | 825 characters, 5 hashtags, `Sources:` included |
| Illustration plates | `../post-01-jazz-kissa-eagle/art/01-stairway.png`, `02-listening-room.png`, `03-studio-monitor.png`, `04-coffee-and-vinyl.png` | the carousel's own original line art — no photo, no logo, no face |
| Research behind every number | `../../research/post-01-jazz-kissa-eagle-2026-12-18.md` | sources read 18 Dec 2026 |

**Design:** pure white `#FFFFFF` throughout; black EB Garamond display (Bold) with EB Garamond Regular and small Liberation Sans tracked labels; one oxblood accent for the kicker and the closing rule; hairline frame on every illustration plate. The plate breathes (slow Ken Burns push / pull / drift), the type stays still and fades in and out — a magazine page being turned, not a slideshow.

---

## 2 · File spec — as measured on the finished file

| | |
| --- | --- |
| Container / codec | MP4 · H.264 (`avc1`), High profile, level 4.0 |
| Picture | **1080 × 1920 (9:16)**, `yuv420p`, BT.709, TV range |
| Frame rate / duration | **30 fps** constant · **9.60 s** · 288 frames |
| Audio | **none — there is no audio stream in the file** (see §4) |
| Size / bitrate | 3,133,724 bytes (3.0 MB) · ≈ 2.6 Mbps (CRF 16, `-preset slow`) |
| Fast start | yes (`+faststart`, so it starts streaming immediately) |

Checks run: full-file decode without errors; consecutive-frame difference shows motion only, with exactly four spikes — the four intended hard cuts at 1.90 s, 3.70 s, 5.60 s, 7.30 s.

---

## 3 · Beat sheet — what is on screen, and when

| From | To | Plate | On-screen type | Camera |
| --- | --- | --- | --- | --- |
| 0.00 s | 1.90 s | `01-stairway` | kicker THE ADDRESS · **1967** · *Yotsuya, Tokyo* · “Down a staircase, under the noise.” | slow push in and drift up toward the doorway |
| 1.90 s | 3.70 s | `03-studio-monitor` | kicker THE ROOM · **45 seats** · *JBL 4344 monitors* · “The room is the instrument.” | pull back off the driver |
| 3.70 s | 5.60 s | `02-listening-room` | kicker THE RULE · **6 PM** · *No talking before this hour* · “Records, then conversation. Refills ¥300.” | slow lateral drift, left to right |
| 5.60 s | 7.30 s | `04-coffee-and-vinyl` | kicker WHAT IT COSTS · **¥750** · *A coffee, about $4.65* · “No table charge. Checked 18 Dec 2026.” | push in toward the cup |
| 7.30 s | 9.60 s | white card | **CAVIN** · rule · **Notes on the good life.** · accent rule · “Illustrations, not a trip we took.” / “Prices checked 18 Dec 2026 · @cavinpress” | hold, with a 16 px settle |

Running head on every frame: `CAVIN` left, `REEL 01 · JAZZ KISSA EAGLE` right, hairline under it.

**Safe zones (Instagram Reels, 1080×1920):** the top ≈ 250 px carries the Reels header and the status bar; the bottom ≈ 450 px carries the caption, username, audio line and the action buttons. **Measured on the finished file, all ink sits between y = 264 and y = 1444**, with a side margin of 108 px (10 % of the width) — nothing important can be covered by the UI. The illustration plate sits between y = 340 and y = 1072.

**Cover frame:** the first frame (the stairway plate with `1967 · Yotsuya, Tokyo`) is the right cover — it is what Instagram picks by default, and it matches the carousel's cover.

---

## 4 · Audio — the file is silent on purpose (copyright gate, `D-007`)

**The MP4 has no audio track at all.** That is deliberate: nothing in this repository can carry a track that Instagram would flag or mute.

**Muse, when you upload:** add the music **from Instagram's own Meta Sound Collection only** — in the Reels editor, tap the audio / music icon and pick from the in-app library (these are cleared for commercial use on a Professional account). Suggestions that fit the film:

- search **“slow jazz”**, **“upright bass”**, **“brush drums”**, or **“vinyl crackle”**; 70–85 BPM, acoustic, one clean first bar rather than a fade-in
- a 1960s jazz-kissa feel: upright bass and brushes over a soft piano, no vocals, no drop
- keep it at low volume under the natural quiet of the film — the reel is about silence, so the track should not fight it

**Do not** add music from any other source (a song from a music app, a stock track downloaded elsewhere, a train or needle-drop sound effect from a stock library): a licensed track gets a Professional account's audio swapped or muted, and a muted launch Reel is worse than no Reel. If the sound library refuses to load, publish with the file as it is — silent — and tell us on issue #1 rather than pulling music in from outside.

---

## 5 · Caption, hashtags, alt text

- **Caption:** `caption.md` verbatim — **825 characters** (limit 2,200), ends with **five** hashtags `#jazzkissa #tokyo #yotsuya #slowliving #vinyl`, and carries a `Sources:` section.
- **Alt text (paste into “Write alt text” if the field is offered):**
  > A white moving-magazine page: a stairway down to a jazz kissa doorway, then a JBL studio monitor, a listening room with a turntable and record crates, and a cup of coffee with a record sleeve. Type reads “1967 · Yotsuya, Tokyo”, “45 seats · JBL 4344 monitors”, “6 PM · no talking before this hour”, “¥750 · a coffee, about $4.65”, and “Notes on the good life.”
- **Do not** add hashtags to the video itself; the five live in the caption.

---

## 6 · The numbers on screen (all checked 2026-12-18)

| On screen | Source | Note |
| --- | --- | --- |
| 1967 (opened) | jazz-eagle.com | the shop's own history page |
| 45 seats | jazz-eagle.com · Sarai (26 Nov 2017; 13 Jul 2023) | capacity |
| JBL 4344 monitors | jazz-eagle.com | the shop's audio-system page (4344 Mark II) |
| No talking before 6 PM | jazz-eagle.com | house rule: no conversation and no earphones before 18:00 |
| Coffee ¥750 · refill ¥300 · no bar-time charge | jazz-eagle.com menu | tax included; the shop calls it a bar-time charge, we print “no table charge” |
| ≈ $4.65 | ECB 17 Dec 2026, USD 1 = ¥161.19 | conversion only; the shop prices in yen |
| ¥1,250 ≈ $7.75 (caption only) | cheesecake set ¥950 + one refill ¥300 | both from the shop's menu |

**Not claimed anywhere:** no visit, no booking, no photograph; “no talking” applies before 18:00 only — after six it is a jazz bar, which the film does not deny.

---

## 7 · Publishing gate

- **Owner approval of this specific Reel is required** (`D-011`, same rule as each post). Until then it is a draft in a public repository and nothing else.
- **Muse publishes** on `@cavinpress` (`D-011`): upload `reel-01-jazz-kissa-eagle.mp4`, add the track from Meta Sound Collection (§4), paste `caption.md` verbatim, add the alt text, pick the first frame as cover.
- **Order and clock time are Muse's.** `D-018`: Post #1 the carousel and Reel #1 go out the same day, Friday 18 December 2026. If they go out minutes apart, the carousel first — the Reel then reads as the cheap follow-up to a post that already priced the afternoon.
- `D-014` applies to the Reel the same as to the posts: no contact sync, no friend recommendations, no follow-first / follow-back / follow-unfollow.
- **Pickle has not touched `@cavinpress`, has not uploaded, and will not** — a Reel is live only when Muse reports it.
