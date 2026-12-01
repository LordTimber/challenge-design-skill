# LearnPass API and data model review

**Verdict: PASS WITH CONDITIONS**

I found no P0. There are four P1s, each with a clear fix. Two are decisions to make before Monday because they are baked into the Sprint 1 event schema and Request aggregate (F2, F4). F1 and F3 hit the decision flow and can be fixed in the spec before Sprint 2, though F3's version field belongs in the Sprint 1 aggregate. Stack, Kubernetes, Kafka and event sourcing are not relitigated. Where a finding touches them, it is about how the API and data model use them.

This review was run by a single reviewer reading all three documents. It was independent of the author but not a second-model check.

## Findings

**F1 · P1 · confidence high · Business rule: the finance threshold checks the wrong amount**
- Evidence: BR-2 says finance approves when the total expected cost (registration, travel and accommodation) exceeds €1,500. The API spec, `POST /requests/{id}/decisions` step 4, tests `registrationFee > 1500` only. The API's own example request has a fee of 1290, travel of 240 and accommodation of 480, which totals 2,010. By the spec's rule it goes straight to `APPROVED`, though BR-2 requires finance sign-off.
- Impact: Requests that need finance approval skip it. That is a policy and audit failure under BR-2 and BR-3. Anyone with a large travel or hotel estimate and a small fee never reaches finance. The 2025 baseline had 57 of 212 requests (27%) needing finance, counted on the total.
- Action: Use `registrationFee + travelEstimate + accommodationEstimate` in the same currency (see F4). Decide whether the comparison is `>` or `>=`, and write the rule once as a pure function in the Request aggregate. Add a test with the example payload above.

**F2 · P1 · confidence high · State model: `PUT` after `APPROVED` bypasses approval, finance and budget**
- Evidence: `PUT /requests/{id}` is allowed in `PENDING_MANAGER`, `PENDING_FINANCE` and `APPROVED` and replaces all fields, including the three amounts. It emits only `RequestUpdated`. Nothing resets the status or re-triggers routing. `budget-service.consumed` is increased once, at `APPROVED`. BR-3 requires "who approved what, when, at which amount".
- Impact: An employee can get approval for €400, raise the amounts to €4,000, and keep the status `APPROVED`. This skips BR-2 and the budget, and the audit trail then shows an approval for an amount nobody approved. The same applies to edits while `PENDING_FINANCE`: the manager's approval no longer matches what finance sees. The 14 corrections in 2025 are a real need, but the spec grants them with no control.
- Action:
  - Define the state machine explicitly in the aggregate.
  - After approval, allow edits to non-financial fields (dates, location, URL) directly.
  - Any change to an amount goes back to the relevant approver unless it stays within a stated tolerance and under the BR-2 threshold. Pick the rule with finance.
  - Put the amounts and the aggregate `version` being approved into `ApprovalGranted`.
  - Have `budget-service` re-compute `consumed` on `RequestUpdated`, not only on approval and withdrawal.

**F3 · P1 · confidence high · Concurrency: decisions are validated against the lagging read model**
- Evidence: The decision flow loads the request "from the `requests` projection" (step 1), checks the status and `currentApproverId` (step 2), then appends the event (step 3). The architecture document gives projection lag of p99 9 s and "up to several minutes" during rebalances, which happen at every deploy. There is no expected-version or `If-Match` on the decision or on `PUT`.
- Impact:
  - A manager approves a request the owner just withdrew or edited, because the projection still shows the old state.
  - A double click, or two approvers, produce two `ApprovalGranted` events, since the second `409` check also reads stale state.
  - A manager approves figures that have since changed.
  - Because events are permanent, the invalid events stay in the stream and the 10-year audit trail.
- Action:
  - Decide commands against the aggregate itself. Load the stream (or a snapshot) and append with an expected version. Kafka alone does not give that guarantee, so state how `request-service` enforces it, for example single-writer per partition key or a version check in a store.
  - Have the decision call carry the `version` or `ETag` the approver saw.
  - `PUT` and `withdraw` should require `If-Match`.
  - Return the new `version` in every `202` so the client can poll for "projection at version ≥ n" instead of polling blindly.

**F4 · P1 · confidence high · Data model: money is floating point, with no currency, and it is locked into immutable events**
- Evidence:
  - Amounts are `double` in the events and `float` in Elasticsearch, including `approvedTotal`. `team_budgets` uses `double precision`.
  - The payload and API have no currency field.
  - The data-model notes say 74 of 212 requests (35%) were in USD or GBP and were converted to EUR by hand.
- Impact:
  - Elasticsearch `float` is 32-bit (general knowledge). Values like 1290.10 are stored inexactly, so `spend_by_team` sums, budget `consumed` and the €1,500 boundary comparison drift by cents. Finance would reconcile against the books.
  - Without original amount, currency and rate, one-third of requests have an "amount" the auditor cannot trace, which weakens BR-3.
  - These fields are written into infinite-retention events. Changing them after Sprint 1 means upcasting events for the life of the system, so the cheap time to decide is now.
- Action:
  - Store amounts as integer minor units, or as decimal strings with an explicit `currency`.
  - Record the original amount, currency and exchange rate with its date. Decide who owns the conversion and whether the policy threshold applies to the EUR value.
  - Use `scaled_float` or integer fields in Elasticsearch, and `numeric(12,2)` in PostgreSQL.

### P2 and P3, fix during implementation

- **P2, finance group cannot decide.** Step 2 requires the caller to be `currentApproverId`, but step 4 sets the approver to "the finance group". No individual caller can equal a group, so the finance approval path is unreachable as written. Define group membership checks.
- **P2, approver identity edge cases.**
  - There is no rule against self-approval. A finance employee's request over the threshold is approved by finance, possibly by themselves.
  - There is no handling of a null `manager_id` (the top of the org chart).
  - `managerId` is frozen at submit from a nightly sync. BR-4's 3-day deadline has no escalation or delegate for absence. `ApproverReassigned` exists but is admin-only.
- **P2, withdraw has no limits.**
  - It is allowed in every status except `REJECTED` and `WITHDRAWN`, including an `APPROVED` request after the event has happened.
  - Withdrawing then reduces `consumed`, which can erase real spend from the budget and the report.
  - Add a cutoff relative to `startDate`, require a reason, and decide what happens to pending inbox items.
- **P2, spend report semantics are undefined.**
  - Does `spend_by_team` subtract withdrawn requests and apply updated amounts (F2)?
  - Is the year taken from `startDate` or the approval date?
  - Is the team the employee's team at submit time or now? Team changes are possible, and budgets range from €6,000 to €22,000, so a single €2,000 request moves the picture.
- **P2, API contract gaps.**
  - Idempotency: the key's scope (per user?), the response to a repeated key with a different body, and whether the stored response is kept for 24 h.
  - The `202` bodies lack a `version` (see F3).
  - Managers have no "my team's requests" list, and finance has no list or search. Add one if it is in scope.

## Outside the requested scope

Nothing here is P0/P1 on its own. I checked the settled stack against the numbers: 212 requests in 2025, 31 in the busiest month, and about 600 more per year expected, so roughly 3 per working day at peak. Run cost is $6,400 a month, about $77k a year (the table sums correctly), or roughly $360 per request at 2025 volume. That is for 7 services, two regions and event sourcing, built by 4 engineers in 5 months. The SLO of 99.99% sits awkwardly next to projection lag of "several minutes" at every deploy. I record these as owner-level cost and delivery-risk facts, not as a finding. Several findings above (F3 and the Sprint 1 read-model work) get harder the more services you cut in at the start.

## Experiments

- **F3 concurrency (cheap, decisive).**
  - Hypothesis: two simultaneous `APPROVE` calls, or an approve racing a withdraw, produce two events or an invalid state.
  - Method: in the Sprint 1 skeleton, fire concurrent commands at one aggregate while the projection consumer is paused.
  - Pass threshold: exactly one command succeeds and the others get `409`, with 0 invalid event sequences in 1,000 runs.
  - Cost: about half a day.
- **F4 float drift.**
  - Method: index 10,000 realistic amounts (cents included) as `float` and compare the sum aggregation with exact decimal arithmetic.
  - Fail threshold: any difference of at least €0.01. Cost: an hour.

## Keep

- Taking `employeeId` from the token `sub` and never from the body. This closes the obvious impersonation path.
- The required `Idempotency-Key` on `POST /requests`, which prevents double submission.
- An append-only `audit_log` with monthly export to WORM storage, which fits BR-3's 10-year retention. Keep it, and add the amounts and version from F2.
- `application/problem+json` for errors, and `202` plus polling for asynchronous commands, once F3's version is added.

## Open questions for the owner

1. What post-approval edit policy does finance want: which fields, what tolerance, and does an increase need re-approval?
2. Which currency drives the €1,500 test, and who is responsible for the exchange rate?
3. Is the team budget enforced (a request over budget blocked or flagged), or only recorded? The documents record `consumed` but no check anywhere.
4. How does the 10-year immutable event retention square with GDPR erasure or rectification of employee data (free-text `justification`, names, and `employeeId`)? Is there a legal basis or a crypto-shredding plan?
5. Who covers approvers who are away (BR-4), and is self-approval ever acceptable?