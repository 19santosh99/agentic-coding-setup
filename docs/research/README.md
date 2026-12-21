# Research notes
Dated notes from the weekly research automation and manual additions.
The automation proposes; a human approves before anything in this repo
changes. Sources and evidence rules: `sources-watchlist.md`.
Protocol for each run:
1. Sweep Tier 1 primary sources first (Anthropic, OpenAI, agents.md, MCP
   spec, vendor changelogs), then Tier 2 (HN, GitHub trending, reputable
   blogs), then Tier 3 community signal (X/Twitter, Reddit, dev reels) for
   discovery. Note dates/versions. Community hype alone never changes a
   template — corroborate with a primary source or a test in this repo.
2. Write/update `YYYY-MM-DD-<slug>.md`: what changed, evidence + source URLs,
   implication for this setup, and any template change made (or "no change —
   evidence doesn't warrant it yet"). Don't repeat prior notes; link them.
3. Propose ranked candidate improvements with evidence and ASK the human
   what to build. Do not edit, commit, or push anything before approval.
4. After approval: implement, run bootstrap/verify checks, record in
   CHANGELOG, commit + push, verify CI green. Respect the 09:00–21:30 ET
   message window for reports.
Never copy article/reel transcripts verbatim — summarize with attribution.
This repo is public: no secrets, no personal data, no employer-internal
material, ever.
Archive policy: notes older than 90 days move to `archive/` yearly;
provenance stays, current docs stay lean.
