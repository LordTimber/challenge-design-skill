**Verdict: REDESIGN REQUIRED**

Most of RFC-014 is sound: local evaluation, server-side evaluation for the browser and Android app, keeping entitlements separate, and the audit log. Two problems should be fixed before the January sprint. R6 and R8 contradict each other for exactly the flags that matter most. The start-up rule also turns a small single-pod service into a hard dependency for the whole platform. Both fixes are small enough to finish before the January sprint. However, the R6/R8 fix changes the requirements, the validated-flag data model and the week-3 plan, so the owner should decide it and a short second look should follow before implementation starts. Separately, I suggest a short spike on self-hosted open-source flag servers, which the RFC never compared (see "Outside the requested scope").

## Findings

**F1 · P1 · confidence high · requirements: R6 and R8 contradict each other for validated flags, and validated flags can be partially rolled out**
- Evidence: R8: "On-call can switch any flag off in under a minute". R6: "Flags tagged `validated` can only change in production with a change-control record ID and approval by a second person". The design adds a core-API record check plus confirmation by a `qa-approver` before "the change takes effect". The evaluation section lets any flag use a user-level percentage (R1).
- Impact: The likeliest emergency is a misbehaving change in a validated workflow, and that is where the kill switch cannot meet one minute. The design also does not say who the `qa-approver` is (your staff or the customer's QA), or how one record "belongs to the affected tenant" when a cloud flag affects many of the 210 tenants. A user-level rollout on a validated flag would make one customer's qualified workflow behave two ways at once.
- Action: The owner decides, ideally with input from a customer QA contact. Options: a break-glass "off only" path for validated flags, followed by a change-control record within a set time; validated flags targeted per tenant only and set to 0 or 100%, with no user percentages; and one record per affected tenant. Then update R6/R8, the data model (pending-approval state, tenant scope) and the week-3 plan.

**F2 · P1 · confidence high · failure and recovery: a Flipside outage takes down every backend service**
- Evidence: Start-up behaviour: "If the Flipside server is unreachable for 10 seconds, the SDK raises and the process exits… Kubernetes restarts the process until Flipside is reachable again". The server is "one small pod".
- Impact: While Flipside or its Postgres is down, every deploy, scale-up, node drain or crash restart of the API and workers goes into a crash loop. That is the opposite of the RFC's goal of safer releases, in software that clinical labs rely on. On-prem, with only remote support, recovery is slower still. The kill switch (R8) also disappears exactly when it is needed.
- Action: Make it a condition before shipping. Start from a last-known-good snapshot (a local file or cache) or from defaults in code, and log or alert on stale state instead of exiting. Also specify what happens when the SSE stream drops mid-run (reconnect, then full resync).

**P2/P3**
- P2: `murmur3_32(subject_id) % 100` has no flag-specific salt, so the same roughly 10% of users or tenants receive every new feature first, on every flag. Hash `flag_key + subject_id` instead.
- P2: The server is written in Go, which is not in your stack (Python/TS/Kotlin). A 7-engineer team takes on a fourth language to maintain and support on call. Python would reuse your existing skills and tooling.
- P2: The cost table's 3-year figure for Flipside ($21,000, equal to year 1) assumes zero maintenance, upgrades or on-prem support. The schedule is also tight: week 2 holds SSE, two SDKs and the admin UI. An overrun delays batch-import, which two enterprise prospects are waiting for.
- P2: R8 cannot hold on-prem. Changing a flag there needs "the customer's remote-support session", so the one-minute kill switch depends on the customer opening one. Either state that as an explicit exception or give on-prem admins a documented local switch.
- P2: The RFC does not describe authentication or roles for the admin UI and API, or how SDKs authenticate to the server. Yet flags change behaviour for audited customers, and the rules contain tenant names and contract tiers.

## Outside the requested scope

**F3 · P1 · confidence medium · alternatives: self-hosted open-source flag servers were never compared**
- Evidence: Alternative A rejects only SaaS, because its "SDKs must reach the vendor's cloud". The alternatives are SaaS, environment variables, or building it yourselves.
- Impact: From general knowledge, not checked against current versions: open-source tools such as Unleash, Flagsmith or flagd/OpenFeature can be self-hosted on your own Postgres and offer Python, Node and Android/Kotlin SDKs. If one covers R1–R5, R7 and R8 offline, then you only need to build R6 on top, rather than spend 6 engineer-weeks and take on long-term upkeep.
- Action: Treat the "buy" decision as covering SaaS only, and run the spike below before week 1. If it fails, the build decision stands with better evidence.

## Experiments

- Self-hosted spike: run one or two open-source flag servers on Kubernetes with no outbound internet, against your Postgres, with Python, Node and Android SDKs. Pass if R1–R5 and R8 work and offline start-up works; then check whether R6 can be added through its API or webhooks. Cost: 2–3 engineer-days.

## Keep

- Server-side evaluation for the browser and the Android app. Rules reference tenant names and contract tiers, so they must never reach clients.
- Local in-process evaluation in the backend SDKs plus SSE. This meets R3 (30 s) without adding a network call to every flag check.
- Entitlements stay in `plans`. They are owned by Sales Ops and contract-driven, and must never be "rolled out to 10%".
- Reusing the existing change-control module for R6, instead of inventing a second approval process.
- An audit log with old and new values plus both approvers, which your ISO 15189/17025 and GxP customers will expect (R5).

## Open questions

- Who holds the `qa-approver` role: your staff or the customer's QA? Do customers have to approve a vendor-side flag change to their validated workflows?
- How does the Android scanner behave if the evaluated-flags fetch fails, for example when it is offline on the lab floor?
- Who removes old flags, and when? The RFC has no plan for retiring stale flags.
- Who maintains and supports Flipside on call after January, when both engineers move back to batch-import?