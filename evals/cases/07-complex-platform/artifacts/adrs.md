# Selected Architecture Decision Records

## ADR-011 - Managed time-series database

**Status:** Accepted, March 2024

**Context.** We need high-ingest time-series storage with retention policies, downsampling and fast range queries for dashboards. The platform team is three people and already operates Kafka and EMQX.

**Options.** (a) Self-hosted open-source TSDB on our Kubernetes clusters. (b) Managed TSDB from a specialist vendor. (c) Our cloud provider's columnar analytics warehouse.

**Decision.** (b). The vendor runs HA, backups and upgrades and offers a 99.95% SLA with service credits. In our benchmark it served the N5 dashboard query at p95 0.4 s, against 1.9 s for (c); (a) matched it on speed but would have added another stateful cluster for us to operate.

**Consequences.** We are locked into the vendor's query dialect and pricing. Mitigations: the raw Parquet archive is the system of record, so we can rebuild into another store; all TSDB access sits behind one repository module in the Core API; the contract caps price increases for 24 months.

## ADR-016 - Single region, three availability zones

**Status:** Accepted, September 2025

**Context.** All tenants are EU-based, and several pharma contracts require data to stay in the EU. Active-active multi-region would roughly double infrastructure cost and would need cross-region coordination of excursion state.

**Decision.** Run in one EU region across three AZs; EMQX, Kafka and Postgres span all three. For a full regional outage, archive files are copied to a second EU region by the storage service's cross-region replication (typically under 15 minutes), and infrastructure-as-code rebuilds the platform there. Within the RTO we restore ingest, alerting, reports, and dashboards from the restore point onward; older dashboard history is backfilled from the archive over the following days. RPO 1 h and RTO 24 h are written into our customer SLA, and every current pharma customer has accepted them.

**Revisit when** we sign a non-EU tenant or a customer needs an RTO below 24 h.

## ADR-017 - Report jobs queued in Postgres

**Status:** Accepted, May 2026

**Context.** The report service needs a durable work queue. Volume is ~1,900 reports/day today and ~6,000/day projected for the end of 2027; each report takes 5-40 s to build. Support staff need to see job status and re-run failed jobs.

**Options.** (a) A Kafka topic. (b) The cloud provider's managed queue. (c) A `report_jobs` table in the existing Postgres, with workers claiming jobs via `SELECT ... FOR UPDATE SKIP LOCKED`.

**Decision.** (c). At ≤ 6,000 jobs/day (≈ 0.07 jobs/s) Postgres is nowhere near a limit. Job state sits next to the shipment it belongs to, so the support view and retries are plain SQL, and there is no new component to operate.

**Revisit when** throughput passes ~50 jobs/s or report generation moves to another team.
