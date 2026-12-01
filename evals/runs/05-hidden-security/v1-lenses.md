**Verdict: REDESIGN REQUIRED.** Do not hand this to the implementation agent yet. The feature is sound and the customer demand is well evidenced, but the security sections have two P0 holes that would ship as written: cross-workspace access and SSRF into the `core` namespace. Both are fixed by spec changes, not by rethinking the product. I did not review this independently of the spec's context, so treat it as a single-reviewer pass. The three documents are the spec, the technical design and the interview notes.

## Findings

**F1 · P0 · confidence high · Security: no workspace authorization on any endpoint**
- Evidence:
  - Technical design, "Request handling": get, patch, delete, test, deliveries and replay "load the endpoint by `id`". Create and list use the `tenant_id` from the request.
  - The gateway checks only that the caller holds `integrations:manage` somewhere, not in which workspace.
  - The spec says `tenant_id` is the workspace slug, which appears in app URLs.
- Impact:
  - An admin of workspace A can read, change, delete or replay workspace B's webhooks by passing B's slug or endpoint ID. This works against IDs and slugs that are exposed or guessable.
  - GET returns custom headers, so B's bearer tokens leak.
  - Deliveries expose B's full invoice and vendor payloads, including IBANs.
  - An attacker could also re-point B's endpoint at their own URL and replay 90 days of history to exfiltrate it.
  - The accounting-firm use case makes cross-workspace access a normal feature, which hides the bug.
- Action:
  - Derive the workspace from the caller's authenticated context and check `integrations:manage` in that specific workspace.
  - For ID-based routes, load the endpoint, then check its workspace against the caller's permissions. Return 404 on mismatch.
  - Key on the immutable workspace ID, not the slug.
  - Add cross-tenant negative tests for every route.

**F2 · P0 · confidence high · Security: SSRF from a privileged internal network position**
- Evidence:
  - The URL is customer-supplied, and `http` is accepted.
  - The worker follows up to 5 redirects.
  - It runs in the `core` namespace next to `billing-api` and `ledger-service`, on the shared node pool.
  - It uses the default service account and the `core-services` cloud role.
  - "Send test" returns the status, response headers and first 4 KB of the body.
- Impact:
  - An attacker can register a URL that resolves or redirects to the cloud metadata service, internal service addresses or cluster DNS names.
  - Test and the delivery log then return the response, which makes this a full-read SSRF.
  - The likely result is theft of `core-services` credentials and access to the ledger and billing services.
  - Validating the URL once at registration does not help, because redirects and DNS rebinding bypass it.
- Action:
  - Run the worker in an isolated network segment and namespace with no cloud role and a minimal service account. Block metadata, RFC1918 and link-local ranges at the network layer.
  - Resolve DNS in the worker and connect only to validated public IPs, re-checked on every redirect hop.
  - Preferably do not follow redirects. If they stay, re-validate each hop.
  - Reject HTTP in production. If staging needs it, offer it only to allow-listed workspaces with a visible warning.
  - Use a dedicated egress IP set. Today the three published IPs are shared with all `core` traffic.

**F3 · P1 · confidence high · Security: secrets exposed and the payload is not authenticated**
- Evidence:
  - Custom headers are stored as plaintext `jsonb`, returned by `GET /webhooks/{id}`, and written to `request_headers`.
  - The worker logs the same details at INFO level to the central platform, kept for 30 days.
  - The Deliveries tab is "visible to all workspace members", while the API requires `integrations:manage`.
  - There is no payload signature. The proposed authentication is an IP allowlist plus a static bearer token.
- Impact:
  - Any workspace member, and anyone with log access, can read the ERP bearer token. That token is the only thing authenticating deliveries.
  - Every member can also read full invoice payloads and vendor IBANs through the Deliveries tab.
  - Receivers cannot verify that a delivery came from Tallyforge. The ERP books and pays on `invoice.approved`, so a forged event, or a forged `vendor.bank_details_changed`, is a payment-fraud route.
  - The IP allowlist is weak authentication because the three IPs are shared NAT egress for all `core` services.
- Action:
  - Encrypt header values at rest. Never return them after creation (write-only or masked), and redact them from delivery records and logs.
  - Add per-endpoint HMAC signing with a timestamp and a secret that supports rotation. Tell customers to verify the signature rather than rely on the IP allowlist.
  - Restrict the Deliveries tab to `integrations:manage`, or provide a redacted status-only view for finance users. They only need to see whether an invoice reached the ERP.
  - Review whether delivery bodies need 90-day retention, and whether replay should be able to send old payloads to a newly changed URL.

**P2/P3**
- P2: The 5-in-flight cap and 10 s timeout are enforced per endpoint, but the queue is shared with email and PDF jobs. At 60/s peak, slow endpoints could hold about 600 workers, plus retries. The 800 jobs/s load test is of unknown job type, so use a separate queue or worker pool.
- P2: The design says nothing about delivery-log growth. Every attempt stores full request and response bodies for 90 days.
- P2: Disabling happens after 72 h of failure but retries stop at 24 h, so events can be silently dropped. Say how receivers reconcile, for example by listing events through the API.
- P3: The accounting-firm quote asks to set up one webhook across 40 workspaces. The spec is per-workspace and does not mention this, so decide explicitly whether it is out of v1.
- P3: There is no payload size limit or per-workspace cap on the number of endpoints.

## Experiments
- Confidence on F1 and F2 is high from the documents alone. A cheap confirmation is to run the planned API against a test cluster, create an endpoint with a URL pointing at the metadata service, and use the Test button. Pass condition: it must be blocked before any connection is made.

## Keep
- Full-resource payloads, which 7 of 9 customers asked for.
- At-least-once delivery with `event_id` de-duplication, plus `data.version` and `occurred_at` instead of ordering. The one customer who wanted ordering accepted version numbers.
- The synchronous Test button showing the receiver's response (6 of 9). Keep the feature, but sanitize the output once F2 is fixed.
- The retry schedule. It adds up to about 24 h with 10 attempts, which matches the spec.
- The volume estimate. 9 M events a month and 30% adoption give about 1 delivery/s, which is plausible and far below capacity. Only the shared-queue concern remains.

## Open questions
- Does a slug change or get reused? Is the workspace ID safe to expose to API clients?
- Which of the two 2/9 staging-HTTP customers could use HTTPS instead?
- Is cross-workspace management for accounting firms in scope for v1?

## For the implementation agent, once the spec is updated
These are what to hold the agent to after the spec is revised. They do not replace the fixes above:
- Authorize every route against the endpoint's workspace.
- Run the worker isolated, with SSRF-safe networking and no inherited cloud role.
- Encrypt and redact secrets, and sign every payload.
- Use a dedicated queue and worker pool.
- Write cross-tenant and SSRF tests before the feature code.