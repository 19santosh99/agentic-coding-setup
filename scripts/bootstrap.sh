#!/usr/bin/env bash
# Compatibility entry point: install missing files; never overwrite existing files.
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
DST="${1:?Usage: bootstrap.sh /path/to/project}"
exec python3 "$SRC/scripts/workflow.py" install "$DST" "${@:2}"
