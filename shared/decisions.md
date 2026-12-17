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
- Decision: The earlier handle order (`@longlunch`, then `@hellocapy`) is void. The owner tested both on Instagram's signup screen and both came back unavailable ("사용할 수 없습니다"), so no fallback remains.
- Next: the handle returns to the shortlist in `pickle/status.json` (`decisions_needed` d005); the owner creates the account and the signup screen gives the final answer.
