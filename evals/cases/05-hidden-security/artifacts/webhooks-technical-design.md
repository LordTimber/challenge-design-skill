# Webhooks — Technical Design

Integrations team · companion to the Product & API Spec v1.0

## Components

1. **Dispatcher.** Domain services already publish events to the internal event bus. A new `webhook-dispatcher` consumer matches each event to the subscribed endpoints and enqueues one delivery job per (event, endpoint).
2. **Delivery worker.** Pulls jobs from the existing Postgres-backed job queue (the one used for email and PDF generation), performs the HTTP POST, records the attempt and schedules a retry if needed.
3. **API handlers** in the existing `public-api` service.

## Volume

We publish about 9 M domain events per month today. Assuming 30% of workspaces enable webhooks in year one, we project an average of about 1 delivery/s and a peak of 60/s during month-end payment runs. The job queue sustained 800 jobs/s in the last load test, so no new infrastructure is needed.

## Data model

```sql
CREATE TABLE webhook_endpoints (
  id            uuid PRIMARY KEY,
  tenant_id     text NOT NULL,            -- workspace slug
  url           text NOT NULL,
  events        text[] NOT NULL,
  headers       jsonb NOT NULL DEFAULT '{}',
  enabled       boolean NOT NULL DEFAULT true,
  failing_since timestamptz,
  created_by    uuid,
  created_at    timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE webhook_deliveries (
  id               bigserial PRIMARY KEY,
  endpoint_id      uuid REFERENCES webhook_endpoints(id),
  event_id         text NOT NULL,
  attempt          int NOT NULL,
  request_headers  jsonb,
  request_body     jsonb,
  response_status  int,
  response_headers jsonb,
  response_body    text,                  -- first 4 KB
  latency_ms       int,
  created_at       timestamptz NOT NULL DEFAULT now()
);  -- partitioned by month, partitions dropped after 90 days
```

## Request handling

The API gateway authenticates the session or API key and checks the `integrations:manage` permission (or the `integrations` scope for API keys). Handlers then:

- create / list: read or write rows `WHERE tenant_id = :tenant_id` from the request;
- get / patch / delete / test / deliveries / replay: load the endpoint by `id`.

## Delivery worker

- HTTP client with a 10 s total timeout. It follows up to 5 redirects, since several ERP gateways redirect to regional hosts. TLS certificates are verified for https URLs.
- Sends `Content-Type: application/json`, `User-Agent: Tallyforge-Webhooks/1.0`, `X-Tallyforge-Event`, `X-Tallyforge-Delivery` and the endpoint's custom headers.
- Writes every attempt to `webhook_deliveries` (headers and bodies as sent and received). Worker logs include the same request/response details at INFO level and ship to the central observability platform (30-day retention).
- Retry schedule after the first attempt: 1 min, 5 min, 15 min, 30 min, 1 h, 2 h, 4 h, 8 h, 8 h (±20% jitter), about 24 h in total.
- `failing_since` is set on the first failure and cleared on success; a scheduler disables endpoints whose `failing_since` is older than 72 h and emails the workspace admins.

## Deployment

`webhook-worker` runs as a new deployment in the existing `core` Kubernetes namespace next to `billing-api`, `ledger-service` and `document-service`, on the shared node pool. Outbound traffic leaves through the `core` NAT gateway (the three published IPs). It uses the namespace's default service account and the cloud role `core-services`.

## Rollout

Feature flag per workspace; closed beta with 15 customers in January, general availability in March.
