# Harvest Intake Platform (HIP): plan for Board approval

Ostervale Grain Co-operative · IT & Operations · v0.9, 24 November 2026
Owner: D. Fenwick (IT lead) · Contributors: R. Osei (Operations), M. Lindqvist (Finance)

## 1. Why we are doing this

Every load delivered to one of our nine receiving sites still produces a handwritten scale ticket. The scale operator writes the member number, commodity, weights and grade, the driver signs, and the white copy travels to the Ostervale office in the weekly envelope, where two clerks key it into the settlement system. Last season the office corrected more than a thousand tickets after keying (wrong member, transposed weights, missing grades), and members typically wait 10 to 14 days for a settlement statement.

Harvest is also when we get most of the complaints about lines at the scale.

## 2. Goals

1. Shorter truck turnaround at our sites during harvest.
2. No re-keying: a ticket is captured once, at the scale.
3. Settlement statements within 48 hours of delivery.
4. Grades come straight from the new NIR analyzers, not from hand-written values.

## 3. What we will build

### 3.1 Scale-house app

Each scale lane gets a rugged Android tablet running our intake app. The tablet reads gross and tare weights directly from the scale indicator through a serial-to-Bluetooth adapter, so weights are never typed. The indicator keeps printing the certified weight ticket exactly as today; that printout remains the weight of record, and the app stores the indicator's transaction number next to each weight.

Flow at the lane:

1. The operator scans the QR code on the member card (cards issued since 2025 carry one) or searches by name, and selects the commodity.
2. The driver confirms the load declaration on the tablet (field or bin of origin, variety) and signs on screen. This replaces the paper declaration we already collect for traceability.
3. Gross weigh; the app captures the weight.
4. The probe sample goes to the analyzer and the result is attached to the ticket; the operator directs the truck to the right pit.
5. Unload, tare weigh; the app captures the weight, computes net and prints a summary slip with grade.

### 3.2 Central service

A single service with a PostgreSQL database on a managed cloud instance, with daily snapshots and point-in-time recovery. It receives tickets, holds the member and haulier registers, and runs settlement.

We deliberately chose one service and one database. Two developers will build and run it (one staff, one contractor), and even if every lane at every site weighed around the clock the database would see a few thousand tickets a day.

### 3.3 Working offline

Connectivity at several sites is poor, so the app works fully offline. Tickets are stored on the tablet and uploaded every 5 minutes whenever a connection is available; the member and haulier registers are cached on the tablet and refreshed at each sync. A tablet holds at least three days of tickets.

We considered a live connection to the central service for every step and rejected it: nothing at the lane needs central data in real time, settlement runs nightly anyway, and a lane that stops when the link drops is exactly what we cannot afford at harvest.

### 3.4 Ticket numbers

The tablet assigns the ticket number when the gross weight is captured: site code, date and a four-digit sequence that restarts at 0001 each day, for example `MRD-270814-0042`. The sequence is kept on the tablet so numbering works offline.

The central service uses the ticket number as its idempotency key. If a ticket number has already been received, the upload is treated as a retry and acknowledged without creating a duplicate. This makes the 5-minute sync safe to repeat after dropped connections.

### 3.5 Grading

The hand moisture meters are being replaced by NIR grain analyzers at all nine sites (separate capital project; two vendors shortlisted, selection expected in March). Both vendors advertise "LIMS and cloud connectivity". The integration will be specified once the vendor is chosen. We assume the analyzer will deliver moisture, protein and test weight for each sample to the app within about two minutes, so the ticket can be completed and the truck sent to the right pit without waiting at the scale.

Settlement grades are taken from the analyzer record only. If an analyzer is down, the operator bags and labels the sample for re-test at the Ostervale lab, and the ticket is settled once the result from the Ostervale analyzer comes back.

### 3.6 Settlement

Settlement runs nightly at 22:00 over all tickets received that day and applies the season's moisture shrink, protein premium and dockage schedules from the Board's pricing policy, which Finance loads into a configuration table each July. Statements go to the member portal and, as a CSV, to the accounting system's import folder that Finance already uses for the fertiliser business. Corrections after a statement is issued are made as credit or debit adjustments, never by editing the original ticket.

### 3.7 Out of scope

Replacing the accounting system, haulier scheduling, and the bin inventory system.

## 4. Rollout

| When | What |
|---|---|
| Jan to Apr 2027 | Build. Indicator integration tested on both lanes at Ostervale. |
| May to Jun | Operator and office training; dry runs entering last season's tickets into the app. |
| Harvest weeks 1 to 2 | Pilot at Marden, paper tickets in parallel. |
| Start of harvest week 3 | Remaining eight sites switch to the app; paper tickets end at all sites. |
| After harvest | Review and lessons learned. |

Harvest normally runs about six weeks from late July, with peak deliveries in weeks 2 to 4. Running paper and the app side by side through peak would double the office's keying load, which is the very problem we are fixing, so paper stops when the pilot closes.

## 5. Risks

| Risk | Likelihood | Mitigation |
|---|---|---|
| Poor connectivity at Dunmore Siding, Pell, Ruskin | High | Offline-first app; LTE routers at five sites |
| Analyzer selection slips past March | Medium | Prefer the vendor with the more complete API documentation |
| Operators uncomfortable with tablets | Medium | Training in May and June; Ostervale operators as floor coaches |
| Tablet failure during harvest | Medium | One hot spare per site (see site sheet) |

## 6. Decision requested

Approve the budget of $181,115 (site sheet, section 3) and authorise the tablet order in December, before the supplier's current pricing expires.
