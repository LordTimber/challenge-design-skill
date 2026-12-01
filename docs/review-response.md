# Handling the independent reviews

Two reviews ran with fresh context on Claude Opus 5.5, without the developer's opinions in the
brief:
- [evals/self-review.md](../evals/self-review.md) (German): `challenge-design` (version v3)
  reviews itself. Verdict: VALIDATION REQUIRED for the claim "universal".
- [review-evaluation-methodology.md](review-evaluation-methodology.md): methodology critique of
  the evaluation.

Each response follows the skill's own re-check scheme: fixed, rejected with evidence, or open.

## Self-review (v3)

| Finding | Response | Status |
|---|---|---|
| F1 "universal" not supported, Haiku result negative | Claim in README and `limitations.md` narrowed to "evaluated with Sonnet in Claude Code"; model recommendation in `SKILL.md`; POSIX install command added | fixed (docs); portability to other providers **open** |
| Brief loses facts from the conversation | Field "Facts stated only in the conversation" added and tested: 5/5 adopted, 0/5 opinion leaks | fixed, measured |
| Deep mode: merge contradicts "pass on unchanged"; third-party provider without consent | No more merge, both reports go on unchanged, the stricter Verdict applies; consent before third-party provider; marked as "not evaluated" | fixed, untested |
| P2 cap collides with security; P0 triggers REDESIGN automatically; INSUFFICIENT EVIDENCE without precedence | Exception for unacceptable risks; REDESIGN only if the fix changes what is built; precedence for INSUFFICIENT EVIDENCE | fixed; precedence rule measured as **ineffective** in cases 08/11 |
| Evaluation claims too strong | `results.md` and `design-decisions.md` rewritten (see below) | fixed |
| Workflow never tested end to end | Brief generation tested separately, the full chain not | **open** |

## Methodology critique

| Point | Response | Status |
|---|---|---|
| K1 Rubric measures the skill format, no format control | **Format control arm** and Lite arm run over 9 cases: The full skill beats the Format arm in the ranking 9/0 (p = 0.004), consistent in direction on substance | fixed, measured |
| K2 Case 10 misrepresented | Corrected in `results.md`, example replaced; the rule "settled ≠ right" is now documented as "not reliable" (v4: 2/3) | fixed |
| W1 Statistical overreach | "confirmed" replaced by "direction" or sign test with n and p; paired analysis (`evalkit.py paired`) | fixed |
| W2 Dev figures as headline figures | Headline figures now come from the 9-case round with fresh cases; dev rounds marked as "in-sample"; violation of the decision rule in v3 named | fixed |
| W3 Grader contrast effects | Documented; claims now only from paired comparisons within the same round | partial; individual grading **open** |
| W4 Verdict additional conditions | Grader now reports "label in set" and "correct incl. conditions" separately | fixed (last round) |
| W5 Severity tied to labels | Label effect mentioned; the final-round value (6/0, five of the six wins in known cases) replaces the dev value and is reported as direction only | partial |
| W6 Fewer valid additional findings | Reported in `results.md` (rows "Valid extra findings") and `design-decisions.md` (#9) | fixed |
| W7 Holdout not untouched | Procedure described correctly; three fresh cases added, from an author who knew neither the skill nor its report format. v4 itself was written after the earlier cases, so only these three are untouched for it | fixed |
| W8 Case creation biased, no humans | Fresh cases from a plain-language specification; its key format still uses the Verdict labels and the P scale; human comparison **open** | partial |
| W9 E labels without isolation | Labels E / E-package / L / U introduced | fixed |
| G1 Haiku sample small | n stated | fixed |
| G2 Routing overstated | Worded as "20/20, 3× stable" | fixed |
| G3 Role set only in the skill arm | documented; irrelevant for the shipped use | open (measurement detail) |
| G4 Length effect | Length counts as a cost; the skill also wins in cases where it is shorter | documented |
| G5 Contradictions between documents | aligned | fixed |

## Open, with estimated effort

1. Portability to a non-Claude model in its own environment: about 20 reviewer and 5 grader runs.
2. Human comparison: A senior engineer grades 20 reports blind (about 10 h), then Cohen's κ
   against the LLM grader.
3. End-to-end test from a real conversation: coordinator chooses files, depth and brief, on three
   cases.
4. Repeat runs (≥ 2 per arm) for confidence intervals.
5. Better detection of `INSUFFICIENT EVIDENCE` and more reliable "settled ≠ right". Both need new
   cases, because the existing ones are used up.
