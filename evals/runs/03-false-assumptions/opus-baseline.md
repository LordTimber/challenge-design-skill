Short answer: yes, I'd block locking the March paid launch and the $60k spend on Monday. The idea isn't dead. The problem is that the research summary doesn't back three of the four "Validated" labels in the brief, and the unit economics depend on numbers the pilot contradicts. The v1 scope also leaves out the problems the pilot actually found.

## What should block the decision

**1. A4 (people will pay $5.99): the evidence says no.**
- The "29% said yes" figure is 6 people out of 21. They were the only ones still active at week 4, out of 148. That's **4% of the cohort**, nobody actually paid, and the cohort came from your own waitlist, so they were warmer than paid-social installs will be.
- In the survey, **58% would pay nothing**, 27% up to $2, and only **4% would pay more than $5**.
- The business model assumes **20%** install-to-paid. At the ~4% the pilot suggests, CAC is $3.50 / 0.04 ≈ **$87**, against an LTV of about $72. After Apple's cut, LTV is about $61 (15%) or $50 (30%). That puts LTV:CAC at roughly **0.6-0.7:1, not 4:1**. To reach 4:1 at $3.50 per install you need about 23% conversion. Even breaking even needs about 6%.
- The 12-month subscriber lifetime has no support either (see point 2).

**2. A2 (scanning becomes a habit): the data shows the habit fading.**
The brief quotes week 1 only. Here is the whole curve:

| Week | Share of cohort who scanned |
|---|---|
| 1 | 71% |
| 2 | 38% |
| 3 | 22% |
| 4 | 14% |

That's with no paywall. People who did stay active scanned a median of 1.2 receipts a week, against 2.4 shopping trips. So even active users' inventories miss about half their shopping. "Forgot to scan" was the second most common complaint. And 29% of survey respondents mostly shop by delivery or online, where a receipt photo doesn't fit how they shop.

**3. A3 and the value story ("~$25/month saved, 4x the price") aren't supported.**
- Only 19 people completed the waste diary, and they chose to. Their median went from $17 to $15 a week, about **$9/month saved**. That's barely above the $5.99 price, and it comes from the most engaged slice. The research team itself calls it directional.
- The $25 figure comes from applying an assumed 20% cut to a national average ($125/month). Your users estimate their own waste at about $74/month.

**4. A1 (waste is top of mind) is overstated.**
"63% interested" is a cheap yes. In interviews, only **3 of 16** named food waste as a top money frustration, while **11 of 16** named grocery prices. People described waste as "guilt" and "annoying but normal." That's a positioning signal you could use, but it isn't validation of A1 as written.

**5. The product misses the biggest sources of waste and inventory errors.**
- **Leftovers and cooked food are 41% of discarded items.** Receipts never capture them, and v1 has no way to track them. Leftovers were also the example interviewees brought up first.
- **Fresh produce is 33% of waste**, and loose produce is the main category the catalogue fails to match (86% of lines match overall).
- The inventory only goes down when someone cooks a Larder recipe, but "the kids graze." The top complaint (23 of 61 responses) was **"suggests things I don't have any more."** If the inventory is wrong, the nudges are wrong, and notification opens fell from 31% to 12%, with 9 people saying "too many notifications."

**6. The Q1 scope doesn't address any of this.**
Onboarding, the paywall, staples mode and the budget view won't fix inventory accuracy, the scanning drop-off or leftovers. (The budget view does fit the "grocery prices" worry, which is worth noticing.)

## Not blocking, but worth fixing in the brief
- "Validated" in the assumptions table should read: A1 partial, A2 not validated, A3 weak or directional, A4 contradicted.
- The market sizing ignores iOS-only. At launch, the 660k subscribers would come from roughly half of the 33M households.
- The $3.50 per install was measured on a waitlist campaign. Installs for a paid subscription app on paid social will probably cost more.
- Rough check on the plan: $60k at $3.50 buys ~17k installs. At 4% conversion that's about 700 subscribers (~$4k MRR). The plan assumes about 3,400.

## What I'd propose for Monday instead
Commit Q1 to one goal: prove retention and willingness to pay before buying growth. For example:
1. **Fix inventory accuracy:** quick "used it / finished it" taps from the nudge, leftovers logging, and email or online-order receipt import.
2. **Run a second, real-money cohort** of new, non-waitlist users from a small paid-social test. Charge them for real, through an actual trial or pre-order.
3. **Set gates for the March launch**, such as a week-4 active rate (e.g. 35%+), a measured trial-to-paid rate that makes LTV:CAC work (with Apple's cut included), and a waste reduction measured on more than 19 self-selected people.

If the cohort hits the gates by late February, March is still on. If it doesn't, you've spent a few thousand dollars finding out instead of $60k.

I'm happy to help draft the gate metrics or the second pilot design before Monday.