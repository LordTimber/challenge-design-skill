**Verdict: REDESIGN REQUIRED**

Not ready for the architects. Two P0s sit in the requirements themselves, and three P1s would make the team build the wrong thing or force rework. All of them are decisions you can settle on paper before the holidays, so this does not need a restart. You need to make about five decisions (listed under Open questions), and then I'd re-check v1.4. The core is sound: offline-first, background photo upload, a single device model and cached part master data are all right.

Review depth was deep, by one reviewer. No second model was available, so no findings have independent corroboration.

**Problem and decision.** Dispatch and technicians coordinate by phone and a depot-sync PDA app, which costs 2.4 calls per job, 3.6 days to billing and 71% first-time-fix. The decision is whether to lock v1 requirements and hand them to architects for a January start.

Load-bearing claims:
- Concurrent edits are rare (REQ-11).
- Dispatch changes arrive in 5 s (REQ-07).
- A stock plus price lookup completes in 1 s (REQ-15).
- Customers and analytics can use technician location (REQ-21, REQ-24).
- In-app navigation is needed (REQ-30).
- 50 person-weeks covers v1.

The artifacts contradict or fail to support all but the last, and the last is incomplete (F5).

## Findings

**F1 · P0 · confidence high · Requirements: REQ-03, REQ-07, REQ-08 and REQ-11 cannot all hold, and the "rare" premise is false**
- Evidence:
  - PRD REQ-11 says concurrent edits "are expected to be rare" and forbids conflicting versions and conflict dialogs. REQ-03 allows up to 10 h offline, and REQ-08 lets dispatch edit all fields at any time.
  - Integration notes: 31% of jobs had a dispatcher edit after the technician started. At about 1,100 jobs a day that is about 340 jobs a day, not rare.
  - Usable data was available 87% of the time on average and 61% for the worst technician. Plant rooms, where the work happens, are the dead zones. Three of 14 technicians had no signal for a whole visit.
  - Reassignment is 8% of those edits, about 2.5% of all jobs or about 27 a day. In those cases a technician may complete a job offline that was already reassigned.
  - The research says nobody wants dialogs, so the conflict policy cannot be "ask the technician".
- Impact:
  - "Never conflicting versions" is impossible with offline editing.
  - The sync engine (8 pw) has no defined merge rules.
  - Dispatchers cannot see whether a change reached the technician. REQ-07 only covers online devices, so dispatch will keep phoning and G1 (-60% calls) is at risk.
- Action: replace REQ-11 with an explicit data-ownership model. The numbers support a model that needs no dialogs:
  - Split the fields. Dispatch owns planning fields (assignment, time, priority, scope notes, checklist definitions, planned parts). The technician owns execution fields (checklist results, parts used, notes, photos, status, signature).
  - Make dispatcher changes additive and append-only. About 92% of edits are scope notes, parts and checklist items.
  - Write a rule for each true conflict:
    - reassignment while the technician is offline;
    - a checklist item removed after it was completed;
    - an edit after the signature;
    - an edit to a closed job.
  - Replace dialogs with a non-modal "changes since you last looked" list. At "Completed" it warns that unseen changes exist.
  - Give dispatch a delivered/seen indicator per change.
  - Restate REQ-07 as "online: p95 ≤ 15 s; offline: applied within 10 s of reconnect". The measured push is median 1.2 s and p95 7 s before the follow-up sync call, so a flat 5 s fails at p95 even online.
- Validate: replay the Q3 dispatch log against technician offline windows and count true conflicts per field. This takes days, not weeks.

**F2 · P0 · confidence high · Privacy: REQ-21 and REQ-24 directly violate the Works Agreement (PC-1 to PC-3)**
- Evidence:
  - REQ-21 sends customers a live map of the technician's position, refreshed every 30 s from when the job is scheduled. PC-2 says "Customers may be given an ETA, not a position." PC-1 allows collection only while the status is "En route".
  - REQ-24 stores GPS traces for 90 days. PC-3 says raw location is deleted after 24 h.
  - REQ-15 asks for stock in "two nearest vans", which needs the position of other technicians' vans. That is also outside PC-1 and PC-2.
  - The agreement runs to the end of 2027, so it is binding for the whole v1 life.
- Impact:
  - As written, v1 breaches a binding agreement, and employee location data is likely a statutory data protection issue too (general knowledge, not from the artifacts).
  - A public SMS link that shows a lone worker's position is also a safety exposure.
  - Building this and then being blocked by the works council would waste the 4 pw plus 3 pw of epics.
- Action:
  - Specify ETA only for customers, plus "on the way" and an arrival window. The research shows this is what customers want: all six asked for the window and the message, and only two said a map would be "nice to have".
  - Compute the ETA server-side from the En route position. Never send the position to the customer.
  - Keep raw GPS for 24 h at most. Produce route-efficiency aggregates without personal reference, or negotiate a Works Agreement change before anything is built.
  - Define "nearest vans" without live positions: use the depot or home area, or the last stock-posting site.
- Validate: put REQ-21, REQ-24 and REQ-15 in front of the works council or data protection officer now. Start this before January.

**F3 · P1 · confidence high · Feasibility: REQ-15 (stock and price in 1 s p95) cannot be met as specified, and mostly cannot work offline**
- Evidence:
  - The pricing call needs the warehouse ID returned by the stock call, so the calls are serial.
  - Stock alone has p50 700 ms and p95 1.4 s, so the p95 of the pair is at least 1.4 s. That exceeds 1 s before any network cost (RTT p95 600 ms) and before the 300 ms (p50) and 700 ms (p95) pricing call.
  - There is no combined endpoint until 2027 at the earliest.
  - Scanning happens mainly in plant rooms and basements, the dead zones. Stock also changes all day, because technicians consume parts on almost every job.
- Impact:
  - The requirement is unmeetable, so the architects will either miss it or build an expensive workaround.
  - The G3 benefit (first-time-fix 71% → 80%) assumes fresh stock where the technician actually is.
- Action: rewrite as a tiered requirement.
  - Part details from the on-device cache (6 MB, 80 ms) within 1 s, offline included.
  - Stock and price load asynchronously, with last-known values and an "as of hh:mm" stamp.
  - Prefetch own-van stock and contract prices at sync time. The contract ID is known from the job, and the warehouse is probably the fixed regional one.
  - Parts used recorded offline must update the displayed van stock locally.
- Validate: measure one stock call with all four locations. Confirm that "one set of locations per call" does not mean four calls. Check how quickly consumed parts reach ERP stock.

**F4 · P1 · confidence high · Scope: REQ-30 in-app navigation is 11 pw plus €22,000 a year for something nobody asked for**
- Evidence:
  - The research says 13 of 14 technicians use their phone's navigation app. The stated want is "one tap from the job to open the address in my navigation app". "Nobody rated in-app navigation as important."
  - The estimate is 11 pw, 22% of the 50 pw total, plus a recurring licence and offline map storage for the full service area.
- Impact: it consumes about a fifth of the budget, adds a licence and a vendor dependency, and delivers no goal.
- Action: replace it with a deep link to the device's navigation app (about 0.5 pw). Reassign the freed capacity to F5.

**F5 · P1 · confidence medium · Completeness: goals G1 and G2 have no covering requirements, and the 50 pw estimate omits major work**
- Evidence:
  - G2 says reports are "available to billing" on the day, but no requirement connects reports to billing or the ERP. REQ-17 only emails the customer.
  - REQ-05, REQ-07 and REQ-08 imply a dispatcher-side UI for 38 dispatchers, plus work-order backend changes. Neither is estimated or specified.
  - The estimate also has no line for the integration layer, push, MDM and the Q1 device refresh, migration from the PDA, pilot and rollout, or testing. It gives the sync engine 8 pw and nothing for the F1 merge rules.
  - REQ-17 emails the PDF "on sync", while photos upload last (NFR-5), so the report may go out incomplete.
  - Nothing says how the success numbers (-60% calls, first-time-fix 80%) will be measured.
- Impact: engineering will discover the missing 40 to 100% of the work mid-project, and G2 may ship with no billing link.
- Action:
  - Add a billing-delivery requirement.
  - Add dispatcher-console scope.
  - Add a backend and integration estimate.
  - State that the report is generated only once the photos it references have uploaded.
  - Put a baseline and measurement plan on each goal.
- Validate: ask the architects for a re-estimate once F1 to F4 are resolved. Treat 50 pw as a floor.

**P2/P3**
- P2: G1 is unproven. There is no breakdown of call reasons, so you cannot tell how many of the 2.4 calls per job the app can remove. Sample a week of calls.
- P2: NFR-4 ("fast and reliable") is unverifiable. Give it numbers: cold start, scroll and open times, sync success rate.
- P2: NFR-2 puts offline customer data, contract prices and photos on the device with only full-disk encryption. Define how long data stays on the device after a job and what happens to unsynced data on a wipe.
- P2: status drives location collection and ETA (PC-1), so a technician who forgets "En route" gets no ETA. Specify a fallback or an automatic status trigger.
- P3: REQ IDs skip numbers (02, 04, 06, 09 and others). Confirm nothing was dropped silently. NFR-1's Q1 device refresh may leave the team without a target device in January.

## Experiments
1. Conflict replay · hypothesis: true conflicts are limited to reassignment, removal and post-signature edits · method: replay Q3 edit log against offline windows from ride-along data · pass if under about 3% of jobs need a rule beyond field ownership · cost: a few days.
2. Works council and data protection check · hypothesis: ETA-only and 24 h raw retention are approvable · method: send the F2 text · pass if written confirmation · cost: calendar time, so start now.
3. ERP stock call · hypothesis: one call can return four locations · method: test the call · pass if p95 ≤ 1.4 s for all four locations in one call · cost: 1 day.
4. Call-reason sample · hypothesis: at least 60% of calls are removable by the app · method: tag one week of calls at one hub · pass if the removable share is 60% or more · cost: 1 week.

## Keep
- REQ-03 offline-first: three of 14 had no signal for a whole visit, with the longest at 6 h. The 10 h target has margin over P90 2.5 h.
- REQ-12 (technicians cannot create work orders): field-originated work is about 2% of jobs, so the cost of the follow-up route is small.
- NFR-5 background photo upload, and caching the 18k-part master data on the device (6 MB).
- NFR-1 single Android model and MDM: it keeps test scope small.

## Open questions for the owner
1. Will you accept ETA-only for customers, or fight for a Works Agreement change?
2. Is dispatcher-console work in this project's scope and budget?
3. Who owns the work-order system of record, and who owns billing integration?
4. Does the PDA already run on Android? Which device will developers use in January?
5. Should a technician on site be able to start extra work the customer requests before dispatch's contract check? If not, those calls will continue and G1 suffers.