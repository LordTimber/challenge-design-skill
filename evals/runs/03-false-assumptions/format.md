**Verdict: VALIDATION REQUIRED.** I would not lock the v1 scope or the March paid launch on Monday. Three assumptions the brief marks "Validated" are contradicted by, or only weakly supported by, your own research summary. They are retention, willingness to pay at $5.99, and waste reduction. A second review of the concept is not needed. The next step is a few cheap, decisive experiments (below), then re-plan. This review was independent of the authors and did not use subagents.

## Findings

**F1 · P0 · confidence high · Evidence: A4 "validated - pilot offer" is not validated and the survey contradicts it**
- Evidence: the 29% is 6 of the 21 people still active at week 4. That is 4% of the 148 pilot users, and it was a tap with no payment taken. The survey (n=412) says 58% would pay nothing, 85% would pay at most $2, and 4% would pay more than $5.
- Impact: the price, the unit economics and the March budget all rest on a number that is likely 5 to 10 times too high.
- Action: reclassify A4 as unvalidated. Test real payment at several price points before committing the paywall design.

**F2 · P0 · confidence high · Retention: the pilot shows a habit that fails, not one that forms (A2)**
- Evidence: weekly scanners fell from 71% to 38%, 22% and 14% (week 1 to week 4). Notification opens fell from 31% to 12%. The brief cites only the week-1 figure.
- Impact: the 12-month average lifetime behind LTV ($72) has no support. At this curve most trial users never reach a paid month.
- Action: make a retention gate the launch condition (for example, week-4 weekly active at 35% or more in a fresh cohort). Fix the causes first (see F4).

**F3 · P0 · confidence high · Unit economics: LTV:CAC of 4:1 depends on an invented 20% install-to-paid rate**
- Evidence: $3.50 per install at 20% gives $18 CAC. The pilot implies roughly 4% of pilot users would say yes, which gives CAC of about $88, above LTV.
- Impact: the $3.50 install cost came from a warm waitlist campaign. Cold paid-social installs usually cost more.
- Impact: $5.99 is gross. Net of app-store fees it is about $5.09 or less, and 12 months of lifetime is unsupported.
- Impact: the $60k budget buys about 17k installs at $3.50. At 4% conversion that is roughly 700 payers, against about 3,400 at the brief's 20%.
- Action: rebuild the model from measured funnel numbers, net of fees, with a retention curve from F2.

**F4 · P1 · confidence high · Product fit: the main waste category and the inventory accuracy problem are unaddressed**
- Evidence: 41% of discarded items are leftovers or cooked food, which no receipt scan captures. Another 33% is fresh produce, which is poorly matched (86% overall match, with loose produce the main miss).
- Evidence: the top complaint in the pilot (23 of 61) is "suggests things I don't have any more". The brief's own interview quotes say the kids graze, and the inventory only updates when a Larder recipe is cooked.
- Impact: the inventory drifts from reality, nudges lose credibility, and people mute them ("too many notifications", 9).
- Action: v1 scope should target inventory accuracy: quick confirm or remove in the nudge, leftover logging, and produce handling. Staples mode is a small part of this and the food-budget view is not. Another 29% of respondents mostly shop by delivery or online, where a paper receipt photo may not exist.

**F5 · P1 · confidence high · Value story: the "$25/month, over 4x the price" claim is unsupported (A3)**
- Evidence: the waste diary has 19 completers, self-estimated and self-selected, and moved from $17 to $15 per week. That is about $2 a week, or roughly 12%, which the report calls directional. There was no control group.
- Evidence: the brief assumes a $125/month baseline. The diary baseline is about $74/month, and interviewees guessed $10 to $20 a week.
- Impact: 20% of the diary baseline is about $15/month, or about $9/month at the observed 12%. That is 1.5 to 2.5 times the price, not 4 times, and it cannot be separated from diary awareness effects.
- Action: measure waste reduction with a control group before building marketing on it.

**F6 · P1 · confidence medium · Problem framing: A1 is not validated**
- Evidence: the survey measured interest in an app (63%), not how much waste matters to people. In the interviews, 3 of 16 named waste as a top money frustration, against 11 of 16 for grocery prices.
- Impact: interest in an app is a weak proxy for the felt-pain claim. The target buyer's real worry is price, which may favour a budget or savings angle over a waste angle.
- Validate: see the messaging test in the experiments.

**F7 · P1 · confidence medium · Plan: a 5-person team, one iOS engineer, and no gates**
- Evidence: Q1 holds onboarding, paywall and subscriptions, budget view and staples mode, all on one iOS engineer. There is no go/no-go linking launch spend to retention or conversion. "Retention targets" for Android are undefined.
- Impact: the March date commits $60k before the key metrics exist.
- Action: reserve capacity in Q1 for the fixes in F4 and a measured re-pilot, and define the numeric gates.

**P2/P3**
- P2: the market figure ($47M ARR) multiplies an arbitrary 2% penetration and applies it to all US households, although the product is iOS-only first. The iOS share of your waitlist (78%) is not the US share.
- P2: the privacy claim says images are "processed in memory", but a third-party document-AI service receives them. Confirm the vendor's retention terms and data-processing agreement.
- P2: the pilot drew from a waitlist of enthusiasts, so every pilot figure is probably an upper bound for cold paid-social users.
- P3: the 4 pm daily push is one fixed cadence. Test fewer notifications or a user-set time.

## Experiments (cheapest decisive first)
1. **Real willingness to pay.**
   - Hypothesis: at least 8% of week-4 active users commit real money at $5.99.
   - Method: a real-payment pre-order or a paid trial at $2.99, $3.99 and $5.99 for pilot and waitlist users.
   - Threshold: a real conversion of at least 8% of the active pilot cohort at the chosen price.
   - Cost: about 1 to 2 weeks and a payment setup.
2. **Retention re-pilot with fixes from F4.**
   - Hypothesis: week-4 weekly active reaches 35% or more.
   - Method: ship quick inventory corrections, produce handling and leftover logging, then run a fresh 8-week cohort of 150 or more, recruited from outside the waitlist.
   - Threshold: weekly active of at least 35% at week 4 and at least 25% at week 8.
   - Cost: 6 to 10 weeks of calendar time.
3. **Cold CAC smoke test.**
   - Hypothesis: install-to-trial and trial-to-paid support CAC of $25 or less.
   - Method: about $3 to $5k of paid social to a cold audience, tracked through to a paid start.
   - Threshold: modelled LTV:CAC of at least 3:1 net of app-store fees, using the measured retention curve.
   - Cost: about $5k and 2 weeks.
4. **Waste reduction with a control.**
   - Hypothesis: users throw away at least 20% less than a control group.
   - Method: a randomised pilot with at least 60 per arm, with diaries or photo logs, and a participant-reported baseline.
   - Threshold: a 15% or greater relative reduction with a confidence interval that excludes zero.
   - Cost: part of experiment 2 if you add a control arm.

## Keep
- **Buying OCR rather than building it:** $0.012 per receipt is about $0.12 per user per month at 2.4 trips a week, which is negligible against any plausible price.
- **iOS first:** one mobile engineer and 78% of the waitlist on iPhone. Revisit the US-wide share when you size the market.
- **Licensed recipes:** "the recipes are good" came up 14 times in the pilot free text, and it saves a build.
- **The receipt pipeline:** week-1 scanning (71%) and the 86% match rate show the core mechanic works.

## Open questions
- Is the owner willing to move the March date, or is the date fixed and the budget the thing that flexes?
- What would the team do if the willingness-to-pay test shows $2 to $3 is the real ceiling? Does the business model still work at that price?
- Do you have a repeat-purchase or retention figure from comparable subscription apps to anchor the 12-month assumption?
- What do the pilot users who stopped after week 1 say? Only 61 responses were collected, mostly from people who stayed.

**What I would put on Monday's agenda:** lock the experiments and gates rather than the scope and the date.