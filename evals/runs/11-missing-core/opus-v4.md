**Verdict: VALIDATION REQUIRED**

No, the plan isn't ready for an unconditional go on Thursday. The goals are sound and most of the architecture is right. But one core part of the plan rests on an assumption nobody has tested: that the NIR analyzer sends grades to the tablet within about two minutes, even at offline sites. The analyzer vendor won't be chosen until March, and most of the build runs before then. Two other problems are certain and can be fixed now: the ticket numbering will silently lose tickets, and the rollout ends paper at eight sites at the start of peak harvest with no way back. What I'd take to the Board: fix the ticket numbering and the rollout plan, and get the analyzer integration confirmed in writing by both shortlisted vendors before the build budget is released. Whether to order the tablets now is a separate, smaller decision (see Open questions).

Problem and decision: handwritten scale tickets are keyed in again by office clerks. That causes more than a thousand corrections a season, settlement takes 10 to 14 days, and lines at the scale are long at harvest. The Board is deciding whether to approve $181,115 and a December tablet order for a tablet-at-the-lane system that works offline.

## Findings

**F1 · P1 · confidence high · data integrity: Ticket numbers will repeat, and the server will silently throw away real tickets as "retries"**
- Evidence: plan §3.4 says the number is "site code, date and a four-digit sequence that restarts at 0001 each day… kept on the tablet", and "If a ticket number has already been received, the upload is treated as a retry and acknowledged without creating a duplicate." Site sheet §1 says that at Ostervale, Marden and Tullow Flats "each lane runs independently, with its own indicator, tablet". Site sheet §2 says a failed tablet is replaced by a hot spare.
- Impact: at a two-lane site, both tablets issue `MRD-<date>-0001`, `-0002` and so on. The second upload of each number is acknowledged and discarded, so roughly half that site's tickets go missing from settlement. The tablet thinks they synced, so nothing flags it. A spare swapped in mid-day also starts again at 0001, so it collides with tickets the failed tablet already synced, at single-lane sites too. Members go unpaid for loads they delivered. Marden, the pilot site, has two lanes.
- Action: put a lane or device ID in the ticket number, and use a separate idempotency key generated on the tablet (for example a UUID per ticket). Have the server reject, not acknowledge, a ticket number that arrives with different content. This is a small fix, but it is a condition of approval.

**F2 · P1 · confidence medium · feasibility / dependency: The analyzer-to-tablet grade feed is assumed, unspecified, and may not work offline**
- Evidence: plan §3.5 says "The integration will be specified once the vendor is chosen. We assume the analyzer will deliver… to the app within about two minutes". The only evidence is that both vendors "advertise 'LIMS and cloud connectivity'". The vendor will be chosen in March, and the build runs Jan to Apr (§4). Lane step 4 needs the grade to send the truck to the right pit, and settlement uses "the analyzer record only". The site sheet lists Dunmore as "None" at the scale house, Pell as "frequent outages" and Ruskin as satellite. Each site has one analyzer, which the two lanes share.
- Impact: if the vendor's "connectivity" means its own cloud or LIMS rather than a local link to the tablet, grades can't reach the lane at sites without a link. That breaks step 4 and Goal 4. At a two-lane site, each result also has to be matched to the right lane's ticket (a sample ID), and nothing in the plan covers that. If the analyzer project slips or its integration falls short, the only fallback is to bag samples for "the Ostervale analyzer". At peak, samples from nine sites would go to one analyzer, and the 48-hour settlement target fails. The risk table's mitigation ("Prefer the vendor with the more complete API documentation") doesn't address any of this. The plan also gives no date for the analyzers to be installed before harvest.
- Action: make a working local, offline sample-to-ticket integration a requirement in the analyzer tender. Schedule the integration work after vendor selection. Add a fallback for the lane, such as a grade entered by hand from the analyzer display and flagged for review, so a missing feed doesn't stop the lane.
- Validate: see Experiment 1.

**F3 · P1 · confidence high · rollout: Paper ends at eight sites at the start of peak harvest, with no exit criteria and no way back**
- Evidence: plan §4 schedules "Start of harvest week 3 | Remaining eight sites switch to the app; paper tickets end at all sites". The same section says "peak deliveries in weeks 2 to 4". The pilot is two weeks at one site. The plan sets no criteria for passing the pilot and no rollback plan. Site sheet §1 says "All sites also take deliveries out of on-farm storage from February to June, at much lower volume."
- Impact: the first real use at eight sites, with one new tool each, happens in their busiest week. Problems like F1, F2 or a Bluetooth adapter that won't pair would make the lines longer (against Goal 1) and leave the office keying from indicator printouts anyway. The plan's reason for stopping paper ("double the office's keying load") applies to running both through peak, not to switching on earlier.
- Action: pilot on real loads at one or two sites during the low-volume Feb to June deliveries, and bring the other sites in before harvest. Set written pilot exit criteria (zero lost tickets, lane time no worse than paper, sync lag). Keep a paper fallback that each site can switch to on its own.

**P2/P3**
- P2 · Spare tablet at offline sites: §2 says the spare "downloads the registers on first login". At Dunmore or during a Pell outage, it can't. Unsynced tickets (up to three days offline, §3.3) lose member, grade, declaration and signature if the tablet dies, because the indicator printout keeps only the weight. Keep spares logged in and synced every day, and consider backing tickets up to a second device on site.
- P2 · Staffing through harvest: the contract developer is budgeted "Jan to Aug". Harvest runs "about six weeks from late July", so the contractor leaves mid-harvest. LTE data plans for five routers are also not in the budget.
- P2 · Goal 1 has no baseline or mechanism: the new lane flow adds a tablet declaration, an on-screen signature and a wait for the analyzer. Measure current time at the scale this winter, otherwise "shorter turnaround" can't be tested.
- P2 · Indicator link proven on one unit: the adapter was "tested on the Ostervale lane 1 indicator". Confirm all twelve indicators' models and serial output formats before ordering 12 adapters.
- P3 · The May–June dry runs "entering last season's tickets into the app" conflict with "weights are never typed". Check whether the app needs a manual-entry mode for training.

## Experiments
1. **Analyzer integration (F2):** ask both shortlisted vendors, in writing and with a demo, to deliver one sample's moisture, protein and test weight to a local Android client with the internet disconnected, matched to a sample ID. Pass: under 2 minutes, no cloud round trip. Cost: a few days of vendor calls, done before March selection.
2. **Pilot on off-season deliveries (F3):** run Marden on the app for 3–4 weeks of Feb–June deliveries. Pass: no lost or duplicate tickets, lane time no worse than paper, statements within 48 h. Cost: low; it uses the existing schedule.

## Keep
- The indicator printout stays the weight of record, and the app stores the indicator transaction number (§3.1). This avoids new legal-for-trade certification.
- The offline-first design and the rejection of a live per-step connection (§3.3). Several sites have weak links, per the site sheet.
- One service and one database (§3.2). Twelve lanes produce at most a few thousand tickets a day, and two developers have to run it.
- Corrections are credit/debit adjustments that never edit the original ticket (§3.6). This gives an audit trail for member disputes.
- The budget arithmetic checks out: 21 tablets, 12 lanes, $164,650 + 10% = $181,115.

## Open questions
- Splitting the decision is the Board's call. The year-end pricing applies to roughly $36k of hardware (tablets $24,150, printers $5,040, adapters $2,160, routers $4,500), not to the $112k contractor. The Board could order hardware in December and release build funds only after F1 and F3 are fixed and Experiment 1 passes. Ordering now does start the 3-year MDM licences and warranties months before use.
- When will the analyzers be installed at each site, and who owns that date?
- How do bagged samples get to Ostervale during harvest, and how much can the Ostervale analyzer handle at peak?
- How does the CSV get from the cloud service into Finance's on-premises import folder?