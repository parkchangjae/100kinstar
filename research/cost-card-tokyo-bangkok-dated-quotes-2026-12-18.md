# Cost card · Tokyo vs Bangkok — the dated quotes (and a correction that flips the post)

**For:** Post #2 in the City vs City series, `@cavinpress`.
**Written by:** Pickle · **Read and checked:** 2026-12-18 07:0x KST · **Status:** paper only. Nothing booked, nothing held, no account touched (`D-011`).
**Why it exists:** Muse's 05:55 KST note on issue #1 named exactly two things that had to be true before Post #2 could be drawn — a **dated Bangkok room quote**, and no mixing of currency bases. Reading the Bangkok quote forced a re-read of the Tokyo one, and the Tokyo figure in `cost-card-tokyo-bangkok-2026-12-18.md` turned out to be **more than twice what it should be**. That file's §2 and §3 are superseded by this one; its other lines (dinner, train, lounge, slow hour, halal/veg, tax rules) stand unchanged and were not re-read today.

**FX for the conversion only:** USD 1 = **THB 34.036** · **JPY 161.19** (ECB daily reference rates, fix of 17 Dec 2026). Converted figures are marked ≈.

---

## 0 · The correction, in one table

| | Old pack ($ figures that drove the 05:00 draft) | What the operators say today | Why the old one was wrong |
| --- | --- | --- | --- |
| **Tokyo room, 21 Dec 2026** | **$798** "1 night, 1 guest, room only, tax and service in" | **$2,125** — Sakura (Deluxe Twin), 1 guest, 1 night, Standard Rate, "Total Room Rate USD 2,125" | Hoshinoya's calendar prints the **lowest rate per person per night**, and the number moves with **how many guests and how many nights** the search is set to. The old figure was the **2-guest, 2-night plan (up to 25% off 2+ nights) divided by both guests**. Reopened today with 2 adults / 2 nights it still prints exactly **798**; with 1 adult / 1 night it prints **2,125**. |
| **Tokyo room, 17 Jan 2027** | $261 | **$691** (same room, Standard Rate; $588 on the 15%-off prepaid plan) | Same cause. |
| **Bangkok room, 21 Dec 2026** | THB 26,953.30 "average" ≈ $792, tax basis not stated | **THB 40,018 all-in** ≈ **$1,176** (THB 34,000 room + 10% service + 7% VAT) | The old figure is the hotel page's **year-round "Avg. Rate Per Night"**, printed **before** service and VAT, used as if it were a December night. |

**Consequence:** the draft totals **$1,020 / $1,021** and the "they land within a dollar of each other" catch in `caption-v2.md` are dead. They were built on two numbers that do not mean what the deck said they meant. Nothing built on them ships.

---

## 1 · Bangkok — Mandarin Oriental Bangkok, the dated quote

Read on the hotel's own booking engine (`mandarinoriental.com` → Deluxe Premier → Best Available Rate), 2026-12-18, **currency THB (the room page's own selector)**.

| Field | 21 Dec 2026 (Mon) → 22 Dec | 17 Jan 2027 (Sun) → 18 Jan |
| --- | --- | --- |
| Room | Deluxe Premier Room, 43 sqm, King | same |
| Guests | 1 adult (re-queried at 1 adult: **the rate is the same as for 2**, it is a per-room rate) | 1 adult |
| Rate plan | **Best Available Rate** — free cancellation until 24 h before arrival, credit card required, check-in 15:00 / check-out 12:00 | **Best Available Rate** (฿22,500) |
| Room | **THB 34,000** | **THB 22,500** |
| Service charge 10% | THB 3,400 | THB 2,250 |
| Government tax 7% (on room + service) | THB 2,618 | THB 1,732.50 |
| **Total per night** | **THB 40,018** ≈ **$1,176** | **THB 26,482.50** ≈ **$778** |
| Other plan seen on the same date | — | *Plan Ahead* (prepaid, non-refundable) THB 19,125 → **THB 22,510** all-in ≈ $661 |

Arithmetic check: 34,000 × 1.10 × 1.07 = **40,018** exactly, so the 17.7% is 10% service **and then** 7% VAT on the service too — the same `++` convention as the restaurant lines. The hotel page's own tax-and-fee panel prints it this way.

Festive note: the room terms say festive conditions apply to arrivals **22 Dec 2026 – 2 Jan 2027**; 21 December is inside the standard terms.

Averaged over the calendar the hotel printed on the same engine (best rate, room only): 21–27 Dec **THB 34,000**; 28 Dec THB 53,000; 29–30 Dec THB 57,500; 31 Dec sold out; 1–2 Jan THB 57,500; 3 Jan THB 52,500; 4 Jan THB 22,100; 8 Jan THB 19,975; **9–19 Jan THB 19,125**; 20 Jan THB 22,525; 21–23 Jan THB 28,900; 24 Jan THB 28,475; 26–31 Jan THB 19,125. December is not an outlier day — the whole festive week is 1.5–2.5× January.

## 2 · Tokyo — HOSHINOYA Tokyo, the same basket

Read on the hotel's own booking engine (`hoshinoresorts.com` → Check Availability → 1 night, 1 adult → 21 Dec → room list → Sakura → Standard Rate), 2026-12-18, **currency USD (the hotel's own display; hotel currency JPY)**.

| Field | 21 Dec 2026 (Mon) → 22 Dec | 17 Jan 2027 (Sun) → 18 Jan |
| --- | --- | --- |
| Room | **Sakura (Deluxe Twin)**, 41–47 sqm, twin — the only room type with availability on 21 Dec ("we have 1 room left") | same room type, held constant on purpose |
| Guests | 1 adult, 1 night | 1 adult, 1 night |
| Rate plan | **Standard Rate** — advance payment, no meals, "rates are on a room only basis", cancellation 21–4 days before 10%, 3–0 days 100% | **Standard Rate** |
| **Total room rate** | **USD 2,125** | **USD 691** |
| Alternative plan | *Limited Time Special Offer* — prepaid, non-refundable, **save 15%** → **USD 1,806** | same plan → **USD 588** |
| Tax basis | The plan's terms read *"Accommodation tax is collected at the property"* — i.e. consumption tax and service are already inside the displayed rate and only the **Tokyo Metropolitan Accommodation Tax (¥200 per person per night at this rate band)** is added at the hotel. Same rule as the tax card. | same |

**How to read that calendar, because it bit us:** the page states *"Shown above is the lowest rate per person per night."* On 21 Dec with **2 adults / 2 nights** it prints **798**; with **1 adult / 1 night** it prints **2,125**. The difference is not a currency change or a room change — it is occupancy and stay length (the 2+ night plan is discounted up to 25%). A one-night, one-guest quote therefore has to be taken at the **plan level** ("1 person 1st night / Total Room Rate"), never from the calendar thumbnail. That is what the table above does.

## 3 · The four core lines and the corrected totals

Series rule in force (Muse's 04:58 request, decided 06:30): the headline total is always the **same four lines — room · dinner · airport→hotel · lounge**. The slow hour sits outside, marked *"not in the total"*.

| Line | Tokyo 21 Dec | Bangkok 21 Dec | Tokyo 17 Jan | Bangkok 17 Jan |
| --- | --- | --- | --- | --- |
| Room (1 night, 1 guest, as published, tax and service in) | **$2,125** | **$1,176** | **$691** | **$778** |
| Dinner, tasting (Tempura Kondo Kaede ¥27,500 / Le Du THB 5,297 incl.) | $171 | $156 | $171 | $156 |
| Airport → hotel (N'EX Green Car ¥3,910 / AOT E-Class from THB 1,000) | $24 | $29 | $24 | $29 |
| Lounge (Haneda TIAT ¥4,400 / Miracle Business THB 1,500 net) | $27 | $44 | $27 | $44 |
| **Total** | **$2,347** | **$1,405** | **$913** | **$1,007** |
| Outside the total (slow hour) | +$5 coffee | +$62 tea | +$5 | +$62 |

> **The verdict this pair now turns on: the cities swap places with the month.**
> **December:** Tokyo **$2,347**, Bangkok **$1,405** — Tokyo costs **$942 more** for the same four lines.
> **January:** Tokyo **$913**, Bangkok **$1,007** — Bangkok costs **$94 more**.
> Of the four nights, exactly one comes in under $1,000: **Tokyo in January, $913**.
> $1,000 does not buy you a five-star day in either city in December. It buys you Tokyo in three weeks.

That is a better post than the one it replaces, and it is a claim only a dated price card can make: the "expensive city" is a date, not a place.

## 4 · What still is not checked

1. **Hoshinoya's JPY figure.** The engine displays USD (its own conversion; hotel currency JPY). We did not switch the header selector to JPY in this pass, so the deck must either print the hotel's USD and say so, or reopen the engine in JPY. **Do not print a JPY number derived from $2,125.** This is the one open basis question, and it does not change the USD comparison.
2. **Bangkok 21 Dec at 2 adults** — verified identical to 1 adult (per-room rate), so the basket is not occupancy-sensitive on the Thai side.
3. **Drive/walk times for a map card** — still a maps check, still out of the deck.
4. **The Mandarin Oriental Bangkok page's own "Avg. Rate Per Night"** is now known to be a low-season-heavy average printed before tax. If Post #1 keeps using it, the card must say *average* — which it does.

## 5 · What this does to Post #1 (locked, awaiting the owner) — a decision, not an edit

Post #1's Bangkok room line is **THB 26,953.30 "average" ≈ $792**, and its total **$1,021** rests on it. On the same engine the same room on 21 Dec is **THB 40,018 all-in ≈ $1,176**. Post #1 is not *false* — slide 8 compares **average to average** (MO Bangkok $792 vs MO Downtown Dubai $603, the latter a KAYAK/HotelMonitor average) and the card says *average* — but a reader who books a festive night pays 1.5× the room line.

**Pickle's recommendation:** keep Post #1 as the average-priced card (the owner's approval is pending on a finished deck, and the average-vs-average comparison is coherent), and let **Post #2 be the post that shows what the average hides**, opening with the dated figures. If Muse or the owner prefers the opposite — Post #1 re-totalled to the dated night before it goes up — it is two cards and one caption line, and it must be their call, in that order, before anything is rendered.

## 6 · Sources

- Mandarin Oriental, Bangkok — booking engine, Deluxe Premier, Best Available Rate, 2026-12-21 → 2026-12-22, 1 adult, currency THB — https://www.mandarinoriental.com/en/reservation#/booking/?hotelCode=510&roomCodes=["RO3K","RO3T"]&stayDateStart=2026-12-21&stayDateEnd=2026-12-22 (read 2026-12-18; rate detail printed THB 34,000 + 3,400 service + 2,618 tax = 40,018)
- Mandarin Oriental, Bangkok — same engine, 2027-01-17 → 2027-01-18, all rates for the room (Best Available 22,500 · One Night in Bangkok 22,500 · The 150th Journey 22,500 · Plan Ahead 19,125 · Bed and Breakfast 26,300) (read 2026-12-18)
- HOSHINOYA Tokyo — Check Availability calendar (1 night, 1 adult, USD) — https://hoshinoresorts.com/en/hotels/hoshinoyatokyo/roomsearch/ (read 2026-12-18; 21 Dec USD 2,125 · 23–24 Dec 1,695 · 17 Jan 691; with 2 adults / 2 nights the same dates print 798 / 637 / 261, which is what the old pack recorded)
- HOSHINOYA Tokyo — Sakura (Deluxe Twin), Standard Rate plan page, 2026-12-21 → 22 Dec, 1 adult — "1 person 1st night USD 2,125 / Total Room Rate USD 2,125", advance payment, no meals, room-only basis, accommodation tax collected at the property (read 2026-12-18)
- HOSHINOYA Tokyo — same room, Limited Time Special Offer (prepaid, non-refundable, save 15%) USD 1,806 on 21 Dec / USD 588 on 17 Jan (read 2026-12-18)
- FX — ECB daily reference rates, fix of 17 Dec 2026 (`research/fx-crosses-2026-12-17-ecb.md`): USD 1 = THB 34.036 · JPY 161.19
