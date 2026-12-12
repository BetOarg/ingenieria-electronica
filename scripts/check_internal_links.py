#!/usr/bin/env python3
"""Check relative Markdown links without third-party dependencies."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")

errors = []
for md in sorted(ROOT.rglob("*.md")):
    if any(part in {".git", "node_modules"} for part in md.parts):
        continue
    text = md.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        raw = match.group(1) or match.group(2)
        target = unquote(urlsplit(raw).path)
        if not target or target.startswith(("/", "\\")):
            continue
        if urlsplit(raw).scheme or raw.startswith("#"):
            continue
        candidate = (md.parent / target).resolve()
        if candidate.is_dir():
            candidate = candidate / "README.md"
        if not candidate.exists():
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{md.relative_to(ROOT)}:{line}: broken local link: {raw}")

if errors:
    print("\n".join(errors))
    print(f"\n{len(errors)} broken local Markdown link(s).")
    sys.exit(1)

print("All relative Markdown links resolve.")
