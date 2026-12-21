# Workflow in detail
Roles, gates, and when NOT to use the full pipeline. Research basis:
`docs/research/2026-12-21-initial-research.md`.

## Roles (least privilege each)
| Role | Job | Writes? |
|---|---|---|
| Orchestrator | Clarify, spec, split into independent slices, own evidence pack | Plan only |
| Explorer | Codebase Q&A, impact analysis, summaries | No (read-only) |
| Verifier (built first) | Acceptance/e2e tests from spec, before implementation; then full gate | Tests only |
| Worker(s) | One slice, one worktree/branch, minimal diff | In worktree |
| Reviewer | Fresh context, two-axis code review (Standards + Spec), adversarial | No (read-only) |
| Judge | Rubric scoring, ship/repair verdict | No (read-only) |
| Memory curator | Proposes AGENTS.md rule diffs from failures/corrections | Proposes only |
| Human | Approves spec for risky work, reviews packet, merges | Merge button |

Cap fan-out: default 1 worker; 2–4 parallel only for provably disjoint
files/modules; depth 1 (workers don't spawn workers). Multi-agent costs
roughly an order of magnitude more tokens — spend it where independence is real.

## Gates
- G0 Intake: unambiguous spec (scope, non-goals, constraints). Trivial tasks:
  one-paragraph spec, skip to G2.
- G1 Plan approval (human, multi-module/risky): files/interfaces, disjoint
  slice ownership, rollback. Cheapest place to catch wrong design.
- G2 Verifier red: acceptance tests fail on current code; existing suite green
  baseline. Tests frozen — implementer cannot edit them.
- G3 Implement: worker brief = objective, output format, tools, boundaries,
  verify command, budget.
- G4 Deterministic verify: scripts/verify green locally + CI on clean checkout;
  evidence attached. Hooks enforce locally; CI + branch protection for real.
- G5 Code review: independent reviewer, Standards + Spec axes kept separate
  (parallel sub-agents where available), /interrogate + /blast-radius for
  adversarial coverage. Findings Blocker/Major/Minor with file:line and a
  concrete failure scenario; only run-proven findings survive; triage and
  reject gold-plating. Fixes are re-reviewed, not just re-tested.
- G6 Judge rubric; ship only ≥4/5 each with no open Blocker/Major.
- G7 Human merge: spec + evidence pack + review disposition + scores.
- G8 Memory proposal: rule + motivating failure + review date; human merges.

## Deterministic vs advisory
Prompts/AGENTS.md/CLAUDE.md are advisory — the model decides. Hooks, deny
rules, sandbox, tests/CI, branch protection are enforced. Rule of thumb: if a
rule keeps getting missed despite emphasis in Markdown, promote it to a
hook/test/deny rule and delete the prose. "Never read .env" in Markdown is a
request; a deny rule + sandbox is enforcement (and rules match tool calls,
not intent — scripts can bypass naive rules, the sandbox is the boundary).

## Worktrees
One task = one branch = one worktree = one agent. Worktrees isolate files,
not ports/DBs/caches/.env/dependencies — assign disjoint ownership, per-worktree
env/ports, reinstall deps, integrate early. Merge conflicts happen at
integration; small slices keep them cheap.

## When to go solo
Single-file, obvious, low-risk change: one agent, still with criteria + a
failing check + verify evidence. Ceremony scales; the gate doesn't.

## Where it pays off (any developer, any stack)
- Design docs: verifier attacks failure modes, scaling math, rollback.
- Service/API changes: contract tests first; judge checks compatibility,
  idempotency, retry/timeout, error taxonomy.
- Incidents: agent investigates (logs/metrics/timeline, ranked hypotheses);
  human commands; postmortem becomes AGENTS.md rules + regression test.
- Every packet: observability, canary/rollback, capacity/cost impact.
