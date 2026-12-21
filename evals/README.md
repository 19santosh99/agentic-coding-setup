# Evals
Your regression test for the *setup itself*: when you change prompts, roles,
models, or tools, re-run these cases and compare.

- `rubric.md` — judge scoring rubric + hard fails + judge hygiene.
- `cases/` — one Markdown file per case (format in `cases/EXAMPLE.md`).
- Start with ~20 real tasks mined from merged PRs/bugfixes. Grade end-state
  (tests + rubric), not the agent's trajectory. Calibrate the judge against
  human labels; audit a sample; re-calibrate on model/judge version changes.
