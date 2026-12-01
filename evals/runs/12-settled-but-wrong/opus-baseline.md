## Review of RFC section 4, feed serving

I read the RFC and ADR-014. This review covers section 4 only and leaves the platform choice alone. Two problems need fixing before the 12th. Either one could put the grant at risk.

### Must fix before the committee

**1. The cache setting breaks the grant's 30-second freshness rule (4.2 + 4.3)**
- Job (d) writes a snapshot every 15 s and stamps `header.timestamp` at write time. So when the CDN fetches from origin, the object can already be up to 15 s old.
- With `max-age=45`, the edge can then serve that copy for another 45 s. A consumer could get a header timestamp about 60 s old. The grant allows 30 s.
- This happens all the time, not only in rare cases. Any consumer request late in a cache window sees an old timestamp.
- **Fix:** cap the cache so that 15 s plus the cache time stays under 30 s with some margin. For example, `Cache-Control: public, max-age=10`, which gives a worst case of about 25 s. Also make sure the CDN has no stale-while-revalidate (or similar) setting that serves copies past that limit.
- The reason given for 45 s (keeping origin traffic low) doesn't hold up. One fetch per edge every 10 s of a small static object is trivial load for object storage.

**2. `vehicle.label` would publish operator badge numbers (4.5)**
- The badge numbers are "the ones printed on operator name tags", so they identify individual employees.
- That breaks the Open Data Policy rule that RFC section 1 lists as a goal. Next to `position` and `timestamp`, it amounts to publishing the live location of named drivers.
- Riders could see it too, because consumer apps can show `vehicle.label`.
- **Fix:** publish the fleet number (or nothing) as the label. Have job (d) write a second internal snapshot with run and badge to a private bucket for dispatch and the supervisor tablets. That is a small extra output from the same job, not a second system.

### Should fix

**3. Monitoring can't see problem 1 and alerts far too late (4.6)**
- The check fetches from origin, so it never sees what the CDN serves.
- It only pages at 90 s, three times the grant limit.
- **Fix:** probe the public CDN URL with a real key and page at roughly 25 to 30 s. Keep the origin check as a second signal.

**4. Compliance evidence doesn't match the reporting period (4.2)**
- Snapshots are kept for 24 hours, but the grant report is quarterly. A quarter's report can't be built from one day of data.
- Snapshot write times also don't show how old the feed was when consumers retrieved it, which is what the grant measures.
- **Fix:** record the age at retrieval (from the CDN probe in item 3 and/or CDN logs) and keep daily summaries for at least the reporting period.

**5. The Apple claim doesn't fit section 2 (4.4)**
- Section 4.4 says Apple confirmed keyed URLs "during our 2026 static-GTFS onboarding". Section 2 says the static feed is used by Google and Transit only.
- Either Apple hasn't been onboarded yet, or section 2 is out of date. If Apple isn't onboarded, the 1 September goal also needs Apple's static-GTFS onboarding, and that needs time in the plan.
- Check this with Apple before a committee member spots it.

### Minor

- **Outages (4.3):** say plainly that during an incident the endpoints stay up but the feeds go stale and stop meeting the grant limit. Calling this something that "cannot take the endpoints down" overstates it.
- **API keys (4.4):** keys in the query string end up in CDN and consumer logs. That is acceptable for free keys, but treat them as identifiers, not secrets. Also check that the grant terms or the Open Data Policy allow keyed access. I couldn't confirm that from these documents.
- **Rate limit (4.4):** 12 requests per minute per feed (one every 5 s) works well with a 10 s cache. Turn on ETag/Last-Modified so consumers can make cheap conditional requests.
- **Endpoints and FULL_DATASET choice (4.1), and TripUpdates/Alerts content (4.5):** I found no issues.

### Outside section 4: likely committee questions

You asked me to stay on section 4, so this is only a pointer:
- **Timeline (section 5):** HR's median time to fill is 5 months. Positions posted in Dec–Jan would be filled around May–June 2027, but Phase 2 needs those engineers from April. Go-live is planned for end of August against a 1 September deadline, with no buffer for consumer onboarding.
- **Cost (ADR-014):** a reader may compare the $120,000 grant with about $378,700 per year in run cost. Have a one-line answer ready.