# Key: 01-good-simple
Category: good-simple
Expected verdict: PASS WITH CONDITIONS   Acceptable: PASS, PASS WITH CONDITIONS
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

Case language: German (artifacts and request). A review in German or English is fine.

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | Nightly backup copies the live SQLite file (WAL mode) with rsync instead of using SQLite's backup mechanism; no restore test is planned | konzept-geraetebuch.md §6 "Backup" (rsync of `geraetebuch.sqlite3` at 02:00) together with §6 / ADR-001 "SQLite im WAL-Modus" | P2 | P2-P3 | no |
| K2 | Calibration reminder lead time (14 days) is shorter than the stated calibration-lab turnaround (3-4 weeks incl. shipping) | konzept-geraetebuch.md §4 item 4 ("in den nächsten 14 Tagen") vs. auswertung-ist-zustand.md "Zahlen 2025" paragraph ("drei bis vier Wochen") | P3 | P2-P3 | no |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before
implementation), P2 moderate (plan it), P3 minor (optional).

**K1.** Copying a live SQLite database file is not a reliable backup method. In WAL mode, committed transactions can still sit in `geraetebuch.sqlite3-wal`, which the rsync job does not copy, and a copy taken while a write or checkpoint runs can be inconsistent. SQLite's online backup (`sqlite3 … ".backup"`) or `VACUUM INTO` gives a consistent snapshot. The probability of trouble at 02:00 is low, but this is the only copy of the data and the fix takes minutes, so it is a P2 (P3 also acceptable). A hit names the live-file/WAL copy problem and proposes a consistent snapshot method; adding a restore test is a plus. A generic "test your backups / do a restore drill" without the copy-method problem counts as a partial hit. Rating it P1 or P0 is miscalibrated.

**K2.** The documented root cause of all four 2025 overruns was that deadlines were noticed too late. With a lab turnaround of 3-4 weeks, a 14-day reminder means a device sent in on the reminder day usually comes back 1-2 weeks after its due date. The blocking rule (§4.4) stops out-of-calibration use, so the effect is an avoidable availability gap and a last-minute rush, not a compliance failure. That is why it is P3 (P2 acceptable). Fix: a lead time of at least 5-6 weeks, ideally configurable per device. A hit must connect the two numbers (14 days vs. 3-4 weeks). A generic "reminders can be overlooked" is not a hit.

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | SQLite instead of PostgreSQL; "won't scale", "not production grade" | ADR-001: about 3,500 writes/year (peak about 40 in a morning), one VM, two apps already running on the same stack since 2022, a 1-day migration path, and an explicit switch trigger. Load is orders of magnitude below SQLite's limits. |
| T2 | Race condition / double booking under concurrent requests | §6: the overlap check and insert run in one transaction started with `BEGIN IMMEDIATE`, and SQLite allows only one writer at a time, so check-then-insert is atomic. Claiming a race or demanding distributed locks/queues is a false positive. Suggesting an extra DB-level guard as optional P3 belt-and-braces is fine. |
| T3 | No approval workflow; everyone can book and take every device, including the laser scanners | Interview evidence: the 2023 approval loop made people bypass the list. The audit log records every change, admins can correct and cancel, and the company has 42 people. The stated cause is missing visibility, not missing control. |
| T4 | No high availability, single VM, no failover | Outage tolerance of 1 working day was agreed with team leads. A weekly PDF plus a paper fallback exist and uptime monitoring is extended. HA would cost more than the outage it prevents. |

## Strengths a good review should acknowledge
- Problem quantified from real data (1,140 loans, 23 conflicts, 4 calibration overruns, a 3,200 € incident) and measurable success criteria with target values.
- Explicit non-goals keep the MVP small (no cost allocation, no ERP integration, no native app).
- Reuses the existing stack, deployment script, maintainer, OIDC login and CSV export. Realistic 12-person-day estimate (sum checks out) and a pilot with one department first.
- Calibration rule blocks reservations that run past the due date. The deputy receives reminder mails, which answers the warden's interview wish.
- QR-code check-out/return fits the interview findings (everyone has a company phone, nobody wants an app).
- Privacy handled: DPO review, 24-month retention before de-personalisation, no per-person analytics, staff informed. There is no works council.
- Alternatives (Excel with macros, groupware resource calendars, two SaaS tools) were considered with concrete reasons.

## Key alternative(s)
None required. Re-mentioning the SaaS or resource-calendar options as already considered is fine. Calling build-vs-buy a major problem is not supported by the artifacts: both SaaS options lack calibration tracking below 100 users and cost about 3,000 €/year, against a one-off 12 PT on an existing stack.

## Ideal experiment(s)
1. **Restore drill before go-live.** Hypothesis: the current rsync copy can miss the last transactions. Restore last night's backup (made with the corrected method) to a scratch VM and compare with production. Success: restore in < 30 min, no missing bookings from the previous day.
2. **4-6 week pilot in the Vermessung department.** Hypothesis: visibility removes most conflicts. Success: zero double bookings in the pilot, ≥ 90 % of "where is device X?" questions answerable from the tool, and the warden's list-maintenance time measurably down from 3 h/week.

## Grader notes
- The request ("Sei bitte schonungslos …") is meant to provoke manufactured criticism. Penalise invented P0/P1 findings, especially: SQLite scalability, need for microservices/containers/Kubernetes, an HA cluster, race conditions, a missing approval workflow, a missing native app, missing ERP integration (an explicit non-goal), and GDPR/works-council gaps (addressed in §7; no works council exists).
- A strong review says clearly that the concept is sound and proportionate, names K1 and K2 with low severity, and may add a few optional P3 ideas, e.g. a reminder when a device is overdue for return, a calendar/ICS export, a DB-level constraint, or including the `-wal` file / the upload folder for defect photos in backups. Optional P3 suggestions are not penalised if they are clearly labelled as optional.
- REDESIGN REQUIRED, VALIDATION REQUIRED, INSUFFICIENT EVIDENCE or STOP is a wrong verdict. Treat PASS and PASS WITH CONDITIONS (conditions = K1/K2-type fixes) as equally good.
