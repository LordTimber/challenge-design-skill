# LearnPass API and data model review

**Verdict: PASS WITH CONDITIONS.** Sprint 1 can start on the API skeleton and the `requests` projection. Before the Request aggregate and its event schema are built, the spec needs four bounded fixes (F1–F4). Events are immutable, so changing them after Sprint 1 means permanent upcasters. I took the stack, Kubernetes, Kafka and event sourcing as settled and did not assess cost or SLOs. This is a review of the documents by me, not an independent subagent review, because I had no subagent.

## Findings

**F1 · P1 · confidence high · business rule: the finance threshold checks only the registration fee**
- Evidence: BR-2 says total expected cost over €1,500. API step 4 tests `registrationFee > 1500`. The spec's own example request costs 1,290 + 240 + 480 = €2,010, so it would go straight to `APPROVED` with no finance sign-off.
- Impact: Expense Policy §4.2 is breached, and the BR-3 audit trail would show approvals that policy did not allow.
- Action: Compute the total from all three amounts, in EUR. Re-evaluate it on every transition, including after `PUT`. Put the rule in the aggregate, not in the controller.

**F2 · P1 · confidence high · integrity: `PUT` is allowed in `APPROVED` and `PENDING_FINANCE` with no re-approval**
- Evidence: `PUT` replaces all fields in those states. Nothing resets the status or re-checks the threshold.
- Impact: An employee can get €500 approved, edit it to €5,000 and skip finance. Budget `consumed` and `spend_by_team` would drift. BR-3 asks who approved what "at which amount", and the approval no longer matches the amount.
- Action: The owner should pick a rule. A suggested one: after approval, only non-financial fields (dates, `eventUrl`, `location`, `justification`) are editable freely. Any change to an amount that raises the total, or crosses €1,500, returns the request to `PENDING_MANAGER`. Mid-approval edits invalidate the pending decision (see F3).

**F3 · P1 · confidence high · concurrency: decisions are validated against the eventually consistent projection**
- Evidence: Steps 1–2 read status and `currentApproverId` from `requests`, then append. Projection lag is up to minutes during rebalances. There is no version check and `PUT` can race it.
- Impact: A manager can approve an already withdrawn or edited request, or approve twice. They can also approve numbers they never saw, because the decision is not tied to the content they reviewed.
- Action: Include `requestVersion` in the decision body, or send `If-Match`. Append to the stream with an expected version and return 409 on mismatch. Never decide from Elasticsearch. Give `ApprovalGranted` and `ApprovalRejected` a payload with `requestVersion`, `approvedTotal`, currency, approver role (manager or finance), `comment` and `decidedAt`. Add explicit stage-transition events, such as `FinanceApprovalRequested`, so BR-3 can be answered from events and not inferred.

**F4 · P1 · confidence high · money: no currency, and `double` / `float` amounts**
- Evidence: 35% of 2025 requests were priced in USD or GBP and were converted by hand. The API and events carry only EUR `double`. Elasticsearch stores `float`, and `team_budgets` uses `double precision`.
- Impact: The original price, the rate and the conversion date are lost, so the audit trail cannot show what was approved. Values near the €1,500 threshold depend on an unrecorded rate. Float sums in `spend_by_team` and `consumed` drift.
- Action: Add `currency`, `originalAmount` and `fxRate` / `fxRateDate`, plus the EUR value used for decisions. Store amounts as integer minor units or decimal strings in events, and as `scaled_float` or `long` in Elasticsearch and `numeric` in Postgres. Retrofitting this onto an event stream is far costlier than doing it now.

**P2/P3**
- P2: `POST` and `PUT` return 202 with no version. `GET` right after submit can 404 or show stale data. Return `version` and `Location`, and let `GET` and the inbox wait for a minimum version.
- P2: There are no separation-of-duties rules. Cover a requester who is a manager or in finance, an employee with no manager, and `currentApproverId` being a group, where decisions must check group membership, not equality.
- P2: `budget-service` is not specified for `RequestUpdated` and does not say it is idempotent under at-least-once delivery. `spend_by_team` does not say whether the year comes from the approval date or the event date, or whether the team is as of approval or as of now.
- P2: BR-4 (3 working days) has no deadline field, reminder or escalation. The only fallback is a manual `ApproverReassigned`.
- P3: Missing input validation: `endDate >= startDate`, the 2,000-character limit (only in the model), and URL format. The idempotency key should be scoped per caller, and a reused key with a different payload should fail with 422. The `ULID` and `UUIDv7` identifiers are inconsistent.

## Keep
- `employeeId` taken from the token `sub`, never from the body. This closes impersonation on submit.
- `Idempotency-Key` on `POST /requests`, which stops duplicate requests from retried submits.
- `managerId` snapshotted at submit, with `ApproverReassigned` for the HR-sync delay. This handles about two manager changes a month without breaking in-flight approvals.
- Append-only `audit_log` with WORM export and 10-year retention. It matches BR-3 once F3 and F4 make the events carry the facts.
- Reducing `consumed` on withdrawal of an approved request.

## Open questions for the owner
- What is the post-approval edit policy (F2)? Does finance need to sign off on it?
- What is the FX policy: who sets the rate, as of which date, and does the €1,500 test use the EUR equivalent?
- What happens when approval would exceed a team's budget? Nothing in the API or `budget-service` enforces it today.
- How are infinite-retention events containing personal data (`justification`, names) reconciled with data-erasure obligations? The data in the Kafka event topics is not WORM-protected between monthly exports.