# Research notes
Dated notes from the daily research automation (and manual additions).
Protocol for each run:
1. Search primary sources first (Anthropic, OpenAI, agents.md, MCP spec,
   vendor changelogs), then reputable secondary analysis. Note dates/versions.
2. Write `YYYY-MM-DD-<slug>.md`: what changed, evidence + source URLs,
   implication for this setup, and any template change made (or "no change —
   evidence doesn't warrant it yet").
3. Improve templates/prompts ONLY when evidence warrants; record in CHANGELOG.
4. Commit + push. Report to Santosh only if the change is meaningful
   (new capability, breaking default, security issue); otherwise log silently.
Never copy article/reel transcripts verbatim — summarize with attribution.
