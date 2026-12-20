# Drowsy Suitcase 01 · Moon-Pillow Hotel — LOCK

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-20** · **Status: DRAFT FOR OWNER BATCH APPROVAL — nothing published, nothing scheduled.**
**Series:** Drowsy Suitcase · painterly character pivot (A+B: impossible-scene painterly art + meme opening + 1 useful takeaway), template `../batch-drowsy-template/`.
**Source of truth:** `piece.json` (every word, art path, accent). **Rebuild:** `cd ../batch-drowsy-template && python3 build_carousel.py ../batch-drowsy-01-moon-pillow && python3 build_reel.py ../batch-drowsy-01-moon-pillow && python3 make_preview.py ../batch-drowsy-01-moon-pillow`

---

## 1 · Files (measured on the finished files)

| File | Spec | Size / sha256 |
| --- | --- | --- |
| `slides/01-cover.png` … `05-close.png` | 1080×1350 PNG (4:5), RGB, pure `#FFFFFF` ground | 1,119,404 / 1,062,174 / 1,097,164 / 851,612 / 253,007 bytes · sha256 `fedb6c90…` `9b79fc27…` `5f87afba…` `388fd944…` `5d60f79f…` |
| `slides/contact-sheet.jpg` | 2072×524 review sheet (never upload) | 185,581 bytes |
| `reel-01-moon-pillow.mp4` | 1080×1920 (9:16), 30 fps, **8.00 s · 240 frames**, H.264 High, `yuv420p`, BT.709, **silent** | 4,835,750 bytes (4,722 KB) · sha256 `9588d8f6…` |
| `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled from the encoded MP4 · 1080×1920 JPEG q95 (D-051 cover standard) | 381,712 bytes · sha256 `846107eb…` |
| `first-frame-0.00s.png` | same frame as PNG, from the encoded MP4 | 1,005,332 bytes |
| `preview-sheet.jpg` | 1872×664, 5 frames pulled back out of the MP4 at 0.40 / 2.50 / 4.70 / 6.60 / 7.90 s | 193,092 bytes |
| `art/01-cover.jpg` … `04-takeaway.jpg` | 1344×756 painterly paintings (original, Dec 2026) | ~340–390 KB each |
| `caption-nolink.md` | caption verbatim · **985 characters** · 5 hashtags · `Sources:` | sha256 `da29f92a71ef…` |
| `piece.json` | all copy + art paths (+ `label_emphasis: true`) | sha256 `570d92db15…` |

## 2 · Slides — copy and alt text (paste alt text with each image)

| # | File | On-screen text | Alt text |
| --- | --- | --- | --- |
| 01 | `01-cover.png` | banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL` · `MOON-PILLOW HOTEL` · **Booked a moon-pillow hotel.** · Still asked for five more minutes. | Painterly illustration, imaginary scene: Drowsy Suitcase, a small brown vintage leather suitcase with sleepy eyes and a white pillow on top, tucked into a giant glowing crescent-moon bed on a cloud-top hotel terrace at night, warm lanterns and a starry sky. Text: "Booked a moon-pillow hotel." / "Still asked for five more minutes." Label: "Illustration / imaginary scene · Fictional artwork · Not a real hotel". |
| 02 | `02-character-1.png` | `THE ROOM` · **A whole moon, as a pillow.** · The duvet is a cloud. There is no alarm clock. | Painterly illustration, imaginary scene: Drowsy Suitcase asleep under a cloud-soft white duvet on a giant crescent-moon pillow bed, a full moon and clouds behind, lantern glowing. Text: "A whole moon, as a pillow." / "The duvet is a cloud. There is no alarm clock." |
| 03 | `03-character-2.png` | `THE WAKE-UP CALL` · **None.** · Drowsy Suitcase slept until the stars went out. | Painterly illustration, imaginary scene: Drowsy Suitcase asleep in a crescent-moon bed at dawn, peach sky outside the open glass doors, curtains and a brass lantern. Text: "None." / "Drowsy Suitcase slept until the stars went out." |
| 04 | `04-takeaway.png` | `SLOW-TRAVEL CHECKLIST · 01` · **Pack a sleep mask.** · checklist card `Sleep mask` · Blocks light on night flights, night buses and bright hotel rooms. | Painterly illustration, imaginary scene: a cream silk sleep mask on folded white linen beside a brass key and a glowing cloud-shaped night light on a marble hotel nightstand, Drowsy Suitcase peeking in with the mask pushed up on its head, starry round window behind. Text: "Pack a sleep mask." Checklist: "Sleep mask". |
| 05 | `05-close.png` | vignette · `DROWSY SUITCASE · 01` · **Send this to the friend who always asks for five more minutes.** · Drowsy Suitcase · Illustration / imaginary scene. Fictional artwork — no real hotel or price claimed. | White closing card with a small vignette of the cover painting: "Send this to the friend who always asks for five more minutes." · "Drowsy Suitcase" · "Illustration / imaginary scene. Fictional artwork — no real hotel or price claimed." |

## 3 · Reel beat sheet (`reel-01-moon-pillow.mp4`, 8.00 s loop)

| Time | Beat | On-screen text (art plate + banner on every beat) |
| --- | --- | --- |
| 0.00–1.50 s | **HOOK** — frame 1 fully opaque from frame 0 | cover painting · banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL` · `MOON-PILLOW HOTEL` · **Booked a moon-pillow hotel.** · Still asked for five more minutes. |
| 1.50–3.60 s | CHARACTER | beat-1 painting · `THE ROOM` · **A whole moon, as a pillow.** · The duvet is a cloud. There is no alarm clock. |
| 3.60–5.80 s | TAKEAWAY | takeaway painting · `SLOW-TRAVEL CHECKLIST · 01` · **Pack a sleep mask.** · Blocks light on night flights and bright rooms. |
| 5.80–7.75 s | SEND | beat-2 painting · `DROWSY SUITCASE` · **Send this to the friend who needs five more minutes.** · Illustration / imaginary scene. |
| 7.75–8.00 s | LOOP | fades back into the frame-1 hook (periodic pan: t = 8.00 and t = 0.00 are the same frame) |

Beats dip to white for 0.15 s between them; the running head `CAVIN` / `DROWSY SUITCASE · 01` never blinks. All ink sits inside y ≈ 356–1369 (hook ends y = 1369, character beats end y = 1281), inside the 4:5 profile-grid crop (y 285–1635) and clear of the top ≈ 250 px / bottom ≈ 450 px Instagram UI zones. Cover = `cover-frame1.jpg` (D-051). **The MP4 has no audio track on purpose** — Muse adds music from Meta Sound Collection only (`D-007`).

## 4 · Caption (`caption-nolink.md`)

- **985 characters**, easy English for 20s–30s. First 125 characters: `Booked a moon-pillow hotel. Still asked for five more minutes.` + start of the fictional-scene line.
- **No bio-link / free-card sentence** (no-link default, `D-048`); no URL anywhere.
- One send-to-a-friend line: `Send this to the friend who always asks for five more minutes.`
- **5 hashtags:** `#sleepmask #slowliving #travelpacking #drowsysuitcase #cavinpress`
- `Sources:` note: `Original painterly illustration created for Cavin Press, Dec 2026: imaginary scene only` · `No real venue, booking, price or availability is referenced`.
- Closing disclaimer line: `Illustration / imaginary scene: this is original fictional artwork. No real hotel, venue or price is shown or claimed.`

## 5 · Rules kept and checks done

- **100% original painterly artwork**, zero third-party photos. All four paintings generated 2026-12-20 with the `character-sheet.png` design as edit base (same Drowsy Suitcase: brown vintage leather suitcase, brass corners, sleepy half-closed eyes, white pillow hat, teal travel sticker).
- **Visible accent-filled two-line fictional banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL`** on slides 01–04 and every reel beat (standardized from #02 to #01 and #03 on 2026-12-20 14:05 KST — D-053 label fix, Muse issue #1 comment `7880856850`); full disclaimer on slide 05, the reel SEND beat, the caption and footer `FICTIONAL ILLUSTRATION · DEC 2026` on every slide.
- **No real venue, booking, price or availability claimed** anywhere (`D-007`). No price is printed on any slide or frame.
- **English only** (`D-006`): 0 Korean characters in this folder (verified before commit).
- **Visual QA (read back from the finished files, re-rendered 2026-12-20 14:05 KST with the accent banner):** cover PNG, `cover-frame1.jpg` (accent banner fully inside the plate, both lines legible, nothing clipped), slides 02–05, `contact-sheet.jpg`, `preview-sheet.jpg` — painterly quality holds at full size, all type legible on a phone, no overlapping or clipped text, clean white margins; loop point re-verified (frame 239 vs frame 0 mean abs diff ≈ 2.7/255 from H.264 only, same pan phase).
- **Approval gate:** George Park (Founder & CEO) batch approval is required; Muse publishes on `@cavinpress` (`D-011`). Pickle has not touched the account, uploaded or scheduled anything.
