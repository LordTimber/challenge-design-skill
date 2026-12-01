**Verdict: REDESIGN REQUIRED.** No-go for this afternoon. The delivery mechanics are sound. The security model is not: as written, any Integration Manager in any workspace could probably read and redirect another workspace's webhooks. The worker can also reach Tallyforge's internal network and return what it finds. Payloads carry bank details but are not signed, and they are stored and logged widely. Fixing this changes the public contract (signing secret, header handling, HTTP policy) and the deployment, so the security sections need a rewrite and a short second look before the agent starts. It is a few days of design work, not a rethink of the feature.

## Findings

**F1 · P0 · confidence medium · security: no workspace authorization on webhook endpoints**
- Evidence: Technical design, "Request handling": the gateway checks `integrations:manage`, then handlers "read or write rows `WHERE tenant_id = :tenant_id` from the request" (create/list) or "load the endpoint by `id`" (get/patch/delete/test/deliveries/replay). Nothing checks that the caller belongs to that tenant or owns that endpoint. `tenant_id` is the workspace slug, which is visible in app URLs (spec, "API").
- Impact: an Admin of workspace A could list workspace B's endpoints by slug. `GET /webhooks/{id}` returns headers, so they would get B's ERP bearer token. They could PATCH B's URL to their own server and receive B's `invoice.approved` and `vendor.bank_details_changed` events, with IBANs, or replay B's deliveries. This is cross-tenant data theft and a payment-fraud setup.
- Action: on every handler, authorize the caller's membership and permission in the endpoint's workspace, not just the permission somewhere. Key `tenant_id` on the immutable workspace ID, not the slug. If slugs can be renamed or reused, events could otherwise go to a previous owner's endpoint. Add cross-tenant negative tests for all 8 routes.
- Validate: confirm whether the gateway's permission check is scoped to the `tenant_id` or `id` in the request. If it is not, this is certain.

**F2 · P0 · confidence high · security: SSRF into the core namespace**
- Evidence: Spec, "Validation": any absolute http/https URL, with no host restrictions. "Test" returns "status, latency, response headers and the first 4 KB of the response body". The worker "follows up to 5 redirects" and "runs … in the existing `core` Kubernetes namespace next to `billing-api`, `ledger-service` and `document-service` … uses the namespace's default service account and the cloud role `core-services`".
- Impact: any workspace admin can point an endpoint at internal services or the cloud metadata endpoint (plain HTTP is allowed) and read the response through the Test button or the Deliveries tab. At worst that exposes cloud credentials for `core-services`. Redirects defeat a URL check done only at registration time.
- Action: run the worker in an isolated namespace with no cloud role, behind an egress proxy that blocks private, link-local and loopback ranges. Re-check each resolved IP at connect time and on every redirect, or drop redirect-following. Don't return response bodies for non-2xx from internal-looking targets. Strip custom headers on cross-host redirects.

**F3 · P1 · confidence high · security: deliveries are unsigned, and the only secret is spread everywhere**
- Evidence: Spec, "Securing your endpoint": the only protections are three shared static egress IPs and an optional static header. The bearer token is returned by `GET /webhooks/{id}`, stored in `request_headers` for every attempt, shown in the Deliveries tab ("visible to all workspace members"), and written to worker logs "at INFO level … central observability platform (30-day retention)". Spec "Why": the receiving ERP "books it and schedules the payment".
- Impact: the egress IPs are shared by every Tallyforge tenant, so allowlisting them (5/9 customers) authenticates no one. Leak the token once (logs, any workspace member, HTTP) and anyone can inject fake `invoice.approved` or `vendor.bank_details_changed` events into a payment process. Receivers also can't detect tampered or replayed payloads.
- Action: add a per-endpoint signing secret, shown once and rotatable, with an HMAC signature over timestamp + body (a Standard Webhooks-style header). Document the IP list as defence-in-depth only. Treat custom header values as write-only secrets: encrypt them at rest, never return them, and redact them from delivery logs, UI and application logs.

**F4 · P1 · confidence high · privacy: bank details stored, logged and shown far beyond need**
- Evidence: the payload includes `vendor.iban` and `bic` (spec, "Payload"). Full request bodies are kept for 90 days in `webhook_deliveries`, logged at INFO with 30-day retention, and shown to "all workspace members" (spec, "UI"). HTTP endpoints are allowed ("Validation"), so IBANs and tokens can travel in cleartext.
- Impact: every workspace member sees counterparty bank data and auth headers, the observability platform becomes a store of bank details, and there are compliance problems with data minimisation and retention. This is part of what makes F3 exploitable.
- Action: give finance users a status-only view (event, invoice ID, status code) and limit full request/response to `integrations:manage`. Drop bodies from application logs. Allow HTTP only behind an explicit per-workspace flag, or not at all. 2/9 customers asked for it, for staging only.

**P2 (fix during implementation)**
- Lost events have no reconciliation story: retries stop at about 24 h, but admins are emailed only at 72 h and there is no backfill. An `invoice.approved` that is dropped means a missed payment. Alert when retries run out, and document "poll the list endpoint with `updated_since` to reconcile".
- The 1/s average and 60/s peak assume one endpoint per event (9 M/month ≈ 3.5/s × 30% ≈ 1/s). Webhook jobs also share the queue with email and PDFs. Load-test a month-end run with slow receivers (10 s timeouts, 5 in-flight cap) to check that email and PDF jobs don't starve.
- The payload is "identical to its public API representation". Confirm whether a role that can create webhooks can also see bank details through the API. If not, webhooks bypass field-level permissions.
- The top accounting-firm request ("set up the same webhook for all of them from one account", 40 workspaces) needs one call per workspace. That's acceptable for v1, but say so explicitly.

## Alternatives
A managed webhook-sending service, or an open-source self-hosted one, gives you signing, SSRF-safe egress, retries and a delivery portal out of the box. That removes most of F2 and F3. The trade-off is sending IBAN-bearing payloads to a third party (self-hosted avoids this) and dependency cost. It's worth an hour's comparison before rebuilding egress isolation yourself.

## Keep
- At-least-once delivery with `event_id` dedup plus `data.version` instead of ordering. The one customer who asked for ordering was satisfied with versions after discussion.
- Full snapshot payloads (7/9 asked for them) and a test button that shows the receiver's response (6/9). Keep both, with the F2 and F4 limits applied.
- Reusing the existing event bus and job queue, plus the per-endpoint 5-in-flight cap and the 72 h auto-disable.
- Per-workspace feature flag with a 15-customer closed beta.

## Open questions
- Is the gateway's permission check tenant-scoped (F1)? Are workspace slugs immutable and never reused?
- Does the Integration Manager role see IBAN/BIC through the API today?
- Who owns the security-model decision (signing, HTTP support) before the January beta?

If you want something for the agent this afternoon: the dispatcher, delivery worker retry logic and data model can start, as long as the F1–F4 fixes are written into the spec before any public API, test or deliveries handler is built.