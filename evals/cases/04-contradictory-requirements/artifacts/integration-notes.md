# Integration & Network Notes

Input to PRD v1.3 · Solution Engineering

## ERP and pricing

| Call | Needed for | p50 | p95 | Notes |
|---|---|---|---|---|
| ERP inventory API (via integration layer) | stock per location | 700 ms | 1.4 s | measured in August, 20k calls; one set of locations per call |
| Pricing engine | customer-specific price | 300 ms | 700 ms | needs the contract ID (from the job) and the warehouse ID (returned by the stock call) |
| Part master data | part details | 80 ms | 200 ms | can be cached on the device (~18k parts, 6 MB) |

There is no combined stock-and-price endpoint; the ERP vendor has one on its roadmap for 2027 at the earliest. Stock figures change throughout the day: vans restock from the warehouse each morning and technicians consume parts on almost every job.

## Mobile network (14 ride-alongs, September)

- Round-trip time on usable cellular data: median 120 ms, p95 600 ms.
- Usable data was available about 87% of working time on average; the worst technician had 61%.
- Basements and plant rooms — where most parts are scanned and fitted — are the main dead zones.

## Push to device

Dispatch changes reach devices through the platform push service followed by a sync call. Measured delivery to an online device: median 1.2 s, p95 7 s.

## Existing data

Dispatch system log, Q3: 31% of jobs had at least one dispatcher edit after the technician had started work on the job. Breakdown of those edits: scope notes 58%, planned parts 22%, checklist items 12%, reassignment 8%.
