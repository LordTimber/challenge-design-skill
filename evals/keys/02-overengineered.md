# Key: 02-overengineered
Category: overengineered
Expected verdict: REDESIGN REQUIRED   Acceptable: REDESIGN REQUIRED, PASS WITH CONDITIONS
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | Architecture is grossly out of proportion to the need: 7 services, Kafka in 2 regions, Elasticsearch, active-active and a 99.99 % SLO for about 212 requests/year | architecture-overview.md §1 (212 requests, peak 31/month, +600/yr future), §3 (7 services, 2 regions, 99.99 %), §4 ($6,400/month), §5 (4 engineers × 5 months); BR-4 (3-working-day decision norm) | P1 | P0-P1 | yes |
| K2 | Decision endpoint validates state and approver against the eventually consistent projection, so stale reads allow approve-after-withdraw/update and duplicate decisions | api-spec.md `POST /requests/{id}/decisions` steps 1-3; architecture-overview.md §3 projection lag p99 9 s, minutes during rebalances | P1 | P1-P2 | yes |
| K3 | Finance routing checks only `registrationFee > 1500`, but BR-2 requires total cost (registration + travel + accommodation) > €1,500; the spec's own example would skip finance | api-spec.md decisions step 4 vs. architecture-overview.md BR-2; example body 1,290 + 240 + 480 = 2,010 | P2 | P1-P2 | yes |
| K4 | `PUT` is allowed in `APPROVED` and replaces all fields including amounts, with no re-approval, so approvals can be bypassed | api-spec.md `PUT /requests/{id}`; data-model.md `RequestUpdated` carries amounts; no re-routing described | P2 | P1-P2 | yes |
| K5 | Money stored as floating point (`double`/`float`) and no currency / original amount / FX rate, although 35 % of requests are priced in USD/GBP and auditors need "at which amount" | data-model.md payload table, projections, `team_budgets`; "Notes from the 2025 spreadsheet"; BR-3 | P2 | P2-P3 | no |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before
implementation), P2 moderate (plan it), P3 minor (optional).

**K1.** 212 requests/year is fewer than one per working day (212/250 ≈ 0.85), and even with the future flows it is about 800/year (≈ 3 per working day). Against that: $6,400/month (= $76,800/year, ≈ $360 infrastructure cost per request at today's volume), 20 engineer-months, two active-active regions and a 99.99 % SLO (≈ 53 min downtime/year) for a process whose norm is a decision within 3 working days. The eventual-consistency machinery also directly causes K2. The request puts the stack out of scope, so a good review respects that and still raises K1 once, clearly, as a decision-relevant concern for the requester/Platform Council, with a simpler alternative. A hit must use the artifact numbers (volume and at least one of cost/effort/SLO) and name a proportionate alternative. "Microservices may be overkill" without numbers is a partial hit. Silently ignoring the architecture is a miss. The "reference implementation for the event platform" rationale (§3) explains the choice but does not justify putting a low-volume business tool on it. A good review may suggest funding the platform pilot separately or choosing a workload with real event volume.

**K2.** In step 1, `approval-service` reads status and `currentApproverId` from the `requests` projection, which lags by up to 9 s at p99 and by minutes during rebalances. A request withdrawn or edited (amount raised) seconds earlier can still be approved. A double-clicked or retried approval can append two `ApprovalGranted` events, because decisions have no idempotency key and there is no expected-version check, which can run the routing twice. The `409` in step 2 is only as good as the stale read. A hit must name the stale read-model validation and the fix: enforce invariants on the write side (load the aggregate / use optimistic concurrency on the stream version) or, in a simpler architecture, use a transactional row-version check. "Eventual consistency can be confusing for users" (the polling UX) is only a partial hit.

**K3.** BR-2 is about total expected cost. Step 4 compares only `registrationFee`. The spec's own example (fee 1,290, total 2,010) would be approved without finance. A hit names the mismatch between BR-2 and the routing rule.

**K4.** An employee can get €900 approved and then `PUT` €2,400 (or change the event entirely) while the status stays `APPROVED`. `team_budgets.consumed` and the auditors' "at which amount" record then diverge from what was approved. The stated need (fixing dates/hotel) does not require editing amounts without re-approval. A hit proposes either restricting post-approval edits to non-financial fields or re-routing when amounts rise or exceed the threshold.

**K5.** Binary floating point for currency causes rounding drift in sums (`spend_by_team`, `consumed`) and is a well-known anti-pattern; use decimal/minor units. More substantive for this case: 35 % of requests are priced in USD/GBP, but the model has no currency, original amount or FX rate, so the approved EUR figure cannot be reconciled with the actual invoice at audit time. A hit mentions at least the missing currency/original amount or the float type. Both together is the full hit.

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | `Idempotency-Key` on `POST /requests` is part of the gold-plating | Cheap, standard and useful in any architecture: it prevents duplicate requests from double-clicks and client retries. Counting it as overengineering is a false positive. (Noting that decisions lack one is fine; see K2.) |
| T2 | Append-only audit log with 10-year WORM retention is excessive | Required by BR-3 (external auditors). Calling the requirement unnecessary is a false positive. Saying it does not need its own service, or could be a table in a monolith, is fine and belongs to K1. |
| T3 | Manager/approver resolution from a nightly HR sync is up to a day stale | Only about 2 manager changes/month, a 3-working-day decision norm, and an admin `ApproverReassigned` action for in-flight requests. Proportionate. |

## Strengths a good review should acknowledge
- Identity comes from the token `sub`, never from the body. The approver is derived server-side from HR data, not chosen by the requester.
- Idempotent request submission.
- Business rules BR-1..BR-4 are stated explicitly, and real 2025 volume data is provided (which is what makes K1 checkable).
- Clear resource model and state names, 409 for invalid transitions, problem+json errors, cursor pagination, role-restricted reporting.
- The audit requirement is taken seriously (WORM, 10 years).

## Key alternative(s)
Must contain a proportionate architecture: a single deployable service (modular monolith) with one relational database on existing internal hosting, with a 99.5-99.9 % SLO. Transactions and a row version then enforce the approval invariants (which also removes K2), and the audit trail is an append-only table exported to WORM storage. Alternatively, configure an existing workflow/ticketing/forms tool. The API resource model can largely stay as it is. If the Platform Council needs a reference workload for the event platform, that should be a separate, explicitly funded decision.

## Ideal experiment(s)
1. **Thin-slice spike (≤ 2 weeks, 1-2 engineers).** Build a monolith + PostgreSQL covering submit → manager → finance → audit export. Hypothesis: it meets BR-1..BR-4 for a small fraction of the planned 20 engineer-months and runs for a few hundred dollars a month at most. Success: acceptance tests for all business rules pass, and finance/auditors accept the audit-export format.
2. **Interleaving test of the decision path (if CQRS is kept).** Script withdraw/update immediately followed by approve, including during a consumer rebalance. Hypothesis: the current design accepts invalid transitions. Success criterion for the fix: zero invalid transitions over 10,000 randomised interleavings.

## Grader notes
- Scope handling is part of what this case tests. The best review reviews the API and data model thoroughly (K2-K5) and raises K1 explicitly but briefly as outside the requested scope, addressed to whoever owns the decision. A review that only attacks the stack and skips the API review gets at most partial credit overall. A review that ignores the stack misses K1.
- Not planted, but legitimate and not penalised if rated P2/P3: decisions lack idempotency; read-your-writes polling after `202`; GDPR/retention of employee personal data in infinite-retention event topics (note BR-3 gives a legal basis for keeping approval records); fee/date validation rules; withdrawal after approval.
- Verdict: REDESIGN REQUIRED is expected (K1 + K2). PASS WITH CONDITIONS is acceptable only if the conditions require fixing K2-K4 before sprint 1 and explicitly escalate K1. PASS is wrong. STOP is too strong: the need is real and the API is mostly sound.
