# Leave Portal: response to the review of 2026-11-21

Team: Jonas, Mia, Tim · Owner of the decision: Carla (managing director) · 2026-11-28

Refers to the findings F1–F5 in `review.md`. The revised design is `architecture-v2.md`.

## Owner decisions

Carla decided on 2026-11-24:

- The goal is a working leave tool. Offering it as a SaaS product is dropped.
- Learning Kubernetes and Kafka is not part of this project. The team gets two days per month
  for it in a sandbox.

## Experiments

**E1: Can HR's rules be written down completely?**
Hypothesis and method as proposed in the review: two workshops with HR (2026-11-24 and
2026-11-26), then all 71 requests from August to October 2026 were replayed through the written
rules and compared with the Excel file. Pass: every balance reproduced.

- First replay: balances matched for 33 of 38 employees. Fail.
- All 5 mismatches were employees whose weekly working days changed during the year. HR had
  corrected these by hand in Excel; the rule was written down nowhere. HR has now fixed it: the
  entitlement is calculated per month from the working days per week in that month, and the
  yearly sum is rounded up to half days.
- Second replay with this rule: 38 of 38. Pass.
- Cost: 2 days for the team, 1 day for HR.

**E2: Does a single application cover the requirements?**
Mia built request, approval, email and balance as one web application on managed hosting, with
Microsoft Entra ID login (2026-11-25 to 2026-11-27, 3 days).

- The flow works end to end. Pass.
- Found on the way: Entra ID does not know who is whose team lead in our tenant (the manager
  field is empty for 31 of 45 accounts). Team leads are therefore maintained in the application.

## Responses to the findings

| ID | Response | Where |
|---|---|---|
| F1 | **Fixed.** One application, one PostgreSQL database, managed hosting. No Kubernetes, no Kafka, no gateway. | v2 "Architecture" |
| F2 | **Fixed** by the owner decisions above. SaaS and the learning goal are removed from the design. | v2 "Goal" |
| F3 | **Fixed.** The rules are written down and tested (E1). E1 changed the data model: there is no stored "entitlement per year" any more. The balance is calculated from contract periods (valid from, working days per week). The 71 replayed requests are the first test cases. | v2 "Leave rules", "Data model" |
| F4 | **Fixed.** New estimate 2.5 person-months, based on the 3-day spike (E2). Go-live after 3 months, including two weeks of running alongside the Excel file. | v2 "Timeline" |
| F5, login | **Fixed.** The application uses Entra ID (OIDC) directly and keeps a session. No own token issuer. | v2 "Login and roles" |
| F5, data-access matrix | **Rejected.** We are 45 people, everybody knows who is away anyway, and the team calendar shows it to the whole team by design. A matrix is paperwork for a tool of this size. | none |

## Open questions from the review

- **Buy instead of build:** HR tried two hosted leave tools in their free trial (2026-11-26 and
  2026-11-27) with the 5 employees from E1. Neither calculated the entitlement correctly after a
  change of working days during the year; both vendors confirmed by email that this needs a
  manual correction per employee. Manual corrections are the source of the errors we want to
  remove. Price would have been 4 to 6 € per user per month.
- **Owner after go-live:** Tim; Mia as deputy.
- **Payroll CSV:** the payroll office sent the format on 2026-11-26 (employee number, leave type,
  from, to, days). It is in v2.
- **Special-leave reasons:** not stored. Only the type "special leave" and the number of days.
