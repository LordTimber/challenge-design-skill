# Known limitations

## Limitations of the skill

- **Evaluated mainly with Claude Sonnet in Claude Code.** A model check with Claude Opus 5.5 as
  the reviewer (nine cases, one run per arm, graded by Opus itself) showed the same direction
  without a loss in must-find recall. On Claude Haiku, the reviewer with the
  skill missed more built-in problems than without the skill (n = 3 cases) and used 2.1 to 2.5
  times as many output tokens. Models from other providers and other agent environments are
  untested. The skill is formally portable, but its effect is demonstrated only for strong
  models.
- **PASS is not proof.** PASS only means that no blocking problem was found in the submitted
  artifacts.
- **"Settled is not the same as right" is not reliable.** Decisions the user declared settled
  but that were wrong were reopened in 2 of 3 cases (baseline: 0 of 3; with Opus 5.5 as the
  reviewer 3 of 3, baseline 0 of 3, one run). In particular,
  build-vs-buy with "the vendors don't fit" was accepted, although self-hosted open-source
  options would have met the requirement.
- **`INSUFFICIENT EVIDENCE` is rarely chosen.** If core information is missing but there are also
  real defects, the reviewer mostly decides REDESIGN or VALIDATION REQUIRED. The missing
  information then appears as open questions in the report, but the verdict does not name it
  as the main reason.
- **Possibly fewer side findings.** Limiting to at most five P2/P3 reduces noise, and it can
  cost valid extra findings. With v3 on the first ten cases they fell from 6.1 to 4.7 per report
  (lower in 8 of 10 cases). With the shipped v4 in the final round the difference is not
  measurable (5.7 → 5.4; 4 wins, 3 losses, 2 ties).
- **Longer and more expensive.** Reports are about 25–30% longer, and the reviewer needs about
  5k more tokens of context and about 50% more output tokens than without the skill.
- **Only as good as the artifacts.** What is not in the documents cannot be checked. The
  coordinator must select the right files.
- **No expert opinions.** Approval, legal, functional safety: the skill recognizes these topics
  as a risk, but does not replace a specialist review.
- **Shared blind spots.** Fresh context helps against anchoring and sycophancy, not against
  missing knowledge in the model family.
- **Untested parts:**
  - `deep` with a second reviewer (one example run: `examples/bike-light/`)
  - `quick` (one example run: `examples/physio-booking/`)
  - several re-check rounds in a row
  - the loop after a report (responses, experiments, re-check) as described in
    [guide.md](guide.md); the leave-portal example is a single run of it
  - the combinations with other skills described in [workflows.md](workflows.md); they come
    from reading those projects' skill files, not from running them together
  - the full chain coordinator → brief → reviewer from a real conversation; only brief
    generation was tested
  - very large specifications
  - storage in the repository
- **Independence only with subagents.** Without a subagent tool, the same agent does the review;
  the report notes this. In the evaluation, where the reviewer also read `SKILL.md`, 2 of the 9
  v4 reports (and 14 of 62 reports across all skill arms) wrongly wrote "not independent". In the
  real flow, the reviewer reads only `reviewer.md`.

## Limitations of the evaluation

- **Small sample, one run per arm.** 13 synthetic cases, 6–10 per comparison. Only the large,
  consistent effects are significant (verdict structure, experiments, strengths, evidence,
  noise, ranking). Substance metrics show only a direction.
- **Synthetic cases with built-in problems.** They measure detection and decision quality, not
  the benefit in real projects. The base rate of real design errors is unknown; that is why
  the skill is opt-in.
- **Bias in case creation.** The specification for the first ten cases named the skill's verdict
  vocabulary and P scale. The specification for the three fresh cases (11–13) does not describe
  the skill or its report format, but its answer-key format still uses the six verdict labels
  and the P0–P3 scale.
- **The final round is not out-of-sample for the shipped version.** v4 was written after the
  results on six of the nine cases were known, and three of its changes answer weaknesses seen
  in cases 05, 08 and 10. Only the three fresh cases are untouched for v4. There the direction is
  the same (rank, noise, experiments and strengths 3 of 3), but three cases cannot be
  significant on their own.
- **Holdout not entirely untouched.** The lead agent read the baseline reports of the holdout
  cases 03/07/08/10 before the first skill version, but not the keys. The holdout therefore
  tests new instances of known categories.
- **LLM grader from the same model family.** Opus grades Sonnet and Haiku, and in the Opus model
  check it grades its own model, so self-preference cannot be ruled out there. Countermeasures:
  blinding, random order, key instead of impression, paired comparisons. One grader showed
  contrast effects between rounds (e.g. evidence discipline of the same report 3.2–3.8), and
  two v3 reports got a different Verdict judgment when they were graded again in the final
  round. A human cross-check is missing.
- **Rubric and skill are coupled.** The rubric asks for elements that the skill prescribes
  (experiments, strengths, verdict). A format control arm shows how much of this is pure
  format: a large part of the form metrics, but not the ranking and the substance direction.
- **Prompt asymmetry:** Only the skill arm received the sentence "You are already the
  independent reviewer". For comparability, this is a small, documented difference.
- **Documentation checked only with LLM readers.** Whether the README and the guide can be
  acted on was checked with six subagents answering scenario questions
  ([evals/docs-comprehension/results.md](../evals/docs-comprehension/results.md)). The questions
  come from the author of the documentation, and no human reader was involved.
- **Triggering approximated:** The routing test ran over descriptions in a single prompt, not in
  the real triggering behavior of a session with many skills.
