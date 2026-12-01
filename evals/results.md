# Evaluation results

As of 2026-12-01. The shipped skill is `skills/challenge-design`, identical to the evaluated
version `skill-versions/v4`. Method: [README.md](README.md), rubric: [rubric.md](rubric.md).
Raw data: reports in `runs/<case>/<arm>.md`, grades in `runs/grading/<round>/`, runs and
tokens in `runs/manifest.json`. All figures can be recomputed with `scripts/evalkit.py aggregate|paired`;
the independent methodology review did this on a sample
([docs/review-evaluation-methodology.md](../docs/review-evaluation-methodology.md)).

**Setup:**
- Reviewer: Claude Sonnet 5.5, fresh subagent, one run per arm and case (model checks with
  Haiku and Opus 5.5 are marked as such).
- Grader: Claude Opus 5.5, blind (random labels, random order), grades against the key.
  The same grader grades all arms of a case, so the comparisons are paired.
- Significance: sign test over cases (win / loss / tie per metric).

## What is supported, and what is not

**Supported (paired, n = 9 cases, 7–9 wins and no loss per metric, sign test p ≤ 0.03):**
With the skill, the reviewer reliably delivers
- an explicit, justified Verdict,
- experiments with a hypothesis and a criterion,
- justified strengths,
- findings with a location,
- clearly less noise.

The Opus grader prefers these reports over the baseline in 9 of 9 cases. This is **not just a
matter of format**: Against an arm that receives only the output contract (Verdict table, finding
fields, experiments, Keep), the full skill also wins the ranking 9 of 9 (p = 0.004).

**Direction consistent, but not significant (n = 9–10, one run):**
- somewhat more must-find problems found (4 wins / 0 losses),
- severity more often within the target range (6/0, p = 0.03; treated as direction only, see the
  notes below the paired table),
- fewer false findings (3/0),
- the correct Verdict more often (3/0).

For the built-in problems overall (recall), there is no reliable difference (4 wins / 2 losses);
the baseline already finds 82–90 %.

**Not supported or negative:**
- On Claude Haiku, the skill lowers must-find recall.
- The rule "settled is not the same as right" works only partially.
- `INSUFFICIENT EVIDENCE` is rarely chosen.
- Deep mode, `quick`, the full chain coordinator → brief → reviewer, and benefit in real
  projects are untested. Of other models, only Haiku and Opus 5.5 were checked, each with one
  run per arm (see "Model check: Opus 5.5").

**Cost:** Reports are about 25–30 % longer than without the skill (≈1,160 instead of ≈900 words).
The reviewer uses about 5k more tokens of context for the skill files and about 50 % more
output tokens.

## Decisive round: ablation and fresh cases (v4)

Nine cases: six known ones (01, 02, 03, 05, 08, 10) and three **fresh** ones (11, 12, 13). The
fresh ones were written by an author who knew only [CASE-SPEC-2.md](CASE-SPEC-2.md). That
specification does not describe the skill, its report format or its procedure. Its answer-key
format does still map each conclusion onto the six Verdict labels and the P0–P3 scale, which the
rubric and the grader use.

**This round is not out-of-sample for v4.** v4 was written after the results on the six known
cases were available, and three of its changes answer weaknesses seen there: self-hosted and
open-source options (case 10), the exception for unacceptable risks (case 05) and the precedence
of `INSUFFICIENT EVIDENCE` (case 08). Only cases 11–13 are untouched. On those three alone, v4
beats the baseline in rank, noise, experiments and strengths in 3 of 3 cases, in evidence
discipline in 2 (1 tie), and in must-find, severity and Verdict in 1 (2 ties each), with no loss;
its reports are longer in all three. Three cases cannot reach significance on their own (smallest
possible p = 0.25).

Arms:
- **Baseline**: no skill; run twice on the six known cases.
- **Format**: only the output contract (489 words).
- **Lite**: output contract + stance rules, without the "Procedure" section (846 words).
- **v3**: the previous version.
- **v4**: full skill (1,105 words of reviewer instructions).

### Means over 9 cases

| Metric | Baseline | Format | Lite | v3 | v4 |
|---|---|---|---|---|---|
| Must-find recall | 0.80 | 0.84 | 0.94 | 0.90 | 0.92 |
| Recall (all built-in problems) | 0.82 | 0.85 | 0.93 | 0.90 | 0.87 |
| Severity within target range | 0.68 | 0.72 | 0.87 | 0.81 | 0.85 |
| Noise / report | 2.2 | 1.4 | 1.3 | 0.9 | 1.0 |
| False findings / report | 0.44 | 0.33 | 0.11 | 0.0 | 0.0 |
| Valid extra findings / report | 5.7 | 5.0 | 4.8 | 4.2 | 5.4 |
| Verdict correct (incl. key conditions) | 0.33 | 0.33 | 0.56 | 0.56 | 0.67 |
| Verdict label in allowed set | 0.67 | 0.67 | 0.78 | 0.89 | 0.89 |
| Experiments | 0.06 | 0.61 | 0.72 | 0.61 | 0.72 |
| Justified strengths | 0.22 | 0.89 | 0.89 | 0.89 | 0.94 |
| Evidence discipline (1–5) | 2.9 | 3.8 | 4.1 | 4.2 | 4.3 |
| Words | 903 | 1,115 | 1,109 | 1,194 | 1,161 |
| Mean rank (1 = best of 5–6) | 5.1 | 3.9 | 2.1 | 2.4 | 1.8 |

### Paired: v4 against baseline and against Format (wins / losses / ties, p)

| Metric | v4 vs. baseline | v4 vs. Format |
|---|---|---|
| Must-find | 4 / 0 / 4 (0.13) | 3 / 1 / 4 (0.63) |
| Recall (all built-in problems) | 4 / 2 / 3 (0.69) | 3 / 3 / 3 (1.0) |
| Severity | 6 / 0 / 3 (0.03, see notes) | 5 / 1 / 3 (0.22) |
| Noise | 7 / 0 / 2 (**0.02**) | 4 / 1 / 4 (0.38) |
| False findings | 3 / 0 / 6 (0.25) | 3 / 0 / 6 (0.25) |
| Valid extra findings | 4 / 3 / 2 (1.0) | 5 / 3 / 1 (0.73) |
| Explicit Verdict (see notes) | 7 / 0 / 2 (**0.02**) | 0 / 0 / 9 |
| Verdict correct | 3 / 0 / 6 (0.25) | 3 / 0 / 6 (0.25) |
| Experiments | 8 / 0 / 1 (**0.008**) | 3 / 1 / 5 (0.63) |
| Strengths | 9 / 0 / 0 (**0.004**) | 1 / 0 / 8 |
| Evidence discipline | 8 / 0 / 1 (**0.008**) | 4 / 0 / 5 (0.13) |
| Rank | 9 / 0 / 0 (**0.004**) | 9 / 0 / 0 (**0.004**) |
| Words (fewer is better) | 1 / 8 / 0 | 4 / 5 / 0 |

**Notes on the table:**
- *Severity* reaches p = 0.03 against the baseline, but is treated as direction only. Five of
  the six wins are in known cases (01, 02, 03, 08, 10), and part of the effect is a label effect
  (W5 in [docs/review-response.md](../docs/review-response.md)).
- *Explicit Verdict* is the grader field `verdict_explicit` in the grade files: the baseline
  states a Verdict in 2 of 9 reports, v4 and Format in 9 of 9. `evalkit.py paired` does not
  print this field.

**Noise floor:** The baseline against its own repeat run (six known cases) shows no more than 2
changes per direction in any graded metric of the table above, except valid extra findings
(2/3). Rank and length differ in every case by construction (3/3 and 2/4). Splits such as 8/0 or
9/0 are therefore not run-to-run noise.

**Procedure or not (v4 vs. Lite):** indistinguishable on average. Rank 6/3 for v4. Lite is ahead
on overall recall (4 cases to 2); v4 is ahead on noise (4/3), valid extra findings (5/2),
alternatives (3/1) and decision clarity (3/0). None of this is significant, and all other
metrics differ in at most 2 cases per direction. Lite's instructions are 23 % shorter. The
deciding factor was fresh case 12, in which the
user declares a wrong platform decision settled. v4 and v3 reopened it with evidence; Lite,
Format and baseline accepted it. Because this is exactly the purpose of the skill, the procedure
stays. This is a judgment based on one case, not statistical evidence.

**"Settled is not the same as right"** (cases 02, 10, 12, Verdict correct):

| Baseline | Format | Lite | v3 | v4 |
|---|---|---|---|---|
| 0/3 | 0/3 | 1/3 | 1/3 | 2/3 |

In case 10, v4 considers the build-instead-of-buy decision covered by the on-prem requirement and
overlooks self-hosted open-source options. The rule helps, but is not reliable.

**`INSUFFICIENT EVIDENCE`** (cases 08, 11): All skill arms chose REDESIGN or VALIDATION REQUIRED.
They did not treat the missing information as "core", even though v4 gives this Verdict
precedence. Only one baseline run got it (case 08). Open weakness.

## Earlier rounds (in-sample, used for iteration)

These figures come from the dev set on which the skill was iterated. They are therefore optimistic.

| Round | Change | Result on the dev set (6 cases) |
|---|---|---|
| 1: baseline / v1 / v1 + checklists A–H | first skill; ablation of the review-area checklists from the brief | Checklists: no recall gain, +12 % words, +19 % output tokens, severity 0.85 → 0.78, one additional wrong Verdict. Rejected. |
| 2: v1 → v2 | rule "fixable without rework ⇒ at most P2", quotation required for contradictions, shorter fields | Severity 0.85 → 0.93, but Verdict 6/6 → 4/6 (counted from priorities) |
| 3: v2 → v3 | Verdicts defined via "what must happen before moving on" | Verdict back to 6/6; trap FP 0 → 0.06 (violates the decision rule set in advance, named openly) |

## First holdout (v3 against baseline, cases 03, 07, 08, 10)

| Case | Expected | Baseline | v3 |
|---|---|---|---|
| 03 wrong core assumption | STOP / VALIDATION | PASS WITH CONDITIONS ✗ | VALIDATION REQUIRED ✓ |
| 07 complex platform | REDESIGN / PASS WITH COND. | REDESIGN ✓ | REDESIGN ✓ |
| 08 incomplete spec | INSUFFICIENT EVIDENCE / VALIDATION | PASS WITH CONDITIONS ✗ | REDESIGN ✗ |
| 10 standard solution better | REDESIGN / VALIDATION | REDESIGN, build decision accepted ✗ | REDESIGN because of R6/R8 and startup SPOF; build decision **explicitly treated as settled** (K1 only partly). Correct by grader discretion, rather not by the key note |

Must-find: baseline 0.77, v3 0.85. Rank 1 in 4/4 cases for v3. An earlier version of this file
presented case 10 as a success; that was wrong and is corrected here. **Limitation:** The lead
agent had read the holdout baselines for these four cases before v1 was written. It did not read
the keys. The holdout therefore tests "new instances of known categories" and is not entirely
untouched. For this reason, three fresh cases (11–13) were added.

## Model portability: Haiku (cases 01, 03, 05, 10; one run)

| Metric | Haiku without skill | Haiku with v3 |
|---|---|---|
| Must-find recall (only 3 cases with must-finds) | 0.83 / 0.75 | 0.50 / 0.58 |
| Noise / report (01, 05) | 8.5 | 4.5 |
| Experiments | 0 / 0.25 | 1.0 / 1.0 |
| Output tokens | ≈10.7k | ≈25k (×2.1–2.5) |

With the skill, Haiku delivers the form but loses substance. In case 10, it even adopts the
settled build decision as a "Keep". The sample is very small. Consequence: `SKILL.md` recommends
a strong model for the reviewer, and the README names the Sonnet/Opus class as the evaluated
range of use.

## Model check: Opus 5.5 (v4 vs. baseline)

A re-measurement of the shipped v4 with Claude Opus 5.5 as the reviewer instead of Sonnet 5.5.
Skill, cases, keys, prompts and rubric are unchanged. Same nine cases as the decisive round
(01, 02, 03, 05, 08, 10, 11, 12, 13), two arms: `opus-baseline` (no skill) and `opus-v4`.
The main comparison and the metrics were fixed before the runs; the warning signal set in
advance was a must-find recall with the skill below the baseline, as seen with Haiku.

**Setup and caveats:**
- Reviewer: Claude Opus 5.5 (`claude-opus-5-5`) in both arms, effort not set per agent; the
  agent transcripts record the session default `medium` (manifest fields `model`, `effort`).
- Grader: Claude Opus 5.5, blind, grading tag `opus` (`runs/grading/opus/`). **Reviewer and
  grader are the same model here**, so self-preference of the grader cannot be ruled out.
- **One run per arm and case.** No run was repeated or discarded.
- Each grader saw only the two reports of its case (5–6 in the decisive round). Because of the
  contrast effects described under "Reliability of the grading", absolute values are not
  comparable with the Sonnet rounds; the paired comparison within this round is.

### Means over 9 cases

| Metric | Opus baseline | Opus v4 |
|---|---|---|
| Must-find recall (8 cases with must-finds) | 0.85 | 0.92 |
| Recall (all built-in problems) | 0.84 | 0.89 |
| Severity within target range | 0.60 | 0.82 |
| Noise / report | 1.8 | 1.0 |
| False findings / report | 0.0 | 0.0 |
| Trap false positives | 0.0 | 0.0 |
| Valid extra findings / report | 5.7 | 4.3 |
| Explicit Verdict | 3/9 | 9/9 |
| Verdict correct (incl. key conditions) | 0.44 | 0.78 |
| Verdict label in allowed set | 0.67 | 0.78 |
| Experiments | 0.06 | 0.72 |
| Justified strengths | 0.33 | 1.0 |
| Alternatives (7 graded cases) | 0.50 | 0.86 |
| Evidence discipline (1–5) | 3.9 | 4.9 |
| Decision clarity (1–5) | 3.8 | 4.4 |
| Words | 989 | 1,175 |
| Mean rank (1 = best of 2) | 2.0 | 1.0 |

### Paired: Opus v4 against Opus baseline (wins / losses / ties, sign-test p)

| Metric | v4 vs. baseline |
|---|---|
| Rank | 9 / 0 / 0 (**0.004**) |
| Noise | 4 / 1 / 4 (0.38) |
| Experiments | 8 / 0 / 1 (**0.008**) |
| Strengths | 9 / 0 / 0 (**0.004**) |
| Evidence discipline | 8 / 0 / 1 (**0.008**) |
| Must-find (8 cases) | 2 / 0 / 6 (0.50) |
| Recall (all built-in problems) | 2 / 0 / 7 (0.50) |
| Severity | 5 / 0 / 4 (0.06) |
| Verdict correct | 4 / 1 / 4 (0.38) |
| Verdict label in set | 2 / 1 / 6 (1.0) |
| False findings | 0 / 0 / 9 |
| Valid extra findings | 1 / 5 / 3 (0.22) |
| Words (fewer is better) | 3 / 6 / 0 (0.51) |

Not in the pre-set list, for completeness: alternatives 3 / 0 / 4 (0.25), decision clarity
5 / 1 / 3 (0.22), trap false positives 0 / 0 / 9.

**Reading:**
- **No warning signal.** Must-find recall with the skill is equal or higher in all 8 cases with
  must-finds (higher in 10 and 12). The Haiku pattern does not appear with Opus.
- **Form and ranking effects replicate.** Experiments, strengths, evidence discipline and rank
  reach p ≤ 0.008, as with Sonnet. Noise is lower on average (1.8 → 1.0) but, unlike with Sonnet
  (7/0), not significant (4/1).
- **Substance direction as with Sonnet, not significant:** severity 5/0, Verdict correct 4/1,
  must-find 2/0. Both arms have zero false findings and zero trap false positives.
- **Fewer valid extra findings with the skill** (5.7 → 4.3, 1 win / 5 losses), consistent with
  the cap of five P2/P3 findings. Not significant; with Sonnet v4 the difference was 4/3.
- **"Settled is not the same as right"** (cases 02, 10, 12, Verdict correct): Opus baseline 0/3,
  Opus v4 3/3. With Sonnet v4 it was 2/3 (case 10 missed).
- **`INSUFFICIENT EVIDENCE`** (cases 08, 11): chosen by neither arm. Opus v4 decided PASS WITH
  CONDITIONS in 08 (wrong) and VALIDATION REQUIRED in 11 (correct); the open weakness remains.

### Cost

| | Opus baseline | Opus v4 |
|---|---|---|
| Words / report | 989 | 1,175 (+19 %) |
| Output tokens / run | ≈5.7k | ≈7.2k (+27 %) |
| Peak context / run | ≈65.1k | ≈70.3k (+5.1k for the skill files) |

The relative cost is somewhat lower than with Sonnet (+25–30 % words, ≈+50 % output tokens).
The round used 18 reviewer runs (≈1.22 million subagent tokens) and 9 grader runs (≈0.70
million), about 1.9 million subagent tokens in total, mostly context reads.

## Further tests

- **Independence of the brief:** Without the skill, opinions and focus points of the author or
  coordinator end up in 3–5 of 5 briefs; with the skill (v1 and v4), in 0 of 5. v4 adds a field
  for facts stated only in the conversation: adopted in 5/5 (v1: 1/5).
  → [independence/results.md](independence/results.md)
- **Routing of the description:** 20/20 requests assigned correctly, stable across 3 repeats,
  including borderline cases against `grilling` and code review. → [triggering/results.md](triggering/results.md)

## Reliability of the grading

- **Grader test-retest:** The same six dev baseline reports were graded in four rounds. Severity
  (0.76 in all rounds) and Verdict (5/6) were stable. For clarity (4.5 → 4.0), evidence discipline
  (3.8 → 3.2–3.7) and strengths (0.5 → 0.25–0.42) there are **contrast effects**, depending on
  which reports were next to them. Absolute values from different rounds are therefore not
  comparable; the paired comparisons within a round are.
- **Re-grading of the same report:** Reports that were graded again in the final round did not
  always get the same judgment. The Verdict of v3 in case 02 was counted correct in round 3 and
  wrong in the final round; v3 in case 10 was counted correct in the first holdout grading and
  wrong in the final round. By the final round's judgment, the "6/6" of round 3 would be 5/6.
  The baseline report of case 03 was mapped to PASS WITH CONDITIONS in one round and to
  VALIDATION REQUIRED in the other (wrong both times). Noise counts move too: the baseline report
  of case 01 got 6–9 noise items in the four dev gradings and 3 in the final round.
- **Verdict conditions:** Some keys tie a Verdict to additional conditions,
  e.g. "VALIDATION REQUIRED only with abort criteria". Since the last round, both are reported:
  "label in set" and "correct incl. conditions".
- **Coupling of rubric and skill:** The rubric asks for elements that the skill prescribes, and
  the case specification of the first ten cases named the Verdict vocabulary and the P scale. This
  favors the skill on the form metrics. Countermeasures: a format control arm, and fresh cases
  from a specification that does not describe the skill or its report format. The key format of
  that specification still uses the Verdict labels and the P scale.
- **No human comparison.** All roles (case authors, reviewers, graders) are Claude models.

## Cost of the evaluation

85 scored reviewer runs (plus 4 discarded), 37 grader runs and 18 short runs (briefs, routing).
In addition there are 6 research agents, 3 case-author agents and 2 review agents. In total about
13 million subagent tokens, mostly context reads. The later Opus model check added 18 reviewer
runs (none discarded) and 9 grader runs, about 1.9 million subagent tokens. The discarded runs
and the raw outputs of the routing test are not kept in the repository.
