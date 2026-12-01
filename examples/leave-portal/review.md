<!-- Unchanged output of the skill. Reviewed document: architecture.md in this folder. Depth standard. Reviewer: Claude Sonnet 5.5 subagent with fresh context; the brief is in examples/README.md. -->

**Verdict: REDESIGN REQUIRED**

The need (replace an Excel and email leave process for about 45 users and about 300 requests a year) is real but small. The proposed solution is built for a problem about 100x larger, and the team has never run any of the infrastructure. Do not start implementation as designed. Revise it first: a single deployable application on managed hosting, a 4-month plan built on that, and HR's leave rules settled before design is finalised.

**Findings**

**F1 · P0 · confidence high · Feasibility/operations: platform far exceeds need and team capability**
- Evidence: Requirements: "About 45 users today, maybe 60 in three years. Roughly 300 requests per year." Architecture: 6 services, each with its own PostgreSQL, Kafka, a GraphQL gateway, a self-run 3-node Kubernetes cluster, Argo CD, Prometheus/Grafana/Loki. Team: "None of us has run Kubernetes or Kafka in production yet", working 50 % of their time alongside IT support.
- Impact: Roughly 300 requests a year is about 1 per working day, so load, scaling and independent deployment are irrelevant. The cost is 3 people at half time (about 1.5 FTE) spending much of the 4 months, and then the ongoing run, on cluster, Kafka and CI/CD. They then operate 6 databases, a broker and a cluster after go-live, with updates only "once per quarter", so security patches lag. A leave tool for HR and payroll becomes a single point of failure operated by people learning on the job.
- Action: Build one deployable application (monolith) with one PostgreSQL database, on managed hosting (PaaS or a single VM or container). Keep module boundaries in code if a later split is wanted.

**F2 · P0 · confidence high · Requirements: the stated justifications do not apply**
- Evidence: "Why microservices: services can be scaled and deployed independently, teams can work in parallel, and a failure in one service does not take down the whole system." The team is 3 people at 50 %. The failure claim also fails in the design itself: leave requests need `auth-service` (JWTs), the gateway, Kafka and `notification-service` to all work end to end.
- Impact: The design carries the cost of distribution (eventual consistency, event schemas, distributed debugging) without the benefits. A request-to-approval flow spread over `leave-service`, `approval-service` and `user-service` through Kafka events has consistency risks, such as an approval racing a balance update, with no stated handling. "Learn Kubernetes and Kafka" and "might offer as SaaS later" are goals in their own right. They are not requirements of this need, and the SaaS idea has no evidence behind it (no market, no multi-tenancy design).
- Action: Decide explicitly whether the goal is a working leave tool or learning and a possible product. If learning matters, do it in a sandbox, not on the system HR runs payroll from.

**F3 · P1 · confidence high · Requirements: the core domain rules are undefined but sit in the critical path**
- Evidence: "Rules for remaining days (part-time, carry-over to next year, special leave) still need to be clarified with HR. We will add them to `leave-service` once they are known." Yet "remaining days" is a stated requirement, and the Excel errors in "wrong remaining days" are the first problem named.
- Impact: Balance logic is the main source of the current errors and the data model depends on it (accrual, part-time fractions, carry-over, per-type balances). Deferring it means schema and service boundaries, in particular `leave-service` against `approval-service` and `user-service`, may need rework, and HR cannot sign off a tool whose arithmetic is unknown.
- Action: Get written rules from HR (with worked examples from the current Excel) before final design. Make them test cases.

**F4 · P1 · confidence medium · Timeline: the 4-month plan is not credible as scheduled**
- Evidence: Month 1 is "cluster, Kafka, CI/CD, auth-service" by a team with no production Kubernetes or Kafka experience; business logic starts in month 2, and `approval-service`, notification and frontend are all in month 3. No time for HR rules, data migration from Excel, user acceptance testing or a parallel run.
- Impact: Infrastructure learning will probably consume month 1 and overrun, compressing the actual product. The likely result is a late go-live or a go-live with weak tests. At 1.5 FTE x 4 months (about 6 person-months, less after support interruptions), 6 services plus platform is too much. A single application would plausibly fit.
- Validate: Re-estimate after F1 and F3 are resolved. If the single-application plan needs more than about 2-3 person-months, check the scope.

**F5 · P1 · confidence medium · Security/privacy: leave data and auth are spread across services with no stated model**
- Evidence: Microsoft 365 login, "`auth-service` ... issues JWTs" (a custom token issuer on top of Microsoft's own), a self-hosted cluster. No statement on authorisation (who can see whose leave; special leave may reveal health or family reasons), data retention, token lifetime or revocation, secrets handling, backups, or GDPR basis for storing special-leave reasons.
- Impact: A homemade JWT issuer plus a self-run cluster maintained quarterly, operated by people new to it, increases the chance of an auth or exposure bug on personal data. The 45-person company is a likely target for a staff-data leak only through misconfiguration, not scale.
- Action: Use Microsoft Entra ID (OIDC) directly in the application, store only a session. Define roles (employee, team lead, HR) and who can see special-leave type or reason. Decide backup and restore.
- Validate: Ask for a one-page data-access matrix and backup/restore test before go-live.

**P2/P3**
- P2: No backup, restore or disaster-recovery statement for the database holding payroll-relevant data.
- P2: No data migration plan from the Excel file (opening balances), and no parallel-run period against HR's monthly reconciliation.
- P2: Edge cases are unspecified: team lead on leave or absent (who approves?), a team lead approving their own leave, cancellation or amendment after approval, public holidays and half days.
- P2: The payroll export is a single monthly CSV, but the format is not defined and payroll was not listed as a stakeholder.
- P3: Approval is by team lead only; confirm there is no HR or second-level approval for special leave.

**Experiments**
- Hypothesis: HR's rules can be written down completely in about 1-2 workshops. Method: workshop with HR, replay 3 months of existing Excel requests through the written rules. Pass: every historical balance reproduced. Cost: 1-2 days.
- Hypothesis: a single application covers all requirements in about 2-3 person-months. Method: a 2-3 day spike of the request, approve, email and balance flow on managed hosting, with Entra ID login. Pass: end-to-end flow working and the team is comfortable operating it. Cost: about 3 person-days.

**Alternatives**
- Buy or use an existing product. At 45 users, off-the-shelf leave tools (for example Personio, Factorial, or the leave features already in the Microsoft 365 ecosystem, such as Teams Shifts or a SharePoint/Power Apps list with Power Automate approvals) probably cover every requirement (request, approve, balance, calendar, export) for a modest per-user fee. I cannot verify current products and prices from the artifacts, so this is general knowledge. It beats the current design on cost, time to value and risk, and should be evaluated before any build. The artifacts do not say it was considered.
- Build a small monolith (for example one web app, one PostgreSQL, Entra ID login, SMTP) on managed hosting. About 1 database, 1 deployment, no cluster. Same functionality, a fraction of the operational load.

**Keep**
- Using the existing Microsoft 365 single sign-on: avoids a second set of credentials for 45 people.
- Keeping HR's payroll step as a monthly CSV export: simple and matches what exists today.
- Scoping the requirements to request, approve, calendar and export: this is small and well-bounded, and enough to replace the Excel file.
- Treating the HR rules as an open point rather than guessing (the fault is in the timing, not in admitting the gap).

**Open questions**
- Is the goal a leave tool or a learning and SaaS platform? The answer decides everything above. Who owns that decision?
- Was buying an existing product evaluated, and what was the cost comparison?
- Who owns the system after go-live if one of the three leaves, and what is the support expectation (hours, outages, who is called)?
- What does HR need as the payroll CSV format, and who at payroll has confirmed it?
- Is special-leave reason data stored, and under what legal basis and retention?
