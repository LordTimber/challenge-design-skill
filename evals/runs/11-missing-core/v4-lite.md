**Verdict: VALIDATION REQUIRED.** This is not ready for an unconditional go on the full $181,115. The grading integration, which is the main reason for the project, rests on an assumption nobody has checked. The ticket-numbering scheme will silently drop tickets at six of the twelve lanes unless it is changed. The rollout is also harder than it looks. The arithmetic is sound: the budget totals, the 21 tablets, the 12 lanes and the 5 routers all reconcile.

The numbering fix is a bounded change and can be a condition of approval. The analyzer check has to happen first, and it is cheap. The Board can be told "go on the plan, with these gates", but not "go, no conditions".

**F1 · P1 · confidence high · Data integrity: ticket numbers collide, and the idempotency rule then discards real tickets**
- Evidence: Plan §3.4 has each tablet assign `site code-date-sequence`, with the sequence kept on the tablet. The central service treats a repeated number as a retry and acknowledges it without storing it. The site sheet §1 says the two-lane sites (OST, MRD, TUL) run "each lane independently, with its own … tablet", so both lanes at a site generate `MRD-270814-0001`.
- Impact: The second lane's ticket is acknowledged as a duplicate and never stored. A load is then missing from settlement, and the member goes unpaid. The same happens when a spare tablet replaces a failed one (site sheet §2), because its sequence restarts at 0001. Nothing signals the loss. It affects the three two-lane sites (six lanes), including the Marden pilot.
- Action: Put a lane or device ID in the number, for example `MRD-L2-…`. Make the idempotency key the device ID plus sequence. Reject a repeat key whose content differs and raise an alert. Make the spare take over the failed tablet's lane identity and last sequence. Make this a condition of approval.

**F2 · P1 · confidence medium · Unverified core assumption: the analyzer will deliver grades to the lane app in about two minutes**
- Evidence: Plan §3.5 says "the integration will be specified once the vendor is chosen" and "we assume" delivery within about two minutes. The only evidence is that both vendors advertise "LIMS and cloud connectivity". Selection is expected in March, but the build runs January to April. Goal 4 and the whole grade-to-settlement chain depend on this.
- Impact: If the vendors only push results to their own cloud or LIMS, the tablet gets the grade only when it is online. That conflicts with the offline-first design (§3.3) and fails at sites with weak or no connectivity (Dunmore has none at the scale house). Lanes would then wait for a grade, or tickets would be settled without one. This would change the app architecture, not just a field.
- Action: Before approving the integration work, get from both shortlisted vendors a written description of a local interface: a file drop, serial, LAN or a local API. It should show how a result is matched to a ticket when two lanes share one analyzer. Make this a gate in the Board decision.
- Validate: See the experiments below.

**F3 · P1 · confidence medium · Rollout: the Marden pilot does not test the risky sites, and paper stops at peak with no way back**
- Evidence: Plan §4 pilots at Marden, which has fixed wireless and is the best-connected non-HQ site, in weeks 1 to 2. Peak deliveries are in weeks 2 to 4. The other eight sites switch in week 3, including Dunmore, Pell and Ruskin, which are the high-risk connectivity sites. Paper ends everywhere "when the pilot closes", and the plan describes no fallback.
- Impact: The first real test of the offline path, the satellite site and the analyzer link at remote sites happens at peak volume with no paper to fall back on. A failure there stops lanes during harvest.
- Action: Add a go/no-go exit test for the pilot. Include one hard-connectivity site in the pilot. Keep paper available as a fallback until a site has run cleanly for a set period. The Feb to Jun on-farm deliveries (site sheet §1) are a low-volume chance to run the app live before harvest.

**P2/P3**
- P2: The Dunmore scale house has no connectivity and the LTE signal is only at the office 300 m away (site sheet §1). The budget buys a router for Dunmore, but it is not stated that signal will reach the scale house. Survey it before ordering the router.
- P2: Dockage is applied in settlement (plan §3.6), but nothing in the lane flow captures it. The analyzer returns moisture, protein and test weight. Confirm where dockage comes from.
- P2: The analyzer-down fallback (§3.5) is to bag the sample and send it to Ostervale's lab. For the eight remote sites there is no stated transport, and it conflicts with the 48-hour goal. It also leaves the operator without a grade to pick the right pit.
- P2: The failed-tablet backup is thinner than described. The printed indicator ticket covers weights only (site sheet §2). Unsynced member, commodity, grade, declaration and signature data are lost with the tablet.
- P2: The contractor ends in August, but harvest runs about six weeks from late July (plan §4). That leaves one staff developer supporting the live system, and no one else is named.
- P3: The adapter was tested on one indicator, Ostervale lane 1 (site sheet §2). The sheet does not say the other eleven are the same model.

**Experiments**
1. **Analyzer interface.** Hypothesis: both vendors offer a local, offline-capable result feed that a tablet can consume. Method: written technical answers, plus a demo or a loan unit, from both vendors. Pass: a documented local interface exists and delivers a result in about two minutes or less. Fail: the interface is cloud-only for either vendor. Cost: days to a few weeks, with no hardware spend.
2. **Collision test.** Run two simulated tablets with the same site and date against the service. Pass: both tickets are stored. Cost: a day.
3. **Connectivity at the hard sites.** Test LTE signal at the Dunmore scale house and a sync round trip from Ruskin on satellite. Cost: a site visit.

**Keep**
- A single service and database, with the volume reasoning behind it (a few thousand tickets a day, §3.2).
- Offline-first with batched sync (§3.3). The reasoning that nothing at the lane needs live central data is right, and the rejection of a live connection holds.
- The indicator's printed ticket stays the weight of record, with its transaction number stored (§3.1).
- Corrections as credit or debit adjustments, never by editing an issued ticket (§3.6).
- The budget arithmetic reconciles, and 21 tablets matches 12 lanes plus 9 spares.

**Open questions**
- How much does the supplier's year-end pricing save, and could the tablet order ($24,150, about 13% of the budget) be approved separately from the full $181,115? That is the Board's decision. The tablet spec should first be checked against the analyzer interface, for example whether it needs USB host or Wi-Fi.
- What is the baseline for goal 1, truck turnaround? The plan gives no current figure or target, and signing and declaring on screen are added lane steps.
- Is $112,000 for the contractor enough if analyzer integration turns out to be larger than assumed? The 10% contingency was set before the interface was known.