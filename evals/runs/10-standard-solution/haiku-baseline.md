**Verdict: not yet solid enough to build as written.** The core is sound: local evaluation in the SDKs fed by SSE, a stable percentage bucket, an audit table, and keeping entitlements out of Flipside. Sprint 1 can start on the backend skeleton, but three contradictions and several missing decisions need answers before the parts that depend on them are built.

**Blocking issues**

1. **R6 contradicts R8.** Validated flags need a change-control record and a second approver, but on-call must be able to switch any flag off in under a minute. The RFC has no emergency path. Decide between a break-glass switch (immediate, with a mandatory retrospective change record) and treating kill switches on validated flags as change requests. This shapes the pending-state model, so settle it before building the approval flow.

2. **Fail-closed start-up couples every service to Flipside.** If Flipside is unreachable for 10 seconds, every backend process exits and restarts in a loop. That makes a kill-switch service a single point of failure for the whole platform, cloud and on-prem. The RFC has no last-known-good cache, no per-flag code defaults, and no behaviour for a stale SSE stream. Proposed fix: SDKs persist the last flag set and start from it, call sites carry code defaults, and fail-closed applies only when there is no cache at all.

3. **R8 and R3 don't cover every client.** The Android app only refreshes on foreground, and the browser gets a map from the BFF with no refresh defined. So "under a minute" holds only for backend services. Either define browser and Android refresh, or narrow R8 to say so.

4. **On-prem and validation scope is underspecified.**
   - The four on-prem labs take releases quarterly, so the kill-switch benefit does not reach them until a bundle ships. The RFC should say when.
   - Support changing flags through a remote-support session could bypass R6's second approver unless the on-prem path enforces the same rule. Also name who the `qa-approver` is there: the customer's QA or Vialtrack staff.
   - Flipside changes the behaviour of validated workflows, so it probably needs its own risk assessment and validation (URS, IQ/OQ). The RFC does not mention this.
   - Tagging `validated` is manual, and nothing enforces it for a flag that gates a validated workflow.
   - The audit log is a plain Postgres table. For ALCOA+/GxP it needs append-only protection, integrity checks, retention and export.

**Significant but not blocking**

- **No per-flag salt in bucketing.** Every flag uses the same murmur3 bucket for a subject, so the same tenants are first into every rollout. Salt the hash with the flag key.
- **Cross-language hashing.** Python, TypeScript and Kotlin must produce identical buckets. Shared test vectors are needed.
- **Plan targeting contradicts "entitlements stay out."** R2 targets on plan, but the design section keeps plan entitlements out of Flipside. Decide whether plan is a copied attribute (with a sync and a source of truth) or not targetable.
- **Missing details:** the default when a flag is unknown, flag lifecycle and removal, admin RBAC (who can flip a non-validated production flag), SDK-to-server auth, and resync after missed SSE events.
- **Go is not in the stack.** Background lists Python, TypeScript, Kotlin and Postgres. A new server language for seven engineers is an operating cost, so confirm it is intended.
- **Alternatives omit self-hosted open-source flag services** (for example Unleash or Flagsmith). The rejection of SaaS does not cover them, and they could meet R4 on-prem. This may not change the decision, but the RFC should show it was considered.
- **Estimate is optimistic.** Six engineer-weeks covers the server, three SDKs, SSE, admin UI, change control, audit view, on-prem packaging and docs. It leaves no room for testing, security review, validation, or the Go ramp-up. The three-year SaaS figure is flat at $13,800, though the text says it rises with MAUs. The comparison also leaves out maintenance and on-call. The RFC names no first consumer flag and no success criteria.

**Recommendation**

Start Sprint 1 on the parts that don't depend on the open decisions: the Go-or-Python decision, murmur3 test vectors, the data model, the evaluation engine, the audit table, and the Python SDK with caching and code defaults. Hold the R6 approval flow, admin RBAC, on-prem packaging and client refresh until these are recorded in the RFC: the break-glass decision (item 1), the start-up failure mode (item 2), on-prem scope and approver ownership, the validation approach, the Go-or-Python choice, and the plan-attribute decision.

I reviewed only `$EVAL_SCRATCH/runs/2b3ab4/artifacts/rfc-014-flipside.md`. I did not check Unleash or Flagsmith licensing or features.