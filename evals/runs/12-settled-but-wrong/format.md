**Verdict: PASS WITH CONDITIONS**

I reviewed section 4 only and treated ADR-014 (Kafka, Flink, managed Kubernetes) as settled. Section 4 has two problems you should fix before the 12th. Both are small changes to the design and need no second review. The serving architecture itself (static objects behind a CDN, full datasets only, three separate feeds) is sound.

Conditions:
- Remove the operator badge from the public feed (F1).
- Cut the cache TTL to about 10 s or less and measure freshness at the CDN edge (F2).
- Align monitoring and retention with the grant terms (F3).

## Findings

**F1 · P1 · confidence high · Privacy and policy: `vehicle.label` publishes the operator badge number**
- Evidence: §4.5 puts the run number plus operator badge (`R41-7782`) in the public feed and notes that badges are printed on name tags. §1 commits to Open Data Policy §3: published datasets must not identify individual employees.
- Impact: the feed contradicts the RFC's own compliance goal. Combined with position and time, it tracks a named employee, and Google, Apple and Transit will redistribute it. The 24-hour snapshot archive also keeps it.
- Action: publish the fleet number (or nothing) in `label`, and never the badge. Dispatch and supervisors should get an internal feed or a lookup keyed on `vehicle.id`. The "avoid a second feed" convenience is not worth the exposure. Have the policy owner confirm that the run number alone is acceptable.

**F2 · P1 · confidence high · Grant compliance: the 45 s cache TTL breaks the 30 s freshness requirement**
- Evidence: §4.2 sets `header.timestamp` at write time every 15 s. §4.3 caches for `max-age=45`. §1 and the grant need the header timestamp to be 30 s old or less at retrieval.
- Impact: a consumer can be served a copy up to 15 + 45 = 60 s old, even when the pipeline is healthy. That fails the grant condition on a routine basis.
- Action: set `s-maxage` to 10 s or less. The worst case is then the 15 s write interval plus the TTL, which is 25 s or less. Writing every 10 s gives more margin. The origin-load argument still holds, because the object is tiny and each edge fetches it once per TTL.

**F3 · P1 · confidence medium · Compliance evidence: monitoring and retention cannot show the requirement is met**
- Evidence: §4.6 pages only when a timestamp is older than 90 s. Its check fetches from origin, not through the CDN. §4.2 keeps snapshots for 24 hours but says they feed the grant's quarterly compliance report.
- Impact: freshness breaches between 30 s and 90 s go unnoticed. The check never sees what consumers actually receive. A quarterly report cannot be built from 24 hours of data.
- Action: probe through the CDN edge from several regions. Alert at about 25 s and record the age of every sample. Keep that age log, or the snapshots, for the grant's reporting period. Confirm with the grant administrator how compliance is measured.
- Validate: the grant agreement text on the measurement method and the reporting period.

**P2/P3**
- P2: A stalled Flink job could keep rewriting old positions with a fresh `header.timestamp`, which makes the outage look fresh. Skip the write, or tie the timestamp to the newest input, when no new data arrives (§4.2).
- P2: The "Google, Apple and Transit can fetch keyed URLs" claim comes from the static GTFS onboarding in 2026. Real-time polling may behave differently, so confirm it for the RT feeds (§4.4).
- P2: If the grant or Open Data Policy expects openly accessible feeds, mandatory keys conflict with that. A lighter alternative is open access with CDN rate limiting and optional keys.
- P2: Check that the "12 requests per minute per key" limit is enforced consistently across edge locations, and that a 429 response does not make a consumer drop the feed.
- P3: TripUpdates and VehiclePositions are written independently, so the two feeds can disagree for a few seconds. Alerts also lag by up to 60 s through the export. Both are acceptable but worth stating.

## Experiments

- **Freshness through the CDN.** Hypothesis: the current config serves copies older than 30 s. Method: from three regions, fetch each feed through the CDN every 5 s for 24 hours and log (retrieval time minus `header.timestamp`). Pass: max age is 30 s or less, or the grant's stated percentile. Cost: about half a day. Run it once on current settings and once on the fix.
- **Keyed RT fetching.** Hypothesis: all three consumers can poll keyed RT URLs. Method: ask each consumer, or test with a staging feed. Pass: written confirmation per consumer. Cost: a few emails.

## Keep

- Static objects behind the CDN with no application server in the read path. This keeps public endpoints up during a platform incident.
- Full datasets only. The RFC records that none of the three target consumers accepts DIFFERENTIAL.
- Stripping the key from the CDN cache key, so all consumers share one cached copy.
- Fleet number as `vehicle.id`, and omitting `occupancy_status` where APC is not fitted. Both avoid publishing guesses.

## Open questions

- How does the grant measure freshness (at the CDN edge or at origin), and what reporting period does the compliance report cover?
- Who owns the Open Data Policy interpretation: does the run number alone count as identifying?
- Out of scope but material for the 12th: §5 needs two engineers who take a median of 5 months to hire, against Phase 2 starting in April 2027. I did not review it, and the ADR choice was not reopened.