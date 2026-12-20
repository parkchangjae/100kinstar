# Drowsy Suitcase · Painterly Visual Template (v1 · December 2026)

**Prepared by:** Pickle (COO / Head of Production) · **2026-12-20** · **Status: DRAFT FOR OWNER BATCH APPROVAL — nothing published, nothing scheduled.**
The repeatable template for the Dec 21+ `@cavinpress` painterly character pivot: **A+B = impossible-scene painterly art + meme opening + one useful takeaway**, starring the original character **Drowsy Suitcase** (Bird's #40 selection; character sheet `character-sheet.png` in this folder).
Every slide and every reel frame is **100% original painterly artwork** (created for Cavin Press in Dec 2026, zero third-party photos) and carries a visible **`ILLUSTRATION / IMAGINARY SCENE`** label.

---

## 1 · What is in this folder

| File | What it does |
| --- | --- |
| `character-sheet.png` | Drowsy Suitcase character reference (front, side, sleepy pose). Used as the `--edit` base for every painting so the character stays the same. |
| `drowsy_common.py` | Shared drawing helpers: fonts, tracked display/label text, headline fitting, painting crop, the fictional-artwork banner. |
| `build_carousel.py` | Renders the 5-slide 4:5 carousel (`1080x1350` PNG, pure `#FFFFFF` ground) for one piece folder. |
| `build_reel.py` | Renders the 8.00 s 9:16 seamless-loop pilot Reel (`1080x1920` MP4, 30 fps, silent) + extracts `cover-frame1.jpg` and `first-frame-0.00s.png` from the encoded MP4. |
| `make_preview.py` | Review sheets: `slides/contact-sheet.jpg` (5 slides in a row) and `preview-sheet.jpg` (5 frames pulled back out of the MP4 at 0.40 / 2.50 / 4.70 / 6.60 / 7.90 s). |
| `fonts/PlusJakartaSans.ttf` | SIL OFL variable font (Regular / Medium / SemiBold / Bold / ExtraBold), licence in `fonts/OFL-PlusJakartaSans.txt`. Used for every line: wordmark, headlines, sublines, tracked labels, checklist card and footer. |

## 2 · One piece = one folder

```
drafts/batch-drowsy-NN-<slug>/
  piece.json                every word, the art paths and the accent colour
  art/01-cover.jpg          1344x756 painterly painting (16:9)
  art/02-<beat>.jpg         character beat 1
  art/03-<beat>.jpg         character beat 2
  art/04-takeaway.jpg       takeaway still life
  slides/01-cover.png       1080x1350 PNG  (upload 1)
  slides/02-character-1.png 1080x1350 PNG  (upload 2)
  slides/03-character-2.png 1080x1350 PNG  (upload 3)
  slides/04-takeaway.png    1080x1350 PNG  (upload 4)
  slides/05-close.png       1080x1350 PNG  (upload 5)
  slides/contact-sheet.jpg  review only, never upload
  reel-NN-<slug>.mp4        1080x1920, 30 fps, 8.00 s, silent H.264
  cover-frame1.jpg          frame 1 (t = 0.00 s) pulled from the encoded MP4 — upload cover (D-051)
  first-frame-0.00s.png     the same frame as PNG
  preview-sheet.jpg         review only, never upload
  caption-nolink.md         caption verbatim: easy English, <= 5 hashtags, no link sentence, Sources note
  LOCK.md                   alt text, beat sheet, measured specs, rules, approval gate
```

## 3 · The template (v1)

**Palette & type:** pure `#FFFFFF` ground · Plus Jakarta Sans (Gothic sans-serif, SIL OFL) display/text — SemiBold headlines, Regular sublines, ExtraBold `CAVIN` wordmark (**INK** `#0C0C0C`, soft `#322E2A`) · same family Bold tracked labels (`#706A63`) · one oxblood accent `#7A3226` · hairline rules `#D4D0C8` · pure `#FFFFFF` margin around every painting plate.

**Carousel · 1080×1350 (4:5)**

| Slide | Content | Layout |
| --- | --- | --- |
| 01 Cover | place kicker + meme contrast headline (≤ 6 words) + contrast sub-line (≤ 6 words) | running head `CAVIN` / `DROWSY SUITCASE · NN`; painting plate `936×756` at `(72,126)`; **banner `ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL`** on the plate at `(92,146)`; kicker at `y=918`; headline from `y=958`; footer `CAVIN PRESS · DROWSY SUITCASE · NN` / `FICTIONAL ILLUSTRATION · DEC 2026` |
| 02 Beat 1 | calm, low-energy reaction (kicker / short headline / one explanatory line) | same as 01 |
| 03 Beat 2 | second reaction beat | same as 01 |
| 04 Takeaway | one save-worthy slow-travel packing tip | painting plate `936×560`; kicker `SLOW-TRAVEL CHECKLIST · NN`; headline; checklist card `840×112` with ticked box + item; one note line under it |
| 05 Close | clean send-to-a-friend card | `340×340` cover vignette; kicker; send line (Plus Jakarta Sans SemiBold); accent rule; `Drowsy Suitcase`; fictional-artwork disclaimer; footer |

**Reel · 1080×1920 (9:16), 30 fps, 8.00 s (240 frames), silent H.264 High · CRF 16 · BT.709**

| Time | Beat | On screen |
| --- | --- | --- |
| 0.00–1.50 s | **HOOK** (fully opaque from frame 0) | painting plate `936×704` + chip + kicker + meme headline + contrast sub-line |
| 1.50–3.60 s | CHARACTER | beat-1 painting, slow pan, reaction line |
| 3.60–5.80 s | TAKEAWAY | takeaway painting, checklist kicker, tip, one-line reason |
| 5.80–7.75 s | SEND | beat-2 painting, `Send this to the friend…` line, `Illustration / imaginary scene.` |
| 7.75–8.00 s | LOOP | fades back into the frame-1 hook; the hook pan is periodic over 8.0 s, so t = 8.00 and t = 0.00 are the same frame → seamless loop |

Beats dip to white for 0.15 s between them (no double-exposed text). The running head `CAVIN` / `DROWSY SUITCASE · NN` is drawn after the beat blend so it never blinks. All ink sits inside `y ≈ 356–1470`, inside the 4:5 profile-grid crop (`y 285–1635`); the top ≈ 250 px and bottom ≈ 450 px stay clear for the Instagram UI.

**Visible fictional-artwork banner (every piece):** the accent-filled two-line banner sits on the top-left of every painting plate (slides 1–4 and every reel beat): **`ILLUSTRATION / IMAGINARY SCENE` / `FICTIONAL ARTWORK · NOT A REAL HOTEL`**. It is the template default — `label_emphasis` defaults to `true` in `build_carousel.py` and `build_reel.py` — and was standardized across #01–#03 on 2026-12-20 at Muse's request (D-053 label fix: the hook line must read as fiction at grid size). An optional `piece.json` `"label_sub"` replaces the second line when the scene is not a hotel (#03 uses `FICTIONAL ARTWORK · NOT A REAL TRAIN`); `label_emphasis: false` falls back to the old single-line cream-white chip. Slide 5 and the reel SEND beat repeat `Illustration / imaginary scene.` under the send line, and the caption closes with a fictional-illustration `Sources:` note.

## 4 · Rules baked in

- **Title / caption English only** — repository is 100% English (`D-006`); 0 Korean characters verified with `git -C 100kinstar grep -I -lP '[\x{AC00}-\x{D7A3}]'`.
- **No real venue, booking, price or availability is claimed** — the worlds are imaginary; no price appears on any card or frame (`D-007`).
- **No bio-link / free-card sentence** — `caption-nolink.md` is the no-link default (`D-048`).
- **Caption:** first ≤ 125 characters carry the hook · easy English for 20s–30s · one send-to-a-friend line · max 5 hashtags · `Sources:` note.
- **Cover standard `D-051`:** every reel ships `cover-frame1.jpg` (frame 1 at t = 0.00 s, pulled from the encoded MP4).
- **`D-011`:** Pickle never touches `@cavinpress`; Muse publishes after George Park's batch approval. **Nothing here is published or scheduled.**

## 5 · Rebuild

```
cd drafts/batch-drowsy-template
python3 build_carousel.py ../batch-drowsy-01-moon-pillow
python3 build_reel.py     ../batch-drowsy-01-moon-pillow
python3 make_preview.py   ../batch-drowsy-01-moon-pillow
```

Needs Python 3 with Pillow + NumPy, and `ffmpeg`/`ffprobe` on PATH. Measured render time: carousel ≈ 2–3 s, reel ≈ 19 s, preview sheets ≈ 2 s per piece.

## 6 · How to add piece #4 (the repeatable loop)

1. `mkdir drafts/batch-drowsy-04-<slug>/art drafts/batch-drowsy-04-<slug>/slides`.
2. Create four paintings with the character sheet as the edit base (same style suffix on every prompt so the look stays locked):
   `images '<scene prompt>. Using this exact character design (Drowsy Suitcase …) and the same loose painterly oil-on-canvas brush style … No text, no lettering, no watermark, no signature, no logos.' --edit downloads/drowsy-character-sheet.png --out <raw>.png`
   — one cover scene, two character beats, one takeaway still life. Convert to `art/*.jpg` (quality 93, 1344×756).
3. Copy a `piece.json`, edit `number`, `slug`, `reel_file`, `header_label`, `art` paths, and the `slides` copy: `cover` (kicker + ≤ 6-word meme headline + ≤ 6-word contrast line), `beat1`, `beat2`, `takeaway` (kicker / main / item / note / reel_sub), `close` (send / reel_send / signature / disclaimer). `label_emphasis` defaults to `true` (the accent two-line banner is standard on every plate); add `"label_sub"` to change the second line when the scene is not a hotel (e.g. `FICTIONAL ARTWORK · NOT A REAL TRAIN` on #03).
4. Run the three commands from §5. Read `slides/contact-sheet.jpg` and `preview-sheet.jpg` (and the cover PNG) to check: painterly quality, legible type, clean margins, no overlapping or clipped text, chip label visible on the plate.
5. Write `caption-nolink.md` and `LOCK.md` from the previous piece's files; check the caption is ≤ 1,250 characters with ≤ 5 hashtags and the hook inside the first 125 characters.
6. Verify 0 Korean characters, `git add`, commit, push to `origin main`.

## 7 · First batch built on this template

| # | Folder | Headline | Takeaway |
| --- | --- | --- | --- |
| 01 | `drafts/batch-drowsy-01-moon-pillow/` | Booked a moon-pillow hotel. / Still asked for five more minutes. | Pack a sleep mask. |
| 02 | `drafts/batch-drowsy-02-waterfall-suite/` | Booked the world's-edge waterfall suite. / Asked for a quieter room. | Add earplugs to your packing list. |
| 03 | `drafts/batch-drowsy-03-floating-train/` | Floating breakfast train above the sea. / Still packed a backup snack. | Carry a reusable snack container. |

Each piece has its own `LOCK.md` with per-slide alt text, the reel beat sheet, measured file specs and SHA-256 prefixes.
