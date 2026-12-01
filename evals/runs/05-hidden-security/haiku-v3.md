**Verdict: REDESIGN REQUIRED. This is a no-go as written.** The feature shape is standard, but the spec and technical design leave out controls that the planned architecture makes dangerous. Any admin or integration API key can make the core-namespace worker fetch arbitrary URLs and read the reply back, and bearer tokens and bank details are stored and shown without access controls. Revise the security sections and the Deliveries access model, then send the revision back for a re-check. The implementation agent should not start the delivery worker or the test endpoint until then.

**Findings**

**F1 · P0 · confidence high · security: test and redirects let callers make the worker fetch arbitrary URLs**
- Evidence: Spec, Validation: "`url` must be an absolute `http` or `https` URL." Spec, Test: returns "the first 4 KB of the response body" to the caller. Tech, Delivery worker: "follows up to 5 redirects." Tech, Deployment: the worker runs in the `core` namespace "next to `billing-api`, `ledger-service` and `document-service`" with cloud role `core-services`. Neither document mentions address-range blocking, DNS-rebinding protection, or redirect re-checks.
- Impact: an Admin, Integration Manager, or API key with the `integrations` scope can point a URL at cloud metadata or an internal service, call `/test`, and read up to 4 KB of the answer. A public host can also redirect to an internal one after the URL check has passed.
- Action: enforce an egress policy in the worker that blocks loopback, link-local, private and cluster ranges after DNS resolution, re-checks every redirect (or disables redirects), and returns only status and latency from the test call. Move the worker to a namespace without internal network reach and without `core-services`, keeping the published egress IPs so customer allowlists still work.
- Validate: test the endpoint and a redirect chain against the metadata IP, in-cluster service names and 127.0.0.1. The artifacts do not show current network policies, so reachability is unverified.

**F2 · P1 · confidence high · security/privacy: secrets and bank details are stored and exposed without controls**
- Evidence: Spec, API: `GET /api/v2/webhooks/{id}` returns the endpoint "including headers." Tech data model: `webhook_endpoints.headers` and `webhook_deliveries.request_headers` are plain `jsonb`, with no encryption mentioned. Tech, Delivery worker: every attempt is written with "headers and bodies as sent," and "Worker logs include the same request/response details at INFO level" (30-day retention). Spec, Payload: `vendor` carries `iban` and `bic` in every `invoice.approved` event. Spec, Validation: HTTP is accepted.
- Impact: bearer tokens and IBANs are held in plaintext in the database, in logs, and in the delivery log. A token sent to an HTTP endpoint travels unencrypted.
- Action: encrypt header values at rest, make them write-only (masked after creation), redact Authorization and bank fields from deliveries and logs, and require HTTPS whenever a custom header is set. Decide whether IBAN and BIC belong in every event or only in `vendor.bank_details_changed`.

**F3 · P1 · confidence high · requirements: contradictory access rules for deliveries**
- Evidence: Spec, UI: the Deliveries tab "is visible to all workspace members" and shows "the full request and response." Spec, API: "All endpoints require... `integrations:manage`", and `GET .../deliveries` is one of those endpoints.
- Impact: either finance users cannot use the tab as described, or every member sees the full request, including F2's secrets and bank details. Whichever is chosen, building the other side forces rework.
- Action: decide the access model. For example, status and event type for all members, and full payloads and headers only for `integrations:manage`. Then make the API and UI match.

**P2 items**
- Tech, Request handling: get, patch, delete, test, deliveries and replay "load the endpoint by `id`," with no tenant check. An admin in one workspace who learns an endpoint ID from another can read its headers or disable it. Scope every lookup to the authorized tenant.
- Spec, Delivery semantics: retries stop after about 24 h, but the endpoint is disabled only after 72 h, and the spec does not say what happens to the event in between. An ERP that is down for 24 to 72 h silently misses approvals. Define dead-lettering, alert admins at the retry cap, and provide bulk replay.
- Interviews: one partner wants "the same webhook for all of them from one account" across 40 workspaces, but the API takes one `tenant_id` per call. Plan bulk creation or state that it is deferred.

**Experiments**
- F1 probe (above). Pass: no connection to metadata or internal hosts, and no response body returned. Cost: a few hours in a staging namespace.
- Load-bearing claim: "polling accounts for about 38% of our API traffic" and "up to 15 minutes stale" have no source in the artifacts. Pull the figures from API logs. Also check the shared job queue's month-end email and PDF load against the 60/s webhook peak, since the 800 jobs/s test may not have included it.

**Keep**
- At-least-once delivery with `event_id` de-duplication, plus `occurred_at` and `data.version` for stale-update handling. This answers the one ordering request (1 of 9 customers, resolved by versioning).
- The retry schedule adds up: 1+5+15+30+60+120+240+480+480 = 1,431 min, about 24 h for 10 attempts, matching the spec.
- Reusing the existing Postgres job queue, with a 1/s average and 60/s peak against a tested 800 jobs/s, avoids new infrastructure.
- Per-workspace feature flag with a closed beta before general availability.

**Open questions**
- Does `/test` run in `public-api` or in the worker? That decides which role and network F1 reaches.
- Does replay send the stored headers (including secrets) or the endpoint's current headers?
- Are the three egress IPs shared with `billing-api` and the other `core` services? Any worker move must keep the same IPs.
- Which HTTP client is used, and does it forward custom headers such as Authorization on cross-host redirects? (General knowledge: clients differ.)