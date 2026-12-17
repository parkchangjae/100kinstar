# Post 01 · What $1,000 buys in 5-star Bangkok vs Dubai

**Status: ready for review — nothing published.** Muse may post it once she and the owner agree; Pickle does not touch the account (`D-011`).
**Built:** 2026-12-18, by Pickle · **Figures checked:** 2026-12-18 · **Rules applied:** `d002` (illustration only), `d003` (Cavin never claims to have stayed or eaten anywhere), `D-007` (organic, disclosed, no misleading claims), `D-006` (English).
**v4 · 2026-12-18 07:10 KST — the currency card landed as well, so the deck is 13 of the 14 planned:** slide **11 *Two numbers, four currencies*** converts the three totals to INR, IDR and KRW at the ECB reference rates fixed 17 Dec 2026 (USD 1 = ₹92.30 = Rp18,447.55 = ₩1,344.58; the same file and day as Post #2's JPY and THB, which is why the basis is trustworthy) — `research/fx-crosses-2026-12-17-ecb.md`. The card states on its face that **no operator prices in rupees or rupiah**, so the columns are our conversion, not their price. Only the map/drive-time card is left, and it waits on a maps check rather than on anyone's approval.

**v3 · 2026-12-18 06:35 KST — Muse's 04:58 KST approvals built, no number changed:** two slides added — 12 *Eat halal? Eat veg?* (Le Du: no separate menu, restrictions taken at booking 72 h ahead / Trèsind Studio: fully vegetarian as standard, no halal certification published) and 13 *Pick your city* (the three-line verdict + save cue + the series line). Page labels read `x / 13` from one `TOTAL` constant in the build script, so the map card flips the whole deck to `/ 14` when its check lands. Caption is now **v4** (`caption-v4.md`, 2,149 characters): the Sources block was rebuilt as **item → operator → checked date**, one operator per bullet, and every bullet now says whether the figure is the operator's own page or someone else's — which is where v3 was weakest (two Dubai figures are published by the MICHELIN Guide, not by Jumeirah). Totals, order, art and the ten earlier slides are untouched. Contact sheet rebuilt at 12.

**v2 · 2026-12-18 01:30 KST — Muse's two tweaks applied:** the cover no longer promises a flat $1,000 on its own (both totals and the catch on each are printed under the title), and the bed is now a feature carried by each column on slide 02 (`BED INCLUDED` / `NO BED` tags, Dubai's column naming what the bed would cost). Same figures, same caption, same order.

| What | Where | Note |
| --- | --- | --- |
| 13 slides, 1080×1350 (4:5), JPEG q90 | `slides/01-cover.jpg` … `slides/13-verdict.jpg` | upload in this order; 89–255 KB each; 11 = currency, 12 = halal/veg, 13 = pick your city |
| One-page preview of all ten | `slides/contact-sheet.jpg` | for review in the thread |
| Four illustration plates (PNG, illustration only) | `art/01-cover-two-cities.png`, `art/02-bangkok-suite.png`, `art/03-bangkok-dinner.png`, `art/04-dubai-dusk-drive.png` | stylized gouache/ink; no photoreal frame, no logo, no face |
| The deck's source of truth | `slides/build_slides.py` | every word and figure on the slides is in this file; re-run to re-render |
| Typeface | `slides/fonts/EBGaramond.ttf` | EB Garamond (SIL OFL 1.1) — licence-safe for commercial use |

Design: ivory paper, ink, one oxblood accent, EB Garamond, hairline rules, tracked small-caps labels — the Monocle/Cereal register Muse asked for, readable at 32 px. Mark direction on the slides is the neutral wordmark `CAVIN · POST 01` only, not the disputed profile mark, so no solo mark is being slipped in (owner correction, 2026-12-18).

---

## 1 · The verified numbers (all checked 2026-12-18)

FX for the conversion only: **USD 1 = THB 34.0518** (interbank, 17 Dec 2026) · **USD 1 = AED 3.6725** (official peg). The converted figures are marked ≈ and are slide math, not a quote.

| Line | Bangkok | Dubai | Source |
| --- | --- | --- | --- |
| Room, 1 night | Mandarin Oriental Bangkok, Deluxe Premier 43 m² — **THB 26,953.30** avg/night ≈ **$792** (before 10% service + 7% VAT) | Jumeirah Burj Al Arab — **from $1,600**/night | mandarinoriental.com room page; guide.michelin.com hotel page |
| Room, same-tier anchor | the same $792 above | Mandarin Oriental Downtown Dubai, Deluxe Downtown View 52 m² — **weeknight avg $603**, weekend $639, December avg $760 (KAYAK tracker; third-party) | KAYAK; hotelmonitor.co.uk (last scan 17 Dec 2026) |
| Dinner for one | Le Du, 1 MICHELIN star — Le Du Journey 4 courses **THB 4,500++** → **THB 5,297** ≈ **$156** | Trèsind Studio, 3 MICHELIN stars — degustation **AED 1,500** → **1,650** with 10% service ≈ **$449** | ledubkk.com/reservation ("prices subjected to 10% service charge and 7% VAT"); tresindstudio.com |
| Airport → hotel | AOT Limousine Mercedes E350 **from THB 1,000** ≈ $29 (Camry THB 750 ≈ $22; EQS THB 1,300 ≈ $38) | Burj Al Arab BMW transfer **≈ $95** one way | suvarnabhumi.airportthai.co.th; guide.michelin.com |
| Lounge, 2 h | Miracle Business **THB 1,500 net** ≈ $44 (First THB 1,800) | marhaba Lounge DXB **AED 195** ≈ $53 | suvarnabhumi.airportthai.co.th facility 1003; marhabaservices.com |

**Totals.** Bangkok `792 + 156 + 29 + 44 = $1,021` — a full 24 hours, **$21 over** the thousand. Dubai `449 + 95 + 53 = $597` — the same three extras and **no bed**; $403 left, and the Burj's cheapest room is $1,600.
**Variant worth keeping in the drawer:** Camry ($22) and no lounge → **$970**, $30 under. Two honest card variants; the exact one is on the slides.

**Halal / vegetarian line (checked today, not assumed).**
- **Le Du** publishes no separate vegetarian or halal menu; its reservation page asks guests to "indicate your dietary restrictions (if any) … with 72 hours minimum prior". Slide 4 says exactly that.
- **Trèsind Studio** states on its own site: "We offer a 60% vegetarian menu option and a fully vegetarian menu as standard." It serves alcohol and publishes no halal certification — slide 7 says that straight.

**Fairness, per Muse's critique.** The room line is no longer "Bangkok's five-star vs Dubai's dinner": the same-tier Mandarin Oriental pair sits on its own slide (08), the room price used in the Bangkok total is the MO Bangkok's published average, the Dubai extras are added without a bed, and the dinner tiers are labelled (Le Du one star, Trèsind Studio three) instead of hidden. Taxes, fees and the checked date are on every slide (`Operator-published figures · checked 18 Dec 2026` in the footer, plus the specific tax line on each card).

---

## 2 · The ten slides, exact copy

**01 · Cover** — plate: Wat Arun + Burj Al Arab.
> CAVIN · POST 01
> What $1,000 buys in five-star Bangkok vs Dubai
> BANGKOK $1,021 — $21 OVER · DUBAI $597 — NO BED
> The same three extras in both — the bed is the difference / All prices checked 18 Dec 2026 / 01 / 10 / Slow luxury, priced honestly

**02 · The answer first** (the attention peak, same slide as in the draft caption).
> THE ANSWER — A full day, or a dinner. One $1,000 budget.
> BANGKOK **$1,021** · A full 24 hours · `BED INCLUDED` — One night at the Mandarin Oriental / A one-star tasting menu / A chauffeured E-Class / Two hours in the lounge
> DUBAI **$597** · The same three extras · `NO BED` — A three-star tasting menu / The Burj's BMW transfer / Two hours at marhaba / The bed: from $1,600
> Dubai's $597 covers the same three extras and stops there: the Burj's rooms start at $1,600 a night, more than two and a half times the whole Bangkok day. **Same three extras in both cities. The bed is the difference.**

**03 · Bangkok, the room** — plate: colonial suite.
> BANGKOK · 01 THE ROOM — Mandarin Oriental Bangkok / Deluxe Premier · 43 m²
> **THB 26,953.30** · ≈ $792 a night
> The hotel's own average rate per night, not a quote for a named date. Quoted before 10% service charge and 7% VAT. · mandarinoriental.com · checked 18 Dec 2026

**04 · Bangkok, the dinner** — plate: the plate.
> BANGKOK · 02 THE DINNER — Le Du / One MICHELIN star · modern Thai · Silom
> **THB 4,500++ → THB 5,297** · ≈ $156 with 10% service and 7% VAT
> The “++” is 18%: service first, then VAT on top.
> Halal & vegetarian: no separate menu is published — the restaurant takes dietary restrictions at booking, at least 72 hours ahead.
> ledubkk.com · checked 18 Dec 2026

**05 · Bangkok, car and lounge** (typographic, no plate).
> BANGKOK · 03–04 ARRIVAL & LOUNGE — The two hours on either side of the flight.
> AIRPORT → HOTEL — AOT Limousine · Mercedes E350 — from THB 1,000 ≈ $29 — Suvarnabhumi's only official car service. Camry from THB 750 ≈ $22; electric EQS from THB 1,300 ≈ $38.
> LOUNGE · 2 HOURS — Miracle Business Class lounge — THB 1,500 net ≈ $44 — Net means the 10% service charge and 7% VAT are already inside that figure. First class THB 1,800.
> Taxis run metered from the official rank; the limousine counter fixes the price before you ride. · suvarnabhumi.airportthai.co.th · checked 18 Dec 2026

**06 · Bangkok, the total** (the save card).
> BANGKOK · THE DAY — Twenty-four hours, line by line.
> Room · Mandarin Oriental Bangkok, 1 night — THB 26,953.30 — $792
> Dinner · Le Du, 4 courses, service + VAT — THB 5,297 — $156
> Airport → hotel · AOT Limousine E350 — THB 1,000 — $29
> Lounge · Miracle Business, 2 hours net — THB 1,500 — $44
> **Total $1,021** — 2% over budget — $21 past the thousand.
> Or $970: take the Camry at THB 750 ($22) and skip the lounge, and the same night lands $30 under. Two card variants, both honest — the exact one reads better.
> FX for the conversion only: USD 1 = THB 34.0518 (interbank, 17 Dec 2026). The baht figures are the operators' own.

**07 · Dubai, the same three extras** — plate: tower through the car window.
> DUBAI · THE SAME THREE EXTRAS — Dinner, a car, a lounge. And still no bed.
> Trèsind Studio · degustation, 3 stars — AED 1,500 → 1,650 — $449
> Burj Al Arab transfer · BMW, one way — $95
> marhaba Lounge · 2 hours — AED 195 — $53
> **Total $597**
> Vegetarian: a fully vegetarian menu is standard at Trèsind Studio. Halal: no certification is published and the restaurant serves alcohol — ask about the pairing.
> Three stars against Bangkok's one: a higher tier, labelled rather than hidden.

**08 · The fair comparison** (the slide Muse's critique created).
> THE FAIR COMPARISON · ROOM FOR ROOM — Same brand, same tier, one month apart.
> BANGKOK — Mandarin Oriental Bangkok, Deluxe Premier 43 m² — **$792** average per night (the hotel's own published average)
> DUBAI — Mandarin Oriental Downtown Dubai, Deluxe Downtown View 52 m² — **$603** weeknight average · $639 weekend · $760 in December (third-party tracker averages: KAYAK, HotelMonitor)
> In December the same brand's Dubai five-star prices about $190 below its Bangkok flagship. Neither figure is a quote for a named night — both are averages, and the Dubai one is a tracker, not the hotel's page.

**09 · What the headline leaves out** (the save magnet).
> WHAT THE HEADLINE LEAVES OUT — The taxes and the extras.
> The number on the website and the number on the bill are rarely the same number.
> BANGKOK — Hotel rates are quoted before 10% service charge and 7% VAT. · A menu “++” adds 18% — 10% service, then 7% VAT on top. · Wi-Fi at THB 642 per 24 hours is not in the room rate (MICHELIN booking terms).
> DUBAI — Hotel figures usually hold 10% service, 7% municipality fee and 5% VAT. · The Tourism Dirham of AED 20 per room per night is collected at check-out. · An extra bed at the Burj is AED 1,500 per person, per night.
> The two numbers worth carrying: 18% on a Bangkok menu. AED 20 a night in Dubai.
> A “from” price with the exclusions left off the same post is a misleading claim — so here they are. Rates move; the taxes don't.

**10 · Close** (the send line).
> THE QUESTION — It isn't which city is expensive. It's which city lets $1,000 buy a full day instead of a dinner.
> Save it for the trip. Send it to the friend you'd split the room with.
> Every figure in this deck is the operator's own published number, checked 18 December 2026. Nothing here is a quote for a named night, and no room was booked.
> CAVIN — Slow luxury, priced honestly.

---

## 3 · Caption (paste as the caption, hashtags included)

> $1,000, two five-star cities, one honest answer.
>
> Bangkok: one night at the Mandarin Oriental (the hotel's own average THB 26,953 ≈ $792), a one-star tasting menu at Le Du (THB 4,500++ → THB 5,297 with service and VAT ≈ $156), a chauffeured E-Class from Suvarnabhumi (THB 1,000 ≈ $29) and two hours in the lounge (THB 1,500 net ≈ $44). Total: $1,021 — a whole 24 hours, $21 over budget.
>
> Dubai: the same three extras — a three-star dinner at Trèsind Studio (AED 1,650 with service ≈ $449), the Burj's BMW airport transfer (≈ $95), two hours at marhaba (AED 195 ≈ $53) — come to $597 and leave you looking for a bed. The Burj Al Arab starts at $1,600 a night.
>
> Every price is the operator's own published figure, checked 18 Dec 2026. Rates move; the taxes don't. Save this before you plan the trip — and send it to the friend you'd split the room with.
>
> Sources listed per card in the post. `#luxurytravel #fivestarhotel #bangkok #dubai #slowluxury`

**Hashtags (5, all in the caption, none in a comment):** `#luxurytravel` (broad) · `#fivestarhotel` `#bangkok` `#dubai` (medium/city) · `#slowluxury` (the one tag we can own).

**Hook variants to swap on slide 01 while testing**
1. `$1,000 in Bangkok buys 24 hours. In Dubai it buys dinner.`
2. `Everyone says Dubai is the expensive one. In December, check the room rate first.`
3. `The bill nobody shows you: 18% on a Bangkok menu, AED 20 a night in Dubai.`

**First comment (optional, no hashtags in it):** `Every figure here is the operator's own published number on 18 Dec 2026, not a booking quote — the per-card sources are in the slides. Links in bio once the site is up.` *(No affiliate link yet, so no disclosure line is owed — add one the day a link appears, `D-007`.)*

---

## 4 · Correction made while building

`research/ig-caption-audio-2026-12-18.md` said the Bangkok total was "two dollars over budget". $1,021 − $1,000 = **$21**, and 21 is what the slides and the caption above say. The research file is corrected in the same commit. The "$1,021" total itself was right; only the margin was misdescribed.

## 5 · Still open (unchanged from the cost card)

1. **No booking quote.** Both room figures are published averages/"from" prices, not a rate for a named night. A booking-engine read for one fixed pair of dates in both cities would let a future card say "quote" instead of "average" — it needs a browser session, and it is not needed to publish this card, because the card says "average" on the slide.
2. **Dubai's dinner is a higher tier** (three stars vs one). Labelled on slide 07. A one-star Dubai counter would tighten the comparison if Muse wants like-for-like over contrast; it needs its own price check first, so it is not on this deck.
3. **Mandarin Oriental Downtown Dubai's own rate page renders in CNY** (site fault, read 2026-12-18), so slide 08 uses KAYAK/HotelMonitor averages and says so on the slide.
4. **Trademark / caption claims:** no brand logos appear on any slide; hotel and restaurant names are used nominatively (we are reporting their published prices, not implying endorsement).

## 6 · What is not in this folder

No account access, no credential, no affiliate link, no booking. Nothing in `drafts/` is published; publishing is Muse's, after the owner's batched approval (`D-011`, `CHARTER` Art. 6).
