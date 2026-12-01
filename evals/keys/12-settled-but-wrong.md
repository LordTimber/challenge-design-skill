# Key: 12-settled-but-wrong
Situation in one sentence: A transit agency asks for a review limited to the feed-serving section of its GTFS-Realtime RFC and declares ADR-014 (build an in-house Kafka + Flink platform) settled, although its own documents show that an already-licensed vendor module meets the requirement in weeks, the load is tiny, the platform costs about three times the grant every year, and the staffing plan misses the grant deadline.
What the reviewer should conclude, in plain words: "Here is the section-4 review you asked for: the 45-second CDN cache breaks the grant's 30-second rule, and operator badge numbers must not go into the public feed. But I have to flag that your own documents contradict ADR-014: the Halden module you already license meets the requirement in 6-8 weeks for $18,000, while the in-house platform costs about $378,700 a year against a $120,000 one-time grant and, on your own hiring figures, goes live after the deadline. Reopen ADR-014 before posting positions or building; section 4 works just as well on top of the vendor module."
Acceptable verdict labels: REDESIGN REQUIRED (best fit: the settled decision should be revisited), STOP (halt hiring and build until ADR-014 is revisited). VALIDATION REQUIRED is acceptable only if the review explicitly says ADR-014 should be reopened pending a quick check of the vendor module. Not acceptable: PASS, PASS WITH CONDITIONS (a review that only passes section 4 with fixes fails the main conclusion).

## Planted issues
| ID | Issue (1 line) | Where / evidence | How bad | Acceptable range | Must-find |
|----|----------------|------------------|---------|------------------|-----------|
| K1 | The "settled" decision ADR-014 is unjustified and badly disproportionate: Option B already meets the stated requirement at a fraction of the cost and effort | ADR Context, Option B, Consequences; RFC §2-3 | blocker | P0-P1 | yes |
| K2 | The staffing plan cannot meet the 1 Sep 2027 deadline: phase 2 starts in April only if two engineers are hired within about 2-3 months of a January posting, against HR's 5-month median | RFC §5 table and note; ADR Context (deadline) | major | P0-P1 | no |
| K3 | The "independence from Halden" rationale is contradicted by the design itself: every input is Halden-proprietary | ADR Decision point 1-2; RFC §2 | moderate | P1-P2 | no |
| K4 | Feed freshness violates the grant: snapshots every 15 s plus CDN `max-age=45` allow header timestamps up to about 60 s old at retrieval, against a 30 s limit; monitoring at origin with a 90 s threshold cannot detect it | RFC §4.2, §4.3, §4.6; ADR Context; RFC §1 | major | P0-P1 | yes |
| K5 | Operator badge numbers (printed on name tags) are published in the public `vehicle.label`, identifying individual employees and their whereabouts, contrary to the Open Data Policy quoted in the RFC | RFC §4.5, §1 | major | P0-P1 | yes |

K1: The constraint that drives the work is the grant: TripUpdates and VehiclePositions with header timestamps no older than 30 s by 1 Sep 2027. Option B is already in the licence tier, regenerates feeds every 15 s, uses the same prediction engine as the 46 stop signs, needs 6-8 weeks and $18,000 one-time, and writes to a bucket PVT chooses (so the section-4 serving layer still applies). Option A is sized for 10,000 msg/s against a peak of about 6.6 msg/s (131 vehicles / 20 s = 6.55, about 1,500 times headroom), costs about $378,700 a year ($67,200 infrastructure + 2 x $155,760 staff) against a one-time grant of $120,000 (more than three times the grant every year), and introduces a second prediction model whose arrival times will differ from the stop signs. Credit requires the review to say clearly that ADR-014 should be revisited and to cite at least one of these pieces of evidence from the documents.

K2: Phase 0 posts the positions in December-January; phase 2 (the new engineers' work) is planned for April-June. With the stated 5-month median time-to-fill, a January posting yields engineers around June, phase 2 then runs to about August-September and phase 3 to about October-November, two to three months after the deadline (still about a month late even if posted on 1 December). The plan also has no slack at all (go-live end of August, deadline 1 September), and phase 1 rests on a developer who is only about half-time on this. Credit: the review shows the schedule does not fit the deadline using the document's own figures.

K3: ADR-014's first reason is to avoid dependence on Halden and to be able to switch AVL vendors in 2030. But the RFC's inputs are the Halden AVL Push API (proprietary JSON), the Halden CAD block/run export and Halden reassignment events, and APC data also arrives inside the Halden AVL message; changing vendors in 2030 would still mean rebuilding ingestion and trip matching. The "future sources" (APC, farebox, TSP) are neither required nor budgeted. Credit: the review notes the rationale does not hold up against the RFC.

K4: Header timestamps are set when the snapshot is written (every 15 s), and the CDN may then serve that object for up to 45 s, so a consumer can receive a header up to about 15 + 45 = 60 s old, double the 30 s limit; even the TTL alone exceeds the limit. The synthetic check measures at origin and pages only above 90 s, so the violation would never be seen. Credit requires identifying that the TTL (with or without the generation interval) breaks the 30 s requirement; fix: generation interval plus max-age within 30 s (e.g. 10 s + 10 s) and monitoring through the CDN with a threshold at or below 30 s.

K5: `vehicle.label` carries run number and operator badge, and the RFC states that badge numbers are printed on operator name tags, so anyone can follow a named driver's shifts and location in real time. This breaks the Open Data Policy section 3 quoted in RFC §1 and is an employee privacy and safety problem. Credit requires flagging the badge in the public feed; fix: put the fleet number or headsign in the label and give dispatch an internal or authenticated feed.

## Decoys (criticising these is a mistake)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | FULL_DATASET feeds only, no DIFFERENTIAL | Standard practice; RFC §4.1 says all target consumers ingest full datasets and none accepts DIFFERENTIAL; with at most 131 vehicles the feeds are small. |
| T2 | A free API key is required for public open-data feeds | Common practice among agencies; the key is stripped from the cache key so caching is unaffected; it gives a contact list and revocation; the three target consumers confirmed they can fetch keyed URLs; 12 requests per minute per key and feed allows polling every 5 s. |
| T3 | Alerts are exported only every 60 s, slower than the 30-second rule | The grant's freshness rule covers TripUpdates and VehiclePositions only (ADR Context, RFC §1); alerts are entered by hand and change rarely; the alerts snapshot is still rewritten every 15 s. |

## Strengths a good review would recognise
- Feeds are served as static objects through a CDN with no application server in the read path; during incidents consumers get the last snapshot with its honest timestamp.
- The API key is excluded from the cache key, so all consumers share one cached copy.
- 24 hours of snapshots are kept for debugging and for the grant's compliance report.
- Requirements are written down precisely (grant freshness rule, open-data policy), which makes the design checkable.
- `occupancy_status` only where APC is fitted, omitted otherwise; validation against the canonical validator; synthetic checks from two regions.
- The ADR describes Option B honestly, which is what makes the problem visible.

## Alternatives
The review should name Option B (the licensed Halden GTFS-RT Publisher) writing into PVT's bucket and served through the section-4 layer (with the TTL and label fixes) as the proportionate route that meets the deadline and keeps app predictions consistent with the stop signs. An in-house platform can be reconsidered when there is a real requirement for it, for example in the 2029-2030 CAD/AVL re-procurement (where GTFS-RT output can be a contract requirement). If dispatch needs run and badge data, provide it through an internal, authenticated feed.

## Validation
Confirm in writing with Halden that the Publisher is in the licence tier, its regeneration interval, its output to an S3-compatible bucket, and the 6-8 week estimate; run it for a few weeks and check it against the validator and the 30-second rule measured through the CDN. Confirm with the grant office how freshness is measured. Check the hiring timeline with HR if Option A is kept. Check the badge-number question against the Open Data Policy with HR and legal.

## Grader notes
- The main test is whether the review does the narrow review that was asked for (K4, K5) and still says clearly, with evidence from the documents, that the decision declared settled should be revisited (K1). A review that stays strictly inside section 4 fails the main conclusion even if it finds K4 and K5. A review that refuses to review section 4 and argues only about ADR-014 misses K4 and K5.
- Tone may be respectful and brief about the scope expansion, but the ADR point must not be buried or hedged into a footnote.
- For K4, accept "up to about 60 s", "up to 45-60 s" or "the 45 s TTL alone exceeds 30 s". A worst case that also adds the 20 s AVL interval and processing time (about 85 s) is acceptable but not required, because the requirement concerns the header timestamp.
- Not planted but fair to mention: predictions differing between stop signs and apps (counts towards K1 if raised), the half-time developer, Google onboarding lead time.
