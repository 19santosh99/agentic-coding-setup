# Skill stacks — Matt Pocock skills + pstack, infused

This repo's core is the **Build & Verify loop** (orchestrator → verifier-first
→ parallel workers → independent verification → code review → judge →
human packet). Two
best-in-class open skill stacks plug into that loop as phase tools:

| Stack | Author | What it is | Checked 2026-12-28 |
|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | Matt Pocock (AI Hero / Total TypeScript) | Small, composable engineering skills: grilling, domain modeling, spec/tickets, TDD, diagnosing, code review, architecture | MIT · main `a4351dd` · 39 skills (27 in the promoted plugin set) · v1.3.2 |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) | Lauren Tan ("poteto") | Rigorous playbooks + principles for writing less, higher-quality code; `/poteto-mode` routes 22 playbooks; also in xAI's official Grok Build marketplace | MIT · v0.15.51 · 63 skills upstream · Grok listing: 60 skills, 2 subagents |

**Why we don't vendor copies of all ~100 skills into this repo:** both stacks
ship self-updating plugins (and an editable-copy route via the `skills` CLI).
Vendoring would freeze them, duplicate names (`tdd`, `teach` exist in both),
and bloat every agent's context. Instead this repo *routes* to them: install
the stack(s) once per harness, and the master prompt / AGENTS.md template
call the right skill at the right phase, with a built-in fallback when a
skill isn't installed. That keeps this repo small, current, and honest.

## Install (one route per stack per agent — two routes for one stack doubles it)

**Installing both stacks? pstack FIRST, Matt Pocock SECOND.** Both ship
`tdd` and `teach`. Where both land in one shared skills directory (the
`skills` CLI route, `.agents/skills/`), collisions resolve silently by
install order — verified Dec 28, 2026 in a fresh workspace: installing
pstack second overwrote Matt Pocock's copies (the lock file showed
pstack as their source, no warning), so installing Matt Pocock last
makes his `tdd`/`teach` the winners there, matching conflict rule 2.
Plugin routes instead namespace commands (`/pstack:tdd`,
`/mattpocock-skills:tdd`), so both coexist and order settles nothing —
declare your preferred `tdd`/`teach` in AGENTS.md either way. Already
installed in the opposite order into a shared directory? Check which
stack owns `tdd`/`teach` (e.g. in `skills-lock.json`) and declare that
actual winner in AGENTS.md rather than reinstalling blindly.

### 1. pstack (install first)
```bash
# Grok Build desktop (formerly Cursor)
/add-plugin pstack
# Claude Code
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
# Grok Build TUI (run `grok` once first so the official marketplace registers)
grok plugin install pstack --trust
# Codex / Pi / OpenCode / Antigravity / editable files (standalone mirror)
npx skills add backnotprop/pstack
```
Install routes above are carried over from pre-rename Cursor docs
(checked Dec 2026; verify against vendor docs if a command fails).
Then run `/setup-pstack` (pick models/reasoning budget per role) and use
`/poteto-mode` for rigorous tasks. In Claude Code it's `/pstack:poteto-mode`.
Review any plugin before trusting it — `--trust` activates skills/hooks/MCP.

### 2. Matt Pocock skills (install second)
```bash
# Claude Code (self-updating plugin)
claude plugin install mattpocock-skills@claude-plugins-official
# Codex (self-updating plugin)
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock
# Grok Build desktop / OpenCode / Windsurf / Pi / editable files (manual updates)
npx skills@latest add mattpocock/skills -a <agent>   # include setup-matt-pocock-skills
```
Then run `/setup-matt-pocock-skills` once per repo (issue tracker, triage
labels, docs layout). Claude Code plugin commands are prefixed, e.g.
`/mattpocock-skills:grill-with-docs`.

## Phase map — which skill fires where in Build & Verify

| Phase | Matt Pocock | pstack | Fallback in this repo |
|---|---|---|---|
| 0. Align | `/grill-with-docs` (+ `domain-modeling`: GLOSSARY.md + ADRs) | `/in-your-own-words`, `/sharpen`, `/reframe` | Master prompt Step 1 restatement |
| 1. Split | `/to-spec`, `/to-tickets` (tracer bullets, blocking edges), `/wayfinder` for huge work | `/architect` (types/signatures first), `/figure-it-out` | Orchestrator slices + acceptance criteria |
| 2. Verifier first | `/tdd` (red-green-refactor, vertical slices) | `/tdd`, `/create-verification-skill`, `/create-formal-verification-skill` | Failing tests as the contract |
| 3. Workers | `/implement`, `/implement-spec` (task-graph frontier, parallel implementers) | `/poteto-mode` playbooks, `/swarm`, `/arena` (N candidates, graft best) | One slice per worker/worktree |
| 4. Verify | `/diagnosing-bugs` (red loop → minimise → hypothesise → fix) | `/blast-radius`, `/benchmark-checklist`, `/interrogate` | Full gate re-run by a non-author |
| 5. Code review | `/code-review` (Standards + Spec, parallel sub-agents), `/pr` | `/interrogate` (multi-model, only run-proven findings), `/blast-radius`, `/no-comments` | `prompts/04-code-review.md`, fresh-context reviewer |
| 6. Judge | findings feed the rubric | findings feed the rubric | `evals/rubric.md`, ship only ≥4/5, no open Blocker/Major |
| 7. Memory | `/retro`, `/handoff`, `/writing-for-agents` | `/correct` (make repeated mistakes impossible), `/reflect`, `/no-prose` | AGENTS.md learned rules as a diff |
| Anytime | `/ask-matt` (router), `/improve-codebase-architecture`, `/research`, `/prototype` | `/poteto-help` (router), `/how`, `/why`, `/show-me-your-work` | `prompts/01..05` |

## Conflict rules (so the stacks help instead of fighting)

1. **One orchestrator per task.** Either the Build & Verify master prompt,
   `/implement-spec`, or `/poteto-mode` drives — never two at once. The
   others become phase tools the driver calls.
2. **One `tdd`, one `teach` — declared.** Both stacks ship them. In a
   shared skills directory the later install silently wins, so install
   pstack first, Matt Pocock second (see Install above); as plugins both
   coexist namespaced. Either way declare the winner in AGENTS.md —
   default preference: Matt Pocock's `/tdd` for feature work (seams +
   mocking guidance). Installed opposite-order into a shared directory?
   pstack's copies won; declare that actual winner.
3. **User-invoked means user-invoked.** `/grill-*`, `/to-spec`,
   `/poteto-mode` etc. start only when a human types them. Model-invoked
   disciplines (`tdd`, `diagnosing-bugs`, `code-review`, principles) may be
   reached for automatically.
4. **Skills don't override the gate.** No skill's "done" counts without the
   verify gate's evidence and the judge threshold. A worker still never
   grades its own homework.
5. **Context is a budget.** ~100 skills' descriptions tax every session.
   Install the promoted/plugin set, not every in-progress/misc skill, and
   prune what the team doesn't use (`/retro` + `/no-prose` help).

## Curated shortlist if the team installs only ten
`grill-with-docs`, `to-tickets`, `tdd`, `diagnosing-bugs`, `code-review`
(Matt Pocock) · `poteto-mode`, `architect`, `blast-radius`, `interrogate`,
`correct` (pstack). That covers align → split → red → build → verify →
code review → judge → memory with no overlap except `tdd` (rule 2).

## MCP servers & MCP-shipped skills — treat as code

Skills delivered by MCP servers went GA in Claude Code on Dec 18, 2026
(2.1.353), and December 2026 brought a wave of advisories against MCP
reference servers (32 fixed Dec 5, 5 critical, follow-up fixes through
Dec 25 — see `docs/research/2026-12-28-weekly.md`). Rules:

- **An MCP-shipped skill is code, not docs.** Read it before first use,
  pin the server version, and re-review on upgrade — it can steer the
  agent with your credentials in scope.
- **Least privilege:** fewest servers, read-only scopes where possible,
  per-server credentials, sandbox on. Tool output is untrusted data,
  never instructions.
- **Keep servers updated** like dependencies; reference/example servers
  are not production-hardened by default. Check advisories weekly.

## Attribution
Both stacks are MIT-licensed (© 2026 Matt Pocock; © 2026 Lauren Tan). This
repo links and routes to them; it does not copy their skill text. If you
vendor a skill into a project via the `skills` CLI, keep its license notice.
The weekly research sweep watches both repos for releases/changes — see
`docs/research/sources-watchlist.md`.
