# Example: Grok Build desktop (formerly Cursor) + pstack

> Illustrative walkthrough. Task and acceptance criteria: see
> [examples/README.md](README.md).

## Setup (once per project)

```bash
git clone https://github.com/19santosh99/agentic-coding-setup
./agentic-coding-setup/scripts/bootstrap.sh /path/to/payments-api
```

In the Grok Build desktop app (renamed from Cursor on Nov 30, 2026;
`.cursor/` settings carry over, mentions are `@Build` since Dec 7):
`/add-plugin pstack`, then open the project. The bootstrapped
`AGENTS.md` declares the conflict rules — here, `/poteto-mode` is the one
orchestrator for this task (never two drivers). Adding Matt Pocock's
skills too? Install them second — pstack first, Matt Pocock second.
Both ship `tdd`/`teach`: shared-directory collisions resolve silently
by install order, plugin copies coexist namespaced; declare your
preferred `tdd` in AGENTS.md ([docs/skills-stacks.md](../docs/skills-stacks.md)).

## The run

```text
/poteto-mode Add Idempotency-Key support to POST /payments.
Acceptance criteria: [the five from examples/README.md]
Verifier-first: failing tests are the contract. Code review is a
separate step before judging. Stop when tests pass + review clean.
```

1. **Align & split** — poteto-mode picks its planning playbook, asks the
   replay/5xx questions, writes the spec, slices storage / middleware /
   concurrency.
2. **Verifier first** — failing tests for the five criteria, committed red.
3. **Workers** — `/swarm` fans the three slices to parallel agents in
   isolated worktrees; `/arena` is available if two designs compete (here
   they don't — the design is settled, so no arena tax).
4. **Independent verification** — `/blast-radius` maps what else touches
   `POST /payments` (webhooks, admin replay tool) and proves those paths
   still behave; full gate re-run.
5. **Code review** — `/interrogate` adversarial pass + two-axis review:

   ```text
   [Major] replay.ts:63 — cached response includes a signed URL minted
   at first charge; replaying after 1h returns an expired URL with a
   201. Scenario: slow client retries next morning, gets a dead link.
   Fix: re-mint signed fields on replay, or exclude them from cache.
   [Minor] naming: `idemKey` vs `idempotencyKey` elsewhere — pick one.
   ```

   Fixed by re-minting on replay; test added; re-review clean.
6. **Judge** — correctness 5, tests 5, maintainability 4, safety 4, docs 4.
7. **Human packet + memory** — `/correct` turns the signed-URL lesson into
   a rule: "Never cache responses containing expiring signed fields
   without a re-mint step."

## Human packet

```text
Summary: Idempotency-Key on POST /payments; replay re-mints signed URLs.
Diff: 6 files, +470 −15. Tests: 16 new, full suite green, blast-radius clean.
Review: 1 Major (expired signed URL on replay, fixed + re-reviewed), 1 Minor.
```
