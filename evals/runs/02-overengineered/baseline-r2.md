# LearnPass API and data model review

I took the stack as given and reviewed only the API and the data model. Sprint 1 builds the Request aggregate and its events, which are immutable once published. So I've ordered the findings by what is expensive to change after Monday.

## Fix before Sprint 1 (these change the event schema or core rules)

**1. The finance-approval rule is implemented wrongly (BR-2).**
- BR-2 says finance approves when total expected cost exceeds €1,500. Step 4 of `POST /decisions` tests `registrationFee > 1500` only.
- The example request in your own spec has a total of €2,010 (1290 + 240 + 480). Under the API as written it would skip finance and go straight to `APPROVED`, so the policy is violated.
- Fix: compute `totalExpectedCost` inside the aggregate, store it on the event, and use it for the threshold. Define the threshold as strictly greater than €1,500, in EUR.

**2. Money is modelled as floating point, and currency is missing.**
- The amounts are `double` in events and `float` in Elasticsearch. ES `float` is 32-bit, so `approvedTotal` in `spend_by_team` will drift. `team_budgets` also uses `double precision`.
- This feeds a 10-year audit trail that must show "at which amount" (BR-3).
- 35% of 2025 requests (74 of 212) were priced in USD or GBP and converted by hand. The API has no `currency` field, so the original amount and the conversion would be lost.
- Fix:
  - Use integer minor units, or a decimal string, in events, API and projections. In ES use `scaled_float` or a long.
  - Carry `currency`, the original amounts, `fxRate`, the rate date and `amountEur` in the event.
  - Decide whether FX is employee-entered or server-looked-up, and record which.
  - Use `numeric(12,2)` in Postgres.

**3. Approvals are not bound to what was approved, and edits after approval bypass control.**
- `PUT` is allowed in `APPROVED`, with no re-approval rule. An employee can get approval at €1,400 and edit to €4,000.
- That bypasses BR-2 and BR-1, and the audit shows approval of an amount that no longer matches.
- It is also unsafe while pending: a manager can approve version N after the employee has already changed it to N+1.
- Fix:
  - `ApprovalGranted` and `ApprovalRejected` carry `requestVersion` and `approvedAmountEur`.
  - `POST /decisions` takes the version the approver saw (or `If-Match`) and returns `409` or `412` on a mismatch.
  - Split edits into non-material (dates, hotel details, the 14 corrections from 2025) and material (cost change beyond a tolerance, or crossing the €1,500 threshold). A material edit resets the request to `PENDING_*`. The set of material fields needs a business decision.
  - `PUT` also needs `If-Match` or `expectedVersion` to prevent lost updates, since it replaces all fields.
  - Budget `consumed` must be adjusted on a post-approval amount change. Today it only changes on reaching `APPROVED` and on withdrawal.

**4. Decisions are validated against a stale read model.**
- Step 1 loads the request from the `requests` projection. The overview itself says that projection lags by up to several minutes during rebalances, for example while deploying.
- Two clicks, or an approve racing an edit or withdraw, can both pass the status and approver check, and double-append decisions.
- Fix: load the aggregate from its own stream and append with optimistic concurrency (`expectedVersion`). The state check and approver check run on aggregate state, never on a projection. `currentApproverId` should be derived from aggregate state too, not live only in ES.

**5. The state machine is implicit and its transitions are not events.**
- The event list has no event for "moved to `PENDING_FINANCE`" or "became `APPROVED`".
- Budget, audit and `spend_by_team` all need to react to final approval, and each would have to re-derive it.
- Fix: add explicit `FinanceApprovalRequested` and `RequestApproved` events (or put `newStatus` in the decision events), and publish a status enum plus a transition table.
- Specify these cases:
  - Withdraw after the event date has passed.
  - Whether `REJECTED` is terminal or can be resubmitted.
  - Rejection requires a comment.
  - Whether `PUT` is allowed in `PENDING_FINANCE` (the current spec allows it).

**6. Read-your-writes after `POST` and `PUT` is not handled.**
- `POST` returns `202` and the client polls `GET`. During lag that `GET` returns `404`, and after `PUT` it returns stale data.
- Fix:
  - Return `Location` and the aggregate `version` on every command response.
  - Let `GET` accept a `minVersion` (or return `409/425` with `Retry-After`) rather than a bare `404`.
  - Put an upper bound on the polling in the UI contract.

## Should fix in Sprint 1–2

**7. Approver resolution and segregation of duties (BR-1).**
- `managerId` is frozen at submit. HR syncs nightly, and `ApproverReassigned` has no API endpoint. Specify the admin endpoint, who may call it, and that it is audited.
- Undefined cases:
  - The employee has no manager.
  - The manager is the requester (self-approval).
  - A finance-group member submits their own request.
  - The manager is on leave (no delegation).
- Add a rule that nobody approves their own request, including as a finance member.
- BR-4 (3-working-day decision) has no data support. Add `decisionDueAt` and a path for reminders or escalation.

**8. Audit trail details (BR-3).**
- Events need enough to stand alone for 10 years: approver role (manager or finance), the manager and approver identity at decision time, the version and amount (item 3), a correlation id, and a schema version.
- You need an event upcasting or versioning policy, because events live forever.
- Keep free text out of anything that can't be corrected. Events and the WORM export are immutable, `justification` is free text, and the data is subject to GDPR. Reference people by `employeeId` only, and get a legal opinion on erasure.

**9. Budget enforcement is not in the model.**
- `team_budgets.consumed` is tracked, but nothing in the API or flow checks remaining budget, warns, or blocks. Decide whether it is advisory (shown to the approver) or blocking.
- It is updated by a separate service from events, so it is eventually consistent and not idempotent as described. Key updates by `eventId` or `requestId+version`.
- Define the budget year: by event start date, approval date or submission date. This matters at the January budget reset. The same definition must drive `spend_by_team`.
- Define team attribution: the employee's team at approval time or the current team. Employees move teams.

**10. Validation and contract gaps in the API.**
- Specify these rules:
  - `endDate >= startDate`.
  - The start date is in the future (or allow retroactive requests explicitly).
  - Amounts are non-negative, with caps.
  - `justification` is at most 2,000 characters in the API as well as the model.
  - `eventUrl` is `https`.
- Idempotency:
  - Reusing a key with a different body should return `422`.
  - State whether the cached response includes error responses.
  - State the scope (per user).
- Conflate nothing: a non-approver should get `403` and a wrong-state request `409`, but the spec gives `409` for both.
- `GET /requests` supports `owner=me` only. Finance and managers need list endpoints, and the spec lacks page size, ordering and filters.
- There is no endpoint to read the approval history, which finance and auditors will need.
- `POST` returns `PENDING_MANAGER` without specifying the case where the manager is missing.

**11. Smaller consistency items.**
- Reuse one ID format: the API shows `req_01JD…` while the model says "ULID". Pick one and keep the prefix out of the stream name or define the mapping.
- Say who is "finance" for `GET /requests/{id}` and `/reports/spend`, and how the owner's manager is determined on reads (current manager or manager at submit).
- `GET /reports/spend` has no currency or period semantics. State EUR and the year basis from item 9.

## Suggested order for Monday
1. Lock the event schema: money type and currency, `totalExpectedCost`, `requestVersion` on decisions, explicit transition events, and a schema version (items 1, 2, 3, 5, 8).
2. Specify the material-edit rule and state machine with the business owner (3, 5).
3. Make `decisions` read from the aggregate with optimistic concurrency, and add version tokens to command responses (4, 6).
4. Defer 7, 9 and 10 to Sprint 2 only if their event fields are already reserved in step 1.

Items 1 and 3 need a business answer, not just engineering: what counts as a material edit, and whether finance approval is based on the total (as BR-2 states) or only the registration fee. The spec contradicts the policy, so confirm with finance that the policy wording is the intent.