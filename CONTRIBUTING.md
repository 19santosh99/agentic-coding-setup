# Contributing

This repo practices what it preaches: Build & Verify, with evidence.

## The bar for a change
- **Evidence, not hype.** A template/prompt change needs a primary source
  (vendor docs/changelog, a skill stack's release) or a reproducible test
  in this repo. Community buzz alone is a research note, not a diff.
- **Small and single-purpose.** One idea per PR; smallest change that works.
- **Verifier first.** If you change a script, show the failing check first,
  then the fix. CI runs shell syntax, docs-link, and bootstrap smoke tests.
- **Code review is in the loop.** Expect a two-axis review (Standards +
  Spec); findings ranked Blocker/Major/Minor with failure scenarios.
  Address or rebut with evidence — gold-plating gets rejected too.
- **No secrets, no employer-internal material, ever.** This repo is public.
- **Attribution.** Skill stacks (Matt Pocock, pstack) are MIT and linked,
  not copied. If you vendor anything, keep its license notice.

## Workflow
1. Grill/spec first for anything non-trivial (`/grill-with-docs`, `/to-spec`
   if you have the skills; else an issue with acceptance criteria).
2. Branch, smallest change, run the gate:
   `bash -n scripts/*.sh && python3 scripts/check-docs.py` plus a bootstrap
   smoke test into a scratch dir.
3. PR with: summary, evidence (commands + results), risks/rollback.
4. Update `CHANGELOG.md`; research-backed changes also add a dated note in
   `docs/research/` with source URLs.

The weekly research sweep proposes evidence-backed updates; they land on
`main` only after maintainer approval. Human PRs go through review as above.
