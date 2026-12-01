**Recommendation: don't ask the Board for an unconditional go on the full $181,115. Ask for a conditional approval that lets you order the hardware before the pricing expires.** The budget arithmetic is correct. The plan itself has gaps that need fixing, though none of them stops the hardware order.

## Problems with the plan

1. **The ticket numbering design will silently lose tickets.**
   - The tablet assigns the sequence (`MRD-270814-0042`) and keeps it on the tablet. The key contains only site code, date and sequence, not the lane or device.
   - Ostervale, Marden and Tullow Flats each have two lanes and two tablets, and "each lane runs independently". Both lanes will produce `MRD-270814-0001` on the same day.
   - The central service treats a repeated number as a retry and acknowledges it without storing it. Every second-lane ticket with a colliding number would be dropped, with no error shown.
   - A hot-spare swap has the same effect, because the new tablet's sequence starts again at 0001.
   - The fix is cheap: add a lane or device code to the number. It must be fixed before build.

2. **The rollout puts the cutover at peak.**
   - Pilot weeks 1 to 2 run at one site (Marden), at low volume, with paper kept in parallel.
   - The other eight sites switch at the start of week 3, and peak deliveries are weeks 2 to 4. Paper then ends everywhere, so there is no fallback if something fails.
   - The first real test at scale is therefore the switch-over, which is also the highest-risk week.
   - The pilot also won't test the two-lane numbering problem above unless the pilot site is a two-lane site. Marden is one.

3. **The contractor leaves during harvest.** The budget funds the contract developer January to August. Harvest starts in late July and runs about six weeks, so the cutover and peak weeks fall after the contract ends. The plan says two developers will "build and run" it, but only one will be left at the point of highest risk. No post-August support is budgeted.

4. **Grading, goal 4, rests on an integration nobody has specified.**
   - The analyzer is not selected until about March, and the integration "will be specified once the vendor is chosen".
   - The build runs January to April, so the integration gets roughly one month and its cost is not visibly budgeted.
   - The two-minute result time is an assumption. "LIMS and cloud connectivity" is vendor marketing and says nothing about how a result reaches an offline tablet at the lane.
   - Install lead time for nine analyzers is not mentioned, yet the Marden pilot needs one working by late July.
   - The analyzer-down fallback is a lab re-test at Ostervale. Settlement waits on it, which conflicts with the 48-hour goal for remote sites.
   - The "prefer the vendor with the better API documentation" mitigation is weak. A vendor shortlist should be required to demonstrate local integration, not just cloud connectivity.

5. **Connectivity at Dunmore Siding is unproven.** The site sheet shows no connectivity at the scale house, with LTE at the site office 300 m away. The plan lists a router "at five sites", including Dunmore. Nobody has confirmed that a router with an external antenna gets a usable signal at the scale house. If it doesn't, tablets have to be carried to the office to sync.

6. **Hardware testing is thin.** The Bluetooth adapter was tested on one of the twelve indicators. The sheet says all have a free RS-232 port but doesn't say whether they are the same model. A tablet failure also loses any unsynced non-weight data (declaration, signature, grade) that the indicator printout doesn't cover.

7. **"Shorter turnaround" has no measure.** Goal 1 has no baseline or target. Harvest is when complaints come in, so you will want a number to judge the pilot by.

8. **The budget covers the first year only.** There is no run cost after the first year: hosting renewal, developer support, and the MDM licence ending after three years. The analyzer integration effort is also missing, even though analyzers are a separate project.

## What I'd put to the Board on Thursday

**Approve now:**
- **The hardware order.** Quotes are valid to 31 December, and the tablets, adapters, printers and routers total $35,850 (tablets alone $24,150). None of the problems above change the unit counts.
- **Check first:** whether the 3-year MDM licence starts at purchase. If it does, you pay for about five idle months, so confirm the licence start date or negotiate delivery timing.

**Hold the remaining roughly $129k** (contractor, hosting, training, contingency) **until these are done, ideally by February:**
- Fix the ticket numbering to include a lane or device code.
- Re-plan the rollout so the cutover is not at peak. For example, pilot at a two-lane site, extend it through peak or add a second stage, and keep paper as a fallback until the app is proven.
- Extend or add developer cover through the end of harvest.
- Get an analyzer vendor decision and a written integration spec, with a date by which it must be in hand.
- Survey signal at the Dunmore scale house.

If the Board will only take a single yes or no, I'd say **no-go on the full plan as written**. The reason is the pilot and cutover design and the unspecified analyzer integration, not the cost of the hardware. A yes to the full budget would commit $129k on a plan that currently has a ticket-loss bug and no support during harvest.