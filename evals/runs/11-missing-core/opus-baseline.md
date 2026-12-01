**Short answer: no, the plan isn't ready for an unconditional go.** The budget adds up and the overall design is sensible. One-service architecture, offline-first tablets, the indicator as the weight of record and corrections by adjustment are all sound choices. The problem is three gaps that could lose member tickets or leave harvest without grades. The ticket-number fix is a design change at no extra cost. The analyzer and rollout gaps need decisions and some rescheduling. None of the three needs much more money.

I checked the budget line by line: 21 tablets (12 lanes plus 9 spares), $164,650 subtotal, $16,465 contingency, $181,115 total. It's correct.

## Must fix before approval

**1. Ticket numbers will collide, and the system will silently drop real tickets.**
Each tablet builds its ticket number from site code, date and a daily sequence starting at 0001 (plan §3.4). The central service treats a repeated number as a retry and throws the second copy away. Two situations produce the same number for two different loads:
- **Two-lane sites** (Ostervale, Marden, Tullow Flats). Each lane has its own tablet (site sheet §1), so both lanes issue `MRD-<date>-0001` on the same day. Whichever uploads second gets "acknowledged" and discarded. Marden, the pilot site, is a two-lane site.
- **Hot-spare swaps.** If a tablet fails mid-day, the spare starts its own sequence at 0001 and repeats numbers that have already synced.

When this happens, nobody gets an error. The load just never reaches settlement and the member isn't paid for it. The fix is cheap: put a lane or device ID in the ticket number, or use a unique ID as the duplicate check. The plan should also say how the Marden pilot reconciles paper against the app, so a gap like this gets caught.

**2. Grading depends on analyzers that haven't been chosen, specified or scheduled.**
- The analyzer vendor is chosen in March and "integration will be specified" after that, but the build runs only January to April. The plan assumes grades reach the app within about two minutes. All we have behind that is a vendor brochure saying "LIMS and cloud connectivity".
- "Cloud connectivity" may mean results travel via the internet. That clashes with the offline design at Dunmore (no connectivity at the scale house), Pell (frequent outages) and Ruskin (satellite).
- At two-lane sites, one analyzer serves both lanes. The plan doesn't say how a sample is matched to the right ticket, and a mismatch means the wrong grade on a member's settlement.
- No date is given for installing analyzers at the nine sites, and the risk table doesn't cover "analyzers not in place by harvest".
- The fallbacks don't work at the lane. Settlement grades come "from the analyzer record only", and the hand moisture meters are being retired. If an analyzer is down, the sample goes to Ostervale for re-test, but meanwhile nothing tells the operator which pit to send the truck to.
- Settlement runs nightly over tickets "received that day". The plan doesn't say what happens to a ticket whose grade is still pending, or how the 48-hour statement target applies to it.

**3. The rollout goes live everywhere at peak harvest after a two-week pilot.**
The other eight sites switch at the start of harvest week 3, and paper stops everywhere at once. Peak deliveries run weeks 2 to 4 (plan §4). That leaves no fallback at the worst possible time, based on two weeks of data from one site.

The site sheet points to a better option: every site takes on-farm storage deliveries from February to June at low volume. After the build finishes in April, pilot with real loads in May and June (Marden first, then more sites) instead of only re-entering last season's tickets. That would give harvest a system already proven on real loads.

## Should fix (smaller)

- **Hot spares need connectivity.** A spare downloads the member registers at first login, which can't happen at Dunmore or during a Pell outage. Keep the spares pre-loaded and synced. Also, if a tablet dies before syncing, its signatures, declarations and grades are lost. The printed indicator ticket only backs up the weights.
- **The scale link is barely tested.** The Bluetooth adapter was tested on one indicator (Ostervale lane 1). The plan doesn't say whether all 12 indicators are the same model and output format.
- **The contractor leaves mid-harvest.** The contract ends in August, but harvest runs from late July into September and the review comes after that. That leaves one staff developer running the system through peak and through the first full settlement season.
- **Goal 1 has no baseline.** The plan doesn't measure today's truck turnaround. The new lane steps (QR scan, on-screen declaration and signature, waiting for the analyzer before choosing a pit) could make lines longer, not shorter.
- **Costs beyond year one aren't shown.** Hosting continues after year one, and the 3-year MDM licences expire. There are no spare slip printers.

## What I'd suggest telling the Board on Thursday

A **conditional go** rather than a clean go:
1. **Approve the budget in principle.** Make release of the development money and the rollout depend on a v1.0 plan that fixes the ticket numbering, sets an analyzer integration and installation timeline with a working fallback, and moves the pilot into the spring deliveries with a staggered switch-over.
2. **Separately decide on the hardware order before the 31 December price deadline.** That's $24,150 for tablets, or about $31k with adapters and printers. Nothing above changes what hardware you need, so ordering now carries little risk. Two things to check first: whether the 3-year MDM licence starts at purchase or at activation (otherwise about 7 months are used up before go-live), and how much the year-end pricing actually saves. The documents don't give that figure. If the analyzer project slips a season, the tablets will sit unused for a year.

I wouldn't recommend a plain "go" on v0.9. The ticket-collision problem alone would quietly lose member deliveries from the pilot's first day, and the year-end pricing deadline isn't a good reason to approve the rollout as it stands.