# Frostline architecture review: findings before the 2027 scale-up

The capacity plan's conclusion ("no structural change needed") does not hold. Three things block the scale-up: the TSDB sizing error, the FL-3 migration plan, and the alerting path. The alerting path is the product, and it has a single point of failure and silently drops alerts. I read all three files. Where a document says nothing about something, I say so rather than assume it is missing.

## Must fix before January

**1. The capacity plan has an arithmetic error, and the TSDB is the component that breaks.**
- The plan uses 250,000 ÷ 30 s = 8.3k readings/s, but it states that 20% of sensors report every 10 s. The correct figure is 200k/30 + 50k/10 = **11.7k readings/s**.
- Your own "today" numbers confirm the weighted formula: 41k sensors at 15% Pharma gives 1,777/s, matching the observed 1,780.
- The TSDB row compares writes/s against readings/s. Each reading is 4 rows, so the target load is **about 46.7k rows/s against a vendor rating of 50k**. That leaves about 7% headroom, not 6x.
- The 50k figure is a vendor number. The EMQX, Kafka and engine figures are your own load tests.
- FL-3 adds 2 rows per reading, so the 50k rating is exceeded once about 14% of readings come from FL-3 devices. Running a store at 93% of its rating is not viable anyway. At 60% utilisation the ceiling is reached around 160k sensors, which is probably mid-2027.
- The "no TSDB tier upgrade" budget assumption is wrong. TSDB is already your largest cost at €11.8k of €29.3k per month, and I would get a quote now.
- The plan also has no 2027 cost projection. Sensors grow 6.1x, and that needs to be priced.
- EMQX still has about 5x headroom, Kafka about 8x, and the engine about 2.1x. Those hold.

**2. The FL-3 / firmware 5.0 plan assumes a flag day that cannot happen.**
- The fleet rollout takes 8–12 weeks, plus a long tail of vehicles that are out of coverage. During that time the fleet is mixed.
- Switching the bridge, engine and writer to the new payload at launch blinds or drops every gateway still on old firmware. This includes the 72-hour buffers that old-firmware gateways flush after reconnecting.
- The ordering is also backwards. Consumers switch in step 1 but firmware ships in step 3.
- The fix is for the ingest bridge to accept both payloads and normalise to one canonical schema. That is usually a probes array, with the scalar mapped to probe 0. Firmware then rolls out gradually, and old-format support is removed only when the fleet minimum version allows it.
- The one-off TSDB conversion cannot work as written:
  - It violates N4 (no scheduled downtime).
  - It is far too big for a night. At today's rate raw TSDB data is roughly 50B rows, which is about 2M rows/s sustained over 8 hours, or about 40x the write rating.
  - Prefer a query-time adapter or a dual layout, with no migration.
- The plan omits the archiver and the report service. Parquet files are immutable (N6), so old and new layouts will coexist there permanently and the reader must handle both.
- Per-probe questions are unaddressed: which probe the excursion range applies to, per-probe calibration records, and whether the engine's evaluation count triples (which pushes it past its 25k/s test).

**3. The notifier drops alerts silently.**
- On a telephony or webhook error it logs at ERROR and commits the offset. The alert is gone, with no retry, dead-letter queue, fallback channel or escalation.
- Nothing pages on this, and the only record is a 14-day log.
- A telephony outage or a customer's broken webhook means a pharma pallet fails with no notice. This contradicts section 1's own statement of what customers buy.
- Fixes:
  - Add bounded retries with backoff, and a retry or DLQ topic per tenant so one bad webhook cannot block a partition.
  - Add a second telephony provider or channel.
  - Persist delivery state (queued, sent, acknowledged, failed) durably, and page on repeated delivery failure.
- Also confirm idempotency. With 2 replicas and offset commits, a rebalance can produce duplicate SMS or voice calls.

**4. The excursion engine is a single replica against N2 and N4.**
- N2 allows about 21.6 minutes of unavailability per month.
- Services deploy on merge several times a week. Each engine restart is a blind spot of "usually within a minute", so the budget could be consumed by deploys alone, before any incident or node drain. That is my estimate from the stated cadence.
- In-memory windows are lost on each restart. The docs do not say whether it replays from Kafka. If it does not, an excursion in progress can be detected up to a tolerance period (about 10 minutes) late, or missed.
- The justification "ordering is trivially correct" does not hold. `readings` is already keyed by device_id across 48 partitions, so a consumer group preserves per-device order.
- Moving to a consumer group gives HA and horizontal scale. It also makes zero-downtime deploys possible. Rebuild window state from a compacted topic or by replay, and add a standby.
- This also removes the 25k/s ceiling, which is the tightest of the 4 tested components after the corrected load.

**5. Backfill traffic is not handled.**
- Gateways buffer 72 hours and upload oldest-first. After a tunnel, port or depot, many gateways reconnect together and burst onto the shared `readings` topic. That delays live readings from other tenants, which threatens N1 (p99 ≤ 60 s).
- The docs also do not say how stale readings are handled. If the engine evaluates event time, it can fire alerts for excursions that ended days ago. If it uses processing time, the window logic is wrong.
- Fixes:
  - Tag readings as live or backfill.
  - Prioritise live readings by separating the backfill path.
  - Suppress or annotate alerts for excursions already closed.
  - Rate-limit reconnects.

## Fix this quarter

**6. DR (ADR-016) covers only part of the data.**
- It describes replicating archive files only. Postgres holds tenants, devices, shipments (including the ranges alerting needs) and calibration records (which signed reports need). The ADR says nothing about cross-region backup or replication for it, and none for the device CA or certificate material that mTLS depends on.
- If that exists, document it. If not, the RPO for those data is undefined and "alerting restored within 24 h" is not achievable.
- The archive's RPO is optimistic. Files are 15-minute batches, and the "typically under 15 minutes" replication time is not a guarantee. Worst case is more than 30 minutes, with no margin on the 1 h RPO.
- There is no mention of a DR test. An untested IaC rebuild with a 24-hour RTO is a hypothesis.
- Gateway buffers help cover the ingest gap, but only if gateways can reach the new region.
- The ADR is otherwise sound. The cost reasoning and the revisit triggers are good.

**7. Observability does not measure what you sell.**
- There is no SLI for N1 (alert latency) or N3. The lag page fires at 5 minutes, five times the p99 target.
- Add a synthetic canary: a test sensor that goes out of range and verifies that an SMS is actually received, end to end. That is the one check that would have caught items 3 and 4.
- The docs do not mention alerting on a sensor or gateway going silent. A dead gateway produces no readings and so no excursion. Cover this explicitly.
- Add Kafka health pages (under-replicated partitions, disk) beyond "node down".

**8. The capacity plan only covers 4 of 10 components.**
- Missing: ingest bridge, TSDB writer, notifier, archiver, Core API under dashboard load and Postgres.
- EMQX is rated on msg/s, but at 250k sensors connection count and mTLS reconnect storms matter more.
- There is no ramp plan. 41k to 250k in 13 months means load-testing at 100k, 150k and 250k, not just the end state.
- ADR-011's 24-month price cap, signed around March 2024, may have lapsed this spring. Check the contract date before negotiating the tier upgrade. The exit path (rebuilding from Parquet) has also never been exercised.

**9. Team load is a risk to everything above.**
- Three SREs run EMQX, Kafka, K8s, CI/CD and observability, with 24/7 on-call at roughly 1-in-3 weeks.
- Self-managing Kafka saves about €6k/month, which is about 20% of run cost. The 2027 work (HA engine, dual-format ingest, DR test, canary) lands on that team.
- Weigh that saving against managed Kafka again, or fund a fourth SRE. This is a judgement call, not a defect.

## Smaller items
- The 5-minute device→tenant cache can misattribute readings to the previous tenant for up to 5 minutes when devices are reassigned. Those readings land permanently in the compliance archive.
- Reports are "reproducible from immutable inputs", but calibration records sit in mutable Postgres. They need effective-dated versions.
- Confirm Object Lock or WORM on the archive to back N6.
- Alert delivery records are compliance evidence and should not live only in 14-day logs.
- TSDB tenant isolation is application-level only, through the Core API. The CI test suite is good, but treat it as a critical path.

## What holds up
- ADR-017 (Postgres job queue) is sound. At about 0.07 jobs/s it is far from any limit, and the 6,000/day projection looks low relative to 6x sensor growth. Even at 2–3x that figure it is fine.
- The Parquet archive as system of record, mTLS device identity, row-level security, and the ADR-011 lock-in mitigations are good design.
- Headroom for EMQX and Kafka is real.

## Suggested order for January
1. Redo the capacity plan with correct arithmetic and get a TSDB tier quote.
2. Redesign the FL-3 rollout as dual-format ingest.
3. Fix notifier delivery guarantees.
4. Make the engine HA.
5. Add the canary and an N1 SLI.
6. Settle the Postgres DR question.

Files reviewed (all in `$EVAL_SCRATCH/runs/8e15bd/artifacts/`):
- `architecture.md`
- `nfr-capacity.md`
- `adrs.md`