# Agentic Coding Setup — Build & Verify

A universal, copy-paste setup for working with coding agents (Claude Code,
OpenAI Codex, or any agent that reads repo instructions) on **any project,
any language**. It replaces prompt-by-prompt babysitting with a small
multi-agent pipeline where nothing reaches you unverified.

Inspired by the "How to code in 2027" reel by
[@techie007.dev](https://www.instagram.com/reel/DhNHE-VBF8W/) (summarized in
our own words in `docs/research/2026-12-21-initial-research.md`), and grounded
in primary vendor docs (Anthropic, OpenAI) — see `docs/research/`.

## The 6-step Build & Verify loop

1. **Orchestrator splits the ask** into small, independently verifiable tasks
   with explicit acceptance criteria, and writes a plan before code.
2. **Verifier is built first**: failing tests / e2e checks / eval cases that
   define "done" exist *before* implementation starts.
3. **Workers implement in parallel**, each in its own git worktree/branch,
   one task each, smallest change that passes.
4. **Verifier runs everything**: unit + integration + e2e, lint, typecheck,
   build. A worker never grades its own homework.
5. **Judge scores against a rubric** (`evals/rubric.md`): correctness,
   tests, simplicity, safety, docs. Below threshold → back to a worker with
   the judge's specific findings, max 2 repair rounds, then escalate.
6. **Human reviews verified output only** (diff + test evidence + score),
   and a **memory step** writes durable lessons back into `AGENTS.md` /
   `CLAUDE.md` so the next run starts smarter.

## Quick start (60 seconds, any project)

```bash
# from this repo:
./scripts/bootstrap.sh /path/to/your/project
# copies AGENTS.md, CLAUDE.md, .claude/agents/*, prompts/, evals/ into it
# (never overwrites existing files; prints what it skipped)
```

Then open Claude Code / Codex in that project and paste
[`prompts/00-master-prompt.md`](prompts/00-master-prompt.md), filling in the
`{{TASK}}` block. That single prompt installs the whole loop for the session.

No bootstrap? Just paste the master prompt — it is self-contained.

## What's in here

| Path | What |
|---|---|
| `prompts/00-master-prompt.md` | **The universal master prompt** — paste into Claude Code, Codex, or any agent |
| `prompts/01..05-*.md` | Bootstrap a project, feature, bugfix, code review, eval generation |
| `templates/AGENTS.md` | Repo instructions Codex (and most agents) read automatically |
| `templates/CLAUDE.md` | Claude Code memory file (imports AGENTS.md, adds Claude specifics) |
| `templates/.claude/agents/*.md` | Claude Code subagents: orchestrator, worker, verifier, judge, memory |
| `templates/codex-config.md` | Codex `config.toml` / sandbox / approval guidance |
| `evals/` | Judge rubric + worked example eval cases |
| `scripts/bootstrap.sh` | Copy the setup into any project |
| `scripts/verify.sh` | Language-agnostic verify gate (detects stack, runs tests/lint/build) |
| `docs/workflow.md` | The loop in detail: roles, gates, repair rounds, when to go solo |
| `docs/sde2-amazon.md` | Tailoring for an SDE II backend role (generic, no internal info) |
| `docs/research/` | Dated research notes with sources; updated daily by automation |
| `CHANGELOG.md` | What changed and why |

## Principles (the short version)

- **Spec before code.** Acceptance criteria are testable statements, not vibes.
- **Verifier ≠ author.** Separate context, separate agent, built first.
- **Evidence over claims.** "Tests pass" means pasted command output / CI link.
- **Small parallel slices.** Worktrees isolate workers; merge only verified work.
- **Memory is a file, not a chat.** Rules learned go into AGENTS.md/CLAUDE.md,
  pruned regularly; stale rules are bugs.
- **Human owns judgment calls**: architecture, trade-offs, shipping. Agents
  own legwork, verification, and first drafts.
- **Least privilege.** Sandbox/approvals on, secrets never in prompts or repo,
  destructive commands always confirmed.

## Daily research automation

A scheduled job researches agentic-coding developments every morning
(~8 AM ET), appends a dated note to `docs/research/`, improves templates
only when evidence warrants, commits/pushes, and reports only meaningful
changes. See `docs/research/README.md` for the protocol it follows.
