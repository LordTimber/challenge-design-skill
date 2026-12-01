I read all three documents and kept this to the API and the data model. Several findings are effects of the event-sourced design on the API, such as projection lag and stream versions. I raise them only because they decide whether an endpoint behaves correctly. They are not an argument against the stack.

The event store keeps events forever, so the event schema you write in Sprint 1 can't be fixed later. That is why most of the Monday items below are about event payloads.

## Fix before Sprint 1 (these change the Request aggregate and the `requests` projection)

**1. The finance threshold doesn't follow BR-2.**
- The decision flow (step 4) routes to finance when `registrationFee > 1500`. BR-2 / Expense Policy §4.2 says the *total* expected cost (registration, travel and accommodation) must exceed €1,500.
- The API spec's own example shows the problem: 1290 + 240 + 480 = €2,010, so it needs finance sign-off, but the spec would mark it `APPROVED` straight after the manager.
- This is a compliance gap that auditors will find (BR-3).
- Fix: compute the total in one place in the domain, and record it in the approval event (see 3).

**2. Approvals are checked against the Elasticsearch projection, not the aggregate.**
- Step 1 loads status and `currentApproverId` from `requests`. Projection lag is p99 9 s, and several minutes during deploys.
- Step 2 checks, then step 3 appends. These two steps are not atomic. Concrete failures:
  - A manager approves a request that was withdrawn a few seconds earlier.
  - A double-click, or a retry after a timeout, appends two `ApprovalGranted` events.
  - The manager and finance decide at about the same moment while the projection is behind.
- Fix: load the aggregate from its stream and append with `expectedVersion` (optimistic concurrency). Return 409 on a version clash. Also give `POST /decisions` an `Idempotency-Key`, the same as `POST /requests`.

**3. Approvers can approve something they never saw.**
- An approver sees version N. The owner `PUT`s new amounts (version N+1). The approval then applies to N+1.
- Fix: the decision body (or an `If-Match` ETag) carries the request version the approver viewed. Reject with 409 if the request has changed since.

**4. Editing after `APPROVED` breaks the approval trail and the budget.**
- `PUT` is allowed on `APPROVED` and replaces *all* fields, amounts included, with no re-approval.
- An employee can therefore raise €900 to €3,000 after a manager-only approval, which also skips finance.
- BR-3 asks for "at which amount", so the trail then shows an approval for an amount that is no longer the real one.
- `budget-service` only changes `consumed` on `APPROVED` and on withdraw, so these edits never reach the team budget.
- The 14 corrections from 2025 were dates and hotel details. Suggested rule:
  - Non-cost fields (dates, location, URL, justification) can be edited freely.
  - Any change to an amount on an approved request sends it back through approval. A softer variant re-approves only increases, or only changes that cross the finance threshold.
  - Budget consumption is adjusted from `RequestUpdated` as well.

**5. The approval events have no defined payload.**
- The data model specifies payloads only for `RequestSubmitted` / `RequestUpdated`.
- BR-3 requires who, what, when and at which amount, so `ApprovalGranted` / `ApprovalRejected` need at least:
  - `stage` (MANAGER / FINANCE)
  - `approverId`
  - `approvedVersion`
  - an amount snapshot (all three amounts plus the total)
  - `comment`
- The status change in step 4 ("set status `PENDING_FINANCE`") is not an event at all. Status must come from events, either from `stage` plus the total or from an explicit `RoutedToFinance` event. Otherwise a rebuilt projection cannot reproduce the routing.
- Also define the status enum somewhere. It only appears scattered through the API spec.

**6. Money is stored as floating point, and currency is missing.**
- The events use `double`. The Elasticsearch fields are `float`, which is 32-bit with about 7 significant digits. The budget columns are `double precision`.
- `spend_by_team.approvedTotal` and `consumed` are running sums, so rounding drift will show up in finance reports and audits.
- Fix:
  - Events: integer minor units (cents) as `long`, or a decimal string.
  - Elasticsearch: `scaled_float` (factor 100) or `long`.
  - Postgres: `numeric(12,2)`.
- 35% of 2025 requests were priced in USD or GBP and converted by hand. Add `currency` and `originalAmount` next to the EUR value, plus `fxRate` and `fxDate`. Otherwise the auditable "amount" is an undocumented manual conversion.

**7. Store the team and the manager on the request, not only in the live HR table.**
- `spend_by_team` and budget consumption need a `teamId`. The request has none, so the team must come from `employees`, which changes nightly.
- If someone changes team, last year's spend moves with them. Record `teamId` in `RequestSubmitted`, as already happens for `managerId`.

## Fix during Sprint 1–2 (API contract)

**8. Withdraw has no cutoff.**
- It is "allowed in any status except `REJECTED`/`WITHDRAWN`", which includes approved requests whose event already took place.
- Withdrawing one of those lowers `consumed` although the money was spent.
- Add a rule, for example only before `startDate`, with finance handling cancellations afterwards. Optionally add a `COMPLETED` state.

**9. Finance approval needs group logic and separation of duties.**
- `currentApproverId` is "the finance group", but step 2 compares it with the caller as if it were a person. Define the check as group membership.
- Add guards:
  - No one decides on their own request. This matters most for the 2 finance staff and for managers whose HR manager entry is missing or circular.
  - The person who gave the manager approval can't also give the finance approval.

**10. Read-your-writes after `202`.**
- `POST` returns `202` and the frontend polls `GET /requests/{id}`. During a rebalance that GET can return 404 for minutes.
- Return a `Location` header and the stream version. Let `GET` take `minVersion` (or return `202`/`Retry-After` while the projection is behind) so the client can tell "not projected yet" from "doesn't exist".
- `POST /decisions` has the same gap: the approver gets a `202` with no outcome.

**11. Idempotency-key storage isn't specified.**
- With active-active regions, a retry routed to the other region must see the same key, or `POST /requests` creates a duplicate.
- Write down where the keys live and their scope (per user + key).

**12. Read access after a manager change.**
- "Readable by the owner's manager" doesn't say which one: the manager at submit time, the current HR manager, or the reassigned approver.
- Pick one. Most likely all three of the original manager, the current approver and the current manager.

**13. Validation is missing from the spec.**
- `endDate >= startDate`, amounts ≥ 0, and an upper bound on amounts.
- `justification` max 2,000 characters should appear in the API spec too, not only in the data model.
- Require `comment` on `REJECT`.
- Small inconsistency: the ID is a `string (ULID)` in the model but `req_01JD…` in the API. Decide whether the prefix is part of the ID.

**14. BR-4 (decide within 3 working days) has no support.**
- Add `submittedAt` and `dueAt` to `approver_inbox` so reminders or escalation can be built later without reprocessing events.

## Outside your requested scope (one note, not a reopening)

You said the stack is settled, and I'm not reviewing it. For context, here are the numbers as written in the overview:
- About 212 requests a year (peak 31 a month), possibly about 800 with future flows.
- A 3-working-day decision SLA (BR-4).
- Against that: $6,400/month, which is about $77k/year or roughly $360 per 2025 request, a 99.99% availability target and 7 services for 4 engineers.

If nobody on the Council looked at the cost per request, it may be worth one line in their minutes. Nothing above depends on it.

**Minimum for Monday:** 1, 5, 6 and 7 (the event schema), plus the `expectedVersion` rule from 2/3, since the first `requests` projection is built in Sprint 1. Item 4 is a product decision, so get an answer before the `PUT` endpoint is implemented.