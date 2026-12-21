#!/usr/bin/env bash
# Copy the Build & Verify setup into any project. Never overwrites existing files.
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
DST="${1:?Usage: bootstrap.sh /path/to/project}"
mkdir -p "$DST"
copy() { # src-rel dst-rel
  if [ -e "$DST/$2" ]; then echo "skip (exists): $2";
  else mkdir -p "$DST/$(dirname "$2")"; cp "$SRC/$1" "$DST/$2"; echo "added: $2"; fi
}
copy templates/AGENTS.md AGENTS.md
copy templates/CLAUDE.md CLAUDE.md
for f in "$SRC"/templates/.claude/agents/*.md; do copy "templates/.claude/agents/$(basename "$f")" ".claude/agents/$(basename "$f")"; done
for f in "$SRC"/prompts/*.md; do copy "prompts/$(basename "$f")" "prompts/$(basename "$f")"; done
copy evals/rubric.md evals/rubric.md
copy evals/README.md evals/README.md
copy scripts/verify.sh scripts/verify.sh
copy docs/skills-stacks.md docs/skills-stacks.md
chmod +x "$DST/scripts/verify.sh" 2>/dev/null || true
echo
echo "Done. Next: fill in AGENTS.md placeholders (or paste prompts/01-bootstrap-new-project.md"
echo "into your agent), then paste prompts/00-master-prompt.md with your first task."
echo
echo "Optional skill stacks (one route per agent; see docs/skills-stacks.md):"
echo "  Matt Pocock: claude plugin install mattpocock-skills@claude-plugins-official"
echo "               codex plugin marketplace add mattpocock/skills"
echo "               npx skills@latest add mattpocock/skills -a <agent>"
echo "  pstack:      grok plugin install pstack --trust   # Grok Build"
echo "               npx skills add backnotprop/pstack     # Codex/Pi/editable"
echo "               Cursor: /add-plugin pstack"
