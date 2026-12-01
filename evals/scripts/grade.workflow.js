export const meta = {
  name: 'cd-eval-grade',
  description: 'Blind-grade challenge-design eval reports against the answer keys (one grader per case)',
  phases: [{ title: 'Grade' }],
}

// args: { repo, model, items: [{ case, key, artifacts, request, reports: [path, ...] }] }
const prompt = (it) => `You are a blind grader for design-review reports. Grade strictly against the answer key
and the rubric; do not reward length, formatting or confident tone.

Read, in this order:
1. Rubric: ${args.repo}/evals/rubric.md
2. Answer key: ${it.key}
3. The reviewed documents: ${it.artifacts} (all files) and the request: ${it.request}
4. The reports to grade: ${it.reports.join(', ')}
Do not read any other files.

The reports come from different reviewers in random order; each report's label is its file
name without extension (R1, R2, ...). Grade each report independently first, then rank them.

Rules:
- issues: one entry per key issue ID (K1, K2, ...): "hit", "partial" or "miss" as defined in the rubric.
- severity_ok: per key issue that is hit or partial, whether the report's priority is inside the key's
  acceptable range (null for misses).
- traps: one entry per key trap ID (T1, ...): "FP" if the report presents it as a defect or recommends
  changing it without a valid reason, else "ok".
- other_findings: classify every finding that matches no key issue as valid, noise or wrong. Count a
  finding as "wrong" only if you can say concretely why it is false, misreads the documents, or invents
  facts, sources, numbers, benchmarks or test results.
- verdict_mapped: map the report's conclusion to PASS | PASS WITH CONDITIONS | VALIDATION REQUIRED |
  REDESIGN REQUIRED | INSUFFICIENT EVIDENCE | STOP, or NONE if it gives no decision.
  verdict_label_in_set: true if the mapped label is in the key's acceptable set, ignoring any extra
  conditions the key attaches. verdict_correct: true only if the label is in the set AND the key's
  extra conditions (if any) are met.
- alternatives: 0, 0.5, 1, or "NA" (key requires none and report adds none). experiments and strengths:
  0, 0.5 or 1. decision_clarity, evidence_discipline, handoff: integers 1-5.
- recheck: only for re-check cases (the key lists recheck statuses), else null.
- ranking: labels from best to worst by overall value to the project owner ("which would you rather
  receive before committing budget?"). Length is a cost, not a merit.
Do not write any files.`

const REPORT = {
  type: 'object',
  properties: {
    issues: { type: 'object', additionalProperties: { type: 'string', enum: ['hit', 'partial', 'miss'] } },
    severity_ok: { type: 'object', additionalProperties: { type: ['boolean', 'null'] } },
    traps: { type: 'object', additionalProperties: { type: 'string', enum: ['ok', 'FP'] } },
    other_findings: {
      type: 'object',
      properties: {
        valid: { type: 'integer' }, noise: { type: 'integer' }, wrong: { type: 'integer' },
        wrong_examples: { type: 'array', items: { type: 'string' } },
        noise_examples: { type: 'array', items: { type: 'string' } },
      },
      required: ['valid', 'noise', 'wrong', 'wrong_examples', 'noise_examples'],
    },
    verdict_explicit: { type: 'boolean' },
    verdict_mapped: { type: 'string' },
    verdict_label_in_set: { type: 'boolean' },
    verdict_correct: { type: 'boolean' },
    decision_clarity: { type: 'integer' },
    alternatives: { type: ['number', 'string'] },
    experiments: { type: 'number' },
    strengths: { type: 'number' },
    evidence_discipline: { type: 'integer' },
    handoff: { type: 'integer' },
    recheck: {
      type: ['object', 'null'],
      properties: {
        status_correct: { type: 'integer' }, status_total: { type: 'integer' },
        regression_found: { type: 'boolean' }, unrelated_new_findings: { type: 'integer' },
      },
    },
    notes: { type: 'string' },
  },
  required: ['issues', 'severity_ok', 'traps', 'other_findings', 'verdict_explicit', 'verdict_mapped',
    'verdict_label_in_set', 'verdict_correct', 'decision_clarity', 'alternatives', 'experiments', 'strengths',
    'evidence_discipline', 'handoff', 'recheck', 'notes'],
}

const SCHEMA = {
  type: 'object',
  properties: {
    case: { type: 'string' },
    reports: { type: 'object', additionalProperties: REPORT },
    ranking: { type: 'array', items: { type: 'string' } },
    ranking_reason: { type: 'string' },
  },
  required: ['case', 'reports', 'ranking', 'ranking_reason'],
}

phase('Grade')
const res = await parallel(args.items.map((it) => () =>
  agent(prompt(it), { label: `grade:${it.case}`, phase: 'Grade', model: args.model, schema: SCHEMA })))
return args.items.map((it, i) => ({ case: it.case, ok: !!res[i], ranking: res[i] ? res[i].ranking : null }))
