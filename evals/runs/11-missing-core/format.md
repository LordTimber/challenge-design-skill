**Verdict: VALIDATION REQUIRED**

I can't recommend an unconditional go for Thursday. Two things block it.

- **Analyzer link:** the plan's core grading assumption has no evidence behind it.
- **Ticket numbers:** the numbering scheme silently loses tickets at six of the nine sites.

The budget arithmetic checks out ($164,650 plus 10% gives $181,115, and 12 lanes plus 9 spares gives 21 tablets). Both blockers can be settled before 31 December, so the pricing deadline is not lost. The Board paper should ask for a conditional or staged approval, not a clean go.

**F1 · P1 · confidence high · Data integrity: ticket numbers collide on two-lane sites and after a tablet swap**
- Evidence: Plan 3.4 has each tablet assign `site-date-sequence`, with the sequence kept on that tablet and restarting daily. The site sheet says that at the three two-lane sites (OST, MRD, TUL) each lane has its own tablet. The central service treats a repeated ticket number as a retry and acknowledges it without storing it.
- Impact: Lane A and lane B both produce `MRD-270814-0001`. The second upload is acknowledged and discarded, so a member's load is never settled and nobody is alerted. The same happens when a hot-spare tablet restarts at 0001 on a day the failed tablet already issued numbers. The Marden pilot is a two-lane site and would hit this.
- Action: Put a lane or device ID in the number, and have the server reject a same-key upload whose content differs, then flag it instead of acknowledging it. Also define what happens when a spare takes over mid-day. This is a bounded fix and a condition of approval.

**F2 · P1 · confidence medium · Unverified core assumption: how the analyzer data reaches the tablet**
- Evidence: Plan 3.5 says the integration "will be specified once the vendor is chosen" (March, partway through the Jan–Apr build). It assumes moisture, protein and test weight arrive within about two minutes. The only evidence is that both vendors advertise "LIMS and cloud connectivity". Settlement grades come from the analyzer record only (goal 4). The site sheet says each analyzer is shared by both lanes at two-lane sites.
- Impact: If the analyzers only push results to a vendor cloud or LIMS, the offline-first tablet design cannot get a grade at Dunmore, Pell or Ruskin. The ticket cannot be completed, the truck cannot be routed to a pit, and the 48-hour settlement goal fails. Fixing that would change the architecture, and the analyzer integration is not in the budget. The selection-slip risk is rated only "Medium" and its mitigation is only a preference for better API documentation.
- Action: Before approval, get written integration specs from both shortlisted vendors. They must show how a result reaches a tablet at a site with no connection, and how it is matched to a ticket and to the right lane. Then estimate the integration effort.
- Validate: See the experiments below.

**F3 · P1 · confidence high · Rollout: all eight sites cut over at the start of peak, with no paper fallback**
- Evidence: Plan section 4 pilots only at Marden in weeks 1–2. All remaining sites switch in week 3 with paper ended everywhere. The plan itself puts peak in weeks 2–4.
- Impact: The pilot runs before peak, at a site with fixed wireless. The hard sites (Dunmore with no scale-house link, Pell with frequent outages, Ruskin on satellite) are never piloted. A failure during peak has no fallback and no rollback criteria. The contractor's 8 months (Jan–Aug) also end mid-harvest.
- Action: Use the low-volume Feb–June on-farm deliveries, which the site sheet already mentions, for live trials at Marden plus at least one poorly connected site, with paper running in parallel. Add go and no-go criteria for the week-3 cutover, a paper fallback, and developer cover through the end of harvest.

**Lower-priority findings**
- **P2, goals have no measures:** There is no baseline or target for turnaround time (goal 1), yet the flow adds a driver declaration and an on-screen signature at the lane, and the analyzer is shared by two lanes at peak.
- **P2, bluetooth link:** The adapter was tested on 1 of 12 indicators, and the plan does not say whether all twelve are the same model.
- **P2, Dunmore Siding:** The site sheet says there is no connectivity at the scale house, with LTE only 300 m away at the office. The planned router is unproven there, and Kettle Creek is described as weak near the bins.
- **P2, analyzer down:** The analyzer is a single point of failure per site. The truck cannot be routed to a pit without a grade, and the fallback of shipping bagged samples to the Ostervale lab is not sized for peak.
- **P2, tablet failure:** A tablet failure loses unsynced tickets. The indicator printout has weights only, with no member, declaration or grade, and paper tickets are gone by then.
- **P3, e-signatures:** Whether an on-screen signature satisfies the traceability and records requirements that the paper declaration meets today is not stated.

**Experiments, cheapest first**
1. **Analyzer path.** Hypothesis: both shortlisted analyzers can deliver a result to an offline tablet, or to a site-local service, within about 2 minutes. Method: ask both vendors for written specs, or a demo with the tablet and an analyzer. Pass: a documented local, non-cloud path exists, with a way to match results to a ticket and lane. Fail: cloud-only delivery, which means redesigning the offline model. Cost: days of staff time.
2. **Ticket numbers.** Hypothesis: the scheme collides. Method: run two simulated tablets with the same site code on the same day, upload both, and count the tickets stored. Pass: no collisions, and a conflicting duplicate is flagged. Cost: under a day.
3. **Indicator link.** Hypothesis: the adapter works on every indicator model in use. Method: list the model at each of the 12 lanes and test one of each model. Cost: low.
4. **Dunmore signal.** Hypothesis: an LTE router with an external antenna gives a usable link at the scale house. Method: a site signal test or a loaner router. Cost: low.

**Alternatives**
Split the decision. The tablets, adapters, printers and routers come to about $35,850 against the $112,000 developer contract. Ask the supplier to hold pricing until the March analyzer selection. If they won't, approve only the hardware that is needed for the Jan–Apr build and indicator testing. The Board can then approve the rest once F1–F3 are closed.

**Keep**
- One service and one database. A few thousand tickets a day does not need more, and two developers cannot run more.
- Offline-first. Poor links at several sites make it necessary, and the plan reasons through why live connectivity is not needed.
- The indicator's printed ticket stays the weight of record, and the app stores the transaction number next to each weight.
- Corrections to issued statements are credits or debits, never edits to the original ticket.
- One hot spare tablet per site.

**Open questions for the owner**
- How much does the supplier's year-end price actually save, and will they extend it? That sets how much weight the deadline deserves.
- Is it acceptable to buy tablets before the analyzer's connection ports and methods are known?
- Who supports the app after the contractor leaves in August, during the rest of harvest?
- Is the analyzer integration effort inside the 10% contingency, or does it need its own line?

I reviewed this myself in a fresh context, with no subagents.