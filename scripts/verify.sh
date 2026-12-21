#!/usr/bin/env bash
# Language-agnostic verify gate: detects stack, runs build/test/lint/typecheck
# that exist. Fails if any run check fails — and FAILS if zero checks ran,
# because a vacuous PASS is false evidence (live loop test, 2026-12-21).
# Customize per project in AGENTS.md. Run from the project root.
set -uo pipefail
fail=0
checks=0
run() { checks=$((checks+1)); echo "==> $*"; "$@" || fail=1; }
has_npm_script() {
  python3 -c 'import json,sys; sys.exit(0 if sys.argv[1] in json.load(open("package.json")).get("scripts",{}) else 1)' "$1" 2>/dev/null
}

if [ -f package.json ] && command -v npm >/dev/null; then
  for s in build test lint typecheck; do
    if has_npm_script "$s"; then run npm run "$s"; fi
  done
fi

# Python: pyproject/setup/requirements, or tests at root (test_*.py) or tests/
if [ -f pyproject.toml ] || [ -f setup.py ] || [ -f requirements.txt ] \
   || ls test_*.py >/dev/null 2>&1 || ls tests/test_*.py >/dev/null 2>&1; then
  if command -v python3 >/dev/null; then
    if python3 -m pytest --version >/dev/null 2>&1; then
      run python3 -m pytest -q
    elif ls test_*.py >/dev/null 2>&1 || ls tests/test_*.py >/dev/null 2>&1; then
      # No pytest: stdlib unittest discovery finds root and tests/ test_*.py
      run python3 -m unittest discover -q
    else
      echo "==> python project detected but no tests found (test_*.py / tests/)"
    fi
  fi
  command -v ruff >/dev/null && run ruff check .
fi

if [ -f go.mod ]; then run go build ./...; run go vet ./...; run go test ./...; fi
if [ -f Cargo.toml ]; then run cargo build; run cargo test; run cargo clippy -- -D warnings; fi
if [ -f pom.xml ]; then run mvn -q -B verify; fi
if [ -f build.gradle ] || [ -f build.gradle.kts ]; then
  if [ -x ./gradlew ]; then run ./gradlew build; else run gradle build; fi
fi
if [ -f Makefile ] && grep -q '^verify:' Makefile; then run make verify; fi

if [ "$checks" -eq 0 ]; then
  echo "==> verify gate: FAIL — zero checks ran. No stack/tests detected;"
  echo "    a PASS here would be false evidence. Add tests or customize"
  echo "    scripts/verify.sh / the AGENTS.md verify gate for this project."
  exit 1
fi
echo "==> verify gate: $([ $fail -eq 0 ] && echo PASS || echo FAIL) ($checks check(s) ran)"
exit $fail
