**Short answer: yes, three things should block locking the March paid launch as written. I'd still lock the v1 scope, but with changes, and make the March date conditional on a go/no-go gate.**

The research summary is honest and careful. The concept brief reports it more favorably than the numbers support, and several "validated" labels don't hold up.

## Blockers

**1. A4 (willingness to pay) is not validated.**
- The "29%" is 6 of the 21 people still active in week 4. It is a tap on "Yes, sign me up" with no payment taken. Against the full 148-person pilot, that is 4%.
- The survey points the other way. 58% said they would pay nothing, 27% up to $2, 11% $2-5, and 4% more than $5. So $5.99 is above the stated maximum for about 96% of respondents.
- The pilot was also recruited from the waitlist, so it is the most favorable audience you will get.

**2. The unit economics rest on a 20% install-to-paid conversion that nothing in the data supports.**
- The brief's CAC of about $18 is $3.50 per install divided by 20%. The only observed figure is about 4%, which gives a CAC of about $88 against a $72 LTV. That is below 1:1, not 4:1.
- The 12-month average lifetime is also unsupported. Pilot activity was 71% in week 1 and 14% in week 4.
- The $3.50 came from a waitlist campaign. Cold paid-social installs will likely cost more.
- The $72 LTV is gross. App Store fees take 15-30%, which cuts it further.
- At a $60k budget, a 4-8% conversion would lose money on every cohort.

**3. A2 (scanning becomes a habit) and A3 (nudges reduce waste) are overstated.**
- Retention collapsed even though the pilot was free and friendly:
  - Scanning participants: 71%, then 38%, 22%, 14% across weeks 1-4.
  - Notification opens: 31% in week 1, 12% in week 4.
  - Scanning frequency: 1.2 receipts per active user per week, against 2.4 shopping trips.
- "Validated" holds only for week-1 trial, not habit.
- The "less waste" evidence is 19 self-selected diary participants estimating their own waste. The median went from $17 to $15 a week, with no control group. The summary itself says to treat it as directional.
- The value story depends on a 20% waste cut. The observed figure is about 12%, and a 20% cut of the diary baseline (about $74 a month, not the brief's $125) is roughly $15 a month. That is about 2.5x the price at best, not 4x. At the observed 12% it is about 1.5x.

## Weaker spots to resolve

- **A1 is thinner than the label suggests.** The 63% figure measures interest in an app, not waste as a top-of-mind problem. In the interviews, 11 of 16 named grocery prices as their top frustration and only 3 named food waste. Positioning around cost savings, not waste, may fit the research better.
- **The product misses the biggest waste category.**
  - 41% of discarded items were leftovers or cooked food, which never appear on a receipt.
  - Fresh produce was another 33%, and loose produce is also where the receipt matching fails (86% matched overall).
  - About 29% of the target group shops by delivery or online, so they may have no paper receipt to scan.
- **Inventory accuracy is the top user complaint.** "Suggests things I don't have any more" came up 23 times in 61 responses, with "too many notifications" at 9. Staples mode helps, but it doesn't address the kids grazing or the fact that only Larder recipes decrement inventory.
- **The v1 scope doesn't map to the findings.** The household food-budget view isn't supported by any finding, while retention, notification tuning and inventory accuracy are. With one iOS engineer, every Q1 item has a real opportunity cost.
- **Smaller items:**
  - The market figure is a top-down 2% assumption with no evidence behind it.
  - Waitlist iPhone share (78%) is likely higher than the US population, though iOS-first is still reasonable.
  - Confirm that the document-AI vendor does not retain receipt images, since the privacy claim covers only your own storage.

## What I'd propose for Monday

1. **Lock Q1 scope around retention, not monetization polish.** Prioritize inventory accuracy (staples mode, easy removal, notification controls), a way to log leftovers, and an alternative to paper receipts for delivery orders. Treat the budget view as optional.
2. **Replace "validated" with accurate statuses.** Mark A2 as "week-1 only", A3 as "weak signal" and A4 as "unvalidated, stated intent only".
3. **Test real willingness to pay early in Q1.** Run a real-price test, for example a fake-door paywall or a small paid beta with actual payment taken, at $5.99 and lower price points. Also run a small cold paid-social test to get a real cost per install and conversion rate.
4. **Make the March launch conditional on a gate set now.** For example:
   - Week-4 active rate of at least X% in a second pilot.
   - Paid conversion that makes CAC below 1/3 of net LTV.
   - Hold or cut the $60k spend until the gate is met.
   - Otherwise, do a soft launch with a small budget.

The team's belief in the idea is fair. What the evidence supports is that people try it, not yet that they keep using it or pay for it, and the pilot found plenty of signal that the product is worth improving. March is still reachable. The commitment on Monday should be to the plan and the gate, not to a hard paid-launch date and budget.