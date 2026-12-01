# Contributing

`challenge-design` was written and evaluated by one maintainer working with Claude models. Every
case author, reviewer and grader so far was a Claude model, no human has graded a report, and no
real project is part of the evidence ([limitations](docs/limitations.md)). Independent testing is
what the project lacks most.

**Negative results are as welcome as positive ones.** A review that missed the real problem,
raised a false alarm or was not worth the time, a run where the baseline did better, evidence
against a claim in the README: each of these changes what the project says about itself.

## Ways to contribute

| You have | Do this | What it needs |
|---|---|---|
| used the skill on a real design | open a [field report](https://github.com/LordTimber/challenge-design-skill/issues/new?template=field-report.yml) | the form, about ten minutes, no project content |
| run it on another model or agent, repeated a comparison, written a new case, graded reports by hand, or run it together with another skill | open a pull request to `evals/community/`, or an [evaluation result](https://github.com/LordTimber/challenge-design-skill/issues/new?template=evaluation.yml) that links to your own public files; one of the two is enough | the setup and the unchanged reports; steps in [evals/community/README.md](evals/community/README.md) |
| an idea for the skill, the documentation, the evaluation or this process | open a [proposal](https://github.com/LordTimber/challenge-design-skill/issues/new?template=proposal.yml) | the problem you observed, before the solution |
| a fix for documentation, examples or scripts | open a pull request | a clear description |
| a change to `SKILL.md` or `reviewer.md` | open a proposal, then a pull request | a failing case and a comparison, see [below](#changing-the-skill-itself) |

For anything else a blank issue is fine. Issues, pull requests and documentation are in English.
A case may be in another language when the language is part of the test; say so.

## Keep project content out

Issues and pull requests here are public. A review report quotes the design it reviewed, so
posting a report publishes parts of that design.

- **A field report never contains the report, the reviewed documents or excerpts of either.** It
  consists of the form's fields: version, setup, verdict, counts, and your judgement of each
  finding in your own words.
- Field reports are therefore not reproducible, by design. Evidence that others can repeat comes
  from synthetic cases, or from cases you wrote yourself and may publish.
- If something slipped through, edit it out and say so in the issue. The maintainer then deletes
  the edit history, or the whole issue if you ask. This does not undo copies made in the
  meantime.

## Changing the skill itself

`SKILL.md` and `reviewer.md` together are about 1,700 words, and they are the state the
evaluation measured. During development, added rules brought length more often than gain
([design decisions](docs/design-decisions.md)). A change to these files therefore needs:

1. **A failure it fixes.** A case where the current skill gets it wrong, synthetic or your own, so
   that it can be published.
2. **A decision rule, written before the runs.** For example: the failing case is fixed, no
   must-find issue is lost and no new trap false positive appears on the other cases.
3. **A comparison.** Current skill against your version, same model, a fresh context per run, on
   the failing case and at least three existing cases. Steps:
   [evals/community/README.md](evals/community/README.md).
4. **The word count before and after.** If the text grows, say what could go instead, or why the
   growth pays.

Two limits apply to the comparison:

- The 13 existing cases and their keys are public and were used during development. They can show
  that a change breaks nothing. They cannot show that it improves anything; that needs a new
  case.
- With one run per arm, a difference in up to two cases per direction is noise
  ([results](evals/results.md)). A result that small decides nothing.

The maintainer repeats the comparison before merging, where possible on cases that are not
public, and bears the cost of that run. Typos and broken links in these files need no comparison.
Wording the reviewer acts on does, however small the change.

## AI-assisted contributions

Welcome; this project was built that way. You are responsible for what you submit: read it, check
it and be able to answer questions about it. Say which model and agent helped. For evaluation
runs this is required, because model, agent and effort are part of the result. Generated text
that nobody checked is closed without detailed feedback.

## What happens with your contribution

- One maintainer works on this in spare time. There is no guaranteed response time; if you hear
  nothing for two weeks, a reminder is welcome.
- Evidence is recorded in [evals/community/README.md](evals/community/README.md), results against
  the skill included. Claims in the README and the limitations are revised with the next release.
- Contributed cases and scripts are read before they are run, and run in an isolated directory.
- The maintainer decides what goes into a release ([docs/maintaining.md](docs/maintaining.md)).

## License

The project is under the [MIT license](LICENSE). By contributing you agree that your contribution
is published under the same license.
