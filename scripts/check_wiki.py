"""Check local wiki links, article dates, references, and article lengths."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ARTICLE_PATHS = set((ROOT / "articles").glob("*.md"))
ARTICLE_PATHS.update({ROOT / "careers/roles.md", ROOT / "docs/first-project.md", ROOT / "tools/git.md", ROOT / "tools/python.md"})
CONTENT_DIRS = {"ai", "it", "security", "infrastructure", "science", "careers", "docs"}
CONTENT_PATHS = {file for folder in CONTENT_DIRS for file in (ROOT / folder).glob("*.md")}
ARTICLE_PATHS.update(CONTENT_PATHS)
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def main() -> int:
    errors: list[str] = []
    for file in sorted(ROOT.rglob("*.md")):
        if ".git" in file.parts:
            continue
        body = file.read_text(encoding="utf-8")
        relative = file.relative_to(ROOT)
        if relative.parts[0] == "templates":
            continue  # template image paths are placeholders, not published links
        for target in LINK.findall(body):
            target = target.split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            destination = (file.parent / unquote(target)).resolve()
            if not destination.exists():
                errors.append(f"{relative}: broken link {target}")
        if file in ARTICLE_PATHS:
            new_layout = "## Sources and References" in body
            if not new_layout and not re.search(r"\*\*Last updated:\*\* \d{4}-\d{2}-\d{2} \d{2}:\d{2} UTC", body):
                errors.append(f"{relative}: missing UTC update timestamp")
            if not new_layout and "## References" not in body and "## Support and APA references" not in body:
                errors.append(f"{relative}: missing references section")
            if new_layout and not re.search(r"\*\*By .+ · Published .+\*\*", body):
                errors.append(f"{relative}: missing byline and publication timestamp")
            words = len(body.split())
            minimum = 900 if file.parent == ROOT / "articles" else (700 if file.parent == ROOT / "tools" else 800)
            if words < minimum:
                errors.append(f"{relative}: {words} words; minimum {minimum}")
            if len(re.findall(r"^## ", body, re.MULTILINE)) < 3:
                errors.append(f"{relative}: needs at least three sections")
            print(f"{relative}: {words} words")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Checked {len(ARTICLE_PATHS)} article and tool pages; {len(errors)} structural errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
