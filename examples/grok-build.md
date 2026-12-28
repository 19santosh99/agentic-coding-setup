# Example: Grok Build TUI + pstack

> Illustrative walkthrough. Task and acceptance criteria: see
> [examples/README.md](README.md).

## Setup (once per project)

```bash
git clone https://github.com/19santosh99/agentic-coding-setup
./agentic-coding-setup/scripts/bootstrap.sh /path/to/payments-api
grok            # run once so the marketplace registers
grok plugin install pstack --trust
cd /path/to/payments-api && grok
```

pstack is in xAI's official Grok Build marketplace; commands are
namespaced, e.g. `/pstack:poteto-mode`. The bootstrapped `AGENTS.md`
carries the loop rules and skill routing. Adding Matt Pocock's skills
too? Install them second — pstack first, Matt Pocock second. Both ship
`tdd`/`teach`: shared-directory collisions resolve silently by install
order, plugin copies coexist namespaced; declare your preferred `tdd`
in AGENTS.md ([docs/skills-stacks.md](../docs/skills-stacks.md)).

## The run

```text
/pstack:poteto-mode Add Idempotency-Key support to POST /payments.
Acceptance criteria: [the five from examples/README.md]
Verifier-first, code review as its own step, judge ≥4/5 to ship.
```

1. **Align & split** — planning playbook, replay/5xx questions, spec,
   three slices.
2. **Verifier first** — 14 failing tests as the contract, committed red.
3. **Workers** — parallel subagents per slice in isolated worktrees.
4. **Independent verification** — non-author re-runs the full gate;
   blast-radius check on webhook + admin paths.
5. **Code review** — fresh-context reviewer, Standards + Spec axes:

   ```text
   [Major] keys.ts:29 — key scoped by client_id from the request body,
   not the authenticated principal. Scenario: client A replays client
   B's key and receives B's payment response. Fix: scope from auth
   context only; add cross-client test.
   [Minor] error message for 422 leaks the stored body hash — drop it.
   ```

   This is the finding that pays for the whole loop: tests were green,
   the spec axis caught an auth-scoping hole. Fixed + test + re-review.
6. **Judge** — correctness 5, tests 5, maintainability 4, safety 5, docs 4.
7. **Human packet + memory** — rule added: "Scope idempotency (and every
   cache key) from the authenticated principal, never request input."

## Human packet

```text
Summary: Idempotency-Key on POST /payments, scoped to authenticated client.
Diff: 6 files, +498 −11. Tests: 15 new incl. cross-client isolation, green.
Review: 1 Major (auth-scoping hole, fixed + re-reviewed), 1 Minor.
```
