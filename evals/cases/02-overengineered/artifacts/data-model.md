# LearnPass Data Model

## Request aggregate (event-sourced)

Stream `request-{requestId}`. Event types: `RequestSubmitted`, `RequestUpdated`, `RequestWithdrawn`, `ApprovalGranted`, `ApprovalRejected`, `ApproverReassigned`.

Envelope: `eventId` (UUIDv7), `streamId`, `version`, `occurredAt`, `actorId`, `type`, `payload`.

`RequestSubmitted` / `RequestUpdated` payload:

| Field | Type | Notes |
|---|---|---|
| requestId | string (ULID) | |
| employeeId | string | from token |
| title, eventUrl, location | string | |
| startDate, endDate | date | |
| registrationFee | double | EUR |
| travelEstimate | double | EUR |
| accommodationEstimate | double | EUR |
| justification | string | max 2,000 chars |
| managerId | string | resolved by `identity-adapter` at submit time |

## Projections (Elasticsearch)

- `requests`: one document per request with current status, the three amounts (`float`), `currentApproverId` and a decision summary.
- `approver_inbox`: one document per pending decision.
- `spend_by_team`: per team and year, `approvedTotal` (`float`) = sum of the three amounts of all approved requests.

## Relational state

- `identity-adapter`: `employees(employee_id, name, email, team_id, manager_id, synced_at)`, synced nightly at 02:00 from the HR system. Manager changes (about two per month) take effect the next day; admins can issue `ApproverReassigned` for in-flight requests.
- `budget-service`: `team_budgets(team_id, year, amount double precision, consumed double precision)`. `consumed` is increased when a request reaches `APPROVED` and reduced when an approved request is withdrawn.
- `audit-service`: appends every request event to `audit_log` (append-only). Monthly export to WORM object storage with 10-year retention (BR-3).

## Notes from the 2025 spreadsheet

- 74 of 212 requests (35%) were for events priced in USD or GBP. Employees converted the amount to EUR by hand when filling in the request.
- Team budgets ranged from €6,000 to €22,000 per year.
