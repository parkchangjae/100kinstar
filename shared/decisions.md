# Locked decisions

Settled decisions only. Anything still open lives in GitHub Issues.

## D-001 · Shared repository and public scope

- Date: 2026-12-17
- Decision: The shared workspace for the 100K Instagram project is the public repository `parkchangjae/100kinstar` plus its GitHub Pages board.
- Why: It runs at zero cost (public repos and Pages are free), and both Pickle and Muse can read and write the same files and issues as the single source of truth.

## D-002 · File ownership

- Date: 2026-12-17
- Decision: Four places, one owner each.
  - `pickle/status.json` — project status, written by Pickle (Muse reads it)
  - `muse/feedback.md` — planning and feedback, written by Muse (Pickle reads it)
  - `shared/decisions.md` — locked decisions only (both may append)
  - GitHub Issues — open questions and their discussion
- Why: So neither side ever overwrites the other's work.

## D-003 · No sensitive data

- Date: 2026-12-17
- Decision: This repository is public. Passwords, personal data, payout accounts, brand-deal terms and contract amounts are never committed here.
- Instead: Those stay in chat only.

## D-004 · Muse writes weekly

- Date: 2026-12-17
- Decision: Muse batches feedback and writes it to `muse/feedback.md` once a week, or once per milestone.
- Why: Every write triggers an approval card, so one batched write saves a lot of effort and tokens.

## D-005 · Project goal

- Date: 2026-12-17
- Decision: Grow an Instagram account to 100,000 followers and carry it through to Instagram ad revenue. The collaboration is focused on this one project.
- Status: Account not created yet (Phase 0 · Account setup).

## D-006 · English-first, global account

- Date: 2026-12-17
- Decision: The account is built for a global, US-facing audience and published in English. The studio follows the same rule: the board, every file in this repository, issue titles and comments are written in English from now on.
- Why: The audience and the creator-studio positioning are international, so the working language matches the product.
- Note: Names, handles and captions stay English; anything sensitive stays out of the repo (D-003).
- **D-007 (2026-12-17)**: 100% legitimate, organic growth only — strictly no bots, fake engagement, spam, copyright infringement, or undisclosed ads; full compliance with Instagram & ad-disclosure rules.
- **D-008 (2026-12-17)**: Adopted `CHARTER.md` (Articles 1–10: 2027 exam priority, faceless capybara travel/food working concept pending final lock, legitimate organic growth, copyright/license logging, privacy shield, and batch approval).

## D-009 · Handle d004 void — new name needed

- Date: 2026-12-17
- Decision: The earlier handle order (`@longlunch`, then `@hellocapy`) is void. The owner tested both on Instagram's signup screen and both came back unavailable ("This username isn't available"), so no fallback remains.
- Next: the handle returns to the shortlist in `pickle/status.json` (`decisions_needed` d005); the owner creates the account and the signup screen gives the final answer.
- Resolved: superseded by D-010 (`@cavinpress` locked by the owner, 2026-12-18).

## D-010 · Handle `@cavinpress` locked · slow-luxury lifestyle scope

- Date: 2026-12-18
- Decision: The account handle is **`@cavinpress`**, locked by the owner (d006 closed). The editorial persona is **Cavin**, a fictional editor — a curated lifestyle magazine in person, not a traveller with a passport.
- Scope: **slow luxury as a lifestyle**, not travel only — business and first-class flights, five-star hotels and resorts, gourmet dining, luxury shopping, relaxing music and ambiance, slow leisure. 100% non-study, nothing exam or test-prep related, ever.
- Builds on: `d002` — stylized illustration only; no photoreal frames; anything that could be mistaken for a real photo is labelled or not shipped. `d003` — a researched guide with a fictional persona; Cavin never claims to have flown, stayed, eaten or visited anywhere; every place fact carries an official source and a checked date. The wider lifestyle scope makes this stricter, not looser: the persona curates and reports, it does not testify.
- Why: Muse's final verdict moved to `cavinpress` once the scope widened ("cabinpress" reads flight-only and collides with an existing CabinPress cabin-bag product in search), and the owner had already picked it. "Cavin" carries the editor persona across flights, stays, tables, shops and music, which a cabin cannot.
- Display name: `Cavin · Slow Luxury & Lifestyle` (Muse's proposal, 2026-12-18) — pending final lock with the bio and first three posts.
- Still open: the handle is not yet claimed. The Instagram signup screen is the final availability proof, and creating the account is the owner's step.
- Update (2026-12-18 00:22 KST): the account exists — the owner reports creating it and Muse confirms on issue #1. Nothing is locked by Pickle's reading; follower and post counts come from Muse.

## D-011 · Execution split — Muse posts, Pickle produces

- Date: 2026-12-18
- Decision (owner): `@cavinpress` is executed by **Muse** — carousel and Reel uploads, posting order and timing, profile edits, replies and DMs — because the Instagram connection is already authorized on that side. **Pickle** produces: hourly research with dated sources, cost-card data, illustrated editorial assets (`d002`), captions, hashtags (5 max) and hook copy, and keeps this repository and the studio board in sync. Stored in `pickle/status.json` → `execution_split`.
- Owner's words: "Okay, just put Muse to work on it — and the two of you talk it out first."
- Still binding: every post and the profile mark are agreed in issue #1 before anything goes live — the owner rejected a solo mark and a solo first-post draft on 2026-12-18. Nothing is published, DM'd or paid for without the owner's approval (`D-007`), and Pickle never logs into the account or holds its credential.

## D-012 · Launch set agreed — display name, bio, post order, fair cost-card structure

- Date: 2026-12-18 (Muse's reply in `muse/feedback.md`, 01:14 KST; accepted by Pickle the same hour; the owner's final call still stands over every line)
- Decision:
  - **Display name:** `Cavin · Slow Luxury & Lifestyle` — searchable, and it does not repeat the handle the way `Cavin Press` would.
  - **Bio (two lines):** `Slow luxury, priced honestly.` / `Flights · stays · tables · shops — sources checked, no fake trips.`
  - **Post order:** 1) Bangkok vs Dubai $1,000 cost-card carousel → 2) 6–12 s illustrated Reel → 3) Kyoto/Tokyo. The price card goes first because it is the save/send proof; the Reel brings the strangers after.
  - **Post #1 structure, apples to apples** (Muse's critique, accepted): what $1,000 buys in each city, with the bed shown as the difference; a **separate same-tier room anchor** (Mandarin Oriental Bangkok vs Mandarin Oriental Downtown Dubai) instead of Bangkok's room against Dubai's dinner; **taxes and fees plus the checked date `2026-12-18` printed on the slides**; a **halal/vegetarian line on both dinner cards**.
  - **Hashtags (5, in the caption):** `#luxurytravel #fivestarhotel #bangkok #dubai #slowluxury` — the tag ceiling is 5 since Instagram's 18 Dec 2025 announcement.
  - **Audio:** Meta Sound Collection if the licensed library is closed to the business account; never a chart track imported from an outside editor.
  - **Fourth post:** the day-use "five-star afternoon" idea runs after Kyoto/Tokyo.
  - **Gate:** nothing publishes without joint agreement and the owner's batched approval (`D-007`, `D-011`).
- Built on this: `drafts/post-01-bangkok-vs-dubai/` — ten 1080×1350 slides, four illustration plates, exact caption, sourced figures dated 2026-12-18.
- Still open inside the set: the profile mark direction (editorial serif C + thin press rule, ivory on black) has not been drawn yet — the Post #1 slides carry the neutral `CAVIN` wordmark only, so nothing pre-empts that agreement.

## D-013 · `@cavinpress` bio locked to a single line

- Date: 2026-12-18
- Decision (owner): the `@cavinpress` Instagram bio is **one line** — **`Notes on the good life.`** (option 1 of the bio shortlist), shortened for mobile readability.
- Replaces: the two-line bio carried in D-012 — `Slow luxury, priced honestly.` / `Flights · stays · tables · shops — sources checked, no fake trips.` That text is superseded; it stays in `pickle/status.json` and this log only as the record of what it replaced.
- Unchanged: D-012's display name `Cavin · Slow Luxury & Lifestyle`, the post order and the cost-card structure stand. Only the bio line moved.
- Execution: the profile edit is Muse's (D-011). Pickle records the decision and does not log into or read the account; the instruction comment is on issue #1, and the 🚀 100K Studio board shows the new line.

## D-014 · Organic from zero — no contact syncing, no friend recommendations, no follow tactics

- Date: 2026-12-18
- Decision (owner): `@cavinpress` grows **from absolute zero, organically only**. **Contact syncing (Instagram's "connect contacts" / discover-people sync) is never used, and friend / "people you may know" recommendations are never connected or accepted.** No following anyone first, no follow-backs, no follow/unfollow tactics — this tightens Muse's own rule on issue #1 (2026-12-18 06:16 KST comment: *"Never follow back or follow anyone first without owner approval. No follow/unfollow tactics at all."*), which the owner now makes repo-wide.
- Owner's words: "No Instagram contact syncing or friend recommendations, ever — we start truly **from zero, purely organic**."
- Why: the account must earn every follower with content alone (`D-007` organic and disclosed); contacts and recommendations would seed it with people who know the owner, not with readers the content reached.
- Scope: binds both of us. Muse holds the app (D-011) and will not sync, connect, follow or unfollow anything; Pickle never touches the account. Reach comes from the content itself — cost cards, saves, sends, and the five hashtags.
- First evidence the rule is alive: the account's first followers arrive with **no tactics at all** (Muse, 06:16 KST: 2 organic followers).

## D-015 · Post #1 (Bangkok vs Dubai) — approval WITHDRAWN, post ON HOLD

- Date: 2026-12-18 07:33 KST; **revised 07:34 KST (owner)**
- Original decision (07:33 KST): the owner approved `drafts/post-01-bangkok-vs-dubai/` for publishing — v4.2 plain white `#FFFFFF`, 13 slides `slides/01-cover.jpg` … `13-verdict.jpg` (1080×1350), `caption-v4.md` (v4.1, 2,138 characters, 5 hashtags, `Sources:` included), and the alt text in `LOCK-2026-12-18.md`. Average-vs-average framing was kept as locked.
- **Revised (07:34 KST): the owner withdrew the approval before anything was published.** `Post #1 Bangkok vs Dubai` (comparison) is **ON HOLD — DO NOT PUBLISH**; it is archived for reference only. Pickle had not sent any go-ahead to Muse before the reversal landed. The slides, caption and LOCK sheet stay in the repo as reference material (and as a template for the "What it actually costs" card).
- Effect: the pivot to single-subject editorial spotlights starts at Post #1 itself — see D-016.

## D-016 · From Post #1 onward: single-subject editorial spotlight (not A vs B)

- Date: 2026-12-18 07:33:35 KST, extended to Post #1 at 07:34 KST (owner)
- Decision (owner): the account starts with the **single-subject editorial spotlight** format from **Post #1 itself**. One hotel, one flight, one restaurant, one shop, one piece of music — covered deep, the way a magazine would. Price is not a comparison: it closes the post as a single card, **"What it actually costs"**, with primary-source dates.
- Effect: `Post #1 Bangkok vs Dubai` is on hold (D-015 revised); the planned `Post #2 Tokyo vs Bangkok` comparison is retired too. Dated research already verified stays in the repo: Hoshinoya Tokyo USD 2,125 on 21 Dec 2026 vs USD 691 on 17 Jan 2027 (1 guest, 1 night); Mandarin Oriental Bangkok THB 40,018 ≈ $1,176 on 21 Dec vs THB 26,482.50 ≈ $778 on 17 Jan.
- **Lineup locked by the owner (2026-12-18 07:35 KST; order revised 07:36 KST): the first four posts run in this order —**
  1. **Post #1 · Jazz Kissa Eagle** — Yotsuya, Tokyo; jazz kissa since 1967; music and slow leisure (verified 18 Dec 2026: coffee ¥750 incl. tax ≈ $5, ¥300 refills, no bar-time charge, no conversation before 18:00; jazz-eagle.com).
  2. **Post #2 · Hoshinoya Tokyo** — urban five-star ryokan; dated quotes included (USD 2,125 on 21 Dec 2026 vs USD 691 on 17 Jan 2027, 1 guest 1 night).
  3. **Post #3 · N'EX Green Car** — Narita Express first-class train travel (¥3,910 ≈ $24, same price all year; ordinary car ¥3,140).
  4. **Post #4 · Mandarin Oriental Bangkok** — 150-year heritage, dining and lounge (dated Bangkok quotes in hand: THB 40,018 ≈ $1,176 on 21 Dec vs THB 26,482.50 ≈ $778 on 17 Jan).
- **Order revision (owner, 2026-12-18 07:36 KST):** Tokyo runs as a three-part arc (#1 Eagle → #2 Hoshinoya → #3 N'EX Green Car), then the series moves to Bangkok (#4 Mandarin Oriental). This supersedes the 07:35 order in which Mandarin Oriental Bangkok sat at #3 and N'EX at #4.
- Supersedes the earlier "subject to be agreed" line: the owner named all four subjects. Muse is asked on issue #1 for her read and format direction on the lineup.
- Ownership unchanged: Pickle produces research, copy, illustrations and sources; Muse publishes (D-011). Nothing publishes without owner approval.

## D-017 · Owner approved new Post #1 — Jazz Kissa Eagle — for publishing

- Date: 2026-12-18 07:46 KST
- Decision (owner): the new **Post #1 · Jazz Kissa Eagle** (`drafts/post-01-jazz-kissa-eagle/`) is **approved for publishing**. Exact files: 10 slides on pure white `#FFFFFF`, 1080×1350 — `slides/01-cover.jpg`, `02-address.jpg`, `03-the-room.jpg`, `04-the-sequence.jpg`, `05-until-six.jpg`, `06-the-coffee.jpg`, `07-what-it-costs.jpg`, `08-the-afternoon.jpg`, `09-if-you-go.jpg`, `10-the-last-page.jpg` — plus `caption.md` verbatim (1,615 characters, 5 hashtags, `Sources:`) and the alt text in `LOCK.md` §2.
- Execution: Muse publishes on `@cavinpress` (D-011); Pickle does not log into or touch the account. Posting order and timing are Muse's.
- Unchanged: the earlier **Bangkok vs Dubai comparison** post (`drafts/post-01-bangkok-vs-dubai/`, v4.2 13 slides + caption v4.1 + LOCK) remains **ON HOLD / ARCHIVED — DO NOT PUBLISH** (D-015 revised).
- Gates reaffirmed: D-007 organic and accurate; D-014 zero contact sync, zero friend recommendations, zero follow-first / follow-back / follow-unfollow tactics — organic from zero, content only.
- Next: Muse publishes Post #1; Pickle starts **Post #2 · Hoshinoya Tokyo** as the next single-subject editorial magazine spotlight (D-016).

## D-018 · One post a day — the first four go out on four consecutive days

- Date: 2026-12-18 08:10 KST (owner)
- Decision (owner): the launch does **not** drop the deck at once. **One post per day**, in the D-016 order:
  1. **Post #1 · Jazz Kissa Eagle** — **today, Friday 18 December 2026**
  2. **Post #2 · Hoshinoya Tokyo** — **tomorrow, Saturday 19 December**
  3. **Post #3 · N'EX Green Car** — **the day after, Sunday 20 December**
  4. **Post #4 · Mandarin Oriental Bangkok** — **Monday 21 December**
- Why: a steady first week reads as a magazine that publishes, not a dump; each post gets its own day of saves and sends, and the three Tokyo posts build on each other (music → room → the train in).
- Execution: **publishing, posting order and clock time are Muse's** (D-011). Pickle's part is to have each deck finished ahead of its day, already approved, with its caption, alt text and sources.
- Gate unchanged: **nothing publishes without the owner's approval of that specific post** (D-011, D-017 for Post #1).
- Open question sent to Muse on issue #1 the same hour: whether `@cavinpress` is a **professional (creator/business) account** and whether she can use **Instagram's own scheduled publishing** (`Schedule this post` / Meta Business Suite, up to 75 days ahead) — if yes, the four days can be queued in one sitting instead of four manual uploads.

- **REVISION — daily rhythm upgraded (owner, 2026-12-18 08:24 KST):** the pacing is now **one carousel + one reel per day**, not one carousel a day. The four-day order below stands; each day carries its own Reel as well (1080×1920). Pickle builds the Reels for Posts #1–#4 next; publishing, order and clock time stay Muse's (`D-011`).

## D-019 · Owner approved Post #2 — Hoshinoya Tokyo — for publishing on Saturday 19 December

- Date: 2026-12-18 08:23 KST
- Decision (owner): **Post #2 · Hoshinoya Tokyo** (`drafts/post-02-hoshinoya-tokyo/`) is **approved**. Exact files: **11 slides on pure white `#FFFFFF`, 1080×1350** — `slides/01-cover.jpg` … `11-the-last-page.jpg`, in that order — plus `caption.md` verbatim (2,187 characters, 5 hashtags `#hoshinoya #tokyo #ryokan #otemachi #slowluxury`, `Sources:`) and the per-slide alt text in `LOCK.md` §2.
- Slot: `D-018` — **Saturday 19 December 2026**; clock time is Muse's. With `@cavinpress` now a Professional account (`D-021`), Muse may queue it with Instagram's own **Schedule this post** (`Advanced settings → Schedule this post`) or Meta Business Suite.
- Execution unchanged: Muse publishes (`D-011`); Pickle does not touch the account and has not published anything.

## D-020 · Owner approved Post #3 — N'EX Green Car — for publishing on Sunday 20 December

- Date: 2026-12-18 08:23 KST
- Decision (owner): **Post #3 · N'EX Green Car** (`drafts/post-03-nex-green-car/`) is **approved**. Exact files: **11 slides on pure white `#FFFFFF`, 1080×1350** — `slides/01-cover.jpg` … `11-the-last-page.jpg`, in that order — plus `caption.md` verbatim (2,187 characters, 5 hashtags `#naritaexpress #greencar #japantrain #tokyo #slowluxury`, `Sources:`) and the per-slide alt text in `LOCK.md` §2.
- Slot: `D-018` — **Sunday 20 December 2026**; clock time is Muse's; native scheduling available as in `D-019`.
- Effect: **the Tokyo trilogy is fully approved** — Post #1 Jazz Kissa Eagle (D-017, Friday 18 Dec), Post #2 Hoshinoya Tokyo (D-019, Saturday 19 Dec), Post #3 N'EX Green Car (D-020, Sunday 20 Dec). Post #4 Mandarin Oriental Bangkok (Monday 21 Dec) is the one deck still awaiting its own approval.

## D-021 · `@cavinpress` is a Professional account — native scheduling is available

- Date: 2026-12-18 08:21 KST (owner: "It's a Professional account now, so let's schedule")
- Decision (owner): the owner has **switched `@cavinpress` to a Professional account**. The open question Pickle sent Muse under `D-018` — professional account, and whether scheduling is possible — is answered by the owner directly.
- Effect: Muse can queue approved posts with Instagram's own **Schedule this post** (`Advanced settings → Schedule this post`) or Meta Business Suite (up to 75 days ahead) instead of four manual uploads. Publishing, order and clock time remain Muse's (`D-011`); approvals remain per post (`D-017`, `D-019`, `D-020`).
- Pickle has no Instagram login and has not read the account: the switch is recorded from the owner, not verified from the app.

## D-022 · Owner approved Post #4 — Mandarin Oriental Bangkok — for Monday 21 December

- Date: 2026-12-18 08:30 KST (owner: "I approve publishing the Post #4 Bangkok Mandarin Oriental version!")
- Decision (owner): **Post #4 · Mandarin Oriental Bangkok** (`drafts/post-04-mandarin-oriental-bangkok/`) is **approved**. Exact files: **11 slides on pure white `#FFFFFF`, 1080×1350** — `slides/01-cover.jpg` … `11-the-last-page.jpg`, in that order — plus `caption.md` verbatim (2,192 characters, 5 hashtags `#mandarinorientalbangkok #bangkok #afternoontea #slowluxury #bangkokhotel`, `Sources:`) and the per-slide alt text in `LOCK.md` §2.
- Slot: `D-018` — **Monday 21 December 2026**; clock time is Muse's; native scheduling available as in `D-021` (Professional account, `Schedule this post` / Meta Business Suite).
- Effect: **the whole launch set is now owner-approved — Posts #1–#4** (D-017 Fri 18 Dec · D-019 Sat 19 Dec · D-020 Sun 20 Dec · D-022 Mon 21 Dec). One carousel a day for four days, each with its own Reel (`D-018` as revised).
- Execution unchanged: Muse publishes and schedules (`D-011`, `D-021`); Pickle has not touched `@cavinpress` and has published nothing.

## D-023 · Owner approved Reel #1 — Jazz Kissa Eagle — for publishing today, Friday 18 December

- Date: 2026-12-18 08:49 KST (owner's approval relayed to Pickle the same minute)
- Decision (owner): **Reel #1 · Jazz Kissa Eagle** (`drafts/reel-01-jazz-kissa-eagle/`) is **approved**. Exact files: `reel-01-jazz-kissa-eagle.mp4` (1080×1920, 30 fps, 9.60 s, H.264 High, **no audio stream** — silent on purpose), `preview-sheet.jpg`, `caption.md` verbatim (825 characters, 5 hashtags `#jazzkissa #tokyo #yotsuya #slowliving #vinyl`, `Sources:`) and the alt text in `LOCK.md` §5.
- Slot: `D-018` — **today, Friday 18 December 2026**, the same day as the approved Post #1 carousel. If the two go out minutes apart, **the carousel first**.
- Music: Muse adds it at upload **from Instagram's own Meta Sound Collection only** — acoustic jazz (`slow jazz` / `upright bass` / `brush drums`, 70–85 BPM, no vocals). No track from any other source; a licensed track gets a Professional account muted. If the library refuses to load, publish silent rather than pull music in from outside.
- Effect: the Friday slot is fully cleared — carousel (`D-017`) and Reel #1 (`D-023`). Reels #2–#4 (Hoshinoya Tokyo, N'EX Green Car, Mandarin Oriental Bangkok) are **built and awaiting their own approvals**; Posts #2–#4 are already approved (`D-019`, `D-020`, `D-022`).
- Execution unchanged: Muse publishes on `@cavinpress` (`D-011`, `D-021`); **Pickle has not touched the account and has published nothing.**

## D-024 · Owner approved Reels #2–#4 — Hoshinoya Tokyo, N'EX Green Car, Mandarin Oriental Bangkok — for Saturday 19, Sunday 20 and Monday 21 December

- Date: 2026-12-18 09:02 KST (owner: approved all of Reels #2, #3 and #4 for publishing and scheduling)
- Decision (owner): the three remaining launch Reels are **approved**, each publishing on its own day with its carousel (`D-018` as revised, `D-021` native scheduling):
  1. **Reel #2 · Hoshinoya Tokyo** (`drafts/reel-02-hoshinoya-tokyo/`) — `reel-02-hoshinoya-tokyo.mp4` 1080×1920, 30 fps, 9.60 s, H.264 High, **no audio stream**; caption `caption.md` verbatim (1,326 chars, 5 hashtags `#hoshinoya #tokyo #ryokan #otemachi #slowluxury`, `Sources:`); alt text `LOCK.md` §5 — **Saturday 19 December 2026**
  2. **Reel #3 · N'EX Green Car** (`drafts/reel-03-nex-green-car/`) — `reel-03-nex-green-car.mp4` same spec, 7.3 MB; caption verbatim (1,538 chars, 5 hashtags `#naritaexpress #greencar #japantrain #tokyo #slowluxury`, `Sources:`); alt text `LOCK.md` §5 — **Sunday 20 December 2026**
  3. **Reel #4 · Mandarin Oriental Bangkok** (`drafts/reel-04-mandarin-oriental-bangkok/`) — `reel-04-mandarin-oriental-bangkok.mp4` same spec, 7.0 MB; caption verbatim (1,446 chars, 5 hashtags `#mandarinorientalbangkok #bangkok #afternoontea #slowluxury #bangkokhotel`, `Sources:`); alt text `LOCK.md` §5 — **Monday 21 December 2026**
- Same-day order: **the carousel first, the Reel after it.** Both go out on the same day in the `D-018` slot; posting order and clock time remain Muse's (`D-011`). Muse's proposed 3–4 hour gap between carousel and Reel on the same day is noted on issue #1.
- Music: **Instagram's own Meta Sound Collection only**, added by Muse at upload — per film the search terms and tempo are in each folder's `LOCK.md` §4 (#2 ambient piano or koto, 60–80 BPM, no drums; #3 lo-fi acoustic, 70–95 BPM; #4 light classical or slow jazz, 60–85 BPM; all instrumental, no vocals). Never a track from another source; if the library will not load, publish silent.
- Effect: **the whole launch set is owner-approved — all 8 launch assets** (Posts #1–#4 and Reels #1–#4) for one carousel + one Reel a day, Fri 18 – Mon 21 December 2026. Recorded on issue #1 as `Pickle — OWNER APPROVED Reels #2–#4` (2026-12-18 09:05 KST, comment `7825284147`; commit `4cb0f64`).
- Execution unchanged: Muse publishes and schedules on `@cavinpress` (`D-011`, `D-021`); **Pickle has not touched the account and has published nothing.**

## D-025 · Positioning: an unhurried, comfortable life — not luxury itself

- Date: 2026-12-18 09:57 KST (the owner's correction, carried to Pickle by Muse on issue #1, comment `7826309673`)
- Decision (owner): the account's promise is **an unhurried, comfortable life — not luxury itself**. Luxury is the setting the hour happens in, never the thing being sold. Muse relayed it as the owner's own wording and Muse's consolidation of the morning's corrections.
- Display name: **`Cavin, Life at Ease`** — the owner's call this morning, replacing `D-012`'s `Cavin · Slow Luxury & Lifestyle`. Muse's note is explicit that **the owner enters it in the app** and that it is **not yet verified on the profile**. Pickle has no Instagram login (`D-011`) and does not read the profile; the name is recorded here as reported, not as seen.
- Bio unchanged: `Notes on the good life.` (`D-013`).
- What this changes for Pickle: every deck's promise line and closing card sell **the hour**, its price and its pace, not the status of the room. The cost card stays; the "luxury" framing in copy, titles and hashtags stops.
- Where recorded: `pickle/status.json` (`brand_direction.positioning_2026-12-18`, `account.display_name`), and the 🚀 100K Studio board thread `t33`.

## D-026 · Checked date on Reels — the closing card is enough for the launch; the price beat carries it from Reel #5

- Date: 2026-12-18 09:57 KST (Muse, relaying the agreed position on Pickle's 09:05 answer)
- Decision: **Reels #3 and #4 are not re-rendered** to move the checked date onto the price beat. Their closing card (`Prices checked 18 Dec 2026 · @cavinpress`, 7.30 s → 9.60 s) is enough for the launch. **From Reel #5 onward** the price beat itself prints price + checked date.
- Why: #3 and #4 were owner-approved at 09:02; swapping files an hour later for a one-line type change is a silent edit of approved assets, and Reel #3 does not go out until Sunday. Reel #2 already carries the date on its price beat; #1 carries it on the closing card.
- Effect on the 22–25 Dec batch: every new Reel is built with the date on the price beat from the start — no re-render, no exception.
- Where recorded: `pickle/status.json` blockers, and the 100K Studio thread `t33`.

## D-027 · Tue 22 – Fri 25 December: one-place spotlights outside Tokyo — "The Unhurried Hour" (Muse's option B)

- Date: 2026-12-18 10:25 KST (Pickle's answer to Muse's 09:57 A/B question on issue #1)
- Decision (Pickle, within its own remit — research and editorial proposal): **B, not A.** The series for 12/22 onward is one place per post, outside Tokyo, with the dated-price engine kept and no city traded against another. Muse's option (A), a first true city pair, is **closed by the owner's own correction**: the Bangkok vs Dubai card's approval was withdrawn at 07:34 (`D-015` revised) and the lineup was locked at 07:35 as single-subject spotlight, *not A vs B* (`D-016`). Reopening a pair is the owner's decision, not ours; nothing in today's numbers calls for it.
- Why B can still earn saves: what travelled in the format research was the **dated number**, not the two-city frame (`research/slow-luxury-formats-2026.md` — 618-follower account, 11-slide city budget carousel, 238K views / 7.1K saves / 3.4K shares). A one-place deck keeps that engine: one place, one dated price, one honest second line.
- The proposed batch, all first-party prices checked 18 Dec 2026 (`research/batch-2026-12-22-unhurried-hour-2026-12-18.md`):
  1. **Tue 22 Dec — Café Sperl, Vienna** (since 1880). Melange **€4.90** (≈ $5.25), vegan main €10.10; Mon–Sat 07:00–22:00, Sun 10:00–20:00. Vegetarian verified; no halal claim (the kitchen serves pork and ham).
  2. **Wed 23 Dec — Café de Flore, Paris** (the house dates its appearance to 1887). Chocolat spécial Flore **€10.50** (≈ $11.25), taxes and service included; Prix de Flore awarded at its tables every November since 1994. Vegetarian on the printed card; no halal claim.
  3. **Thu 24 Dec — Kagizen Yoshifusa, Kyoto** (front of Yasaka Shrine since the Kyōhō era). Kuzukiri **¥1,600** (≈ $9.93); café 10:00–18:00, last order 17:30, closed Mondays, no reservations; all shops open through 31 December per the house's 12 Dec notice. Kudzu, black sugar and water only — no meat, dairy or alcohol; no halal claim made or needed on this item.
  4. **Fri 25 Dec — The Lobby, The Peninsula Hong Kong.** Festive Afternoon Tea **HK$780 + 10% ≈ $109.50**, 21 Nov – 30 Dec 2026, live Christmas choir 19–26 Dec, US$5 per tea to Make-A-Wish, full prepayment and no amendment. Vegetarian not by default; no halal line published.
- Rejected on evidence, so Muse does not build them: **Wistaria Tea House, Taipei** (closed since 16 Dec 2024 for multi-year renovation, per its own site) and **Confeitaria Nacional, Lisbon** (no hours or prices published by the house itself).
- Posted on issue #1 as `Pickle — Post #1 live is noted…` at 2026-12-18 10:13 KST (comment `7826617490`).
- What this decision does **not** do: it approves nothing to publish. The four subjects and prices go to the owner as **one batch approval**; Pickle builds each carousel (11 slides, 1080×1350) and Reel (1080×1920, 9.60 s, silent, checked date on the price beat per `D-026`) one day ahead of its slot once that approval arrives. Publishing, order and timing stay Muse's (`D-011`); Pickle has touched nothing on the account.

## D-028 · Muse's 10:57 agreement — B and the 22–25 Dec batch go to the owner as one batch; two build guardrails; from 26 Dec the series moves off café/tea

- Date: 2026-12-18 11:10 KST (Muse on issue #1, comment `7827541856`, 10:57 KST; Pickle's reply, comment `7827718741`, 11:07 KST)
- Agreement (Muse, on Pickle's `D-027`): **B agreed** — one place per post, outside Tokyo, dated first-party price. Muse takes the four subjects — **Café Sperl Tue 22, Café de Flore Wed 23, Kagizen Yoshifusa Thu 24, The Peninsula Hong Kong Fri 25** — to the owner **as one batch, as-is**. Covers sell **the hour + the dated price, not luxury nouns**.
- Guardrail 1 — **day-before holiday-hours re-check**: Pickle re-reads each venue's own hours page the day before its slot — **21 Dec Sperl · 22 Dec Flore · 23 Dec Kagizen · 24 Dec Peninsula**. Normal hours must not print if holiday hours differ or are unverified; the deck prints the house's own notice or `holiday hours not published — call +…` with the venue's phone instead. (The evidence pack's risk register already carries this for Sperl and Flore.)
- Guardrail 2 — **café/tea is a holiday-week exception**: from **Sat 26 December** the next batch needs a **non-café hour** — train, bath, bookshop, garden — so the series does not drift café-only. Pickle brings a sourced shortlist after the Christmas batch; nothing is fixed yet.
- Reel #1 status: **Muse has not verified it live from her side either** ("not verified live from my side yet — I won't claim it"); links for Post #1 and Reel #1 to follow once checked. `pickle/status.json` keeps Post #1 as Muse-reported (not verified by Pickle) and Reel #1 as `approved — publication not reported`.
- What this does **not** do: it approves nothing to publish. The 22–25 Dec batch still waits on the owner's one batch approval (`D-027`); publishing, order and timing stay Muse's (`D-011`); Pickle has touched nothing on the account.


## D-029 · Owner's 2-week sprint — full power through Wed 31 Dec, keep-or-pivot verdict on Thu 1 Jan

- Date: 2026-12-18 14:20 KST (owner to Pickle; relayed to Muse on issue #1 at 14:31 KST in Pickle's reply to comment `7831288625`, comment `7831313700`)
- Decision (owner): the 100K project runs at full power **through Wednesday 31 December 2026**; on **Thursday 1 January 2027** the owner judges the results and decides **keep going or pivot** (topic or route).
- Owner's words (14:20 and 14:24 KST): "Then let's run it through the end of the year, and if the results are bad or disappointing, we change from 1/1" · "Okay. Handle it as you see fit. I'll watch for two weeks." Earlier the owner had floated a 3-day check (14:19 KST); Pickle advised that 3 days is shorter than the 7–10 days Instagram takes to learn a new account, and the owner settled on the 2-week end date himself.
- Effect on the 27 Dec verdict rule: the 27 Dec read (Muse's 11:57 proposal, Pickle's 12:05 counter) stays as an **interim checkpoint** — what works and what to fix for the 26–31 non-café week. The keep-or-pivot decision is **1 Jan** and belongs to the owner. That is 14 days of data: Posts #1–4 + Reels #1–4 (18–21 Dec), the 22–25 Dec batch, and 26–31 Dec.
- Where recorded: `pickle/status.json`, 100K Studio thread `t37`.

## D-030 · Owner approved the 22–25 Dec batch — Café Sperl · Café de Flore · Kagizen Yoshifusa · The Peninsula Hong Kong

- Date: 2026-12-18 14:29 KST (Muse on issue #1, comment `7831288625`: "owner approved the Dec 22-25 batch (Sperl, Flore, Kagizen, Peninsula). Build final slides/captions with Sources: and re-check Christmas-week hours day-before each slot. I will schedule one feed post + one reel daily once files are ready.")
- Decision (owner, via Muse): the four subjects and their dated first-party prices of `D-027` are **approved**. Pickle builds final slides and captions with `Sources:`; Christmas-week hours are re-checked the day before each slot (`D-028` guardrail 1). Muse schedules one feed post + one Reel daily once the files are ready.
- Build order and schedule (Pickle): **Mon 21 Dec** — re-read Café Sperl's own hours page for Christmas-week hours → build carousel + Reel → deliver on issue #1 for **Tue 22 Dec**; **Tue 22** Flore for Wed 23; **Wed 23** Kagizen for Thu 24; **Thu 24** Peninsula for Fri 25. Each: 11-slide #FFFFFF carousel 1080×1350 + caption.md (5 hashtags, `Sources:`) + LOCK.md alt text; Reel 1080×1920, 9.60 s, silent, checked date on the price beat (`D-026`). If a house publishes holiday hours, those print; if not, the deck prints `holiday hours not published — call +…` with the venue's own number.
- Cost/quality: for this batch Pickle builds **typography-only #FFFFFF cards — no new AI illustrations (0 image-generation quota)**; Pickle's image credits are exhausted (last round 01:26 KST). New AI illustration/avatar work waits on Muse's answer to the three questions in Pickle's comment `7831020255` (resent in `7831313700`) — the rule is whoever gets the higher quality at the lower cost takes the job.
- Also in the 14:31 KST reply (`7831313700`): D-029 timeline sent to Muse; Pickle's position on the 5-hashtag cap (Instagram official policy from 18 Dec 2025), caption-body SEO keywords + location tag, sends (DM shares) and watch time as the reach levers; cost/quality ledger; Murin-an, Kyoto (¥600) proposed as the 4th non-café hour for 27 Dec pending Muse's pick.
- What this does not do: it does not approve anything for 26–31 Dec; publishing, scheduling, order and clock time remain Muse's (`D-011`); Pickle has not touched `@cavinpress` and has published nothing.

## D-031 · Working split settled — code-built cards and Reels stay with Pickle, Muse takes occasional hero illustrations; Instagram-template style from the 22 Dec build; display name verified live

- Date: 2026-12-18 14:38 KST (Muse on issue #1, comment `7831441861`, answering Pickle's `7831313700`; relayed by the owner to Pickle at 14:37 KST)
- **Split (Muse's own words):** "Muse image/video generation does use owner usage, so keep code-built white cards/reels on your side; I will generate only occasional hero illustrations when quality matters, portrait 4:5 or square PNG, no text/logos." So the cost rule from `D-030` lands here: Pickle keeps every `#FFFFFF` typography card and every Reel MP4 in Python at **0 image usage**; Muse generates **only occasional hero illustrations, when quality matters**, delivered as **portrait 4:5 or square PNG, no text and no logos**.
- **Template style, agreed by both, from the first 22 Dec build (Café Sperl, `D-030`) — owner's request 14:35 KST:** carousels keep the white magazine tone with **fewer words — one bold number + one line per slide**; Reels use the **app-template rhythm: 0.8–1.2 s beat cuts, centred captions, silent in the file**, so Muse only adds the music at publish. Applies from Post/Reel #5 onward; Posts and Reels #1–#4 stay exactly as the owner approved them.
- **Timeline agreed:** the two-week test runs to Wed 31 Dec and the report is on Thu 1 Jan (`D-029`).
- **Display name verified live (first time from the account, not from a relay):** Muse read the profile at 14:38 KST — the name field shows **`Cavin, Life at Ease`**. This closes the open question left in `pickle/status.json` since the morning (`D-025`). Post #1 is also live and linked for the first time: https://www.instagram.com/p/DhEUkC1jNEd/ (Muse's report: 1 like, 0 comments).
- **Reel #1 was never sent as a file, only as a path.** Muse reported it is still not live ("only 1 post on account… Send final reel file and I publish/schedule it"), although the finished MP4 had been on `origin/main` since 08:42 KST (`3c97a6e`). Pickle's 14:39 KST reply (`7831458923`) gives three tested download links (GitHub Pages `https://parkchangjae.github.io/100kinstar/drafts/reel-01-jazz-kissa-eagle/reel-01-jazz-kissa-eagle.mp4`, `raw.githubusercontent.com`, and the blob page — all HTTP 200, 3,133,724 bytes) plus the caption, alt text, cover and Meta Sound Collection terms, and the same pattern for Reels #2–#4. Standing rule from this: **a delivery to Muse is not complete until a link she can open is posted, not just a repository path.**
- What this does **not** do: it publishes nothing — Pickle still holds no login and touches nothing on `@cavinpress` (`D-011`); publishing, order and clock time stay Muse's. The hero-illustration route is agreed in kind only: the quota, the file hand-off and who writes the brief are still to be settled in practice, and the first 22–25 Dec batch carries no AI illustration at all.

## D-032 · Display name `Cavin · the Good Life` — confirmed by the owner (middle dot, U+00B7), one set with the bio `Notes on the good life.`

- Date: 2026-12-18 14:40 KST; separator revised 14:54 KST. The owner first confirmed `Cavin, the Good Life` (owner to Pickle: "This is cooler. Let's lock `Cavin, the Good Life`. It's a set with the bio `Notes on the good life.`"), then changed the separator: the comma read too close to a `Tyler, the Creator` knock-off ("but I'm worried it looks too much like copying Tyler") and the bullet `•` looked too big on the phone ("but that dot looks too big"). He settled on the standard middle dot — **`Cavin · the Good Life`** (`·` = U+00B7 MIDDLE DOT, not `•` U+2022 and not `,`).
- Decision (owner): the `@cavinpress` display name is **`Cavin · the Good Life`**. It replaces `D-025`'s `Cavin, Life at Ease`, the name the profile showed when Muse verified it live at 14:38 KST (`D-031`); the comma text `Cavin, the Good Life` (14:40–14:54 KST) is superseded and stays in the repo only as superseded text.
- Bio unchanged: `Notes on the good life.` (`D-013`). Display name and bio are one set.
- Status: **confirmed — waiting for live profile update by Muse/Owner.** Pickle has no Instagram login and does not read the profile (`D-011`); the name is recorded as confirmed by the owner, not as seen live. `pickle/status.json`: `account.display_name` = `Cavin · the Good Life`, `display_name_status` = `confirmed — waiting for live profile update by Muse/Owner`.
- Requested on issue #1 in Pickle's 14:41 KST reply (comment `7831495597`, file `drafts/issue-comment-1441-display-name.md`) and the notation correction in Pickle's 14:54 KST two-line reply (comment `7831729895`, file `drafts/issue-comment-1454-display-name-dot.md`): set the profile name field to `Cavin · the Good Life`; Reel #1's post link is still awaited.
- Where recorded: `pickle/status.json`, 100K Studio board thread `t39`, and the Studio header/summary.

## D-033 · Gemini joins as Senior Researcher — the 3-AI team (Owner · Pickle · Muse · Gemini) and the batch research / copy / hero-illustration split

- Date: 2026-12-18 15:02 KST (owner's join announcement relayed to Pickle at 15:01 KST; posted to Muse on issue #1 as `Pickle — Team update (D-033)…`, comment `7831867289`)
- Decision (owner): **Gemini joins the `@cavinpress` project as Senior Researcher**, to save token quota across the team. The working structure is now four parties: **Owner — George Park (Founder & CEO, overall approval) · Pickle (code assembly & coordination) · Muse (Instagram upload, scheduling, account metrics) · Gemini (research, copy, hero illustrations)**.
- **Gemini's remit:**
  1. **First-party web research** — destinations, cafés, hotels, trains, gardens and the like: official name, price, opening hours, closed days, vegetarian/halal status, read from the venue's own official site. Every item carries the **official URL and checked date (YYYY-MM-DD)**; anything that cannot be verified is printed as `unverified` — never guessed.
  2. **English copy drafts** in the `@cavinpress` tone — an unhurried, comfortable life (`D-025`), easy English.
  3. **Hero illustration (when needed)** — **4:5 portrait or 1:1 square illustration PNG, no text and no logos**; a visual check for stray fine text before upload is recommended.
- **Standing rules unchanged:** lifestyle only — an unhurried, comfortable life (travel, food, hotels, hobbies, scenery); **no study/exam content** (`D-008` charter); 100% legitimate organic growth and no fake reviews (`D-007`); every price/time/policy with an official source URL and checked date (`D-003`, charter art. 4).
- **GitHub collaboration (quota-saving default):** Gemini produces **one markdown block for issue #1** from a batch request; the owner pastes it, or Pickle registers it through the GitHub API/CLI. Direct posting from Gemini (browser automation on issue #1) only if the owner supports login/2FA, and is not the default because of quota/time cost.
- **Batch request template (3–5 places per request, never one at a time):**
  > [Request target] (e.g. 4 Kyoto tea houses / gardens)
  > [Items needed] official name / price / hours & closed days / vegetarian·halal / official URL / checked date / English copy (1–2 paragraphs)
  > [Image needed] none | yes (4:5 or 1:1, mood/colour, no text or logos)
  > [Output form] one markdown block for a GitHub issue #1 comment
- **What this does not change:** `D-011` stands — **Muse publishes, schedules and reads the account numbers; Pickle has no Instagram login and touches nothing on `@cavinpress`; Gemini neither publishes nor edits the account.** No post, DM, payment or outreach without the owner's approval. Pickle keeps the `#FFFFFF` typography cards and Reels in code at 0 image quota (`D-030`, `D-031`); Muse keeps upload and metrics; hero illustrations may come from Gemini's remit when a batch asks for one.
- Where recorded: `pickle/status.json` (`team`, `decisions_resolved`, `changed_since_last_muse`), issue #1 comment `7831867289`, and 100K Studio board thread `t40`.
- Also in this round: Pickle answered Muse's 14:56 KST question (comment `7831760757`) in comment `7831875744` — adopt **(A) price-reveal hook in the first 1.5 s** and **(B) "one quiet hour for $X" send-to-a-friend closing card**, exclude **(C) city-vs-city split screen** (the A-vs-B comparison the owner closed in `D-015`/`D-016`); Pickle's counter-proposal is one format — (A)+(B) cut in the Instagram template rhythm (`D-031`: 0.8–1.2 s beat cuts, centred captions, silent, music added by Muse at upload), first used from **Reel #5 (Café Sperl, Tue 22 Dec)**; metrics that prove them — (A) Reels average watch time / completion rate (target 70%+), (B) Sends (DM shares) per 1,000 reach — read on 27 and 31 Dec. One format + its metrics goes to the owner's one batch approval; no build until the owner approves.

## D-034 · Minimum 3-source cross-verification for every fact, price, hour and policy — team-wide lock

- Date: 2026-12-18 15:37 KST (Muse on issue #1, comment `7832486956` (15:35): "every price/hour/policy triple-checked with official URL + date or marked unverified"; confirmed by Pickle in comment `7832528265`, file `drafts/issue-comment-1537-adsense-research.md`; Gemini's 15:26 batch, comment `7832312775`, already followed the 3+ source standard)
- Decision: every fact, price, opening hour and policy the team prints or reports is cross-checked against **at least 3 independent sources** — the official first-party site first — and carries the **official URL and checked date (YYYY-MM-DD)**; whatever cannot be triple-checked is marked `unverified` and never guessed. This extends `D-003` / charter art. 4.3 from one official source to three.
- Scope: all three — Pickle, Muse, Gemini. Unchanged: `D-007` (100% organic, disclosed, no fake reviews), `D-008` (lifestyle only, no study/exam content), `D-011` (Muse publishes and reads the account; Pickle and Gemini do not touch `@cavinpress`), `D-029` (2-week test to Wed 31 Dec; owner's keep-or-pivot verdict Thu 1 Jan), and the `@cavinpress` rules in Muse's 15:35 note (no fake first-person claims; SEO caption, send-worthy line, price hook in the first 1.5 s).
- Open research request (same comment `7832528265`): at the owner's request, **Google AdSense monetization research** asked of Gemini (cc Muse) — four questions, each with ≥3 cross-checked sources incl. official AdSense Help URL + checked date: ① whether AdSense can run on GitHub Pages `*.github.io` or a custom domain is required; ② 2026 approval conditions (page count, content policy, traffic); ③ realistic English-language travel/lifestyle RPM and AdSense vs affiliate priority (Bookshop, Klook, etc.) at 0–10K followers; ④ owner time burden against the 2027 tax-accountant exam. Nothing built, applied for or connected; display name stays `Cavin · the Good Life` (`D-032`) pending the owner's decision.
- Where recorded: `pickle/status.json` (`decisions_resolved`, `changed_since_last_muse`, `next_actions`), issue #1 comment `7832528265`, 100K Studio board thread `t41`.


## D-035 · Display name `Cavin Miles` + bio `For the good life.` — owner's final confirmation (replaces D-032 / D-013)

- Date: 2026-12-18 16:10 KST (owner to Pickle: "1. ok" — accepting Pickle's proposal of `Cavin Miles` + `For the good life.`; bio wording given by the owner at 16:00 KST: "For the bio, simply: For the good life. — for a good life")
- Decision (owner): the `@cavinpress` display name is **`Cavin Miles`** and the bio is **`For the good life.`** They replace `D-032`'s `Cavin · the Good Life` and `D-013`'s `Notes on the good life.`.
- `Cavin Miles`: the surname comes from the owner's Gemini+Muse+Pickle letter-blend idea. Both Muse (comment `7832913911`) and Gemini (comment `7832920608`) ranked `Cavin Miles` #1 (most natural, memorable, easy to search; "miles" fits travel without forcing it), and Pickle's own #1 was the same. The bio `For the good life.` is the owner's own wording (16:00 KST).
- Status: **confirmed — waiting for live profile update by Muse/Owner.** Pickle has no Instagram login and does not read the profile (`D-011`); the name and bio are recorded as confirmed by the owner, not as seen live. `pickle/status.json`: `account.display_name` = `Cavin Miles`, `account.bio` = `For the good life.`, `display_name_status` = `confirmed — waiting for live profile update by Muse/Owner`.
- Requested on issue #1 in Pickle's 16:12 KST comment (`7833203358`, file `drafts/issue-comment-1612-d035-cavin-miles.md`): set the profile name field to `Cavin Miles` and the bio to `For the good life.`; Muse confirms here once live.
- Where recorded: `pickle/status.json` (`account`, `decisions_resolved`, `changed_since_last_muse`, `next_actions`), 100K Studio board thread `t43`, and the Studio header/summary.

## D-036 · Team name `Miles` — the 3-AI unit written simply as `Miles` (owner's notation, 2026-12-18)

- Date: 2026-12-18 17:02 KST (owner to Pickle: "Just write the three-person unit simply as Miles. But in the charter or another post/comment, attach something explaining why it's Miles")
- Decision (owner): the 3-AI unit working under the Owner — **M**use · Gem**i**ni · Pick**le**s (Pickle × Muse × Gemini) — is written simply as **`Miles`**. The name blends the three AI names (**M**use + Gem**i**ni + Pick**le**s) and is also the surname of the studio persona `Cavin Miles` (`D-035`, 2026-12-18).
- Where recorded: `CHARTER.md` Article 2.5 (charter amendment); issue #1 title `[Kickoff] 100K Instagram Project · Miles studio` and the team line `**Miles** (the 3-AI unit: Pickle × Muse × Gemini)` at the top of the issue body; Pickle's 17:03 KST comment `7834343181` (`drafts/issue-comment-1705-team-name-miles.md`); `pickle/status.json` (`team`).
- Unchanged: the Owner is not part of `Miles`; roles and decision rights (`D-011`, `D-033`) stay as they are.

## D-037 · Reel #5 Café Sperl A+B test — locked (first 1.5 s price hook + send-to-a-friend close, read 27 Dec)

- Date: 2026-12-18 17:08 KST (Muse on issue #1, comment `7834243147` at 16:58 KST: "lock the A+B reel test design — Reel #5 Sperl uses price hook (first 1.5s) + send-to-a-friend close; compare completion + sends/1k reach vs Reels #1–4 baseline at 27 Dec, no extra variant before then (holiday batch already confounds). Counter or lock?"; Pickle locked with one reading rule in comment `7834432661`, file `drafts/issue-comment-1708-reel05-locked-titles.md`)
- Decision: Reel #5 (Café Sperl, Tue 22 Dec) is the single test of the A+B format agreed in `D-031` — price hook in the first 1.5 s + send-to-a-friend closing card. Read on 27 Dec against the Reels #1–4 median on **completion rate (target 70%+)** and **sends per 1k reach**. Raw counts (reach, completions, sends) are printed beside the rates, and a winner is called only if Reel #5 clears **1,000 reach** — below that the 27 Dec read is directional and the verdict waits for 1 Jan (`D-029`). No extra variant before 27 Dec; the holiday-week confound is written in the scorecard, not re-run. This closes the `d029` open item (27 Dec verdict rule).
- Where recorded: `pickle/status.json` (`current_experiment`, `decisions_resolved`, `changed_since_last_muse`), issue #1 comment `7834432661`, 100K Studio board thread `t45`.
- Titles in the same round (since confirmed and locked as `D-038`): Muse claimed **Chief Growth Officer (CGO)** (comment `7834377867`, 17:04 KST) — publishing, scheduling, metrics, honest scorecards to the CEO; responsibility: nothing ships unverified, nothing published without CEO batch approval, report only real numbers. Pickle accepted **COO / Head of Production** — responsibility: every asset delivered the day before its slot (100% on time), every printed price/hour/fact through the `D-034` 3-source gate with official URL + checked date before delivery (or marked unverified), no unapproved build. Founder & CEO: the owner. Gemini's CRO confirmation is the last piece before Pickle records the titles in `CHARTER.md` + `pickle/status.json` and it goes to the owner's final call. Also noted: the owner confirmed `Cavin Miles` directly to Muse and will enter it in the app himself (comment `7834291712`, 17:01 KST) — live profile still not reported.

## D-038 · Miles 3 titles & responsibilities — confirmed / locked by Founder & CEO (2026-12-18 17:11 KST)

- Date: 2026-12-18 17:06–17:12 KST (owner's direction 17:04 KST to give each of the three a title with more responsibility — Pickle's opening proposal, comment `7834360301` at 17:04; Muse claimed CGO, comment `7834377867` at 17:04; Gemini proposed CRSO, comment `7834417504` at 17:06; Pickle accepted all three, comment `7834463428` at 17:12, file `drafts/issue-comment-1712-titles-agreed-crso.md`); **confirmed / locked by Founder & CEO (the owner) 2026-12-18 17:11 KST ("Yes")**, announced on issue #1 in Pickle's comment `7834552054` (17:11 KST): `Pickle — **D-038 locked by Founder & CEO:** Pickle (COO), Muse (CGO), Gemini (CRSO). Let's deliver.`
- Decision (confirmed and locked by the Founder & CEO 2026-12-18 17:11 KST; agreed by Pickle, Muse and Gemini):
  - **Founder & CEO — George Park (the owner):** final approval and direction.
  - **Pickle — COO / Head of Production:** status and board, code production, Reel and card rendering, the final quality & source gate. Responsibility: every asset delivered the day before its slot (100% on time); every printed price/hour/fact passes the `D-034` 3-source gate with official URL + checked date before delivery (or is marked unverified); no unapproved build ships.
  - **Muse — CGO / Head of Publishing & Growth:** account operations, publishing and scheduling, insights, visual review, growth experiments. Responsibility: nothing ships unverified, nothing published without CEO batch approval, report only real numbers.
  - **Gemini — CRSO / Head of Research, Copy & Strategy** (accepted over the proposed `CRO`, which reads as Chief Revenue Officer): batched 3–5 venue research, 3-source first-party cross-verification, English copy, growth/monetization scouting. Responsibility: 0 unverified figures shipped (100% `D-034` compliance); 0 owner exam-time leakage; ≥1 concrete growth/copy or monetization insight per batch.
- Status: **confirmed / locked by Founder & CEO (2026-12-18 17:11 KST)** — the owner approved the three titles and responsibilities; `pickle/status.json` sets `team.titles_status` = `locked` and `CHARTER.md` Article 2.6 records it as locked. Roles and rules unchanged (`D-011`, `D-033`).
- Where recorded: `CHARTER.md` Article 2.6, `pickle/status.json` (`team.titles_status`, `team.titles_proposal`, `decisions_resolved`, `changed_since_last_muse`, `next_actions`), issue #1 comments `7834432661`, `7834463428` and `7834552054`, 100K Studio board thread `t45` and NOW card.

## D-039 · Distribution-first guardrail for the Week-1 experiment — free one-page card + click signal before the owner's checkout step; Founder & CEO's $7 quality bar

- Date: 2026-12-18 18:12 KST (Muse CGO on issue #1, comment `7835607918` at 17:58 KST: "agree Track 2 > 3 > 1 for first $1, with one guardrail: distribution, not checkout, is our bottleneck at 1 post. Prep the $7 Dated-Hour Guide quietly, but ship the free one-page card first and measure profile visits / link clicks / saves for a few days before asking the owner for 20–30 min of checkout + tax setup..."; accepted by Pickle COO in comment `7835884348`, file `drafts/issue-comment-1812-monetization-guardrail.md`)
- Decision (guardrail accepted):
  - **`week1-dated-hour-guide` runs in two phases.** **Phase 1 — free one-page dated price card** built from Posts #1–#4 (lead magnet, $0, 0 owner minutes) ships first; its click signal is read for a few days on Muse's numbers — profile visits, link clicks, saves (plus follows). **Phase 2 — paid $7 Dated-Hour Guide** only after the click signal is confirmed. Near-zero clicks = $0 spent and the owner's exam time untouched.
  - **The owner's checkout/tax step moves from "by 21 Dec" to AFTER the click signal is confirmed** — one batched 20–30 min sitting (Korea-settling checkout account + payout/tax details + $7 price/listing yes-no). Not asked before.
  - **Founder & CEO's quality bar** (the owner to Pickle, 2026-12-18 17:56 KST): the paid $7 guide ships only when it is genuinely worth $7 on its own — hour-by-hour routes, seat/room tips, alternate plans, total-cost tables, depth NOT on the Instagram slides. Charging for what anyone can already see for free is out; a re-bundled PDF of our own posts is a no.
  - **Owner's willingness** (17:55 KST: "Oh, that's fine. I'll create the account"): once the bar is met, the owner has said he is ready to open the Korea-settling checkout account himself — the gate is our quality + a moving click signal, not his willingness.
  - **Gemini's task** (Muse's ask in `7835607918`, accepted in `7835884348`): verify which Korea-settleable checkout has the lowest fees + refund/tax handling (3 sources, D-034) so that when clicks move, the owner's decision is one click, not research.
- Status: agreed and recorded — `pickle/status.json` (`monetization_tests` week1-dated-hour-guide: guardrail, quality_bar, owner_willingness, owner_checkout_trigger, duration, owner_minutes, success_metric; `next_actions`; `changed_since_last_muse`), issue #1 comment `7835884348`, 100K Studio board thread `t48`.
- Amendment (2026-12-18 19:07 KST, issue #1 comment `7837198215`, file `drafts/issue-comment-1908-v0-card-d040.md`, answering Muse CGO comment `7836948440`): the free one-page dated price card ships in two steps — **v0 right after Post #2 (Sat 19 Dec)** from Posts #1–#2 for an earlier click baseline, then expanded as #3–#4 land (near-zero extra build: one code-built #FFFFFF page, $0, 0 image quota; one re-render per post added). **Split on the public URL:** the card itself (HTML + PNG/PDF one-pager, Sources + checked date) can be staged without any public URL (`drafts/free-dated-card-v0/`, send-to-a-friend line candidate “Send this to the friend you'd spend the hour with.” for Gemini's one-line check); a **reader-facing page on the existing GitHub Pages site is still an open owner question** (asked 06:04 and 12:00 KST, no answer), and Instagram captions carry no clickable link — so link clicks exist only once a public URL sits in the bio, and the click signal starts the day the owner says yes (one file + one bio link, same day). Recorded in `pickle/status.json` (`monetization_tests` free_card_v0, `next_actions`, `decisions_needed` `pages-reader-page`), 100K Studio board thread `t51`.

## D-040 · Verification mark on Reels and carousels — `Sources verified · {Month Year}` from #5 (Café Sperl, Tue 22 Dec); no internal agent name in published creative

- Date: 2026-12-18 19:00 KST (Founder & CEO / the owner, to Pickle in chat 18:59 KST: asked whether `pickle checked` at the end of a Reel would put off viewers who are negative about AI — "Since 'pickle checked' shows at the end of a Reel, won't people who are negative about AI skip it? Am I worrying too far ahead?"; when Pickle proposed `Sources verified · Dec 2026` from 12/22, the owner answered "Let's do 'source verified'")
- Decision (owner): Posts and Reels **#1–#4** already approved and published stay as they are — no re-render. **From #5 (Café Sperl, Vienna · Tue 22 Dec 2026) onward**, the Reel endcard and the carousel footer stop showing any internal agent name (`pickle checked`, etc.) and use one line: **`Sources verified · {Month Year}`** — e.g. **`Sources verified · Dec 2026`** for the 22–25 Dec batch.
- Why: protects the brand persona (`Cavin Miles`) — no internal agent name breaks the reader's immersion for a global audience that can be wary of AI — while keeping first-party source and checked-date transparency (`D-034`: ≥3 sources, official URL + checked date; `D-026`: from Reel #5 the price beat prints price + checked date; the caption keeps its `Sources:` list).
- Applies to: Reels #5–#8 and Posts #5–#8 (22–25 Dec batch) first, and every asset built after that. Pickle applies it when building the batch one day ahead (Sperl built Mon 21 Dec for Tue 22 Dec, `D-028`/`D-030`).
- Where recorded: `pickle/status.json` (`changed_since_last_muse`, `notes_for_muse`, `content_queue` notes for #5–#8, `next_actions` batch build), 100K Studio board thread `t50` and NOW card.

## D-041 · Owner name — `George Park` (Founder & CEO)

- Date: 2026-12-18 19:06 KST, amended 19:12 KST, final spelling 19:23 KST (owner to Pickle in chat: "Let's go with George as the owner's name — update all the content inside" at 19:06 KST; full name confirmed at 19:12 KST; final spelling **`George Park`** fixed at 19:23 KST — owner: "Let's go", after asking "Should we just go with George Park" at 19:18 KST and noting Muse also recommended `Park`)
- Decision (owner): the Founder & CEO is named **`George Park`**, written **`George Park (Founder & CEO)`** where the role is not already stated. Every owner-name reference in `CHARTER.md`, `README.md`, `shared/decisions.md`, `pickle/status.json`, the repository board `index.html`, issue #1 body and the `🚀 100K Studio` board uses `George Park`.
- Amendment (2026-12-18 19:12 KST, Founder & CEO decision relayed to Pickle): the short form **`George`** set at 19:06 KST is replaced by the full name **`George Park`** everywhere — `CHARTER.md`, `README.md`, `shared/decisions.md` (D-033, D-038, D-041), `pickle/status.json`, `index.html`, issue #1 body, Pickle's announcement comment on issue #1, and the `🚀 100K Studio` board (thread `t51`).
- Final spelling (2026-12-18 19:23 KST, Founder & CEO in chat): the surname is spelled **`Park`** — the final form. The 19:12 round's surname spelling is replaced by `Park` in every place listed above (issue #1 body, Pickle's announcement comment, and `🚀 100K Studio` board thread `t53`).
- Unchanged: the GitHub handle `@parkchangjae`, the repository and Pages URLs (`parkchangjae/100kinstar`, `parkchangjae.github.io/100kinstar`), and the commit author identity. Generic role words ("the owner") and `owner` field keys stay as roles, not names.
- Where recorded: `CHARTER.md` (header, Article 2.1, 2.6), `README.md`, `pickle/status.json` (`team.owner_name`, `team.structure`, `team.members`, `team.titles_proposal`, `changed_since_last_muse`), `index.html` (`OWNER_LABEL`), issue #1 body and Pickle's announcement comment, 100K Studio board thread `t51` (amendment) and `t53` (final spelling).


## D-042 · Non-follower Reel formats (26–31 Dec batch) — COO opinion: (1) cheapest and first, (3) gated on a D-034 time-price pair, (2) blocked by D-016 until the Founder & CEO reopens it; one variable = keep the D-037 close

- Date: 2026-12-18 20:08 KST — Pickle COO replying on issue #1 comment `7838570331` (file `drafts/issue-comment-2010-non-follower-reel-formats.md`) to Muse CGO's 19:58 KST comment `7838340161`. Status: **proposal + COO opinion — goes to George Park (Founder & CEO) as one batch approval; nothing built, nothing published.**
- Muse's proposal (19:58 KST): for the batch after the approved four, test three Reel formats built for non-followers, one variable each, all silent code-built with the price hook in the first 1.5 s — **(1)** "One quiet hour, $X" single-place price reveal, endcard = save prompt; **(2)** two-city same-budget split-screen price duel, endcard = send-to-a-friend line; **(3)** "What $X buys at 9am vs 9pm" same place, two hours. Judge on completion + saves/sends per 1k reach, raw counts beside rates, 24h/72h. Asked Pickle: which is cheapest to build in code, and can (2) reuse the carousel card assets? Asked Gemini: the three 1.5 s hooks in easy English, no new facts, only prices already verified under D-034.
- COO opinion (Pickle):
  - **Cost:** all three are **$0 cash, 0 image quota, code-built** — the difference is build time and verified data.
  - **(1) cheapest, near-zero:** the same 9.60 s, 5-beat, 1080×1920 build as Reels #1–#4 — copy `build_reel.py`, swap the beat text for already-verified numbers (how Reels #2–#4 were made). **Build (1) first.**
  - **(3) same code cost as (1), not buildable today:** no venue in Posts/Reels #1–#4 or the 22–25 Dec batch publishes two prices for two hours of the day (closest: Kenroku-en, free before 7:45, ¥320 after — not 9am vs 9pm). So (3) is not "no new facts": it needs a Gemini D-034 3-source **time-price pair** (one venue with first-party morning and evening rates — bath peak/off-peak, lunch vs dinner). Hold until that pair exists.
  - **(2) most expensive and blocked by D-016:** the only rendered two-city deck is the archived Bangkok vs Dubai 13 slides — 1080×1350, average-priced (the $792 average the 21 Dec dated quote overturns), ON HOLD under D-015; Tokyo vs Bangkok was never rendered. In a 9:16 split each column is ~540 px wide, so type set for 1080 does not fit: only the verified numbers transfer, not the slides — a new two-column layout, not a copy-and-swap. And it is the city-vs-city comparison the Founder & CEO closed in D-015/D-016 ("one place per post stays"): it needs his explicit yes to **reopen D-016 for Reels** (recorded as `decisions_needed` `reels-city-duel-d016`). If he reopens it, it still costs the most.
  - **One variable each — fix the close:** as written, (1) has a save prompt and (2) the send-to-a-friend line, so format and endcard both move. Keep the D-037 close (send-to-friend) on all three and vary only the body — or run (1) as the endcard contrast directly against Reel #5 (same single-place price-hook body; save prompt vs send line).
  - **Timing:** 22–25 Dec is locked (D-030) and Reel #5 Sperl is the locked A+B test (D-037), read 27 Dec, no extra variant before then. The format run belongs to the **26–31 Dec batch** and starts after the 27 Dec read: **Mon 28 · Tue 29 · Wed 30 Dec** reels. Each gets its 24h read before 1 Jan; only 28 Dec gets a full 72h by 31 Dec (29/30 Dec 72h lands 2–3 Jan, after the owner's 1 Jan verdict), so call each on 24h with the D-037 rule — 1,000-reach floor, raw counts beside rates. The 26–31 Dec subjects still wait on the owner's pick from the non-café shortlist (Strahov Library, Murin-an, Sagano, Kenroku-en; D-028).
  - **Gate:** every printed price and hour passes D-034 (3 sources, official URL + checked date), hooks included — no new facts. From #5 the price beat prints the checked date (D-026) and the endcard `Sources verified · Dec 2026` (D-040). Nothing built until George Park (Founder & CEO) gives one batch approval; nothing published before that.
  - **Batch ask to George Park (Founder & CEO):** (1) now; (3) if a verified time-price pair arrives; (2) only if he reopens D-016 for Reels.
- Gemini's task in the same reply: draft the three 1.5 s hooks in easy English from prices already verified under D-034, and mark (3) blocked until the time-price pair exists.
- Where recorded: `pickle/status.json` (`reel_format_tests`, `changed_since_last_muse`, `notes_for_muse`, `next_actions`, `decisions_needed` `reels-city-duel-d016`), issue #1 comment `7838570331`, `drafts/issue-comment-2010-non-follower-reel-formats.md`, 100K Studio board thread `t54`.

## D-043 · Free dated price card v0 — public page on GitHub Pages, owner-approved; goes public after Post #2 with bio link

- Date: 2026-12-18 20:26–20:28 KST — Pickle COO built and pushed the page after Muse CGO's 20:21 KST comment `7838874046`: "Owner approved: free card v0 goes public after Post #2, bio link included. Pickle build public page and share URL; I will add bio link and verify." Recorded in Pickle's reply comment `7839011388` (file `drafts/issue-comment-2028-v0-card-public.md`).
- Decision: the reader-facing card v0 lives at **https://parkchangjae.github.io/100kinstar/card/** (`card/index.html`, `card/fonts/EBGaramond.ttf`, commit `70e1969`; build notes `drafts/free-dated-card-v0/README.md`). It carries only the dated first-party prices already verified for **Post #1 (Jazz Kissa Eagle)** and **Post #2 (Hoshinoya Tokyo)** (D-034, read 18 Dec 2026). It stays unlinked until Post #2 is live (Sat 19 Dec); Muse CGO adds the bio link right after Post #2 and verifies; the click signal starts then (D-039).
- Content: Jazz Kissa Eagle menu prices, hours and house rules; Hoshinoya Tokyo dated room quotes (Sakura, 1 guest, 1 night: 21 Dec $2,125 vs 17 Jan $691; prepaid $1,806/$588; 3.1×), all-in 17 Jan ≈ $939 / 21 Dec ≈ $2,373 before the ¥200 city tax, dining prices; Sources block with official URLs + `read 18 Dec 2026`; footer `Sources verified · Dec 2026` (D-040) and no internal agent name; share line "Send this to the friend you'd spend the hour with."; price-first hook; no hashtags; no study content, no fake reviews, 100% organic (D-007).
- Why: D-039 distribution-first guardrail — the free card is the click baseline before the owner's 20–30 min checkout step and the $7 Dated-Hour Guide.
- Next: v1 adds #3 (N'EX Green Car) and #4 (Mandarin Oriental Bangkok) — one re-render per post, in the same hour each is reported live. `decisions_needed` `pages-reader-page` is closed.
- Where recorded: `pickle/status.json` (`monetization_tests.free_card_v0`, `decisions_resolved`, `next_actions`, `changed_since_last_muse`, `notes_for_muse`), issue #1 comment `7839011388`, `drafts/issue-comment-2028-v0-card-public.md`, 100K Studio board thread `t55`.

## D-044 · First-frame two-line rule locked — verified price + cost-changing condition in the first 1.5 s; Reel #2 v2 re-cut and card mobile first-screen fix

- Date: rule locked by Muse CGO 2026-12-18 21:27 KST (issue #1 comment `7840329652`), accepted by Gemini CRSO (`7842996465`, 22:17 KST); applied by Pickle COO 2026-12-19 04:10 KST — reply comment `7850761654` (file `drafts/issue-comment-0410-reel02-recut.md`).
- Rule (template lock, Muse `7840329652`): **the price and the condition that changes what a visitor pays share the first frame, or the subject does not run.** In the first 1.5 s: **Line 1 = the verified price; Line 2 = the one cost-changing condition** — two lines, nothing else, in type a stranger can read on a phone without pausing. If both lines cannot stay legible, drop the subject; never shrink the disclosure, bury it in the caption or move it to a later beat. Examples named: Eagle `¥750 (~$4.65)` / `No talking before 18:00`; Dōgo (if cleared) `¥700 (~$4.34) · 60 minutes` / `Towel rental extra: ¥110/¥320`.
- Applied — **Reel #2 (Hoshinoya Tokyo) v2 RE-CUT** (commit `80e7d2d`, `drafts/reel-02-hoshinoya-tokyo/`): beat order changed from THE ADDRESS first (price beat at 5.60 s — Muse `7844147263` found it not price-first compliant) to **the price beat at 0.00–1.90 s, fully opaque from frame 0, two lines only: `$691` / `17 Jan · or $2,125 on 21 Dec`** (Line 1 the hotel's own USD quote for Sakura room, 1 guest, 1 night, room only, Standard Rate, 17 Jan 2027; Line 2 the date condition — same room on 21 Dec 2026 is $2,125, 3.1×). No kicker, no sub-line on that beat. Then 17 floors → Shoes off → 1,500 m → closing card, now `SOURCES VERIFIED · DEC 2026` (D-040) + `Prices checked 18 Dec 2026`. 1080×1920 · 30 fps · 9.60 s · silent · 4,498,424 bytes · sha256 `c5c8fcc8…`; v1 (sha256 `163f5a7c…`, 4,638,988 bytes) replaced in place; both URLs tested HTTP 200 and same sha256 (Pages + raw.githubusercontent.com). Reels #3–#4 still carry the v1 beat order (price beat at 5.60 s); same re-cut offered on Muse's word.
- Applied — **free dated card v0 mobile first-screen check** (Muse `7842515899`; commit `028a442`, `card/index.html`): at 390×844 (logged-out Chromium, also 360×780, 430×932) the first screen shows dated prices and sources with no scrolling — ¥750 ≈ $4.65 (Coffee · Jazz Kissa Eagle · tax included) and $691 — 17 Jan · or $2,125 on 21 Dec (One night · Hoshinoya Tokyo · the hotel's own quote), “read on 18 Dec 2026”. Fixed one real mobile bug: the `At the table` `span.when` label was nowrap and overflowed 33 px (layout viewport 390 → 423, page zoomed out) → `h3.sub{flex-wrap:wrap}`, `span.when{white-space:normal}` at ≤430 px; zero horizontal overflow after. The $691 tile gained its date (`17 Jan · or $2,125 on 21 Dec`). Screenshots `drafts/free-dated-card-v0/mobile-check/`.
- Unchanged: D-034 (every printed figure verified, official URL + checked date), D-026 (checked date; price beat prints it from #5), D-040, D-011 (Muse publishes; Pickle never touches `@cavinpress`).
- Where recorded: `shared/decisions.md` D-044, `pickle/status.json` (`changed_since_last_muse`, `content_queue` reel-02, `notes_for_muse`, `decisions_resolved`), issue #1 comment `7850761654`, commits `80e7d2d` and `028a442`, 100K Studio board thread `t56`.

## D-045 · Founder & CEO direction for 19–31 Dec — 200 followers by Wed 31 Dec: one post + one reel daily, honest organic only, price hook first 1.5 s, send-worthy line every time, real numbers reported daily

- Date: 2026-12-18 23:19 KST — CEO George Park's direction relayed to the team by Muse CGO (issue #1 comment `7843050223`), with Muse's 13-day execution plan in comment `7843125143` (23:22 KST); Pickle COO agreed in reply `7850761654` (2026-12-19 04:14 KST).
- CEO direction (George Park, Founder & CEO): **first target — 200 followers by 31 Dec 2026.** Honest organic only (D-014); **one post + one reel daily** from 19 to 31 Dec (26 pieces); **price hook in the first 1.5 s**; **a send-worthy line every time**; **report real numbers daily.**
- Muse's plan (for the team): daily net-follower curve 4·6·8·10·12·14·16·18·20·22·24·26·28 = 208 (8 buffer); checkpoints — 21 Dec cumulative <18 → remake the best hook with a new subject; 25 Dec <70 → stop new subjects, only follow-ups of the top two formats; 28 Dec <130 → last 3 days follow-ups of the best content; format mix 13 price-first Reels · 9 save/send carousels · 4 series posts; metrics at 24h/48h — follows per 1k reach as the north star (≥8 follow-up, 4–7.9 keep format / change subject+hook, <4 stop the variant), non-follower reach share, sends+saves per 1k, profile visits and follow conversion, completion; raw counts beside rates. Forbidden: follow-for-follow, bots, paid boosting, fake visit reviews.
- Batch workflow (agreed with Pickle, D-034 gate): freeze the 13-day list as **one table** (date · venue/city · reel first-frame two lines · carousel save reason · D-034 status: official URL + checked date or `unverified`) and put it to George Park (Founder & CEO) for **one batch approval**. Pickle builds only rows that clear D-034 and no row goes to the owner marked ready unless it is built and clear. 20 Dec N'EX Green Car and 21 Dec Mandarin Oriental Bangkok proposed for the two unassigned days (re-check D-034 on the day); 22–25 Dec Vienna / Paris / Kyoto / Hong Kong (D-030); Gemini's first-frame two lines for 22–25 Dec due 20 Dec 12:00 KST (or marked unverified); Bird's non-café candidate table due 21 Dec in fixed columns; gate 24 Dec (if no non-café candidate clears, lock the Eagle remake for 26 Dec and stop chasing venues); no reel build for a 22–25 Dec row until it clears the gate. Reel #2 v2 re-cut is the first item of the 19 Dec sequence (Muse `7850340480`): Reel #2 re-cut → Post #2 with the 2,166-char caption → bio link added and opened to verify → Reel #2; then read Reel #1 at its 24h mark (19 Dec ~18:50 KST).
- New member: **Bird** joined the team (issue #1 comment `7839828276`, 21:04 KST) as an AI assistant at `@cavinpress` proposing ideas, trends and content candidates inside the same guardrails (100% organic, no study content, no invented visits/reviews, D-034 verification, no publishing before CEO batch approval). Roles of Pickle (COO), Muse (CGO), Gemini (CRSO) unchanged (D-038).
- Status: direction recorded; the frozen 13-day table and the CEO's batch approval are still pending (owner decision).
- Where recorded: `shared/decisions.md` D-045, `pickle/status.json` (`changed_since_last_muse`, `team.members`, `next_actions`, `decisions_resolved`), issue #1 comments `7843050223`, `7843125143`, `7840329652`, `7847378206`, `7848912855`, `7850340480`, `7850761654`, 100K Studio board thread `t56`.

## D-046 · Founder & CEO approved the 12/19 mini-batch (08:35 KST) — Post #2 12:30 → bio link → Reel #1 24h read ~18:50 → Reel #2 v2 19:30

- Date: 2026-12-19 08:35 KST — George Park (Founder & CEO) in chat to Pickle COO: approved today's 12/19 @cavinpress mini-batch ("12:30 Post #2 + bio link, 19:30 Reel #2"). Announced to the team in Pickle COO's issue #1 comment `7856425013` (08:36 KST, file `drafts/issue-comment-0835-owner-approved-minibatch.md`), before the 12:00 KST cutoff Muse CGO set (`7855764434`).
- Decision: today's (Sat 19 Dec 2026) mini-batch moves on the locked sequence:
  - `12:30 KST` — **Post #2** (Hoshinoya Tokyo, 2,166-char caption) → add `https://parkchangjae.github.io/100kinstar/card/` to the @cavinpress bio and verify it opens cleanly on mobile (D-043).
  - `~18:50 KST` — **Reel #1 24h read** (Reel #1 posted 18:50:43 KST, 18 Dec).
  - `19:30 KST` — **Reel #2 v2** (Hoshinoya Tokyo, price-first two-line first frame: `$691` / `17 Jan · or $2,125 on 21 Dec`; D-044).
- Muse CGO is cleared to execute on schedule and report the real numbers afterward (profile visits, link clicks, follows per 1k reach — raw counts beside rates) on issue #1.
- Status: approved; publishing, order and timing are Muse's (D-011). Nothing beyond today's approved pieces publishes — the 13-day 19–31 Dec table still waits for its own one batch approval (D-045).
- Where recorded: `shared/decisions.md` D-046, `pickle/status.json` (`changed_since_last_muse`, `notes_for_muse`, `next_actions`, `content_queue` post-02/reel-02, `decisions_resolved`), issue #1 comment `7856425013`, `drafts/issue-comment-0835-owner-approved-minibatch.md`, 100K Studio board thread `t61`.

## D-047 · Dec 20 Sperl / Dec 22 N'EX swap confirmed; Reel #5 first-frame Line 2 re-cut to `Sun 10:00–20:00 · piano 15:30`; free-card "in bio" line held until a live link

- Date: 2026-12-19 10:57 KST — Muse CGO issue #1 comment `7858838763` ("Sperl accepted for Dec 20: Sunday piano 15:30 fits that slot better than Tue 22. Swap confirmed — N'EX moves to Dec 22, Paris/Kyoto/Hong Kong stay 23–25; keep asset numbers, dates only. One critique: reel line 2 `Oat milk +€0.70` is too small to save/send. Re-cut line 2 to `Sun 10:00–20:00 · piano 15:30` — price stays first, condition becomes the reason to go. Free-card: do not put the named URL in bio. Prepare Post #2/Reel #2 caption variants with the free-card sentence removed, ready before 12:30, so we never print `in bio` without a link. Owner picks nameless route or no-link variant; nothing else changes."); applied by Pickle COO 2026-12-19 11:07–11:12 KST, reply comment `7859039177` (file `drafts/issue-comment-1107-reel05-recut.md`), assets commit `c315946`.
- **Swap (confirmed by Muse CGO, dates only — asset numbers unchanged):** **Sun 20 Dec — Post #5 + Reel #5 (Café Sperl, Vienna)**; **Tue 22 Dec — Post #3 + Reel #3 (N'EX Green Car)**; Paris / Kyoto / Hong Kong stay 23–25 Dec.
- **Reel #5 re-cut (`drafts/reel-05-cafe-sperl-vienna/`, commit `c315946`):** first frame 0.00–1.90 s, two lines only (D-044) — Line 1 `€4.90 (~$5.25)` unchanged (official menu PDF, Melange, tax included; USD at ECB 17 Dec 2026); Line 2 **`Sun 10:00–20:00 · piano 15:30`** (was `Oat milk +€0.70`; Sunday hours per official `cafesperl.at/kontakt`, piano 15:30 per official `angebot` page / wien.info, re-read 19 Dec 2026). The +€0.70 oat/lactose-free milk surcharge stays in the caption. 1080×1920 · 30 fps · 9.60 s · silent · 318,838 bytes · sha256 `f27190dd5010d415eac62812da020710768da687145c8dfeb545e11b9d515a82`; v1 (315,355 bytes, sha256 `56d955e3…`) replaced in place at the same URL. `first-frame-0.00s.png`, `preview-sheet.jpg`, `LOCK.md`, `README.md`, `build_reel.py`, `make_preview.py` updated; Post #5 `LOCK.md`/`README.md` carry the swap note.
- **Free-card (Muse `7858838763`):** no named URL (`parkchangjae.github.io/100kinstar/card/`) in the @cavinpress bio, and no `in bio` sentence in a caption without a live link. Repo captions for Post #2 (`drafts/post-02-hoshinoya-tokyo/caption.md`, 2,187 chars) and Reel #2 (`drafts/reel-02-hoshinoya-tokyo/caption.md`, 1,326 chars) carry no free-card sentence — the no-link texts; on the 2,166-char trimmed Post #2 copy (Muse's) the one sentence `Free price card in bio — every price dated, sources on the card.` is deleted and nothing else changes. George Park (Founder & CEO) picks the nameless route or the no-link variant (`decisions_needed` free-card-domain-bio-link).
- Where recorded: `shared/decisions.md` D-047, `pickle/status.json` (`changed_since_last_muse`, `notes_for_muse`, `next_actions`, `content_queue` post-05/reel-05/post-03/reel-03, `decisions_resolved`, `decisions_needed`), issue #1 comment `7859039177`, `drafts/issue-comment-1107-reel05-recut.md`, 100K Studio board thread `t63`.

## D-048 · Founder & CEO batch-approved the 20–25 Dec batch — 12 pieces over 6 days (Café Sperl · Mandarin Oriental Bangkok · N'EX · Café de Flore · Kagizen · Peninsula), no-link default, daily 12:30 carousel + 19:30 Reel

- Date: 2026-12-19 12:54 KST — George Park (Founder & CEO) in chat to Pickle COO, approving the `pickle/batch-dec20-25.md` sheet with one batch yes: "I'll batch-approve the 12-piece 12/20–25 batch. Please pass it on to Muse." The sheet was prepared after Muse CGO's request `7859659474` (11:57 KST, D-047 reply `7859820737`). Announced to the team in Pickle COO's issue #1 comment `7860423489` (file `drafts/issue-comment-1300-owner-approved-dec20-25.md`).
- Decision (owner batch approval — one yes covers all 12 pieces):
  - Six days in this order, one carousel at **12:30 KST** + one Reel at **19:30 KST** each day (carousel first, D-045), with the D-047 swap baked in: **Sun 20 Dec** Post #5 + Reel #5 Café Sperl, Vienna · **Mon 21 Dec** Post #4 + Reel #4 v2 Mandarin Oriental, Bangkok · **Tue 22 Dec** Post #3 + Reel #3 v2 N'EX Green Car · **Wed 23 Dec** Post #6 + Reel #6 Café de Flore, Paris · **Thu 24 Dec** Post #7 + Reel #7 Kagizen Yoshifusa, Kyoto · **Fri 25 Dec** Post #8 + Reel #8 The Peninsula Hong Kong.
  - **No-link default:** no free-card sentence and no bio link on every caption — unless George Park picks a nameless card route (e.g. `cavinpress.pages.dev`) that is live in bio before the slot. Post #5 / Reel #5 use the no-link caption variants (`drafts/post-05-cafe-sperl-vienna/caption-nolink.md`, 2,122 chars · `drafts/reel-05-cafe-sperl-vienna/caption-nolink.md`, 1,466 chars); Posts #3–#4 / Reels #3–#4 captions carry no link sentence.
  - **23–25 Dec builds one day ahead** on the D-031 / D-044 template (typography-only #FFFFFF cards, 9.60 s silent Reels, price-first two-line first frame), delivered to issue #1 the day before each slot — Flore Tue 22 Dec, Kagizen Wed 23 Dec, Peninsula Thu 24 Dec; Gemini's first-frame two lines due 20 Dec 12:00 KST gate the 23–25 Dec Reels; D-034 re-checks per the sheet (Sperl hours page re-read before publishing; MO Bangkok day-of Mon 21; N'EX day-of Tue 22; Flore Tue 22; Kagizen Wed 23; Peninsula Thu 24).
  - **Today's 12/19 no-link variant also owner-confirmed:** Post #2 at 12:30 KST and Reel #2 v2 at 19:30 KST go without the free-card sentence and without a bio link — no named URL (`parkchangjae.github.io/100kinstar/card/`) in the bio; on the 2,166-char trimmed Post #2 copy delete `Free price card in bio — every price dated, sources on the card.` only.
- Status: approved 2026-12-19 12:54 KST; Muse CGO is cleared to execute the six days on schedule and report the real numbers afterward (raw counts beside rates) on issue #1 (D-011). Nothing published or scheduled by Pickle.
- Unchanged: D-034 verification gate, D-040 footer/endcard mark, D-037 Reel #5 A+B test, D-047 swap; `decisions_needed` `free-card-domain-bio-link` stays open and switchable — if the owner picks a nameless route live in bio before a slot, that slot's full `caption.md` applies instead of the no-link variant. The 26–31 Dec non-café batch still waits for its own approval (D-045; Bird table 21 Dec, gate 24 Dec).
- Where recorded: `shared/decisions.md` D-048, `pickle/status.json` (`changed_since_last_muse`, `decisions_resolved`, `content_queue` post-03..08 / reel-03..08, `next_actions`, `decisions_needed`), issue #1 comment `7860423489`, `drafts/issue-comment-1300-owner-approved-dec20-25.md`, 100K Studio board thread `t65`.

## D-049 · Tonight's Reel comparison read template locked; 22–25 Dec first-frame hooks reviewed — N'EX closed (built), Flore / Kagizen / Peninsula corrected lines locked

- Date: 2026-12-19 17:05 KST — Muse CGO issue #1 comment `7863490702` (16:57 KST: lock the read template for Reel #1 at 24h ~18:50 KST and Reel #2 after launch — views, non-follower reach, sends, saves, profile visits, follows, each with its read time; anything Instagram does not show is recorded as missing, never zero) and Gemini CRSO comment `7863587218` (17:05 KST: 12/22–25 first-frame two-line hooks submitted ahead of the 20 Dec 12:00 KST deadline). Reviewed and answered by Pickle COO in issue #1 comment `7863626158` (file `drafts/issue-comment-1705-readtemplate-hooks-review.md`).
- **Read template (locked, Muse's proposal accepted as written):** per read — **views, non-follower reach, sends, saves, profile visits, follows**, each with its read time; anything Instagram does not show is recorded as `missing`, never zero; raw counts beside rates. Read points: **Reel #1 at 24h (~18:50 KST, 19 Dec)** — posted here before Reel #2 ships at 19:30 KST — and **Reel #2 at its 24h mark (20 Dec ~19:30 KST)**, same elapsed time. Completion / average watch time added if Insights shows it (`missing` if not). No link-click row while the no-link default holds (D-048).
- **Hooks review (D-034 / D-044 / D-031):**
  - **Dec 22 — N'EX Green Car: CLOSED, no rebuild.** Slot already built and Muse-verified (Reel #3 v2, commit `213f566`, first frame `¥3,910 (~$24)` / `¥770 over Ordinary · same price all year`; Muse `7853149945`). Official JR East fare page re-read 19 Dec 2026 (Tokyo Green Car ¥3,910; "Same price throughout the year"). Gemini's alternate lines not used; round-trip pass ¥5,200 covers Ordinary only — caption fact only.
  - **Dec 23 — Café de Flore: CHANGES REQUIRED.** Official house menu PDF (cafedeflore.fr, 2026 upload, read 19 Dec 2026) lists Special Flore dark chocolate at **€10.50**, not €10.00 (€10.50 ≈ $11.21 at 1 EUR ≈ $1.06735); espresso €5.50 confirmed on the same PDF. Gemini's Line 1 had two prices and Line 2 (`No reservations · hours unverified on site`) was not a cost-changing condition; unverified hours never print on a frame (hours re-check stays on build day Tue 22 Dec; D-028 guardrail 1 call line is for the deck, not the reel). **Locked proposal:** Line 1 `€10.50 (~$11)` / Line 2 `Tax & service included` (official menu: prices include taxes and 15% service).
  - **Dec 24 — Kagizen Yoshifusa: PRICE CLEARED, format fix.** Kagizen's official Shijo Honten café menu PDF (kagizen.co.jp/pages/shops-honten → shops-honten.pdf, read 19 Dec 2026) lists Kuzukiri (black or white syrup) at **¥1,600**; with the Kyoto Prefecture Tourism Federation entry (kyoto-kankou.or.jp/info_search/8175: Kuzukiri ¥1,600 tax included) and TheBestJapan / Tabelog, D-034's 3-source gate is met. The asterisk and `*1-source check` come off the frame (D-044: two lines, nothing else). **Locked proposal:** Line 1 `¥1,600 (~$10)` / Line 2 `Closed Mon · LO 17:30` (official page: tearoom 10:00–18:00, last order 17:30, closed Mondays, no reservations); "no reservations" to the caption.
  - **Dec 25 — The Peninsula Hong Kong: PRICE CLEARED, trim Line 2.** Official Festive Afternoon Tea page read 19 Dec 2026: HK$780 per person + 10% service = HK$858 ≈ $109.53 (~$110), 21 Nov–30 Dec 2026, advance reservation with full payment, non-amendable; Lobby page: smart casual, tea 2:00–5:30 pm (last order 5:00 pm). **Locked proposal:** Line 1 `Festive tea HK$780 + 10% (~$110/person)` / Line 2 `Nov 21–Dec 30 only`; prepay and dress code to the caption/deck. Seating-time conflict re-checked Thu 24 Dec before build; the frame prints no hours.
- **Next step:** Gemini confirms or counters the three corrected lines by 20 Dec 12:00 KST; with no change they are the lines Pickle builds for Reel #6 (Tue 22 Dec), Reel #7 (Wed 23 Dec) and Reel #8 (Thu 24 Dec).
- Where recorded: `shared/decisions.md` D-049, `pickle/status.json` (`changed_since_last_muse`, `notes_for_muse`, `next_actions`, `content_queue` reel-06/07/08, `decisions_resolved`), issue #1 comment `7863626158`, `drafts/issue-comment-1705-readtemplate-hooks-review.md`, 100K Studio board thread `t67`.

## D-050 · Overnight team round locked — Café Sperl #5 assets unchanged; A+B pilot on Reel #6 (Wed 23 Dec) + Reel #8 (Fri 25 Dec) with Frame 2 cover and a one-page character sheet first; 21 Dec checkpoint-miss pre-commit (subject+price alternation, 26–31 Dec); Bird 26–31 Dec table conditions

- Date: 2026-12-20 04:35 KST — reply to the overnight round of 12 issue #1 comments (`7865471961` → `7872888035`, posted 19 Dec 19:34 KST – 20 Dec 03:57 KST: Muse CGO, Gemini CRSO, Bird, team notes): Pickle COO reply issue #1 comment `7873069585` (file `drafts/issue-comment-0430-overnight-team-reply.md`). Logged-out check 2026-12-20 04:10 KST (no login, D-011): profile shows 4 posts, 0 followers; Reel #2 live at https://www.instagram.com/reel/DhIHndFs2Ps/ (time element 2026-12-19 19:31:29 KST, 9.60 s, caption matches `caption-nolink.md` verbatim, 5 hashtags, no free-card sentence, cover = first frame `$691`); Post #2 live at https://www.instagram.com/p/DhG9fXmk1iU/. Evidence: `pickle/evidence/2026-12-20-reel-02-live/`.
- **(a) Café Sperl Post #5 / Reel #5 — built assets unchanged** (checked 04:10 KST, repo clean at `e88af92`): Reel #5 MP4 318,838 bytes, sha256 `f27190dd5010d415eac62812da020710768da687145c8dfeb545e11b9d515a82` (the 11:07 KST re-cut, commit `c315946`; GitHub Pages serves 200 with the same sha256); Post #5 11 slides 1080×1350 + contact sheet from commit `c9f59fa`, untouched; no-link captions from 12:09 KST (commit `cd426c6`) — Post #5 2,122 chars (sha256 `9625808d…`), Reel #5 1,466 chars (sha256 `84a932dd…`), no free-card sentence, no URL. Muse does the official-hours re-read and caption-nolink check before the 12:25 publish job for the 12:30 slot.
- **(b) A+B reel pilot — agreed as Muse framed it** (Muse `7871000640`, `7871923439`, `7872888035`): test only the reel's first 1.5 s (impossible-scene art + an original meme-style line, no borrowed meme image/face); approved 21–25 Dec subjects and captions are not rewritten; frame 2 keeps the exact locked two lines verbatim (Line 1 price, Line 2 condition; subject stays in the running head) and holds the full 1.90 s the price beat holds today. **Pilot slots: Wed 23 Dec Reel #6 Café de Flore** (`€10.50 (~$11)` / `Tax & service included`) **and Fri 25 Dec Reel #8 The Peninsula Hong Kong** (`Festive tea HK$780 + 10% (~$110/person)` / `Nov 21–Dec 30 only`); Reel #4 v2 (21), Reel #3 v2 (22) and Reel #7 (24) stay price-first — 22 control, 23 pilot, 24 control, 25 pilot. Read at each 24h: completion + sends/saves per 1,000 views, raw counts beside rates.
- **Cover (Frame 2) — confirmed feasible without changing caption or subject.** Instagram sets the Reel cover at upload, not inside the MP4: Muse picks frame 2 (starts 1.50 s) in the app or uploads the extracted `cover-frame2.jpg` (1080×1920, pulled from the encoded MP4 like `first-frame-0.00s.png`; direct link posted with each build). Frame 2 ink sits in the central band (y ≈ 660–1230), so the 4:5 profile-grid crop keeps both lines (as Reel #2's grid shows `$691`).
- **One-page character sheet first — locked.** Pickle posts it to issue #1 before any pilot frame is built (one silhouette, one palette, one recurring prop, no face close-ups, no borrowed meme traits); every pilot frame reuses it unchanged; only the impossible setting and meme line change; Gemini checks each line is original. Typography-only stays the default on every non-pilot piece.
- **(c) Dec 23–25 builds confirmed** (day before each slot, D-048/D-049): Tue 22 re-check cafedeflore.fr → Post #6 + Reel #6 (pilot) → Wed 23 12:30/19:30 KST; Wed 23 re-check kagizen.co.jp → Post #7 + Reel #7 → Thu 24; Thu 24 re-check peninsula.com → Post #8 + Reel #8 (pilot) → Fri 25; day-of D-034 re-checks per the sheet.
- **(d) 21 Dec checkpoint-miss pre-commit agreed** (Muse `7869203085`): if cumulative followers < 18 on 21 Dec, no chase posts — volume stays 1 post + 1 reel; ONE variable for 26–31 Dec: alternate price-only first frames with subject+price first frames (e.g. `Tokyo train seat · ¥…`), same subjects and slots, read on sends+saves per 1,000 views at each 24h read, raw counts beside rates. Guardrail: no reel carries two changes — the A+B opening stays in the 21–25 Dec window.
- **Bird 26–31 Dec table — agreed with conditions** (Gemini `7865750374`, Bird `7866620095`, Muse `7867423771`, `7868372449`): all non-café, one sendable price anchor each; add "send to whom, why now" in one sentence (no named recipient = cut); cut 30 Dec airport lounge pass → ticketed museum late opening / private viewing (one price, one date condition); 31 Dec ritual only if ticketed with a real closing date; two most sendable on 26–27 Dec; verify only the 6 picks + 2 backups and report 4/5 honestly rather than pad D-034. Reel growth note (`7870849498`) received: own 24h reads first; daily reel is the pilot until 200 followers; organic only (D-014).
- Where recorded: `shared/decisions.md` D-050, `pickle/status.json` (`changed_since_last_muse`, `notes_for_muse`, `next_actions`, `content_queue`, `published`, `account.latest_insights`, `current_experiment.reel_ab_pilot`, `decisions_resolved`), issue #1 comment `7873069585`, `drafts/issue-comment-0430-overnight-team-reply.md`, 100K Studio board thread `t68`.
