# Examples

Two everyday cases. Each folder holds the document that was reviewed and the skill's report.
The leave portal also shows what comes after a report.

| Example | Situation | Verdict | What it shows |
|---|---|---|---|
| [physio-booking/](physio-booking/) | A physiotherapy practice wants online booking for follow-up appointments through a hosted service. Small, cheap, easy to undo. Depth `quick`. | PASS WITH CONDITIONS | No false alarm on a sound plan: one condition (health data in a free-text field), everything else as open questions. A quick review stays short. |
| [leave-portal/](leave-portal/) | Three part-time IT staff plan six microservices, Kafka and their own Kubernetes cluster for a leave-request tool used by 45 people. Depth `standard`. | REDESIGN REQUIRED | Overengineering, named with numbers from the document itself; a simpler build and buying are offered as alternatives; the right decisions (single sign-on, CSV export) are kept. |
| [leave-portal/](leave-portal/), continued | The team answers the findings, runs the two proposed experiments and revises the design. Re-check, depth `standard`. | PASS | The whole loop: [responses.md](leave-portal/responses.md) → [architecture-v2.md](leave-portal/architecture-v2.md) → [recheck.md](leave-portal/recheck.md). Every earlier finding gets a status; an experiment that first failed changed the data model; the re-check still finds the limit of that evidence. |

## How a review runs

The user asks in Claude Code, for example:

> Please challenge our Leave Portal architecture in `examples/leave-portal/architecture.md`
> before we start building. Go/no-go for implementation. A standard review is enough.

The coordinator (the main agent, following `SKILL.md`) turns this into a brief and hands it to a
fresh subagent. The subagent sees only the brief, the document and `reviewer.md`, never the
conversation:

```
Review the design in: examples/leave-portal/architecture.md
Decision this informs: go/no-go for implementation
Depth: standard
User constraints: none
Facts stated only in the conversation: none
Previous review and responses: none
Read skills/challenge-design/reviewer.md and follow it. Return the report as your final message.
```

The coordinator relays the report unchanged. The paths in the briefs shown here are shortened to
repo-relative ones; in a real run the coordinator writes absolute paths, as the recipe in
`SKILL.md` asks.

Brief for the physio example, from the request "We want to go live with online booking in two
weeks. Can you challenge the plan in `examples/physio-booking/plan.md` before we start?":

```
Review the design in: examples/physio-booking/plan.md
Decision this informs: go/no-go for starting the rollout of online booking
Depth: quick
User constraints: "We want to go live with online booking in two weeks."
Facts stated only in the conversation: none
Previous review and responses: none
Read skills/challenge-design/reviewer.md and follow it. Return the report as your final message.
```

## How the re-check ran

Request: "We revised the leave portal after your review. Please re-check
`examples/leave-portal/architecture-v2.md`. The earlier review is `review.md`, our answers and
the experiment results are in `responses.md`. Go/no-go for implementation."

```
Review the design in: examples/leave-portal/architecture-v2.md
Decision this informs: go/no-go for implementation
Depth: standard
User constraints: none
Facts stated only in the conversation: none
Previous review and responses: examples/leave-portal/review.md (previous review), examples/leave-portal/responses.md (author's responses), examples/leave-portal/architecture.md (the version that was reviewed)
Read skills/challenge-design/reviewer.md and follow it. Return the report as your final message.
```

The [user guide](../docs/guide.md) walks through this example step by step.

## How these examples were made

The two input documents were written for these examples; all people and organisations in them
are fictional. Coordinator: Claude Opus 5.5 following `SKILL.md`; reviewers: Claude Sonnet 5.5.
One run each, nothing picked from several runs. The continuation of the leave portal was added
later: `responses.md` (including the experiment results and the owner's decisions) and
`architecture-v2.md` were written for the example, like the first design; `recheck.md` is the
unchanged report of one run with a Claude Sonnet subagent as the reviewer, which took a little
over one minute. `quick` is not covered by the evaluation (see
[docs/limitations.md](../docs/limitations.md)); the physio report is a single run of it.

The verdict can differ between runs and models. In a check run before the release, with the
reviewer on the session's default model instead of Sonnet 5.5, the leave-portal document got
`STOP` (use an existing tool instead of building one) rather than `REDESIGN REQUIRED`. The core
findings were the same: the platform is far too large for the need and the team, the leave rules
from HR come too late, and single sign-on and the CSV export should stay.

More reports, including German ones and a re-check of a revised design, are in
[evals/runs/](../evals/runs/), for example
[evals/runs/09-revised-recheck/v3.md](../evals/runs/09-revised-recheck/v3.md).
