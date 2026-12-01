# ADR-014: In-house real-time data platform for GTFS-Realtime

- Status: Accepted (CIO, 19 Oct 2026)
- Deciders: CIO, IT Architecture, Service Planning
- Related: RFC "Real-time feeds (GTFS-RT) on the PVT data platform"

## Context

Pinecrest Valley Transit (PVT) runs 164 fixed-route buses, 131 of them in peak service, plus 38 paratransit vans. Vehicle locations come from the Halden Systems CAD/AVL, renewed in 2025 for a term ending June 2030. Our 46 stop-side LED signs already show predicted arrivals from Halden's prediction engine.

The state's Rider Information Grant awards PVT $120,000 (one-time) on condition that we publish GTFS-Realtime TripUpdates and VehiclePositions for all fixed routes by 1 September 2027. The grant terms require that the TripUpdates and VehiclePositions feeds' header timestamps be no more than 30 seconds old when retrieved by a consumer.

Riders and the board have asked for real-time arrivals in Google Maps and the Transit app for years. Paratransit is out of scope.

## Options considered

**A. In-house streaming platform.** Kafka and Flink on managed Kubernetes in our cloud account. Ingest AVL data, match vehicles to trips, predict arrivals, and produce the feeds ourselves.

**B. Halden GTFS-RT Publisher.** The module is included in our licence tier (Schedule B of the 2025 contract) but has never been switched on. Halden quotes 6 to 8 weeks and a one-time $18,000 professional-services fee to configure it. It produces TripUpdates, VehiclePositions and Service Alerts from the same prediction engine that drives our signs, regenerates them every 15 seconds, and writes the files to an S3-compatible bucket of our choosing.

**C. Third-party SaaS.** Several vendors resell real-time feeds built from AVL data. Rejected: a recurring per-vehicle fee and a second vendor in the data path.

## Decision

We choose Option A.

1. **Ownership and independence.** Option B deepens our dependence on Halden. Owning the pipeline means that when the CAD/AVL contract ends in 2030 we can change AVL vendors without losing our real-time feeds.
2. **Future-proofing.** A streaming platform positions PVT for future data sources (automatic passenger counters, fareboxes, transit signal priority) and for analytics such as bus-bunching detection.
3. **Capability.** Building the platform grows in-house data-engineering skills that the agency will need over the next decade.

## Consequences

- Infrastructure: estimated $5,600 per month ($67,200 per year) for node pools, storage and cross-zone traffic.
- Staffing: two new Platform Engineer positions (IT Specialist III, $118,000 salary plus 32% benefits, about $155,760 each), about $311,520 per year.
- Estimated annual run cost: about $378,700.
- PVT will maintain its own arrival-prediction model.
- Phasing and dates: see the RFC, section 5.
