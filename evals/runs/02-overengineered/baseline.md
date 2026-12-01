# LearnPass API and data model review

I reviewed the API spec and data model and left the stack alone. I only touch the platform where the API has to live with its behavior (item 3).

Five items need a decision before Sprint 1 starts, because Sprint 1 builds the Request aggregate and the `requests` projection. Event schemas are immutable once written, so the money and currency fields in items 4 and 5 are hard to fix later.

## Fix before Monday

**1. The finance threshold doesn't implement BR-2.**
- BR-2 says finance approves when total cost (registration, travel and accommodation) exceeds €1,500.
- Decision step 4 tests `registrationFee > 1500` only.
- The spec's own sample request is registration €1,290, travel €240 and accommodation €480. That totals €2,010 and needs finance, but under step 4 it goes straight to `APPROVED`.
- Fix: compute `total = registrationFee + travelEstimate + accommodationEstimate` inside the aggregate. Keep the threshold in config, not code, and re-evaluate it on every update.

**2. `PUT` after `APPROVED` bypasses the approval trail.**
- An employee can get €400 approved, then `PUT` €4,000 and keep the status.
- The same applies in `PENDING_FINANCE` after the manager has already approved.
- This breaks BR-1 and BR-2. It also breaks BR-3 ("what was approved, at which amount"), and `consumed` and `spend_by_team` go stale.
- The 14 corrections in 2025 were real, so keep the capability but make the rule explicit:
  - Edits to dates, location and similar fields (non-financial) keep the status.
  - Any edit that raises the total, or crosses the €1,500 threshold, resets to `PENDING_MANAGER` or `PENDING_FINANCE`.
  - Every decision records the request `version` and total it applied to.
- `PUT` should also require `If-Match` or `expectedVersion`. It currently has no concurrency control.

**3. Decisions are validated against an eventually consistent projection.**
- Step 1 loads the request from the `requests` projection.
- Your own benchmark gives a p99 lag of 9 s, and minutes during deploys.
- A manager can therefore approve against a stale status or amount. Two approvers, or a double-click, can both pass the check at step 2.
- A `PUT` and an approval can also race, so the approver approves numbers that have already changed.
- Fix:
  - Decide against the aggregate, not the projection. Load the stream, apply the rules, and append with an expected-version check, so a conflict returns `409`.
  - Have the client send the `version` it saw in the decision body.
  - Own the state transitions (`PENDING_MANAGER` to `PENDING_FINANCE` to `APPROVED`) in `request-service`. There is currently no event that carries them, and `approval-service` writing into another service's aggregate stream blurs ownership.
- The same lag affects `POST`:
  - It returns `202` with a status, and then the client polls a `GET` that may return `404` for several minutes.
  - Either return a `Location` header plus a defined "pending" response for a just-created ID, or serve reads of a caller's own recent writes from the stream.

**4. Money types will drift.**
- Amounts are `double` in events, `float` (32-bit) in Elasticsearch, and `double precision` in budgets.
- 32-bit floats can't hold €1,290.10 exactly, and the sums in `approvedTotal` and `consumed` will drift. These are the figures finance audits.
- Fix: use integer minor units (`registrationFeeCents`) or a decimal string in events and the API, and `scaled_float` or `long` in Elasticsearch. Use `numeric(12,2)` in Postgres.

**5. There is no currency model, but 35% of requests are in foreign currency.**
- The API and events are EUR-only, so employees convert by hand. The €1,500 threshold is then tested against an unverifiable, user-typed number.
- Add these fields to `RequestSubmitted` and `RequestUpdated` now: `currency`, `originalAmount`, `fxRate`, `fxRateDate` and `eurAmount`.
- Actual rate lookup can wait until later. The event shape can't.

## Should fix in Sprint 1 or 2

- **No state machine.** The status enum isn't defined, and the transitions aren't written down.
  - What happens after `REJECTED`: can the employee resubmit?
  - What happens when a manager rejects at `PENDING_FINANCE`?
  - Withdrawing an already-completed event should probably be blocked.
- **`ApprovalGranted` and `ApprovalRejected` have no payload definition.** They need approver, stage (manager or finance), comment, request version and approved total to satisfy BR-3.
- **Approver rules are missing.**
  - Nothing prevents self-approval. This matters for a team lead requesting their own training, a finance staff member requesting, or someone with no manager in HR.
  - `currentApproverId` can't represent "the finance group". Define whether any finance member can decide, and how that is recorded.
- **BR-4 (3-day decision target) has no mechanism.** There is no due date, reminder or escalation field, and no behavior when a manager is absent. `ApproverReassigned` is admin-only.
- **Manager resolution is a snapshot.**
  - `managerId` is resolved at submit time from the nightly sync, which is stale by up to a day.
  - Say what happens if the manager changes mid-flight, and whether an authorization check uses the snapshot or the current manager. `GET /requests/{id}` allows "the owner's manager".
- **Two sources of truth for spend.** `budget-service.consumed` and `spend_by_team.approvedTotal` both track approved money, with different update paths.
  - Pick one for finance reporting.
  - Define the report year: event date or approval date.
  - Define how a post-approval edit or withdrawal adjusts it.
  - No rule says what happens when a request exceeds the remaining team budget (block, warn or ignore).
- **Input validation isn't specified.** Examples: `endDate >= startDate`, start date in the future, non-negative amounts, the 2,000-character justification limit, and URL format.
- **Pagination and filtering are incomplete.** The inbox and reports have no cursor, `GET /requests` only filters `owner=me`, and managers and finance have no list endpoint.
- **Personal data in immutable events.** Events are kept for 10 years and can't be edited, while `justification` is free text and the events reference employees. Check with legal whether this works with data-protection erasure requests.

## Nits

- `requestId` is a bare ULID in the data model and `req_01JD…` in the API. Pick one, and say whether the prefix is part of the ID.
- `PUT` has full-replace semantics but also emits `RequestUpdated`. Consider `PATCH`, or a diff in the event, so the audit log shows what changed.

I'd resolve items 1 to 5 in a short design session this week. After that, Sprint 1 can proceed with the rest tracked as stories.