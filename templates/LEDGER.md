# LEDGER — task state

Use this as the single task record. Read project-root `docs/workflow.md` for
dispatch, resume, evidence, and review rules. Update current state in place;
append a short checkpoint at meaningful outcomes.

## Goal / stop condition
- Goal summary (descriptive only): {{one line consistent with the contract}}
- Stop condition: {{contract IDs + required verification/review gates}}

## Acceptance contract
Authoritative task requirements, subject to later explicit user instructions
and higher-priority instructions. Summaries and code changes do not amend them.
Keep criteria here only; slices, checks, and findings reference their stable IDs.
Label assumptions honestly; an inferred criterion is not user-approved.

- Current revision: {{R1}}
- Scope / non-goals / constraints: {{source-grounded boundaries}}
Apply the latest recorded revision for each ID; earlier wording is history.

### R1 — initial contract
| ID | Testable criterion | Provenance | Exact relevant user wording or accessible task-source reference |
|---|---|---|---|
| AC1 | {{faithful criterion, including boundary/equality behavior}} | {{explicit request / labeled assumption}} | {{quote or reference; rationale if assumed}} |

### Amendments
Preserve earlier revisions. For a later explicit user change, append a revision
with its source, affected IDs, previous/replacement criteria, and reason. Keep
IDs stable for the same requirement; give new requirements new IDs. Record
corrections to agent transcription or assumptions as corrections, not user amendments.
- {{R2, source + exact change, affected IDs; or none}}

## Current state
- Phase: {{plan / red / implement / verify / review / judge / human handoff}}
- Next action: {{one concrete action}} · Blocker: {{none or reason and affected slice IDs}}
- Workspace / branch: {{path / branch}} · Task-start revision: {{fixed revision}}
- Task-start dirty snapshot: {{initial saved diff + untracked snapshot identity, or clean; keep fixed}}
- Current artifact: {{revision; for dirty work, saved diff and untracked-file snapshot identity}}
- Verification: {{status + checked artifact identity + evidence path}}
- Review: {{status + reviewed artifact identity + evidence path}}
- Actual review mode: {{not-run / independent same-model / independent cross-model / self-review}} · Reviewer: {{agent/person identity and actual model, if known}}
- Outstanding workers: {{slice ID, agent/job ID, workspace, last observed state; or none}}

## Slices
Keep IDs unique and stable. `done` requires checked acceptance evidence for
the current output. Use `pending`, `doing`, `done`, `failed`, or `blocked`.

| ID | Slice / write scope | Owner / workspace | Depends on IDs | Contract IDs | Status | Output identity + evidence |
|---|---|---|---|---|---|---|
| S1 | {{…}} | {{…}} | none | AC1 | pending | {{artifact/revision + command/result or check record}} |

## Verifier (red first)
- Tests/checks added before implementation: {{contract revision/IDs → paths; or why no new test applies}}
- Red evidence: {{artifact + command + failing output summary; assertion failure or import error; not-run if absent}}
- Green evidence: {{artifact + command + result + evidence path}}
- Check gaps: {{check + pending / not-run / blocked / unavailable / missing / stale, with reason; or none}}

## Code review (Step 5 — fresh context, Standards + Spec)
| Severity | Finding (contract IDs, file:line + failure scenario) | Disposition |
|---|---|---|
| Blocker/Major/Minor | {{…}} | fixed in {{artifact + re-review evidence}} / open / accepted because {{…}} |

## Judge (Step 6 — rubric, ship ≥4/5, no open Blocker/Major)
- Correctness: {{/5}} · Tests: {{/5}} · Simplicity: {{/5}} · Safety: {{/5}} · Docs: {{/5}}
- Overall (lowest): {{/5}} · Verdict: ship / repair round {{n}} / incomplete / escalate
- Unmet requirements: {{verification/review gaps; scores cannot override them; or none}}
- Contract consistency: {{revision/IDs checked against goal, slices, tests, implementation, and summary; defects or none}}

## Human packet
- Summary: {{consistent with contract revision/IDs}} · Diff stat: {{…}} · Risks/rollback: {{…}} · Open questions: {{…}}
- Verification/review limits: {{actual review mode, current evidence, missing checks, unmet independence; or none}}

## Next / blocked / triage inbox
Use Current state for next action and blockers; keep incoming findings here.
- Triage: {{finding or source, affected slice IDs, disposition}}

## Checkpoints
- {{time}} · {{phase/slice}} · {{outcome or decision + artifact/evidence pointer}}
