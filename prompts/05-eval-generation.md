# Prompt: Generate eval cases for this repo/task type
Create eval cases in evals/cases/ format (see evals/README.md): each case is a
realistic past-or-plausible task with input, acceptance criteria, FAIL_TO_PASS
checks, PASS_TO_PASS checks, and a reference/gold behavior summary. Include
edge cases and at least one holdout scenario the implementer should not see
during development. Prefer tasks mined from real merged PRs/bugfixes. Start
with ~20 cases; quality over quantity. Also propose how to run them
(scripts/verify + judge rubric) and how to calibrate the judge against
human labels before trusting its scores.
AREA: {{…}}
