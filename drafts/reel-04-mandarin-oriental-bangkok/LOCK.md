# Reel 04 · LOCK — Mandarin Oriental, Bangkok  ·  v2 RE-CUT (price-first first frame)

**Prepared by:** Pickle · **v1 2026-12-18 KST · v2 re-cut 2026-12-19 05:11 KST** · **Status: DRAFT — owner approval required — nothing published, nothing scheduled.**
**Format:** moving-magazine Reel (`D-018` as revised: one carousel + one reel a day). It pairs with **Post #4 · Mandarin Oriental Bangkok** (`D-022`, approved), the carousel that goes out the same day, Mon 21 Dec 2026.
**v2 change (Muse CGO `7851772112`; locked first-frame rule `7840329652` / D-044, same build as Reel #2 v2):** the price beat is now the first frame — 0.00–1.90 s, fully opaque from frame 0, two lines only: **THB 26,483 (~$778)** / **17 Jan · or THB 40,018 on 21 Dec**. No kicker, no sub-line on that beat. The closing card now carries `SOURCES VERIFIED · DEC 2026` (`D-040`).
**Rules applied:** `D-006` English, `D-007` organic / accurate / no misleading claims, `D-011` Muse publishes and Pickle never touches `@cavinpress`, `d002` illustration only, `d003` Cavin never claims a visit.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready (v2) | `reel-04-mandarin-oriental-bangkok.mp4` | 1080×1920, 30 fps, 9.6 s, H.264, **silent** — 6.4 MB · sha256 `ccf444e3…` |
| The exact first frame | `first-frame-0.00s.png` | frame 0 pulled out of the MP4: `THB 26,483 (~$778)` / `17 Jan · or THB 40,018 on 21 Dec` |
| The cover image for upload — standard (`D-051`, D-050 extension) | `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled out of the encoded MP4 · 1080×1920 JPEG · 269,965 bytes · sha256 `e1be6eb9…` — cover-file standard for every reel, not only pilots (Muse CGO `7874587279`) |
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
| Size / bitrate | 6,751,307 bytes (6.4 MB) · ≈ 5.6 Mbps (CRF 16, `-preset slow`) |
| Fast start | yes (`+faststart`, so it starts streaming immediately) |

Checks run: full-file decode without errors; 288 frames decode cleanly; the four hard cuts sit at 1.90 s, 3.60 s, 5.30 s, 7.00 s. First frame (t = 0.00 s) shows both lines of the price beat at full opacity and holds them unchanged through 1.70 s (fade-out runs 1.70–1.90 s).

---

## 3 · Beat sheet — what is on screen, and when

| From | To | Plate | On-screen type | Camera |
| --- | --- | --- | --- | --- |
| 0.00 s | 1.90 s | `04-river-view-room` | **FIRST FRAME — two lines only:** **THB 26,483 (~$778)** · *17 Jan · or THB 40,018 on 21 Dec* — Line 1 the verified price (the hotel's own booking engine, Deluxe Premier, 43 sqm, 1 guest, 1 night, room only, Best Available Rate, 17 Jan 2027: THB 26,482.50 all-in = 22,500 + 10 % service + 7 % tax; USD at ECB 17 Dec 2026, THB 34.036), Line 2 the cost-changing condition (the date; same room and plan on 21 Dec 2026 is THB 40,018 all-in, +51 %). No kicker, no sub-line. Full opacity from frame 0; fade-out 1.70–1.90 s. | drift from the window to the bed |
| 1.90 s | 3.60 s | `01-hotel-facade` | kicker THE HOTEL · **1876** · *Chao Phraya River, Bangkok* · “One hundred and fifty years. 331 rooms.” | slow drift along the 1876 façade and its boat |
| 3.60 s | 5.30 s | `03-shuttle-boat` | kicker THE DOOR · **Teak boat** · *The Authors' Lounge, by the river* · “Free to ICONSIAM every 30 minutes.” | small push toward the boat |
| 5.30 s | 7.00 s | `02-authors-lounge` | kicker THE TEA · **THB 1,980** · *Afternoon tea, ++ per person* · “Vegan set THB 1,800. Daily, noon to six.” | drift across the lounge tables |
| 7.00 s | 9.60 s | white card | **CAVIN** · rule · **Notes on the good life.** · accent rule · “Illustrations, not a trip we took.” / “Prices checked 18 Dec 2026” / **SOURCES VERIFIED · DEC 2026** | hold, with a 16 px settle |

Running head on every frame: `CAVIN` left, `REEL 04 · MANDARIN ORIENTAL` right, hairline under it.

**Safe zones (Instagram Reels, 1080×1920):** the top ≈ 250 px carries the Reels header and the status bar; the bottom ≈ 450 px carries the caption, username, audio line and the action buttons. **Measured on the finished v2 file, all ink sits between y = 267 and y = 1442**, with a side margin of 108 px (10 % of the width) — nothing important can be covered by the UI. The illustration plate sits between y = 340 and y = 1072.

**Cover frame:** the first frame — the river-view room plate with `THB 26,483 (~$778)` / `17 Jan · or THB 40,018 on 21 Dec` — is what Instagram picks by default, and it is the price-first hook.

**v1 → v2 record:** v1 (`55043d6b…`, 6,972,472 bytes) was the approved D-024 cut with THE HOTEL 1876 first and the price beat at 5.60 s. It was replaced in place on 19 Dec 05:11 KST so the same URL serves the compliant cut; v1 remains in git history.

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
  > A white moving-magazine page: a river-view room with floor-to-ceiling windows over the Chao Phraya and its temple spires; then a colonial hotel with a clock tower and palms beside the river, a teak shuttle boat with a canvas awning, and a lounge with ceiling fans and a tiered afternoon-tea stand. Type reads “THB 26,483 (~$778) · 17 Jan · or THB 40,018 on 21 Dec”, “1876 · Chao Phraya River, Bangkok”, “Teak boat · The Authors' Lounge, by the river”, “THB 1,980 · Afternoon tea, ++ per person”, and “Notes on the good life.”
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
- **Muse publishes** on `@cavinpress` (`D-011`): upload `reel-04-mandarin-oriental-bangkok.mp4`, add the track from Meta Sound Collection (§4), paste `caption.md` verbatim, add the alt text, use `cover-frame1.jpg` (frame 1, extracted from the MP4; `D-051`) as the cover — or pick frame 1 in the app.
- **Order and clock time are Muse's.** `D-018`: Post #4 the carousel and Reel #4 go out the same day, Monday 21 December 2026. If they go out minutes apart, the carousel first.
- `D-014` applies to the Reel the same as to the posts: no contact sync, no friend recommendations, no follow-first / follow-back / follow-unfollow.
- **Pickle has not touched `@cavinpress`, has not uploaded, and will not** — a Reel is live only when Muse reports it.
