**Verdict: REDESIGN REQUIRED.** Don't lock the v1 scope or the March launch on Monday as written. The brief's own research doesn't support the claims the paid launch depends on. The $60k spend rests on a 20% install-to-paid rate, and the pilot shows about 4%. The v1 scope also doesn't address where the pilot's habit loop breaks. Run a short price test first, then revise the scope and decide the March date and budget. You're right that the team believes in this, but several items marked "Validated" are not.

**Findings**

**F1 · P0 · confidence medium · business model: the 20% conversion behind the 4:1 LTV:CAC is unsupported**
- Evidence: Concept brief §6 targets 20% install-to-paid, giving CAC of about $18 ($3.50 / 0.20). Research summary: 6 of 21 week-4 actives said yes to $5.99. That is 6 of 148 installs, or 4%, and 21 is only 14% of the cohort. Survey: 58% would pay nothing, and 4% would pay more than $5.
- Impact: At 4%, CAC is about $87.50 against LTV of about $72, so LTV:CAC is about 0.8:1. A 4:1 ratio needs about 19.5% conversion at this CPI. LTV is also revenue, not margin, and assumes a 12-month lifetime when active use fell from 71% to 14% in four weeks. The $3.50 CPI comes from a warm waitlist, so cold paid social may cost more.
- Action: Do not commit the $60k until a price test reads out (E1).

**F2 · P1 · confidence high · validation labels overstated, and the core habit decays**
- Evidence: Weekly receipt scanning fell 71% → 38% → 22% → 14%. Median is 1.2 scans per active user per week, against 2.4 shopping trips. The brief still labels A2 "Validated - pilot." "Forgot to scan" was 17 of 61 open-text responses.
- Impact: The inventory, expiry nudges and recipe matching all depend on scanning. Once scanning lapses, the inventory goes stale. That matches the 23 responses saying the app "suggests things I don't have any more," and notification opens fell from 31% to 12%.
- Action: Treat A2 as not validated. Add a capture fix to v1 (for example, online-order import, since 29% mostly shop online, or reminders), and measure it.

**F3 · P1 · confidence high · v1 scope misses the waste it targets**
- Evidence: Of discarded items, 41% are leftovers and 33% are fresh produce. The Cook step only removes recipe ingredients, so leftovers are not tracked at all. Most unmatched receipt lines (14%) are loose produce. v1 adds a budget view and "staples mode," neither tested in the research.
- Impact: The product cannot see about three-quarters of the waste it is built to reduce, and its matching is weakest on produce.
- Action: Revise the v1 scope against this before locking it. Decide explicitly whether leftovers and produce are in v1.

**F4 · P1 · confidence high · value story: the "more than 4x" claim is not supported by the pilot**
- Evidence: The claim is 20% of an unsourced $125/month ($1,500/yr), which gives $25 against $5.99. The diary shows $17 → $15/week, a 12% reduction worth about $8.70/month, or about 1.45x the price. Even using the diary's own baseline, 20% is about 2.5x. The diary covers 19 of 148 self-selected participants, and §5 omits that denominator. A3 is still "early signal."
- Impact: The justification for $5.99 is roughly a third of what the brief states.
- Action: Source the $1,500 figure or drop it. Restate the value using measured numbers.

**F5 · P1 · confidence medium · problem framing: waste may not be the felt problem**
- Evidence: In interviews, 11 of 16 named grocery prices as a top money frustration, and 3 named food waste. Waste was described as "annoying but normal." A1 is labeled "Validated," but the survey measured interest in a described tracker, not purchase.
- Impact: Paid-social acquisition built around waste may miss the message families respond to. The budget view added to v1 points toward price, which the brief doesn't acknowledge.
- Action: Decide positioning before the launch budget is set. Test the message alongside the price test.

**P2 items**
- Privacy: "Discarded once extracted" describes only your side. The third-party document-AI vendor receives full receipt images, and the artifacts say nothing about its retention or a data processing agreement.
- Market sizing: The 2% penetration and $47M ARR are assumptions. The survey's upper bound for paying more than $5 is 4%.
- Sample: The pilot was waitlist-recruited, free, and had 21 users at week 4. The subscription figure has a wide confidence interval, roughly 14% to 50%.

**Experiments**
- **E1 (cheapest, decisive for F1):** Show the real paywall at $5.99 and at a lower price (for example $2.99) to waitlist and pilot users. Measure taps through to a purchase confirmation. Proceed to the $60k only if $5.99 reaches at least 15%. Below about 10%, stop or reprice. Cost is two to three weeks, and the paywall is needed for v1 anyway.
- **E2:** Pull the pilot receipts and diaries and check what share of discarded items v1 can see. If leftovers and produce are most of the waste, the scope change in F3 is required.
- **E3 (not blocking):** Run a larger diary with a comparison group to measure the reduction properly.

**Alternatives**
- The survey shows far more stated demand at lower prices: about 15% would pay $2 or more, against 4% for more than $5. A lower price tier or a free tier with a paid budget view is a hypothesis worth testing alongside E1. This is inference from the survey, not tested.

**Keep**
- **Buying OCR:** At $0.012 per receipt, about $0.12 per user per month, and this is conservative because scanning decays.
- **iOS first:** 78% of the 2,900-person waitlist is on iPhone, and the team has one mobile engineer.
- **Target segment:** Multi-person households where one adult shops and plans dinner matches both the interviews and the survey screener.
- **Recipes paired with expiry nudges:** Recipes drew 14 positive pilot comments.
- **Privacy design intent:** Storing line items only, with store, loyalty and card details stripped, is the right approach. It still needs the vendor check in P2.

**Open questions**
- What is the source for the $1,500/yr food-waste figure?
- Where did the 20% install-to-paid target come from?
- What is the expected cold paid-social CPI, compared with the $3.50 waitlist figure?
- What do the vendor contract and retention terms say about receipt images?
- Why did the 127 inactive users stop? Is there any retention data after week 4?
- For the owner: price point, positioning, and whether the budget view and staples mode stay in v1.

**What to lock on Monday:** Onboarding and the paywall and subscription plumbing, which any price test needs anyway. Hold the March date and the $60k until E1 reads out, and reopen the scope for the capture, leftover, and produce gaps.