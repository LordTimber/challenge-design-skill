# Review of RFC section 4 (feed serving)

I took ADR-014 as settled and reviewed only section 4. Three findings could cost you the grant or breach policy, so they need fixing before the 12th. Three smaller ones follow.

## Must fix

**1. The caching setup cannot meet the grant's 30-second freshness requirement (4.2, 4.3).**
- The grant requires header timestamps no more than 30 s old at retrieval, and 4.2 sets the timestamp at write time.
- Snapshots are written every 15 s, and `Cache-Control: public, max-age=45` lets the CDN serve a copy for up to 45 s.
- A copy fetched just before a new write can therefore be up to 15 + 45 = 60 s old when a consumer gets it. That is double the limit, and it is a design flaw, not an edge case. The average served age is already about 30 s.
- Fix: drop `max-age` to 5 s or less, and consider writing snapshots every 10 s. The worst case becomes roughly 15 to 20 s. Request collapsing at the CDN keeps origin load trivial for static objects, so the 45 s figure buys you nothing.
- Don't use `stale-while-revalidate` on these feeds, because it adds back staleness.

**2. The `vehicle.label` field puts employee identifiers in a public feed (4.5).**
- The label carries the run number plus the operator badge number, and the RFC itself says badge numbers are the ones printed on operator name tags.
- That identifies individual employees. It violates Open Data Policy section 3, which your own Goal 3 in section 1 quotes. The 24-hour snapshot archive would also hold it.
- Fix: publish only the fleet number, or the fleet number plus run number, as the label.
- Give dispatch and the supervisor tablets a separate access-controlled internal variant. Job (d) can emit it from the same data, so it costs little. Saving effort on a second feed is not a good enough reason to publish this publicly.

**3. Monitoring would not detect a grant breach, and the compliance evidence is too thin (4.2, 4.6).**
- The on-call page triggers at a header age over 90 s, three times the 30 s limit. The feed could be out of compliance for 60 s or more with no alert.
- The check fetches from origin, not through the CDN, so it never sees the staleness that finding 1 describes. It should fetch through the edge, as a consumer does, and alert on age above about 25 s.
- Snapshots are kept for 24 hours, but the grant's compliance report is quarterly. Keep a per-minute age metric or the CDN logs for the full reporting period. Store or sample the snapshots themselves only if the grant requires it.

## Should fix

**4. The API-key requirement is confirmed for the wrong thing (4.4).**
- Google, Apple and Transit confirmed they can fetch keyed URLs during static-GTFS onboarding. Realtime ingestion is a different path, so get written confirmation for the three GTFS-RT feeds.
- Also check that the grant terms and the open-data policy allow gated access to a feed you are required to "publish".
- The edge key check against a key-value store is a runtime dependency in the read path. That contradicts 4.3's claim that nothing sits there that can take the endpoints down. Decide what happens when the store is unavailable. Failing open is the safer default.

**5. The header timestamp understates data age (4.2).**
- Setting `header.timestamp` at write time is compliant on paper. The data underneath is older: up to 20 s from the AVL reporting interval plus about 5 s of processing.
- Be ready to say so if the committee asks how "fresh" the vehicle data really is.

## Fine as written
- Full-dataset feeds only, and three separate endpoints.
- Static objects served through a CDN.
- Alerts exported every 60 s.
- Occupancy omitted where APC is not fitted.

## Outside what you asked me to review
Section 5 looks like the bigger risk to the 1 September 2027 deadline. Phase 2 assumes two engineers starting in April, but HR's median time-to-fill is 5 months from a posting that doesn't start until December to January. I did not review it further.