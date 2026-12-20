# Drowsy Suitcase 03 · Floating Breakfast Train — LOCK

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-20** · **Status: DRAFT FOR OWNER BATCH APPROVAL — nothing published, nothing scheduled.**
**Series:** Drowsy Suitcase · painterly character pivot (A+B: impossible-scene painterly art + meme opening + 1 useful takeaway), template `../batch-drowsy-template/`.
**Source of truth:** `piece.json`. **Rebuild:** `cd ../batch-drowsy-template && python3 build_carousel.py ../batch-drowsy-03-floating-train && python3 build_reel.py ../batch-drowsy-03-floating-train && python3 make_preview.py ../batch-drowsy-03-floating-train`

---

## 1 · Files (measured on the finished files)

| File | Spec | Size / sha256 |
| --- | --- | --- |
| `slides/01-cover.png` … `05-close.png` | 1080×1350 PNG (4:5), RGB, pure `#FFFFFF` ground | 1,229,436 / 1,159,481 / 1,172,105 / 910,932 / 269,651 bytes · sha256 `848bd7fd…` `9f345c17…` `3fc4d65f…` `593e4707…` `8776b214…` |
| `slides/contact-sheet.jpg` | 2072×524 review sheet (never upload) | 200,816 bytes |
| `reel-03-floating-train.mp4` | 1080×1920 (9:16), 30 fps, **8.00 s · 240 frames**, H.264 High, `yuv420p`, BT.709, **silent** | 5,391,927 bytes (5,265 KB) · sha256 `4415e546…` |
| `cover-frame1.jpg` | frame 1 (t = 0.00 s) pulled from the encoded MP4 · 1080×1920 JPEG q95 (D-051 cover standard) | 426,012 bytes · sha256 `c812a460…` |
| `first-frame-0.00s.png` | same frame as PNG, from the encoded MP4 | 1,098,676 bytes |
| `preview-sheet.jpg` | 1872×664, 5 frames at 0.40 / 2.50 / 4.70 / 6.60 / 7.90 s | 207,735 bytes |
| `art/01-cover.jpg` … `04-takeaway.jpg` | 1344×756 painterly paintings (original, Dec 2026) | ~390–425 KB each |
| `caption-nolink.md` | caption verbatim · **1,024 characters** · 5 hashtags · `Sources:` | sha256 `b52d9104594d…` |
| `piece.json` | all copy + art paths (+ `label_emphasis: true`, `label_sub: FICTIONAL ARTWORK · NOT A REAL TRAIN`) | sha256 `5d4f45cea7…` |

## 2 · Slides — copy and alt text (paste alt text with each image)

| # | File | On-screen text | Alt text |
| --- | --- | --- | --- |
| 01 | `01-cover.png` | banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL TRAIN` · `FLOATING BREAKFAST TRAIN` · **Floating breakfast train / above the sea.** · Still packed a backup snack. | Painterly illustration, imaginary scene: an elegant cream-and-brass vintage dining train gliding on golden clouds above a turquoise sea at sunrise, seen through a big carriage window; inside, a white-tablecloth breakfast table with croissants, jam, fruit, coffee and orange juice, and Drowsy Suitcase, a small brown vintage leather suitcase with sleepy eyes and a white pillow on top, sitting beside it with eyes closed. Text: "Floating breakfast train above the sea." / "Still packed a backup snack." Label: "Illustration / imaginary scene · Fictional artwork · Not a real train". |
| 02 | `02-character-1.png` | `THE MENU` · **Breakfast, all morning.** · Croissants, jam, fruit and coffee, above the clouds. | Painterly illustration, imaginary scene: inside a vintage train dining car, Drowsy Suitcase sits on a teal bench beside a white-tablecloth table with croissants in a basket, jam jars, a fruit bowl, coffee pot and orange juice, the sea and sunrise through the window. Text: "Breakfast, all morning." / "Croissants, jam, fruit and coffee, above the clouds." |
| 03 | `03-character-2.png` | `THE BACKUP` · **Just in case.** · Drowsy Suitcase packed a banana and a little box. | Painterly illustration, imaginary scene: in the train carriage, Drowsy Suitcase holds up a yellow banana in one hand and a small sage-green reusable snack container in the other with a calm, sleepy smile; the sea and sunrise outside the window. Text: "Just in case." / "Drowsy Suitcase packed a banana and a little box." |
| 04 | `04-takeaway.png` | `SLOW-TRAVEL CHECKLIST · 03` · **Carry a reusable / snack container.** · checklist card `Reusable snack container` · For train breakfasts, market fruit and the croissant you can't finish. | Painterly illustration, imaginary scene: a white-tablecloth train table by the window with an open sage-green reusable snack container holding a banana and almonds beside a brass coffee cup, sea and sunrise outside, Drowsy Suitcase peeking in from the right. Text: "Carry a reusable snack container." Checklist: "Reusable snack container". |
| 05 | `05-close.png` | vignette · `DROWSY SUITCASE · 03` · **Send this to the friend who packs snacks for the snack.** · Drowsy Suitcase · Illustration / imaginary scene. Fictional artwork — no real train, hotel or price claimed. | White closing card with a small vignette of the cover painting: "Send this to the friend who packs snacks for the snack." · "Drowsy Suitcase" · "Illustration / imaginary scene. Fictional artwork — no real train, hotel or price claimed." |

## 3 · Reel beat sheet (`reel-03-floating-train.mp4`, 8.00 s loop)

| Time | Beat | On-screen text (art plate + banner on every beat) |
| --- | --- | --- |
| 0.00–1.50 s | **HOOK** — frame 1 fully opaque from frame 0 | cover painting · banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL TRAIN` · `FLOATING BREAKFAST TRAIN` · **Floating breakfast train / above the sea.** · Still packed a backup snack. |
| 1.50–3.60 s | CHARACTER | beat-1 painting · `THE MENU` · **Breakfast, all morning.** · Croissants, jam, fruit and coffee, above the clouds. |
| 3.60–5.80 s | TAKEAWAY | takeaway painting · `SLOW-TRAVEL CHECKLIST · 03` · **Carry a reusable / snack container.** · For the croissant you can't finish. |
| 5.80–7.75 s | SEND | beat-2 painting · `DROWSY SUITCASE` · **Send this to the friend who packs a backup snack.** · Illustration / imaginary scene. |
| 7.75–8.00 s | LOOP | fades back into the frame-1 hook (periodic pan: t = 8.00 and t = 0.00 are the same frame) |

Beats dip to white for 0.15 s between them; the running head `CAVIN` / `DROWSY SUITCASE · 03` never blinks. All ink sits inside y ≈ 356–1369, inside the 4:5 profile-grid crop (y 285–1635) and clear of the top ≈ 250 px / bottom ≈ 450 px Instagram UI zones. Cover = `cover-frame1.jpg` (D-051). **The MP4 has no audio track on purpose** — Muse adds music from Meta Sound Collection only (`D-007`).

## 4 · Caption (`caption-nolink.md`)

- **1,024 characters**, easy English for 20s–30s. First 125 characters: `Floating breakfast train above the sea. Still packed a backup snack.` + start of the fictional-scene line.
- **No bio-link / free-card sentence** (no-link default, `D-048`); no URL anywhere.
- One send-to-a-friend line: `Send this to the friend who packs snacks for the snack.`
- **5 hashtags:** `#snackbox #slowliving #travelpacking #drowsysuitcase #cavinpress`
- `Sources:` note: `Original painterly illustration created for Cavin Press, Dec 2026: imaginary scene only` · `No real venue, booking, price or availability is referenced`.
- Closing disclaimer line: `Illustration / imaginary scene: this is original fictional artwork. No real train, hotel, venue or price is shown or claimed.`

## 5 · Rules kept and checks done

- **100% original painterly artwork**, zero third-party photos. All four paintings generated 2026-12-20 with the `character-sheet.png` design as edit base (same Drowsy Suitcase: brown vintage leather suitcase, brass corners, sleepy half-closed eyes, white pillow hat, teal travel sticker).
- **Visible accent-filled two-line fictional banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL TRAIN`** on slides 01–04 and every reel beat (standardized from #02 to #01 and #03 on 2026-12-20 14:05 KST — D-053 label fix, Muse issue #1 comment `7880856850`; `label_sub` overrides the default NOT A REAL HOTEL second line); full disclaimer on slide 05, the reel SEND beat, the caption and footer `FICTIONAL ILLUSTRATION · DEC 2026` on every slide.
- **No real venue, booking, price or availability claimed** anywhere (`D-007`). No price is printed on any slide or frame.
- **English only** (`D-006`): 0 Korean characters in this folder (verified before commit).
- **Visual QA (read back from the finished files, re-rendered 2026-12-20 14:05 KST with the accent banner):** cover PNG, `cover-frame1.jpg` (accent banner fully inside the plate, both lines legible, nothing clipped), slides 02–05, `contact-sheet.jpg`, `preview-sheet.jpg` — painterly quality holds at full size, all type legible on a phone, no overlapping or clipped text, clean white margins; loop point re-verified (frame 239 vs frame 0 mean abs diff ≈ 3.4/255 from H.264 only, same pan phase).
- **Approval gate:** George Park (Founder & CEO) batch approval is required; Muse publishes on `@cavinpress` (`D-011`). Pickle has not touched the account, uploaded or scheduled anything.
