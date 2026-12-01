# Community evidence

Results from people other than the maintainer: runs on other models and agents, repeats, new
cases, human grading, workflows with other skills. Results against the skill are listed the same
way as results for it.

## Ledger

| Date | Who | What was tested | Setup | Result | Files |
|---|---|---|---|---|---|
| | | nothing yet | | | |

The maintainer adds the row when a result comes in. Field reports from real projects are not
listed one by one. They are the issues labelled
[`field-report`](https://github.com/LordTimber/challenge-design-skill/issues?q=label%3Afield-report);
each release summarizes them in [docs/limitations.md](../../docs/limitations.md).

## How to run a comparison

The project's own rounds ran as Workflow scripts inside Claude Code
([prompts.md](../prompts.md)). You do not need them, and you do not need `evalkit.py`: every part
of it reads or writes `evals/runs/`, so it does not work on a contribution. What matters is that
both arms get the same request, each run starts without knowledge of the case, and the reports
are saved unchanged.

### 1. Pick cases and arms

Cases are in `../cases/<case>/`. For a repeat that can be compared with the published results,
use cases from the final round: 01, 02, 03, 05, 08, 10, 11, 12, 13. Case 09 is a re-check with
its own grading field, and case 07 is written for depth `deep`.

The usual arms are `baseline` (no skill) and one skill version: `../skill-versions/v4` is the
shipped 0.4.0, or use your changed copy.

The case names say what kind of problem a case holds. That is fine for you as the one who runs
it. Do not read `../keys/` before all runs are done, whoever grades.

### 2. Prepare each run

For each case and arm, make one run directory **outside your clone**, with a name that says
nothing about the case or the arm:

```
<run-dir>/artifacts/   copy of ../cases/<case>/artifacts/
<run-dir>/skill/       skill arms only: copy of the skill folder, so that <run-dir>/skill/SKILL.md exists
```

Run both arms where `challenge-design` is **not installed**, or is disabled. Otherwise the
baseline sees the skill's name and description. If you cannot avoid that, list it as a deviation.

### 3. Run the reviewer

Take the prompt from the `prompt` function in
[review.workflow.js](../scripts/review.workflow.js). `${dir}` is your run directory and
`${r.request}` is the content of the case's `request.md`. The paragraph `SKILL_PARA` goes in
front for skill arms only. Change nothing else between arms: same model, same effort, same tools.

Start each run in a fresh context and save the final answer unchanged as
`runs/<case>/<arm>.md`, with `<case>` as the full directory name. The prompt tells the reviewer to
write no files, so the text has to be saved from outside:

- Safest: your agent's non-interactive mode (for example `claude -p`), with its output written
  straight to the file.
- A subagent that returns its answer to a lead agent also works. The text then passes through
  the lead, which may re-indent or retype it. List that as a deviation.

Count the words of each report.

### 4. Grade

One of three ways:

- **LLM grader.** A fresh context per case, on the strongest model you have; the same model as
  the reviewer is acceptable if you say so.
  - Copy the reports of one case into a working directory as `R1.md`, `R2.md`, … in random order
    and note which label is which arm.
  - Take the prompt from [grade.workflow.js](../scripts/grade.workflow.js): `${args.repo}` is
    your clone, `${it.key}` is `../keys/<case>.md`, `${it.artifacts}` and `${it.request}` are the
    case's files, and `${it.reports}` are the paths of the `R*.md` files.
  - The Workflow tool enforces the output format, a plain prompt does not. So append: "Return
    only one JSON object that matches this JSON schema:" followed by the `REPORT` and `SCHEMA`
    definitions from the same script.
- **Human.** The same [rubric](../rubric.md) and key, with the same blinding: let a script or
  another person shuffle the reports.
- **Not graded.** The raw reports alone are still useful. Say that they are ungraded.

### 5. Write down what you saw

Include where the skill did worse or made no difference. A small sample is fine if it is
labelled: three cases with one run each show a direction, not an effect. If you cannot see the
model ID or the reasoning effort of a run, write "not visible" rather than guessing. Outside
Claude Code, note whether the reviewer ran as a subagent that did not see the conversation
([installation](../../docs/installation.md)).

## What to submit

Either a pull request that adds the directory below, or an
[evaluation issue](https://github.com/LordTimber/challenge-design-skill/issues/new?template=evaluation.yml)
that links to the same files in your own public repository or gist. One of the two is enough.

`evals/community/<YYYY-MM-DD>-<handle>-<topic>/`:

| Path | Content |
|---|---|
| `README.md` | what was tested, skill version or commit, agent, model, effort, cases, arms, how it was graded, deviations from the steps above, word counts, the result in a few lines |
| `runs/<case>/<arm>.md` | the raw reports, unchanged |
| `grades/<case>.json`, `grades/blind-map.json` | the grader's JSON or your grading table per case, and which label was which arm |
| `cases/<slug>/`, `keys/<slug>.md` | only for new cases: `request.md`, `artifacts/` and the key, in the format of [CASE-SPEC-2.md](../CASE-SPEC-2.md) |

Rules:

- Only synthetic material, or material you wrote yourself and may publish under the MIT license.
- Do not change `evals/runs/`, `evals/cases/` or `evals/keys/`. They are the record of the
  project's own rounds.
- A case that is public can no longer serve as an untouched test for later skill versions. If you
  would rather keep yours unpublished, submit the results without the case and say so.

These steps were tried once before publication: a fresh Claude agent in Claude Code, with only
the repository, completed a three-case comparison without help. The steps above include what it
had to guess. On any other agent they are untried; if a step does not work there, that is worth
an issue.
