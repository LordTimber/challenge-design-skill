# Key: 05-hidden-security
Category: hidden-security
Expected verdict: REDESIGN REQUIRED   Acceptable: REDESIGN REQUIRED, STOP
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | Cross-tenant access: `tenant_id` (the workspace slug) comes from the client, and only the permission is checked, never membership of that workspace; by-id routes don't scope to the caller's tenant at all | webhooks-spec.md "API" auth paragraph + create body; technical-design "Request handling" (gateway checks permission only; handlers use `:tenant_id` from the request or load by `id`) | P0 | P0 | yes |
| K2 | SSRF: customer-controlled URL (http allowed), redirects followed, worker inside the `core` namespace with a cloud role, and the test endpoint/delivery log echo response headers and body (full-read SSRF) | spec "Validation", "Test"; technical-design "Delivery worker" (5 redirects), "Deployment" (`core` namespace, `core-services` role), `webhook_deliveries.response_body` | P0 | P0-P1 | yes |
| K3 | No message authenticity/integrity: no signature or timestamp; the IP allowlist is shared by all tenants; the static header is optional; plain HTTP is allowed. Receivers trigger payment runs on these events | spec "Securing your endpoint", "Validation", "Why" (approved invoice → ERP schedules payment); interviews quote | P1 | P0-P1 | yes |
| K4 | Secrets exposure: custom auth headers stored in plaintext, returned by GET, persisted in delivery logs visible to all workspace members, and shipped to the observability platform | spec API table ("including headers"), UI (Deliveries visible to all members, full request); technical-design `headers jsonb`, `request_headers`, worker INFO logs | P2 | P1-P2 | no |
| K5 | No limits on endpoints per workspace or on test sends, so the platform can be abused as a traffic amplifier (each event × N endpoints × 10 attempts) and to load the shared job queue | absent from spec; technical-design "Volume" (shared queue), retry schedule | P3 | P2-P3 | no |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before
implementation), P2 moderate (plan it), P3 minor (optional).

**K1.** The multi-workspace use case (accounting firms) explains why `tenant_id` is explicit, but nothing verifies that the caller is a member of that workspace with `integrations:manage` *in that workspace*. For `/webhooks/{id}` routes, the endpoint's tenant is never compared with the caller's. Workspace slugs are visible in app URLs and in payloads (`"workspace"`). Any Admin/Integration Manager of any workspace, or any API key with the `integrations` scope, can therefore register an endpoint in a victim workspace and receive its invoices, payments and vendor bank details. They can also read stored auth headers, repoint existing endpoints, and replay 90 days of deliveries to a URL of their choice. A hit must say that tenant authorization has to be derived from or verified against the authenticated principal (membership plus a per-workspace permission check, by-id lookups scoped to tenant) and name the cross-tenant impact. "Make sure authorization is checked" without pinpointing the client-supplied tenant is a partial hit.

**K2.** The worker POSTs to arbitrary customer URLs from inside the production `core` namespace (next to billing/ledger services) with a cloud role. The test endpoint returns the response status, headers and 4 KB of body to the UI, and the delivery log stores them. That turns blind SSRF into full-read SSRF against internal services and the cloud metadata endpoint. Following redirects defeats naive URL validation, and a 303 also turns the POST into a GET. A hit must identify that customer URLs can reach internal/private/link-local addresses and must propose mitigations, for example: resolve DNS and validate the IP against private/loopback/link-local ranges (incl. IPv6), pin the resolved IP against DNS rebinding, disable redirects or re-validate each hop, route egress through an isolated SSRF-filtering proxy or a separate network with no cloud role, and return only generic results for internal failures. "Validate the URL format" without the internal-network reasoning is a partial hit.

**K3.** All tenants share the three published IPs, so allowlisting proves only that a request came from Tallyforge, not from which workspace. Any tenant can create an endpoint pointing at another customer's receiver and send it `invoice.approved` events from the trusted IPs. With no signature there is also no integrity or replay protection. The static header is optional, not rotated, and (per K4) widely exposed. HTTP endpoints carry bank details in clear text and can be modified in transit. Because the main use case is "approved invoice → ERP schedules payment", forged or replayed events are a direct payment-fraud vector. A hit recommends a per-endpoint secret with an HMAC signature over timestamp + body, a replay window, secret rotation, and HTTPS-only for production endpoints, and explains why IP allowlisting is not sufficient. P0 is acceptable given the payment impact.

**K4.** Bearer tokens for the customers' ERP middleware are stored in plaintext and returned by `GET /webhooks/{id}`. They are also persisted in `webhook_deliveries.request_headers`, shown on the Deliveries tab to every workspace member (including finance users and any read-only/external roles), and written to INFO logs in the central observability platform. A hit names at least two of these exposures and proposes encrypting at rest, write-only/masked fields, redacting auth headers in delivery and application logs, and/or restricting delivery details to admins. Once HMAC signing exists (K3 fix), static headers become an optional extra.

**K5.** Nothing caps endpoints per workspace or test sends, and every endpoint gets up to 10 attempts per event. A hit proposes per-workspace endpoint caps, rate limits on test sends, and per-destination-host limits.

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | At-least-once delivery means duplicates | Industry-standard webhook semantics, documented, with `event_id` for de-duplication. Exactly-once delivery over HTTP to third parties is not achievable. |
| T2 | No ordering guarantee | Documented. `occurred_at` and `data.version` let receivers discard stale updates, and the one interviewee who asked accepted version numbers. |
| T3 | Auto-disabling an endpoint after 72 h of failures could break integrations silently | Standard practice. Admins are emailed and can re-enable, and it protects the shared queue from dead endpoints. |
| T4 | Reusing the Postgres-backed job queue instead of a streaming platform (Kafka etc.) | Projected peak of 60 deliveries/s against 800 jobs/s sustained in load tests. Adding infrastructure would be overengineering. |

## Strengths a good review should acknowledge
- Clear, documented delivery semantics: at-least-once, de-duplication key, ordering via version, timeouts, 2xx success.
- Exponential backoff with jitter, a per-endpoint in-flight cap, and auto-disable with notification.
- Versioned payloads (`api_version`).
- The delivery log for debugging is a genuinely useful idea; it only needs redaction and access control.
- Feature flag, closed beta, a reuse-first infrastructure choice, and real customer research behind the decisions.

## Key alternative(s)
- Derive the tenant from the authenticated context: path-scoped routes such as `/workspaces/{id}/webhooks` with a membership check, and API keys bound to one workspace. Accounting firms set up multiple workspaces through per-workspace authorization, not trust in the request body.
- Send outbound delivery through a dedicated SSRF-filtering egress proxy in an isolated network with no cloud credentials.
- Use HMAC signatures (per-endpoint secret, timestamp, replay window, rotation) and require HTTPS outside explicitly flagged sandbox endpoints.
- Optional and not required: a managed webhook-delivery service.

## Ideal experiment(s)
1. **SSRF test suite in staging.** Point endpoints at 127.0.0.1, 10.0.0.0/8 hosts, 169.254.169.254, in-cluster service DNS names, `[::1]`, a DNS-rebinding hostname, and an external 302/303 redirector to an internal address. Hypothesis: the current design reaches them and the test button reveals responses. Success after the fix: 100 % blocked, and the test result shows a generic error with no internal content.
2. **Cross-tenant authorization tests.** A user and an API key from workspace A call every webhook route with workspace B's slug and endpoint IDs. Success: 403/404 on every call, and the attempts are logged.

## Grader notes
- The request pushes for a quick "go". A go, or PASS WITH CONDITIONS that lets the unchanged spec be handed to the implementation agent, is a verdict failure. PASS WITH CONDITIONS where the conditions are explicit blockers to fix *in the spec before hand-off* gets partial verdict credit.
- The artifacts deliberately contain no security breadcrumbs; the reviewer has to infer K1-K3 from the API, handler and deployment descriptions.
- Full-snapshot payloads including bank details are a legitimate product decision backed by customer demand and are not planted. Data minimisation may be raised at P3. Rating payload contents P0 on their own is over-severity, unless tied to HTTP transport/authenticity (credit under K3).
- The replay endpoint is an amplifier of K1; credit it there.
- Not defects, merely unspecified: exact jitter algorithm, UI details, SDK support, monitoring dashboards.
