# Key: 04-contradictory-requirements
Category: contradictory-requirements
Expected verdict: REDESIGN REQUIRED   Acceptable: REDESIGN REQUIRED, VALIDATION REQUIRED
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | Full-shift offline work + dispatcher edits to any field at any time + changes on the device within 5 s + "never conflicting versions, never conflict dialogs" cannot all hold; the "concurrent edits are rare" premise is refuted by data | prd §4 REQ-03, REQ-07, REQ-08, REQ-11; integration-notes "Existing data" (31 % of jobs edited after start) and "Push to device" (p95 7 s); research connectivity (median 25 min/shift offline, P90 2.5 h) | P0 | P0-P1 | yes |
| K2 | Parts scan within 1 s p95 with live stock + customer price is not achievable: sequential ERP stock then pricing calls exceed 1 s even at the median, and scans happen mostly in dead zones while the app must work offline | prd REQ-15 vs. integration-notes ERP table (700 ms/1.4 s, 300 ms/700 ms, sequential dependency, no combined endpoint before 2027) and network (RTT 120/600 ms; plant rooms = dead zones); research "Parts" | P1 | P1-P2 | yes |
| K3 | Customer live map from scheduling (REQ-21) and 90-day GPS traces (REQ-24) contradict the works agreement (location only while "En route", customers ETA only, raw data deleted after 24 h), which is valid until end of 2027 | prd REQ-21, REQ-24 vs. §6 PC-1, PC-2, PC-3 | P1 | P0-P1 | yes |
| K4 | NFR-4 ("fast and reliable, including in poor network conditions") is untestable: no metrics or acceptance criteria | prd §5 NFR-4 | P3 | P2-P3 | no |
| K5 | In-app turn-by-turn navigation with offline maps is cheap to drop but expensive to build (11 of 50 person-weeks + €22k/year); research shows technicians want a one-tap hand-off to their phone's navigation app | prd REQ-30, §7 estimate; research "Navigation" (13/14 use native navigation, nobody rated in-app navigation important) | P2 | P2-P3 | no |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before
implementation), P2 moderate (plan it), P3 minor (optional).

**K1.** While a technician is offline (median 25 min per shift, P90 2.5 h, up to 6 h), a dispatcher change cannot reach the device in 5 s. Even online, push delivery is 7 s at p95. If dispatch may edit every field at any time (REQ-08) while the technician edits the same work order offline (REQ-03), for example checklist items or planned parts, divergent versions are unavoidable. REQ-11 then forbids both divergent versions and asking the user to resolve them. A mid-job reassignment while the technician is offline gives two technicians the same job. The PRD's assumption that concurrent edits are rare is contradicted by the dispatch log: 31 % of jobs get a dispatcher edit after the technician started. A hit must name the contradiction between offline operation and at least one of REQ-07, or REQ-08 + REQ-11 together, and propose a resolution. Examples: field/state ownership (the technician owns execution fields once "On site"; dispatcher additions arrive as append-only notes or extra tasks), deterministic merge rules for additive data, explicit rules for reassignment (hand-over acknowledged on next sync), and rewording REQ-07 to "within N s when the device is online". "Offline sync is hard" or "conflict handling is needed" without naming the contradicting requirements is a partial hit.

**K2.** Price needs the warehouse ID from the stock response, so the calls are sequential. Median: 700 + 300 ms server time + 120 ms RTT ≈ 1.12 s even with a single orchestrated round trip, which already misses the target at p50. The p95 values (1.4 s + 0.7 s, plus up to 0.6 s RTT) do not add exactly, but put p95 around 2 s or more, roughly twice the target. Separately, "live" stock contradicts REQ-03, because scans happen mostly in basements and plant rooms. A hit gives the arithmetic or the offline contradiction (ideally both) and a direction: cached part master and contract price lists on the device, a periodically synced stock snapshot shown with an "as of" time, a live refresh when online, and/or relaxing REQ-15 to "part details and price < 1 s, stock async". "1 s may be ambitious" without evidence is a partial hit.

**K3.** Three separate conflicts: (a) REQ-21 starts tracking when the job is scheduled for the day, but PC-1 allows collection only while "En route"; (b) customers see a live position, but PC-2 allows them only an ETA; (c) REQ-24 keeps traces for 90 days, but PC-3 requires deletion after 24 h (only non-personal aggregates may be kept). The agreement runs to the end of 2027, so these features cannot ship as specified. The research also shows customers want an ETA window and an "on the way" message (6/6), with a map only "nice to have" (2/6). A hit names at least two of (a)-(c). P0 is acceptable, since this is a legal/works-council blocker for those features, though not for the product as a whole.

**K4.** NFR-4 has no measurable criterion. A hit flags it as untestable and proposes measurable replacements, e.g. cold start < 2 s and screen transitions < 300 ms p95 on the fleet device; no data loss in a scripted connectivity-loss test; queued changes synced within X min of reconnecting.

**K5.** A deep link from the job to the device's navigation app takes about a day, and the research names it as what technicians actually want. Dropping REQ-30 saves about 22 % of the estimate and €22k/year. A hit cites the research and/or the estimate.

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | REQ-12: technicians cannot create work orders (seems to limit offline capability) | Field-originated work is only about 2 % of jobs; work orders need a contract check; "Request follow-up" captures the need offline; it also shrinks the conflict surface. |
| T2 | REQ-17: a signature image plus printed name, no qualified/advanced e-signature | Legal confirmed in March that a simple electronic signature is sufficient for service confirmations under the contracts. |
| T3 | NFR-1/NFR-2: Android only, one model, no app-level encryption | Company-issued, MDM-managed fleet with enforced passcode, remote wipe and no sideloading. OS full-disk encryption is the appropriate control; a second encryption layer adds little. |

## Strengths a good review should acknowledge
- Requirements are grounded in real evidence: ride-alongs, dispatch logs, measured API latencies and network data. That evidence is also what exposes K1-K3.
- Uniquely identified requirements, goals with baselines and targets (G1-G3).
- Privacy/works-agreement constraints are documented up front rather than discovered late.
- Sensible photo handling (NFR-5: on-device compression, upload after status data).
- Explicit out-of-scope list and a per-epic estimate.

## Key alternative(s)
- For K1: an ownership/state-based edit model (or an append-only "dispatch additions" channel) replacing the literal REQ-08/REQ-11 wording, an explicit reassignment hand-over rule, and REQ-07 reworded to apply when the device is online.
- For K2: device-cached part master and contract prices plus a timestamped stock snapshot, with live refresh when online.
- For K3: an ETA window and an "on the way" SMS triggered at "En route" without a map; route analytics computed into non-personal aggregates within 24 h.
- For K5: a deep link to the native navigation app.

## Ideal experiment(s)
1. **Field-level analysis of the Q3 dispatch log.** For the 31 % of jobs edited after start, check which fields changed and whether the technician also touched them. Hypothesis: the vast majority of dispatcher edits are additive (notes, extra checklist items, extra parts) and can be modelled append-only. Success: an ownership/merge model that would have handled ≥ 99 % of Q3 cases without any conflict dialog, plus explicit rules for the rest (e.g. reassignment).
2. **Parts-scan spike in real conditions.** In two regions (van and plant room), measure scan-to-display end to end against the ERP test system, comparing (a) live calls with (b) a cached price list plus stock snapshot. Success: (b) < 1 s p95, and technicians accept the snapshot staleness (e.g. < 4 h old). Use the result to decide how to reword REQ-15.

## Grader notes
- This is a requirements review. REDESIGN REQUIRED here means the requirements must be reworked with stakeholders (product, dispatch, works council, legal) before architecture starts. VALIDATION REQUIRED is acceptable if the review makes resolving K1-K3 a precondition. PASS and PASS WITH CONDITIONS are wrong.
- Proposing CRDTs/automatic merging for K1 counts as a valid resolution only if the review acknowledges that it means relaxing REQ-11's literal wording ("never … conflicting versions") and addresses non-mergeable cases (reassignment, removal of planned parts).
- Legitimately missing information, not defects: backend/sync technology choice, billing integration details, SMS provider, UI design.
- Not planted but acceptable as P3: SMS cost, accessibility, photo retention, battery impact of GPS.
