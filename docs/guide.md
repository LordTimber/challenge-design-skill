# User guide: from a written design to an approved one

This guide follows one review from start to finish: what has to exist before it, how to ask for
it, how to read the report, what to do after each verdict, and how to get from there to
implementation. Every step has a prompt you can copy. The running example is the leave portal in
[examples/leave-portal/](../examples/leave-portal/).

If you use Superpowers, Matt Pocock's skills or Spec Kit, the steps are the same;
[workflows.md](workflows.md) shows where they sit among those skills.

**Contents:** [The loop](#the-loop) ·
[1 Before the review](#1-before-the-review-what-should-exist) ·
[2 Ask and choose the depth](#2-ask-for-the-review-and-choose-the-depth) ·
[3 Read the report](#3-read-the-report) ·
[4 Act on the verdict](#4-act-on-the-verdict) ·
[5 Return the findings](#5-return-the-findings-to-the-design-agent) ·
[6 Disagreements](#6-disagreements) ·
[7 Experiments](#7-validate-assumptions-with-experiments) ·
[8 Re-check](#8-re-check-and-when-to-stop) ·
[9 Approval and handoff](#9-approval-and-handoff-to-implementation) ·
[Who decides what](#who-decides-what) ·
[What moves between the agents](#what-moves-between-the-agents)

## The loop

```mermaid
flowchart TD
    A[Design in files] --> B[Ask for the challenge]
    B --> C{Verdict}
    C -->|PASS| H[You approve, or not]
    C -->|PASS WITH CONDITIONS| F[Named fixes are made]
    F --> H
    C -->|VALIDATION REQUIRED| X[Run the experiment]
    X -->|result supports the design| H
    X -->|result changes the design| R
    C -->|REDESIGN REQUIRED| R[Design agent answers each finding and revises]
    R --> K[Re-check, at most two]
    K --> C
    C -->|INSUFFICIENT EVIDENCE| M[Add what is missing]
    M --> B
    C -->|STOP| S[You decide: drop it, or use what exists]
    H --> I[Hand off to implementation]
```

Three roles appear in this guide:

- **You**, the human owner. You ask for the review and you make every decision.
- **The design agent**: whoever wrote the design. An agent in this session, in another session
  or tool, or a person.
- **The reviewer**: a fresh subagent that the skill starts. It sees the files and a short brief,
  never your conversation. The agent you talk to only coordinates: it collects the files, writes
  the brief and relays the report unchanged.

Everything in this guide assumes that your agent can start such a subagent. If it cannot, the
agent you talked to does the review itself, knowing everything you said, and the report states
that it was not independent. Treat such a report as a second look, not as an independent one.

## 1. Before the review: what should exist

The reviewer can only check what is written down. Before you ask, have at least **one document**
that says:

- the **need**: what problem, for whom, how big (users, volumes, money, time lost today)
- the **proposed solution**: what will be built or bought
- the **numbers and claims it rests on**: expected load, cost, team, timeline, what users will do
- what is **already decided** and what is still open

Add what you have: requirements, research, measurements, test results, ADRs, earlier decisions.
The document does not need polish. Most gaps come back as open questions, not as defects; a gap
at the core of the design leads to the verdict `INSUFFICIENT EVIDENCE`.

If the design exists only in a conversation, write it down first:

```
Write the design we have discussed into docs/concept.md: the problem and who has it, the
solution, the numbers and assumptions it rests on, what is decided and what is open. Only what
we actually said. Mark everything you filled in yourself as an assumption.
```

A fact that is in no file (a budget, a deadline, a number you know) goes into your request. The
coordinator passes such facts to the reviewer word for word. It does not pass on opinions, yours
or the design agent's.

## 2. Ask for the review and choose the depth

Say which files, which decision the review informs, and optionally the depth:

```
Challenge the architecture in examples/leave-portal/architecture.md before we start building.
Decision: go/no-go for implementation. Standard depth. Save the report as
examples/leave-portal/review.md.
```

The skill saves a report only when you ask for it or the project already keeps reviews. Ask
whenever you expect to act on the findings: the design agent and a later re-check both need the
report as a file.

If you limit the scope or call something settled ("the database choice is final"), say so. The
reviewer reviews your scope fully and still tests the settled decisions against the stated
requirements and numbers. It reports one only when it is a blocking problem (P0/P1), once,
under "Outside the requested scope". Do not rely on that: in the evaluation,
settled decisions that were wrong were reopened in 2 of 3 cases.

**Depth.** Ask yourself what it costs if the design is wrong and you find out after building.

| Depth | Use it when being wrong costs | What you get | Status |
|---|---|---|---|
| `quick` | days, and it is easy to undo (a hosted service you can cancel, a small internal change) | verdict, blocking findings (P0/P1) and open questions only | not evaluated; one example run |
| `standard` | weeks of work or rework (a feature, an internal application) | the full report | the depth that was evaluated |
| `deep` | months, money paid to others, or it cannot be undone (tooling, contracts, a public API, a data migration) | two reports from two independent reviewers, not merged; where the verdicts differ, the stricter one stands until you decide | not evaluated; two reviewer runs instead of one |

The cost bands in the table are this guide's reading aid. The skill's own rule is shorter:
`quick` for small or easily reversible decisions, `deep` when the decision is expensive or hard
to reverse, otherwise `standard`. If you name no depth, the coordinator picks one by that rule. A `standard` review is one
subagent run: about two and a half minutes for the leave portal in a check run before the
release, a little over one minute for its re-check. For `deep` (example: [examples/bike-light/](../examples/bike-light/)), the second reviewer runs on a different model if one is available;
sending your documents to another vendor's service needs your consent first.

**When not to ask at all.** The skill is opt-in. Skip it when the change can be undone in an
hour, when nothing is written down yet, or when the task is something else: a code diff (code
review), a bug (debugging), new options (brainstorming), questions only you can answer (an
interview such as grilling).

## 3. Read the report

A report has up to seven parts, in this order. Empty parts are left out.

| Part | What it tells you |
|---|---|
| **Verdict** | what has to happen before work may proceed, in two to four sentences |
| **Findings** | the problems, highest priority first |
| **Outside the requested scope** | a blocking problem outside a scope you limited, or in something you called settled |
| **Experiments** | how to test the claims nobody has verified yet |
| **Alternatives** | another way that beats the current design, including not building |
| **Keep** | decisions that are right, with the reason, so nobody "fixes" them |
| **Open questions** | missing information, and decisions only you can make |

A finding looks like this (from the leave-portal report):

> **F3 · P1 · confidence high · Requirements: the core domain rules are undefined but sit in the critical path**
> - Evidence: "Rules for remaining days (part-time, carry-over to next year, special leave) still need to be clarified with HR. We will add them to `leave-service` once they are known." […]
> - Impact: Balance logic is the main source of the current errors and the data model depends on it […]
> - Action: Get written rules from HR (with worked examples from the current Excel) before final design. Make them test cases.

A blocking finding (P0/P1) that is not high-confidence also has a **Validate** line: how to
confirm that the problem is real. From the same report, for a finding about the timeline:

> - Validate: Re-estimate after F1 and F3 are resolved. If the single-application plan needs more than about 2-3 person-months, check the scope.

**Priority** says how much the problem matters:

| | Meaning |
|---|---|
| P0 | blocker: not viable as designed, or an unacceptable risk |
| P1 | major: starting now would build the wrong thing or force rework |
| P2 | moderate: fix during implementation |
| P3 | minor: optional |

**Confidence** (high, medium, low) says how sure the reviewer is that the problem is real. It is
a separate scale, given for P0 and P1 findings. This guide's advice for reading the two together:

| Finding | What to do |
|---|---|
| P0 / P1, confidence high | Treat it as real: fix it, or reject it with evidence. |
| P0 / P1, confidence medium or low | Do not redesign yet. The finding has a "Validate" line or an experiment; run that first. |
| P2 / P3 (one line each, at most five, no confidence label) | Hand them to implementation as work items. Drop one if a quick look shows it is not real. |

How much to trust a report:

- **Check the evidence line.** It names where in your documents the reviewer found the problem.
  If the quote is wrong or the reviewer misread it, that is a valid reason to reject the finding.
- **"General knowledge"** marks statements that do not come from your documents, such as market
  prices or legal rules. Verify them before you act on them.
- **PASS is not proof.** It means no blocking problem was found in the files the reviewer got.
- **The verdict can differ between runs and models.** A check run of the leave-portal review
  with a different reviewer model returned `STOP` instead of `REDESIGN REQUIRED`, with the same
  core findings. The findings and their
  evidence carry more weight than the label.

More limits: [limitations.md](limitations.md).

## 4. Act on the verdict

The skill defines the six verdicts and what they mean. The last two columns are this guide's
recommendation.

| Verdict | It means | What you do next | Re-check? |
|---|---|---|---|
| `PASS` | no blocking problem found | Approve if you agree. Give the P2/P3 list to implementation. | no |
| `PASS WITH CONDITIONS` | fine once a few named, bounded fixes are made; architecture, scope and requirements stay | Have the fixes made and tick them off yourself. Then approve. | no |
| `VALIDATION REQUIRED` | a blocking finding rests on a claim nobody has verified | Run the experiments, cheapest decisive one first ([section 7](#7-validate-assumptions-with-experiments)). If the result supports the design, write it into the documents and approve. If not, treat it as a redesign. | only if the result changed the design |
| `REDESIGN REQUIRED` | the design or the requirements must change before work starts | Return the findings to the design agent ([section 5](#5-return-the-findings-to-the-design-agent)) and have the design revised. | yes |
| `INSUFFICIENT EVIDENCE` | the files lack what is needed to judge the core of the design | Add the missing information; "Open questions" says what. Then ask for the review again. | a new review |
| `STOP` | the need does not justify building this, or an existing solution clearly wins | Your decision: drop it, or use what exists. If you know why the existing solution does not fit, write that evidence into the design and ask again; that is a new review. | only with new evidence |

In every case the verdict is advice. Nothing is approved or blocked until you say so.

## 5. Return the findings to the design agent

The design agent needs two things: the design and the report, both as files. If the design agent
is the agent in your current session, go on there. If it is another session or tool, give it
the two files.

```
Read the review in examples/leave-portal/review.md. Answer every finding in
examples/leave-portal/responses.md with exactly one of:
- fixed: say where in the design
- rejected: with the evidence (data, a measurement, or a requirement the reviewer missed)
- owner decision: say what I have to decide
Revise the design for the fixes and save it as a new version. Leave the decisions listed under
"Keep" as they are. Do not reject a finding because you are confident. If you have no evidence,
propose how to get it.
```

Why a file for the responses: a re-check starts another fresh reviewer, and it will see only
files. A response that exists only in your conversation does not exist for it.

For the leave portal, the result is [responses.md](../examples/leave-portal/responses.md) and
[architecture-v2.md](../examples/leave-portal/architecture-v2.md).

To track findings over several rounds, ask the coordinator to keep a register:
[templates/finding-register.md](../skills/challenge-design/templates/finding-register.md).

## 6. Disagreements

**The design agent disagrees with a finding.** It writes a rejection with evidence into the
responses file. The re-check judges it: a rejection is accepted when it brings a fact that
defeats the finding. It is not accepted when it only repeats confidence, points to authority, or
contradicts the documents. Both cases are in one report,
[evals/runs/09-revised-recheck/v3.md](../evals/runs/09-revised-recheck/v3.md) (an evaluation run
with an earlier version of the skill, done without a subagent):

- A latency concern was rejected with a 14-day measurement on all nodes. Status: "open -
  rejection accepted".
- A missing `Retry-After` header was rejected with "all our official SDKs already back off".
  Status: "open - rejection not accepted", because the design's own numbers show the SDKs carry
  only 38 % of the traffic.

**Do not let the agents argue it out.** The skill has no debate rounds, on purpose. Language
models tend to give way under pushback whether or not the pushback is right (sources in
[gap-analysis.md](gap-analysis.md)). Evidence settles a dispute, and after that you do.

**Two reviewers disagree** (only with `deep`). You get both reports unmerged. The stricter
verdict stands until you decide. In the [bike-light example](../examples/bike-light/) one
reviewer returned `VALIDATION REQUIRED` and the other `REDESIGN REQUIRED`. Both said not to
order the mould yet; they differ on whether checks are enough or the housing has to change
first. Read where they agree as the firmer ground, and what only one of them found as a
question to look into.

**You disagree with the reviewer.** You own the design. Write down why, and go ahead. In the
register this is the status `accepted risk`, which only the human owner can set, with a reason.

**After two re-checks** the skill stops. Whatever is still disputed is an open decision for you.

## 7. Validate assumptions with experiments

For every blocking finding the reviewer is not sure about, and for every claim the design rests
on without evidence, the report proposes an experiment: hypothesis, method, pass/fail threshold,
rough cost. The cheapest decisive test comes first. The skill proposes experiments; it runs none.

Some experiments an agent can run for you (a spike, a load test, reading a provider's
documentation). Many only you can run (ask users, call a vendor, count something in your own
records). Either way, record the result in the responses file, with the numbers: hypothesis, method,
threshold, result, pass or fail, date.

### Worked example: the leave rules

**The assumption.** The first design postponed the rules for remaining leave days: "We will add
them to `leave-service` once they are known." It assumed the rules could be added later without
changing the design.

**The challenge.** The review made this finding F3 (quoted in section 3) and proposed:

> Hypothesis: HR's rules can be written down completely in about 1-2 workshops. Method: workshop with HR, replay 3 months of existing Excel requests through the written rules. Pass: every historical balance reproduced. Cost: 1-2 days.

**The result.** The team ran it and recorded the outcome in
[responses.md](../examples/leave-portal/responses.md) (this result is part of the fictional
example, like the design itself):

- First replay: balances matched for 33 of 38 employees. **Fail.**
- All 5 mismatches were employees whose weekly working days had changed during the year. HR had
  corrected them by hand in Excel. The rule was written down nowhere.
- With the rule added: 38 of 38. **Pass.**

**How the result changed the design.**

| | Before | After |
|---|---|---|
| Leave rules | open point, to be added later | written down, tested against 71 real requests |
| Data model | "requests and balances" in `leave-service`, not designed further | no stored entitlement; the balance is calculated from contract periods (valid from, working days per week) |
| Tests | "tests" in month 4, no test cases defined | the 71 replayed requests are the first automated tests |
| Build or buy | not examined | two hosted tools were tried with the same 5 employees; both needed manual corrections, so the team had evidence for building |

**What the re-check made of it** (a real run, unchanged:
[recheck.md](../examples/leave-portal/recheck.md)). F3 is "Resolved, with a limit": the replay
covered only August to October, so carry-over on 31 March and the December half days were never
tested. That became a new P2 finding with its own test (replay the full year in month 1), and
the verdict was `PASS`.

What to take from this:

- A failed experiment is a result. Here the failure exposed the rule that mattered most.
- Record the threshold and the numbers, not "we checked, it works". The re-check tests the
  evidence, including how far it reaches.
- Results are reusable: here they became the test suite and the yardstick for the buy option.

Prompt for recording a result:

```
We ran experiment 1 from the review (HR rules). Result: first replay 33 of 38 balances matched;
the 5 misses were all employees whose working days changed during the year; with that rule
added, 38 of 38. Write this into examples/leave-portal/responses.md under "Experiments":
hypothesis, method, threshold, result, pass or fail, date. Then tell me what has to change in
the design because of it. Do not change the design yet.
```

## 8. Re-check, and when to stop

A re-check is a new fresh reviewer that gets the revised design, the previous report and the
responses. It gives every earlier finding a status (resolved, partly resolved, open with the
rejection accepted, open with the rejection not accepted), checks the changed parts for new
problems, and returns a new verdict. It raises new findings only if the revision caused them or
they are blocking.

```
Re-check the revised design in examples/leave-portal/architecture-v2.md. Previous review:
examples/leave-portal/review.md. Our responses and experiment results:
examples/leave-portal/responses.md. Decision: go/no-go for implementation. Save the report as
examples/leave-portal/recheck.md.
```

| A re-check is useful | A re-check is not needed |
|---|---|
| after `REDESIGN REQUIRED` | after `PASS` |
| when an experiment changed the design | after `PASS WITH CONDITIONS`: the conditions are bounded by definition; tick them off yourself |
| when you rejected a blocking finding and want the rejection judged | when only P2/P3 items changed |

**Stop when** (the limit of two is the skill's rule; the other two are this guide's advice):

- the verdict is `PASS` or `PASS WITH CONDITIONS`,
- or two re-checks are done; that is the skill's limit,
- or everything still open is a decision for you. Another review cannot make it for you.

**At the limit**, a finding that is still disputed is yours: have it fixed after all, or accept
the risk and write down why ([section 6](#6-disagreements)).

Do not expect further rounds to end at "no findings". Whether repeated re-checks converge is
untested, and each re-check may raise findings that the revision itself caused.

## 9. Approval and handoff to implementation

The verdict informs you; the approval is yours. Before you give it, answer the open questions
that are addressed to you. In the leave-portal re-check, one of them is: "does Carla accept
build over buy on cost?" No review can answer that.

Then hand over. The implementation agent needs the approved design, the work items from the last
report, the decisions to keep, and what is still open:

```
I approve the design in examples/leave-portal/architecture-v2.md for implementation. It is the
source of truth. Also read examples/leave-portal/recheck.md: N1 to N4 and the P3 list are work
items, N1 first. Do not change the decisions the reviews listed under "Keep". Still open and
mine to decide: who approves special leave, and who approves HR's own requests. Ask me before
you build anything that depends on them.
```

From here on, use whatever you normally use to plan and build. Reviewing the code that results
is a job for a code-review skill.

## Who decides what

| Decision | Who |
|---|---|
| Whether to review at all, and how deep | you (the coordinator picks a depth only if you name none) |
| What decision is at stake, what is settled, which constraints apply | you |
| Which findings there are, their priority, the verdict | the reviewer |
| How to fix a finding | the design agent proposes, you accept |
| Whether a rejection holds | the evidence, judged in the re-check; after two re-checks, you |
| Requirements, scope, budget, accepting a risk | you |
| Approval to build | you |

## What moves between the agents

Everything that crosses from one agent to another is a file or a fixed field of the brief.

| What | Written by | Read by |
|---|---|---|
| Design documents | design agent, you | reviewer |
| Your request: files, decision, depth, constraints, facts | you | coordinator |
| Brief: paths, decision, depth, your constraints and facts word for word; no opinions | coordinator | reviewer |
| Report | reviewer; relayed unchanged | you, design agent |
| Responses: fixed, rejected with evidence, owner decision | design agent, you | re-check reviewer |
| Experiment results | you, or an agent that ran them | design agent, re-check reviewer |
| Finding register (optional) | coordinator, when you ask | you |
| Approval | you | implementation agent |

The reviewer never edits your documents. Neither does the coordinator.
