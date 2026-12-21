# Prompt: Bugfix (delta on 00-master-prompt.md)
Run the master loop with these deltas: reproduce first (smallest failing
test, paste failure — no reproduction, no fix); root-cause paragraph with
file/line evidence + hypotheses ruled out; smallest fix, no adjacent
refactor; regression test FAIL_TO_PASS + suite PASS_TO_PASS; packet adds
root cause, why tests missed it, proposed AGENTS.md rule if recurring.
BUG: {{symptoms, logs, expected vs actual, when it started}}
