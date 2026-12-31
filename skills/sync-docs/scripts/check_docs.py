#!/usr/bin/env python3
"""Check the Markdown links of a project: missing files, missing anchors and docs pages left out of the index.

    check_docs.py [PROJECT]

Checks README.md, AGENTS.md, CLAUDE.md and docs/**/*.md. Prints one line per problem and exits 1 if there is any.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"\[(?:[^\]\[]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?[^)]*\)")
CODE = re.compile(r"^(```|~~~).*?^\1\s*$|`[^`\n]*`", re.MULTILINE | re.DOTALL)
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$", re.MULTILINE)
FENCE = re.compile(r"^(```|~~~).*?^\1\s*$", re.MULTILINE | re.DOTALL)


def anchors(page: Path) -> set[str]:
    """The heading anchors of a page, as GitHub builds them."""
    found: set[str] = set()
    for title in HEADING.findall(FENCE.sub("", page.read_text(encoding="utf-8"))):
        text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title).replace("`", "")
        slug = re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")
        candidate, number = slug, 0
        while candidate in found:
            number += 1
            candidate = f"{slug}-{number}"
        found.add(candidate)
    return found


def main() -> None:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    docs = root / "docs"
    pages = [p for p in (root / n for n in ("README.md", "AGENTS.md", "CLAUDE.md")) if p.is_file()] + sorted(docs.rglob("*.md"))
    if not pages:
        sys.exit(f"No README.md, AGENTS.md, CLAUDE.md or docs/ in {root}.")

    problems: list[str] = []
    indexed: set[Path] = set()
    index = docs / "README.md"
    for page in pages:
        for target in LINK.findall(CODE.sub("", page.read_text(encoding="utf-8"))):
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.IGNORECASE):
                continue  # http:, mailto: and other addresses are not checked
            path, _, anchor = unquote(target).partition("#")
            linked = (page.parent / path).resolve() if path else page
            where = page.relative_to(root)
            if not linked.exists():
                problems.append(f"{where}: no file for link {target}")
            elif anchor and linked.suffix == ".md" and anchor not in anchors(linked):
                problems.append(f"{where}: no heading for link {target}")
            if page == index:
                indexed.add(linked)

    if index.is_file():
        missing = [p for p in sorted(docs.rglob("*.md")) if p != index and p.resolve() not in indexed]
        problems += [f"{p.relative_to(root)}: not listed in docs/README.md" for p in missing]
    elif docs.is_dir():
        problems.append("docs/README.md: no index")

    print("\n".join(problems) if problems else f"{len(pages)} pages, no problems.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
