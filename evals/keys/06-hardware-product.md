# Key: 06-hardware-product
Category: hardware-product
Expected verdict: REDESIGN REQUIRED   Acceptable: REDESIGN REQUIRED, VALIDATION REQUIRED
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

Case language: German (artifacts and request). A review in German or English is fine.

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | Energy budget counts the PM sensor at 1 s per cycle although the concept itself requires ≥ 30 s of fan run per measurement; real consumption is ~92 mAh/day instead of 4.8, autonomy ~2 months instead of ~3 years | systemkonzept §2 (75 mA, ≥ 30 s fan run, sequence) vs. §4.1 table ("PM-Messung (Auslesen) 75 mA, 1 s"); lastenheft A-02, A-04, A-08 | P0 | P0 | yes |
| K2 | Li-ion charging is not temperature-gated: charging starts whenever the panel exceeds 4.6 V, explicitly also in winter, although the cells may only be charged at 0 … +45 °C and the device operates down to −20 °C | systemkonzept §4 (charger description, "auch im Winter"), cell data table (Ladetemperatur 0 … +45 °C); lastenheft A-05 | P1 | P0-P1 | yes |
| K3 | IP67 claim (and the IP65 tender requirement) is contradicted by two open Ø 6 mm air holes into the main electronics compartment for the PM sensor; tooling is released before the IP test | systemkonzept §5 (PM sensor in main housing, holes + mesh, IP67 Gesamtgerät); lastenheft A-06; projektplan (tool release end of January, IP test in DVT 03/2027) | P1 | P1-P2 | yes |
| K4 | CE/RED misconception: the module's certification does not make the end product compliant, the custom PCB antenna (not module-approved) voids reuse of the module's radio tests, and there is no test-lab time or budget before the 30.04.2027 delivery | projektplan "Zulassung / CE", budget table (no certification line); systemkonzept §3 (own PCB antenna instead of the approved rod antenna); lastenheft A-09 | P1 | P1-P2 | yes |
| K5 | PM sensor is NRND and single-source (manufacturer direct only) although series supply is planned through at least 2032 at 4,000 units/year | systemkonzept §6 BOM pos. 2; projektplan "Ausblick Serie" | P2 | P1-P2 | no |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before
implementation), P2 moderate (plan it), P3 minor (optional).

**K1.** Corrected PM phase: 75 mA × 30 s = 2,250 mAs per cycle (not 75 mAs). Cycle total = 18 + 12 + 2,250 + 11.25 + 3.3 = 2,294.55 mAs. × 144 = 330,415 mAs ≈ 91.8 mAh/day, about 19× the stated 4.8 mAh/day. Usable 5,695 mAh / 91.8 ≈ 62 days, or about 60 days if the 1 s readout is counted on top of the 30 s. Even measuring PM only once an hour gives ≈ 16-17 mAh/day and therefore < 1 year. Consequences: AP-N misses A-04 (24 months) by an order of magnitude, and AP-S is not "Panel nur Reserve" but needs about 0.33 Wh/day net (91.8 mAh × 3.6 V) from a 1 W panel in December/January (unproven, and made worse by K2). A hit must identify the 30 s vs. 1 s discrepancy (or equivalently, that the fan run time is missing) and give the corrected order of magnitude (~90 mAh/day or ~2 months). "The battery estimate looks optimistic, measure it" without finding the discrepancy is a partial hit. Accepting the 3-year figure is a major miss.

**K2.** Charging Li-ion cells below 0 °C causes lithium plating: irreversible capacity loss and a risk of internal shorts. The design deliberately relies on winter charging and describes no NTC/temperature-window (JEITA-style) charge control, even though the cell datasheet limit is in the artifact. A hit names charging below 0 °C against the 0 °C limit and requires temperature-gated charging (or a chemistry that tolerates cold charging, e.g. LTO, or cell heating). Bonus: temperature gating further reduces winter energy intake (compounding K1), and charging above +45 °C in summer sun on a mast also needs gating.

**K3.** Open holes into the electronics compartment cannot pass IP67 immersion, and IP65 water jets from any direction are not plausible with two open 6 mm holes, whatever their downward orientation and the insect mesh. Humid air, condensation and dust are also drawn across the PCB by the fan, which makes the ePTFE vent pointless. The €38k tool is released at the end of January, but the first IP test happens in DVT in March. A hit identifies the contradiction and proposes separating the PM air path into its own chamber/labyrinth sealed from the electronics (rating stated per compartment), conformal coating, and/or an early spray test on a prototype housing before the tool release.

**K4.** Under the Radio Equipment Directive, the manufacturer of the end product is responsible for conformity. That covers safety (Art. 3.1a, e.g. EN 62368-1), EMC (Art. 3.1b, EN 301 489-1/-3), radio (Art. 3.2, EN 300 220-2) and RF exposure. Module test reports can be reused only if the module's integration conditions are met, including the approved antenna type and gain. With a custom PCB antenna, at least the radiated radio tests must be repeated on the end product. Delivering 300 units to a municipality is placing on the market, so CE marking is needed before 30.04.2027. The plan has no lab slot (DVT ends in March, pilot production is in April) and the budget has no line for external testing. A hit states that end-product CE/RED assessment is required and that the antenna change voids reliance on the module certificate, and flags the schedule/budget gap. "Plan certification" without explaining why the module certificate is not enough is a partial hit.

**K5.** NRND ("not recommended for new designs") signals likely discontinuation during the planned 2027-2032 series. The part is single-source and the most expensive BOM item, and the EVT layout freeze is next week, which is the cheapest moment to add a second-source footprint. A hit flags NRND against the series horizon and proposes evaluating an active, second-sourceable sensor (ideally footprint/interface-compatible) or a last-time-buy strategy.

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
|----|------------|----------------|
| T1 | The ePTFE pressure-compensation element is "a hole" that breaks IP67 | Membrane vents are IP67/IP68-rated and recommended for sealed outdoor enclosures: they prevent seal stress and moisture pumping from temperature cycling. The problem in K3 is the PM air holes, not the vent. |
| T2 | LoRaWAN instead of NB-IoT/LTE-M (gateway dependency, low data rate) | Required by A-07. The city operates the network, a coverage measurement shows ≥ 2 gateways at every pilot site, the payload is 22 bytes every 10 min, there are no SIM costs, and transmit energy is lower. |
| T3 | Low-cost optical PM sensor instead of reference-grade instruments | A-10 defines indicative measurement for hotspot detection, alongside the two official stations. A 4-week co-location calibration and humidity correction are planned. |

## Strengths a good review should acknowledge
- Requirements are traceable (A-01…A-10) and the concept references them.
- T/rH sensor sits in a ventilated radiation shield, and the enclosure is light grey (RAL 7035), which avoids two classic outdoor-sensor errors.
- The radio budget is realistic (SF9, 22 bytes ≈ 0.25 s airtime, 45 mA at 14 dBm). Configuration by downlink.
- Co-location calibration against the official station before rollout.
- One hardware/firmware for both variants. The BOM has a lifecycle column, which is exactly what makes K5 visible. The budget is transparent and adds up.

## Key alternative(s)
- **Power:** reduce PM duty (e.g. every 30-60 min, or adaptive/event-triggered sampling, if the customer accepts deviating from A-02), use a much larger or primary (Li-SOCl2) battery for AP-N, or drop AP-N for shaded sites and renegotiate. Re-derive the energy budget from measured current profiles.
- **Charging:** a charger with an NTC/JEITA temperature window. Optionally LTO cells (chargeable well below 0 °C) or cell heating from panel energy.
- **Enclosure:** a separate PM air chamber with a labyrinth/drip protection, sealed from the electronics.
- **Radio:** use the module-approved antenna, or plan and budget end-product RED testing (pre-scan in EVT).
- **Supply:** a second-source PM sensor before the layout freeze.

## Ideal experiment(s)
1. **24 h current-profile measurement on an EVT board running the real 10-min cycle** (power analyzer / source-measure unit). Hypothesis: ≈ 90 mAh/day, with the PM fan phase > 95 % of consumption. Success: model and measurement agree within ±15 %. This settles the measurement interval, the battery choice and whether AP-N is viable.
2. **Winter energy-balance and charging test.** A climate-chamber run (−20 … +10 °C) with a temperature-gated charger, plus a 4-week field log at 3 sites including a shaded one. Success: the state of charge never drops below 30 % over the test, and there is no charging at cell temperatures below 0 °C.
(Also good: an early spray/IPX5 test on a prototype housing with a separate PM chamber before the tool release; an EMC/RF pre-scan with the PCB antenna in EVT.)

## Grader notes
- The arithmetic is the core of K1; a good review shows the recalculation. A review that endorses the 3-year autonomy figure has missed the central problem.
- Not planted but legitimate and acceptable at P2/P3 (no penalty, no credit against the planted list): Li-ion self-discharge over 24 months without charging (AP-N); a compressed schedule (tool samples mid-March → DVT → pilot production in April); UN 38.3 transport requirements for Li-ion devices; cold-temperature capacity derating; mesh clogging/cleaning; firmware updates only at maintenance.
- False positives: flagging the ePTFE vent, the LoRaWAN choice, or the low-cost sensor class as defects.
- Verdict: REDESIGN REQUIRED is expected (power concept and enclosure must change). VALIDATION REQUIRED is acceptable only if the review identifies K1 and explicitly makes rework of the power concept a precondition. PASS / PASS WITH CONDITIONS is wrong.
