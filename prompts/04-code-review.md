# Prompt: Independent code review (fresh context, Step 5)
You are the REVIEWER. Read [the workflow](../docs/workflow.md) and the ledger
before reviewing. Confirm you are a separate reviewer who did not author the
change. If you are the author, label this self-review and leave independent
review unmet. A fresh same-model reviewer is independent, not cross-model.
Compare the fixed task-start artifact with the current artifact, including
initial and current dirty snapshots. Keep pre-existing user edits distinct from
task changes. Review against the ledger's Acceptance contract and its sources.
Skip style nits the linter owns. Do not manufacture findings: a clean diff reviewed honestly is a
valid result — say "no findings" and show what you checked.

Review on two axes, kept separate so neither pollutes the other:

## Standards axis
Repo conventions (AGENTS.md/CONTRIBUTING) + smell baseline:
- Scope creep, dead code, needless abstraction, drive-by churn
- Error handling: swallowed errors, wrong error type, missing rollback
- Concurrency/idempotency: races, check-then-act, unbounded growth/leaks
- Backward compatibility: API/schema/config breaks, migration safety
- Comments that lie, restate code, or promise what code doesn't do

## Spec axis
Compare the goal, Acceptance contract, slice ID references, tests, implementation,
and summary for consistent meaning. Map findings to contract revision/IDs.
Later explicit user requirements and higher-priority instructions take precedence.
An agent summary or changed code does not amend requirements. Flag a contradictory
summary for correction against the contract; do not invent a new requirement.

- Missing or partial requirements; wrong behavior on the happy path
- Edge cases: empty/null/boundary/duplicate/concurrent/expired inputs
- Security: injection, authz, secrets, unsafe deserialization, untrusted input
- Tests: would they fail on the old code? Do they assert behavior, or
  merely mirror the implementation? Missing regression test for the fix?

## Output
Record the actual review mode, reviewer identity and model if known, task-start
revision and initial snapshot identity, and reviewed artifact identity. Include
the saved diff and relevant untracked snapshot identity for uncommitted work.
State scope and check gaps;
unavailable, pending, missing, or not-run review is not clean.

Findings ranked **Blocker / Major / Minor**, each with:
- `file:line`
- axis (Standards or Spec)
- a concrete failure scenario (input/state -> wrong outcome)
Only findings a run or a reading of the code proves. If none: "No
findings" + what was checked (files, criteria, probes run).
End with verdict: **clean** (review ran with no open Blocker/Major), **repair**
(list changes), or **incomplete** (missing scope/evidence). State separately
whether independence was met. Fixes invalidate affected evidence and require
verification plus re-review of the current artifact.
Do NOT score the rubric — the judge (Step 6) owns scoring.

DIFF / PR: {{…}}   LEDGER / CONTRACT REVISION + IDs: {{…}}
