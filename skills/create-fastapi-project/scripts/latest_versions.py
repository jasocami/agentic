#!/usr/bin/env python3
"""Print the latest stable (or LTS) versions from official sources, as kit.py --set arguments."""

import json
import re
import urllib.request

HUB = "https://hub.docker.com/v2/repositories/library/{}/tags?page_size=100&name={}"


def fetch(url: str) -> dict | list:
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def newest_tag(image: str, suffix: str, pattern: str) -> str:
    """Return the highest version among an official image's tags that match pattern."""
    url: str | None = HUB.format(image, suffix)
    found: set[str] = set()
    for _ in range(10):
        if url is None:
            break
        page = fetch(url)
        found.update(m.group(1) for tag in page["results"] if (m := re.fullmatch(pattern, tag["name"])))
        url = page["next"]
    return max(found, key=lambda version: tuple(map(int, version.split("."))))


def main() -> None:
    node = next(r for r in fetch("https://nodejs.org/dist/index.json") if r["lts"])["version"].lstrip("v")
    values = {
        "NODE_MAJOR": node.split(".")[0],
        "PNPM_VERSION": fetch("https://registry.npmjs.org/pnpm/latest")["version"],
        "PYTHON_VERSION": newest_tag("python", "-slim", r"(3\.\d+)-slim"),
        "UV_VERSION": fetch("https://pypi.org/pypi/uv/json")["info"]["version"],
        "POSTGRES_VERSION": newest_tag("postgres", "alpine", r"(\d+)-alpine"),
    }
    for name, value in values.items():
        print(f"--set {name}={value}")


if __name__ == "__main__":
    main()
