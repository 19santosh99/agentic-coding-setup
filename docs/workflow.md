# Workflow in detail

Use this process to plan, dispatch, resume, verify, and review a coding task.
Keep project-root `LEDGER.md` as the single task state record. Evidence files
support that record; they do not create another task queue or status file.

## Roles and ownership

| Role | Job | Writes |
|---|---|---|
| Orchestrator | Own the plan, dependency checks, ledger, and human packet | Plan and ledger |
| Explorer | Answer codebase questions and identify affected areas | None |
| Verifier | Define acceptance checks before implementation; run the full gate afterward | Tests |
| Worker | Implement one slice with a minimal diff | Assigned worktree and write scope |
| Reviewer | Review Standards and Spec in fresh context | None |
| Judge | Apply the rubric to current verification and review evidence | None |
| Memory curator | Propose durable instruction changes | Proposals |
| Human | Approve risky plans, review the packet, and authorize merge | Merge |

Use one orchestrator and one ledger writer. Workers return evidence to the
orchestrator. Default to one worker. Use 2–4 only for disjoint writes, within
any stricter project or tool limit. Keep delegation depth at one; workers do
not spawn workers. Role names alone do not establish independence.

## Acceptance contract

Keep one authoritative Acceptance contract section in `LEDGER.md`. Capture the
exact relevant user wording or an accessible task-source reference, with faithful,
testable criteria and stable IDs such as `AC1`. Include scope, non-goals, constraints,
and precise boundary behavior. Record each criterion's provenance as an explicit
request, later user amendment, or clearly labeled assumption. Never label an
inference user-approved. Preserve the source needed by a fresh session.

Later explicit user requirements and higher-priority instructions take precedence.
When the user changes a requirement, append a contract revision with its source,
affected IDs, prior and replacement criteria, and reason. Preserve earlier revisions
and keep IDs stable for the same requirement. Give new requirements new IDs. Record
an agent transcription error or revised assumption as a correction with its basis,
not as a user amendment. An agent summary or changed code is not an amendment.
Apply the latest recorded revision for each ID; earlier wording remains history.

Goal summaries, stop-condition shorthand, checkpoints, and handoff summaries describe
the contract. They cannot redefine it. Keep acceptance semantics in this section;
slice rows reference contract IDs instead of restating criteria. Map tests, evidence,
and Spec findings to the contract revision and IDs. Required project gates still apply.

## Start or resume

1. Read repository instructions, the ledger, and existing outputs before a retry.
   At task start, record the acceptance contract, goal summary, stop condition,
   workspace, branch, and fixed task-start revision. If the workspace is dirty, retain its initial diff and
   relevant untracked snapshot too. Keep this task-start artifact fixed on resume.
2. Inspect the branch, status, tracked diff, relevant untracked files, and
   referenced artifacts. Record pre-existing user changes in the initial
   checkpoint and preserve them.
3. Check outstanding worker or job IDs and their workspaces. Reuse completed
   outputs after checking them. Do not duplicate active work or repeat an action
   whose result exists. If worker state is unknown, block overlapping work until
   its ownership is resolved.
4. After reconciling live artifacts and workers, compare the saved goal and summaries
   with the contract and its authoritative source. Correct a contradictory generated
   summary from that contract. Do not ask the user to choose between their original
   request and the agent's paraphrase. Never infer a new requirement from an operator
   changed in code. For example, "at most 10" includes 10 even if a summary says
   "below the limit" or the implementation now uses `< 10`.
5. If task-related code violates an unchanged, unambiguous contract, snapshot the
   drift and repair it within the already-authorized scope. Preserve unrelated user
   edits and respect active owners. Rerun affected checks and obtain re-review;
   never weaken frozen tests to match the regression. Ask only for a genuine unresolved
   requirement conflict, a later explicit user change needing reconciliation, missing
   authoritative input that materially changes behavior, or an existing authorization
   boundary. Summary drift alone does not require approval.
6. Compare current contents with the verification and review artifact identities.
   Mark affected evidence stale after edits, integration, or changed prerequisites.
   Recheck affected dependents before using their results. Unchanged, identifiable
   evidence can remain valid.
7. Reconcile slice states and dependencies. Update Current state in place with
   the phase, next action, blocker, workspace, and outstanding workers. Append a
   short checkpoint for a completed slice, failed gate, blocker, integration,
   review disposition, or handoff. Record outcomes, not every action.

## Plan and dispatch slices

Give each slice a stable unique ID, owner and workspace, write scope, dependency
IDs, contract criterion IDs, status, and output evidence. Use `none` for no
dependencies. Never reuse an ID for different work.

Before dispatch, check the whole dependency graph for duplicate IDs, unknown
IDs, cycles including self-dependencies, and unknown contract IDs. Correct invalid
plans before starting workers. Repeat this check when dependencies change.

A slice is ready only when every prerequisite is `done` and its current output
and acceptance evidence have been checked. Inspect the artifact or revision and
recorded check result. A worker saying "complete" is not enough.

| Status | Meaning |
|---|---|
| `pending` | Not started; dispatch only when prerequisites and ownership permit |
| `doing` | Assigned to an identified active worker |
| `done` | Output exists and current acceptance evidence has been checked |
| `failed` | Attempt or acceptance check failed; retain the failure evidence |
| `blocked` | A prerequisite, permission, resource, or unresolved owner prevents work |

Failed or blocked prerequisites block their dependents transitively. Unrelated
ready slices can continue. Recompute readiness after repairing a prerequisite.
Missing evidence and blocked checks never count as success.

Dispatch within the worker limit and with disjoint write ownership. Give each
worker its slice ID, contract revision/IDs and source access, allowed files,
workspace and branch, check commands, and actual prerequisite artifact/revision
references. Make those outputs available
in its workspace first, including relevant uncommitted snapshots. A branch name
or prose summary alone does not identify the output.

Use separate worktrees for parallel workers. Worktrees do not isolate ports,
databases, caches, or external resources. Assign separate resources or run
conflicting work sequentially. Integrate slices before the full gate; integration
creates a new artifact to verify and review.

## Evidence and current artifacts

Record each check's contract revision/IDs or project gate, command or inspection
method, result, output pointer, and artifact identity. For a clean checkout, use
its commit revision. For uncommitted
work, also retain a saved tracked diff and a snapshot or content manifest of
relevant untracked files. Identify snapshots by immutable reference or content
digest. A moving branch name, timestamp, or unchanged HEAD with a dirty worktree
is insufficient. Do not capture secrets in evidence.

Use `pass` only for a successful check on the identified current artifact. Use
`fail` for an observed failure, `pending` for an unfinished check, `not-run` for an
unattempted check, `blocked` for a known obstacle, `unavailable` for a missing tool
or reviewer, `missing` for absent evidence, and `stale` for invalidated evidence.
Record why each gap exists. None counts as pass. Missing required iOS or other
platform/tool checks remain unmet. Explain inapplicable checks
without reporting them as executed or passing.

After fixes, rerun affected checks and obtain re-review. Before a pass or ship
verdict, confirm all required evidence still covers the current artifact. Do not
combine green results from incompatible revisions.

## Gates

- G0 Intake. Record the acceptance contract and a consistent, verifiable stop condition.
- G1 Plan approval. For multi-module or risky work, present files, interfaces,
  ownership, and rollback for human approval. Honor approval already given.
- G2 Verifier red. Define checks before implementation. For behavior changes,
  show the acceptance test fail and record assertion versus import failure.
  Map checks to contract IDs and record the existing baseline separately. Workers
  may not weaken frozen tests. The verifier corrects demonstrably wrong tests against
  the authoritative contract, never against a regression or summary drift.
- G3 Implement. Dispatch ready slices using the rules above. Check outputs before
  marking them done or passing them to downstream workers.
- G4 Deterministic verify. A non-author runs the full project gate against the
  integrated artifact from a clean test state. Record local and configured CI
  results separately. Pending CI stays pending; zero checks is not a pass.
- G5 Code review. A separate reviewer compares the fixed task-start artifact
  with the current artifact, including dirty snapshots. Distinguish pre-existing
  user edits from task changes. Keep Standards and Spec findings separate.
  Compare the goal, contract, slice references, tests, implementation, and summary
  for consistent meaning. A contradictory summary is a defect to correct.
  Rank findings Blocker/Major/Minor with file:line and a concrete failure scenario.
  Support findings with a run or direct code reading. Re-review fixes.
- G6 Judge. Use `evals/rubric.md`. Ship requires every score ≥4/5, no open
  Blocker/Major, and current passes for required verification and independent
  review. Missing or stale evidence leaves the result incomplete regardless of
  scores. Confirm contract consistency across the same artifacts as G5. Allow at
  most two repair rounds, then escalate with remaining evidence.
- G7 Human handoff. Present summary, plan versus actual, diff stat, artifact
  identities, verification, review disposition and mode, scores, risks, rollback,
  and unmet contract IDs or gates. Check the packet against the contract; a summary
  cannot introduce a new requirement. Wait for authorization before merging or shipping.
- G8 Memory proposal. Propose a durable rule with its motivating failure and
  review date. The human approves instruction changes.

## Review modes and fallbacks

Independent review requires an actual separate reviewer who did not author the
change. A fresh agent using the same model is independent same-model review.
Call review cross-model only when a separate reviewer actually used a different
model. Record reviewer identity and actual model when known; do not infer them
from a requested tool or role.

If no separate reviewer is available, perform sequential self-review and label
it `self-review`. A fresh read or renamed role does not make it independent.
Leave independent review unmet and state the limit in the human packet. Apply
the same distinction to verification by the author. Useful self-checks can
proceed, but they do not fulfill a required non-author check.

Optional skills can fall back to the same phase's documented procedure. For code
review, use `prompts/04-code-review.md`. Record the fallback and retain the criteria.
Missing tools, unavailable model families, or denied actions never justify
invented checks, fabricated reviews, or bypassed permission boundaries. "No
findings" is valid only for a review that ran; list its scope and limitations.

## Small tasks and enforcement

For an obvious low-risk change, use a short plan and one slice. Match checks to
the change. Documentation can use link checks, a bootstrap exercise, and direct
diff review without contrived string-matching tests. Record absent red evidence
honestly. Scale the paperwork while keeping verification and review claims exact.

These instructions guide agents; they do not implement a scheduler or enforce
permissions. Tests, CI, hooks, sandboxes, and branch protection enforce only what
they are configured to check. Do not claim a prose rule is a runtime guarantee.
