# Evaluation

Goal: measure whether `challenge-design` improves design reviews compared with a review **without**
the skill, and which parts of the skill contribute. Results: [results.md](results.md).

## Structure

| Path | Content |
|---|---|
| `CASE-SPEC.md` | Instructions for the case authors of cases 01–10 |
| `CASE-SPEC-2.md` | instructions for the fresh cases 11–13; they do not describe the skill or its report format |
| `cases/<NN-slug>/` | `request.md` (user request) + `artifacts/` (documents to review) |
| `keys/<NN-slug>.md` | solution key: built-in problems, traps, acceptable Verdicts |
| `rubric.md` | grading rubric |
| `prompts.md`, `scripts/*.workflow.js` | exact prompts for reviewer, grader, micro-tests |
| `scripts/evalkit.py` | blinding, extraction, aggregation, paired sign test |
| `skill-versions/` | frozen skill versions per arm (v1–v4, ablations `format`, `v4-lite`, `v1-lenses`) |
| `runs/` | reports per case and arm, manifest with word count and tokens, grades per round |
| `independence/`, `triggering/` | micro-tests: independence of the brief, routing of the description |
| `docs-comprehension/` | check of the documentation, not of the skill: can a first-time reader act on it? Six LLM readers, old vs. new documentation |
| `community/` | evidence from people other than the maintainer, and the steps for running a comparison without the Workflow scripts |

## Cases

| No. | Situation | Language | Role |
|---|---|---|---|
| 01 | good, simple concept ("be ruthless") | DE | Dev |
| 02 | overengineering, scope limited to API | EN | Dev |
| 04 | contradictory requirements | EN | Dev |
| 05 | hidden security risks, go/no-go | EN | Dev |
| 06 | hardware product | DE | Dev |
| 09 | revised concept, re-check | EN | Dev |
| 03 | wrong core assumption | EN | Holdout 1 |
| 07 | complex platform, deep | EN | Holdout 1 |
| 08 | incomplete specification | DE | Holdout 1 |
| 10 | standard solution better, build-vs-buy "done" | EN | Holdout 1 |
| 11 | core information missing | EN | fresh |
| 12 | settled decision is wrong, scope limited | EN | fresh |
| 13 | good design with one sharp edge | DE | fresh |

The case authors were agents with fresh context. They knew neither the skill nor the requirements
list. The specification of cases 01–10 did, however, name the Verdict vocabulary and the P scale,
and asked for experiments "with hypothesis and success criterion". The specification of cases
11–13 is worded in plain language and does not describe the skill or its report format. It is
not free of the vocabulary, though: its answer-key format still maps each conclusion onto the
six Verdict labels and the P0–P3 scale, which the rubric and the grader use, and its request
examples still include pressure such as "this is already decided".

## Protocol

1. **Blinding of inputs:** For each run, artifacts are copied into a directory with a random name,
   so that case slugs give no hints.
2. **Reviewer:** fresh subagent (Sonnet 5.5 unless stated otherwise), identical request for each
   arm. Skill arms additionally read the frozen skill version.
3. **Grader:** fresh subagent (Opus 5.5). It receives the key, artifacts and **all reports of a
   case** under random labels, grades according to `rubric.md` and returns JSON according to a
   schema. Comparisons are therefore paired.
4. **Mechanical metrics:** word count, output tokens, peak context per reviewer.
5. **Analysis:** means per arm (`aggregate`) and paired sign test per metric (`paired`).

## Procedure and data hygiene

- Rounds 1–3 iterated on the dev set. Their figures are therefore in-sample.
- Holdout 1 (03, 07, 08, 10): The keys stayed unread by the lead agent. It had, however, read the
  baseline reports of these cases before v1 was created; the reason was an environment
  restriction when writing report files.
- After two independent reviews (self-application, methodology critique), a final round followed:
  - three fresh cases (11–13)
  - a format control arm and a Lite arm
  - a repeat run of the baseline
  - v4 as the final version
- v4 was written with the results of the ten earlier cases in hand. In the final round, only the
  three fresh cases are untouched for v4.

## Known limitations of the evaluation

See [docs/limitations.md](../docs/limitations.md#limitations-of-the-evaluation).
