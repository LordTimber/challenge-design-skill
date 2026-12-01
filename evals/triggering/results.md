# Routing test of the skill description (T6)

**Question:** Does an agent choose `challenge-design` when it fits, and not when a neighboring
skill is responsible?

**Setup:** [cases.json](cases.json) contains 7 skills with their real descriptions (four
superpowers skills, two from mattpocock, `challenge-design`). In addition there are 20 requests:
10 that should trigger `challenge-design` (DE/EN, hardware, PRD, RFC, ADR, re-check, go/no-go),
and 10 borderline or negative cases (PR review, debugging, brainstorming, writing a plan, "grill
me", interview request, writing a spec, implementing, summarizing, checking code against
requirements). Sonnet, 3 repeats, based on the descriptions only. Script:
[`trigger.workflow.js`](../scripts/trigger.workflow.js).

**Result:** 20/20 requests assigned correctly (10 positive, 10 borderline and negative cases),
identical in all 3 repeats. All 20 requests were in one prompt, which makes contrastive assignment
easier.
The trickiest distinctions held:
- n10 "Ask me hard questions one at a time" → `grilling` (3/3)
- n09 "Check that the code meets the requirements before I merge" → `requesting-code-review` (3/3)
- p09 "Stress-test this implementation plan" → `challenge-design` (3/3), even though `grilling`
  also mentions "stress-test".

**Limitations:** The raw outputs of the three runs were not kept; the repository contains only
the requests and the expected assignments in `cases.json`. This is an approximation. Real
triggering in Claude Code also depends on the other installed skills and on the conversation
context. The requests come from the developer of the skill and are therefore worded rather
unambiguously. Ambiguous cases such as "Kannst du dir das Konzept mal anschauen?" (Can you take a
look at the concept?) are not covered.
