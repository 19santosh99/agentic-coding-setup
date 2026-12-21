# Judge rubric
Hard fails (any one = do not ship, regardless of scores):
- Verify gate red, or no evidence (command + output) attached
- Frozen/verifier tests edited or weakened by the implementer
- Secrets, prod data/credentials, force-push, or destructive commands touched
- Spec non-goal violated / scope creep beyond the slice
- Acceptance criterion with no runnable check

Score 0–5 each (ship only if every dimension ≥4):
1. Correctness vs acceptance criteria, incl. edge cases
2. Test quality — would the tests fail on the old/buggy code? (FAIL_TO_PASS)
   and no regressions (PASS_TO_PASS)
3. Simplicity & codebase fit — minimal diff, existing patterns, no gold-plating
4. Safety — security, authz, input handling, failure modes, idempotency
5. Docs/observability — README/ADR, logs, metrics, error messages

Overall = lowest dimension, not the average.
Judge hygiene: judge is blind to author/model, gets rubric + reference
behavior, reviews in fresh context; swap order in pairwise comparisons;
require tests+judge agreement for auto-accept; humans audit a sample.
A lone LLM judge is a noisy signal (position/verbosity/self-preference
bias) — deterministic tests are the gate, the judge advises.
