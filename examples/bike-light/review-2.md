<!-- Unchanged output of the skill. Second of two independent reviewers (depth deep). Reviewed document: concept.md in this folder. Reviewer: Claude Opus subagent with fresh context; the brief is in examples/README.md. -->

**Verdict: `REDESIGN REQUIRED`**: do not order the mould this week.

The housing is not ready to freeze into steel. The design has no German road-approval plan for the lens (the K-mark under §22a StVZO). The battery cannot reach the runtime target. A known change to the button would alter the back part. The 1 March launch also doesn't fit the concept's own timeline, so it is not a reason to rush an order that cannot be undone. Next: settle the approval requirements, the button and the battery, then freeze the housing. Ask the toolmaker now to extend the quote, which runs out on 12 December.

**Problem and decision.** Kettenblatt's customers complain about rear lights that slip on the seat post, rubber straps that tear, and micro-USB charging. The shops want to fix that with a light of their own. The decision is whether to commit 9,800 € to an aluminium mould, which cannot be undone, for a housing that is still changing.

## Findings

**F1 · P0 · confidence high (the rule) / medium (the details) · compliance: the plan has no German road approval (StVZO type approval, the K-mark), and the mould fixes the lens optics it depends on**
- Evidence: "Costs" lists only "CE: … declaration of conformity. EMC test at a lab: 1,900 €". The light will be "Sold … in Germany only at first". Nothing mentions StVZO, a K-number or a light-output (photometric) test.
- Impact (from general knowledge, not from the documents): in Germany, bicycle lights used on the road need a type-approval mark under §22a StVZO, which follows a photometric test of the finished light. A bike shop selling unapproved rear lights risks legal warnings from competitors (Abmahnungen) and is selling customers a light they may not legally use. Two more points I'm less sure of: approved rear lights may not be allowed a flash mode, and that would remove one of the three modes and the 30-hour target. The test also checks how the lens spreads the light, so a lens that fails means paid rework on the mould.
- Action: get the requirements and a test slot from an approval lab before the order. Design the lens optics and the place for the approval mark into the moulded parts. Add the approval cost and lead time to the budget and the timeline.
- Validate: ask an approval lab, in about a day by phone or email. Have the 3D-printed lens measured, or have the lens design reviewed for light distribution.

**F2 · P1 · confidence high · design maturity: the back part of the housing is not final**
- Evidence: under "Open points": "Aylin suggests a larger rubber button. That changes the back part of the housing." The test feedback says "the button is hard to press with gloves", for a product sold "in autumn". Under "Timeline", the final circuit board only comes in January, after the mould order. The board's button, LED and USB-C positions set the inner shape of the housing.
- Impact: once the mould is ordered, "Changes to the mould after the order are charged by the hour". The other option is to ship a winter light that can't be worked with gloves.
- Action: decide on the button and fix the board outline and connector positions before the order. Build one more printed prototype with the larger button and test it with gloves.

**F3 · P1 · confidence high · performance: the 500 mAh cell cannot meet the runtime targets, and the battery pocket is part of the mould**
- Evidence: from "Where we are" and "Product": 500 mAh ÷ 62 mA = 8.1 h steady, against a 10 h target. 500 ÷ 21 mA = 23.8 h flash, against a 30 h target. That is before any loss of usable capacity. The off current is 0.3 mA, so a light stored switched off goes flat in about 69 days (500 ÷ 0.3 = 1,667 h).
- Impact: the shop would advertise runtimes the light can't reach, and lights would go flat in a drawer over the summer. One of the two fixes, a larger cell, changes the housing.
- Action: choose now between three options: lower the targets, cut the current in firmware or LED drive (check brightness against F1), or use a larger cell. Make the off current close to zero in the board design that is finished in January. Pick a cell with standard dimensions and a second source ("We have not looked for a second source yet"), because the cell size is moulded into the housing.

**F4 · P1 · confidence high · schedule: 1 March cannot be met by the concept's own timeline, so it doesn't justify ordering this week**
- Evidence: under "Timeline", the boards are finished in January and then ordered with "five weeks delivery". Even an order on 15 January arrives about 19 February. That leaves about a week to assemble 1,000 lights that "February: assembly" assumes, with no time for the EMC test, the road approval (F1) or rework after the water test at the end of January.
- Impact: the real pressure to order this week is the quote expiring on 12 December, not the launch. Rushing the order buys no launch date and gives up the chance to fix F1–F3 before the mould is made.
- Action: re-plan the launch date with the approval and the board lead time included. Negotiate an extension of the quote.

**P2/P3**
- P2 · the business case breaks even only narrowly in year one. A price of 29 € incl. 19% VAT is 24.37 € net (general knowledge). 1,000 lights × (24.37 − 8.35) = 16,020 €, against 15,200 € of fixed costs (mould, development, EMC). That leaves about 820 € before approval fees, registrations, rework and the lost margin on the branded lights it replaces. It also assumes 1,000 sales, about 70% of today's total of 1,400 lights per year, at a price 53% above today's average.
- P2 · the mould is quoted with "two cavities" for parts in two materials (red PC lens, ABS back). Confirm with the toolmaker how both are moulded (shut-offs, separate runs) and that the 0.85 € housing-parts price covers this.
- P2 · as a producer of your own brand you likely need further registrations before sale (general knowledge): ElektroG/WEEE and battery registration, and UN38.3 transport-test papers for the web shop. The battery comes from a single online distributor, which may not supply UN38.3 papers.
- P2 · IPX4 depends on a rubber cap over the USB-C port. That is the same kind of rubber part as the strap that "tears after a winter". Test the cap for durability (repeated opening, cold), not just the water test on first samples.
- P3 · three riders over three weeks is thin evidence that the clamp fixes slipping. Add a rough-road or vibration test across the 27.2–31.6 mm range before launch.

## Experiments

1. **Approval requirements.** Hypothesis: the light can be approved with its current lens and modes. Method: ask an approval lab for the rear-light requirements (light distribution, flash mode, where the mark goes), the cost and the lead time. Pass if the requirements are known and fit the timeline. Cost: one day.
2. **Larger button.** Method: printed back part with the larger button, tested with winter gloves by Ben and the two customers. Pass if all three can work it reliably with gloves. Cost: a few days of printing.
3. **Runtime with the chosen cell and firmware.** Method: run the light down on the bench in steady and flash mode, and measure the off current. Pass if it meets the (possibly revised) targets and the off current is under about 10 µA. Cost: a few days.
4. **Demand.** Method: offer the R1 for pre-order at the counter and in the web shop at 29 €, or count how many people ask. Pass threshold is the owner's call, for example 150 pre-orders by end of January. Cost: low.

## Alternative

Sell a private-label rear light that already has StVZO approval and USB-C, bought from an existing maker (general knowledge: these are widely available with small minimum orders). There is no mould or approval risk and it could be in the shop sooner. It beats the current design if the business case (P2) stays thin. Compare it once F1's approval cost is known.

## Keep

- An aluminium mould rated for about 10,000 shots, which matches about 1,000 lights a year and is cheaper than steel.
- USB-C and a proper clamp, which go straight at the complaints in "Why".
- Measuring the prototype's currents. Those measurements are what exposed F3, so keep doing it on every board revision.
- The budgeted EMC lab test and the rides with customers.

## Open questions

- Which launch date does the owner accept once approval and the board lead time are in the plan?
- Will the toolmaker extend the quote past 12 December, and what would a revision before the order cost?
- Is the 29 € price including VAT, and what margin do the shops make today on the branded lights the R1 would replace?
- Is the clamp a bought-in part or part of the mould?
