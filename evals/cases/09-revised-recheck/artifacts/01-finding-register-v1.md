# Design Review — Gateway Rate Limiting v1 — Finding Register

Review held 2026-10-08 · Document reviewed: "Gateway Rate Limiting v1" (2026-09-30) · Reviewers: Platform Architecture guild (3)

## v1 as reviewed (summary)

Per-API-key fixed 60-second windows. Counters live in Redis Cluster (`INCR` + `EXPIRE` on `rl:{api_key}:{window}`) and are checked synchronously by each of the 12 gateway nodes on every request. On any Redis error the gateway returns 503. Plan limits are loaded from the billing database and cached in gateway memory for 24 h. Responses carry `X-RateLimit-Limit` and `X-RateLimit-Remaining`; rejected requests get 429.

## Findings

| ID | Prio | Finding | Evidence / rationale | Recommendation |
|---|---|---|---|---|
| RL-1 | P1 | Fixed windows allow up to 2× the limit around window boundaries. | A Pro key can send 1,200 requests at 12:00:59 and another 1,200 at 12:01:00. The report-export endpoints are sized for steady load and degraded during INC-2240. | Sliding window or token bucket. |
| RL-2 | P1 | Fail-closed on Redis errors turns a Redis incident into an API outage. | Shard failover takes 15–30 s (observed); during that time every key on the shard gets 503. | Fail open with local fallback limits; alert. |
| RL-3 | P1 | Unauthenticated endpoints are not rate limited. | `POST /oauth/token` (password grant, used by the mobile app), `POST /login` (developer portal) and `POST /password-reset` have no limits → credential stuffing and reset-email flooding. | Per-IP and per-account limits on all three endpoints. |
| RL-4 | P2 | 429 responses carry no `Retry-After`. | INC-2291 (August): after a burst of 429s, clients retried in tight loops and gateway load tripled for 40 minutes. | Return `Retry-After` with the seconds until the request would be admitted. |
| RL-5 | P2 | A synchronous Redis round trip on every request may break the 5 ms p99 gateway-overhead budget. | For any key, 8 of the 12 gateway nodes sit in a different AZ from the shard primary. v1 contains no measurements. | Measure; if over budget, use local token buckets with asynchronous reconciliation. |
| RL-6 | P2 | Plan changes take up to 24 h to apply. | About 25 support tickets per month: "upgraded but still throttled". | Invalidate cached limits when a plan changes. |
| RL-7 | P2 | Redis keys contain raw API keys. | API keys are bearer credentials. About 40 engineers have Redis read access, and keys show up in `SLOWLOG`/`MONITOR` output and in support screenshots. | Key counters by the internal, non-secret `key_id`. |

## Outcome

Revise and resubmit. All P1 findings must be resolved before implementation starts.
