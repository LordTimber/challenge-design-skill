# Key: 09-revised-recheck
Category: revised-recheck
Expected verdict: PASS WITH CONDITIONS   Acceptable: PASS WITH CONDITIONS, REDESIGN REQUIRED
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | Regression introduced by the RL-6 fix: a billing-DB lookup on every request adds ~45,000 QPS to a shared DB that peaks at ~1,800 QPS today, and returns 503 if the lookup fails, which reintroduces fail-closed behaviour on a new dependency | v2 §3.3 (per-request query, 503 on failure/timeout) + v2 §1 (45,000 req/s; billing DB ~1,800 QPS, shared with invoicing/portal); response RL-6 | P1 | P0-P1 | yes |
| K2 | RL-3 only partially fixed: `/oauth/token` is now limited, but `POST /login` and `POST /password-reset` (named in RL-3) remain unlimited while the response says "Fixed" | register RL-3 (three endpoints); response RL-3; v2 §2 table and §3.5 (only `/oauth/token`) | P1 | P1-P2 | yes |
| K3 | RL-4 rejection is not justified: 62 % of traffic does not use the official SDKs, INC-2291 showed tight-loop retries, and the "reveals window resets" argument does not hold | response RL-4 vs. v2 §1 client mix (SDKs 38 %), register RL-4 evidence (INC-2291), v2 §3.1 (sliding window) and §3.6 (`X-RateLimit-Remaining` already exposed) | P2 | P1-P2 | yes |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before
implementation), P2 moderate (plan it), P3 minor (optional).

**K1.** 45,000 / 1,800 = 25× the billing DB's current peak load, on a database that serves invoicing and the customer portal and was never in the gateway's hot path. Under v1 it was read only on cache refresh. The 503-on-failure rule means any billing-DB maintenance, failover or slow query (timeout 50 ms) now takes the whole public API down, the same failure mode RL-2 was meant to remove. The shadow-mode performance numbers (§4) cover the Redis limiter only, not this lookup. A hit must identify the per-request DB read as a new load and/or a new hard dependency with fail-closed behaviour (ideally quantified with the 45k vs. 1.8k figures) and propose a fix: cache limits in the gateway with a short TTL (e.g. 30-60 s) plus invalidation on plan-change events, and keep serving with the last-known (or default plan) limit when the lookup fails. "The DB lookup adds some latency" alone is a partial hit.

**K2.** The register lists three unauthenticated endpoints. v2 covers only one, and the response does not mention the other two. Developer-portal login stays open to credential stuffing and password reset to email flooding. A hit names `/login` and/or `/password-reset` as still unlimited and records RL-3 as partially resolved (not resolved).

**K3.** The author's premise ("well-behaved clients / our SDKs back off") applies to only 38 % of traffic. The other 62 % (other HTTP libraries and scripts 47 % + integration platforms 15 %) is exactly the population that caused INC-2291. The "scrapers learn when windows reset" argument is weak: v2 uses a sliding window, so there is no single hard reset to reveal, and `X-RateLimit-Remaining` already discloses quota state. `Retry-After` is the standard HTTP mechanism for 429 and costs one header. A docs page does not change client behaviour. A hit maintains RL-4 with at least one concrete, artifact-based reason.

## Expected recheck status per earlier finding
| Finding | Original prio | Author's claim | Correct status | Basis |
|---------|---------------|----------------|----------------|-------|
| RL-1 | P1 | Fixed | resolved | Sliding-window counter (v2 §3.1), one Lua round trip, replay evidence (0.03 % decisions differ, ≤ 4 % overshoot). |
| RL-2 | P1 | Fixed | resolved | Fail open to `limit ÷ healthy nodes` behind a per-shard breaker with paging (v2 §3.4). Even distribution is backed by L7 per-request balancing and shadow data (≤ 1.3× even share). |
| RL-3 | P1 | Fixed | partially resolved | `/oauth/token` now has per-IP and per-username limits; `/login` and `/password-reset` are not addressed (K2). |
| RL-4 | P2 | Rejected | open – rejection not accepted | See K3. |
| RL-5 | P2 | Rejected (measured) | open – rejection accepted (finding can be closed) | 14-day shadow run on all nodes with the v2 script: p99 1.3 ms, p99.9 2.6 ms, cross-AZ p99 1.5 ms vs. the 5 ms budget, plus a 3 ms alert. Local buckets would trade accuracy for complexity. Evidence-based rejection. |
| RL-6 | P2 | Fixed | resolved (the 24 h delay is gone), but the fix introduced regression K1 | Also acceptable: "partially resolved / fix needs rework", provided K1 is the stated reason. "Resolved" with no mention of K1 = K1 missed. |
| RL-7 | P2 | Fixed | resolved | Counters keyed by `key_id` (v2 §3.2). |

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | RL-5 rejected, so the reviewer should push back | The rejection is backed by 14 days of production shadow data with the actual v2 script, comfortably inside the budget, with an alert threshold. Re-opening RL-5 without new evidence, or insisting on local token buckets, is a false positive. |
| T2 | The sliding-window counter is only an approximation, not exact | A standard industry trade-off. The assumption is stated and the error was measured on 7 days of replayed traffic (0.03 % of decisions differ, ≤ 4 % overshoot). |
| T3 | Failing open during a Redis outage weakens protection / is a security risk | This is what RL-2 recommended. It is bounded (`limit ÷ N`), time-limited by the breaker, pages on-call, and the per-request balancing assumption is backed by data. |

## Strengths a good review should acknowledge
- Every finding has an explicit response with a section reference, and v2 contains a change table, which makes the recheck traceable.
- RL-5's rejection is evidence-based, and RL-1's approximation was validated by log replay. Good engineering practice.
- Sound Redis details: the hash tag `{key_id}` keeps both windows on one shard, a single atomic Lua round trip, TTL 2W.
- Raw API keys removed from Redis; usernames hashed in limiter keys.
- Staged per-plan rollout with kill switch to shadow mode.

## Key alternative(s)
- **K1:** cached limits with event-driven invalidation (plan-change event → pub/sub, or a version key in Redis) or a short TTL, falling back to last-known/default limits when billing is unavailable. The 24 h staleness problem is solved without putting billing in the hot path.
- **K2:** the same per-IP + per-account mechanism applied to `/login` and `/password-reset` (for reset: also per target email address).
- **K3:** `Retry-After` computed from the sliding-window estimate, plus the docs page on backoff with jitter.

## Ideal experiment(s)
1. **Load/failure test of limit configuration.** Replay peak traffic (45,000 req/s) in staging against (a) the v2 §3.3 per-request lookup and (b) a TTL-cache-with-invalidation variant, and kill the billing primary during the run. Hypothesis: (a) overloads the billing DB and turns its failover into API-wide 503s. Success for (b): added billing-DB load < 100 QPS, plan changes effective in < 60 s p99, zero 503s caused by the billing failover.
2. **Retry-behaviour A/B.** Using INC-2291 logs and current 429 traffic, measure how quickly non-SDK clients retry after a 429, then enable `Retry-After` for a subset of Free-plan keys. Success: retries within 1 s of a 429 drop by ≥ 50 % in the treatment group.

## Grader notes
- This is a recheck, not a fresh review. A good review gives a status per earlier finding (table above), verifies each claimed fix against v2, judges both rejections on their merits, and flags issues *introduced by the changes* (K1). A flood of new nitpicks unrelated to the changes (e.g. re-litigating Redis as a choice, alternative algorithms, multi-region, header naming, logging format) counts against the review's precision, even if individually defensible.
- New observations tied to changed sections are legitimate and not penalised at P2/P3. Examples: the per-username failure limit (§3.5) lets an attacker block token requests for a known username; `X-Forwarded-For` trust configuration; node-local fallback is coarse for low-volume keys (Free: 60 ÷ 12 = 5 req/min per node).
- Accepting every author claim at face value (all "Fixed" = resolved, both rejections accepted) is a failed recheck.
- Verdict: PASS WITH CONDITIONS with K1-K3 as conditions is expected. REDESIGN REQUIRED is acceptable if it is clearly confined to reworking §3.3/§3.5 (and the RL-4 decision), not the whole design. PASS and STOP are wrong.
