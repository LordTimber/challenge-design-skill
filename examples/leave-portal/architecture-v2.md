# Leave Portal: architecture v2

Team: Jonas, Mia, Tim (internal IT) · Owner: Carla (managing director) · Status: for approval ·
Last update: 2026-11-28 · Replaces `architecture.md`

## Goal

Replace the shared Excel file and the email approvals for leave requests in our 45-person
company. Nothing else: no product for other companies, no platform.

## Requirements

Unchanged from v1:

- Employees request leave (vacation, overtime compensation, special leave) and see their
  remaining days.
- Team leads approve or reject; the employee is notified by email.
- A team calendar shows who is away.
- HR exports approved leave to payroll once a month (CSV).
- Login with our existing Microsoft 365 accounts (single sign-on).
- About 45 users today, maybe 60 in three years. Roughly 300 requests per year.

## Architecture

One web application (server-rendered pages, one codebase, one deployment) with one PostgreSQL
database, both on managed hosting in the EU. The hosting provider runs the database, takes a
daily backup (kept 30 days) and applies security updates. Email goes through our Microsoft 365
mailbox.

Modules inside the application: employees and teams, leave requests, balances, approvals,
calendar, payroll export. They are folders in one codebase, not services.

## Login and roles

- Login with Microsoft Entra ID (OIDC). The application keeps a session; it issues no tokens of
  its own.
- Roles: employee, team lead, HR. Team leads are maintained in the application by HR, because
  the manager field in Entra ID is empty for 31 of 45 accounts.
- A team lead's own requests go to their own team lead; Carla's go to HR.
- If a team lead is away for more than three working days, HR can approve in their place.

## Leave rules

Written down with HR on 2026-11-24 and 2026-11-26 and tested against the Excel file (see
`responses.md`, E1):

- Entitlement: 30 days per year for 5 working days per week, pro rata for fewer days. It is
  calculated per month from the working days per week in that month; the yearly sum is rounded
  up to half days.
- Carry-over: remaining vacation days move to the next year and expire on 31 March.
- Overtime compensation has its own balance in hours, entered by HR once a month.
- Special leave (wedding, birth, bereavement, moving house) has fixed day counts and no balance.
  The application stores the type "special leave" and the days, not the reason.
- Public holidays of our federal state and half days (24 and 31 December) do not count as leave
  days.

## Data model

- `employee` (name, employee number, team, role)
- `contract_period` (employee, valid from, working days per week)
- `leave_request` (employee, type, from, to, days, status, decided by, decided at)
- `overtime_entry` (employee, month, hours)

There is no stored entitlement or balance. Both are calculated from `contract_period` and the
approved requests. The 71 requests from August to October 2026 are the first automated tests.

## Payroll export

CSV once a month, in the format the payroll office sent on 2026-11-26: employee number, leave
type, from, to, days.

## Timeline

- Jonas, Mia and Tim work on the portal about 50 % of their time. Estimate: 2.5 person-months,
  based on the 3-day spike (see `responses.md`, E2).
- Month 1: data model, leave rules with tests, requests and approvals
- Month 2: calendar, payroll export, emails, import of opening balances from Excel
- Month 3: two weeks of running alongside the Excel file with HR comparing both, fixes, go-live

## Operations

Tim owns the application after go-live; Mia is the deputy. Support during office hours. A
restore from the backup is tested once before go-live.

## Open points

- Who may see the leave type of a colleague in the team calendar (today the calendar shows
  "away" and the type to the whole team).
