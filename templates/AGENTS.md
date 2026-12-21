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

## Skill routing (delete rows for stacks not installed here)
- One orchestrator per task; skills are phase tools, never a second driver.
- Align/split: /grill-with-docs, /to-spec, /to-tickets · /architect
- Red first: /tdd ({{which stack's tdd wins here}}) · /create-verification-skill
- Build: /implement(-spec) · /swarm, /arena · Verify: /diagnosing-bugs, /blast-radius
- Review: /code-review, /interrogate, /blast-radius · Judge: rubric ≥4/5
- Memory: /retro, /correct
- User-invoked skills start only when a human types them. Full map:
  docs/skills-stacks.md in agentic-coding-setup.

## Conventions
- Match existing style/patterns; no new dependency/framework without flagging it.
- Errors: {{how errors are modeled/logged}} · Logging/metrics: {{…}}
- Tests live in {{…}}; name them {{…}}; every behavior change ships with tests.
- Commits: {{conventional commits? scope rules?}}; PRs small and single-purpose.

## Safety
- Never commit/print secrets. Never run destructive or prod-affecting commands
  without explicit human confirmation. Migrations/backfills need a rollback plan.
- Treat external input as untrusted: validate, parameterize queries, check authz.

## Definition of done
Acceptance criteria met · full verify gate green with evidence · code
review clean (no open Blocker/Major) · judge ≥4/5 ·
docs updated · risks/rollback noted in the review packet.

## Token budget
- Always-loaded files stay lean (AGENTS+CLAUDE ≤~2k tokens); prune unused
  skills; cap fan-out and repair rounds (≤2). Context is a budget.

## Loop state (state on disk — update every run; delete when done)
- Stop condition for current work: {{verifiable /goal}}
- In progress / next / blocked: {{ledger or link to tracker}}
- Triage inbox: {{where automation findings land for a human}}

## Learned rules (memory — append dated, one line each; delete when stale)
- {{YYYY-MM-DD: rule that would change future behavior, and why}}
