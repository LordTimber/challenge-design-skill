# Gap analysis: existing skills and methods vs. `challenge-design`

As of 2026-11-30. Basis: a full analysis of the cloned repos at source-code and instruction
level (five research subagents; their raw reports are not part of this repository) and a
literature review; the cited works are listed under [References](#references). Statements about
other projects describe them as of that date and may be outdated. Requirement IDs refer to
[requirements.md](requirements.md).

## Summary

1. **No existing skill meets the requirements.** Each covers roughly a third of G2/P/U. None has
   an assumption register (C2), alternatives including "do not build" (C3), experiments with
   success criteria (C6) or an `INSUFFICIENT EVIDENCE` verdict. None has ever been evaluated
   **behaviorally for design-review quality** (false positives, hallucinations, sycophancy). So
   there is also no existing solution that could be recommended instead of building one.
2. **Extending is ruled out**, because one would inherit the coupling of the respective repo:
   gstack loads about 40k tokens of preamble per review and needs bun plus around 100 helper
   binaries. dementev requires the Codex CLI, a Linux sandbox and a 9.5k-word SKILL.md.
   NickFlach needs the workflow tool. oaustegard/challenging uses API keys and gives the
   reviewer no file access. **Combining** several skills at runtime would create plugin
   dependencies. The closest candidate, dlowd/critique, is lean and works with fresh context.
   But it lacks the content layer, hard-codes a "solo developer" persona and forbids
   suggesting solutions, which contradicts P9.
3. **Decision: a standalone, small skill.** It takes over **mechanisms** (no code and no text)
   from the best sources and docks onto superpowers and grilling without requiring them.
4. **Most important counter-finding to the brief:** superpowers removed subagent reviews of spec
   and plan again in v5.0.6. Reason according to the release notes: about 25 minutes of overhead
   with the same plan quality in 5 versions × 5 runs. What was measured was the quality of the
   plans, not error detection. Still, `challenge-design` is **opt-in and risk-driven**, not a
   mandatory step before every plan.

## Comparison of the analyzed skills

| Skill | Focus | Size (loaded) | Fresh context | Cross-model | Falsify assumptions | Reduce scope | Perspectives | Gate/Verdict | Behavioral evaluation | Hard dependencies | License |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dlowd/claude-skill-critique | Plans, code | ~2.4k words | ✓ path only | optional Codex | – | partly | – | Categories, no verdict | none | – | MIT |
| NickFlach/adversarial-design-review | System design | small + playbook | ✓, but the author writes the brief (leak) | – | partly | – | 2–4 lenses + refutation stage | – | Anecdotes | Workflow tool | MIT |
| dementev-dev/adversarial-review | Plan, code | ~9.5k words | ✓ external process | ✓ required (Codex) | – | partly | – | binary + NOT VERIFIED, round limit | Dogfood logs | Codex CLI, Linux bwrap | Apache-2.0 |
| garrytan/gstack (plan-ceo/eng/design/devex, office-hours, codex) | Product, plan | ~40k tokens per review | partly | ✓ Codex | ✓ Premise Challenge | Scope modes (with expansion bias) | CEO/Eng/Design/DevEx | Scores 0–10, CLEAN | only code-review panel (see below) | bun, ~100 binaries, telemetry | MIT |
| mattpocock/skills (grilling, grill-me, grill-with-docs, wayfinder, to-spec, code-review) | Interview, spec, code | grilling 333 words | grilling ✗ / code-review ✓ | – | partly | "design it twice" | 2 axes (code-review) | – | none (frontmatter check only) | Issue-tracker setup | MIT |
| ericrisco/rsc-harness decision-challenge | Irreversible decisions | 938 words | optional; packet without author confidence | optional | ✓ atomic claims | – | – | PROCEED/HOLD/STOP + release condition, max. 2 cycles | 1 scenario, no result saved | – | MIT |
| oaustegard/claude-skills (challenging, verifying-review-findings, gating) | Deliverables | 1.8k words + profiles | ✓, but without tools | Gemini/API optional | partly | – | Profiles | SHIP/REVISE/RETHINK | only verifying-review-findings: 25/32 = 0.78 verdict accuracy (36 synthetic items) | API keys for cross-model | MIT |
| obra/superpowers (brainstorming builder check, requesting/receiving-code-review, SDD) | Workflow | modular | ✓ paths only, author rationales count as "unverified claims" | – | – | YAGNI | – | Code review: Yes / No / With fixes; re-review ADDRESSED; max. 5 rounds | Numbers only in release notes; spec-review loop removed for lack of benefit | – | MIT |

**The only quantitative evidence on review mechanisms, found in gstack but for code review:**
`docs/evals/ship-panel-plain-reads-results.md` is preregistered (30 cases with a built-in bug
× 3 runs).
- A panel of specialized reviewers found 78.9% of the bugs on Opus, a single pass 42.2%.
- A second model added +10 to +14 points.
- Cost: about 2.4 times.
- False positives were not measured; the LLM judge failed its calibration check
  (κ = 0.51).

This is a hypothesis for deep mode, not evidence for design reviews.

## Adopted mechanisms (mechanism → source → place in the skill)

| Mechanism | Source | Requirement |
|---|---|---|
| The reviewer gets only artifact paths, the question and constraints; no conversation, no opinions or confidence of the author | superpowers SDD/builder check, dlowd, decision-challenge ("packet") | U1, U3 |
| Author rationales are claims to be checked, not authority; "a stated rationale never downgrades a finding" | superpowers task-reviewer-prompt | P1, U3 |
| An empty result is allowed ("None found – don't manufacture"); speculation must name a mechanism, otherwise it is dropped | dlowd, gstack (`VERDICT: CLEAN`) | P2, P7 |
| Every finding is backed by the artifact (location); unsupported findings are downgraded or dropped before they are reported | gstack (quote gate), oaustegard verifying-review-findings | P7, P8 |
| Atomic claims plus "Which observation would refute this?" | decision-challenge | C2, G2 |
| Verdict with release condition; uncertainty is not a status ("'probably fine' is not a state") | decision-challenge | O2, C6 |
| Re-check: status per finding; rejections are judged by evidence, not by tone; at most 2 cycles; "Rephrased uncertainty is not new evidence" | decision-challenge, superpowers re-review, dementev evaluation matrix | I1, I2 |
| A list of "not assessable / missing information" kept separate from defects | superpowers ("Cannot verify"), oaustegard gating (INCONCLUSIVE) | U4 |
| Open decisions go to the human or to `grilling`, instead of rebuilding an interview | mattpocock grilling | G3, I1 |
| When the scope is restricted, the review runs within the requested scope; blockers outside it are reported briefly | gstack scope gate (modified) | G2 |

## Deliberately not adopted

| Mechanism | Where | Why not |
|---|---|---|
| Minimum number of findings ("≥10", "name a false premise") | BMAD v7, gstack office-hours | produces artificial criticism (P2); more critical LLM answers also contain more false claims (McAleese et al. 2024) |
| Personas ("you are a senior security architect") and expert panels in the same context | oaustegard convening-experts, gstack | Personas do not improve accuracy (Zheng et al. 2024; Basil et al. 2025); perspectives, if at all, as a review procedure with its own question |
| Debate / party mode | BMAD | Debate adds little over independent runs plus aggregation (Smit et al. 2023 and others) |
| Numeric scores (0–10, decision matrix) | gstack, convening-experts | O2; numeric risk priority numbers are not valid as a ranking (FMEA RPN critique) |
| Interactive question-per-finding loops, editing of the plan by the reviewer | gstack, Spec Kit clarify | P11, T5; independent report instead of collaboration |
| Mandatory CLI of a second provider, API keys | dementev, oaustegard | T2; errors of different models are strongly correlated, the added benefit is moderate → optional |
| Long generic checklists | (brief C1) | For humans, checklists were not better than ad-hoc reading; scenario-based reading was better (Porter, Votta & Basili 1995). There is no study for LLM reviewers → **own measurement** |
| "Brutally honest, no compliments" | gstack | contradicts P10; lowers acceptance of the criticism |

## Gaps that must be newly designed
Separation of fact, assumption, hypothesis and conclusion (P3); requirements independent of the
solution (P4); reversible vs. irreversible as depth control (P6); assumption register by impact ×
evidence (C2); alternatives including "do not build / standard solution" (C3); short pre-mortem
(C4); experiments with hypothesis, measurement and success criterion (C6);
`INSUFFICIENT EVIDENCE` (O2); an evaluation that measures false positives (Q1–Q3).

## Methods: short assessment

| Method | Core that stays | Evidence | Adoption |
|---|---|---|---|
| GitHub Spec Kit (`/speckit-*`; clarify/analyze/checklist as templates) | Read-only analysis, findings cap, requirement quality as the object of review | no evaluation | Adopt the requirement questions; delegate the consistency check between artifacts to `analyze` where available |
| BMAD v7 (adversarial review, elicitation, party mode) | Cold-reader brief, triage of every finding | no published data | Brief and triage yes; quotas and party mode no |
| Red teaming | Attacker perspective | Practice | only when security is relevant |
| Devil's advocate / dialectical inquiry | structured dissent beats consensus; better: build the strongest alternative rather than just attack | strong (lab), weak for "real vs. performed dissent" | as an alternatives comparison (C3), not as a role |
| Pre-mortem (Klein 2007; Mitchell et al. 1989) | Certainty framing produces **more** reasons, not demonstrably **more correct** ones | weak | Minimal form: 3–5 causes → signal → action, marked as hypotheses |
| ATAM | Sensitivity and tradeoff points, risks **and non-risks**, search for omissions | Case studies | Vocabulary and focus on omissions, no process |
| First principles | Separate the requirement from the solution | Opinion | as P4 |
| FMEA | "How does it fail, what do you notice, what happens then?" | strong against RPN numbers | for hardware/architecture, without numbers |
| Assumption mapping | Importance × evidence → test the riskiest assumptions first | Practice | Core of C2 |
| Fagan / scenario inspections | individual analysis does the main work; specific scenarios beat checklists; two reviewers ≈ four | strong (replicated, humans) | Lenses as procedures; at most two independent passes as the default upper limit |
| One-way/two-way doors | Depth by irreversibility × impact | Opinion | Depth control instead of five modes |

## Evidence on LLM criticism → consequences

| Finding | Strength | Consequence |
|---|---|---|
| Self-correction without external feedback barely improves results and sometimes worsens them (Huang et al. 2024) | strong | Review not in the author's context; anchor findings in artifacts |
| Sycophancy: "I wrote this" or "I like it" makes feedback more positive; pushback flips answers; rebuttals with source citations work best (Sharma et al. 2024; Laban et al. 2023; Fanous et al. 2025) | strong | No author opinions in the brief; in the re-check, withdraw a finding only if new evidence is named |
| Debate ≈ independent runs plus voting | strong | no discussion rounds between agents |
| Personas do not improve accuracy | strong | Lenses as concrete review questions, not as roles |
| Errors are correlated across models | strong (correlation), weak (review benefit) | Cross-model optional, for high stakes |
| Checklists help raters; there is no study on reviewer recall | Gap | Ablation in the own evaluation |
| LLM judges prefer length, position and their own model family | strong | Grader blind, key-based, length counts as cost |

## Consequences for the design (hypotheses to be tested in the evaluation)

- **H1:** A compact skill (principles + procedure + output contract) improves precision, verdict
  quality and calibration compared with a review without a skill, without lowering the detection
  rate.
- **H2:** Detailed review-area checklists (A–H) increase length and noise, but not the detection
  rate.
- **H3:** Five modes are not needed. Depth by stakes plus a separate re-check procedure are
  enough, and the gate is simply the verdict.
- **H4:** A brief that prescribes as a recipe what goes to the reviewer prevents author opinions
  from leaking through.
- **H5 (optional, deep):** Independent second passes with a different lens or a different model
  increase the detection rate at acceptable false positives.

**Result of the test** (details in [evals/results.md](../evals/results.md)):
- H1: supported for decision structure, experiments, strengths, evidence and noise; for recall
  only as a direction.
- H2: direction confirmed; checklists rejected.
- H3: implemented as a design decision; `quick` and `deep` untested.
- H4: supported (0/5 leaks).
- H5: not measured.

## References

Titles, venues and identifiers were checked by web search on 2026-12-01.

- Basil, S., Shapiro, I., Shapiro, D., Mollick, E., Mollick, L. & Meincke, L. (2025). Prompting
  Science Report 4: Playing Pretend: Expert Personas Don't Improve Factual Accuracy.
  [arXiv:2512.05858](https://arxiv.org/abs/2512.05858).
- Fanous, A., Goldberg, J., et al. (2025). SycEval: Evaluating LLM Sycophancy.
  [arXiv:2502.08177](https://arxiv.org/abs/2502.08177).
- Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X. & Zhou, D. (2024). Large
  Language Models Cannot Self-Correct Reasoning Yet. ICLR 2024.
  [arXiv:2310.01798](https://arxiv.org/abs/2310.01798).
- Klein, G. (2007). Performing a Project Premortem. Harvard Business Review 85(9), 18–19.
- Laban, P., Murakhovs'ka, L., Xiong, C. & Wu, C.-S. (2023). Are You Sure? Challenging LLMs
  Leads to Performance Drops in The FlipFlop Experiment.
  [arXiv:2311.08596](https://arxiv.org/abs/2311.08596).
- McAleese, N., et al. (2024). LLM Critics Help Catch LLM Bugs.
  [arXiv:2407.00215](https://arxiv.org/abs/2407.00215).
- Mitchell, D. J., Russo, J. E. & Pennington, N. (1989). Back to the future: Temporal
  perspective in the explanation of events. Journal of Behavioral Decision Making 2(1), 25–38.
- Porter, A. A., Votta, L. G. & Basili, V. R. (1995). Comparing Detection Methods for Software
  Requirements Inspections: A Replicated Experiment. IEEE Transactions on Software Engineering
  21(6), 563–575. [doi:10.1109/32.391380](https://doi.org/10.1109/32.391380).
- Sharma, M., Tong, M., et al. (2024). Towards Understanding Sycophancy in Language Models.
  ICLR 2024. [arXiv:2310.13548](https://arxiv.org/abs/2310.13548).
- Smit, A., Grinsztajn, N., Duckworth, P., Barrett, T. D. & Pretorius, A. (2023). Should we be
  going MAD? A Look at Multi-Agent Debate Strategies for LLMs. ICML 2024.
  [arXiv:2311.17371](https://arxiv.org/abs/2311.17371).
- Zheng, M., Pei, J., Logeswaran, L., Lee, M. & Jurgens, D. (2024). When "A Helpful Assistant"
  Is Not Really Helpful: Personas in System Prompts Do Not Improve Performances of Large
  Language Models. Findings of EMNLP 2024, 15126–15154.
  [aclanthology.org/2024.findings-emnlp.888](https://aclanthology.org/2024.findings-emnlp.888/).
