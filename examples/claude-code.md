# Example: Claude Code + Matt Pocock skills

> Illustrative walkthrough. Task and acceptance criteria: see
> [examples/README.md](README.md).

## Setup (once per project)

```bash
git clone https://github.com/19santosh99/agentic-coding-setup
./agentic-coding-setup/scripts/bootstrap.sh /path/to/payments-api
# Adding pstack too? Phase 1, inside Claude Code: /plugin marketplace
# add cursor/plugins, then /plugin install pstack@cursor-plugins.
# Phase 2, after exiting, in your shell (below): Matt Pocock second.
# Both ship tdd/teach; plugins namespace them, so declare your preferred
# tdd in AGENTS.md — see ../docs/skills-stacks.md.
claude plugin install mattpocock-skills@claude-plugins-official
cd /path/to/payments-api && claude
# inside Claude Code, once per repo:
/setup-matt-pocock-skills
```

Pin model + effort explicitly — defaults move (Dec 2026: Opus/Sonnet
5.6 became defaults and saved effort reset to medium; check the vendor
changelog). In Claude Code: `/model <id>` and `/effort high`, saved per
model — re-check with `/effort status` after any default-model change,
and do not assume a saved level carried over.

Bootstrap copies `AGENTS.md`, `CLAUDE.md`, `.claude/agents/` (orchestrator,
worker, verifier, reviewer, judge, memory), `prompts/`, and `evals/`.

## The run

Paste [`prompts/00-master-prompt.md`](../prompts/00-master-prompt.md) with:

```text
{{TASK}}: Add Idempotency-Key support to POST /payments.
Acceptance criteria: [the five from examples/README.md]
Stop condition: new idempotency tests pass, full suite green, review clean.
```

What happens, step by step:

1. **Align & split** — orchestrator runs `/grill-with-docs`: "Is a replayed
   response byte-identical or re-serialized? Does a 5xx get cached?" Answers
   land in `GLOSSARY.md` + an ADR. `/to-spec` → `/to-tickets` splits into
   3 slices: storage+expiry, middleware, concurrency guard.
2. **Verifier first** — verifier subagent writes failing tests for all five
   criteria (`payments/idempotency.test.ts`, 14 cases) and commits them red.
   This is the contract; workers may not weaken it.
3. **Workers** — three worker subagents, one worktree each, `/tdd` loop.
   Slice 2 finishes first; slice 3 needs a unique constraint + retry.
4. **Independent verification** — verifier re-runs the full gate from a
   clean checkout: build ✓, 412 tests ✓, lint ✓, typecheck ✓.
5. **Code review** — reviewer subagent (fresh context) runs `/code-review`:

   ```text
   [Major] middleware.ts:88 — replay check happens after auth rate-limit
   increments, so replays burn quota. Scenario: client retries 100x on a
   flaky network, gets 429 instead of the original 201.
   [Minor] store.ts:41 — TTL comment says 24h, code sets 86400s from
   insert; spec says from first response. Align or note why.
   Standards axis: no scope creep; error shape matches existing 422s.
   Spec axis: criterion 5 proven by concurrent test, not just claimed.
   ```

   Worker fixes the Major, reviewer re-reviews the fix (not just re-tests).
6. **Judge** — correctness 5, tests 5, maintainability 4, safety 5, docs 4.
   Ship threshold met (≥4 everywhere, no open Blocker/Major).
7. **Human packet + memory** — see below. `/retro` adds one AGENTS.md rule:
   "Idempotency replay must short-circuit before rate limiting."

## Human packet (what you actually review)

```text
Summary: Idempotency-Key on POST /payments; replay/422/back-compat per spec.
Diff: 6 files, +486 −12. Tests: 14 new, 412 total, all green (clean checkout).
Review: 1 Major (fixed + re-reviewed), 1 Minor (comment aligned).
```
