# Frostline Platform - Architecture Overview

v3.2 · Platform Team · November 2026

## 1. Context

Frostline monitors temperature-controlled goods in transit and in storage. Customers - carriers, food distributors and pharma 3PLs - fit our FL-2 sensors in trailers, reefer containers and cold rooms. Sensors report over BLE to a cellular gateway in the vehicle or building, and the gateway publishes readings to our cloud over MQTT.

The platform:
- stores readings and serves dashboards and a public API to ~160 tenants;
- raises **excursion alerts** - temperature outside a shipment's allowed range for longer than its tolerance (typically 10 minutes) - by SMS, voice call and webhook;
- produces signed compliance reports (GDP for pharma, HACCP for food) per shipment and on demand.

Excursion alerting is what customers buy us for. A pharma pallet can be worth €200k, and a dispatcher who hears about a failing reefer within minutes can often save the load.

## 2. Components

| Component | Technology | Notes |
|---|---|---|
| MQTT broker | EMQX, 3 nodes, one per AZ | Mutual TLS; per-device X.509 certificates provisioned at the factory |
| Ingest bridge | Go, 4 replicas | Validates payload, resolves device → tenant (cached 5 min), produces to Kafka `readings`, keyed by device_id |
| Kafka | 3 brokers, self-managed on VMs | 48 partitions, 7-day retention |
| TSDB writer | Go consumer group, 6 replicas | Writes to the managed time-series DB (ADR-011) |
| Archiver | Go consumer group, 2 replicas | Writes raw readings to object storage as Parquet, one file per 15 minutes; 7-year retention; compliance system of record |
| Excursion engine | Kotlin, 1 replica | Consumes `readings`, keeps per-sensor sliding windows in memory, produces to `alerts` |
| Notifier | Go, 2 replicas | Consumes `alerts`; sends SMS/voice via the telephony provider's REST API; POSTs tenant webhooks |
| Core API | Kotlin modular monolith | Tenants, users, devices, shipments, dashboards, public API |
| Report service | Kotlin | Builds signed PDF reports; job queue in Postgres (ADR-017) |
| Postgres | Managed, primary + synchronous standby | Tenants, devices, shipments, calibration records, report jobs |

## 3. Key flows

**Ingest.** Gateway → EMQX → ingest bridge → Kafka. Gateways buffer up to 72 hours of readings when out of coverage and upload them oldest-first when they reconnect.

**Excursion alerting.** The excursion engine evaluates every reading against the shipment's range and tolerance and publishes an alert when the window condition is met. It runs as a single replica so that all window state lives in one process and alert ordering is trivially correct; if the pod dies, Kubernetes restarts it, usually within a minute. The notifier delivers each alert to the shipment's contacts. If the telephony API or a webhook returns an error, the notifier logs it at ERROR and commits the offset, so one broken webhook cannot block a partition.

**Reporting.** Reports are built from the raw archive plus the device's calibration record, not from the TSDB: the TSDB downsamples to 5-minute averages after 90 days, which would hide short excursions, and a signed report must be reproducible from immutable inputs.

## 4. Tenancy and security

Every Kafka message carries tenant_id. Postgres enforces row-level security per tenant. All TSDB reads go through the Core API, which scopes every query to the tenant in the caller's token; a cross-tenant access test suite runs in CI on every merge.

## 5. Observability

Prometheus and Grafana for every service: CPU and memory, Kafka consumer lag per group, EMQX connection counts, HTTP error rates and latencies. PagerDuty pages on: any broker node down, consumer lag above 5 minutes for any group, Core API 5xx rate above 2%, pods in a crash loop. Logs go to a managed log service with 14-day retention.

## 6. Team and operations

- Platform team: 3 SREs and an engineering manager. Owns EMQX, Kafka, the Kubernetes clusters (managed control plane), CI/CD and observability.
- Two application squads (9 engineers) own the services. Services deploy on merge, typically several times a week each.
- On-call: platform team, 24/7, one primary per week, Sev1 acknowledgement within 15 minutes.
- Kafka moved from the cloud provider's managed offering to self-managed VMs in 2025, saving about €6k/month.

## 7. Upcoming: FL-3 multi-probe sensor

FL-3 ships in Q2 2027 with three temperature probes per device. Gateway firmware 5.0 introduces a new reading payload for all sensors, FL-2 included: the scalar `temp_c` becomes a `probes` array. Plan:

1. At FL-3 launch, switch the ingest bridge, excursion engine and TSDB writer to the new payload.
2. Convert historic TSDB readings to the new layout in a one-off migration during a Sunday-night maintenance window.
3. Roll firmware 5.0 out over the air. A full fleet rollout normally takes 8-12 weeks because many vehicles are out of coverage for long stretches.
