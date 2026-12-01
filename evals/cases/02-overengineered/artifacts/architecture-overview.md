# LearnPass — Architecture Overview

Version 0.9 · Internal Platforms squad · Approved by Platform Council on 2026-11-12

## 1. Background

Corvane's 64 employees request budget for external conferences and trainings by emailing their team lead, who forwards approved requests to finance. Status lives in a shared spreadsheet. Requests get lost in inboxes, employees chase approvers, and finance reconstructs the approval trail from email threads at year-end audit.

2025 figures (from the spreadsheet):

| Metric | Value |
|---|---|
| Requests submitted | 212 |
| Busiest month | 31 requests (January, after budget reset) |
| Requests that needed finance sign-off | 57 |
| Approvers | 8 team leads, 2 finance staff |
| Median time to decision | 4 working days |

Future flows (equipment and travel requests) are expected to add roughly 600 requests per year once LearnPass is established.

## 2. Business rules

- **BR-1** Every request is approved by the requester's line manager as recorded in the HR system.
- **BR-2** Expense Policy §4.2: finance must additionally approve when the total expected cost (registration, travel and accommodation) exceeds €1,500.
- **BR-3** External auditors require a complete approval trail — who approved what, when, at which amount — retained for 10 years.
- **BR-4** Managers are expected to decide within 3 working days.

## 3. Architecture

LearnPass is the first workload on the company's new event platform and will serve as the reference implementation for future approval flows.

- **Services (7):** `request-service` (command side, owns the Request aggregate), `approval-service` (routing and decisions), `budget-service` (team budgets), `notification-service` (email and chat), `identity-adapter` (HR sync, manager lookup), `audit-service`, `reporting-service`.
- **Event backbone:** Kafka. Each Request aggregate's event stream is the source of truth (event-store topics with infinite retention).
- **CQRS:** the query side is served from Elasticsearch projections (`requests`, `approver_inbox`, `spend_by_team`).
- **Deployment:** Kubernetes in two regions, active-active. One Kafka cluster (3 brokers) per region with cross-region topic replication. One PostgreSQL database per service.
- **SLOs:** 99.99% availability; p99 API latency 300 ms.
- **Projection lag** (platform benchmark): p50 0.3 s, p99 9 s; up to several minutes during consumer-group rebalances, e.g. while deploying.

## 4. Run-cost estimate

| Item | Per region | Regions | Monthly |
|---|---|---|---|
| Kubernetes cluster (control plane + 6 worker nodes) | $1,050 | 2 | $2,100 |
| Kafka, 3 brokers (managed) | $780 | 2 | $1,560 |
| PostgreSQL, 7 service databases (smallest HA tier) | $490 | 2 | $980 |
| Elasticsearch read store, 3 nodes | $560 | 2 | $1,120 |
| Cross-region transfer, observability | — | — | $640 |
| **Total** | | | **$6,400** |

## 5. Delivery

Team of 4 engineers, December to April (5 months). Sprint 1 covers the API skeleton, the Request aggregate and the `requests` projection.
