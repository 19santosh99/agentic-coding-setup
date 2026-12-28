# Changelog
<!-- Policy: keep ~20 entries here; archive older by year. -->
## 2026-12-28 (workflow updates and acceptance contracts)
- Added explicit project-local install/update commands with recorded ownership,
  three-way merges, preflight conflict checks, and interrupted-update recovery.
  Project instructions, verification commands, and ledger history stay project-owned.
- Added sourced acceptance criteria with stable IDs. Resume now corrects generated
  summary drift and repairs authorized task regressions against the original contract.
- Added CLI lifecycle regression tests and [update instructions](docs/workflow-updates.md).
## 2026-12-28 (task state and evidence)
- Added slice ownership and dependencies, resumable task state, and evidence
  identities to the existing ledger and workflow.
- Aligned prompts and review roles on actual independence and current evidence.
  Missing, pending, and stale results cannot satisfy a required gate.
- Bootstrap now includes `docs/workflow.md` and preserves existing copies.
- Recorded [public sources and validation limits](docs/research/2026-12-28-workflow-state.md).
  These are workflow instructions, not a new scheduler or agent runtime.
## 2026-12-28 (fresh-workspace test fixes: install order, gitignore, skill cost)
- Install order documented everywhere routes appear: pstack FIRST, Matt
  Pocock SECOND — in a shared skills directory `tdd`/`teach` collisions
  resolve silently by install order (verified in a fresh workspace);
  plugin copies coexist namespaced, so declare the preferred `tdd` in
  AGENTS.md either way (opposite-order shared installs: declare the
  actual winner).
- `templates/.gitignore` now ignores `.agents/skills/` (installed skill
  copies are reproducible from the tracked `skills-lock.json`).
- Token budget doc carries the measured figure: both stacks via the
  `skills` CLI = 97 SKILL.md, 367KB on disk, metadata paid per session
  until invoked — prune unused skills. Always-loaded unchanged ~682,
  master 2,177 → 2,174. Evidence: `docs/research/2026-12-28-weekly.md`.
## 2026-12-28 (weekly: defaults, stale harnesses, MCP trust, rubric, pins)
- Pin model/effort explicitly (Claude Code 5.6 defaults + effort reset;
  Codex `--effort`); auto approval review != Step 5 code review.
- Jules winds down Dec 31, Cursor is Grok Build desktop (`@Build`): watchlist,
  README, examples updated (cursor.md -> grok-build-desktop.md).
- MCP-shipped skills = code: review/pin/least-privilege section added.
- Judge rubric scores maintainability (modularity/duplication/complexity).
- Pins refreshed (mattpocock main a4351dd, pstack 0.15.51); token table
  corrected. Always-loaded unchanged ~682. Evidence:
  `docs/research/2026-12-28-weekly.md`.
## 2026-12-21 (aggressive prune + for all developers)
- Pruned duplication (loop/install tellings, FAQ, packets, star section);
  always-loaded 1,074 → 682 tokens (−36%), README 233 → 163 lines.
- Genericized: audience is all developers, any stack/agent; removed
  company/role-tailored doc, folded universal lines into workflow.md.
## 2026-12-21 (token budget awareness)
- Added docs/token-budget.md + scripts/context-budget.py: measured
  context overhead, budgets (always-loaded ≤2k, master ≤3k), fan-out
  and skill-pruning rules. Master prompt + AGENTS template updated.
## 2026-12-21 (live loop test fixes)
- Live end-to-end test (rate limiter, scratch project): review caught a
  Major unbounded-memory defect green tests missed; judge SHIP 4/5.
  Evidence: `docs/research/2026-12-21-live-loop-test.md`.
- `verify.sh` no longer passes vacuously: root `test_*.py` detection,
  unittest fallback without pytest, FAIL when zero checks ran.
- Bootstrap copies `LEDGER.md` + `.gitignore`, prints the Claude Code
  pstack route, and auto-fills AGENTS.md stack/commands when detectable
  (only on the copy it just made).
- `prompts/04-code-review.md`: Standards + Spec axes, ranked findings,
  no rubric ending (judge owns scoring).
- Master prompt: inline grill fallback; red phase prefers stub
  assertions over import errors; zero-check PASS is a failure.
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
