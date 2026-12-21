# Sources watchlist — always-on trend radar

The research automation sweeps these every run. Community signal (X, Reddit,
HN, reels) is for *discovery*; a template/prompt change needs corroboration
from a primary source or a reproducible test in this repo. Hype alone never
changes the setup.

## Tier 1 — primary (can justify a change on its own)
- Anthropic: Claude Code docs + changelog, engineering blog, model releases
- OpenAI: Codex docs + changelog, agents/SDK releases, model releases
- agents.md standard, MCP spec + changelog
- Google (Gemini CLI / Jules), Cursor, GitHub Copilot, Windsurf, Aider,
  OpenHands, SWE-agent — changelogs and release notes
- Benchmarks/evals: SWE-bench, Terminal-Bench, Aider polyglot, LLM-judge
  research (arXiv), eval methodology write-ups

## Tier 2 — reputable secondary (corroborate before adopting)
- Hacker News (Show HN / launch threads for coding agents)
- Simon Willison, Latent Space, AI Engineer talks, vendor-adjacent blogs
- GitHub trending + fast-rising repos in agent tooling (stars velocity,
  real commits, issues — not just a README)

## Tier 3 — community signal (discovery only)
- X/Twitter: builders shipping agent workflows, setup threads, failure reports
- Reddit: r/ClaudeAI, r/ChatGPTCoding, r/LocalLLaMA, r/cursor,
  r/ExperiencedDevs, r/programming — real-world setups, costs, breakages
- Instagram/YouTube/TikTok dev reels (like the @techie007.dev reel that
  seeded this repo) — extract the technique, verify it, never copy verbatim

## What counts as an improvement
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
- Anything requiring Amazon-internal material, paid purchases, or secrets
  in this public repo
