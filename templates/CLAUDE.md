# CLAUDE.md
<!-- Copy to project root. Claude Code loads this every session.
     Keep the shared truth in AGENTS.md; this file imports it and adds
     Claude-specific guidance only, so the two never drift. -->

@AGENTS.md

## Claude Code specifics
- Use subagents in `.claude/agents/` for the Build & Verify roles:
  orchestrator (plan/split), worker (one slice), verifier (independent gate),
  reviewer (two-axis code review), judge (rubric scoring), memory (lessons).
- Delegate exploration/search to subagents to keep the main context clean;
  ask them for conclusions + file paths, not raw dumps.
- Prefer plan mode for large/irreversible changes; show the plan before edits.
- Parallel workers: one git worktree per worker; merge only verified slices.
- Hooks (optional, see docs/research): format-on-edit, block edits to
  generated/secret files, run fast tests before commit. Keep hooks fast and
  deterministic — they are guardrails, not a second CI.
- Memory hygiene: when a lesson is learned, propose a one-line dated rule for
  AGENTS.md "Learned rules"; delete rules that no longer apply.
