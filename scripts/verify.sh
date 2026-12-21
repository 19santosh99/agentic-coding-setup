#!/usr/bin/env bash
# Language-agnostic verify gate: detects stack, runs build/test/lint/typecheck
# that exist. Fails if any run check fails. Customize per project in AGENTS.md.
set -uo pipefail
fail=0
run() { echo "==> $*"; "$@" || fail=1; }
if [ -f package.json ]; then
  command -v npm >/dev/null && { npm run --if-present build; npm test --if-present; npm run --if-present lint; npm run --if-present typecheck; } || fail=1
fi
if [ -f pyproject.toml ] || [ -f setup.py ] || ls tests/test_*.py >/dev/null 2>&1; then
  command -v python3 >/dev/null && run python3 -m pytest -q
  command -v ruff >/dev/null && run ruff check .
fi
if [ -f go.mod ]; then run go build ./...; run go vet ./...; run go test ./...; fi
if [ -f Cargo.toml ]; then run cargo build; run cargo test; run cargo clippy -- -D warnings; fi
if [ -f pom.xml ]; then run mvn -q -B verify; fi
if [ -f build.gradle ] || [ -f build.gradle.kts ]; then run ./gradlew build; fi
if [ -f Makefile ] && grep -q '^verify:' Makefile; then run make verify; fi
echo "==> verify gate: $([ $fail -eq 0 ] && echo PASS || echo FAIL)"
exit $fail
