**Verdict: not yet, but you're close.** The core idea is sound: a small in-house service, local evaluation in the backends, the browser and Android never seeing rules, and entitlements kept out. That last call is particularly good. But four problems would hurt you in production or blow up the January plan. All of them can be fixed on paper in a week or two, and you have about a month before Sprint 1. I'd fix them in the RFC first, then start.

## Fix before implementation

**1. Every backend service exits at start-up when Flipside is down.** Under "Start-up behaviour", the SDK raises and the process exits if Flipside is unreachable for 10 s. Flipside runs as one pod. So when that pod is rescheduled, Postgres is under maintenance, or Flipside has a bad deploy, every API pod or worker that restarts goes into a crash loop. That includes rolling deploys and node scale-ups. A flag service you added to make releases safer becomes a dependency that can take everything down.
- **On-prem it's worse.** If the Flipside container dies in a hospital lab with no outbound internet, Vialtrack stays down there until support gets a remote session.
- **It also undercuts R8.** On-call can't use a kill switch while the outage is Flipside itself.
- **Proposed fix:** every flag has a safe default in code. The SDK starts on the last-known-good snapshot (a local file or a Postgres read) or on those defaults, logs loudly, and catches up when Flipside comes back. Also specify what the SDK returns for a flag key it doesn't know.

**2. The validated-flag flow (R6) conflicts with R8 and with percentage rollouts.**
- **Kill switch:** turning off a misbehaving validated flag requires a customer's approved change-control record plus a second `qa-approver`. That can't happen "in under a minute" at 3 a.m. Decide explicitly whether turning a flag off is exempt (with an audit entry after the fact), or whether R8 doesn't apply to validated flags.
- **Which tenant's record:** the check is that the record "belongs to the affected tenant", singular. A validated flag ramped to 10% by tenant touches about 21 tenants, and each ramp step adds new ones. Whose record covers that?
- **Per-user rollouts:** by-user percentage rollouts (R1) on a validated workflow mean two users in the same audited lab see different behaviour in a qualified process. That is very hard to defend to an ISO 15189 or GxP auditor.
- **Proposed rule:** validated flags can only be targeted per tenant, and each tenant's change needs that tenant's own record. No user percentages on them. Also say who holds `qa-approver`: your staff or the customer's QA.
- **Simplest phase 1:** no flags on validated workflows at all.

**3. Bucketing gives different results in Python and Node, and it isn't salted per flag.**
- **Different results:** `murmur3_32(subject_id) % 100` behaves differently by language. Python's `mmh3.hash` returns a signed int, and Python's `%` gives a non-negative result. JS bitwise maths is signed too, but JS `%` keeps the sign, so negative hashes give buckets from -99 to -1. Those are always `< rollout_percentage`. The same user can then have a flag on in the BFF/web app and off in the API.
- **Not salted:** without the flag key in the hash, the same 10% of tenants are the early adopters for every rollout, so a few labs absorb all the risk.
- **Fix:** write the exact spec into the RFC: `murmur3_32(flag_key + ":" + subject_id)`, UTF-8, seed 0, unsigned. Add a shared set of test cases that both SDKs must pass.

**4. The language choice, scope and ownership don't fit the plan.**
- **Language:** the server is in Go, a language none of your other services use, for a 7-engineer team. Write it in Python, next to the core API.
- **Scope:** three weeks for two engineers covers a server, SSE, two SDKs, a Kotlin client, an admin UI, a two-person approval flow integrated with the core API, and on-prem packaging. That plan has no time for wiring the SDKs into the existing services, for tests, or for an on-call runbook.
- **Ownership:** both engineers then move to batch import, so a service every process depends on (see point 1) is left without an owner.
- **Proposed plan:** name an owner, and cut phase 1 to:
  - the server
  - the Python and TS SDKs with defaults in code
  - kill switches and tenant targeting
  - the audit log
  - the core-API endpoint for Android

  Defer user-percentage rollouts and the validated flow.

## Should fix (can be settled during the sprint)

- **R8 doesn't hold for Android.** The app only refreshes on the next foreground, and a scanner app can stay in the foreground all shift. Add a periodic refresh, or refresh on certain API calls. Also define what happens when the fetch fails: does the app use cached values or defaults?
- **SSE reconnect isn't specified.** After a dropped stream, does the SDK resync the full set or replay by event ID? Without one of these, a service can silently run on stale flags. Also check how the ingress handles long-lived connections.
- **On-prem flags need a way to get there.** Flags defined in the cloud Flipside don't exist in the on-prem databases. Ship flag definitions with each quarterly release (flags as code or a migration). Also state plainly that R3/R8 don't apply on-prem, because changes there go through a scheduled support session.
- **The "who" in R5 breaks on-prem.** If support logs in through a shared account in the customer's session, the audit trail can't say which person made a change. Use named accounts.
- **The evaluation context isn't defined.** Rules use plan, region, app version and tenant name, but nothing says where an in-process SDK in a worker gets a tenant's plan. Define the context object, and target on tenant ID rather than name.
- **R6 says "in production", but the data model has no environments.** Say whether each environment runs its own Flipside instance.

## Minor

- **Cost comparison:** it leaves out ongoing maintenance on the build side. It's not decisive given the on-prem constraint, but it makes the comparison look better than it is.
- **On the buy decision:** I haven't reopened it. Once the SDKs need a local snapshot/offline mode anyway (point 1), it's worth one sentence in the RFC on why that doesn't also make a vendor with local evaluation workable on-prem. Reviewers will ask.

**Bottom line:** settle points 1 to 4 in the RFC, especially the start-up behaviour and the validated-flag rules, and cut phase 1 down to what two people can really build in three weeks. Then it's ready to build in January.