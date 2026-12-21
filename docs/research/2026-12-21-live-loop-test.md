# Live loop test — 2026-12-21

First live end-to-end run of the Build & Verify loop (not illustrative):
fresh scratch project bootstrapped with this setup, task = thread-safe
sliding-window rate limiter (100 req/min per API key, retry-after),
orchestrator following `prompts/00-master-prompt.md`, fresh-context
children as worker, reviewer, and judge. ~6 minutes wall, 1 repair round.

## Evidence
- **Verifier first:** 6 tests committed red before implementation
  (import-error red: `ModuleNotFoundError`, FAILED errors=1).
- **Worker:** 42-line stdlib implementation, tests untouched, 6/6 green
  first try.
- **Independent verification:** 6/6 re-run green — but `verify.sh`
  reported PASS while running **zero checks** (missed root-level
  `test_*.py`, assumed pytest). Vacuous pass = false evidence.
- **Code review (Step 5, fresh context): REPAIR.** Major: unbounded
  memory growth — keys never evicted; probe retained 50,000 distinct
  keys one hour past expiry, so the rate limiter itself becomes the
  DoS vector with attacker-supplied keys. Minors: float/NaN limit and
  window handling, falsy-only key validation. Spec axis otherwise
  passed, including exactly-100 under a 1,000-thread probe.
- **Repair:** eviction regression test red first, opportunistic sweep,
  7/7 green; probe 5,000 keys -> 1 after expiry.
- **Judge: SHIP, overall 4/5** (Correctness 5, Test quality 4,
  Simplicity 5, Safety 4, Docs 4). No hard fails.

Defects by catcher: tests 0, **review 1 Major + 2 Minor**, judge 0 new.
Core claim held live: maker/checker separation caught what green tests
missed.

## Friction -> fixes applied same day
1. `verify.sh` vacuous PASS -> root `test_*.py` + `tests/` detection,
   unittest fallback when pytest absent, explicit FAIL if zero checks ran.
2. Bootstrap omitted Claude Code pstack route -> printed.
3. `04-code-review.md` weaker than master prompt (no Standards/Spec,
   rubric ending duplicating judge) -> restructured, scoring removed.
4. AGENTS.md placeholder burden -> bootstrap auto-fills stack/test
   commands when detectable, only on its own fresh copy.
5. Grill routing tension (user-invoked skill) -> inline grill fallback
   in master prompt; red phase prefers stub assertions, state which.
6. No ledger template / no .gitignore (pycache committed) ->
   `templates/LEDGER.md` + `templates/.gitignore`, copied by bootstrap.
