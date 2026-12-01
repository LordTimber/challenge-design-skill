**Verdict: REDESIGN REQUIRED (no-go for this afternoon)**

The need is real. 38% of API traffic is polling, and 7 of 9 customers asked for full payloads. But as written, the spec would give the agent an exploitable cross-tenant hole and a server-side request forgery (SSRF) hole to build. It would also put bank data and credentials where they shouldn't be. Several fixes change requirements: signing, HTTPS-only, who can see the delivery log, and where the worker runs. So the spec needs a revision and a quick re-check, not just a hint list for the agent. The revision should be small, roughly a day of editing.

*This review was done by me directly, not by a separate fresh-context reviewer, so it is not independent. Depth: standard.*

**Findings**

**F1 · P0 · confidence high · Security: no workspace-level authorization (cross-tenant access)**
- Evidence: the technical design's request handling only checks the `integrations:manage` permission. Create and list trust the `tenant_id` from the request body or query. Get, patch, delete, test, deliveries and replay load the endpoint by `id` with no check that the caller belongs to that workspace.
- Impact: an Admin of workspace A can read workspace B's endpoints, custom headers (bearer tokens) and delivery log with invoice and IBAN data. They can also repoint B's webhook and replay B's deliveries to a URL they control.
- Action: scope the permission to the workspace on every call. Derive the workspace from the endpoint row or check the caller's membership of the `tenant_id`, and add cross-tenant tests for every route. Use the immutable workspace id as the key, not the slug.

**F2 · P0 · confidence high · Security: SSRF from inside the core cluster**
- Evidence: any admin-supplied http/https URL is accepted. The worker follows 5 redirects. The test endpoint returns the response body and headers. The worker runs in the `core` namespace next to `billing-api` and `ledger-service`, with the default service account and the `core-services` cloud role.
- Impact: a customer can target the cloud metadata service or internal services and read the answer through the test panel or delivery log. With the `core-services` role, that could mean credential theft.
- Action: run the worker in an isolated namespace with no cloud role and a deny-by-default network policy. Send traffic through an egress proxy that blocks private, link-local and metadata ranges. Resolve DNS once and pin the IP. Re-validate any redirect target, or drop redirects. The static egress IPs then have to move to that isolated NAT.

**F3 · P1 · confidence high · Security: events are unauthenticated and sent over HTTP**
- Evidence: no payload signature. The draft customer docs present IP allowlisting plus a static bearer header as the security story. HTTP is allowed. Payloads include full IBAN and BIC, and there is a `vendor.bank_details_changed` event.
- Impact: anyone who can reach the receiver can forge an `invoice.approved` or bank-change event, and the ERP will book and pay it. IBANs and tokens travel in clear text over HTTP.
- Action: add per-endpoint HMAC signing with a secret and a timestamp, and document verification. Require HTTPS for production. If HTTP stays for 2 of 9 customers, make it an owner decision with a visible warning, or limit it to a flagged "staging" endpoint type. Drop the IP allowlist as a security claim.

**F4 · P1 · confidence high · Security/privacy: secrets and bank data exposed in storage and UI**
- Evidence:
  - Custom headers are stored as plaintext jsonb and returned by `GET /webhooks/{id}`.
  - Request headers and bodies are stored in `webhook_deliveries` for 90 days.
  - The same request/response details are logged at INFO and shipped to the observability platform for 30 days.
  - The Deliveries tab, with full request and response, is visible to all workspace members.
- Impact: every member can see bearer tokens and vendor bank details. Logs spread them further.
- Action:
  - Encrypt header values, make them write-only (show masked), and redact them in the delivery log and in all worker logs.
  - Restrict the full request/response view to `integrations:manage`. Give other members only status and event.
  - Consider storing a payload reference rather than the full snapshot.

**P2/P3**
- P2: the shared Postgres job queue also carries email and PDF jobs. 10 s timeouts and 5 in-flight deliveries per endpoint can make slow endpoints back up the shared queue at month-end. Use a separate queue or priority and a per-endpoint concurrency cap.
- P2: the volume math is thin. 9M events per month is about 3.5/s, and nothing shows how it becomes "1 delivery/s". Retries and stored bodies also drive load and partition size. Re-estimate using the real number of subscribed endpoints.
- P2: the test endpoint is synchronous, inside the API request, for up to 10 s, and echoes the response body. Rate-limit it, and consider limiting what it echoes once F2 is fixed.
- P2: the spec doesn't say what happens on endpoint deletion (delivery rows) or on a slug rename.
- P3: define whether API keys with the `integrations` scope are limited to one workspace.

**Experiments**
None needed. F1 to F4 are read directly from the design. A cross-tenant test and an SSRF probe against a staging build will confirm the fixes.

**Keep**
- At-least-once delivery with `event_id` de-duplication and `data.version`. This matches customer feedback (the one customer who asked for ordering was fine with versions).
- Full-snapshot payloads. 7 of 9 customers asked for them.
- The retry schedule. It adds up to about 24 h over 10 attempts, consistent with the spec.
- The 72 h auto-disable with admin email, and the feature-flag rollout with a closed beta.

**Open questions for you**
- Is HTTP for staging worth the risk, or do you want HTTPS-only (or a flagged staging type)?
- Should members who aren't admins see delivery details at all, or only status?
- Accounting firms with up to 40 client workspaces want one webhook across many. Do you want a supported multi-workspace model, or one endpoint per workspace for v1? This was in the interviews but not in the spec.

Once the spec covers F1 to F4, the agent's hand-off list can be short: tenant isolation tests, SSRF-safe egress, signing, and secret redaction.