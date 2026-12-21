# Changelog
## 2026-12-21 (Phase 1 growth pack)
- README hero: badges, social preview image, one-line install, 30-second
  demo, comparison vs superpowers/spec-kit/skills/pstack, FAQ, star history.
- examples/: same idempotency task end-to-end in Claude Code, Codex,
  Cursor, Grok Build (illustrative).
- Community: issue/PR templates, Discussions enabled. Release v0.1.0.
## 2026-12-21 (research scope broadened)
- Weekly research scope explicitly covers all AI developments that can
  improve software development workflows, not only Matt Pocock skills
  and pstack. Watchlist expanded: labs/models, workflow tooling, SDLC.
## 2026-12-21 (weekly, approval-gated research)
- Research cadence changed from every ~6 hours to weekly, and repo
  improvements now require explicit human approval before landing.
## 2026-12-21 (loop engineering)
- Added `docs/loop-engineering.md` after Addy Osmani's essay: five loop
  primitives + state mapped to this repo, verifiable stop conditions,
  triage inbox, review-bandwidth/token-cost ceilings, comprehension-debt
  and cognitive-surrender guardrails. Master prompt + AGENTS.md template
  now carry stop-condition and loop-state sections.
## 2026-12-21 (skill stacks + code review)
- Infused Matt Pocock skills + pstack (incl. Grok Build route) by routing,
  not vendoring: `docs/skills-stacks.md` install matrix + phase map +
  conflict rules; skill routing in master prompt and AGENTS.md template;
  bootstrap prints install options and copies the guide.
- Code review is now an explicit loop step (Step 5, between verification
  and judging): two-axis Standards/Spec review, adversarial pass, ranked
  findings, re-review of fixes; new `reviewer` subagent template.
- Team-ready polish: README rewrite (loop diagram, badges, quick start),
  CI (shell syntax, docs links, bootstrap no-overwrite smoke test),
  MIT LICENSE, CONTRIBUTING with the evidence bar.
## 2026-12-21 (later)
- Repo published: github.com/19santosh99/agentic-coding-setup (public).
- Research automation upgraded from daily to an always-on trend radar
  (~every 6 hours): Tier 1 primary docs/changelogs, Tier 2 HN/GitHub
  trending, Tier 3 X/Reddit/reels for discovery — see
  `docs/research/sources-watchlist.md`. Template changes still require
  primary-source corroboration or a reproducible test.
## 2026-12-21
- Initial setup: master prompt, AGENTS.md/CLAUDE.md templates, Claude Code
  subagents (orchestrator/worker/verifier/judge/memory), Codex config guidance,
  task prompts, eval rubric, bootstrap + verify scripts, workflow and
  SDE II docs, initial research note. Inspired by @techie007.dev's
  "How to code in 2027" reel; grounded in Anthropic/OpenAI primary docs.
