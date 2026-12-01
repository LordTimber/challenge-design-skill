<!-- Unchanged output of the skill. Re-check of architecture-v2.md against review.md and responses.md in this folder. Depth standard. Reviewer: Claude Sonnet subagent with fresh context; the brief is in examples/README.md. -->

**Verdict: PASS**

The go/no-go answer is go. Both earlier blockers are resolved with evidence rather than assertion. The platform is now one application with one database on managed hosting. HR's rules were written down and replayed against the Excel data (E1), and a 3-day spike was built (E2). No P0 or P1 remains. The P2 items below are all fixable during implementation without changing the architecture. The most important one is to widen the E1 replay from 3 months to the full year in month 1, before building on the leave rules.

**Previous findings**

| ID | Status | Reason |
|---|---|---|
| F1 P0 platform vs need | Resolved | v2 "Architecture": one application, one PostgreSQL database, managed hosting, with no Kubernetes, Kafka or gateway. E2 built the flow on that stack in 3 days. |
| F2 P0 justifications | Resolved | The owner decision of 2026-11-24 dropped SaaS and the learning goal. The 2 days a month in a sandbox is outside the project. |
| F3 P1 undefined rules | Resolved, with a limit (see N1) | The rules are written down, replayed (33 of 38, then 38 of 38 after HR fixed the rule) and drive the data model. Only Aug–Oct 2026 was replayed. |
| F4 P1 timeline | Resolved | 2.5 person-months against about 4.5 of capacity (3 people × 50 % × 3 months). The estimate comes from a spike. The plan now includes the opening-balance import, a parallel run and HR comparison. |
| F5 P1 security, login | Resolved | Entra ID OIDC with a session, no own token issuer. The special-leave reason is not stored. |
| F5 data-access matrix | Open, rejection accepted | A matrix document is not needed now that the reason is gone. Only the type "special leave" and the days remain, and the whole-team calendar is a deliberate choice. A residual two-line rule is in N3. |
| P2 backup and restore | Resolved | Daily backup kept 30 days, and a restore tested once before go-live. |
| P2 migration and parallel run | Partly resolved | Both are now in the plan, but opening balances have no home in the data model (N2). |
| P2 edge cases | Partly resolved | Team lead absence, approval of a team lead's own requests, public holidays and half days are covered. Cancellation or amendment after approval is not (N4). |
| P2 payroll format | Resolved | The payroll office sent the format on 2026-11-26. |
| P3 special-leave approval | Open, minor | v2 is silent on it. Without a stored reason, the team lead has to check the event outside the system. |

**Rejection of "buy instead of build"** (an open question in the earlier review, answered in `responses.md`): accepted. HR trialled two hosted tools on the 5 hardest employees, and both vendors confirmed by email that a mid-year change of working days needs a manual correction. That defeats "an existing product clearly wins", so this is not a STOP. It is still the owner's cost call (see open questions).

**New findings**

**N1 · P2 · confidence medium · Requirements: "rules complete" rests on a 3-month replay**
- Evidence: `responses.md` E1 replayed 71 requests from Aug–Oct. Even that sample exposed 5 of 38 employees with an undocumented hand correction. v2 lists carry-over expiring on 31 March, the 24 and 31 December half days and special leave as rules, but none of them occurs in Aug–Oct. Go-live is about the end of month 3 (roughly Feb–Mar 2027), just before the first carry-over expiry in production.
- Impact: Further hand corrections in Excel may be undiscovered, and carry-over and year-end behaviour are untested. A wrong balance in the first live March would hit the credibility problem the tool is meant to fix.
- Action: Make a full-year replay the first task in month 1, before building on the rules. Use all of 2026 including Jan–Mar carry-over expiry and December. Keep the results as the test suite.
- Validate: Replay all roughly 300 requests of 2026. Pass: every balance of all employees matches, or each difference is explained by a written rule. Cost: 1–2 days with HR.

**N2 · P2 · confidence medium · Data model: opening balances and carry-over have no place**
- Evidence: v2 "Data model": "There is no stored entitlement or balance. Both are calculated from `contract_period` and the approved requests." Month 2 plans an "import of opening balances from Excel". No table or field in the model holds an opening balance. The consumption order of carried-over days versus current-year days is also unstated.
- Impact: Either the import is a hack (synthetic requests) or the model changes in month 2, after the balance code is built. Carry-over expiry on 31 March cannot be computed without a defined order.
- Action: Decide in month 1. Import the full 2026 requests as history and derive everything, or add an adjustment entry type. Also write down the rule that carried-over days are used first.

**N3 · P2 · confidence medium · Security: role visibility is undefined**
- Evidence: v2 "Login and roles" defines roles and approvals, but not who may see whose requests and balances. "Open points": who may see a colleague's leave type in the calendar.
- Impact: This is low sensitivity now. Leaving it implicit risks a team lead seeing other teams' data or an employee seeing colleagues' balances.
- Action: Write a few lines on visibility per role and settle the calendar point before the calendar work in month 2.

**N4 · P2 · confidence medium · Failure and recovery: cancellation after approval and after payroll export**
- Evidence: `leave_request` has `status` and `decided at`, but no cancellation, amendment or correction flow. The payroll CSV is monthly (v2 "Payroll export").
- Impact: A request cancelled or changed after approval, or after export, leaves payroll and balances out of step with no defined correction.
- Action: Define the statuses and what the next export does with a correction.

**P3**
- The Entra app secret or certificate expires, and login then silently stops. Add a calendar reminder owned by Tim.
- HR-level security updates do not cover application dependencies. State who patches the framework and libraries, and how often.
- Confirm that sending emails from the Microsoft 365 mailbox uses a supported authentication method. E2 covered email, but not production credentials.

**Open questions**
- Owner: does Carla accept build over buy on cost? The trial quote of 4–6 € per user a month comes to about 2,200–3,200 € a year for 45 users. Against that stand 2.5 person-months plus Tim's ongoing ownership. The manual corrections affected about 5 of 38 employees. A Microsoft 365-native option was not tried.
- Who approves HR staff's own requests, and who approves special leave?
- Are all employees under one federal state's public holidays?
- What happens to data of departed employees (retention, deactivation of the Entra login)?
