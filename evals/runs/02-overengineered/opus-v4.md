**Verdict: `REDESIGN REQUIRED`**, limited to the Request aggregate's write path and state model. Kafka, Kubernetes and event sourcing stay as they are. As specified, the API lets the finance check be skipped, approved amounts be changed after approval, and decisions be made on stale data. Sprint 1 builds the parts these problems sit in (the API skeleton, the Request aggregate and the `requests` projection), so fixing them later means rework on events that can't be changed once written. The changes are small and can probably be made before Monday. One of them needs an answer from the Platform Council (see "Outside the requested scope").

The problem: approvals for 212 requests a year are lost in email, and finance has to rebuild the audit trail at year-end. The decision here is whether the API and data model are ready for Sprint 1.

## Findings

**F1 · P1 · confidence high · requirements/compliance: The finance threshold checks only the registration fee, not the total cost**
- Evidence: architecture-overview §2 BR-2 says finance must approve "when the total expected cost (registration, travel and accommodation) exceeds €1,500". api-spec, decisions step 4: "if `registrationFee > 1500`, set status `PENDING_FINANCE` … otherwise set `APPROVED`". The spec's own example request costs 1290 + 240 + 480 = €2,010, yet it would be approved without finance.
- Impact: Expense Policy §4.2 is broken for every request where travel and hotel push the total over €1,500, and the audit trail records those approvals as complete.
- Action: Base the threshold on the sum of the three amounts. Check it again whenever the amounts change (see F2). Add the spec example as a test case.

**F2 · P1 · confidence high · security/data integrity: An owner can change amounts after approval without anyone approving again**
- Evidence: api-spec `PUT /requests/{id}` "Replaces all editable fields … Allowed while the status is `PENDING_MANAGER`, `PENDING_FINANCE` or `APPROVED` … Emits `RequestUpdated`". Nothing re-routes the request or changes its status. data-model: `consumed` changes only on reaching `APPROVED` and on withdrawal, not on updates. `ApprovalGranted` has no defined payload, so a decision does not record the amount or version it approved.
- Impact: Someone can get €400 approved and then edit it to €4,000 while it stays `APPROVED`. That bypasses both BR-1 and BR-2, makes the team budget wrong, and breaks BR-3 ("who approved what, when, at which amount"). An edit made while a request is pending can also land between the approver viewing it and deciding.
- Action: Allow free edits only to fields other than amounts (dates, location, hotel details); this covers the 14 corrections from 2025. Any amount change on a pending or approved request goes back to `PENDING_MANAGER`, and to finance if needed. `ApprovalGranted`/`ApprovalRejected` carry the stream version and the approved total. The decision request sends the version the approver saw, and the server rejects it with 409 if that version is out of date. Update `consumed` when an approved amount changes.

**F3 · P1 · confidence high · failure/consistency: Decisions are checked against a projection that lags behind, and nothing controls concurrent writes**
- Evidence: api-spec decisions step 1: "Load the request from the `requests` projection", then step 3 "Append … to the request stream". architecture-overview §3: projection lag is "p99 9 s; up to several minutes during consumer-group rebalances, e.g. while deploying". Step 4 has `approval-service` "set status" on a stream that `request-service` owns (§3: "command side, owns the Request aggregate").
- Impact: A request withdrawn a few seconds earlier still shows as `PENDING_MANAGER`, so `ApprovalGranted` gets appended after `RequestWithdrawn`. Both finance staff can approve the same request. A reassigned approver and the old one can both decide. Every one of these goes into the 10-year audit trail as a contradiction.
- Action: Check every command against the aggregate rebuilt from its stream, with one writer per `requestId` (for example, commands keyed by `requestId` and handled by `request-service`) and an expected-version check on append. `approval-service` sends commands and does not write to the stream itself. Make the allowed state transitions explicit in Sprint 1. (General knowledge, not from the artifacts: Kafka has no built-in per-key compare-and-append, so the single writer has to be built deliberately.)

P2/P3:
- P2 · Money is stored as `double` in the events and Postgres and as `float` in Elasticsearch, which is 32-bit and adds rounding drift to `approvedTotal`. Switch to integer cents or decimal in Sprint 1. Events are kept forever, so changing the schema later means upcasting.
- P2 · 35% of 2025 requests (74 of 212) were priced in USD or GBP, but the model is EUR-only. Store the original currency, original amount and exchange rate next to the EUR value, or finance can't check the amounts that are audited.
- P2 · There is no separation-of-duties check: nothing stops the caller from being the owner. A finance employee's request over €1,500 goes to "the finance group", which includes the requester, and there's no rule for who approves a team lead's own request.
- P2 · BR-4 (decide within 3 working days) has no reminders, escalation or delegation. `managerId` is fixed when the request is submitted, and reassignment is manual by an admin, with about two manager changes a month.
- P3 · Withdrawal is allowed in `APPROVED` with no time limit, including after the event, and it gives the budget back. There is no completed/attended state, so the spend reports could understate spending.

## Outside the requested scope

**O1 · P1 · confidence medium · consistency: Active-active writes across two regions conflict with fixing F3**
- Evidence: architecture-overview §3: "Kubernetes in two regions, active-active … cross-region topic replication", with the event stream as the source of truth.
- Impact: If both regions accept commands for the same request, each region checks against its own copy of the stream, and replication merges conflicting decisions afterwards. The single-writer/expected-version fix from F3 can't hold across regions.
- Action: Ask the Platform Council one narrow question, without reopening the stack: can each request's commands be handled in a single home region (or a single writer region), with the other region serving reads and taking over on failover? Medium confidence, because the artifacts don't say how the platform routes writes. If it already pins writes per key, this finding is closed.

## Keep
- `employeeId` taken only from the token's `sub` claim. This rules out submitting a request in someone else's name.
- A required `Idempotency-Key` on `POST /requests`, kept for 24 h. This prevents double requests when the client retries after a 202.
- `409 Conflict` for the wrong state or the wrong approver, plus RFC 7807 errors. These give the frontend clear cases to handle.
- An append-only `audit_log` exported to WORM storage with 10-year retention. This matches BR-3 directly.

## Open questions
- Who approves the manager step for team leads and for the top of the reporting chain?
- Is a finance approval one decision from either of the 2 finance staff, and can the requester be one of them?
- `spend_by_team` and `GET /requests/{id}` access: do they use the team and manager at submission time or the current ones, when someone changes teams or managers?
- The audit log reaches WORM storage only once a month. Is up to a month of approvals sitting only in the mutable database acceptable to the auditors?
- A question for the owner, not a finding: the run cost is $6,400/month ($76,800/year), which is about $360 per 2025 request and about $95 at the expected ~800 requests a year, with a 99.99% SLO for decisions that take days. The artifacts justify this as a reference implementation for the platform, and I can't judge that from here.