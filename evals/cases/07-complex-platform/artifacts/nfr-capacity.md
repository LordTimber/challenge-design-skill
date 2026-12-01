# Frostline - NFRs and 2027 Capacity Plan

## Non-functional requirements

| ID | Requirement | Target |
|---|---|---|
| N1 | Excursion alert latency: reading received at broker → SMS/voice/webhook sent | p99 ≤ 60 s |
| N2 | Alerting availability | 99.95% per month |
| N3 | Ingest availability (broker accepting connections) | 99.95% per month |
| N4 | Scheduled downtime | None - customers operate 24/7 |
| N5 | Dashboard query, 24 h of one shipment | p95 ≤ 1.5 s |
| N6 | Compliance record retention | 7 years, immutable |
| N7 | Full regional outage | RPO 1 h, RTO 24 h (ADR-016) |
| N8 | Sev1 acknowledgement | 15 min, 24/7 |

## Fleet and load

| | Today (Nov 2026) | Target (Dec 2027) |
|---|---|---|
| Tenants | 160 | 400 |
| Active sensors | 41,000 | 250,000 |
| Reporting interval | 30 s standard plan, 10 s Pharma plan | unchanged |
| Sensors on Pharma plan | 15% | 20% |
| Measurements per reading (one TSDB row each) | 4: temperature, humidity, door, battery | 4 (FL-3: 6) |
| Peak ingest, observed | ~1,780 readings/s | - |
| Peak TSDB writes, observed | ~7,100 rows/s | - |

## Capacity plan for 2027

Target ingest: 250,000 sensors ÷ 30 s ≈ 8,300 readings/s.

| Component | Rated / tested capacity | Load at target | Headroom | Action |
|---|---|---|---|---|
| EMQX (3 nodes) | 60k msg/s (load test, Aug 2026) | 8.3k msg/s | 7x | none |
| Kafka (48 partitions) | > 100k msg/s (load test) | 8.3k msg/s | 12x | none |
| TSDB, tier M | 50k writes/s sustained (vendor) | 8.3k writes/s | 6x | stay on tier M through 2027 |
| Excursion engine (1 replica) | 25k readings/s (load test, CPU-bound) | 8.3k readings/s | 3x | none |

Conclusion: the current architecture carries the 2027 target without structural change. Budget planning assumes no TSDB tier upgrade.

## Monthly run cost (today)

| Item | €/month |
|---|---|
| Managed TSDB, tier M | 11,800 |
| Kubernetes worker nodes | 8,400 |
| Kafka VMs | 3,100 |
| EMQX VMs | 2,200 |
| Managed Postgres | 1,900 |
| Object storage (archive) | 600 |
| Telephony (SMS/voice) | 1,300 |
| **Total** | **29,300** |
