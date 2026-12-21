# Token budget — always be aware of context cost

Context is a budget, not a free good. Every file an agent always loads
taxes every session; every sub-agent multiplies contexts per task.

## Measured overhead (chars/4 estimate, Dec 21, 2026)

| Piece | ~Tokens | When paid |
|---|---:|---|
| AGENTS.md template | 770 | Every session |
| CLAUDE.md template | 280 | Every session |
| Master prompt | 2,100 | When pasted |
| Subagent definitions | 150–300 each | When spawned |
| skills-stacks.md | 1,600 | When read |
| Installed skill metadata | 5,000–15,000 | Both stacks, until invoked |
| Invoked skill body | 1,000–5,000 each | On use |

Our loop alone: ~3–4k tokens before task + codebase (~2% of 200k).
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
