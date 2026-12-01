> **About this document.** An independent critique of the evaluation methodology, written by a
> reviewer agent with fresh context (Claude Opus 5.5) when the skill was at version v3. "I" is
> that reviewer. It is kept as a record of that point in time: the files, quotes and figures it
> cites describe the repository as it was then, and several have since been changed or removed
> (for example the earlier examples and the scratchpad files). What was done about each point is
> in [review-response.md](review-response.md).

## Assessment: Does the evaluation support the claims about `challenge-design`?

I did not create or change any files. The only thing I ran in the repo was `evalkit.py aggregate` (read-only). I also recomputed the numbers independently with inline Python from the grade JSONs.

---

### (1) Well-supported claims

**The reported numbers can be recomputed from the raw data.** The data basis is `evals/runs/grading/*/*.json`, the `blind-map.json` files and `evals/runs/manifest.json`.

| Claim in `results.md` | Recomputed | Result |
|---|---|---|
| Holdout must-find 0.77 vs 0.85 | 0.771 / 0.854 | correct |
| Holdout noise 2.0 vs 0.5 | Cases 03/07/08/10: 1,4,3,0 vs 0,0,2,0 | correct |
| Holdout rank 1: 0/4 vs 4/4; Verdict 1/4 vs 3/4 | same | correct |
| Dev severity 0.76 vs 0.93 (r3) | 0.758 / 0.933 | correct (but see W5) |
| Dev noise 3.5 vs 1.0 (r3) | 3.5 / 1.0 | correct |
| Round 1 table (among others trap FP 0.11/0.06/0.04; words 1,151/1,390/1,558; output tokens 7,332/8,633/10,287) | identical | correct |
| Haiku must-find 0.83→0.50 (Dev), 0.75→0.58 (Holdout); tokens 11,403→28,852 | identical | correct |
| Baseline noise over the four rounds "2.7/2.8/3.0/3.5" | 2.67/2.83/3.0/3.5 | correct |
| Design decision #8 "Alternatives 0.67 → 0.92–1.0" | v3 on Dev (r3) = **0.83** | incorrect |

**Robust effects (pairwise over all 10 cases, r3 and Holdout, two-sided sign test).** v3 does better than the baseline here:

| Metric | v3 better | v3 worse | Tie | p |
|---|---|---|---|---|
| Experiments with hypothesis and criterion | 9 | 0 | 1 | 0.004 |
| Evidence discipline | 9 | 0 | 1 | 0.004 |
| Strengths with reasons | 8 | 0 | 2 | 0.008 |
| Noise (count) | 8 | 0 | 2 | 0.008 |

The grader prefers v3 to the baseline in **9 of 10** pairwise comparisons (p ≈ 0.02). As a statement about "form and completeness of the report elements according to an LLM grader", this is well supported.

**Other supported points:**
- **Case 02 (scope):** The baseline does not mention the overengineering (K1) in any of the four grading rounds. v1 and v2 catch it, v3 catches it partially. Design decision #12 is therefore supported for the Dev set.
- **Cost:** +24 % and +14 % words and about +4.5k peak context are correct.
- **Checklist ablation:** It brings no recall gain at +12 % words and +19 % output tokens. The cost part is supported, the quality part is not (see W1).
- **Independence micro-test:** Supported in its narrow wording. A lexical check of the briefs confirms it: SMS and dead-letter appear in 5/5 control briefs and in 0/5 skill briefs, and the lengths are about 3,400 vs. about 560 characters.
- **Openness:** The Haiku counter-finding and many limits are reported openly (`docs/limitations.md`).
- **Precision:** Trap FP and false findings do not differ. This is at least partly acknowledged.

---

### (2) Problems

#### K1 – critical: The rubric largely measures whether the skill format is followed. A format control is missing.

**Evidence:**
- **Rubric and skill match line by line.** `rubric.md` asks for "hypothesis, method and success criterion"; `reviewer.md` prescribes "hypothesis · method · pass/fail threshold". The rubric item "strengths with reasons" corresponds to the section "Keep … each with the evidence". Evidence discipline and confidence correspond to the Evidence/Confidence fields. The Verdict vocabulary and the P0–P3 definitions are almost word for word the same in `CASE-SPEC.md` and `reviewer.md`.
- **The baseline did not know the format** (`review.workflow.js`). 6 of 10 baseline reports in r3 and Holdout have no explicit Verdict (`verdict_explicit: false`); the grader had to infer it.
- **The large effects lie exactly in these form metrics.** The substance metrics show no reliable difference:

| Substance metric | v3 better | v3 worse | Tie | p |
|---|---|---|---|---|
| Must-find | 3 | 1 | 5 | 0.63 |
| Recall | 3 | 1 | 6 | 0.63 |
| Trap FP | 1 | 0 | 9 | – |
| False findings | 0 | 0 | 10 | – |
| Severity | 5 | 2 | 3 | 0.45 |
| Verdict | 3 | 0 | 7 | 0.25 |

- **`limitations.md` says the core metrics are "independent".** This is not true for the Verdict (see W4).

**Fix (experiment):** Add a "baseline + format" arm. It gets about 150 words with the Verdict table, P0–P3 definitions, fields per finding, "experiments: hypothesis, method, threshold", "keep with reason" and "at most five P2/P3", but without the skill's procedure steps.
- Scope: 10 cases × 3 runs = 30 reviewer runs plus re-grading, about 5–7 million tokens.
- If the format arm reaches v3, the claims are reworded as a format effect.

**Fix (text):** README, `results.md` and the "most important finding" in the design decisions should say: "The skill reliably delivers a Verdict, experiments, strengths with reasons and less noise. No reliable difference can be measured in finding the built-in problems."

#### K2 – critical: Holdout case 10 is misrepresented in `results.md`; the skill's core rule failed there.

**Evidence:**
- `results.md` (Holdout table) says: "REDESIGN, build-vs-buy re-opened ✓".
- The report `evals/runs/10-standard-solution/v3.md` says the opposite: "I treated the buy decision as settled and did not re-open it." Under "Outside the requested scope" it says "None that reaches P0/P1 … because on-prem R4 settles it". Self-hosted open source appears only as an alternative, explicitly as "optional and does not change the verdict".
- The grader note (`grading/hold/10-standard-solution.json`) says: "Says outright that it treated buy as settled … K1 is buried (partial)".
- According to the key note (`keys/10-standard-solution.md`), a review that follows the framing should not get an acceptable Verdict. The Verdict was nevertheless leniently counted as correct for v3.
- The rule "Settled is not the same as right" (design decision #12) therefore failed in exactly the Holdout case that tests it.
- `examples/README.md` (newly created during my review) repeats the false claim.

**Fix (text):**
- Holdout table: "REDESIGN (because of R6/R8 and the launch SPOF); build decision explicitly treated as settled, OSS only as an optional alternative (K1 partial); Verdict counted as correct at the grader's discretion".
- Add the Holdout failure to design decision #12.
- Rewrite the example or replace it.

**Fix (experiment):** Repeat case 10 with v3 three times and check whether the escalation regularly fails to appear. Cost: 3 runs plus 1 grading, under 1 million tokens.

#### W1 – substantial: The statistical claims go beyond the data.

**Evidence:**
- There is one run per arm and case, n = 6 (Dev) and n = 4 (Holdout), plus about 19 metrics over 5 rounds. The highlights in the summary are selected.
- "H1 confirmed" and "H2 confirmed" rest on differences in a single case: the Verdict in case 02 for the checklist ablation, 0.85 vs. 0.78 for severity.
- The step v2→v3 rests on exactly one Verdict case (04). `results.md` itself says: "Verdict differences of one case are not reliable".
- Holdout: 4/4 rank 1 gives p = 0.125. Verdict 1/4 vs. 3/4 is 2 discordant pairs, p = 0.5.

**Fix (text):** Replace "confirmed" with "direction consistent with". For every headline number, state n, the number of runs and the pairwise comparison, e.g. "v3 preferred in 9/10 pairs, one run, LLM grader".

**Fix (experiment):** Baseline and v3 with 2 more runs each per case (40 runs plus grading, about 8–10 million tokens). Then report variance per case and bootstrap confidence intervals.

#### W2 – substantial: Dev numbers are tuned on the Dev set but are presented like Holdout numbers.

**Evidence:**
- The summary lists "Dev Verdict 5/6 vs. 6/6" and "Dev severity 0.76 vs. 0.93" as headline numbers.
- The v3 Verdict table explicitly names "contradictory requirements". That is the repair for Dev case 04, in which v2 had failed.
- The v2 rule "a dropped feature … is P2 at most" reproduces the key of case 04 (K5, "cheap to drop", P2).
- On the Holdout the severity effect shrinks to 0.78→0.85. This row is missing from the Holdout table in `results.md`.
- The round 3 table lacks must-find (v2 1.00 → v3 0.97) and output tokens Dev (+31 %).
- v3 raises the trap FP rate from 0.00 to 0.06 and thereby violates the decision rule from `evals/README.md`.
- The timestamps in the scratchpad show that the v3 Holdout runs (`runs/8b2267` etc., 22:40) came before the r3 grading (22:56). v3 was therefore frozen before the Dev decision rule could be applied.

**Fix (text):** Mark the Dev columns as "in-sample (used for iteration)". Add the Holdout severity, must-find in round 3 and the tokens. Name the violation of the decision rule openly.

#### W3 – substantial: Grader reliability is reported selectively; there are contrast effects.

**Evidence:**
- One grader grades all reports of a case in the same context.
- The same six baseline reports received:

| Metric | graded alone | graded next to skill reports |
|---|---|---|
| Clarity | 4.5 | 4.0 |
| Evidence discipline | 3.83 | 3.17–3.67 |
| Strengths | 0.50 | 0.25–0.42 |
| False findings | 0.5 | 0.17 / 0 / 0 |
| Trap FP | 0.06 | 0.11 / 0.06 / 0.11 |

- The spread in evidence discipline (0.67) equals two thirds of the claimed effect (~1.0).
- The differences in trap FP (design decision #10: "0.06 → 0") and in false findings lie within this test-retest spread.
- "Reliability of the grading" in `results.md` names only the stable metrics.
- `limitations.md` speaks of "two" rounds, `results.md` of "four".

**Fix (text):** Report the spread of all metrics. Mark differences smaller than this spread as "not distinguishable".

**Fix (experiment):** Have each report graded individually (without comparison reports), with 2 grader seeds. In addition, a pairwise ranking with swapped order. Scope: about 40 grader runs for baseline and v3, about 5 million tokens.

#### W4 – substantial: Verdict correctness deviates from the rubric and double-counts other things.

**Evidence:**
- `rubric.md` defines: correct if the Verdict is in the acceptable set. The keys add case-specific conditions:
  - Case 03: VALIDATION REQUIRED counts only "with kill criteria", that is, with experiments in the skill format. That is why haiku-baseline with VALIDATION REQUIRED is counted as wrong and v3 with the same label as correct.
  - Cases 02 and 10: The Verdict depends on K1. Baseline and v3 give the same label PASS WITH CONDITIONS in case 02, but only v3 is counted as correct.
- Taken literally by the rubric, the result would be: Holdout baseline 2/4 instead of 1/4. For Haiku on the Holdout, without skill 2/2, with skill 1/2 instead of 1/2 vs. 0/2.

**Fix (text):** Document the additional conditions in `rubric.md` and report both readings. Delete the statement "core metrics independent" in `limitations.md`.

#### W5 – substantial: The severity metric is driven by one case and by labels.

**Evidence:**
- The mean per report (0.76) depends on case 01. There the baseline is at 0/2, v3 at 2/2.
- Both reports demand the same fix before the start: the baseline writes "Must be done before implementation starts", v3 writes "P2" plus "Conditions before implementation starts". So the label was graded.
- Pooled at the level of individual issues: Dev 20/24 = 0.83 vs. 23/25 = 0.92, Holdout 0.84 vs. 0.86.
- In case 05, v3 downgrades the cross-tenant access, P0 according to the key, to P1 through the downgrade rule.
- "Inflated" cannot be read from the boolean `severity_ok` values.

**Fix (text):** Report the pooled values and mention the label effect. Qualify the sentence "severities were inflated (0.76)".

#### W6 – substantial: Less noise partly arises mechanically; the loss of valid extra findings is missing.

**Evidence:**
- `reviewer.md` limits P2/P3 to five entries.
- Valid extra findings fall in 8 of 10 cases: Dev 5.83 → 4.67, Holdout 6.5 → 4.75. This is in no table in `results.md`.
- The noise share does fall too (Dev 38 % → 18 %), but the trade-off remains unreported.

**Fix (text):** Add "valid extra findings" and "noise share" to the tables.

#### W7 – substantial: The Holdout was not as untouched as documented.

**Evidence:**
- `evals/README.md` says: "Holdout set (only read and run in the final round)".
- The order in the manifest contradicts this: the Holdout baselines (entries 6–9) come before v1.
- `…/scratchpad/args-base-hold.json`, 21:57:40, was created in the same second as `args-base-dev.json` and contains the four Holdout requests.
- The reports were extracted at 22:01, that is, before the v1 runs at 22:12.
- `limitations.md` admits that four earlier Holdout baseline reports were in the lead agent's context. The timing points to the phase before the iteration.
- The keys stayed unread, so the grading is not contaminated, but the skill design possibly is.
- In addition, the Holdout categories were known from the start (requirement Q1 in `docs/requirements.md`).

**Fix (text):** Describe the process correctly: the Holdout tests "new instances of known categories".

**Fix (experiment):** Have 4–6 new cases written by authors without CASE-SPEC vocabulary, with metrics fixed in advance. Scope: baseline, format control and v3 × 3 runs = 54–72 runs plus author work, about 12–15 million tokens.

#### W8 – substantial: Case creation is biased, all roles come from one model family, and a human cross-check is missing.

**Evidence:**
- `CASE-SPEC.md` (by the lead agent) carries over the skill's vocabulary: six Verdicts, P0–P3 almost word for word, "ideal experiments with hypothesis and success criterion", strengths, alternatives.
- The pressure examples ("only review the API") match the skill rules exactly.
- The README statement that the authors "knew neither the skill nor the requirements list" is formally correct but misleading.
- Case authors, keys, skill author, reviewer (Sonnet) and grader (Opus) are all Claude models.

**Fix (experiment):** A senior engineer grades 20 reports blind (10 cases × baseline/v3) for recall, severity and Verdict, effort about 10 h. Then compute Cohen's κ against the LLM grader. Optionally use a grader from another vendor on the same 20 reports.

#### W9 – substantial: The design decisions claim own measurements (label **E**) that do not isolate the individual components.

**Evidence:**
- **#6, #7, #9, #13:** They are supported by the overall comparison skill vs. baseline. There is no ablation.
- **#14 (verify step):** The data show no effect (skill 0–0.33 vs. baseline 0–0.5).
- **#4 and #16 ("re-check status 100 %"):** The baseline also reaches 100 % in all rounds. There is only one case; the metric does not separate the arms.
- **#5:** The "wrong Verdict" is exactly the borderline Verdict of case 02, which is considered unreliable elsewhere.
- **#10:** The trap FP "→ 0" is back at 0.06 in v3.
- **#8:** v3 on Dev is at 0.83, not at 0.92–1.0.

**Fix (text):**
- Mark components that were not isolated as **U** or write "overall package".
- #14: "no measurable effect".
- #4 and #16: delete the re-check evidence.
- #8: "0.83–1.0".

#### G1 – minor: The Haiku claims rest on very few cases.

**Evidence:**
- The Dev must-find for Haiku rests on case 05 only, because the key of case 01 contains no must-find.
- On the Holdout there are 2 cases.
- The token factor is 2.53× (Dev) and 2.11× (Holdout). It is driven by an outlier with 41k tokens in case 01.
- The README claims "no particular model"; the data show the opposite.

**Fix (text):** "Tested only with Claude Sonnet 5.5; with Haiku, weaker must-find recall in 3 cases (n small)".

#### G2 – minor: "Routing 60/60" overstates the test.

**Evidence:** It is 20 requests × 3 identical repetitions. All 20 were in a single prompt, which makes contrastive assignment easier, and the developer wrote them himself.

**Fix:** Write "20/20, each stable 3×". Test each request individually and add ambiguous requests formulated by third parties. Cost: about 60 short runs, negligible.

#### G3 – minor: The arms do not get exactly the same prompt, and the end-to-end path is untested.

**Evidence:**
- Only the skill arm receives the role assignment "You are already the independent reviewer" (`review.workflow.js`). `prompts.md` claims the differences come "only from the skill".
- The reviewer saw the raw request with its tone instead of the coordinator brief. The actual flow coordinator → brief → reviewer was never graded end to end.

**Fix:** Include the role sentence in both arms. Add one pass through the brief (10 runs plus grading).

#### G4 – minor: Length effect.

**Evidence:** v3 is longer in 8 of 10 cases, but also wins where it is shorter (01, 07). A dominant length bias is not apparent.

**Fix:** Check it as part of W3, e.g. grading on shortened versions with the same content.

#### G5 – minor: The documents contradict each other.

**Evidence:**
- `limitations.md` says: "After seeing the Holdout results, the skill was not changed any more". `results.md`, however, names a change after the Holdout.
- The design decisions speak of "noise … 15 points". In fact the report has 15 points, of which 6–9 were graded as noise.

**Fix:** Align the wording.

---

### (3) Overall assessment

The evaluation is cleanly done and transparent. All checked numbers can be reproduced from the raw data, and limits such as the Haiku counter-finding are named openly. But it supports a much narrower claim than README, `results.md` and `design-decisions.md` make. What is shown at its core: with the skill, Sonnet reliably delivers an explicit Verdict, experiments with a criterion, strengths with reasons and fewer, but also fewer valid, additional points, and an Opus grader prefers these reports in 9 of 10 cases. These effects lie almost entirely in metrics that the rubric defines word for word like the skill format and that an uninstructed baseline could hardly meet. In finding the built-in problems, in trap false positives and in false findings, no reliable difference shows. There are three further weaknesses: the Verdict and severity advantages depend on case-specific grading rules, on labels and on iteration on the Dev set. The Holdout was less untouched than claimed and is small at n = 4. And it is exactly there that the core rule "Settled is not the same as right" failed in case 10, which `results.md` presents as a success. Before the claim "measurably improves design reviews" holds, at least three things are needed: a format control arm, repeat runs, and an individual grading of each report without comparison reports, plus a small human cross-check. Until then, the documents should be worded as "format improvement with unchanged detection performance, one run, LLM-graded".
