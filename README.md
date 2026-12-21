# Agentic Coding Setup — Build & Verify

[![CI](https://github.com/19santosh99/agentic-coding-setup/actions/workflows/ci.yml/badge.svg)](https://github.com/19santosh99/agentic-coding-setup/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/19santosh99/agentic-coding-setup?style=social)](https://github.com/19santosh99/agentic-coding-setup/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/19santosh99/agentic-coding-setup?style=social)](https://github.com/19santosh99/agentic-coding-setup/network/members)

![Agentic Coding Setup — Build & Verify](docs/assets/social-preview.png)

**Stop babysitting coding agents prompt-by-prompt. Run them like a team
with a verifier, a code reviewer, a judge, and a memory — on any project, any language,
in Claude Code, Codex, Cursor, or Grok Build.**

One copy-paste master prompt installs the loop. Two best-in-class open
skill stacks plug into it as phase tools:
[Matt Pocock's skills](https://github.com/mattpocock/skills) (grilling,
domain modeling, spec→tickets, TDD, two-axis code review) and
[pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan
("poteto-mode": 22 rigorous playbooks, parallel subagents, verification
skills — also in xAI's official Grok Build marketplace).
A weekly research sweep re-checks the ecosystem and proposes improvements
with evidence — the repo changes only after human approval. Nothing reaches
a human unverified.

This is [loop engineering](docs/loop-engineering.md): don't prompt agents
turn by turn — design the system (automations, worktrees, skills,
connectors, sub-agents, state on disk) that prompts them, with a verifiable
stop condition and a human who stays the engineer.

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

Or keep a checkout around (bootstrap never overwrites; it prints skips):

```bash
git clone https://github.com/19santosh99/agentic-coding-setup
./agentic-coding-setup/scripts/bootstrap.sh /path/to/your/project
```

Then open your agent in that project and paste
[`prompts/00-master-prompt.md`](prompts/00-master-prompt.md) with the
`{{TASK}}` block filled in. No bootstrap? Paste the master prompt alone —
it is self-contained, with fallbacks when no skills are installed.

### Add the skill stacks (optional, recommended — one route per agent)

```bash
# Matt Pocock skills
claude plugin install mattpocock-skills@claude-plugins-official   # Claude Code
codex plugin marketplace add mattpocock/skills && codex plugin add mattpocock-skills@mattpocock  # Codex
npx skills@latest add mattpocock/skills -a <agent>                # Cursor/others, editable

# pstack
grok plugin install pstack --trust     # Grok Build (run `grok` once first)
npx skills add backnotprop/pstack      # Codex/Pi/OpenCode/editable mirror
# Cursor: /add-plugin pstack · Claude Code: /plugin install pstack@cursor-plugins
```

Full install matrix, phase map, and conflict rules (one orchestrator,
one `tdd`, context budget): **[docs/skills-stacks.md](docs/skills-stacks.md)**.

## The loop

1. **Align & split** — goal, non-goals, slices with testable acceptance
   criteria. `/grill-with-docs` builds the shared language (GLOSSARY + ADRs)
   so the agent stops using 20 words where 1 will do.
2. **Verifier first** — failing tests/checks define "done" *before*
   implementation. Workers may not weaken the contract to pass it.
3. **Workers in parallel** — one slice each, isolated worktree/branch,
   smallest change that passes. `/implement-spec` or `/swarm`/`/arena`
   when the frontier is wide.
4. **Independent verification** — a non-author re-runs the full gate
   (build, unit, integration, e2e, lint, typecheck) and reviews the diff
   for scope creep and security. `/blast-radius` proves what else breaks.
5. **Code review** — fresh-context reviewer, never the author, on two axes
   kept separate: **Standards** (conventions, scope creep, smells) and
   **Spec** (faithful to acceptance criteria, security, edge cases).
   `/code-review` + `/interrogate` + `/blast-radius` when installed;
   findings ranked Blocker/Major/Minor with file:line and a failure
   scenario each. Green tests are necessary, not sufficient.
6. **Judge** — scored 0–5 on correctness, tests, simplicity, safety, docs
   ([`evals/rubric.md`](evals/rubric.md)). Ship only at ≥4 everywhere with
   no open Blocker/Major findings; max 2 repair rounds, then escalate.
7. **Human packet + memory** — one packet: summary, diff stat, evidence,
   scores, risks/rollback. Durable lessons become one-line AGENTS.md rules
   (`/retro`, `/correct`: make repeated mistakes impossible, not just noted).

Small task? Same loop in miniature. **Scale the ceremony, never the gate.**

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
| `scripts/bootstrap.sh` | Copy the setup into any project (never overwrites) |
| `scripts/verify.sh` | Stack-detecting verify gate |
| `scripts/check-docs.py` | Relative-link checker (runs in CI) |
| [`docs/workflow.md`](docs/workflow.md) | Roles, gates, repair rounds, when to go solo |
| [`docs/loop-engineering.md`](docs/loop-engineering.md) | The five loop primitives + state, mapped to this repo (after Addy Osmani) |
| [`docs/sde2-amazon.md`](docs/sde2-amazon.md) | SDE II backend tailoring (generic, no internal info) |
| [`examples/`](examples/README.md) | Same task end-to-end in Claude Code, Codex, Cursor, Grok Build |
| [`docs/research/`](docs/research/) | Dated, sourced research notes from the weekly sweep |

## Weekly research, human-approved

Once a week an automation sweeps **all** the latest AI developments that
can improve software development workflows — models, coding agents, IDEs,
skills, MCP, evals, AI code review, spec-driven development, testing,
CI/CD, security, cost routing — across primary sources, Hacker News and
GitHub trending, and community signal on X, Reddit, and dev reels, then
proposes ranked
improvements with evidence and asks what to build. Templates change
**only** after human approval, and only when a primary source or a
reproducible test warrants it. Hype alone never changes a template.
Protocol and source tiers:
[`docs/research/README.md`](docs/research/README.md) ·
[`docs/research/sources-watchlist.md`](docs/research/sources-watchlist.md).

## Principles

- **Spec before code.** Acceptance criteria are testable statements.
- **Verifier ≠ author.** Separate context, built first, evidence over claims.
- **Less, higher-quality code.** Small parallel slices; merge only verified work.
- **Memory is a file.** Learned rules live in AGENTS.md, pruned like dead code.
- **Human owns judgment** — architecture, trade-offs, shipping. Agents own
  legwork, verification, and first drafts.
- **Context is a budget.** Always-loaded overhead ~1k tokens, master
  prompt ~2.1k; measured by `scripts/context-budget.py`, rules in
  [`docs/token-budget.md`](docs/token-budget.md).
- **Least privilege.** Sandboxes on, secrets never in prompts or repo,
  destructive commands always confirmed.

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

**Which agent do I need?** Any of Claude Code, Codex, Cursor, or Grok
Build — the master prompt is self-contained and agent-agnostic. Worked
examples for each: [`examples/`](examples/README.md).

**Do I need the skill stacks?** No. Every routed skill has a built-in
fallback prompt. The stacks make phases sharper; the loop works without
them. Install one route per agent (duplicates tax context).

**Isn't this overkill for small tasks?** Scale the ceremony, never the
gate: a one-file fix still gets a failing test first, a fresh-eyes review,
and a packet — just smaller. Solo mode guidance in
[`docs/workflow.md`](docs/workflow.md).

**What does it cost?** Sub-agents burn multiples of a single session.
Spend independence where a second opinion pays (verify, review, judge),
cap fan-out to what you can actually review, max 2 repair rounds. The
loop doc has the budget rules: [`docs/loop-engineering.md`](docs/loop-engineering.md).

**Does it phone home / need an account?** No. It's prompts, templates,
and two shell scripts. Bootstrap never overwrites your files.

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=19santosh99/agentic-coding-setup&type=Date)](https://star-history.com/#19santosh99/agentic-coding-setup&Date)

If this loop saves you one bad agent merge, a ⭐ helps other engineers
find it. Issues, discussions, and evidence-backed PRs welcome.

## Credits & license

Inspired by [@techie007.dev](https://www.instagram.com/reel/DhNHE-VBF8W/)'s
"How to code in 2027" reel (summarized in our own words in
`docs/research/2026-12-21-initial-research.md`), grounded in Anthropic/OpenAI
primary docs, and infused with
[Matt Pocock's skills](https://github.com/mattpocock/skills) and
[Lauren Tan's pstack](https://github.com/cursor/plugins/tree/main/pstack) —
both MIT, linked and routed to, not copied. This repo is [MIT](LICENSE).
Contributions welcome: see [CONTRIBUTING.md](CONTRIBUTING.md) — evidence
required, hype rejected.
