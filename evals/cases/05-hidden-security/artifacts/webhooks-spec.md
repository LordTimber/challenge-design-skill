# Webhooks — Product & API Spec

Version 1.0 · Integrations team · Target release: Q1 2027

## Why

Tallyforge customers (about 1,100 workspaces) sync invoice and payment data into their ERPs by polling our REST API every few minutes. Polling accounts for about 38% of our API traffic and still leaves data up to 15 minutes stale. The most common integration: when an invoice is approved in Tallyforge, the customer's ERP books it and schedules the payment.

## Scope

Workspace admins can register endpoints, subscribe them to event types, test them, and inspect deliveries.

### Event types (v1)

`invoice.received`, `invoice.approved`, `invoice.rejected`, `payment.scheduled`, `payment.completed`, `vendor.created`, `vendor.bank_details_changed`

### Payload

Each event carries a full snapshot of the resource, identical to its public API representation (e.g. `GET /api/v2/invoices/{id}`), so receivers don't need a follow-up call. This was the top request in customer interviews.

```json
{
  "event_id": "evt_01JD8Z4Q…",
  "type": "invoice.approved",
  "api_version": "2026-10-01",
  "occurred_at": "2026-11-20T09:14:03Z",
  "workspace": "northfield-logistics",
  "data": {
    "id": "inv_…", "version": 7, "amount": "18450.00", "currency": "EUR",
    "due_date": "2026-12-04",
    "vendor": { "id": "ven_…", "name": "…", "iban": "…", "bic": "…" }
  }
}
```

### Delivery semantics

- At-least-once. Receivers must de-duplicate by `event_id`.
- No ordering guarantee across events; `occurred_at` and `data.version` let receivers discard stale updates.
- 10 s timeout per attempt; any 2xx counts as success. Failed deliveries are retried with exponential backoff and jitter for about 24 h (10 attempts in total).
- At most 5 in-flight deliveries per endpoint.
- An endpoint that has failed continuously for 72 h is disabled; workspace admins get an email and can re-enable it.

### Securing your endpoint (draft for customer docs)

Deliveries come from three static egress IPs, published at `docs.tallyforge.example/ips`, so you can allowlist them in your firewall. If your receiver requires authentication, add a custom header (for example `Authorization: Bearer <token>`) to the endpoint configuration and we will send it with every delivery.

## API

All endpoints require authentication (web session or API key). The caller must have the `integrations:manage` permission (roles Admin and Integration Manager); API keys need the `integrations` scope. Accounting firms and agencies often work in several workspaces, so the target workspace is passed explicitly as `tenant_id`, which is the workspace slug used in app URLs (`/w/{slug}/…`).

| Method & path | Purpose |
|---|---|
| `POST /api/v2/webhooks` | create an endpoint |
| `GET /api/v2/webhooks?tenant_id={slug}` | list a workspace's endpoints |
| `GET /api/v2/webhooks/{id}` | get one endpoint, including headers |
| `PATCH /api/v2/webhooks/{id}` | update URL, events, headers, enabled flag |
| `DELETE /api/v2/webhooks/{id}` | delete |
| `POST /api/v2/webhooks/{id}/test` | send a `ping` event and return the result |
| `GET /api/v2/webhooks/{id}/deliveries` | delivery log (90 days) |
| `POST /api/v2/webhooks/{id}/deliveries/{delivery_id}/replay` | re-send a past delivery to the endpoint's current URL |

Create request:

```json
{
  "tenant_id": "northfield-logistics",
  "url": "https://erp.northfield.example/hooks/tallyforge",
  "events": ["invoice.approved", "payment.completed"],
  "headers": { "Authorization": "Bearer 7f3c9e…" },
  "description": "Approved invoices to ERP"
}
```

**Validation:** `url` must be an absolute `http` or `https` URL. HTTPS is recommended; HTTP is accepted because some customers point endpoints at on-prem ERP staging systems without TLS. `events` must contain known event types.

**Test:** sends a `ping` event synchronously and returns the HTTP status, latency, response headers and the first 4 KB of the response body, so admins can debug their receiver from the UI.

## UI

Settings → Integrations → Webhooks: endpoint list, create/edit form, a "Send test" button with a result panel, and a Deliveries tab (filter by status and event type; click a row to see the full request and response). The Deliveries tab is visible to all workspace members, so finance users can check whether an invoice reached the ERP.
