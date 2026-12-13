#!/usr/bin/env python3
"""Check local Markdown links and fenced code blocks in the repository."""
from pathlib import Path
from urllib.parse import unquote
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]]+\]\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")
FENCE = re.compile(r"^\s*```")

errors = []
files = list(ROOT.rglob("*.md"))
for file in files:
    text = file.read_text(encoding="utf-8-sig")
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in LINK.finditer(line):
            url = match.group(1).strip("<>")
            if url.startswith(("#", "mailto:", "data:", "//")) or "://" in url:
                continue
            path = unquote(url.split("#", 1)[0].split("?", 1)[0])
            if not path:
                continue
            if not (file.parent / path).exists():
                errors.append(f"{file.relative_to(ROOT)}:{number}: broken link: {url}")
    if in_fence:
        errors.append(f"{file.relative_to(ROOT)}: unclosed code fence")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"OK: checked {len(files)} Markdown files for local links and code fences.")
