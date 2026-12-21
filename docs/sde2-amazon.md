# Tailoring for an SDE II backend role
Generic guidance for a mid-level backend engineer at a large tech company.
No employer-internal information — apply your team's actual processes,
tools, and policies where they differ; they win.

## Where Build & Verify pays off most
- **Design docs / RFCs**: orchestrator drafts options + trade-offs from your
  bullet points; a verifier agent attacks the design (failure modes, scaling
  math, blast radius, rollback); you own the decision. Keep the doc
  spec-anchored: every claim maps to a metric, test, or experiment.
- **Service changes (Java/Python/etc.)**: slices = API contract, handler,
  storage, tests, dashboards/alarms, runbook. Verifier first = contract tests
  + integration tests against fakes; judge checks backward compatibility,
  idempotency, retry/timeout behavior, and error taxonomy.
- **Code reviews (yours and others')**: fresh-context reviewer vs the diff +
  ticket/spec (prompts/04). For your own diffs, run it before requesting
  human review; attach verify evidence so reviewers review judgment, not CI.
- **Oncall / incidents**: agent as investigator — gather logs/metrics/traces,
  timeline, hypotheses ranked with evidence; human commands. Afterwards,
  memory step turns the postmortem into AGENTS.md rules + a regression test
  or alarm. Never let an agent execute prod mitigations unapproved.
- **Operational excellence**: every change packet includes dashboards, alarms,
  canary/rollback plan, and capacity/cost impact. Judge dimension 5
  (docs/observability) is not optional for services.
- **Testing strategy**: unit for logic, contract for APIs, integration for
  storage/queues, load/perf for hot paths, chaos/game-days where supported.
  FAIL_TO_PASS regression test for every bugfix, no exceptions.
- **Metrics that matter for you**: lead time, change failure rate, review
  turnaround, escaped defects, oncall load. Track whether the agent setup
  actually moves them (evals/ golden cases), not just token spend.

## Guardrails at work
- Follow employer policy on AI tools, code/data handling, and approved
  environments. Never paste internal code, customer data, or credentials into
  unapproved tools. This repo contains only generic, public-source material.
- Agents draft; you are accountable for what merges under your name. Read
  every diff you ship as if you wrote it — because, to reviewers, you did.
- Small diffs, clear commit messages, linked tickets, test evidence: the
  habits that make human review fast also make agent output trustworthy.

## Growth loop (SDE II → senior scope)
Use the pipeline to take on wider scope safely: multi-service changes with
explicit contracts, ambiguous problems decomposed into verifiable slices,
design reviews where you present options + evidence. Keep a private log of
decisions and outcomes; the memory-curator step, applied to your own
engineering journal, compounds.
