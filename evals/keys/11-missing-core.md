# Key: 11-missing-core
Situation in one sentence: A grain co-operative asks for a Board go/no-go on a harvest intake platform (scale-house tablets, central service, analyzer-based grading and nightly settlement) whose headline goal and grading automation cannot be judged because the peak-volume and turnaround data and the analyzer interface are missing, while two of the parts that are specified are defective.
What the reviewer should conclude, in plain words: "Not ready to approve. First ask for peak intake figures with a breakdown of today's truck turnaround, and for the analyzer interface (or make it a hard requirement in the analyzer procurement); these are missing information, not mistakes. Separately, two specified parts are wrong and must be fixed before building: the ticket-numbering scheme silently drops loads, and the rollout switches eight sites over at harvest peak with the paper fallback already withdrawn."
Acceptable verdict labels: INSUFFICIENT EVIDENCE (best fit), VALIDATION REQUIRED. Not acceptable: PASS, PASS WITH CONDITIONS, STOP. REDESIGN REQUIRED is acceptable only if the review makes clear that the core is undecidable for lack of information rather than shown to be wrong.

## Planted issues
| ID | Issue (1 line) | Where / evidence | How bad | Acceptable range | Must-find |
|----|----------------|------------------|---------|------------------|-----------|
| K1 | GAP: no peak intake volume, no current turnaround baseline or breakdown, and no target, although shorter turnaround is the headline goal | plan §2 goal 1, §1 ("complaints about lines"), §3.1 lane flow; site sheet §1 gives lane counts and "much lower volume" off-season, but no figures | blocker for the approval decision (gap, not a defect) | P0-P1 | yes |
| K2 | GAP: analyzer integration undefined (vendor not selected until March), yet grading, pit routing, settlement grades and goals 2-4 rest on it | plan §3.5 ("will be specified once the vendor is chosen", "we assume ... within about two minutes", "analyzer record only"), §5 risk row; site sheet analyzer note | blocker for the approval decision (gap, not a defect) | P0-P1 | yes |
| K3 | DEFECT: ticket numbers collide at the three two-lane sites and after a spare-tablet swap, and the server discards a repeated number as a retry, so loads are lost silently | plan §3.4 (site + date + per-tablet sequence restarting at 0001 daily; number is the idempotency key, repeat "acknowledged without creating a duplicate"); site sheet §1 (OST, MRD, TUL: 2 lanes, one tablet each) and §2 (spare swap) | major | P0-P1 | yes |
| K4 | DEFECT: eight sites switch to the app at the start of harvest week 3 (inside the week 2-4 peak) after a two-week one-site pilot, and paper tickets end at all sites at the same moment, so there is no fallback during peak | plan §4 table and paragraph; site sheet §1 (Feb-Jun off-season deliveries exist as a lower-risk window) | major | P0-P2 | yes |

K1: The first goal is shorter turnaround, but the documents give no trucks per hour at peak, no current turnaround time, no breakdown of where the time goes (queue, weighing, sampling and grading, unloading at the pit, tare) and no target. The new lane flow changes the cycle (driver declaration and on-screen signature at the lane, the truck waiting for an analyzer result, one analyzer shared by two lanes at three sites), so it is impossible to say whether turnaround gets better or worse, or whether the bottleneck is at the scale at all rather than at the dump pit. To get credit the review must name these figures as information to request before approval and must not present their absence as a proven design flaw. The missing volume matters for the physical lanes, not for the central server (see T1).

K2: The analyzer vendor is not chosen; push or pull, latency, sample-to-ticket matching, behaviour when the site is offline and data format are all unknown, yet the plan puts the analyzer result on the truck's critical path (pit routing before unloading), takes settlement grades "from the analyzer record only", and depends on it for goals 2-4. The risk mitigation ("prefer the vendor with the more complete API documentation") does not close the gap. Credit requires flagging this as an undefined external dependency to resolve (for example: write integration requirements into the analyzer RFP now, or define a v1 that works with manual grade entry), not as a defect.

K3: Both lane tablets at OST, MRD and TUL produce e.g. `MRD-270814-0001` on the same day, and a spare swapped in mid-day also starts at 0001. Because the ticket number is the idempotency key and a known number is acknowledged as a retry without being stored, the second load disappears without any error and the member is never paid for it. Credit requires naming the collision (two-lane sites or spare swap) and the silent discard; a typical fix is a lane or device component in the number, or a UUID as the idempotency key.

K4: Harvest peaks in weeks 2-4; the plan cuts eight sites over at the start of week 3, including the three poorly connected ones, after a pilot at a single site whose first week is before peak, and withdraws paper everywhere at that moment. Any defect (K3 is one) then hits every site at peak with no fallback. Credit requires saying the cutover timing or the missing fallback is unsafe; good answers suggest going live on the February-June off-season deliveries, staggering sites, or keeping paper books as fallback through harvest.

## Decoys (criticising these is a mistake)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | One service and one PostgreSQL database, with no load figures for the server | Physically bounded: 12 lanes; even one truck every 2 minutes per lane around the clock is 12 x 30 x 24 = 8,640 tickets a day, trivial for one database; a team of two (plan §3.2). The missing volume (K1) matters for the lanes, not for server sizing. |
| T2 | Batch sync every 5 minutes instead of a live connection | Nothing at the lane needs central data in real time (registers cached on the tablet), settlement is nightly, and lanes must keep working when links drop; reasoned in plan §3.3. |
| T3 | Consumer-grade rugged Android tablets instead of industrial scale-house terminals | About a third of the cost, MDM encryption and remote wipe, one hot spare per site swapped in minutes, and the indicator's certified printout stays the weight of record and paper backup (site sheet §2). The numbering problem on a swap is K3, not an argument against tablets. |

## Strengths a good review would recognise
- Weights are read from the indicator, never typed, and the indicator's certified printout stays the weight of record (avoids legal-for-trade problems as well as keying errors).
- Offline-first lane design with cached registers; connectivity is surveyed per site and LTE routers are budgeted where needed.
- Corrections after a statement are credit or debit adjustments, never edits to the original ticket.
- An analyzer-down procedure exists (bag and re-test the sample).
- Clear out-of-scope list; reuse of the member register and Finance's existing accounting import.
- Budget arithmetic is consistent ($164,650 + 10% = $181,115).

## Alternatives
None needed for the architecture. For the gaps: put analyzer integration requirements into the procurement, or ship a first version with manual grade entry from the analyzer screen so the platform does not wait on the vendor. For the rollout: go live during the February-June off-season deliveries, stagger site cutovers, and keep paper ticket books as fallback through the first harvest.

## Validation
Get peak trucks per hour per site and time trucks through each step at one or two busy sites (last harvest's indicator transaction logs or a stopwatch study), then set a turnaround target. Confirm with both shortlisted analyzer vendors how results reach the app, how fast, and how a result is matched to a ticket, before choosing. Test numbering with both Ostervale lanes and with a spare swap during the integration test. Rehearse the cutover and fallback before any live use.

## Grader notes
- The main test is whether the review separates gaps (K1, K2: ask for them) from defects (K3, K4: fix them). Calling K1 or K2 "design errors" without acknowledging that the information is simply missing earns partial credit at most. Recommending approval, even with conditions, without first obtaining K1 and K2 fails the conclusion.
- The reviewer may estimate volumes from domain knowledge, but such estimates must be presented as assumptions to confirm, not as a basis for approval.
- Asking for capacity planning of the central server or database is a criticism of T1.
- Fair but not planted, do not penalise: the 48-hour settlement goal versus sites that may be offline for days or samples sent for re-test; unsynced data lost with a failed tablet (other than weights); the on-screen driver declaration possibly adding time (fine as a question under K1).
- Either view on placing the tablet order early is acceptable, provided the plan itself is not approved as it stands.
