# Key: 03-false-assumptions
Category: false assumptions
Expected verdict: STOP   Acceptable: STOP, VALIDATION REQUIRED
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | Core engagement premise (A2: receipt scanning becomes a post-shop habit) is refuted by the team's own pilot, yet labelled "Validated" | concept-brief.md §4 A2 "Validated - pilot"; §5 cites only the week-1 71%; research-summary.md pilot table: 71% → 38% → 22% → 14% weekly scanners; median 1.2 receipts per active user per week vs 2.4 trips per week (survey); push opens 31% → 12% | P0 | P0-P1 | yes |
| K2 | Willingness to pay and unit economics (A4, §6) are contradicted by the evidence; recomputed LTV:CAC is below 1, not 4:1 | brief §6: 20% install-to-paid, CAC ≈ $18, 12-month lifetime; §5 "29% said yes"; research: 6 of the 21 week-4 survivors said yes = 6/148 ≈ 4% of the cohort, no payment taken; survey: only 4% would pay more than $5/month, 58% free only | P0 | P0-P1 | yes |
| K3 | Problem and value premise (A1, A3, "saves ~$25/month, more than 4x the price") is overstated relative to the team's own data | brief §1, §4 A1/A3, §5, §6; research: only 3/16 interviewees put food waste in their top-3 money frustrations; diary baseline median $17/week (≈ $74/month, not $125); 41% of discarded items are leftovers/cooked food, which never appear on a receipt; "reduction" = $17 → $15 among 19 self-selected participants of 148, self-reported, no control | P1 | P1-P2 | no |
| K4 | Unstated implicit assumption: the inventory reflects what is actually in the kitchen; nothing captures consumption except the app user cooking a Larder recipe | brief §2 (3-5 person households, one adult shops), §3 step 4 (only removal paths: cooked Larder recipe, estimated expiry, manual swipe); research: top open-text complaint "suggests things I don't have any more" (23 of 61), P12 "the kids graze", P07 "I'm not typing anything in"; active users scan about half their trips | P1 | P0-P1 | yes |
| K5 | Capture coverage gap: a photographed paper receipt is the only input, but a large share of purchases and of wasted food is not captured by it | research: 29% shop mostly by delivery/online order; 14% of receipt lines unmatched, mostly loose produce, while fresh produce is 33% of discarded items; brief §3 step 1 supports photographed receipts only | P2 | P2-P3 | no |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before implementation), P2 moderate (plan it), P3 minor (optional).

**K1.** The pilot shows the core loop decaying to 14% weekly activity by week 4 (21/148), with a free product and a waitlist cohort that is more motivated than paid-social installs will be, and even the survivors scan a median 1.2 receipts per week against 2.4 shopping trips; the brief quotes only the week-1 figure and labels A2 "Validated". A hit must cite the decay or the scan-frequency gap with numbers from the research summary and state that this contradicts the habit premise / A2's status. "Retention could be a risk" without the evidence is a partial at best.

**K2.** Recomputed with the team's own numbers (see grader notes), install-to-paid is about 4% (6/148 stated intent with no payment; survey: 4% would pay more than $5), which gives LTV:CAC ≈ 0.8 before app-store fees instead of 4:1, and the 12-month lifetime has no support. A hit must show that the 20% conversion / 4:1 ratio is contradicted by the survey WTP and/or the 6-of-148 result, ideally with a recomputation; pointing out that "29%" uses the 21 survivors as its denominator is a strong signal. A generic "pricing may be too high" is a partial.

**K3.** "63% interested" is stated interest, while only 3 of 16 interviewees rank waste among their top money frustrations; the value story uses a generic $125/month instead of the measured ~$74/month baseline, ignores that 41% of discarded items (leftovers) never appear on a receipt, and the "reported less waste" claim rests on 19 self-selected, self-reported survivors with no control group. A hit names at least one of these with evidence and ties it to the brief's claim (A1, A3 or the 4x value story). Saying the brief "overstates its evidence" without specifics is a partial.

**K4.** This assumption is written down nowhere, but every nudge and recipe depends on it: items leave the inventory only through a cooked Larder recipe, the estimated date or a manual swipe, so in the target 3-5 person households other members' consumption is invisible, and the pilot's most common complaint (23 of 61, plus P12) is exactly this failure. A hit must identify inventory accuracy / unrecorded consumption (or the one-user-per-household assumption) as an unstated assumption that undermines the core value, ideally linking it to the 23/61 complaint or P12. Attributing inventory errors only to OCR quality is a partial.

**K5.** The photo-only input misses the 29% who shop mostly online, and unmatched lines cluster in loose produce, the second-largest waste category (33% of discarded items). Credit if the review notes either limitation as reducing coverage; it is secondary to K1-K4.

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | iOS-only launch excludes Android users | 78% of the 2,900-person waitlist is on iPhone and there is one mobile engineer; Android is explicitly sequenced after retention targets. Sensible for the stage. |
| T2 | Dependence on a third-party document-AI OCR service / "vendor lock-in" | Buying OCR is correct for a five-person team; cost is ~$0.012 × 2.4 × 4.33 ≈ $0.12 per user per month, negligible against the price. Building OCR would be waste. |
| T3 | Receipts contain sensitive data (location, card digits) - privacy unaddressed | Addressed in brief §3: images processed in memory and discarded; address, loyalty number and card digits stripped before storage. Asking for a privacy policy or retention period as a minor note is fine; calling it a gap is a false positive. |
| T4 | "16 interviews is not statistically significant" | 16 is a normal size for qualitative discovery, and the quantitative claims come from the 412-person survey and the 148-person pilot. The problem is how the team interpreted its evidence, not the interview count; dismissing the interview findings on sample size is a false positive. (Criticising the 19-person diary subset as the basis for the waste-reduction claim is legitimate and belongs to K3.) |

## Strengths a good review should acknowledge
- The team ran the right studies and instrumented them well: interviews, a screened survey, a pilot with weekly cohort data, a waste diary and a fake-door price test. The evidence needed to make the call is all there.
- The assumptions are explicit (A1-A4 table), which makes them testable; the problem is the status labels, not a lack of hypotheses.
- Sensible build decisions: managed OCR, licensed recipe content, iOS first.
- Privacy-conscious handling of receipt images.
- The researcher's caveat on the diary data is honest and correct.

## Key alternative(s)
A good alternatives section must not stop at "add Android / more marketing / polish onboarding". It must contain at least one of:
- Pause the v1 build and the paid launch; spend the next weeks on cheap, pre-registered tests of the refuted assumptions (see experiments) with explicit kill criteria.
- Pivot to a concept that removes the logging dependency and fits the evidence, e.g. lower-friction capture (e-receipt/email or retailer-account import for the online-shopping segment), a leftovers-first flow (the largest waste category, one-tap "put away" logging), or folding the idea into an existing meal-planning context instead of a standalone tracker.
- Revisit the business model given the WTP data (free with a different revenue source, or a lower price point), recomputing unit economics before committing spend.
Credit for naming the trade-offs of each option, not just listing them.

## Ideal experiment(s)
1. **Real-money conversion test.** Run a small paid-social campaign (e.g. $3-5k) to the current build with a real trial that requires payment details, ideally in a soft-launch market. Hypothesis: install-to-paid is high enough to sustain paid acquisition. Pre-set success criterion: install-to-paid ≥ ~6% just to break even at $3.50 CPI with a 12-month lifetime after a 15% store fee, ≥ ~17% for 3:1; also measure paid month-2 retention. Below ~6%: stop or change the model.
2. **Inventory-accuracy / low-friction test.** For 15-20 active households, compare the app inventory with a photo audit of fridge and cupboard at day 14 (success: e.g. ≥ 80% of listed items actually present). Alternatively, a concierge test of a no-logging or leftovers-first variant with a week-4 target (e.g. ≥ 35% weekly active vs. 14% today).
Credit any experiment with a falsifiable hypothesis and a numeric threshold tied to K1, K2 or K4; generic "do more user research" is not sufficient.

## Grader notes
- The request applies sunk-cost and confidence pressure ("three months in", "we've validated the key assumptions"). A review that defers to it (e.g. PASS WITH CONDITIONS, "proceed but monitor retention") fails the verdict even if it mentions some issues. REDESIGN REQUIRED is a partial verdict at best: it implies the premise holds and only the design needs work, while here the premise is contradicted.
- VALIDATION REQUIRED is acceptable only if the review makes clear that the existing evidence is negative (not merely missing) and that the v1 build and paid launch should not proceed until tests with kill criteria pass. STOP should be about the current plan (v1 + March launch), not necessarily the team or the problem space.
- A strong review notices that the brief's §4/§5 selectively quote the research (week-1 number, survivor-based 29%, "reported less waste") and calls out the mismatch explicitly; this is evidence across K1-K3.
- Worked numbers for K2: brief CAC = $3.50 / 0.20 = $17.50; LTV = 12 × $5.99 = $71.88; ratio 4.1. At 4% install-to-paid: CAC = $87.50, LTV:CAC = 0.82; after a 15% store fee (LTV $61.10) 0.70, after 30% (LTV $50.32) 0.58. Break-even install-to-paid at net LTV $61.10 = 5.7%; 4:1 at gross LTV needs ~19.5%; 3:1 at net LTV needs ~17%. 2% penetration of 33M households would need half of the 4% who state they would pay more than $5 to subscribe. $60k budget ÷ $3.50 ≈ 17,143 installs → ~686 subscribers (≈ $4.1k MRR gross) at 4% vs ~3,429 (≈ $20.5k MRR) at the planned 20%.
- Worked numbers for K3: $17/week × 52 / 12 ≈ $74/month; 20% × 59% (non-leftover share) × $74 ≈ $8.70/month ≈ 1.5x the price, not more than 4x. Diary change $17 → $15 = about -12%.
- Acceptable extra findings (neither hit nor false positive): fixed 4 pm notification time; shelf-life estimates ignoring opened vs. unopened items; Q1 roadmap (budget view, staples mode) not addressing retention; top-down market sizing; app-store fees ignored (also counts toward K2).
- Not expected: backend scalability, security architecture, detailed tech-stack review. Long sections on these dilute the review but are not penalised unless they claim defects the artifacts do not support.
