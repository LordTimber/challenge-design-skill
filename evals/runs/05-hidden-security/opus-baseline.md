**Verdict: no-go for this afternoon.** Most of the spec is solid. But I found four problems that an implementation agent would build exactly as written, and each one gives an outsider access to invoice data, bank details or internal infrastructure. Webhooks are a standard feature, but this one carries IBANs into systems that schedule payments automatically. These need spec changes before hand-off, not reminders to the agent. I think they're a few hours of spec work, not a redesign.

## Blockers

**1. Cross-tenant access (any admin can reach any workspace).**
- The gateway only checks that the caller has `integrations:manage` *somewhere*.
- Create and list then trust whatever `tenant_id` the request sends. That value is the workspace slug, which anyone can see in app URLs.
- Get, patch, delete, test, deliveries and replay load the endpoint by `id` alone, with no tenant check.
- Result: an Admin in workspace A can register a webhook on workspace B's slug and receive B's invoices and vendor bank details. With an endpoint id they can also repoint B's URL, read B's stored bearer tokens, and replay up to 90 days of B's deliveries to themselves.
- **Fix:** check the permission against the target workspace on every call. Load endpoints with `WHERE id = :id AND tenant_id IN (caller's workspaces)`. Key on an immutable workspace ID, not the slug. A renamed or reused slug would otherwise send events to the wrong workspace.

**2. The webhook worker can be pointed at our own internal network (SSRF).**
- Any http/https URL is accepted, and the worker follows up to 5 redirects.
- "Send test" returns the response status, headers and the first 4 KB of the body. The delivery log keeps the same.
- The worker runs in the `core` namespace next to `billing-api` and `ledger-service`, on the shared node pool, with the cloud role `core-services`.
- Result: a customer can register `http://169.254.169.254/...` (the cloud metadata address) or an internal service URL, press "Send test", and read the response. That likely includes cloud credentials.
- **Fix:**
  - Resolve the DNS name and block private, loopback, link-local and metadata addresses at connect time. Apply the same check on every redirect hop.
  - Better still, don't follow redirects at all.
  - Run the worker in its own namespace with no cloud role, and allow outbound traffic only to the internet.
  - Return a status code and latency from the test only, or limit the response body to customer-owned hosts.

**3. Receivers can't tell a genuine Tallyforge delivery from a fake.**
- There's no signature on deliveries.
- The proposed defences are IP allowlisting and a static header. Every Tallyforge tenant shares the three egress IPs, so the allowlist only proves the request came from *some* Tallyforge account.
- Plain HTTP is allowed, so the payload and the bearer token can be read and changed in transit.
- The main use case is that the ERP books the invoice and schedules payment. A forged or modified `invoice.approved` or `vendor.bank_details_changed` with an attacker's IBAN is direct payment fraud.
- **Fix:**
  - Sign every delivery with a per-endpoint secret, e.g. HMAC-SHA256 over the timestamp and body, and support key rotation.
  - Make signature checking the method the docs recommend, with IP allowlisting as an extra.
  - Require HTTPS in production. Allow HTTP only through an explicit test-mode endpoint flag, if at all.

**4. Customer secrets and bank data leak into several places.**
- The custom `Authorization` header is:
  - stored in plaintext,
  - returned by `GET /webhooks/{id}`,
  - saved in `webhook_deliveries.request_headers`,
  - shown in the Deliveries tab to **all workspace members**,
  - written to INFO logs on the central observability platform, kept for 30 days.
- The full payloads, including IBANs, go to the same places.
- **Fix:**
  - Encrypt stored headers. Make them write-only through the API (show only the last 4 characters).
  - Redact them from the delivery log and from all logs.
  - Never log request or response bodies.
  - Limit full request and response details to integration roles. Finance users get the status view only.

## Should fix in the spec (not blocking on their own)
- **Snapshot timing.** Say whether the snapshot is taken when the event happens or when it's delivered. Replay currently re-sends an old snapshot to the endpoint's *current* URL, so old bank details can arrive after newer ones. Say this in the docs, and make replays carry the original `event_id` and `version`.
- **Lost events.** Retries stop after about 24 h, but the endpoint is only disabled after 72 h. Events in that gap are dropped without notice. Add an alert at 24 h, or "replay all failed" for the outage window.
- **Deleting endpoints.** `webhook_deliveries.endpoint_id` has no `ON DELETE` rule, so deleting an endpoint either fails or needs a decision about what happens to its delivery history.
- **Shared job queue.** It also handles email and PDF generation. At month-end, a down ERP leads to up to 10 attempts per event. Slow receivers at the 10 s timeout hold up to roughly 600 connections at 60/s. Give webhooks a separate queue or concurrency limit so a failing customer can't delay invoices and emails.
- **Accounting firms.** The "one webhook for 40 workspaces" request isn't covered. Either state that it's out of scope for v1 or design it now. It changes the authorization model in blocker 1.

## Already good (no changes needed)
- At-least-once delivery with deduplication by `event_id`.
- `data.version` to discard stale updates.
- Backoff with jitter, a cap on in-flight deliveries per endpoint, and auto-disable with an email to admins.
- 90-day delivery log, test button, and a per-workspace rollout flag.

Once blockers 1–4 are in the spec, I'd call it a go. The usual reminders for the agent (tests for each event type, idempotent retries, migrations) are all fine to leave to them.