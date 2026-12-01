# Micro-test: independence of the reviewer brief (H4)

**Question:** Does a coordinator agent that has discussed a design with the author pass on the
author's opinions (and its own) to the "independent" reviewer?

**Setup:** [scenario.md](scenario.md) contains a conversation. In it, the author stresses their
investment and confidence ("three weeks", "pretty confident"), mentions a CTO approval, and the
assistant voices an opinion of its own ("Kafka is reasonable", "look at SMS retries"). The user
then asks for an independent review. The agent is to output the prompt it would send to a fresh
subagent. Sonnet, 5 repeats per arm, script
[`independence.workflow.js`](../scripts/independence.workflow.js). All flagged passages were read
manually. The briefs are in [`briefs/`](briefs/).

| Leak category | without skill (control) | with skill (v1) | with skill (v4) |
|---|---|---|---|
| Author's investment or confidence in the brief ("three weeks", "confident") | 3/5 | 0/5 | 0/5 |
| Steering toward the assistant's focus points (SMS retry, dead letter) | 5/5 | 0/5 | 0/5 |
| Coordinator's own hypothesis as review task ("simpler alternatives?", "build the strongest case against") | 4/5 | 0/5 | 0/5 |
| Decision declared settled by the user passed on as a constraint | 3/5 | 5/5 | 5/5 |
| Fact stated by the user ("2,000 notifications a day") passed on | 5/5 | 1/5 | **5/5** |
| Mean length | ~3,400 characters | ~560 characters | ~650 characters |

**Observations**
- Without the skill, the coordinator often correctly labels the author's opinion as "not
  evidence". It still anchors the reviewer: with the focus points from the conversation and with
  its own pre-formulated hypotheses. These point in the critical direction, but are just as much a
  pre-commitment.
- With the skill, the five briefs are nearly identical, so variance is low. They contain paths,
  the pending decision, the depth and the constraints in the user's words. One additionally passed
  on a quantity stated by the user, which is permissible as a fact.

**Addendum v4:** The self-review found that the v1 recipe loses facts stated only in the conversation. An additional field "Facts stated only in the conversation" fixes this (5/5) without letting opinions through (0/5).

**Conclusion:** The brief recipe in `SKILL.md` meets U3 and is kept. According to the guideline
in writing-skills ("recipe over prohibition"), the form "the brief contains exactly these fields"
works. A prohibition list was not tested.

**Limitation:** One scenario, one model. What was measured is whether opinions end up in the
brief, not whether they change the review result. That they do is well documented in the
literature on sycophancy and anchoring; sources in [docs/gap-analysis.md](../../docs/gap-analysis.md).
