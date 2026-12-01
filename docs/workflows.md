# Workflows: challenge-design next to other skills

`challenge-design` is one step: it reads a written design and returns a report. It starts no
other skill, no other skill starts it, and it needs none of them. This page shows where that
step fits when you already work with a set of skills. You do not have to install any of them,
and you do not have to follow a workflow in full.

> **Status of this page.** The integrations below come from reading the other projects' skill
> files. They have **not been run end to end and are not part of the evaluation**. Read on
> 2026-12-01: obra/superpowers 7.0.2, mattpocock/skills 1.3.1 (skill files; upstream 1.3.2 is a patch
> release whose changelog shows no change to the flow), github/spec-kit 1.4.5. These projects change. Where this page
> and their documentation disagree, their documentation is right.

## The rule behind every workflow

```mermaid
flowchart LR
    A[Idea and discussion] --> B[Design written down]
    B --> C[challenge-design]
    C --> D[Design revised and approved by you]
    D --> E[Plan, tasks or tickets]
    E --> F[Implementation and code review]
```

The review goes **after the design is written down and before the work is cut into tasks**.

- Earlier there is nothing to read. The reviewer sees files, never the conversation.
- Later, a finding that changes what gets built also throws away the plan, the tickets or the
  code that were made from the old design.

Whatever skills you use around it, the same things move between the steps, always as files: the
design document, the report, the author's responses, and the results of experiments. The
[user guide](guide.md) explains each of them.

| You work with | Read |
|---|---|
| no skill set, or you only want a second opinion on a document | [Workflow 1](#workflow-1-minimal) |
| Matt Pocock's skills (`/grill-with-docs`, `/to-spec`, `/to-tickets`, …) | [Workflow 2](#workflow-2-matt-pococks-skills) |
| Superpowers (`brainstorming`, `writing-plans`, …) | [Workflow 3](#workflow-3-superpowers) |
| GitHub Spec Kit | [Spec Kit](#github-spec-kit) |

## Workflow 1: minimal

Only `challenge-design`. An interview with `/grill-me` is optional.

*Status: in the leave-portal example, the review (step 3) and the re-check (step 5) are real
single runs. The design, the responses and the experiment results were written for the example.
The `/grill-me` step was not run.*

| # | Step | Who | Result | Needed? |
|---|---|---|---|---|
| 1 | Get the design into a file | you or any agent | design document | always |
| 2 | Settle your own open decisions in an interview (`/grill-me`), then have the outcome written into the document | you and the agent | updated design document | optional |
| 3 | Ask for the challenge | you | report with a verdict | always |
| 4 | Answer every finding; run the experiments the report names | design agent and you | revised design, responses, results | when the verdict asks for it |
| 5 | Re-check | you | status of each finding | after a redesign, at most twice |
| 6 | Approve, or not | you | your decision | always yours |
| 7 | Hand the approved design to implementation | you | implementation | |

The [user guide](guide.md) walks through exactly this workflow, with a prompt to copy for every
step and a worked example.

Two notes on `/grill-me` (from Matt Pocock's skills, optional):

- It is an interview with **you**. It settles decisions only you can make; it does not check the
  design independently. `challenge-design` does the opposite: it does not interview you, it reads the
  files. That is why they combine well, before the review (step 2) or after it, for the "Open
  questions" the report leaves to you.
- `/grill-me` saves nothing. When the interview is done, ask the agent to write the decisions
  into the design document, or the reviewer will never see them.

## Workflow 2: Matt Pocock's skills

Matt Pocock's skills describe one main flow from idea to shipped code (in their router skill
`/ask-matt`). For a build that spans several sessions it runs `/grill-with-docs` → `/to-spec` →
`/to-tickets` → `/implement`. The challenge fits between `/to-spec` and `/to-tickets`: the spec
exists as an artifact, and no tickets have been cut from it yet. For a small build their flow
goes from the interview straight to `/implement`; there is no spec to challenge then, unless
you have one written.

*Status: derived from their skill files; not run end to end.*

```mermaid
flowchart LR
    G["/grill-with-docs"] --> S["/to-spec"]
    R["research, prototype (optional)"] -.-> S
    S --> C[challenge-design]
    C --> X[Spec revised, approved by you]
    X --> T["/to-tickets"]
    T --> I["/implement or /implement-spec"]
```

| # | Step | How it starts | Result | Needed? |
|---|---|---|---|---|
| 1 | Sharpen the idea in an interview | you type `/grill-with-docs` | decisions in the conversation, `GLOSSARY.md`, ADRs | start of their flow |
| 2 | Settle facts and questions that need running code | ask for it; the agent can also reach for `research` and `prototype` on its own | a cited Markdown note; a throwaway prototype | optional |
| 3 | Write the spec | you type `/to-spec` | spec in the issue tracker: `.scratch/<feature-slug>/spec.md` with the local tracker, an issue on GitHub or GitLab | |
| 4 | **Challenge the spec** | you ask for it (prompt below) | report | optional, by stakes |
| 5 | Resolve the findings | prompt below | revised spec, responses, evidence | when the verdict asks for it |
| 6 | Re-check | you ask for it | status of each finding | after a redesign |
| 7 | Approve | you | | always yours |
| 8 | Cut tickets | you type `/to-tickets` | tickets with blocking edges | |
| 9 | Build | you type `/implement` per ticket, or `/implement-spec` for the whole spec | code; both drive `tdd` and end with `code-review` | |

Step 4, in the same session, after `/to-spec` has published the spec:

```
Challenge the spec in .scratch/<feature-slug>/spec.md before I run /to-tickets. Include
GLOSSARY.md and the ADRs in docs/adr/ that the spec relies on. Decision: go/no-go for cutting
tickets. Standard depth. Save the report as .scratch/<feature-slug>/review.md.
```

Step 5:

```
Read .scratch/<feature-slug>/review.md. Answer every finding in
.scratch/<feature-slug>/responses.md: fixed (say where in the spec), rejected (with the
evidence), or mine to decide. Change the spec for the fixes and leave the decisions under
"Keep" alone. Ask me about the findings that are mine to decide; do not decide them for me.
```

How their skills help with the findings:

| The report says | Fitting skill | Why |
|---|---|---|
| "Open questions" and findings that only you can decide | `/grill-with-docs`, limited to those points | it is the interview with you, and it keeps the glossary and ADRs up to date as you decide |
| An experiment about a fact (does the API allow this, what does the provider charge) | `research` | it checks primary sources and leaves a cited Markdown file, which the re-check can read |
| An experiment about logic or a user interface | `prototype` | a throwaway program that answers one question |
| An experiment in the real world (ask users, measure, count) | none | you run it and write the result into a file |

Things to know:

- **Who starts what.** `/grill-with-docs`, `/grill-me`, `/to-spec`, `/to-tickets`, `/implement`
  and `/implement-spec` are user-invoked: only you can start them, by typing the name. `grilling`,
  `research`, `prototype`, `tdd` and `code-review` are model-invoked: the agent may reach for them.
  `challenge-design` is model-invoked too, but none of their skills calls it. You ask for it.
  With a plugin install, names can carry a prefix, such as `mattpocock-skills:grill-me`.
- **One session.** `/ask-matt` recommends keeping grilling, spec and tickets in one unbroken
  context window. The challenge does not break that: the reviewer runs in a subagent, and only
  the brief and the report enter your session.
- **Spec as an issue.** With GitHub or GitLab as the tracker, the spec is an issue, not a file,
  and the reviewer reads files. Ask the agent to save the issue body to a file first and to
  review that file.
- **`ready-for-agent`.** `/to-spec` gives the spec this label when it publishes it, before any
  review. If something in your setup picks up labelled issues on its own, remove the label until
  you have approved.
- **Large efforts.** `/wayfinder` ends by handing over to `/to-spec`, so the step is the same.
- **Code review is a different job.** `code-review` at the end of `/implement` compares the diff
  with the spec and the coding standards. It does not ask whether the spec was right.

## Workflow 3: Superpowers

Superpowers runs on its own: its skills trigger automatically, and it calls its workflows
mandatory. `brainstorming` produces a design document and then stops at a hard gate: nothing
gets built until you approve that document. After your approval it invokes `writing-plans` "and
no other skill".

That gate is the place for the challenge. **Ask for it while the design document is waiting for
your approval, instead of approving.** When `brainstorming` settles a small request in its
first message, or when you told it to skip the questions, no document waits for approval and
this point does not exist.

*Status: derived from the Superpowers skill files; not run end to end.*

```mermaid
flowchart LR
    B[brainstorming] --> D[Design doc, builder check]
    D --> W{Waiting for your approval}
    W -->|you ask first| C[challenge-design]
    C --> V[Design doc revised]
    V --> W
    W -->|you approve| P[writing-plans]
    P --> X[subagent-driven-development or executing-plans]
```

| # | Step | How it starts | Result | Needed? |
|---|---|---|---|---|
| 1 | Find out what you want; lay out approaches; you pick one | `brainstorming` starts on its own when you ask for something to be built | decisions in the conversation | Superpowers' own flow |
| 2 | Write the design doc; for a project, a fresh subagent reads it first (builder check) | part of `brainstorming` | `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md` | Superpowers' own flow |
| 3 | The agent asks you to approve the design doc | part of `brainstorming` | | Superpowers' own flow |
| 4 | **Challenge the design doc before you approve** | you ask for it (prompt below) | report | optional, by stakes |
| 5 | Resolve the findings; the agent revises the design doc | prompt below | revised design doc, responses, evidence | when the verdict asks for it |
| 6 | Re-check | you ask for it | status of each finding | after a redesign |
| 7 | Approve the design doc | you | the gate opens | always yours |
| 8 | Write the plan; the agent asks you to review it and to choose how to execute | `writing-plans` follows your approval | `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md` | Superpowers' own flow |
| 9 | Build, test-first, with code review | `subagent-driven-development` or `executing-plans` | code | Superpowers' own flow |

Step 4, as your answer to "do you approve?":

```
Not yet. Before I approve, use challenge-design on
docs/superpowers/specs/<date>-<topic>-design.md. Decision: approve this design for planning,
yes or no. Standard depth. Save the report as docs/reviews/<date>-<topic>.md.
```

Step 5:

```
I have not approved yet. Read docs/reviews/<date>-<topic>.md and answer every finding in
docs/reviews/<date>-<topic>-responses.md: fixed (say where in the design doc), rejected (with
the evidence), or mine to decide. Revise the design doc for the fixes and leave the decisions
under "Keep" alone. Then show me what changed.
```

Why this point, and why it does not conflict with Superpowers:

- **No rule is skipped.** The gate says you approve before anything is built, and that the plan
  follows your approval directly. Both still hold. The report is something you read before you
  give an approval that was always yours to give.
- **After your approval is the wrong moment.** Superpowers then tells the agent to invoke
  `writing-plans` and no other skill. A direct request from you would still take precedence
  (Superpowers says user instructions come before its skills), but you would be challenging a
  design you have just approved, with the plan about to be written from it.
- **The builder check is not the same review.** The builder check asks what a builder would
  still have to ask before planning: gaps in the document. `challenge-design` asks whether the
  design should be built as written: premises, numbers, simpler alternatives. Having had one is
  no reason to skip the other, and no reason to add it.
- **Experiments fit their rules.** `brainstorming` allows a throwaway spike you said yes to
  before the gate. An experiment from the report that needs code can run as such a spike.
- **Handling the findings.** Superpowers' `receiving-code-review` describes how an author agent
  should treat review feedback: check it before changing anything, and push back with technical
  reasons instead of agreeing politely. It was written for code review; the attitude carries over.
- **The plan can be challenged too**, at step 8, before you answer the question about execution:
  "Before I choose: use challenge-design on the plan and the design doc it implements." Keep
  this for large or risky plans.
- **Do not make it a fixed step.** Superpowers removed its own subagent review loops for specs
  and plans in version 5.0.6, because they added about 25 minutes without measurably better
  plans. For a small change, `brainstorming` writes a short design and skips the builder check;
  a challenge is rarely worth it there either. Use it when being wrong would be expensive.

## GitHub Spec Kit

Spec Kit's chain is constitution → specify → clarify → plan → checklist → tasks → analyze →
implement → converge. Its documentation calls only `specify` strictly required before `plan`;
`clarify`, `checklist` and `analyze` are optional quality gates. The challenge fits **after
`plan` and before `tasks`**: the spec and the technical plan exist, and no task list has been
generated from them.

*Status: derived from Spec Kit's documentation and command templates; not run end to end.*

```mermaid
flowchart LR
    S[specify, clarify] --> P[plan]
    P --> C[challenge-design]
    C --> V[spec.md and plan.md revised, approved by you]
    V --> T[tasks]
    T --> A[analyze] --> I[implement]
```

After `plan` has finished, ask (Claude Code spelling):

```
Use challenge-design on specs/<NNN>-<short-name>/: spec.md, plan.md, research.md and
data-model.md. Decision: go/no-go for /speckit-tasks. Standard depth. Save the report as
docs/reviews/<NNN>-<short-name>.md.
```

Things to know:

- **It does not replace Spec Kit's own gates, and they do not replace it.** `clarify` asks you
  up to five questions and writes the answers into `spec.md`: an interview. `checklist` tests how
  well the requirements are written. `analyze` is a read-only consistency check across
  `spec.md`, `plan.md` and `tasks.md`, so it can only run after `tasks`. None of these three
  core gates asks whether the problem, the premises and the chosen solution hold. That is the challenge's
  question, and it does not check cross-file consistency the way `analyze` does.
- **If the doubt is about the need itself**, challenge `spec.md` alone, before `plan`. It is
  cheaper than planning something that should not be built.
- **After the findings**, have the agent revise `spec.md` and `plan.md`. If the spec changed in
  a way the plan must follow, run `plan` again before `tasks`.
- **Command spelling depends on the agent**: `/speckit-plan` in Claude Code, Cursor and Copilot
  (in its default skills mode), `$speckit-plan` in Codex, `/speckit.plan` in Gemini CLI and
  opencode.
- **No automatic hook.** Spec Kit has `before_<command>` and `after_<command>` hooks in
  `.specify/extensions.yml`. Extensions register them, and they run registered Spec Kit
  commands, not arbitrary skills. No extension wraps `challenge-design`, so you ask for the
  challenge by hand. Spec Kit's bundled workflow already pauses at this point with "Review the
  plan before generating tasks."
- **Spec Kit has review extensions of its own for this point.** Its community catalog lists
  third-party extensions such as `critique` and `agentstandards` (both hook in after `plan`) and
  `red-team` (before `plan`); Spec Kit's maintainers do not review these. The bundled `assess`
  extension judges an idea before `specify`. We have not compared any of them with
  `challenge-design`. If one of them already covers what you need, use it.
