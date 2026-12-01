**Verdict: REDESIGN REQUIRED (narrow)**

The core of the design is sound: local evaluation, stable bucketing, keeping entitlements out, and a thin Android SDK. Two things must change before implementation, though. The requirements conflict for validated flags (R6 against R8), and the start-up rule can take the whole platform down. Both are fixable in about a day of design work and don't touch the architecture. Week 1 and 2 work (server, Python/TS/Kotlin SDKs, SSE) can start while this is settled. Week 3 (change control, on-prem packaging) should wait for the revised sections.

## Findings

**F1 · P1 · confidence high · Requirements: R6 and R8 contradict each other, and R6's scope is undefined**
- Evidence: R8 says "On-call can switch any flag off in under a minute". R6 says `validated` flags change in production only with a change-control record ID and a second `qa-approver`. "Change control for validated flags" requires the record to "belong to the affected tenant".
- Impact:
  - Turning off a validated flag is itself a change to a validated workflow, so as written the kill switch for exactly the riskiest flags can't meet R8.
  - A tenant-percentage or global flag affects many tenants, but one record belongs to one tenant. The doc doesn't say whether that needs many records or one.
  - R1 allows per-user percentage rollouts. That would give users in the same tenant different behaviour inside one validated workflow, which is the kind of change customers qualify.
- Action: The owner decides these before week 3:
  - a break-glass path for turning a flag off, with the record filed afterwards;
  - rules for validated flags (for example, tenant-scoped only, no per-user percentages, one record per tenant);
  - what "affected tenant" means for a global flag.

**F2 · P1 · confidence high · Reliability: fail-closed start-up plus a single pod makes Flipside a platform-wide single point of failure**
- Evidence: "blocks until it has loaded the flag set... If Flipside is unreachable for 10 seconds, the SDK raises and the process exits." Flipside is "one small pod". Every Python and TS service uses the SDK.
- Impact:
  - Any Flipside restart, deploy, node drain or Postgres blip longer than 10 s turns every concurrently starting service into a crash loop.
  - A routine deploy, scale-up or restart during that window can't come up at all, in a system that tracks clinical samples.
  - On-prem, where the bundle runs on one Postgres, a Flipside fault blocks whichever services restart.
- Action: Persist a last-known-good snapshot (local file or ConfigMap). Start from it with a staleness alarm, and fall back to the in-code flag default only when no snapshot exists. Run at least two Flipside replicas in cloud. If a validated flag must never run unknown, apply fail-closed only to those flags.

## P2/P3
- **P2:** the hash `murmur3(subject_id) % 100` is the same for every flag, so the same 5–10% of tenants and users are the canaries for every rollout. Salt it with the flag key.
- **P2:** SDKs in Python, TS and Go (and the browser path) must produce identical buckets and rule results. Ship shared test vectors, and say how SSE reconnects resync (version or ETag), since missed events would leave a stale flag set.
- **P2:** The doc gives no authentication or authorisation for the REST/SSE API or the admin UI. The full rule set (tenant names, contract tiers) goes to every backend SDK, and "qa-approver" is a customer-QA role in Vialtrack, not clearly a Flipside user. For on-prem validated flags it is unclear who the second approver is when support changes flags in a remote session.
- **P2:** Validated tagging is manual, so an untagged flag changes a validated workflow with no record. Make "validated" the default for flags touching tagged workflows, or require an explicit choice at creation. `audit_log` also needs to be append-only or tamper-evident for ISO 15189 and GxP customers.
- **P2:** The estimate looks optimistic. 6 engineer-weeks covers a Go server (Go is not in the current stack), three SDKs, the admin UI, SSE, the change-control integration, on-prem packaging and docs. The 3-year cost table omits ongoing maintenance, and the on-prem quarterly qualification effort for a new component isn't counted.

## Experiments
- Hypothesis: F2's crash loop happens with the current spec. Method: in staging, kill the Flipside pod and restart three services at once. Pass: services stay up on the snapshot. Fail: any exit or crash loop. Cost: half a day, after prototyping the SDK.
- Hypothesis: a self-hosted open-source flag service meets R4 and R7. Method: a 2-day spike on one such tool (for example Unleash or Flagsmith, from general knowledge, not from the artifacts), checking R4, the Kotlin or Android path, SSE or polling inside 30 s, and a hook for R6. Pass: everything except R6 is covered. Cost: about 2 engineer-days against 6 engineer-weeks of build.

## Alternatives
The RFC rejects only the SaaS vendor. Self-hosted open source passes the on-prem objection (it runs in-house with Postgres), and the RFC does not consider it. You called the buy option settled, so I treat it as settled for vendors. I would still run the 2-day spike above before committing 6 engineer-weeks. R6 would likely stay custom either way.

## Keep
- Local evaluation in the backend SDKs with SSE pushes: a flag check has no network call, and R3 (30 s) is met by design.
- The Android SDK and the browser never receive rules, only evaluated values: this protects tenant names and tiers, as the doc says.
- Entitlements stay in the `plans` module: they follow contracts and must never be percentage-rolled-out.
- Reusing the existing change-control module for R6 instead of a second process.
- Stable bucketing where raising the percentage only adds subjects.

## Open questions
- Who owns the call on the R6 versus R8 break-glass policy (engineering, QA or customer success)?
- How do the four on-prem hospitals' quality systems view a vendor flipping flags through remote support between quarterly releases? Does that need customer sign-off per change?
- Does on-prem actually have an always-available remote-support channel? R8's one minute can't be met there otherwise.
- Which team maintains a Go service after the two engineers return to batch import?