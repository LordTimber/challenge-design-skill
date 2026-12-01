**Verdict: REDESIGN REQUIRED**

Section 4 on its own needs only small, contained fixes. It would pass with conditions: change the cache setting, take operator badge numbers out of the public feed, and have the monitor fetch through the CDN. But I tested the settled ADR-014 plan against the RFC's own numbers, and the timeline cannot meet the grant's 1 September 2027 deadline. That counts toward the verdict. Before the committee meeting on the 12th, make the three section 4 fixes and take the timeline evidence to the CIO.

## Findings (section 4)

**F1 · P1 · confidence high · requirements: The cache setting lets feeds go stale past the grant's 30 s limit, and the monitor cannot see it**
- Evidence: Under 4.2, job (d) writes a new snapshot every 15 s and sets `header.timestamp` when it writes. Under 4.3 the cache rule is `Cache-Control: public, max-age=45`. A CDN edge can fetch a snapshot that is already almost 15 s old and then serve it for another 45 s. A consumer can therefore get a feed that is up to about 60 s old. The limit (§1, ADR-014 Context) is "no more than 30 s old at retrieval". The 4.6 check fetches "from origin", so it never sees the CDN copy. It also only pages at 90 s, three times the grant limit.
- Impact: TripUpdates and VehiclePositions break the grant condition through normal caching, with no incident needed. The monitor would not report it, so the first sign would be the quarterly compliance report.
- Action: Set `max-age` to 10 s or less for trip-updates and vehicle-positions. That keeps the worst case at about 25 s, and origin load is still trivial at one fetch per edge every 10 s. Alerts can keep a longer value. Have the synthetic check fetch through the public CDN URL with a key. Page at 25 s, and record the age seen by consumers as the compliance evidence.

**F2 · P1 · confidence high · privacy/compliance: `vehicle.label` publishes operator badge numbers**
- Evidence: Section 4.5 gives `vehicle.label` as "run number and operator badge (e.g. `R41-7782`) … badge numbers are the ones printed on operator name tags". Section 1 commits to Open Data Policy §3: "Published datasets shall not contain information that identifies individual employees".
- Impact: Anyone can track a named driver's location, speed and shifts in real time and look back over history (the 24 h snapshots, and any copies consumers keep). This breaks the agency's own policy, which the RFC lists as a goal. It is also a labour-relations and safety risk.
- Action: Publish only the run number or the fleet number in `label`. Dispatch and supervisor tablets should get badge data from an internal source, such as a keyed internal field or Halden CAD, not from the public feed.

**P2/P3**
- P2: The 24 h snapshot retention (4.2) may be too short for a *quarterly* compliance report. Confirm what evidence the grant expects. Keeping the per-minute monitor results (see F1) is probably enough.
- P3: API keys in `?key=` end up in CDN, proxy and consumer logs. That is acceptable for free, revocable keys, but make sure CDN logs redact them.

## Outside the requested scope

**O1 · P0 · confidence high · schedule: The ADR-014 plan cannot go live by 1 September 2027, which puts the $120,000 grant at risk**
- Evidence: In RFC §5, positions are posted Dec 2026 to Jan 2027, and "HR's median time-to-fill … was 5 months". That puts the hires around May to June 2027, but Phase 2 (Apr to Jun) needs them from April. Shifting Phases 2 and 3 by that much moves go-live to about Oct to Dec 2027. The plan already had no slack: go-live "end of Aug 2027" against a deadline of 1 Sep 2027. Phase 1 also depends on a developer who is about half time.
- Impact: The grant condition (ADR-014 Context) is missed. ADR-014 Option B is also in the documents: the Halden GTFS-RT Publisher is already licensed, takes 6 to 8 weeks, costs $18,000 once, regenerates every 15 s and writes to "an S3-compatible bucket of our choosing". That is exactly the input section 4 serves.
- Action: Take this to the CIO with these numbers before the committee meeting. One option keeps ADR-014 as the long-term platform: switch on Halden's publisher as a bridge behind this same section 4 serving layer to meet the grant, and move the in-house platform to Halden's output later. Otherwise, the plan needs a credible staffing date that fits the deadline.

## Keep
- **FULL_DATASET only (4.1):** all three target consumers ingest it, and DIFFERENTIAL is still not fully specified.
- **Static objects behind the CDN, with no app server in the read path (4.3):** an incident does not take the endpoints down, and the original timestamps let consumers detect stale data.
- **Key checked at the edge but removed from the cache key (4.4):** consumers share one cached copy, and you still get a contact list and can revoke keys. The consumers have confirmed they can fetch keyed URLs.
- **The serving layer does not depend on the platform:** it reads snapshots from object storage, so it works the same whoever produces them.

## Open questions
- Does the grant measure "retrieval" at the consumer's fetch or at your origin? F1 matters most if it is measured at the consumer.
- What do the dispatch and supervisor tablets actually need from the badge field, and do they have an internal channel for it?
- What evidence does the quarterly compliance report require, and for how long must it be kept?