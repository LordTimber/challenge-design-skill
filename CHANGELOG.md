# Changelog

A release is cut only when the installed skill changes (files under `skills/` or
`.claude-plugin/`). Documentation, examples and evaluation material land on `main` without a
release. Each entry says whether the skill's instructions changed and what evidence backs the
change. Process, and what 1.0.0 will require: [docs/maintaining.md](docs/maintaining.md).

## 0.4.0 (2026-12-01)

- First public version. The skill files are identical to `evals/skill-versions/v4`.
- Evidence: [evals/results.md](evals/results.md), with Claude Sonnet 5.5 on nine synthetic cases
  and a check with Claude Opus 5.5.
- The number is below 1.0 on purpose: all evidence so far comes from Claude models on synthetic
  cases. On 2026-12-01 this state briefly carried the number 1.0.0. It was renumbered; the skill
  files are the same.
