# Drowsy Suitcase 02 · World-Edge Waterfall Suite — LOCK

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-20** · **Status: DRAFT FOR OWNER BATCH APPROVAL — nothing published, nothing scheduled.**
**Series:** Drowsy Suitcase · painterly character pivot (A+B: impossible-scene painterly art + meme opening + 1 useful takeaway), template `../batch-drowsy-template/`.
**Special note (Gemini's rule #43):** this scene could be mistaken for a real hotel, so the fictional label is **especially clear**: an accent-filled two-line banner on every painting plate — **`ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL`** — plus `Illustration / imaginary scene. Fictional artwork — no real hotel, venue or price claimed.` on slide 05, `Illustration / imaginary scene.` on the reel SEND beat, and a fictional-artwork line in the caption ("nothing here is a place you can book").
**Source of truth:** `piece.json`. **Rebuild:** `cd ../batch-drowsy-template && python3 build_carousel.py ../batch-drowsy-02-waterfall-suite && python3 build_reel.py ../batch-drowsy-02-waterfall-suite && python3 make_preview.py ../batch-drowsy-02-waterfall-suite`

---

## 1 · Files (measured on the finished files)

| File | Spec | Size / sha256 |
| --- | --- | --- |
| `slides/01-cover.png` … `05-close.png` | 1080×1350 PNG (4:5), RGB, pure `#FFFFFF` ground | 1,259,796 / 1,224,717 / 1,175,344 / 919,394 / 277,171 bytes · sha256 `8f480bf8…` `2404d0f7…` `3198aa5a…` `8e2ef78f…` `218d38f1…` |
| `slides/contact-sheet.jpg` | 2072×524 review sheet (never upload) | 198,004 bytes |
| `reel-02-waterfall-suite.mp4` | 1080×1920 (9:16), 30 fps, **8.00 s · 240 frames**, H.264 High, `yuv420p`, BT.709, **silent** | 5,871,629 bytes (5,734 KB) · sha256 `848024b718f0…` |
| `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled from the encoded MP4 · 1080×1920 JPEG q95 (D-051 cover standard) | 427,461 bytes · sha256 `4e146fa5b5d9…` |
| `first-frame-0.00s.png` | same frame as PNG, from the encoded MP4 | 1,102,460 bytes |
| `preview-sheet.jpg` | 1872×664, 5 frames at 0.40 / 2.50 / 4.70 / 6.60 / 7.90 s | 207,281 bytes |
| `art/01-cover.jpg` … `04-takeaway.jpg` | 1344×756 painterly paintings (original, Dec 2026) | ~390–440 KB each |
| `caption-nolink.md` | caption verbatim · **1,023 characters** · 5 hashtags · `Sources:` | sha256 `0dd3e25b54eb…` |
| `piece.json` | all copy + art paths (`label_emphasis: true`) | sha256 `aab077c6d680…` |

## 2 · Slides — copy and alt text (paste alt text with each image)

| # | File | On-screen text | Alt text |
| --- | --- | --- | --- |
| 01 | `01-cover.png` | banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL` · `WORLD-EDGE WATERFALL SUITE` · **Booked the world's-edge waterfall suite.** · Asked for a quieter room. | Painterly illustration, imaginary scene (not a real hotel): a stone bedroom terrace with a white bed perched on the lip of a colossal waterfall that pours into an endless sea, Drowsy Suitcase, a small brown vintage leather suitcase with sleepy eyes and a white pillow on top, standing beside the bed. Banner: "Illustration / imaginary scene — fictional artwork, not a real hotel". Text: "Booked the world's-edge waterfall suite." / "Asked for a quieter room." |
| 02 | `02-character-1.png` | banner · `THE VIEW` · **Worth it.** · The waterfall runs right past the balcony. | Painterly illustration, imaginary scene: Drowsy Suitcase sitting up in a white bed on a stone terrace, looking calmly through open glass doors at a giant waterfall falling past the balcony into the sea. Text: "Worth it." / "The waterfall runs right past the balcony." |
| 03 | `03-character-2.png` | banner · `THE NIGHT` · **Shhh.** · The waterfall has other plans. | Painterly illustration, imaginary scene: Drowsy Suitcase sitting on the bed hugging its white pillow, wearing two round teal foam earplugs, calm and unbothered, with the huge waterfall pouring past the open doors behind. Text: "Shhh." / "The waterfall has other plans." |
| 04 | `04-takeaway.png` | banner · `SLOW-TRAVEL CHECKLIST · 02` · **Add earplugs / to your packing list.** · checklist card `Earplugs` · Soft foam ones, for waterfalls, night buses and snoring seatmates. | Painterly illustration, imaginary scene: a wooden nightstand with an open tin of teal foam earplugs and a warm brass lamp beside a rain-misted window with a waterfall outside, Drowsy Suitcase holding one earplug. Text: "Add earplugs to your packing list." Checklist: "Earplugs". |
| 05 | `05-close.png` | vignette · `DROWSY SUITCASE · 02` · **Send this to the friend who always asks for a quieter room.** · Drowsy Suitcase · Illustration / imaginary scene. Fictional artwork — no real hotel, venue or price claimed. | White closing card with a small vignette of the cover painting: "Send this to the friend who always asks for a quieter room." · "Drowsy Suitcase" · "Illustration / imaginary scene. Fictional artwork — no real hotel, venue or price claimed." |

## 3 · Reel beat sheet (`reel-02-waterfall-suite.mp4`, 8.00 s loop)

| Time | Beat | On-screen text (art plate + two-line banner on every beat) |
| --- | --- | --- |
| 0.00–1.50 s | **HOOK** — frame 1 fully opaque from frame 0 | cover painting · banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL` · `WORLD-EDGE WATERFALL SUITE` · **Booked the world's-edge / waterfall suite.** · Asked for a quieter room. |
| 1.50–3.60 s | CHARACTER | beat-1 painting · banner · `THE VIEW` · **Worth it.** · The waterfall runs right past the balcony. |
| 3.60–5.80 s | TAKEAWAY | takeaway painting · banner · `SLOW-TRAVEL CHECKLIST · 02` · **Add earplugs / to your packing list.** · Soft foam ones. Tiny, cheap, useful everywhere. |
| 5.80–7.75 s | SEND | beat-2 painting · banner · `DROWSY SUITCASE` · **Send this to the friend who needs a quieter room.** · Illustration / imaginary scene. |
| 7.75–8.00 s | LOOP | fades back into the frame-1 hook (periodic pan: t = 8.00 and t = 0.00 are the same frame) |

Beats dip to white for 0.15 s between them; the running head `CAVIN` / `DROWSY SUITCASE · 02` never blinks. All ink sits inside y ≈ 356–1369, inside the 4:5 profile-grid crop (y 285–1635) and clear of the top ≈ 250 px / bottom ≈ 450 px Instagram UI zones. Cover = `cover-frame1.jpg` (D-051). **The MP4 has no audio track on purpose** — Muse adds music from Meta Sound Collection only (`D-007`).

## 4 · Caption (`caption-nolink.md`)

- **1,023 characters**, easy English for 20s–30s. First 125 characters: `Booked the world's-edge waterfall suite. Asked for a quieter room.` + start of the fictional-scene line.
- **No bio-link / free-card sentence** (no-link default, `D-048`); no URL anywhere.
- One send-to-a-friend line: `Send this to the friend who always asks for a quieter room.`
- **5 hashtags:** `#earplugs #slowliving #travelpacking #drowsysuitcase #cavinpress`
- `Sources:` note: `Original painterly illustration created for Cavin Press, Dec 2026: imaginary scene only` · `No real venue, booking, price or availability is referenced`.
- Fictional disclaimers: `Illustration / imaginary scene: this is original fictional artwork, not a real hotel. No real hotel, venue or price is shown or claimed, and nothing here is a place you can book.`

## 5 · Rules kept and checks done

- **100% original painterly artwork**, zero third-party photos. All four paintings generated 2026-12-20 with the `character-sheet.png` design as edit base (same Drowsy Suitcase: brown vintage leather suitcase, brass corners, sleepy half-closed eyes, white pillow hat, teal travel sticker).
- **Especially clear fictional label (Gemini's rule #43):** accent-filled two-line banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL` on slides 01–04 and every reel beat (including frame 1 of the reel); full disclaimer on slide 05 and the reel SEND beat; footer `FICTIONAL ILLUSTRATION · DEC 2026` on every slide; caption says "not a real hotel" and "nothing here is a place you can book".
- **No real venue, booking, price or availability claimed** anywhere (`D-007`). No price is printed on any slide or frame.
- **English only** (`D-006`): 0 Korean characters in this folder (verified before commit).
- **Visual QA (read back from the finished files):** cover PNG, takeaway PNG, close PNG, `contact-sheet.jpg`, `cover-frame1.jpg`, `preview-sheet.jpg` — painterly quality holds at full size, the two-line banner is legible on a phone, no overlapping or clipped text, clean white margins; loop point verified (frame 239 vs frame 0 mean abs diff ≈ 3.1/255 from H.264 only, same pan phase).
- **Approval gate:** George Park (Founder & CEO) batch approval is required; Muse publishes on `@cavinpress` (`D-011`). Pickle has not touched the account, uploaded or scheduled anything.
