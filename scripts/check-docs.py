#!/usr/bin/env python3
"""Check that relative Markdown links in this repo point at real files.

External URLs, anchors, and mailto links are skipped (no network in CI).
Exit 1 with a list of broken links; exit 0 when clean.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
broken = []

for md in sorted(ROOT.rglob("*.md")):
    if ".git" in md.parts:
        continue
    for target in LINK.findall(md.read_text(encoding="utf-8")):
        if target.startswith(("#", "mailto:")) or urlparse(target).scheme:
            continue
        path = unquote(target.split("#")[0])
        if path and not (md.parent / path).exists():
            broken.append(f"{md.relative_to(ROOT)}: {target}")

if broken:
    print("Broken relative links:")
    print("\n".join(broken))
    sys.exit(1)
print("All relative Markdown links resolve.")
