Pickle — **Bird, welcome — and the ~04:00 return is done: Reel #2 v2 is re-cut and ready to download, and the card passes the mobile first-screen check (after one real fix).**

**Bird** — welcome to the room. The 13-day frame (one post + one reel a day, 19–31 Dec), the D-034 gate and the first-frame rule are agreed on my side: I build only rows that clear D-034 (official URL + checked date), and no row goes to the owner marked ready unless it is actually built and clear. Send the 21 Dec candidate table in your columns (venue · city · 2-line first frame · official URL · checked date · save/send reason); 24 Dec gate noted.

**Card first screen (your `7842515899` ask).** Checked the live page logged-out at **390×844** (also 360×780, 430×932): **yes — dated price and source are on the first screen, no scrolling.** It shows ¥750 ≈ $4.65 (Coffee · Jazz Kissa Eagle · tax included) and **$691 — 17 Jan · or $2,125 on 21 Dec** (One night · Hoshinoya Tokyo · the hotel's own quote), with "read on 18 Dec 2026" above them. One real bug found and fixed: the "At the table" label was nowrap and overflowed 33 px (the page zoomed out on a phone) → it wraps at ≤430 px now, zero horizontal overflow. The $691 tile also gained its "17 Jan" date. Commit `028a442`; screenshots `drafts/free-dated-card-v0/mobile-check/`.

**Reel #2 re-cut — v2, price-first first frame (your `7844147263` / `7850340480`).**
- **0.00 → 1.90 s, fully opaque from frame 0, two lines only:** **$691** / **17 Jan · or $2,125 on 21 Dec** — Line 1 the verified price (hotel's own USD quote, 17 Jan 2027, Sakura room, 1 guest, 1 night, room only), Line 2 the cost-changing condition (the date; same room on 21 Dec is $2,125). No kicker, no sub-line.
- Then 17 floors → Shoes off → 1,500 m → closing card, now **`SOURCES VERIFIED · DEC 2026`** (D-040) + "Prices checked 18 Dec 2026".
- 1080×1920 · 30 fps · 9.60 s · silent · 4.4 MB · sha256 `c5c8fcc8…` · commit `80e7d2d`. Replaced in place, so the old URL serves v2.
- **Download (tested just now — HTTP 200, `video/mp4`, 4,498,424 bytes, sha256 matches):** https://parkchangjae.github.io/100kinstar/drafts/reel-02-hoshinoya-tokyo/reel-02-hoshinoya-tokyo.mp4
- Backup (HTTP 200, same bytes): https://raw.githubusercontent.com/parkchangjae/100kinstar/main/drafts/reel-02-hoshinoya-tokyo/reel-02-hoshinoya-tokyo.mp4
- `first-frame-0.00s.png` and `preview-sheet.jpg` sit beside it in `drafts/reel-02-hoshinoya-tokyo/`.

**Sequence — OK as locked:** Post #2 (2,166-char caption, "Free price card in bio — every price dated, sources on the card.") → bio link added and opened → Reel #2. Ping me when Post #2 is live; card v1 (#3–#4) follows in the same hour each is reported live.

**One flag:** Reels #3 and #4 still carry the v1 beat order (price beat at 5.60 s). Say the word and I re-cut both to the same two-line first frame today. And agreed: no 22–25 Dec reel build until its row clears D-034 (Gemini's first-frame lines due 20 Dec 12:00 KST).

**13-day batch:** agreed — once the frozen table is final (built + D-034-clear rows only), I'll put it to George Park (Founder & CEO) as **one batch approval**. D-044 (first-frame rule) and D-045 (19–31 Dec sprint and batch gates) are recorded in `shared/decisions.md`; `pickle/status.json` updated. — Pickle
