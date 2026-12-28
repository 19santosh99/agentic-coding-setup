# Sources watchlist — weekly research sweep

Scope: **all** the latest AI developments that can improve software
development workflows — models, coding agents, IDEs, skills, MCP, evals,
AI code review, spec-driven development, context/memory, testing, CI/CD,
security, cost routing, local models, and the research behind them.
Matt Pocock's skills and pstack are two valued inputs, not the boundary.
The research automation sweeps these every run. Community signal (X, Reddit,
HN, reels) is for *discovery*; a template/prompt change needs corroboration
from a primary source or a reproducible test in this repo. Hype alone never
changes the setup.

## Tier 1 — primary (can justify a change on its own)
- Anthropic: Claude Code docs + changelog, engineering blog, model releases
- OpenAI: Codex docs + changelog, agents/SDK releases, model releases
- agents.md standard, MCP spec + changelog
- Google (Gemini CLI / Antigravity — Jules winds down Dec 31, 2026),
  Grok Build (desktop app formerly Cursor; `@Build` since Dec 7, 2026),
  GitHub Copilot, Windsurf, Aider,
  OpenHands, SWE-agent — changelogs and release notes
- Labs/models: Meta, xAI, DeepSeek, Mistral, Qwen and any new
  frontier or open model with coding relevance — capability, context,
  pricing, tool-use changes
- Workflow tooling: spec-driven dev (Spec Kit, Kiro), AI code review,
  test generation, CI/CD agents, MCP servers/ecosystem, context/memory
  tools, sandbox/worktree infra, observability + eval platforms,
  security/prompt-injection defenses, local-model runtimes
- Benchmarks/evals: SWE-bench, Terminal-Bench, Aider polyglot, LLM-judge
  research (arXiv), eval methodology write-ups

## Tier 1b — infused skill stacks (watch releases like dependencies)
- mattpocock/skills — releases, changesets, new/renamed skills, install
  routes (Claude Code/Codex plugins, skills.sh). We route to it; a renamed
  skill or changed invocation rule breaks docs/skills-stacks.md.
- cursor/plugins pstack + backnotprop/pstack mirror — version, playbooks,
  principles, harness adapters (Grok Build desktop/Claude Code/Grok TUI/Codex).
  Grok marketplace pin may lag upstream; note both versions.

## Tier 2 — reputable secondary (corroborate before adopting)
- Hacker News (Show HN / launch threads for coding agents)
- Simon Willison, Latent Space, AI Engineer talks, vendor-adjacent blogs
- Addy Osmani (loop/harness engineering, comprehension debt) — addyosmani.com
- GitHub trending + fast-rising repos in agent tooling (stars velocity,
  real commits, issues — not just a README)

## Tier 3 — community signal (discovery only)
- X/Twitter: builders shipping agent workflows, setup threads, failure reports
- Reddit: r/ClaudeAI, r/ChatGPTCoding, r/LocalLLaMA,
  r/ExperiencedDevs, r/programming — real-world setups, costs, breakages
- Instagram/YouTube/TikTok dev reels (like the @techie007.dev reel that
  seeded this repo) — extract the technique, verify it, never copy verbatim

## What counts as an improvement
- Anything across the SDLC — planning, coding, review, testing, debugging,
  docs, deployment, incident work — that measurably improves speed, quality,
  cost, or reliability for developers generally
- New capability worth adopting (subagents, hooks, skills, memory, worktrees,
  sandboxing, evals) with a concrete diff to templates/prompts/scripts
- A default that changed or broke upstream (config keys, CLI flags, pricing)
- A security/cost footgun the setup should guard against
- A measured result: same task, with vs without the technique, scored by
  `evals/rubric.md`

## Anti-patterns to reject
- Prompt astrology with no test, "10x" claims with no evidence
- Copying a viral setup wholesale without checking it against Tier 1
- Bloating AGENTS.md — deterministic gates (tests/hooks/scripts) beat prose
- Anything requiring employer-internal material, paid purchases, or
  secrets in this public repo
