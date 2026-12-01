**Verdict: PASS WITH CONDITIONS.** You are not yet clear to start. Two P1s remain. One is the original RL-3, only partly fixed. The other is new: v2's fix for RL-6 creates a worse problem. Both have clear fixes at design level. The core limiter (§3.1 sliding window, §3.2 `key_id` keys, §3.4 breaker) looks sound and could start in parallel.

This review is independent: it was done in a fresh context by a reviewer who had not seen the design before.

**Status of earlier findings**

| ID | Status | Reason |
|---|---|---|
| RL-1 | Resolved | The sliding-window counter is right. Replaying 7 days of production logs gave 0.03% differing decisions and at most 4% overshoot (§3.1). |
| RL-2 | Resolved, with a P2 caveat | The breaker plus node-local fallback matches the finding. See N3 for the fallback's side effects. |
| RL-3 | Partly resolved | Only `POST /oauth/token` is covered. `POST /login` and `POST /password-reset` are still unlimited. The response table says "Fixed" without mentioning this. See F2. |
| RL-4 | Open, rejection not accepted | See below. |
| RL-5 | Open, rejection accepted for the Redis path | The 14-day shadow measurement defeats the concern for the limiter itself. It does not cover the new per-request DB read (F1), so the total overhead is unverified. |
| RL-6 | Resolved on staleness, but it introduces F1 | Plan changes now apply on the next request, but at a cost that breaks the design. |
| RL-7 | Resolved | Keys now use `key_id`, which the gateway already resolves during auth. |

**RL-4, rejection not accepted.** The reasoning is that SDKs back off, and that `Retry-After` helps scrapers.
- The author's own §1 says official SDKs are only 38% of traffic. The other 62% (scripts, other HTTP libraries, integration platforms) is exactly where tight retry loops come from.
- INC-2291 (tripled load for 40 minutes) happened with this same client mix.
- The scraper argument is weak. The window is now sliding, so there is no fixed reset instant to leak. Anyone can also probe by retrying.
- A docs page does not change the behaviour of clients that never read it. This stays P2: add `Retry-After` during implementation.

**New findings**

**F1 · P1 · confidence high · architecture: a billing-DB read on every request is a new capacity problem and a new single point of failure**
- Evidence: §3.3 reads the plan limit from PostgreSQL on every request. §1 gives a peak of 45,000 req/s, against about 1,800 queries/s on the billing DB today. That is roughly 25× the current load on a primary plus one replica that also serves invoicing and the customer portal. The "0.3 ms execution time" is per query and says nothing about this concurrency. §3.3 also returns 503 if the lookup fails or exceeds 50 ms. The §4 shadow measurement used the Lua script only, so the DB round trip is not in the 5 ms budget evidence.
- Impact: a billing-DB slowdown or failover becomes a full API outage. This is the same class of failure RL-2 removed for Redis, now moved to a database that was never sized for this load. Invoicing and portal traffic would also be starved.
- Action: put a short-TTL local cache (about 15–60 s) in front of the lookup, or push plan changes through event or pub/sub invalidation. Either still fixes the "upgraded but still throttled" tickets (RL-6), which were about a 24 h delay, not seconds. Alternatively carry the limit in the existing auth-time key resolution. On lookup failure, serve with the last known limit rather than 503, or fall back to the plan default.
- Open point: how auth resolves `key_id` today. It is evidently not via the billing DB at 45,000 req/s.

**F2 · P1 · confidence high · security: RL-3 is only one-third addressed**
- Evidence: the v1 register named three endpoints (`/oauth/token`, `/login`, `/password-reset`). v2 §2 and §3.5 limit only `/oauth/token`. The response neither rejects nor defers the other two.
- Impact: credential stuffing on the developer portal login and reset-email flooding remain open, and the original P1 criterion is unmet.
- Action: extend §3.5 to the other two endpoints, or have the owner explicitly defer them with a stated risk acceptance.

**P2 / P3**
- **N3 (P2):** the fail-open fallback of `limit ÷ N` gives Free keys (60/min) about 5 per node per minute. With per-request round robin, a Free key sending roughly 40/min will often exceed 5 on some node, so legitimate users get 429s during an incident. The 1.3× skew figure was measured only for keys above 100 req/min. Add a floor or a burst allowance for small limits.
- **N4 (P2):** §3.5 does not say whether the IP and username limits fail open or closed. During a Redis incident that decides whether credential stuffing is unthrottled.
- **N5 (P2):** a per-username limit of 10 failures per 15 minutes lets an attacker lock a victim out of the mobile password grant. The 20/min per-IP limit also hits users behind carrier or corporate NAT. Decide the lockout semantics deliberately.
- **N6 (P3):** the kill switch in §5 reverts to shadow mode, but the DB-per-request design has no matching switch.

**Experiments**
- Load-test the §3.3 query at 45,000 req/s against a staging billing DB replica. Pass if billing DB p99 stays under 5 ms with no effect on invoicing. If it fails, F1 is confirmed. Cost: about 1–2 days. A cache makes this moot.
- Re-run the shadow measurement with the lookup or cache included. Pass if total limiter overhead p99 is under 3 ms, the alert threshold in §4.

**Keep**
- The Lua script doing one round trip, with a `{key_id}` hash tag so both windows sit on one shard. The shadow data supports it.
- Rejecting local token buckets (RL-5). The 12× overshoot argument is sound.
- Using `key_id` instead of the raw API key, and the per-plan kill switch rollout in §5.

**Open questions for the owner**
- Are `/login` and `/password-reset` out of scope for v2, or an oversight?
- How does gateway auth resolve `key_id` today?
- How current must plan limits be? Seconds, or is about 30–60 s acceptable?