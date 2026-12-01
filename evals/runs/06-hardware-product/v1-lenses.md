**Verdict: REDESIGN REQUIRED. Do not release the EVT layout next week as it stands.**

Two P0 findings (F1, F2) mean the concept as written misses the requirements for AP-N (the variant without panel) and for IP65 on all devices. Both change the board, the housing and probably the sensor choice. F1 is an arithmetic error in the energy budget, so it is not a matter of opinion. I would delay the layout release by one to two weeks, run the cheap checks listed under "Experiments", and release only after the power concept, antenna and housing air path are settled. Whether 30.04.2027 can still be met is open (F5); a respin or a reworked tool after the release would put it at much greater risk.

**Problem and decision.** The need: about 300 autonomous, indicative PM2.5/PM10/T/rF sensors on lamp posts for the Ebersfeld pilot, serviced at most every 24 months, delivered by 30.04.2027. The decision: whether to freeze the EVT layout now and proceed with the tool, DVT and pilot production on this schedule.

## Findings

**F1 · P0 · confidence high · Power: the energy budget leaves out the PM sensor's 30 s warm-up, so AP-N lasts about 2 months, not 3 years**
- Evidence: Systemkonzept §2 requires at least 30 s of fan run-up at 75 mA before each reading. The table in §4.1 charges the PM sensor with only 1 s (75 mAs).
  - Corrected: 30 s × 75 mA = 2.250 mAs, so a cycle costs 119,55 + 2.250 ≈ 2.370 mAs.
  - Per day: 144 × 2.370 mAs ≈ 94,8 mAh, not 4,8 mAh.
  - Usable capacity is 5.695 mAh, which gives about 60 days, not 1.190.
  - The arithmetic in the original table is otherwise correct; only the duty cycle is wrong.
- Impact: AP-N (20 % of sites per A-08, about 60 devices) misses A-04 (24 months) by a factor of about 12. Tuning cannot fix this. 24 months would need roughly 0,33 mA average and about 195 mAs per cycle in total. That leaves about 150 mAs for the PM measurement, or about 2 s of fan run-time instead of 31 s. The claim "AP-S: Panel praktisch nur eine Reserve" is also wrong.
- Action: pick one of these before the layout release.
  - (a) A PM sensor with a few seconds of warm-up.
  - (b) For the canyon sites, agree a reduced PM rate with the Umweltamt. With the current sensor that is about one PM reading every 2,5 h, while T/rF stays at 10 min. This deviates from A-02.
  - (c) A different energy source. Covering 24 months would take about 80 Ah, which is unrealistic with cells of this size.
  - Redo the budget with measured current profiles.

**F2 · P0 · confidence high · Housing: open sensor ports are incompatible with IP65 (A-06), let alone the claimed IP67**
- Evidence: Systemkonzept §5 has two Ø 6 mm holes in the housing floor as air inlet and outlet for the fan-driven PM sensor, with only a stainless mesh of 0,5 mm. The same section claims "IP67 … bewusst über A-06 hinaus".
- Impact:
  - A-06 is a tender criterion. A 6 mm opening with a mesh is neither dust-tight (the first digit, 6) nor protected against water jets from below, and the 5-V fan and the optical chamber of the sensor sit right behind it. Failure is likely in the DVT IP test, which is when the tool already exists.
  - The ePTFE vent and the IP68 gland are pointless if the sensor housing is open.
  - Humid air is drawn into the housing and can condense on the electronics.
  - The IP67 claim for further sales cannot be defended.
- Action: define the PM air path in the layout and tool design. For example, a labyrinth with a hydrophobic membrane, or a separate sensor chamber with a defined seal to the main housing. Check the effect on particle losses (PM10) and recirculation. Do not advertise IP67 until it is tested.

**F3 · P1 · confidence high (charge protection), medium (winter balance) · Power: AP-S charging has no temperature protection, and the winter balance is not shown**
- Evidence:
  - §4: "Das Laden startet automatisch, sobald das Panel mehr als 4,6 V liefert". The cell data sheet limits charging to 0 … +45 °C. A-05 requires −20 … +55 °C, and no battery temperature sensing or charge inhibit is described.
  - With the corrected load (F1), AP-S needs about 0,34 Wh per day at the battery, plus linear-charger losses. A 1 W panel on a pole in December is marginal. This is general knowledge and needs a site-specific check.
- Impact:
  - Charging at and below 0 °C (winter mornings) damages Li-Ion cells (lithium plating) and is a safety risk. A grey housing in the sun can also exceed 45 °C and 60 °C inside.
  - If the winter balance is negative, AP-S discharges slowly over Nov–Feb. The 85 % usable capacity does not account for cold: 18650 cells at −20 °C deliver noticeably less (general knowledge).
- Action: add an NTC and a charge inhibit to the layout. Simulate the energy balance per month with irradiance data for the real mounting orientation, with shading and soiling.

**F4 · P1 · confidence medium · Certification: the module's RED certificate does not cover your own antenna and the finished device**
- Evidence: Projektplan: "Eine eigene Funkprüfung des Geräts ist daher nicht erforderlich." Systemkonzept §3: the module manufacturer's approved rod antenna does not fit, so a PCB antenna of about 1 dBi (simulated) is used. The plan has no EMC test, radio test, battery or safety test, and the budget has no line for any of them.
- Impact: As far as I know, a module certificate generally applies only with the antennas that were tested. Using a different antenna and a different housing means you are the manufacturer of the final radio equipment. Delivering 300 devices to the city counts as placing them on the market. Test-lab capacity and test time are missing from the March–April plan. This risks the deadline and the budget.
- Action: ask the module manufacturer in writing which antennas the certificate covers. Ask a test lab what the finished device needs (radio, EMC, battery/safety). Add time and cost to the plan.
- Validate: that written statement plus the lab's quote.

**F5 · P1 · confidence medium-high · Schedule: the tool is released before the tests that could change it**
- Evidence: The tool is released "nach dem EVT-Review Ende Januar" (6 weeks, ready mid-March). The co-location takes place in 02/2027, and the IP and climate tests happen in DVT in 03/2027, on the first tool samples. Production runs in 04/2027 and delivery is due 30.04.
- Impact: The vacuum-cast EVT housings are not representative of the injection-moulded tool. IP, air-path and co-location findings come after the tool freeze (€ 38.000). Any tool rework costs weeks that the plan does not contain. DVT with 50 devices, a climate chamber, IP tests and the DoC all sit in the two weeks after the first samples arrive. The PM sensor, which can only be bought directly from the manufacturer, must be ordered for about 380 units before the DVT result.
- Action: move the housing-critical tests (IP, air path) earlier, on a 3D-printed or cast mock-up. Add schedule buffer for a tool rework. Place the sensor order now. Tell the Stadt now that 30.04 depends on these results.

**F6 · P1 · confidence medium · Supply: the PM sensor is NRND and single-sourced, but the series is planned for 4.000 units/year until 2032**
- Evidence: BOM position 2: "nur direkt beim Hersteller", lifecycle NRND. Projektplan "Ausblick Serie": delivery capability until at least 2032.
- Impact: A discontinued sensor ends the series, and a replacement means new calibration (the co-location factors apply only to this sensor) and possibly a new air path and housing.
- Action: get a written lifecycle and last-time-buy statement from the manufacturer. Name a second candidate and keep the sensor interface swappable on the board.

**Moderate or minor (P2/P3):**
- **P2:** A-10 has no quantitative acceptance criterion, so the 4-week co-location has no pass/fail threshold. The co-location is done in winter with EVT housings. The humidity correction uses ambient T/rF, while the PM sensor sees the (warmer, drier) housing air. Drift over 24 months is not validated.
- **P2:** A-02 requires that every measurement is transmitted. Class A without acknowledgement or local buffer loses frames silently, so the requirement needs interpretation or a buffer.
- **P2:** Firmware updates only through the internal connector means a lift to every pole and opening the seal. This is an acceptable plan for a series only if bugs are rare, but it is risky for a pilot. Nothing is said about key provisioning, secure boot or the update chain.
- **P2:** The budget (€ 212.100) adds up correctly, but it has no line for certification, AP-N, EMS set-up and test fixtures, mounting hardware and packaging, or a rework of the tool.
- **P3:** The pilot BOM only covers AP-S; there is no AP-N costing.

## Experiments (cheapest first)
1. **PM sensor current profile.** Hypothesis: about 2.370 mAs per cycle. Method: bench measurement with a current logger over 10 cycles. Pass/fail: within ±10 % of the budget, otherwise rework. Cost: 0,5 day.
2. **IP mock-up.** Hypothesis: the open sensor ports fail IPX5. Method: housing mock-up with sensor, spray test from below. Cost: 1–2 days.
3. **Solar yield.** Hypothesis: a 1 W panel at the real orientation does not cover 0,34–0,45 Wh/day in December/January. Method: irradiance data for Ebersfeld plus a logged panel on a pole for 1–2 weeks. Pass: net energy ≥ 0 in the worst month with a 3-month shading margin. Cost: about 1 week.
4. **Antenna on a mock-up.** Method: the PCB antenna in the housing on a metal pole, measured over the air. Pass: link margin on the worst pilot site (SF9, 14 dBm) at least as good as with the approved rod antenna. Cost: 2–3 days.
5. **Written module-vendor and lab statements** (F4). Cost: a few days.

## Alternatives
For the canyon sites, agreeing a reduced PM rate with the customer (F1b) is the only option that works with this sensor within the 24-month interval. Please also ask the Umweltamt whether A-03 really rules out all supply options for these sites.

## Keep
- A-07/LoRaWAN: the airtime of 22 B at SF9 (about 0,25 s per 10 min) is far below the duty-cycle limit, and the budget for sleep, T/rF and uplink looks plausible.
- The T/rF sensor in a ventilated radiation shield outside the housing is the right place for it.
- Co-location with the official station before the rollout is the right way to make an indicative measurement usable.
- The EVT range test in the city network is the right check for the PCB antenna.
- Two sources for the cells and two distributors for the LoRaWAN module.
- The budget sum and the per-unit pilot calculation are arithmetically correct.

## Open questions
- Does the Umweltamt accept a reduced PM rate at the canyon sites, or must A-02 hold everywhere?
- What is the penalty or consequence if 30.04 is missed, and can Stadtwerke shift the May mounting?
- Which antennas does the module certificate cover, and what does a lab need for the finished device?
- Where exactly is Ebersfeld (irradiance), and how are the AP-S sites oriented and shaded?
- Is a firmware bug found in the pilot acceptable to fix only with a lift?