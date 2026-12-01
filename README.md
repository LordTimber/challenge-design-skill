# challenge-design

A compact Agent Skill that challenges product ideas, concepts, software and hardware
architectures, specifications and implementation plans **independently and read-only**, before
time or money is committed. The result is a report you can decide on:
- a verdict (`PASS` … `STOP`),
- prioritized findings, each backed by evidence,
- experiments for open assumptions,
- a list of the decisions that should stay.

It is one composable step, not a development method: it reads your documents and reports. What
you do with the report, and which tools you use before and after it, stays with you.

**Where to go:** [Quick start](#quick-start) · [User guide](docs/guide.md) (every step, with
prompts) · [Workflows](docs/workflows.md) (Matt Pocock's skills, Superpowers, Spec Kit) ·
[Examples](examples/) · [Evaluation](#what-the-evaluation-shows) ·
[Limitations](#known-limitations) · [Help test it](#help-test-it)

| | |
|---|---|
| **Size** | `SKILL.md` (~570 words, coordinator) and `reviewer.md` (~1,100 words, reviewer), plus an optional register template |
| **Independence** | The reviewer subagent receives a brief with fixed fields: paths, decision, depth, constraints and facts in the user's words, without opinions from the conversation |
| **Dependencies** | no API, no MCP, no other skill, no specific model required |
| **Evaluated with** | Claude Sonnet 5.5 in Claude Code (see below), checked with Claude Opus 5.5 at medium effort (one run per arm); a strong model is recommended for the reviewer |

## What you get

An example: three part-time IT staff plan six microservices, Kafka and their own Kubernetes
cluster for a leave-request tool used by 45 people, and ask for a go/no-go before they start
building. The report begins like this (shortened; the document and the full report are in
[examples/leave-portal/](examples/leave-portal/)):

> **Verdict: REDESIGN REQUIRED**
>
> The need (replace an Excel and email leave process for about 45 users and about 300 requests a year) is real but small. The proposed solution is built for a problem about 100x larger, and the team has never run any of the infrastructure. Do not start implementation as designed. Revise it first: a single deployable application on managed hosting, a 4-month plan built on that, and HR's leave rules settled before design is finalised.
>
> **F1 · P0 · confidence high · Feasibility/operations: platform far exceeds need and team capability**
> - Evidence: Requirements: "About 45 users today, maybe 60 in three years. Roughly 300 requests per year." Architecture: 6 services, each with its own PostgreSQL, Kafka, a GraphQL gateway, a self-run 3-node Kubernetes cluster, Argo CD, Prometheus/Grafana/Loki. Team: "None of us has run Kubernetes or Kafka in production yet", working 50 % of their time alongside IT support.
> - Action: Build one deployable application (monolith) with one PostgreSQL database, on managed hosting (PaaS or a single VM or container). Keep module boundaries in code if a later split is wanted.
>
> […]
>
> **Keep**
> - Using the existing Microsoft 365 single sign-on: avoids a second set of credentials for 45 people.
>
> […]

## Is this the right tool?

The skill does one thing: a reviewer who has not seen your conversation reads the design and
says what would change the decision. It does not interview you (it asks only when it cannot
find the main document), and it changes nothing.

| You want | That is | How `challenge-design` differs |
|---|---|---|
| ideas and options, nothing is decided yet | brainstorming | It needs a design that exists. It names an alternative only when one beats yours. |
| hard questions until your own thinking is clear | an interview, such as grilling | It does not interview you. It reads the files, without your explanations. |
| facts you do not have yet | research | It checks the claims in your documents and says which are unverified. It gathers nothing. |
| to try out whether something works | a prototype or spike | It proposes experiments with a pass/fail threshold. It runs none. |
| the design written up | specification writing | It reads a spec. It writes and edits none. |
| a diff checked | code review | It reviews the design before there is code. |

**Use it when** the design is written down, a decision is ahead (start building, fix the scope,
order hardware, hand over to an implementation agent) and being wrong would cost more than the
few minutes a review takes.

**Skip it when** the change is small and undone in an hour, when nothing is written down yet,
or when one of the tools in the table is what you need. The skill is opt-in on purpose; it is
not meant as a fixed step before every plan.

## Quick start

**1. Install** (inside a Claude Code session; other ways: [docs/installation.md](docs/installation.md)):

```
/plugin marketplace add LordTimber/challenge-design-skill
/plugin install challenge-design@challenge-design
```

**2. Have the design in a file.** One document is enough if it states the need, the proposed
solution and the numbers it rests on (users, volumes, cost, team, timeline). The reviewer sees
files, never your conversation. Facts that are in no file go into your request.

**3. Ask.** You need no command: the request triggers the skill. Name the files and the
decision the review informs, and say "use challenge-design" if you want to be sure:

```
Challenge the concept in docs/concept.md before we start implementing. Decision: go/no-go for
implementation. Save the report as docs/reviews/concept-review.md.
```

Other ways to say it: "Go/no-go on the spec before it goes to the implementation agent?",
"Deep review of the architecture, the ADRs are in `docs/adr/`", "Check the revised version
against the findings from the last review" (a re-check). Requests and reports work in German as
well.

**Independence needs a subagent.** The review is done by a fresh subagent that never sees your
conversation. In an agent that cannot start one, the agent you discussed the design with
reviews it itself, with everything you said still in its context; the report then states that
the review was not independent. Outside Claude Code, check this before you rely on a report
([docs/installation.md](docs/installation.md)).

**4. Choose the depth**, or let the coordinator choose by stakes and reversibility:

| Depth | Roughly, when being wrong costs | You get | Status |
|---|---|---|---|
| `quick` | days, easy to undo | verdict, blocking findings, open questions | not evaluated |
| `standard` | weeks of work or rework | the full report | evaluated |
| `deep` | months or money, or it cannot be undone | two independent reports, not merged ([example](examples/bike-light/)) | not evaluated |

A `standard` review is one subagent run; for the leave-portal example it took about two and a
half minutes in a check run before the release.

## From report to decision

```mermaid
flowchart LR
    A[Design in files] --> B[challenge-design]
    B --> C[Report with verdict]
    C --> D[Author answers each finding, experiments are run]
    D --> E[Re-check, at most two]
    E --> F[You approve]
    C -->|nothing blocking| F
    F --> G[Implementation]
```

The verdict says what has to happen before work may proceed. The verdicts and their meaning are
the skill's; the next steps are this project's recommendation:

| Verdict | It means | What you do next |
|---|---|---|
| `PASS` | no blocking problem found | approve if you agree; pass the minor findings to implementation |
| `PASS WITH CONDITIONS` | fine once a few named, bounded fixes are made | have them made, tick them off, approve; no re-check |
| `VALIDATION REQUIRED` | a blocking finding rests on an unverified claim | run the named experiment before committing; if the result supports the design, record it and approve, otherwise revise and re-check |
| `REDESIGN REQUIRED` | the design or the requirements must change | return the findings to the author, revise, re-check |
| `INSUFFICIENT EVIDENCE` | the files lack what is needed to judge | add the missing information, review again |
| `STOP` | not worth building, or an existing solution clearly wins | your call: drop it or use what exists |

Findings are ranked by **priority**: P0 blocker, P1 major, P2 fix during implementation, P3
optional. P0 and P1 findings also state a **confidence** (high, medium, low): how sure the
reviewer is that the problem is real. The two are separate. For a P1 with medium confidence,
the sensible order is to test it before you redesign anything.

Three things stay with you, the human owner:

- **The approval.** The verdict informs you. It approves nothing and blocks nothing.
- **Disputes.** The author answers each finding: fixed, rejected with evidence, or passed to
  you. A rejection needs a fact, not confidence. What is still disputed after two re-checks is
  your decision.
- **Requirements, scope and accepted risks.**

The skill never changes artifacts, code, requirements or ADRs. Reports are saved only if you
ask or the project keeps reviews (e.g. `docs/reviews/`, with
[`templates/finding-register.md`](skills/challenge-design/templates/finding-register.md)).

**The [user guide](docs/guide.md) covers each step** with prompts to copy: what should exist
before a review, reading findings, returning them to the design agent, handling disagreements,
running experiments (with a worked example of an assumption that failed its test and changed the
design), when a re-check is useful and when to stop, and the handoff to implementation.

## Using it with the skills you already have

`challenge-design` starts no other skill and needs none. In any workflow it goes in the same
place: **after the design is written down, before the work is cut into tasks**.

| You work with | Where the challenge goes |
|---|---|
| nothing else | write the design down → **challenge** → revise → approve → build. An interview with `/grill-me` before or after is optional. |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | for a build with a spec: `/grill-with-docs` → `/to-spec` → **challenge the spec** → `/to-tickets` → `/implement` |
| [Superpowers](https://github.com/obra/superpowers) | `brainstorming` writes the design doc and asks for your approval → **challenge it before you approve** → approve → `writing-plans` |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | `specify` → `plan` → **challenge spec and plan** → `tasks` → `implement` |

[docs/workflows.md](docs/workflows.md) has each of these end to end: who starts which step, which
files move between them, which steps are optional, the prompts, and why the Superpowers
insertion point does not conflict with its mandatory workflow.

These combinations were worked out from the other projects' current skill files (as of
2026-12-01). **They have not been run end to end and are not part of the evaluation below.**

## What the evaluation shows

Blind, paired comparisons on 9–10 synthetic cases with built-in problems and traps. Three of the
cases are fresh: their author knew neither the skill nor its report format (the answer keys
still use its verdict labels and P scale). The shipped version
was written after the results on the other cases were known, so the headline round is not
out-of-sample. On the three fresh cases alone the direction is the same, but three cases cannot
be significant on their own. Details: [evals/results.md](evals/results.md).

- **Supported with Sonnet 5.5** (n = 9 cases, 7–9 wins and no loss per metric, sign test
  p ≤ 0.03): With the skill, the reviewer reliably delivers an explicit verdict, experiments with
  a success criterion, reasoned strengths and findings with a source location, with clearly less
  noise. A blind grader prefers these reports to the baseline in 9/9 cases, and in 9/9 cases to
  an arm that is only given the report format.
- **Checked with Opus 5.5** (same nine cases, one run per arm, medium effort, Opus also
  grading): the grader's preference (9/9), experiments, strengths and findings with a source
  location replicate, and the skill loses no core problems. Less noise is only a direction
  there (4 wins, 1 loss).
- **Direction only:** slightly more core problems found, better calibrated severities (p = 0.03,
  but driven by known cases and partly by labels), fewer false findings, the right verdict more
  often. No robust difference in finding the built-in problems overall; the baseline is already
  strong there.
- **Weaknesses:** On Claude Haiku, recall drops with the skill. Decisions the user declares
  settled but that are wrong are reopened in only 2 of 3 cases. Reports are about 25–30 %
  longer.
- **The original requirements were challenged too:** The checklists for review areas A–H that
  the development brief proposed were measured and dropped (no recall gain, more length). Five
  modes were condensed into three depths plus a re-check, the 12-section report into 6–7
  sections. See [docs/design-decisions.md](docs/design-decisions.md).

The evaluation measured the reviewer's reports. It did not measure what happens after a report:
the loop of responses, experiments and re-checks, the workflows with other skills, or the effect
on real projects.

## Known limitations

[docs/limitations.md](docs/limitations.md). In short:
- Synthetic cases, small sample, one run per arm, LLM grader without human calibration.
- Most cases of the headline round were known while the skill was developed.
- PASS is not proof.
- No substitute for expert assessments.
- Effect shown only for strong Claude models.
- `quick`, `deep`, several re-checks in a row and the workflows with other skills are untested.

## Help test it

So far every case author, reviewer and grader was a Claude model, no human has graded a report,
and no real project is part of the evidence. If you try the skill, your result is worth more than
another round of the project's own tests, **most of all when the review was wrong, missed the
point or was not worth the time**.

- **Used it on a real design?** A
  [field report](https://github.com/LordTimber/challenge-design-skill/issues/new?template=field-report.yml)
  takes about ten minutes and contains no project content.
- **Have another model or agent?** Run a few of the cases with and without the skill and report
  what you saw. The steps need no special tooling:
  [evals/community/README.md](evals/community/README.md).
- **Want a bigger piece?** Open since the first release: a non-Claude model, a human grading
  reports blind, an end-to-end run from a real conversation, repeat runs, and new cases for the
  two known weak spots
  ([list with estimated effort](docs/review-response.md#open-with-estimated-effort)).
- **Want to change the skill?** [CONTRIBUTING.md](CONTRIBUTING.md) says what evidence a change
  needs.

## Project structure

Raw evaluation data (cases, reports, the self-review) is kept in the language it was produced in.
Some cases are German on purpose, to test German input.

| Path | Content |
|---|---|
| `skills/challenge-design/` | the skill (identical to the evaluated state `evals/skill-versions/v4`) |
| `.claude-plugin/` | plugin and marketplace manifest for installation via `/plugin` |
| `docs/guide.md` | user guide: from a written design to an approved one, with prompts |
| `docs/workflows.md` | end-to-end workflows with Matt Pocock's skills, Superpowers and Spec Kit |
| `docs/installation.md` | all installation paths, other agents |
| `docs/requirements.md` | condensed requirements from the original development brief |
| `docs/gap-analysis.md` | analysis of existing skills and methods, build vs. reuse |
| `docs/design-decisions.md` | design decisions and how the brief was challenged |
| `docs/review-response.md` | responses to the self-review and the methodology critique |
| `docs/review-evaluation-methodology.md` | independent critique of the evaluation methodology |
| `docs/limitations.md` | known limitations |
| `docs/maintaining.md` | release process, handling of contributions, repository settings |
| `evals/` | cases, keys, rubric, harness, reports, gradings, results |
| `evals/community/` | evidence from people other than the maintainer, and how to run a comparison yourself |
| `CONTRIBUTING.md`, `CHANGELOG.md` | how to contribute; what changed in each release |
| `examples/` | three everyday examples: the reviewed document, the review brief and the report as the skill returned it; one continued through responses, an experiment and a re-check; one hardware product reviewed at depth `deep` |

## License

[MIT](LICENSE)
