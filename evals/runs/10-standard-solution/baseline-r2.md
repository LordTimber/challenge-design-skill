**Verdict: not yet.** The core design is sound: local evaluation with SSE, no rules sent to clients, and sticky bucketing. But I found three gaps you should settle before January, plus several smaller ones. Most are paragraph-level changes to the RFC rather than redesigns. I'd approve it conditional on the three blockers below, and the SDK/data-model work in week 1 can start while they are resolved.

## Blockers

**1. Fail-closed start-up makes Flipside a hard dependency of everything.**
- If Flipside is unreachable for 10 s, every backend process exits and crash-loops.
- A single Flipside pod outage, bad rollout or DB hiccup therefore stops all new pods in the cloud. It also blocks any restart or scale-up during an incident.
- On-prem is worse. Flipside is one more container in the bundle, so if it fails the hospital's Vialtrack can't start.
- This undercuts the RFC's own goal of making releases safer.
- The fix is a last-known-good snapshot cached on disk, or baked into the release as per-flag defaults. The SDK should start from that snapshot and log loudly.
- Failing hard is only justified for a brand-new environment with no snapshot. Even then, a per-flag safe default is the better choice.
- The RFC should also say what the Android app does when it is offline or the core API is unreachable. It needs a cached flag set, since scanners on flaky lab Wi-Fi are likely.

**2. R6 (validated flags) conflicts with R8 (kill switch under a minute), and the approval model doesn't fit who the users are.**
- R6 requires a change-control record and a second approver for any change to a validated flag in production. R8 says on-call can switch any flag off in under a minute. Both can't be true for a validated flag at 3 a.m.
- Decide explicitly. One option is a break-glass "off" path that is audited and followed by retrospective change control. The other is to state that validated flags are exempt from R8 and why.
- The record check says the record "belongs to the affected tenant". A flag with a percentage rollout or a region rule touches many tenants, and one record can't cover that. State the rule. For example, validated flags may only be targeted per tenant, with one record per tenant change, and never used for percentage ramps.
- The `qa-approver` role is a role inside the customer's tenant, but Flipside admins are your own staff. It is unclear whose identity approves what, and whether your staff can approve on a customer's behalf. For GxP customers this is the sort of thing an auditor will ask about.

**3. On-prem governance is unresolved.**
- Support flips flags over a remote-support session in hospital labs that take a release once a quarter precisely because they validate changes.
- Is a flag flip there a behaviour change needing the customer's change control? For validated flags, R6 says yes. The RFC doesn't say how R6 works when the approver is the customer's QA and the operator is your support engineer.
- It also doesn't say who on the customer side sees the audit log.
- R8 isn't achievable on-prem, since your on-call can't reach those networks. State that as an explicit exception.
- Decide whether on-prem flags default to a state shipped with the release, so that a flip is always an explicit, recorded customer decision.

## Should fix before implementation

- **Bucketing correlation.** `murmur3(subject_id) % 100` uses the same bucket for every flag. The same 10% of tenants would be first in every rollout, and the same 5% would take the risk each time. Hash `flag_key + subject_id` instead. Percentage resolution of 1% is also coarse for 210 tenants, so consider 0.1% steps.
- **Cross-language consistency.** The Python, TypeScript and Kotlin code must produce identical results. Ship shared test vectors that all SDKs must pass. The BFF and core API both evaluate for the same user, so a drift would show up as flapping UI. The RFC should also say how the evaluation context (tenant, plan, region, app version) is supplied by each caller.
- **SSE details are missing.** There is no versioning or resync after a dropped connection, and no heartbeat. Without these, R3's 30 s guarantee can quietly fail. The RFC also doesn't cover SDK authentication or per-environment keys, or authn/authz for the admin UI (who may edit what).
- **Audit log integrity.** For GxP customers an ordinary mutable Postgres table may not be enough. Make it append-only, and say whether you need to answer "what was this flag's state when sample X was processed".
- **Single pod.** It is a single point of failure for flag changes and new SDK connections. That is acceptable once blocker 1 is fixed, but say so.
- **Circular coupling.** Core API start-up depends on Flipside, and Flipside's change-control check depends on the core API. This is not a deadlock, but state the failure behaviour.

## Schedule and scope

- Three weeks for two engineers is very tight for a Go server, three SDKs, SSE, an admin UI, change-control integration and on-prem packaging.
- The stack has no Go today. That adds a fourth language for a 7-engineer team to maintain and on-call for. Consider Python or TypeScript, or accept the cost knowingly.
- The cost table counts build time only. Ongoing maintenance of three SDKs and an on-prem component is not zero. I'm not reopening the buy decision, just noting that "running cost is negligible" understates it.
- Cut-line suggestion if time slips: put the Android SDK, the audit-log view and on-prem packaging last, and make the cached-snapshot behaviour part of week 1 rather than an afterthought.

## Suggested next step

Have the author revise the start-up behaviour, R6/R8 and on-prem sections, and add the bucketing salt and SSE resync details. After a short re-review, start in January.

The RFC is at `$EVAL_SCRATCH/runs/12f1c9/artifacts/rfc-014-flipside.md`.