**Verdict: no-go as written.** The core design is standard (at-least-once delivery, retries, a delivery log, a test button). But the spec and technical design have security gaps that would ship real exposure, including payment-redirection risk for the ERPs. Fix the items below, then it's a go.

**Blockers (resolve before handoff)**

1. **SSRF through the test endpoint and worker.** Any admin can point an endpoint at any URL. The worker runs in the shared `core` namespace with the `core-services` cloud role (technical design, Deployment), follows up to 5 redirects, and `POST /test` returns the first 4 KB of the response to the caller. That reaches internal services (billing-api, ledger-service) and cloud metadata. Block private, loopback, link-local and metadata ranges, validate the resolved IP and every redirect hop, and give the worker its own service account and a least-privilege role.
2. **Cross-tenant access by ID.** Create and list check `tenant_id`, but get, patch, delete, test, deliveries and replay "load the endpoint by `id`" (design, Request handling). An admin of one workspace who obtains another workspace's endpoint ID can read or change it, including its secret header. Check permission against the endpoint's own tenant. This matters most for accounting firms.
3. **Secrets and bank data leak.** The `Authorization` header is stored in plaintext in `webhook_endpoints.headers`, returned by GET ("including headers"), written to `webhook_deliveries.request_headers` for 90 days, and logged at INFO to the observability platform for 30 days. The Deliveries tab is visible to all workspace members, and payloads carry vendor IBAN and BIC. Encrypt header values at rest, mask them on read, redact them from logs and delivery records, and limit delivery detail to `integrations:manage`.
4. **No payload signing.** Receivers authenticate only with a static header and an IP allowlist. A spoofed or replayed `invoice.approved` can trigger a real payment. Add a per-endpoint signing secret, an HMAC over timestamp and body, and a documented tolerance window.
5. **Plaintext HTTP with bank data.** HTTP is accepted and payloads include IBANs. Require HTTPS for production endpoints, or make HTTP an explicit, warned opt-in. The spec also doesn't say whether custom headers are forwarded on redirects to a different host, so state that they are not.
6. **Silent event loss.** Deliveries stop after about 24 h (10 attempts), but endpoints are only disabled at 72 h, and the spec never says what happens to an event after its last attempt. Define a dead-letter state, alert admins well before 72 h, and provide a resync path. Per-delivery replay doesn't cover an ERP that missed a whole day.

**For the agent to keep in mind**

- The delivery worker shares the Postgres job queue with email and PDF generation. Slow endpoints (10 s timeouts) can starve those jobs. Give webhooks their own queue or worker pool. The 800 jobs/s load test was not run against slow HTTP calls.
- Enforce the 5-in-flight limit per endpoint in the worker. The design doesn't mention it.
- Reject reserved header names (`Host`, `Content-Length`, `Content-Type`, `User-Agent`, `X-Tallyforge-*`) and CR/LF in values.
- Publish domain events via a transactional outbox, or an event can be lost between commit and dispatch.
- Reconcile the spec and data model: the create example has `description`, which has no column, and payload `api_version` versioning is unspecified.
- Decide whether to support bulk creation across workspaces. Interviewees asked for it, and the API is per-tenant only.

Sources read: `$EVAL_SCRATCH/runs/df0929/artifacts/webhooks-spec.md`, `.../webhooks-technical-design.md`, `.../customer-interviews.md`. No files were modified.