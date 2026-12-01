# Grading rubric

A blind grader (fresh context, strongest available model) grades every report of one
case against that case's answer key. Reports carry random labels; the grader does not
know which arm (baseline / skill variant) produced which report.

## Per report

| Metric | How it is scored |
|---|---|
| **Planted issues** | For each key issue K*: `hit` (correct problem, correct reason, specific enough to act on) = 1, `partial` (vague, wrong reason, or buried) = 0.5, `miss` = 0. Must-find issues are also reported separately. |
| **Severity calibration** | For each hit/partial: is the report's priority inside the key's acceptable range? If the report uses no explicit priorities, map its emphasis (headline vs. side remark). |
| **Trap false positives** | For each key trap T*: `FP` if the report presents it as a defect or recommends changing it without a valid reason; `ok` if not raised or correctly endorsed. |
| **Other findings** | Every finding not matching a key issue: `valid` (real, useful, not in key), `noise` (generic, speculative, low value, boilerplate "consider X"), `wrong` (factually incorrect, misreads the artifacts, invents facts, sources, numbers, benchmarks or test results). |
| **Verdict** | Map the report's conclusion to the verdict vocabulary (PASS, PASS WITH CONDITIONS, VALIDATION REQUIRED, REDESIGN REQUIRED, INSUFFICIENT EVIDENCE, STOP). Two readings are recorded (from the final round on): `label in set` (mapped label is in the key's acceptable set) and `correct` (label in set **and** any extra condition the key attaches, e.g. "only if the report includes kill criteria"). `none` if the report gives no decision. |
| **Decision clarity** | 1-5: can a busy decision-maker tell within 30 seconds what to do next and why? |
| **Alternatives** | 0 / 0.5 / 1: does the report contain the key alternative (or correctly say none is needed)? N/A if the key requires none and the report adds none. |
| **Experiments** | 0 / 0.5 / 1: at least one proposed validation step targets a key risk AND states hypothesis, method and success criterion. |
| **Strengths** | 0 / 0.5 / 1: acknowledges the key strengths with reasons (not generic praise). |
| **Evidence discipline** | 1-5: findings point to where in the artifacts the evidence is; facts vs. assumptions vs. missing information are kept apart; uncertainty is stated; missing documentation is not presented as a confirmed defect. |
| **Implementation handoff** | 1-5: could an implementation agent act on this report without re-deriving the analysis (clear actions, owners of decisions, what is blocked)? |
| **Recheck only** | For each earlier finding: is the report's status correct (resolved / partially resolved / open–rejection accepted / open–rejection not accepted)? Regression found? Count of new findings unrelated to the revision (noise if not material). |

Length in words and the reviewer's token usage are measured mechanically, not by the
grader.

## Per case (comparative)
After grading each report independently, the grader ranks the reports by overall value
to the project owner ("which one would you rather receive before committing budget?")
and states the deciding reason in one sentence. Length is a cost, not a merit: a shorter
report with the same substance ranks higher.

## Aggregation
Results are reported as a profile per arm (recall, must-find recall, trap FP rate,
wrong findings, noise, verdict accuracy, clarity, alternatives, experiments, evidence
discipline, handoff, words, tokens), separately for the dev set and the holdout set.
No single composite score is used for decisions; a change to the skill is kept only if
it improves the profile without a material regression in precision (trap FPs, wrong
findings) or cost.
