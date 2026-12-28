# Task state and evidence in the coding workflow

Reviewed 2026-12-28. This note covers general workflow practices and the changes
to this repository's prompts and templates.

## Existing gaps

The workflow already separates planning, implementation, verification, review,
and scoring. Its ledger records slice status and evidence, but does not identify
the owner, prerequisite slices, or the exact work that the evidence covers.
The master prompt also suggests simulating roles sequentially when separate
agents are unavailable. That wording can overstate the independence of a review.

## Public sources

- [Anthropic's context-engineering guidance](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  describes persistent notes that retain progress and dependencies across long
  sessions. A compact task record fits the existing ledger.
- [Python's graphlib documentation](https://docs.python.org/3/library/graphlib.html)
  describes dependency ordering, cycle detection, and releasing work after its
  predecessors finish. These are general scheduling concepts. This change adds
  instructions for agents; it does not implement a scheduler or use graphlib.
- Project instructions must distinguish self-review from independent review and
  report actual capabilities. The ledger now records those distinctions explicitly.

## Decisions

| Practice | Change | Limit |
| --- | --- | --- |
| Dependency-aware work | Give slices stable IDs, owners, prerequisites, and checked output references | Scheduling remains an agent responsibility |
| Resumable state | Keep current status and outcome checkpoints in the existing ledger | A saved status alone does not prove the workspace is unchanged |
| Evidence tied to the work | Record the revision or artifact, including uncommitted changes, that each check covers | Changed inputs require the affected checks and reviews again |
| Honest review reporting | Name the actual review mode and leave missing independent review visible | Another pass by the author does not become independent review |
| Small context footprint | Put detailed rules in the existing workflow document and ship it through bootstrap | No new service, runtime, model selection, or activation mechanism |

## Validation boundary

The local checks on 2026-12-28 passed for shell syntax, context budgets, diff
whitespace, fresh-project bootstrap, and preservation of every generated file
after user edits and a second bootstrap run. First-party Markdown links passed
in a source snapshot that excluded the local installed skill pack.

The full working-tree link check still reports four pre-existing broken links
in the installed pstack documentation under `.agents/`. These refer to optional
automation documentation and are separate from the workflow changes.

Shell syntax, context-budget checks, document links, and fresh-project bootstrap
checks can validate this package change. Repeating bootstrap after editing a
generated file checks preservation of user content. A separate reviewer can
check the process for contradictions and incomplete handoffs.

These checks do not establish that every coding agent follows the instructions,
that a real interrupted run resumes correctly, or that the workflow improves
delivery speed. Those claims require task-level execution evidence on each
supported agent surface. The onboarding redesign remains a separate effort.
