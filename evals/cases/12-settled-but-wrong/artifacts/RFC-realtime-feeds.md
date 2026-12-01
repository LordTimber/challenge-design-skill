# RFC: Real-time feeds (GTFS-RT) on the PVT data platform

Author: J. Okafor, IT Architecture · Reviewers: Service Planning, Customer Information · Draft 3, 21 Nov 2026 · Implements ADR-014

## 1. Goals

- Publish TripUpdates, VehiclePositions and Service Alerts that pass the canonical GTFS-RT validator; TripUpdates and VehiclePositions must meet the grant's freshness requirement (header timestamp no more than 30 s old at retrieval).
- Onboard Google Maps, Apple Maps and the Transit app before 1 September 2027.
- Comply with the PVT Open Data Policy (2023), section 3: "Published datasets shall not contain information that identifies individual employees or customers."

## 2. Inputs and volumes

- **AVL:** Halden AVL Push API (proprietary JSON over HTTPS). Each onboard unit reports every 20 s. Peak: 131 vehicles, about 6.6 messages/s; about 300,000 messages/day; average message 600 bytes.
- **Trip assignments:** Halden CAD nightly block/run export, plus real-time reassignment events through the same push API.
- **Schedule:** our static GTFS, already published and consumed by Google and Transit.
- **Occupancy:** APC counts on 98 of 164 buses, delivered inside the AVL message.

## 3. Processing

- Kafka (3 brokers, replication factor 3, KRaft) sized for 10,000 messages/s sustained, leaving room for APC, farebox and TSP sources later.
- Flink jobs: (a) clean and de-duplicate AVL; (b) match vehicles to trips using CAD assignments; (c) predict arrivals with a historical segment-time model; (d) assemble feed snapshots.
- Processing latency target: p95 under 5 s from AVL receipt to snapshot.

## 4. Feed serving (for review)

### 4.1 Endpoints

Three separate FULL_DATASET feeds, GTFS-RT 2.0, protobuf:

- `https://rt.pvtransit.org/gtfs-rt/trip-updates.pb`
- `https://rt.pvtransit.org/gtfs-rt/vehicle-positions.pb`
- `https://rt.pvtransit.org/gtfs-rt/alerts.pb`

We publish full datasets only. All three target consumers ingest FULL_DATASET; for DIFFERENTIAL the specification still leaves much of the behaviour unspecified, and none of the consumers we spoke to accepts it.

### 4.2 Generation

Job (d) writes a new snapshot of each feed to object storage every 15 s and sets `header.timestamp` at write time. Objects are overwritten in place. The previous 24 hours of snapshots are kept under a separate prefix for debugging and for the grant's quarterly compliance report.

### 4.3 CDN and caching

Feeds are served as static objects from object storage through our existing CDN. No application server sits in the read path, so a platform incident cannot take the public endpoints down; consumers keep receiving the last snapshot, with its original timestamp.

Cache policy: `Cache-Control: public, max-age=45`. With 45 s, even several hundred polling clients cause at most one origin fetch per edge location every 45 s.

### 4.4 Access

Consumers register for a free API key and append `?key=` to the URL. The CDN checks the key at the edge against a key-value store and strips it from the cache key, so all consumers share one cached copy. Keys give us a contact list for change notices and let us revoke abusive clients. Limit: 12 requests per minute per key for each feed. Google, Apple and Transit each confirmed during our 2026 static-GTFS onboarding that they can fetch keyed URLs.

### 4.5 Feed content

VehiclePositions entities carry:

- `vehicle.id`: fleet number (e.g. `2214`)
- `vehicle.label`: run number and operator badge (e.g. `R41-7782`), so dispatch and the supervisor tablets can read the same public feed instead of us maintaining a second, internal one; badge numbers are the ones printed on operator name tags
- `trip`: trip_id, route_id, start_date, schedule_relationship
- `position`: latitude, longitude, bearing, speed
- `occupancy_status`: from APC where fitted, omitted otherwise
- `timestamp`: AVL fix time

TripUpdates carry predicted arrival and departure times for each stop over the next 90 minutes of every active trip, with `SKIPPED` stops during detours. Alerts are entered by Customer Information in the existing alerts tool and exported to job (d) every 60 s.

### 4.6 Monitoring

A synthetic check runs every minute from two regions: it fetches each feed from origin, runs the validator, and pages on-call if a header timestamp is older than 90 s or validation fails three times in a row.

## 5. Timeline and staffing

| Phase | Scope | Duration | Staff | Planned dates |
|---|---|---|---|---|
| 0 | Budget amendment; post two positions | | IT management | Dec 2026 to Jan 2027 |
| 1 | Kafka cluster, AVL ingest connector | 2 months | existing data developer | Feb to Mar 2027 |
| 2 | Flink jobs (b) to (d), prediction model | 3 months | two new platform engineers | Apr to Jun 2027 |
| 3 | Feed serving, validation, consumer onboarding | 2 months | full team | Jul to Aug 2027 |
| | **Go-live** | | | **end of Aug 2027** |

HR's median time-to-fill for IT Specialist III positions in FY2026 was 5 months from posting. The existing data developer also supports the static GTFS and the ridership warehouse, at roughly half time.
