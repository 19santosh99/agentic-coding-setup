# Prompt: Bugfix (reproduce → fix → prove)
1. Reproduce first: smallest failing test or script that demonstrates the bug
   on current code. Paste the failure. No reproduction, no fix.
2. Root-cause in one paragraph with file/line evidence; list hypotheses ruled out.
3. Smallest fix; do not refactor adjacent code. Add the regression test
   (FAIL_TO_PASS) and confirm the existing suite still passes (PASS_TO_PASS).
4. Full verify gate + independent code review + judge rubric. Review packet includes: root cause, why
   tests missed it, and a proposed AGENTS.md rule if a class of bug recurs.
BUG: {{symptoms, logs, expected vs actual, when it started}}
