# Reel 05 · LOCK — Café Sperl, Vienna  ·  "The Unhurried Hour"  ·  first of the new template

**Prepared by:** Pickle · **2026-12-19 10:15 KST** · **Re-cut 2026-12-19 11:07 KST** (first-frame Line 2 → `Sun 10:00–20:00 · piano 15:30`, Muse CGO issue #1 comment `7858838763`) · **Status: DRAFT FOR OWNER APPROVAL — nothing published, nothing scheduled.**
**Slot asked by Muse CGO:** issue #1 comment `7857906572` — *"lock Dec 20 (Vienna café) by tonight, not on its slot day"* → **Sunday 20 December 2026** (with Post 05 the same day, carousel first). **Swap confirmed** in Muse CGO's comment `7858838763` (10:57 KST): **Sperl stays Sun 20 Dec**, **N'EX Green Car moves to Tue 22 Dec**, Paris / Kyoto / Hong Kong stay 23–25 Dec; asset numbers unchanged, dates only.
**Format:** moving-magazine Reel, 1080×1920 (9:16), 30 fps, **9.60 s**, silent (Muse adds the music from Meta Sound Collection), H.264 MP4 — **typography only** (`D-030`, 0 image quota).
**Locked rule `D-044`:** first frame 0.00–1.90 s, fully opaque from frame 0, **two lines only** — Line 1 the verified price, Line 2 the condition (re-cut: the reason to go). No kicker, no sub-line.
**Locked template `D-031` (from this build):** app-template rhythm — 0.8–1.2 s beat cuts, **centred captions**.
**Test `D-037`:** Reel #5 is the locked A+B test — price hook in the first 1.5 s + the **send-to-a-friend closing card**, read 27 Dec against the Reels #1–#4 median (completion rate, sends per 1k reach; 1,000-reach floor).
**Rules applied:** `D-006` English · `D-007` organic / accurate · `D-011` Muse publishes, Pickle never touches `@cavinpress` · `D-025` the hour, not luxury · `D-026` checked date · `D-034` 3-source · `D-040` `SOURCES VERIFIED · DEC 2026`, no internal agent name.

---

## 1 · What is in this folder

| What | Where | Note |
| --- | --- | --- |
| The Reel, upload-ready | `reel-05-cafe-sperl-vienna.mp4` | 1080×1920, 30 fps, 9.60 s, H.264, **silent** — 318,838 bytes (311 KB) · sha256 `f27190dd…` |
| The exact first frame | `first-frame-0.00s.png` | frame 0 pulled out of the MP4: `€4.90 (~$5.25)` / `Sun 10:00–20:00 · piano 15:30` |
| The cover image for upload — standard (`D-051`, D-050 extension) | `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled out of the encoded MP4 · 1080×1920 JPEG · 49,643 bytes · sha256 `6b837dfa…` — cover-file standard for every reel, not only pilots (Muse CGO `7874587279`) |
| One-page review sheet | `preview-sheet.jpg` | seven beats, frames pulled back out of the encoded MP4 |
| Source of truth for every word and figure | `build_reel.py` | re-run to re-render |
| Review-sheet builder | `make_preview.py` | re-extracts frames from the MP4 |
| Caption, verbatim | `caption.md` | 1,531 characters · 5 hashtags · `Sources:` |
| Carousel companion | `../post-05-cafe-sperl-vienna/` | 11 slides, caption, `LOCK.md` with the full source table |

**Design:** pure white `#FFFFFF`; black EB Garamond display with Liberation Sans tracked labels; one oxblood accent for the kicker and the closing rule; the running head `CAVIN` / `REEL 05 · CAFÉ SPERL` on every frame. No illustration plate — type only, centred, cut on the beat.

---

## 2 · File spec — as measured on the finished file

| | |
| --- | --- |
| Container / codec | MP4 · H.264 (`avc1`), High profile, level 4.0 |
| Picture | **1080 × 1920 (9:16)**, `yuv420p`, BT.709, TV range |
| Frame rate / duration | **30 fps** constant · **9.60 s** · 288 frames |
| Audio | **none — there is no audio stream in the file** (§4) |
| Size / bitrate | 318,838 bytes (311 KB) · ≈ 0.27 Mbps (CRF 16, `-preset slow`) — typography only, so a very small file |
| Fast start | yes (`+faststart`) |

Cuts sit at 1.90 s · 3.00 s · 4.10 s · 5.20 s · 6.30 s · 7.40 s. First frame (t = 0.00 s) shows both lines of the price beat at full opacity and holds them through 1.70 s (fade-out 1.70–1.90 s).

---

## 3 · Beat sheet

| From | To | On-screen type (centred) |
| --- | --- | --- |
| 0.00 s | 1.90 s | **FIRST FRAME — two lines only:** **€4.90 (~$5.25)** · *Sun 10:00–20:00 · piano 15:30* — Line 1 the verified price (Café Sperl official menu PDF, Melange, tax included, read 19 Dec 2026; USD at ECB 17 Dec 2026, €1 = $1.0711), Line 2 the reason to go (Sunday hours per official `kontakt` page; piano from 15:30 per official `angebot` page / wien.info). No kicker, no sub-line. *(Re-cut 11:07 KST: Line 2 replaced the earlier `Oat milk +€0.70` per Muse `7858838763`; the +€0.70 milk surcharge stays in the caption.)* |
| 1.90 s | 3.00 s | kicker VIENNA · SINCE 1880 · **1880** · *Café Sperl, Mariahilf* |
| 3.00 s | 4.10 s | kicker THE ROOM · **3** · *carom billiard tables* |
| 4.10 s | 5.20 s | kicker THE PASTRY · **€5.80** · *a slice of Apfelstrudel, baked here* |
| 5.20 s | 6.30 s | kicker THE KITCHEN · **€10.10** · *the vegan plate · 11:30–21:00* |
| 6.30 s | 7.40 s | kicker SUNDAY · **15:30** · *piano · doors 10:00–20:00* |
| 7.40 s | 9.60 s | closing card: **CAVIN** · rule · “**Send this to the friend you'd spend the hour with.**” · accent rule · *Café Sperl, Vienna* · “Not a trip we took.” · “Prices checked 19 Dec 2026” · **SOURCES VERIFIED · DEC 2026** |

Running head on every frame: `CAVIN` left, `REEL 05 · CAFÉ SPERL` right, hairline under it.
**Safe zones:** top ≈ 250 px and bottom ≈ 450 px are left clear; all ink sits between y ≈ 660 and y ≈ 1230 with a 108 px side margin (the running head at y = 258 sits inside the safe top, as on Reels #1–#4).
**Cover frame:** the first frame — the two-line price hook. `cover-frame1.jpg` (1080×1920 JPEG, 49,643 bytes, extracted from the encoded MP4) is the standard cover file for upload (`D-051`, D-050 extension; Muse CGO `7874587279`, 2026-12-20).

---

## 4 · Audio — the file is silent on purpose (copyright gate, `D-007`)

**The MP4 has no audio track at all.** Muse adds the music **from Instagram's own Meta Sound Collection only** at upload — search “slow waltz”, “solo piano”, “Viennese coffee house” or “acoustic guitar”, 60–85 BPM, instrumental, no vocals; low and unhurried. Never a track from another source; if the library refuses to load, publish silent and say so on issue #1.

---

## 5 · Caption, hashtags, alt text

- **Caption:** `caption.md` verbatim — **1,531 characters** (limit 2,200), carries the locked free-card line and the send-to-a-friend close, ends with **five** hashtags `#cafesperl #vienna #viennesecoffeehouse #slowliving #cavinmiles`, and a `Sources:` section.
- **Alt text:**
  > A white moving-magazine page of large black serif type: “€4.90 (~$5.25)” over “Sun 10:00–20:00 · piano 15:30”; then “1880 · Café Sperl, Mariahilf”, “3 · carom billiard tables”, “€5.80 · a slice of Apfelstrudel, baked here”, “€10.10 · the vegan plate · 11:30–21:00”, “15:30 · piano · doors 10:00–20:00”, and the closing card “Send this to the friend you'd spend the hour with.” · “Café Sperl, Vienna” · “Prices checked 19 Dec 2026” · “SOURCES VERIFIED · DEC 2026”.
- **Do not** add hashtags to the video itself; the five live in the caption.

---

## 6 · The numbers on screen (all checked 2026-12-19)

| On screen | Source | Note |
| --- | --- | --- |
| €4.90 | official menu PDF p.4 (Melange) · Traceflap · Muvamo · Dovevado · Mio Travel · Viennapass | tax included; ≈ $5.25 at ECB 17 Dec 2026 (€1 = $1.0711) |
| Sun 10:00–20:00 · piano 15:30 | official `kontakt` page (Sun 10:00–20:00) · official `angebot` page · wien.info (piano 15:30–17:30) · WienCityGuide | Sunday opening hours and the Sunday piano (15:30–17:30 per wien.info) — Line 2 of the re-cut first frame |
| Oat milk +€0.70 | official menu PDF p.4 (“LAKTOSEFREIE MILCH / HAFERMILCH 0,7”) | in the caption and on the €10.10 / menu beats' source table; no longer printed on the first frame (re-cut 11:07 KST) |
| 1880 | official site home · menu PDF p.3 · WienCityGuide · Viennapass | Gross & Jelinek; family Sperl took over the same year |
| 3 billiard tables | official `angebot` page · Smart City Guide · Traceflap · WienCityGuide | carom; children's corner by the tables |
| €5.80 | official menu PDF p.9 (Apfelstrudel, Sachertorte, Topfenstrudel, Sperl-Schnitte) · Traceflap · Muvamo · Dovevado · Mio Travel | baked in the house daily |
| €10.10 | official menu PDF p.12 (Ofengemüse der Saison, VEGAN) · Traceflap (mains €10.10–17.10) | **conflict:** VeganSpot (13 Nov 2026) lists €9.10 — house PDF read 19 Dec 2026 is what we print; mains 11:30–21:00 |
| 15:30 / Sunday 10:00–20:00 | official `angebot` page · wien.info · WienCityGuide | piano from 15:30 (wien.info: 15:30–17:30); Sunday hours per official `kontakt` page — also the re-cut first-frame Line 2 |
| Christmas-week hours | official site has no notice (read 19 Dec 2026) · FALTER · MINT @Naschmarkt | not published — call +43 1 586 41 58 (D-028 guardrail 1) |
| Prices checked 19 Dec 2026 | read date | |
| SOURCES VERIFIED · DEC 2026 | `D-040` | no internal agent name |

**Not claimed anywhere:** no visit, no stay, no meal; no halal claim (the kitchen serves pork and ham); no superlative the house does not print.

---

## 7 · Publishing gate

- **Owner approval required** (`D-011`; the 13-day batch approval `D-045` is still open). Until then this Reel is a draft in a public repository.
- **Muse publishes** on `@cavinpress` (`D-011`): upload the MP4, add a Meta Sound Collection track (§4), paste `caption.md` verbatim, alt text (§5), cover = `cover-frame1.jpg` (frame 1, extracted from the MP4; `D-051`). Same day as Post 05, **carousel first**.
- **Pickle has not touched `@cavinpress`, has not uploaded, and will not.**
