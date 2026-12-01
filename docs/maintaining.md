# Maintaining

Notes for the maintainer. Contributors need only [CONTRIBUTING.md](../CONTRIBUTING.md).

## Releases

A release is cut only when the installed skill changes: files under `skills/` or
`.claude-plugin/`. Everything else lands on `main` without one. Installed plugins update only
when the version string changes, so a change to the skill files without a version bump reaches
nobody.

| Bump | When | Needs |
|---|---|---|
| patch | a manifest or template fix, or a typo in the skill files that the reviewer would not act on | the maintainer's check |
| minor | the instructions in `SKILL.md` or `reviewer.md` change | the comparison described in CONTRIBUTING.md |
| major | verdict labels, the priority scale, report sections or brief fields change so that stored reports or later steps no longer fit | as minor, plus a note on what breaks |

Below 1.0 there is no major bump: a breaking change is a minor bump with the note on what
breaks.

### What 1.0.0 requires

The version stays below 1.0 while the evidence comes only from the project's own tests. 1.0.0
needs all three:

- an independent comparison on a non-Claude model, recorded in `evals/community/`;
- a human has graded reports blind, and the result is compared with the LLM grader;
- field reports from at least three real projects, summarized in `docs/limitations.md`.

Meeting them does not mean the results must favour the skill. It means the README can state what
the skill does and does not do on evidence that others produced.

### Checklist

1. The skill files are final on `main`, and the comparison is recorded under `evals/`.
2. Copy `skills/challenge-design/` to `evals/skill-versions/v<version>/`. (`v4` is 0.4.0;
   `v1` to `v3` were never released.)
3. Bump `version` in `.claude-plugin/plugin.json`, and in `.claude-plugin/marketplace.json` as
   long as it repeats the version.
4. Add the `CHANGELOG.md` entry. It states whether the instructions changed, what evidence backs
   the change, and which evaluation claims in the README were measured again and which were
   carried over unmeasured.
5. Update the README where it names the evaluated state ("identical to the evaluated state …",
   "Evaluated with").
6. Fold in community evidence: the ledger in `evals/community/README.md`, a summary of the field
   reports in `docs/limitations.md`, and any README claim the evidence contradicts.
7. Tag `v<version>` and create the GitHub release from the changelog entry.

## Handling contributions

- **Read before running.** Contributed cases, reports and scripts become input to an agent with
  tools. Read them first, then run them in an isolated directory, never in a session that holds
  credentials or other projects. Do not add CI that runs pull-request content with secrets.
- **Skill changes: read every word.** `SKILL.md` and `reviewer.md` are instructions that run in
  users' agents. Repeat the contributor's comparison before merging, where possible on cases that
  are not public.
- **Record evidence where it changes a claim.** Add a ledger row for every evaluation result,
  including results against the skill. An issue that is only closed is lost.
- **Removal requests.** If a contributor posted project content by mistake, delete the edit
  history of the comment, or the issue, as they ask.

## Repository settings

Recommended while there is one maintainer:

- **Ruleset for `main`:** require a pull request before merging with 0 required approvals,
  block force pushes, restrict deletions. Do not require approvals: an author cannot approve
  their own pull request, so the only maintainer would be locked out.
- **Merging:** squash only, delete head branches after merge.
- **Wiki and Projects:** off. Documentation lives in the repository.
- **Discussions:** off for now, see below.
- **Labels**, beside GitHub's defaults:

  | Label | For |
  |---|---|
  | `field-report` | a report from use on a real design |
  | `evaluation` | a repeatable run on synthetic or self-written cases |
  | `proposal` | an idea for the skill, the documentation, the evaluation or the process |
  | `core` | touches `SKILL.md` or `reviewer.md`, needs a comparison |
  | `negative-result` | evidence against the skill or against a claim in the README |

## Later, if people come

The setup above is the minimum on purpose. Add more once at least three field reports or one
independent evaluation have come from someone else:

- GitHub Discussions, for questions and for sharing workflows that are not issues.
- A separate issue form per contribution type, if the three forms prove too coarse.
- A few unpublished cases, kept outside the repository, for confirming changes to the skill.
