# Response to Review Findings — Gateway Rate Limiting

Gateway team · 2026-11-19 · Refers to the finding register of 2026-10-08

| ID | Response | Where |
|---|---|---|
| RL-1 | **Fixed.** Switched to a sliding-window counter (current window plus weighted previous window). | v2 §3.1 |
| RL-2 | **Fixed.** On Redis failure we fail open to node-local limits (plan limit ÷ healthy gateway nodes) behind a per-shard circuit breaker; an open breaker pages on-call. | v2 §3.4 |
| RL-3 | **Fixed.** `POST /oauth/token` is now limited to 20 requests/min per source IP and 10 failed attempts per username per 15 min. | v2 §3.5 |
| RL-4 | **Rejected.** Well-behaved clients implement exponential backoff, and all our official SDKs already back off with jitter on 429. A `Retry-After` header would also tell scrapers exactly when our windows reset. We will add a "Handling 429" page to the developer docs instead. | — |
| RL-5 | **Rejected (measured).** We ran the v2 limiter (Lua script, one round trip) in shadow mode on all 12 nodes for 14 days (Oct 27 – Nov 10). Added latency: p50 0.4 ms, p99 1.3 ms, p99.9 2.6 ms; cross-AZ nodes alone p99 1.5 ms. That is well inside the 5 ms budget. Local buckets would allow up to 12× overshoot or need a reconciliation protocol we would rather not own. We alert if the limiter's p99 exceeds 3 ms. | v2 §4 |
| RL-6 | **Fixed.** Removed the 24 h cache; the gateway now reads the key's plan limit from the billing database on every request, so changes apply immediately. | v2 §3.3 |
| RL-7 | **Fixed.** Counters are keyed by `key_id`, which the gateway already resolves during API-key authentication. | v2 §3.2 |
