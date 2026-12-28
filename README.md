# Agentic Coding Setup — Build & Verify

[![CI](https://github.com/19santosh99/agentic-coding-setup/actions/workflows/ci.yml/badge.svg)](https://github.com/19santosh99/agentic-coding-setup/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![Agentic Coding Setup — Build & Verify](docs/assets/social-preview.png)

**For all developers, any stack, any agent. Stop babysitting coding
agents prompt-by-prompt — run them like a team with a verifier, a code
reviewer, a judge, and a memory, in Claude Code, Codex, or Grok Build (desktop or TUI).**

One copy-paste master prompt installs the loop; [Matt Pocock's
skills](https://github.com/mattpocock/skills) and
[pstack](https://github.com/cursor/plugins/tree/main/pstack) plug in as
phase tools. This is [loop engineering](docs/loop-engineering.md): design
the system that prompts agents, with a verifiable stop condition and a
human who stays the engineer. Nothing reaches a human unverified.

```mermaid
flowchart LR
  A[Align<br/>grill-with-docs] --> B[Split<br/>to-spec · to-tickets]
  B --> C[Verifier first<br/>failing tests = contract]
  C --> D[Workers in parallel<br/>one slice · one worktree]
  D --> E[Independent verify<br/>full gate re-run]
  E --> R[Code review<br/>Standards + Spec · interrogate]
  R --> F[Judge ≥ 4/5<br/>rubric · ship threshold]
  F -->|below threshold| D
  F --> G[Human packet<br/>diff + evidence + scores]
  G --> H[Memory<br/>AGENTS.md learned rules]
  H -.-> A
```

## Quick start (60 seconds)

One line, from your project root:

```bash
git clone --depth 1 https://github.com/19santosh99/agentic-coding-setup /tmp/acs && /tmp/acs/scripts/bootstrap.sh .
```

Bootstrap installs a new workflow and preserves existing project instructions.
Existing workflow copies need an explicit [update](docs/workflow-updates.md).
Then paste
[`prompts/00-master-prompt.md`](prompts/00-master-prompt.md) with
`{{TASK}}` filled in — or paste it alone, it's self-contained.

### Add the skill stacks (optional, recommended — one route per agent)

Claude Code route — **pstack first, Matt Pocock second** (both ship
`tdd`/`teach`; in a shared skills directory collisions resolve silently
by install order, and as plugins both coexist namespaced — declare your
preferred `tdd` in AGENTS.md; see docs/skills-stacks.md):
```bash
# Phase 1 — inside Claude Code:
#   /plugin marketplace add cursor/plugins
#   /plugin install pstack@cursor-plugins
# Phase 2 — exit Claude Code, then in your shell:
claude plugin install mattpocock-skills@claude-plugins-official
```
Codex/Grok routes, phase map, and conflict rules (one orchestrator,
one `tdd`, context budget, MCP trust rules): **[docs/skills-stacks.md](docs/skills-stacks.md)**.

## The loop

1. **Align & split** — goal, non-goals, slices with testable criteria.
2. **Verifier first** — failing tests define "done" before implementation.
3. **Workers in parallel** — one slice each, isolated worktree/branch.
4. **Independent verification** — non-author re-runs the full gate.
5. **Code review** — fresh-context reviewer, Standards + Spec axes, ranked findings; green tests are necessary, not sufficient.
6. **Judge** — rubric 0–5 ([`evals/rubric.md`](evals/rubric.md)); ship only ≥4 with no open Blocker/Major, max 2 repair rounds.
7. **Human packet + memory** — summary, diff, evidence, scores, rollback; lessons become AGENTS.md rules.

Small task? Same loop in miniature. **Scale the ceremony, never the gate.**
Detail: [`docs/workflow.md`](docs/workflow.md).

## What's in here

| Path | What |
|---|---|
| [`prompts/00-master-prompt.md`](prompts/00-master-prompt.md) | **The universal master prompt** — any agent, skill-aware routing |
| `prompts/01..05-*.md` | Bootstrap, feature, bugfix, code review, eval generation |
| [`docs/skills-stacks.md`](docs/skills-stacks.md) | Matt Pocock + pstack: installs, phase map, conflict rules |
| `templates/AGENTS.md` / `CLAUDE.md` | Repo instructions agents read automatically (bootstrap auto-fills stack/commands when detectable) |
| `templates/LEDGER.md` / `.gitignore` | Loop state template + secret/artifact ignores, copied by bootstrap |
| `templates/.claude/agents/*.md` | Subagents: orchestrator, worker, verifier, reviewer, judge, memory |
| `templates/codex-config.md` | Codex config / sandbox / approval guidance |
| `evals/` | Judge rubric + worked example cases |
| `scripts/bootstrap.sh` | Install the workflow without overwriting existing files |
| [`scripts/workflow.py`](scripts/workflow.py) | Explicit updates with ownership, merge checks, and recovery; [usage](docs/workflow-updates.md) |
| `scripts/verify.sh` | Stack-detecting verify gate |
| `scripts/check-docs.py` / `context-budget.py` | Link checker + token-budget gate (CI) |
| [`docs/token-budget.md`](docs/token-budget.md) | Measured context overhead + budget rules |
| [`docs/workflow.md`](docs/workflow.md) | Roles, gates, repair rounds, when to go solo |
| [`docs/loop-engineering.md`](docs/loop-engineering.md) | The five loop primitives + state, mapped to this repo (after Addy Osmani) |
| [`examples/`](examples/README.md) | Same task end-to-end in Claude Code, Codex, Grok Build desktop + TUI |
| [`docs/research/`](docs/research/) | Dated, sourced research notes from the weekly sweep |

## Weekly research, human-approved

Weekly sweep of AI developments for dev workflows; ranked improvements
proposed with evidence, landing only after human approval. Protocol:
[`docs/research/README.md`](docs/research/README.md) ·
[`docs/research/sources-watchlist.md`](docs/research/sources-watchlist.md).

## Principles

- **Spec before code; verifier ≠ author; less, higher-quality code.**
- **Memory is a file** (AGENTS.md rules, pruned like dead code); **human
  owns judgment**, agents own legwork and first drafts.
- **Context is a budget** (~0.9k always-loaded, ~3.0k master prompt;
  [`docs/token-budget.md`](docs/token-budget.md)). **Least privilege:**
  sandboxes on, secrets never in prompts/repo, destructive commands confirmed.

## 30-second demo

Task: *"Add an `Idempotency-Key` header to `POST /payments` so retries
never double-charge."* Here's the loop earning its keep (illustrative,
full versions per agent in [`examples/`](examples/README.md)):

```text
1 Align     "Replay byte-identical or re-serialized? Cache 5xx?" → ADR written
2 Split     storage+expiry · middleware · concurrency guard
3 Verifier  14 failing tests committed red = the contract
4 Workers   3 slices in parallel worktrees, TDD until green
5 Verify    clean checkout, full gate re-run: 412 tests ✓ lint ✓ types ✓
6 Review    [Major] replay burns rate-limit quota → 429 instead of 201.
            Fixed, re-reviewed. (Green tests would have shipped this.)
7 Judge     correctness 5 · tests 5 · simplicity 4 · safety 5 · docs 4 → ship
→ Packet    diff stat + evidence + findings + scores + rollback, one screen
→ Memory    AGENTS.md += "Replay short-circuits before rate limiting."
```

You review one packet, not 400 lines of agent transcript.

## How this relates to the big repos

Positioning, not a benchmark — these are complements, and this setup
routes to two of them:

| Repo | What it is | Relationship |
|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | Skills-based agent methodology | Alternative methodology; pick one driver per task |
| [github/spec-kit](https://github.com/github/spec-kit) | Spec-driven development toolkit | Fits our Align/Split steps if you want heavier specs |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Composable engineering skills | **Plugged in** — grilling, TDD, two-axis review per phase |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) | Rigorous playbooks (poteto-mode) | **Plugged in** — swarm/arena/interrogate per phase |
| **This repo** | The orchestrating loop | Verifier-first contract, explicit code-review step, judge gate, human packet, memory — agent-agnostic, routes to the stacks above |

## FAQ

**Which agent? Do I need the skill stacks?** Any of Claude Code, Codex,
or Grok Build; stacks are optional (built-in fallbacks), one route
per agent. Examples: [`examples/`](examples/README.md).

**Overkill for small tasks?** Scale the ceremony, never the gate — failing
test first, fresh-eyes review, packet, just smaller
([`docs/workflow.md`](docs/workflow.md)).

**What does it cost? Does it phone home?** No account, no phone-home —
prompts, templates, and local scripts. Bootstrap preserves existing files;
updates are explicit and stop on unresolved conflicts. Token costs and budget rules:
[`docs/token-budget.md`](docs/token-budget.md).

## Credits & license

Inspired by [@techie007.dev](https://www.instagram.com/reel/DhNHE-VBF8W/)'s
"How to code in 2027" reel, grounded in Anthropic/OpenAI primary docs,
infused with [Matt Pocock's skills](https://github.com/mattpocock/skills)
and [Lauren Tan's pstack](https://github.com/cursor/plugins/tree/main/pstack)
— both MIT, routed to, not copied. This repo is [MIT](LICENSE);
contributions welcome ([CONTRIBUTING.md](CONTRIBUTING.md)) — evidence
required, hype rejected.
