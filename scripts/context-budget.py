#!/usr/bin/env python3
"""Estimate context-window overhead of this setup (chars/4 heuristic).

Always be aware of token cost: run after editing templates/prompts.
Warns if always-loaded overhead (AGENTS.md + CLAUDE.md templates)
exceeds 2,000 tokens or the master prompt exceeds 3,000.
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
def tok(p): return len(p.read_text(errors="ignore")) // 4
rows = []
for rel in ["templates/AGENTS.md", "templates/CLAUDE.md",
            "prompts/00-master-prompt.md", "docs/skills-stacks.md",
            "evals/rubric.md"]:
    p = ROOT / rel
    if p.exists(): rows.append((rel, tok(p)))
for p in sorted((ROOT / "templates/.claude/agents").glob("*.md")):
    rows.append((str(p.relative_to(ROOT)), tok(p)))
always = sum(t for r, t in rows if r.startswith("templates/") and "agents" not in r)
master = next((t for r, t in rows if "00-master" in r), 0)
for r, t in rows: print(f"{t:6d}  {r}")
print(f"\nAlways-loaded overhead: ~{always} tokens (budget 2000)")
print(f"Master prompt paste:    ~{master} tokens (budget 3000)")
print("Skill stacks add metadata per installed skill until invoked; "
      "prune unused skills. Loop fan-out multiplies contexts per task.")
bad = always > 2000 or master > 3000
print("OVER BUDGET" if bad else "Within budget")
sys.exit(1 if bad else 0)
