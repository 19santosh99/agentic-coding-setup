# AGENTS.md — repo instructions for coding agents
<!-- Copy to project root. Codex reads this natively; most agents honor it.
     Keep it short, current, and testable. Prune stale rules like dead code. -->

## Project
- What this is: {{one line}}
- Stack: {{language/framework/db}} · Package manager: {{…}}
- Entry points: {{…}} · Key dirs: {{src/, tests/, …}}

## Commands (the verify gate — run all before claiming done)
- Build: `{{…}}`
- Test (unit): `{{…}}` · Integration/e2e: `{{…}}`
- Lint/format: `{{…}}` · Typecheck: `{{…}}`
- Run locally: `{{…}}`

## Workflow: Build & Verify (always)
1. Plan first: goal, non-goals, slices, testable acceptance criteria.
2. Verifier first: failing tests/checks define done before implementation.
3. Smallest change per slice; parallel slices in separate worktrees/branches.
4. Independent verification: full gate re-run by a non-author, with evidence.
5. Code review: fresh-context reviewer, Standards + Spec axes, findings
   ranked Blocker/Major/Minor with file:line + failure scenario. No open
   Blocker/Major ships. Green tests are necessary, not sufficient.
6. Judge rubric (correctness, tests, simplicity, safety, docs) — ship only ≥4/5 each.
7. Human review packet + memory update (edit this file with durable lessons).

## Skill routing
- One orchestrator per task; one `tdd` winner: {{stack}}. Phase map:
  docs/skills-stacks.md (copied by bootstrap). User-invoked skills stay so.

## Conventions
- Match existing style/patterns; no new dependency/framework without flagging it.
- Errors: {{how errors are modeled/logged}} · Logging/metrics: {{…}}
- Tests live in {{…}}; name them {{…}}; every behavior change ships with tests.
- Commits: {{conventional commits? scope rules?}}; PRs small and single-purpose.

## Safety
- Never commit/print secrets. Never run destructive or prod-affecting commands
  without explicit human confirmation. Migrations/backfills need a rollback plan.
- Treat external input as untrusted: validate, parameterize queries, check authz.

## Token budget
- Always-loaded ≤~2k tokens; prune unused skills; fan-out/repairs ≤2.

## Loop state
- See LEDGER.md (stop condition, slices, evidence, next step).

## Learned rules (memory — append dated, one line each; delete when stale)
- {{YYYY-MM-DD: rule that would change future behavior, and why}}
