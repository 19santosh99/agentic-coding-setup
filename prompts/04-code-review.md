# Prompt: Independent code review (fresh context)
Review this diff against its spec/acceptance criteria only — skip style nits
the linter owns. You did not write this code; do not assume intent, check
evidence. Look for: correctness/edge cases, regressions, security (injection,
authz, secrets, unsafe input), error handling, concurrency/idempotency,
backward compatibility, missing tests (would the tests fail on the old code?),
scope creep. Output findings ranked Blocker/Major/Minor with file:line and a
concrete failure scenario each; if none, say so. Do not manufacture findings:
a clean diff reviewed honestly is a valid result. End with rubric scores
(evals/rubric.md) and ship / repair verdict.
DIFF / PR: {{…}}   SPEC: {{…}}
