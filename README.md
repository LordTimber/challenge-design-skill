# challenge-design

A compact Agent Skill that challenges product ideas, concepts, software and hardware
architectures, specifications and implementation plans **independently and read-only**, before
time or money is committed. The result is a report you can decide on:
- a verdict (`PASS` … `STOP`),
- prioritized findings, each backed by evidence,
- experiments for open assumptions,
- a list of the decisions that should stay.

| | |
|---|---|
| **Size** | `SKILL.md` (~570 words, coordinator) and `reviewer.md` (~1,100 words, reviewer), plus an optional register template |
| **Independence** | The reviewer subagent receives a brief with fixed fields: paths, decision, depth, constraints and facts in the user's words, without opinions from the conversation |
| **Dependencies** | no API, no MCP, no specific model required |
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

## Installation

The skill follows the [Agent Skills standard](https://agentskills.io/specification).

**As a Claude Code plugin** (inside a Claude Code session):

```
/plugin marketplace add LordTimber/challenge-design-skill
/plugin install challenge-design@challenge-design
```

**As a plain skill:** clone the repository and copy the skill folder.

```bash
git clone https://github.com/LordTimber/challenge-design-skill
cd challenge-design-skill
```

Claude Code, for all projects (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse -Force skills/challenge-design "$HOME/.claude/skills/"
```

Claude Code, for all projects (macOS/Linux):

```bash
mkdir -p ~/.claude/skills
cp -r skills/challenge-design ~/.claude/skills/
```

Running the commands again overwrites an existing copy.

For a single project: copy the folder to `<project>/.claude/skills/challenge-design` and check it
in. Other agents that read Agent Skills use their own skill directory (often
`~/.agents/skills/`). The effect there is **untested**.

**OpenAI Codex** (untested): Codex reads the same skill format. According to its documentation
([skills](https://learn.chatgpt.com/docs/build-skills),
[subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents); checked 2026-12-01)
it scans `~/.agents/skills` for all projects and `.agents/skills` inside a repository, and it
starts a subagent when a skill asks for one. The documentation does not say whether that
subagent starts without the conversation. Check this before you rely on the review being
independent: a reviewer that inherits the conversation also inherits the opinions the brief
keeps out. The subagent uses the parent's model and reasoning effort unless you set them. The
effect with non-Claude models has not been measured.

Copy only `skills/challenge-design/`. The `SKILL.md` files under `evals/skill-versions/` are
frozen snapshots for the evaluation, not skills to install.

## Usage

The skill is triggered by its description, for example:

- "Challenge the concept in `docs/concept.md` before we start implementing."
- "Go/no-go on the spec before it goes to the implementation agent?"
- "Deep review of the architecture, the ADRs are in `docs/adr/`."
- "Check the revised version against the findings from the last review." (re-check)

Requests and reports work in German as well. Installed as a plugin, the skill is listed as
`challenge-design:challenge-design`.

Depth: `quick`, `standard` or `deep`. If none is given, the coordinator chooses based on stakes and
reversibility. `deep` starts a second reviewer, untested. A `standard` review is one subagent
run; for the leave-portal example it took about two and a half minutes in a check run before
the release. Examples and a sample brief: [examples/](examples/).

## What the evaluation shows

Blind, paired comparisons on 9–10 synthetic cases with built-in problems and traps. Three of the
cases are fresh: their author knew neither the skill nor its report format. The shipped version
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

## Workflow with other agents

```
Concept/spec  ──►  challenge-design (fresh subagent, read-only)  ──►  report with verdict
                     │
                     └─► author answers each finding: fixed / rejected with evidence / to owner
                           └─► re-check (max. 2)  ──►  open disputes to the human  ──►  approval
```

The skill never changes artifacts, code, requirements or ADRs. Reports are saved only if the user
wants it or the project keeps reviews (e.g. `docs/reviews/`, with
[`templates/finding-register.md`](skills/challenge-design/templates/finding-register.md)).

## Integration with other skills

| Skill / tool | Relationship |
|---|---|
| superpowers `brainstorming` | before: the design is created there; `challenge-design` checks the finished design document before `writing-plans` |
| superpowers `writing-plans` | optionally after, for large or risky plans |
| superpowers `receiving-code-review` | describes how the author handles findings |
| mattpocock `grilling` | complementary: an interview with the author; open owner decisions belong there |
| GitHub Spec Kit `/speckit.analyze` | consistency between spec, plan and tasks; `challenge-design` checks the problem, premises and solution |
| Code review skills | diffs and code belong there |

## Known limitations

[docs/limitations.md](docs/limitations.md). In short:
- Synthetic cases, small sample, one run per arm, LLM grader without human calibration.
- Most cases of the headline round were known while the skill was developed.
- PASS is not proof.
- No substitute for expert assessments.
- Effect shown only for strong Claude models.

## Project structure

Raw evaluation data (cases, reports, the self-review) is kept in the language it was produced in.
Some cases are German on purpose, to test German input.

| Path | Content |
|---|---|
| `skills/challenge-design/` | the skill (identical to the evaluated state `evals/skill-versions/v4`) |
| `.claude-plugin/` | plugin and marketplace manifest for installation via `/plugin` |
| `docs/requirements.md` | condensed requirements from the original development brief |
| `docs/gap-analysis.md` | analysis of existing skills and methods, build vs. reuse |
| `docs/design-decisions.md` | design decisions and how the brief was challenged |
| `docs/review-response.md` | responses to the self-review and the methodology critique |
| `docs/review-evaluation-methodology.md` | independent critique of the evaluation methodology |
| `docs/limitations.md` | known limitations |
| `evals/` | cases, keys, rubric, harness, reports, gradings, results |
| `examples/` | two everyday examples: the reviewed document, the review brief and the unchanged report |

## License

[MIT](LICENSE)
