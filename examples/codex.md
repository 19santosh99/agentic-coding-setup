# Example: Codex + AGENTS.md

> Illustrative walkthrough. Task and acceptance criteria: see
> [examples/README.md](README.md).

## Setup (once per project)

```bash
git clone https://github.com/19santosh99/agentic-coding-setup
./agentic-coding-setup/scripts/bootstrap.sh /path/to/payments-api
# Both stacks? pstack FIRST, Matt Pocock SECOND. In a shared skills
# directory tdd/teach collisions resolve silently by install order;
# mixed/plugin routes coexist — declare the tdd winner in AGENTS.md.
npx skills add backnotprop/pstack   # 1. pstack, editable mirror
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock   # 2. Matt Pocock
cd /path/to/payments-api && codex
```

Pin model + effort explicitly — defaults move (checked Dec 2026):
`codex exec --effort high` / `codex review --effort high`, or pin both in
`.codex/config.toml` (see template). Note: automatic approval review for
eligible `workspace-write` sessions (Codex >=0.180.0) approves *sandbox
escalations* only — it is not the Step 5 code-review gate below.

Codex reads the bootstrapped `AGENTS.md` automatically — loop rules,
skill routing, and the declared `tdd` winner live there. Sandbox and
approval guidance: [`templates/codex-config.md`](../templates/codex-config.md).

## The run

Paste [`prompts/00-master-prompt.md`](../prompts/00-master-prompt.md) with
the task block filled in (same text as the Claude Code example). Codex
drives the loop; where Claude Code uses named subagents, Codex uses
separate sessions/worktrees per role — the separation matters, not the
mechanism.

1. **Align & split** — grill questions first (replay semantics, 5xx
   caching), spec + 3 slices written to `docs/spec-idempotency.md`.
2. **Verifier first** — a separate Codex session writes the 14 failing
   tests and stops. Red suite committed as the contract.
3. **Workers** — one worktree per slice (`git worktree add ../pay-slice-1`
   etc.), parallel sessions, smallest change that goes green.
4. **Independent verification** — fresh session, clean checkout, full gate
   re-run via `./scripts/verify.sh`. Evidence pasted into the packet, not
   summarized from memory.
5. **Code review** — fresh-context session with
   [`prompts/04-code-review.md`](../prompts/04-code-review.md):

   ```text
   [Blocker] store.ts:57 — check-then-insert race: two concurrent
   duplicates both miss the lookup and both charge. Criterion 5 fails
   under load even though the sequential test passes. Fix: unique
   constraint on (client_id, key) + catch conflict → replay path.
   [Minor] handler.ts:12 — key length unbounded; cap at 255 per spec.
   ```

   Blocker fixed with the constraint; a concurrent-duplicate test added;
   re-review clean.
6. **Judge** — correctness 5, tests 4, maintainability 4, safety 5, docs 4.
7. **Human packet + memory** — packet below; AGENTS.md gains: "Uniqueness
   belongs in the database, not in check-then-insert code."

## Human packet

```text
Summary: Idempotency-Key on POST /payments, race-safe via unique constraint.
Diff: 7 files, +512 −9 (incl. migration). Tests: 15 new, full suite green.
Review: 1 Blocker (race, fixed + concurrent test + re-reviewed), 1 Minor.
```
