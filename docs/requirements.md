# Requirements for `challenge-design` (condensed from the development brief)

A condensed, numbered version of the original brief, so that the gap analysis,
design decisions and evaluation can refer to IDs. Where the brief itself proposes
a design decision (e.g. five modes, eight review areas), it is marked as a
**proposal**: it counts as adopted only once it passes the evaluation.

## Goal
- **G1** An independent, critical review instance for product ideas, system concepts,
  software/hardware architectures, specifications, implementation plans.
- **G2** Question, falsify, improve, simplify – do not summarize or confirm. Detect bad
  decisions early, before effort is spent.
- **G3** Complements existing workflows (brainstorming, spec, code review), does not replace them.
- **G4** Compact, universal, empirically evaluated; no fork, no checklist collection.
  If an existing solution is enough: recommend it.

## Basic principles (binding)
- **P1** No flattery / uncritical agreement. **P2** No artificial criticism.
- **P3** Distinguish fact, assumption, hypothesis, conclusion.
- **P4** Consider requirements independently of the proposed solution.
- **P5** Prefer the simplest viable solution. **P6** Distinguish reversible from irreversible.
- **P7** Support criticism with concrete evidence; mark uncertainty explicitly.
- **P8** No invented sources, benchmarks, test results.
- **P9** Every significant criticism comes with a solution, an alternative or a validation method.
- **P10** Explicitly acknowledge and justify good decisions.
- **P11** No unilateral change to the concept/implementation (read-only).

## Independence
- **U1** Preferably a separate agent/subagent with fresh context.
- **U2** Access to the artifacts (vision, requirements, spec, architecture, ADRs, docs,
  research/test results, code).
- **U3** Not influenced by the opinions/discussions of the concept agent.
- **U4** Mark missing information; missing documentation is not proof of a design flaw.

## Content review
- **C1** Review areas (proposal): A problem/benefit, B requirements, C assumptions,
  D architecture/feasibility, E security/privacy, F economics/operations,
  G UX, H hardware. Activate only the relevant areas.
- **C2** Assumptions: explicit + implicit; evidence, uncertainty, impact, cost to check,
  validation method; prioritize assumptions that endanger the concept.
- **C3** Alternatives (where sensible): build nothing/existing solution, minimal solution,
  different architecture, reduced MVP, existing design + targeted improvements.
  Compare by benefit, complexity, cost, risk, effort. No alternative just
  for being different.
- **C4** Pre-mortem: technical, economic, acceptance, organizational, security,
  operating effort → prevention/validation measures.
- **C5** Findings P0–P3; fields: ID, category, priority, description, affected
  requirement/decision, evidence, impact, confidence, action, validation,
  effort (if reliable). Priority and confidence are kept separate.
- **C6** Recognize when discussion no longer helps → experiments (PoC, prototype,
  benchmark, simulation, usability test, interview, market research, load test,
  component comparison) with hypothesis, measurement method, success criterion; prioritized.

## Process and output
- **M1** Review modes (proposal): Quick, Standard, Deep, Gate, Recheck; depth by
  complexity and risk.
- **O1** Report (proposal, 12 sections): executive summary, scope/basis, strengths,
  critical findings, finding register, unvalidated assumptions, alternatives, pre-mortem,
  experiments, open decisions, next steps, Verdict.
- **O2** Verdicts: PASS, PASS WITH CONDITIONS, VALIDATION REQUIRED, REDESIGN REQUIRED,
  INSUFFICIENT EVIDENCE, STOP. Justified; no numeric overall scores.
  PASS ≠ proof of freedom from defects/security.
- **I1** Iterative workflow: concept → challenge → findings → author assesses/revises
  → rejections justified → recheck → open risks → human decides → handover.
- **I2** No endless review loops; new findings need concrete information gain.

## Technology
- **T1** Agent Skills standard; primarily Claude Code, portable.
- **T2** No mandatory dependency on model/vendor, external APIs, MCP.
- **T3** Use subagents where available; cross-model critique optional.
- **T4** Progressive disclosure; compact SKILL.md; details in reference files.
- **T5** Read-only by default; no automatic changes; optional storage of the
  reports in the repo.
- **T6** Precise description with triggers; delimitation from brainstorming, code review,
  debugging, implementation.

## Quality assurance
- **Q1** Evaluation concept with realistic cases: good simple concept,
  overengineering, wrong basic assumptions, contradictory requirements, hidden
  security risks, hardware, complex platform, incomplete spec, revised
  concept (recheck), standard solution better.
- **Q2** Criteria: relevance, detection rate, false positives, unnecessary criticism,
  hallucinations, alternatives, prioritization consistency, experiments, token/context
  consumption, benefit for implementation agents.
- **Q3** Comparison with reviews without the skill; optimization based on the evaluation.

## Deliverables
- **D1** Skill (`SKILL.md`, references), report and register template, evaluation cases
  and results, installation guide, examples, integration docs, known limits.
