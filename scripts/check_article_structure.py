"""Audit visible article structure against the supplied editorial layout.

Legacy articles are reported, never silently counted as migrated. The check is
heuristic; a human must still evaluate source support, prose, and image utility.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]
MAIN_ENDINGS = ["What's Next?", "Related Articles", "Sources and References", "About the Author"]


def check(path: pathlib.Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    issues: list[str] = []
    lines = text.splitlines()
    h1 = [line[2:].strip() for line in lines if line.startswith("# ")]
    if len(h1) != 1 or not 8 <= len(h1[0].split()) <= 16:
        issues.append("one H1 with 8–16 words")
    if not re.search(r"^\*[^*]+\*$", text, re.M):
        issues.append("subheadline")
    if not re.search(r"\*\*By .+ · Published .+\*\*", text):
        issues.append("truthful byline and publication date")
    headings = re.findall(r"^## (.+)$", text, re.M)
    if len(headings) != 9 or headings[-4:] != MAIN_ENDINGS:
        issues.append("five subject sections and four closing sections in order")
    visuals = re.findall(r"^!\[([^]]+)\]\(([^)]+)\)$", text, re.M)
    if len(visuals) != 3 or any(not alt.strip() for alt, _ in visuals):
        issues.append("three meaningful visuals with alt text")
    if len(re.findall(r"^\*Figure [1-3]\. .*Credit: .*Provenance: .*\*$", text, re.M)) != 3:
        issues.append("three captions with credit and provenance")
    if len(headings) == 9:
        chunks = re.split(r"^## .+$", text, flags=re.M)
        if len(chunks) == 10:
            intro = chunks[0].split("**By ", 1)[-1]
            # Count prose blocks after the featured caption.
            intro = re.split(r"^\*Figure 1\.", intro, flags=re.M)[-1]
            intro = intro.split("\n\n", 1)[-1]
            paragraphs = [p for p in intro.split("\n\n") if p.strip() and not p.lstrip().startswith(('*', '!', '>'))]
            if len(paragraphs) != 3:
                issues.append("three unheaded introduction paragraphs")
            for number, body in enumerate(chunks[1:6], 1):
                prose = [p for p in body.split("\n\n") if p.strip() and not p.lstrip().startswith(('!', '*', '-', '|', '```', '>'))]
                if not 3 <= len(prose) <= 5:
                    issues.append(f"section {number}: three to five prose paragraphs")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="*", help="Paths to enforce; omit to report the legacy inventory")
    args = parser.parse_args()
    paths = [ROOT / p for p in args.paths] if args.paths else sorted((ROOT / "articles").glob("*.md"))
    failed = 0
    for path in paths:
        issues = check(path)
        if issues:
            failed += 1
            print(f"{path.relative_to(ROOT)}: " + "; ".join(issues))
    print(f"Checked {len(paths)} page(s); {failed} need structural revision.")
    return 1 if args.paths and failed else 0


if __name__ == "__main__":
    sys.exit(main())
