**Verdict: REDESIGN REQUIRED (no-go for this afternoon)**

Do not hand this to the implementation agent yet. Built as written, the spec has a cross-workspace access hole and an SSRF path into your internal network, and it sends bank details to customers with weak authentication. The feature itself is sound and the revision is small: a security pass on the spec and the technical design, then a quick re-check. This review is mine alone, so it is not independent.

## Findings

**F1 · P0 · confidence high · Security: no workspace authorization (cross-tenant access)**
- Evidence: Technical Design, "Request handling": the gateway checks only that the caller has `integrations:manage`. Create and list trust `tenant_id` from the request. Get, patch, delete, test, deliveries and replay load by `id` with no workspace check. The spec says `tenant_id` is passed explicitly because accounting firms work in several workspaces.
- Impact: Anyone with that permission in any workspace can read, change, delete or replay another workspace's endpoints and deliveries. The endpoint headers contain bearer tokens and the delivery payloads contain IBANs. They can also repoint a victim's `invoice.approved` events to their own URL.
- Action: Resolve the caller's role in the target workspace. For `id`-based routes, derive the workspace from the endpoint row and check the caller's role there. Scope API keys to a workspace. Add negative cross-tenant tests for every route.

**F2 · P0 · confidence high · Security: SSRF into the core network**
- Evidence: Customers supply the URL, and plain `http` is allowed. The worker follows up to 5 redirects. `/test` returns the status, headers and first 4 KB of the response body. The worker runs in the `core` namespace next to `ledger-service` and `billing-api`, on the shared node pool, with the `core-services` cloud role.
- Impact: Any admin can point an endpoint at an internal address, or at a public URL that redirects to one. Examples are cloud metadata (`169.254.169.254`, which could yield the `core-services` credentials) and internal service ports. The test response and the delivery log then return the content. This is a general weakness of the design, not an edge case.
- Action:
  - Run the worker in an isolated namespace and node pool, with no cloud role and a NetworkPolicy that denies private ranges.
  - Resolve DNS once, reject private, link-local and loopback addresses, and connect to the pinned IP.
  - Re-validate every redirect hop, or stop following redirects.
  - Limit ports.
  - Do not return raw response bodies for private-looking targets.

**F3 · P1 · confidence high · Security: receivers cannot authenticate deliveries**
- Evidence: The spec's "Securing your endpoint" section offers only a static IP allowlist and a custom static header. There is no payload signature. HTTP endpoints are accepted. The payload includes vendor IBAN and BIC, and `vendor.bank_details_changed` is an event.
- Impact: A forged `invoice.approved` or `vendor.bank_details_changed` posted to a customer's URL looks genuine, and their ERP books and pays it. An IP allowlist does not stop a forger who reaches the receiver some other way. Over HTTP, the bearer token and bank data cross the network in clear text. The egress IPs are also those of the whole `core` NAT gateway, not of webhooks alone.
- Action:
  - Add a per-endpoint signing secret, with an HMAC over timestamp plus body in a header and a documented replay window.
  - Make HTTPS the default. Allow HTTP only behind an explicit per-endpoint opt-in, with the risk shown in the UI, and never for production-looking hosts.
  - Rewrite the "Securing your endpoint" docs around signature verification, with the allowlist as an extra layer.

**F4 · P1 · confidence high · Security: secrets and bank data exposed in the UI, API and logs**
- Evidence:
  - `GET /webhooks/{id}` returns headers, and the headers are stored as plaintext `jsonb`.
  - `webhook_deliveries` stores `request_headers`, `request_body` and the response for 90 days.
  - The Deliveries tab, which shows the full request and response, is "visible to all workspace members".
  - Worker logs record the same request and response at INFO level and ship to central observability for 30 days.
- Impact: Every workspace member, including those with no integrations role, can read the integration's bearer token and all vendor IBANs. The token and payloads also spread into logs read by many staff.
- Action:
  - Encrypt header values and the signing secret, and show them once at creation or mask them afterward.
  - Redact `Authorization` and other custom headers from stored deliveries and from logs.
  - Do not log bodies.
  - Restrict the Deliveries tab to `integrations:manage`, or show finance users a status-only view.
  - Set a retention policy for stored payloads.

**F5 · P2 · confidence medium · Reliability: shared queue and sync test**
- Evidence: The design reuses the Postgres job queue that also carries email and PDF generation, with 10 s timeouts and up to 5 in-flight deliveries per endpoint. The 800 jobs/s load-test figure was measured with the queue's existing jobs, which are likely much faster.
- Impact: Slow or hanging endpoints can occupy worker capacity and delay email and PDF jobs. `/test` is synchronous with no rate limit.
- Action: Use a dedicated queue or worker pool with a concurrency cap, and rate-limit `/test`. Validate with a load test using slow endpoints.

Other P2/P3 items:
- The 24 h retry window and the 72 h auto-disable leave a gap: events that fail past 24 h are dropped, and nothing catches up after re-enabling. For a feature that books payments, that means silent misses. Consider a catch-up or replay-failed option.
- `replay` re-sends the old payload to the current URL, so changing the URL and replaying is an exfiltration path. This is covered once F1 and F4 are fixed.
- It is unspecified whether the snapshot is taken at event time or send time, which matters for `data.version` and staleness.
- The volume figures are inconsistent. Nine million events per month averages about 3.5 per second, but the design states about 1 delivery/s. The headroom is large either way, so this is not a risk.

## Experiments
- SSRF (F2): in staging, create an endpoint pointing at the metadata address, and one pointing at a public URL that redirects to an internal address. Pass condition: both are rejected, and neither the worker's role nor the network can reach internal services. Cost: half a day.
- Cross-tenant (F1): with a user who has admin rights in only one workspace, call each of the eight routes against another workspace's endpoint. Pass condition: every call returns 403 or 404. Cost: a few hours.

## Keep
- The full-snapshot payload with `data.version` and `occurred_at`. Seven of nine customers asked for it, and it handles the ordering question (1 of 9, satisfied by version numbers).
- At-least-once delivery with `event_id` de-duplication, exponential backoff and jitter, and the per-endpoint in-flight cap of 5.
- The "Send test" button, wanted by 6 of 9, and the full delivery log, which answers the IT lead's "show what you sent" request.
- The Postgres delivery log with monthly partitions dropped at 90 days. The load is fine at the projected 60/s peak.

## Open questions for the owner
- Should an accounting firm be able to manage one webhook across many workspaces? Interviews show a need for it. This spec gives each workspace its own endpoints, and F1 must be fixed first either way.
- Can the 2 of 9 customers who need HTTP for staging accept an explicit opt-in?
- Should finance users see delivery status without payloads or headers?
- Is an isolated namespace for the worker acceptable for the March GA date?

Once the spec and technical design cover F1 to F4, this is a normal feature and a short re-check should clear it.