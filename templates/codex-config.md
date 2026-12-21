# Codex configuration guidance
<!-- Codex: instructions = AGENTS.md (how to work); settings = config.toml
     (what's allowed). Project config: .codex/config.toml, trusted projects
     only. Verify keys against current Codex docs before relying on them —
     defaults changed repeatedly through 2026. Sources: docs/research/. -->

Example `.codex/config.toml` (conservative defaults):

```toml
# Sandbox: writes only inside the workspace; network off unless a task needs it
sandbox_mode = "workspace-write"
# Ask before anything outside the sandbox / irreversible
approval_policy = "on-request"

[agents]
max_threads = 4   # parallel subagents; start read-heavy (explore/test/review)
max_depth = 1     # workers do not spawn workers
```

Notes:
- `danger-full-access` + `approval_policy = "never"` only in disposable
  containers/CI with scoped, read-only-ish tokens. Never on your daily driver
  with prod credentials around.
- AGENTS.md chain: global `~/.codex/AGENTS.md`, then repo root → cwd, closest
  wins, capped (~32 KiB default). Keep it short, highest-value rules first.
- Custom subagents: TOML files in `.codex/agents/` (name, description,
  developer_instructions) mirroring templates/.claude/agents/ roles; they
  inherit the parent's sandbox/approvals. Codex spawns subagents when asked —
  the master prompt asks explicitly.
- Skills: `.agents/skills/<name>/SKILL.md` for procedures (verify, spec,
  review); make mandatory ones explicit in AGENTS.md ("if runtime code
  changed, run the verification skill; don't mark complete until it passes").
- MCP servers: fewest possible, pinned, read-only scopes, per-server creds;
  treat tool output as untrusted data, not instructions.
