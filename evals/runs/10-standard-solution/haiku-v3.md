**Verdict: REDESIGN REQUIRED.** RFC-014 is not solid enough to start implementation as written. The core evaluation model is sound, but three P1 problems change what would be built: the SDK failure contract, the scope of change control for validated flags, and the on-prem operating model. Revise those sections, then re-check before Sprint 1 starts on them. The evaluation engine is not affected and can start now.

**Findings**

**F1 · P1 · confidence high · failure and recovery: a flag-service outage stops every backend service, including on-prem**
- Evidence: "Start-up behaviour": "If the Flipside server is unreachable for 10 seconds, the SDK raises and the process exits ... Kubernetes restarts the process until Flipside is reachable again." Core API, workers and the BFF all embed the SDKs. Flipside is "one small pod", on-prem it "uses the bundle's existing Postgres", and no replicas or cache are mentioned. The RFC does not say what SDKs do when the SSE stream drops after start-up.
- Impact: a Flipside pod, Postgres or network failure takes down the whole product, in cloud and in four labs where the fix is a remote-support session. A cluster-wide restart sends every pod to one pod at the same time. The kill switch is unusable during exactly the incident it is meant for.
- Action: replace fail-closed start-up with a last-known-good snapshot cached on disk, plus a declared default per flag at each call site. Alert on staleness. Run at least two replicas in cloud. This changes the SDK contract, which is why it is P1 and not an implementation detail.

**F2 · P1 · confidence high · compliance: R6 change control does not fit flags that span tenants or on-prem installs**
- Evidence: R6 requires "a change-control record ID and approval by a second person". The change-control section says Flipside checks that the record "belongs to the affected tenant". But rollouts are per subject across "210 lab customers", and the "Background" section says the record approval already works inside Vialtrack, which is customer-side. On-prem, "Our support team manages flags there through the customer's remote-support session", so the vendor may be the one making the change.
- Impact: a 10% to 50% ramp of a validated flag touches many tenants, each with its own QA record, so the "belongs to the affected tenant" check has no single answer. The data model has nowhere to hold a pending change. Nothing prevents the requester from approving their own change. On-prem, nothing says the second approver is the customer's QA rather than vendor staff, which is the control R6 exists to provide.
- Action: define the unit of a validated change (per flag, per tenant set, or per installation), add a pending state with approver not equal to requester enforced, specify the on-prem approver as the customer's QA identity, and decide whether vendor support may ever change validated flags there. This changes the data model and workflow, so it is rework if left open.

**F3 · P1 · confidence high · operations: R8 (one-minute kill switch) is not designed for on-prem, and each install's flag state is unmanaged**
- Evidence: R8 says "On-call can switch any flag off in under a minute" with no installation qualifier. The on-prem section routes flag changes through a remote-support session. Labs "take a release once a quarter", and each install runs its own Flipside.
- Impact: for the four hospital labs, the kill switch depends on a remote session that the RFC does not time. R8 is only met in cloud, and the RFC does not say so. Flag state per install drifts from cloud between quarterly releases, and combinations of flags that the vendor never tested can run in production.
- Action: either restate R8 as cloud-only and specify the on-prem path (for example a local admin UI for the customer's authorised administrator, using the F2 change records), or set a time bound and accept it. Define how flag defaults and states ship with each quarterly release, and which combinations are tested.

**P2 items**
- Bucketing has no per-flag salt: `bucket = murmur3_32(subject_id) % 100` means the same subjects get every rollout first. Hash the flag key as well. Confidence high.
- Plan targeting conflicts with the entitlement boundary: R2 requires targeting on "plan", while "Entitlements stay where they are" says entitlements must never be rolled out through a flag. Decide whether plan is a read-only attribute and forbid entitlement-type flags. Confidence medium.
- No flag lifecycle or availability plan: one pod, no owners, no expiry, no removal path for flags. Validated flags will accumulate. Confidence high.
- The control plane has no security model: no auth is described for the admin API, the SSE endpoint or SDK access. A flag switches behaviour for all tenants. Confidence high.
- Plan and cost: Go is not in the stated stack ("Python, TypeScript, Kotlin, Postgres, Kubernetes"). Two engineers in three weeks must deliver a server, three SDKs, an admin UI, change-control integration and on-prem packaging with no buffer. The three-year build cost of $21,000 assumes zero maintenance. Confidence medium.

**Alternatives**
Pull-based SDKs: poll Flipside every 10 to 15 seconds and cache the last good snapshot on disk. This meets R3's 30 seconds without SSE reconnect and resync logic, and turns a Flipside outage into a staleness problem instead of an outage. It removes most of the Week 2 streaming work. The trade-off is extra load per pod, which is small.

**Experiments**
- Spike (two engineers, up to three days): run the server and the Python SDK with the snapshot fallback, stop Flipside, and confirm services start with declared defaults inside the on-prem bundle. This also settles whether Go is workable for the team. Pass: services run with Flipside down and the Go-or-not decision is made.

**Keep**
- Local evaluation in each SDK (an in-process lookup, no network call per check). Keep it and change only the failure path (F1).
- The browser never sees rules; the BFF returns evaluated booleans, because rules name tenants and contract tiers.
- Android never sees rules and gets server-side evaluation on each foreground.
- Stable bucketing with "raising the percentage only adds subjects". With `enabled = bucket < p`, the enabled set only grows as p grows, so this holds.
- Build rather than buy for on-prem reasons (settled; R4 is the reason).

**Open questions**
- Which record approves a validated change that spans tenants, and can vendor staff ever hold `qa-approver` on-prem?
- Where does `rollout_percentage` live, on the flag or on the rule? What does a matched rule return? How is app version compared?
- Does the on-prem bundle ship the admin UI?
- Does Flipside itself need validation evidence for the ISO 15189 and GxP customers, since it changes validated behaviour?
- Will the four labs accept a default-based fallback in place of fail-closed?

**Sprint 1 recommendation:** start the evaluation engine and its conformance test vectors (bucketing with a per-flag salt, rule ordering, defaults). None of F1 to F3 changes these. Hold the start-up code, the change-control flow and the on-prem packaging until the RFC is revised and re-checked.