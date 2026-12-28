# Judge rubric
Hard fails (any one = do not ship, regardless of scores):
- Required verification lacks a current pass for the final artifact
- Required independent review lacks a current clean result, or is author self-review
- Frozen/verifier tests edited or weakened by the implementer
- Secrets, prod data/credentials, force-push, or destructive commands touched
- Spec non-goal violated / scope creep beyond the slice
- Acceptance criterion with no runnable check
- Contradiction between the Acceptance contract and goal, slice references, tests,
  implementation, or summary

Use the ledger's single Acceptance contract and its sources. Cite its revision/IDs
in scoring and evidence. Later explicit user requirements and higher-priority
instructions take precedence. Summaries and changed code are not amendments.
Correct contradictory generated summaries against the contract. Do not invent a
new requirement or weaken frozen tests to match a regression. Missing required
iOS or other platform/tool checks remain unmet, regardless of scores.

Score 0–5 each (ship only if every dimension ≥4):
1. Correctness vs acceptance criteria, incl. edge cases
2. Test quality — would the tests fail on the old/buggy code? (FAIL_TO_PASS)
   and no regressions (PASS_TO_PASS)
3. Simplicity, codebase fit & maintainability — minimal diff, existing
   patterns, no gold-plating; score modularity (clear boundaries, no
   god-functions), duplication (reuse before copy-paste), and complexity
   (nesting/branching a maintainer can hold in their head). Green tests
   with poor maintainability do not ship: correctness and taste diverge
   in practice (Senior SWE-bench, Dec 2026 — best behavioral
   correctness 60.7% vs best overall, taste counted, 34.6%).
   Dimension 3 is capped by its weakest sub-axis: severe duplication
   or a god-function cannot be averaged away by simplicity elsewhere.
4. Safety — security, authz, input handling, failure modes, idempotency
5. Docs/observability — README/ADR, logs, metrics, error messages

Overall = lowest dimension, not the average.
Judge hygiene: judge is blind to author/model, gets rubric + reference
behavior, reviews in fresh context; swap order in pairwise comparisons;
require tests+judge agreement for auto-accept; humans audit a sample.
A lone LLM judge is a noisy signal (position/verbosity/self-preference
bias) — deterministic tests are the gate, the judge advises.
Validating review-rule changes: Claude Code `/eval-builder` (beta,
Dec 2026) replays `/code-review` against your past PRs to measure
whether a REVIEW.md change actually catches more real bugs — prefer
that evidence over vibes when tuning Step 5.
