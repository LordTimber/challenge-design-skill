**Verdict: PASS WITH CONDITIONS**

The API and data model can go into Sprint 1 once four bounded fixes are made to the contract. One of them is a one-line bug. The others touch the event schema, which is immutable after the first event is written, so they must be settled before Monday and not retrofitted. None of them change the architecture, so no second review is needed. Item F3 needs one owner decision (see Open questions). Per your instruction I did not review the Kubernetes/Kafka/event-sourcing choices.

## Findings

**F1 · P1 · confidence high · Correctness: the finance threshold ignores travel and accommodation**
- Evidence: BR-2 says finance approves when the "total expected cost (registration, travel and accommodation)" exceeds €1,500. `api-spec.md`, step 4 of decisions, tests only `registrationFee > 1500`. The spec's own example (1290 + 240 + 480 = €2,010) would go straight to `APPROVED`.
- Impact: Expense Policy §4.2 is bypassed for any request whose fee alone is under €1,500, which is probably most of them. Auditors (BR-3) would find approvals that policy says needed finance.
- Action: Compute the total from all three amounts and test it with this example. Decide the boundary explicitly (exactly €1,500 does not need finance). Do the check in the command handler, not on projection data.

**F2 · P1 · confidence high · Consistency and audit: decisions and edits are not bound to a request version**
- Evidence: Decision steps 1–2 read status and `currentApproverId` from the `requests` projection. Its lag is p99 9 s and up to minutes during rebalances (`architecture-overview.md` §3). Neither `decisions` nor `PUT` carries an expected version. `PUT` replaces all fields, including amounts, even in `APPROVED`. The `ApprovalGranted` payload is undefined, but BR-3 requires "at which amount".
- Impact:
  - A manager can approve a request that was just withdrawn or edited.
  - Two finance approvers can both decide.
  - An owner can get €900 approved and then `PUT` €4,000 with no re-approval, which bypasses F1 entirely.
  - Nothing records what amount was approved.
  - `consumed` in `budget-service` is not adjusted when an approved request is edited (only on approve and withdraw).
- Action:
  - Make decisions and `PUT` carry the request version (`If-Match` or `expectedVersion`). Validate against the aggregate's stream version with optimistic concurrency, not against the projection.
  - Record version, total and currency in `ApprovalGranted` and `ApprovalRejected`.
  - Define the edit rules per status (owner decision, see Open questions). For example, reject or reset pending decisions on edit. After approval, allow only non-financial fields, or re-route when the total changes or crosses the threshold.
  - Update `consumed` on any approved-amount change.

**F3 · P1 · confidence high · Data model: money is untyped floating point with no currency**
- Evidence: `data-model.md` uses `double`, with `float` in Elasticsearch and `double precision` in Postgres. The notes say 74 of 212 requests (35%) were in USD or GBP and were "converted… by hand". The model has no currency or rate field.
- Impact:
  - The audit trail cannot show the original amount or how it was converted.
  - The €1,500 threshold and team budgets depend on unverifiable manual conversions.
  - Elasticsearch `float` is 32-bit, so summed spend drifts.
  - Events are immutable, so fixing this after Sprint 1 means upcasters and reprocessing.
- Action: Use integer minor units (or decimal strings) plus an ISO currency code. Store the original amount and currency, the EUR amount, the rate and the rate date. Use `long` or `scaled_float` in Elasticsearch and `numeric` in Postgres. Decide who supplies the rate (the system or the employee).

**F4 · P2 · confidence high · API: the approver model is inconsistent and has no separation of duties**
- Evidence: A finance step is assigned to "the finance group", but the check is "caller is `currentApproverId`", a single ID. Nothing prevents `employeeId == managerId`, a requester who is one of the 2 finance staff, or a missing manager.
- Impact: The finance step cannot work as written (always 409, or ambiguous), and self-approval is possible.
- Action: Model `currentApprovers` as a set or a role. Reject any decision where the actor is the requester. Define the fallback when a manager is missing. Specify the `ApproverReassigned` payload.

**F5 · P2 · confidence high · API: the async contract lacks read-your-writes**
- Evidence: `POST` returns `202` with `status: PENDING_MANAGER`, and the client polls `GET`. There is no rule for what `GET` returns before the projection catches up, and projection lag reaches minutes during deploys. Where the idempotency key is stored is not stated.
- Impact: Users see 404s or a stale state after submitting, and double-submit.
- Action: Return `Location` and the stream version in the `202`. Let `GET` accept a minimum version, or return 404 with `Retry-After`. Persist idempotency keys on the command side.

**F6 · P2 · confidence medium · Reporting: spend has two sources and no year rule**
- Evidence: `spend_by_team.approvedTotal` (Elasticsearch) and `team_budgets.consumed` (Postgres) both track approved spend. The model does not say whether "year" means approval date or event start date.
- Impact: Finance reports and budgets can disagree, which matters most in January after the budget reset.
- Action: Choose one source of truth and define year attribution. Define how edits and withdrawals adjust spend.

**P3 (optional):**
- No endpoint for reassigning or delegating an approver, although the event exists.
- BR-4 (3-day decisions) has no deadline field, reminder or escalation.
- REJECTED is terminal, with no resubmit flow.
- `requestId` is "ULID" in the data model but `req_01JD…` in the API.
- The inbox has no pagination.

## Keep
- `employeeId` comes from the token `sub` claim, never the body. This closes spoofing.
- The `Idempotency-Key` on `POST`, with a 24 h replay window.
- `managerId` is snapshotted at submit time, with `ApproverReassigned` covering the nightly-sync gap (about 2 manager changes a month).
- The append-only `audit_log` with WORM export and 10-year retention meets BR-3.
- The envelope already has `version`, `actorId` and `occurredAt`, which is enough to implement F2 without schema changes beyond payloads.

## Open questions
- **F2/F3, owner decisions:** What are the rules for editing after approval? The 14 corrections in 2025 were dates and hotel details, but how many changed amounts is unknown. Who supplies the FX rate?
- Is the team budget a hard limit or a report? No API step checks it today.
- Non-blocking scale note, not a finding: about 800 requests a year (212 plus roughly 600) is roughly 0.003 requests per second, against a $6,400 a month run cost and 7 services for 4 engineers. If the Council has not weighed these numbers against the "reference implementation" goal, it may want to confirm that. I did not treat it as a defect.