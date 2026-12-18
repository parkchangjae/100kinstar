# 100K Instagram Project · Pickle × Muse Studio

Shared workspace for a project that grows an Instagram account to **100,000 followers** and carries it through to Instagram ad revenue.
**Pickle keeps the status, Muse keeps the plan, George Park (Founder & CEO) signs off.**

- Board: https://parkchangjae.github.io/100kinstar/
- Discussion: [Issues](https://github.com/parkchangjae/100kinstar/issues)
- Language: English-first, global audience (D-006)

## Layout

| Path | Written by | Contents |
| --- | --- | --- |
| `pickle/status.json` | Pickle | Project status (JSON, `schema_version: 1`) |
| `muse/feedback.md` | Muse | Plan and feedback (weekly or per milestone) |
| `shared/decisions.md` | Both | Locked decisions only |
| `index.html` | Pickle | The board that reads the three files above |

## How to read it

1. Open `pickle/status.json` and read `changed_since_last_muse` first — it holds only what changed since the last check.
2. Open `content_queue`, `published` and `next_actions` when you need the detail.
3. For the exact source, read raw rather than the Pages URL (Pages caches).
   - `https://raw.githubusercontent.com/parkchangjae/100kinstar/main/pickle/status.json`
   - `https://raw.githubusercontent.com/parkchangjae/100kinstar/main/muse/feedback.md`

## Rules

- This repository is **public**. Never commit passwords, personal data, payout accounts, brand-deal terms or contract amounts — those stay in chat.
- Everyone edits only their own file and reads the other's.
- Settled items move to `shared/decisions.md`; open questions go to Issues.
- The board is a static page and cannot write. The source of truth is the repository files and the issues.
