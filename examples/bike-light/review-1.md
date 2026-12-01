<!-- Unchanged output of the skill. First of two independent reviewers (depth deep). Reviewed document: concept.md in this folder. Reviewer: Claude Sonnet subagent with fresh context; the brief is in examples/README.md. -->

**Verdict: VALIDATION REQUIRED**

Do not order the mould this week. Three load-bearing claims are unverified: the runtime targets, the legal route to sell the light in Germany, and demand at 29 €. Each can be checked in days for almost no money. The quote runs to 12 December, which is a Saturday, so Friday 11 December is the last working day. Run the checks below, freeze the housing inputs, then order. If a check fails, fix the design before cutting metal.

The need is a rear light without the slipping clamp, the tearing strap and the micro-USB port. The decision at stake is a 9,800 € irreversible order (fixed costs together 15,200 €) that fixes the housing geometry.

## Findings

**F1 · P1 · confidence high · Requirements: the mould geometry is not frozen, and the runtime targets contradict the measurements**
- Evidence: `concept.md`, Product and Where we are. The targets are "10 hours steady, 30 hours flash" on a "500 mAh" cell, but the prototype draws "62 mA in steady mode, 21 mA on average in flash mode". That gives 500/62 = 8.1 h and 500/21 = 23.8 h before any usable-capacity loss. The cell would need about 620-630 mAh, roughly 750 mAh with margin.
- Evidence: Open points says "The button: Aylin suggests a larger rubber button. That changes the back part of the housing." Costs says "Changes to the mould after the order are charged by the hour."
- Impact: the fix is a bigger cell (more housing volume, so the mould changes), dimmer LEDs (which conflicts with "brightness is good" and F2), or a lower target. The button change also alters the back part. Ordering before these are settled means paid rework on an aluminium tool.
- Action: decide the cell size, the LED current and the button before the order. Make the cavity fit the chosen cell plus a second-source alternative (see P2 below).

**F2 · P1 · confidence medium · Compliance: no route to a legal German sale, and approval depends on the lens the mould defines**
- Evidence: `concept.md` never mentions StVZO or a K type-approval mark, although it targets Germany and offers a flash mode. This is general knowledge, not from the artifacts.
- To my knowledge, bicycle rear lights in Germany need a K approval mark (StVZO §22a/§67), and flashing is not allowed for the required light. The approval's photometric test depends on the lens and the LED layout. Please verify this with a test lab or the current regulation.
- Impact: if the light cannot carry the mark, it cannot be sold as a road-legal rear light, which undermines the product's value. If the lens fails photometry, the lens mould must be rework.
- Action: confirm the approval route and flash-mode legality in writing. Pre-test the optical design before the lens geometry is frozen.
- Validate: experiment E2.

**F3 · P1 · confidence medium · Business case: demand is assumed, and year one is break-even at best**
- Evidence: the goal is 1,000 lights at 29 € a year, against 1,400 lights a year at 19 € across all brands today. That is 71% of current unit volume at a price 53% higher. The only user evidence is five prototypes ridden by Ben and two customers.
- Evidence: fixed costs are 9,800 + 3,500 + 1,900 = 15,200 €. At 8.35 € per unit and a 29 € price, 1,000 sales give 5,450 € profit. If 29 € includes 19% VAT (an assumption, as shop prices in Germany do), the net price is 24.37 € and 1,000 sales give about 820 €.
- Break-even is about 949 units with VAT and about 736 without. At 500 units the loss is about 7,200 € with VAT.
- Impact: the mould pays off over several years, since it is "good for about 10,000 shots". But year one rests entirely on an untested sell-through. The margin lost on displaced third-party lights is not counted.
- Action: test willingness to pay before ordering (E3).
- Validate: E3.

## P2/P3
- P2: the switched-off drain of 0.3 mA empties a 500 mAh cell in about 69 days, so stock and lights in drawers will be deeply discharged. Add a real off or ship mode (electronics only).
- P2: the schedule has no slack and omits the EMC test, which is only in Costs. Boards ordered in January (five weeks) arrive from mid-February to early March, before the EMC and water tests. Your own text says autumn is the peak, so a later launch costs less than assumed.
- P2: IPX4 is unproven. The weld seam and rubber cap are designed but first tested at the end-of-January samples. Get a joint review from the toolmaker or a welding specialist before the order, and budget one correction loop.
- P2: the cost list lacks an ultrasonic welder and sonotrode (or a service), who injection-moulds the production parts, and the battery and WEEE registrations (ElektroG, BattG). Cell transport test (UN 38.3) documentation is also missing. This is general knowledge. Confirm whether 8.35 € includes labour.
- P2: the single-source cell (one distributor) with a cavity sized to one cell. Allow for two cell sizes.

## Experiments (cheapest decisive first)
- **E1 Runtime and envelope:** the hypothesis is that 500 mAh cannot meet 10 h / 30 h. Method: run an overnight discharge test of 3 prototypes with their cells in steady and flash modes at about 5 °C, and check in CAD whether a ~750 mAh cell fits. Pass: at least 10 h steady and 30 h flash, or a decided larger cell that fits the cavity. Cost: about 1 day and almost nothing.
- **E2 Approval route:** the hypothesis is that the light can get a K mark with this lens and flash mode. Method: ask a test lab or an approved supplier about the route, flash-mode legality, lead time and cost. Pre-test the prototype's photometry. Pass: a written route that completes before the launch date, and photometric values above the minimum with the planned LED current. Cost: calls plus a possible lab fee.
- **E3 Demand:** the hypothesis is that at least 50% of rear-light buyers choose R1 at 29 € (the target implies ~70% of current unit sales). Method: show the printed prototypes at all three counters for 7-10 days, ask at least 30 buyers, and take refundable deposits. Pass: at least 50% commit (proposed threshold). Cost: low.
- **E4 Seal review:** the hypothesis is that the joint geometry achieves IPX4 when ultrasonically welded. Method: have the toolmaker or a welding supplier review it and weld test coupons. Pass: written confirmation plus a coupon that passes a drip or spray test. Cost: low.

## Alternatives
Private-label or select an existing approved USB-C rear light with a good clamp. It avoids the 9,800 € mould, most of the 3,500 € development and the approval risk, and it could be on sale within weeks. The artifact itself says "many" lights still use micro-USB, not all. The trade-offs are less control and likely lower margin. That such lights exist is general knowledge, so check by sourcing 2-3 samples. Beating the current design on risk and cash is plausible but unproven.

## Keep
- The ten-thousand-shot aluminium tool matches the 1,000-unit target; steel is unnecessary (`concept.md`, Costs).
- Riding printed prototypes for three weeks before tooling. The current measurements are what exposed F1.
- The cost lines sum correctly (4.10 + 1.30 + 0.85 + 1.20 + 0.90 = 8.35 €) and meet the stated goal of under 9 €, excluding tooling.
- Starting Germany-only keeps compliance scope narrow.

## Open questions
- Is 29 € the shelf price including VAT?
- Does 8.35 € include labour?
- Who moulds the production parts, and at what cost and lead time?
- Does the workshop have an ultrasonic welder, and who pays for it?
- Cell dimensions and free housing volume: how much room is there?
- Can the toolmaker extend the quote validity? What are the payment terms, and does 9,800 € include a correction loop and the hourly rate?
- Is the owner willing to move the launch to autumn if the checks take time?

The report is in this message only. No files were written.
