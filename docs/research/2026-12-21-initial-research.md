# Initial research — 2026-12-21

## Inspiration
Instagram reel "How to code in 2027" by @techie007.dev
(https://www.instagram.com/reel/DhNHE-VBF8W/), summarized in our own words:
stop prompting step-by-step; run a 6-step Build & Verify loop — an
orchestrator splits the ask, workers build in parallel, a separate verifier
(built first) runs end-to-end checks, evals plus a judge score the result,
the human reviews only verified output, and a memory agent writes durable
rules into CLAUDE.md. Verdict after checking primary sources: directionally
right, with three corrections baked into this setup:
1. Verifier-first means deterministic tests first; an LLM judge is a
   secondary, calibrated signal, not the gate.
2. Memory should propose a reviewed diff, not write rules unreviewed.
3. Parallelism only for independent slices; multi-agent runs cost roughly
   an order of magnitude more tokens and most coding work is coupled.

## Primary-source findings (checked 2026-12-21)
- Anthropic Claude Code best practices: prompts/CLAUDE.md are advisory;
  hooks, deny rules, sandbox, tests/CI are enforced. Give the agent a
  pass/fail check with evidence or you become the test suite. Fresh-context
  reviewers over-find — scope review to the spec, skip style.
  https://code.claude.com/docs/en/best-practices
- Claude Code subagents: own context/tools/permissions, project agents in
  `.claude/agents/` checked into git; read-only reviewer = restricted tools.
  https://code.claude.com/docs/en/sub-agents
- Claude Code memory: CLAUDE.md short (<~200 lines), only what code can't
  tell the agent; `@AGENTS.md` import shares one source of truth (Claude
  Code otherwise may skip AGENTS.md when CLAUDE.md exists).
  https://code.claude.com/docs/en/memory
- Claude Code worktrees: `claude --worktree <name>`, `.worktreeinclude`
  for gitignored files, subagent `isolation: worktree`.
  https://code.claude.com/docs/en/worktrees.md
- Anthropic, Building Effective Agents (2024-12-19): orchestrator-workers
  for unpredictable subtasks (multi-file coding named); evaluator-optimizer
  only with clear criteria. Simplest pattern that works first.
- Anthropic multi-agent research system (2025-06): parallel subagents beat
  single-agent on research evals at ~15x chat tokens; delegation briefs need
  objective, output format, tool guidance, boundaries; start evals ~20 cases,
  grade end-state not trajectory.
- OpenAI Codex config: instructions (AGENTS.md) vs settings (config.toml);
  sandbox_mode and approval_policy are separate controls; project config
  trusted-projects only. https://developers.openai.com/codex/local-config
- Codex subagents: spawn only when asked (cost), built-ins default/worker/
  explorer, custom TOML agents in `.codex/agents/`, caps max_threads/
  max_depth; start read-heavy. https://developers.openai.com/codex/subagents
- AGENTS.md: open cross-tool standard (Codex, Cursor, Copilot, Gemini CLI,
  etc.), closest file wins. https://agents.md/
- SWE-bench harness invariant: resolved only if FAIL_TO_PASS and
  PASS_TO_PASS both pass, graded fresh with test files reset — template for
  our verifier. https://www.swebench.com/SWE-bench/api/harness/
- LLM-as-judge: position/verbosity/self-preference biases (Zheng et al.
  2023; Wang et al. 2023); single judge is noisy — rubric + reference,
  multiple judges, human audit sample.
- Spec-driven development consensus: constitution (AGENTS.md) -> specify ->
  plan -> tasks -> implement, human gates, spec-anchored (criteria map to
  runnable checks), explicit non-goals, holdout scenarios.
- MCP: tool descriptions/results are untrusted input; pin/vet servers,
  read-only scopes, approval on destructive actions; each server costs context.
- Git worktrees isolate files/HEAD, not ports/DBs/caches/.env/deps.
  https://git-scm.com/docs/git-worktree

## Implications adopted in this repo
Roles with least privilege; gates G0-G7 (docs/workflow.md); deterministic
verify gate + rubric judge with hard fails (evals/rubric.md); memory as
proposed diffs with dates/expiry; sandbox/approval defaults
(templates/codex-config.md); golden eval cases as regression test for the
setup itself. Vendor defaults drift fast — daily research re-checks them.
