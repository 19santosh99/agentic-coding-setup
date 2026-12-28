# Token budget — always be aware of context cost

Context is a budget, not a free good. Every file an agent always loads
taxes every session; every sub-agent multiplies contexts per task.

## Measured overhead (chars/4 estimate, Dec 28, 2026)

| Piece | ~Tokens | When paid |
|---|---:|---|
| AGENTS.md template | 750 | Every session |
| CLAUDE.md template | 101 | Every session |
| Master prompt | 2,987 | When pasted |
| Subagent definitions | 158–516 each | When spawned |
| skills-stacks.md | 2,126 | When read |
| Installed skill metadata | 5,000–15,000 | Both stacks, until invoked |
| Invoked skill body | 1,000–5,000 each | On use |

Measured Dec 28, 2026 (fresh workspace, both stacks via the `skills`
CLI): **97 SKILL.md files totaling 367KB** (37 Matt Pocock + 60 pstack
as installed by that route; upstream counts differ — see
docs/skills-stacks.md; full install incl. supporting files ~6.0MB).
Only each skill's metadata (name + description) loads per session until
invoked; the 5,000–15,000-token row above is the standing estimate for
that metadata at this scale, paid every session whether you use the
skills or not. Prune unused skills; install the promoted set.

Our loop alone: ~3.8k tokens before task + codebase (~2% of 200k).
Both full skill stacks: ~5–10% before work starts. The dominant cost is
loop fan-out — workers + reviewer + judge are several full contexts.

## Rules

1. Run `python3 scripts/context-budget.py` after editing templates or
   prompts. Budgets: always-loaded ≤2,000 tokens, master prompt ≤3,000.
2. Install promoted skill sets, prune unused skills, one route per agent
   (duplicates tax context twice).
3. Cap fan-out to review bandwidth; max 2 repair rounds, then escalate.
4. Prefer deterministic gates (tests/hooks/scripts) over prose rules —
   they cost zero context until they fail.
5. Weekly research proposals must state token/context impact of any
   change that adds always-loaded text or new sub-agents.
