# LEDGER — loop state (state on disk; update every run, delete when done)

## Goal / stop condition
- Goal: {{one line}}
- Stop condition (verifiable, separate checker can grade it): {{e.g. tests in X pass, lint clean, review clean, judge ≥4/5}}
- Non-goals: {{…}}

## Slices
| # | Slice | Acceptance criteria | Status | Evidence (command + result) |
|---|---|---|---|---|
| 1 | {{…}} | {{testable statement}} | todo/doing/done/blocked | {{…}} |

## Verifier (red first)
- Tests/checks added before implementation: {{paths}}
- Red evidence: {{command + failing output summary}} (stub assertions / import error — state which)
- Green evidence: {{command + result}}

## Code review (Step 5 — fresh context, Standards + Spec)
| Severity | Finding (file:line + failure scenario) | Disposition |
|---|---|---|
| Blocker/Major/Minor | {{…}} | fixed in {{…}} / open / accepted because {{…}} |

## Judge (Step 6 — rubric, ship ≥4/5, no open Blocker/Major)
- Correctness: {{/5}} · Tests: {{/5}} · Simplicity: {{/5}} · Safety: {{/5}} · Docs: {{/5}}
- Overall (lowest): {{/5}} · Verdict: ship / repair round {{n}} / escalate

## Human packet
- Summary: {{…}} · Diff stat: {{…}} · Risks/rollback: {{…}} · Open questions: {{…}}

## Next / blocked / triage inbox
- Next: {{…}} · Blocked on: {{…}} · Triage: {{where automation findings land}}
