# Research notes
Dated notes from the always-on research automation (every ~6 hours) and
manual additions. Sources and evidence rules: `sources-watchlist.md`.
Protocol for each run:
1. Sweep Tier 1 primary sources first (Anthropic, OpenAI, agents.md, MCP
   spec, vendor changelogs), then Tier 2 (HN, GitHub trending, reputable
   blogs), then Tier 3 community signal (X/Twitter, Reddit, dev reels) for
   discovery. Note dates/versions. Community hype alone never changes a
   template — corroborate with a primary source or a test in this repo.
2. Write/update `YYYY-MM-DD-<slug>.md`: what changed, evidence + source URLs,
   implication for this setup, and any template change made (or "no change —
   evidence doesn't warrant it yet"). Don't repeat prior notes; link them.
3. Improve templates/prompts/scripts/evals ONLY when evidence warrants;
   run the bootstrap/verify checks after any change; record in CHANGELOG.
4. Commit + push to the public repo. Report to Santosh only if the change is
   meaningful (new capability, breaking default, security issue); otherwise
   log silently. Respect his 09:00–21:30 ET message window for reports.
Never copy article/reel transcripts verbatim — summarize with attribution.
This repo is public: no secrets, no personal data, no employer-internal
material, ever.
