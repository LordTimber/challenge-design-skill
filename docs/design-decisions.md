# Design decisions and questioning the brief

Each decision names its basis:
- **E**: own measurement that isolates exactly this component ([evals/results.md](../evals/results.md))
- **E-package**: measured only as part of the whole skill
- **L**: literature or third-party evaluation ([gap-analysis.md](gap-analysis.md))
- **U**: judgment without measurement

Sample sizes are small (n = 6–10, one run per arm). "Direction" means: consistent, but not
significant. Figures for v4 come from the final round of nine cases; v4 was written with the
results of six of them in hand, so only the three fresh cases are untouched for it.

## The most important finding up front

The brief implicitly optimizes for **completeness**: eight review areas, five alternatives, six
pre-mortem categories, twelve report sections and eleven fields per finding. But the baseline
(Sonnet without skill) already finds 82–90% of the built-in problems. The real trouble is
elsewhere:
- There is no clear verdict.
- Experiments with a criterion and reasoned strengths are almost always missing.
- Noise appears, especially under "be ruthless" pressure: 15 items for the good concept, of
  which 6–9 were rated as noise in the four dev gradings (3 in the final round, where the same
  report sat next to different ones).
- Decisions the user declared settled are accepted (0/3 correct).

The skill therefore aims at **decision quality and calibration**, not at more review points.
The measurement shows: a pure format contract captures a large part of the form gains. But the
full skill is also ahead of this format arm in 9 of 9 cases. **E**

## Decisions

| # | Brief (proposal) | Implementation | Basis |
|---|---|---|---|
| 1 | New skill, reuse preferred | Standalone skill; mechanisms adopted, neither code nor text | **L**: no candidate meets the requirements; extending inherits heavy coupling |
| 2 | Separate agent with fresh context | Two roles in two files: `SKILL.md` coordinates, `reviewer.md` reviews | **U**, context efficiency |
| 3 | Do not influence the reviewer with opinions | Brief as a **recipe with fixed fields**, including "facts only from the conversation, verbatim" | **E**: opinion leaks 0/5 instead of 3–5/5; facts adopted 5/5 (v1 without the field: 1/5). **L**: sycophancy, anchoring |
| 4 | Five modes: Quick, Standard, Deep, Gate, Recheck | **Three depths** plus a **re-check procedure**; "gate" is the verdict every review delivers | **U**. Re-check: correct, but the baseline was just as good in the only re-check case. `quick` and `deep` untested |
| 5 | Eight review areas A–H as checklists | One line with lenses: check the relevant ones, skip the rest | **E** (direction, n = 6): checklists without recall gain, +12% words, +19% output tokens. **L**: scenario reading beats checklists (Porter et al. 1995) |
| 6 | Report with 12 mandatory sections | 6–7 sections, empty ones omitted, verdict first | **E-package**: less noise (7/0), higher clarity; no individual test |
| 7 | Assumptions, alternatives, pre-mortem as separate report parts | As **working steps** (section "Procedure"); in the report only if they yield a finding, experiment or better alternative | **E** (n = 9): procedure vs. no procedure indistinguishable on average. Kept because only with the procedure was the fresh "settled-but-wrong" case solved (n = 1, **U**). **L**: pre-mortem produces more reasons, not demonstrably more correct ones |
| 8 | Examine at least five alternatives | Always check: do not build or use what exists (incl. self-hosted/open source), much smaller, different; report only if better | **E-package**: alternatives score 0.7 → 0.8–1.0 |
| 9 | 11 fields per finding | P0/P1: ID, priority, confidence, category, evidence, impact, action, validation; P2/P3 one line, at most five | **E-package**: evidence discipline 2.9 → 4.3 (8/0). Possible cost: fewer valid extra findings (v3 on the first ten cases: 6.1 → 4.7; v4 in the final round: 5.7 → 5.4, not measurable) |
| 10 | Priority and confidence separate | Adopted, plus an observable criterion: what can be fixed without rework is at most P2, **except** for unacceptable risk (security, safety, legal, data loss) | **E** (in-sample): severity 0.85 → 0.93 (v1 → v2); exception added in v4 after self-review. Final round (6 known + 3 fresh cases): 6/0 vs. baseline, five of the six wins in known cases |
| 11 | Six verdicts, no scores | Adopted; defined by "what must happen before it goes on?"; `INSUFFICIENT EVIDENCE` takes precedence | **E** (in-sample): counting rules led to wrong verdicts in v2. Precedence rule measured as **ineffective** (cases 08, 11) |
| 12 | Respect the user's scope | "Settled is not the same as right": the scope is fully reviewed; P0/P1 outside it are reported once and count toward the verdict | **E**: baseline 0/3, format 0/3, v4 2/3 correct; **not reliable** (case 10 fails) |
| 13 | Avoid sycophancy and artificial criticism | The tone of the request changes neither the bar nor the number of findings; no quotas; "no material issues" is valid | **E-package**: noise 2.2 → 1.0 |
| 14 | Avoid hallucinations | Verify step; an alleged contradiction needs both quotes | **E-package**, direction: false findings 0.44 → 0.0 (3/0, n.s.) |
| 15 | Cross-model criticism | Optional, `deep` only: second reviewer, reports **not merged**, the stricter verdict applies; third-party provider only with consent | **L**; **untested** |
| 16 | Iterative process, no endless loops | At most two re-checks, then the human decides; a rejection counts only with evidence | **L**: rebuttal with source citations produces the strongest sycophancy (Fanous et al. 2025); **U** |
| 17 | Read-only, optional storage | Adopted; register template only when storing | Requirement |
| 18 | Precise description, delimitation | Triggers only, no description of the procedure; negative delimitation | **E** (approximation): routing 20/20, 3× stable |
| 19 | Standard step in the workflow | **Opt-in and risk-driven** | **L**: superpowers removed spec reviews without measurable benefit |
| 20 | No specific model | Formally portable; a strong reviewer is recommended | **E**: on Haiku, must-find recall drops with the skill (n = 3) |

## What was deliberately dropped from the brief

- **Gate as a mode:** It is identical to the verdict of every review.
- **Mandatory sections for pre-mortem, assumptions and alternatives:** They remain thinking
  steps, but without an obligation to fill them.
- **Domain checklists A–H:** measured and rejected.
- **Effort estimate as a mandatory field:** only as "rough cost" for experiments.
- **Nine-step iteration process:** condensed into three rules.

## What the independent reviews changed

See [review-response.md](review-response.md).
