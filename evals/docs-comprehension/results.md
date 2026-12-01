# Can a first-time reader act on the documentation?

As of 2026-12-01. This is a small check of the documentation, not of the skill.

**Question:** Can a reader who has never used `challenge-design` choose a workflow, pick a depth,
interpret a report and name the next action, from the documentation alone?

## Setup

- **Questions:** [questions.md](questions.md), 15 scenario questions: workflow choice (1–3, 13),
  depth (4, 5), reading a report (6, 11), next action per verdict (7, 8, 15), disagreements and
  re-check (9, 10), experiments (12), handoff (14).
- **Key:** [key.md](key.md), written before the readers ran.
- **Readers:** six fresh subagents, each told to act as a developer who has just found the
  skill, to use only the files in its folder, and to answer "not stated" instead of guessing.
  - *New:* the rewritten `README.md`, `docs/guide.md`, `docs/workflows.md`,
    `docs/installation.md`, `docs/limitations.md` and `examples/`.
  - *Old:* the previous `README.md` (commit `7ea1cea`), `docs/limitations.md` and `examples/` as
    they were.
  - One reader per model and arm: Claude Sonnet, Opus and Haiku.
  - The skill files themselves (`SKILL.md`, `reviewer.md`) were in neither folder.
- **Grader:** one Claude Opus subagent, blind to the arm. It got the key and the answers with
  the "Source:" lines and the feedback sections removed, under neutral labels R1–R6. An element
  that a reader marked as their own guess counted as not contained.
- Raw answers with the readers' feedback: [answers/](answers/). Labels: R1 new/Sonnet, R2
  old/Haiku, R3 old/Sonnet, R4 new/Opus, R5 new/Haiku, R6 old/Opus. Local temp paths in the
  answers were shortened to `<scratch>`.

## Result

Correct / partly correct / wrong, out of 15:

| Reader model | Old documentation | New documentation |
|---|---|---|
| Sonnet | 3 / 6 / 6 | 15 / 0 / 0 |
| Opus | 4 / 4 / 7 | 15 / 0 / 0 |
| Haiku | 5 / 6 / 4 | 15 / 0 / 0 |

With the old documentation, no reader could answer from the text where the challenge goes in
Matt Pocock's flow (2), who runs an experiment and where the result is recorded (12), what the
implementation agent receives (14) or what to do after `INSUFFICIENT EVIDENCE` (15). The
priorities and the confidence scale were undefined (6), and nothing said whether
`PASS WITH CONDITIONS` needs a re-check (7). All three old-arm readers answered correctly what
`PASS` means (11), that there is no third re-check (10) and what to do after `STOP` (8).

## What the readers' feedback changed

The new-arm readers named gaps even where their answers were correct. Changed afterwards:

| Feedback | Change |
|---|---|
| Depth is defined only by "days / weeks / months" | examples added to the depth table in the guide |
| After `STOP` with new evidence: re-check or new review? | guide says: a new review |
| The "not run end to end" status is easy to miss when jumping to a workflow | a status line under every workflow heading |
| The "Validate" line is used but never shown | explained in guide section 3, with a real example |
| Where exactly do experiment results go? | guide section 7 names the responses file and the fields |
| What happens at the two-re-check limit is spread over three places | "At the limit" paragraph in guide section 8 |
| The README verdict table stops at "run the experiment" | next step added |
| How the skill is invoked is not stated | one sentence in the README quick start |
| Two statements about when reports are saved differed | wording aligned with `SKILL.md` |

## Limits of this check

- **Ceiling.** 15 of 15 for all three new-arm readers means the questions do not discriminate
  at the top. They show that the answers are in the documentation and can be found, not how
  well it teaches.
- **Questions, key and documentation have the same author**, written in the same session. The
  questions follow what the new documentation covers; that favours the new arm. An independent
  set of questions would be a fairer test.
- **Language models are not first-time users.** They read every word, do not skim, and are not
  in the middle of a project. Whether people understand the skill "within a few minutes" was
  not measured. No human read the documentation in this check.
- **Open-book lookup, one run per model and arm, n = 3 per arm.** No statistics.
- **The readers saw the version before the changes in the table above.** The final wording was
  not tested again.
- **This says nothing about whether the workflows work.** A reader can correctly repeat that
  the challenge goes between `/to-spec` and `/to-tickets`; whether that combination runs well
  is untested (see [docs/workflows.md](../../docs/workflows.md)).

## Fact check

Separately, one Claude Opus subagent compared every factual statement in `README.md`,
`docs/guide.md` and `docs/workflows.md` with the skill files, the evaluation results, the
example files and the locally installed skill files of Superpowers 7.0.2 and Matt Pocock's
skills 1.3.1. It reported 17 problems: one wrong statement about the example, the rest
overstatements or recommendations presented as the skill's defined behaviour (for example "it
asks you nothing", "each finding carries a confidence", "more re-check rounds do not converge").
All were corrected. The Spec Kit section could not be checked locally. A second subagent later checked it
independently against the repository at tag v1.4.5: seven of eight points held; the page now
also names Spec Kit's own review extensions, which it had left out.
