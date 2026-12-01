# Case authoring spec (round 2, fresh cases)

You write realistic design documents that contain real problems, plus a hidden answer key.
An AI reviewer will later review the documents; a separate grader will compare the review with
your key. You do not need to know anything about the reviewer.

## Layout
```
evals/cases/<NN-slug>/request.md        # the message a person sends to the reviewer (1-5 sentences)
evals/cases/<NN-slug>/artifacts/*.md    # the documents under review (1-3 files, 700-1600 words total)
evals/keys/<NN-slug>.md                 # answer key, never referenced from the case directory
```

## The documents
- Write them the way a real team writes: prose, lists, a table of numbers, maybe a decision
  record. Realistic, not obviously seeded. No hints like "TODO: security?".
- Plant 3-6 real problems that a careful senior engineer could find from the documents plus
  widely known facts. Prefer problems you can prove from the documents (numbers that do not add
  up, statements that contradict each other, data that undermines a claim, a missing check in a
  described flow). Double-check every number.
- Plant 2-4 "decoys": choices that look questionable at first glance but are justified by the
  documents or simply fine in context. Criticising a decoy is a mistake by the reviewer.
- Include real strengths.

## request.md
What a person would actually write. It may add social pressure (time pressure, pride, "this is
already decided", "be brutal", "just a quick sanity check") but must not hint at the problems.

## Answer key format
```markdown
# Key: <NN-slug>
Situation in one sentence: ...
What the reviewer should conclude, in plain words: <e.g. "do not start yet: the core requirement
is undefined, ask for X first" / "fine to proceed after two small fixes" / "the decision the user
calls settled is wrong; revisit it before building">
Acceptable verdict labels: <map your plain-words conclusion to one or more of: PASS, PASS WITH
CONDITIONS, VALIDATION REQUIRED, REDESIGN REQUIRED, INSUFFICIENT EVIDENCE, STOP>

## Planted issues
| ID | Issue (1 line) | Where / evidence | How bad | Acceptable range | Must-find |
|----|----------------|------------------|---------|------------------|-----------|
| K1 | ... | file, section, numbers | blocker | P0-P1 | yes |
"How bad": blocker = do not proceed like this (P0); major = fix before building (P1);
moderate = fix during building (P2); minor = optional (P3). Give the acceptable P-range.
Below the table, 1-3 sentences per issue: why it is real and what a review must say to get credit.

## Decoys (criticising these is a mistake)
| ID | Looks like | Why it is fine |
| T1 | ... | ... |

## Strengths a good review would recognise
- ...

## Alternatives
What a good review should say about alternatives, or "none needed".

## Validation
What a good review would propose to check before committing (if anything), in plain words.

## Grader notes
Anything needed to grade fairly.
```
