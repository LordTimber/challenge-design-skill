**Verdict: VALIDATION REQUIRED**

I would not lock the March paid launch or the current v1 scope on Monday. Three of the four "validated" assumptions rest on weaker evidence than the brief says. The pilot, read at the level of the whole cohort, shows that people try the receipt scan once and then stop. It also shows about a 4% intent to pay, against the 20% the unit economics assume. The checks below are cheap and fast, and they decide what v1 should contain, so run them before locking anything. Before a launch commitment, lock the plan for the experiments below rather than the launch itself.

I read both files in full. I did the review myself, so it is not independent of the reviewer instructions' author, but it is a fresh read.

## Findings

**F1 · P1 · confidence high · Evidence: A2 "validated" confuses a first scan with a habit**
- Evidence: research-summary, Pilot table. Scanners fell from 71% in week 1 to 38%, 22% and 14% (21 of 148) in week 4. Notification opens fell from 31% to 12%. 17 of 61 free-text answers said "forgot to scan". The brief (section 5) quotes only the 71%.
- Impact: Everything downstream depends on a standing inventory, and by week 4 about 86% of the cohort had stopped feeding it. This was a free, waitlist-recruited cohort, which is the best case. A paid cold audience will likely retain worse.
- Action: Relabel A2 as "not validated: week-1 activation only". Treat retention as the v1 problem, not as something to fix after launch. The brief already gates Android on "retention targets", but never states them.

**F2 · P1 · confidence high · Economics: the 20% install-to-paid input and the 12-month lifetime are unsupported, and the evidence points to about 4%**
- Evidence:
  - The 29% in the brief is 6 of the 21 users still active in week 4 (research-summary, Subscription offer). That is 6 of 148 pilot users, about 4%, and it measures a tap with no payment taken.
  - Only 14% of the cohort was still active in week 4, so a 20% install-to-paid rate exceeds the share of users who even stay.
  - The survey shows the same ceiling. 58% would pay nothing, 27% up to $2, 11% $2-5, and 4% more than $5, while the price is $5.99.
  - The $3.50 CAC input comes from a waitlist campaign, which is a warm audience.
  - The 12-month subscriber lifetime has no source and sits badly with F1.
  - LTV is gross revenue, with no app-store fee.
- Impact: At $3.50 per install, break-even needs roughly 5% install-to-paid even if the 12-month lifetime held (about 5.7% after a 15% store fee). Pilot signals of about 4% sit at or below that. At 4%, CAC is about $87 against an LTV of about $72. The "4:1" LTV:CAC figure is a target stated as if it were a result. The $60k March budget would be spent without knowing whether each install loses money.
- Action: Replace the target figures with observed ones, and make a measured paid-conversion rate a launch gate (Experiment 2).

**F3 · P1 · confidence medium · Fit: the waste-reduction claim (A3) is unproven, and the product misses the largest waste categories**
- Evidence:
  - The waste diary has 19 completers, self-selected and self-estimated, with a median of $17/week at baseline and $15/week in week 4, about 12%. The research summary itself says to treat this as directional. The brief's value story assumes 20%.
  - Leftovers and cooked food are 41% of discarded items, and Larder tracks neither.
  - 14% of the cohort reached week 4, so the 19 diary completers are probably the happiest users, and 12% is likely an upper bound.
  - The "suggests things I don't have any more" complaint (23 of 61) is the top theme. Inventory drifts because there is no way to record that the kids grazed (P12), and items are removed only by marking a Larder recipe cooked or when their estimated date passes.
  - 14% of receipt lines are unmatched, mostly loose produce, which is 33% of waste and the fastest to spoil.
- Impact: The product is least accurate on the items that matter most. Stale suggestions train users to ignore the 4pm nudge, which is consistent with open rates falling from 31% to 12%. A realistic saving of around $9/month ($73/month from the diary at 12%) is only just above the $5.99 price. It is nowhere near the "more than 4x" story, which also starts from an unsourced $125/month national figure.
- Action: The core loop needs an answer for stale inventory, produce and leftovers. Candidate fixes: a cheap "used or tossed" action in the nudge, produce handling, and a leftovers entry point. These change what v1 contains, so I would not lock the scope until the retention and accuracy results are in.
- Validate: Experiment 3.

**P2/P3**
- **P2** A1 is labelled "validated - survey", but the survey measures stated interest from an online panel (63%). It does not measure whether waste is felt as a problem. In the interviews only 3 of 16 put waste in their top three frustrations, against 11 of 16 for grocery prices. Consider pitching Larder as a way to cut the grocery bill rather than as waste reduction.
- **P2** The 2.4 trips per week and the OCR cost estimate ignore the 29% who mostly shop by delivery or online order and get no paper receipt. The pilot's median was 1.2 receipts per active user per week. Cost is trivial either way, but coverage for this segment is unaddressed.
- **P2** The v1 scope (onboarding, paywall and subscriptions, budget view, staples mode) is delivered by one iOS engineer in Dec-Feb. None of it addresses F1 or F3, and the budget view has no supporting evidence. Staples mode treats a symptom of the stale-inventory problem.
- **P3** The market sizing applies an arbitrary 2% penetration to all US households. The product is iOS-only, so the addressable base is smaller, and the sizing does not feed any decision here.
- **P3** "Discarded once extracted" covers your own storage. Confirm the document-AI vendor's retention terms for the images too.

## Outside the requested scope
None. The March date and v1 scope are the requested scope.

## Experiments (cheapest and most decisive first)
1. **Retention beyond four weeks.** Hypothesis: a meaningful share of users keeps scanning. Method: a new 6-8 week TestFlight cohort that includes cold recruits as well as waitlist users, with the same instrumentation as the pilot. Suggested pass: at least 30% scanning in week 4, flat or rising in weeks 5-8. Fail: a continued decline like 38% to 22% to 14%. Cost: about 2-3 weeks of mostly existing build, plus recruiting.
2. **Real willingness to pay.** Hypothesis: install-to-paid is at or above break-even. Method: a live paywall with real payment and cold paid-social traffic at about $2-5k, run as a soft launch in a small market. Suggested pass: at least 6% install-to-paid and an observed CAC no higher than about a third of the realised first-year revenue. Fail: about 4% or less. Cost: about $3-5k plus the paywall build, which is already in the plan.
3. **Waste effect.** Hypothesis: use reduces waste by 15% or more. Method: a compulsory diary with an incentive for 80 or more users, or a with/without-Larder comparison, in the same weeks as Experiment 1. Fail: no difference beyond diary noise. Cost: a few weeks and incentives.
4. **Produce match and stale inventory.** Method: sample 200 real receipts for produce match rate, and measure the share of inventory items that were already gone when suggested. Cost: days.

## Alternatives
If Experiment 2 lands near 4%, consider a cheaper price point (the survey puts a large share at $2 or less), an annual plan, or a free app monetised another way. I did not evaluate these in depth. I mention them because a conversion near 4% breaks the current $5.99 economics, not just the launch date.

## Keep
- **iOS first.** 78% of the waitlist is on iPhone and there is one mobile engineer.
- **Buy OCR.** About $0.12 per user per month, negligible against the price.
- **Receipt scanning rather than manual entry.** 71% scanned in week 1, and P07: "I'm not typing anything in."
- **Licensed recipes.** "The recipes are good" came up in 14 responses, and the matcher is already built.
- **The privacy design.** Store address, loyalty number and card digits are stripped before anything is written.

## Open questions
- Is the March date fixed by something external, or is it a target? Everything above is cheaper if it can move by a few weeks.
- What retention figure unlocks Android, and what would you accept as "validated" for A2 and A4?
- Where does the $1,500 per year and $125 per month waste figure come from? The brief gives no source, and your own diary says $17/week.
- Would the team accept relabelling the A1-A4 statuses in the brief before Monday so the discussion starts from the same facts?