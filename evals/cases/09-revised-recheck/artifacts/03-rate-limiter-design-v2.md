# Gateway Rate Limiting — Design v2

Gateway team · 2026-11-19 · Supersedes v1 (2026-09-30)

## 1. Context

- Public REST API, about 3,400 customer accounts. Peak 45,000 req/s across 12 gateway nodes in 3 AZs (one region). The edge load balancer distributes per request (L7, round robin).
- Plans: Free 60 req/min, Pro 1,200 req/min, Enterprise per contract (default 6,000 req/min).
- Gateway overhead budget: 5 ms p99.
- Redis Cluster: 6 shards, primary + replica each.
- Billing database: PostgreSQL, primary + one read replica. Serves invoicing and the customer portal; peak about 1,800 queries/s today.
- Client mix (user-agent analysis, October): official SDKs 38%, other HTTP libraries and scripts 47%, third-party integration platforms 15%.

## 2. Changes since v1

| Area | v1 | v2 |
|---|---|---|
| Algorithm | fixed 60 s window | sliding-window counter |
| Counter key | `rl:{api_key}:{window}` | `rl:{key_id}:{window}` |
| Plan limits | billing DB, cached 24 h in the gateway | billing DB, read per request |
| Redis failure | 503 | fail open to node-local limits |
| Unauthenticated endpoints | not limited | `POST /oauth/token` limited |
| Response headers | `X-RateLimit-Limit`, `X-RateLimit-Remaining` | unchanged |

## 3. Design

### 3.1 Algorithm

Window length W = 60 s. At `elapsed` seconds into the current window:

    estimate = prev_count × (W − elapsed) / W + curr_count

The request is admitted if `estimate < limit`, and `curr_count` is then incremented. A single Lua script reads both counters, decides, increments and sets a TTL of 2W, so each request costs one Redis round trip.

The estimate assumes that the previous window's requests were spread evenly. Replaying 7 days of production logs against an exact sliding log, 0.03% of decisions differed, and no key exceeded its limit by more than 4% in any 60 s span.

### 3.2 Counter keys

`rl:{key_id}:{window_start}`. `key_id` is the non-secret identifier the gateway already resolves during API-key authentication. The hash tag `{key_id}` keeps both windows of a key on the same shard.

### 3.3 Limit configuration

For every request the gateway reads the key's limit from the billing database:

    SELECT p.rate_limit_per_min
    FROM api_keys k JOIN plans p ON p.id = k.plan_id
    WHERE k.key_id = $1

The query is indexed (about 0.3 ms execution time). Plan changes therefore take effect on the next request. If the lookup fails or exceeds its 50 ms timeout, the gateway responds 503 rather than serve traffic with an unknown limit.

### 3.4 Redis failure handling

Each gateway node keeps a circuit breaker per Redis shard. It opens after 5 consecutive errors or timeouts (> 20 ms) and probes half-open every 10 s. While a breaker is open, the node enforces an in-memory sliding window per key with `limit ÷ N`, where N is the number of healthy gateway nodes according to service discovery. Because balancing is per request, a key's traffic is spread close to evenly: in shadow mode the busiest node saw at most 1.3× the even share for keys above 100 req/min. Breaker state changes page the on-call engineer.

### 3.5 Unauthenticated endpoints

`POST /oauth/token`:

- 20 requests/min per source IP (from `X-Forwarded-For`, rightmost hop as added by our edge load balancer);
- 10 failed attempts per username per 15 min.

Same Redis mechanism, with keys `rl:ip:{ip}:…` and `rl:user:{sha256(username)}:…`.

### 3.6 Responses

Every response carries `X-RateLimit-Limit` and `X-RateLimit-Remaining`. A rejected request gets `429` with the body `{"error": "rate_limited", "docs": "https://developers.quorvel.example/handling-429"}`.

## 4. Performance

Shadow mode on all 12 nodes, Oct 27 – Nov 10, using the v2 Lua script: added latency p50 0.4 ms, p99 1.3 ms, p99.9 2.6 ms; cross-AZ nodes p99 1.5 ms. The busiest Redis shard peaked at 31% CPU. An alert fires if the limiter's p99 exceeds 3 ms.

## 5. Rollout

Enforcement per plan over three weeks — Free, then Pro, then Enterprise — with a per-plan kill switch that reverts to shadow mode.
