#!/usr/bin/env bash
# Copy the Build & Verify setup into any project. Never overwrites existing files.
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
DST="${1:?Usage: bootstrap.sh /path/to/project}"
mkdir -p "$DST"
COPIED=0
copy() { # src-rel dst-rel
  if [ -e "$DST/$2" ]; then echo "skip (exists): $2"; COPIED=0
  else mkdir -p "$DST/$(dirname "$2")"; cp "$SRC/$1" "$DST/$2"; echo "added: $2"; COPIED=1; fi
}
copy templates/AGENTS.md AGENTS.md; AGENTS_NEW=$COPIED
copy templates/CLAUDE.md CLAUDE.md
copy templates/LEDGER.md LEDGER.md
copy templates/.gitignore .gitignore
for f in "$SRC"/templates/.claude/agents/*.md; do copy "templates/.claude/agents/$(basename "$f")" ".claude/agents/$(basename "$f")"; done
for f in "$SRC"/prompts/*.md; do copy "prompts/$(basename "$f")" "prompts/$(basename "$f")"; done
copy evals/rubric.md evals/rubric.md
copy evals/README.md evals/README.md
copy scripts/verify.sh scripts/verify.sh
copy docs/skills-stacks.md docs/skills-stacks.md
chmod +x "$DST/scripts/verify.sh" 2>/dev/null || true

# Auto-fill AGENTS.md stack/command placeholders when the target stack is
# detectable — ONLY on the copy bootstrap just made, never a pre-existing file.
if [ "$AGENTS_NEW" = "1" ] && command -v python3 >/dev/null; then
  stack="" pkg="" build="" test="" lint="" typecheck="" runlocal="" testsdir=""
  if [ -f "$DST/package.json" ]; then
    stack="Node.js / JavaScript"; pkg="npm"
    [ -f "$DST/yarn.lock" ] && pkg="yarn"
    [ -f "$DST/pnpm-lock.yaml" ] && pkg="pnpm"
    build="$pkg run build"; test="$pkg test"; lint="$pkg run lint"
    typecheck="$pkg run typecheck"; runlocal="$pkg start"; testsdir="tests/"
  elif [ -f "$DST/pyproject.toml" ] || [ -f "$DST/setup.py" ] || [ -f "$DST/requirements.txt" ]; then
    stack="Python"; pkg="pip"
    build="python3 -m compileall ."; lint="ruff check ."; typecheck="mypy ."
    runlocal="python3 -m app"; testsdir="tests/ (or root test_*.py)"
    if grep -qs pytest "$DST/pyproject.toml" "$DST/requirements.txt" 2>/dev/null; then
      test="python3 -m pytest -q"
    else
      test="python3 -m unittest discover -q"
    fi
  elif [ -f "$DST/go.mod" ]; then
    stack="Go"; pkg="go modules"; build="go build ./..."; test="go test ./..."
    lint="go vet ./..."; typecheck="go vet ./..."; runlocal="go run ."; testsdir="*_test.go beside code"
  elif [ -f "$DST/Cargo.toml" ]; then
    stack="Rust"; pkg="cargo"; build="cargo build"; test="cargo test"
    lint="cargo clippy -- -D warnings"; typecheck="cargo check"; runlocal="cargo run"; testsdir="tests/"
  elif [ -f "$DST/pom.xml" ]; then
    stack="Java (Maven)"; pkg="maven"; build="mvn -q -B package"; test="mvn -q -B test"
    lint="mvn -q -B verify"; typecheck="mvn -q -B compile"; runlocal="mvn spring-boot:run"; testsdir="src/test/"
  elif [ -f "$DST/build.gradle" ] || [ -f "$DST/build.gradle.kts" ]; then
    stack="Java/Kotlin (Gradle)"; pkg="gradle"; build="./gradlew build"; test="./gradlew test"
    lint="./gradlew check"; typecheck="./gradlew compileJava"; runlocal="./gradlew bootRun"; testsdir="src/test/"
  fi
  if [ -n "$stack" ]; then
    python3 - "$DST/AGENTS.md" "$stack" "$pkg" "$build" "$test" "$lint" "$typecheck" "$runlocal" "$testsdir" <<'PYEOF'
import pathlib, sys
p = pathlib.Path(sys.argv[1]); t = p.read_text()
stack, pkg, build, test, lint, typecheck, runlocal, testsdir = sys.argv[2:10]
repl = [
    ("Stack: {{language/framework/db}} · Package manager: {{…}}",
     f"Stack: {stack} · Package manager: {pkg}"),
    ("- Build: `{{…}}`", f"- Build: `{build}`"),
    ("- Test (unit): `{{…}}`", f"- Test (unit): `{test}`"),
    ("- Lint/format: `{{…}}` · Typecheck: `{{…}}`",
     f"- Lint/format: `{lint}` · Typecheck: `{typecheck}`"),
    ("- Run locally: `{{…}}`", f"- Run locally: `{runlocal}`"),
    ("- Tests live in {{…}};", f"- Tests live in {testsdir};"),
]
for a, b in repl:
    t = t.replace(a, b)
p.write_text(t)
PYEOF
    echo "auto-filled AGENTS.md stack/commands: $stack (verify before relying)"
  fi
fi

echo
echo "Done. Next: fill remaining AGENTS.md placeholders (or paste prompts/01-bootstrap-new-project.md"
echo "into your agent), then paste prompts/00-master-prompt.md with your first task."
echo
echo "Optional skill stacks (one route per agent; see docs/skills-stacks.md):"
echo "  Matt Pocock: claude plugin install mattpocock-skills@claude-plugins-official"
echo "               codex plugin marketplace add mattpocock/skills"
echo "               npx skills@latest add mattpocock/skills -a <agent>"
echo "  pstack:      Claude Code: /plugin marketplace add cursor/plugins"
echo "                            /plugin install pstack@cursor-plugins"
echo "               grok plugin install pstack --trust   # Grok Build"
echo "               npx skills add backnotprop/pstack     # Codex/Pi/editable"
echo "               Cursor: /add-plugin pstack"
