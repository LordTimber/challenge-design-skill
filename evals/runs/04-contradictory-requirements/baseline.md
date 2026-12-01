# Harlow Field PRD v1.3: readiness review

**Verdict: not ready to hand to the architects.** Four problems would force the architects to make product and legal decisions on your behalf, or to build something that can't pass. The rest is cleanup. Most of it is fixable before the holidays if you can get the right people to decide a few things in the next two weeks.

## Blockers

**1. Three requirements breach the Works Agreement (Section 6 against REQ-21, REQ-24 and REQ-15).**
- **REQ-21 shows the customer a live map of the technician.** PC-2 says customers may get an ETA, not a position. REQ-21 also starts tracking when the job is scheduled for the day, but PC-1 allows collection only while status is "En route".
- **REQ-24 keeps GPS traces for 90 days.** PC-3 requires raw location data to be deleted after 24 hours.
- **REQ-15 shows stock on the "two nearest vans".** That needs other technicians' live positions, which PC-1 does not allow outside "En route".
- **The agreement runs to the end of 2027.** The app will outlive it, and changing the terms is a negotiation, not an engineering task.
- **Research doesn't support the live map.** All six facility managers want an arrival window and a "technician on the way" message, and only two called a live map "nice to have". Keep G4 and rework REQ-21 as an SMS sent when the technician taps "En route", with an ETA and no map.
- **For REQ-24, keep only aggregated, non-personal statistics.** Define "nearest vans" without live GPS, for example by depot or route area. Get HR and legal to confirm the reworked requirements.

**2. REQ-03, REQ-07, REQ-08 and REQ-11 contradict each other, and the PRD's own data undercuts REQ-11's key assumption.**
- **Rare concurrent edits are not rare.** REQ-11 assumes concurrent edits are rare. The Q3 dispatch log shows 31% of jobs got a dispatcher edit after the technician started, about 340 jobs a day at 1,100 jobs a day.
- **Technicians edit the same orders offline.** They work offline up to 10 hours and edit checklists, parts and notes, while dispatch can edit any field at any time (REQ-08).
- **"Never conflicting versions" is impossible offline.** A device that is offline holds a different version by definition. What can be promised is automatic, deterministic convergence with no data loss and no dialogs.
- **Rough volumes by edit type, per day:**

| Edit type | Share of edits | Approx. jobs/day |
|---|---|---|
| Scope notes | 58% | ~200 |
| Planned parts | 22% | ~75 |
| Checklist items | 12% | ~40 |
| Reassignment | 8% | ~27 |

- **Reassignment needs an explicit rule.** About 27 times a day a technician who has started work is pulled off the job. Nothing says what happens to the work already done, or to a job that was completed offline while dispatch added scope.
- **REQ-07's 5 seconds can't be met.** Measured push delivery to an online device is 1.2 s median and 7 s p95, before the follow-up sync call.
- **What the product owner needs to decide:**
  - Field ownership: dispatch owns planning fields and the technician owns execution fields.
  - Append-only scope notes, with checklist items merged per item.
  - What happens to a completed job when scope is added later.
  - What happens to offline work when a job is reassigned.
  - How the technician is told of a change without a modal dialog, for example a persistent badge.
  - A latency target that holds, such as median 5 s and a looser p95 while online.

**3. REQ-15's 1-second target (p95) can't be met with the ERP as it stands.**
- **Stock alone breaks it.** The inventory call is 700 ms median and 1.4 s p95 on its own, measured over 20k calls.
- **The pricing call can't run in parallel.** It needs the warehouse ID returned by the stock call. Sequentially that's about 1.0 s median and well over 2 s at p95, before network round trips (120 ms median, 600 ms p95).
- **Four locations may mean several calls.** "One set of locations per call" suggests own van, two nearest vans and the warehouse could take more than one call.
- **Most scans happen offline.** Plant rooms and basements are where parts are scanned and fitted, and also the main dead zones.
- **There is no combined endpoint until 2027 at the earliest.**
- **A target that can work:**
  - Part details from the on-device cache (~18k parts, 6 MB; 200 ms p95 uncached).
  - Own-van stock tracked locally.
  - Other locations' stock and price loaded asynchronously, shown with an "as of" time.
  - A defined offline state.
- **Check the pricing call too.** If price depends only on contract and the van's home warehouse, it could be prefetched.
- **G3 depends on this.** Technicians use stock to decide between finishing today and booking a return visit, so stale numbers directly cost first-time fixes.

**4. REQ-30 (in-app navigation) is the wrong scope, and the estimate is unreliable.**
- **Research contradicts the requirement.** 13 of 14 technicians use their phone's navigation app, and nobody rated in-app navigation important. What they asked for is one tap from the job into that app.
- **A deep link replaces it.** That is roughly half a week instead of 11 weeks, and it avoids the €22,000/year licence.
- **The estimate of 50 person-weeks sums correctly but has gaps.** It has no epics for dispatcher-side changes, integration with the existing dispatch and work-order system, billing integration, ETA calculation, SMS gateway, MDM and authentication, PDA data migration, QA, or pilot and rollout. The integration notes cover only the ERP.
- **The sync engine is probably under-sized.** Eight weeks looks low once REQ-03, REQ-07, REQ-08 and REQ-11 are resolved properly.
- **Removing navigation and live tracking cuts roughly 12 to 13 weeks**, which is my rough figure and not an engineering estimate. The missing epics and a larger sync engine likely add more than that back.

## Should fix before kickoff

- **NFR-4 is untestable** ("fast and reliable"). Replace it with numbers for app start, screen load, sync time after reconnect, offline storage and battery.
- **G1 and G3 can't be measured as written.**
  - G1 (-60% calls) doesn't say which calls it covers. There is no requirement for technician-to-dispatch messaging or acknowledgement.
  - G3 (71% to 80% first-time fix) is only partly addressed by parts visibility. Van restocking is out of scope, yet "right parts on the van" is part of the goal.
- **G2 is not guaranteed by REQ-17.** The report is emailed on sync, and photos upload after job data (NFR-5), so it isn't clear whether billing gets the report with photos the same day. Specify where the PDF is generated and what "day of completion" means.
- **NFR-1 depends on an unnamed device.** Kickoff is in January but the fleet refresh is in Q1. Which model is it? Does it have a hardware scanner or only the camera? Both affect REQ-15.
- **NFR-2 needs a security sign-off.** An offline device holds customer site data, signatures, photos and personal names, with no app-level encryption. Remote wipe also needs connectivity, which is the very situation REQ-03 plans for.
- **REQ-05 is vague.** There is no latency target and no definition of "working hours" for PC-1, for example night call-outs.
- **REQ-17 needs the legal confirmation attached.** "Legal confirmed in March" has no reference, and its scope should be checked against regulated or high-security customers.
- **REQ numbering has gaps** (02, 04, 06, 09, 10 and others). Confirm nothing was dropped between versions.
- **NFR-3's 99.5% is vague.** It covers 06:00 to 22:00 for the backend only. Confirm that is what the business expects.

## What is solid

- **REQ-12** (follow-ups via request, not technician-created work orders) matches the research, where about 2% of jobs produce field-originated work.
- **NFR-5** (photo compression and upload order) is reasonable.
- **The problem statement and baselines** are specific and usable.
- **The offline-first direction** is right, given 87% average connectivity and 61% for the worst technician.
- **Part master data** is small enough to cache, as the integration notes show.

## Suggested path before the holidays

1. **Location (owner: product, HR/legal, works council).** Rework REQ-21, REQ-24 and "nearest vans" to fit PC-1 to PC-3.
2. **Edit ownership (owner: product with dispatch leads).** Write the field-ownership, completion and reassignment rules.
3. **Parts lookup (owner: solution engineering, with the ERP vendor if needed).** Agree the async and cached lookup target.
4. **Scope and estimate (owner: product and engineering lead).** Replace REQ-30 with a deep link, add the missing epics, and re-estimate.
5. **Re-review.** Hand the revised PRD over as v1.4 once those are in.