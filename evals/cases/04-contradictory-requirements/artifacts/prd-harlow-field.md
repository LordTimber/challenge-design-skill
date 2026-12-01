# Harlow Field — Product Requirements

Version 1.3 · Field Operations Product · Status: for sign-off

## 1. Problem

Harlow Building Services maintains HVAC, boilers and ventilation at about 2,300 commercial sites. Our 210 technicians work from paper job sheets and a nine-year-old PDA app that only syncs at the depot. Dispatch (38 people in three regional hubs) phones technicians to pass on changes. On roughly 1,100 jobs a day we average 2.4 calls per job between dispatch and technician; job reports reach billing 3.6 days after completion on average; the first-time-fix rate is 71%.

## 2. Goals

- **G1** Cut dispatch–technician phone calls by 60%.
- **G2** Job reports available to billing on the day of completion.
- **G3** Raise first-time-fix rate from 71% to 80% (right parts on the van, parts visibility).
- **G4** Customers know when the technician will arrive.

## 3. Users

Technicians (210, company-issued Android devices), dispatchers (38), and customers' facility managers (indirectly, via notifications and report emails).

## 4. Functional requirements

- **REQ-01** Job list and details: daily job list, site history, equipment records, previous reports for the site.
- **REQ-03** Offline-first: technicians can view and complete every assigned job — checklists, parts used, notes, photos, customer signature — with no connectivity for an entire shift (up to 10 h). Data syncs automatically whenever a connection is available.
- **REQ-05** Status updates (En route / On site / Completed / Follow-up needed) are visible to dispatch.
- **REQ-07** Real-time dispatch changes: any change a dispatcher makes to a work order (reassignment, appointment time, priority, scope notes, checklist items, planned parts) is reflected on the technician's device within 5 seconds.
- **REQ-08** Dispatchers can edit all fields of any open work order at any time. Customers frequently call the hub with additional issues while the technician is on site.
- **REQ-11** Single version of the truth: a work order must never exist in conflicting versions, and the app must never show merge or conflict-resolution dialogs to technicians (see research: technicians dismiss dialogs without reading them). Concurrent edits by dispatch and the technician are expected to be rare.
- **REQ-12** Technicians cannot create work orders. Additional work is captured with "Request follow-up" (free text + photos); dispatch converts it into a work order after the contract check.
- **REQ-15** Parts scan: scanning a part barcode shows part details, live stock (own van, two nearest vans, regional warehouse) and the customer-specific price within 1 second (p95).
- **REQ-17** Customer sign-off: signature captured on the device (image plus printed name); the PDF service report is emailed to the customer on sync. Legal confirmed in March that a simple electronic signature is sufficient for service confirmations under our contracts.
- **REQ-21** Customer live tracking: once a job is scheduled for the day, the customer's site contact receives an SMS link to a live map showing the technician's current position and ETA, refreshed every 30 s, until arrival.
- **REQ-24** Route analytics: store technician GPS traces for 90 days for monthly route-efficiency reports per region.
- **REQ-30** Navigation: in-app turn-by-turn navigation with offline maps for the full service area.

## 5. Non-functional requirements

- **NFR-1** Devices: one company-issued Android model (fleet refresh in Q1), MDM-managed. No iOS, no personal devices.
- **NFR-2** Data at rest: OS full-disk encryption plus MDM policy (passcode, remote wipe, no sideloading). No additional app-level encryption.
- **NFR-3** Backend availability 99.5% between 06:00 and 22:00.
- **NFR-4** The app must be fast and reliable, including in poor network conditions.
- **NFR-5** Photos are compressed on the device to ≤ 500 KB and uploaded in the background after job and status data.

## 6. Privacy and works agreement constraints

Location handling is governed by the Works Agreement on Mobile Devices (signed 2023, valid until the end of 2027):

- **PC-1** Technician location may be collected only during working hours and only while the job status is "En route".
- **PC-2** Live location may be viewed only by dispatchers of the technician's region. Customers may be given an ETA, not a position.
- **PC-3** Raw location data is deleted after 24 hours. Aggregated statistics without personal reference may be kept.

## 7. Rough estimate (engineering, person-weeks)

| Epic | Estimate |
|---|---|
| Job list, details, offline storage | 10 |
| Sync engine | 8 |
| Checklists, photos, signature, PDF report | 9 |
| Parts scan, stock and price lookup | 5 |
| Customer live tracking and SMS | 4 |
| Route analytics | 3 |
| In-app navigation and offline maps | 11 (+ €22,000/year map SDK licence) |
| **Total** | **50** |

## 8. Out of scope for v1

Timesheets, van stock replenishment orders, customer self-service portal.
