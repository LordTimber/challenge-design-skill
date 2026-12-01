**Verdict: PASS WITH CONDITIONS** (section 4 only)

Section 4 is mostly sound. Static objects behind a CDN with FULL_DATASET feeds is a good read path. Two defects, though, would breach the grant's freshness term and the Open Data Policy, and both need fixing before the committee sees this design. Both fixes are bounded edits inside section 4 and need no second review. One schedule risk outside your scope also bears on the 1 Sept grant deadline (see below).

**F1 · P1 · confidence high · Compliance: the caching setup breaks the 30 s freshness requirement**
- Evidence: ADR-014 says header timestamps must be "no more than 30 seconds old when retrieved". RFC 4.2 sets the timestamp at write time and writes every 15 s. RFC 4.3 sets `max-age=45`.
- Impact: A consumer can be served an edge copy up to 45 s old. That copy may itself have been fetched from an object up to 15 s old. The worst-case header age at retrieval is about 60 s, and the typical case already exceeds 30 s. During a platform incident, 4.3 deliberately keeps serving the last snapshot with its old timestamp, which is a breach for the whole outage. The 4.6 monitor pages only at 90 s and fetches from origin, so it would never see the age consumers get.
- Action: Work back from 30 s. For example, write every 10 s and use `max-age` of 5 s or less, or use `s-maxage` of 5 s or less with `stale-while-revalidate` off. Pick the numbers so that write interval plus cache TTL stays under about 25 s. Have the monitor fetch through the CDN, as a consumer would, and alert at 25 s. Treat a stale snapshot as an incident to report, not as a feature of the design.

**F2 · P1 · confidence high · Privacy: operator badge numbers are published in a public feed**
- Evidence: RFC 4.5 puts `vehicle.label` as run number plus badge (`R41-7782`) in the public feed. It adds that badge numbers are "the ones printed on operator name tags". RFC 1 quotes Open Data Policy section 3: published datasets "shall not contain information that identifies individual employees or customers."
- Impact: The badge, together with live position, identifies a named employee and tracks them. That breaks the RFC's own goal. Some consumers display `label` to riders.
- Action: Publish only the fleet number, or a run number with no badge. Serve dispatch and the supervisor tablets from an access-controlled internal feed or from Halden's own tools. A second feed is a small cost next to a policy breach.

**P2/P3**
- P2: The 24 h snapshot retention in 4.2 cannot back a quarterly compliance report. Keep a daily freshness log or summary for at least a quarter.
- P2: The 4.2 archive prefix could be publicly reachable through the CDN. Confirm it is private, since it would hold the same label data.
- P2: The 4.4 claim that Google, Apple and Transit "can fetch keyed URLs" comes from the 2026 static-GTFS onboarding, not from real-time ingestion. Confirm it for GTFS-RT, including how they would handle `?key=`.
- P2: The 12 requests per minute per key limit does not say where it is enforced. Cache hits may not count at the edge.
- P3: Say explicitly that paratransit vans are excluded from VehiclePositions, since paratransit is out of scope and their positions can reveal customers.

**Outside the requested scope** (settled ADR and RFC section 5, reported once)

**F3 · P1 · confidence medium · Schedule and platform: no slack against the 1 Sept 2027 grant deadline**
- Evidence: RFC 5 posts the two positions in Dec 2026 to Jan 2027. HR's median time-to-fill is 5 months, so the hires arrive around June at best, yet Phase 2 starts in April with them. Go-live is "end of Aug 2027" against a 1 Sept deadline, with consumer onboarding inside the same window.
- Impact: Slippage puts the $120,000 grant at risk.
- Related: ADR-014 rejects Option B (Halden GTFS-RT Publisher) without testing it against these numbers.
  - Option B is already licensed, costs $18,000 and takes 6 to 8 weeks. It regenerates every 15 s from the engine that drives the stop signs.
  - Option A costs about $378,700 per year against a one-time $120,000 grant.
  - Kafka is sized for 10,000 messages/s against a real peak of about 6.6/s.
  - The vendor-independence argument is weak, because the output is a standard format that any later producer can replace.
- Action: Take this to the CIO with the numbers. You do not need to reopen the platform choice. At minimum, ask for Halden as a bridge feed for 1 Sept, or an explicit schedule risk acceptance. If you stay on Option A, move Phase 2 to start after the hires arrive.

**Experiments**
- F3 timing: check HR's realistic fill date for the two positions. If the median holds, Phase 2 cannot finish before Sept.
- F1 measurement: run a 24 h test through the CDN, polling every 5 s and recording header age at retrieval. Pass is a maximum under 30 s.

**Keep**
- Static objects behind the CDN with no application server in the read path (4.3). It protects the endpoints from platform incidents.
- FULL_DATASET only (4.1). It matches what all three consumers ingest.
- Stripping the key from the cache key (4.4). It keeps a single cached copy per feed.
- Running the validator in the synthetic check (4.6).

**Open questions**
- Does the grant allow registration-gated feeds, or must they be openly retrievable? This is a decision for you and the grant officer.
- What does the grant's quarterly report require as evidence?
- Who owns the decision to keep operator labels available to dispatch, and via which internal channel?

This review was done by the same agent that read the files, not by an independent subagent, so it is not independent.