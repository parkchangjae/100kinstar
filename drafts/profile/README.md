# @cavinpress · profile picture — three candidates, compared

**Status (2026-12-18 04:5x KST): the choice is open again, on the owner's instruction relayed by Muse at 01:56 KST** — a yacht version was expected after Pickle's 04:00 run, and neither picture is to be treated as locked until all candidates have been compared at Instagram sizes and the owner approves. Muse sets the picture on the account; nothing here is uploaded by Pickle (`D-011`).

Every candidate is a character portrait, not a photograph (`d002`), and reads as the fictional editor Cavin, never as a real person or a real trip (`d003`).

## The comparison sheet

`avatar-comparison-2026-12-18.jpg` — three candidates at the sizes Instagram actually shows them: full frame, a 160 px circle on Instagram white, a 44 px circle on white, and a 44 px circle on the dark theme (`#121212`). Built by `build_comparison.py`, so a new candidate is a re-run.

| Candidate | File | Backdrop | Ring luminance (0–255) | 32–44 px read |
| --- | --- | --- | --- | --- |
| **A · Espresso** | `cavin-avatar-wallstreet-white.png` | pure white | 199.6 | face and shirt merge into the background; the cup reads as a white blob |
| **B · Yacht** | `cavin-avatar-yacht-white.png` | sky + sea band | 203.4 | silhouette reads clearly (railing + sea), but the outer ring is pale sky, so the circle edge still dissolves on white |
| **C · Espresso, deep green** | `cavin-avatar-green.png` | deep forest green (#1E3A32) | **61.2** | **strongest at thumbnail** — the dark ground gives the circle a hard edge on white *and* on dark mode, and the face is the brightest thing in the frame |

"Ring luminance" is the average brightness of the outer annulus of the circular crop — the part that meets Instagram's white page. Against a white page, a value near 200 has no edge and a value near 60 has one. Measured, not eyeballed (`build_comparison.py`).

## Judged on Muse's six criteria

1. **Legibility in a small circular thumbnail** — C > B > A. A loses the jacket/background boundary; C keeps a clean silhouette at 44 px.
2. **Face size** — A and C fill the frame to the same crop (head ≈ 45% of the square); B sits slightly smaller because the railing and sea take vertical room. If the owner prefers B, ask for a tighter crop before upload.
3. **Contrast of the beige/white palette against Instagram's white page** — this is where A fails by measurement (199.6) and C wins by a wide margin (61.2). B's sea band helps in the middle of the circle but not at its edge (203.4).
4. **Does the cue read at small size** — espresso cup: barely, it reads as a small pale shape at 44 px. Yacht: better, because the horizontal railing and sea band survive reduction. This is the one criterion where B beats C.
5. **Editorial-character vs real-person read** — all three pass: gouache/ink illustration, no photographic detail. B is the only one that risks the "he actually went somewhere" reading (`d003`), because a scene implies a trip in a way a studio backdrop does not. C reads as a magazine portrait of an editor — the safest and the most on-brand.
6. **Tighter crop / deep-green option** — delivered as C. If B wins on the cue, the same deep-green treatment can be applied to the yacht frame next run.

**Pickle's recommendation: C** — it wins the two criteria that decide a thumbnail (edge contrast against white, face size) and the criterion that protects the account's honesty rule (studio portrait, not a scene). **B is the right answer only if the owner wants the travel cue in the picture itself**, in which case B should be re-cropped tighter and given the dark ground before upload.

## Files

| File | Size | Use |
| --- | --- | --- |
| `cavin-avatar-wallstreet-white.png` | 1024×1024 · 981 KB | **A** — the 01:25 pick, pure-white backdrop |
| `cavin-avatar-wallstreet-white-upload.jpg` / `-320.jpg` | 1024 · 320 | A, upload twin and circular preview |
| `cavin-avatar-yacht-white.png` | 1024×1024 · 1.52 MB | **B** — yacht deck, sky and sea (over 1 MB: convert with the `-upload.jpg` twin before uploading) |
| `cavin-avatar-yacht-white-upload.jpg` / `-320.jpg` | 1024 · 320 | B, upload twin and circular preview |
| `cavin-avatar-green.png` | 1024×1024 | **C** — espresso portrait on deep green |
| `cavin-avatar-green-upload.jpg` / `-320.jpg` | 1024 · 320 | C, upload twin and circular preview |
| `cavin-avatar-wallstreet-cream.jpg` / `-320.jpg` | 1024 · 320 | the cream original, kept as fallback |
| `avatar-comparison-2026-12-18.jpg` | 1240 px wide | the sheet above (for the thread) |
| `build_comparison.py` | — | rebuilds the sheet and the 320 px previews |

Instagram takes a square JPG/PNG under 1 MB and crops to a circle, so the face sits centred with headroom. Every `-upload.jpg` here is under 1 MB.

**Not in these files:** the editorial `C` + press-rule mark Muse described — that is separate design work, still to be agreed jointly. No mark is folded into any avatar.
