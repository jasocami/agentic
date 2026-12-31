#!/usr/bin/env python3
"""Copy a skill's template files into a project and insert its blocks into shared files.

    kit.py ASSETS DEST [--set NAME=VALUE ...]

ASSETS/files/ is copied to DEST. A file that already exists is kept, unless it is still a starter page.
ASSETS/blocks/<path>@<marker> is inserted into DEST/<path>, above the line that holds [marker].
__NAME__ is replaced by its value in paths and text. Running twice changes nothing.
"""

import argparse
import re
import sys
from pathlib import Path

STARTER = "<!-- starter -->"
LEFTOVER = re.compile(r"__[A-Z][A-Z0-9_]*__")


def render(text: str, values: dict[str, str]) -> str:
    for name, value in values.items():
        text = text.replace(f"__{name}__", value)
    missing = sorted(set(LEFTOVER.findall(text)))
    if missing:
        sys.exit(f"No value for {', '.join(missing)}. Pass it with --set.")
    return text


def plan_files(root: Path, dest: Path, values: dict[str, str]) -> list[tuple[Path, bytes, int]]:
    writes = []
    for source in sorted(p for p in root.rglob("*") if p.is_file()):
        target = dest / render(str(source.relative_to(root)), values)
        if target.exists() and STARTER not in target.read_text(errors="ignore"):
            print(f"kept     {target}")
            continue
        data = source.read_bytes()
        try:
            data = render(data.decode(), values).encode()
        except UnicodeDecodeError:
            pass
        writes.append((target, data, source.stat().st_mode & 0o777))
    return writes


def insert_block(target: Path, marker: str, block: str) -> bool:
    """Insert block above the marker line, indented like it. Return False if it can't be placed."""
    lines = target.read_text().splitlines(keepends=True)
    found = [i for i, line in enumerate(lines) if f"[{marker}]" in line]
    if not found:
        return False
    indent = lines[found[0]][: len(lines[found[0]]) - len(lines[found[0]].lstrip())]
    wanted = [indent + line if line.strip() else "" for line in block.splitlines()]
    text = "".join(lines)
    if "".join(f"{line.rstrip()}\n" for line in wanted).rstrip("\n") + "\n" in text:
        print(f"present  {target} [{marker}]")
        return True
    lines[found[0] : found[0]] = [f"{line.rstrip()}\n" for line in wanted]
    target.write_text("".join(lines))
    print(f"inserted {target} [{marker}]")
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("assets", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("--set", action="append", default=[], metavar="NAME=VALUE")
    args = parser.parse_args()
    values = dict(item.split("=", 1) for item in args.set)

    files, blocks = args.assets / "files", args.assets / "blocks"
    # Render everything before writing, so a missing value leaves the project untouched.
    writes = plan_files(files, args.dest, values) if files.is_dir() else []
    inserts = []
    if blocks.is_dir():
        for source in sorted(p for p in blocks.rglob("*@*") if p.is_file()):
            relative, marker = str(source.relative_to(blocks)).rsplit("@", 1)
            inserts.append((args.dest / render(relative, values), marker, render(source.read_text(), values)))

    for target, data, mode in writes:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(mode)
        print(f"wrote    {target}")

    failed = [f"{t} [{m}]" for t, m, block in inserts if not (t.is_file() and insert_block(t, m, block))]
    if failed:
        sys.exit("No marker for these blocks, so wire them by hand:\n  " + "\n  ".join(failed))


if __name__ == "__main__":
    main()
