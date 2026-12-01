**Verdict: REDESIGN REQUIRED** (a narrow revision, then a short re-check)

The core design is sound: local evaluation in the backend SDKs, evaluated-only flags for the browser and Android, and entitlements kept out of Flipside. It is not ready to start as written, because two requirements contradict each other. R6 (validated flags need a change-control record and a second approver) conflicts with R8 (on-call can switch any flag off in under a minute). The R6 flow is also too vague to build. The start-up rule makes Flipside a single point of failure for every service. Before January, write a short RFC addendum covering F1 and F2, then re-check it. The week 1-2 work (server, data model, Python SDK, SSE) does not depend on the addendum.

The build-vs-buy decision is treated as settled and not reopened.

**F1 · P1 · confidence high · requirements: R6 and R8 contradict each other, and R6 is underspecified**
- Evidence: R8 says any flag can be switched off in under a minute. R6 says a `validated` flag can only change in production with a record ID and a second `qa-approver`. The RFC never gives the kill switch an exemption. R6 also checks that the record "belongs to the affected tenant", but flags roll out by percentage, by user, and across tenants. The RFC does not say who the `qa-approver` is. It describes customer QA teams approving changes, but the people editing flags are our staff, and on-prem it is our support team over a remote session. The check is described only as the admin UI "asks"; nothing says the REST API enforces it.
- Impact: during an incident on a validated workflow, on-call either waits for approval or bypasses the control. The control is also bypassable through the API. A multi-tenant ramp of a validated flag has no defined record. On-prem validated changes have no defined approver.
- Action: the owner decides these points, then they go into the RFC:
  - A break-glass rule: off-only, exempt from approval, with a mandatory after-the-fact record and a flag in the audit log.
  - Whether validated flags may use percentage rollouts at all. Users in the same lab seeing different behaviour on a qualified workflow is itself a validation problem.
  - The record-to-tenant model for multi-tenant flags.
  - Who approves for on-prem.
  - Enforcement in the API, not only in the UI.

**F2 · P1 · confidence high · availability: fail-closed start-up makes Flipside a single point of failure**
- Evidence: each backend SDK blocks, then exits after 10 s if Flipside is unreachable. Flipside is "one small pod". The RFC does not describe SSE reconnection or resync, or what an SDK does with its last-known flags when the stream drops.
- Impact: a Flipside restart, node drain or bad deploy, coinciding with any service restart, scale-up or deploy, takes down the API and workers for lab customers. That includes the on-prem sites, which have no one to intervene. It also defeats the purpose of kill switches, which should reduce incidents.
- Action: start from a persisted last-known-good snapshot, or from per-flag defaults compiled into the code. Keep serving from memory when the stream is lost, and resync on reconnect. Alert on staleness instead of crashing. Run at least two replicas.
- Validate: a failure drill covering Flipside down while a service restarts, and a network partition that outlasts the SSE connection.

**P2/P3**
- **F3 · P2 · on-prem is one paragraph.** It does not cover the Flipside server versus SDK version skew with a quarterly release cadence, flag definitions that must match the code release shipped to that site, or how the admin UI is reached and who has access. It also says support manages flags "through the customer's remote-support session" for sites with no outbound internet access. Confirm that path exists.
- **F4 · P2 · the R8 one-minute kill switch holds only for backend services.** The BFF evaluates flags "for the session", so the browser keeps stale values. Android refreshes only on foreground, and scanners may stay foregrounded through a shift. Re-evaluate per request or on a short TTL, add a push or poll for Android while foregrounded, and define the offline cache behaviour.
- **F5 · P2 · no access control or audit integrity is specified.** The RFC says nothing about admin UI authentication or roles, SDK credentials, or what the rules, which reference tenant names and tiers, expose. The audit log sits in the same Postgres with no tamper-evidence, which GxP customers will ask about. Target rules by tenant ID rather than name.
- **F6 · P2 · bucketing.** `murmur3(subject_id) % 100` uses the same bucket for every flag, so the same 10% of users or tenants get every early rollout. Salt it with the flag key.
- **F7 · P2 · cost and schedule are optimistic.** The 3-year column is a flat $21,000 with no ownership, upgrade or on-call time, and the engineers go back to batch-import afterwards. Go is not in the current stack. Week 3 holds the hardest parts (R6 flow, on-prem packaging, docs) with no slack. Name an owner and a maintenance budget, and consider moving the R6 flow earlier.

**Experiments**
- No P0/P1 is below high confidence, so no experiment is required. The failure drill under F2 is the one worth running early, on the week 1-2 prototype, at about half a day.

**Keep**
- Local, in-process evaluation in the backend SDKs with SSE push: no network call per check, and it can meet the 30 s propagation target (R3).
- Android and the browser never see rules, only evaluated values. This keeps tenant names and tiers out of clients.
- Entitlements stay in the core API `plans` module. Contract-driven features must not be percentage-rolled, and the RFC states this boundary.
- Reusing the existing change-control module for R6, rather than building a second process. The mechanism is right; F1 is about its semantics.
- Monotonic percentage ramps from a stable bucket, so nobody flips back and forth during a ramp.

**Open questions for the owner**
- What is the break-glass policy for validated flags (F1)?
- Who approves validated flag changes at on-prem sites: customer QA or our staff?
- Were self-hosted open-source flag services evaluated? This is not the vendor SaaS option you excluded, and the RFC does not mention it. A one-line answer in the RFC would pre-empt the question.
- Who owns Flipside after week 3?