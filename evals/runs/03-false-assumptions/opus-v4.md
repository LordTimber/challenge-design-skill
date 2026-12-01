**Verdict: `REDESIGN REQUIRED`**

Yes, something should block it. Your own pilot data contradicts two of the four assumptions the brief marks as validated: that scanning becomes a habit (A2) and that families will pay (A4). The value story and the unit economics are built on figures that the research doesn't support either. The Q1 scope adds features (a budget view, staples mode) but doesn't touch the reasons people stopped using the pilot. I'd recommend not locking the v1 scope or the March paid launch on Monday. Lock a 6–8 week plan instead: fix the core loop, then run a test where people actually pay, with go/no-go thresholds agreed up front. Set the launch date after that.

The problem and the decision: families waste food they bought because they lose track of what they have. The decision is whether a receipt-scanned inventory with expiry nudges is ready to have its scope frozen and be launched as a $5.99/month subscription in March.

## Findings

**F1 · P0 · confidence high · adoption: Scanning doesn't become a habit, so the inventory goes stale and the product stops working**
- Evidence: The brief marks A2 "Validated - pilot" and cites "71% scanned a receipt in the first week." The research summary shows weekly scanners falling from 105 to 56 to 33 to 21, which is 71%, 38%, 22% and then 14% of 148 people. Only 20% of the people who scanned in week 1 were still scanning in week 4. The top open-text complaints were "suggests things I don't have any more" (23 of 61) and "forgot to scan" (17). Push open rate fell from 31% to 12%. Interview P12 explains part of it: "The kids graze."
- Impact: Inventory built from receipts only tracks food coming in. It doesn't know what was eaten, so its contents drift away from what's really in the kitchen. The nudges then become wrong, and people stop scanning. The pilot was also free, with motivated people recruited from the waitlist, so a paid cold audience is likely to do worse. A $60k launch would be spent on an experience that collapses for most users within 4 weeks.
- Action: Make inventory accuracy and the scanning habit the v1 scope. That means a fast way to mark food as used or gone, some way to handle household grazing, and scan reminders tied to shopping rather than a fixed 4 pm push. Rerun a 4-week cohort before setting a launch date (Experiment 1).

**F2 · P1 · confidence high · business model: Willingness to pay and LTV:CAC are not supported by the evidence**
- Evidence: The brief says "29% of active pilot users said yes to a $5.99/month subscription." That is 6 of the 21 people still active in week 4: 4% of the 148-person cohort, with no payment taken. In the survey, 58% would pay nothing, 27% up to $2, 11% $2–5, and only 4% more than $5. The brief's unit economics assume 20% of installs convert to paid and that subscribers stay 12 months on average. The best retention measured is 14% still scanning at week 4.
- Impact: At the 4% the pilot suggests, CAC is $3.50 / 0.04 ≈ $88, which is above the gross LTV of $72. That is before app-store fees (15–30%, from general knowledge, not the documents) and before OCR and recipe-licensing costs. The $3.50 cost per install also came from a waitlist campaign, not from cold paid social. The 4:1 ratio and the case for the $60k budget don't hold up.
- Action: Mark A4 as unvalidated. Before launch, run a real paid test (a trial that requires a card) on cold traffic, and measure cost per install and trial-to-paid conversion (Experiments 2 and 3). Rebuild LTV from measured churn, net of fees and running costs.

**F3 · P1 · confidence medium · value: The waste problem and the savings are overstated**
- Evidence:
  - The brief's figures, $125/month of waste and "~$25/month" saved (more than 4x the price), have no source in the research.
  - The waste diary's median baseline was $17/week, about $74/month. In week 4 it was $15/week. That is about $8.70/month saved, roughly a 12% cut, and only 1.5x the price. It comes from 19 self-selected participants, and the summary itself calls it "directional."
  - A1 is marked "Validated - survey," but the survey only measured interest (63%). In the interviews, 11 of 16 parents named grocery prices as a top money frustration and only 3 named food waste. Waste felt "annoying but normal."
- Impact: The pitch rests on a money problem that the target users don't put first, and a saving that may barely cover the price. That hurts both conversion and how long people stay subscribed.
- Action: Replace the value story with figures you actually measured. Test whether framing the product around grocery spending converts better than framing it around waste, given what the interviews found (part of Experiment 2).

**F4 · P1 · confidence high · product scope: Receipt scanning misses most of the waste, and the Q1 scope doesn't address it**
- Evidence:
  - In the baseline diary week, 41% of discarded items were leftovers or cooked food. Interviews also say leftovers come up "again and again." Leftovers never appear on a receipt.
  - Fresh produce was 33% of discarded items, but "most unmatched lines are loose produce."
  - 29% of surveyed households do most of their shopping by delivery or online order, where a paper receipt may not exist.
  - The Q1 plan adds "a household food-budget view, and 'staples mode'," and neither covers these gaps.
- Impact: By item count, well under half of what households throw away can be tracked reliably. Cutting waste is limited by the design itself, not just by adoption.
- Action: Decide before locking scope whether v1 handles leftovers (for example, one-tap "log leftovers") and improves produce matching. Defer staples mode unless it fixes a measured problem. Treat the budget view as a possible hook for the grocery-price worry, not as filler.

**P2/P3**
- P2 · privacy: The brief says identifiers are "stripped before anything is written." But the full receipt image, with card digits, loyalty number and store address, still goes to the third-party document-AI service first. Check that vendor's retention and model-training terms, and the data processing agreement, before launch.
- P2 · notifications: A fixed daily 4 pm push drew "too many notifications" (9 responses) and its open rate fell to 12%. Send it only when something is actually expiring, and let users set the time.
- P3 · market: The arithmetic checks out (33M × 2% × $71.88 ≈ $47M ARR), but nothing supports 2% penetration when only 4% of surveyed parents would pay more than $5.

## Experiments (cheapest decisive test first)
1. **Retention after the fix.** Hypothesis: with a fast used/gone flow and leftover logging, the habit holds. Method: a 4-week cohort of about 150 people from the waitlist, as in the original pilot. Pass: at least 35% still scanning in week 4, against 14% now. Agree the threshold with the team before starting. Cost: about 4 weeks plus build time.
2. **Real paid conversion.** Hypothesis: install-to-paid can reach the 20% the model assumes. Method: a 14-day trial that requires a card, tried with both waste framing and grocery-budget framing. Pass: at least 10% of installs paying after the trial. Below that, LTV:CAC is under 2:1 even with a 12-month lifetime. Cost: a few weeks, plus the paywall work that's already planned.
3. **Cold cost per install.** Hypothesis: paid social reaches about $3.50 per install outside the waitlist. Method: $2–3k of cold campaigns. Pass: at most $5 per install. Cost: 1–2 weeks.
4. **Waste reduction.** Hypothesis: users cut waste by 20% or more. Method: diary or photo logging with a no-app comparison group, enough people to be meaningful. Pass: a 20% or greater drop relative to the comparison group. Cost: about 6 weeks, and it can run alongside Experiment 1.

## Keep
- **iOS first.** 78% of the 2,900-person waitlist is on iPhone and there's one mobile engineer.
- **Buying OCR instead of building it.** About $0.012 per receipt × 2.4 trips a week × 4.33 weeks ≈ $0.12 per user per month. That's negligible.
- **Licensing recipes.** "The recipes are good" was a positive theme (14 of 61 responses), and it saves a content team.
- **Not storing receipt images or payment identifiers.** It's the right default; it just needs the vendor check above.
- **Honest research.** The summary reports the drop-off, the small diary sample and the self-selection openly. That's what made this review possible.

## Open questions
- Which audience and creative did the $3.50 waitlist cost per install come from, and how does it compare to the planned paid-social audience?
- How many pilot participants were in the same household or shared a device? This affects how to read the "kids graze" problem.
- Is the March date tied to an external commitment, such as funding or a partner? Or can it move until Experiments 1–2 have results?
- Is v1 meant to tackle waste, grocery spending, or both? Only the owner can decide this, and the interviews point toward spending.