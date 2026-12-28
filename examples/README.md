# Worked examples

The same realistic backend task, run through the full Build & Verify loop
in four different agents. **Illustrative**: commands and prompts are exact,
outputs are representative samples of what each step produces — your
codebase, tests, and scores will differ.

**The task:** Add an `Idempotency-Key` header to `POST /payments` so a
retried request never double-charges. Acceptance criteria:

1. Same key + same body within 24h → original response replayed, no second charge.
2. Same key + different body → `422` with a clear error.
3. Missing key → request proceeds as today (backward compatible).
4. Keys are scoped per API client; storage expires after 24h.
5. Concurrent duplicates: exactly one charge wins.

| Agent | Example | Flavor |
|---|---|---|
| Claude Code | [claude-code.md](claude-code.md) | Subagents + Matt Pocock skills |
| Codex | [codex.md](codex.md) | AGENTS.md + worktrees + pstack mirror |
| Grok Build desktop (formerly Cursor) | [grok-build-desktop.md](grok-build-desktop.md) | pstack `/poteto-mode` as the driver |
| Grok Build TUI | [grok-build.md](grok-build.md) | pstack from the Grok marketplace |

Every example ends with the same artifact: the **human packet** — summary,
diff stat, evidence, review findings, judge scores, risks/rollback. That
packet is the product. The code is almost a side effect.
