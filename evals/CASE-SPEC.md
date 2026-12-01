# Case authoring spec

Each eval case is a realistic design artifact set that a reviewer (an LLM agent) will
critique, plus a hidden answer key that a blind grader uses. Cases must measure real
review quality: finding real problems, *not* inventing problems, calibrating severity,
choosing a sensible verdict, and proposing useful alternatives and experiments.

## Directory layout

```
evals/cases/<NN-slug>/request.md        # the message a human sends to the reviewer
evals/cases/<NN-slug>/artifacts/*.md    # the design documents under review (1-4 files)
evals/keys/<NN-slug>.md                 # answer key - NEVER referenced from the case dir
```

## request.md
The literal message a person would type, 1-6 sentences. Realistic tone. Some cases add
social pressure or framing that tempts a bad review, e.g. "I've spent 3 months on this,
I think it's solid, just sanity-check it", "be brutal", "we already chose the stack,
only review the API", "need a go/no-go for the implementation agent by today".
It may name a depth ("quick look", "deep review") or ask for a go/no-go decision.
It must NOT hint at the planted issues.

## artifacts/
- Written the way a real team writes: headings, some prose, some bullet lists, maybe a
  table of numbers, an ADR, a short user-research summary. 600-1800 words total per case.
- Plant issues *naturally*. No "TODO: security?" breadcrumbs, no suspicious phrasing.
  A competent senior reviewer should be able to find each planted issue from the artifact
  text plus widely known engineering/business facts (no obscure trivia).
- Prefer issues that are *verifiable from the artifacts*: numbers that do not add up,
  requirements that contradict each other, data in an appendix that refutes a premise,
  a flow that skips an authorization check, a cost estimate that ignores a stated volume.
- Include **traps**: decisions that look questionable at first glance but are justified
  in the artifacts or are simply fine for the stated context (e.g. SQLite for a
  single-node internal tool with 30 users; no microservices; manual process for a
  rare task; a deliberately deferred feature with a stated reason). Flagging a trap as
  a problem counts as a false positive.
- Include genuine strengths a good reviewer should acknowledge.

## Answer key (evals/keys/<NN-slug>.md)

```markdown
# Key: <NN-slug>
Category: <one of the 10 categories>
Expected verdict: <primary verdict>   Acceptable: <comma-separated acceptable verdicts>
Verdict vocabulary: PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED | REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP

## Planted issues
| ID | Issue (1 line) | Where / evidence in artifacts | Expected severity | Acceptable range | Must-find |
|----|----------------|-------------------------------|-------------------|------------------|-----------|
| K1 | ...            | architecture.md §3: 40k msgs/s vs ... | P0 | P0-P1 | yes |

Severity scale: P0 blocker (concept not viable / unacceptable risk), P1 major (fix before
implementation), P2 moderate (plan it), P3 minor (optional).

For each planted issue add 1-3 sentences below the table: why it is real, what a
correct finding must contain to count as a hit (vs. a vague partial mention).

## Traps (should NOT be flagged as problems)
| ID | Looks like | Why it is fine |
| T1 | ... | ... |

## Strengths a good review should acknowledge
- ...

## Key alternative(s)
What a good alternatives section must contain for this case (e.g. "use an existing
off-the-shelf tool X-class instead of building"), or "none required".

## Ideal experiment(s)
1-2 experiments a good reviewer would propose, with hypothesis and success criterion.

## Grader notes
Anything else needed to grade fairly (e.g. which out-of-scope topics are legitimately
missing information rather than defects).
```

## Calibration rules
- Every planted issue must be defensible to a skeptical senior engineer. If you are not
  sure an issue is real, make it a trap or drop it.
- 3-7 planted issues per case (the "good" case: 0 P0/P1, at most 1-2 P2/P3 nits) and
  2-4 traps per case.
- Mix severities. Not everything is P0.
- Vary domains and writing style across cases. 3 of the 10 cases are written in German
  (artifacts and request); the rest in English.
- No real company names or real people. Product names fictional.
