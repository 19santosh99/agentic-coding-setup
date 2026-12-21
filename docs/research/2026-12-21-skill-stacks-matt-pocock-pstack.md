# 2026-12-21 — Infusing Matt Pocock skills + pstack (and explicit code review)

## What changed
Santosh asked to infuse Matt Pocock's skills and/or pstack ("the Grok
developer skills") into this repo, make it team-impressive, and put code
review explicitly in the loop. Result: `docs/skills-stacks.md` (install
matrix, phase map, conflict rules), skill routing in the master prompt and
AGENTS.md template, code review as its own Step 5 (reviewer subagent added),
README rewrite with loop diagram, CI, LICENSE, CONTRIBUTING.

## Evidence (primary sources, checked 2026-12-21)
- mattpocock/skills: MIT, main `6634aff` (2026-12-19), 39 SKILL.md files,
  latest release v1.3.2 (2026-10-29). README install routes: Claude Code
  plugin `mattpocock-skills@claude-plugins-official` (self-updating), Codex
  plugin marketplace, Copilot, Gemini, `npx skills@latest add
  mattpocock/skills -a <agent>` for editable copies; "pick one per agent,
  because installing both gives you every skill twice"; then
  `/setup-matt-pocock-skills` once per repo. User- vs model-invoked split;
  engineering set includes grill-with-docs, to-spec, to-tickets, implement,
  implement-spec, tdd, diagnosing-bugs, code-review (Standards + Spec
  parallel sub-agents), improve-codebase-architecture, retro.
  https://github.com/mattpocock/skills
- pstack (Lauren Tan / poteto): MIT, `cursor/plugins/pstack` v0.15.51,
  63 SKILL.md upstream (checked `6e5454d`, 2026-12-20); `/poteto-mode`
  routes 22 playbooks; Claude Code via `/plugin marketplace add
  cursor/plugins` + `/plugin install pstack@cursor-plugins` (commands
  prefixed `/pstack:`); standalone mirror backnotprop/pstack (63 skills,
  pushed 2026-12-21) installs via `npx skills add backnotprop/pstack` into
  Claude Code/Codex/Pi/Cursor/OpenCode/Antigravity. Overlap with Matt
  Pocock set is only `tdd` and `teach` (name-level).
  https://github.com/cursor/plugins/tree/main/pstack ·
  https://github.com/backnotprop/pstack
- Grok Build: pstack is in xAI's official Grok Build marketplace;
  `grok plugin install pstack --trust` (run `grok` once first); listing
  checked 2026-12-18 on grok 1.0.62: 60 skills, 2 subagents, pinned to
  cursor/plugins commit `d618077`, v0.15.51. Install-checked only, not
  run in a live session by that source.
  https://grokstacks.com/p/pstack/

## Implication / decision
Route, don't vendor. Both stacks self-update via plugins; copying ~100
skills would freeze them, duplicate `tdd`/`teach`, and tax context every
session. This repo stays the orchestrator (Build & Verify) and calls skills
per phase, with fallbacks. Conflict rules: one orchestrator per task, one
`tdd` winner declared in AGENTS.md, user-invoked skills stay user-invoked,
no skill overrides the verify gate / code review / judge threshold.
Code review is now Step 5, separate from verification (tests green ≠ code
good) and from judging (scores): two axes, adversarial pass, ranked
findings, re-review of fixes.

## Template change made
Yes — see CHANGELOG 2026-12-21. Radar now watches both stacks' releases
(Tier 1b in sources-watchlist.md); a renamed skill or changed install route
is a breaking change for docs/skills-stacks.md.
