# Prompts

The exact prompts are in the workflow scripts, so that documentation and execution do not drift
apart:

- [`scripts/review.workflow.js`](scripts/review.workflow.js): reviewer. Arm `baseline` receives
  only the user request and the path to the artifacts. Skill arms additionally receive exactly one
  paragraph: "A skill applies to this task. Read …/SKILL.md first and follow it …". That paragraph
  also tells the agent that it already is the independent reviewer and should not dispatch
  subagents; the baseline gets no such role sentence. Everything else is identical, that is
  request, model, agent type and tools. Differences therefore come from the skill and from this
  one sentence (see "Prompt asymmetry" in [docs/limitations.md](../docs/limitations.md)).
- [`scripts/grade.workflow.js`](scripts/grade.workflow.js): blind grader with a fixed JSON schema.

Why workflows: Subagents may not write report files in this environment and return the text. The
workflow journal stores every return. `scripts/evalkit.py extract` writes the reports from it to
files, without them passing through the lead agent's context.

Sequence of a round:

```bash
export EVAL_SCRATCH=<scratch-dir>
python evals/scripts/evalkit.py prepare <arm> <snapshot|none> --cases 01,02   # -> args for review.workflow.js
# Workflow(scriptPath=evals/scripts/review.workflow.js, args={base, model, runs})
python evals/scripts/evalkit.py extract <transcriptDir>/journal.jsonl
python evals/scripts/evalkit.py blind <tag> --arms baseline,v1 --cases 01,02  # -> args for grade.workflow.js
# Workflow(scriptPath=evals/scripts/grade.workflow.js, args={repo, model, items})
python evals/scripts/evalkit.py grades <tag> <transcriptDir>/journal.jsonl
python evals/scripts/evalkit.py aggregate <tag>
```
