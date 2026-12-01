# RFC-014: Flipside - feature flags for Vialtrack

**Author:** Staff Engineer, Platform · **Reviewers:** Engineering leads · **Status:** Draft for review · **Target start:** Sprint 1, January 2027

## Summary

We want to decouple deploys from releases. Today every behaviour change ships enabled for every customer the moment it is deployed, and turning something off means a revert and a redeploy - about 40 minutes on a good day. This RFC proposes Flipside, a small internal feature-flag service: percentage rollouts, targeting by tenant, and fast kill switches across our API, web app and Android scanner app, including the on-prem installations.

## Background

Vialtrack is sample-tracking software for clinical and research labs. We are 17 people, 7 of them engineers. About 210 lab customers use our multi-tenant cloud. Four hospital labs run Vialtrack on-prem in networks with no outbound internet access and take a release once a quarter.

Stack: Python (core API, workers), TypeScript (Node BFF, React web app), Kotlin (Android barcode-scanner app), Postgres, Kubernetes. Our customers are audited (ISO 15189, ISO 17025, some GxP), and several of their workflows are "validated": the customer has formally qualified them, and any change to how they behave needs a change-control record.

## Requirements

| # | Requirement |
|---|---|
| R1 | Percentage rollouts per flag, by user or by tenant |
| R2 | Targeting rules on tenant, plan, region and app version |
| R3 | Changes reach backend services within 30 s; the Android app picks them up on next foreground |
| R4 | Works for on-prem customers without any internet access |
| R5 | Audit trail of every change: who, when, old value, new value |
| R6 | Flags tagged `validated` can only change in production with a change-control record ID and approval by a second person |
| R7 | SDKs for Python, TypeScript (Node BFF) and Kotlin (Android) |
| R8 | On-call can switch any flag off in under a minute |

Non-goals: A/B testing and experiment analytics; plan entitlements (see below).

## Design

### Components

- **Flipside server** (Go): REST API for the admin UI and SDKs, an SSE endpoint that streams changes, and three Postgres tables: `flags`, `rules`, `audit_log`. Deployed as one small pod.
- **Admin UI** (React): list and edit flags, rules and rollout percentages; view the audit log.
- **Backend SDKs** (Python, TypeScript): fetch the full flag set at start-up, subscribe to the SSE stream and evaluate locally, so a flag check is an in-process lookup with no network call.
- **Android SDK** (Kotlin): never sees rules. On each foreground it asks the core API for the evaluated flags of the signed-in user - the same pattern the BFF uses for the browser.

### Evaluation

Rules are evaluated top to bottom; the first matching rule wins; otherwise the flag's default applies. Percentage rollouts use a stable bucket per subject:

```
bucket  = murmur3_32(subject_id) % 100
enabled = bucket < rollout_percentage
```

`subject_id` is the user ID or the tenant ID, depending on the flag. Raising the percentage only adds subjects, so nobody flips back and forth during a ramp.

The browser never sees flag rules. The Node BFF evaluates flags for the session and sends the React app a map of evaluated booleans, because rules reference tenant names and contract tiers.

### Start-up behaviour

On start, each backend SDK blocks until it has loaded the flag set. If the Flipside server is unreachable for 10 seconds, the SDK raises and the process exits, so that no service ever runs with an unknown flag state. Kubernetes restarts the process until Flipside is reachable again.

### Change control for validated flags (R6)

Flags tagged `validated` get an extra step. The admin UI asks for a change-control record ID; Flipside checks through the core API that the record exists, is approved and belongs to the affected tenant; and the change takes effect only after a second user with the `qa-approver` role confirms it. Both users and the record ID are written to the audit log. This mirrors how our customers' QA teams already approve changes to validated workflows inside Vialtrack, and it reuses our existing change-control module instead of inventing a second process.

### On-prem

The Flipside server ships as one more container in the on-prem bundle and uses the bundle's existing Postgres. Our support team manages flags there through the customer's remote-support session, as they already do for other configuration.

### Entitlements stay where they are

Which features a customer's plan includes stays in the core API's `plans` module, driven by contract data from billing. Entitlements change when contracts change, are owned by Sales Ops, and must never be "rolled out to 10%". Mixing them into Flipside would blur that line.

## Alternatives considered

**A. Commercial feature-flag SaaS.** We trialled the market leader. It covers R1-R3, R5, R7 and R8. Quote: about $13,800/year at our seat count and monthly active users, rising with MAUs. Rejected: its SDKs must reach the vendor's cloud, which rules out the on-prem installations (R4), and it would send tenant identifiers to a third party.

**B. Environment variables / config files.** No changes without a redeploy, no targeting, no audit trail. Rejected.

**C. Build Flipside.** Chosen. It meets every requirement, runs on infrastructure we already operate, and keeps all data in-house.

## Cost and plan

| | Year 1 | 3 years |
|---|---|---|
| A. SaaS | $13,800 | $41,400 |
| C. Flipside: 6 engineer-weeks at $3,500 | $21,000 | $21,000 |

Running cost is negligible: one small pod and a few tables in a Postgres we already run.

Two engineers, three weeks in January:
- **Week 1:** server, data model, REST API, Python SDK
- **Week 2:** SSE streaming, TypeScript and Kotlin SDKs, admin UI
- **Week 3:** change-control flow, audit-log view, on-prem packaging, docs

After that, both engineers return to the batch-import feature that two enterprise prospects are waiting for.
