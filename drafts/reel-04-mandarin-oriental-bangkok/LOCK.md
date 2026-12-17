# Reel 04 · LOCK — Mandarin Oriental, Bangkok

**Prepared by:** Pickle · **2026-12-18 KST** · **Status: DRAFT — owner approval required — nothing published, nothing scheduled.**
**Format:** moving-magazine Reel (`D-018` as revised: one carousel + one reel a day). It pairs with **Post #4 · Mandarin Oriental Bangkok** (`D-022`, approved), the carousel that goes out the same day, Mon 21 Dec 2026.
**Rules applied:** `D-006` English, `D-007` organic / accurate / no misleading claims, `D-011` Muse publishes and Pickle never touches `@cavinpress`, `d002` illustration only, `d003` Cavin never claims a visit.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready | `reel-04-mandarin-oriental-bangkok.mp4` | 1080×1920, 30 fps, 9.6 s, H.264, **silent** — 7.0 MB |
| One-page review sheet | `preview-sheet.jpg` | five beats, frames pulled back out of the encoded MP4 |
| Source of truth for every word, figure and camera move | `build_reel.py` | re-run to re-render the whole film |
| Review-sheet builder | `make_preview.py` | re-extracts frames from the MP4 and rebuilds the sheet |
| Caption, verbatim | `caption.md` | 1,446 characters, 5 hashtags, `Sources:` included |
| Illustration plates | `../post-04-mandarin-oriental-bangkok/art/01-hotel-facade.png`, `03-shuttle-boat.png`, `02-authors-lounge.png`, `04-river-view-room.png` | the carousel's own original line art — no photo, no logo, no face |
| Research behind every number | `../../research/post-04-mandarin-oriental-bangkok-2026-12-18.md` | sources read 18 Dec 2026 |

**Design:** pure white `#FFFFFF` throughout; black EB Garamond display (Bold) with EB Garamond Regular and small Liberation Sans tracked labels; one oxblood accent for the kicker and the closing rule; hairline frame on every illustration plate. The plate breathes (slow push, pull and drift), the type stays still and fades in and out. Same build as Reels #1–#3.

---

## 2 · File spec — as measured on the finished file

| | |
| --- | --- |
| Container / codec | MP4 · H.264 (`avc1`), High profile, level 4.0 |
| Picture | **1080 × 1920 (9:16)**, `yuv420p`, BT.709, TV range |
| Frame rate / duration | **30 fps** constant · **9.60 s** · 288 frames |
| Audio | **none — there is no audio stream in the file** (see §4) |
| Size / bitrate | 6,972,472 bytes (7.0 MB) · ≈ 5.8 Mbps (CRF 16, `-preset slow`) |
| Fast start | yes (`+faststart`, so it starts streaming immediately) |

Checks run: full-file decode without errors; 288 frames decode cleanly; the four hard cuts sit at 1.90 s, 3.70 s, 5.60 s, 7.30 s.

---

## 3 · Beat sheet — what is on screen, and when

| From | To | Plate | On-screen type | Camera |
| --- | --- | --- | --- | --- |
| 0.00 s | 1.90 s | `01-hotel-facade` | kicker THE HOTEL · **1876** · *Chao Phraya River, Bangkok* · “One hundred and fifty years. 331 rooms.” | slow drift along the 1876 façade and its boat |
| 1.90 s | 3.70 s | `03-shuttle-boat` | kicker THE DOOR · **Teak boat** · *The Authors' Lounge, by the river* · “Free to ICONSIAM every 30 minutes.” | small push toward the boat |
| 3.70 s | 5.60 s | `02-authors-lounge` | kicker THE TEA · **THB 1,980** · *Afternoon tea, ++ per person* · “Vegan set THB 1,800. Daily, noon to six.” | drift across the lounge tables |
| 5.60 s | 7.30 s | `04-river-view-room` | kicker WHAT IT COSTS · **THB 40,018** · *21 December — THB 26,483 in January* · “Same Deluxe Premier, one night: $1,176 against $778.” | drift from the window to the bed |
| 7.30 s | 9.60 s | white card | **CAVIN** · rule · **Notes on the good life.** · accent rule · “Illustrations, not a trip we took.” / “Prices checked 18 Dec 2026 · @cavinpress” | hold, with a 16 px settle |

Running head on every frame: `CAVIN` left, `REEL 04 · MANDARIN ORIENTAL` right, hairline under it.

**Safe zones (Instagram Reels, 1080×1920):** the top ≈ 250 px carries the Reels header and the status bar; the bottom ≈ 450 px carries the caption, username, audio line and the action buttons. **Measured on the finished file, all ink sits between y = 267 and y = 1442**, with a side margin of 108 px (10 % of the width) — nothing important can be covered by the UI. The illustration plate sits between y = 340 and y = 1072.

**Cover frame:** the first frame — the 1876 façade with `1876 · Chao Phraya River, Bangkok` — is what Instagram picks by default, and it matches the carousel's cover.

---

## 4 · Audio — the file is silent on purpose (copyright gate, `D-007`)

**The MP4 has no audio track at all.** That is deliberate: nothing in this repository can carry a track that Instagram would flag or mute.

**Muse, when you upload:** add the music **from Instagram's own Meta Sound Collection only** — in the Reels editor, tap the audio / music icon and pick from the in-app library (these are cleared for commercial use on a Professional account). Suggestions that fit the film:

- search **“light classical”**, **“piano strings”**, **“slow jazz”**, or **“afternoon tea”**; 60–85 BPM, acoustic, instrumental, no vocals
- colonial-afternoon feel: soft strings or brushed piano, one clean first bar rather than a fade-in
- keep it low — the film is a tea hour on a river, not a trailer

**Do not** add music from any other source (a song from a music app, a stock track downloaded elsewhere, a boat engine or cutlery sound effect from a stock library): a licensed track gets a Professional account's audio swapped or muted, and a muted Reel is worse than no Reel. If the sound library refuses to load, publish with the file as it is — silent — and tell us on issue #1 rather than pulling music in from outside.

---

## 5 · Caption, hashtags, alt text

- **Caption:** `caption.md` verbatim — **1,446 characters** (limit 2,200), ends with **five** hashtags `#mandarinorientalbangkok #bangkok #afternoontea #slowluxury #bangkokhotel`, and carries a `Sources:` section.
- **Alt text (paste into “Write alt text” if the field is offered):**
  > A white moving-magazine page: a colonial hotel with a clock tower and palms beside the river, a teak shuttle boat with a canvas awning, a lounge with ceiling fans and a tiered afternoon-tea stand, and a room with floor-to-ceiling windows over the river. Type reads “1876 · Chao Phraya River, Bangkok”, “Teak boat · The Authors' Lounge, by the river”, “THB 1,980 · Afternoon tea, ++ per person”, “THB 40,018 · 21 December, THB 26,483 in January”, and “Notes on the good life.”
- **Do not** add hashtags to the video itself; the five live in the caption.

---

## 6 · The numbers on screen (all checked 2026-12-18)

| On screen | Source | Note |
| --- | --- | --- |
| 1876 | Mandarin Oriental, Bangkok — About / 150th Anniversary | opened as The Oriental |
| 331 rooms (caption only) | the hotel's own pages | as printed |
| THB 1,980 ++ · Vegan THB 1,800 ++ | Authors' Lounge page + Afternoon Tea Menu PDF | per person, `++` = 10 % service + government tax |
| Noon to six | Authors' Lounge page | tea hours; lounge open to 7 PM |
| Free shuttle to ICONSIAM every 30 min (caption only) | the hotel's river page | Sathorn Pier on request |
| THB 40,018 (21 Dec 2026) · THB 26,483 (17 Jan 2027) | the hotel's booking engine | Deluxe Premier, 43 sqm, 1 guest, 1 night, room only, Best Available Rate |
| ≈ $1,176 / $778 | ECB 17 Dec 2026, USD 1 = THB 34.036 | conversion only |
| +51% (caption only) | arithmetic on the two quotes | 34,000 × 1.10 × 1.07 = 40,018 exactly |

**Not claimed anywhere:** no stay, no tea, no dinner, no boat ride; no halal claim — **vegetarian and vegan confirmed, halal not confirmed on the hotel's pages**; no “best hotel in Bangkok” claim of our own; no drink or spa prices.

---

## 7 · Publishing gate

- **Owner approval of this specific Reel is required** (`D-011`, same rule as each post). Until then it is a draft in a public repository and nothing else.
- **Muse publishes** on `@cavinpress` (`D-011`): upload `reel-04-mandarin-oriental-bangkok.mp4`, add the track from Meta Sound Collection (§4), paste `caption.md` verbatim, add the alt text, pick the first frame as cover.
- **Order and clock time are Muse's.** `D-018`: Post #4 the carousel and Reel #4 go out the same day, Monday 21 December 2026. If they go out minutes apart, the carousel first.
- `D-014` applies to the Reel the same as to the posts: no contact sync, no friend recommendations, no follow-first / follow-back / follow-unfollow.
- **Pickle has not touched `@cavinpress`, has not uploaded, and will not** — a Reel is live only when Muse reports it.
